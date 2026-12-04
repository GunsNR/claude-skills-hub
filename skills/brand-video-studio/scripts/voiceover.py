"""Generate a natural voiceover from PROJECT/work/script.json with Kokoro (local, free).

    python voiceover.py PROJECT

script.json:
{
  "voice": "am_michael",        # natural male (Izzy-approved). Female: "af_heart". Others: see references/production-pipeline.md
  "speed": 1.0,                 # 0.9-1.05 sounds human; above 1.1 sounds rushed
  "lang": "en-us",
  "lines": [
    {"text": "The right window treatment | changes the entire room.", "pause": 0.45},
    {"text": "Call five five five, two zero one, four four zero zero.", "pause": 0, "caption": false}
  ]
}
"|" marks a subtitle page break; it is removed before speaking. "caption": false keeps a line
out of the subtitles (e.g. the phone number read over the end card).
Writes work/vo_raw.wav and work/vo_sentences.json (start/end of every line, in seconds).
"""
import pathlib
import sys

import numpy as np
import soundfile as sf

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from _common import KOKORO_MODEL, KOKORO_VOICES, load_json, need, save_json  # noqa: E402


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    proj = pathlib.Path(sys.argv[1])
    script = load_json(proj / "work" / "script.json")
    if not script:
        sys.exit(f"missing {proj / 'work' / 'script.json'}")
    need(KOKORO_MODEL, "Kokoro model")
    need(KOKORO_VOICES, "Kokoro voices")
    from kokoro_onnx import Kokoro

    k = Kokoro(str(KOKORO_MODEL), str(KOKORO_VOICES))
    voice = script.get("voice", "am_michael")
    speed = float(script.get("speed", 1.0))
    lang = script.get("lang", "en-us")
    chunks, meta, t, sr = [], [], 0.0, 24000
    for line in script["lines"]:
        spoken = " ".join(line["text"].replace("|", " ").split())
        audio, sr = k.create(spoken, voice=voice, speed=speed, lang=lang)
        dur = len(audio) / sr
        meta.append({"text": line["text"], "start": round(t, 3), "end": round(t + dur, 3), "caption": line.get("caption", True)})
        pause = float(line.get("pause", 0.45))
        chunks += [audio.astype(np.float32), np.zeros(int(pause * sr), dtype=np.float32)]
        t += dur + pause
    wav = np.concatenate(chunks)
    sf.write(proj / "work" / "vo_raw.wav", wav, sr)
    save_json(proj / "work" / "vo_sentences.json", meta)
    words = sum(len(m["text"].replace("|", " ").split()) for m in meta)
    talk = sum(m["end"] - m["start"] for m in meta)
    for m in meta:
        print(f"{m['start']:6.2f} - {m['end']:6.2f}  {'   ' if m['caption'] else '[no caption] '}{m['text']}")
    print(f"total {t:.2f}s | {words} words | {words / max(talk, 0.01):.2f} words/sec while talking | voice {voice} @ {speed}")


if __name__ == "__main__":
    main()
