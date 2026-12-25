#!/usr/bin/env python3
"""Pictograms for Pictorary — Batch 7 Run 7C: 1級 prefixes
ortho- / paleo- / patho- / pyro- / socio- (104 words + 5 thumbnails).

Style: same flat pictogram style as picto_v20_run1 (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
the star() helper is not imported; small gold dots / plus marks are
used as accents instead.

Meanings follow data.json (words[].meaning) with
tools/batch7-run3-clean.json notes applied. Abstract words use a
simple concrete symbol / diagram / arrow motif, never blank.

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


def _tooth(d, cx, cy, s, color=WHITE):
    """A molar: crown with two bumps + root."""
    d.ellipse([cx - 0.55 * s, cy - 0.6 * s, cx - 0.02 * s, cy + 0.05 * s],
              fill=color)
    d.ellipse([cx + 0.02 * s, cy - 0.6 * s, cx + 0.55 * s, cy + 0.05 * s],
              fill=color)
    d.ellipse([cx - 0.5 * s, cy - 0.25 * s, cx + 0.5 * s, cy + 0.35 * s],
              fill=color)
    d.polygon([(cx - 0.4 * s, cy + 0.25 * s), (cx - 0.15 * s, cy + 0.25 * s),
               (cx - 0.28 * s, cy + 0.85 * s)], fill=color)
    d.polygon([(cx + 0.15 * s, cy + 0.25 * s), (cx + 0.4 * s, cy + 0.25 * s),
               (cx + 0.28 * s, cy + 0.85 * s)], fill=color)


def _bone(d, cx, cy, s, color=WHITE):
    """A bone: bar with two knobs at each end."""
    d.rectangle([cx - 0.8 * s, cy - 0.18 * s, cx + 0.8 * s, cy + 0.18 * s],
                fill=color)
    for dx in (-0.8, 0.8):
        d.ellipse([cx + dx * s - 0.3 * s, cy - 0.45 * s,
                   cx + dx * s + 0.05 * s, cy - 0.1 * s], fill=color)
        d.ellipse([cx + dx * s - 0.05 * s, cy - 0.45 * s,
                   cx + dx * s + 0.3 * s, cy - 0.1 * s], fill=color)
        d.ellipse([cx + dx * s - 0.3 * s, cy + 0.1 * s,
                   cx + dx * s + 0.05 * s, cy + 0.45 * s], fill=color)
        d.ellipse([cx + dx * s - 0.05 * s, cy + 0.1 * s,
                   cx + dx * s + 0.3 * s, cy + 0.45 * s], fill=color)


def _germ(d, cx, cy, s, color=RED):
    """A germ / virus: spiky round body with inner dots."""
    for k in range(8):
        a = math.pi * k / 4
        x1 = cx + 0.55 * s * math.cos(a)
        y1 = cy + 0.55 * s * math.sin(a)
        x2 = cx + 0.9 * s * math.cos(a)
        y2 = cy + 0.9 * s * math.sin(a)
        d.line([(x1, y1), (x2, y2)], fill=color, width=7)
    d.ellipse([cx - 0.55 * s, cy - 0.55 * s, cx + 0.55 * s, cy + 0.55 * s],
              fill=color)
    _dot(d, cx - 0.2 * s, cy - 0.15 * s, 0.09 * s, WHITE)
    _dot(d, cx + 0.22 * s, cy + 0.12 * s, 0.07 * s, WHITE)
    _dot(d, cx + 0.15 * s, cy - 0.25 * s, 0.06 * s, GOLD)


def _molecule(d, cx, cy, s, color=SKY):
    """A molecule: centre atom + three linked atoms."""
    d.line([(cx, cy), (cx - 0.55 * s, cy - 0.5 * s)], fill=color, width=6)
    d.line([(cx, cy), (cx + 0.55 * s, cy - 0.45 * s)], fill=color, width=6)
    d.line([(cx, cy), (cx, cy + 0.6 * s)], fill=color, width=6)
    d.ellipse([cx - 0.28 * s, cy - 0.28 * s, cx + 0.28 * s, cy + 0.28 * s],
              fill=GOLD)
    for (dx, dy) in ((-0.55, -0.5), (0.55, -0.45), (0, 0.6)):
        d.ellipse([cx + dx * s - 0.22 * s, cy + dy * s - 0.22 * s,
                   cx + dx * s + 0.22 * s, cy + dy * s + 0.22 * s],
                  fill=color)


def _scroll(d, cx, cy, s, color=WHITE):
    """An old scroll / document with rolled ends."""
    d.rectangle([cx - 0.7 * s, cy - 0.55 * s, cx + 0.7 * s, cy + 0.55 * s],
                fill=color)
    d.ellipse([cx - 0.95 * s, cy - 0.7 * s, cx - 0.55 * s, cy + 0.7 * s],
              fill=GOLD)
    d.ellipse([cx + 0.55 * s, cy - 0.7 * s, cx + 0.95 * s, cy + 0.7 * s],
              fill=GOLD)
    d.line([(cx - 0.45 * s, cy - 0.2 * s), (cx + 0.45 * s, cy - 0.2 * s)],
           fill=NAVY, width=5)
    d.line([(cx - 0.45 * s, cy + 0.1 * s), (cx + 0.45 * s, cy + 0.1 * s)],
           fill=NAVY, width=5)


def _capsule(d, cx, cy, s, color1=GOLD, color2=WHITE):
    """A medicine capsule, half gold half white."""
    d.rounded_rectangle([cx - 0.85 * s, cy - 0.3 * s, cx + 0.85 * s,
                         cy + 0.3 * s], radius=int(0.3 * s), fill=color1)
    d.rounded_rectangle([cx, cy - 0.3 * s, cx + 0.85 * s, cy + 0.3 * s],
                        radius=int(0.3 * s), fill=color2)


def _thermo(d, cx, cy, s, color=WHITE):
    """A thermometer: tube + bulb, red fill rising."""
    d.rectangle([cx - 0.18 * s, cy - 0.85 * s, cx + 0.18 * s, cy + 0.4 * s],
                fill=color)
    d.ellipse([cx - 0.4 * s, cy + 0.15 * s, cx + 0.4 * s, cy + 0.95 * s],
              fill=color)
    d.rectangle([cx - 0.08 * s, cy - 0.35 * s, cx + 0.08 * s, cy + 0.55 * s],
                fill=RED)
    d.ellipse([cx - 0.22 * s, cy + 0.33 * s, cx + 0.22 * s, cy + 0.77 * s],
              fill=RED)


def _volcano(d, cx, cy, s, color=ORANGE):
    """A volcano: cone with lava top + smoke cloud."""
    d.polygon([(cx - 0.95 * s, cy + 0.85 * s), (cx - 0.35 * s, cy - 0.45 * s),
               (cx + 0.35 * s, cy - 0.45 * s), (cx + 0.95 * s, cy + 0.85 * s)],
              fill=color)
    d.polygon([(cx - 0.35 * s, cy - 0.45 * s), (cx + 0.35 * s, cy - 0.45 * s),
               (cx + 0.15 * s, cy - 0.05 * s), (cx - 0.15 * s, cy - 0.05 * s)],
              fill=RED)
    cloud(d, cx, cy - 0.75 * s, 0.4 * s, WHITE)


def _network(d, cx, cy, s, color=SKY):
    """A small social network: dots joined by lines."""
    pts = [(-0.7, -0.5), (0.7, -0.55), (-0.85, 0.55), (0.85, 0.5),
           (0, 0.1)]
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            d.line([(cx + pts[i][0] * s, cy + pts[i][1] * s),
                    (cx + pts[j][0] * s, cy + pts[j][1] * s)],
                   fill=GOLD, width=4)
    for (dx, dy) in pts:
        d.ellipse([cx + dx * s - 0.16 * s, cy + dy * s - 0.16 * s,
                   cx + dx * s + 0.16 * s, cy + dy * s + 0.16 * s],
                  fill=color)
    d.ellipse([cx - 0.22 * s, cy - 0.12 * s, cx + 0.22 * s, cy + 0.32 * s],
              fill=GOLD)


def _bars(d, cx, cy, s, color=SKY):
    """A bar chart: three rising bars."""
    for i, h in enumerate((0.5, 0.85, 1.2)):
        x0 = cx + (i - 1) * 0.65 * s - 0.22 * s
        d.rectangle([x0, cy + 0.6 * s - h * s, x0 + 0.44 * s, cy + 0.6 * s],
                    fill=color if i < 2 else GOLD)
    d.line([(cx - 1.0 * s, cy + 0.6 * s), (cx + 1.0 * s, cy + 0.6 * s)],
           fill=WHITE, width=6)


def _burst(d, cx, cy, s, color=GOLD):
    """A firework burst: radiating dots + short rays."""
    for k in range(8):
        a = math.pi * k / 4
        x1 = cx + 0.35 * s * math.cos(a)
        y1 = cy + 0.35 * s * math.sin(a)
        x2 = cx + 0.8 * s * math.cos(a)
        y2 = cy + 0.8 * s * math.sin(a)
        d.line([(x1, y1), (x2, y2)], fill=color, width=6)
        _dot(d, x2, y2, 0.09 * s, color)
    _dot(d, cx, cy, 0.14 * s, WHITE)


def _crack(d, cx, cy, s, color=RED):
    """A zigzag crack line (broken heart / broken bone)."""
    d.line([(cx - 0.3 * s, cy - 0.5 * s), (cx + 0.05 * s, cy - 0.1 * s),
            (cx - 0.1 * s, cy + 0.2 * s), (cx + 0.3 * s, cy + 0.5 * s)],
           fill=color, width=7, joint='curve')


def _bed(d, cx, cy, s, color=WHITE):
    """A simple bed: frame + pillow + blanket."""
    d.rectangle([cx - 1.0 * s, cy + 0.1 * s, cx + 1.0 * s, cy + 0.75 * s],
                fill=color)
    d.rectangle([cx - 1.0 * s, cy - 0.55 * s, cx - 0.55 * s, cy + 0.1 * s],
                fill=color)
    d.rectangle([cx - 0.95 * s, cy - 0.35 * s, cx - 0.5 * s, cy + 0.05 * s],
                fill=SKY)
    d.rectangle([cx + 0.15 * s, cy + 0.1 * s, cx + 1.0 * s, cy + 0.75 * s],
                fill=GOLD)


def _strata(d, cx, cy, s):
    """Soil / rock layers: stacked coloured bands."""
    cols = [SKY, GOLD, GREEN, ORANGE]
    for i, c in enumerate(cols):
        y0 = cy - 0.8 * s + i * 0.42 * s
        d.rectangle([cx - 1.0 * s, y0, cx + 1.0 * s, y0 + 0.42 * s], fill=c)


def _dino(d, cx, cy, s, color=GREEN):
    """A tiny long-neck dinosaur silhouette (fossil-art stand-in)."""
    d.ellipse([cx - 0.55 * s, cy - 0.1 * s, cx + 0.55 * s, cy + 0.45 * s],
              fill=color)
    d.polygon([(cx - 0.5 * s, cy + 0.1 * s), (cx - 1.0 * s, cy + 0.5 * s),
               (cx - 0.4 * s, cy + 0.4 * s)], fill=color)
    d.line([(cx + 0.35 * s, cy - 0.1 * s), (cx + 0.45 * s, cy - 0.85 * s)],
           fill=color, width=12)
    d.ellipse([cx + 0.3 * s, cy - 1.0 * s, cx + 0.6 * s, cy - 0.7 * s],
              fill=color)
    d.line([(cx - 0.3 * s, cy + 0.4 * s), (cx - 0.3 * s, cy + 0.85 * s)],
           fill=color, width=10)
    d.line([(cx + 0.3 * s, cy + 0.4 * s), (cx + 0.3 * s, cy + 0.85 * s)],
           fill=color, width=10)


def _leaf(d, cx, cy, s, color=GREEN):
    """A simple leaf with a centre vein."""
    d.ellipse([cx - 0.5 * s, cy - 0.85 * s, cx + 0.5 * s, cy + 0.85 * s],
              fill=color)
    d.line([(cx, cy - 0.85 * s), (cx, cy + 0.85 * s)], fill=NAVY, width=5)

# ------------------------------------------------------------------ ortho- (正しい／まっすぐな)
def _w_orthodox(d, cx, cy, s):
    # the correct doctrine: a book with a gold check
    book(d, cx - 0.1 * s, cy + 0.1 * s, 0.85 * s)
    check(d, cx + 0.75 * s, cy - 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_orthography(d, cx, cy, s):
    # correct writing: a pencil over ruled lines with a check
    pencil(d, cx - 0.5 * s, cy - 0.45 * s, 0.6 * s)
    d.line([(cx - 0.9 * s, cy + 0.25 * s), (cx + 0.9 * s, cy + 0.25 * s)],
           fill=WHITE, width=6)
    d.line([(cx - 0.9 * s, cy + 0.6 * s), (cx + 0.9 * s, cy + 0.6 * s)],
           fill=WHITE, width=6)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_orthodontics(d, cx, cy, s):
    # straightening teeth: a tooth with a gold brace wire
    _tooth(d, cx - 0.1 * s, cy + 0.1 * s, 0.8 * s)
    d.line([(cx - 0.85 * s, cy - 0.35 * s), (cx + 0.65 * s, cy - 0.35 * s)],
           fill=GOLD, width=7)
    _dot(d, cx - 0.85 * s, cy - 0.35 * s, 0.1 * s, RED)
    _dot(d, cx + 0.65 * s, cy - 0.35 * s, 0.1 * s, RED)
    book(d, cx + 0.85 * s, cy - 0.65 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_orthopedic(d, cx, cy, s):
    # bone medicine: a bone with a gold check
    _bone(d, cx, cy + 0.1 * s, 0.8 * s)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_orthopedist(d, cx, cy, s):
    # the bone doctor: a figure with a bone
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s)
    _bone(d, cx + 0.6 * s, cy - 0.4 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_orthodontist(d, cx, cy, s):
    # the tooth-straightening doctor: a figure with a braced tooth
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s)
    _tooth(d, cx + 0.6 * s, cy - 0.35 * s, 0.5 * s)
    d.line([(cx + 0.15 * s, cy - 0.55 * s), (cx + 1.05 * s, cy - 0.55 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_unorthodox(d, cx, cy, s):
    # breaking the rule: a book crossed out in red
    book(d, cx - 0.1 * s, cy + 0.1 * s, 0.85 * s)
    redx(d, cx + 0.2 * s, cy + 0.1 * s, 0.75 * s, RED, 11)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_orthodoxy(d, cx, cy, s):
    # accepted correct belief: a balanced scale over a book
    scale(d, cx, cy - 0.25 * s, 0.8 * s)
    book(d, cx, cy + 0.7 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_orthogonal(d, cx, cy, s):
    # at right angles: a vertical and a horizontal line + square mark
    d.line([(cx, cy - 0.9 * s), (cx, cy + 0.9 * s)], fill=WHITE, width=9)
    d.line([(cx - 0.9 * s, cy + 0.3 * s), (cx + 0.9 * s, cy + 0.3 * s)],
           fill=GOLD, width=9)
    d.rectangle([cx, cy + 0.3 * s, cx + 0.3 * s, cy + 0.6 * s],
                outline=SKY, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_orthocenter(d, cx, cy, s):
    # the altitudes' meeting point: a triangle + three lines + gold dot
    d.polygon([(cx - 0.9 * s, cy + 0.7 * s), (cx, cy - 0.85 * s),
               (cx + 0.9 * s, cy + 0.7 * s)], outline=WHITE, width=8)
    d.line([(cx, cy - 0.85 * s), (cx, cy + 0.7 * s)], fill=GOLD, width=6)
    d.line([(cx - 0.9 * s, cy + 0.7 * s), (cx + 0.45 * s, cy - 0.1 * s)],
           fill=SKY, width=6)
    d.line([(cx + 0.9 * s, cy + 0.7 * s), (cx - 0.45 * s, cy - 0.1 * s)],
           fill=SKY, width=6)
    _dot(d, cx, cy + 0.1 * s, 0.14 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_orthographic(d, cx, cy, s):
    # of correct spelling: ruled lines + a checked pencil
    d.line([(cx - 0.9 * s, cy - 0.35 * s), (cx + 0.9 * s, cy - 0.35 * s)],
           fill=WHITE, width=6)
    d.line([(cx - 0.9 * s, cy + 0.05 * s), (cx + 0.9 * s, cy + 0.05 * s)],
           fill=WHITE, width=6)
    d.line([(cx - 0.9 * s, cy + 0.45 * s), (cx + 0.9 * s, cy + 0.45 * s)],
           fill=WHITE, width=6)
    pencil(d, cx - 0.55 * s, cy - 0.7 * s, 0.45 * s)
    check(d, cx + 0.8 * s, cy + 0.75 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_orthoepy(d, cx, cy, s):
    # correct pronunciation: a speech bubble + sound waves + check
    speech(d, cx - 0.15 * s, cy + 0.1 * s, 0.8 * s)
    waves(d, cx + 0.8 * s, cy - 0.5 * s, 0.35 * s, GOLD, n=2, w=5)
    check(d, cx - 0.85 * s, cy - 0.7 * s, 0.28 * s)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_orthotropism(d, cx, cy, s):
    # growing straight up: a sprout with a straight up-arrow
    sprout(d, cx - 0.15 * s, cy + 0.35 * s, 0.7 * s)
    arrow_up(d, cx + 0.7 * s, cy + 0.7 * s, cy - 0.8 * s, GOLD, w=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_orthognathous(d, cx, cy, s):
    # a straight jaw: a head profile with a straight vertical jaw line
    d.ellipse([cx - 0.6 * s, cy - 0.85 * s, cx + 0.6 * s, cy + 0.35 * s],
              fill=WHITE)
    d.rectangle([cx - 0.6 * s, cy + 0.15 * s, cx + 0.6 * s, cy + 0.85 * s],
                fill=WHITE)
    d.line([(cx + 0.6 * s, cy - 0.2 * s), (cx + 0.6 * s, cy + 0.85 * s)],
           fill=GOLD, width=8)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_orthopteran(d, cx, cy, s):
    # a straight-winged insect: body + long straight wings + legs
    d.ellipse([cx - 0.55 * s, cy - 0.25 * s, cx + 0.55 * s, cy + 0.25 * s],
              fill=GREEN)
    d.rectangle([cx - 0.85 * s, cy - 0.55 * s, cx + 0.85 * s, cy - 0.3 * s],
                fill=SKY)
    d.line([(cx - 0.3 * s, cy + 0.25 * s), (cx - 0.5 * s, cy + 0.85 * s)],
           fill=WHITE, width=6)
    d.line([(cx + 0.3 * s, cy + 0.25 * s), (cx + 0.5 * s, cy + 0.85 * s)],
           fill=WHITE, width=6)
    _dot(d, cx + 0.55 * s, cy - 0.1 * s, 0.08 * s, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_orthometric(d, cx, cy, s):
    # true height: a mountain with a vertical height arrow + ruler
    d.polygon([(cx - 0.95 * s, cy + 0.85 * s), (cx - 0.1 * s, cy - 0.55 * s),
               (cx + 0.75 * s, cy + 0.85 * s)], fill=SKY)
    arrow_up(d, cx + 0.85 * s, cy + 0.85 * s, cy - 0.7 * s, GOLD, w=8)
    ruler(d, cx - 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_orthostat(d, cx, cy, s):
    # a standing stone pillar: a tall upright slab on a ground line
    d.rectangle([cx - 0.35 * s, cy - 0.9 * s, cx + 0.35 * s, cy + 0.75 * s],
                fill=WHITE)
    d.rectangle([cx - 0.45 * s, cy + 0.6 * s, cx + 0.45 * s, cy + 0.75 * s],
                fill=GOLD)
    d.line([(cx - 1.0 * s, cy + 0.85 * s), (cx + 1.0 * s, cy + 0.85 * s)],
           fill=SKY, width=7)
    sun(d, cx + 0.85 * s, cy - 0.7 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_orthopnea(d, cx, cy, s):
    # breathing only while sitting up: a figure sitting up in bed
    _bed(d, cx, cy + 0.25 * s, 0.8 * s)
    figure(d, cx - 0.35 * s, cy - 0.35 * s, 0.55 * s, WHITE)
    wind_lines(d, cx + 0.55 * s, cy - 0.55 * s, 0.4 * s, 1, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_orthostatic(d, cx, cy, s):
    # of standing up: a standing figure with an up-arrow + heart
    figure(d, cx - 0.15 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    arrow_up(d, cx + 0.75 * s, cy + 0.6 * s, cy - 0.8 * s, GOLD, w=8)
    heart(d, cx - 0.85 * s, cy - 0.6 * s, 0.28 * s, RED)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_orthotropy(d, cx, cy, s):
    # different in two directions: a grid with long and short arrows
    d.line([(cx - 0.9 * s, cy - 0.4 * s), (cx + 0.9 * s, cy - 0.4 * s)],
           fill=WHITE, width=6)
    d.line([(cx - 0.9 * s, cy + 0.4 * s), (cx + 0.9 * s, cy + 0.4 * s)],
           fill=WHITE, width=6)
    d.line([(cx - 0.45 * s, cy - 0.85 * s), (cx - 0.45 * s, cy + 0.85 * s)],
           fill=WHITE, width=6)
    d.line([(cx + 0.45 * s, cy - 0.85 * s), (cx + 0.45 * s, cy + 0.85 * s)],
           fill=WHITE, width=6)
    arrow_right(d, cx - 0.85 * s, cx + 0.85 * s, cy - 0.4 * s, GOLD, w=7)
    arrow_up(d, cx + 0.45 * s, cy + 0.75 * s, cy + 0.45 * s, SKY, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_orthophosphate(d, cx, cy, s):
    # the fully hydrated phosphate salt: a bottle + a molecule diagram
    bottle(d, cx - 0.45 * s, cy + 0.15 * s, 0.75 * s)
    _molecule(d, cx + 0.6 * s, cy - 0.35 * s, 0.45 * s)
    drop(d, cx + 0.85 * s, cy + 0.6 * s, 0.28 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_orthomolecular(d, cx, cy, s):
    # nutrition at the molecular level: a molecule + a sprout
    _molecule(d, cx - 0.3 * s, cy - 0.25 * s, 0.6 * s)
    sprout(d, cx + 0.65 * s, cy + 0.45 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)

# ------------------------------------------------------------------ paleo- (古い)
def _w_paleontology(d, cx, cy, s):
    # the study of ancient life: a fossil bone under a magnifier
    _bone(d, cx - 0.15 * s, cy + 0.25 * s, 0.7 * s)
    mag(d, cx + 0.55 * s, cy - 0.5 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paleolithic(d, cx, cy, s):
    # the Old Stone Age: a stone axe + a flame
    d.polygon([(cx - 0.7 * s, cy - 0.3 * s), (cx + 0.1 * s, cy - 0.3 * s),
               (cx + 0.3 * s, cy + 0.3 * s), (cx - 0.5 * s, cy + 0.3 * s)],
              fill=WHITE)
    d.line([(cx + 0.2 * s, cy - 0.3 * s), (cx + 0.75 * s, cy + 0.75 * s)],
           fill=GOLD, width=8)
    flame(d, cx - 0.7 * s, cy + 0.55 * s, 0.3 * s)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paleozoic(d, cx, cy, s):
    # the ancient-life era: a spiral shell (ammonite) + waves
    for r in (0.75, 0.5, 0.28):
        d.arc([cx - r * s, cy - r * s - 0.1 * s, cx + r * s, cy + r * s - 0.1 * s],
              start=0, end=300, fill=GOLD, width=8)
    waves(d, cx, cy + 0.8 * s, 0.7 * s, SKY, n=3, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paleontologist(d, cx, cy, s):
    # the ancient-life scientist: a figure with a bone + magnifier
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s)
    _bone(d, cx + 0.6 * s, cy + 0.5 * s, 0.45 * s)
    mag(d, cx + 0.7 * s, cy - 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paleobotany(d, cx, cy, s):
    # ancient plants: a fossil leaf pressed in stone
    d.rectangle([cx - 0.95 * s, cy - 0.7 * s, cx + 0.95 * s, cy + 0.7 * s],
                fill=WHITE)
    _leaf(d, cx, cy, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_paleoclimate(d, cx, cy, s):
    # the ancient climate: an old globe under sun + cloud + clock
    globe(d, cx - 0.15 * s, cy + 0.2 * s, 0.55 * s, SKY)
    sun(d, cx - 0.85 * s, cy - 0.65 * s, 0.28 * s)
    cloud(d, cx + 0.7 * s, cy - 0.65 * s, 0.35 * s, WHITE)
    clock(d, cx + 0.85 * s, cy + 0.65 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_paleoecology(d, cx, cy, s):
    # ancient ecosystems: a tree + a globe + a magnifier
    tree(d, cx - 0.45 * s, cy + 0.25 * s, 0.65 * s)
    globe(d, cx + 0.6 * s, cy - 0.45 * s, 0.35 * s, SKY)
    mag(d, cx + 0.75 * s, cy + 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paleogeography(d, cx, cy, s):
    # ancient geography: a globe with a dotted old route
    globe(d, cx, cy + 0.05 * s, 0.75 * s, SKY)
    d.line([(cx - 0.55 * s, cy - 0.35 * s), (cx + 0.55 * s, cy + 0.45 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 0.55 * s, cy - 0.35 * s, 0.1 * s, RED)
    _dot(d, cx + 0.55 * s, cy + 0.45 * s, 0.1 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_paleomagnetism(d, cx, cy, s):
    # the ancient magnetic field: a magnet over the globe
    magnet(d, cx - 0.15 * s, cy - 0.45 * s, 0.6 * s)
    globe(d, cx, cy + 0.6 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_paleoanthropology(d, cx, cy, s):
    # ancient humans: a figure with a stone axe + a bone
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    d.polygon([(cx + 0.3 * s, cy - 0.55 * s), (cx + 0.85 * s, cy - 0.55 * s),
               (cx + 0.95 * s, cy - 0.1 * s), (cx + 0.4 * s, cy - 0.1 * s)],
              fill=SKY)
    _bone(d, cx + 0.6 * s, cy + 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paleoenvironment(d, cx, cy, s):
    # the ancient environment: globe + tree + waves + sun
    globe(d, cx, cy - 0.1 * s, 0.6 * s, SKY)
    tree(d, cx - 0.8 * s, cy + 0.55 * s, 0.4 * s)
    waves(d, cx + 0.75 * s, cy + 0.6 * s, 0.35 * s, SKY, n=2, w=5)
    sun(d, cx + 0.85 * s, cy - 0.75 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paleography(d, cx, cy, s):
    # the study of old writing: a scroll under a magnifier
    _scroll(d, cx - 0.1 * s, cy + 0.15 * s, 0.8 * s)
    mag(d, cx + 0.75 * s, cy - 0.6 * s, 0.32 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paleographer(d, cx, cy, s):
    # the old-documents scholar: a figure with a scroll + magnifier
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s)
    _scroll(d, cx + 0.6 * s, cy - 0.3 * s, 0.45 * s)
    mag(d, cx + 0.7 * s, cy + 0.55 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_paleohydrology(d, cx, cy, s):
    # ancient waters: waves + a drop over old stone layers
    waves(d, cx - 0.1 * s, cy - 0.35 * s, 0.8 * s, SKY, n=3, w=6)
    drop(d, cx + 0.8 * s, cy - 0.6 * s, 0.3 * s, SKY)
    _strata(d, cx, cy + 0.65 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paleoceanography(d, cx, cy, s):
    # the ancient ocean: a boat on waves + a globe
    boat(d, cx - 0.15 * s, cy - 0.2 * s, 0.8 * s)
    waves(d, cx, cy + 0.6 * s, 0.8 * s, SKY, n=3, w=6)
    globe(d, cx + 0.85 * s, cy - 0.65 * s, 0.28 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paleopathology(d, cx, cy, s):
    # disease in ancient bones: a cracked bone + a red germ
    _bone(d, cx - 0.15 * s, cy + 0.2 * s, 0.7 * s)
    _crack(d, cx - 0.15 * s, cy + 0.2 * s, 0.45 * s)
    _germ(d, cx + 0.75 * s, cy - 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paleoseismology(d, cx, cy, s):
    # ancient earthquakes: cracked ground + shaking buildings
    d.line([(cx - 1.0 * s, cy + 0.7 * s), (cx - 0.4 * s, cy + 0.3 * s),
            (cx, cy + 0.65 * s), (cx + 0.5 * s, cy + 0.3 * s),
            (cx + 1.0 * s, cy + 0.7 * s)], fill=RED, width=7,
           joint='curve')
    buildings(d, cx - 0.45 * s, cy - 0.35 * s, 0.55 * s)
    buildings(d, cx + 0.55 * s, cy - 0.2 * s, 0.45 * s, SKY)
    clock(d, cx + 0.85 * s, cy - 0.75 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paleosol(d, cx, cy, s):
    # ancient soil: layered earth with a sprout on top
    _strata(d, cx, cy + 0.2 * s, 0.75 * s)
    sprout(d, cx, cy - 0.6 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paleogene(d, cx, cy, s):
    # the early Tertiary: old layers + a leaf + a clock
    _strata(d, cx, cy + 0.35 * s, 0.6 * s)
    _leaf(d, cx - 0.45 * s, cy - 0.5 * s, 0.4 * s)
    clock(d, cx + 0.65 * s, cy - 0.55 * s, 0.32 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_paleoecologist(d, cx, cy, s):
    # the ancient-ecology scientist: a figure + a tree + a globe
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s)
    tree(d, cx + 0.55 * s, cy + 0.3 * s, 0.45 * s)
    globe(d, cx + 0.75 * s, cy - 0.6 * s, 0.28 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paleoart(d, cx, cy, s):
    # ancient-life art: a framed dinosaur picture + a pencil
    photo(d, cx - 0.1 * s, cy + 0.05 * s, 0.85 * s)
    _dino(d, cx - 0.1 * s, cy + 0.05 * s, 0.4 * s)
    pencil(d, cx + 0.85 * s, cy - 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ patho- (病気／苦しみ)
def _w_pathogen(d, cx, cy, s):
    # a disease-causing germ: a big spiky germ
    _germ(d, cx, cy, 0.85 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_pathological(d, cx, cy, s):
    # diseased / morbid: a germ under a magnifier, marked red
    _germ(d, cx - 0.15 * s, cy + 0.15 * s, 0.6 * s)
    mag(d, cx + 0.6 * s, cy - 0.55 * s, 0.35 * s)
    redx(d, cx + 0.85 * s, cy + 0.65 * s, 0.25 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pathologist(d, cx, cy, s):
    # the disease scientist: a figure with a clipboard + a germ
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.25 * s, 0.7 * s)
    clipboard(d, cx + 0.6 * s, cy - 0.15 * s, 0.5 * s)
    _germ(d, cx + 0.7 * s, cy + 0.6 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pathogenic(d, cx, cy, s):
    # able to cause disease: a germ with an arrow into a figure
    _germ(d, cx - 0.55 * s, cy - 0.35 * s, 0.45 * s)
    arrow_right(d, cx - 0.05 * s, cx + 0.45 * s, cy - 0.2 * s, RED, w=8)
    figure(d, cx + 0.7 * s, cy + 0.25 * s, 0.55 * s, SKY)
    _frown(d, cx + 0.7 * s, cy + 0.25 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pathogenesis(d, cx, cy, s):
    # how a disease starts: germ -> arrow -> sick figure (a chain)
    _germ(d, cx - 0.75 * s, cy - 0.4 * s, 0.35 * s)
    arrow_right(d, cx - 0.35 * s, cx + 0.05 * s, cy - 0.4 * s, GOLD, w=7)
    _germ(d, cx + 0.3 * s, cy - 0.4 * s, 0.25 * s, ORANGE)
    arrow_right(d, cx + 0.55 * s, cx + 0.85 * s, cy - 0.4 * s, RED, w=7)
    figure(d, cx + 0.35 * s, cy + 0.55 * s, 0.55 * s, WHITE)
    _frown(d, cx + 0.35 * s, cy + 0.55 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_pathophysiology(d, cx, cy, s):
    # how disease changes the body: a cracked heart + a gear
    heart(d, cx - 0.25 * s, cy + 0.05 * s, 0.6 * s, RED)
    _crack(d, cx - 0.25 * s, cy + 0.05 * s, 0.5 * s, WHITE)
    gear(d, cx + 0.75 * s, cy - 0.55 * s, 0.35 * s)
    gear(d, cx + 0.8 * s, cy + 0.6 * s, 0.28 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pathognomonic(d, cx, cy, s):
    # the tell-tale sign of one disease: a target + a gold check
    target(d, cx - 0.1 * s, cy + 0.1 * s, 0.8 * s)
    check(d, cx + 0.8 * s, cy - 0.65 * s, 0.3 * s)
    _germ(d, cx - 0.85 * s, cy - 0.7 * s, 0.25 * s)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_psychopath(d, cx, cy, s):
    # one without feeling for others: a figure with a broken heart
    figure(d, cx - 0.15 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    heart(d, cx + 0.8 * s, cy - 0.55 * s, 0.32 * s, RED)
    _crack(d, cx + 0.8 * s, cy - 0.55 * s, 0.28 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_neuropath(d, cx, cy, s):
    # one with a nerve disease: a cloud-like brain + a red bolt
    cloud(d, cx - 0.1 * s, cy - 0.35 * s, 0.7 * s, SKY)
    _bolt(d, cx + 0.7 * s, cy + 0.45 * s, 0.45 * s, RED)
    figure(d, cx - 0.55 * s, cy + 0.6 * s, 0.4 * s, WHITE)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_osteopath(d, cx, cy, s):
    # the bone-healing practitioner: a figure + a bone + a check
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.25 * s, 0.7 * s)
    _bone(d, cx + 0.6 * s, cy - 0.35 * s, 0.45 * s)
    check(d, cx + 0.75 * s, cy + 0.55 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_homeopath(d, cx, cy, s):
    # the home-remedy practitioner: a bottle + a healing drop
    bottle(d, cx - 0.3 * s, cy + 0.1 * s, 0.8 * s)
    drop(d, cx + 0.7 * s, cy - 0.5 * s, 0.35 * s, SKY)
    _plus(d, cx + 0.7 * s, cy + 0.55 * s, 0.28 * s, GREEN, w=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_allopath(d, cx, cy, s):
    # the conventional doctor: a figure + a capsule
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.25 * s, 0.7 * s)
    _capsule(d, cx + 0.6 * s, cy - 0.35 * s, 0.45 * s)
    _plus(d, cx + 0.7 * s, cy + 0.55 * s, 0.28 * s, RED, w=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pathomimicry(d, cx, cy, s):
    # faking illness: a figure in bed, frowning on purpose
    _bed(d, cx, cy + 0.3 * s, 0.85 * s)
    figure(d, cx - 0.45 * s, cy - 0.4 * s, 0.5 * s, WHITE)
    _frown(d, cx - 0.45 * s, cy - 0.4 * s, 0.5 * s)
    _thermo(d, cx + 0.75 * s, cy - 0.45 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pathobiology(d, cx, cy, s):
    # the biology of disease: a germ + a book + a magnifier
    _germ(d, cx - 0.4 * s, cy - 0.25 * s, 0.5 * s)
    book(d, cx + 0.45 * s, cy + 0.45 * s, 0.55 * s)
    mag(d, cx + 0.8 * s, cy - 0.6 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pathopoeia(d, cx, cy, s):
    # stirring emotion with words: a speech bubble + a heart
    speech(d, cx - 0.2 * s, cy - 0.15 * s, 0.8 * s)
    heart(d, cx + 0.75 * s, cy + 0.55 * s, 0.32 * s, RED)
    music_note(d, cx - 0.85 * s, cy - 0.7 * s, 0.3 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_pathocenosis(d, cx, cy, s):
    # a group of diseases together: three germs in a cluster
    _germ(d, cx - 0.55 * s, cy - 0.3 * s, 0.4 * s)
    _germ(d, cx + 0.55 * s, cy - 0.35 * s, 0.38 * s, ORANGE)
    _germ(d, cx, cy + 0.5 * s, 0.42 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pathography(d, cx, cy, s):
    # a life told through illness: a book + a heart + a figure
    book(d, cx - 0.2 * s, cy + 0.15 * s, 0.8 * s)
    heart(d, cx - 0.2 * s, cy - 0.15 * s, 0.3 * s, RED)
    figure(d, cx + 0.8 * s, cy + 0.35 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pathophobia(d, cx, cy, s):
    # fear of disease: a frightened figure facing a big germ
    figure(d, cx - 0.55 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _frown(d, cx - 0.55 * s, cy + 0.25 * s, 0.65 * s)
    _germ(d, cx + 0.6 * s, cy - 0.2 * s, 0.55 * s)
    redx(d, cx + 0.9 * s, cy + 0.65 * s, 0.22 * s, RED, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ pyro- (火)
def _w_pyrotechnic(d, cx, cy, s):
    # of fireworks: a firework burst over a flame
    _burst(d, cx, cy - 0.3 * s, 0.6 * s)
    flame(d, cx, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pyromaniac(d, cx, cy, s):
    # one obsessed with setting fires: a figure holding a flame
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s)
    flame(d, cx + 0.7 * s, cy - 0.35 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_pyrolysis(d, cx, cy, s):
    # breaking apart by heat: a molecule splitting over a flame
    flame(d, cx - 0.15 * s, cy + 0.55 * s, 0.4 * s)
    d.ellipse([cx - 0.75 * s, cy - 0.75 * s, cx - 0.35 * s, cy - 0.35 * s],
              fill=SKY)
    d.ellipse([cx + 0.35 * s, cy - 0.75 * s, cx + 0.75 * s, cy - 0.35 * s],
              fill=GOLD)
    arrow_left(d, cx - 0.2 * s, cx - 0.6 * s, cy - 0.55 * s, SKY, w=7)
    arrow_right(d, cx + 0.2 * s, cx + 0.6 * s, cy - 0.55 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pyrotechnics(d, cx, cy, s):
    # the art of fireworks: three bursts in the sky
    _burst(d, cx - 0.55 * s, cy - 0.35 * s, 0.4 * s)
    _burst(d, cx + 0.55 * s, cy - 0.45 * s, 0.35 * s, SKY)
    _burst(d, cx, cy + 0.45 * s, 0.45 * s, ORANGE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pyromania(d, cx, cy, s):
    # the urge to set fires: a flame inside a heart
    heart(d, cx, cy + 0.05 * s, 0.75 * s, RED)
    flame(d, cx, cy - 0.05 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_pyroclastic(d, cx, cy, s):
    # of a volcanic blast: an erupting volcano
    _volcano(d, cx, cy + 0.15 * s, 0.85 * s)
    flame(d, cx + 0.6 * s, cy - 0.75 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pyrometer(d, cx, cy, s):
    # a high-temperature gauge: a thermometer in a flame
    _thermo(d, cx - 0.15 * s, cy + 0.1 * s, 0.75 * s)
    flame(d, cx + 0.75 * s, cy - 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pyrophoric(d, cx, cy, s):
    # catching fire by itself: a flame sparking up alone
    flame(d, cx, cy + 0.15 * s, 0.6 * s)
    _dot(d, cx - 0.7 * s, cy - 0.6 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.6 * s, cy - 0.75 * s, 0.08 * s, ORANGE)
    _dot(d, cx + 0.85 * s, cy - 0.2 * s, 0.09 * s, GOLD)
    arrow_up(d, cx - 0.85 * s, cy + 0.7 * s, cy - 0.1 * s, SKY, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_pyrogenic(d, cx, cy, s):
    # born of fire / causing fever: a flame over a rock + a thermometer
    d.polygon([(cx - 0.85 * s, cy + 0.85 * s), (cx - 0.5 * s, cy + 0.1 * s),
               (cx + 0.1 * s, cy + 0.1 * s), (cx + 0.45 * s, cy + 0.85 * s)],
              fill=WHITE)
    flame(d, cx - 0.2 * s, cy - 0.45 * s, 0.45 * s)
    _thermo(d, cx + 0.75 * s, cy - 0.35 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pyrography(d, cx, cy, s):
    # burning pictures into wood: a board + a heated pencil + flame
    d.rectangle([cx - 0.9 * s, cy - 0.6 * s, cx + 0.9 * s, cy + 0.6 * s],
                fill=GOLD)
    flame(d, cx - 0.35 * s, cy, 0.3 * s)
    heart(d, cx + 0.35 * s, cy + 0.05 * s, 0.25 * s, RED)
    pencil(d, cx + 0.8 * s, cy - 0.65 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_pyrogravure(d, cx, cy, s):
    # fine burned-in artwork: a framed burned picture + a pencil
    photo(d, cx - 0.1 * s, cy + 0.05 * s, 0.85 * s)
    flame(d, cx - 0.1 * s, cy + 0.05 * s, 0.35 * s)
    pencil(d, cx + 0.85 * s, cy - 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pyroelectric(d, cx, cy, s):
    # electricity from heat: a flame + a lightning bolt
    flame(d, cx - 0.3 * s, cy + 0.1 * s, 0.6 * s)
    _bolt(d, cx + 0.65 * s, cy - 0.25 * s, 0.55 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_pyrolysate(d, cx, cy, s):
    # what heat-breaking leaves: split molecule pieces + a flame
    flame(d, cx - 0.55 * s, cy + 0.5 * s, 0.35 * s)
    d.ellipse([cx - 0.1 * s, cy - 0.7 * s, cx + 0.3 * s, cy - 0.3 * s],
              fill=SKY)
    d.ellipse([cx + 0.45 * s, cy - 0.4 * s, cx + 0.85 * s, cy],
              fill=GOLD)
    d.ellipse([cx + 0.2 * s, cy + 0.2 * s, cx + 0.6 * s, cy + 0.6 * s],
              fill=WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pyrometallurgy(d, cx, cy, s):
    # metalworking by fire: a gold ingot over a furnace flame
    d.rectangle([cx - 0.9 * s, cy + 0.35 * s, cx + 0.9 * s, cy + 0.85 * s],
                fill=WHITE)
    flame(d, cx, cy + 0.1 * s, 0.45 * s)
    d.polygon([(cx - 0.6 * s, cy - 0.25 * s), (cx + 0.6 * s, cy - 0.25 * s),
               (cx + 0.45 * s, cy - 0.7 * s), (cx - 0.45 * s, cy - 0.7 * s)],
              fill=GOLD)
    gear(d, cx + 0.85 * s, cy - 0.7 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_pyrosphere(d, cx, cy, s):
    # the sphere of fire: a globe ringed with flames
    globe(d, cx, cy + 0.05 * s, 0.6 * s, SKY)
    flame(d, cx - 0.75 * s, cy - 0.55 * s, 0.3 * s)
    flame(d, cx + 0.75 * s, cy - 0.55 * s, 0.3 * s)
    flame(d, cx, cy - 0.85 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_pyrotoxin(d, cx, cy, s):
    # a fever-causing poison: a bottle + a red drop + a thermometer
    bottle(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s)
    drop(d, cx + 0.65 * s, cy - 0.5 * s, 0.3 * s, RED)
    _thermo(d, cx + 0.8 * s, cy + 0.45 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pyrochemical(d, cx, cy, s):
    # chemistry at high heat: a flask bubbling over a flame
    bottle(d, cx - 0.15 * s, cy - 0.25 * s, 0.7 * s)
    flame(d, cx - 0.15 * s, cy + 0.65 * s, 0.35 * s)
    _dot(d, cx - 0.3 * s, cy - 0.5 * s, 0.08 * s, SKY)
    _dot(d, cx + 0.1 * s, cy - 0.65 * s, 0.07 * s, GOLD)
    _dot(d, cx + 0.85 * s, cy - 0.7 * s, 0.09 * s, GOLD)


def _w_pyroscope(d, cx, cy, s):
    # a radiation heat-gauge: a scope tube aimed at a flame
    flame(d, cx - 0.6 * s, cy - 0.3 * s, 0.5 * s)
    d.rectangle([cx - 0.1 * s, cy - 0.35 * s, cx + 0.9 * s, cy + 0.05 * s],
                fill=WHITE)
    d.ellipse([cx + 0.75 * s, cy - 0.5 * s, cx + 1.05 * s, cy + 0.2 * s],
              fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.85 * s, cy + 0.8 * s, 0.09 * s, RED)


def _w_pyrophobia(d, cx, cy, s):
    # fear of fire: a frightened figure facing a flame
    figure(d, cx - 0.55 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _frown(d, cx - 0.55 * s, cy + 0.25 * s, 0.65 * s)
    flame(d, cx + 0.6 * s, cy - 0.15 * s, 0.55 * s)
    redx(d, cx + 0.9 * s, cy + 0.65 * s, 0.22 * s, RED, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pyrogallol(d, cx, cy, s):
    # a developing chemical: a bottle + a molecule + a photo frame
    bottle(d, cx - 0.45 * s, cy + 0.15 * s, 0.75 * s)
    _molecule(d, cx + 0.55 * s, cy - 0.4 * s, 0.4 * s)
    photo(d, cx + 0.75 * s, cy + 0.55 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pyrograph(d, cx, cy, s):
    # the wood-burning tool: a heated pen with a flame tip
    pencil(d, cx - 0.2 * s, cy - 0.1 * s, 0.7 * s)
    flame(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s)
    d.rectangle([cx - 0.85 * s, cy + 0.55 * s, cx + 0.5 * s, cy + 0.85 * s],
                fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)

# ------------------------------------------------------------------ socio- (社会)
def _w_sociopath(d, cx, cy, s):
    # one who disregards others: a figure turning from a broken heart
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    heart(d, cx + 0.75 * s, cy - 0.5 * s, 0.32 * s, RED)
    _crack(d, cx + 0.75 * s, cy - 0.5 * s, 0.28 * s, WHITE)
    redx(d, cx + 0.85 * s, cy + 0.6 * s, 0.25 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_socioeconomic(d, cx, cy, s):
    # of society + money: a coin + buildings + two figures
    coin(d, cx - 0.55 * s, cy - 0.5 * s, 0.4 * s)
    buildings(d, cx + 0.55 * s, cy - 0.4 * s, 0.5 * s)
    fig2(d, cx, cy + 0.6 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sociologist(d, cx, cy, s):
    # the society scientist: a figure + a globe + a magnifier
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.25 * s, 0.7 * s)
    globe(d, cx + 0.6 * s, cy - 0.45 * s, 0.35 * s, SKY)
    mag(d, cx + 0.75 * s, cy + 0.5 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sociolinguistics(d, cx, cy, s):
    # language in society: two figures with speech bubbles
    figure(d, cx - 0.55 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    figure(d, cx + 0.55 * s, cy + 0.3 * s, 0.6 * s, SKY)
    speech(d, cx - 0.55 * s, cy - 0.55 * s, 0.4 * s)
    speech(d, cx + 0.55 * s, cy - 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sociopolitical(d, cx, cy, s):
    # of society + politics: a flag + buildings + two figures
    flag(d, cx - 0.7 * s, cy - 0.35 * s, 0.6 * s, RED)
    buildings(d, cx + 0.45 * s, cy - 0.35 * s, 0.55 * s)
    fig2(d, cx, cy + 0.6 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sociocultural(d, cx, cy, s):
    # of society + culture: a globe + a music note + two figures
    globe(d, cx - 0.45 * s, cy - 0.45 * s, 0.4 * s, SKY)
    music_note(d, cx + 0.6 * s, cy - 0.5 * s, 0.4 * s)
    fig2(d, cx, cy + 0.55 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sociometry(d, cx, cy, s):
    # measuring social ties: a network diagram + a ruler
    _network(d, cx - 0.1 * s, cy - 0.1 * s, 0.75 * s)
    ruler(d, cx + 0.85 * s, cy - 0.7 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sociobiology(d, cx, cy, s):
    # the biology of society: two figures + a sprout + a globe
    fig2(d, cx - 0.1 * s, cy + 0.45 * s, 0.55 * s)
    sprout(d, cx - 0.75 * s, cy - 0.55 * s, 0.4 * s)
    globe(d, cx + 0.75 * s, cy - 0.55 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sociodrama(d, cx, cy, s):
    # acting out social roles: two figures on a stage with speech
    fig2(d, cx, cy + 0.4 * s, 0.6 * s)
    speech(d, cx - 0.55 * s, cy - 0.55 * s, 0.4 * s)
    speech(d, cx + 0.6 * s, cy - 0.55 * s, 0.35 * s, SKY)
    d.line([(cx - 1.0 * s, cy + 0.85 * s), (cx + 1.0 * s, cy + 0.85 * s)],
           fill=GOLD, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_sociolect(d, cx, cy, s):
    # a social group's way of speaking: two speech bubbles, two colours
    figure(d, cx - 0.55 * s, cy + 0.35 * s, 0.6 * s, WHITE)
    figure(d, cx + 0.55 * s, cy + 0.35 * s, 0.6 * s, SKY)
    speech(d, cx - 0.55 * s, cy - 0.55 * s, 0.42 * s)
    speech(d, cx + 0.55 * s, cy - 0.55 * s, 0.42 * s, SKY)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_sociotechnical(d, cx, cy, s):
    # of society + technology: a gear + two figures
    gear(d, cx - 0.4 * s, cy - 0.4 * s, 0.5 * s)
    fig2(d, cx + 0.1 * s, cy + 0.5 * s, 0.55 * s)
    _dot(d, cx + 0.9 * s, cy - 0.75 * s, 0.09 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_sociomedical(d, cx, cy, s):
    # of society + medicine: a heart with a plus + two figures
    heart(d, cx - 0.15 * s, cy - 0.35 * s, 0.55 * s, RED)
    _plus(d, cx - 0.15 * s, cy - 0.35 * s, 0.25 * s, WHITE, w=7)
    fig2(d, cx, cy + 0.6 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sociodemographic(d, cx, cy, s):
    # population statistics of a society: three figures + a bar chart
    fig3(d, cx - 0.1 * s, cy - 0.35 * s, 0.55 * s)
    _bars(d, cx, cy + 0.55 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sociogram(d, cx, cy, s):
    # a map of social ties: a network diagram with a gold centre
    _network(d, cx, cy, 0.95 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_sociopathic(d, cx, cy, s):
    # like a sociopath: a figure + a broken heart + a red X
    figure(d, cx - 0.3 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.3 * s, cy + 0.2 * s, 0.7 * s)
    heart(d, cx + 0.75 * s, cy - 0.5 * s, 0.3 * s, RED)
    _crack(d, cx + 0.75 * s, cy - 0.5 * s, 0.26 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_sociocentric(d, cx, cy, s):
    # centred on society: a globe in the middle, figures around it
    globe(d, cx, cy, 0.45 * s, SKY)
    figure(d, cx - 0.85 * s, cy - 0.5 * s, 0.35 * s, WHITE)
    figure(d, cx + 0.85 * s, cy - 0.5 * s, 0.35 * s, WHITE)
    figure(d, cx - 0.85 * s, cy + 0.6 * s, 0.35 * s, SKY)
    figure(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s, SKY)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, GOLD)


def _w_sociogenic(d, cx, cy, s):
    # born from society: two figures with an arrow to a sprout
    fig2(d, cx - 0.35 * s, cy + 0.1 * s, 0.55 * s)
    arrow_right(d, cx + 0.25 * s, cx + 0.65 * s, cy - 0.1 * s, GOLD, w=7)
    sprout(d, cx + 0.8 * s, cy + 0.3 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_socioculturalism(d, cx, cy, s):
    # the belief in society + culture: a book + a globe + a note
    book(d, cx - 0.2 * s, cy + 0.2 * s, 0.8 * s)
    globe(d, cx - 0.2 * s, cy - 0.55 * s, 0.35 * s, SKY)
    music_note(d, cx + 0.8 * s, cy - 0.5 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_socioeconomics(d, cx, cy, s):
    # the study of society + money: a coin + a book + buildings
    coin(d, cx - 0.55 * s, cy - 0.5 * s, 0.4 * s)
    book(d, cx + 0.35 * s, cy - 0.35 * s, 0.55 * s)
    buildings(d, cx + 0.1 * s, cy + 0.6 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sociolinguist(d, cx, cy, s):
    # the language-in-society scholar: a figure + speech + a book
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.25 * s, 0.7 * s)
    speech(d, cx + 0.6 * s, cy - 0.55 * s, 0.4 * s)
    book(d, cx + 0.65 * s, cy + 0.5 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sociohistoric(d, cx, cy, s):
    # of society's history: a clock + old buildings + two figures
    clock(d, cx - 0.55 * s, cy - 0.5 * s, 0.4 * s)
    buildings(d, cx + 0.5 * s, cy - 0.4 * s, 0.5 * s)
    fig2(d, cx, cy + 0.6 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sociosexual(d, cx, cy, s):
    # social behaviour between people: two figures + a heart
    fig2(d, cx, cy + 0.25 * s, 0.6 * s)
    heart(d, cx, cy - 0.6 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_ortho(d, cx, cy, s):
    """ortho- thumbnail: straight and correct — a ruler + a gold check."""
    ruler(d, cx - 0.35 * s, cy + 0.05 * s, 0.8 * s)
    check(d, cx + 0.65 * s, cy - 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_paleo(d, cx, cy, s):
    """paleo- thumbnail: old — a fossil bone + a clock."""
    _bone(d, cx - 0.1 * s, cy + 0.25 * s, 0.7 * s)
    clock(d, cx + 0.7 * s, cy - 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_patho(d, cx, cy, s):
    """patho- thumbnail: disease — a germ + a red plus."""
    _germ(d, cx - 0.1 * s, cy + 0.1 * s, 0.65 * s)
    _plus(d, cx + 0.8 * s, cy - 0.65 * s, 0.3 * s, RED, w=9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_pyro(d, cx, cy, s):
    """pyro- thumbnail: fire — a big flame + sparks."""
    flame(d, cx, cy + 0.1 * s, 0.85 * s)
    _dot(d, cx - 0.8 * s, cy - 0.65 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.8 * s, cy - 0.7 * s, 0.08 * s, ORANGE)
    _dot(d, cx + 0.9 * s, cy + 0.6 * s, 0.09 * s, GOLD)


def _p_prefix_socio(d, cx, cy, s):
    """socio- thumbnail: society — two figures + a globe."""
    fig2(d, cx - 0.1 * s, cy + 0.35 * s, 0.6 * s)
    globe(d, cx + 0.75 * s, cy - 0.6 * s, 0.32 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ registry
PICTOS = {
    'orthodox': _w_orthodox, 'orthography': _w_orthography,
    'orthodontics': _w_orthodontics, 'orthopedic': _w_orthopedic,
    'orthopedist': _w_orthopedist, 'orthodontist': _w_orthodontist,
    'unorthodox': _w_unorthodox, 'orthodoxy': _w_orthodoxy,
    'orthogonal': _w_orthogonal, 'orthocenter': _w_orthocenter,
    'orthographic': _w_orthographic, 'orthoepy': _w_orthoepy,
    'orthotropism': _w_orthotropism, 'orthognathous': _w_orthognathous,
    'orthopteran': _w_orthopteran, 'orthometric': _w_orthometric,
    'orthostat': _w_orthostat, 'orthopnea': _w_orthopnea,
    'orthostatic': _w_orthostatic, 'orthotropy': _w_orthotropy,
    'orthophosphate': _w_orthophosphate,
    'orthomolecular': _w_orthomolecular,
    'paleontology': _w_paleontology, 'paleolithic': _w_paleolithic,
    'paleozoic': _w_paleozoic, 'paleontologist': _w_paleontologist,
    'paleobotany': _w_paleobotany, 'paleoclimate': _w_paleoclimate,
    'paleoecology': _w_paleoecology, 'paleogeography': _w_paleogeography,
    'paleomagnetism': _w_paleomagnetism,
    'paleoanthropology': _w_paleoanthropology,
    'paleoenvironment': _w_paleoenvironment,
    'paleography': _w_paleography, 'paleographer': _w_paleographer,
    'paleohydrology': _w_paleohydrology,
    'paleoceanography': _w_paleoceanography,
    'paleopathology': _w_paleopathology,
    'paleoseismology': _w_paleoseismology, 'paleosol': _w_paleosol,
    'paleogene': _w_paleogene, 'paleoecologist': _w_paleoecologist,
    'paleoart': _w_paleoart,
    'pathogen': _w_pathogen, 'pathological': _w_pathological,
    'pathologist': _w_pathologist, 'pathogenic': _w_pathogenic,
    'pathogenesis': _w_pathogenesis,
    'pathophysiology': _w_pathophysiology,
    'pathognomonic': _w_pathognomonic, 'psychopath': _w_psychopath,
    'neuropath': _w_neuropath, 'osteopath': _w_osteopath,
    'homeopath': _w_homeopath, 'allopath': _w_allopath,
    'pathomimicry': _w_pathomimicry, 'pathobiology': _w_pathobiology,
    'pathopoeia': _w_pathopoeia, 'pathocenosis': _w_pathocenosis,
    'pathography': _w_pathography, 'pathophobia': _w_pathophobia,
    'pyrotechnic': _w_pyrotechnic, 'pyromaniac': _w_pyromaniac,
    'pyrolysis': _w_pyrolysis, 'pyrotechnics': _w_pyrotechnics,
    'pyromania': _w_pyromania, 'pyroclastic': _w_pyroclastic,
    'pyrometer': _w_pyrometer, 'pyrophoric': _w_pyrophoric,
    'pyrogenic': _w_pyrogenic, 'pyrography': _w_pyrography,
    'pyrogravure': _w_pyrogravure, 'pyroelectric': _w_pyroelectric,
    'pyrolysate': _w_pyrolysate, 'pyrometallurgy': _w_pyrometallurgy,
    'pyrosphere': _w_pyrosphere, 'pyrotoxin': _w_pyrotoxin,
    'pyrochemical': _w_pyrochemical, 'pyroscope': _w_pyroscope,
    'pyrophobia': _w_pyrophobia, 'pyrogallol': _w_pyrogallol,
    'pyrograph': _w_pyrograph,
    'sociopath': _w_sociopath, 'socioeconomic': _w_socioeconomic,
    'sociologist': _w_sociologist, 'sociolinguistics': _w_sociolinguistics,
    'sociopolitical': _w_sociopolitical,
    'sociocultural': _w_sociocultural, 'sociometry': _w_sociometry,
    'sociobiology': _w_sociobiology, 'sociodrama': _w_sociodrama,
    'sociolect': _w_sociolect, 'sociotechnical': _w_sociotechnical,
    'sociomedical': _w_sociomedical,
    'sociodemographic': _w_sociodemographic, 'sociogram': _w_sociogram,
    'sociopathic': _w_sociopathic, 'sociocentric': _w_sociocentric,
    'sociogenic': _w_sociogenic, 'socioculturalism': _w_socioculturalism,
    'socioeconomics': _w_socioeconomics, 'sociolinguist': _w_sociolinguist,
    'sociohistoric': _w_sociohistoric, 'sociosexual': _w_sociosexual,
    'prefix-ortho': _p_prefix_ortho, 'prefix-paleo': _p_prefix_paleo,
    'prefix-patho': _p_prefix_patho, 'prefix-pyro': _p_prefix_pyro,
    'prefix-socio': _p_prefix_socio,
}
