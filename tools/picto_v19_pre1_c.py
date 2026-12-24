#!/usr/bin/env python3
"""Pictograms for Pictorary v1.10.0 — Batch 5 prefixes meso-, neo-,
octo-, omni-, pan-, proto- (Group 5C: 87 words + 6 thumbnails).

Style: same flat pictogram style as picto_v18 (navy + gold/white/sky/
red/green/orange, faceless, no busy background). Reuses picto_v12's
helpers and the video module's primitives (P.*). Text inside pictures
is numbers / unit symbols only. NO star shape anywhere (user decision
2026-12-23 「星はなくそう」): the star() helper is not imported;
small gold dots / plus marks are used as accents instead.

Meanings follow data.json v1.10.0 packs pre1-meso (13), pre1-neo
(18), pre1-octo (15), pre1-omni (14), pre1-pan (13), pre1-proto
(14), with tools/batch5-run3-decisions.md applied:
- DROPS respected (not drawn): panhandle, panglossian.
- Capital headwords stay capital (Mesolithic, Mesoamerica,
  Mesopotamia, Mesozoic, Neolithic) — file names and PICTOS keys
  keep the capitals (microSD.png is the precedent).
- omni- ("each thing, all") vs pan- ("the whole, pan-"): drawn so
  the two are distinct — omni- pictures show every individual item
  (all the dots / all the foods / all directions), pan- pictures
  show the whole globe / the whole view.
- neo- ("new") vs proto- ("first"): neo- pictures stress newness
  (sprout, glow, new-born), proto- pictures stress being first
  (a "1", an origin, a first model).
- Note-driven pictures: words marked 「絵にしにくい」 in the
  decisions doc are drawn as symbolic core-meaning pictures
  (see comments).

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


def _ring_dot(d, cx, cy, r, color=GOLD, w=6):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=w)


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


def _layers(d, cx, cy, s, colors, gap=0.06):
    """Three stacked horizontal bands (atmosphere / tissue layers)."""
    n = len(colors)
    h = (1.7 * s - gap * (n - 1)) / n
    y = cy - 0.85 * s
    for c in colors:
        d.rounded_rectangle([cx - 1.0 * s, y, cx + 1.0 * s, y + h],
                            radius=int(0.1 * s), fill=c)
        y += h + gap * s


def _octagon_pts(cx, cy, r):
    k = math.sqrt(2) - 1
    return [(cx - k * r, cy - r), (cx + k * r, cy - r),
            (cx + r, cy - k * r), (cx + r, cy + k * r),
            (cx + k * r, cy + r), (cx - k * r, cy + r),
            (cx - r, cy + k * r), (cx - r, cy - k * r)]


def _octopus(d, cx, cy, s, head=WHITE, arms=GOLD):
    """Round head + 8 wavy tentacles."""
    d.ellipse([cx - 0.55 * s, cy - 0.9 * s, cx + 0.55 * s, cy + 0.1 * s],
              fill=head)
    _dot(d, cx - 0.2 * s, cy - 0.45 * s, 0.06 * s, NAVY)
    _dot(d, cx + 0.2 * s, cy - 0.45 * s, 0.06 * s, NAVY)
    for i in range(8):
        x0 = cx - 0.45 * s + i * 0.129 * s
        pts = []
        for k in range(11):
            t = k / 10
            x = x0 + 0.1 * s * math.sin(t * math.pi * 2 + i)
            y = cy + 0.05 * s + t * 0.85 * s
            pts.append((x, y))
        d.line(pts, fill=arms, width=7, joint='curve')


def _column(d, cx, cy, s, color=WHITE):
    """Greek column: base, shaft, capital."""
    d.rectangle([cx - 0.35 * s, cy - 0.6 * s, cx + 0.35 * s, cy + 0.6 * s],
                fill=color)
    d.rectangle([cx - 0.5 * s, cy - 0.75 * s, cx + 0.5 * s, cy - 0.55 * s],
                fill=color)
    d.rectangle([cx - 0.5 * s, cy + 0.6 * s, cx + 0.5 * s, cy + 0.8 * s],
                fill=color)
    d.line([(cx, cy - 0.6 * s), (cx, cy + 0.6 * s)], fill=NAVY, width=4)


def _baby(d, cx, cy, s, color=WHITE):
    """Small baby: round head + swaddled body."""
    d.ellipse([cx - 0.3 * s, cy - 0.55 * s, cx + 0.3 * s, cy + 0.05 * s],
              fill=color)
    d.ellipse([cx - 0.45 * s, cy + 0.0 * s, cx + 0.45 * s, cy + 0.75 * s],
              fill=color)
    d.line([(cx - 0.45 * s, cy + 0.35 * s), (cx + 0.45 * s, cy + 0.35 * s)],
           fill=SKY, width=5)


def _piano(d, cx, cy, s):
    """Five white keys + three black keys."""
    for i in range(5):
        x0 = cx - 1.0 * s + i * 0.4 * s
        d.rectangle([x0, cy - 0.5 * s, x0 + 0.4 * s, cy + 0.5 * s],
                    outline=WHITE, width=5)
    for i in (0, 1, 3):
        x0 = cx - 1.0 * s + (i + 0.75) * 0.4 * s
        d.rectangle([x0, cy - 0.5 * s, x0 + 0.25 * s, cy + 0.05 * s],
                    fill=WHITE)


def _temple(d, cx, cy, s):
    """Greek temple: pediment + three columns + base."""
    d.polygon([(cx - 1.0 * s, cy - 0.15 * s), (cx, cy - 0.9 * s),
               (cx + 1.0 * s, cy - 0.15 * s)], fill=GOLD)
    for dx in (-0.65, 0, 0.65):
        _column(d, cx + dx * s, cy + 0.35 * s, 0.42 * s)
    d.rectangle([cx - 1.05 * s, cy + 0.8 * s, cx + 1.05 * s, cy + 0.95 * s],
                fill=WHITE)


def _step_pyramid(d, cx, cy, s, color=GOLD):
    """Stepped pyramid (Mesoamerica): three tiers + top."""
    d.rectangle([cx - 1.0 * s, cy + 0.45 * s, cx + 1.0 * s, cy + 0.95 * s],
                fill=color)
    d.rectangle([cx - 0.7 * s, cy - 0.05 * s, cx + 0.7 * s, cy + 0.45 * s],
                fill=color)
    d.rectangle([cx - 0.4 * s, cy - 0.55 * s, cx + 0.4 * s, cy - 0.05 * s],
                fill=color)
    d.rectangle([cx - 0.2 * s, cy - 0.9 * s, cx + 0.2 * s, cy - 0.55 * s],
                fill=color)


def _leaf(d, cx, cy, s, color=GREEN):
    """Simple leaf: pointed ellipse + centre vein."""
    d.polygon([(cx, cy - 0.9 * s), (cx + 0.55 * s, cy),
               (cx, cy + 0.9 * s), (cx - 0.55 * s, cy)], fill=color)
    d.line([(cx, cy - 0.85 * s), (cx, cy + 0.85 * s)], fill=NAVY, width=5)


# ------------------------------------------------------------------ meso- video
def _w_mesosphere(d, cx, cy, s):
    # the middle layer of the sky: 3 bands, the middle one gold
    _layers(d, cx, cy - 0.05 * s, 0.85 * s, [SKY, GOLD, WHITE])
    arrow_left(d, cx + 1.25 * s, cx + 0.35 * s, cy - 0.05 * s, RED, w=7)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)


def _w_Mesolithic(d, cx, cy, s):
    # the middle Stone Age: a stone axe + the sun
    d.polygon([(cx - 0.75 * s, cy - 0.55 * s), (cx + 0.1 * s, cy - 0.75 * s),
               (cx + 0.25 * s, cy - 0.1 * s), (cx - 0.6 * s, cy + 0.1 * s)],
              fill=WHITE)
    d.line([(cx - 0.35 * s, cy - 0.35 * s), (cx + 0.35 * s, cy + 0.85 * s)],
           fill=GOLD, width=9)
    sun(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_mesoscale(d, cx, cy, s):
    # the middle size: three squares, the middle one ringed in gold
    for i, (dx, r, c) in enumerate(((-0.7, 0.28, SKY), (0, 0.42, WHITE),
                                    (0.72, 0.55, SKY))):
        d.rectangle([cx + (dx - r) * s, cy - r * s, cx + (dx + r) * s,
                     cy + r * s], fill=c)
    ring(d, cx, cy, 0.6 * s, GOLD, 8)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, RED)


# ------------------------------------------------------------------ meso- added
def _w_Mesopotamia(d, cx, cy, s):
    # the land between two rivers: two blue waves, gold land, a house
    waves(d, cx, cy - 0.55 * s, 0.55 * s, SKY, n=2, w=6)
    waves(d, cx, cy + 0.55 * s, 0.55 * s, SKY, n=2, w=6)
    d.rectangle([cx - 1.0 * s, cy - 0.25 * s, cx + 1.0 * s, cy + 0.25 * s],
                fill=GOLD)
    house(d, cx, cy, 0.4 * s)
    sun(d, cx + 0.9 * s, cy - 0.85 * s, 0.25 * s)


def _w_mesoderm(d, cx, cy, s):
    # the middle germ layer: 3 bands, the middle one gold
    _layers(d, cx, cy, 0.85 * s, [WHITE, GOLD, SKY])
    arrow_left(d, cx + 1.25 * s, cx + 0.35 * s, cy, RED, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_mesophyll(d, cx, cy, s):
    # the inside of a leaf: a leaf with a gold inner layer
    _leaf(d, cx, cy, 0.9 * s)
    d.ellipse([cx - 0.22 * s, cy - 0.55 * s, cx + 0.22 * s, cy + 0.55 * s],
              fill=GOLD)
    _dot(d, cx + 0.85 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_meson(d, cx, cy, s):
    # a particle between others: three circles, the middle one gold
    d.ellipse([cx - 1.0 * s, cy - 0.25 * s, cx - 0.5 * s, cy + 0.25 * s],
              fill=SKY)
    d.ellipse([cx - 0.3 * s, cy - 0.3 * s, cx + 0.3 * s, cy + 0.3 * s],
              fill=GOLD)
    d.ellipse([cx + 0.5 * s, cy - 0.25 * s, cx + 1.0 * s, cy + 0.25 * s],
              fill=WHITE)
    ring(d, cx, cy, 0.45 * s, WHITE, 6)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, RED)


def _w_Mesozoic(d, cx, cy, s):
    # the middle age of life: a long-neck dinosaur + the sun
    d.ellipse([cx - 0.55 * s, cy - 0.1 * s, cx + 0.45 * s, cy + 0.6 * s],
              fill=GREEN)
    d.line([(cx + 0.3 * s, cy + 0.05 * s), (cx + 0.55 * s, cy - 0.75 * s)],
           fill=GREEN, width=14)
    d.ellipse([cx + 0.4 * s, cy - 0.95 * s, cx + 0.75 * s, cy - 0.6 * s],
              fill=GREEN)
    d.polygon([(cx - 0.55 * s, cy + 0.2 * s), (cx - 1.05 * s, cy - 0.35 * s),
               (cx - 0.45 * s, cy + 0.5 * s)], fill=GREEN)
    for dx in (-0.35, 0.25):
        d.line([(cx + dx * s, cy + 0.55 * s), (cx + dx * s, cy + 0.95 * s)],
               fill=GREEN, width=9)
    sun(d, cx - 0.85 * s, cy - 0.75 * s, 0.28 * s)


def _w_mesocarp(d, cx, cy, s):
    # the middle layer of a fruit: skin, gold flesh, red stone
    d.ellipse([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
              fill=WHITE)
    d.ellipse([cx - 0.6 * s, cy - 0.6 * s, cx + 0.6 * s, cy + 0.6 * s],
              fill=GOLD)
    d.ellipse([cx - 0.25 * s, cy - 0.25 * s, cx + 0.25 * s, cy + 0.25 * s],
              fill=RED)
    _leaf(d, cx + 0.85 * s, cy - 0.85 * s, 0.25 * s)


def _w_mesomorph(d, cx, cy, s):
    # the muscular body type: broad shoulders + strong arms
    d.ellipse([cx - 0.28 * s, cy - 0.85 * s, cx + 0.28 * s, cy - 0.3 * s],
              fill=WHITE)
    d.rounded_rectangle([cx - 0.55 * s, cy - 0.25 * s, cx + 0.55 * s,
                         cy + 0.55 * s], radius=int(0.2 * s), fill=WHITE)
    d.line([(cx - 0.55 * s, cy - 0.1 * s), (cx - 0.95 * s, cy + 0.5 * s)],
           fill=WHITE, width=10)
    d.line([(cx + 0.55 * s, cy - 0.1 * s), (cx + 0.95 * s, cy + 0.5 * s)],
           fill=WHITE, width=10)
    d.line([(cx - 0.3 * s, cy + 0.55 * s), (cx - 0.3 * s, cy + 0.95 * s)],
           fill=WHITE, width=10)
    d.line([(cx + 0.3 * s, cy + 0.55 * s), (cx + 0.3 * s, cy + 0.95 * s)],
           fill=WHITE, width=10)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_Mesoamerica(d, cx, cy, s):
    # the middle Americas: a stepped pyramid + the sun
    _step_pyramid(d, cx - 0.1 * s, cy + 0.05 * s, 0.75 * s)
    sun(d, cx + 0.9 * s, cy - 0.75 * s, 0.3 * s)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_mesopause(d, cx, cy, s):
    # the boundary above the mesosphere: two layers + a gold line
    d.rounded_rectangle([cx - 1.0 * s, cy - 0.85 * s, cx + 1.0 * s,
                         cy - 0.05 * s], radius=int(0.1 * s), fill=SKY)
    d.rounded_rectangle([cx - 1.0 * s, cy + 0.05 * s, cx + 1.0 * s,
                         cy + 0.85 * s], radius=int(0.1 * s), fill=WHITE)
    d.line([(cx - 1.05 * s, cy), (cx + 1.05 * s, cy)], fill=GOLD, width=9)
    arrow_up(d, cx + 0.8 * s, cy + 0.8 * s, cy - 0.8 * s, GOLD, w=7)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_mesentery(d, cx, cy, s):
    # the membrane holding the gut: a coiled tube on a gold sheet
    d.rectangle([cx - 1.0 * s, cy - 0.85 * s, cx + 1.0 * s, cy + 0.85 * s],
                fill=GOLD)
    pts = []
    for k in range(41):
        t = k / 40
        x = cx - 0.7 * s + t * 1.4 * s
        y = cy + 0.35 * s * math.sin(t * math.pi * 4)
        pts.append((x, y))
    d.line(pts, fill=WHITE, width=12, joint='curve')
    _dot(d, cx - 0.9 * s, cy - 0.7 * s, 0.09 * s, RED)

# ------------------------------------------------------------------ neo- video
def _w_neon(d, cx, cy, s):
    # a new element that glows: a bent glowing tube + rays
    d.arc([cx - 0.8 * s, cy - 0.8 * s, cx + 0.8 * s, cy + 0.8 * s],
          180, 360, fill=RED, width=12)
    d.line([(cx - 0.8 * s, cy), (cx - 0.8 * s, cy + 0.8 * s)], fill=RED,
           width=12)
    d.line([(cx + 0.8 * s, cy), (cx + 0.8 * s, cy + 0.8 * s)], fill=RED,
           width=12)
    for dx, dy in ((-0.95, -0.7), (0.95, -0.7), (0, -0.95)):
        d.line([(cx + dx * s, cy + dy * s), (cx + dx * 1.15 * s,
               cy + dy * 1.15 * s)], fill=GOLD, width=6)
    _dot(d, cx, cy + 0.95 * s, 0.09 * s, SKY)


def _w_neologism(d, cx, cy, s):
    # a brand-new word: a speech bubble with a gold plus
    _bubble(d, cx - 0.1 * s, cy - 0.15 * s, 0.85 * s)
    _plus(d, cx - 0.1 * s, cy - 0.15 * s, 0.35 * s, GOLD, w=9)
    sprout(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_neonatal(d, cx, cy, s):
    # of a new-born baby: a baby in a cradle
    d.rounded_rectangle([cx - 0.95 * s, cy + 0.15 * s, cx + 0.95 * s,
                         cy + 0.75 * s], radius=int(0.25 * s), fill=WHITE)
    d.line([(cx - 0.95 * s, cy + 0.15 * s), (cx - 1.05 * s, cy + 0.9 * s)],
           fill=GOLD, width=7)
    d.line([(cx + 0.95 * s, cy + 0.15 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=GOLD, width=7)
    _baby(d, cx, cy - 0.35 * s, 0.55 * s)
    heart(d, cx + 0.85 * s, cy - 0.75 * s, 0.28 * s, RED)


# ------------------------------------------------------------------ neo- added
def _w_Neolithic(d, cx, cy, s):
    # the new Stone Age: a polished axe + a sprout (farming begins)
    d.polygon([(cx - 0.75 * s, cy - 0.55 * s), (cx + 0.1 * s, cy - 0.75 * s),
               (cx + 0.25 * s, cy - 0.1 * s), (cx - 0.6 * s, cy + 0.1 * s)],
              fill=GOLD)
    d.line([(cx - 0.35 * s, cy - 0.35 * s), (cx + 0.35 * s, cy + 0.85 * s)],
           fill=WHITE, width=9)
    sprout(d, cx + 0.85 * s, cy - 0.6 * s, 0.4 * s)
    sun(d, cx - 0.85 * s, cy - 0.75 * s, 0.28 * s)


def _w_neophyte(d, cx, cy, s):
    # a beginner: a small sprout beside a small figure
    sprout(d, cx - 0.5 * s, cy + 0.25 * s, 0.65 * s)
    figure(d, cx + 0.6 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    _smile(d, cx + 0.6 * s, cy + 0.2 * s, 0.6 * s)
    _dot(d, cx, cy - 0.9 * s, 0.1 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_neoclassical(d, cx, cy, s):
    # the new classical style: a column + a fresh sprout
    _column(d, cx - 0.3 * s, cy + 0.05 * s, 0.8 * s)
    sprout(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s)
    arrow_right(d, cx - 1.1 * s, cx + 1.1 * s, cy + 0.9 * s, GOLD, w=6)


def _w_neoliberal(d, cx, cy, s):
    # symbolic: new free-market thinking — a coin rising + a flag
    coin(d, cx - 0.35 * s, cy + 0.1 * s, 0.5 * s)
    arrow_up(d, cx + 0.55 * s, cy + 0.6 * s, cy - 0.7 * s, GOLD, w=8)
    flag(d, cx + 0.85 * s, cy - 0.75 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_neoconservative(d, cx, cy, s):
    # symbolic: new conservatism — a shield + a check + a sprout
    shield(d, cx - 0.2 * s, cy - 0.05 * s, 0.8 * s)
    check(d, cx - 0.2 * s, cy - 0.05 * s, 0.35 * s)
    sprout(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx + 0.9 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_neophobia(d, cx, cy, s):
    # fear of new things: a frowning figure + a new box crossed out
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.45 * s, cy + 0.25 * s, 0.7 * s)
    box(d, cx + 0.65 * s, cy - 0.3 * s, 0.55 * s, GOLD)
    redx(d, cx + 0.65 * s, cy - 0.3 * s, 0.4 * s, RED, 11)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_neoteny(d, cx, cy, s):
    # staying young: a big figure + an arrow back to a small one
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.75 * s, SKY)
    _baby(d, cx + 0.65 * s, cy + 0.35 * s, 0.45 * s)
    d.arc([cx - 0.85 * s, cy - 0.95 * s, cx + 0.85 * s, cy - 0.35 * s],
          180, 360, fill=GOLD, width=6)
    d.polygon([(cx + 0.85 * s - 14, cy - 0.65 * s - 14),
               (cx + 0.85 * s - 14, cy - 0.65 * s + 14),
               (cx + 0.85 * s + 14, cy - 0.65 * s)], fill=GOLD)
    _dot(d, cx, cy + 0.95 * s, 0.09 * s, GOLD)


def _w_neoplasm(d, cx, cy, s):
    # a new growth: a cell with a growing lump
    d.ellipse([cx - 0.8 * s, cy - 0.8 * s, cx + 0.8 * s, cy + 0.8 * s],
              outline=WHITE, width=8)
    d.ellipse([cx - 0.25 * s, cy - 0.25 * s, cx + 0.25 * s, cy + 0.25 * s],
              fill=SKY)
    d.ellipse([cx + 0.35 * s, cy - 0.85 * s, cx + 0.95 * s, cy - 0.25 * s],
              fill=RED)
    _dot(d, cx - 0.9 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_neoprene(d, cx, cy, s):
    # synthetic rubber: a wavy rubber sheet + a drop
    pts = []
    for k in range(21):
        t = k / 20
        x = cx - 1.0 * s + t * 2.0 * s
        y = cy - 0.15 * s + 0.15 * s * math.sin(t * math.pi * 3)
        pts.append((x, y))
    d.line(pts, fill=WHITE, width=12, joint='curve')
    pts = []
    for k in range(21):
        t = k / 20
        x = cx - 1.0 * s + t * 2.0 * s
        y = cy + 0.45 * s + 0.15 * s * math.sin(t * math.pi * 3)
        pts.append((x, y))
    d.line(pts, fill=WHITE, width=12, joint='curve')
    drop(d, cx + 0.85 * s, cy - 0.8 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_neocolonialism(d, cx, cy, s):
    # symbolic: new colonial rule — a globe with a flag planted on it
    globe(d, cx - 0.15 * s, cy + 0.2 * s, 0.7 * s, SKY)
    flag(d, cx + 0.55 * s, cy - 0.55 * s, 0.5 * s, GOLD)
    coin(d, cx + 0.85 * s, cy + 0.65 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_neomort(d, cx, cy, s):
    # a brain-dead body: a figure lying flat + a flat line
    d.rounded_rectangle([cx - 1.0 * s, cy + 0.15 * s, cx + 1.0 * s,
                         cy + 0.65 * s], radius=int(0.15 * s), fill=WHITE)
    d.ellipse([cx - 0.85 * s, cy - 0.35 * s, cx - 0.35 * s, cy + 0.15 * s],
              fill=WHITE)
    d.rectangle([cx - 0.35 * s, cy - 0.1 * s, cx + 0.85 * s, cy + 0.15 * s],
                fill=WHITE)
    d.line([(cx - 1.0 * s, cy - 0.75 * s), (cx - 0.3 * s, cy - 0.75 * s)],
           fill=GOLD, width=6)
    d.line([(cx - 0.3 * s, cy - 0.75 * s), (cx - 0.1 * s, cy - 0.95 * s)],
           fill=GOLD, width=6)
    d.line([(cx - 0.1 * s, cy - 0.95 * s), (cx + 0.1 * s, cy - 0.55 * s)],
           fill=GOLD, width=6)
    d.line([(cx + 0.1 * s, cy - 0.55 * s), (cx + 1.0 * s, cy - 0.55 * s)],
           fill=GOLD, width=6)
    _dot(d, cx + 0.95 * s, cy + 0.9 * s, 0.09 * s, RED)


def _w_neotropical(d, cx, cy, s):
    # the new tropics: a palm-like tree + the sun + a small globe
    tree(d, cx - 0.25 * s, cy + 0.15 * s, 0.8 * s)
    sun(d, cx + 0.8 * s, cy - 0.7 * s, 0.32 * s)
    globe(d, cx + 0.8 * s, cy + 0.65 * s, 0.25 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_neology(d, cx, cy, s):
    # making new words: a pencil + a bubble with a plus
    pencil(d, cx - 0.6 * s, cy + 0.2 * s, 0.7 * s)
    _bubble(d, cx + 0.55 * s, cy - 0.45 * s, 0.5 * s, GOLD)
    _plus(d, cx + 0.55 * s, cy - 0.45 * s, 0.25 * s, GOLD, w=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_neonate(d, cx, cy, s):
    # a new-born baby: a small baby + a heart
    _baby(d, cx - 0.15 * s, cy + 0.15 * s, 0.75 * s)
    heart(d, cx + 0.8 * s, cy - 0.65 * s, 0.32 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_neomycin(d, cx, cy, s):
    # an antibiotic: a medicine bottle + germs crossed out
    bottle(d, cx - 0.35 * s, cy - 0.05 * s, 0.8 * s)
    for dx, dy in ((0.55, -0.5), (0.85, 0.1), (0.55, 0.6)):
        _dot(d, cx + dx * s, cy + dy * s, 0.1 * s, RED)
    redx(d, cx + 0.7 * s, cy + 0.05 * s, 0.55 * s, RED, 11)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ octo- video
def _w_octopus(d, cx, cy, s):
    # eight arms: a round head + 8 wavy tentacles
    _octopus(d, cx, cy, 0.95 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_octagon(d, cx, cy, s):
    # the 8-sided shape: a filled white octagon + "8"
    d.polygon(_octagon_pts(cx, cy, 0.85 * s), fill=WHITE)
    txt(d, cx, cy - 0.75 * s, '8', 44)
    _dot(d, cx, cy + 0.95 * s, 0.09 * s, GOLD)


def _w_octave(d, cx, cy, s):
    # the 8th note: piano keys + a music note + "8"
    _piano(d, cx - 0.1 * s, cy + 0.2 * s, 0.75 * s)
    music_note(d, cx + 0.85 * s, cy - 0.65 * s, 0.45 * s)
    txt(d, cx - 0.85 * s, cy - 0.7 * s, '8', 44)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ octo- added
def _w_October(d, cx, cy, s):
    # the 10th month: a calendar showing "10" + a falling leaf
    calendar(d, cx - 0.2 * s, cy - 0.1 * s, 0.8 * s)
    txt(d, cx - 0.2 * s, cy + 0.1 * s, '10', 44)
    _leaf(d, cx + 0.85 * s, cy - 0.6 * s, 0.3 * s, ORANGE)
    _leaf(d, cx + 0.7 * s, cy + 0.65 * s, 0.25 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_octogenarian(d, cx, cy, s):
    # a person in their 80s: a figure + "80"
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.2 * s, 0.7 * s)
    txt(d, cx + 0.65 * s, cy - 0.35 * s, '80', 52)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_octagonal(d, cx, cy, s):
    # 8-sided (adjective): a hollow octagon outline + a gold dot
    d.polygon(_octagon_pts(cx, cy, 0.85 * s), outline=WHITE, width=8)
    d.polygon(_octagon_pts(cx, cy, 0.5 * s), fill=GOLD)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, RED)


def _w_octopod(d, cx, cy, s):
    # the 8-armed group: a centre body + 8 straight arms
    d.ellipse([cx - 0.35 * s, cy - 0.35 * s, cx + 0.35 * s, cy + 0.35 * s],
              fill=WHITE)
    for i in range(8):
        a = i * math.pi / 4
        x1 = cx + 0.35 * s * math.cos(a)
        y1 = cy + 0.35 * s * math.sin(a)
        x2 = cx + 0.95 * s * math.cos(a)
        y2 = cy + 0.95 * s * math.sin(a)
        d.line([(x1, y1), (x2, y2)], fill=GOLD, width=8)
        _dot(d, x2, y2, 0.08 * s, GOLD)
    _dot(d, cx - 0.15 * s, cy - 0.1 * s, 0.06 * s, NAVY)
    _dot(d, cx + 0.15 * s, cy - 0.1 * s, 0.06 * s, NAVY)


def _w_octuple(d, cx, cy, s):
    # 8 times: eight small squares + "8"
    for i in range(8):
        x0 = cx - 0.95 * s + (i % 4) * 0.5 * s
        y0 = cy - 0.55 * s + (i // 4) * 0.5 * s
        d.rectangle([x0, y0, x0 + 0.38 * s, y0 + 0.38 * s],
                    fill=SKY if i % 2 == 0 else WHITE)
    txt(d, cx, cy + 0.75 * s, '8', 44)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_octuplet(d, cx, cy, s):
    # eight babies born together: 8 small babies in two rows
    for i in range(8):
        x = cx - 0.75 * s + (i % 4) * 0.5 * s
        y = cy - 0.35 * s + (i // 4) * 0.65 * s
        _baby(d, x, y, 0.28 * s, WHITE if i % 2 == 0 else SKY)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, RED)


def _w_octet(d, cx, cy, s):
    # eight players: 8 dots in a ring + a music note in the middle
    for i in range(8):
        a = i * math.pi / 4
        _dot(d, cx + 0.85 * s * math.cos(a), cy + 0.85 * s * math.sin(a),
             0.1 * s, WHITE if i % 2 == 0 else GOLD)
    music_note(d, cx, cy, 0.55 * s)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, SKY)


def _w_octant(d, cx, cy, s):
    # the angle-measuring tool: a 45-degree wedge + sight line
    d.pieslice([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
               270, 315, fill=GOLD)
    d.arc([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
          270, 315, fill=WHITE, width=8)
    for k in range(4):
        a = math.radians(270 + k * 15)
        x0 = cx + 0.65 * s * math.cos(a)
        y0 = cy + 0.65 * s * math.sin(a)
        x1 = cx + 0.85 * s * math.cos(a)
        y1 = cy + 0.85 * s * math.sin(a)
        d.line([(x0, y0), (x1, y1)], fill=WHITE, width=5)
    d.line([(cx, cy), (cx + 0.95 * s, cy - 0.95 * s)], fill=SKY, width=7)
    _dot(d, cx, cy, 0.1 * s, RED)


def _w_octahedron(d, cx, cy, s):
    # the 8-faced solid: a diamond split into triangular faces
    d.polygon([(cx, cy - 0.9 * s), (cx + 0.8 * s, cy),
               (cx, cy + 0.9 * s), (cx - 0.8 * s, cy)], fill=WHITE)
    d.line([(cx, cy - 0.9 * s), (cx, cy + 0.9 * s)], fill=GOLD, width=7)
    d.line([(cx - 0.8 * s, cy), (cx + 0.8 * s, cy)], fill=GOLD, width=7)
    d.line([(cx, cy - 0.9 * s), (cx - 0.8 * s, cy)], fill=NAVY, width=5)
    d.line([(cx, cy - 0.9 * s), (cx + 0.8 * s, cy)], fill=NAVY, width=5)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_octosyllabic(d, cx, cy, s):
    # 8 syllables: 8 beats in a row under a speech bubble
    _bubble(d, cx, cy - 0.55 * s, 0.55 * s)
    for i in range(8):
        x0 = cx - 0.95 * s + i * 0.25 * s
        d.rectangle([x0, cy + 0.25 * s, x0 + 0.16 * s, cy + 0.75 * s],
                    fill=GOLD if i % 2 == 0 else WHITE)
    _dot(d, cx, cy + 0.95 * s, 0.09 * s, RED)


def _w_octane(d, cx, cy, s):
    # the petrol part: a fuel bottle + a flame + "8"
    bottle(d, cx - 0.35 * s, cy - 0.05 * s, 0.8 * s, SKY)
    flame(d, cx + 0.75 * s, cy - 0.5 * s, 0.35 * s)
    txt(d, cx + 0.75 * s, cy + 0.55 * s, '8', 44)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_octothorpe(d, cx, cy, s):
    # the hash mark itself: a big gold "#"
    d.line([(cx - 0.55 * s, cy - 0.9 * s), (cx - 0.85 * s, cy + 0.9 * s)],
           fill=GOLD, width=12)
    d.line([(cx + 0.55 * s, cy - 0.9 * s), (cx + 0.25 * s, cy + 0.9 * s)],
           fill=GOLD, width=12)
    d.line([(cx - 1.0 * s, cy - 0.3 * s), (cx + 1.0 * s, cy - 0.3 * s)],
           fill=WHITE, width=12)
    d.line([(cx - 1.0 * s, cy + 0.3 * s), (cx + 1.0 * s, cy + 0.3 * s)],
           fill=WHITE, width=12)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)

# ------------------------------------------------------------------ omni- video
def _w_omnivore(d, cx, cy, s):
    # eats every kind of food: a dog + a leaf + a fish + a coin
    dog(d, cx - 0.4 * s, cy + 0.25 * s, 0.75 * s)
    _leaf(d, cx + 0.75 * s, cy - 0.65 * s, 0.35 * s)
    fish(d, cx + 0.75 * s, cy + 0.05 * s, 0.35 * s, SKY)
    coin(d, cx + 0.75 * s, cy + 0.7 * s, 0.22 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_omnipotent(d, cx, cy, s):
    # all-powerful: a figure with a crown + a bolt + rays
    figure(d, cx, cy + 0.3 * s, 0.75 * s, WHITE)
    _arms_up(d, cx, cy + 0.3 * s, 0.75 * s)
    _crown(d, cx, cy - 0.75 * s, 0.55 * s)
    _bolt(d, cx + 0.9 * s, cy - 0.5 * s, 0.35 * s, RED)
    for dx, dy in ((-0.95, -0.7), (0.95, 0.5)):
        d.line([(cx + dx * s, cy + dy * s), (cx + dx * 1.15 * s,
               cy + dy * 1.15 * s)], fill=GOLD, width=6)


def _w_omniscient(d, cx, cy, s):
    # all-knowing: a big eye + a small globe + rays
    eye(d, cx, cy - 0.15 * s, 0.85 * s)
    globe(d, cx, cy + 0.75 * s, 0.25 * s, GOLD)
    for dx, dy in ((-0.95, -0.75), (0.95, -0.75)):
        d.line([(cx + dx * s, cy + dy * s), (cx + dx * 1.12 * s,
               cy + dy * 1.12 * s)], fill=GOLD, width=6)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, RED)


# ------------------------------------------------------------------ omni- added
def _w_omnipresent(d, cx, cy, s):
    # everywhere at once: a globe ringed by dots on every side
    globe(d, cx, cy, 0.7 * s, SKY)
    for i in range(8):
        a = i * math.pi / 4
        _dot(d, cx + 1.05 * s * math.cos(a), cy + 1.05 * s * math.sin(a),
             0.09 * s, GOLD if i % 2 == 0 else WHITE)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, RED)


def _w_omnibus(d, cx, cy, s):
    # the bus for everyone: a bus with windows + wheels
    d.rounded_rectangle([cx - 1.0 * s, cy - 0.6 * s, cx + 1.0 * s,
                         cy + 0.5 * s], radius=int(0.2 * s), fill=WHITE)
    for i in range(3):
        x0 = cx - 0.8 * s + i * 0.55 * s
        d.rectangle([x0, cy - 0.35 * s, x0 + 0.4 * s, cy + 0.1 * s],
                    fill=SKY)
    wheel(d, cx - 0.55 * s, cy + 0.6 * s, 0.3 * s)
    wheel(d, cx + 0.55 * s, cy + 0.6 * s, 0.3 * s)
    fig3(d, cx, cy - 0.85 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_omnivorous(d, cx, cy, s):
    # eating all kinds (adjective): a plate holding leaf, fish, fruit
    d.ellipse([cx - 0.95 * s, cy - 0.25 * s, cx + 0.95 * s, cy + 0.75 * s],
              fill=WHITE)
    _leaf(d, cx - 0.55 * s, cy + 0.2 * s, 0.3 * s)
    fish(d, cx + 0.05 * s, cy + 0.25 * s, 0.3 * s, SKY)
    d.ellipse([cx + 0.5 * s, cy - 0.05 * s, cx + 0.85 * s, cy + 0.3 * s],
              fill=RED)
    _dot(d, cx - 0.9 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_omnidirectional(d, cx, cy, s):
    # in every direction: arrows pointing all 8 ways from one dot
    _dot(d, cx, cy, 0.14 * s, GOLD)
    arrow_up(d, cx, cy - 0.15 * s, cy - 1.0 * s, WHITE, w=7)
    arrow_down(d, cx, cy + 0.15 * s, cy + 1.0 * s, WHITE, w=7)
    arrow_left(d, cx + 0.15 * s, cx - 1.0 * s, cy, WHITE, w=7)
    arrow_right(d, cx - 0.15 * s, cx + 1.0 * s, cy, WHITE, w=7)
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        x1, y1 = cx + sx * 0.75 * s, cy + sy * 0.75 * s
        x2, y2 = cx + sx * 1.0 * s, cy + sy * 1.0 * s
        d.line([(x1, y1), (x2, y2)], fill=GOLD, width=7)
        d.polygon([(x2 - sx * 18, y2), (x2, y2 - sy * 18),
                   (x2 + sx * 6, y2 + sy * 6)], fill=GOLD)


def _w_omnifarious(d, cx, cy, s):
    # of every kind: many different shapes in a row
    d.ellipse([cx - 1.0 * s, cy - 0.3 * s, cx - 0.5 * s, cy + 0.2 * s],
              fill=SKY)
    d.rectangle([cx - 0.3 * s, cy - 0.3 * s, cx + 0.2 * s, cy + 0.2 * s],
                fill=WHITE)
    d.polygon([(cx + 0.35 * s, cy + 0.2 * s), (cx + 0.6 * s, cy - 0.3 * s),
               (cx + 0.85 * s, cy + 0.2 * s)], fill=GOLD)
    d.polygon([(cx - 0.9 * s, cy + 0.55 * s), (cx - 0.55 * s, cy + 0.35 * s),
               (cx - 0.2 * s, cy + 0.55 * s), (cx - 0.55 * s, cy + 0.75 * s)],
              fill=RED)
    heart(d, cx + 0.65 * s, cy + 0.55 * s, 0.25 * s, RED)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_omnipotence(d, cx, cy, s):
    # all power (noun): a crown over a globe + a bolt
    _crown(d, cx, cy - 0.6 * s, 0.7 * s)
    globe(d, cx, cy + 0.4 * s, 0.5 * s, SKY)
    _bolt(d, cx + 0.9 * s, cy - 0.3 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_omniscience(d, cx, cy, s):
    # all knowledge (noun): an open book + an eye above it
    book(d, cx, cy + 0.35 * s, 0.7 * s)
    eye(d, cx, cy - 0.6 * s, 0.55 * s, GOLD)
    for dx, dy in ((-0.9, -0.85), (0.9, -0.85)):
        d.line([(cx + dx * s, cy + dy * s), (cx + dx * 1.12 * s,
               cy + dy * 1.12 * s)], fill=GOLD, width=6)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_omnipresence(d, cx, cy, s):
    # being everywhere (noun): a globe + a big ring + dots all round
    globe(d, cx, cy, 0.6 * s, SKY)
    ring(d, cx, cy, 1.0 * s, GOLD, 7)
    for i in range(6):
        a = i * math.pi / 3
        _dot(d, cx + 1.05 * s * math.cos(a), cy + 1.05 * s * math.sin(a),
             0.07 * s, WHITE)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, RED)


def _w_omni_channel(d, cx, cy, s):
    # all sales channels joined: phone + bag + globe, linked
    phone(d, cx - 0.7 * s, cy - 0.3 * s, 0.55 * s)
    bag(d, cx + 0.7 * s, cy - 0.3 * s, 0.5 * s)
    globe(d, cx, cy + 0.55 * s, 0.45 * s, SKY)
    d.line([(cx - 0.7 * s, cy + 0.1 * s), (cx, cy + 0.2 * s)], fill=GOLD,
           width=6)
    d.line([(cx + 0.7 * s, cy + 0.1 * s), (cx, cy + 0.2 * s)], fill=GOLD,
           width=6)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, RED)


def _w_omnificent(d, cx, cy, s):
    # creating everything: a figure + shapes fanning out of its hands
    figure(d, cx - 0.45 * s, cy + 0.3 * s, 0.65 * s, WHITE)
    _arms_up(d, cx - 0.45 * s, cy + 0.3 * s, 0.65 * s)
    d.ellipse([cx + 0.5 * s, cy - 0.75 * s, cx + 0.9 * s, cy - 0.35 * s],
              fill=SKY)
    d.rectangle([cx + 0.55 * s, cy - 0.1 * s, cx + 0.95 * s, cy + 0.3 * s],
                fill=GOLD)
    d.polygon([(cx + 0.5 * s, cy + 0.75 * s), (cx + 0.7 * s, cy + 0.35 * s),
               (cx + 0.9 * s, cy + 0.75 * s)], fill=WHITE)
    heart(d, cx + 0.95 * s, cy - 0.85 * s, 0.22 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_omnicompetent(d, cx, cy, s):
    # able to do everything: a figure + tools all around it
    figure(d, cx, cy + 0.15 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.15 * s, 0.7 * s)
    key(d, cx - 0.9 * s, cy - 0.6 * s, 0.35 * s)
    gear(d, cx + 0.9 * s, cy - 0.6 * s, 0.35 * s)
    pencil(d, cx - 0.9 * s, cy + 0.7 * s, 0.4 * s)
    phone(d, cx + 0.9 * s, cy + 0.7 * s, 0.4 * s)
    check(d, cx, cy - 0.9 * s, 0.28 * s)
    _dot(d, cx, cy + 0.95 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ pan- video
def _w_pandemic(d, cx, cy, s):
    # spreading over the whole world: a globe + red dots fanning out
    globe(d, cx, cy + 0.1 * s, 0.7 * s, SKY)
    for dx, dy in ((-0.95, -0.7), (0, -0.9), (0.95, -0.7), (-1.05, 0.3),
                   (1.05, 0.3)):
        _dot(d, cx + dx * s, cy + dy * s, 0.1 * s, RED)
    d.line([(cx - 0.7 * s, cy - 0.6 * s), (cx - 0.95 * s, cy - 0.7 * s)],
           fill=GOLD, width=5)
    d.line([(cx + 0.7 * s, cy - 0.6 * s), (cx + 0.95 * s, cy - 0.7 * s)],
           fill=GOLD, width=5)
    _dot(d, cx, cy + 0.95 * s, 0.09 * s, GOLD)


def _w_panorama(d, cx, cy, s):
    # the whole view: a wide frame holding sun, mountains, sea
    d.rectangle([cx - 1.05 * s, cy - 0.7 * s, cx + 1.05 * s, cy + 0.7 * s],
                outline=GOLD, width=8)
    sun(d, cx - 0.7 * s, cy - 0.35 * s, 0.25 * s)
    d.polygon([(cx - 0.95 * s, cy + 0.55 * s), (cx - 0.3 * s, cy - 0.25 * s),
               (cx + 0.35 * s, cy + 0.55 * s)], fill=WHITE)
    d.polygon([(cx + 0.1 * s, cy + 0.55 * s), (cx + 0.6 * s, cy - 0.1 * s),
               (cx + 0.95 * s, cy + 0.55 * s)], fill=SKY)
    waves(d, cx, cy + 0.55 * s, 0.35 * s, SKY, n=2, w=5)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_panacea(d, cx, cy, s):
    # the cure for everything: a medicine bottle + a heart + a check
    bottle(d, cx - 0.4 * s, cy - 0.05 * s, 0.8 * s)
    heart(d, cx + 0.65 * s, cy - 0.5 * s, 0.35 * s, RED)
    check(d, cx + 0.65 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ pan- added
def _w_pantheon(d, cx, cy, s):
    # the temple of all the gods: a temple with a gold roof
    _temple(d, cx, cy, 0.85 * s)
    sun(d, cx + 0.95 * s, cy - 0.8 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_panoramic(d, cx, cy, s):
    # of the whole view (adjective): an eye over a wide landscape
    eye(d, cx, cy - 0.65 * s, 0.55 * s, GOLD)
    d.polygon([(cx - 1.0 * s, cy + 0.75 * s), (cx - 0.35 * s, cy + 0.05 * s),
               (cx + 0.3 * s, cy + 0.75 * s)], fill=WHITE)
    d.polygon([(cx + 0.05 * s, cy + 0.75 * s), (cx + 0.6 * s, cy + 0.15 * s),
               (cx + 1.0 * s, cy + 0.75 * s)], fill=SKY)
    d.line([(cx - 1.05 * s, cy + 0.85 * s), (cx + 1.05 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)


def _w_pancreas(d, cx, cy, s):
    # symbolic: the organ — a long tapered gland + a small drop
    d.ellipse([cx - 0.95 * s, cy - 0.35 * s, cx + 0.85 * s, cy + 0.35 * s],
              fill=WHITE)
    d.ellipse([cx + 0.55 * s, cy - 0.2 * s, cx + 1.0 * s, cy + 0.2 * s],
              fill=GOLD)
    drop(d, cx - 0.6 * s, cy + 0.65 * s, 0.28 * s, SKY)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, RED)


def _w_pandemonium(d, cx, cy, s):
    # total chaos: shapes scattered + a bolt + fast lines
    d.rectangle([cx - 0.95 * s, cy - 0.6 * s, cx - 0.45 * s, cy - 0.1 * s],
                fill=SKY)
    d.ellipse([cx + 0.35 * s, cy - 0.75 * s, cx + 0.95 * s, cy - 0.25 * s],
              fill=WHITE)
    d.polygon([(cx - 0.85 * s, cy + 0.75 * s), (cx - 0.45 * s, cy + 0.25 * s),
               (cx - 0.05 * s, cy + 0.75 * s)], fill=GOLD)
    _bolt(d, cx + 0.6 * s, cy + 0.45 * s, 0.4 * s, RED)
    wind_lines(d, cx, cy - 0.9 * s, 0.4 * s, direction=1, color=GOLD)


def _w_pantomime(d, cx, cy, s):
    # acting without words: a figure miming a wall + a crossed bubble
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.25 * s, 0.7 * s)
    d.rectangle([cx + 0.25 * s, cy - 0.75 * s, cx + 1.0 * s, cy + 0.75 * s],
                outline=GOLD, width=7)
    _bubble(d, cx + 0.6 * s, cy - 0.15 * s, 0.32 * s, SKY)
    redx(d, cx + 0.6 * s, cy - 0.15 * s, 0.25 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pan_Asian(d, cx, cy, s):
    # all of Asia: a globe + a gold band + a small pagoda roof
    globe(d, cx, cy + 0.15 * s, 0.7 * s, SKY)
    ring(d, cx, cy + 0.15 * s, 0.95 * s, GOLD, 7)
    d.polygon([(cx - 0.35 * s, cy - 0.9 * s), (cx, cy - 0.55 * s),
               (cx + 0.35 * s, cy - 0.9 * s)], fill=RED)
    d.line([(cx - 0.4 * s, cy - 0.85 * s), (cx + 0.4 * s, cy - 0.85 * s)],
           fill=RED, width=6)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_pan_African(d, cx, cy, s):
    # all of Africa: a globe + a gold band + a flat-top tree
    globe(d, cx, cy + 0.15 * s, 0.7 * s, SKY)
    ring(d, cx, cy + 0.15 * s, 0.95 * s, GOLD, 7)
    d.line([(cx, cy - 0.55 * s), (cx, cy - 0.95 * s)], fill=GREEN, width=7)
    d.ellipse([cx - 0.45 * s, cy - 0.85 * s, cx + 0.45 * s, cy - 0.6 * s],
              fill=GREEN)
    sun(d, cx + 0.95 * s, cy - 0.8 * s, 0.22 * s)
    _dot(d, cx - 0.95 * s, cy + 0.85 * s, 0.09 * s, RED)


def _w_pan_European(d, cx, cy, s):
    # all of Europe: a globe + a gold band + a small tower
    globe(d, cx, cy + 0.15 * s, 0.7 * s, SKY)
    ring(d, cx, cy + 0.15 * s, 0.95 * s, GOLD, 7)
    d.rectangle([cx - 0.25 * s, cy - 0.95 * s, cx + 0.25 * s, cy - 0.45 * s],
                fill=WHITE)
    d.polygon([(cx - 0.3 * s, cy - 0.95 * s), (cx, cy - 1.2 * s),
               (cx + 0.3 * s, cy - 0.95 * s)], fill=RED)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, SKY)


def _w_pantheism(d, cx, cy, s):
    # god in everything: a globe holding a sun + rays
    globe(d, cx, cy, 0.75 * s, SKY)
    sun(d, cx, cy, 0.4 * s)
    for a in (0, 60, 120, 180, 240, 300):
        r = math.radians(a)
        d.line([(cx + 1.0 * s * math.cos(r), cy + 1.0 * s * math.sin(r)),
                (cx + 1.2 * s * math.cos(r), cy + 1.2 * s * math.sin(r))],
               fill=GOLD, width=6)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, RED)


def _w_panoptic(d, cx, cy, s):
    # seeing everything: a big eye + a globe below it
    eye(d, cx, cy - 0.45 * s, 0.7 * s, GOLD)
    globe(d, cx, cy + 0.6 * s, 0.45 * s, SKY)
    for dx, dy in ((-0.95, -0.8), (0.95, -0.8)):
        d.line([(cx + dx * s, cy + dy * s), (cx + dx * 1.12 * s,
               cy + dy * 1.12 * s)], fill=GOLD, width=6)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, RED)

# ------------------------------------------------------------------ proto- video
def _w_prototype(d, cx, cy, s):
    # the first model: a rough model car + a pencil + "1"
    car(d, cx - 0.15 * s, cy + 0.15 * s, 0.8 * s)
    pencil(d, cx + 0.85 * s, cy - 0.6 * s, 0.45 * s)
    txt(d, cx - 0.85 * s, cy - 0.65 * s, '1', 48)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_protocol(d, cx, cy, s):
    # the steps in order: three numbered boxes joined by arrows
    for i in range(3):
        x0 = cx - 0.95 * s + i * 0.7 * s
        d.rectangle([x0, cy - 0.4 * s, x0 + 0.55 * s, cy + 0.4 * s],
                    fill=WHITE if i % 2 == 0 else GOLD)
        txt(d, x0 + 0.275 * s, cy, str(i + 1), 40, color=NAVY)
        if i < 2:
            arrow_right(d, x0 + 0.55 * s, x0 + 0.7 * s, cy, GOLD, w=6)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, RED)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, SKY)


def _w_protagonist(d, cx, cy, s):
    # the first actor: a big figure in the spotlight + two small ones
    d.polygon([(cx - 0.5 * s, cy - 0.95 * s), (cx - 0.15 * s, cy - 0.95 * s),
               (cx - 0.35 * s, cy - 0.2 * s), (cx - 0.65 * s, cy - 0.2 * s)],
              fill=GOLD)
    d.polygon([(cx + 0.15 * s, cy - 0.95 * s), (cx + 0.5 * s, cy - 0.95 * s),
               (cx + 0.65 * s, cy - 0.2 * s), (cx + 0.35 * s, cy - 0.2 * s)],
              fill=GOLD)
    figure(d, cx, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx, cy + 0.25 * s, 0.75 * s)
    figure(d, cx - 0.85 * s, cy + 0.55 * s, 0.4 * s, SKY)
    figure(d, cx + 0.85 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, RED)


# ------------------------------------------------------------------ proto- added
def _w_protozoa(d, cx, cy, s):
    # the first animals: a single cell + a wavy tail
    d.ellipse([cx - 0.7 * s, cy - 0.7 * s, cx + 0.5 * s, cy + 0.5 * s],
              fill=WHITE)
    d.ellipse([cx - 0.25 * s, cy - 0.25 * s, cx + 0.15 * s, cy + 0.15 * s],
              fill=SKY)
    pts = []
    for k in range(21):
        t = k / 20
        x = cx + 0.5 * s + t * 0.6 * s
        y = cy + 0.1 * s + 0.12 * s * math.sin(t * math.pi * 3)
        pts.append((x, y))
    d.line(pts, fill=GOLD, width=7, joint='curve')
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_proton(d, cx, cy, s):
    # the first positive particle: a gold nucleus with "+" + orbit
    ring(d, cx, cy, 0.85 * s, WHITE, 7)
    d.ellipse([cx - 0.35 * s, cy - 0.35 * s, cx + 0.35 * s, cy + 0.35 * s],
              fill=GOLD)
    _plus(d, cx, cy, 0.22 * s, NAVY, w=8)
    _dot(d, cx + 0.85 * s, cy - 0.6 * s, 0.09 * s, SKY)
    _dot(d, cx - 0.85 * s, cy + 0.6 * s, 0.09 * s, RED)


def _w_protolanguage(d, cx, cy, s):
    # the first language: a speech bubble over deep roots
    _bubble(d, cx, cy - 0.5 * s, 0.7 * s)
    tree(d, cx, cy + 0.35 * s, 0.6 * s)
    arrow_left(d, cx + 1.1 * s, cx + 0.3 * s, cy - 0.85 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_protoplasm(d, cx, cy, s):
    # the first living stuff: a jelly blob with a nucleus + dots
    d.ellipse([cx - 0.9 * s, cy - 0.7 * s, cx + 0.9 * s, cy + 0.7 * s],
              fill=WHITE)
    d.ellipse([cx - 0.3 * s, cy - 0.3 * s, cx + 0.3 * s, cy + 0.3 * s],
              fill=GOLD)
    for dx, dy in ((-0.55, -0.4), (0.55, -0.35), (-0.5, 0.45),
                   (0.55, 0.45)):
        _dot(d, cx + dx * s, cy + dy * s, 0.08 * s, SKY)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, RED)


def _w_protohistory(d, cx, cy, s):
    # before written history: a cave + a stone tablet + an arrow to a book
    d.polygon([(cx - 0.95 * s, cy + 0.85 * s), (cx - 0.95 * s, cy - 0.2 * s),
               (cx, cy - 0.9 * s), (cx - 0.05 * s, cy + 0.85 * s)],
              fill=WHITE)
    d.polygon([(cx - 0.55 * s, cy + 0.85 * s), (cx - 0.45 * s, cy + 0.1 * s),
               (cx + 0.15 * s, cy + 0.85 * s)], fill=NAVY)
    doc(d, cx + 0.7 * s, cy - 0.4 * s, 0.45 * s, GOLD)
    arrow_right(d, cx - 0.1 * s, cx + 0.35 * s, cy + 0.6 * s, GOLD, w=7)
    book(d, cx + 0.7 * s, cy + 0.55 * s, 0.4 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_protostar(d, cx, cy, s):
    # the first star forming: a cloud with a glowing gold core
    cloud(d, cx, cy + 0.1 * s, 0.85 * s, SKY)
    d.ellipse([cx - 0.3 * s, cy - 0.25 * s, cx + 0.3 * s, cy + 0.35 * s],
              fill=GOLD)
    for dx, dy in ((-0.85, -0.7), (0.85, -0.7)):
        d.line([(cx + dx * s, cy + dy * s), (cx + dx * 1.12 * s,
               cy + dy * 1.12 * s)], fill=GOLD, width=6)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, WHITE)


def _w_protoplanet(d, cx, cy, s):
    # the first planet forming: a small planet + a ring of rocks
    d.ellipse([cx - 0.5 * s, cy - 0.5 * s, cx + 0.5 * s, cy + 0.5 * s],
              fill=GOLD)
    for i in range(8):
        a = i * math.pi / 4 + 0.2
        _dot(d, cx + 0.85 * s * math.cos(a), cy + 0.85 * s * math.sin(a),
             0.09 * s, WHITE if i % 2 == 0 else SKY)
    ring(d, cx, cy, 0.85 * s, WHITE, 5)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, RED)


def _w_prototypical(d, cx, cy, s):
    # the typical first example: a model in a gold frame + a check
    d.rectangle([cx - 0.85 * s, cy - 0.9 * s, cx + 0.85 * s, cy + 0.9 * s],
                outline=GOLD, width=8)
    figure(d, cx - 0.1 * s, cy + 0.15 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.1 * s, cy + 0.15 * s, 0.7 * s)
    check(d, cx + 0.75 * s, cy - 0.65 * s, 0.3 * s)
    txt(d, cx + 0.75 * s, cy + 0.7 * s, '1', 40)
    _dot(d, cx - 0.75 * s, cy - 0.7 * s, 0.09 * s, SKY)


def _w_proto_human(d, cx, cy, s):
    # the first humans: a figure with a club + a cave + a flame
    figure(d, cx - 0.2 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    d.line([(cx + 0.15 * s, cy - 0.35 * s), (cx + 0.75 * s, cy - 0.85 * s)],
           fill=GOLD, width=9)
    flame(d, cx + 0.85 * s, cy + 0.55 * s, 0.35 * s)
    d.polygon([(cx - 0.95 * s, cy + 0.85 * s), (cx - 0.95 * s, cy + 0.1 * s),
               (cx - 0.35 * s, cy - 0.45 * s), (cx - 0.35 * s, cy + 0.85 * s)],
              fill=SKY)
    _dot(d, cx + 0.5 * s, cy - 0.9 * s, 0.09 * s, RED)


def _w_proto_industrial(d, cx, cy, s):
    # before the factories: a cottage + a spinning wheel
    house(d, cx - 0.45 * s, cy + 0.1 * s, 0.6 * s)
    wheel(d, cx + 0.65 * s, cy + 0.15 * s, 0.5 * s)
    sun(d, cx + 0.9 * s, cy - 0.75 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_proto_oncogene(d, cx, cy, s):
    # the gene that can turn cancerous: a DNA wave + a red mutation dot
    pts = []
    for k in range(25):
        t = k / 24
        x = cx - 0.9 * s + t * 1.8 * s
        y = cy - 0.3 * s + 0.2 * s * math.sin(t * math.pi * 2)
        pts.append((x, y))
    d.line(pts, fill=WHITE, width=8, joint='curve')
    pts = []
    for k in range(25):
        t = k / 24
        x = cx - 0.9 * s + t * 1.8 * s
        y = cy + 0.3 * s + 0.2 * s * math.sin(t * math.pi * 2 + math.pi)
        pts.append((x, y))
    d.line(pts, fill=SKY, width=8, joint='curve')
    for k in range(5):
        t = k / 4
        x = cx - 0.9 * s + t * 1.8 * s
        d.line([(x, cy - 0.3 * s + 0.2 * s * math.sin(t * math.pi * 2)),
                (x, cy + 0.3 * s + 0.2 * s * math.sin(t * math.pi * 2 + math.pi))],
               fill=GOLD, width=5)
    _dot(d, cx + 0.9 * s, cy - 0.75 * s, 0.14 * s, RED)
    _dot(d, cx - 0.95 * s, cy + 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_pre1_meso(d, cx, cy, s):
    """meso- thumbnail: the middle layer — 3 bands, the middle gold."""
    _layers(d, cx, cy, 0.9 * s, [SKY, GOLD, WHITE])
    arrow_left(d, cx + 1.25 * s, cx + 0.35 * s, cy, RED, w=7)


def _p_prefix_pre1_neo(d, cx, cy, s):
    """neo- thumbnail: new growth — a sprout under the sun."""
    sprout(d, cx, cy + 0.3 * s, 0.85 * s)
    sun(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_pre1_octo(d, cx, cy, s):
    """octo- thumbnail: 8 — a big "8" over a small octopus."""
    txt(d, cx, cy - 0.7 * s, '8', 64)
    _octopus(d, cx, cy + 0.35 * s, 0.55 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _p_prefix_pre1_omni(d, cx, cy, s):
    """omni- thumbnail: every single thing — a ring around many dots."""
    ring(d, cx, cy, 0.95 * s, GOLD, 8)
    for dx, dy in ((-0.4, -0.4), (0.4, -0.4), (0, 0), (-0.4, 0.4),
                   (0.4, 0.4)):
        _dot(d, cx + dx * s, cy + dy * s, 0.12 * s,
             WHITE if (dx + dy) == 0 else SKY)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, RED)


def _p_prefix_pre1_pan(d, cx, cy, s):
    """pan- thumbnail: the whole earth — a globe in a gold ring."""
    globe(d, cx, cy, 0.75 * s, SKY)
    ring(d, cx, cy, 1.0 * s, GOLD, 8)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, RED)


def _p_prefix_pre1_proto(d, cx, cy, s):
    """proto- thumbnail: the first mould — a frame holding "1"."""
    d.rectangle([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.9 * s],
                outline=GOLD, width=8)
    txt(d, cx, cy, '1', 96)
    _dot(d, cx + 0.85 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ registry
PICTOS = {
    'mesosphere': _w_mesosphere, 'Mesolithic': _w_Mesolithic,
    'mesoscale': _w_mesoscale, 'Mesopotamia': _w_Mesopotamia,
    'mesoderm': _w_mesoderm, 'mesophyll': _w_mesophyll,
    'meson': _w_meson, 'Mesozoic': _w_Mesozoic,
    'mesocarp': _w_mesocarp, 'mesomorph': _w_mesomorph,
    'Mesoamerica': _w_Mesoamerica, 'mesopause': _w_mesopause,
    'mesentery': _w_mesentery,
    'neon': _w_neon, 'neologism': _w_neologism,
    'neonatal': _w_neonatal, 'Neolithic': _w_Neolithic,
    'neophyte': _w_neophyte, 'neoclassical': _w_neoclassical,
    'neoliberal': _w_neoliberal, 'neoconservative': _w_neoconservative,
    'neophobia': _w_neophobia, 'neoteny': _w_neoteny,
    'neoplasm': _w_neoplasm, 'neoprene': _w_neoprene,
    'neocolonialism': _w_neocolonialism, 'neomort': _w_neomort,
    'neotropical': _w_neotropical, 'neology': _w_neology,
    'neonate': _w_neonate, 'neomycin': _w_neomycin,
    'octopus': _w_octopus, 'octagon': _w_octagon,
    'octave': _w_octave, 'October': _w_October,
    'octogenarian': _w_octogenarian, 'octagonal': _w_octagonal,
    'octopod': _w_octopod, 'octuple': _w_octuple,
    'octuplet': _w_octuplet, 'octet': _w_octet,
    'octant': _w_octant, 'octahedron': _w_octahedron,
    'octosyllabic': _w_octosyllabic, 'octane': _w_octane,
    'octothorpe': _w_octothorpe,
    'omnivore': _w_omnivore, 'omnipotent': _w_omnipotent,
    'omniscient': _w_omniscient, 'omnipresent': _w_omnipresent,
    'omnibus': _w_omnibus, 'omnivorous': _w_omnivorous,
    'omnidirectional': _w_omnidirectional,
    'omnifarious': _w_omnifarious, 'omnipotence': _w_omnipotence,
    'omniscience': _w_omniscience, 'omnipresence': _w_omnipresence,
    'omni-channel': _w_omni_channel, 'omnificent': _w_omnificent,
    'omnicompetent': _w_omnicompetent,
    'pandemic': _w_pandemic, 'panorama': _w_panorama,
    'panacea': _w_panacea, 'pantheon': _w_pantheon,
    'panoramic': _w_panoramic, 'pancreas': _w_pancreas,
    'pandemonium': _w_pandemonium, 'pantomime': _w_pantomime,
    'pan-Asian': _w_pan_Asian, 'pan-African': _w_pan_African,
    'pan-European': _w_pan_European, 'pantheism': _w_pantheism,
    'panoptic': _w_panoptic,
    'prototype': _w_prototype, 'protocol': _w_protocol,
    'protagonist': _w_protagonist, 'protozoa': _w_protozoa,
    'proton': _w_proton, 'protolanguage': _w_protolanguage,
    'protoplasm': _w_protoplasm, 'protohistory': _w_protohistory,
    'protostar': _w_protostar, 'protoplanet': _w_protoplanet,
    'prototypical': _w_prototypical, 'proto-human': _w_proto_human,
    'proto-industrial': _w_proto_industrial,
    'proto-oncogene': _w_proto_oncogene,
    'prefix-pre1-meso': _p_prefix_pre1_meso,
    'prefix-pre1-neo': _p_prefix_pre1_neo,
    'prefix-pre1-octo': _p_prefix_pre1_octo,
    'prefix-pre1-omni': _p_prefix_pre1_omni,
    'prefix-pre1-pan': _p_prefix_pre1_pan,
    'prefix-pre1-proto': _p_prefix_pre1_proto,
}
