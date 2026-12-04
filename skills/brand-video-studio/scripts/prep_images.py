"""Make every image render crystal clear, and register its size for the template.

    python prep_images.py PROJECT kitchen=~/Downloads/kitchen.webp team=site/team.jpg \
        --logo logo=site/logo.png --text flyer=uploads/flyer.png

For each NAME=PATH:
  - converts to JPG (PNG when it has transparency) at PROJECT/public/img/NAME.jpg|png
  - upscales anything smaller than --min-short (default 2000 px short side: a landscape photo in a vertical
    video is shown at the full 1836-1920 px frame height):
      * needs >= 1.25x -> Real-ESRGAN x4 (AI upscale), then resized to the target
      * needs <  1.25x -> Lanczos resize + light sharpening
  - caps the long side at --max-long (default 3600 px) so renders stay fast
  - writes {"img/NAME.jpg": {"w": ..., "h": ...}} into PROJECT/src/assets.json
--logo and --text images are blended 70% / 62% AI with a sharpened Lanczos copy, because pure
AI upscaling can warp small lettering. Check every upscaled image by eye before rendering.
"""
import argparse
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from _common import SR_MODEL, load_json, save_json  # noqa: E402

_sess = None


def sr_x4(img: Image.Image, tile=384, pad=16) -> Image.Image:
    global _sess
    import onnxruntime as ort

    if _sess is None:
        so = ort.SessionOptions()
        so.intra_op_num_threads = 4
        _sess = ort.InferenceSession(str(SR_MODEL), so, providers=["CPUExecutionProvider"])
    a = np.asarray(img.convert("RGB"), dtype=np.float32) / 255.0
    H, W, _ = a.shape
    out = np.zeros((H * 4, W * 4, 3), dtype=np.float32)
    for y in range(0, H, tile):
        for x in range(0, W, tile):
            y0, x0 = max(0, y - pad), max(0, x - pad)
            y1, x1 = min(H, y + tile + pad), min(W, x + tile + pad)
            r = _sess.run(None, {"input": a[y0:y1, x0:x1].transpose(2, 0, 1)[None]})[0][0].transpose(1, 2, 0)
            cy, cx = (y - y0) * 4, (x - x0) * 4
            h, w = min(tile, H - y) * 4, min(tile, W - x) * 4
            out[y * 4 : y * 4 + h, x * 4 : x * 4 + w] = r[cy : cy + h, cx : cx + w]
    return Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8))


def sharpen_resize(img, size):
    return img.resize(size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))


def process(name, src, kind, args, assets, out_dir):
    img = Image.open(src)
    img.load()
    has_alpha = img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info)
    alpha = img.convert("RGBA").getchannel("A") if has_alpha else None
    rgb = img.convert("RGB")
    w, h = rgb.size
    need = args.min_short / min(w, h)
    scale = need if need >= 1.1 else 1.0  # a <10% upscale adds nothing; keep the original pixels
    if max(w, h) * scale > args.max_long:
        scale = args.max_long / max(w, h)
    target = (max(1, round(w * scale)), max(1, round(h * scale)))
    how = "kept"
    if need >= 1.25 and SR_MODEL.exists() and not args.no_ai:
        up = sr_x4(rgb).resize(target, Image.LANCZOS)
        blend = {"logo": 0.7, "text": 0.62}.get(kind, 1.0)
        if blend < 1.0:
            up = Image.blend(sharpen_resize(rgb, target), up, blend)
        rgb, how = up, f"AI x{scale:.2f}"
    elif scale != 1.0:
        rgb, how = sharpen_resize(rgb, target), f"lanczos x{scale:.2f}"
        if need >= 1.25:
            how += " (AI model missing: run setup.sh)" if not args.no_ai else ""
    if alpha is not None:
        rgba = rgb.convert("RGBA")
        rgba.putalpha(alpha.resize(rgb.size, Image.LANCZOS))
        rel = f"img/{name}.png"
        rgba.save(out_dir / f"{name}.png", optimize=True)
    else:
        rel = f"img/{name}.jpg"
        rgb.save(out_dir / f"{name}.jpg", quality=94, subsampling=0)
    assets[rel] = {"w": rgb.size[0], "h": rgb.size[1]}
    flag = "  <- low-res source, check by eye" if need >= 2.5 else ""
    print(f"{rel:28s} {w}x{h} -> {rgb.size[0]}x{rgb.size[1]}  [{how}]{flag}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project")
    ap.add_argument("images", nargs="*", help="NAME=PATH photos")
    ap.add_argument("--logo", action="append", default=[], help="NAME=PATH logo (keeps transparency)")
    ap.add_argument("--text", action="append", default=[], help="NAME=PATH images with small text (flyers)")
    ap.add_argument("--min-short", type=int, default=2000)
    ap.add_argument("--max-long", type=int, default=3600)
    ap.add_argument("--no-ai", action="store_true", help="never use the AI upscaler")
    args = ap.parse_args()
    proj = pathlib.Path(args.project)
    out_dir = proj / "public" / "img"
    out_dir.mkdir(parents=True, exist_ok=True)
    assets = load_json(proj / "src" / "assets.json", {})
    jobs = [(x, "photo") for x in args.images] + [(x, "logo") for x in args.logo] + [(x, "text") for x in args.text]
    if not jobs:
        sys.exit("give at least one NAME=PATH")
    for spec, kind in jobs:
        name, _, path = spec.partition("=")
        if not path:
            sys.exit(f"bad spec {spec!r}: use NAME=PATH")
        process(name.strip(), pathlib.Path(path).expanduser(), kind, args, assets, out_dir)
    save_json(proj / "src" / "assets.json", assets)


if __name__ == "__main__":
    main()
