#!/usr/bin/env python3
"""Contact sheet of the v1.4.0 -ful / -less pictograms for the eye check.

Tiles all 46 new pictograms (44 words + 2 thumbnails) on the app navy,
with the word name under each tile. Saved as sheet-ful-less.png in
tools/contact-sheet-v14/ (group 3's sheet-1.png already lives there).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import picto_v14_ful_less
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, 'tools', 'contact-sheet-v14')
os.makedirs(OUT, exist_ok=True)

NAVY = (13, 27, 62)
WHITE = (255, 255, 255)

NAMES = [
    'colorful', 'powerful', 'wonderful', 'peaceful', 'hopeful',
    'painful', 'joyful', 'thankful', 'playful', 'cheerful',
    'fearful', 'harmful', 'useful', 'successful', 'stressful',
    'thoughtful', 'forgetful', 'respectful', 'skillful',
    'helpful', 'careful', 'beautiful',
    'helpless', 'homeless', 'endless', 'harmless', 'hopeless',
    'fearless', 'wireless', 'cloudless', 'sleepless', 'worthless',
    'meaningless', 'speechless', 'breathless', 'countless',
    'painless', 'powerless', 'priceless', 'restless', 'spotless',
    'tasteless', 'careless', 'useless',
    'prefix-suf-ful', 'prefix-suf-less',
]
assert sorted(NAMES) == sorted(picto_v14_ful_less.PICTOS), \
    'name list must match PICTOS'

try:
    font = ImageFont.truetype(
        '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
except OSError:
    font = ImageFont.load_default()

COLS = 8
CELL = 200
LABEL_H = 34
rows = (len(NAMES) + COLS - 1) // COLS
sheet = Image.new('RGB', (COLS * CELL, rows * (CELL + LABEL_H) + 10), NAVY)
d = ImageDraw.Draw(sheet)
for i, name in enumerate(NAMES):
    r, c = divmod(i, COLS)
    x0, y0 = c * CELL, r * (CELL + LABEL_H)
    im = Image.open(os.path.join(BASE, 'assets', 'pictos', f'{name}.png'))
    im.thumbnail((CELL - 16, CELL - 16))
    sheet.paste(im, (x0 + (CELL - im.width) // 2,
                     y0 + (CELL - im.height) // 2), im)
    d.text((x0 + CELL // 2, y0 + CELL + 4), name, font=font, fill=WHITE,
           anchor='ma')
path = os.path.join(OUT, 'sheet-ful-less.png')
sheet.save(path)
print('saved', path, sheet.size)
print('total pictograms:', len(NAMES))
