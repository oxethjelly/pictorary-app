#!/usr/bin/env python3
"""Export prefix thumbnail pictograms as transparent PNGs for the vocab app.

Reuses the prefix pictogram functions from the video pipeline
(grade3_prefix_v3_picto.py). Same approach as tools/export_pictos.py:
transparent canvas, cropped to content box, so it can sit on the app's
navy background (#0D1B3E = the video's NAVY). Parts drawn in NAVY
(moon's bite, building windows) blend into the same navy.

The gold-framed CARD from the videos is NOT reused — only the pictogram
drawing itself (user decision 2026-12-22 13:27 removed the card from
videos; the app shows the bare pictogram as a home-card thumbnail).

Phase 1 (grade 3): inter, down, under, pro, cent, up are registered in
PICTOS and render directly. a- has NO standalone prefix pictogram —
only 'a_trio' (a composite of the 3 word pictograms: moon+Z / sun+eye /
heart). It is rendered here as prefix-a-trio.png for evaluation only,
NOT as the thumbnail (a dedicated a- pictogram is a build-phase task).

Usage: python3 tools/export_prefix_pictos.py
Output: assets/pictos/prefix-<name>.png (2x, cropped square, transparent)
"""
import os
import sys

sys.path.insert(0, os.path.expanduser(
    '~/workspace/goals/youtube/work'))
import grade3_prefix_v3_picto as P
from PIL import Image, ImageDraw

PREFIXES = ['inter', 'down', 'under', 'pro', 'cent', 'up']
CANDIDATES = ['a_trio']  # evaluation only, not the thumbnail

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   '..', 'assets', 'pictos')
CANVAS = 480
S = 130


def render(name, out_name):
    img = Image.new('RGBA', (CANVAS, CANVAS), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    P.draw_picto(d, name, CANVAS // 2, CANVAS // 2, S)
    bbox = img.getbbox()
    assert bbox, f'empty pictogram: {name}'
    cropped = img.crop(bbox)
    w, h = cropped.size
    side = max(w, h) + 24
    out = Image.new('RGBA', (side, side), (0, 0, 0, 0))
    out.paste(cropped, ((side - w) // 2, (side - h) // 2))
    out.save(os.path.join(OUT, out_name))
    print(f'{out_name}: content {w}x{h} -> {side}x{side}')


def main():
    os.makedirs(OUT, exist_ok=True)
    for name in PREFIXES:
        render(name, f'prefix-{name}.png')
    for name in CANDIDATES:
        render(name, f'prefix-{name}.png')


if __name__ == '__main__':
    main()
