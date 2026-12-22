#!/usr/bin/env python3
"""Contact sheets of the v1.1.0 pictograms for the eye check.

Tiles every new word pictogram (127) + prefix-a on the app navy,
with the word name under each tile. Two sheets of ~64 tiles.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, 'tools', 'contact-sheet-v11')
os.makedirs(OUT, exist_ok=True)

NAVY = (13, 27, 62)
WHITE = (255, 255, 255)
GOLD = (255, 215, 0)
CREAM = (255, 248, 220)

data = json.load(open(os.path.join(BASE, 'data.json')))
names = []
for p in data['prefixes']:
    for w in p['words'][3:]:
        names.append(w['word'])
names.append('prefix-a')

try:
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
    font_small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 16)
except OSError:
    font = ImageFont.load_default()
    font_small = font

COLS = 8
CELL = 200
LABEL_H = 34
ROWS_PER_SHEET = 8

for sheet_idx in range(0, (len(names) + COLS * ROWS_PER_SHEET - 1) // (COLS * ROWS_PER_SHEET)):
    chunk = names[sheet_idx * COLS * ROWS_PER_SHEET:(sheet_idx + 1) * COLS * ROWS_PER_SHEET]
    rows = (len(chunk) + COLS - 1) // COLS
    sheet = Image.new('RGB', (COLS * CELL, rows * (CELL + LABEL_H) + 10), NAVY)
    d = ImageDraw.Draw(sheet)
    for i, name in enumerate(chunk):
        r, c = divmod(i, COLS)
        x0, y0 = c * CELL, r * (CELL + LABEL_H)
        im = Image.open(os.path.join(BASE, 'assets', 'pictos', f'{name}.png'))
        im.thumbnail((CELL - 16, CELL - 16))
        sheet.paste(im, (x0 + (CELL - im.width) // 2, y0 + (CELL - im.height) // 2), im)
        d.text((x0 + CELL // 2, y0 + CELL + 4), name, font=font, fill=WHITE, anchor='ma')
    path = os.path.join(OUT, f'sheet-{sheet_idx + 1}.png')
    sheet.save(path)
    print('saved', path, sheet.size)
print('total pictograms:', len(names))
