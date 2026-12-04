"""Word-timed subtitles from the real voiceover audio.

    python align_captions.py PROJECT [--delay 0.6] [--max-words 4] [--max-chars 24]

Listens to work/vo_raw.wav with a local speech model (NeMo CTC via sherpa-onnx), matches what it
hears to the words in work/script.json, and writes PROJECT/src/captions.json in the
@remotion/captions format, shifted by --delay (the voice delay used in mix_audio.py).
Words the model mishears (e.g. "in-home" heard as "and home") keep the script spelling and get
interpolated timing, so the subtitles always show the script, never a transcription error.
Page breaks: the end of each line, plus every "|" in the script. Lines without "|" break
automatically after --max-words / --max-chars, or after a comma once a page has 2+ words.
Also writes work/word_index.txt (index, time, word) to help place animations by word.
"""
import argparse
import difflib
import pathlib
import re
import sys

import numpy as np
import soundfile as sf

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from _common import CTC_DIR, load_json, need, need_tool, run, save_json  # noqa: E402


def key(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def recognise(wav16):
    import sherpa_onnx

    models = sorted(CTC_DIR.glob("*int8*.onnx")) or sorted(CTC_DIR.glob("*.onnx"))
    rec = sherpa_onnx.OfflineRecognizer.from_nemo_ctc(model=str(models[0]), tokens=str(CTC_DIR / "tokens.txt"), num_threads=4)
    a, sr = sf.read(wav16, dtype="float32")
    s = rec.create_stream()
    s.accept_waveform(sr, a)
    rec.decode_stream(s)
    words = []  # [text, start]
    for tok, ts in zip(s.result.tokens, s.result.timestamps):
        if tok.startswith(" ") or tok.startswith("▁") or not words:
            words.append([tok.strip(" ▁"), float(ts)])
        else:
            words[-1][0] += tok
    return [(w, t) for w, t in words if key(w)]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project")
    ap.add_argument("--delay", type=float, default=0.6, help="seconds of silence before the voice starts (match mix_audio.py)")
    ap.add_argument("--max-words", type=int, default=4)
    ap.add_argument("--max-chars", type=int, default=24)
    args = ap.parse_args()
    proj = pathlib.Path(args.project)
    need(CTC_DIR / "tokens.txt", "CTC aligner")
    need_tool("ffmpeg")
    lines = load_json(proj / "work" / "vo_sentences.json")
    if not lines:
        sys.exit("run voiceover.py first")
    wav16 = proj / "work" / "vo16.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(proj / "work" / "vo_raw.wav"), "-ar", "16000", "-ac", "1", str(wav16)])
    heard = recognise(wav16)

    captions, index_lines = [], []
    for line in lines:
        if not line.get("caption", True):
            continue
        # script words with page-break markers
        toks = line["text"].split()
        words, forced = [], set()
        for tok in toks:
            if tok == "|":
                if words:
                    forced.add(len(words) - 1)
                continue
            if tok.endswith("|"):
                tok = tok[:-1]
                forced.add(len(words))
            words.append(tok)
        lo, hi = line["start"] - 0.15, line["end"] + 0.15
        cand = [(w, t) for w, t in heard if lo <= t <= hi]
        starts = [None] * len(words)
        sm = difflib.SequenceMatcher(a=[key(w) for w in words], b=[key(w) for w, _ in cand], autojunk=False)
        for blk in sm.get_matching_blocks():
            for j in range(blk.size):
                starts[blk.a + j] = cand[blk.b + j][1]
        # fill gaps: interpolate on character length between the nearest known word starts
        if starts and starts[0] is None:
            starts[0] = line["start"] + 0.05
        lens = [max(1, len(key(w))) for w in words]
        known = [(i, s) for i, s in enumerate(starts) if s is not None] + [(len(words), line["end"])]
        for (i0, t0), (i1, t1) in zip(known, known[1:]):
            span = sum(lens[i0:i1]) or 1
            for k in range(i0 + 1, i1):
                starts[k] = t0 + (t1 - t0) * sum(lens[i0:k]) / span
        # make strictly increasing
        for i in range(1, len(starts)):
            if starts[i] <= starts[i - 1]:
                starts[i] = starts[i - 1] + 0.05
        # page breaks
        page_words, page_chars = 0, 0
        for i, w in enumerate(words):
            start = starts[i]
            end = starts[i + 1] - 0.02 if i + 1 < len(words) else line["end"]
            page_words += 1
            page_chars += len(w) + 1
            nxt = len(words[i + 1]) + 1 if i + 1 < len(words) else 0
            if forced:  # the writer placed "|" breaks in this line: respect them exactly
                brk = i == len(words) - 1 or i in forced
            else:
                brk = (
                    i == len(words) - 1
                    or page_words >= args.max_words
                    or page_chars + nxt > args.max_chars
                    or (w[-1] in ",;:.!?" and page_words >= 2)
                )
            if brk:
                page_words, page_chars = 0, 0
            text = w if not captions else " " + w
            captions.append(
                {
                    "text": text,
                    "startMs": round((start + args.delay) * 1000),
                    "endMs": round((max(end, start + 0.08) + args.delay) * 1000),
                    "timestampMs": round((start + args.delay) * 1000),
                    "confidence": None,
                    "pageBreakAfter": bool(brk),
                }
            )
            index_lines.append(f"{len(captions) - 1:3d}  {start + args.delay:6.2f}s  {w}{'  |' if brk else ''}")

    save_json(proj / "src" / "captions.json", captions)
    (proj / "work" / "word_index.txt").write_text("\n".join(index_lines) + "\n")
    print("\n".join(index_lines))
    matched = sum(1 for _ in captions)
    print(f"{matched} caption words -> src/captions.json (delay {args.delay}s). Heard: {' '.join(w for w, _ in heard)}")


if __name__ == "__main__":
    main()
