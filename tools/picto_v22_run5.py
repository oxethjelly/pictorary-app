#!/usr/bin/env python3
"""Pictograms for Pictorary — Batch 8 Run 5 (8E): 準1級 new roots
liber- / migr- / equi- / lev- / vor- / luc- (116 words + 6 thumbnails).

Style: same flat pictogram style as picto_v21_run1 (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
the star() helper is not imported; small gold dots / plus marks are
used as accents instead.

Meanings follow tools/batch8-run5-clean.json (meaning / how /
example / note). Hard-to-picture abstract words use a simple concrete
symbol, object or diagram/arrow motif, never blank. Near-synonyms are
distinguished by their picture.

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


def _arms_up(d, cx, cy, s, color=WHITE, w=7):
    d.line([(cx - 0.28 * s, cy - 0.1 * s), (cx - 0.62 * s, cy - 0.75 * s)],
           fill=color, width=w)
    d.line([(cx + 0.28 * s, cy - 0.1 * s), (cx + 0.62 * s, cy - 0.75 * s)],
           fill=color, width=w)


def _bolt(d, cx, cy, s, color=GOLD):
    d.polygon([(cx - 0.15 * s, cy - 0.55 * s), (cx + 0.3 * s, cy - 0.55 * s),
               (cx + 0.05 * s, cy - 0.05 * s), (cx + 0.35 * s, cy - 0.05 * s),
               (cx - 0.25 * s, cy + 0.55 * s), (cx - 0.02 * s, cy + 0.05 * s),
               (cx - 0.3 * s, cy + 0.05 * s)], fill=color)


def _plus(d, cx, cy, s, color=GOLD, w=10):
    d.line([(cx - 0.5 * s, cy), (cx + 0.5 * s, cy)], fill=color, width=w)
    d.line([(cx, cy - 0.5 * s), (cx, cy + 0.5 * s)], fill=color, width=w)


def _dot(d, cx, cy, r, color=GOLD):
    """Small filled accent dot (replaces star accents)."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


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


def _bird(d, cx, cy, s, color=SKY):
    """Simple bird: round body, wing, beak."""
    d.ellipse([cx - 0.5 * s, cy - 0.35 * s, cx + 0.5 * s, cy + 0.35 * s],
              fill=color)
    d.ellipse([cx - 0.25 * s, cy - 0.15 * s, cx + 0.25 * s, cy + 0.2 * s],
              fill=WHITE)
    d.polygon([(cx + 0.45 * s, cy - 0.1 * s), (cx + 0.85 * s, cy + 0.05 * s),
               (cx + 0.45 * s, cy + 0.2 * s)], fill=GOLD)
    _dot(d, cx + 0.2 * s, cy - 0.15 * s, 0.06 * s, NAVY)


def _rays(d, cx, cy, r, color=GOLD, n=8):
    """Short rays around a centre (for sun / bulb / glow)."""
    for k in range(n):
        a = math.pi * 2 * k / n
        d.line([(cx + r * math.cos(a), cy + r * math.sin(a)),
                (cx + (r + 0.28 * r) * math.cos(a),
                 cy + (r + 0.28 * r) * math.sin(a))],
               fill=color, width=6)


def _gate(d, cx, cy, s, open_=True, color=WHITE):
    """A garden gate: two posts + a door swung open (or shut)."""
    d.line([(cx - 0.8 * s, cy - 0.8 * s), (cx - 0.8 * s, cy + 0.8 * s)],
           fill=color, width=8)
    d.line([(cx + 0.8 * s, cy - 0.8 * s), (cx + 0.8 * s, cy + 0.8 * s)],
           fill=color, width=8)
    if open_:
        d.line([(cx + 0.8 * s, cy - 0.8 * s), (cx + 1.25 * s, cy - 0.45 * s)],
               fill=color, width=7)
        d.line([(cx + 0.8 * s, cy + 0.8 * s), (cx + 1.25 * s, cy + 0.45 * s)],
               fill=color, width=7)
        d.line([(cx + 1.25 * s, cy - 0.45 * s), (cx + 1.25 * s, cy + 0.45 * s)],
               fill=color, width=7)
    else:
        d.line([(cx - 0.8 * s, cy - 0.8 * s), (cx + 0.8 * s, cy - 0.8 * s)],
               fill=color, width=7)
        d.line([(cx - 0.8 * s, cy + 0.8 * s), (cx + 0.8 * s, cy + 0.8 * s)],
               fill=color, width=7)
        d.line([(cx - 0.8 * s, cy), (cx + 0.8 * s, cy)], fill=color, width=7)


def _broken_chain(d, cx, cy, s, color=GOLD):
    """Two chain links snapped apart (freedom motif)."""
    d.ellipse([cx - 0.95 * s, cy - 0.4 * s, cx - 0.25 * s, cy + 0.4 * s],
              outline=color, width=9)
    d.ellipse([cx + 0.25 * s, cy - 0.4 * s, cx + 0.95 * s, cy + 0.4 * s],
              outline=color, width=9)
    d.line([(cx - 0.25 * s, cy), (cx - 0.05 * s, cy - 0.3 * s)],
           fill=RED, width=7)
    d.line([(cx + 0.25 * s, cy), (cx + 0.05 * s, cy + 0.3 * s)],
           fill=RED, width=7)


def _bone(d, cx, cy, s, color=WHITE):
    """A drumstick / meat bone: oval meat + two knobs."""
    d.ellipse([cx - 0.55 * s, cy - 0.45 * s, cx + 0.35 * s, cy + 0.45 * s],
              fill=color)
    d.ellipse([cx + 0.15 * s, cy - 0.5 * s, cx + 0.55 * s, cy - 0.1 * s],
              fill=color)
    d.ellipse([cx + 0.15 * s, cy + 0.1 * s, cx + 0.55 * s, cy + 0.5 * s],
              fill=color)
    d.line([(cx + 0.35 * s, cy - 0.3 * s), (cx + 0.85 * s, cy - 0.55 * s)],
           fill=color, width=8)
    d.line([(cx + 0.35 * s, cy + 0.3 * s), (cx + 0.85 * s, cy + 0.55 * s)],
           fill=color, width=8)


def _apple(d, cx, cy, s, color=RED):
    """A round apple with a leaf."""
    d.ellipse([cx - 0.5 * s, cy - 0.35 * s, cx + 0.5 * s, cy + 0.55 * s],
              fill=color)
    d.line([(cx, cy - 0.35 * s), (cx, cy - 0.65 * s)], fill=GREEN, width=7)
    d.ellipse([cx + 0.05 * s, cy - 0.75 * s, cx + 0.5 * s, cy - 0.45 * s],
              fill=GREEN)


def _leaf(d, cx, cy, s, color=GREEN):
    """A single leaf: pointed oval + vein."""
    d.polygon([(cx, cy - 0.6 * s), (cx + 0.45 * s, cy),
               (cx, cy + 0.6 * s), (cx - 0.45 * s, cy)], fill=color)
    d.line([(cx, cy - 0.55 * s), (cx, cy + 0.55 * s)], fill=WHITE, width=5)


def _flower(d, cx, cy, s, color=WHITE):
    """A simple flower: 5 petals + gold centre."""
    for k in range(5):
        a = math.pi * 2 * k / 5 - math.pi / 2
        d.ellipse([cx + 0.35 * s * math.cos(a) - 0.28 * s,
                   cy + 0.35 * s * math.sin(a) - 0.28 * s,
                   cx + 0.35 * s * math.cos(a) + 0.28 * s,
                   cy + 0.35 * s * math.sin(a) + 0.28 * s], fill=color)
    d.ellipse([cx - 0.22 * s, cy - 0.22 * s, cx + 0.22 * s, cy + 0.22 * s],
              fill=GOLD)


def _feather(d, cx, cy, s, color=WHITE):
    """A light feather floating: oval vane + quill."""
    d.ellipse([cx - 0.3 * s, cy - 0.6 * s, cx + 0.3 * s, cy + 0.4 * s],
              fill=color)
    d.line([(cx, cy - 0.6 * s), (cx, cy + 0.9 * s)], fill=GOLD, width=6)
    d.line([(cx - 0.3 * s, cy - 0.1 * s), (cx + 0.3 * s, cy - 0.1 * s)],
           fill=SKY, width=4)


def _worm(d, cx, cy, s, color=ORANGE):
    """A wiggly earthworm above a soil line."""
    pts = []
    for k in range(25):
        x = cx - 0.8 * s + k * (1.6 * s / 24)
        pts.append((x, cy + 0.18 * s * math.sin(k * math.pi * 2 / 6)))
    d.line(pts, fill=color, width=10, joint='curve')
    d.line([(cx - 1.0 * s, cy + 0.55 * s), (cx + 1.0 * s, cy + 0.55 * s)],
           fill=GREEN, width=7)


