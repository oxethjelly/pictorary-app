#!/usr/bin/env python3
"""Pictograms for Pictorary v1.1.0 added words + the a- prefix thumbnail.

Style: same flat pictogram style as the video pipeline
(grade3_prefix_v3_picto.py): faceless flat illustration, limited palette
(gold / white / sky / red / green / orange on navy), no busy background.
Reuses that module's primitives (P.*) plus small local helpers.

Each fn(d, cx, cy, s): draws one meaning-picture centred at (cx, cy).
s is the half-width unit; the picture spans roughly cx +/- 1.6*s.
Text inside pictures is numbers / unit symbols only (same rule as the
video pictograms).

Render: tools/render_v11.py (transparent canvas, cropped, like
tools/export_pictos.py for words and tools/export_prefix_pictos.py
for the prefix thumbnail).
"""
import math
import os
import sys

sys.path.insert(0, os.path.expanduser('~/workspace/goals/youtube/work'))
import grade3_prefix_v3_picto as P
from PIL import Image, ImageDraw

NAVY = P.NAVY
GOLD = P.GOLD
SKY = P.SKY
WHITE = P.WHITE
CREAM = P.CREAM
RED = P.RED
ORANGE = P.ORANGE
GREEN = P.GREEN

arrow_down = P.arrow_down
arrow_up = P.arrow_up
arrow_right = P.arrow_right
stairs_down = P.stairs_down
stairs_up = P.stairs_up
figure = P.figure
flag = P.flag
moon = P.moon
sun = P.sun
heart = P.heart
globe = P.globe
buildings = P.buildings
net_grid = P.net_grid
tv = P.tv
speech = P.speech
calendar = P.calendar
ruler = P.ruler
fish = P.fish
train = P.train
pencil = P.pencil
sprout = P.sprout
bulb = P.bulb
eye = P.eye
bag = P.bag
phone = P.phone
photo = P.photo
house = P.house
clipboard = P.clipboard


def txt(d, cx, cy, t, size, color=GOLD):
    d.text((cx, cy), t, font=P.B.font(int(size), True), fill=color,
           anchor='mm')


def arrow_left(d, x0, x1, cy, color=GOLD, w=8):
    d.line([(x0, cy), (x1, cy)], fill=color, width=w)
    d.polygon([(x0 + 16, cy - 18), (x0 + 16, cy + 18), (x0 - 16, cy)],
              fill=color)


def arrow_both(d, x0, x1, cy, color=GOLD, w=8):
    d.line([(x0, cy), (x1, cy)], fill=color, width=w)
    d.polygon([(x0 + 16, cy - 18), (x0 + 16, cy + 18), (x0 - 16, cy)],
              fill=color)
    d.polygon([(x1 - 16, cy - 18), (x1 - 16, cy + 18), (x1 + 16, cy)],
              fill=color)


def star(d, cx, cy, r, color=GOLD):
    P._star(d, cx, cy, r, color)


def coin(d, cx, cy, r, color=GOLD):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    d.ellipse([cx - 0.6 * r, cy - 0.6 * r, cx + 0.6 * r, cy + 0.6 * r],
              outline=NAVY, width=5)


def waves(d, cx, cy, s, color=SKY, n=3, w=6):
    for i in range(n):
        y = cy + (i - 1) * 0.35 * s
        pts = []
        for k in range(25):
            x = cx - 1.1 * s + k * (2.2 * s / 24)
            pts.append((x, y + 0.08 * s * math.sin(k * math.pi * 2 / 6)))
        d.line(pts, fill=color, width=w, joint='curve')


def wind_lines(d, cx, cy, s, direction=1, color=WHITE):
    """Three wavy horizontal strokes; `direction` flips the wave phase."""
    for i, dy in enumerate((-0.5, 0.0, 0.5)):
        pts = []
        for k in range(21):
            t = k / 20
            x = cx - 1.0 * s + t * 2.0 * s
            y = cy + dy * s + 0.12 * s * math.sin(t * math.pi * 2) * direction
            pts.append((x, y))
        d.line(pts, fill=color, width=6, joint='curve')


def cloud(d, cx, cy, s, color=WHITE):
    d.ellipse([cx - 1.0 * s, cy - 0.2 * s, cx - 0.1 * s, cy + 0.5 * s],
              fill=color)
    d.ellipse([cx - 0.5 * s, cy - 0.6 * s, cx + 0.5 * s, cy + 0.4 * s],
              fill=color)
    d.ellipse([cx + 0.1 * s, cy - 0.2 * s, cx + 1.0 * s, cy + 0.5 * s],
              fill=color)
    d.rectangle([cx - 1.0 * s, cy + 0.15 * s, cx + 1.0 * s, cy + 0.5 * s],
                fill=color)


def road_h(d, cx, cy, s, color=WHITE):
    d.rectangle([cx - 1.4 * s, cy - 0.28 * s, cx + 1.4 * s, cy + 0.28 * s],
                fill=color)
    for i in range(5):
        x = cx - 1.1 * s + i * 0.55 * s
        d.rectangle([x, cy - 0.04 * s, x + 0.3 * s, cy + 0.04 * s],
                    fill=GOLD)


def road_v(d, cx, cy, s, color=WHITE):
    d.rectangle([cx - 0.28 * s, cy - 1.4 * s, cx + 0.28 * s, cy + 1.4 * s],
                fill=color)
    for i in range(5):
        y = cy - 1.1 * s + i * 0.55 * s
        d.rectangle([cx - 0.04 * s, y, cx + 0.04 * s, y + 0.3 * s],
                    fill=GOLD)


def boat(d, cx, cy, s, color=WHITE):
    d.polygon([(cx - 0.8 * s, cy + 0.2 * s), (cx + 0.8 * s, cy + 0.2 * s),
               (cx + 0.5 * s, cy + 0.7 * s), (cx - 0.5 * s, cy + 0.7 * s)],
              fill=color)
    d.line([(cx, cy + 0.2 * s), (cx, cy - 0.9 * s)], fill=color, width=6)
    d.polygon([(cx, cy - 0.9 * s), (cx, cy - 0.1 * s),
               (cx + 0.7 * s, cy - 0.1 * s)], fill=GOLD)


def tree(d, cx, cy, s, color=GREEN):
    d.rectangle([cx - 0.12 * s, cy + 0.1 * s, cx + 0.12 * s, cy + 0.9 * s],
                fill=ORANGE)
    d.ellipse([cx - 0.7 * s, cy - 0.9 * s, cx + 0.7 * s, cy + 0.3 * s],
              fill=color)
    d.ellipse([cx - 0.45 * s, cy - 1.1 * s, cx + 0.45 * s, cy - 0.2 * s],
              fill=color)


def dog(d, cx, cy, s, color=WHITE):
    d.ellipse([cx - 0.8 * s, cy - 0.1 * s, cx + 0.5 * s, cy + 0.5 * s],
              fill=color)
    d.ellipse([cx + 0.3 * s, cy - 0.55 * s, cx + 0.9 * s, cy + 0.05 * s],
              fill=color)
    d.polygon([(cx + 0.4 * s, cy - 0.55 * s), (cx + 0.55 * s, cy - 0.55 * s),
               (cx + 0.45 * s, cy - 0.2 * s)], fill=color)
    d.polygon([(cx - 0.8 * s, cy - 0.1 * s), (cx - 1.15 * s, cy - 0.5 * s),
               (cx - 0.95 * s, cy + 0.05 * s)], fill=color)
    for dx in (-0.6, -0.2, 0.2):
        d.rectangle([cx + dx * s, cy + 0.4 * s, cx + (dx + 0.12) * s,
                     cy + 0.85 * s], fill=color)


def plane(d, cx, cy, s, color=WHITE):
    d.ellipse([cx - 1.0 * s, cy - 0.25 * s, cx + 1.0 * s, cy + 0.25 * s],
              fill=color)
    d.polygon([(cx - 0.2 * s, cy - 0.2 * s), (cx + 0.3 * s, cy - 0.2 * s),
               (cx + 0.1 * s, cy - 0.8 * s), (cx - 0.4 * s, cy - 0.8 * s)],
              fill=color)
    d.polygon([(cx - 0.2 * s, cy + 0.2 * s), (cx + 0.2 * s, cy + 0.2 * s),
               (cx, cy + 0.7 * s)], fill=color)


def shield(d, cx, cy, s, color=WHITE):
    d.polygon([(cx - 0.8 * s, cy - 0.8 * s), (cx + 0.8 * s, cy - 0.8 * s),
               (cx + 0.8 * s, cy + 0.1 * s), (cx, cy + 0.95 * s),
               (cx - 0.8 * s, cy + 0.1 * s)], outline=color, width=8)
    d.polygon([(cx - 0.55 * s, cy - 0.55 * s), (cx + 0.55 * s, cy - 0.55 * s),
               (cx + 0.55 * s, cy + 0.05 * s), (cx, cy + 0.65 * s),
               (cx - 0.55 * s, cy + 0.05 * s)], fill=GOLD)


def check(d, cx, cy, s, color=GREEN):
    d.line([(cx - 0.8 * s, cy), (cx - 0.2 * s, cy + 0.6 * s),
            (cx + 0.9 * s, cy - 0.7 * s)], fill=color, width=14,
           joint='curve')


def music_note(d, cx, cy, s, color=GOLD):
    d.ellipse([cx - 0.35 * s, cy + 0.3 * s, cx + 0.15 * s, cy + 0.8 * s],
              fill=color)
    d.line([(cx + 0.15 * s, cy + 0.5 * s), (cx + 0.15 * s, cy - 0.8 * s)],
           fill=color, width=7)
    d.polygon([(cx + 0.15 * s, cy - 0.8 * s), (cx + 0.85 * s, cy - 0.5 * s),
               (cx + 0.15 * s, cy - 0.3 * s)], fill=color)


