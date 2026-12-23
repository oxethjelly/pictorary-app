#!/usr/bin/env python3
"""Contact sheet of the v16 counter- / endo- / eu- / hyper- pictograms
for the eye check.

Tiles all 52 word pictograms + the 4 prefix thumbnails on the app
navy, with the word name under each tile. One sheet of 56 tiles.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import picto_v16_counter_endo_eu_hyper
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, 'tools', 'contact-sheet-v16-counter-endo-eu-hyper')
os.makedirs(OUT, exist_ok=True)

NAVY = (13, 27, 62)
WHITE = (255, 255, 255)

names = sorted(picto_v16_counter_endo_eu_hyper.PICTOS)

try:
    font = ImageFont.truetype(
        '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 16)
except OSError:
    font = ImageFont.load_default()

COLS = 7
CELL = 230
LABEL_H = 34
rows = (len(names) + COLS - 1) // COLS
sheet = Image.new('RGB', (COLS * CELL, rows * (CELL + LABEL_H) + 10), NAVY)
d = ImageDraw.Draw(sheet)
for i, name in enumerate(names):
    r, c = divmod(i, COLS)
    x0, y0 = c * CELL, r * (CELL + LABEL_H)
    im = Image.open(os.path.join(BASE, 'assets', 'pictos', f'{name}.png'))
    im.thumbnail((CELL - 16, CELL - 16))
    sheet.paste(im, (x0 + (CELL - im.width) // 2,
                     y0 + (CELL - im.height) // 2), im)
    d.text((x0 + CELL // 2, y0 + CELL + 4), name, font=font, fill=WHITE,
           anchor='ma')
path = os.path.join(OUT, 'sheet-1.png')
sheet.save(path)
print('saved', path, sheet.size)
print('total pictograms:', len(names))
