#!/usr/bin/env python3
"""Render Pictorary suffix batch 1 group 4 pictograms (-en / -ness):
46 words + 2 suffix thumbnails from picto_v14_en_ness.py.

Word export pattern matches tools/render_v12.py (transparent 480px
canvas, S=130, crop to content bbox + 16px pad, resize 2x). Suffix
thumbnails: crop to bbox, pad to square, no upscale. Files that
already exist are skipped (none of these 48 should exist yet).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import picto_v14_en_ness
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
        return None  # never overwrite an existing PNG
    im = Image.new('RGBA', (480, 480), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    draw_fn(d, 240, 240, 130)
    out = _crop_pad_2x(im)
    out.save(path)
    return out.size


def render_prefix(name):
    path = os.path.join(OUT, f'{name}.png')
    if os.path.exists(path):
        return None
    im = Image.new('RGBA', (480, 480), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    picto_v14_en_ness.PICTOS[name](d, 240, 240, 130)
    bbox = im.getbbox()
    if bbox is None:
        raise RuntimeError(f'{name}: empty drawing')
    x0, y0, x1, y1 = bbox
    w, h = x1 - x0, y1 - y0
    side = max(w, h)
    ox = (side - w) // 2
    oy = (side - h) // 2
    out = Image.new('RGBA', (side, side), (0, 0, 0, 0))
    out.paste(im.crop((x0, y0, x1, y1)), (ox, oy))
    out.save(path)
    return out.size


if __name__ == '__main__':
    print('PICTOS in module:', len(picto_v14_en_ness.PICTOS))
    words = [n for n in picto_v14_en_ness.PICTOS
             if not n.startswith('prefix-')]
    prefixes = [n for n in picto_v14_en_ness.PICTOS
                if n.startswith('prefix-')]
    sizes = {}
    skipped = 0
    for name in sorted(words):
        r = render_word(name, picto_v14_en_ness.PICTOS[name])
        if r is None:
            skipped += 1
            print('  SKIPPED (exists):', name)
        else:
            sizes[name] = r
    for name in sorted(prefixes):
        r = render_prefix(name)
        if r is None:
            skipped += 1
            print('  SKIPPED (exists):', name)
        else:
            sizes[name] = r
    print('rendered:', len(sizes), 'new; skipped (existing):', skipped)
    for name in sorted(sizes):
        w, h = sizes[name]
        if w > 1200 or h > 1200:
            print('  LARGE:', name, sizes[name])
    print('done')