def _bat(d, cx, cy, s, color=NAVY):
    """A small bat: body + two wings (dark silhouette on navy)."""
    d.ellipse([cx - 0.2 * s, cy - 0.25 * s, cx + 0.2 * s, cy + 0.35 * s],
              fill=WHITE)
    d.polygon([(cx - 0.2 * s, cy - 0.1 * s), (cx - 0.95 * s, cy - 0.55 * s),
               (cx - 0.75 * s, cy + 0.15 * s), (cx - 0.45 * s, cy + 0.25 * s)],
              fill=WHITE)
    d.polygon([(cx + 0.2 * s, cy - 0.1 * s), (cx + 0.95 * s, cy - 0.55 * s),
               (cx + 0.75 * s, cy + 0.15 * s), (cx + 0.45 * s, cy + 0.25 * s)],
              fill=WHITE)
    _dot(d, cx - 0.07 * s, cy - 0.1 * s, 0.05 * s, NAVY)
    _dot(d, cx + 0.07 * s, cy - 0.1 * s, 0.05 * s, NAVY)


def _pizza(d, cx, cy, s, color=GOLD):
    """A pizza slice: triangle + crust + toppings."""
    d.polygon([(cx - 0.7 * s, cy - 0.6 * s), (cx + 0.7 * s, cy - 0.6 * s),
               (cx, cy + 0.8 * s)], fill=color)
    d.line([(cx - 0.7 * s, cy - 0.6 * s), (cx + 0.7 * s, cy - 0.6 * s)],
           fill=ORANGE, width=9)
    _dot(d, cx - 0.3 * s, cy - 0.2 * s, 0.1 * s, RED)
    _dot(d, cx + 0.25 * s, cy + 0.05 * s, 0.1 * s, RED)
    _dot(d, cx, cy + 0.35 * s, 0.1 * s, GREEN)


def _lever(d, cx, cy, s, color=WHITE):
    """A lever: plank tilted on a triangular fulcrum."""
    d.polygon([(cx - 0.25 * s, cy + 0.55 * s), (cx + 0.25 * s, cy + 0.55 * s),
               (cx, cy + 0.05 * s)], fill=color)
    d.line([(cx - 1.05 * s, cy - 0.35 * s), (cx + 1.05 * s, cy + 0.35 * s)],
           fill=color, width=9)


def _firefly(d, cx, cy, s, color=WHITE):
    """A firefly: small body + glowing gold tail."""
    d.ellipse([cx - 0.2 * s, cy - 0.3 * s, cx + 0.2 * s, cy + 0.3 * s],
              fill=color)
    d.ellipse([cx - 0.25 * s, cy + 0.25 * s, cx + 0.25 * s, cy + 0.6 * s],
              fill=GOLD)
    d.line([(cx - 0.5 * s, cy - 0.25 * s), (cx - 0.75 * s, cy - 0.6 * s)],
           fill=color, width=5)
    d.line([(cx + 0.5 * s, cy - 0.25 * s), (cx + 0.75 * s, cy - 0.6 * s)],
           fill=color, width=5)


def _jelly(d, cx, cy, s, color=SKY):
    """A glowing jellyfish: dome + tentacles + gold dots."""
    d.pieslice([cx - 0.6 * s, cy - 0.6 * s, cx + 0.6 * s, cy + 0.6 * s],
               start=180, end=360, fill=color)
    for k in range(4):
        x = cx + (k - 1.5) * 0.28 * s
        d.line([(x, cy + 0.1 * s), (x, cy + 0.85 * s)], fill=color, width=6)
    _dot(d, cx - 0.25 * s, cy - 0.25 * s, 0.07 * s, GOLD)
    _dot(d, cx + 0.2 * s, cy - 0.1 * s, 0.07 * s, GOLD)


def _lamp(d, cx, cy, s, color=WHITE):
    """A hanging ceiling lamp: shade + glowing bulb."""
    d.line([(cx, cy - 0.95 * s), (cx, cy - 0.55 * s)], fill=color, width=7)
    d.polygon([(cx - 0.25 * s, cy - 0.55 * s), (cx + 0.25 * s, cy - 0.55 * s),
               (cx + 0.65 * s, cy + 0.05 * s), (cx - 0.65 * s, cy + 0.05 * s)],
              fill=color)
    d.ellipse([cx - 0.25 * s, cy + 0.05 * s, cx + 0.25 * s, cy + 0.55 * s],
              fill=GOLD)
    _rays(d, cx, cy + 0.3 * s, 0.55 * s, GOLD, n=6)


def _tilted_scale(d, cx, cy, s, tilt=0.35):
    """A scale tipped to one side (inequality): beam tilted, pans uneven."""
    a = tilt
    x0, y0 = cx - 0.9 * s, cy - a * s
    x1, y1 = cx + 0.9 * s, cy + a * s
    d.line([(x0, y0), (x1, y1)], fill=WHITE, width=8)
    d.line([(cx, cy - 0.55 * s), (cx, cy + 0.75 * s)], fill=WHITE, width=8)
    d.line([(x0, y0), (x0, y0 + 0.55 * s)], fill=WHITE, width=6)
    d.line([(x1, y1), (x1, y1 + 0.55 * s)], fill=WHITE, width=6)
    d.pieslice([x0 - 0.35 * s, y0 + 0.2 * s, x0 + 0.35 * s, y0 + 0.9 * s],
               start=0, end=180, fill=GOLD)
    d.pieslice([x1 - 0.35 * s, y1 + 0.2 * s, x1 + 0.35 * s, y1 + 0.9 * s],
               start=0, end=180, fill=SKY)
    d.ellipse([cx - 0.08 * s, cy - 0.65 * s, cx + 0.08 * s, cy - 0.45 * s],
              fill=GOLD)


def _mouth(d, cx, cy, s, color=WHITE):
    """A wide-open eating mouth: two arcs + teeth."""
    d.pieslice([cx - 0.7 * s, cy - 0.5 * s, cx + 0.7 * s, cy + 0.7 * s],
               start=0, end=180, fill=color)
    d.pieslice([cx - 0.7 * s, cy - 0.1 * s, cx + 0.7 * s, cy + 1.1 * s],
               start=180, end=360, fill=RED)
    d.rectangle([cx - 0.7 * s, cy - 0.15 * s, cx + 0.7 * s, cy + 0.05 * s],
                fill=color)


