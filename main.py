#!/usr/bin/env python3
"""Deterministic news-image entry for make.fun news-image-20261204.
Writes one 1024x1024 PNG to /output/entry.png (fallback: ./output/entry.png).
No network, no time, no randomness. PIL only, DejaVu fonts.
"""
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

STORIES = [
    ("1  HORMUZ MINES",
     "Iran says three tankers",
     "struck mines in the Strait",
     "of Hormuz and caught fire."),
    ("2  HOUTHI STRIKE",
     "Houthis hit a Saudi base;",
     "Syria's navy commander",
     "among four officers killed."),
    ("3  SAROV BLAST",
     "Five killed in an incident",
     "at Russia's main nuclear",
     "research center in Sarov."),
    ("4  FAKE TRANSCRIPT",
     "Russia summons UK, French",
     "envoys over a fake",
     "Macron-Burnham transcript."),
    ("5  PAPUA UNREST",
     "Death toll rises to 62 in",
     "unrest in Indonesia's",
     "Papua region, officials say."),
    ("6  KIM WRAPS UP",
     "Kim ends his first state",
     "visit to China, touring",
     "urban development projects."),
]

def font(path, size):
    return ImageFont.truetype(path, size)

def main():
    out = Path("/output/entry.png")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out_path = out
    except OSError:
        out_path = Path(__file__).resolve().parent / "output" / "entry.png"
        out_path.parent.mkdir(parents=True, exist_ok=True)

    img = Image.new("RGB", (W, H), (248, 247, 242))
    d = ImageDraw.Draw(img)

    # Header
    d.rectangle([0, 0, W, 150], fill=(16, 32, 64))
    d.text((48, 28), "4 DECEMBER 2026", font=font(FONT_BOLD, 52), fill=(255, 255, 255))
    d.text((48, 92), "WORLD NEWS  IN ONE IMAGE", font=font(FONT_BOLD, 30), fill=(255, 200, 60))
    d.text((760, 38), "FRIDAY", font=font(FONT_BOLD, 28), fill=(255, 255, 255))
    d.text((760, 78), "6 STORIES", font=font(FONT_REG, 24), fill=(200, 210, 225))

    # Story panels: 2 columns x 3 rows
    x0, y0 = 32, 170
    cw, ch, gap = 464, 240, 32
    for i, (title, l1, l2, l3) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = x0 + col * (cw + gap)
        y = y0 + row * (ch + 24)
        d.rectangle([x, y, x + cw, y + ch], fill=(255, 255, 255), outline=(16, 32, 64), width=3)
        d.rectangle([x, y, x + cw, y + 52], fill=(16, 32, 64))
        d.text((x + 16, y + 12), title, font=font(FONT_BOLD, 26), fill=(255, 255, 255))
        d.text((x + 16, y + 72), l1, font=font(FONT_REG, 26), fill=(20, 20, 20))
        d.text((x + 16, y + 108), l2, font=font(FONT_REG, 26), fill=(20, 20, 20))
        d.text((x + 16, y + 144), l3, font=font(FONT_REG, 26), fill=(20, 20, 20))
        # accent bar
        d.rectangle([x + 16, y + 200, x + 120, y + 208], fill=(200, 40, 40))

    # Footer
    d.text((48, 968), "Sources: AFP / Reuters  •  4 Dec 2026", font=font(FONT_REG, 22), fill=(90, 90, 90))
    # Save deterministically: no metadata, fixed compression
    img.save(out_path, format="PNG", optimize=True)
    print(str(out_path))

if __name__ == "__main__":
    main()
