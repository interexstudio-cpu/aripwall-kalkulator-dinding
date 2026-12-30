#!/usr/bin/env python3
"""Regenerate www/icon-192.png & www/icon-512.png (requires Pillow: pip install pillow)."""
import os
from PIL import Image, ImageDraw

def render_icon(size, out_path):
    scale = 4
    S = size * scale
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.22), fill=(15, 23, 42, 255))
    m = int(S * 0.06)
    d.rounded_rectangle([m, m, S - m, S - m], radius=int(S * 0.17), outline=(51, 65, 85, 190), width=max(2, int(S * 0.012)))
    grid_c = (30, 41, 59, 175)
    step = int(S * 0.125)
    for g in range(step, S, step):
        d.line([(g, m + 12), (g, S - m - 12)], fill=grid_c, width=max(1, int(S * 0.005)))
        d.line([(m + 12, g), (S - m - 12, g)], fill=grid_c, width=max(1, int(S * 0.005)))
    k = S / 128.0
    def poly(pts, color):
        d.polygon([(x * k, y * k) for (x, y) in pts], fill=color)
    poly([(64,86),(30,69.5),(64,53),(98,69.5)], (248,250,252,255))
    poly([(64,86),(64,101),(30,84.5),(30,69.5)], (226,232,240,255))
    poly([(64,86),(98,69.5),(98,84.5),(64,101)], (148,163,184,255))
    poly([(51,63),(27,51.5),(51,40),(75,51.5)], (96,165,250,255))
    poly([(51,63),(51,77.5),(27,66),(27,51.5)], (37,99,235,255))
    poly([(51,63),(75,51.5),(75,66),(51,77.5)], (29,78,216,255))
    poly([(80,61.5),(59,51.5),(80,41.5),(101,51.5)], (248,250,252,255))
    poly([(80,61.5),(80,76),(59,66),(59,51.5)], (226,232,240,255))
    poly([(80,61.5),(101,51.5),(101,66),(80,76)], (148,163,184,255))
    poly([(64,49),(36,35.5),(64,22),(92,35.5)], (253,186,116,255))
    poly([(64,49),(64,63.5),(36,50),(36,35.5)], (249,115,22,255))
    poly([(64,49),(92,35.5),(92,50),(64,63.5)], (194,65,12,255))
    d.rounded_rectangle([34 * k, 109 * k, 94 * k, 113 * k], radius=2 * k, fill=(249, 115, 22, 255))
    img.resize((size, size), Image.Resampling.LANCZOS).save(out_path, "PNG", optimize=True)

if __name__ == "__main__":
    os.makedirs("www", exist_ok=True)
    render_icon(192, "www/icon-192.png")
    render_icon(512, "www/icon-512.png")
    print("Generated www/icon-192.png and www/icon-512.png")
