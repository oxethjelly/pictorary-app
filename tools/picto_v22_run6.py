#!/usr/bin/env python3
"""Pictograms for Pictorary — Batch 8 Run 8F: Batch 1 prefixes
pre- / un- / re- / dis- / over- (112 words + 5 thumbnails).

Style: same flat pictogram style as picto_v21_run1 (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
the star() helper is not imported; small gold dots / plus marks are
used as accents instead.

Meanings follow tools/batch8-run6-clean.json (meaning / how / note).
Hard-to-picture abstract words use a simple concrete symbol, object
or diagram/arrow motif, never blank. Near-synonyms are told apart
by the picture (e.g. dishonest = crooked speech, dishonesty = mask;
untrue = speech + red X; refuse = pushing hand + red X).

Each fn(d, cx, cy, s): draws one meaning-picture centred at (cx, cy).
s is the half-width unit; the picture spans roughly cx +/- 1.6*s.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import picto_v12 as V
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

txt = V.txt
arrow_left = V.arrow_left
arrow_both = V.arrow_both
coin = V.coin
waves = V.waves
wind_lines = V.wind_lines
cloud = V.cloud
road_h = V.road_h
road_v = V.road_v
boat = V.boat
tree = V.tree
dog = V.dog
plane = V.plane
shield = V.shield
check = V.check
music_note = V.music_note
book = V.book
target = V.target
box = V.box
sign_board = V.sign_board
clock = V.clock
key = V.key
trophy = V.trophy
megaphone = V.megaphone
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
arrow_down = P.arrow_down
arrow_up = P.arrow_up
arrow_right = P.arrow_right
stairs_down = P.stairs_down
stairs_up = P.stairs_up
fig2 = V.fig2
fig3 = V.fig3
envelope = V.envelope
doc = V.doc
lock = V.lock
gear = V.gear
wheel = V.wheel
drop = V.drop
flame = V.flame
snow = V.snow
cup = V.cup
bottle = V.bottle
ring = V.ring
redx = V.redx
mag = V.mag
half_disc = V.half_disc
dots = V.dots
uline = V.uline
across = V.across
out_a = V.out_a
in_a = V.in_a
wrong = V.wrong
down_a = V.down_a
up_a = V.up_a
scale = V.scale
magnet = V.magnet
car = V.car
ship = V.ship
bridge = V.bridge


# ------------------------------------------------------------------ local helpers
def _smile(d, cx, cy, s, color=NAVY):
    d.arc([cx - 0.13 * s, cy - 0.68 * s, cx + 0.13 * s, cy - 0.42 * s],
          start=0, end=180, fill=color, width=5)


def _frown(d, cx, cy, s, color=NAVY):
    d.arc([cx - 0.13 * s, cy - 0.62 * s, cx + 0.13 * s, cy - 0.36 * s],
          start=180, end=360, fill=color, width=5)


def _dot(d, cx, cy, r, color=GOLD):
    """Small filled accent dot (replaces star accents)."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


def _plus(d, cx, cy, s, color=GOLD, w=10):
    d.line([(cx - 0.5 * s, cy), (cx + 0.5 * s, cy)], fill=color, width=w)
    d.line([(cx, cy - 0.5 * s), (cx, cy + 0.5 * s)], fill=color, width=w)


def _bolt(d, cx, cy, s, color=GOLD):
    d.polygon([(cx - 0.15 * s, cy - 0.55 * s), (cx + 0.3 * s, cy - 0.55 * s),
               (cx + 0.05 * s, cy - 0.05 * s), (cx + 0.35 * s, cy - 0.05 * s),
               (cx - 0.25 * s, cy + 0.55 * s), (cx - 0.02 * s, cy + 0.05 * s),
               (cx - 0.3 * s, cy + 0.05 * s)], fill=color)


def _bubble(d, cx, cy, s, color=WHITE):
    d.ellipse([cx - 0.55 * s, cy - 0.45 * s, cx + 0.55 * s, cy + 0.45 * s],
              outline=color, width=6)
    d.polygon([(cx - 0.3 * s, cy + 0.35 * s), (cx - 0.55 * s, cy + 0.8 * s),
               (cx + 0.05 * s, cy + 0.42 * s)], outline=color, width=5)


def _crown(d, cx, cy, s, color=GOLD):
    """Small flat crown: band with three points + red gem."""
    d.polygon([(cx - 0.8 * s, cy + 0.4 * s), (cx - 0.8 * s, cy - 0.3 * s),
               (cx - 0.4 * s, cy + 0.05 * s), (cx, cy - 0.55 * s),
               (cx + 0.4 * s, cy + 0.05 * s), (cx + 0.8 * s, cy - 0.3 * s),
               (cx + 0.8 * s, cy + 0.4 * s)], fill=color)
    d.rectangle([cx - 0.8 * s, cy + 0.4 * s, cx + 0.8 * s, cy + 0.65 * s],
                fill=color)
    d.ellipse([cx - 0.12 * s, cy + 0.08 * s, cx + 0.12 * s, cy + 0.32 * s],
              fill=RED)


def _planet(d, cx, cy, s, color=SKY, ring_color=GOLD):
    """A planet with a tilted ring."""
    d.ellipse([cx - 0.6 * s, cy - 0.6 * s, cx + 0.6 * s, cy + 0.6 * s],
              fill=color)
    d.ellipse([cx - 0.6 * s, cy - 0.6 * s, cx + 0.6 * s, cy + 0.6 * s],
              outline=WHITE, width=5)
    d.arc([cx - 1.05 * s, cy - 0.55 * s, cx + 1.05 * s, cy + 0.55 * s],
          start=195, end=345, fill=ring_color, width=8)
    d.arc([cx - 1.05 * s, cy - 0.55 * s, cx + 1.05 * s, cy + 0.55 * s],
          start=15, end=165, fill=ring_color, width=8)


def _arch(d, cx, cy, s, color=WHITE):
    """A stone arch doorway."""
    d.arc([cx - 0.7 * s, cy - 0.8 * s, cx + 0.7 * s, cy + 0.8 * s],
          180, 360, fill=color, width=10)
    d.line([(cx - 0.7 * s, cy), (cx - 0.7 * s, cy + 0.9 * s)],
           fill=color, width=10)
    d.line([(cx + 0.7 * s, cy), (cx + 0.7 * s, cy + 0.9 * s)],
           fill=color, width=10)
    d.line([(cx - 0.7 * s, cy + 0.9 * s), (cx + 0.7 * s, cy + 0.9 * s)],
           fill=color, width=8)


def _mountain(d, cx, cy, s, color=WHITE):
    d.polygon([(cx - 0.9 * s, cy + 0.8 * s), (cx, cy - 0.8 * s),
               (cx + 0.9 * s, cy + 0.8 * s)], fill=color)
    d.polygon([(cx - 0.25 * s, cy - 0.55 * s), (cx, cy - 0.8 * s),
               (cx + 0.25 * s, cy - 0.55 * s), (cx, cy - 0.3 * s)],
              fill=SKY)


def _bars(d, cx, cy, s, heights=(0.5, 0.9, 0.7), color=GOLD):
    """Small bar chart, three bars."""
    for i, h in enumerate(heights):
        x = cx + (i - 1) * 0.55 * s
        d.rectangle([x - 0.2 * s, cy + 0.5 * s - h * s,
                     x + 0.2 * s, cy + 0.5 * s], fill=color)
    d.line([(cx - 0.9 * s, cy + 0.5 * s), (cx + 0.9 * s, cy + 0.5 * s)],
           fill=WHITE, width=6)


def _face(d, cx, cy, s, mood='plain', color=WHITE):
    """Round face with two eye dots and a mouth (smile/frown/plain).
    Used where an emotion must be readable; figures stay faceless."""
    d.ellipse([cx - 0.6 * s, cy - 0.6 * s, cx + 0.6 * s, cy + 0.6 * s],
              fill=color)
    _dot(d, cx - 0.22 * s, cy - 0.15 * s, 0.07 * s, NAVY)
    _dot(d, cx + 0.22 * s, cy - 0.15 * s, 0.07 * s, NAVY)
    if mood == 'smile':
        _smile(d, cx, cy + 0.55 * s, 0.55 * s)
    elif mood == 'frown':
        _frown(d, cx, cy + 0.55 * s, 0.55 * s)
    else:
        d.line([(cx - 0.18 * s, cy + 0.28 * s), (cx + 0.18 * s, cy + 0.28 * s)],
               fill=NAVY, width=5)


def _loop_arrow(d, cx, cy, s, color=GOLD):
    """Circular 'again' arrow: arc + arrowhead at the top."""
    d.arc([cx - 0.8 * s, cy - 0.8 * s, cx + 0.8 * s, cy + 0.8 * s],
          start=40, end=330, fill=color, width=9)
    d.polygon([(cx - 0.15 * s, cy - 0.95 * s), (cx + 0.35 * s, cy - 0.75 * s),
               (cx - 0.05 * s, cy - 0.5 * s)], fill=color)


