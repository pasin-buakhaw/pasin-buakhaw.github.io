#!/usr/bin/env python3
"""Prepare photos for a Hobby post: resize, convert to WebP, strip ALL metadata (EXIF/GPS).

Usage:
    python3 scripts/prepare_images.py <post-slug> photo1.jpg photo2.HEIC ...   (or a folder)

Writes, for each photo:
    assets/img/blog/<post-slug>/<name>.webp        max 1600 px on the long side
    assets/img/blog/<post-slug>/<name>-thumb.webp  max 600 px (used by the gallery grid)

Needs Pillow (pip install pillow). Metadata is dropped because only pixel data is re-encoded:
no exif/xmp/icc bytes are passed to save().
"""
import sys
from pathlib import Path

from PIL import Image, ImageOps

FULL, THUMB, QUALITY = 1600, 600, 82
EXTS = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff", ".heic"}


def save(img, size, out):
    im = img.copy()
    im.thumbnail((size, size), Image.LANCZOS)
    im.save(out, "WEBP", quality=QUALITY, method=6)  # no exif= / icc_profile= -> metadata stripped


def main(slug, inputs):
    out_dir = Path(__file__).resolve().parent.parent / "assets/img/blog" / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    files = []
    for p in map(Path, inputs):
        files += sorted(f for f in p.iterdir() if f.suffix.lower() in EXTS) if p.is_dir() else [p]
    for f in files:
        with Image.open(f) as src:
            img = ImageOps.exif_transpose(src)  # apply phone rotation before dropping EXIF
            img = img.convert("RGBA" if img.mode in ("RGBA", "LA", "P") else "RGB")
            # Pixel-only copy: guarantees no metadata travels along.
            clean = Image.new(img.mode, img.size)
            clean.paste(img)
        name = f.stem.lower().replace(" ", "-")
        save(clean, FULL, out_dir / f"{name}.webp")
        save(clean, THUMB, out_dir / f"{name}-thumb.webp")
        print(f"{f} -> {out_dir.relative_to(out_dir.parents[3])}/{name}.webp (+ -thumb)")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2:])
