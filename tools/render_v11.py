#!/usr/bin/env python3
"""Render Pictorary v1.1.0 pictograms (127 added words + prefix-a).

Same export pattern as tools/export_pictos.py (words: transparent
480px canvas, S=130, crop to content bbox + 16px pad, resize 2x) and
tools/export_prefix_pictos.py (prefix thumbnail: crop to bbox, pad to
square, no upscale).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import picto_v11
from PIL import Image, ImageDraw

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, 'assets', 'pictos')


def render_word(name):
    im = Image.new('RGBA', (480, 480), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    picto_v11.PICTOS[name](d, 240, 240, 130)
    bbox = im.getbbox()
    if bbox is None:
        raise RuntimeError(f'{name}: empty drawing')
    x0, y0, x1, y1 = bbox
    x0 = max(0, x0 - 16); y0 = max(0, y0 - 16)
    x1 = min(480, x1 + 16); y1 = min(480, y1 + 16)
    im = im.crop((x0, y0, x1, y1))
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    im.save(os.path.join(OUT, f'{name}.png'))
    return im.size


def render_prefix(name):
    im = Image.new('RGBA', (480, 480), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    picto_v11.PICTOS[name](d, 240, 240, 130)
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
    out.save(os.path.join(OUT, f'{name}.png'))
    return out.size


if __name__ == '__main__':
    print('PICTOS in module:', len(picto_v11.PICTOS))
    words = [n for n in picto_v11.PICTOS if not n.startswith('prefix-')]
    prefixes = [n for n in picto_v11.PICTOS if n.startswith('prefix-')]
    sizes = {}
    for name in sorted(words):
        sizes[name] = render_word(name)
    for name in sorted(prefixes):
        sizes[name] = render_prefix(name)
    print('rendered:', len(words), 'words +', len(prefixes), 'prefix')
    for name in sorted(sizes):
        w, h = sizes[name]
        if w > 1200 or h > 1200:
            print('  LARGE:', name, sizes[name])
    print('done')