def _uturn(d, cx, cy, s, color=GOLD):
    """U-turn arrow pointing left, over a base line."""
    d.arc([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.3 * s],
          start=180, end=360, fill=color, width=9)
    d.polygon([(cx - 0.9 * s, cy - 0.3 * s), (cx - 0.9 * s, cy + 0.3 * s),
               (cx - 1.25 * s, cy), ], fill=color)


def _play(d, cx, cy, s, color=GOLD):
    d.polygon([(cx - 0.35 * s, cy - 0.5 * s), (cx - 0.35 * s, cy + 0.5 * s),
               (cx + 0.55 * s, cy)], fill=color)


def _battery(d, cx, cy, s, color=WHITE):
    """Battery with a bolt inside (recharge)."""
    d.rounded_rectangle([cx - 0.9 * s, cy - 0.5 * s, cx + 0.75 * s,
                         cy + 0.5 * s], radius=int(0.12 * s),
                        outline=color, width=7)
    d.rectangle([cx + 0.75 * s, cy - 0.2 * s, cx + 0.95 * s, cy + 0.2 * s],
                fill=color)
    _bolt(d, cx - 0.05 * s, cy, 0.35 * s, GREEN)


def _wrench(d, cx, cy, s, color=WHITE):
    """Simple wrench: handle + open jaw."""
    d.line([(cx - 0.1 * s, cy + 0.85 * s), (cx + 0.25 * s, cy - 0.35 * s)],
           fill=color, width=9)
    d.arc([cx - 0.25 * s, cy - 0.95 * s, cx + 0.75 * s, cy + 0.05 * s],
          start=300, end=210, fill=color, width=9)


def _mask(d, cx, cy, s, color=WHITE):
    """A flat domino mask: band with two eye holes."""
    d.rounded_rectangle([cx - 0.85 * s, cy - 0.35 * s, cx + 0.85 * s,
                         cy + 0.35 * s], radius=int(0.2 * s), fill=color)
    d.ellipse([cx - 0.5 * s, cy - 0.12 * s, cx - 0.15 * s, cy + 0.12 * s],
              fill=NAVY)
    d.ellipse([cx + 0.15 * s, cy - 0.12 * s, cx + 0.5 * s, cy + 0.12 * s],
              fill=NAVY)
    d.line([(cx - 0.85 * s, cy), (cx - 1.15 * s, cy)], fill=color, width=6)
    d.line([(cx + 0.85 * s, cy), (cx + 1.15 * s, cy)], fill=color, width=6)


def _dice(d, cx, cy, s, color=WHITE):
    """A die showing one pip (unlucky roll)."""
    d.rounded_rectangle([cx - 0.7 * s, cy - 0.7 * s, cx + 0.7 * s,
                         cy + 0.7 * s], radius=int(0.18 * s), fill=color)
    _dot(d, cx, cy, 0.16 * s, RED)


def _power(d, cx, cy, s, color=WHITE):
    """Power button: broken ring + vertical bar."""
    d.arc([cx - 0.7 * s, cy - 0.7 * s, cx + 0.7 * s, cy + 0.7 * s],
          start=60, end=480, fill=color, width=9)
    d.line([(cx, cy - 0.85 * s), (cx, cy - 0.1 * s)], fill=color, width=9)


def _bone(d, cx, cy, s, color=WHITE):
    """A fossil bone: bar + two knobs at each end."""
    d.rectangle([cx - 0.6 * s, cy - 0.14 * s, cx + 0.6 * s, cy + 0.14 * s],
                fill=color)
    for dx, dy in ((-0.6, -0.2), (-0.6, 0.2), (0.6, -0.2), (0.6, 0.2)):
        _dot(d, cx + dx * s, cy + dy * s, 0.16 * s, color)


def _frame(d, cx, cy, s, color=WHITE):
    """A framed picture on a wall: frame + mountain scene inside."""
    d.rectangle([cx - 0.85 * s, cy - 0.7 * s, cx + 0.85 * s, cy + 0.7 * s],
                outline=color, width=8)
    _mountain(d, cx, cy + 0.15 * s, 0.45 * s, SKY)
    _dot(d, cx + 0.45 * s, cy - 0.3 * s, 0.09 * s, GOLD)


def _plug(d, cx, cy, s, color=WHITE):
    """Unplugged plug (left) and socket (right), gap between them."""
    d.rounded_rectangle([cx - 1.1 * s, cy - 0.4 * s, cx - 0.3 * s,
                         cy + 0.4 * s], radius=int(0.15 * s), fill=color)
    d.line([(cx - 0.3 * s, cy - 0.2 * s), (cx + 0.05 * s, cy - 0.2 * s)],
           fill=color, width=7)
    d.line([(cx - 0.3 * s, cy + 0.2 * s), (cx + 0.05 * s, cy + 0.2 * s)],
           fill=color, width=7)
    d.rectangle([cx + 0.35 * s, cy - 0.55 * s, cx + 1.1 * s, cy + 0.55 * s],
                outline=SKY, width=7)
    _dot(d, cx + 0.72 * s, cy - 0.18 * s, 0.07 * s, SKY)
    _dot(d, cx + 0.72 * s, cy + 0.18 * s, 0.07 * s, SKY)


def _recycle(d, cx, cy, s, color=GREEN):
    """Three chasing arrows in a triangle (recycle mark)."""
    for k in range(3):
        a0 = math.radians(k * 120 - 90)
        a1 = math.radians(k * 120 + 10 - 90)
        x0, y0 = cx + 0.75 * s * math.cos(a0), cy + 0.75 * s * math.sin(a0)
        x1, y1 = cx + 0.75 * s * math.cos(a1), cy + 0.75 * s * math.sin(a1)
        d.line([(x0, y0), (x1, y1)], fill=color, width=9)
        am = math.radians(k * 120 + 55 - 90)
        hx, hy = cx + 0.75 * s * math.cos(am), cy + 0.75 * s * math.sin(am)
        px, py = -math.sin(am), math.cos(am)
        d.polygon([(hx + 0.22 * s * math.cos(am), hy + 0.22 * s * math.sin(am)),
                   (hx + px * 0.16 * s, hy + py * 0.16 * s),
                   (hx - px * 0.16 * s, hy - py * 0.16 * s)], fill=color)


def _door(d, cx, cy, s, color=WHITE):
    """An open door: frame + swung-open panel."""
    d.rectangle([cx - 0.7 * s, cy - 0.95 * s, cx + 0.7 * s, cy + 0.95 * s],
                outline=color, width=8)
    d.polygon([(cx - 0.7 * s, cy - 0.95 * s), (cx - 0.05 * s, cy - 0.7 * s),
               (cx - 0.05 * s, cy + 0.95 * s), (cx - 0.7 * s, cy + 0.95 * s)],
              fill=SKY)
    _dot(d, cx - 0.18 * s, cy + 0.1 * s, 0.07 * s, GOLD)


def _footprint(d, cx, cy, s, color=WHITE):
    """One footprint: heel ellipse + four toe dots."""
    d.ellipse([cx - 0.3 * s, cy - 0.1 * s, cx + 0.3 * s, cy + 0.7 * s],
              fill=color)
    for dx in (-0.3, -0.1, 0.1, 0.3):
        _dot(d, cx + dx * s, cy - 0.35 * s, 0.09 * s, color)



