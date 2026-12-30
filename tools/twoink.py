#!/usr/bin/env python3
"""Turn photos into the two-ink halftones the book prints.

    python3 tools/twoink.py                  # every photo.jpg, chapter.jpg and cover.jpg
    python3 tools/twoink.py path/photo.jpg   # just these

Writes photo-twoink.png next to each photo. Chapter pictures are flooded with
orange and drawn in blue alone. Every pixel is bare paper, orange ink,
blue ink or both, the same four colours a two-drum duplicator can print.
Needs Pillow and numpy.
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

ORANGE, BLUE = (255, 108, 47), (50, 85, 164)
DPI, WIDTH_MM = 400, 210          # printed resolution at full page width
LPI, ANGLES = 42, (75, 45)        # dots per inch, screen angle of orange and blue


def coverage(rgb):
    """How much orange and blue ink (0..1) comes closest to each colour."""
    steps = np.linspace(0, 1, 26)
    r, b = (a.ravel()[:, None] for a in np.meshgrid(steps, steps))
    orange, blue = np.array(ORANGE) / 255, np.array(BLUE) / 255
    mix = (1 - r) * (1 - b) + r * (1 - b) * orange + (1 - r) * b * blue + r * b * orange * blue
    # a coarse colour cube is enough and keeps the nearest-colour search small
    n = 24
    axis = np.linspace(0, 1, n)
    cube = np.stack(np.meshgrid(axis, axis, axis, indexing="ij"), -1).reshape(-1, 3)
    # compare lightness more than hue: two inks cannot match hue anyway
    to = np.array([[.30, .59, .11], [.35, -.35, 0], [.12, .12, -.24]])
    gap = ((cube @ to.T)[:, None] - (mix @ to.T)[None]) ** 2
    best = gap.sum(-1).argmin(1)
    look = np.stack([r[best, 0], b[best, 0]], -1).reshape(n, n, n, 2)
    # trilinear lookup, so tones stay smooth
    p = np.clip(rgb, 0, 1) * (n - 1)
    lo = np.minimum(p.astype(int), n - 2)
    f = p - lo
    out = np.zeros(rgb.shape[:2] + (2,), np.float32)
    for c in np.ndindex(2, 2, 2):
        w = np.prod(np.where(c, f, 1 - f), -1, keepdims=True)
        out += (w * look[tuple(np.moveaxis(lo + c, -1, 0))]).astype(np.float32)
    return out


def dots(shape, angle):
    """Threshold for a round-dot screen, spread evenly over 0..1."""
    y, x = np.mgrid[:shape[0], :shape[1]].astype(np.float32)
    k, t = 2 * np.pi * LPI / DPI, np.radians(angle)
    s = np.cos(k * (x * np.cos(t) + y * np.sin(t))) + np.cos(k * (y * np.cos(t) - x * np.sin(t)))
    ref = np.sort(s[::7, ::7].ravel())
    return np.searchsorted(ref, s).astype(np.float32) / len(ref)


def convert(path):
    im = ImageOps.autocontrast(ImageOps.exif_transpose(Image.open(path)).convert("RGB"), cutoff=(1, 1))
    if path.stem == "photo":  # recipe pictures are never taller than this on the page
        h = min(im.height, im.width * 3 // 4)
        im = im.crop((0, (im.height - h) // 2, im.width, (im.height + h) // 2))
    w = round(WIDTH_MM / 25.4 * DPI)
    size = w, round(w * im.height / im.width)
    # the dots are coarse, so a third of the resolution is plenty for the ink amounts
    im = im.resize((size[0] // 3, size[1] // 3), Image.LANCZOS)
    if path.stem == "chapter":
        grey = np.asarray(im.convert("L"), np.float32) / 255
        dark = np.clip(1 - grey, .01, .99)  # evened out, so a dark photo does not drown the orange
        ink = np.stack([grey * 0 + 1, dark ** (np.log(.38) / np.log(dark.mean()))], -1)
    else:
        ink = coverage(np.asarray(im, np.float32) / 255)
    plates = []
    for i, angle in enumerate(ANGLES):
        amount = np.asarray(Image.fromarray(ink[..., i]).resize(size, Image.BILINEAR))
        plates.append(amount > 1 - np.clip(dots(amount.shape, angle), .015, .985) if i or path.stem != "chapter" else amount > 0)
    out = Image.fromarray((plates[0] + 2 * plates[1]).astype("uint8"), "P")
    both = tuple(a * b // 255 for a, b in zip(ORANGE, BLUE))
    out.putpalette([255] * 3 + [*ORANGE, *BLUE, *both])
    dst = path.with_name(path.stem + "-twoink.png")
    out.save(dst, bits=2, optimize=True, dpi=(DPI, DPI))
    return dst


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    files = [Path(p) for p in sys.argv[1:]] or [*root.glob("recipes/*/*/photo.jpg"), *root.glob("recipes/*/chapter.jpg"), root / "pictures/cover.jpg"]
    with ProcessPoolExecutor(4) as pool:
        for made in pool.map(convert, files):
            print(made, made.stat().st_size // 1024, "KB")
