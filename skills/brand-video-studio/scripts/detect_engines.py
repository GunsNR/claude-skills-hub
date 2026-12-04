#!/usr/bin/env python3
"""List which video engines and tools this machine can use.

Usage:  python scripts/detect_engines.py      (python3 on Mac/Linux)

Read-only: it only looks for folders and programs. It installs nothing.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent  # the skill folder

# Engine skills that brand-video-studio can hand a build to (see references/engine-routing.md).
ENGINES = [
    "product-launch-video",
    "faceless-explainer",
    "music-to-video",
    "motion-graphics",
    "talking-head-recut",
    "embedded-captions",
    "video-style-recreator",
    "hyperframes",
    "media-use",
    "watch-video",
]

HOME = Path.home()
ROOTS = [
    Path.cwd() / ".claude" / "skills",
    Path.cwd() / ".agents" / "skills",
    HOME / ".claude" / "skills",
    HOME / ".agents" / "skills",
    HOME / ".codex" / "skills",
    HOME / ".claude" / "plugins",  # plugin caches keep skills deeper down
]


def find_skill(name):
    for root in ROOTS:
        if not root.is_dir():
            continue
        direct = root / name / "SKILL.md"
        if direct.is_file():
            return direct.parent
        if root.name == "plugins":
            # e.g. ~/.claude/plugins/cache/<market>/<plugin>/<ver>/skills/<name>/SKILL.md
            for hit in root.glob(f"**/skills/{name}/SKILL.md"):
                return hit.parent
    return None


def main():
    print("Video engines")
    found = []
    for name in ENGINES:
        where = find_skill(name)
        print(f"  {'YES' if where else ' - '}  {name:<22} {where or ''}")
        if where:
            found.append(name)
    print("  YES  built-in Remotion engine  " + str(HERE / "assets" / "remotion-template"))

    print("\nTools")
    tools = {
        "node": "needed by every engine",
        "npx": "needed by every engine",
        "ffmpeg": "needed for mix, encode, QA",
        "ffprobe": "needed for QA",
    }
    missing = []
    for tool, why in tools.items():
        path = shutil.which(tool) or shutil.which(tool + ".cmd")
        print(f"  {'YES' if path else ' - '}  {tool:<8} {why}")
        if not path:
            missing.append(tool)
    print(f"  YES  python   {sys.version.split()[0]}")

    models = Path(os.environ.get("BVS_MODELS", HOME / ".cache" / "brand-video-studio"))
    have_models = (models / "kokoro").is_dir()
    print(f"  {'YES' if have_models else ' - '}  local voice + caption models ({models})"
          + ("" if have_models else "  -> run: bash scripts/setup.sh"))

    print("\nSummary")
    if missing:
        print("  Mode: PLAN-ONLY until these are installed: " + ", ".join(missing))
    else:
        print("  Mode: FULL PRODUCTION")
    print("  Engines available: built-in" + (", " + ", ".join(found) if found else ""))
    if "hyperframes" not in found and any(e in found for e in ENGINES[:5]):
        print("  Note: HyperFrames workflows also need the 'hyperframes' skill; fall back to built-in if setup fails.")


if __name__ == "__main__":
    main()
