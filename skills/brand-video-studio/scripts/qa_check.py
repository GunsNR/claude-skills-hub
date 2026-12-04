"""Automatic QA for a delivered video. Prints PASS / WARN / FAIL lines and makes a contact sheet.

    python qa_check.py out/acme-leadgen-10x17.mp4 --expect 1080x1836 --hold 21.7 26.4

Checks: size and frame rate, duration, pixel format + colour range (WhatsApp-safe), faststart,
audio present, loudness and peak, file size, and that the end card really holds still
(--hold START END: mean frame-to-frame change must be ~0). Writes <video>-sheet.png
(8 evenly spaced frames) so a human or Claude can eyeball spelling, contrast and framing.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from _common import need_tool, run  # noqa: E402

results = []


def report(level, msg):
    results.append(level)
    print(f"{level:4s}  {msg}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--expect", help="WxH, e.g. 1080x1836")
    ap.add_argument("--hold", nargs=2, type=float, metavar=("START", "END"), help="seconds where the end card must be static")
    ap.add_argument("--max-mb", type=float, default=16.0)
    a = ap.parse_args()
    need_tool("ffprobe")
    v = pathlib.Path(a.video)
    info = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(v)]).stdout)
    vs = next(s for s in info["streams"] if s["codec_type"] == "video")
    au = [s for s in info["streams"] if s["codec_type"] == "audio"]
    W, H = vs["width"], vs["height"]
    dur = float(info["format"]["duration"])
    num, den = map(int, vs["r_frame_rate"].split("/"))
    fps = num / den

    if a.expect:
        report("PASS" if f"{W}x{H}" == a.expect else "FAIL", f"size {W}x{H} (expected {a.expect})")
    else:
        report("INFO", f"size {W}x{H}")
    report("PASS" if abs(fps - round(fps)) < 0.01 else "WARN", f"{fps:.2f} fps, {dur:.2f}s")
    ok_pix = vs.get("pix_fmt") == "yuv420p" and vs.get("color_range", "tv") in ("tv", "unknown")
    report("PASS" if ok_pix else "FAIL", f"pixel format {vs.get('pix_fmt')} / range {vs.get('color_range', '?')} (need yuv420p / tv)")
    report("PASS" if vs.get("codec_name") == "h264" else "WARN", f"video codec {vs.get('codec_name')} {vs.get('profile', '')}")
    head = v.read_bytes()[:4_000_000]
    moov, mdat = head.find(b"moov"), head.find(b"mdat")
    report("PASS" if moov != -1 and (mdat == -1 or moov < mdat) else "WARN", "faststart (moov before mdat) so it plays while downloading")
    mb = v.stat().st_size / 1e6
    report("PASS" if mb <= a.max_mb else "WARN", f"file size {mb:.1f} MB (target <= {a.max_mb:g} MB for easy WhatsApp sharing)")

    if not au:
        report("FAIL", "no audio track")
    else:
        s = au[0]
        report("PASS", f"audio {s['codec_name']} {s.get('channels')}ch {s.get('sample_rate')} Hz")
        e = subprocess.run(["ffmpeg", "-nostats", "-i", str(v), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
        I = re.findall(r"I:\s+(-?[\d.]+) LUFS", e)
        P = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)
        if I:
            lufs = float(I[-1])
            report("PASS" if -24 <= lufs <= -12 else "WARN", f"loudness {lufs:.1f} LUFS integrated (phone-friendly range -24..-12)")
        if P:
            tp = float(P[-1])
            report("PASS" if tp <= -0.5 else "WARN", f"true peak {tp:.1f} dBFS (keep below -0.5)")

    if a.hold:
        s0, s1 = a.hold
        raw = subprocess.run(
            ["ffmpeg", "-v", "error", "-ss", str(s0), "-to", str(s1), "-i", str(v), "-vf", "fps=5,scale=270:-2,format=gray", "-f", "rawvideo", "-"],
            capture_output=True,
        ).stdout
        fh = round(H * 270 / W / 2) * 2
        frames = np.frombuffer(raw, dtype=np.uint8)
        n = len(frames) // (270 * fh)
        if n >= 2:
            f = frames[: n * 270 * fh].reshape(n, fh, 270).astype(np.int16)
            diff = float(np.abs(np.diff(f, axis=0)).mean())
            report("PASS" if diff < 0.5 else "FAIL", f"end card hold {s0:.1f}-{s1:.1f}s: mean change {diff:.2f} (static if < 0.5)")
        else:
            report("WARN", "could not sample the hold window")

    sheet = v.with_name(v.stem + "-sheet.png")
    step = dur / 8
    fc = f"fps=1/{step:.3f},scale=-1:{480 if H >= W else 270},tile=8x1"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(step / 2), "-i", str(v), "-vf", fc, "-frames:v", "1", str(sheet)])
    report("INFO", f"contact sheet {sheet}")
    fails = results.count("FAIL")
    print(f"\n{'ALL CLEAR' if fails == 0 else f'{fails} FAIL(S)'} — {results.count('WARN')} warning(s)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