def book(d, cx, cy, s, color=WHITE):
    d.polygon([(cx - 1.0 * s, cy - 0.5 * s), (cx, cy - 0.2 * s),
               (cx, cy + 0.6 * s), (cx - 1.0 * s, cy + 0.3 * s)],
              outline=color, width=6)
    d.polygon([(cx, cy - 0.2 * s), (cx + 1.0 * s, cy - 0.5 * s),
               (cx + 1.0 * s, cy + 0.3 * s), (cx, cy + 0.6 * s)],
              outline=color, width=6)
    d.line([(cx, cy - 0.2 * s), (cx, cy + 0.6 * s)], fill=color, width=5)


def target(d, cx, cy, s):
    for r, c in ((0.85, WHITE), (0.6, RED), (0.35, WHITE)):
        d.ellipse([cx - r * s, cy - r * s, cx + r * s, cy + r * s], fill=c)
    d.ellipse([cx - 0.12 * s, cy - 0.12 * s, cx + 0.12 * s, cy + 0.12 * s],
              fill=GOLD)


def box(d, cx, cy, s, color=WHITE):
    d.rectangle([cx - 0.7 * s, cy - 0.3 * s, cx + 0.7 * s, cy + 0.7 * s],
                outline=color, width=7)
    d.line([(cx - 0.7 * s, cy - 0.3 * s), (cx, cy - 0.7 * s),
            (cx + 0.7 * s, cy - 0.3 * s)], fill=color, width=7)


def sign_board(d, cx, cy, s, color=WHITE):
    d.rectangle([cx - 0.9 * s, cy - 0.8 * s, cx + 0.9 * s, cy + 0.1 * s],
                outline=color, width=6)
    d.line([(cx, cy + 0.1 * s), (cx, cy + 0.95 * s)], fill=color, width=7)


def clock(d, cx, cy, r, color=WHITE):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=7)
    d.line([(cx, cy), (cx, cy - 0.55 * r)], fill=GOLD, width=7)
    d.line([(cx, cy), (cx + 0.45 * r, cy + 0.2 * r)], fill=GOLD, width=7)


def key(d, cx, cy, s, color=GOLD):
    d.ellipse([cx - 0.5 * s, cy - 0.5 * s, cx + 0.1 * s, cy + 0.1 * s],
              outline=color, width=7)
    d.line([(cx - 0.05 * s, cy - 0.05 * s), (cx + 0.9 * s, cy + 0.7 * s)],
           fill=color, width=7)
    d.line([(cx + 0.55 * s, cy + 0.35 * s), (cx + 0.75 * s, cy + 0.15 * s)],
           fill=color, width=6)
    d.line([(cx + 0.7 * s, cy + 0.5 * s), (cx + 0.9 * s, cy + 0.3 * s)],
           fill=color, width=6)


def trophy(d, cx, cy, s, color=GOLD):
    d.polygon([(cx - 0.6 * s, cy - 0.7 * s), (cx + 0.6 * s, cy - 0.7 * s),
               (cx + 0.35 * s, cy + 0.1 * s), (cx - 0.35 * s, cy + 0.1 * s)],
              fill=color)
    d.arc([cx - 0.95 * s, cy - 0.7 * s, cx - 0.3 * s, cy - 0.1 * s],
          start=90, end=270, fill=color, width=6)
    d.arc([cx + 0.3 * s, cy - 0.7 * s, cx + 0.95 * s, cy - 0.1 * s],
          start=270, end=90, fill=color, width=6)
    d.line([(cx, cy + 0.1 * s), (cx, cy + 0.55 * s)], fill=color, width=7)
    d.rectangle([cx - 0.4 * s, cy + 0.55 * s, cx + 0.4 * s, cy + 0.75 * s],
                fill=color)


def megaphone(d, cx, cy, s, color=GOLD):
    d.polygon([(cx - 0.9 * s, cy - 0.3 * s), (cx + 0.3 * s, cy - 0.7 * s),
               (cx + 0.3 * s, cy + 0.7 * s), (cx - 0.9 * s, cy + 0.3 * s)],
              fill=color)
    d.rectangle([cx - 1.15 * s, cy - 0.25 * s, cx - 0.85 * s, cy + 0.25 * s],
                fill=WHITE)