# ------------------------------------------------------------------ pre-
def _w_preview(d, cx, cy, s):
    # a trailer: TV screen with a play button, seen before the film
    tv(d, cx, cy - 0.1 * s, 0.9 * s)
    _play(d, cx, cy - 0.1 * s, 0.45 * s, GOLD)
    _dot(d, cx - 1.1 * s, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_prepare(d, cx, cy, s):
    # getting ready beforehand: checklist on a clipboard
    clipboard(d, cx - 0.15 * s, cy + 0.05 * s, 0.85 * s)
    check(d, cx + 0.75 * s, cy - 0.55 * s, 0.32 * s, GREEN)
    _dot(d, cx - 1.05 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_previous(d, cx, cy, s):
    # the one before: calendar with an arrow pointing back
    calendar(d, cx + 0.2 * s, cy + 0.1 * s, 0.8 * s)
    arrow_left(d, cx - 1.25 * s, cx - 0.35 * s, cy - 0.75 * s, GOLD)
    _dot(d, cx + 1.05 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_prevent(d, cx, cy, s):
    # stop it before it happens: shield standing in front of a figure
    figure(d, cx + 0.45 * s, cy + 0.15 * s, 0.75 * s, SKY)
    shield(d, cx - 0.45 * s, cy, 0.75 * s, WHITE)
    _dot(d, cx + 1.05 * s, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_prefer(d, cx, cy, s):
    # like one more than the other: scales tipped toward the heart
    d.line([(cx, cy - 0.9 * s), (cx, cy + 0.9 * s)], fill=WHITE, width=8)
    d.line([(cx - 1.0 * s, cy - 0.9 * s), (cx + 1.0 * s, cy - 0.9 * s)],
           fill=WHITE, width=8)
    d.line([(cx - 1.0 * s, cy - 0.9 * s), (cx - 1.0 * s, cy - 0.35 * s)],
           fill=WHITE, width=6)
    d.line([(cx + 1.0 * s, cy - 0.9 * s), (cx + 1.0 * s, cy - 0.35 * s)],
           fill=WHITE, width=6)
    heart(d, cx - 1.0 * s, cy + 0.05 * s, 0.4 * s, RED)
    book(d, cx + 1.0 * s, cy + 0.05 * s, 0.4 * s, SKY)
    d.line([(cx - 1.0 * s, cy - 0.9 * s), (cx - 1.0 * s, cy + 0.35 * s)],
           fill=GOLD, width=6)


def _w_present(d, cx, cy, s):
    # now / here: a clock (the present moment) with a green check
    clock(d, cx - 0.1 * s, cy, 0.85 * s)
    check(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s, GREEN)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_preserve(d, cx, cy, s):
    # keep safe beforehand: a sealed box under lock
    box(d, cx - 0.1 * s, cy + 0.15 * s, 0.8 * s)
    lock(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_pretend(d, cx, cy, s):
    # acting a part: a figure wearing a mask
    figure(d, cx, cy + 0.15 * s, 0.9 * s, WHITE)
    _mask(d, cx, cy - 0.55 * s, 0.42 * s, SKY)
    _dot(d, cx + 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_preventive(d, cx, cy, s):
    # preventing in advance: shield with a medical cross
    shield(d, cx, cy, 0.9 * s, WHITE)
    _plus(d, cx, cy, 0.45 * s, GREEN, 9)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_preface(d, cx, cy, s):
    # the words before the book: an open book, page "1"
    book(d, cx, cy + 0.1 * s, 0.9 * s)
    txt(d, cx, cy - 0.35 * s, '1', 52, GOLD)
    arrow_left(d, cx - 1.2 * s, cx - 0.45 * s, cy + 0.8 * s, SKY)


def _w_prehistoric(d, cx, cy, s):
    # before history: a cave arch with a fossil bone
    _arch(d, cx, cy + 0.1 * s, 0.95 * s)
    _bone(d, cx, cy + 0.55 * s, 0.5 * s, CREAM)
    _dot(d, cx + 1.05 * s, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_prejudge(d, cx, cy, s):
    # judging before the facts: scales tipped while the clock runs
    scale(d, cx - 0.1 * s, cy + 0.15 * s, 0.75 * s)
    clock(d, cx + 0.85 * s, cy - 0.75 * s, 0.35 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_prepaid(d, cx, cy, s):
    # paid in advance: a coin moving forward to a document
    coin(d, cx - 0.6 * s, cy - 0.1 * s, 0.45 * s, GOLD)
    arrow_right(d, cx - 0.05 * s, cx + 0.55 * s, cy - 0.1 * s, GOLD)
    doc(d, cx + 0.85 * s, cy + 0.1 * s, 0.5 * s)
    check(d, cx + 0.85 * s, cy + 0.1 * s, 0.25 * s, GREEN)


def _w_preschool(d, cx, cy, s):
    # before school: a small house with toy blocks
    house(d, cx - 0.3 * s, cy + 0.2 * s, 0.8 * s)
    d.rectangle([cx + 0.55 * s, cy + 0.35 * s, cx + 0.95 * s, cy + 0.75 * s],
                fill=GOLD)
    d.rectangle([cx + 0.55 * s, cy - 0.1 * s, cx + 0.95 * s, cy + 0.3 * s],
                fill=SKY)
    d.polygon([(cx + 0.55 * s, cy - 0.1 * s), (cx + 0.95 * s, cy - 0.1 * s),
               (cx + 0.75 * s, cy - 0.5 * s)], fill=RED)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pretest(d, cx, cy, s):
    # a test before the real one: paper + pencil, clock behind
    doc(d, cx - 0.15 * s, cy + 0.05 * s, 0.85 * s)
    pencil(d, cx + 0.8 * s, cy - 0.5 * s, 0.4 * s)
    clock(d, cx + 0.85 * s, cy + 0.65 * s, 0.32 * s)


def _w_prewar(d, cx, cy, s):
    # before the war: a calendar with a sword laid aside, arrow back
    calendar(d, cx, cy + 0.25 * s, 0.75 * s)
    d.line([(cx - 1.1 * s, cy - 0.75 * s), (cx - 0.2 * s, cy - 0.75 * s)],
           fill=SKY, width=7)
    d.polygon([(cx - 1.1 * s, cy - 0.75 * s), (cx - 0.85 * s, cy - 0.95 * s),
               (cx - 0.85 * s, cy - 0.55 * s)], fill=SKY)
    _dot(d, cx + 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_preheat(d, cx, cy, s):
    # heating beforehand: a pot over a flame, clock beside it
    flame(d, cx - 0.35 * s, cy + 0.55 * s, 0.6 * s, ORANGE)
    d.rectangle([cx - 0.85 * s, cy - 0.35 * s, cx + 0.15 * s, cy + 0.25 * s],
                fill=WHITE)
    d.line([(cx - 0.85 * s, cy - 0.35 * s), (cx + 0.15 * s, cy - 0.35 * s)],
           fill=NAVY, width=5)
    clock(d, cx + 0.8 * s, cy - 0.55 * s, 0.35 * s)
    wind_lines(d, cx - 0.35 * s, cy - 0.75 * s, 0.4 * s, 1, SKY)


def _w_pregame(d, cx, cy, s):
    # before the match: a trophy with a clock
    trophy(d, cx - 0.2 * s, cy + 0.15 * s, 0.85 * s)
    clock(d, cx + 0.85 * s, cy - 0.7 * s, 0.35 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_preplan(d, cx, cy, s):
    # planning ahead: calendar + pencil + check
    calendar(d, cx - 0.15 * s, cy + 0.1 * s, 0.8 * s)
    pencil(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s)
    check(d, cx + 0.8 * s, cy + 0.6 * s, 0.3 * s, GREEN)


def _w_precook(d, cx, cy, s):
    # cooking in advance: a pot steaming over a flame
    flame(d, cx, cy + 0.6 * s, 0.6 * s, ORANGE)
    d.rectangle([cx - 0.8 * s, cy - 0.5 * s, cx + 0.8 * s, cy + 0.2 * s],
                fill=WHITE)
    d.ellipse([cx - 0.8 * s, cy - 0.6 * s, cx + 0.8 * s, cy - 0.3 * s],
              fill=SKY)
    wind_lines(d, cx, cy - 0.85 * s, 0.45 * s, 1, WHITE)
    sprout(d, cx + 0.95 * s, cy + 0.55 * s, 0.3 * s)


def _w_preselect(d, cx, cy, s):
    # choosing beforehand: three boxes, the first one checked
    for i, dx in enumerate((-0.85, 0, 0.85)):
        box(d, cx + dx * s, cy + 0.1 * s, 0.45 * s,
            GOLD if i == 0 else WHITE)
    check(d, cx - 0.85 * s, cy - 0.75 * s, 0.3 * s, GREEN)
    arrow_right(d, cx - 1.2 * s, cx + 1.2 * s, cy + 0.85 * s, SKY)


# ------------------------------------------------------------------ un-
def _w_unhappy(d, cx, cy, s):
    # not happy: a face with a frown and a tear
    _face(d, cx, cy, 0.9 * s, 'frown')
    drop(d, cx + 0.85 * s, cy + 0.35 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_unlucky(d, cx, cy, s):
    # no luck: a die showing one, crossed out
    _dice(d, cx, cy, 0.9 * s)
    redx(d, cx + 0.75 * s, cy - 0.75 * s, 0.35 * s)
    _dot(d, cx - 1.05 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_uncommon(d, cx, cy, s):
    # rare: three same circles and one different gold triangle
    for dx in (-0.9, -0.3, 0.3):
        d.ellipse([cx + dx * s - 0.22 * s, cy - 0.22 * s,
                   cx + dx * s + 0.22 * s, cy + 0.22 * s], fill=WHITE)
    d.polygon([(cx + 0.9 * s, cy - 0.3 * s), (cx + 0.65 * s, cy + 0.25 * s),
               (cx + 1.15 * s, cy + 0.25 * s)], fill=GOLD)
    _dot(d, cx, cy + 0.8 * s, 0.09 * s, SKY)


def _w_unable(d, cx, cy, s):
    # cannot do it: a figure blocked from lifting a box
    figure(d, cx - 0.45 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    box(d, cx + 0.6 * s, cy + 0.3 * s, 0.55 * s, SKY)
    redx(d, cx + 0.6 * s, cy - 0.6 * s, 0.35 * s)


def _w_uncertain(d, cx, cy, s):
    # not sure: a figure at a fork, two ways open
    figure(d, cx, cy + 0.35 * s, 0.75 * s, WHITE)
    arrow_left(d, cx - 1.2 * s, cx - 0.3 * s, cy - 0.6 * s, SKY)
    arrow_right(d, cx + 0.3 * s, cx + 1.2 * s, cy - 0.6 * s, GOLD)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, GOLD)


def _w_unclear(d, cx, cy, s):
    # not clear: an eye behind fog
    eye(d, cx - 0.1 * s, cy + 0.15 * s, 0.8 * s)
    cloud(d, cx + 0.25 * s, cy - 0.55 * s, 0.55 * s, SKY)
    wind_lines(d, cx, cy + 0.85 * s, 0.5 * s, 1, WHITE)


def _w_unfair(d, cx, cy, s):
    # not fair: scales tipped hard to one side
    d.line([(cx, cy - 0.9 * s), (cx, cy + 0.9 * s)], fill=WHITE, width=8)
    d.line([(cx - 1.05 * s, cy - 0.55 * s), (cx + 1.05 * s, cy - 1.1 * s)],
           fill=WHITE, width=8)
    d.polygon([(cx - 1.05 * s - 0.4 * s, cy - 0.25 * s),
               (cx - 1.05 * s + 0.4 * s, cy - 0.25 * s),
               (cx - 1.05 * s, cy + 0.3 * s)], outline=GOLD, width=6)
    d.polygon([(cx + 1.05 * s - 0.4 * s, cy - 0.8 * s),
               (cx + 1.05 * s + 0.4 * s, cy - 0.8 * s),
               (cx + 1.05 * s, cy - 0.25 * s)], outline=WHITE, width=6)
    _dot(d, cx, cy - 1.0 * s, 0.09 * s, RED)


def _w_unfriendly(d, cx, cy, s):
    # not friendly: two figures turned away from each other
    figure(d, cx - 0.6 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    figure(d, cx + 0.6 * s, cy + 0.1 * s, 0.75 * s, SKY)
    arrow_left(d, cx - 1.25 * s, cx - 0.75 * s, cy - 0.75 * s, WHITE)
    arrow_right(d, cx + 0.75 * s, cx + 1.25 * s, cy - 0.75 * s, SKY)
    redx(d, cx, cy - 0.7 * s, 0.3 * s)


def _w_unhealthy(d, cx, cy, s):
    # not healthy: a figure with a crossed-out heart
    figure(d, cx - 0.35 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    heart(d, cx + 0.7 * s, cy - 0.45 * s, 0.4 * s, RED)
    redx(d, cx + 0.7 * s, cy - 0.45 * s, 0.45 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_unkind(d, cx, cy, s):
    # not kind: one figure pushing the other away
    figure(d, cx - 0.55 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    figure(d, cx + 0.6 * s, cy + 0.1 * s, 0.8 * s, SKY)
    arrow_right(d, cx + 0.05 * s, cx + 0.45 * s, cy - 0.3 * s, RED)
    _face(d, cx + 0.6 * s, cy - 0.75 * s, 0.3 * s, 'frown')
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_unknown(d, cx, cy, s):
    # not known: a magnifier over a blank, hollow figure
    d.ellipse([cx - 0.35 * s, cy - 0.95 * s, cx + 0.35 * s, cy - 0.25 * s],
              outline=WHITE, width=7)
    d.rounded_rectangle([cx - 0.4 * s, cy - 0.2 * s, cx + 0.4 * s,
                         cy + 0.9 * s], radius=int(0.16 * s),
                        outline=WHITE, width=7)
    mag(d, cx + 0.7 * s, cy - 0.35 * s, 0.45 * s, GOLD)
    dots(d, cx - 0.6 * s, cy + 0.85 * s, 0.5 * s, 3, SKY)


def _w_unnecessary(d, cx, cy, s):
    # not needed: a box crossed out
    box(d, cx, cy + 0.1 * s, 0.85 * s)
    redx(d, cx, cy + 0.1 * s, 0.7 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_unpleasant(d, cx, cy, s):
    # not pleasant: a frowning face with stink lines
    _face(d, cx, cy - 0.05 * s, 0.85 * s, 'frown')
    wind_lines(d, cx - 0.85 * s, cy - 0.7 * s, 0.4 * s, -1, SKY)
    wind_lines(d, cx + 0.85 * s, cy - 0.7 * s, 0.4 * s, 1, SKY)
    _dot(d, cx, cy + 0.95 * s, 0.09 * s, GOLD)


def _w_unsafe(d, cx, cy, s):
    # not safe: a cracked shield
    shield(d, cx, cy, 0.9 * s, WHITE)
    d.line([(cx - 0.1 * s, cy - 0.7 * s), (cx + 0.25 * s, cy - 0.2 * s),
            (cx - 0.05 * s, cy + 0.2 * s), (cx + 0.3 * s, cy + 0.65 * s)],
           fill=RED, width=7)
    redx(d, cx + 0.8 * s, cy - 0.7 * s, 0.3 * s)


def _w_unusual(d, cx, cy, s):
    # seldom seen: one gold figure standing out in a crowd
    fig3(d, cx, cy + 0.1 * s, 0.85 * s)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, GOLD)


def _w_unwelcome(d, cx, cy, s):
    # not welcomed: a closed door with a red X
    _door(d, cx, cy, 0.85 * s)
    redx(d, cx + 0.55 * s, cy - 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_unwise(d, cx, cy, s):
    # not wise: a crossed-out light bulb over a head
    figure(d, cx, cy + 0.3 * s, 0.8 * s, WHITE)
    bulb(d, cx, cy - 0.75 * s, 0.4 * s, GOLD)
    redx(d, cx, cy - 0.75 * s, 0.45 * s)


def _w_unaware(d, cx, cy, s):
    # not noticing: a figure with closed eyes as a bell rings by
    figure(d, cx - 0.2 * s, cy + 0.2 * s, 0.85 * s, WHITE)
    d.line([(cx - 0.45 * s, cy - 0.62 * s), (cx - 0.05 * s, cy - 0.62 * s)],
           fill=NAVY, width=5)
    _dot(d, cx + 0.75 * s, cy - 0.6 * s, 0.1 * s, GOLD)
    wind_lines(d, cx + 0.75 * s, cy - 0.6 * s, 0.35 * s, 1, GOLD)


def _w_unbelievable(d, cx, cy, s):
    # hard to believe: a figure with wide eyes, arms thrown up
    figure(d, cx, cy + 0.25 * s, 0.85 * s, WHITE)
    d.ellipse([cx - 0.35 * s, cy - 0.75 * s, cx - 0.05 * s, cy - 0.45 * s],
              fill=WHITE)
    d.ellipse([cx + 0.05 * s, cy - 0.75 * s, cx + 0.35 * s, cy - 0.45 * s],
              fill=WHITE)
    _dot(d, cx - 0.2 * s, cy - 0.6 * s, 0.06 * s, NAVY)
    _dot(d, cx + 0.2 * s, cy - 0.6 * s, 0.06 * s, NAVY)
    d.line([(cx - 0.28 * s, cy - 0.05 * s), (cx - 0.6 * s, cy - 0.7 * s)],
           fill=WHITE, width=7)
    d.line([(cx + 0.28 * s, cy - 0.05 * s), (cx + 0.6 * s, cy - 0.7 * s)],
           fill=WHITE, width=7)
    _dot(d, cx + 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_uncertainly(d, cx, cy, s):
    # in an unsure way: a figure on a wavy, wavering path
    road_h(d, cx, cy + 0.45 * s, 0.9 * s)
    waves(d, cx, cy + 0.45 * s, 0.9 * s, SKY, 3, 6)
    figure(d, cx, cy - 0.25 * s, 0.75 * s, WHITE)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_unequal(d, cx, cy, s):
    # not equal: two bars of very different heights, crossed out
    _bars(d, cx, cy, 1.0 * s, heights=(0.25, 0.95, 0.35), color=WHITE)
    redx(d, cx + 0.7 * s, cy - 0.7 * s, 0.35 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_unfit(d, cx, cy, s):
    # not fitting: a round peg that will not go into a square hole
    d.rectangle([cx - 0.75 * s, cy - 0.2 * s, cx + 0.05 * s, cy + 0.6 * s],
                outline=WHITE, width=7)
    d.ellipse([cx + 0.35 * s, cy - 0.55 * s, cx + 1.05 * s, cy + 0.15 * s],
              fill=SKY)
    redx(d, cx + 0.7 * s, cy - 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_untrue(d, cx, cy, s):
    # not true: a speech bubble crossed out
    speech(d, cx - 0.1 * s, cy + 0.05 * s, 0.9 * s)
    redx(d, cx + 0.7 * s, cy - 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ re-
def _w_return(d, cx, cy, s):
    # go back / give back: a U-turn arrow over a box
    box(d, cx, cy + 0.45 * s, 0.6 * s)
    _uturn(d, cx, cy - 0.25 * s, 0.8 * s, GOLD)
    _dot(d, cx + 1.05 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_repeat(d, cx, cy, s):
    # do it again: a loop arrow with a "2"
    _loop_arrow(d, cx, cy, 0.9 * s, GOLD)
    txt(d, cx, cy, '2', 64, WHITE)
    _dot(d, cx - 1.05 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_review(d, cx, cy, s):
    # look again: a book with an eye above it
    book(d, cx, cy + 0.25 * s, 0.85 * s)
    eye(d, cx, cy - 0.6 * s, 0.4 * s)
    _loop_arrow(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s, GOLD)


def _w_rebuild(d, cx, cy, s):
    # build again: buildings with a loop arrow
    buildings(d, cx, cy + 0.25 * s, 0.85 * s)
    _loop_arrow(d, cx + 0.75 * s, cy - 0.65 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_recall(d, cx, cy, s):
    # call back to mind: a thought bubble with a light bulb
    figure(d, cx - 0.5 * s, cy + 0.35 * s, 0.8 * s, WHITE)
    _bubble(d, cx + 0.55 * s, cy - 0.55 * s, 0.5 * s, WHITE)
    bulb(d, cx + 0.55 * s, cy - 0.55 * s, 0.28 * s, GOLD)


def _w_recharge(d, cx, cy, s):
    # charge again: a battery with a bolt
    _battery(d, cx, cy, 0.95 * s)
    arrow_up(d, cx + 1.05 * s, cy + 0.3 * s, cy - 0.7 * s, GREEN)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_recheck(d, cx, cy, s):
    # check again: a document with a check and a loop arrow
    doc(d, cx - 0.15 * s, cy + 0.1 * s, 0.85 * s)
    check(d, cx - 0.15 * s, cy + 0.1 * s, 0.4 * s, GREEN)
    _loop_arrow(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s, GOLD)


def _w_recite(d, cx, cy, s):
    # say from memory: a figure speaking from a book
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    book(d, cx + 0.55 * s, cy + 0.45 * s, 0.5 * s, SKY)
    speech(d, cx + 0.35 * s, cy - 0.6 * s, 0.45 * s, WHITE)
    music_note(d, cx + 0.35 * s, cy - 0.6 * s, 0.2 * s, GOLD)


def _w_reconsider(d, cx, cy, s):
    # think again: a thought bubble with a loop arrow
    figure(d, cx - 0.5 * s, cy + 0.35 * s, 0.8 * s, WHITE)
    _bubble(d, cx + 0.55 * s, cy - 0.55 * s, 0.5 * s, WHITE)
    _loop_arrow(d, cx + 0.55 * s, cy - 0.55 * s, 0.3 * s, GOLD)


def _w_record(d, cx, cy, s):
    # keep it in the heart (recordari): a document, pencil and heart
    doc(d, cx - 0.15 * s, cy + 0.05 * s, 0.85 * s)
    pencil(d, cx + 0.8 * s, cy - 0.5 * s, 0.4 * s)
    heart(d, cx - 0.15 * s, cy + 0.05 * s, 0.3 * s, RED)


def _w_recover(d, cx, cy, s):
    # get well again: a figure with a rising heart
    figure(d, cx - 0.2 * s, cy + 0.3 * s, 0.8 * s, WHITE)
    heart(d, cx + 0.65 * s, cy - 0.35 * s, 0.35 * s, RED)
    arrow_up(d, cx + 0.65 * s, cy + 0.05 * s, cy - 0.65 * s, GREEN)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_recycle(d, cx, cy, s):
    # use again in a cycle: the three-arrow recycle mark over a bottle
    _recycle(d, cx, cy - 0.15 * s, 0.85 * s, GREEN)
    bottle(d, cx, cy + 0.75 * s, 0.35 * s, SKY)


def _w_redo(d, cx, cy, s):
    # do it over: a crossed-out paper with a loop arrow
    doc(d, cx - 0.15 * s, cy + 0.1 * s, 0.85 * s)
    redx(d, cx - 0.15 * s, cy + 0.1 * s, 0.4 * s)
    _loop_arrow(d, cx + 0.85 * s, cy - 0.65 * s, 0.32 * s, GOLD)


def _w_reenter(d, cx, cy, s):
    # enter again: an open door with an arrow going in
    _door(d, cx, cy, 0.85 * s)
    arrow_right(d, cx - 1.2 * s, cx - 0.45 * s, cy + 0.2 * s, GOLD)
    _dot(d, cx + 1.05 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_refill(d, cx, cy, s):
    # fill again: drops falling into a bottle
    bottle(d, cx, cy + 0.25 * s, 0.8 * s, SKY)
    drop(d, cx - 0.2 * s, cy - 0.75 * s, 0.35 * s, SKY)
    drop(d, cx + 0.3 * s, cy - 0.45 * s, 0.25 * s, SKY)
    arrow_down(d, cx, cy - 0.95 * s, cy - 0.4 * s, GOLD)


def _w_reflect(d, cx, cy, s):
    # bend back (light): a ray hitting a mirror and bouncing back
    d.line([(cx - 1.1 * s, cy + 0.6 * s), (cx + 1.1 * s, cy + 0.6 * s)],
           fill=SKY, width=9)
    d.line([(cx - 0.7 * s, cy - 0.8 * s), (cx, cy + 0.6 * s)],
           fill=GOLD, width=8)
    d.line([(cx, cy + 0.6 * s), (cx + 0.7 * s, cy - 0.8 * s)],
           fill=GOLD, width=8)
    sun(d, cx - 0.85 * s, cy - 0.85 * s, 0.3 * s)
    _dot(d, cx + 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_refuse(d, cx, cy, s):
    # push back: a figure holding out a hand, crossed out
    figure(d, cx - 0.4 * s, cy + 0.15 * s, 0.85 * s, WHITE)
    d.line([(cx - 0.1 * s, cy - 0.1 * s), (cx + 0.55 * s, cy - 0.1 * s)],
           fill=WHITE, width=9)
    d.ellipse([cx + 0.5 * s, cy - 0.3 * s, cx + 0.85 * s, cy + 0.1 * s],
              fill=WHITE)
    redx(d, cx + 0.75 * s, cy - 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_reopen(d, cx, cy, s):
    # open again: an open door with sun rays coming through
    _door(d, cx, cy, 0.85 * s)
    sun(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_repair(d, cx, cy, s):
    # fix again: a gear with a wrench
    gear(d, cx - 0.2 * s, cy + 0.1 * s, 0.85 * s)
    _wrench(d, cx + 0.75 * s, cy - 0.45 * s, 0.45 * s, GOLD)
    _dot(d, cx - 1.05 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_replay(d, cx, cy, s):
    # play again: a play button inside a ring, with a loop arrow
    ring(d, cx, cy, 0.85 * s, WHITE, 8)
    _play(d, cx - 0.05 * s, cy, 0.5 * s, GOLD)
    _loop_arrow(d, cx + 0.8 * s, cy - 0.75 * s, 0.3 * s, SKY)


def _w_restart(d, cx, cy, s):
    # start again: a power button with a bolt
    _power(d, cx, cy, 0.85 * s)
    _bolt(d, cx, cy, 0.4 * s, GOLD)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_retreat(d, cx, cy, s):
    # pull back: a figure walking away, footprints behind
    figure(d, cx + 0.3 * s, cy + 0.1 * s, 0.85 * s, WHITE)
    arrow_left(d, cx - 1.2 * s, cx - 0.35 * s, cy - 0.6 * s, GOLD)
    _footprint(d, cx - 0.7 * s, cy + 0.6 * s, 0.35 * s, SKY)
    _footprint(d, cx - 0.25 * s, cy + 0.75 * s, 0.3 * s, SKY)


# ------------------------------------------------------------------ dis-
def _w_disagree(d, cx, cy, s):
    # against agreement: two figures facing off, red X between them
    figure(d, cx - 0.6 * s, cy + 0.15 * s, 0.75 * s, WHITE)
    figure(d, cx + 0.6 * s, cy + 0.15 * s, 0.75 * s, SKY)
    speech(d, cx - 0.6 * s, cy - 0.75 * s, 0.35 * s, WHITE)
    speech(d, cx + 0.6 * s, cy - 0.75 * s, 0.35 * s, SKY)
    redx(d, cx, cy - 0.45 * s, 0.3 * s)


def _w_disappear(d, cx, cy, s):
    # vanish: a figure fading into dots and wind
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    _dot(d, cx + 0.45 * s, cy - 0.3 * s, 0.1 * s, SKY)
    _dot(d, cx + 0.75 * s, cy + 0.05 * s, 0.07 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.4 * s, 0.05 * s, SKY)
    wind_lines(d, cx + 0.6 * s, cy - 0.7 * s, 0.4 * s, 1, WHITE)


def _w_dishonest(d, cx, cy, s):
    # not honest: crooked speech — a wavy, crossed-out speech line
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    speech(d, cx + 0.45 * s, cy - 0.55 * s, 0.45 * s, WHITE)
    d.line([(cx + 0.15 * s, cy - 0.55 * s), (cx + 0.45 * s, cy - 0.7 * s),
            (cx + 0.75 * s, cy - 0.4 * s)], fill=RED, width=6)
    redx(d, cx + 0.45 * s, cy - 0.55 * s, 0.3 * s)


def _w_disable(d, cx, cy, s):
    # make unable: a gear crossed out
    gear(d, cx, cy, 0.9 * s)
    redx(d, cx, cy, 0.7 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_disadvantage(d, cx, cy, s):
    # no advantage: scales tipped down, red arrow falling
    scale(d, cx - 0.1 * s, cy + 0.05 * s, 0.8 * s)
    arrow_down(d, cx + 0.95 * s, cy - 0.85 * s, cy + 0.1 * s, RED)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_disapprove(d, cx, cy, s):
    # against approval: a thumb-down hand
    d.line([(cx, cy + 0.85 * s), (cx, cy - 0.1 * s)], fill=WHITE, width=10)
    d.ellipse([cx - 0.45 * s, cy - 0.55 * s, cx + 0.45 * s, cy + 0.15 * s],
              fill=WHITE)
    d.line([(cx, cy + 0.15 * s), (cx + 0.25 * s, cy + 0.55 * s)],
           fill=WHITE, width=9)
    d.polygon([(cx + 0.25 * s, cy + 0.55 * s), (cx + 0.55 * s, cy + 0.55 * s),
               (cx + 0.25 * s, cy + 0.85 * s)], fill=WHITE)
    redx(d, cx + 0.75 * s, cy - 0.6 * s, 0.35 * s)


def _w_disconnect(d, cx, cy, s):
    # unplug: plug and socket pulled apart
    _plug(d, cx, cy, 0.9 * s)
    redx(d, cx, cy - 0.75 * s, 0.3 * s)
    _dot(d, cx, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_discourage(d, cx, cy, s):
    # take courage away: a slumped figure under a down arrow
    figure(d, cx, cy + 0.3 * s, 0.85 * s, SKY)
    _face(d, cx, cy - 0.65 * s, 0.32 * s, 'frown')
    arrow_down(d, cx + 0.95 * s, cy - 0.8 * s, cy + 0.1 * s, RED)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dishonesty(d, cx, cy, s):
    # the state of not being honest: a mask, crossed out
    _mask(d, cx, cy - 0.1 * s, 0.85 * s, WHITE)
    redx(d, cx, cy - 0.1 * s, 0.7 * s)
    coin(d, cx + 0.85 * s, cy + 0.7 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.05 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_dislike(d, cx, cy, s):
    # against liking: a heart crossed out
    heart(d, cx, cy, 0.9 * s, RED)
    redx(d, cx, cy, 0.75 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dismiss(d, cx, cy, s):
    # send away: a megaphone and figures walking off
    megaphone(d, cx - 0.55 * s, cy - 0.35 * s, 0.6 * s, GOLD)
    arrow_right(d, cx - 0.1 * s, cx + 0.9 * s, cy + 0.15 * s, WHITE)
    figure(d, cx + 0.55 * s, cy + 0.6 * s, 0.45 * s, SKY)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_disobey(d, cx, cy, s):
    # against obeying: a figure walking the opposite way from a sign
    sign_board(d, cx - 0.6 * s, cy - 0.35 * s, 0.6 * s)
    figure(d, cx + 0.5 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    arrow_right(d, cx + 0.05 * s, cx + 1.15 * s, cy - 0.55 * s, RED)
    redx(d, cx - 0.6 * s, cy - 0.35 * s, 0.35 * s)


def _w_disorder(d, cx, cy, s):
    # no order: books and blocks scattered every way
    book(d, cx - 0.6 * s, cy - 0.5 * s, 0.5 * s, WHITE)
    d.rectangle([cx + 0.2 * s, cy - 0.6 * s, cx + 0.8 * s, cy - 0.2 * s],
                fill=SKY)
    d.rectangle([cx - 0.9 * s, cy + 0.3 * s, cx - 0.3 * s, cy + 0.7 * s],
                fill=GOLD)
    box(d, cx + 0.5 * s, cy + 0.5 * s, 0.45 * s, WHITE)
    _loop_arrow(d, cx, cy + 0.1 * s, 0.55 * s, RED)


def _w_display(d, cx, cy, s):
    # spread out to show: a framed picture under an eye
    _frame(d, cx, cy + 0.25 * s, 0.85 * s)
    eye(d, cx, cy - 0.75 * s, 0.35 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_displease(d, cx, cy, s):
    # make angry: a frowning face with red anger marks
    _face(d, cx, cy, 0.85 * s, 'frown')
    d.line([(cx - 0.7 * s, cy - 0.85 * s), (cx - 0.45 * s, cy - 0.6 * s),
            (cx - 0.2 * s, cy - 0.85 * s)], fill=RED, width=6)
    d.line([(cx + 0.2 * s, cy - 0.85 * s), (cx + 0.45 * s, cy - 0.6 * s),
            (cx + 0.7 * s, cy - 0.85 * s)], fill=RED, width=6)
    _dot(d, cx, cy + 0.95 * s, 0.09 * s, GOLD)


def _w_disqualify(d, cx, cy, s):
    # take the qualification away: a trophy crossed out
    trophy(d, cx, cy + 0.1 * s, 0.9 * s)
    redx(d, cx, cy + 0.1 * s, 0.7 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_disrespect(d, cx, cy, s):
    # no respect: a crown crossed out
    _crown(d, cx, cy, 0.85 * s)
    redx(d, cx, cy, 0.7 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dissatisfied(d, cx, cy, s):
    # not satisfied: an empty, tipped cup and a frown
    d.polygon([(cx - 0.6 * s, cy - 0.3 * s), (cx + 0.6 * s, cy - 0.3 * s),
               (cx + 0.35 * s, cy + 0.5 * s), (cx - 0.35 * s, cy + 0.5 * s)],
              outline=WHITE, width=8)
    d.line([(cx - 0.6 * s, cy - 0.3 * s), (cx + 0.6 * s, cy - 0.3 * s)],
           fill=WHITE, width=6)
    _face(d, cx + 0.65 * s, cy - 0.6 * s, 0.35 * s, 'frown')
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_distrust(d, cx, cy, s):
    # no trust: two figures apart, a shield with a crack between them
    figure(d, cx - 0.65 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    figure(d, cx + 0.65 * s, cy + 0.2 * s, 0.7 * s, SKY)
    shield(d, cx, cy - 0.55 * s, 0.4 * s, WHITE)
    d.line([(cx - 0.1 * s, cy - 0.85 * s), (cx + 0.1 * s, cy - 0.5 * s),
            (cx - 0.05 * s, cy - 0.25 * s)], fill=RED, width=5)
    redx(d, cx, cy + 0.55 * s, 0.3 * s)


def _w_disturb(d, cx, cy, s):
    # stir up trouble: a reader interrupted by a loud figure
    book(d, cx - 0.45 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    figure(d, cx + 0.55 * s, cy + 0.1 * s, 0.7 * s, SKY)
    d.line([(cx + 0.1 * s, cy - 0.7 * s), (cx + 0.35 * s, cy - 0.45 * s),
            (cx + 0.6 * s, cy - 0.7 * s)], fill=RED, width=6)
    wind_lines(d, cx + 0.55 * s, cy - 0.75 * s, 0.35 * s, 1, GOLD)


def _w_divide(d, cx, cy, s):
    # cut apart: one circle split into two halves with a gap
    d.pieslice([cx - 0.95 * s, cy - 0.8 * s, cx - 0.05 * s, cy + 0.8 * s],
               90, 270, fill=WHITE)
    d.pieslice([cx + 0.05 * s, cy - 0.8 * s, cx + 0.95 * s, cy + 0.8 * s],
               270, 90, fill=SKY)
    arrow_left(d, cx - 1.2 * s, cx - 0.95 * s, cy + 0.95 * s, WHITE)
    arrow_right(d, cx + 0.95 * s, cx + 1.2 * s, cy + 0.95 * s, SKY)


def _w_divorce(d, cx, cy, s):
    # turn apart: two figures walking opposite ways, a split heart
    figure(d, cx - 0.65 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    figure(d, cx + 0.65 * s, cy + 0.2 * s, 0.7 * s, SKY)
    arrow_left(d, cx - 1.25 * s, cx - 0.85 * s, cy - 0.6 * s, WHITE)
    arrow_right(d, cx + 0.85 * s, cx + 1.25 * s, cy - 0.6 * s, SKY)
    heart(d, cx, cy - 0.55 * s, 0.3 * s, RED)
    d.line([(cx, cy - 0.85 * s), (cx, cy - 0.25 * s)], fill=NAVY, width=5)


def _w_disagreeable(d, cx, cy, s):
    # unpleasant person/mood: a frowning face under a grey cloud
    _face(d, cx, cy + 0.2 * s, 0.8 * s, 'frown')
    cloud(d, cx, cy - 0.75 * s, 0.6 * s, SKY)
    drop(d, cx - 0.4 * s, cy - 0.35 * s, 0.22 * s, SKY)
    drop(d, cx + 0.4 * s, cy - 0.3 * s, 0.22 * s, SKY)


# ------------------------------------------------------------------ over-
def _w_overcome(d, cx, cy, s):
    # come over it: a figure climbing a mountain, flag on top
    _mountain(d, cx, cy + 0.2 * s, 0.95 * s)
    figure(d, cx - 0.25 * s, cy - 0.35 * s, 0.5 * s, GOLD)
    flag(d, cx + 0.45 * s, cy - 0.55 * s, 0.45 * s, RED)
    _dot(d, cx - 1.05 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_overlook(d, cx, cy, s):
    # look over (and miss): an eye whose gaze passes above a small paper
    eye(d, cx - 0.2 * s, cy - 0.5 * s, 0.55 * s)
    arrow_right(d, cx - 0.5 * s, cx + 1.1 * s, cy - 0.5 * s, GOLD)
    doc(d, cx + 0.2 * s, cy + 0.55 * s, 0.4 * s, SKY)
    redx(d, cx + 0.2 * s, cy + 0.55 * s, 0.3 * s)


def _w_overnight(d, cx, cy, s):
    # across the night: a moon over a house
    moon(d, cx + 0.7 * s, cy - 0.6 * s, 0.35 * s)
    house(d, cx - 0.15 * s, cy + 0.25 * s, 0.85 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy + 0.8 * s, 0.09 * s, SKY)


def _w_overall(d, cx, cy, s):
    # covering everything: a globe ringed by a band
    globe(d, cx, cy, 0.8 * s, SKY)
    d.ellipse([cx - 1.05 * s, cy - 0.45 * s, cx + 1.05 * s, cy + 0.45 * s],
              outline=GOLD, width=8)
    _dot(d, cx, cy - 1.0 * s, 0.09 * s, GOLD)


def _w_overseas(d, cx, cy, s):
    # over the sea: a plane flying above waves
    plane(d, cx, cy - 0.45 * s, 0.8 * s)
    waves(d, cx, cy + 0.6 * s, 0.9 * s, SKY, 3, 6)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_overtake(d, cx, cy, s):
    # pass by going over: two cars, one pulling ahead
    car(d, cx - 0.45 * s, cy + 0.35 * s, 0.55 * s, SKY)
    car(d, cx + 0.45 * s, cy - 0.25 * s, 0.55 * s, WHITE)
    arrow_right(d, cx - 0.2 * s, cx + 1.15 * s, cy - 0.75 * s, GOLD)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_overflow(d, cx, cy, s):
    # flow over the edge: a cup spilling drops
    cup(d, cx, cy + 0.1 * s, 0.85 * s)
    drop(d, cx - 0.55 * s, cy - 0.7 * s, 0.3 * s, SKY)
    drop(d, cx + 0.55 * s, cy - 0.6 * s, 0.3 * s, SKY)
    waves(d, cx, cy + 0.85 * s, 0.7 * s, SKY, 3, 6)
    _dot(d, cx + 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_overlap(d, cx, cy, s):
    # lie over each other: two offset rectangles overlapping
    d.rounded_rectangle([cx - 1.0 * s, cy - 0.7 * s, cx + 0.2 * s,
                         cy + 0.5 * s], radius=int(0.12 * s), fill=WHITE)
    d.rounded_rectangle([cx - 0.2 * s, cy - 0.5 * s, cx + 1.0 * s,
                         cy + 0.7 * s], radius=int(0.12 * s), fill=SKY)
    d.rounded_rectangle([cx - 0.2 * s, cy - 0.5 * s, cx + 0.2 * s,
                         cy + 0.5 * s], radius=int(0.1 * s), fill=GOLD)


def _w_overpass(d, cx, cy, s):
    # a bridge over a road: bridge arc with a train passing below
    bridge(d, cx, cy - 0.25 * s, 0.9 * s)
    road_h(d, cx, cy + 0.75 * s, 0.9 * s)
    train(d, cx - 0.35 * s, cy + 0.75 * s, 0.45 * s, SKY)


def _w_oversea(d, cx, cy, s):
    # across the sea: a ship sailing over waves toward a globe
    ship(d, cx - 0.25 * s, cy + 0.1 * s, 0.85 * s)
    globe(d, cx + 0.85 * s, cy - 0.6 * s, 0.35 * s, SKY)
    arrow_right(d, cx - 0.2 * s, cx + 0.55 * s, cy - 0.75 * s, GOLD)


def _w_overhang(d, cx, cy, s):
    # jut out above: a roof edge sticking out, a drop falling from it
    d.polygon([(cx - 1.0 * s, cy - 0.2 * s), (cx + 1.0 * s, cy - 0.2 * s),
               (cx + 0.6 * s, cy - 0.9 * s), (cx - 0.6 * s, cy - 0.9 * s)],
              fill=WHITE)
    d.rectangle([cx - 0.7 * s, cy - 0.2 * s, cx - 0.5 * s, cy + 0.9 * s],
                fill=SKY)
    d.rectangle([cx + 0.5 * s, cy - 0.2 * s, cx + 0.7 * s, cy + 0.9 * s],
                fill=SKY)
    drop(d, cx + 0.85 * s, cy + 0.35 * s, 0.3 * s, SKY)
    arrow_down(d, cx + 0.85 * s, cy - 0.1 * s, cy + 0.5 * s, GOLD)


def _w_overland(d, cx, cy, s):
    # over land: a road running past mountains
    _mountain(d, cx - 0.55 * s, cy - 0.1 * s, 0.6 * s, WHITE)
    _mountain(d, cx + 0.55 * s, cy - 0.1 * s, 0.6 * s, SKY)
    road_h(d, cx, cy + 0.65 * s, 0.95 * s)
    car(d, cx, cy + 0.65 * s, 0.4 * s, GOLD)


def _w_overbridge(d, cx, cy, s):
    # a footbridge over a road: bridge arc, a walker on top, road below
    bridge(d, cx, cy - 0.3 * s, 0.9 * s)
    figure(d, cx, cy - 0.75 * s, 0.45 * s, GOLD)
    road_h(d, cx, cy + 0.7 * s, 0.95 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_overarch(d, cx, cy, s):
    # cover with an arch: a stone arch over a sprout
    _arch(d, cx, cy - 0.1 * s, 0.95 * s)
    sprout(d, cx, cy + 0.55 * s, 0.45 * s)
    _dot(d, cx + 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_overfly(d, cx, cy, s):
    # fly over: a plane above a cloud
    plane(d, cx, cy - 0.55 * s, 0.85 * s)
    cloud(d, cx - 0.2 * s, cy + 0.55 * s, 0.7 * s, WHITE)
    arrow_right(d, cx - 1.1 * s, cx + 1.1 * s, cy - 0.55 * s, GOLD)


def _w_overleap(d, cx, cy, s):
    # leap over: a figure jumping a hurdle, arc of motion above
    d.line([(cx - 0.7 * s, cy + 0.5 * s), (cx + 0.7 * s, cy + 0.5 * s)],
           fill=WHITE, width=8)
    d.line([(cx - 0.7 * s, cy + 0.5 * s), (cx - 0.7 * s, cy + 0.95 * s)],
           fill=WHITE, width=7)
    d.line([(cx + 0.7 * s, cy + 0.5 * s), (cx + 0.7 * s, cy + 0.95 * s)],
           fill=WHITE, width=7)
    figure(d, cx, cy - 0.25 * s, 0.6 * s, GOLD)
    d.arc([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.3 * s],
          start=200, end=340, fill=SKY, width=6)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_overreach(d, cx, cy, s):
    # reach too far: an arm stretching past a limit line
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    d.line([(cx - 0.25 * s, cy - 0.2 * s), (cx + 0.85 * s, cy - 0.2 * s)],
           fill=WHITE, width=9)
    d.ellipse([cx + 0.8 * s, cy - 0.4 * s, cx + 1.1 * s, cy],
              fill=WHITE)
    d.line([(cx + 0.45 * s, cy - 0.85 * s), (cx + 0.45 * s, cy + 0.85 * s)],
           fill=RED, width=6)
    redx(d, cx + 0.85 * s, cy - 0.65 * s, 0.3 * s)


def _w_overrun(d, cx, cy, s):
    # run past the limit: a runner crossing a line, red flag beyond
    road_h(d, cx, cy + 0.5 * s, 0.95 * s)
    figure(d, cx - 0.2 * s, cy - 0.05 * s, 0.75 * s, WHITE)
    d.line([(cx + 0.55 * s, cy - 0.85 * s), (cx + 0.55 * s, cy + 0.85 * s)],
           fill=RED, width=6)
    arrow_right(d, cx - 0.9 * s, cx + 1.1 * s, cy - 0.55 * s, GOLD)
    flag(d, cx + 0.8 * s, cy - 0.35 * s, 0.4 * s, RED)


def _w_overstep(d, cx, cy, s):
    # step over a line: a footprint crossing a red line
    d.line([(cx - 1.1 * s, cy + 0.3 * s), (cx + 1.1 * s, cy + 0.3 * s)],
           fill=RED, width=7)
    _footprint(d, cx - 0.35 * s, cy - 0.35 * s, 0.55 * s, WHITE)
    _footprint(d, cx + 0.4 * s, cy - 0.1 * s, 0.55 * s, SKY)
    _dot(d, cx, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_overthrow(d, cx, cy, s):
    # throw down (a ruler): a crown toppling, pushed by a figure
    figure(d, cx - 0.6 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _crown(d, cx + 0.45 * s, cy - 0.25 * s, 0.55 * s)
    arrow_down(d, cx + 0.45 * s, cy - 0.75 * s, cy + 0.15 * s, RED)
    d.line([(cx - 0.25 * s, cy - 0.2 * s), (cx + 0.1 * s, cy - 0.2 * s)],
           fill=WHITE, width=8)


def _w_overturn(d, cx, cy, s):
    # turn upside down: a capsized boat (hull up) on waves
    d.polygon([(cx - 0.95 * s, cy - 0.5 * s), (cx + 0.95 * s, cy - 0.5 * s),
               (cx + 0.6 * s, cy + 0.05 * s), (cx - 0.6 * s, cy + 0.05 * s)],
              fill=WHITE)
    d.line([(cx, cy - 0.5 * s), (cx, cy + 0.55 * s)], fill=WHITE, width=8)
    d.polygon([(cx, cy + 0.15 * s), (cx + 0.4 * s, cy + 0.55 * s),
               (cx, cy + 0.55 * s)], fill=SKY)
    waves(d, cx, cy + 0.75 * s, 0.9 * s, SKY, 3, 6)
    _loop_arrow(d, cx + 0.85 * s, cy - 0.75 * s, 0.3 * s, GOLD)


def _w_overcast(d, cx, cy, s):
    # sky covered: the sun hidden behind a cloud
    sun(d, cx - 0.25 * s, cy - 0.3 * s, 0.55 * s)
    cloud(d, cx + 0.15 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    cloud(d, cx - 0.55 * s, cy + 0.45 * s, 0.5 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_overgrow(d, cx, cy, s):
    # grow over everything: a house half-covered by a big plant
    house(d, cx - 0.2 * s, cy + 0.3 * s, 0.75 * s)
    sprout(d, cx + 0.55 * s, cy - 0.35 * s, 0.6 * s)
    tree(d, cx - 0.85 * s, cy - 0.2 * s, 0.55 * s, GREEN)
    d.line([(cx - 0.6 * s, cy + 0.6 * s), (cx + 0.6 * s, cy - 0.2 * s)],
           fill=GREEN, width=6)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_pre(d, cx, cy, s):
    """pre- thumbnail: a calendar with an arrow pointing back."""
    calendar(d, cx + 0.15 * s, cy + 0.15 * s, 0.75 * s)
    arrow_left(d, cx - 1.15 * s, cx - 0.35 * s, cy - 0.8 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_un(d, cx, cy, s):
    """un- thumbnail: a figure crossed out (not)."""
    figure(d, cx, cy + 0.1 * s, 0.85 * s, WHITE)
    redx(d, cx, cy + 0.1 * s, 0.7 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_re(d, cx, cy, s):
    """re- thumbnail: a loop arrow (again)."""
    _loop_arrow(d, cx, cy, 0.85 * s, GOLD)
    box(d, cx, cy + 0.05 * s, 0.4 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _p_prefix_dis(d, cx, cy, s):
    """dis- thumbnail: two figures turned apart, red X between."""
    figure(d, cx - 0.6 * s, cy + 0.15 * s, 0.7 * s, WHITE)
    figure(d, cx + 0.6 * s, cy + 0.15 * s, 0.7 * s, SKY)
    redx(d, cx, cy - 0.55 * s, 0.3 * s)
    _dot(d, cx, cy + 0.95 * s, 0.09 * s, GOLD)


def _p_prefix_over(d, cx, cy, s):
    """over- thumbnail: an arrow arcing over a box."""
    box(d, cx, cy + 0.4 * s, 0.55 * s)
    d.arc([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.4 * s],
          start=180, end=360, fill=GOLD, width=9)
    d.polygon([(cx + 0.9 * s, cy - 0.25 * s), (cx + 0.9 * s, cy + 0.25 * s),
               (cx + 1.25 * s, cy)], fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ registry
PICTOS = {
    'preview': _w_preview, 'prepare': _w_prepare,
    'previous': _w_previous, 'prevent': _w_prevent,
    'prefer': _w_prefer, 'present': _w_present,
    'preserve': _w_preserve, 'pretend': _w_pretend,
    'preventive': _w_preventive, 'preface': _w_preface,
    'prehistoric': _w_prehistoric, 'prejudge': _w_prejudge,
    'prepaid': _w_prepaid, 'preschool': _w_preschool,
    'pretest': _w_pretest, 'prewar': _w_prewar,
    'preheat': _w_preheat, 'pregame': _w_pregame,
    'preplan': _w_preplan, 'precook': _w_precook,
    'preselect': _w_preselect,
    'unhappy': _w_unhappy, 'unlucky': _w_unlucky,
    'uncommon': _w_uncommon, 'unable': _w_unable,
    'uncertain': _w_uncertain, 'unclear': _w_unclear,
    'unfair': _w_unfair, 'unfriendly': _w_unfriendly,
    'unhealthy': _w_unhealthy, 'unkind': _w_unkind,
    'unknown': _w_unknown, 'unnecessary': _w_unnecessary,
    'unpleasant': _w_unpleasant, 'unsafe': _w_unsafe,
    'unusual': _w_unusual, 'unwelcome': _w_unwelcome,
    'unwise': _w_unwise, 'unaware': _w_unaware,
    'unbelievable': _w_unbelievable, 'uncertainly': _w_uncertainly,
    'unequal': _w_unequal, 'unfit': _w_unfit, 'untrue': _w_untrue,
    'return': _w_return, 'repeat': _w_repeat, 'review': _w_review,
    'rebuild': _w_rebuild, 'recall': _w_recall,
    'recharge': _w_recharge, 'recheck': _w_recheck,
    'recite': _w_recite, 'reconsider': _w_reconsider,
    'record': _w_record, 'recover': _w_recover,
    'recycle': _w_recycle, 'redo': _w_redo, 'reenter': _w_reenter,
    'refill': _w_refill, 'reflect': _w_reflect, 'refuse': _w_refuse,
    'reopen': _w_reopen, 'repair': _w_repair, 'replay': _w_replay,
    'restart': _w_restart, 'retreat': _w_retreat,
    'disagree': _w_disagree, 'disappear': _w_disappear,
    'dishonest': _w_dishonest, 'disable': _w_disable,
    'disadvantage': _w_disadvantage, 'disapprove': _w_disapprove,
    'disconnect': _w_disconnect, 'discourage': _w_discourage,
    'dishonesty': _w_dishonesty, 'dislike': _w_dislike,
    'dismiss': _w_dismiss, 'disobey': _w_disobey,
    'disorder': _w_disorder, 'display': _w_display,
    'displease': _w_displease, 'disqualify': _w_disqualify,
    'disrespect': _w_disrespect, 'dissatisfied': _w_dissatisfied,
    'distrust': _w_distrust, 'disturb': _w_disturb,
    'divide': _w_divide, 'divorce': _w_divorce,
    'disagreeable': _w_disagreeable,
    'overcome': _w_overcome, 'overlook': _w_overlook,
    'overnight': _w_overnight, 'overall': _w_overall,
    'overseas': _w_overseas, 'overtake': _w_overtake,
    'overflow': _w_overflow, 'overlap': _w_overlap,
    'overpass': _w_overpass, 'oversea': _w_oversea,
    'overhang': _w_overhang, 'overland': _w_overland,
    'overbridge': _w_overbridge, 'overarch': _w_overarch,
    'overfly': _w_overfly, 'overleap': _w_overleap,
    'overreach': _w_overreach, 'overrun': _w_overrun,
    'overstep': _w_overstep, 'overthrow': _w_overthrow,
    'overturn': _w_overturn, 'overcast': _w_overcast,
    'overgrow': _w_overgrow,
    'prefix-pre': _p_prefix_pre, 'prefix-un': _p_prefix_un,
    'prefix-re': _p_prefix_re, 'prefix-dis': _p_prefix_dis,
    'prefix-over': _p_prefix_over,
}
