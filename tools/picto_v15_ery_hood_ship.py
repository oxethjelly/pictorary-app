#!/usr/bin/env python3
"""Pictograms for Pictorary v1.5.0 — 2級 suffixes -ery, -hood, -ship
(Batch 2, group D: 67 words + 3 thumbnails).

Style: same flat pictogram style as picto_v11/v12/v14 (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.

Each fn(d, cx, cy, s): draws one meaning-picture centred at (cx, cy).
s is the half-width unit; the picture spans roughly cx +/- 1.6*s.

Meanings follow gemini-output-grade-pre2-suffix-run2-part2.md (-ery)
and part3.md (-hood, -ship) with tools/batch2-decisions.md applied:
-ery video = bakery/gallery/pottery (library/factory DROPPED);
gallery = gall- + -ery, pottery = pott- + -ery, pantry = pan + -try,
entry = ent- + -ry.

Motifs:
  -ery: the place / the thing itself (shop, gallery, pot, gears...).
  -hood: a stage of life or a state of being (figures, often with a
        heart; abstract states get a concrete emblem: dice for
        likelihood, speech+X for falsehood).
  -ship: a relation / role between people (two figures, heart,
        handshake, card, trophy...).

Render: tools/render_v15_ery_hood_ship.py (same crop/pad/resize as
render_v14.py).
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
star = V.star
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
    """Smile arc on a figure head (figure head centre is cy - 0.59*s)."""
    d.arc([cx - 0.13 * s, cy - 0.68 * s, cx + 0.13 * s, cy - 0.42 * s],
          start=0, end=180, fill=color, width=5)


def _frown(d, cx, cy, s, color=NAVY):
    d.arc([cx - 0.13 * s, cy - 0.62 * s, cx + 0.13 * s, cy - 0.36 * s],
          start=180, end=360, fill=color, width=5)


def _arms_up(d, cx, cy, s, color=WHITE, w=7):
    d.line([(cx - 0.28 * s, cy - 0.1 * s), (cx - 0.62 * s, cy - 0.75 * s)],
           fill=color, width=w)
    d.line([(cx + 0.28 * s, cy - 0.1 * s), (cx + 0.62 * s, cy - 0.75 * s)],
           fill=color, width=w)


def _flower(d, cx, cy, s, petal=RED):
    """Small flat flower: 5 petals + gold centre."""
    for dx, dy in ((0.0, -0.5), (0.48, -0.15), (0.3, 0.4),
                   (-0.3, 0.4), (-0.48, -0.15)):
        d.ellipse([cx + (dx - 0.24) * s, cy + (dy - 0.24) * s,
                   cx + (dx + 0.24) * s, cy + (dy + 0.24) * s], fill=petal)
    d.ellipse([cx - 0.2 * s, cy - 0.2 * s, cx + 0.2 * s, cy + 0.2 * s],
              fill=GOLD)


def _shop(d, cx, cy, s):
    """Storefront: wall, striped awning, door, window."""
    d.rectangle([cx - 1.1 * s, cy - 0.35 * s, cx + 1.1 * s, cy + 0.95 * s],
                fill=WHITE)
    # striped awning
    d.rectangle([cx - 1.25 * s, cy - 0.75 * s, cx + 1.25 * s, cy - 0.35 * s],
                fill=GOLD)
    for i in range(5):
        x0 = cx - 1.25 * s + i * 0.5 * s
        d.rectangle([x0, cy - 0.75 * s, x0 + 0.25 * s, cy - 0.35 * s],
                    fill=WHITE)
    # door + window
    d.rectangle([cx - 0.75 * s, cy + 0.05 * s, cx - 0.15 * s, cy + 0.95 * s],
                fill=SKY)
    d.rectangle([cx + 0.15 * s, cy + 0.05 * s, cx + 0.85 * s, cy + 0.55 * s],
                fill=SKY)
    d.line([(cx + 0.5 * s, cy + 0.05 * s), (cx + 0.5 * s, cy + 0.55 * s)],
           fill=WHITE, width=4)
    d.line([(cx + 0.15 * s, cy + 0.3 * s), (cx + 0.85 * s, cy + 0.3 * s)],
           fill=WHITE, width=4)


def _bread(d, cx, cy, s, color=GOLD):
    """A loaf of bread: ellipse + two slashes."""
    d.ellipse([cx - 0.55 * s, cy - 0.3 * s, cx + 0.55 * s, cy + 0.3 * s],
              fill=color)
    for dx in (-0.2, 0.15):
        d.line([(cx + (dx - 0.12) * s, cy - 0.12 * s),
                (cx + (dx + 0.12) * s, cy + 0.12 * s)], fill=NAVY, width=4)


def _vase(d, cx, cy, s, color=WHITE):
    """A pot / vase: narrow neck, round body, flat base."""
    d.rectangle([cx - 0.22 * s, cy - 0.75 * s, cx + 0.22 * s, cy - 0.35 * s],
                fill=color)
    d.ellipse([cx - 0.55 * s, cy - 0.45 * s, cx + 0.55 * s, cy + 0.55 * s],
              fill=color)
    d.rectangle([cx - 0.35 * s, cy + 0.4 * s, cx + 0.35 * s, cy + 0.65 * s],
                fill=color)


def _dice(d, cx, cy, s, pips=((0, 0),), color=WHITE):
    """One die with the given pips (dx, dy in -0.22..0.22)."""
    d.rounded_rectangle([cx - 0.5 * s, cy - 0.5 * s, cx + 0.5 * s, cy + 0.5 * s],
                        radius=int(0.12 * s), fill=color)
    for dx, dy in pips:
        d.ellipse([cx + (dx - 0.09) * s, cy + (dy - 0.09) * s,
                   cx + (dx + 0.09) * s, cy + (dy + 0.09) * s], fill=NAVY)


def _hammer(d, cx, cy, s, color=GOLD):
    """A hammer, head up-left, handle down-right."""
    d.line([(cx - 0.1 * s, cy - 0.1 * s), (cx + 0.55 * s, cy + 0.65 * s)],
           fill=color, width=8)
    d.rectangle([cx - 0.55 * s, cy - 0.55 * s, cx + 0.35 * s, cy - 0.15 * s],
                fill=WHITE)


def _cap(d, cx, cy, s, color=WHITE):
    """Graduation cap: flat board + tassel."""
    d.polygon([(cx - 0.6 * s, cy - 0.1 * s), (cx, cy - 0.45 * s),
               (cx + 0.6 * s, cy - 0.1 * s), (cx, cy + 0.25 * s)], fill=color)
    d.line([(cx + 0.6 * s, cy - 0.1 * s), (cx + 0.6 * s, cy + 0.35 * s)],
           fill=GOLD, width=5)
    d.ellipse([cx + 0.5 * s, cy + 0.3 * s, cx + 0.7 * s, cy + 0.5 * s],
              fill=GOLD)


def _crown(d, cx, cy, s, color=GOLD):
    """A simple crown: zigzag band."""
    d.polygon([(cx - 0.55 * s, cy + 0.3 * s), (cx - 0.55 * s, cy - 0.2 * s),
               (cx - 0.28 * s, cy + 0.05 * s), (cx, cy - 0.35 * s),
               (cx + 0.28 * s, cy + 0.05 * s), (cx + 0.55 * s, cy - 0.2 * s),
               (cx + 0.55 * s, cy + 0.3 * s)], fill=color)


def _church(d, cx, cy, s, color=WHITE):
    """A small church: house body + steeple + cross."""
    d.rectangle([cx - 0.7 * s, cy - 0.1 * s, cx + 0.7 * s, cy + 0.8 * s],
                fill=color)
    d.polygon([(cx - 0.85 * s, cy - 0.1 * s), (cx, cy - 0.75 * s),
               (cx + 0.85 * s, cy - 0.1 * s)], fill=GOLD)
    d.rectangle([cx - 0.18 * s, cy + 0.25 * s, cx + 0.18 * s, cy + 0.8 * s],
                fill=SKY)
    d.line([(cx, cy - 1.15 * s), (cx, cy - 0.75 * s)], fill=GOLD, width=6)
    d.line([(cx - 0.18 * s, cy - 1.0 * s), (cx + 0.18 * s, cy - 1.0 * s)],
           fill=GOLD, width=6)


def _shirt(d, cx, cy, s, color=WHITE):
    """A T-shirt on a line."""
    d.polygon([(cx - 0.35 * s, cy - 0.5 * s), (cx + 0.35 * s, cy - 0.5 * s),
               (cx + 0.65 * s, cy - 0.2 * s), (cx + 0.4 * s, cy + 0.05 * s),
               (cx + 0.4 * s, cy + 0.55 * s), (cx - 0.4 * s, cy + 0.55 * s),
               (cx - 0.4 * s, cy + 0.05 * s), (cx - 0.65 * s, cy - 0.2 * s)],
              fill=color)


def _door(d, cx, cy, s, color=WHITE):
    """A front door: frame + panel + knob."""
    d.rectangle([cx - 0.55 * s, cy - 0.85 * s, cx + 0.55 * s, cy + 0.85 * s],
                fill=color)
    d.rectangle([cx - 0.4 * s, cy - 0.7 * s, cx + 0.4 * s, cy + 0.7 * s],
                outline=GOLD, width=5)
    d.ellipse([cx + 0.22 * s, cy - 0.08 * s, cx + 0.38 * s, cy + 0.08 * s],
              fill=GOLD)


def _sword(d, cx, cy, s, color=WHITE):
    """A sword, blade up."""
    d.polygon([(cx - 0.1 * s, cy - 0.85 * s), (cx + 0.1 * s, cy - 0.85 * s),
               (cx + 0.06 * s, cy + 0.25 * s), (cx - 0.06 * s, cy + 0.25 * s)],
              fill=color)
    d.rectangle([cx - 0.35 * s, cy + 0.25 * s, cx + 0.35 * s, cy + 0.4 * s],
                fill=GOLD)
    d.rectangle([cx - 0.07 * s, cy + 0.4 * s, cx + 0.07 * s, cy + 0.75 * s],
                fill=GOLD)


def _grapes(d, cx, cy, s, color=SKY):
    """A bunch of grapes: stacked circles + leaf."""
    for dx, dy in ((-0.25, -0.3), (0.25, -0.3), (0.0, -0.05),
                   (-0.25, 0.2), (0.25, 0.2), (0.0, 0.45)):
        d.ellipse([cx + (dx - 0.2) * s, cy + (dy - 0.2) * s,
                   cx + (dx + 0.2) * s, cy + (dy + 0.2) * s], fill=color)
    d.ellipse([cx + 0.15 * s, cy - 0.75 * s, cx + 0.55 * s, cy - 0.45 * s],
              fill=GREEN)
    d.line([(cx, cy - 0.5 * s), (cx + 0.15 * s, cy - 0.8 * s)],
           fill=GREEN, width=5)


def _mug(d, cx, cy, s, color=WHITE):
    """A beer mug with foam."""
    d.rectangle([cx - 0.5 * s, cy - 0.3 * s, cx + 0.5 * s, cy + 0.75 * s],
                fill=color)
    d.rectangle([cx - 0.5 * s, cy + 0.15 * s, cx + 0.5 * s, cy + 0.75 * s],
                fill=GOLD)
    for dx in (-0.3, 0.0, 0.3):
        d.ellipse([cx + (dx - 0.22) * s, cy - 0.62 * s,
                   cx + (dx + 0.22) * s, cy - 0.18 * s], fill=WHITE)
    d.arc([cx + 0.4 * s, cy - 0.15 * s, cx + 0.95 * s, cy + 0.55 * s],
          270, 90, fill=color, width=7)


def _barrel(d, cx, cy, s, color=GOLD):
    """A wooden barrel: rounded body + two bands."""
    d.rounded_rectangle([cx - 0.5 * s, cy - 0.55 * s, cx + 0.5 * s, cy + 0.55 * s],
                        radius=int(0.18 * s), fill=color)
    d.line([(cx - 0.5 * s, cy - 0.25 * s), (cx + 0.5 * s, cy - 0.25 * s)],
           fill=NAVY, width=5)
    d.line([(cx - 0.5 * s, cy + 0.25 * s), (cx + 0.5 * s, cy + 0.25 * s)],
           fill=NAVY, width=5)


def _chair(d, cx, cy, s, color=WHITE):
    """A simple wooden chair."""
    d.rectangle([cx - 0.5 * s, cy + 0.1 * s, cx + 0.5 * s, cy + 0.3 * s],
                fill=color)
    d.line([(cx - 0.45 * s, cy + 0.3 * s), (cx - 0.45 * s, cy + 0.85 * s)],
           fill=color, width=7)
    d.line([(cx + 0.45 * s, cy + 0.3 * s), (cx + 0.45 * s, cy + 0.85 * s)],
           fill=color, width=7)
    d.line([(cx - 0.5 * s, cy + 0.1 * s), (cx - 0.5 * s, cy - 0.7 * s)],
           fill=color, width=7)
    d.line([(cx + 0.5 * s, cy + 0.1 * s), (cx + 0.5 * s, cy - 0.7 * s)],
           fill=color, width=7)
    d.line([(cx - 0.5 * s, cy - 0.35 * s), (cx + 0.5 * s, cy - 0.35 * s)],
           fill=color, width=6)


def _mountain(d, cx, cy, s, color=GREEN):
    """A mountain with a white snow cap."""
    d.polygon([(cx - 1.1 * s, cy + 0.8 * s), (cx, cy - 0.8 * s),
               (cx + 1.1 * s, cy + 0.8 * s)], fill=color)
    d.polygon([(cx - 0.35 * s, cy - 0.3 * s), (cx, cy - 0.8 * s),
               (cx + 0.35 * s, cy - 0.3 * s)], fill=WHITE)


# ------------------------------------------------------------------ -ery video
def _w_bakery(d, cx, cy, s):
    # shop with a striped awning, bread in the window
    _shop(d, cx, cy - 0.15 * s, 0.85 * s)
    _bread(d, cx + 0.5 * s, cy + 0.2 * s, 0.42 * s)
    star(d, cx - 0.55 * s, cy - 0.95 * s, 0.2 * s)


def _w_gallery(d, cx, cy, s):
    # framed painting (star + mountain) with a viewer
    d.rectangle([cx - 1.05 * s, cy - 0.95 * s, cx + 0.45 * s, cy + 0.35 * s],
                outline=GOLD, width=8)
    star(d, cx - 0.3 * s, cy - 0.3 * s, 0.4 * s)
    d.polygon([(cx - 1.05 * s, cy + 0.35 * s), (cx - 0.55 * s, cy - 0.1 * s),
               (cx + 0.05 * s, cy + 0.35 * s)], fill=SKY)
    d.polygon([(cx - 0.35 * s, cy + 0.35 * s), (cx + 0.05 * s, cy + 0.0 * s),
               (cx + 0.45 * s, cy + 0.35 * s)], fill=GREEN)
    figure(d, cx + 0.95 * s, cy + 0.45 * s, 0.55 * s, WHITE)
    _smile(d, cx + 0.95 * s, cy + 0.45 * s, 0.55 * s)


def _w_pottery(d, cx, cy, s):
    # a vase on the potter's wheel, a second pot beside it
    d.ellipse([cx - 0.95 * s, cy + 0.55 * s, cx + 0.35 * s, cy + 0.95 * s],
              fill=GOLD)
    _vase(d, cx - 0.3 * s, cy - 0.35 * s, 0.75 * s)
    _vase(d, cx + 0.85 * s, cy + 0.35 * s, 0.45 * s, SKY)
    star(d, cx + 0.9 * s, cy - 0.85 * s, 0.2 * s)


# ------------------------------------------------------------------ -ery added
def _w_jewelry(d, cx, cy, s):
    # a necklace of gems + a ring with a diamond
    for dx, dy in ((-0.9, -0.4), (-0.55, 0.05), (0.0, 0.35),
                   (0.55, 0.05), (0.9, -0.4)):
        c = GOLD if abs(dx) < 0.6 else SKY
        d.polygon([(cx + dx * s, cy + (dy - 0.22) * s),
                   (cx + (dx + 0.2) * s, cy + dy * s),
                   (cx + dx * s, cy + (dy + 0.22) * s),
                   (cx + (dx - 0.2) * s, cy + dy * s)], fill=c)
    d.line([(cx - 0.9 * s, cy - 0.4 * s), (cx - 0.55 * s, cy + 0.05 * s),
            (cx, cy + 0.35 * s), (cx + 0.55 * s, cy + 0.05 * s),
            (cx + 0.9 * s, cy - 0.4 * s)], fill=GOLD, width=4)
    ring(d, cx, cy + 0.85 * s, 0.3 * s, GOLD, w=7)
    d.polygon([(cx, cy + 0.35 * s), (cx + 0.18 * s, cy + 0.55 * s),
               (cx, cy + 0.75 * s), (cx - 0.18 * s, cy + 0.55 * s)],
              fill=SKY)


def _w_machinery(d, cx, cy, s):
    # two interlocked gears
    gear(d, cx - 0.45 * s, cy - 0.2 * s, 0.7 * s)
    gear(d, cx + 0.55 * s, cy + 0.35 * s, 0.55 * s, SKY)
    star(d, cx + 0.85 * s, cy - 0.85 * s, 0.2 * s)


def _w_scenery(d, cx, cy, s):
    # mountain, sun, tree and a lake
    _mountain(d, cx - 0.15 * s, cy - 0.25 * s, 0.85 * s)
    sun(d, cx + 0.95 * s, cy - 0.85 * s, 0.3 * s)
    tree(d, cx - 1.05 * s, cy + 0.45 * s, 0.5 * s)
    d.ellipse([cx - 0.7 * s, cy + 0.7 * s, cx + 1.1 * s, cy + 1.0 * s],
              fill=SKY)


def _w_poetry(d, cx, cy, s):
    # an open book, a quill (pencil) and a star
    book(d, cx - 0.1 * s, cy + 0.15 * s, 0.9 * s)
    d.line([(cx + 0.55 * s, cy - 0.75 * s), (cx + 0.95 * s, cy - 0.15 * s)],
           fill=GOLD, width=7)
    d.polygon([(cx + 0.55 * s, cy - 0.75 * s), (cx + 0.75 * s, cy - 0.85 * s),
               (cx + 0.85 * s, cy - 0.55 * s)], fill=WHITE)
    star(d, cx - 0.95 * s, cy - 0.75 * s, 0.22 * s)
    heart(d, cx + 0.85 * s, cy + 0.7 * s, 0.28 * s, RED)


def _w_nursery(d, cx, cy, s):
    # a small child with toy blocks and a ball
    figure(d, cx - 0.35 * s, cy + 0.15 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.15 * s, 0.7 * s)
    for dx, dy, c in ((0.55, 0.75, GOLD), (0.95, 0.75, SKY),
                      (0.75, 0.35, RED)):
        d.rectangle([cx + (dx - 0.2) * s, cy + (dy - 0.2) * s,
                     cx + (dx + 0.2) * s, cy + (dy + 0.2) * s], fill=c)
    d.ellipse([cx - 1.15 * s, cy + 0.55 * s, cx - 0.55 * s, cy + 1.15 * s],
              fill=ORANGE)
    sun(d, cx + 0.85 * s, cy - 0.85 * s, 0.28 * s)


def _w_grocery(d, cx, cy, s):
    # a paper bag of groceries: apple + bread on top
    bag(d, cx, cy + 0.25 * s, 0.9 * s)
    d.ellipse([cx - 0.65 * s, cy - 0.55 * s, cx - 0.05 * s, cy + 0.05 * s],
              fill=RED)
    d.ellipse([cx - 0.4 * s, cy - 0.75 * s, cx - 0.2 * s, cy - 0.45 * s],
              fill=GREEN)
    _bread(d, cx + 0.45 * s, cy - 0.45 * s, 0.4 * s)
    star(d, cx + 0.95 * s, cy - 0.85 * s, 0.18 * s)


def _w_winery(d, cx, cy, s):
    # a wine bottle + a bunch of grapes
    bottle(d, cx - 0.55 * s, cy + 0.05 * s, 0.85 * s)
    _grapes(d, cx + 0.6 * s, cy + 0.15 * s, 0.7 * s)
    star(d, cx + 0.95 * s, cy - 0.8 * s, 0.18 * s)


def _w_brewery(d, cx, cy, s):
    # a mug of beer + a barrel
    _mug(d, cx - 0.45 * s, cy - 0.1 * s, 0.8 * s)
    _barrel(d, cx + 0.75 * s, cy + 0.4 * s, 0.55 * s)
    star(d, cx + 0.9 * s, cy - 0.85 * s, 0.18 * s)


def _w_fishery(d, cx, cy, s):
    # a fishing boat on the waves, a fish jumping
    boat(d, cx - 0.2 * s, cy + 0.1 * s, 0.9 * s)
    waves(d, cx, cy + 0.75 * s, 0.9 * s)
    fish(d, cx + 0.85 * s, cy - 0.55 * s, 0.5 * s)
    sun(d, cx - 1.0 * s, cy - 0.8 * s, 0.26 * s)


def _w_laundry(d, cx, cy, s):
    # a shirt and a cloth on a washing line, sun above
    d.line([(cx - 1.25 * s, cy - 0.55 * s), (cx + 1.25 * s, cy - 0.55 * s)],
           fill=WHITE, width=5)
    _shirt(d, cx - 0.5 * s, cy + 0.05 * s, 0.7 * s)
    d.rectangle([cx + 0.35 * s, cy - 0.15 * s, cx + 0.95 * s, cy + 0.55 * s],
                fill=SKY)
    sun(d, cx + 0.95 * s, cy - 0.95 * s, 0.28 * s)
    wind_lines(d, cx - 0.9 * s, cy + 0.85 * s, 0.5 * s)


def _w_pantry(d, cx, cy, s):
    # shelves with jars and a box of food
    for y in (-0.15, 0.55):
        d.line([(cx - 1.15 * s, cy + y * s), (cx + 1.15 * s, cy + y * s)],
               fill=GOLD, width=7)
    bottle(d, cx - 0.75 * s, cy - 0.55 * s, 0.4 * s)
    bottle(d, cx - 0.15 * s, cy - 0.55 * s, 0.4 * s, GOLD)
    bottle(d, cx + 0.45 * s, cy - 0.55 * s, 0.4 * s)
    box(d, cx + 0.75 * s, cy + 0.15 * s, 0.4 * s)
    _bread(d, cx - 0.55 * s, cy + 0.2 * s, 0.35 * s)


def _w_entry(d, cx, cy, s):
    # a door with a gold arrow pointing in
    _door(d, cx + 0.25 * s, cy, 0.85 * s)
    arrow_right(d, cx - 1.2 * s, cx - 0.45 * s, cy - 0.55 * s, GOLD)
    d.rectangle([cx - 0.3 * s, cy + 0.85 * s, cx + 0.8 * s, cy + 1.05 * s],
                fill=RED)
    star(d, cx - 1.0 * s, cy - 0.95 * s, 0.18 * s)


def _w_delivery(d, cx, cy, s):
    # a delivery van (car + box on top) driving right
    car(d, cx, cy + 0.25 * s, 0.9 * s)
    box(d, cx - 0.15 * s, cy - 0.55 * s, 0.45 * s, GOLD)
    wind_lines(d, cx - 1.15 * s, cy + 0.3 * s, 0.5 * s)
    arrow_right(d, cx + 0.85 * s, cx + 1.25 * s, cy - 0.55 * s, GOLD)


def _w_discovery(d, cx, cy, s):
    # a magnifier over a shining star
    star(d, cx - 0.1 * s, cy - 0.1 * s, 0.55 * s)
    mag(d, cx + 0.25 * s, cy - 0.2 * s, 0.75 * s)
    star(d, cx + 0.95 * s, cy - 0.85 * s, 0.2 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.16 * s, SKY)


def _w_robbery(d, cx, cy, s):
    # a masked figure running off with a money bag at night
    figure(d, cx - 0.2 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    d.rectangle([cx - 0.42 * s, cy - 0.42 * s, cx + 0.02 * s, cy - 0.22 * s],
                fill=RED)
    bag(d, cx + 0.75 * s, cy + 0.55 * s, 0.55 * s)
    coin(d, cx + 0.75 * s, cy + 0.05 * s, 0.22 * s)
    moon(d, cx + 0.9 * s, cy - 0.85 * s, 0.28 * s)
    wind_lines(d, cx - 1.1 * s, cy + 0.55 * s, 0.5 * s)


def _w_mystery(d, cx, cy, s):
    # a locked box under a magnifier, a puzzled figure
    box(d, cx - 0.25 * s, cy + 0.15 * s, 0.8 * s)
    lock(d, cx - 0.25 * s, cy - 0.15 * s, 0.45 * s)
    mag(d, cx + 0.75 * s, cy - 0.55 * s, 0.55 * s)
    figure(d, cx + 0.95 * s, cy + 0.65 * s, 0.45 * s, SKY)
    star(d, cx - 1.0 * s, cy - 0.85 * s, 0.2 * s, SKY)


def _w_bravery(d, cx, cy, s):
    # a figure standing tall with a shield, star above
    figure(d, cx - 0.25 * s, cy + 0.25 * s, 0.85 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.25 * s, 0.85 * s)
    _arms_up(d, cx - 0.25 * s, cy + 0.25 * s, 0.85 * s)
    shield(d, cx + 0.75 * s, cy + 0.35 * s, 0.55 * s, GOLD)
    star(d, cx + 0.55 * s, cy - 0.85 * s, 0.28 * s)
    sun(d, cx - 1.0 * s, cy - 0.8 * s, 0.26 * s)


def _w_slavery(d, cx, cy, s):
    # a figure bent under a heavy load, a chain at the ankle
    figure(d, cx - 0.1 * s, cy + 0.05 * s, 0.8 * s, WHITE)
    _frown(d, cx - 0.1 * s, cy + 0.05 * s, 0.8 * s)
    box(d, cx - 0.1 * s, cy - 0.75 * s, 0.55 * s, GOLD)
    ring(d, cx - 0.1 * s, cy + 0.95 * s, 0.22 * s, GOLD, w=7)
    d.line([(cx - 0.1 * s, cy + 0.75 * s), (cx - 0.1 * s, cy + 0.95 * s)],
           fill=GOLD, width=5)
    drop(d, cx - 0.85 * s, cy - 0.55 * s, 0.15 * s)

# ------------------------------------------------------------------ -hood video
def _w_childhood(d, cx, cy, s):
    # a small child playing with blocks and a ball
    figure(d, cx - 0.4 * s, cy + 0.1 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.1 * s, 0.65 * s)
    for dx, dy, c in ((0.45, 0.75, GOLD), (0.85, 0.75, SKY),
                      (0.65, 0.35, RED)):
        d.rectangle([cx + (dx - 0.2) * s, cy + (dy - 0.2) * s,
                     cx + (dx + 0.2) * s, cy + (dy + 0.2) * s], fill=c)
    d.ellipse([cx - 1.15 * s, cy + 0.6 * s, cx - 0.55 * s, cy + 1.2 * s],
              fill=ORANGE)
    sun(d, cx + 0.85 * s, cy - 0.85 * s, 0.28 * s)


def _w_neighborhood(d, cx, cy, s):
    # a row of three houses with a tree
    house(d, cx - 0.75 * s, cy + 0.15 * s, 0.55 * s)
    house(d, cx + 0.05 * s, cy - 0.05 * s, 0.7 * s, SKY)
    house(d, cx + 0.85 * s, cy + 0.15 * s, 0.55 * s)
    tree(d, cx - 1.2 * s, cy + 0.55 * s, 0.4 * s)
    sun(d, cx + 1.05 * s, cy - 0.85 * s, 0.26 * s)


def _w_brotherhood(d, cx, cy, s):
    # two figures side by side, a gold heart above them
    fig2(d, cx, cy + 0.35 * s, 0.9 * s)
    _smile(d, cx - 0.5 * s, cy + 0.35 * s, 0.62 * s)
    _smile(d, cx + 0.5 * s, cy + 0.35 * s, 0.62 * s)
    heart(d, cx, cy - 0.75 * s, 0.42 * s, GOLD)
    star(d, cx + 1.05 * s, cy - 0.8 * s, 0.18 * s)


# ------------------------------------------------------------------ -hood added
def _w_adulthood(d, cx, cy, s):
    # a grown figure with a briefcase, buildings behind
    buildings(d, cx, cy - 0.55 * s, 0.7 * s, SKY)
    figure(d, cx, cy + 0.35 * s, 0.8 * s, WHITE)
    _smile(d, cx, cy + 0.35 * s, 0.8 * s)
    bag(d, cx + 0.85 * s, cy + 0.65 * s, 0.45 * s)
    star(d, cx - 1.05 * s, cy - 0.85 * s, 0.18 * s)


def _w_boyhood(d, cx, cy, s):
    # a small boy with a ball and a star
    figure(d, cx - 0.25 * s, cy + 0.15 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.15 * s, 0.65 * s)
    d.ellipse([cx + 0.45 * s, cy + 0.45 * s, cx + 1.15 * s, cy + 1.15 * s],
              fill=ORANGE)
    star(d, cx + 0.85 * s, cy - 0.8 * s, 0.24 * s)
    star(d, cx - 1.0 * s, cy - 0.75 * s, 0.16 * s, SKY)


def _w_girlhood(d, cx, cy, s):
    # a small girl with a flower and a star
    figure(d, cx - 0.15 * s, cy + 0.15 * s, 0.65 * s, SKY)
    _smile(d, cx - 0.15 * s, cy + 0.15 * s, 0.65 * s)
    _flower(d, cx + 0.75 * s, cy + 0.55 * s, 0.45 * s)
    star(d, cx + 0.85 * s, cy - 0.8 * s, 0.24 * s)
    star(d, cx - 1.0 * s, cy - 0.75 * s, 0.16 * s)


def _w_babyhood(d, cx, cy, s):
    # a tiny baby in a crib, a bottle and the moon
    d.rectangle([cx - 1.0 * s, cy + 0.1 * s, cx + 0.6 * s, cy + 0.9 * s],
                outline=WHITE, width=6)
    for x in (-0.8, -0.4, 0.0, 0.4):
        d.line([(cx + x * s, cy + 0.1 * s), (cx + x * s, cy + 0.9 * s)],
               fill=WHITE, width=4)
    figure(d, cx - 0.2 * s, cy + 0.35 * s, 0.4 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.35 * s, 0.4 * s)
    bottle(d, cx + 0.95 * s, cy + 0.45 * s, 0.45 * s)
    moon(d, cx + 0.85 * s, cy - 0.8 * s, 0.28 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.18 * s)


def _w_motherhood(d, cx, cy, s):
    # a mother holding her baby, a heart above
    figure(d, cx - 0.3 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.2 * s, 0.8 * s)
    figure(d, cx + 0.55 * s, cy + 0.5 * s, 0.4 * s, SKY)
    _smile(d, cx + 0.55 * s, cy + 0.5 * s, 0.4 * s)
    heart(d, cx + 0.1 * s, cy - 0.8 * s, 0.35 * s, RED)
    _flower(d, cx - 1.05 * s, cy + 0.7 * s, 0.35 * s)


def _w_fatherhood(d, cx, cy, s):
    # a father with his child, a heart above
    figure(d, cx - 0.35 * s, cy + 0.15 * s, 0.85 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.15 * s, 0.85 * s)
    figure(d, cx + 0.55 * s, cy + 0.45 * s, 0.5 * s, SKY)
    _smile(d, cx + 0.55 * s, cy + 0.45 * s, 0.5 * s)
    heart(d, cx + 0.1 * s, cy - 0.85 * s, 0.35 * s, GOLD)
    star(d, cx + 1.05 * s, cy - 0.7 * s, 0.16 * s)


def _w_parenthood(d, cx, cy, s):
    # two parents and a child between them, a heart above
    fig2(d, cx, cy + 0.15 * s, 0.75 * s)
    _smile(d, cx - 0.42 * s, cy + 0.15 * s, 0.52 * s)
    _smile(d, cx + 0.42 * s, cy + 0.15 * s, 0.52 * s)
    figure(d, cx, cy + 0.75 * s, 0.35 * s, GOLD)
    _smile(d, cx, cy + 0.75 * s, 0.35 * s)
    heart(d, cx, cy - 0.85 * s, 0.32 * s, RED)


def _w_sisterhood(d, cx, cy, s):
    # two figures side by side, a heart and a flower
    fig2(d, cx, cy + 0.35 * s, 0.9 * s, SKY, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.35 * s, 0.62 * s)
    _smile(d, cx + 0.5 * s, cy + 0.35 * s, 0.62 * s)
    heart(d, cx, cy - 0.75 * s, 0.42 * s, RED)
    _flower(d, cx + 1.05 * s, cy + 0.65 * s, 0.3 * s)


def _w_womanhood(d, cx, cy, s):
    # a woman in a dress with a flower
    figure(d, cx, cy + 0.05 * s, 0.8 * s, SKY)
    _smile(d, cx, cy + 0.05 * s, 0.8 * s)
    d.polygon([(cx - 0.32 * s, cy + 0.55 * s), (cx + 0.32 * s, cy + 0.55 * s),
               (cx + 0.65 * s, cy + 1.0 * s), (cx - 0.65 * s, cy + 1.0 * s)],
              fill=SKY)
    _flower(d, cx + 0.95 * s, cy + 0.55 * s, 0.4 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.2 * s)


def _w_manhood(d, cx, cy, s):
    # a man with a tie and a briefcase
    figure(d, cx - 0.15 * s, cy + 0.25 * s, 0.85 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.25 * s, 0.85 * s)
    d.polygon([(cx - 0.15 * s, cy - 0.05 * s), (cx - 0.03 * s, cy + 0.1 * s),
               (cx - 0.15 * s, cy + 0.45 * s), (cx - 0.27 * s, cy + 0.1 * s)],
              fill=RED)
    bag(d, cx + 0.85 * s, cy + 0.65 * s, 0.45 * s)
    star(d, cx + 0.95 * s, cy - 0.85 * s, 0.18 * s)


def _w_likelihood(d, cx, cy, s):
    # two dice and a rising arrow: how likely it is
    _dice(d, cx - 0.5 * s, cy + 0.15 * s, 0.75 * s,
          ((-0.22, -0.22), (0.22, 0.22)))
    _dice(d, cx + 0.55 * s, cy + 0.35 * s, 0.65 * s,
          ((-0.22, -0.22), (0, 0), (0.22, 0.22)), SKY)
    arrow_up(d, cx + 0.55 * s, cy - 0.15 * s, cy - 0.7 * s, GOLD, w=7)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.2 * s)


def _w_falsehood(d, cx, cy, s):
    # a speech bubble crossed out: a lie
    speech(d, cx - 0.15 * s, cy - 0.2 * s, 0.9 * s)
    redx(d, cx - 0.15 * s, cy - 0.2 * s, 1.0 * s)
    figure(d, cx + 0.95 * s, cy + 0.55 * s, 0.5 * s, SKY)
    _frown(d, cx + 0.95 * s, cy + 0.55 * s, 0.5 * s)


def _w_livelihood(d, cx, cy, s):
    # making a living: a figure, coins and a home
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.2 * s, 0.75 * s)
    coin(d, cx + 0.7 * s, cy - 0.15 * s, 0.35 * s)
    coin(d, cx + 0.7 * s, cy + 0.3 * s, 0.35 * s)
    coin(d, cx + 0.7 * s, cy + 0.75 * s, 0.35 * s)
    house(d, cx - 1.0 * s, cy + 0.65 * s, 0.35 * s, SKY)
    star(d, cx + 0.95 * s, cy - 0.85 * s, 0.18 * s)


def _w_priesthood(d, cx, cy, s):
    # a church and a figure, a star above
    _church(d, cx - 0.25 * s, cy + 0.1 * s, 0.8 * s)
    figure(d, cx + 0.95 * s, cy + 0.45 * s, 0.55 * s, WHITE)
    _smile(d, cx + 0.95 * s, cy + 0.45 * s, 0.55 * s)
    star(d, cx + 0.85 * s, cy - 0.85 * s, 0.2 * s)


def _w_knighthood(d, cx, cy, s):
    # a shield, a sword and a crown: a knight
    shield(d, cx - 0.35 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _sword(d, cx + 0.55 * s, cy - 0.05 * s, 0.8 * s)
    _crown(d, cx - 0.35 * s, cy - 0.75 * s, 0.5 * s)
    star(d, cx + 1.0 * s, cy - 0.8 * s, 0.18 * s)


def _w_statehood(d, cx, cy, s):
    # a capitol dome with a flag: a state
    d.pieslice([cx - 0.75 * s, cy - 0.85 * s, cx + 0.75 * s, cy + 0.35 * s],
               start=180, end=360, fill=GOLD)
    d.rectangle([cx - 0.9 * s, cy - 0.25 * s, cx + 0.9 * s, cy + 0.85 * s],
                fill=WHITE)
    for x in (-0.6, -0.2, 0.2, 0.6):
        d.line([(cx + x * s, cy + 0.05 * s), (cx + x * s, cy + 0.55 * s)],
               fill=SKY, width=5)
    flag(d, cx, cy - 0.85 * s, 0.35 * s, GOLD)
    star(d, cx - 1.05 * s, cy - 0.8 * s, 0.18 * s)


def _w_nationhood(d, cx, cy, s):
    # a globe with a flag: a nation
    globe(d, cx - 0.15 * s, cy + 0.15 * s, 0.75 * s)
    flag(d, cx + 0.75 * s, cy - 0.15 * s, 0.55 * s, GOLD)
    star(d, cx - 1.05 * s, cy - 0.85 * s, 0.2 * s)
    star(d, cx + 1.05 * s, cy + 0.75 * s, 0.16 * s, SKY)


def _w_widowhood(d, cx, cy, s):
    # a lone figure, a ring and a tear: being a widow
    figure(d, cx - 0.15 * s, cy + 0.2 * s, 0.85 * s, WHITE)
    _frown(d, cx - 0.15 * s, cy + 0.2 * s, 0.85 * s)
    ring(d, cx + 0.85 * s, cy - 0.35 * s, 0.35 * s, GOLD, w=7)
    drop(d, cx + 0.85 * s, cy + 0.35 * s, 0.2 * s)
    _flower(d, cx - 1.0 * s, cy + 0.75 * s, 0.35 * s)


def _w_sainthood(d, cx, cy, s):
    # a figure with a golden halo
    figure(d, cx, cy + 0.25 * s, 0.85 * s, WHITE)
    _smile(d, cx, cy + 0.25 * s, 0.85 * s)
    ring(d, cx, cy - 0.75 * s, 0.4 * s, GOLD, w=8)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.2 * s)
    star(d, cx + 1.0 * s, cy - 0.8 * s, 0.18 * s, SKY)
    sun(d, cx + 1.0 * s, cy + 0.75 * s, 0.24 * s)


def _w_personhood(d, cx, cy, s):
    # a person with a heart: being a person
    figure(d, cx, cy + 0.2 * s, 0.85 * s, WHITE)
    _smile(d, cx, cy + 0.2 * s, 0.85 * s)
    heart(d, cx + 0.85 * s, cy - 0.55 * s, 0.35 * s, RED)
    check(d, cx - 0.95 * s, cy + 0.65 * s, 0.35 * s)
    star(d, cx + 0.9 * s, cy + 0.65 * s, 0.16 * s)

# ------------------------------------------------------------------ -ship video
def _w_friendship(d, cx, cy, s):
    # two friends, a red heart above them
    fig2(d, cx, cy + 0.35 * s, 0.9 * s)
    _smile(d, cx - 0.5 * s, cy + 0.35 * s, 0.62 * s)
    _smile(d, cx + 0.5 * s, cy + 0.35 * s, 0.62 * s)
    heart(d, cx, cy - 0.75 * s, 0.42 * s, RED)
    star(d, cx + 1.05 * s, cy - 0.8 * s, 0.18 * s)


def _w_relationship(d, cx, cy, s):
    # two people linked by a double arrow, a heart between
    fig2(d, cx, cy + 0.4 * s, 0.85 * s)
    _smile(d, cx - 0.47 * s, cy + 0.4 * s, 0.59 * s)
    _smile(d, cx + 0.47 * s, cy + 0.4 * s, 0.59 * s)
    arrow_both(d, cx - 0.9 * s, cx + 0.9 * s, cy - 0.75 * s, GOLD, w=6)
    heart(d, cx, cy - 0.35 * s, 0.26 * s, RED)


def _w_membership(d, cx, cy, s):
    # a membership card with a star, a member beside it
    d.rounded_rectangle([cx - 1.15 * s, cy - 0.7 * s, cx + 0.25 * s, cy + 0.5 * s],
                        radius=int(0.12 * s), fill=WHITE)
    star(d, cx - 0.75 * s, cy - 0.2 * s, 0.3 * s)
    d.line([(cx - 0.3 * s, cy - 0.35 * s), (cx + 0.05 * s, cy - 0.35 * s)],
           fill=SKY, width=5)
    d.line([(cx - 0.3 * s, cy + 0.0 * s), (cx + 0.05 * s, cy + 0.0 * s)],
           fill=SKY, width=5)
    d.line([(cx - 0.9 * s, cy + 0.3 * s), (cx + 0.0 * s, cy + 0.3 * s)],
           fill=GOLD, width=5)
    figure(d, cx + 0.85 * s, cy + 0.35 * s, 0.55 * s, SKY)
    _smile(d, cx + 0.85 * s, cy + 0.35 * s, 0.55 * s)
    check(d, cx + 0.95 * s, cy - 0.75 * s, 0.3 * s)


# ------------------------------------------------------------------ -ship added
def _w_leadership(d, cx, cy, s):
    # a leader with a flag, two followers behind
    figure(d, cx - 0.55 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.1 * s, 0.8 * s)
    flag(d, cx - 0.55 * s, cy - 0.55 * s, 0.45 * s, GOLD)
    figure(d, cx + 0.45 * s, cy + 0.45 * s, 0.55 * s, SKY)
    _smile(d, cx + 0.45 * s, cy + 0.45 * s, 0.55 * s)
    figure(d, cx + 1.0 * s, cy + 0.45 * s, 0.55 * s, GOLD)
    _smile(d, cx + 1.0 * s, cy + 0.45 * s, 0.55 * s)
    arrow_right(d, cx - 1.1 * s, cx + 1.25 * s, cy - 0.95 * s, GOLD)


def _w_championship(d, cx, cy, s):
    # a trophy with a flag and confetti stars
    trophy(d, cx, cy + 0.05 * s, 0.9 * s)
    flag(d, cx + 0.95 * s, cy - 0.55 * s, 0.45 * s, GOLD)
    star(d, cx - 1.0 * s, cy - 0.75 * s, 0.22 * s)
    star(d, cx + 0.95 * s, cy + 0.65 * s, 0.18 * s, SKY)
    star(d, cx - 0.95 * s, cy + 0.7 * s, 0.16 * s, SKY)


def _w_scholarship(d, cx, cy, s):
    # a book, a coin and a graduation cap
    book(d, cx - 0.25 * s, cy + 0.35 * s, 0.85 * s)
    coin(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s)
    _cap(d, cx + 0.35 * s, cy - 0.55 * s, 0.7 * s)
    star(d, cx - 1.0 * s, cy - 0.75 * s, 0.2 * s)


def _w_partnership(d, cx, cy, s):
    # two partners shaking hands over a document
    fig2(d, cx, cy - 0.1 * s, 0.75 * s)
    _smile(d, cx - 0.42 * s, cy - 0.1 * s, 0.52 * s)
    _smile(d, cx + 0.42 * s, cy - 0.1 * s, 0.52 * s)
    d.line([(cx - 0.25 * s, cy + 0.35 * s), (cx + 0.25 * s, cy + 0.35 * s)],
           fill=GOLD, width=7)
    doc(d, cx, cy + 0.8 * s, 0.4 * s)
    star(d, cx, cy - 0.95 * s, 0.22 * s)


def _w_ownership(d, cx, cy, s):
    # a house and its key, a green check
    house(d, cx - 0.2 * s, cy - 0.15 * s, 0.85 * s)
    key(d, cx + 0.85 * s, cy + 0.6 * s, 0.45 * s)
    check(d, cx - 1.0 * s, cy + 0.65 * s, 0.32 * s)
    star(d, cx + 0.95 * s, cy - 0.85 * s, 0.18 * s)


def _w_citizenship(d, cx, cy, s):
    # a flag, a document and a citizen
    flag(d, cx - 0.55 * s, cy - 0.45 * s, 0.65 * s, GOLD)
    doc(d, cx + 0.45 * s, cy + 0.15 * s, 0.7 * s)
    check(d, cx + 0.85 * s, cy + 0.75 * s, 0.3 * s)
    figure(d, cx - 0.85 * s, cy + 0.65 * s, 0.45 * s, SKY)
    _smile(d, cx - 0.85 * s, cy + 0.65 * s, 0.45 * s)


def _w_hardship(d, cx, cy, s):
    # climbing a steep slope in the rain
    d.polygon([(cx - 1.25 * s, cy + 0.95 * s), (cx + 0.3 * s, cy - 0.6 * s),
               (cx + 1.25 * s, cy + 0.95 * s)], fill=SKY)
    figure(d, cx - 0.15 * s, cy - 0.15 * s, 0.6 * s, WHITE)
    _frown(d, cx - 0.15 * s, cy - 0.15 * s, 0.6 * s)
    cloud(d, cx + 0.85 * s, cy - 0.8 * s, 0.4 * s)
    for dx in (-0.6, 0.0, 0.6):
        d.line([(cx + dx * s, cy - 0.4 * s), (cx + dx * s, cy - 0.1 * s)],
               fill=SKY, width=5)
    drop(d, cx - 0.95 * s, cy - 0.6 * s, 0.16 * s)


def _w_sportsmanship(d, cx, cy, s):
    # two players shaking hands over a ball: fair play
    fig2(d, cx, cy - 0.15 * s, 0.75 * s)
    _smile(d, cx - 0.42 * s, cy - 0.15 * s, 0.52 * s)
    _smile(d, cx + 0.42 * s, cy - 0.15 * s, 0.52 * s)
    d.line([(cx - 0.25 * s, cy + 0.3 * s), (cx + 0.25 * s, cy + 0.3 * s)],
           fill=GOLD, width=7)
    d.ellipse([cx - 0.3 * s, cy + 0.55 * s, cx + 0.3 * s, cy + 1.15 * s],
              fill=ORANGE)
    star(d, cx, cy - 0.95 * s, 0.22 * s)


def _w_companionship(d, cx, cy, s):
    # two companions walking together under the sun
    fig2(d, cx, cy + 0.35 * s, 0.9 * s)
    _smile(d, cx - 0.5 * s, cy + 0.35 * s, 0.62 * s)
    _smile(d, cx + 0.5 * s, cy + 0.35 * s, 0.62 * s)
    heart(d, cx, cy - 0.75 * s, 0.35 * s, RED)
    sun(d, cx + 1.05 * s, cy - 0.8 * s, 0.26 * s)


def _w_apprenticeship(d, cx, cy, s):
    # a master showing a gear to a learner
    figure(d, cx - 0.55 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.1 * s, 0.8 * s)
    figure(d, cx + 0.6 * s, cy + 0.4 * s, 0.55 * s, SKY)
    _smile(d, cx + 0.6 * s, cy + 0.4 * s, 0.55 * s)
    gear(d, cx + 0.05 * s, cy - 0.75 * s, 0.45 * s)
    arrow_right(d, cx - 0.15 * s, cx + 0.35 * s, cy - 0.35 * s, GOLD, w=6)


def _w_internship(d, cx, cy, s):
    # a trainee at a desk with a clipboard and a clock
    figure(d, cx - 0.35 * s, cy + 0.05 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.05 * s, 0.75 * s)
    d.rectangle([cx - 0.1 * s, cy + 0.45 * s, cx + 1.1 * s, cy + 0.65 * s],
                fill=GOLD)
    clipboard(d, cx + 0.75 * s, cy - 0.05 * s, 0.45 * s)
    clock(d, cx - 1.0 * s, cy - 0.7 * s, 0.3 * s)
    star(d, cx + 0.95 * s, cy - 0.85 * s, 0.16 * s)


def _w_sponsorship(d, cx, cy, s):
    # one figure gives a coin to another
    figure(d, cx - 0.65 * s, cy + 0.15 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.65 * s, cy + 0.15 * s, 0.75 * s)
    figure(d, cx + 0.65 * s, cy + 0.25 * s, 0.7 * s, SKY)
    _smile(d, cx + 0.65 * s, cy + 0.25 * s, 0.7 * s)
    coin(d, cx, cy - 0.35 * s, 0.32 * s)
    arrow_right(d, cx - 0.35 * s, cx + 0.3 * s, cy - 0.35 * s, GOLD, w=6)
    heart(d, cx, cy - 0.85 * s, 0.26 * s, RED)


def _w_stewardship(d, cx, cy, s):
    # caring for a sprout, shielded
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.2 * s, 0.75 * s)
    sprout(d, cx + 0.55 * s, cy + 0.55 * s, 0.45 * s)
    shield(d, cx + 0.85 * s, cy - 0.55 * s, 0.4 * s, GOLD)
    sun(d, cx - 1.0 * s, cy - 0.8 * s, 0.24 * s)


def _w_craftsmanship(d, cx, cy, s):
    # a hammer, a gear and a star: a craftsman's skill
    _hammer(d, cx - 0.35 * s, cy - 0.15 * s, 0.8 * s)
    gear(d, cx + 0.65 * s, cy + 0.45 * s, 0.55 * s, SKY)
    star(d, cx + 0.75 * s, cy - 0.85 * s, 0.24 * s)
    check(d, cx - 0.95 * s, cy + 0.7 * s, 0.32 * s)


def _w_workmanship(d, cx, cy, s):
    # a well-made chair, sparkling
    _chair(d, cx - 0.15 * s, cy + 0.05 * s, 0.85 * s)
    star(d, cx + 0.85 * s, cy - 0.7 * s, 0.24 * s)
    star(d, cx - 1.0 * s, cy - 0.75 * s, 0.18 * s, SKY)
    check(d, cx + 0.9 * s, cy + 0.7 * s, 0.32 * s)


def _w_worship(d, cx, cy, s):
    # a kneeling figure before a church
    _church(d, cx - 0.35 * s, cy - 0.05 * s, 0.8 * s)
    figure(d, cx + 0.85 * s, cy + 0.55 * s, 0.55 * s, WHITE)
    _smile(d, cx + 0.85 * s, cy + 0.55 * s, 0.55 * s)
    star(d, cx + 0.85 * s, cy - 0.85 * s, 0.2 * s)
    sun(d, cx - 1.05 * s, cy - 0.8 * s, 0.24 * s)


def _w_dictatorship(d, cx, cy, s):
    # one crowned figure high above two small ones
    figure(d, cx, cy - 0.35 * s, 0.75 * s, WHITE)
    _crown(d, cx, cy - 0.85 * s, 0.45 * s)
    d.rectangle([cx - 0.6 * s, cy + 0.35 * s, cx + 0.6 * s, cy + 0.55 * s],
                fill=GOLD)
    figure(d, cx - 0.85 * s, cy + 0.75 * s, 0.4 * s, SKY)
    figure(d, cx + 0.85 * s, cy + 0.75 * s, 0.4 * s, SKY)
    arrow_down(d, cx + 0.95 * s, cy - 0.6 * s, cy - 0.1 * s, RED, w=6)


def _w_fellowship(d, cx, cy, s):
    # two fellows with a book and a heart
    fig2(d, cx, cy - 0.05 * s, 0.8 * s)
    _smile(d, cx - 0.44 * s, cy - 0.05 * s, 0.55 * s)
    _smile(d, cx + 0.44 * s, cy - 0.05 * s, 0.55 * s)
    book(d, cx, cy + 0.65 * s, 0.5 * s)
    heart(d, cx, cy - 0.85 * s, 0.3 * s, RED)


def _w_readership(d, cx, cy, s):
    # many readers with a book
    fig3(d, cx, cy - 0.1 * s, 0.8 * s)
    book(d, cx, cy + 0.75 * s, 0.5 * s)
    star(d, cx, cy - 0.95 * s, 0.2 * s)


def _w_viewership(d, cx, cy, s):
    # a TV, an eye and viewers' dots
    tv(d, cx - 0.2 * s, cy - 0.25 * s, 0.85 * s)
    eye(d, cx + 0.85 * s, cy + 0.55 * s, 0.4 * s)
    dots(d, cx - 0.6 * s, cy + 0.85 * s, 0.7 * s, n=3)
    star(d, cx + 0.95 * s, cy - 0.85 * s, 0.18 * s)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_suf_ery(d, cx, cy, s):
    """-ery thumbnail: a shop with a striped awning and bread."""
    _shop(d, cx, cy - 0.1 * s, 0.9 * s)
    _bread(d, cx + 0.5 * s, cy + 0.25 * s, 0.45 * s)
    star(d, cx - 0.6 * s, cy - 0.95 * s, 0.2 * s)


def _p_prefix_suf_hood(d, cx, cy, s):
    """-hood thumbnail: three figures (a family) with a heart."""
    fig3(d, cx, cy + 0.3 * s, 0.85 * s)
    heart(d, cx, cy - 0.85 * s, 0.35 * s, RED)


def _p_prefix_suf_ship(d, cx, cy, s):
    """-ship thumbnail: two figures linked by a heart."""
    fig2(d, cx, cy + 0.35 * s, 0.9 * s)
    heart(d, cx, cy - 0.75 * s, 0.42 * s, GOLD)
    arrow_both(d, cx - 0.85 * s, cx + 0.85 * s, cy + 0.95 * s, GOLD, w=6)


# ------------------------------------------------------------------ registry
PICTOS = {
    'bakery': _w_bakery, 'gallery': _w_gallery, 'pottery': _w_pottery,
    'jewelry': _w_jewelry, 'machinery': _w_machinery,
    'scenery': _w_scenery, 'poetry': _w_poetry, 'nursery': _w_nursery,
    'grocery': _w_grocery, 'winery': _w_winery, 'brewery': _w_brewery,
    'fishery': _w_fishery, 'laundry': _w_laundry, 'pantry': _w_pantry,
    'entry': _w_entry, 'delivery': _w_delivery,
    'discovery': _w_discovery, 'robbery': _w_robbery,
    'mystery': _w_mystery, 'bravery': _w_bravery, 'slavery': _w_slavery,
    'childhood': _w_childhood, 'neighborhood': _w_neighborhood,
    'brotherhood': _w_brotherhood, 'adulthood': _w_adulthood,
    'boyhood': _w_boyhood, 'girlhood': _w_girlhood,
    'babyhood': _w_babyhood, 'motherhood': _w_motherhood,
    'fatherhood': _w_fatherhood, 'parenthood': _w_parenthood,
    'sisterhood': _w_sisterhood, 'womanhood': _w_womanhood,
    'manhood': _w_manhood, 'likelihood': _w_likelihood,
    'falsehood': _w_falsehood, 'livelihood': _w_livelihood,
    'priesthood': _w_priesthood, 'knighthood': _w_knighthood,
    'statehood': _w_statehood, 'nationhood': _w_nationhood,
    'widowhood': _w_widowhood, 'sainthood': _w_sainthood,
    'personhood': _w_personhood,
    'friendship': _w_friendship, 'relationship': _w_relationship,
    'membership': _w_membership, 'leadership': _w_leadership,
    'championship': _w_championship, 'scholarship': _w_scholarship,
    'partnership': _w_partnership, 'ownership': _w_ownership,
    'citizenship': _w_citizenship, 'hardship': _w_hardship,
    'sportsmanship': _w_sportsmanship, 'companionship': _w_companionship,
    'apprenticeship': _w_apprenticeship, 'internship': _w_internship,
    'sponsorship': _w_sponsorship, 'stewardship': _w_stewardship,
    'craftsmanship': _w_craftsmanship, 'workmanship': _w_workmanship,
    'worship': _w_worship, 'dictatorship': _w_dictatorship,
    'fellowship': _w_fellowship, 'readership': _w_readership,
    'viewership': _w_viewership,
    'prefix-suf-ery': _p_prefix_suf_ery,
    'prefix-suf-hood': _p_prefix_suf_hood,
    'prefix-suf-ship': _p_prefix_suf_ship,
}
