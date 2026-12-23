#!/usr/bin/env python3
"""Pictograms for Pictorary v1.7.0 — Batch 3 prefix group E:
poly- / sur- / ultra- / photo- (79 words + 4 thumbnails).

Style: same flat pictogram style as picto_v15_ive_ity_al (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols / math notation only.
No star shapes (user decision "星はなくそう" — star() is not used).

Meanings follow tools/batch3-run3-clean.json (poly- 22, sur- 15,
ultra- 21, photo- 21) with tools/batch3-run3-decisions.md applied:
- DROPS respected: polychrome (dup of polychromatic), photo (dup of
  photograph), ultrarunning (dup of ultramarathon) are NOT drawn;
  ultrasonic is kept as a video word only (added copy dropped).
- surround: decomposition sur- + round is uncertain (note kept in the
  JSON); the picture shows the meaning "take around" (trees around
  a house), not the etymology.
- photovoltaic: voltaic (Volta) decomposition is uncertain; the
  picture shows the meaning (solar panel turning light into power).
- The 14 video words are conditional (level re-check pending, as in
  Batch 1/2); they are drawn as-is, notes kept in the JSON.
- Abstract words follow the note "絵にしにくい": the picture shows
  the core of the meaning symbolically (e.g. polygamy = three
  figures + two rings, polytheism = temple + three gods,
  ultraconservative = classical columns + lock).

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
PURPLE = (176, 132, 224)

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


def _minus(d, cx, cy, s, color=RED, w=10):
    d.line([(cx - 0.5 * s, cy), (cx + 0.5 * s, cy)], fill=color, width=w)


def _bubble(d, cx, cy, s, color=WHITE):
    d.ellipse([cx - 0.55 * s, cy - 0.45 * s, cx + 0.55 * s, cy + 0.45 * s],
              outline=color, width=6)
    d.polygon([(cx - 0.3 * s, cy + 0.35 * s), (cx - 0.55 * s, cy + 0.8 * s),
               (cx + 0.05 * s, cy + 0.42 * s)], outline=color, width=5)


def _sparkle(d, cx, cy, s, color=GOLD):
    """Four-point diamond sparkle (not a star)."""
    d.polygon([(cx, cy - 0.5 * s), (cx + 0.18 * s, cy),
               (cx, cy + 0.5 * s), (cx - 0.18 * s, cy)], fill=color)


def _chain(d, cx, cy, s, n=5, colors=(GOLD, SKY, WHITE)):
    """Linked rings in a row (polymer chain)."""
    for i in range(n):
        x = cx + (i - (n - 1) / 2) * 0.42 * s
        d.ellipse([x - 0.28 * s, cy - 0.28 * s, x + 0.28 * s, cy + 0.28 * s],
                  outline=colors[i % len(colors)], width=7)


def _crown(d, cx, cy, s, color=GOLD):
    d.polygon([(cx - 0.8 * s, cy + 0.4 * s), (cx - 0.8 * s, cy - 0.3 * s),
               (cx - 0.4 * s, cy + 0.05 * s), (cx, cy - 0.45 * s),
               (cx + 0.4 * s, cy + 0.05 * s), (cx + 0.8 * s, cy - 0.3 * s),
               (cx + 0.8 * s, cy + 0.4 * s)], fill=color)
    d.ellipse([cx - 0.12 * s, cy - 0.62 * s, cx + 0.12 * s, cy - 0.38 * s],
              fill=RED)


def _panel(d, cx, cy, s, color=SKY):
    """Solar panel: blue slab with grid lines."""
    d.rectangle([cx - 0.9 * s, cy - 0.6 * s, cx + 0.9 * s, cy + 0.6 * s],
                fill=color)
    for dx in (-0.3, 0.3):
        d.line([(cx + dx * s, cy - 0.6 * s), (cx + dx * s, cy + 0.6 * s)],
               fill=NAVY, width=5)
    d.line([(cx - 0.9 * s, cy), (cx + 0.9 * s, cy)], fill=NAVY, width=5)
    d.rectangle([cx - 0.9 * s, cy - 0.6 * s, cx + 0.9 * s, cy + 0.6 * s],
                outline=WHITE, width=6)


def _chip(d, cx, cy, s):
    """Microchip: white square, navy core, gold pins."""
    d.rectangle([cx - 0.7 * s, cy - 0.7 * s, cx + 0.7 * s, cy + 0.7 * s],
                fill=WHITE)
    d.rectangle([cx - 0.4 * s, cy - 0.4 * s, cx + 0.4 * s, cy + 0.4 * s],
                fill=NAVY)
    for i in range(3):
        x = cx + (i - 1) * 0.5 * s
        d.line([(x, cy - 0.95 * s), (x, cy - 0.7 * s)], fill=GOLD, width=6)
        d.line([(x, cy + 0.7 * s), (x, cy + 0.95 * s)], fill=GOLD, width=6)
        y = cy + (i - 1) * 0.5 * s
        d.line([(cx - 0.95 * s, y), (cx - 0.7 * s, y)], fill=GOLD, width=6)
        d.line([(cx + 0.7 * s, y), (cx + 0.95 * s, y)], fill=GOLD, width=6)


def _camera(d, cx, cy, s, color=WHITE):
    """Simple camera body + lens."""
    d.rounded_rectangle([cx - 1.0 * s, cy - 0.55 * s, cx + 1.0 * s,
                         cy + 0.65 * s], radius=int(0.12 * s), fill=color)
    d.rectangle([cx - 0.35 * s, cy - 0.8 * s, cx + 0.35 * s, cy - 0.55 * s],
                fill=color)
    d.ellipse([cx - 0.45 * s, cy - 0.35 * s, cx + 0.45 * s, cy + 0.55 * s],
              fill=NAVY)
    d.ellipse([cx - 0.3 * s, cy - 0.2 * s, cx + 0.3 * s, cy + 0.4 * s],
              fill=SKY)
    d.ellipse([cx - 0.12 * s, cy - 0.02 * s, cx + 0.12 * s, cy + 0.22 * s],
              fill=WHITE)
    d.ellipse([cx + 0.65 * s, cy - 0.4 * s, cx + 0.85 * s, cy - 0.2 * s],
              fill=GOLD)

# ------------------------------------------------------------------ poly- video
def _w_polygon(d, cx, cy, s):
    pts = []
    for k in range(6):
        a = math.pi / 6 + k * math.pi / 3
        pts.append((cx + 0.95 * s * math.cos(a), cy + 0.95 * s * math.sin(a)))
    d.polygon(pts, outline=WHITE, width=8)
    for (x, y) in pts:
        d.ellipse([x - 0.09 * s, y - 0.09 * s, x + 0.09 * s, y + 0.09 * s],
                  fill=GOLD)
    txt(d, cx, cy, '6', 0.55 * s, GOLD)


def _w_polyester(d, cx, cy, s):
    d.polygon([(cx - 0.55 * s, cy - 0.75 * s), (cx + 0.55 * s, cy - 0.75 * s),
               (cx + 1.05 * s, cy - 0.35 * s), (cx + 0.8 * s, cy + 0.15 * s),
               (cx + 0.55 * s, cy - 0.05 * s), (cx + 0.55 * s, cy + 0.9 * s),
               (cx - 0.55 * s, cy + 0.9 * s), (cx - 0.55 * s, cy - 0.05 * s),
               (cx - 0.8 * s, cy + 0.15 * s), (cx - 1.05 * s, cy - 0.35 * s)],
              fill=WHITE)
    d.arc([cx - 0.3 * s, cy - 0.85 * s, cx + 0.3 * s, cy - 0.35 * s],
          start=0, end=180, fill=GOLD, width=6)
    d.line([(cx, cy - 0.3 * s), (cx, cy + 0.9 * s)], fill=GOLD, width=5)


def _w_polytechnic(d, cx, cy, s):
    buildings(d, cx - 0.25 * s, cy + 0.35 * s, 0.75 * s)
    gear(d, cx + 0.75 * s, cy - 0.55 * s, 0.5 * s, GOLD)
    check(d, cx + 0.9 * s, cy + 0.7 * s, 0.3 * s)


# ------------------------------------------------------------------ poly- added
def _w_polyamide(d, cx, cy, s):
    _chain(d, cx, cy - 0.25 * s, 0.85 * s, n=5)
    d.rectangle([cx + 0.7 * s, cy + 0.45 * s, cx + 1.2 * s, cy + 0.95 * s],
                fill=SKY)
    d.rectangle([cx + 0.7 * s, cy + 0.45 * s, cx + 1.2 * s, cy + 0.95 * s],
                outline=WHITE, width=5)


def _w_polycarbonate(d, cx, cy, s):
    for dx in (-0.55, 0.55):
        d.ellipse([cx + (dx - 0.42) * s, cy - 0.42 * s,
                   cx + (dx + 0.42) * s, cy + 0.42 * s],
                  outline=WHITE, width=8)
        d.ellipse([cx + (dx - 0.3) * s, cy - 0.3 * s,
                   cx + (dx + 0.3) * s, cy + 0.3 * s], fill=SKY)
    d.line([(cx - 0.13 * s, cy - 0.1 * s), (cx + 0.13 * s, cy - 0.1 * s)],
           fill=WHITE, width=8)
    d.line([(cx - 1.0 * s, cy - 0.15 * s), (cx - 1.35 * s, cy - 0.45 * s)],
           fill=WHITE, width=7)
    d.line([(cx + 1.0 * s, cy - 0.15 * s), (cx + 1.35 * s, cy - 0.45 * s)],
           fill=WHITE, width=7)
    check(d, cx + 0.95 * s, cy + 0.75 * s, 0.3 * s)


def _w_polychromatic(d, cx, cy, s):
    d.line([(cx - 1.3 * s, cy - 0.5 * s), (cx - 0.35 * s, cy - 0.1 * s)],
           fill=WHITE, width=8)
    d.polygon([(cx - 0.35 * s, cy - 0.6 * s), (cx + 0.35 * s, cy - 0.6 * s),
               (cx, cy + 0.5 * s)], outline=WHITE, width=7)
    for i, c in enumerate((RED, ORANGE, GOLD, GREEN, SKY)):
        y = cy + (i - 2) * 0.18 * s
        d.line([(cx + 0.1 * s, cy + 0.1 * s), (cx + 1.3 * s, y + 0.3 * s)],
               fill=c, width=7)


def _w_polyclinic(d, cx, cy, s):
    d.rectangle([cx - 0.9 * s, cy - 0.3 * s, cx + 0.9 * s, cy + 0.95 * s],
                fill=WHITE)
    d.rectangle([cx - 0.9 * s, cy - 0.3 * s, cx + 0.9 * s, cy - 0.05 * s],
                fill=SKY)
    _plus(d, cx, cy - 0.65 * s, 0.45 * s, RED)
    for dx in (-0.55, 0, 0.55):
        d.rectangle([cx + (dx - 0.14) * s, cy + 0.2 * s,
                     cx + (dx + 0.14) * s, cy + 0.55 * s], fill=NAVY)
    d.rectangle([cx - 0.15 * s, cy + 0.65 * s, cx + 0.15 * s, cy + 0.95 * s],
                fill=NAVY)


def _w_polyculture(d, cx, cy, s):
    d.line([(cx - 1.2 * s, cy + 0.85 * s), (cx + 1.2 * s, cy + 0.85 * s)],
           fill=ORANGE, width=7)
    sprout(d, cx - 0.8 * s, cy + 0.35 * s, 0.5 * s)
    tree(d, cx, cy + 0.15 * s, 0.55 * s)
    for k in range(5):
        a = k * 2 * math.pi / 5
        px = cx + 0.85 * s + 0.16 * s * math.cos(a)
        py = cy + 0.1 * s + 0.16 * s * math.sin(a)
        d.ellipse([px - 0.12 * s, py - 0.12 * s, px + 0.12 * s, py + 0.12 * s],
                  fill=RED)
    d.ellipse([cx + 0.73 * s, cy - 0.02 * s, cx + 0.97 * s, cy + 0.22 * s],
              fill=GOLD)
    d.line([(cx + 0.85 * s, cy + 0.22 * s), (cx + 0.85 * s, cy + 0.85 * s)],
           fill=GREEN, width=6)


def _w_polyethylene(d, cx, cy, s):
    bag(d, cx, cy + 0.1 * s, 0.95 * s, GOLD)
    _chain(d, cx, cy - 0.85 * s, 0.35 * s, n=3)


def _w_polygamy(d, cx, cy, s):
    fig3(d, cx, cy + 0.35 * s, 0.7 * s)
    ring(d, cx - 0.25 * s, cy - 0.75 * s, 0.28 * s, GOLD, 8)
    ring(d, cx + 0.25 * s, cy - 0.75 * s, 0.28 * s, SKY, 8)


def _w_polyglot(d, cx, cy, s):
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.75 * s)
    speech(d, cx + 0.55 * s, cy - 0.6 * s, 0.5 * s)
    speech(d, cx + 1.0 * s, cy + 0.1 * s, 0.35 * s, SKY)
    speech(d, cx + 0.45 * s, cy + 0.75 * s, 0.35 * s, GOLD)


def _w_polygraph(d, cx, cy, s):
    box(d, cx - 0.25 * s, cy + 0.15 * s, 0.85 * s)
    pts = []
    for k in range(21):
        x = cx - 0.9 * s + k * (1.3 * s / 20)
        y = cy - 0.45 * s + 0.12 * s * math.sin(k * math.pi * 2 / 5)
        pts.append((x, y))
    d.line(pts, fill=RED, width=6, joint='curve')
    figure(d, cx + 0.85 * s, cy + 0.45 * s, 0.5 * s, SKY)
    _frown(d, cx + 0.85 * s, cy + 0.45 * s, 0.5 * s)


def _w_polyhedron(d, cx, cy, s):
    pts = [(cx + 0.9 * s, cy - 0.45 * s), (cx + 0.9 * s, cy + 0.45 * s),
           (cx, cy + 0.95 * s), (cx - 0.9 * s, cy + 0.45 * s),
           (cx - 0.9 * s, cy - 0.45 * s), (cx, cy - 0.95 * s)]
    d.polygon(pts, outline=WHITE, width=8)
    d.line([(cx, cy - 0.95 * s), (cx, cy)], fill=GOLD, width=7)
    d.line([(cx, cy), (cx + 0.9 * s, cy + 0.45 * s)], fill=GOLD, width=7)
    d.line([(cx, cy), (cx - 0.9 * s, cy + 0.45 * s)], fill=GOLD, width=7)
    d.ellipse([cx - 0.1 * s, cy - 0.1 * s, cx + 0.1 * s, cy + 0.1 * s],
              fill=GOLD)


def _w_polymath(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.3 * s, 0.8 * s)
    book(d, cx + 0.7 * s, cy + 0.55 * s, 0.5 * s)
    bulb(d, cx + 0.75 * s, cy - 0.6 * s, 0.5 * s)
    gear(d, cx - 0.95 * s, cy - 0.6 * s, 0.35 * s, GOLD)


def _w_polymer(d, cx, cy, s):
    for i in range(6):
        x = cx + (i - 2.5) * 0.42 * s
        c = (GOLD, SKY, WHITE, GREEN, GOLD, SKY)[i]
        d.ellipse([x - 0.26 * s, cy - 0.26 * s, x + 0.26 * s, cy + 0.26 * s],
                  outline=c, width=7)
    bottle(d, cx + 0.95 * s, cy + 0.55 * s, 0.4 * s, SKY)
    d.ellipse([cx - 1.35 * s, cy + 0.55 * s, cx - 0.85 * s, cy + 1.05 * s],
              fill=WHITE)


def _w_polynomial(d, cx, cy, s):
    txt(d, cx, cy - 0.35 * s, 'x² + 3x + 2', 0.42 * s, WHITE)
    for i, c in enumerate((GOLD, SKY, GREEN)):
        x = cx + (i - 1) * 0.7 * s
        d.rectangle([x - 0.28 * s, cy + 0.35 * s, x + 0.28 * s, cy + 0.85 * s],
                    outline=c, width=6)
    _plus(d, cx - 0.35 * s, cy + 0.6 * s, 0.18 * s, WHITE, w=6)
    _plus(d, cx + 0.35 * s, cy + 0.6 * s, 0.18 * s, WHITE, w=6)


def _w_polyphony(d, cx, cy, s):
    for y in (-0.35, 0.0, 0.35):
        d.line([(cx - 1.2 * s, cy + y * s), (cx + 1.2 * s, cy + y * s)],
               fill=WHITE, width=5)
    music_note(d, cx - 0.6 * s, cy - 0.55 * s, 0.5 * s, GOLD)
    music_note(d, cx + 0.1 * s, cy - 0.2 * s, 0.45 * s, SKY)
    music_note(d, cx + 0.75 * s, cy - 0.5 * s, 0.4 * s, RED)


def _w_polystyrene(d, cx, cy, s):
    box(d, cx, cy + 0.2 * s, 0.9 * s)
    for (dx, dy) in ((-0.45, -0.15), (0.0, -0.3), (0.45, -0.1),
                     (-0.2, 0.25), (0.3, 0.3)):
        d.rectangle([cx + (dx - 0.16) * s, cy + (dy - 0.16) * s,
                     cx + (dx + 0.16) * s, cy + (dy + 0.16) * s], fill=WHITE)
    cup(d, cx + 0.95 * s, cy + 0.6 * s, 0.35 * s)


def _w_polysyllable(d, cx, cy, s):
    _bubble(d, cx, cy - 0.1 * s, 1.0 * s)
    d.line([(cx - 0.3 * s, cy - 0.5 * s), (cx - 0.3 * s, cy + 0.3 * s)],
           fill=GOLD, width=5)
    d.line([(cx + 0.3 * s, cy - 0.5 * s), (cx + 0.3 * s, cy + 0.3 * s)],
           fill=GOLD, width=5)
    for dx, c in ((-0.6, RED), (0.0, GOLD), (0.6, SKY)):
        d.ellipse([cx + (dx - 0.1) * s, cy - 0.22 * s,
                   cx + (dx + 0.1) * s, cy - 0.02 * s], fill=c)


def _w_polytheism(d, cx, cy, s):
    d.polygon([(cx - 1.1 * s, cy - 0.1 * s), (cx + 1.1 * s, cy - 0.1 * s),
               (cx, cy - 0.75 * s)], fill=WHITE)
    for dx in (-0.7, 0, 0.7):
        d.rectangle([cx + (dx - 0.12) * s, cy - 0.05 * s,
                     cx + (dx + 0.12) * s, cy + 0.95 * s], fill=WHITE)
    d.line([(cx - 1.2 * s, cy + 0.95 * s), (cx + 1.2 * s, cy + 0.95 * s)],
           fill=GOLD, width=7)
    for dx, c in ((-0.7, GOLD), (0, SKY), (0.7, RED)):
        d.ellipse([cx + (dx - 0.16) * s, cy - 1.05 * s,
                   cx + (dx + 0.16) * s, cy - 0.73 * s], fill=c)


def _w_polyunsaturated(d, cx, cy, s):
    bottle(d, cx - 0.2 * s, cy, 0.9 * s, GREEN)
    drop(d, cx + 0.75 * s, cy - 0.5 * s, 0.4 * s, GOLD)
    d.ellipse([cx + 0.55 * s, cy + 0.55 * s, cx + 1.05 * s, cy + 1.05 * s],
              fill=GREEN)
    d.ellipse([cx + 0.72 * s, cy + 0.62 * s, cx + 0.88 * s, cy + 0.78 * s],
              fill=NAVY)


def _w_polyvinyl(d, cx, cy, s):
    d.rectangle([cx - 1.25 * s, cy - 0.75 * s, cx + 0.35 * s, cy - 0.25 * s],
                fill=SKY)
    d.rectangle([cx - 0.15 * s, cy - 0.75 * s, cx + 0.35 * s, cy + 0.95 * s],
                fill=SKY)
    d.ellipse([cx - 0.25 * s, cy - 0.85 * s, cx + 0.45 * s, cy - 0.15 * s],
              outline=WHITE, width=6)
    d.rectangle([cx - 1.25 * s, cy - 0.75 * s, cx + 0.35 * s, cy - 0.25 * s],
                outline=WHITE, width=6)
    d.rectangle([cx - 0.15 * s, cy - 0.75 * s, cx + 0.35 * s, cy + 0.95 * s],
                outline=WHITE, width=6)
    drop(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s)

# ------------------------------------------------------------------ sur- video
def _w_surface(d, cx, cy, s):
    d.line([(cx - 1.3 * s, cy - 0.15 * s), (cx + 1.3 * s, cy - 0.15 * s)],
           fill=GOLD, width=8)
    waves(d, cx, cy + 0.55 * s, 0.7 * s, SKY)
    boat(d, cx - 0.5 * s, cy - 0.55 * s, 0.5 * s)
    sun(d, cx + 0.9 * s, cy - 0.85 * s, 0.28 * s)


def _w_survive(d, cx, cy, s):
    figure(d, cx - 0.2 * s, cy + 0.2 * s, 0.85 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.2 * s, 0.85 * s)
    sun(d, cx + 0.9 * s, cy - 0.8 * s, 0.32 * s)
    sprout(d, cx - 1.0 * s, cy + 0.65 * s, 0.4 * s)
    drop(d, cx + 0.85 * s, cy + 0.6 * s, 0.3 * s)


def _w_surpass(d, cx, cy, s):
    d.rectangle([cx - 1.0 * s, cy + 0.1 * s, cx - 0.4 * s, cy + 0.95 * s],
                fill=SKY)
    d.rectangle([cx - 0.1 * s, cy - 0.6 * s, cx + 0.5 * s, cy + 0.95 * s],
                fill=GOLD)
    d.rectangle([cx + 0.8 * s, cy - 1.0 * s, cx + 1.3 * s, cy + 0.95 * s],
                fill=WHITE)
    arrow_up(d, cx + 1.05 * s, cy - 0.55 * s, cy - 1.15 * s, RED, w=7)


# ------------------------------------------------------------------ sur- added
def _w_surcharge(d, cx, cy, s):
    coin(d, cx - 0.2 * s, cy + 0.2 * s, 0.75 * s)
    coin(d, cx + 0.75 * s, cy - 0.6 * s, 0.4 * s, SKY)
    _plus(d, cx + 0.75 * s, cy - 0.6 * s, 0.35 * s, WHITE, w=8)


def _w_surcoat(d, cx, cy, s):
    shield(d, cx, cy + 0.1 * s, 0.9 * s, SKY)
    d.polygon([(cx - 0.55 * s, cy - 0.8 * s), (cx + 0.55 * s, cy - 0.8 * s),
               (cx + 0.85 * s, cy + 0.9 * s), (cx - 0.85 * s, cy + 0.9 * s)],
              fill=RED)
    d.line([(cx, cy - 0.8 * s), (cx, cy + 0.9 * s)], fill=GOLD, width=5)
    for y in (-0.3, 0.15, 0.6):
        d.ellipse([cx - 0.09 * s, cy + y * s - 0.09 * s,
                   cx + 0.09 * s, cy + y * s + 0.09 * s], fill=GOLD)


def _w_surfeit(d, cx, cy, s):
    cup(d, cx, cy + 0.3 * s, 0.8 * s)
    for (dx, dy, c) in ((-0.5, -0.55, RED), (0, -0.75, GOLD), (0.5, -0.55, SKY),
                        (-0.25, -0.35, GREEN), (0.3, -0.3, ORANGE)):
        d.ellipse([cx + (dx - 0.2) * s, cy + (dy - 0.2) * s,
                   cx + (dx + 0.2) * s, cy + (dy + 0.2) * s], fill=c)
    d.ellipse([cx - 1.05 * s, cy + 0.75 * s, cx - 0.65 * s, cy + 1.05 * s],
              fill=RED)
    d.ellipse([cx + 0.7 * s, cy + 0.8 * s, cx + 1.05 * s, cy + 1.05 * s],
              fill=GOLD)


def _w_surmount(d, cx, cy, s):
    d.polygon([(cx - 1.2 * s, cy + 0.95 * s), (cx, cy - 0.85 * s),
               (cx + 1.2 * s, cy + 0.95 * s)], fill=WHITE)
    d.polygon([(cx - 0.25 * s, cy - 0.35 * s), (cx, cy - 0.85 * s),
               (cx + 0.25 * s, cy - 0.35 * s)], fill=SKY)
    figure(d, cx + 0.15 * s, cy - 0.95 * s, 0.45 * s, GOLD)
    flag(d, cx + 0.55 * s, cy - 0.95 * s, 0.4 * s, RED)


def _w_surname(d, cx, cy, s):
    clipboard(d, cx, cy, 0.95 * s)
    d.line([(cx - 0.45 * s, cy - 0.3 * s), (cx + 0.45 * s, cy - 0.3 * s)],
           fill=GOLD, width=8)


def _w_surplus(d, cx, cy, s):
    box(d, cx, cy + 0.25 * s, 0.85 * s)
    d.pieslice([cx - 0.7 * s, cy - 0.7 * s, cx + 0.7 * s, cy + 0.3 * s],
               180, 360, fill=GOLD)
    for (dx, dy) in ((-0.9, 0.6), (0.9, 0.65), (-0.75, 0.85)):
        d.ellipse([cx + (dx - 0.09) * s, cy + (dy - 0.09) * s,
                   cx + (dx + 0.09) * s, cy + (dy + 0.09) * s], fill=GOLD)


def _w_surprint(d, cx, cy, s):
    doc(d, cx - 0.35 * s, cy - 0.25 * s, 0.7 * s, SKY)
    doc(d, cx + 0.35 * s, cy + 0.25 * s, 0.7 * s)
    d.line([(cx, cy + 0.05 * s), (cx + 0.7 * s, cy + 0.05 * s)],
           fill=GOLD, width=7)


def _w_surreal(d, cx, cy, s):
    moon(d, cx - 0.6 * s, cy - 0.6 * s, 0.35 * s)
    fish(d, cx + 0.4 * s, cy - 0.35 * s, 0.55 * s, GOLD)
    cloud(d, cx - 0.3 * s, cy + 0.6 * s, 0.55 * s)
    clock(d, cx + 0.9 * s, cy + 0.6 * s, 0.3 * s)


def _w_surround(d, cx, cy, s):
    house(d, cx, cy + 0.1 * s, 0.7 * s)
    tree(d, cx - 0.95 * s, cy + 0.2 * s, 0.4 * s)
    tree(d, cx + 0.95 * s, cy + 0.2 * s, 0.4 * s)
    tree(d, cx - 0.6 * s, cy - 0.75 * s, 0.35 * s)
    tree(d, cx + 0.6 * s, cy - 0.75 * s, 0.35 * s)


def _w_surtax(d, cx, cy, s):
    for i in range(3):
        coin(d, cx - 0.3 * s, cy + (0.55 - i * 0.35) * s, 0.35 * s,
             GOLD if i < 2 else SKY)
    coin(d, cx + 0.6 * s, cy - 0.55 * s, 0.4 * s, RED)
    _plus(d, cx + 0.6 * s, cy - 0.55 * s, 0.3 * s, WHITE, w=7)


def _w_survey(d, cx, cy, s):
    d.pieslice([cx - 1.3 * s, cy + 0.3 * s, cx + 1.3 * s, cy + 1.9 * s],
               180, 360, fill=GREEN)
    figure(d, cx - 0.3 * s, cy - 0.7 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy - 0.7 * s, 0.7 * s)
    mag(d, cx + 0.6 * s, cy - 0.9 * s, 0.45 * s)
    sun(d, cx - 0.95 * s, cy - 0.85 * s, 0.25 * s)


def _w_survivor(d, cx, cy, s):
    figure(d, cx - 0.15 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.2 * s, 0.8 * s)
    _arms_up(d, cx - 0.15 * s, cy + 0.2 * s, 0.8 * s)
    shield(d, cx + 0.85 * s, cy - 0.55 * s, 0.4 * s)
    check(d, cx - 0.95 * s, cy - 0.7 * s, 0.3 * s)

# ------------------------------------------------------------------ ultra- video
def _w_ultraviolet(d, cx, cy, s):
    sun(d, cx - 0.2 * s, cy - 0.35 * s, 0.55 * s)
    for k in range(3):
        a = math.pi * (0.1 + 0.2 * k)
        d.line([(cx + 0.5 * s + 0.45 * s * math.cos(a),
                 cy - 0.35 * s + 0.45 * s * math.sin(a)),
                (cx + 0.5 * s + 0.8 * s * math.cos(a),
                 cy - 0.35 * s + 0.8 * s * math.sin(a))],
               fill=PURPLE, width=7)
    for dx in (-0.45, 0.45):
        d.ellipse([cx + (dx - 0.3) * s, cy + 0.75 * s,
                   cx + (dx + 0.3) * s, cy + 1.05 * s], fill=NAVY)
        d.ellipse([cx + (dx - 0.3) * s, cy + 0.75 * s,
                   cx + (dx + 0.3) * s, cy + 1.05 * s],
                  outline=WHITE, width=5)
    d.line([(cx - 0.15 * s, cy + 0.85 * s), (cx + 0.15 * s, cy + 0.85 * s)],
           fill=WHITE, width=6)


def _w_ultrasonic(d, cx, cy, s):
    dog(d, cx - 0.35 * s, cy + 0.35 * s, 0.7 * s)
    waves(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s, SKY)
    waves(d, cx + 0.75 * s, cy + 0.55 * s, 0.4 * s, GOLD)


def _w_ultramodern(d, cx, cy, s):
    d.polygon([(cx - 0.5 * s, cy + 0.95 * s), (cx - 0.5 * s, cy - 0.9 * s),
               (cx + 0.2 * s, cy - 0.9 * s), (cx + 0.6 * s, cy + 0.95 * s)],
              fill=SKY)
    for y in (-0.5, -0.1, 0.3, 0.65):
        d.line([(cx - 0.45 * s, cy + y * s), (cx + 0.35 * s, cy + y * s)],
               fill=WHITE, width=5)
    d.line([(cx - 0.5 * s, cy - 0.9 * s), (cx + 0.2 * s, cy - 0.9 * s)],
           fill=GOLD, width=6)
    plane(d, cx + 0.8 * s, cy - 0.7 * s, 0.35 * s)


# ------------------------------------------------------------------ ultra- added
def _w_ultraclean(d, cx, cy, s):
    d.rounded_rectangle([cx - 1.0 * s, cy - 0.7 * s, cx + 1.0 * s,
                         cy + 0.9 * s], radius=int(0.12 * s), outline=WHITE,
                        width=7)
    d.line([(cx - 1.0 * s, cy + 0.4 * s), (cx + 1.0 * s, cy + 0.4 * s)],
           fill=WHITE, width=5)
    _sparkle(d, cx - 0.5 * s, cy - 0.3 * s, 0.3 * s)
    _sparkle(d, cx + 0.4 * s, cy - 0.35 * s, 0.22 * s, SKY)
    _sparkle(d, cx + 0.1 * s, cy + 0.65 * s, 0.25 * s)
    check(d, cx + 0.75 * s, cy + 0.65 * s, 0.3 * s)


def _w_ultracold(d, cx, cy, s):
    d.rounded_rectangle([cx - 0.25 * s, cy - 0.95 * s, cx + 0.25 * s,
                         cy + 0.6 * s], radius=int(0.2 * s), outline=WHITE,
                        width=7)
    d.ellipse([cx - 0.4 * s, cy + 0.45 * s, cx + 0.4 * s, cy + 1.05 * s],
              fill=SKY)
    d.rectangle([cx - 0.12 * s, cy - 0.1 * s, cx + 0.12 * s, cy + 0.6 * s],
                fill=SKY)
    snow(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    snow(d, cx - 0.9 * s, cy + 0.7 * s, 0.25 * s, SKY)


def _w_ultraconservative(d, cx, cy, s):
    d.polygon([(cx - 1.0 * s, cy - 0.45 * s), (cx + 1.0 * s, cy - 0.45 * s),
               (cx, cy - 0.95 * s)], fill=WHITE)
    for dx in (-0.6, 0, 0.6):
        d.rectangle([cx + (dx - 0.13) * s, cy - 0.4 * s,
                     cx + (dx + 0.13) * s, cy + 0.7 * s], fill=WHITE)
    d.line([(cx - 1.1 * s, cy + 0.7 * s), (cx + 1.1 * s, cy + 0.7 * s)],
           fill=GOLD, width=7)
    lock(d, cx + 0.85 * s, cy + 0.85 * s, 0.3 * s)


def _w_ultrafast(d, cx, cy, s):
    plane(d, cx - 0.1 * s, cy - 0.2 * s, 0.7 * s)
    wind_lines(d, cx + 0.6 * s, cy + 0.6 * s, 0.5 * s, 1, GOLD)
    _bolt(d, cx - 0.95 * s, cy + 0.65 * s, 0.35 * s)


def _w_ultrahigh(d, cx, cy, s):
    d.rectangle([cx - 0.35 * s, cy - 0.95 * s, cx + 0.35 * s, cy + 0.95 * s],
                fill=WHITE)
    for y in (-0.6, -0.2, 0.2, 0.6):
        d.rectangle([cx - 0.2 * s, cy + y * s, cx + 0.2 * s,
                     cy + (y + 0.2) * s], fill=SKY)
    arrow_up(d, cx + 0.9 * s, cy + 0.3 * s, cy - 1.0 * s, GOLD, w=8)
    cloud(d, cx - 0.85 * s, cy - 0.85 * s, 0.3 * s, SKY)


def _w_ultralight(d, cx, cy, s):
    d.ellipse([cx - 0.5 * s, cy - 0.9 * s, cx + 0.5 * s, cy + 0.4 * s],
              fill=WHITE)
    d.line([(cx - 0.35 * s, cy + 0.35 * s), (cx + 0.45 * s, cy - 0.75 * s)],
           fill=NAVY, width=5)
    d.line([(cx + 0.45 * s, cy - 0.75 * s), (cx + 0.75 * s, cy - 1.0 * s)],
           fill=GOLD, width=6)
    wind_lines(d, cx - 0.2 * s, cy + 0.85 * s, 0.5 * s, 1, SKY)


def _w_ultralow(d, cx, cy, s):
    d.rectangle([cx - 1.0 * s, cy - 0.9 * s, cx - 0.4 * s, cy + 0.95 * s],
                outline=SKY, width=6)
    d.rectangle([cx - 0.1 * s, cy + 0.65 * s, cx + 0.5 * s, cy + 0.95 * s],
                fill=GOLD)
    d.rectangle([cx + 0.8 * s, cy + 0.65 * s, cx + 1.3 * s, cy + 0.95 * s],
                fill=WHITE)
    arrow_down(d, cx + 1.05 * s, cy - 0.2 * s, cy + 0.5 * s, RED, w=8)


def _w_ultramarathon(d, cx, cy, s):
    road_h(d, cx, cy + 0.85 * s, 0.9 * s)
    figure(d, cx - 0.3 * s, cy - 0.1 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy - 0.1 * s, 0.8 * s)
    _arms_up(d, cx - 0.3 * s, cy - 0.1 * s, 0.8 * s)
    txt(d, cx + 0.9 * s, cy - 0.7 * s, '100', 0.4 * s, GOLD)
    flag(d, cx + 0.95 * s, cy + 0.35 * s, 0.4 * s, RED)


def _w_ultramarine(d, cx, cy, s):
    waves(d, cx, cy + 0.4 * s, 0.9 * s, PURPLE)
    d.ellipse([cx - 0.55 * s, cy - 0.95 * s, cx + 0.55 * s, cy + 0.15 * s],
              outline=GOLD, width=7)
    for (dx, dy, c) in ((-0.3, -0.6, RED), (0.25, -0.55, SKY),
                        (0.0, -0.2, PURPLE), (-0.25, -0.2, GREEN)):
        d.ellipse([cx + (dx - 0.1) * s, cy + (dy - 0.1) * s,
                   cx + (dx + 0.1) * s, cy + (dy + 0.1) * s], fill=c)


def _w_ultranationalism(d, cx, cy, s):
    flag(d, cx - 0.6 * s, cy - 0.5 * s, 0.9 * s, RED)
    fig3(d, cx + 0.1 * s, cy + 0.75 * s, 0.55 * s)


def _w_ultrapure(d, cx, cy, s):
    drop(d, cx, cy - 0.05 * s, 0.85 * s, SKY)
    _sparkle(d, cx - 0.85 * s, cy - 0.6 * s, 0.28 * s)
    _sparkle(d, cx + 0.9 * s, cy - 0.5 * s, 0.22 * s, WHITE)
    _sparkle(d, cx + 0.8 * s, cy + 0.7 * s, 0.25 * s)
    check(d, cx - 0.9 * s, cy + 0.7 * s, 0.3 * s)


def _w_ultrarich(d, cx, cy, s):
    _crown(d, cx, cy - 0.45 * s, 0.9 * s)
    coin(d, cx - 0.6 * s, cy + 0.65 * s, 0.35 * s)
    coin(d, cx, cy + 0.7 * s, 0.4 * s)
    coin(d, cx + 0.6 * s, cy + 0.65 * s, 0.35 * s)


def _w_ultrasensitive(d, cx, cy, s):
    d.rectangle([cx - 0.6 * s, cy + 0.2 * s, cx + 0.6 * s, cy + 0.9 * s],
                fill=WHITE)
    d.line([(cx, cy + 0.2 * s), (cx, cy - 0.6 * s)], fill=GOLD, width=7)
    d.ellipse([cx - 0.12 * s, cy - 0.75 * s, cx + 0.12 * s, cy - 0.5 * s],
              fill=RED)
    waves(d, cx + 0.85 * s, cy - 0.5 * s, 0.35 * s, SKY)
    waves(d, cx - 0.85 * s, cy - 0.5 * s, 0.35 * s, GOLD)


def _w_ultrashort(d, cx, cy, s):
    clock(d, cx - 0.4 * s, cy - 0.4 * s, 0.55 * s)
    tv(d, cx + 0.5 * s, cy + 0.45 * s, 0.55 * s)
    d.line([(cx + 0.05 * s, cy + 0.98 * s), (cx + 0.35 * s, cy + 0.98 * s)],
           fill=RED, width=8)


def _w_ultrasoft(d, cx, cy, s):
    cloud(d, cx - 0.2 * s, cy - 0.5 * s, 0.7 * s)
    d.rounded_rectangle([cx - 0.9 * s, cy + 0.35 * s, cx + 0.9 * s,
                         cy + 0.65 * s], radius=int(0.1 * s), fill=WHITE)
    d.rounded_rectangle([cx - 0.9 * s, cy + 0.7 * s, cx + 0.9 * s,
                         cy + 1.0 * s], radius=int(0.1 * s), fill=SKY)
    heart(d, cx + 0.85 * s, cy - 0.85 * s, 0.28 * s, RED)


def _w_ultrasound(d, cx, cy, s):
    d.rounded_rectangle([cx - 1.0 * s, cy - 0.75 * s, cx + 0.6 * s,
                         cy + 0.55 * s], radius=int(0.1 * s), outline=WHITE,
                        width=6)
    waves(d, cx - 0.2 * s, cy - 0.1 * s, 0.5 * s, SKY)
    d.line([(cx + 0.75 * s, cy + 0.3 * s), (cx + 1.15 * s, cy + 0.85 * s)],
           fill=GOLD, width=8)
    d.ellipse([cx + 0.6 * s, cy + 0.2 * s, cx + 0.85 * s, cy + 0.45 * s],
              fill=WHITE)


def _w_ultrathin(d, cx, cy, s):
    d.rectangle([cx - 1.1 * s, cy - 0.2 * s, cx - 0.2 * s, cy + 0.6 * s],
                fill=SKY)
    d.rectangle([cx + 0.2 * s, cy + 0.35 * s, cx + 1.1 * s, cy + 0.5 * s],
                fill=GOLD)
    check(d, cx + 0.65 * s, cy - 0.35 * s, 0.35 * s)
    arrow_down(d, cx + 1.25 * s, cy - 0.5 * s, cy + 0.3 * s, WHITE, w=6)


def _w_ultrawide(d, cx, cy, s):
    d.rounded_rectangle([cx - 1.25 * s, cy - 0.55 * s, cx + 1.25 * s,
                         cy + 0.55 * s], radius=int(0.1 * s), outline=WHITE,
                        width=7)
    d.polygon([(cx - 1.25 * s, cy + 0.55 * s), (cx - 0.5 * s, cy - 0.2 * s),
               (cx + 0.1 * s, cy + 0.55 * s)], fill=SKY)
    d.polygon([(cx - 0.1 * s, cy + 0.55 * s), (cx + 0.6 * s, cy + 0.05 * s),
               (cx + 1.25 * s, cy + 0.55 * s)], fill=GOLD)
    sun(d, cx + 0.85 * s, cy - 0.3 * s, 0.2 * s)
    arrow_both(d, cx - 1.25 * s, cx + 1.25 * s, cy + 0.85 * s, GOLD, w=7)

# ------------------------------------------------------------------ photo- video
def _w_photography(d, cx, cy, s):
    _camera(d, cx, cy + 0.1 * s, 0.9 * s)
    sun(d, cx - 0.95 * s, cy - 0.85 * s, 0.22 * s)
    _sparkle(d, cx + 0.95 * s, cy + 0.75 * s, 0.25 * s)


def _w_photocopy(d, cx, cy, s):
    doc(d, cx - 0.55 * s, cy - 0.75 * s, 0.45 * s)
    d.rectangle([cx - 0.95 * s, cy - 0.05 * s, cx + 0.95 * s, cy + 0.55 * s],
                fill=WHITE)
    d.rectangle([cx - 0.7 * s, cy + 0.05 * s, cx + 0.7 * s, cy + 0.3 * s],
                fill=NAVY)
    doc(d, cx + 0.55 * s, cy + 0.85 * s, 0.4 * s)
    arrow_down(d, cx + 0.55 * s, cy + 0.45 * s, cy + 0.55 * s, GOLD, w=6)


# ------------------------------------------------------------------ photo- added
def _w_photocathode(d, cx, cy, s):
    d.rounded_rectangle([cx - 0.9 * s, cy - 0.7 * s, cx + 0.9 * s,
                         cy + 0.7 * s], radius=int(0.15 * s), outline=WHITE,
                        width=7)
    for y in (-0.3, 0.0, 0.3):
        d.line([(cx - 1.35 * s, cy + y * s), (cx - 0.9 * s, cy + y * s)],
               fill=GOLD, width=6)
    d.rectangle([cx + 0.45 * s, cy - 0.45 * s, cx + 0.65 * s, cy + 0.45 * s],
                fill=SKY)
    _minus(d, cx + 0.55 * s, cy + 0.65 * s, 0.3 * s, SKY)
    _bolt(d, cx - 0.4 * s, cy + 0.1 * s, 0.35 * s, GOLD)


def _w_photochemical(d, cx, cy, s):
    sun(d, cx - 0.7 * s, cy - 0.7 * s, 0.35 * s)
    bottle(d, cx + 0.3 * s, cy + 0.2 * s, 0.8 * s, GREEN)
    for (dx, dy) in ((-0.1, -0.3), (0.2, -0.1), (0.0, 0.2)):
        d.ellipse([cx + (dx - 0.08) * s, cy + (dy - 0.08) * s,
                   cx + (dx + 0.08) * s, cy + (dy + 0.08) * s], fill=WHITE)
    cloud(d, cx + 0.8 * s, cy + 0.85 * s, 0.3 * s, SKY)


def _w_photodiode(d, cx, cy, s):
    d.polygon([(cx - 0.8 * s, cy - 0.6 * s), (cx - 0.8 * s, cy + 0.6 * s),
               (cx + 0.1 * s, cy)], fill=GOLD)
    d.line([(cx + 0.1 * s, cy - 0.65 * s), (cx + 0.1 * s, cy + 0.65 * s)],
           fill=WHITE, width=8)
    d.line([(cx - 1.2 * s, cy), (cx - 0.8 * s, cy)], fill=WHITE, width=7)
    d.line([(cx + 0.1 * s, cy), (cx + 0.9 * s, cy)], fill=WHITE, width=7)
    for dx in (-0.1, 0.25, 0.6):
        d.line([(cx + dx * s, cy - 1.05 * s), (cx + (dx + 0.25) * s,
                                               cy - 0.8 * s)],
               fill=GOLD, width=6)


def _w_photoelectric(d, cx, cy, s):
    sun(d, cx - 0.65 * s, cy - 0.65 * s, 0.35 * s)
    d.rectangle([cx - 0.1 * s, cy - 0.1 * s, cx + 0.9 * s, cy + 0.7 * s],
                fill=GOLD)
    d.rectangle([cx - 0.1 * s, cy - 0.1 * s, cx + 0.9 * s, cy + 0.7 * s],
                outline=WHITE, width=6)
    for (dx, dy) in ((-0.4, 0.3), (-0.7, 0.6), (0.2, -0.4)):
        d.ellipse([cx + (dx - 0.08) * s, cy + (dy - 0.08) * s,
                   cx + (dx + 0.08) * s, cy + (dy + 0.08) * s], fill=SKY)
    _bolt(d, cx + 0.95 * s, cy + 0.55 * s, 0.4 * s)


def _w_photogenic(d, cx, cy, s):
    photo(d, cx - 0.1 * s, cy - 0.1 * s, 0.95 * s)
    heart(d, cx + 0.95 * s, cy + 0.75 * s, 0.35 * s, RED)


def _w_photograph(d, cx, cy, s):
    photo(d, cx, cy, 0.95 * s)
    d.ellipse([cx + 0.85 * s, cy - 0.85 * s, cx + 1.05 * s, cy - 0.65 * s],
              fill=GOLD)


def _w_photographer(d, cx, cy, s):
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s)
    d.rounded_rectangle([cx + 0.35 * s, cy - 0.75 * s, cx + 1.1 * s,
                         cy - 0.25 * s], radius=8, fill=GOLD)
    d.ellipse([cx + 0.6 * s, cy - 0.65 * s, cx + 0.9 * s, cy - 0.35 * s],
              fill=NAVY)
    sun(d, cx + 0.95 * s, cy + 0.7 * s, 0.25 * s)


def _w_photographic(d, cx, cy, s):
    photo(d, cx, cy - 0.25 * s, 0.7 * s)
    eye(d, cx, cy + 0.75 * s, 0.5 * s)


def _w_photolithography(d, cx, cy, s):
    _chip(d, cx, cy + 0.2 * s, 0.8 * s)
    sun(d, cx + 0.9 * s, cy - 0.8 * s, 0.28 * s)


def _w_photoluminescence(d, cx, cy, s):
    sun(d, cx - 0.6 * s, cy - 0.75 * s, 0.3 * s)
    for dx in (-0.3, 0.0, 0.3):
        d.line([(cx + dx * s, cy - 0.35 * s), (cx + dx * s, cy + 0.1 * s)],
               fill=GOLD, width=6)
    d.rectangle([cx - 0.9 * s, cy + 0.2 * s, cx + 0.9 * s, cy + 0.7 * s],
                fill=GREEN)
    _sparkle(d, cx - 0.6 * s, cy - 0.05 * s, 0.22 * s)
    _sparkle(d, cx + 0.6 * s, cy - 0.05 * s, 0.22 * s, WHITE)
    _sparkle(d, cx, cy - 0.15 * s, 0.18 * s, SKY)


def _w_photometer(d, cx, cy, s):
    d.pieslice([cx - 0.9 * s, cy - 0.7 * s, cx + 0.9 * s, cy + 1.1 * s],
               180, 360, fill=WHITE)
    d.line([(cx, cy + 0.2 * s), (cx + 0.45 * s, cy - 0.45 * s)],
           fill=RED, width=7)
    d.ellipse([cx - 0.12 * s, cy + 0.08 * s, cx + 0.12 * s, cy + 0.32 * s],
              fill=GOLD)
    sun(d, cx + 0.85 * s, cy - 0.75 * s, 0.3 * s)


def _w_photomicrograph(d, cx, cy, s):
    d.line([(cx - 0.5 * s, cy - 0.9 * s), (cx - 0.5 * s, cy + 0.1 * s)],
           fill=WHITE, width=10)
    d.polygon([(cx - 0.75 * s, cy - 0.9 * s), (cx - 0.25 * s, cy - 0.9 * s),
               (cx - 0.25 * s, cy - 0.55 * s), (cx - 0.75 * s, cy - 0.55 * s)],
              fill=GOLD)
    d.line([(cx - 0.5 * s, cy + 0.1 * s), (cx + 0.3 * s, cy + 0.5 * s)],
           fill=WHITE, width=8)
    d.line([(cx - 0.9 * s, cy + 0.9 * s), (cx + 0.5 * s, cy + 0.9 * s)],
           fill=WHITE, width=8)
    d.rectangle([cx - 0.35 * s, cy + 0.45 * s, cx + 0.35 * s, cy + 0.65 * s],
                outline=SKY, width=5)
    photo(d, cx + 0.75 * s, cy - 0.5 * s, 0.45 * s)


def _w_photomontage(d, cx, cy, s):
    photo(d, cx - 0.45 * s, cy - 0.3 * s, 0.6 * s)
    photo(d, cx + 0.45 * s, cy + 0.25 * s, 0.6 * s)
    d.rounded_rectangle([cx - 0.1 * s, cy - 0.9 * s, cx + 0.9 * s,
                         cy - 0.1 * s], radius=8, outline=GOLD, width=5)
    sun(d, cx + 0.4 * s, cy - 0.65 * s, 0.2 * s)


def _w_photoperiod(d, cx, cy, s):
    d.line([(cx - 1.25 * s, cy + 0.7 * s), (cx + 1.25 * s, cy + 0.7 * s)],
           fill=WHITE, width=7)
    d.arc([cx - 1.0 * s, cy - 0.3 * s, cx + 1.0 * s, cy + 1.7 * s],
          start=180, end=360, fill=GOLD, width=7)
    sun(d, cx, cy - 0.55 * s, 0.3 * s)
    clock(d, cx + 0.95 * s, cy - 0.75 * s, 0.3 * s)


def _w_photoreceptor(d, cx, cy, s):
    eye(d, cx, cy + 0.15 * s, 0.9 * s)
    for k in range(5):
        a = math.pi * (1.15 + 0.2 * k)
        x0 = cx + 0.85 * s * math.cos(a)
        y0 = cy + 0.15 * s + 0.85 * s * math.sin(a)
        x1 = cx + 1.15 * s * math.cos(a)
        y1 = cy + 0.15 * s + 1.15 * s * math.sin(a)
        d.line([(x0, y0), (x1, y1)], fill=GOLD, width=6)


def _w_photosphere(d, cx, cy, s):
    sun(d, cx, cy - 0.25 * s, 0.75 * s)
    globe(d, cx, cy + 0.95 * s, 0.35 * s)


def _w_photosynthesis(d, cx, cy, s):
    sun(d, cx - 0.75 * s, cy - 0.7 * s, 0.35 * s)
    sprout(d, cx + 0.1 * s, cy + 0.35 * s, 0.8 * s)
    arrow_up(d, cx + 0.9 * s, cy + 0.8 * s, cy + 0.1 * s, SKY, w=7)
    drop(d, cx - 0.85 * s, cy + 0.6 * s, 0.3 * s)


def _w_phototropism(d, cx, cy, s):
    sun(d, cx + 0.9 * s, cy - 0.75 * s, 0.32 * s)
    pts = []
    for k in range(21):
        t = k / 20
        x = cx - 0.5 * s + t * 0.9 * s + 0.25 * s * t * t
        y = cy + 0.9 * s - t * 1.5 * s
        pts.append((x, y))
    d.line(pts, fill=GREEN, width=8, joint='curve')
    d.ellipse([cx + 0.15 * s, cy - 0.75 * s, cx + 0.75 * s, cy - 0.35 * s],
              fill=GREEN)
    d.ellipse([cx + 0.35 * s, cy - 0.95 * s, cx + 0.95 * s, cy - 0.55 * s],
              fill=GREEN)


def _w_photovoltaic(d, cx, cy, s):
    _panel(d, cx - 0.2 * s, cy + 0.3 * s, 0.95 * s)
    sun(d, cx + 0.8 * s, cy - 0.8 * s, 0.3 * s)
    _bolt(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_pre2plus_poly(d, cx, cy, s):
    """poly- 'many': three figures + three gold dots."""
    fig3(d, cx, cy + 0.2 * s, 0.75 * s)
    for (dx, dy) in ((-0.9, -0.8), (0.0, -0.95), (0.9, -0.8)):
        d.ellipse([cx + (dx - 0.12) * s, cy + (dy - 0.12) * s,
                   cx + (dx + 0.12) * s, cy + (dy + 0.12) * s], fill=GOLD)


def _p_prefix_pre2plus_sur(d, cx, cy, s):
    """sur- 'on / over': a gold arrow leaping over a wall."""
    d.rectangle([cx - 1.1 * s, cy + 0.3 * s, cx + 1.1 * s, cy + 0.95 * s],
                fill=WHITE)
    d.line([(cx - 1.1 * s, cy + 0.3 * s), (cx + 1.1 * s, cy + 0.3 * s)],
           fill=GOLD, width=6)
    d.arc([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.9 * s],
          start=180, end=360, fill=GOLD, width=8)
    d.polygon([(cx + 0.9 * s, cy - 0.1 * s), (cx + 0.9 * s, cy + 0.25 * s),
               (cx + 1.15 * s, cy + 0.05 * s)], fill=GOLD)


def _p_prefix_pre2plus_ultra(d, cx, cy, s):
    """ultra- 'beyond / extreme': a gold arrow bursting past a limit."""
    d.line([(cx - 1.2 * s, cy + 0.1 * s), (cx + 1.2 * s, cy + 0.1 * s)],
           fill=WHITE, width=8)
    arrow_up(d, cx, cy + 0.9 * s, cy - 1.1 * s, GOLD, w=10)
    _bolt(d, cx + 0.85 * s, cy + 0.6 * s, 0.4 * s)


def _p_prefix_pre2plus_photo(d, cx, cy, s):
    """photo- 'light': a shining sun."""
    sun(d, cx, cy, 0.8 * s)
    d.ellipse([cx - 0.3 * s, cy - 0.3 * s, cx + 0.3 * s, cy + 0.3 * s],
              fill=WHITE)


# ------------------------------------------------------------------ registry
PICTOS = {
    # poly- (22)
    'polygon': _w_polygon, 'polyester': _w_polyester,
    'polytechnic': _w_polytechnic, 'polyamide': _w_polyamide,
    'polycarbonate': _w_polycarbonate, 'polychromatic': _w_polychromatic,
    'polyclinic': _w_polyclinic, 'polyculture': _w_polyculture,
    'polyethylene': _w_polyethylene, 'polygamy': _w_polygamy,
    'polyglot': _w_polyglot, 'polygraph': _w_polygraph,
    'polyhedron': _w_polyhedron, 'polymath': _w_polymath,
    'polymer': _w_polymer, 'polynomial': _w_polynomial,
    'polyphony': _w_polyphony, 'polystyrene': _w_polystyrene,
    'polysyllable': _w_polysyllable, 'polytheism': _w_polytheism,
    'polyunsaturated': _w_polyunsaturated, 'polyvinyl': _w_polyvinyl,
    # sur- (15)
    'surface': _w_surface, 'survive': _w_survive, 'surpass': _w_surpass,
    'surcharge': _w_surcharge, 'surcoat': _w_surcoat,
    'surfeit': _w_surfeit, 'surmount': _w_surmount,
    'surname': _w_surname, 'surplus': _w_surplus,
    'surprint': _w_surprint, 'surreal': _w_surreal,
    'surround': _w_surround, 'surtax': _w_surtax,
    'survey': _w_survey, 'survivor': _w_survivor,
    # ultra- (21)
    'ultraviolet': _w_ultraviolet, 'ultrasonic': _w_ultrasonic,
    'ultramodern': _w_ultramodern, 'ultraclean': _w_ultraclean,
    'ultracold': _w_ultracold, 'ultraconservative': _w_ultraconservative,
    'ultrafast': _w_ultrafast, 'ultrahigh': _w_ultrahigh,
    'ultralight': _w_ultralight, 'ultralow': _w_ultralow,
    'ultramarathon': _w_ultramarathon, 'ultramarine': _w_ultramarine,
    'ultranationalism': _w_ultranationalism, 'ultrapure': _w_ultrapure,
    'ultrarich': _w_ultrarich, 'ultrasensitive': _w_ultrasensitive,
    'ultrashort': _w_ultrashort, 'ultrasoft': _w_ultrasoft,
    'ultrasound': _w_ultrasound, 'ultrathin': _w_ultrathin,
    'ultrawide': _w_ultrawide,
    # photo- (21)
    'photography': _w_photography, 'photocopy': _w_photocopy,
    'photocathode': _w_photocathode, 'photochemical': _w_photochemical,
    'photodiode': _w_photodiode, 'photoelectric': _w_photoelectric,
    'photogenic': _w_photogenic, 'photograph': _w_photograph,
    'photographer': _w_photographer, 'photographic': _w_photographic,
    'photolithography': _w_photolithography,
    'photoluminescence': _w_photoluminescence, 'photometer': _w_photometer,
    'photomicrograph': _w_photomicrograph, 'photomontage': _w_photomontage,
    'photoperiod': _w_photoperiod, 'photoreceptor': _w_photoreceptor,
    'photosphere': _w_photosphere, 'photosynthesis': _w_photosynthesis,
    'phototropism': _w_phototropism, 'photovoltaic': _w_photovoltaic,
    # prefix thumbnails (4)
    'prefix-pre2plus-poly': _p_prefix_pre2plus_poly,
    'prefix-pre2plus-sur': _p_prefix_pre2plus_sur,
    'prefix-pre2plus-ultra': _p_prefix_pre2plus_ultra,
    'prefix-pre2plus-photo': _p_prefix_pre2plus_photo,
}
