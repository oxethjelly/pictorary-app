#!/usr/bin/env python3
"""Render Pictorary v1.9.0 added-word pictograms for hypo- / with- / cent-
(23 words).

Word export pattern matches tools/render_v16_hypo_infra_intro_iso.py
(transparent 480px canvas, S=130, crop to content bbox + 16px pad,
resize 2x). Files that already exist are skipped (never overwrite).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import picto_v19_hypo_with_cent
from PIL import Image, ImageDraw

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, 'assets', 'pictos')


def _crop_pad_2x(im):
    bbox = im.getbbox()
    if bbox is None:
        raise RuntimeError('empty drawing')
    x0, y0, x1, y1 = bbox
    x0 = max(0, x0 - 16); y0 = max(0, y0 - 16)
    x1 = min(480, x1 + 16); y1 = min(480, y1 + 16)
    im = im.crop((x0, y0, x1, y1))
    return im.resize((im.width * 2, im.height * 2), Image.LANCZOS)


def render_word(name, draw_fn):
    path = os.path.join(OUT, f'{name}.png')
    if os.path.exists(path):
        return None
    im = Image.new('RGBA', (480, 480), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    draw_fn(d, 240, 240, 130)
    out = _crop_pad_2x(im)
    out.save(path)
    return out.size


def main():
    rendered = []
    skipped = []
    for name, fn in picto_v19_hypo_with_cent.PICTOS.items():
        size = render_word(name, fn)
        if size is None:
            skipped.append(name)
        else:
            rendered.append((name, size))
    for name, size in rendered:
        print(f'rendered {name}.png {size}')
    for name in skipped:
        print(f'skipped (exists) {name}.png')
    print(f'{len(rendered)} rendered, {len(skipped)} skipped')


if __name__ == '__main__':
    main()
