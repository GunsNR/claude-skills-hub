"""Shared paths and helpers for the Brand Video Studio scripts."""
import json
import os
import pathlib
import shutil
import subprocess
import sys

MODELS = pathlib.Path(os.environ.get("BVS_MODELS", pathlib.Path.home() / ".cache" / "brand-video-studio"))
KOKORO_MODEL = MODELS / "kokoro" / "kokoro-v1.0.onnx"
KOKORO_VOICES = MODELS / "kokoro" / "voices-v1.0.bin"
CTC_DIR = MODELS / "ctc" / "sherpa-onnx-nemo-ctc-en-conformer-small"
SR_MODEL = MODELS / "sr" / "srvgg.onnx"


def need(path: pathlib.Path, what: str):
    if not path.exists():
        sys.exit(f"Missing {what}: {path}\nRun: bash scripts/setup.sh  (or set BVS_MODELS)")


def need_tool(name: str):
    if not shutil.which(name):
        sys.exit(f"Missing tool on PATH: {name}")


def run(cmd, **kw):
    """Run a command, print it on failure, raise."""
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        print(" ".join(map(str, cmd)), file=sys.stderr)
        print(r.stdout[-2000:], r.stderr[-4000:], file=sys.stderr)
        raise SystemExit(r.returncode)
    return r


def load_json(path, default=None):
    p = pathlib.Path(path)
    return json.loads(p.read_text()) if p.exists() else default


def save_json(path, data):
    p = pathlib.Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2))
