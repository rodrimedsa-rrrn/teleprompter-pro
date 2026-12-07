"""Generates the Teleprompter Pro app icons deterministically with Pillow.
Run with: python scripts/generate_icons.py
"""
from PIL import Image, ImageDraw
import os

OUT_DIR = os.path.join(os.path.dirname(__file__), "..")


def make_icon(size: int) -> Image.Image:
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # rounded dark background
    radius = int(size * 0.22)
    draw.rounded_rectangle([0, 0, size - 1, size - 1], radius=radius, fill=(10, 10, 10, 255))

    # cyan play triangle, slightly left of center
    cx, cy, s = size * 0.42, size * 0.5, size * 0.26
    triangle = [
        (cx - s * 0.5, cy - s * 0.65),
        (cx - s * 0.5, cy + s * 0.65),
        (cx + s * 0.75, cy),
    ]
    draw.polygon(triangle, fill=(34, 211, 238, 255))

    # thin red guide line (teleprompter motif)
    line_w = max(2, int(size * 0.02))
    y = size * 0.74
    draw.line([(size * 0.12, y), (size * 0.88, y)], fill=(255, 0, 60, 230), width=line_w)

    return img


def make_maskable(size: int) -> Image.Image:
    # Maskable icons need safe padding (content within the inner ~80% circle)
    img = Image.new("RGBA", (size, size), (10, 10, 10, 255))
    draw = ImageDraw.Draw(img)
    cx, cy, s = size * 0.5, size * 0.5, size * 0.22
    triangle = [
        (cx - s * 0.5, cy - s * 0.65),
        (cx - s * 0.5, cy + s * 0.65),
        (cx + s * 0.75, cy),
    ]
    draw.polygon(triangle, fill=(34, 211, 238, 255))
    line_w = max(2, int(size * 0.018))
    y = size * 0.68
    draw.line([(size * 0.2, y), (size * 0.8, y)], fill=(255, 0, 60, 230), width=line_w)
    return img


sizes = {
    "icon-512.png": 512,
    "icon-192.png": 192,
    "apple-touch-icon.png": 180,
    "favicon-32.png": 32,
}

for filename, sz in sizes.items():
    make_icon(sz).save(os.path.join(OUT_DIR, filename))

make_maskable(512).save(os.path.join(OUT_DIR, "icon-maskable-512.png"))

print("Icons generated.")
