#!/usr/bin/env python3
"""Contact sheet of the v21 run2 pictograms for the eye check.

Tiles all pictograms in the module on the app
navy, with the word name under each tile.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import picto_v21_run2
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, 'tools', 'contact-sheet-v21-run2')
os.makedirs(OUT, exist_ok=True)

NAVY = (13, 27, 62)
WHITE = (255, 255, 255)

names = sorted(picto_v21_run2.PICTOS)

try:
    font = ImageFont.truetype(
        '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
except OSError:
    font = ImageFont.load_default()

COLS = 8
CELL = 200
LABEL_H = 34
rows = (len(names) + COLS - 1) // COLS
# split into sheets of at most 8 rows each (64 tiles per sheet)
PER_SHEET = COLS * 8
for si in range((len(names) + PER_SHEET - 1) // PER_SHEET):
    batch = names[si * PER_SHEET:(si + 1) * PER_SHEET]
    rows = (len(batch) + COLS - 1) // COLS
    sheet = Image.new('RGB', (COLS * CELL, rows * (CELL + LABEL_H) + 10),
                      NAVY)
    d = ImageDraw.Draw(sheet)
    for i, name in enumerate(batch):
        r, c = divmod(i, COLS)
        x0, y0 = c * CELL, r * (CELL + LABEL_H)
        im = Image.open(os.path.join(BASE, 'assets', 'pictos',
                                     f'{name}.png'))
        im.thumbnail((CELL - 16, CELL - 16))
        sheet.paste(im, (x0 + (CELL - im.width) // 2,
                         y0 + (CELL - im.height) // 2), im)
        d.text((x0 + CELL // 2, y0 + CELL + 4), name, font=font,
               fill=WHITE, anchor='ma')
    path = os.path.join(OUT, f'sheet-{si + 1}.png')
    sheet.save(path)
    print('saved', path, sheet.size)
print('total pictograms:', len(names))
