"""Render review stills or final videos, then encode delivery files that play everywhere.

    python render.py PROJECT --stills 1.5,6,12,20,24          # PNG frames + contact sheet (fast check)
    python render.py PROJECT --formats 10x17 --name acme-leadgen   # final videos

Final files: PROJECT/out/<name>-<format>.mp4 — H.264 High@4.1, yuv420p, TV range, BT.709,
AAC 192k, +faststart. Remotion's own output is full-range "yuvj420p", which some phones and
WhatsApp re-encode badly; this re-encode is what makes the file WhatsApp-safe.
Formats: 10x17 (WhatsApp), 9x16 (Reels/TikTok/Shorts), 4x5 (feed), 1x1 (square), 16x9 (YouTube/web).
"""
import argparse
import glob
import json
import os
import pathlib
import platform
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from _common import need_tool, run  # noqa: E402

WIN = platform.system() == "Windows"


def browser_flag():
    exe = os.environ.get("REMOTION_BROWSER_EXECUTABLE")
    if not exe:
        hits = sorted(glob.glob("/opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell"))
        exe = hits[-1] if hits else None
    return [f"--browser-executable={exe}"] if exe else []


def npx(args, cwd):
    cmd = ["npx.cmd" if WIN else "npx"] + args
    return run(cmd, cwd=cwd)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project")
    ap.add_argument("--formats", default=None, help="comma list; default = plan.meta.formats")
    ap.add_argument("--name", default=None, help="file name stem; default = project folder name")
    ap.add_argument("--stills", default=None, help="comma list of seconds to render as PNG instead of video")
    ap.add_argument("--crf", type=int, default=18)
    a = ap.parse_args()
    need_tool("ffmpeg")
    proj = pathlib.Path(a.project).resolve()
    plan = json.loads((proj / "src" / "plan.json").read_text())
    fps = plan["meta"]["fps"]
    formats = a.formats.split(",") if a.formats else plan["meta"].get("formats", ["10x17"])
    name = a.name or proj.name
    out = proj / "out"
    out.mkdir(exist_ok=True)
    bf = browser_flag()

    if a.stills:
        sd = out / "stills"
        sd.mkdir(exist_ok=True)
        for fmt in formats:
            pngs = []
            for s in [float(x) for x in a.stills.split(",")]:
                frame = min(int(round(s * fps)), int(plan["meta"]["duration"] * fps) - 1)
                p = sd / f"{fmt}-{s:05.1f}s.png"
                npx(["remotion", "still", f"Ad-{fmt}", str(p), f"--frame={frame}", "--log=error"] + bf, cwd=proj)
                pngs.append(p)
            sheet = sd / f"sheet-{fmt}.png"
            ins = sum([["-i", str(p)] for p in pngs], [])
            fc = ";".join(f"[{i}]scale=-1:720[v{i}]" for i in range(len(pngs))) + ";" + "".join(f"[v{i}]" for i in range(len(pngs))) + f"hstack={len(pngs)}"
            run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", fc if len(pngs) > 1 else "[0]scale=-1:720", str(sheet)])
            print(f"stills -> {sd}  (contact sheet {sheet})")
        return

    for fmt in formats:
        raw = out / f"_raw-{fmt}.mp4"
        final = out / f"{name}-{fmt}.mp4"
        print(f"rendering Ad-{fmt} ...", flush=True)
        npx(["remotion", "render", f"Ad-{fmt}", str(raw), f"--crf={a.crf}", "--jpeg-quality=95", "--log=error"] + bf, cwd=proj)
        run([
            "ffmpeg", "-v", "error", "-y", "-i", str(raw),
            "-vf", "scale=in_range=full:out_range=tv:flags=lanczos,format=yuv420p",
            "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:v", "libx264", "-preset", "slow", "-crf", str(a.crf - 1), "-profile:v", "high", "-level", "4.1",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(final),
        ])
        raw.unlink(missing_ok=True)  # intermediate file this script created
        print(f"ok {final}  ({final.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
