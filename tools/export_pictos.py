#!/usr/bin/env python3
"""Export word pictograms as transparent PNGs for the vocab app.

Reuses the verified pictograms from the video pipeline
(~/workspace/goals/youtube/work/grade3_prefix_v3_picto.py) without
redrawing anything. Each pictogram is rendered on a transparent canvas
and cropped to its content box, so it can sit on the app's navy
background (#0D1B3E = the video's NAVY). Parts drawn in NAVY (moon's
bite, building windows) blend into the same navy.

Only the 21 word pictograms are exported. The prefix's own pictogram
card is NOT exported: user decision 2026-12-22 13:27 — it clutters
the screen, so the app (like the videos) shows only the 3 word
pictograms per prefix.

Usage: python3 tools/export_pictos.py
Output: assets/pictos/<name>.png (2x, cropped, transparent)
"""
import os
import sys

sys.path.insert(0, os.path.expanduser(
    '~/workspace/goals/youtube/work'))
import grade3_prefix_v3_picto as P
from PIL import Image, ImageDraw

WORDS = [
    'international', 'internet', 'interview',
    'downtown', 'downstairs', 'download',
    'asleep', 'awake', 'alive',
    'understand', 'underground', 'underline',
    'program', 'project', 'produce',
    'century', 'centimeter', 'percent',
    'upstairs', 'upload', 'upset',
]

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '..', 'assets', 'pictos')
CANVAS = 480
S = 130


def main():
    os.makedirs(OUT, exist_ok=True)
    for name in WORDS:
        img = Image.new('RGBA', (CANVAS, CANVAS), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        P.draw_picto(d, name, CANVAS // 2, CANVAS // 2, S)
        bbox = img.getbbox()
        assert bbox, f'empty pictogram: {name}'
        # Pad the crop so no stroke sits exactly on the edge (the flag
        # poles were flush with the border and looked clipped).
        pad = 16
        x0 = max(0, bbox[0] - pad)
        y0 = max(0, bbox[1] - pad)
        x1 = min(CANVAS, bbox[2] + pad)
        y1 = min(CANVAS, bbox[3] + pad)
        cropped = img.crop((x0, y0, x1, y1))
        # Scale 2x for crisp display on retina screens.
        w, h = cropped.size
        cropped = cropped.resize((w * 2, h * 2), Image.LANCZOS)
        out = os.path.join(OUT, f'{name}.png')
        cropped.save(out)
        print(f'{name}: {cropped.size[0]}x{cropped.size[1]} -> {out}')


if __name__ == '__main__':
    main()
