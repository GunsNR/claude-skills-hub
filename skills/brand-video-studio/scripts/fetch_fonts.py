"""Download Google Fonts as local TTF files and register them for the template.

    python fetch_fonts.py PROJECT "Playfair Display:700,600i" "Montserrat:500,600,700,800"

Weights: "700" = regular 700, "600i" = italic 600. Files land in PROJECT/public/fonts and are
listed in PROJECT/src/fonts.json (merged, de-duplicated), which Ad.tsx loads with @remotion/fonts.
Why local files: headless Chromium behind a proxy often cannot load fonts.googleapis.com at render
time, which times out the render. Local files always work.
"""
import json
import pathlib
import re
import sys
import urllib.parse
import urllib.request


def css_url(family, weights):
    pairs = sorted({(1 if w.endswith("i") else 0, int(w.rstrip("i"))) for w in weights})
    spec = ";".join(f"{i},{w}" for i, w in pairs)
    return "https://fonts.googleapis.com/css2?family=" + urllib.parse.quote(family).replace("%20", "+") + ":ital,wght@" + spec


def get(url):
    # A plain (non-browser) user agent makes Google Fonts answer with full .ttf files.
    req = urllib.request.Request(url, headers={"User-Agent": "curl/8"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    proj = pathlib.Path(sys.argv[1])
    out_dir = proj / "public" / "fonts"
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = proj / "src" / "fonts.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else []
    have = {m["file"] for m in manifest}
    for spec in sys.argv[2:]:
        family, _, ws = spec.partition(":")
        weights = [w.strip() for w in (ws or "400").split(",") if w.strip()]
        css = get(css_url(family.strip(), weights)).decode()
        blocks = re.findall(r"@font-face\s*{(.*?)}", css, re.S)
        if not blocks:
            print(f"!! {family}: not a Google Font (or blocked). Pick the closest Google Font instead.")
            continue
        for b in blocks:
            style = re.search(r"font-style:\s*(\w+)", b).group(1)
            weight = re.search(r"font-weight:\s*(\d+)", b).group(1)
            url = re.search(r"url\((.*?)\)", b).group(1)
            ext = ".ttf" if url.endswith(".ttf") else pathlib.Path(urllib.parse.urlparse(url).path).suffix
            fname = f"{family.strip().replace(' ', '')}-{weight}{'i' if style == 'italic' else ''}{ext}"
            (out_dir / fname).write_bytes(get(url))
            if fname not in have:
                manifest.append({"family": family.strip(), "weight": weight, "style": style, "file": fname})
                have.add(fname)
            print(f"ok {fname}")
    manifest_path.write_text(json.dumps(manifest, indent=2))
    print(f"{len(manifest)} font files registered in {manifest_path}")


if __name__ == "__main__":
    main()