# ------------------------------------------------------------------ liber-
def _w_liberal(d, cx, cy, s):
    # free and open: a figure with arms up in an open gate, sun above
    _gate(d, cx, cy + 0.1 * s, 0.7 * s, open_=True)
    figure(d, cx - 0.15 * s, cy + 0.35 * s, 0.5 * s, WHITE)
    _arms_up(d, cx - 0.15 * s, cy + 0.35 * s, 0.5 * s)
    sun(d, cx + 0.85 * s, cy - 0.75 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_liberation(d, cx, cy, s):
    # the act of freeing: broken chain + a figure stepping out
    _broken_chain(d, cx, cy - 0.45 * s, 0.7 * s)
    figure(d, cx, cy + 0.45 * s, 0.55 * s, WHITE)
    _arms_up(d, cx, cy + 0.45 * s, 0.55 * s)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_deliver(d, cx, cy, s):
    # hand a parcel over: box + arrow into a house door
    box(d, cx - 0.55 * s, cy + 0.1 * s, 0.55 * s, GOLD)
    arrow_right(d, cx - 0.05 * s, cx + 0.55 * s, cy + 0.1 * s, SKY, 9)
    house(d, cx + 0.8 * s, cy + 0.25 * s, 0.45 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_liberate(d, cx, cy, s):
    # free someone: a figure pushing prison bars open
    d.line([(cx - 0.75 * s, cy - 0.85 * s), (cx - 0.75 * s, cy + 0.85 * s)],
           fill=WHITE, width=9)
    d.line([(cx - 0.25 * s, cy - 0.85 * s), (cx - 0.25 * s, cy + 0.85 * s)],
           fill=WHITE, width=9)
    d.line([(cx + 0.55 * s, cy - 0.85 * s), (cx + 0.55 * s, cy + 0.85 * s)],
           fill=SKY, width=9)
    figure(d, cx + 0.15 * s, cy + 0.35 * s, 0.5 * s, WHITE)
    _bolt(d, cx + 0.95 * s, cy - 0.6 * s, 0.25 * s, RED)


def _w_liberated(d, cx, cy, s):
    # already free: a figure out of the open gate + a check
    _gate(d, cx - 0.2 * s, cy + 0.1 * s, 0.65 * s, open_=True)
    figure(d, cx + 0.55 * s, cy + 0.35 * s, 0.5 * s, WHITE)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_libertine(d, cx, cy, s):
    # a pleasure-seeker: a figure lounging with wine + music
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    cup(d, cx + 0.55 * s, cy - 0.1 * s, 0.45 * s, GOLD)
    music_note(d, cx + 0.85 * s, cy - 0.75 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_liberalism(d, cx, cy, s):
    # an -ism: an open book + a balanced scale + a flag
    book(d, cx - 0.5 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    scale(d, cx + 0.55 * s, cy - 0.15 * s, 0.55 * s)
    flag(d, cx + 0.85 * s, cy - 0.75 * s, 0.35 * s, GOLD)


def _w_liberally(d, cx, cy, s):
    # generously, in heaps: pepper / coins pouring out in a big stream
    d.polygon([(cx - 0.5 * s, cy - 0.9 * s), (cx + 0.5 * s, cy - 0.9 * s),
               (cx + 0.25 * s, cy - 0.2 * s), (cx - 0.25 * s, cy - 0.2 * s)],
              fill=GOLD)
    _dot(d, cx - 0.3 * s, cy + 0.1 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.1 * s, cy + 0.3 * s, 0.1 * s, GOLD)
    _dot(d, cx - 0.05 * s, cy + 0.55 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.45 * s, cy + 0.6 * s, 0.1 * s, SKY)
    d.ellipse([cx - 0.7 * s, cy + 0.55 * s, cx + 0.7 * s, cy + 0.95 * s],
              fill=WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_liberator(d, cx, cy, s):
    # the person who frees: a figure holding a flag + broken chain
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    flag(d, cx + 0.5 * s, cy - 0.25 * s, 0.55 * s, RED)
    _broken_chain(d, cx + 0.55 * s, cy + 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_deliverance(d, cx, cy, s):
    # rescue from trouble: a figure pulled up by a life ring
    ring(d, cx, cy - 0.35 * s, 0.55 * s, GOLD, 12)
    figure(d, cx, cy + 0.45 * s, 0.55 * s, WHITE)
    _arms_up(d, cx, cy + 0.45 * s, 0.55 * s)
    arrow_up(d, cx + 0.85 * s, cy + 0.5 * s, cy - 0.6 * s, SKY, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_redeliver(d, cx, cy, s):
    # deliver again: a parcel + a loop-back arrow
    box(d, cx, cy + 0.25 * s, 0.6 * s, GOLD)
    d.arc([cx - 0.9 * s, cy - 1.0 * s, cx + 0.9 * s, cy + 0.1 * s],
          start=180, end=360, fill=SKY, width=8)
    d.polygon([(cx - 0.9 * s, cy - 0.45 * s), (cx - 0.9 * s, cy + 0.05 * s),
               (cx - 1.25 * s, cy - 0.2 * s)], fill=SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_undelivered(d, cx, cy, s):
    # never delivered: a letter + a red X
    envelope(d, cx - 0.15 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    redx(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_nonliberal(d, cx, cy, s):
    # not liberal: a scale tipped + a red X over it
    _tilted_scale(d, cx, cy, 0.75 * s, tilt=0.3)
    redx(d, cx + 0.9 * s, cy - 0.7 * s, 0.32 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_illiberal(d, cx, cy, s):
    # narrow-minded: a shut gate + a figure squeezed between walls
    _gate(d, cx, cy - 0.1 * s, 0.7 * s, open_=False)
    figure(d, cx, cy + 0.55 * s, 0.45 * s, WHITE)
    _frown(d, cx, cy + 0.55 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_liberationist(d, cx, cy, s):
    # a liberation activist: a crowd + flags
    fig3(d, cx, cy + 0.35 * s, 0.65 * s)
    flag(d, cx - 0.85 * s, cy - 0.7 * s, 0.4 * s, RED)
    flag(d, cx + 0.85 * s, cy - 0.7 * s, 0.4 * s, GOLD)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, WHITE)


def _w_liberalize(d, cx, cy, s):
    # make free / open up: a lock opening + an up arrow
    lock(d, cx - 0.25 * s, cy + 0.15 * s, 0.65 * s)
    arrow_up(d, cx + 0.75 * s, cy + 0.5 * s, cy - 0.7 * s, GOLD, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ migr-
def _w_migrate(d, cx, cy, s):
    # move to a new place: a bird flying along a dotted route
    _bird(d, cx - 0.3 * s, cy - 0.2 * s, 0.6 * s)
    for k in range(5):
        _dot(d, cx - 0.7 * s + k * 0.35 * s, cy + 0.55 * s + 0.06 * s * k,
             0.07 * s, GOLD)
    arrow_right(d, cx + 0.35 * s, cx + 1.05 * s, cy + 0.75 * s, SKY, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_migration(d, cx, cy, s):
    # the movement itself: a flock following a curved route
    _bird(d, cx - 0.65 * s, cy - 0.45 * s, 0.45 * s)
    _bird(d, cx + 0.1 * s, cy - 0.55 * s, 0.4 * s, SKY)
    _bird(d, cx + 0.65 * s, cy - 0.3 * s, 0.45 * s)
    d.arc([cx - 1.0 * s, cy - 0.3 * s, cx + 1.0 * s, cy + 0.9 * s],
          start=0, end=180, fill=GOLD, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_emigrate(d, cx, cy, s):
    # leave one's country: a figure + an arrow out of a country box
    out_a(d, cx - 0.45 * s, cy + 0.1 * s, 0.7 * s)
    figure(d, cx + 0.55 * s, cy + 0.3 * s, 0.5 * s, WHITE)
    plane(d, cx + 0.75 * s, cy - 0.65 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_immigration(d, cx, cy, s):
    # border control: a gate + a passport document + a check
    _gate(d, cx - 0.35 * s, cy + 0.05 * s, 0.6 * s, open_=False)
    doc(d, cx + 0.65 * s, cy - 0.35 * s, 0.4 * s)
    check(d, cx + 0.7 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_emigration(d, cx, cy, s):
    # leaving in numbers: a crowd + an arrow out of a country
    fig3(d, cx - 0.25 * s, cy + 0.35 * s, 0.6 * s)
    arrow_left(d, cx + 0.35 * s, cx + 1.05 * s, cy - 0.55 * s, GOLD, 9)
    d.rectangle([cx - 1.05 * s, cy - 0.85 * s, cx - 0.55 * s, cy - 0.35 * s],
                outline=WHITE, width=6)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_migratory(d, cx, cy, s):
    # a migrating bird: a swallow + a long dotted route + sun
    _bird(d, cx - 0.35 * s, cy - 0.35 * s, 0.55 * s)
    sun(d, cx + 0.8 * s, cy - 0.7 * s, 0.25 * s)
    for k in range(5):
        _dot(d, cx - 0.9 * s + k * 0.4 * s, cy + 0.5 * s, 0.07 * s, GOLD)
    arrow_right(d, cx + 0.55 * s, cx + 1.05 * s, cy + 0.5 * s, SKY, 9)


def _w_migrant(d, cx, cy, s):
    # a person who moves: a figure carrying a bag, walking on
    figure(d, cx - 0.3 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    bag(d, cx + 0.55 * s, cy + 0.45 * s, 0.4 * s, GOLD)
    arrow_right(d, cx - 0.9 * s, cx - 0.45 * s, cy - 0.7 * s, SKY, 9)
    road_h(d, cx + 0.1 * s, cy + 0.85 * s, 0.5 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_transmigrate(d, cx, cy, s):
    # a soul moves to another body: two figures + a gold dot arcing over
    figure(d, cx - 0.65 * s, cy + 0.3 * s, 0.5 * s, WHITE)
    figure(d, cx + 0.65 * s, cy + 0.3 * s, 0.5 * s, SKY)
    d.arc([cx - 0.7 * s, cy - 0.9 * s, cx + 0.7 * s, cy + 0.3 * s],
          start=180, end=360, fill=GOLD, width=7)
    _dot(d, cx, cy - 0.95 * s, 0.12 * s, GOLD)


def _w_transmigration(d, cx, cy, s):
    # rebirth cycle: a ring of arrows + a gold soul dot
    d.arc([cx - 0.75 * s, cy - 0.75 * s, cx + 0.75 * s, cy + 0.75 * s],
          start=0, end=300, fill=GOLD, width=8)
    d.polygon([(cx + 0.35 * s, cy - 0.85 * s), (cx + 0.85 * s, cy - 0.55 * s),
               (cx + 0.75 * s, cy - 0.95 * s)], fill=GOLD)
    _dot(d, cx, cy, 0.16 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_remigrate(d, cx, cy, s):
    # move back home: a bird + a U-turn arrow to a house
    _bird(d, cx - 0.35 * s, cy - 0.4 * s, 0.5 * s)
    d.arc([cx - 0.9 * s, cy - 0.1 * s, cx + 0.9 * s, cy + 0.9 * s],
          start=180, end=360, fill=GOLD, width=8)
    d.polygon([(cx - 0.9 * s, cy + 0.35 * s), (cx - 0.9 * s, cy + 0.85 * s),
               (cx - 1.25 * s, cy + 0.6 * s)], fill=GOLD)
    house(d, cx + 0.65 * s, cy + 0.55 * s, 0.35 * s, WHITE)


def _w_remigration(d, cx, cy, s):
    # the return move: a house + a circular return arrow + a bird
    house(d, cx, cy + 0.35 * s, 0.55 * s, WHITE)
    d.arc([cx - 0.95 * s, cy - 1.0 * s, cx + 0.95 * s, cy + 0.4 * s],
          start=180, end=360, fill=SKY, width=8)
    d.polygon([(cx - 0.95 * s, cy - 0.3 * s), (cx - 0.95 * s, cy + 0.2 * s),
               (cx - 1.3 * s, cy - 0.05 * s)], fill=SKY)
    _bird(d, cx + 0.75 * s, cy - 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_immigrate(d, cx, cy, s):
    # come in to live: a figure + an arrow into a country box
    in_a(d, cx + 0.45 * s, cy + 0.1 * s, 0.7 * s)
    figure(d, cx - 0.55 * s, cy + 0.3 * s, 0.5 * s, WHITE)
    house(d, cx + 0.7 * s, cy + 0.55 * s, 0.35 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_commigrate(d, cx, cy, s):
    # move together as a group: a crowd + one shared arrow
    fig3(d, cx - 0.15 * s, cy + 0.3 * s, 0.65 * s)
    arrow_right(d, cx - 0.9 * s, cx + 1.0 * s, cy - 0.65 * s, GOLD, 9)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_intermigrate(d, cx, cy, s):
    # move back and forth between places: two figures + a both-ways arrow
    fig2(d, cx, cy + 0.3 * s, 0.6 * s)
    arrow_both(d, cx - 0.95 * s, cx + 0.95 * s, cy - 0.65 * s, GOLD, 9)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, SKY)


def _w_nonmigratory(d, cx, cy, s):
    # stays put: a bird perched on a branch + a red X over a route arrow
    tree(d, cx - 0.5 * s, cy + 0.1 * s, 0.6 * s)
    _bird(d, cx + 0.45 * s, cy - 0.35 * s, 0.4 * s)
    redx(d, cx + 0.9 * s, cy + 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_migrationist(d, cx, cy, s):
    # one who argues for migration: a figure + a speech bubble + a book
    figure(d, cx - 0.45 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _bubble(d, cx + 0.55 * s, cy - 0.55 * s, 0.4 * s, SKY)
    book(d, cx + 0.55 * s, cy + 0.55 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_emigrant(d, cx, cy, s):
    # a person leaving: a figure with a suitcase + an out arrow
    figure(d, cx - 0.25 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    bag(d, cx + 0.55 * s, cy + 0.5 * s, 0.4 * s, GOLD)
    arrow_left(d, cx + 0.35 * s, cx + 1.05 * s, cy - 0.6 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pre_migration(d, cx, cy, s):
    # before the move: a calendar + a bird still at home, arrow left
    calendar(d, cx - 0.45 * s, cy - 0.15 * s, 0.6 * s)
    _bird(d, cx + 0.6 * s, cy + 0.35 * s, 0.4 * s)
    arrow_left(d, cx - 0.35 * s, cx + 0.35 * s, cy - 0.75 * s, GOLD, 9)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_post_migration(d, cx, cy, s):
    # after the move: a calendar + a bird arrived, arrow right
    calendar(d, cx - 0.45 * s, cy - 0.15 * s, 0.6 * s)
    _bird(d, cx + 0.6 * s, cy + 0.35 * s, 0.4 * s)
    arrow_right(d, cx - 0.35 * s, cx + 0.35 * s, cy - 0.75 * s, GOLD, 9)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)


def _w_out_migration(d, cx, cy, s):
    # people flowing out: buildings + figures leaving to the right
    buildings(d, cx - 0.45 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    fig2(d, cx + 0.6 * s, cy + 0.35 * s, 0.4 * s)
    arrow_right(d, cx - 0.1 * s, cx + 1.0 * s, cy - 0.6 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ equi-
def _w_equal(d, cx, cy, s):
    # exactly the same: a perfectly balanced scale
    scale(d, cx, cy, 0.85 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_equivalent(d, cx, cy, s):
    # same value: two coins of the same size + a check
    coin(d, cx - 0.5 * s, cy, 0.5 * s, GOLD)
    coin(d, cx + 0.5 * s, cy, 0.5 * s, SKY)
    check(d, cx + 0.9 * s, cy - 0.75 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_equation(d, cx, cy, s):
    # a maths equation: a scale with two blocks + a pencil
    scale(d, cx - 0.2 * s, cy + 0.1 * s, 0.65 * s)
    d.rectangle([cx - 0.85 * s, cy - 0.55 * s, cx - 0.45 * s, cy - 0.15 * s],
                fill=GOLD)
    d.rectangle([cx + 0.05 * s, cy - 0.55 * s, cx + 0.45 * s, cy - 0.15 * s],
                fill=SKY)
    pencil(d, cx + 0.85 * s, cy + 0.5 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_equator(d, cx, cy, s):
    # the line dividing day and night equally: a globe + gold ring
    globe(d, cx, cy, 0.8 * s)
    d.ellipse([cx - 0.85 * s, cy - 0.18 * s, cx + 0.85 * s, cy + 0.18 * s],
              outline=GOLD, width=9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_equilibrium(d, cx, cy, s):
    # balance held steady: a scale + a flat calm line under it
    scale(d, cx, cy - 0.1 * s, 0.7 * s)
    d.line([(cx - 0.9 * s, cy + 0.8 * s), (cx + 0.9 * s, cy + 0.8 * s)],
           fill=GREEN, width=8)
    check(d, cx + 0.9 * s, cy - 0.75 * s, 0.3 * s)


def _w_equinox(d, cx, cy, s):
    # day and night equal: a sun and a moon, half and half
    sun(d, cx - 0.5 * s, cy - 0.1 * s, 0.45 * s)
    moon(d, cx + 0.5 * s, cy - 0.1 * s, 0.45 * s)
    d.line([(cx, cy - 0.75 * s), (cx, cy + 0.75 * s)], fill=GOLD, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_equilateral(d, cx, cy, s):
    # all sides equal: a triangle with a tick on each side
    d.polygon([(cx, cy - 0.85 * s), (cx - 0.85 * s, cy + 0.65 * s),
               (cx + 0.85 * s, cy + 0.65 * s)], outline=WHITE, width=9)
    d.line([(cx - 0.12 * s, cy - 0.55 * s), (cx + 0.12 * s, cy - 0.35 * s)],
           fill=GOLD, width=6)
    d.line([(cx - 0.75 * s, cy + 0.3 * s), (cx - 0.55 * s, cy + 0.5 * s)],
           fill=GOLD, width=6)
    d.line([(cx + 0.55 * s, cy + 0.5 * s), (cx + 0.75 * s, cy + 0.3 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_equity(d, cx, cy, s):
    # fairness: a scale + two figures treated the same
    scale(d, cx, cy - 0.25 * s, 0.6 * s)
    fig2(d, cx, cy + 0.6 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_equitable(d, cx, cy, s):
    # fair dealing: a scale + a check + two equal shares
    scale(d, cx - 0.15 * s, cy - 0.15 * s, 0.6 * s)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.32 * s)
    coin(d, cx - 0.5 * s, cy + 0.65 * s, 0.22 * s, GOLD)
    coin(d, cx + 0.4 * s, cy + 0.65 * s, 0.22 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_equidistant(d, cx, cy, s):
    # the same distance from both: a centre point + two equal arrows
    _dot(d, cx, cy, 0.12 * s, GOLD)
    _dot(d, cx - 0.85 * s, cy, 0.1 * s, SKY)
    _dot(d, cx + 0.85 * s, cy, 0.1 * s, SKY)
    arrow_both(d, cx - 0.75 * s, cx + 0.75 * s, cy - 0.55 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_equatorial(d, cx, cy, s):
    # near the equator: a globe + a red band + a hot sun
    globe(d, cx - 0.15 * s, cy + 0.1 * s, 0.7 * s)
    d.ellipse([cx - 0.8 * s, cy - 0.05 * s, cx + 0.5 * s, cy + 0.25 * s],
              outline=RED, width=8)
    sun(d, cx + 0.8 * s, cy - 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_equivocal(d, cx, cy, s):
    # two meanings at once: one speech bubble splitting into two arrows
    speech(d, cx - 0.2 * s, cy - 0.35 * s, 0.6 * s, WHITE)
    arrow_left(d, cx - 0.35 * s, cx + 0.15 * s, cy + 0.55 * s, SKY, 9)
    arrow_right(d, cx + 0.15 * s, cx + 0.95 * s, cy + 0.55 * s, GOLD, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_equanimity(d, cx, cy, s):
    # a calm, even mind: a heart + flat still water lines
    heart(d, cx, cy - 0.25 * s, 0.6 * s, RED)
    d.line([(cx - 0.9 * s, cy + 0.55 * s), (cx + 0.9 * s, cy + 0.55 * s)],
           fill=SKY, width=8)
    d.line([(cx - 0.7 * s, cy + 0.85 * s), (cx + 0.7 * s, cy + 0.85 * s)],
           fill=SKY, width=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_inequality(d, cx, cy, s):
    # not equal: a tipped scale + a red X
    _tilted_scale(d, cx, cy, 0.75 * s, tilt=0.35)
    redx(d, cx + 0.9 * s, cy - 0.7 * s, 0.32 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_equally(d, cx, cy, s):
    # in equal shares: two identical piles split by a divider
    d.rectangle([cx - 0.95 * s, cy - 0.1 * s, cx - 0.2 * s, cy + 0.6 * s],
                fill=GOLD)
    d.rectangle([cx + 0.2 * s, cy - 0.1 * s, cx + 0.95 * s, cy + 0.6 * s],
                fill=GOLD)
    d.line([(cx, cy - 0.6 * s), (cx, cy + 0.85 * s)], fill=WHITE, width=7)
    arrow_both(d, cx - 0.85 * s, cx + 0.85 * s, cy - 0.75 * s, SKY, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_equivalence(d, cx, cy, s):
    # being equivalent: two identical boxes linked both ways
    box(d, cx - 0.55 * s, cy + 0.1 * s, 0.5 * s, WHITE)
    box(d, cx + 0.55 * s, cy + 0.1 * s, 0.5 * s, WHITE)
    arrow_both(d, cx - 0.35 * s, cx + 0.35 * s, cy - 0.6 * s, GOLD, 9)
    check(d, cx, cy + 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_equate(d, cx, cy, s):
    # treat as the same: a circle and a square joined by a both-ways arrow
    d.ellipse([cx - 0.95 * s, cy - 0.5 * s, cx - 0.25 * s, cy + 0.2 * s],
              fill=SKY)
    d.rectangle([cx + 0.25 * s, cy - 0.5 * s, cx + 0.95 * s, cy + 0.2 * s],
                fill=GOLD)
    arrow_both(d, cx - 0.85 * s, cx + 0.85 * s, cy + 0.6 * s, WHITE, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ lev-
def _w_elevate(d, cx, cy, s):
    # lift higher: a box rising on a strong up arrow
    box(d, cx, cy + 0.15 * s, 0.55 * s, GOLD)
    arrow_up(d, cx + 0.85 * s, cy + 0.6 * s, cy - 0.7 * s, SKY, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_elevator(d, cx, cy, s):
    # a lift: a building shaft + a car + up/down arrows
    d.rectangle([cx - 0.7 * s, cy - 0.9 * s, cx + 0.7 * s, cy + 0.9 * s],
                outline=WHITE, width=7)
    d.rectangle([cx - 0.35 * s, cy - 0.15 * s, cx + 0.35 * s, cy + 0.55 * s],
                fill=GOLD)
    arrow_up(d, cx + 0.95 * s, cy + 0.3 * s, cy - 0.6 * s, SKY, 8)
    arrow_down(d, cx - 0.95 * s, cy - 0.3 * s, cy + 0.6 * s, SKY, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_relevant(d, cx, cy, s):
    # connected: two documents joined by linked rings
    doc(d, cx - 0.55 * s, cy + 0.1 * s, 0.5 * s)
    doc(d, cx + 0.55 * s, cy + 0.1 * s, 0.5 * s, SKY)
    ring(d, cx - 0.12 * s, cy - 0.55 * s, 0.22 * s, GOLD, 8)
    ring(d, cx + 0.12 * s, cy - 0.55 * s, 0.22 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_relieve(d, cx, cy, s):
    # lift a burden off: a heavy box lifted away + a relieved figure
    box(d, cx - 0.35 * s, cy - 0.35 * s, 0.5 * s, RED)
    arrow_up(d, cx + 0.6 * s, cy - 0.1 * s, cy - 0.8 * s, GOLD, 9)
    figure(d, cx + 0.1 * s, cy + 0.5 * s, 0.5 * s, WHITE)
    _smile(d, cx + 0.1 * s, cy + 0.5 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_relief(d, cx, cy, s):
    # feeling light again: a smiling figure + a sun + a heart
    figure(d, cx, cy + 0.3 * s, 0.65 * s, WHITE)
    _smile(d, cx, cy + 0.3 * s, 0.65 * s)
    sun(d, cx + 0.85 * s, cy - 0.65 * s, 0.28 * s)
    heart(d, cx - 0.85 * s, cy - 0.6 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_lever(d, cx, cy, s):
    # the tool that lifts: a lever + a box on its high end
    _lever(d, cx, cy + 0.15 * s, 0.8 * s)
    box(d, cx + 0.75 * s, cy - 0.15 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_leverage(d, cx, cy, s):
    # small force, big lift: a lever with a huge box up + a small arrow down
    _lever(d, cx, cy + 0.2 * s, 0.8 * s)
    box(d, cx + 0.7 * s, cy - 0.35 * s, 0.5 * s, GOLD)
    arrow_down(d, cx - 0.8 * s, cy - 0.5 * s, cy + 0.1 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_levitate(d, cx, cy, s):
    # float in the air: a figure hovering above its own shadow
    figure(d, cx, cy - 0.25 * s, 0.65 * s, WHITE)
    d.ellipse([cx - 0.5 * s, cy + 0.65 * s, cx + 0.5 * s, cy + 0.9 * s],
              fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_levitation(d, cx, cy, s):
    # magnetic floating: a train hovering above its track
    train(d, cx, cy - 0.3 * s, 0.6 * s, WHITE)
    d.line([(cx - 1.0 * s, cy + 0.55 * s), (cx + 1.0 * s, cy + 0.55 * s)],
           fill=GOLD, width=8)
    d.line([(cx - 0.5 * s, cy + 0.15 * s), (cx - 0.5 * s, cy + 0.45 * s)],
           fill=SKY, width=6)
    d.line([(cx + 0.5 * s, cy + 0.15 * s), (cx + 0.5 * s, cy + 0.45 * s)],
           fill=SKY, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_alleviate(d, cx, cy, s):
    # make lighter step by step: a big heavy box shrinking to a small one
    box(d, cx - 0.55 * s, cy + 0.1 * s, 0.55 * s, RED)
    arrow_right(d, cx - 0.05 * s, cx + 0.35 * s, cy + 0.1 * s, GOLD, 9)
    box(d, cx + 0.65 * s, cy + 0.3 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_alleviation(d, cx, cy, s):
    # the easing itself: a small light box + a down arrow + a check
    box(d, cx - 0.2 * s, cy + 0.1 * s, 0.5 * s, GREEN)
    down_a(d, cx + 0.75 * s, cy - 0.2 * s, 0.6 * s)
    check(d, cx + 0.8 * s, cy + 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_elevation(d, cx, cy, s):
    # height above sea level: a mountain + a flag on its peak
    d.polygon([(cx - 0.95 * s, cy + 0.85 * s), (cx, cy - 0.85 * s),
               (cx + 0.95 * s, cy + 0.85 * s)], fill=WHITE)
    d.polygon([(cx - 0.3 * s, cy - 0.25 * s), (cx, cy - 0.85 * s),
               (cx + 0.3 * s, cy - 0.25 * s)], fill=SKY)
    flag(d, cx, cy - 0.75 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_elevated(d, cx, cy, s):
    # raised up high: a train on a high track held by pillars
    train(d, cx, cy - 0.45 * s, 0.55 * s, WHITE)
    d.line([(cx - 1.0 * s, cy + 0.05 * s), (cx + 1.0 * s, cy + 0.05 * s)],
           fill=GOLD, width=9)
    d.line([(cx - 0.6 * s, cy + 0.05 * s), (cx - 0.6 * s, cy + 0.9 * s)],
           fill=WHITE, width=8)
    d.line([(cx + 0.6 * s, cy + 0.05 * s), (cx + 0.6 * s, cy + 0.9 * s)],
           fill=WHITE, width=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_relevance(d, cx, cy, s):
    # how things connect: two documents + a chain link between them
    doc(d, cx - 0.6 * s, cy + 0.1 * s, 0.5 * s)
    doc(d, cx + 0.6 * s, cy + 0.1 * s, 0.5 * s, SKY)
    ring(d, cx, cy - 0.4 * s, 0.25 * s, GOLD, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_levity(d, cx, cy, s):
    # too light, joking at the wrong time: a feather + wind lines
    _feather(d, cx - 0.2 * s, cy - 0.1 * s, 0.7 * s)
    wind_lines(d, cx + 0.6 * s, cy + 0.4 * s, 0.5 * s, direction=1)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_levy(d, cx, cy, s):
    # collect a tax: a coin + a document + an arrow into a strongbox
    coin(d, cx - 0.6 * s, cy - 0.3 * s, 0.4 * s, GOLD)
    doc(d, cx + 0.15 * s, cy - 0.3 * s, 0.45 * s)
    box(d, cx + 0.55 * s, cy + 0.55 * s, 0.4 * s, WHITE)
    arrow_down(d, cx - 0.6 * s, cy + 0.15 * s, cy + 0.55 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_leaven(d, cx, cy, s):
    # yeast that lifts dough: a loaf rising with bubbles + up arrows
    d.rounded_rectangle([cx - 0.8 * s, cy + 0.1 * s, cx + 0.8 * s, cy + 0.8 * s],
                        radius=int(0.3 * s), fill=GOLD)
    _dot(d, cx - 0.4 * s, cy + 0.45 * s, 0.09 * s, WHITE)
    _dot(d, cx + 0.3 * s, cy + 0.5 * s, 0.09 * s, WHITE)
    arrow_up(d, cx - 0.5 * s, cy - 0.1 * s, cy - 0.75 * s, SKY, 8)
    arrow_up(d, cx + 0.5 * s, cy - 0.1 * s, cy - 0.75 * s, SKY, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_relevantly(d, cx, cy, s):
    # on the point: a document + a link ring + a check
    doc(d, cx - 0.25 * s, cy + 0.1 * s, 0.6 * s)
    ring(d, cx + 0.7 * s, cy - 0.5 * s, 0.22 * s, GOLD, 8)
    check(d, cx + 0.75 * s, cy + 0.5 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_irrelevance(d, cx, cy, s):
    # no connection at all: two documents far apart + a red X
    doc(d, cx - 0.7 * s, cy + 0.1 * s, 0.45 * s)
    doc(d, cx + 0.7 * s, cy + 0.1 * s, 0.45 * s, SKY)
    redx(d, cx, cy - 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cantilever(d, cx, cy, s):
    # a beam held at one end only: a wall + an overhanging beam + strut
    d.rectangle([cx - 1.0 * s, cy - 0.9 * s, cx - 0.55 * s, cy + 0.9 * s],
                fill=WHITE)
    d.rectangle([cx - 0.55 * s, cy - 0.35 * s, cx + 1.0 * s, cy - 0.05 * s],
                fill=GOLD)
    d.line([(cx - 0.55 * s, cy + 0.55 * s), (cx + 0.55 * s, cy - 0.05 * s)],
           fill=SKY, width=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_unrelieved(d, cx, cy, s):
    # never lightened: a heavy box staying put + a red X over an up arrow
    box(d, cx - 0.2 * s, cy + 0.25 * s, 0.6 * s, RED)
    arrow_up(d, cx + 0.75 * s, cy + 0.5 * s, cy - 0.6 * s, SKY, 9)
    redx(d, cx + 0.75 * s, cy - 0.1 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_relievable(d, cx, cy, s):
    # can be lightened: a box + a down arrow + a check
    box(d, cx - 0.25 * s, cy + 0.1 * s, 0.55 * s, WHITE)
    down_a(d, cx + 0.7 * s, cy - 0.2 * s, 0.6 * s)
    check(d, cx + 0.75 * s, cy + 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GREEN)


# ------------------------------------------------------------------ vor-
def _w_carnivore(d, cx, cy, s):
    # a meat-eater: a lion-like animal + a bone
    dog(d, cx - 0.25 * s, cy + 0.15 * s, 0.7 * s, GOLD)
    _bone(d, cx + 0.65 * s, cy - 0.45 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_herbivore(d, cx, cy, s):
    # a grass-eater: a grazing animal + green leaves
    dog(d, cx - 0.2 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    _leaf(d, cx + 0.6 * s, cy - 0.5 * s, 0.4 * s)
    _leaf(d, cx + 0.85 * s, cy - 0.1 * s, 0.3 * s)
    sprout(d, cx + 0.55 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GREEN)


def _w_devour(d, cx, cy, s):
    # eat it all up: a wide mouth + a pizza slice going in
    _mouth(d, cx - 0.2 * s, cy + 0.25 * s, 0.7 * s)
    _pizza(d, cx + 0.7 * s, cy - 0.55 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_voracious(d, cx, cy, s):
    # greedy for more: a stack of books + an open mouth (reader)
    book(d, cx - 0.35 * s, cy + 0.35 * s, 0.5 * s, WHITE)
    book(d, cx - 0.35 * s, cy - 0.15 * s, 0.5 * s, SKY)
    _mouth(d, cx + 0.55 * s, cy - 0.4 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_carnivorous(d, cx, cy, s):
    # meat-eating nature: a bone + sharp teeth
    _bone(d, cx - 0.2 * s, cy - 0.25 * s, 0.6 * s)
    for k in range(3):
        x = cx - 0.5 * s + k * 0.5 * s
        d.polygon([(x - 0.15 * s, cy + 0.55 * s), (x + 0.15 * s, cy + 0.55 * s),
                   (x, cy + 0.95 * s)], fill=WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_herbivorous(d, cx, cy, s):
    # grass-eating nature: leaves + flat grazing teeth
    _leaf(d, cx - 0.3 * s, cy - 0.3 * s, 0.55 * s)
    _leaf(d, cx + 0.45 * s, cy - 0.45 * s, 0.4 * s)
    d.rectangle([cx - 0.7 * s, cy + 0.45 * s, cx + 0.7 * s, cy + 0.75 * s],
                fill=WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GREEN)


def _w_insectivore(d, cx, cy, s):
    # an insect-eater: a bat + tiny insects
    _bat(d, cx - 0.15 * s, cy - 0.15 * s, 0.7 * s)
    _dot(d, cx + 0.8 * s, cy - 0.6 * s, 0.08 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.2 * s, 0.08 * s, GOLD)
    _dot(d, cx + 0.7 * s, cy + 0.35 * s, 0.08 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_insectivorous(d, cx, cy, s):
    # insect-eating nature: a bird + tiny insects
    _bird(d, cx - 0.3 * s, cy - 0.15 * s, 0.6 * s)
    _dot(d, cx + 0.75 * s, cy - 0.6 * s, 0.08 * s, GOLD)
    _dot(d, cx + 0.9 * s, cy - 0.2 * s, 0.08 * s, GOLD)
    _dot(d, cx + 0.65 * s, cy + 0.35 * s, 0.08 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GREEN)


def _w_locavore(d, cx, cy, s):
    # eats local food: a figure + a market stall with vegetables
    figure(d, cx - 0.45 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    bag(d, cx + 0.5 * s, cy + 0.5 * s, 0.4 * s, GOLD)
    sprout(d, cx + 0.55 * s, cy - 0.35 * s, 0.4 * s)
    _apple(d, cx + 0.85 * s, cy - 0.65 * s, 0.28 * s)
    house(d, cx - 0.85 * s, cy - 0.65 * s, 0.3 * s, SKY)


def _w_frugivore(d, cx, cy, s):
    # a fruit-eater: a bat-like animal + a big apple
    _apple(d, cx - 0.35 * s, cy - 0.2 * s, 0.55 * s)
    dog(d, cx + 0.45 * s, cy + 0.3 * s, 0.5 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_piscivore(d, cx, cy, s):
    # a fish-eater: an osprey + a fish in its claws
    _bird(d, cx - 0.2 * s, cy - 0.35 * s, 0.6 * s, WHITE)
    fish(d, cx + 0.35 * s, cy + 0.45 * s, 0.5 * s, SKY)
    waves(d, cx, cy + 0.85 * s, 0.4 * s, SKY, n=1)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_detritivore(d, cx, cy, s):
    # eats dead matter: an earthworm + fallen leaves on soil
    _worm(d, cx, cy - 0.2 * s, 0.7 * s)
    _leaf(d, cx - 0.75 * s, cy - 0.6 * s, 0.3 * s, GREEN)
    _leaf(d, cx + 0.75 * s, cy - 0.55 * s, 0.3 * s, ORANGE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_granivore(d, cx, cy, s):
    # a seed-eater: a finch + scattered seeds
    _bird(d, cx - 0.25 * s, cy - 0.25 * s, 0.55 * s, GOLD)
    for k in range(5):
        _dot(d, cx - 0.6 * s + k * 0.3 * s, cy + 0.55 * s + 0.08 * s * (k % 2),
             0.08 * s, ORANGE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_nectarivore(d, cx, cy, s):
    # a nectar-eater: a hummingbird + a flower
    _flower(d, cx - 0.35 * s, cy + 0.1 * s, 0.6 * s)
    _bird(d, cx + 0.55 * s, cy - 0.35 * s, 0.4 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_folivore(d, cx, cy, s):
    # a leaf-eater: a koala-like animal up a tree eating leaves
    tree(d, cx - 0.35 * s, cy + 0.1 * s, 0.7 * s)
    _leaf(d, cx + 0.55 * s, cy - 0.5 * s, 0.4 * s)
    dog(d, cx + 0.4 * s, cy + 0.45 * s, 0.45 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GREEN)


def _w_voracity(d, cx, cy, s):
    # huge appetite: a mountain of empty plates + a bone
    for k in range(3):
        y = cy + 0.5 * s - k * 0.28 * s
        d.ellipse([cx - 0.8 * s, y - 0.12 * s, cx + 0.8 * s, y + 0.12 * s],
                  fill=WHITE)
    _bone(d, cx + 0.55 * s, cy - 0.55 * s, 0.4 * s)
    _mouth(d, cx - 0.45 * s, cy - 0.5 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_voraciously(d, cx, cy, s):
    # reading greedily: a book + speed lines + a hungry eye
    book(d, cx - 0.2 * s, cy + 0.15 * s, 0.6 * s, WHITE)
    wind_lines(d, cx + 0.55 * s, cy - 0.4 * s, 0.5 * s, direction=1)
    eye(d, cx + 0.6 * s, cy + 0.45 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_devourer(d, cx, cy, s):
    # something that eats everything: a fire eating timber
    flame(d, cx - 0.25 * s, cy - 0.3 * s, 0.7 * s)
    d.rectangle([cx - 0.9 * s, cy + 0.45 * s, cx + 0.9 * s, cy + 0.75 * s],
                fill=ORANGE)
    d.line([(cx - 0.9 * s, cy + 0.6 * s), (cx + 0.9 * s, cy + 0.6 * s)],
           fill=NAVY, width=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


# ------------------------------------------------------------------ luc-
def _w_lucid(d, cx, cy, s):
    # clear as light: a sun + a clear drop of water
    sun(d, cx - 0.35 * s, cy - 0.35 * s, 0.5 * s)
    _rays(d, cx - 0.35 * s, cy - 0.35 * s, 0.55 * s, GOLD, n=8)
    drop(d, cx + 0.55 * s, cy + 0.35 * s, 0.55 * s, SKY)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_illuminate(d, cx, cy, s):
    # pour light on: a street lamp shining onto the ground
    _lamp(d, cx - 0.2 * s, cy - 0.3 * s, 0.7 * s)
    d.line([(cx - 0.9 * s, cy + 0.75 * s), (cx + 0.9 * s, cy + 0.75 * s)],
           fill=WHITE, width=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_luminous(d, cx, cy, s):
    # full of light: a glowing bulb with rays
    bulb(d, cx, cy, 0.8 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_illumination(d, cx, cy, s):
    # lights as a display: three glowing lamps in a row
    _lamp(d, cx - 0.7 * s, cy - 0.1 * s, 0.4 * s)
    _lamp(d, cx, cy - 0.25 * s, 0.5 * s)
    _lamp(d, cx + 0.7 * s, cy - 0.1 * s, 0.4 * s)
    d.line([(cx - 0.95 * s, cy + 0.75 * s), (cx + 0.95 * s, cy + 0.75 * s)],
           fill=WHITE, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_translucent(d, cx, cy, s):
    # light passes through, dimmed: a frosted pane + a sun behind it
    sun(d, cx - 0.55 * s, cy - 0.2 * s, 0.45 * s)
    d.rectangle([cx - 0.1 * s, cy - 0.85 * s, cx + 0.95 * s, cy + 0.85 * s],
                outline=WHITE, width=8)
    d.line([(cx - 0.1 * s, cy - 0.85 * s), (cx + 0.95 * s, cy + 0.85 * s)],
           fill=WHITE, width=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_luminary(d, cx, cy, s):
    # a shining authority: a crowned figure + rays
    figure(d, cx, cy + 0.3 * s, 0.65 * s, WHITE)
    _crown(d, cx, cy - 0.75 * s, 0.35 * s)
    _rays(d, cx, cy + 0.1 * s, 0.85 * s, GOLD, n=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_luminosity(d, cx, cy, s):
    # how bright: a sun + a gauge dial with a needle
    sun(d, cx - 0.45 * s, cy - 0.3 * s, 0.5 * s)
    d.arc([cx + 0.1 * s, cy - 0.1 * s, cx + 1.0 * s, cy + 0.8 * s],
          start=180, end=360, fill=WHITE, width=8)
    d.line([(cx + 0.55 * s, cy + 0.35 * s), (cx + 0.85 * s, cy - 0.05 * s)],
           fill=RED, width=7)
    _dot(d, cx + 0.55 * s, cy + 0.35 * s, 0.08 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_luminescence(d, cx, cy, s):
    # cold light from a living thing: a firefly glowing in the dark
    _firefly(d, cx - 0.2 * s, cy - 0.1 * s, 0.7 * s)
    _dot(d, cx + 0.8 * s, cy - 0.7 * s, 0.08 * s, GOLD)
    _dot(d, cx + 0.9 * s, cy + 0.2 * s, 0.08 * s, GOLD)
    _dot(d, cx - 0.9 * s, cy + 0.5 * s, 0.08 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_luminescent(d, cx, cy, s):
    # giving off light: a glowing jellyfish
    _jelly(d, cx, cy - 0.1 * s, 0.75 * s)
    _dot(d, cx - 0.95 * s, cy - 0.7 * s, 0.08 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.7 * s, 0.08 * s, GOLD)
    _dot(d, cx + 0.9 * s, cy + 0.7 * s, 0.08 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_elucidate(d, cx, cy, s):
    # bring into the light: a magnifier over a dark box + a bulb
    box(d, cx - 0.45 * s, cy + 0.3 * s, 0.5 * s, NAVY)
    d.rectangle([cx - 0.95 * s, cy - 0.2 * s, cx + 0.05 * s, cy + 0.8 * s],
                outline=WHITE, width=6)
    mag(d, cx + 0.5 * s, cy - 0.35 * s, 0.5 * s)
    bulb(d, cx + 0.85 * s, cy - 0.75 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_elucidation(d, cx, cy, s):
    # the clearing-up: a bulb + a document + a check
    bulb(d, cx - 0.4 * s, cy - 0.35 * s, 0.55 * s)
    doc(d, cx + 0.5 * s, cy + 0.25 * s, 0.5 * s)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_lucidity(d, cx, cy, s):
    # crystal-clear thinking: an eye + a clear drop
    eye(d, cx - 0.25 * s, cy - 0.3 * s, 0.6 * s)
    drop(d, cx + 0.55 * s, cy + 0.4 * s, 0.5 * s, SKY)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_lucidly(d, cx, cy, s):
    # clearly, understandably: a speech bubble lit by a sun
    speech(d, cx - 0.15 * s, cy + 0.15 * s, 0.65 * s, WHITE)
    sun(d, cx + 0.7 * s, cy - 0.6 * s, 0.32 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pellucid(d, cx, cy, s):
    # see-through water: a stream with stones visible below
    waves(d, cx, cy - 0.25 * s, 0.7 * s, SKY, n=2)
    _dot(d, cx - 0.5 * s, cy + 0.45 * s, 0.12 * s, WHITE)
    _dot(d, cx + 0.1 * s, cy + 0.6 * s, 0.12 * s, GOLD)
    _dot(d, cx + 0.6 * s, cy + 0.4 * s, 0.12 * s, WHITE)
    sun(d, cx + 0.8 * s, cy - 0.75 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_bioluminescence(d, cx, cy, s):
    # living light in the sea: waves + glowing dots + a fish
    waves(d, cx, cy + 0.35 * s, 0.7 * s, SKY, n=2)
    fish(d, cx - 0.3 * s, cy - 0.4 * s, 0.5 * s, WHITE)
    _dot(d, cx + 0.6 * s, cy - 0.6 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.85 * s, cy + 0.1 * s, 0.09 * s, GOLD)
    _dot(d, cx - 0.85 * s, cy + 0.05 * s, 0.09 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_lumen(d, cx, cy, s):
    # the unit of light: a bulb + the number 800 (lumens)
    bulb(d, cx - 0.25 * s, cy - 0.15 * s, 0.7 * s)
    txt(d, cx + 0.55 * s, cy + 0.55 * s, '800', 64, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_illuminant(d, cx, cy, s):
    # a source of light: a big sun + rays reaching out
    sun(d, cx, cy, 0.6 * s)
    _rays(d, cx, cy, 0.7 * s, GOLD, n=10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_illuminating(d, cx, cy, s):
    # enlightening: a bulb lighting up a book
    bulb(d, cx - 0.3 * s, cy - 0.5 * s, 0.5 * s)
    book(d, cx + 0.1 * s, cy + 0.45 * s, 0.55 * s, WHITE)
    _rays(d, cx - 0.3 * s, cy - 0.5 * s, 0.55 * s, GOLD, n=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_luciferin(d, cx, cy, s):
    # the glowing chemical: a firefly + molecule dots
    _firefly(d, cx - 0.3 * s, cy - 0.1 * s, 0.6 * s)
    _dot(d, cx + 0.65 * s, cy - 0.55 * s, 0.12 * s, GOLD)
    _dot(d, cx + 0.85 * s, cy - 0.1 * s, 0.09 * s, SKY)
    _dot(d, cx + 0.6 * s, cy + 0.35 * s, 0.12 * s, GOLD)
    d.line([(cx + 0.65 * s, cy - 0.55 * s), (cx + 0.85 * s, cy - 0.1 * s)],
           fill=WHITE, width=5)
    d.line([(cx + 0.85 * s, cy - 0.1 * s), (cx + 0.6 * s, cy + 0.35 * s)],
           fill=WHITE, width=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_noctilucent(d, cx, cy, s):
    # shining at night: a moon + glowing clouds
    moon(d, cx - 0.45 * s, cy - 0.45 * s, 0.45 * s)
    cloud(d, cx + 0.35 * s, cy + 0.35 * s, 0.55 * s, SKY)
    _dot(d, cx + 0.35 * s, cy + 0.35 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.7 * s, cy + 0.15 * s, 0.07 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_lucent(d, cx, cy, s):
    # shining bright: a moon with rays over a bay
    moon(d, cx, cy - 0.25 * s, 0.55 * s)
    _rays(d, cx, cy - 0.25 * s, 0.65 * s, GOLD, n=8)
    waves(d, cx, cy + 0.65 * s, 0.5 * s, SKY, n=1)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_luminaire(d, cx, cy, s):
    # a light fixture: a ceiling lamp + a glowing pool below
    _lamp(d, cx, cy - 0.25 * s, 0.75 * s)
    d.ellipse([cx - 0.7 * s, cy + 0.65 * s, cx + 0.7 * s, cy + 0.9 * s],
              fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_relucent(d, cx, cy, s):
    # shining back by reflection: a sun + a lake mirroring it
    sun(d, cx - 0.35 * s, cy - 0.4 * s, 0.45 * s)
    waves(d, cx, cy + 0.35 * s, 0.7 * s, SKY, n=2)
    d.ellipse([cx - 0.35 * s, cy + 0.15 * s, cx + 0.35 * s, cy + 0.55 * s],
              outline=GOLD, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_liber(d, cx, cy, s):
    """liber- thumbnail: an open gate + a figure with raised arms."""
    _gate(d, cx, cy + 0.1 * s, 0.7 * s, open_=True)
    figure(d, cx - 0.1 * s, cy + 0.35 * s, 0.5 * s, WHITE)
    _arms_up(d, cx - 0.1 * s, cy + 0.35 * s, 0.5 * s)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_migr(d, cx, cy, s):
    """migr- thumbnail: a bird flying along a dotted route."""
    _bird(d, cx - 0.25 * s, cy - 0.2 * s, 0.6 * s)
    for k in range(5):
        _dot(d, cx - 0.7 * s + k * 0.35 * s, cy + 0.55 * s, 0.07 * s, GOLD)
    arrow_right(d, cx + 0.35 * s, cx + 1.05 * s, cy + 0.55 * s, SKY, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_equi(d, cx, cy, s):
    """equi- thumbnail: a perfectly balanced scale."""
    scale(d, cx, cy, 0.85 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_lev(d, cx, cy, s):
    """lev- thumbnail: a lever lifting a box."""
    _lever(d, cx, cy + 0.1 * s, 0.8 * s)
    box(d, cx + 0.7 * s, cy - 0.3 * s, 0.45 * s, GOLD)
    arrow_up(d, cx - 0.85 * s, cy + 0.4 * s, cy - 0.5 * s, SKY, 9)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_vor(d, cx, cy, s):
    """vor- thumbnail: an animal + a bone (eating)."""
    dog(d, cx - 0.3 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    _bone(d, cx + 0.6 * s, cy - 0.45 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _p_prefix_luc(d, cx, cy, s):
    """luc- thumbnail: a glowing bulb with rays."""
    bulb(d, cx, cy, 0.8 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ registry
PICTOS = {
    'liberal': _w_liberal, 'liberation': _w_liberation,
    'deliver': _w_deliver, 'liberate': _w_liberate,
    'liberated': _w_liberated, 'libertine': _w_libertine,
    'liberalism': _w_liberalism, 'liberally': _w_liberally,
    'liberator': _w_liberator, 'deliverance': _w_deliverance,
    'redeliver': _w_redeliver, 'undelivered': _w_undelivered,
    'nonliberal': _w_nonliberal, 'illiberal': _w_illiberal,
    'liberationist': _w_liberationist, 'liberalize': _w_liberalize,
    'migrate': _w_migrate, 'migration': _w_migration,
    'emigrate': _w_emigrate, 'immigration': _w_immigration,
    'emigration': _w_emigration, 'migratory': _w_migratory,
    'migrant': _w_migrant, 'transmigrate': _w_transmigrate,
    'transmigration': _w_transmigration, 'remigrate': _w_remigrate,
    'remigration': _w_remigration, 'immigrate': _w_immigrate,
    'commigrate': _w_commigrate, 'intermigrate': _w_intermigrate,
    'nonmigratory': _w_nonmigratory, 'migrationist': _w_migrationist,
    'emigrant': _w_emigrant, 'pre-migration': _w_pre_migration,
    'post-migration': _w_post_migration, 'out-migration': _w_out_migration,
    'equal': _w_equal, 'equivalent': _w_equivalent,
    'equation': _w_equation, 'equator': _w_equator,
    'equilibrium': _w_equilibrium, 'equinox': _w_equinox,
    'equilateral': _w_equilateral, 'equity': _w_equity,
    'equitable': _w_equitable, 'equidistant': _w_equidistant,
    'equatorial': _w_equatorial, 'equivocal': _w_equivocal,
    'equanimity': _w_equanimity, 'inequality': _w_inequality,
    'equally': _w_equally, 'equivalence': _w_equivalence,
    'equate': _w_equate,
    'elevate': _w_elevate, 'elevator': _w_elevator,
    'relevant': _w_relevant, 'relieve': _w_relieve,
    'relief': _w_relief, 'lever': _w_lever,
    'leverage': _w_leverage, 'levitate': _w_levitate,
    'levitation': _w_levitation, 'alleviate': _w_alleviate,
    'alleviation': _w_alleviation, 'elevation': _w_elevation,
    'elevated': _w_elevated, 'relevance': _w_relevance,
    'levity': _w_levity, 'levy': _w_levy,
    'leaven': _w_leaven, 'relevantly': _w_relevantly,
    'irrelevance': _w_irrelevance, 'cantilever': _w_cantilever,
    'unrelieved': _w_unrelieved, 'relievable': _w_relievable,
    'carnivore': _w_carnivore, 'herbivore': _w_herbivore,
    'devour': _w_devour, 'voracious': _w_voracious,
    'carnivorous': _w_carnivorous, 'herbivorous': _w_herbivorous,
    'insectivore': _w_insectivore, 'insectivorous': _w_insectivorous,
    'locavore': _w_locavore, 'frugivore': _w_frugivore,
    'piscivore': _w_piscivore, 'detritivore': _w_detritivore,
    'granivore': _w_granivore, 'nectarivore': _w_nectarivore,
    'folivore': _w_folivore, 'voracity': _w_voracity,
    'voraciously': _w_voraciously, 'devourer': _w_devourer,
    'lucid': _w_lucid, 'illuminate': _w_illuminate,
    'luminous': _w_luminous, 'illumination': _w_illumination,
    'translucent': _w_translucent, 'luminary': _w_luminary,
    'luminosity': _w_luminosity, 'luminescence': _w_luminescence,
    'luminescent': _w_luminescent, 'elucidate': _w_elucidate,
    'elucidation': _w_elucidation, 'lucidity': _w_lucidity,
    'lucidly': _w_lucidly, 'pellucid': _w_pellucid,
    'bioluminescence': _w_bioluminescence, 'lumen': _w_lumen,
    'illuminant': _w_illuminant, 'illuminating': _w_illuminating,
    'luciferin': _w_luciferin, 'noctilucent': _w_noctilucent,
    'lucent': _w_lucent, 'luminaire': _w_luminaire,
    'relucent': _w_relucent,
    'prefix-liber': _p_prefix_liber, 'prefix-migr': _p_prefix_migr,
    'prefix-equi': _p_prefix_equi, 'prefix-lev': _p_prefix_lev,
    'prefix-vor': _p_prefix_vor, 'prefix-luc': _p_prefix_luc,
}