# ---------------------------------------------------------------- inter-
def _w_interact(d, cx, cy, s):
    figure(d, cx - 0.95 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    figure(d, cx + 0.95 * s, cy + 0.1 * s, 0.75 * s, SKY)
    arrow_both(d, cx - 0.35 * s, cx + 0.35 * s, cy - 0.5 * s, GOLD)


def _w_interrupt(d, cx, cy, s):
    speech(d, cx, cy - 0.15 * s, 1.15 * s)
    d.line([(cx - 1.0 * s, cy + 0.75 * s), (cx + 1.0 * s, cy - 0.95 * s)],
           fill=GOLD, width=11)


def _w_interval(d, cx, cy, s):
    d.rectangle([cx - 1.15 * s, cy - 0.8 * s, cx - 0.85 * s, cy + 0.8 * s],
                fill=WHITE)
    d.rectangle([cx + 0.85 * s, cy - 0.8 * s, cx + 1.15 * s, cy + 0.8 * s],
                fill=WHITE)
    arrow_both(d, cx - 0.7 * s, cx + 0.7 * s, cy, GOLD)


def _w_intersection(d, cx, cy, s):
    road_h(d, cx, cy, 0.9 * s)
    road_v(d, cx, cy, 0.9 * s)


def _w_interface(d, cx, cy, s):
    phone(d, cx, cy, 1.05 * s)
    d.ellipse([cx - 0.18 * s, cy - 0.18 * s, cx + 0.18 * s, cy + 0.18 * s],
              fill=GOLD)


def _w_intersect(d, cx, cy, s):
    d.line([(cx - 1.1 * s, cy - 0.8 * s), (cx + 1.1 * s, cy + 0.8 * s)],
           fill=WHITE, width=12)
    d.line([(cx - 1.1 * s, cy + 0.8 * s), (cx + 1.1 * s, cy - 0.8 * s)],
           fill=SKY, width=12)
    d.ellipse([cx - 0.2 * s, cy - 0.2 * s, cx + 0.2 * s, cy + 0.2 * s],
              fill=GOLD)


def _w_intermission(d, cx, cy, s):
    d.polygon([(cx - 1.3 * s, cy - 0.9 * s), (cx - 0.5 * s, cy - 0.9 * s),
               (cx - 0.7 * s, cy + 0.9 * s), (cx - 1.3 * s, cy + 0.9 * s)],
              fill=RED)
    d.polygon([(cx + 0.5 * s, cy - 0.9 * s), (cx + 1.3 * s, cy - 0.9 * s),
               (cx + 1.3 * s, cy + 0.9 * s), (cx + 0.7 * s, cy + 0.9 * s)],
              fill=RED)
    d.rectangle([cx - 0.3 * s, cy - 0.5 * s, cx - 0.05 * s, cy + 0.5 * s],
                fill=GOLD)
    d.rectangle([cx + 0.05 * s, cy - 0.5 * s, cx + 0.3 * s, cy + 0.5 * s],
                fill=GOLD)


def _w_intercity(d, cx, cy, s):
    buildings(d, cx - 0.85 * s, cy + 0.1 * s, 0.55 * s)
    buildings(d, cx + 0.85 * s, cy + 0.1 * s, 0.55 * s)
    arrow_right(d, cx - 0.25 * s, cx + 0.25 * s, cy - 0.6 * s, GOLD)


def _w_interstate(d, cx, cy, s):
    road_h(d, cx, cy + 0.3 * s, 0.9 * s)
    flag(d, cx - 0.9 * s, cy - 0.55 * s, 0.5 * s, WHITE)
    flag(d, cx + 0.9 * s, cy - 0.55 * s, 0.5 * s, GOLD)


def _w_intercontinental(d, cx, cy, s):
    globe(d, cx, cy + 0.15 * s, 0.75 * s)
    d.arc([cx - 1.2 * s, cy - 1.3 * s, cx + 1.2 * s, cy + 0.3 * s],
          start=200, end=340, fill=GOLD, width=7)
    d.polygon([(cx + 1.05 * s, cy - 0.75 * s), (cx + 1.3 * s, cy - 0.55 * s),
               (cx + 0.95 * s, cy - 0.45 * s)], fill=GOLD)


def _w_intergalactic(d, cx, cy, s):
    d.ellipse([cx - 0.6 * s, cy - 0.6 * s, cx + 0.6 * s, cy + 0.6 * s],
              outline=SKY, width=7)
    d.ellipse([cx - 1.1 * s, cy - 0.15 * s, cx + 1.1 * s, cy + 0.15 * s],
              outline=GOLD, width=6)
    star(d, cx - 1.15 * s, cy - 0.75 * s, 0.22 * s)
    star(d, cx + 1.15 * s, cy + 0.6 * s, 0.18 * s)
    star(d, cx + 0.9 * s, cy - 0.9 * s, 0.14 * s)


def _w_interlude(d, cx, cy, s):
    music_note(d, cx - 0.45 * s, cy, 0.9 * s)
    d.rectangle([cx + 0.55 * s, cy - 0.5 * s, cx + 0.8 * s, cy + 0.5 * s],
                fill=WHITE)
    d.rectangle([cx + 0.95 * s, cy - 0.5 * s, cx + 1.2 * s, cy + 0.5 * s],
                fill=WHITE)


def _w_interlock(d, cx, cy, s):
    d.ellipse([cx - 0.9 * s, cy - 0.55 * s, cx + 0.2 * s, cy + 0.55 * s],
              outline=WHITE, width=9)
    d.ellipse([cx - 0.2 * s, cy - 0.55 * s, cx + 0.9 * s, cy + 0.55 * s],
              outline=GOLD, width=9)


def _w_interweave(d, cx, cy, s):
    for i, y in enumerate((-0.6, 0.0, 0.6)):
        d.rectangle([cx - 1.1 * s, cy + y * s - 0.1 * s,
                     cx + 1.1 * s, cy + y * s + 0.1 * s], fill=WHITE)
    for i, x in enumerate((-0.6, 0.0, 0.6)):
        d.rectangle([cx + x * s - 0.1 * s, cy - 1.0 * s,
                     cx + x * s + 0.1 * s, cy + 1.0 * s], fill=GOLD)


def _w_interoffice(d, cx, cy, s):
    buildings(d, cx - 0.85 * s, cy + 0.1 * s, 0.55 * s)
    buildings(d, cx + 0.85 * s, cy + 0.1 * s, 0.55 * s)
    arrow_both(d, cx - 0.25 * s, cx + 0.25 * s, cy - 0.6 * s, GOLD)


def _w_interbank(d, cx, cy, s):
    for dx in (-0.85, 0.85):
        d.polygon([(cx + dx * s - 0.55 * s, cy - 0.3 * s),
                   (cx + dx * s, cy - 0.8 * s),
                   (cx + dx * s + 0.55 * s, cy - 0.3 * s)], fill=WHITE)
        for col in (-0.35, 0.0, 0.35):
            d.rectangle([cx + (dx + col) * s - 0.06 * s, cy - 0.3 * s,
                         cx + (dx + col) * s + 0.06 * s, cy + 0.6 * s],
                        fill=WHITE)
        d.rectangle([cx + dx * s - 0.55 * s, cy + 0.6 * s,
                     cx + dx * s + 0.55 * s, cy + 0.75 * s], fill=WHITE)
    coin(d, cx, cy - 0.55 * s, 0.3 * s)


def _w_interracial(d, cx, cy, s):
    figure(d, cx - 0.85 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    figure(d, cx + 0.85 * s, cy + 0.1 * s, 0.75 * s, SKY)
    heart(d, cx, cy - 0.65 * s, 0.4 * s)


def _w_interchange(d, cx, cy, s):
    road_h(d, cx, cy + 0.45 * s, 0.9 * s)
    d.arc([cx - 0.9 * s, cy - 1.0 * s, cx + 0.9 * s, cy + 0.6 * s],
          start=180, end=360, fill=GOLD, width=10)
    arrow_right(d, cx - 0.6 * s, cx + 0.6 * s, cy - 0.85 * s, GOLD, w=7)


def _w_interconnect(d, cx, cy, s):
    net_grid(d, cx, cy, 1.0 * s)


def _w_intertwine(d, cx, cy, s):
    pts1, pts2 = [], []
    for k in range(33):
        x = cx - 1.1 * s + k * (2.2 * s / 32)
        pts1.append((x, cy + 0.55 * s * math.sin(k * math.pi * 2 / 8)))
        pts2.append((x, cy - 0.55 * s * math.sin(k * math.pi * 2 / 8)))
    d.line(pts1, fill=GREEN, width=8, joint='curve')
    d.line(pts2, fill=GOLD, width=8, joint='curve')

# ---------------------------------------------------------------- down-
def _w_downhill(d, cx, cy, s):
    d.polygon([(cx - 1.3 * s, cy - 0.7 * s), (cx + 1.3 * s, cy + 0.7 * s),
               (cx + 1.3 * s, cy + 0.9 * s), (cx - 1.3 * s, cy + 0.9 * s)],
              fill=GREEN)
    d.polygon([(cx - 1.3 * s, cy - 0.7 * s), (cx + 1.3 * s, cy + 0.7 * s),
               (cx + 1.3 * s, cy + 0.9 * s), (cx - 1.3 * s, cy + 0.9 * s)],
              outline=WHITE, width=4)
    arrow_down(d, cx + 0.6 * s, cy - 0.9 * s, cy + 0.1 * s, GOLD)


def _w_downpour(d, cx, cy, s):
    cloud(d, cx, cy - 0.45 * s, 0.8 * s)
    for i, x in enumerate((-0.7, -0.25, 0.2, 0.65)):
        d.line([(cx + x * s, cy + 0.15 * s), (cx + x * s, cy + 0.75 * s)],
               fill=SKY, width=7)


def _w_downward(d, cx, cy, s):
    arrow_down(d, cx, cy - 1.0 * s, cy + 1.0 * s, GOLD, w=14)


def _w_downgrade(d, cx, cy, s):
    for i, h in enumerate((0.9, 0.6, 0.3)):
        x = cx - 0.9 * s + i * 0.7 * s
        d.rectangle([x, cy + 0.6 * s - h * s, x + 0.45 * s, cy + 0.6 * s],
                    fill=WHITE if i == 0 else SKY if i == 1 else GOLD)
    arrow_down(d, cx + 0.85 * s, cy - 0.9 * s, cy + 0.1 * s, GOLD)


def _w_downcast(d, cx, cy, s):
    figure(d, cx, cy + 0.1 * s, 0.8 * s, WHITE)
    arrow_down(d, cx, cy - 1.05 * s, cy - 0.6 * s, GOLD)


def _w_downsize(d, cx, cy, s):
    box(d, cx - 0.55 * s, cy - 0.2 * s, 0.7 * s)
    box(d, cx + 0.8 * s, cy + 0.35 * s, 0.35 * s, GOLD)
    arrow_down(d, cx + 0.15 * s, cy - 0.95 * s, cy - 0.45 * s, GOLD, w=7)


def _w_downside(d, cx, cy, s):
    d.ellipse([cx - 0.8 * s, cy - 0.8 * s, cx + 0.8 * s, cy + 0.8 * s],
              outline=WHITE, width=8)
    d.line([(cx - 0.45 * s, cy), (cx + 0.45 * s, cy)], fill=WHITE, width=9)
    arrow_down(d, cx, cy - 1.1 * s, cy - 0.95 * s, GOLD, w=7)


def _w_downstream(d, cx, cy, s):
    waves(d, cx, cy + 0.35 * s, 0.85 * s)
    arrow_down(d, cx, cy - 1.0 * s, cy - 0.3 * s, GOLD)


def _w_downwind(d, cx, cy, s):
    wind_lines(d, cx, cy - 0.25 * s, 0.9 * s, direction=-1)
    arrow_down(d, cx + 0.8 * s, cy - 0.9 * s, cy + 0.6 * s, GOLD)


def _w_downhearted(d, cx, cy, s):
    heart(d, cx, cy - 0.15 * s, 0.85 * s)
    arrow_down(d, cx + 0.85 * s, cy - 0.9 * s, cy + 0.5 * s, GOLD)


def _w_downplay(d, cx, cy, s):
    star(d, cx, cy - 0.1 * s, 0.75 * s)
    arrow_down(d, cx, cy - 1.05 * s, cy - 0.75 * s, GOLD, w=7)


def _w_downfield(d, cx, cy, s):
    d.rectangle([cx - 1.3 * s, cy - 0.5 * s, cx + 1.3 * s, cy + 0.7 * s],
                fill=GREEN)
    for x in (-0.7, 0.0, 0.7):
        d.line([(cx + x * s, cy - 0.5 * s), (cx + x * s, cy + 0.7 * s)],
               fill=WHITE, width=5)
    arrow_right(d, cx - 1.0 * s, cx + 1.0 * s, cy + 0.1 * s, GOLD)


def _w_downrange(d, cx, cy, s):
    target(d, cx - 0.35 * s, cy, 0.7 * s)
    arrow_right(d, cx + 0.55 * s, cx + 1.3 * s, cy, GOLD)


def _w_downburst(d, cx, cy, s):
    cloud(d, cx, cy - 0.6 * s, 0.75 * s)
    for dx in (-0.6, 0.0, 0.6):
        x0 = cx + dx * s
        x1 = cx + dx * 1.6 * s
        d.line([(x0, cy - 0.1 * s), (x1, cy + 0.9 * s)], fill=GOLD, width=8)


def _w_downer(d, cx, cy, s):
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    cloud(d, cx + 0.7 * s, cy - 0.7 * s, 0.45 * s, SKY)
    d.line([(cx + 0.7 * s, cy - 0.25 * s), (cx + 0.7 * s, cy + 0.1 * s)],
           fill=SKY, width=6)


def _w_downspout(d, cx, cy, s):
    house(d, cx - 0.4 * s, cy + 0.1 * s, 0.8 * s)
    d.rectangle([cx + 0.75 * s, cy - 0.6 * s, cx + 0.95 * s, cy + 0.9 * s],
                fill=GOLD)
    for i in range(2):
        d.line([(cx + 0.85 * s, cy + 0.95 * s + i * 0.25 * s),
                (cx + 0.85 * s, cy + 1.15 * s + i * 0.25 * s)],
               fill=SKY, width=6)


def _w_downdraft(d, cx, cy, s):
    d.rectangle([cx - 0.9 * s, cy - 0.2 * s, cx + 0.9 * s, cy + 0.9 * s],
                fill=WHITE)
    d.rectangle([cx - 0.5 * s, cy - 0.8 * s, cx + 0.1 * s, cy - 0.2 * s],
                fill=WHITE)
    arrow_down(d, cx - 0.2 * s, cy - 1.0 * s, cy - 0.85 * s, GOLD, w=7)
    d.arc([cx + 0.3 * s, cy - 0.5 * s, cx + 1.1 * s, cy + 0.3 * s],
          start=90, end=270, fill=SKY, width=6)


# ---------------------------------------------------------------- a-
def _w_afloat(d, cx, cy, s):
    boat(d, cx, cy - 0.3 * s, 0.85 * s)
    waves(d, cx, cy + 0.55 * s, 0.95 * s)


def _w_ablaze(d, cx, cy, s):
    d.polygon([(cx, cy - 0.9 * s), (cx + 0.6 * s, cy - 0.1 * s),
               (cx + 0.75 * s, cy + 0.4 * s), (cx + 0.3 * s, cy + 0.7 * s),
               (cx - 0.3 * s, cy + 0.7 * s), (cx - 0.75 * s, cy + 0.4 * s),
               (cx - 0.6 * s, cy - 0.1 * s)], fill=ORANGE)
    d.polygon([(cx, cy - 0.4 * s), (cx + 0.35 * s, cy + 0.1 * s),
               (cx + 0.15 * s, cy + 0.55 * s), (cx - 0.15 * s, cy + 0.55 * s),
               (cx - 0.35 * s, cy + 0.1 * s)], fill=GOLD)


def _w_aglow(d, cx, cy, s):
    sun(d, cx, cy - 0.1 * s, 0.55 * s)
    for ang in (-60, -30, 0, 30, 60):
        a = math.radians(ang)
        x0 = cx + math.sin(a) * 0.85 * s
        y0 = cy - 0.1 * s - math.cos(a) * 0.85 * s
        x1 = cx + math.sin(a) * 1.2 * s
        y1 = cy - 0.1 * s - math.cos(a) * 1.2 * s
        d.line([(x0, y0), (x1, y1)], fill=GOLD, width=7)
    d.line([(cx - 1.2 * s, cy + 0.6 * s), (cx + 1.2 * s, cy + 0.6 * s)],
           fill=WHITE, width=6)


def _w_ashamed(d, cx, cy, s):
    figure(d, cx, cy + 0.05 * s, 0.85 * s, WHITE)
    # blush dots on the cheeks: figure head centre is (cx, cy - 0.45*s)
    for dx in (-0.14, 0.14):
        d.ellipse([cx + (dx - 0.07) * s, cy - 0.52 * s,
                   cx + (dx + 0.07) * s, cy - 0.38 * s], fill=RED)


def _w_afraid(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    d.ellipse([cx + 0.6 * s, cy - 0.6 * s, cx + 0.9 * s, cy - 0.3 * s],
              fill=WHITE)
    for i, dx in enumerate((-0.25, -0.05, 0.15)):
        d.line([(cx + 0.75 * s + dx * s, cy - 0.3 * s),
                (cx + 0.75 * s + dx * s, cy - 0.05 * s)], fill=WHITE,
               width=4)
    d.line([(cx - 0.9 * s, cy - 0.9 * s), (cx - 0.7 * s, cy - 0.6 * s),
            (cx - 0.9 * s, cy - 0.3 * s), (cx - 0.7 * s, cy),
            (cx - 0.9 * s, cy + 0.3 * s)], fill=GOLD, width=6,
           joint='curve')


def _w_alone(d, cx, cy, s):
    figure(d, cx, cy + 0.1 * s, 0.85 * s, WHITE)
    moon(d, cx + 0.95 * s, cy - 0.7 * s, 0.4 * s)


def _w_alike(d, cx, cy, s):
    figure(d, cx - 0.7 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    figure(d, cx + 0.7 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    txt(d, cx, cy - 0.75 * s, '=', 0.55 * s)


def _w_aloud(d, cx, cy, s):
    figure(d, cx - 0.55 * s, cy + 0.15 * s, 0.75 * s, WHITE)
    speech(d, cx + 0.6 * s, cy - 0.35 * s, 0.6 * s)
    for r in (0.3, 0.55):
        d.arc([cx + 0.6 * s - r * s, cy - 0.35 * s - r * s,
               cx + 0.6 * s + r * s, cy - 0.35 * s + r * s],
              start=300, end=60, fill=GOLD, width=5)


def _w_ashore(d, cx, cy, s):
    waves(d, cx - 0.7 * s, cy + 0.5 * s, 0.5 * s)
    d.rectangle([cx - 0.1 * s, cy + 0.2 * s, cx + 1.3 * s, cy + 0.9 * s],
                fill=GOLD)
    boat(d, cx + 0.6 * s, cy - 0.35 * s, 0.55 * s)


def _w_abroad(d, cx, cy, s):
    globe(d, cx - 0.3 * s, cy + 0.1 * s, 0.75 * s)
    plane(d, cx + 0.75 * s, cy - 0.55 * s, 0.5 * s)
    d.arc([cx - 0.9 * s, cy - 1.1 * s, cx + 1.3 * s, cy + 0.5 * s],
          start=200, end=340, fill=GOLD, width=6)


def _w_aboard(d, cx, cy, s):
    boat(d, cx, cy + 0.25 * s, 0.95 * s)
    figure(d, cx, cy - 0.35 * s, 0.55 * s, GOLD)
    arrow_up(d, cx + 1.0 * s, cy + 0.7 * s, cy - 0.3 * s, GOLD, w=7)


def _w_ahead(d, cx, cy, s):
    figure(d, cx - 0.75 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    arrow_right(d, cx - 0.15 * s, cx + 1.2 * s, cy - 0.2 * s, GOLD)


def _w_aside(d, cx, cy, s):
    figure(d, cx - 0.6 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    box(d, cx + 0.65 * s, cy + 0.2 * s, 0.55 * s, GOLD)
    arrow_right(d, cx + 0.0 * s, cx + 0.35 * s, cy - 0.5 * s, GOLD, w=6)


def _w_apart(d, cx, cy, s):
    figure(d, cx - 0.95 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    figure(d, cx + 0.95 * s, cy + 0.1 * s, 0.7 * s, SKY)
    arrow_both(d, cx - 0.4 * s, cx + 0.4 * s, cy - 0.6 * s, GOLD, w=6)


def _w_adrift(d, cx, cy, s):
    boat(d, cx - 0.2 * s, cy - 0.2 * s, 0.8 * s)
    waves(d, cx, cy + 0.5 * s, 0.95 * s)
    arrow_right(d, cx + 0.35 * s, cx + 1.2 * s, cy - 0.6 * s, GOLD, w=6)


def _w_afoot(d, cx, cy, s):
    for i, (dx, dy) in enumerate(((-0.3, -0.5), (0.3, 0.0), (-0.3, 0.5))):
        d.ellipse([cx + (dx - 0.22) * s, cy + (dy - 0.35) * s,
                   cx + (dx + 0.22) * s, cy + (dy + 0.35) * s], fill=GOLD)
    d.line([(cx - 0.8 * s, cy - 0.9 * s), (cx - 0.8 * s, cy + 0.9 * s)],
           fill=WHITE, width=4)
    d.line([(cx + 0.8 * s, cy - 0.9 * s), (cx + 0.8 * s, cy + 0.9 * s)],
           fill=WHITE, width=4)


def _w_aright(d, cx, cy, s):
    check(d, cx, cy, 1.0 * s)


def _w_astir(d, cx, cy, s):
    buildings(d, cx - 0.5 * s, cy + 0.25 * s, 0.6 * s)
    sun(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s)
    for dx in (-0.9, -0.3, 0.3, 0.9):
        d.line([(cx + dx * s, cy + 0.75 * s), (cx + dx * s, cy + 0.95 * s)],
               fill=GOLD, width=5)


def _w_atilt(d, cx, cy, s):
    d.polygon([(cx - 0.9 * s, cy + 0.35 * s), (cx + 0.9 * s, cy - 0.15 * s),
               (cx + 0.95 * s, cy + 0.05 * s), (cx - 0.85 * s, cy + 0.55 * s)],
              fill=GOLD)
    d.rectangle([cx - 0.45 * s, cy - 0.55 * s, cx + 0.45 * s, cy + 0.1 * s],
                fill=GOLD)
    d.arc([cx - 0.6 * s, cy - 0.5 * s, cx + 0.9 * s, cy + 0.9 * s],
          start=270, end=120, fill=SKY, width=7)

# ---------------------------------------------------------------- under-
def _w_underwater(d, cx, cy, s):
    fish(d, cx - 0.2 * s, cy - 0.15 * s, 0.8 * s)
    waves(d, cx, cy - 0.75 * s, 0.95 * s)
    for dx, dy in ((0.6, 0.3), (0.8, 0.6), (0.4, 0.65)):
        d.ellipse([cx + (dx - 0.08) * s, cy + (dy - 0.08) * s,
                   cx + (dx + 0.08) * s, cy + (dy + 0.08) * s],
                  outline=SKY, width=4)


def _w_underpass(d, cx, cy, s):
    # bridge deck + two piers; the gap between the piers is the opening
    # (navy background shows through), road passing underneath.
    d.rectangle([cx - 1.3 * s, cy - 0.9 * s, cx + 1.3 * s, cy - 0.35 * s],
                fill=WHITE)
    d.rectangle([cx - 1.3 * s, cy - 0.35 * s, cx - 0.9 * s, cy + 0.2 * s],
                fill=WHITE)
    d.rectangle([cx + 0.9 * s, cy - 0.35 * s, cx + 1.3 * s, cy + 0.2 * s],
                fill=WHITE)
    road_h(d, cx, cy + 0.55 * s, 0.9 * s)


def _w_underwear(d, cx, cy, s):
    d.polygon([(cx - 0.7 * s, cy - 0.4 * s), (cx + 0.7 * s, cy - 0.4 * s),
               (cx + 0.5 * s, cy + 0.3 * s), (cx + 0.25 * s, cy + 0.7 * s),
               (cx - 0.25 * s, cy + 0.7 * s), (cx - 0.5 * s, cy + 0.3 * s)],
              fill=WHITE)
    d.rectangle([cx - 0.7 * s, cy - 0.4 * s, cx + 0.7 * s, cy - 0.2 * s],
                fill=GOLD)


def _w_undershirt(d, cx, cy, s):
    d.polygon([(cx - 0.4 * s, cy - 0.7 * s), (cx + 0.4 * s, cy - 0.7 * s),
               (cx + 0.9 * s, cy - 0.4 * s), (cx + 0.9 * s, cy + 0.1 * s),
               (cx + 0.55 * s, cy + 0.1 * s), (cx + 0.55 * s, cy + 0.8 * s),
               (cx - 0.55 * s, cy + 0.8 * s), (cx - 0.55 * s, cy + 0.1 * s),
               (cx - 0.9 * s, cy + 0.1 * s), (cx - 0.9 * s, cy - 0.4 * s)],
              fill=WHITE)


def _w_underarm(d, cx, cy, s):
    figure(d, cx, cy + 0.1 * s, 0.85 * s, WHITE)
    d.line([(cx + 0.35 * s, cy - 0.3 * s), (cx + 0.75 * s, cy - 0.75 * s)],
           fill=WHITE, width=12)
    d.ellipse([cx + 0.28 * s - 0.14 * s, cy - 0.05 * s - 0.14 * s,
               cx + 0.28 * s + 0.14 * s, cy - 0.05 * s + 0.14 * s],
              fill=GOLD)


def _w_underbrush(d, cx, cy, s):
    tree(d, cx - 0.45 * s, cy - 0.15 * s, 0.7 * s)
    for dx in (-0.15, 0.35, 0.85):
        d.ellipse([cx + (dx - 0.35) * s, cy + 0.35 * s,
                   cx + (dx + 0.35) * s, cy + 0.95 * s], fill=GREEN)


def _w_undercut(d, cx, cy, s):
    # cliff face; water (SKY) cuts a notch into its base, waves at the foot.
    d.rectangle([cx - 1.0 * s, cy - 0.8 * s, cx + 1.0 * s, cy + 0.8 * s],
                fill=WHITE)
    d.rectangle([cx - 0.1 * s, cy + 0.3 * s, cx + 1.0 * s, cy + 0.8 * s],
                fill=SKY)
    waves(d, cx + 0.45 * s, cy + 0.55 * s, 0.4 * s)


def _w_undersea(d, cx, cy, s):
    waves(d, cx, cy - 0.65 * s, 0.95 * s)
    d.rectangle([cx - 1.1 * s, cy + 0.45 * s, cx + 1.1 * s, cy + 0.9 * s],
                fill=GOLD)
    fish(d, cx - 0.2 * s, cy + 0.05 * s, 0.6 * s)
    star(d, cx + 0.7 * s, cy + 0.25 * s, 0.2 * s, CREAM)


def _w_underneath(d, cx, cy, s):
    book(d, cx, cy - 0.35 * s, 0.8 * s)
    key(d, cx, cy + 0.55 * s, 0.55 * s)


def _w_underfoot(d, cx, cy, s):
    for dx in (-0.45, 0.45):
        d.ellipse([cx + (dx - 0.3) * s, cy - 0.5 * s,
                   cx + (dx + 0.3) * s, cy + 0.5 * s], fill=WHITE)
        d.ellipse([cx + (dx - 0.3) * s, cy + 0.3 * s,
                   cx + (dx + 0.3) * s, cy + 0.6 * s], fill=GOLD)
    d.ellipse([cx - 0.15 * s, cy + 0.75 * s, cx + 0.15 * s, cy + 0.95 * s],
              fill=GREEN)


def _w_undergo(d, cx, cy, s):
    d.rectangle([cx - 1.2 * s, cy - 0.9 * s, cx + 1.2 * s, cy - 0.6 * s],
                fill=WHITE)
    d.rectangle([cx - 1.2 * s, cy - 0.9 * s, cx - 0.95 * s, cy + 0.9 * s],
                fill=WHITE)
    d.rectangle([cx + 0.95 * s, cy - 0.9 * s, cx + 1.2 * s, cy + 0.9 * s],
                fill=WHITE)
    figure(d, cx, cy + 0.2 * s, 0.75 * s, WHITE)
    arrow_right(d, cx - 0.5 * s, cx + 0.5 * s, cy - 0.45 * s, GOLD, w=6)


def _w_underage(d, cx, cy, s):
    d.ellipse([cx - 0.75 * s, cy - 0.75 * s, cx + 0.75 * s, cy + 0.75 * s],
              outline=RED, width=8)
    d.line([(cx - 0.5 * s, cy + 0.5 * s), (cx + 0.5 * s, cy - 0.5 * s)],
           fill=RED, width=8)
    txt(d, cx, cy - 0.05 * s, '18', 0.5 * s, WHITE)


def _w_underweight(d, cx, cy, s):
    d.ellipse([cx - 0.7 * s, cy - 0.7 * s, cx + 0.7 * s, cy + 0.7 * s],
              outline=WHITE, width=7)
    d.line([(cx, cy + 0.1 * s), (cx - 0.4 * s, cy - 0.35 * s)], fill=GOLD,
           width=7)
    d.line([(cx, cy + 0.1 * s), (cx + 0.35 * s, cy - 0.1 * s)], fill=WHITE,
           width=5)
    figure(d, cx + 0.85 * s, cy + 0.45 * s, 0.4 * s, SKY)


def _w_underpay(d, cx, cy, s):
    coin(d, cx, cy - 0.15 * s, 0.55 * s)
    arrow_down(d, cx + 0.9 * s, cy - 0.8 * s, cy + 0.7 * s, RED)


def _w_underdog(d, cx, cy, s):
    dog(d, cx - 0.2 * s, cy + 0.25 * s, 0.75 * s)
    trophy(d, cx + 0.85 * s, cy - 0.55 * s, 0.45 * s)


def _w_underbelly(d, cx, cy, s):
    fish(d, cx, cy - 0.1 * s, 0.85 * s)
    d.ellipse([cx - 0.5 * s, cy + 0.25 * s, cx + 0.5 * s, cy + 0.5 * s],
              fill=GOLD)
    arrow_down(d, cx + 0.9 * s, cy - 0.8 * s, cy + 0.1 * s, GOLD, w=6)


def _w_undercarriage(d, cx, cy, s):
    plane(d, cx, cy - 0.35 * s, 0.8 * s)
    for dx in (-0.5, 0.4):
        d.ellipse([cx + (dx - 0.15) * s, cy + 0.35 * s,
                   cx + (dx + 0.15) * s, cy + 0.65 * s], fill=GOLD)


def _w_undercoat(d, cx, cy, s):
    d.rectangle([cx - 1.0 * s, cy - 0.8 * s, cx + 1.0 * s, cy + 0.8 * s],
                fill=WHITE)
    d.rectangle([cx - 1.0 * s, cy + 0.4 * s, cx + 1.0 * s, cy + 0.8 * s],
                fill=GOLD)
    d.rectangle([cx + 0.45 * s, cy - 0.5 * s, cx + 0.65 * s, cy + 0.3 * s],
                fill=SKY)


def _w_undercurrent(d, cx, cy, s):
    waves(d, cx, cy - 0.55 * s, 0.95 * s)
    arrow_right(d, cx - 0.9 * s, cx + 0.9 * s, cy + 0.45 * s, GOLD)


# ---------------------------------------------------------------- pro-
def _w_progress(d, cx, cy, s):
    stairs_up(d, cx - 1.0 * s, cy - 0.4 * s, 0.7 * s, 0.45 * s, n=3)
    arrow_up(d, cx + 0.75 * s, cy + 0.6 * s, cy - 0.6 * s, GOLD)


def _w_promote(d, cx, cy, s):
    d.rectangle([cx - 1.1 * s, cy + 0.45 * s, cx + 0.4 * s, cy + 0.7 * s],
                fill=WHITE)
    d.rectangle([cx - 0.6 * s, cy - 0.05 * s, cx + 0.4 * s, cy + 0.2 * s],
                fill=SKY)
    figure(d, cx + 0.1 * s, cy - 0.25 * s, 0.65 * s, WHITE)
    star(d, cx + 0.85 * s, cy - 0.6 * s, 0.3 * s)


def _w_protect(d, cx, cy, s):
    shield(d, cx - 0.2 * s, cy - 0.1 * s, 0.85 * s)
    figure(d, cx + 0.75 * s, cy + 0.45 * s, 0.5 * s, SKY)


def _w_proceed(d, cx, cy, s):
    d.rectangle([cx - 1.2 * s, cy - 0.9 * s, cx + 1.2 * s, cy - 0.6 * s],
                fill=WHITE)
    d.rectangle([cx - 1.2 * s, cy - 0.9 * s, cx - 0.95 * s, cy + 0.9 * s],
                fill=WHITE)
    d.rectangle([cx + 0.95 * s, cy - 0.9 * s, cx + 1.2 * s, cy + 0.9 * s],
                fill=WHITE)
    arrow_right(d, cx - 0.7 * s, cx + 0.7 * s, cy + 0.15 * s, GOLD)


def _w_propose(d, cx, cy, s):
    figure(d, cx - 0.7 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    d.ellipse([cx + 0.5 * s - 0.28 * s, cy - 0.7 * s - 0.28 * s,
               cx + 0.5 * s + 0.28 * s, cy - 0.7 * s + 0.28 * s],
              outline=GOLD, width=8)
    star(d, cx + 0.5 * s, cy - 0.7 * s, 0.14 * s)


def _w_provide(d, cx, cy, s):
    d.rectangle([cx - 0.9 * s, cy - 0.3 * s, cx - 0.1 * s, cy + 0.7 * s],
                fill=GOLD)
    d.rectangle([cx - 0.95 * s, cy - 0.5 * s, cx - 0.05 * s, cy - 0.3 * s],
                fill=GOLD)
    d.line([(cx - 0.5 * s, cy - 0.5 * s), (cx - 0.5 * s, cy + 0.7 * s)],
           fill=NAVY, width=5)
    figure(d, cx + 0.7 * s, cy + 0.1 * s, 0.7 * s, WHITE)


def _w_protest(d, cx, cy, s):
    figure(d, cx - 0.75 * s, cy + 0.3 * s, 0.65 * s, WHITE)
    figure(d, cx, cy + 0.3 * s, 0.65 * s, SKY)
    sign_board(d, cx + 0.7 * s, cy - 0.45 * s, 0.5 * s)
    txt(d, cx + 0.7 * s, cy - 0.6 * s, '!', 0.45 * s, GOLD)


def _w_promise(d, cx, cy, s):
    figure(d, cx - 0.75 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    figure(d, cx + 0.75 * s, cy + 0.1 * s, 0.7 * s, SKY)
    heart(d, cx, cy - 0.55 * s, 0.4 * s)


def _w_profile(d, cx, cy, s):
    d.ellipse([cx - 0.5 * s, cy - 0.65 * s, cx + 0.4 * s, cy + 0.25 * s],
              fill=WHITE)
    d.polygon([(cx - 0.5 * s, cy - 0.2 * s), (cx + 0.4 * s, cy - 0.2 * s),
               (cx + 0.35 * s, cy + 0.85 * s), (cx - 0.45 * s, cy + 0.85 * s)],
              fill=WHITE)
    d.rectangle([cx - 1.05 * s, cy - 0.9 * s, cx + 1.05 * s, cy + 0.95 * s],
                outline=GOLD, width=6)


def _w_propel(d, cx, cy, s):
    boat(d, cx - 0.2 * s, cy - 0.1 * s, 0.8 * s)
    for i, y in enumerate((-0.4, 0.0, 0.4)):
        d.line([(cx + 0.7 * s, cy + y * s), (cx + 1.25 * s, cy + y * s)],
               fill=SKY, width=6)
    arrow_right(d, cx + 0.55 * s, cx + 1.1 * s, cy - 0.65 * s, GOLD, w=6)


def _w_protrude(d, cx, cy, s):
    d.polygon([(cx - 1.2 * s, cy + 0.9 * s), (cx - 0.6 * s, cy - 0.5 * s),
               (cx + 1.2 * s, cy - 0.5 * s), (cx + 1.2 * s, cy + 0.9 * s)],
              fill=WHITE)
    d.polygon([(cx - 0.2 * s, cy - 0.5 * s), (cx + 0.6 * s, cy - 0.5 * s),
               (cx + 0.6 * s, cy - 0.95 * s), (cx + 0.2 * s, cy - 0.95 * s)],
              fill=GOLD)


def _w_proclaim(d, cx, cy, s):
    figure(d, cx - 0.55 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    megaphone(d, cx + 0.55 * s, cy - 0.2 * s, 0.7 * s)
    for r in (0.45, 0.7):
        d.arc([cx + 0.9 * s - r * s, cy - 0.2 * s - r * s,
               cx + 0.9 * s + r * s, cy - 0.2 * s + r * s],
              start=300, end=60, fill=GOLD, width=5)


def _w_prolong(d, cx, cy, s):
    arrow_right(d, cx - 1.2 * s, cx + 0.6 * s, cy - 0.1 * s, GOLD)
    clock(d, cx + 0.85 * s, cy + 0.35 * s, 0.45 * s)


def _w_process(d, cx, cy, s):
    for i, dx in enumerate((-0.85, 0.0, 0.85)):
        box(d, cx + dx * s, cy, 0.45 * s,
            WHITE if i != 2 else GOLD)
        if i < 2:
            arrow_right(d, cx + (dx + 0.45) * s, cx + (dx + 0.75) * s, cy,
                        GOLD, w=6)


def _w_procession(d, cx, cy, s):
    for i, dx in enumerate((-1.0, -0.35, 0.3, 0.95)):
        figure(d, cx + dx * s, cy + 0.15 * s, 0.55 * s,
               WHITE if i % 2 == 0 else SKY)
    flag(d, cx + 0.15 * s, cy - 0.55 * s, 0.45 * s, GOLD)


def _w_prohibit(d, cx, cy, s):
    d.ellipse([cx - 0.8 * s, cy - 0.8 * s, cx + 0.8 * s, cy + 0.8 * s],
              outline=RED, width=8)
    d.line([(cx - 0.55 * s, cy + 0.55 * s), (cx + 0.55 * s, cy - 0.55 * s)],
           fill=RED, width=8)
    d.rectangle([cx - 0.5 * s, cy - 0.15 * s, cx + 0.5 * s, cy + 0.05 * s],
                fill=WHITE)
    d.rectangle([cx + 0.35 * s, cy - 0.05 * s, cx + 0.6 * s, cy + 0.25 * s],
                fill=ORANGE)


def _w_prophecy(d, cx, cy, s):
    d.ellipse([cx - 0.65 * s, cy - 0.75 * s, cx + 0.65 * s, cy + 0.55 * s],
              outline=SKY, width=7)
    star(d, cx, cy - 0.1 * s, 0.35 * s)
    d.rectangle([cx - 0.5 * s, cy + 0.6 * s, cx + 0.5 * s, cy + 0.85 * s],
                fill=GOLD)


def _w_prologue(d, cx, cy, s):
    book(d, cx, cy + 0.1 * s, 0.85 * s)
    d.rectangle([cx + 0.35 * s, cy - 0.85 * s, cx + 0.6 * s, cy - 0.1 * s],
                fill=GOLD)


def _w_product(d, cx, cy, s):
    box(d, cx - 0.3 * s, cy - 0.1 * s, 0.6 * s)
    star(d, cx + 0.7 * s, cy - 0.55 * s, 0.3 * s)
    d.rectangle([cx - 1.2 * s, cy + 0.5 * s, cx + 1.2 * s, cy + 0.9 * s],
                fill=SKY)


def _w_prospect(d, cx, cy, s):
    d.polygon([(cx - 1.2 * s, cy + 0.9 * s), (cx - 0.3 * s, cy - 0.2 * s),
               (cx + 1.2 * s, cy + 0.9 * s)], fill=GREEN)
    figure(d, cx, cy - 0.3 * s, 0.6 * s, WHITE)
    sun(d, cx + 0.9 * s, cy - 0.6 * s, 0.35 * s)

# ---------------------------------------------------------------- cent-
def _w_cent(d, cx, cy, s):
    coin(d, cx, cy, 0.7 * s)
    star(d, cx + 0.85 * s, cy - 0.5 * s, 0.3 * s)


def _w_centipede(d, cx, cy, s):
    for i in range(6):
        x = cx - 1.0 * s + i * 0.4 * s
        d.ellipse([x - 0.22 * s, cy - 0.22 * s, x + 0.22 * s, cy + 0.22 * s],
                  fill=WHITE if i % 2 == 0 else SKY)
        d.line([(x, cy + 0.2 * s), (x, cy + 0.55 * s)], fill=GOLD, width=5)
    d.line([(cx + 1.05 * s, cy - 0.15 * s), (cx + 1.3 * s, cy - 0.5 * s)],
           fill=GOLD, width=5)
    d.line([(cx + 1.05 * s, cy - 0.1 * s), (cx + 1.3 * s, cy + 0.2 * s)],
           fill=GOLD, width=5)


def _w_centennial(d, cx, cy, s):
    d.rectangle([cx - 0.9 * s, cy - 0.1 * s, cx + 0.9 * s, cy + 0.7 * s],
                fill=WHITE)
    d.rectangle([cx - 0.9 * s, cy + 0.2 * s, cx + 0.9 * s, cy + 0.35 * s],
                fill=GOLD)
    for dx in (-0.5, 0.0, 0.5):
        d.line([(cx + dx * s, cy - 0.5 * s), (cx + dx * s, cy - 0.1 * s)],
               fill=WHITE, width=5)
        d.ellipse([cx + (dx - 0.07) * s, cy - 0.65 * s,
                   cx + (dx + 0.07) * s, cy - 0.5 * s], fill=GOLD)
    txt(d, cx, cy - 0.85 * s, '100', 0.35 * s)


def _w_centigrade(d, cx, cy, s):
    d.rectangle([cx - 0.25 * s, cy - 0.9 * s, cx + 0.25 * s, cy + 0.3 * s],
                outline=WHITE, width=7)
    d.ellipse([cx - 0.45 * s, cy + 0.2 * s, cx + 0.45 * s, cy + 1.0 * s],
              outline=WHITE, width=7)
    d.rectangle([cx - 0.12 * s, cy - 0.3 * s, cx + 0.12 * s, cy + 0.3 * s],
                fill=RED)
    d.ellipse([cx - 0.3 * s, cy + 0.35 * s, cx + 0.3 * s, cy + 0.85 * s],
              fill=RED)
    txt(d, cx, cy - 0.95 * s, '100', 0.3 * s, SKY)


def _w_centigram(d, cx, cy, s):
    d.ellipse([cx - 0.7 * s, cy - 0.7 * s, cx + 0.7 * s, cy + 0.7 * s],
              outline=WHITE, width=7)
    d.line([(cx, cy + 0.1 * s), (cx - 0.35 * s, cy - 0.3 * s)], fill=GOLD,
           width=7)
    coin(d, cx + 0.85 * s, cy + 0.45 * s, 0.28 * s)


def _w_centiliter(d, cx, cy, s):
    d.polygon([(cx - 0.6 * s, cy - 0.7 * s), (cx + 0.6 * s, cy - 0.7 * s),
               (cx + 0.45 * s, cy + 0.7 * s), (cx - 0.45 * s, cy + 0.7 * s)],
              outline=WHITE, width=7)
    d.rectangle([cx - 0.5 * s, cy + 0.1 * s, cx + 0.5 * s, cy + 0.5 * s],
                fill=SKY)
    txt(d, cx, cy - 0.95 * s, 'cL', 0.35 * s)


def _w_centurion(d, cx, cy, s):
    figure(d, cx - 0.2 * s, cy + 0.1 * s, 0.85 * s, WHITE)
    d.polygon([(cx - 0.5 * s, cy - 0.75 * s), (cx + 0.1 * s, cy - 0.75 * s),
               (cx - 0.2 * s, cy - 1.05 * s)], fill=RED)
    shield(d, cx + 0.75 * s, cy + 0.25 * s, 0.45 * s)
    d.line([(cx + 0.95 * s, cy - 0.9 * s), (cx + 0.95 * s, cy + 0.8 * s)],
           fill=GOLD, width=6)
    d.polygon([(cx + 0.95 * s, cy - 0.9 * s), (cx + 0.75 * s, cy - 0.6 * s),
               (cx + 1.15 * s, cy - 0.6 * s)], fill=GOLD)


def _w_percentage(d, cx, cy, s):
    d.ellipse([cx - 0.8 * s, cy - 0.8 * s, cx + 0.8 * s, cy + 0.8 * s],
              fill=GOLD)
    d.pieslice([cx - 0.8 * s, cy - 0.8 * s, cx + 0.8 * s, cy + 0.8 * s],
               start=270, end=90, fill=SKY)
    d.line([(cx, cy - 0.8 * s), (cx, cy + 0.8 * s)], fill=NAVY, width=5)
    txt(d, cx, cy - 0.95 * s, '%', 0.4 * s, WHITE)


def _w_percentile(d, cx, cy, s):
    for i, h in enumerate((0.3, 0.55, 0.8, 1.0, 1.2)):
        x = cx - 1.0 * s + i * 0.45 * s
        d.rectangle([x, cy + 0.6 * s - h * s, x + 0.3 * s, cy + 0.6 * s],
                    fill=SKY if i < 4 else GOLD)
    d.line([(cx - 1.0 * s, cy - 0.7 * s), (cx + 1.0 * s, cy - 0.7 * s)],
           fill=GOLD, width=6)


def _w_bicentennial(d, cx, cy, s):
    flag(d, cx - 0.6 * s, cy - 0.1 * s, 0.6 * s, WHITE)
    flag(d, cx + 0.6 * s, cy - 0.1 * s, 0.6 * s, GOLD)
    txt(d, cx, cy + 0.75 * s, '200', 0.4 * s)


def _w_tricentennial(d, cx, cy, s):
    for i, (dx, c) in enumerate(((-0.85, WHITE), (0.0, GOLD),
                                 (0.85, SKY))):
        flag(d, cx + dx * s, cy - 0.2 * s, 0.5 * s, c)
    txt(d, cx, cy + 0.65 * s, '300', 0.4 * s)


def _w_centuple(d, cx, cy, s):
    txt(d, cx, cy - 0.35 * s, 'x100', 0.65 * s)
    coin(d, cx - 0.6 * s, cy + 0.5 * s, 0.3 * s)
    coin(d, cx + 0.05 * s, cy + 0.55 * s, 0.38 * s)
    coin(d, cx + 0.65 * s, cy + 0.5 * s, 0.3 * s)


# ---------------------------------------------------------------- up-
def _w_uphill(d, cx, cy, s):
    d.polygon([(cx - 1.3 * s, cy + 0.9 * s), (cx - 1.3 * s, cy + 0.4 * s),
               (cx + 1.3 * s, cy - 0.7 * s), (cx + 1.3 * s, cy + 0.9 * s)],
              fill=GREEN)
    figure(d, cx - 0.2 * s, cy - 0.2 * s, 0.6 * s, WHITE)
    arrow_up(d, cx + 0.9 * s, cy + 0.4 * s, cy - 0.6 * s, GOLD)


def _w_upward(d, cx, cy, s):
    arrow_up(d, cx, cy + 1.0 * s, cy - 1.0 * s, GOLD, w=14)


def _w_upgrade(d, cx, cy, s):
    stairs_up(d, cx - 1.0 * s, cy - 0.4 * s, 0.7 * s, 0.45 * s, n=3)
    star(d, cx + 0.8 * s, cy - 0.5 * s, 0.35 * s)


def _w_update(d, cx, cy, s):
    phone(d, cx - 0.15 * s, cy, 0.95 * s)
    d.arc([cx + 0.5 * s, cy - 0.9 * s, cx + 1.3 * s, cy - 0.1 * s],
          start=0, end=300, fill=GOLD, width=7)
    d.polygon([(cx + 1.3 * s, cy - 0.5 * s), (cx + 1.05 * s, cy - 0.15 * s),
               (cx + 1.3 * s, cy - 0.05 * s)], fill=GOLD)


def _w_upright(d, cx, cy, s):
    figure(d, cx - 0.3 * s, cy + 0.1 * s, 0.85 * s, WHITE)
    d.line([(cx + 0.7 * s, cy - 0.9 * s), (cx + 0.7 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)
    d.polygon([(cx + 0.55 * s, cy + 0.9 * s), (cx + 0.85 * s, cy + 0.9 * s),
               (cx + 0.7 * s, cy + 1.1 * s)], fill=GOLD)


def _w_upstream(d, cx, cy, s):
    fish(d, cx - 0.2 * s, cy - 0.1 * s, 0.75 * s)
    waves(d, cx, cy + 0.55 * s, 0.95 * s)
    arrow_up(d, cx + 0.95 * s, cy + 0.6 * s, cy - 0.6 * s, GOLD, w=7)


def _w_upwind(d, cx, cy, s):
    wind_lines(d, cx, cy + 0.2 * s, 0.9 * s, direction=1)
    arrow_up(d, cx + 0.85 * s, cy + 0.7 * s, cy - 0.7 * s, GOLD)


def _w_uplift(d, cx, cy, s):
    d.line([(cx - 1.1 * s, cy - 0.8 * s), (cx - 0.4 * s, cy - 0.8 * s)],
           fill=WHITE, width=8)
    d.line([(cx - 1.1 * s, cy - 0.8 * s), (cx - 1.1 * s, cy + 0.9 * s)],
           fill=WHITE, width=8)
    d.line([(cx - 1.1 * s, cy - 0.8 * s), (cx + 0.5 * s, cy + 0.2 * s)],
           fill=GOLD, width=7)
    box(d, cx + 0.55 * s, cy + 0.55 * s, 0.45 * s)
    arrow_up(d, cx + 1.05 * s, cy + 0.7 * s, cy - 0.3 * s, GOLD, w=6)


def _w_upbeat(d, cx, cy, s):
    d.ellipse([cx - 0.7 * s, cy - 0.7 * s, cx + 0.7 * s, cy + 0.7 * s],
              fill=GOLD)
    d.ellipse([cx - 0.35 * s, cy - 0.3 * s, cx - 0.2 * s, cy - 0.15 * s],
              fill=NAVY)
    d.ellipse([cx + 0.2 * s, cy - 0.3 * s, cx + 0.35 * s, cy - 0.15 * s],
              fill=NAVY)
    d.arc([cx - 0.35 * s, cy - 0.1 * s, cx + 0.35 * s, cy + 0.45 * s],
          start=0, end=180, fill=NAVY, width=6)
    music_note(d, cx + 0.9 * s, cy - 0.55 * s, 0.45 * s)


def _w_uproot(d, cx, cy, s):
    tree(d, cx, cy - 0.35 * s, 0.65 * s)
    for i, dx in enumerate((-0.4, 0.0, 0.4)):
        d.line([(cx + dx * s, cy + 0.4 * s),
                (cx + (dx + (0.2 if i % 2 == 0 else -0.2)) * s,
                 cy + 0.9 * s)], fill=ORANGE, width=6)
    arrow_up(d, cx + 0.95 * s, cy + 0.7 * s, cy - 0.4 * s, GOLD, w=6)


def _w_uproar(d, cx, cy, s):
    figure(d, cx - 0.8 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    figure(d, cx, cy + 0.25 * s, 0.65 * s, SKY)
    figure(d, cx + 0.8 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    for dx, dy in ((-0.5, -0.7), (0.4, -0.75), (0.9, -0.5)):
        star(d, cx + dx * s, cy + dy * s, 0.18 * s)


def _w_uprising(d, cx, cy, s):
    d.ellipse([cx - 0.35 * s, cy - 0.9 * s, cx + 0.35 * s, cy - 0.2 * s],
              fill=WHITE)
    d.rectangle([cx - 0.3 * s, cy - 0.2 * s, cx + 0.3 * s, cy + 0.7 * s],
                fill=WHITE)
    flag(d, cx + 0.75 * s, cy - 0.2 * s, 0.55 * s, GOLD)


def _w_upside(d, cx, cy, s):
    coin(d, cx - 0.2 * s, cy - 0.15 * s, 0.55 * s)
    sun(d, cx + 0.75 * s, cy - 0.5 * s, 0.35 * s)
    check(d, cx + 0.7 * s, cy + 0.45 * s, 0.35 * s)


def _w_uptown(d, cx, cy, s):
    d.polygon([(cx - 1.3 * s, cy + 0.9 * s), (cx - 1.3 * s, cy + 0.4 * s),
               (cx + 1.3 * s, cy - 0.6 * s), (cx + 1.3 * s, cy + 0.9 * s)],
              fill=GREEN)
    house(d, cx - 0.5 * s, cy - 0.05 * s, 0.55 * s)
    house(d, cx + 0.5 * s, cy - 0.4 * s, 0.55 * s)
    arrow_up(d, cx + 1.0 * s, cy + 0.5 * s, cy - 0.5 * s, GOLD, w=6)


def _w_upend(d, cx, cy, s):
    d.polygon([(cx - 0.55 * s, cy - 0.7 * s), (cx + 0.55 * s, cy - 0.7 * s),
               (cx + 0.35 * s, cy + 0.2 * s), (cx - 0.35 * s, cy + 0.2 * s)],
              fill=GOLD)
    for dx in (-0.3, 0.0, 0.3):
        d.line([(cx + dx * s, cy + 0.35 * s), (cx + dx * s, cy + 0.8 * s)],
               fill=SKY, width=6)
    d.arc([cx - 1.1 * s, cy - 0.6 * s, cx + 1.1 * s, cy + 0.9 * s],
          start=180, end=350, fill=WHITE, width=6)


def _w_updraft(d, cx, cy, s):
    d.arc([cx - 0.6 * s, cy - 0.6 * s, cx, cy + 0.2 * s], start=180,
          end=360, fill=WHITE, width=8)
    d.arc([cx, cy - 0.6 * s, cx + 0.6 * s, cy + 0.2 * s], start=180,
          end=360, fill=WHITE, width=8)
    for dx in (-0.5, 0.5):
        arrow_up(d, cx + dx * s, cy + 0.9 * s, cy + 0.2 * s, GOLD, w=6)


def _w_upstage(d, cx, cy, s):
    d.polygon([(cx - 1.2 * s, cy - 0.8 * s), (cx - 0.5 * s, cy - 0.8 * s),
               (cx - 0.7 * s, cy + 0.3 * s), (cx - 1.2 * s, cy + 0.3 * s)],
              fill=RED)
    d.polygon([(cx + 0.5 * s, cy - 0.8 * s), (cx + 1.2 * s, cy - 0.8 * s),
               (cx + 1.2 * s, cy + 0.3 * s), (cx + 0.7 * s, cy + 0.3 * s)],
              fill=RED)
    d.rectangle([cx - 1.2 * s, cy + 0.3 * s, cx + 1.2 * s, cy + 0.6 * s],
                fill=WHITE)
    figure(d, cx, cy - 0.2 * s, 0.55 * s, GOLD)


def _w_upstroke(d, cx, cy, s):
    d.line([(cx - 0.3 * s, cy + 0.9 * s), (cx - 0.3 * s, cy + 0.1 * s)],
           fill=WHITE, width=10)
    d.polygon([(cx - 0.3 * s, cy + 0.1 * s), (cx + 0.1 * s, cy - 0.2 * s),
               (cx + 0.15 * s, cy + 0.05 * s)], fill=GOLD)
    d.line([(cx + 0.15 * s, cy + 0.05 * s), (cx + 0.6 * s, cy - 0.7 * s)],
           fill=GOLD, width=8)
    arrow_up(d, cx + 0.85 * s, cy + 0.4 * s, cy - 0.6 * s, GOLD, w=6)


def _w_upkeep(d, cx, cy, s):
    house(d, cx - 0.45 * s, cy + 0.15 * s, 0.6 * s)
    sprout(d, cx + 0.55 * s, cy + 0.25 * s, 0.5 * s)
    sun(d, cx + 0.75 * s, cy - 0.6 * s, 0.3 * s)


def _w_upbringing(d, cx, cy, s):
    figure(d, cx - 0.5 * s, cy + 0.05 * s, 0.8 * s, WHITE)
    figure(d, cx + 0.6 * s, cy + 0.35 * s, 0.5 * s, SKY)
    heart(d, cx + 0.2 * s, cy - 0.65 * s, 0.35 * s)


# ---------------------------------------------------------------- prefix-a
def _p_prefix_a(d, cx, cy, s):
    """a- thumbnail: one figure under a gold moon (state / condition).

    Distinct from _p_a_trio (three elements, unreadable at 64px) and
    from the three a- video words (asleep / awake / alive).
    """
    figure(d, cx - 0.15 * s, cy + 0.15 * s, 0.85 * s, WHITE)
    moon(d, cx + 0.9 * s, cy - 0.6 * s, 0.45 * s)


# ---------------------------------------------------------------- registry
PICTOS = {
    'interact': _w_interact, 'interrupt': _w_interrupt,
    'interval': _w_interval, 'intersection': _w_intersection,
    'interface': _w_interface, 'intersect': _w_intersect,
    'intermission': _w_intermission, 'intercity': _w_intercity,
    'interstate': _w_interstate, 'intercontinental': _w_intercontinental,
    'intergalactic': _w_intergalactic, 'interlude': _w_interlude,
    'interlock': _w_interlock, 'interweave': _w_interweave,
    'interoffice': _w_interoffice, 'interbank': _w_interbank,
    'interracial': _w_interracial, 'interchange': _w_interchange,
    'interconnect': _w_interconnect, 'intertwine': _w_intertwine,
    'downhill': _w_downhill, 'downpour': _w_downpour,
    'downward': _w_downward, 'downgrade': _w_downgrade,
    'downcast': _w_downcast, 'downsize': _w_downsize,
    'downside': _w_downside, 'downstream': _w_downstream,
    'downwind': _w_downwind, 'downhearted': _w_downhearted,
    'downplay': _w_downplay, 'downfield': _w_downfield,
    'downrange': _w_downrange, 'downburst': _w_downburst,
    'downer': _w_downer, 'downspout': _w_downspout,
    'downdraft': _w_downdraft,
    'afloat': _w_afloat, 'ablaze': _w_ablaze, 'aglow': _w_aglow,
    'ashamed': _w_ashamed, 'afraid': _w_afraid, 'alone': _w_alone,
    'alike': _w_alike, 'aloud': _w_aloud, 'ashore': _w_ashore,
    'abroad': _w_abroad, 'aboard': _w_aboard, 'ahead': _w_ahead,
    'aside': _w_aside, 'apart': _w_apart, 'adrift': _w_adrift,
    'afoot': _w_afoot, 'aright': _w_aright, 'astir': _w_astir,
    'atilt': _w_atilt,
    'underwater': _w_underwater, 'underpass': _w_underpass,
    'underwear': _w_underwear, 'undershirt': _w_undershirt,
    'underarm': _w_underarm, 'underbrush': _w_underbrush,
    'undercut': _w_undercut, 'undersea': _w_undersea,
    'underneath': _w_underneath, 'underfoot': _w_underfoot,
    'undergo': _w_undergo, 'underage': _w_underage,
    'underweight': _w_underweight, 'underpay': _w_underpay,
    'underdog': _w_underdog, 'underbelly': _w_underbelly,
    'undercarriage': _w_undercarriage, 'undercoat': _w_undercoat,
    'undercurrent': _w_undercurrent,
    'progress': _w_progress, 'promote': _w_promote,
    'protect': _w_protect, 'proceed': _w_proceed,
    'propose': _w_propose, 'provide': _w_provide,
    'protest': _w_protest, 'promise': _w_promise,
    'profile': _w_profile, 'propel': _w_propel,
    'protrude': _w_protrude, 'proclaim': _w_proclaim,
    'prolong': _w_prolong, 'process': _w_process,
    'procession': _w_procession, 'prohibit': _w_prohibit,
    'prophecy': _w_prophecy, 'prologue': _w_prologue,
    'product': _w_product, 'prospect': _w_prospect,
    'cent': _w_cent, 'centipede': _w_centipede,
    'centennial': _w_centennial, 'centigrade': _w_centigrade,
    'centigram': _w_centigram, 'centiliter': _w_centiliter,
    'centurion': _w_centurion, 'percentage': _w_percentage,
    'percentile': _w_percentile, 'bicentennial': _w_bicentennial,
    'tricentennial': _w_tricentennial, 'centuple': _w_centuple,
    'uphill': _w_uphill, 'upward': _w_upward, 'upgrade': _w_upgrade,
    'update': _w_update, 'upright': _w_upright,
    'upstream': _w_upstream, 'upwind': _w_upwind, 'uplift': _w_uplift,
    'upbeat': _w_upbeat, 'uproot': _w_uproot, 'uproar': _w_uproar,
    'uprising': _w_uprising, 'upside': _w_upside,
    'uptown': _w_uptown, 'upend': _w_upend, 'updraft': _w_updraft,
    'upstage': _w_upstage, 'upstroke': _w_upstroke,
    'upkeep': _w_upkeep, 'upbringing': _w_upbringing,
    'prefix-a': _p_prefix_a,
}
