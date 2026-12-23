#!/usr/bin/env python3
"""Pictograms for Pictorary v1.8.0 — Batch 4 Run 2 prefixes syn-, auto-,
hemi-, demi-, vice-, hind-, step- (Group B: 87 words + 7 thumbnails).

Style: same flat pictogram style as picto_v16 (navy + gold/white/sky/
red/green/orange, faceless, no busy background). Reuses picto_v12's
helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
the star() helper is not imported; small gold dots / plus marks are
used as accents instead.

Meanings follow tools/batch4-run2-clean.json (syn- 22, auto- 21,
hemi- 9, demi- 6, vice- 10, hind- 7, step- 12 words) with
tools/batch4-run2-decisions.md applied:
- DROPS respected (not drawn): autonomy-free, demijohn (not demi-),
  sympathize (already in data.json), autowash (no dictionary entry).
- vice- words with spaces use hyphen-joined picto names
  (vice president -> vice-president.png etc.); the headword itself
  keeps its space.
- Note-driven pictures: words marked 「絵にしにくい」 in the clean
  JSON are drawn as symbolic core-meaning pictures (see comments).
  - vice- offices are told apart by props/scene (flag, gavel board,
    ship, school, cap, globe, trophy) plus a gold "2" badge.
  - step- family words are told apart by the figures' combination
    and generation; the step member wears a gold ring.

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
    """Small crown (3 points) above a head at (cx, cy)."""
    d.polygon([(cx - 0.5 * s, cy), (cx - 0.5 * s, cy - 0.45 * s),
               (cx - 0.25 * s, cy - 0.15 * s), (cx, cy - 0.55 * s),
               (cx + 0.25 * s, cy - 0.15 * s), (cx + 0.5 * s, cy - 0.45 * s),
               (cx + 0.5 * s, cy)], fill=color)


def _badge2(d, cx, cy, s, color=GOLD):
    """Gold '2' badge: the second in command (vice-). Number only."""
    d.ellipse([cx - 0.32 * s, cy - 0.32 * s, cx + 0.32 * s, cy + 0.32 * s],
              fill=color)
    txt(d, cx, cy, '2', int(0.5 * s), NAVY)


def _woman(d, cx, cy, s, color=SKY):
    """Faceless woman figure: figure + skirt triangle."""
    figure(d, cx, cy, s, color)
    d.polygon([(cx - 0.32 * s, cy + 0.3 * s), (cx + 0.32 * s, cy + 0.3 * s),
               (cx + 0.55 * s, cy + 0.85 * s),
               (cx - 0.55 * s, cy + 0.85 * s)], fill=color)


def _man(d, cx, cy, s, color=WHITE):
    figure(d, cx, cy, s, color)


def _child(d, cx, cy, s, color=WHITE):
    figure(d, cx, cy, s, color)


def _elder(d, cx, cy, s, color=WHITE):
    """Older figure with a walking cane."""
    figure(d, cx, cy, s, color)
    d.line([(cx + 0.4 * s, cy + 0.1 * s), (cx + 0.55 * s, cy + 0.95 * s)],
           fill=color, width=6)


def _butterfly(d, cx, cy, s, c1=WHITE, c2=SKY):
    """Butterfly: body + 4 wings; c1 upper wings, c2 lower wings."""
    d.ellipse([cx - 0.45 * s, cy - 0.55 * s, cx - 0.05 * s, cy + 0.05 * s],
              fill=c1)
    d.ellipse([cx + 0.05 * s, cy - 0.55 * s, cx + 0.45 * s, cy + 0.05 * s],
              fill=c1)
    d.ellipse([cx - 0.4 * s, cy + 0.05 * s, cx - 0.05 * s, cy + 0.5 * s],
              fill=c2)
    d.ellipse([cx + 0.05 * s, cy + 0.05 * s, cx + 0.4 * s, cy + 0.5 * s],
              fill=c2)
    d.line([(cx, cy - 0.6 * s), (cx, cy + 0.55 * s)], fill=NAVY, width=7)


def _dove(d, cx, cy, s, color=WHITE):
    """Simple dove: body + head + wing + tail (peace symbol)."""
    d.ellipse([cx - 0.55 * s, cy - 0.25 * s, cx + 0.55 * s, cy + 0.35 * s],
              fill=color)
    d.ellipse([cx + 0.3 * s, cy - 0.6 * s, cx + 0.75 * s, cy - 0.15 * s],
              fill=color)
    d.polygon([(cx + 0.7 * s, cy - 0.45 * s), (cx + 0.95 * s, cy - 0.35 * s),
               (cx + 0.7 * s, cy - 0.25 * s)], fill=GOLD)
    d.ellipse([cx - 0.25 * s, cy - 0.2 * s, cx + 0.25 * s, cy + 0.25 * s],
              fill=SKY)
    d.line([(cx - 0.5 * s, cy + 0.1 * s), (cx - 0.95 * s, cy - 0.15 * s)],
           fill=color, width=7)
    d.line([(cx - 0.5 * s, cy + 0.25 * s), (cx - 0.95 * s, cy + 0.25 * s)],
           fill=color, width=7)


def _thermo(d, cx, cy, s, color=RED):
    """Thermometer: tube + bulb, red fill rising."""
    d.rounded_rectangle([cx - 0.18 * s, cy - 0.9 * s, cx + 0.18 * s,
                         cy + 0.5 * s], radius=int(0.18 * s), fill=WHITE)
    d.ellipse([cx - 0.35 * s, cy + 0.3 * s, cx + 0.35 * s, cy + 1.0 * s],
              fill=WHITE)
    d.ellipse([cx - 0.22 * s, cy + 0.43 * s, cx + 0.22 * s, cy + 0.87 * s],
              fill=color)
    d.rectangle([cx - 0.08 * s, cy - 0.1 * s, cx + 0.08 * s, cy + 0.55 * s],
                fill=color)


def _brain(d, cx, cy, s, color=WHITE):
    """Brain: three overlapping lobes + a fold line."""
    d.ellipse([cx - 0.7 * s, cy - 0.45 * s, cx + 0.1 * s, cy + 0.45 * s],
              fill=color)
    d.ellipse([cx - 0.1 * s, cy - 0.55 * s, cx + 0.7 * s, cy + 0.35 * s],
              fill=color)
    d.ellipse([cx - 0.4 * s, cy - 0.1 * s, cx + 0.4 * s, cy + 0.55 * s],
              fill=color)
    d.arc([cx - 0.35 * s, cy - 0.35 * s, cx + 0.35 * s, cy + 0.35 * s],
          start=200, end=340, fill=SKY, width=6)


def _horse(d, cx, cy, s, color=WHITE):
    """Simple horse, side view: body + neck/head + 4 legs + tail."""
    d.ellipse([cx - 0.8 * s, cy - 0.3 * s, cx + 0.6 * s, cy + 0.45 * s],
              fill=color)
    d.polygon([(cx + 0.35 * s, cy - 0.25 * s), (cx + 0.55 * s, cy - 0.95 * s),
               (cx + 0.85 * s, cy - 0.9 * s), (cx + 0.95 * s, cy - 0.55 * s),
               (cx + 0.75 * s, cy - 0.2 * s)], fill=color)
    d.ellipse([cx + 0.7 * s, cy - 1.05 * s, cx + 1.15 * s, cy - 0.6 * s],
              fill=color)
    for dx in (-0.6, -0.2, 0.2, 0.45):
        d.line([(cx + dx * s, cy + 0.35 * s), (cx + dx * s, cy + 0.95 * s)],
               fill=color, width=7)
    d.line([(cx - 0.8 * s, cy - 0.15 * s), (cx - 1.15 * s, cy + 0.35 * s)],
           fill=color, width=7)


def _bug(d, cx, cy, s, color=WHITE):
    """Small bug: body + head + half-hard wings + legs."""
    d.ellipse([cx - 0.45 * s, cy - 0.35 * s, cx + 0.45 * s, cy + 0.75 * s],
              fill=color)
    d.ellipse([cx - 0.22 * s, cy - 0.7 * s, cx + 0.22 * s, cy - 0.3 * s],
              fill=color)
    d.ellipse([cx - 0.45 * s, cy - 0.35 * s, cx - 0.02 * s, cy + 0.2 * s],
              fill=SKY)
    d.ellipse([cx + 0.02 * s, cy - 0.35 * s, cx + 0.45 * s, cy + 0.2 * s],
              fill=GOLD)
    for dy in (-0.1, 0.2, 0.5):
        d.line([(cx - 0.45 * s, cy + dy * s), (cx - 0.85 * s, cy + dy * s)],
               fill=color, width=6)
        d.line([(cx + 0.45 * s, cy + dy * s), (cx + 0.85 * s, cy + dy * s)],
               fill=color, width=6)


def _equals(d, cx, cy, s, color=GOLD, w=8):
    """Equals sign drawn as two lines (no text)."""
    d.line([(cx - 0.5 * s, cy - 0.18 * s), (cx + 0.5 * s, cy - 0.18 * s)],
           fill=color, width=w)
    d.line([(cx - 0.5 * s, cy + 0.18 * s), (cx + 0.5 * s, cy + 0.18 * s)],
           fill=color, width=w)


# ------------------------------------------------------------------ syn- video
def _w_symbol(d, cx, cy, s):
    # a dove = the symbol of peace
    _dove(d, cx - 0.15 * s, cy - 0.05 * s, 0.85 * s)
    sprout(d, cx + 0.85 * s, cy + 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_sympathy(d, cx, cy, s):
    # feel together: one sad, one comforting, a heart between
    figure(d, cx - 0.6 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.6 * s, cy + 0.2 * s, 0.7 * s)
    figure(d, cx + 0.6 * s, cy + 0.2 * s, 0.7 * s, SKY)
    _smile(d, cx + 0.6 * s, cy + 0.2 * s, 0.7 * s)
    heart(d, cx, cy - 0.7 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_system(d, cx, cy, s):
    # parts put together: gear at the centre, boxes linked to it
    gear(d, cx, cy - 0.1 * s, 0.6 * s)
    for dx, dy in ((-0.85, -0.55), (0.85, -0.55), (0.0, 0.75)):
        box(d, cx + dx * s, cy + dy * s, 0.32 * s, SKY)
        d.line([(cx, cy - 0.1 * s), (cx + dx * s, cy + dy * s)],
               fill=GOLD, width=5)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.08 * s, GOLD)


# ------------------------------------------------------------------ syn- added
def _w_synchronize(d, cx, cy, s):
    # two clocks showing the same time, linked both ways
    clock(d, cx - 0.6 * s, cy - 0.1 * s, 0.55 * s)
    clock(d, cx + 0.6 * s, cy - 0.1 * s, 0.55 * s)
    arrow_both(d, cx - 0.45 * s, cx + 0.45 * s, cy + 0.75 * s, GOLD, w=7)
    check(d, cx, cy - 0.9 * s, 0.3 * s)


def _w_synonym(d, cx, cy, s):
    # two words meaning the same: two speech bubbles + equals
    _bubble(d, cx - 0.6 * s, cy - 0.25 * s, 0.5 * s)
    _bubble(d, cx + 0.6 * s, cy - 0.25 * s, 0.5 * s, GOLD)
    _equals(d, cx, cy + 0.6 * s, 0.7 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_syntax(d, cx, cy, s):
    # words put in order: three word-blocks in a row, arrow of order
    for i, dx in enumerate((-0.7, 0.0, 0.7)):
        c = WHITE if i != 1 else GOLD
        d.rectangle([cx + (dx - 0.28) * s, cy - 0.45 * s,
                     cx + (dx + 0.28) * s, cy + 0.15 * s], fill=c)
    arrow_right(d, cx - 1.05 * s, cx + 1.05 * s, cy + 0.65 * s, SKY, w=7)
    check(d, cx + 1.0 * s, cy - 0.8 * s, 0.28 * s)


def _w_synthesis(d, cx, cy, s):
    # put together into one: circle + triangle merge into a new shape
    d.ellipse([cx - 1.1 * s, cy - 0.45 * s, cx - 0.5 * s, cy + 0.15 * s],
              outline=WHITE, width=7)
    d.polygon([(cx - 0.25 * s, cy + 0.15 * s), (cx + 0.05 * s, cy - 0.45 * s),
               (cx + 0.35 * s, cy + 0.15 * s)], outline=SKY, width=7)
    _plus(d, cx + 0.05 * s, cy + 0.6 * s, 0.3 * s, GOLD, w=8)
    arrow_down(d, cx + 0.85 * s, cy - 0.7 * s, cy - 0.1 * s, GOLD, w=7)
    d.ellipse([cx + 0.6 * s, cy + 0.15 * s, cx + 1.1 * s, cy + 0.65 * s],
              fill=ORANGE)
    d.polygon([(cx + 0.6 * s, cy + 0.65 * s), (cx + 0.85 * s, cy + 0.3 * s),
               (cx + 1.1 * s, cy + 0.65 * s)], fill=ORANGE)


def _w_synthetic(d, cx, cy, s):
    # made by combining: flask pouring into a jacket (man-made cloth)
    bottle(d, cx - 0.55 * s, cy - 0.35 * s, 0.65 * s, SKY)
    arrow_down(d, cx - 0.55 * s, cy + 0.3 * s, cy + 0.8 * s, GOLD, w=7)
    d.polygon([(cx + 0.15 * s, cy - 0.5 * s), (cx + 0.45 * s, cy - 0.5 * s),
               (cx + 0.45 * s, cy - 0.2 * s), (cx + 1.0 * s, cy + 0.1 * s),
               (cx + 0.85 * s, cy + 0.85 * s), (cx + 0.3 * s, cy + 0.85 * s),
               (cx + 0.3 * s, cy + 0.3 * s), (cx, cy + 0.3 * s),
               (cx, cy + 0.85 * s), (cx - 0.15 * s, cy + 0.85 * s)],
              fill=WHITE)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_syndicate(d, cx, cy, s):
    # companies joined together: three buildings linked + coin
    buildings(d, cx - 0.55 * s, cy + 0.1 * s, 0.6 * s)
    buildings(d, cx + 0.55 * s, cy + 0.1 * s, 0.6 * s, SKY)
    d.line([(cx - 0.55 * s, cy - 0.55 * s), (cx + 0.55 * s, cy - 0.55 * s)],
           fill=GOLD, width=7)
    coin(d, cx, cy - 0.85 * s, 0.3 * s)
    check(d, cx + 1.0 * s, cy + 0.7 * s, 0.28 * s)


def _w_synergy(d, cx, cy, s):
    # powers joined: two figures + plus, a bigger bolt rises
    figure(d, cx - 0.65 * s, cy + 0.35 * s, 0.6 * s, WHITE)
    figure(d, cx + 0.05 * s, cy + 0.35 * s, 0.6 * s, SKY)
    _plus(d, cx - 0.3 * s, cy - 0.45 * s, 0.35 * s, GOLD, w=9)
    _bolt(d, cx + 0.75 * s, cy - 0.3 * s, 0.6 * s, GOLD)
    arrow_up(d, cx + 0.75 * s, cy + 0.5 * s, cy - 0.75 * s, GOLD, w=7)
    _dot(d, cx - 1.05 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_synagogue(d, cx, cy, s):
    # a house of gathering: building with a dome and arched door
    d.rectangle([cx - 0.85 * s, cy - 0.1 * s, cx + 0.85 * s, cy + 0.9 * s],
                fill=WHITE)
    d.pieslice([cx - 0.55 * s, cy - 0.75 * s, cx + 0.55 * s, cy + 0.35 * s],
               180, 360, fill=GOLD)
    d.pieslice([cx - 0.3 * s, cy + 0.15 * s, cx + 0.3 * s, cy + 0.9 * s],
               180, 360, fill=NAVY)
    d.rectangle([cx - 0.3 * s, cy + 0.5 * s, cx + 0.3 * s, cy + 0.9 * s],
                fill=NAVY)
    for dx in (-0.6, 0.6):
        d.rectangle([cx + (dx - 0.1) * s, cy + 0.1 * s,
                     cx + (dx + 0.1) * s, cy + 0.5 * s], fill=SKY)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, GOLD)


def _w_symphony(d, cx, cy, s):
    # sounds joined: conductor + notes
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.3 * s, 0.75 * s)
    d.line([(cx + 0.05 * s, cy - 0.1 * s), (cx + 0.55 * s, cy - 0.55 * s)],
           fill=GOLD, width=7)
    music_note(d, cx + 0.7 * s, cy - 0.55 * s, 0.5 * s)
    music_note(d, cx + 0.85 * s, cy + 0.45 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_symmetry(d, cx, cy, s):
    # balanced halves: a butterfly split by a gold centre line
    _butterfly(d, cx, cy + 0.05 * s, 1.0 * s, WHITE, SKY)
    d.line([(cx, cy - 0.85 * s), (cx, cy + 0.85 * s)], fill=GOLD, width=6)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.08 * s, GOLD)
    _dot(d, cx + 1.05 * s, cy - 0.85 * s, 0.08 * s, GOLD)


def _w_symposium(d, cx, cy, s):
    # a discussion meeting: three speakers at a table, bubbles above
    figure(d, cx - 0.7 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    figure(d, cx, cy + 0.25 * s, 0.65 * s, GOLD)
    figure(d, cx + 0.7 * s, cy + 0.35 * s, 0.55 * s, SKY)
    d.line([(cx - 1.1 * s, cy + 0.85 * s), (cx + 1.1 * s, cy + 0.85 * s)],
           fill=WHITE, width=8)
    _bubble(d, cx - 0.6 * s, cy - 0.7 * s, 0.35 * s)
    _bubble(d, cx + 0.6 * s, cy - 0.7 * s, 0.35 * s, GOLD)
    _dot(d, cx, cy - 0.95 * s, 0.08 * s, SKY)


def _w_symptom(d, cx, cy, s):
    # a sign of illness: feverish figure + thermometer + sweat drop
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _frown(d, cx - 0.35 * s, cy + 0.25 * s, 0.75 * s)
    _thermo(d, cx + 0.65 * s, cy - 0.15 * s, 0.55 * s)
    drop(d, cx + 0.95 * s, cy + 0.7 * s, 0.2 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_symbiosis(d, cx, cy, s):
    # living together: clownfish in the anemone
    fish(d, cx - 0.2 * s, cy - 0.15 * s, 0.7 * s, ORANGE)
    for dx, dy in ((-0.7, 0.6), (-0.3, 0.75), (0.1, 0.65), (0.5, 0.75),
                   (0.85, 0.6)):
        d.line([(cx + dx * s, cy + dy * s), (cx + dx * s, cy + (dy + 0.25) * s)],
               fill=GREEN, width=7)
    waves(d, cx, cy + 0.95 * s, 0.8 * s, SKY, 2, 6)
    heart(d, cx + 0.9 * s, cy - 0.75 * s, 0.25 * s, RED)


def _w_symmetrical(d, cx, cy, s):
    # balanced on both sides: two mirrored triangles + centre line
    d.polygon([(cx - 0.9 * s, cy + 0.5 * s), (cx - 0.9 * s, cy - 0.5 * s),
               (cx - 0.15 * s, cy)], fill=WHITE)
    d.polygon([(cx + 0.9 * s, cy + 0.5 * s), (cx + 0.9 * s, cy - 0.5 * s),
               (cx + 0.15 * s, cy)], fill=SKY)
    d.line([(cx, cy - 0.85 * s), (cx, cy + 0.85 * s)], fill=GOLD, width=6)
    check(d, cx + 0.95 * s, cy - 0.8 * s, 0.28 * s)


def _w_synapse(d, cx, cy, s):
    # the join between nerves: two cells, a spark crossing the gap
    d.ellipse([cx - 1.05 * s, cy - 0.5 * s, cx - 0.35 * s, cy + 0.2 * s],
              fill=WHITE)
    d.ellipse([cx + 0.35 * s, cy - 0.2 * s, cx + 1.05 * s, cy + 0.5 * s],
              fill=SKY)
    d.line([(cx - 1.05 * s, cy - 0.15 * s), (cx - 1.35 * s, cy - 0.4 * s)],
           fill=WHITE, width=6)
    d.line([(cx + 1.05 * s, cy + 0.15 * s), (cx + 1.35 * s, cy + 0.4 * s)],
           fill=SKY, width=6)
    _bolt(d, cx, cy - 0.15 * s, 0.5 * s, GOLD)
    _dot(d, cx - 0.7 * s, cy - 0.85 * s, 0.08 * s, GOLD)
    _dot(d, cx + 0.7 * s, cy + 0.85 * s, 0.08 * s, SKY)


def _w_sync(d, cx, cy, s):
    # phone and laptop in step: two devices + two-way arrow + check
    phone(d, cx - 0.6 * s, cy - 0.1 * s, 0.65 * s)
    tv(d, cx + 0.6 * s, cy - 0.1 * s, 0.65 * s)
    arrow_both(d, cx - 0.35 * s, cx + 0.35 * s, cy + 0.7 * s, GOLD, w=7)
    check(d, cx + 0.95 * s, cy - 0.85 * s, 0.28 * s)


def _w_syndrome(d, cx, cy, s):
    # a group of symptoms together: chart + fever, sweat, pain
    clipboard(d, cx - 0.35 * s, cy - 0.05 * s, 0.8 * s)
    _thermo(d, cx + 0.7 * s, cy - 0.5 * s, 0.4 * s)
    drop(d, cx + 0.75 * s, cy + 0.35 * s, 0.25 * s, SKY)
    flame(d, cx + 0.7 * s, cy + 0.8 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_synonymous(d, cx, cy, s):
    # same in meaning: two name-cards + equals + check
    doc(d, cx - 0.55 * s, cy - 0.15 * s, 0.55 * s)
    doc(d, cx + 0.55 * s, cy - 0.15 * s, 0.55 * s, SKY)
    _equals(d, cx, cy + 0.65 * s, 0.6 * s)
    check(d, cx + 1.0 * s, cy - 0.8 * s, 0.28 * s)


def _w_synchro(d, cx, cy, s):
    # swimming in time: two swimmers moving as one above the waves
    figure(d, cx - 0.55 * s, cy - 0.1 * s, 0.6 * s, WHITE)
    _arms_up(d, cx - 0.55 * s, cy - 0.1 * s, 0.6 * s)
    figure(d, cx + 0.55 * s, cy - 0.1 * s, 0.6 * s, SKY)
    _arms_up(d, cx + 0.55 * s, cy - 0.1 * s, 0.6 * s, SKY)
    waves(d, cx, cy + 0.75 * s, 0.9 * s, SKY, 3, 7)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ auto- video
def _w_automatic(d, cx, cy, s):
    # doors that open by themselves: sliding doors + gear
    d.rectangle([cx - 1.0 * s, cy - 0.9 * s, cx + 1.0 * s, cy + 0.9 * s],
                outline=WHITE, width=8)
    d.rectangle([cx - 0.95 * s, cy - 0.8 * s, cx - 0.15 * s, cy + 0.8 * s],
                fill=SKY)
    d.rectangle([cx + 0.15 * s, cy - 0.8 * s, cx + 0.95 * s, cy + 0.8 * s],
                fill=SKY)
    arrow_left(d, cx - 0.15 * s, cx - 0.85 * s, cy - 0.95 * s, GOLD, w=6)
    arrow_right(d, cx + 0.15 * s, cx + 0.85 * s, cy - 0.95 * s, GOLD, w=6)
    gear(d, cx, cy + 0.55 * s, 0.3 * s, GOLD)


def _w_automobile(d, cx, cy, s):
    # a car that moves by itself
    car(d, cx, cy + 0.1 * s, 0.95 * s, WHITE)
    wind_lines(d, cx - 1.2 * s, cy - 0.4 * s, 0.4 * s, direction=-1,
               color=SKY)
    _dot(d, cx + 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_autograph(d, cx, cy, s):
    # writing one's own name: pen + a signature squiggle
    pencil(d, cx + 0.7 * s, cy - 0.5 * s, 0.6 * s)
    d.line([(cx - 1.05 * s, cy + 0.4 * s), (cx - 0.5 * s, cy - 0.1 * s),
            (cx - 0.1 * s, cy + 0.5 * s), (cx + 0.4 * s, cy - 0.2 * s),
            (cx + 0.9 * s, cy + 0.4 * s)], fill=GOLD, width=8, joint='curve')
    d.line([(cx - 1.05 * s, cy + 0.75 * s), (cx + 0.9 * s, cy + 0.75 * s)],
           fill=WHITE, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ auto- added
def _w_autobiography(d, cx, cy, s):
    # one's own life written: a book + its author + pen
    book(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s)
    figure(d, cx + 0.65 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _smile(d, cx + 0.65 * s, cy + 0.25 * s, 0.6 * s)
    pencil(d, cx + 0.85 * s, cy - 0.75 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_autopilot(d, cx, cy, s):
    # the plane flies itself: plane + gear + check
    plane(d, cx - 0.2 * s, cy - 0.2 * s, 0.85 * s)
    gear(d, cx + 0.8 * s, cy + 0.5 * s, 0.45 * s, GOLD)
    check(d, cx + 0.85 * s, cy - 0.8 * s, 0.3 * s)
    road_h(d, cx, cy + 0.85 * s, 0.9 * s)


def _w_automate(d, cx, cy, s):
    # make it run by itself: factory + gear + moving line
    buildings(d, cx - 0.4 * s, cy + 0.1 * s, 0.7 * s)
    gear(d, cx + 0.65 * s, cy - 0.45 * s, 0.5 * s, GOLD)
    arrow_right(d, cx - 1.05 * s, cx + 1.05 * s, cy + 0.85 * s, SKY, w=7)
    box(d, cx + 0.1 * s, cy + 0.55 * s, 0.3 * s, SKY)


def _w_automation(d, cx, cy, s):
    # the self-running system: big gear + boxes on a line
    gear(d, cx - 0.3 * s, cy - 0.15 * s, 0.7 * s)
    box(d, cx + 0.75 * s, cy + 0.5 * s, 0.4 * s, SKY)
    box(d, cx + 0.85 * s, cy - 0.55 * s, 0.32 * s, WHITE)
    arrow_right(d, cx - 1.05 * s, cx + 1.05 * s, cy + 0.85 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_autonomous(d, cx, cy, s):
    # ruling itself: a land with its own flag and shield
    globe(d, cx - 0.25 * s, cy + 0.1 * s, 0.7 * s)
    flag(d, cx + 0.75 * s, cy - 0.45 * s, 0.55 * s, GOLD)
    shield(d, cx + 0.75 * s, cy + 0.6 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_autonomy(d, cx, cy, s):
    # self-rule, decided alone: flag + shield + a decided document
    flag(d, cx - 0.5 * s, cy - 0.3 * s, 0.65 * s, GOLD)
    shield(d, cx + 0.55 * s, cy - 0.35 * s, 0.55 * s, SKY)
    doc(d, cx - 0.1 * s, cy + 0.55 * s, 0.5 * s)
    check(d, cx + 0.85 * s, cy + 0.65 * s, 0.3 * s)


def _w_autofocus(d, cx, cy, s):
    # the camera finds focus itself: camera + target rings
    photo(d, cx - 0.25 * s, cy - 0.05 * s, 0.8 * s)
    target(d, cx + 0.75 * s, cy - 0.55 * s, 0.45 * s)
    check(d, cx + 0.85 * s, cy + 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_autosave(d, cx, cy, s):
    # saved by itself: document dropping into a box, checked
    doc(d, cx - 0.25 * s, cy - 0.35 * s, 0.7 * s)
    arrow_down(d, cx - 0.25 * s, cy + 0.35 * s, cy + 0.75 * s, GOLD, w=7)
    box(d, cx + 0.65 * s, cy + 0.6 * s, 0.45 * s, SKY)
    check(d, cx + 0.9 * s, cy - 0.8 * s, 0.3 * s)


def _w_autopsy(d, cx, cy, s):
    # seen with one's own eyes: eye + magnifier + report
    eye(d, cx - 0.35 * s, cy - 0.25 * s, 0.7 * s)
    mag(d, cx + 0.55 * s, cy - 0.45 * s, 0.55 * s)
    clipboard(d, cx + 0.55 * s, cy + 0.55 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_autorickshaw(d, cx, cy, s):
    # a self-moving rickshaw: three-wheeled taxi with a canopy
    d.polygon([(cx - 0.85 * s, cy - 0.35 * s), (cx - 0.55 * s, cy - 0.9 * s),
               (cx + 0.55 * s, cy - 0.9 * s), (cx + 0.85 * s, cy - 0.35 * s)],
              fill=GOLD)
    d.rectangle([cx - 0.85 * s, cy - 0.35 * s, cx + 0.85 * s, cy + 0.45 * s],
                fill=WHITE)
    d.rectangle([cx - 0.6 * s, cy - 0.15 * s, cx + 0.6 * s, cy + 0.2 * s],
                fill=NAVY)
    wheel(d, cx - 0.5 * s, cy + 0.6 * s, 0.28 * s)
    wheel(d, cx + 0.5 * s, cy + 0.6 * s, 0.28 * s)
    wheel(d, cx, cy + 0.75 * s, 0.22 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_autotroph(d, cx, cy, s):
    # makes its own food: a plant under the sun
    sprout(d, cx - 0.2 * s, cy + 0.35 * s, 0.85 * s)
    sun(d, cx + 0.8 * s, cy - 0.7 * s, 0.4 * s)
    drop(d, cx - 0.9 * s, cy - 0.6 * s, 0.25 * s, SKY)
    arrow_down(d, cx + 0.8 * s, cy - 0.2 * s, cy + 0.35 * s, GOLD, w=6)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GREEN, width=6)


def _w_autoimmune(d, cx, cy, s):
    # the body's own defence turned on itself: shield + figure + return
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    shield(d, cx + 0.6 * s, cy - 0.25 * s, 0.6 * s, SKY)
    arrow_left(d, cx + 0.95 * s, cx + 0.15 * s, cy + 0.7 * s, RED, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_autoreply(d, cx, cy, s):
    # the reply sends itself: envelope + a return arrow
    envelope(d, cx - 0.15 * s, cy - 0.05 * s, 0.8 * s)
    arrow_both(d, cx - 0.9 * s, cx + 0.9 * s, cy - 0.85 * s, GOLD, w=7)
    check(d, cx + 0.95 * s, cy + 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy + 0.8 * s, 0.09 * s, SKY)


def _w_autostart(d, cx, cy, s):
    # starts by itself: power button + up arrow
    ring(d, cx, cy - 0.1 * s, 0.75 * s, GOLD, 9)
    d.line([(cx, cy - 0.85 * s), (cx, cy - 0.25 * s)], fill=GOLD, width=9)
    arrow_up(d, cx + 0.9 * s, cy + 0.8 * s, cy - 0.6 * s, SKY, w=7)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_autocorrect(d, cx, cy, s):
    # fixed by itself: a document with a wrong line struck, then a check
    doc(d, cx - 0.25 * s, cy - 0.05 * s, 0.8 * s)
    d.line([(cx - 0.6 * s, cy + 0.1 * s), (cx + 0.1 * s, cy + 0.1 * s)],
           fill=RED, width=7)
    check(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s)
    pencil(d, cx + 0.8 * s, cy + 0.55 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_autodial(d, cx, cy, s):
    # the phone dials by itself: handset + a circling arrow
    phone(d, cx - 0.25 * s, cy - 0.05 * s, 0.8 * s)
    d.arc([cx + 0.35 * s, cy - 0.95 * s, cx + 1.15 * s, cy - 0.15 * s],
          start=300, end=120, fill=GOLD, width=7)
    d.polygon([(cx + 1.05 * s, cy - 0.95 * s), (cx + 1.25 * s, cy - 0.65 * s),
               (cx + 0.9 * s, cy - 0.65 * s)], fill=GOLD)
    dots(d, cx + 0.75 * s, cy + 0.6 * s, 0.25 * s, 3, SKY)


def _w_autostop(d, cx, cy, s):
    # stops by itself: machine + a red stop octagon
    gear(d, cx - 0.4 * s, cy - 0.1 * s, 0.65 * s)
    pts = []
    for k in range(8):
        a = math.pi / 8 + k * math.pi / 4
        pts.append((cx + 0.75 * s + 0.42 * s * math.cos(a),
                    cy - 0.35 * s + 0.42 * s * math.sin(a)))
    d.polygon(pts, fill=RED)
    d.line([(cx + 0.5 * s, cy - 0.35 * s), (cx + 1.0 * s, cy - 0.35 * s)],
           fill=WHITE, width=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_autovaccine(d, cx, cy, s):
    # a vaccine made from one's own body: syringe + drop + shield
    d.rectangle([cx - 0.7 * s, cy - 0.55 * s, cx + 0.1 * s, cy + 0.05 * s],
                fill=WHITE)
    d.polygon([(cx + 0.1 * s, cy - 0.55 * s), (cx + 0.45 * s, cy - 0.25 * s),
               (cx + 0.1 * s, cy + 0.05 * s)], fill=SKY)
    d.line([(cx + 0.45 * s, cy - 0.25 * s), (cx + 1.05 * s, cy - 0.25 * s)],
           fill=WHITE, width=6)
    drop(d, cx + 0.95 * s, cy + 0.35 * s, 0.28 * s, SKY)
    shield(d, cx - 0.55 * s, cy + 0.65 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ hemi- video
def _w_hemisphere(d, cx, cy, s):
    # half a ball: a globe split by a gold line, one half gold
    globe(d, cx, cy, 0.85 * s)
    d.pieslice([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
               270, 90, fill=GOLD)
    d.line([(cx, cy - 0.85 * s), (cx, cy + 0.85 * s)], fill=WHITE, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hemicircle(d, cx, cy, s):
    # half a circle: a gold half-disc on a flat base line
    half_disc(d, cx, cy + 0.15 * s, 0.9 * s, GOLD)
    d.line([(cx - 1.0 * s, cy + 0.15 * s), (cx + 1.0 * s, cy + 0.15 * s)],
           fill=WHITE, width=8)
    ruler(d, cx, cy + 0.75 * s, 0.7 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ hemi- added
def _w_hemistich(d, cx, cy, s):
    # half a line of verse: a poem sheet, one line split in two
    doc(d, cx - 0.15 * s, cy - 0.05 * s, 0.85 * s)
    d.line([(cx - 0.65 * s, cy + 0.15 * s), (cx - 0.15 * s, cy + 0.15 * s)],
           fill=GOLD, width=7)
    d.line([(cx + 0.05 * s, cy + 0.15 * s), (cx + 0.55 * s, cy + 0.15 * s)],
           fill=GOLD, width=7)
    d.line([(cx - 0.1 * s, cy - 0.05 * s), (cx - 0.1 * s, cy + 0.35 * s)],
           fill=RED, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hemitrope(d, cx, cy, s):
    # a twinned crystal: two half-turned crystals sharing one edge
    d.polygon([(cx - 0.9 * s, cy + 0.6 * s), (cx - 0.9 * s, cy - 0.2 * s),
               (cx - 0.45 * s, cy - 0.85 * s), (cx, cy - 0.2 * s),
               (cx, cy + 0.6 * s)], fill=WHITE)
    d.polygon([(cx, cy + 0.6 * s), (cx, cy - 0.2 * s),
               (cx + 0.45 * s, cy - 0.85 * s), (cx + 0.9 * s, cy - 0.2 * s),
               (cx + 0.9 * s, cy + 0.6 * s)], fill=SKY)
    d.line([(cx, cy - 0.85 * s), (cx, cy + 0.6 * s)], fill=GOLD, width=6)
    _dot(d, cx, cy - 1.0 * s, 0.08 * s, GOLD)


def _w_hemiplegia(d, cx, cy, s):
    # paralysis of one half: a figure split by a gold line, one side weak
    figure(d, cx, cy + 0.15 * s, 0.85 * s, WHITE)
    _frown(d, cx, cy + 0.15 * s, 0.85 * s)
    d.line([(cx, cy - 0.75 * s), (cx, cy + 0.95 * s)], fill=GOLD, width=6)
    d.line([(cx - 0.28 * s, cy + 0.05 * s), (cx - 0.6 * s, cy + 0.6 * s)],
           fill=SKY, width=9)
    redx(d, cx - 0.75 * s, cy + 0.55 * s, 0.28 * s, RED, 9)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_hemiptera(d, cx, cy, s):
    # a true bug: half-hard wings (one sky, one gold)
    _bug(d, cx, cy + 0.05 * s, 0.95 * s)
    sprout(d, cx - 0.95 * s, cy + 0.7 * s, 0.35 * s)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hemimetabolous(d, cx, cy, s):
    # half-change growth: egg -> small nymph -> adult, arrows between
    d.ellipse([cx - 1.05 * s, cy - 0.15 * s, cx - 0.65 * s, cy + 0.25 * s],
              fill=WHITE)
    _bug(d, cx - 0.15 * s, cy + 0.05 * s, 0.45 * s, SKY)
    _bug(d, cx + 0.6 * s, cy + 0.05 * s, 0.7 * s, WHITE)
    arrow_right(d, cx - 0.6 * s, cx - 0.35 * s, cy - 0.55 * s, GOLD, w=6)
    arrow_right(d, cx + 0.15 * s, cx + 0.4 * s, cy - 0.55 * s, GOLD, w=6)
    _dot(d, cx + 1.05 * s, cy - 0.85 * s, 0.08 * s, SKY)


def _w_hemisection(d, cx, cy, s):
    # cut in half: a disc split, one half slid aside
    half_disc(d, cx - 0.45 * s, cy, 0.7 * s, WHITE)
    d.pieslice([cx - 0.15 * s, cy - 0.7 * s, cx + 1.25 * s, cy + 0.7 * s],
               270, 90, fill=SKY)
    d.line([(cx + 0.55 * s, cy - 0.85 * s), (cx + 0.55 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)
    d.line([(cx - 0.9 * s, cy + 0.9 * s), (cx + 1.0 * s, cy + 0.9 * s)],
           fill=WHITE, width=6)


def _w_hemicellulose(d, cx, cy, s):
    # in the plant cell wall: a cell with a double wall + a sprout
    d.rounded_rectangle([cx - 0.85 * s, cy - 0.7 * s, cx + 0.85 * s,
                         cy + 0.7 * s], radius=int(0.25 * s), outline=WHITE,
                        width=8)
    d.rounded_rectangle([cx - 0.65 * s, cy - 0.5 * s, cx + 0.65 * s,
                         cy + 0.5 * s], radius=int(0.2 * s), outline=GOLD,
                        width=6)
    d.ellipse([cx - 0.25 * s, cy - 0.25 * s, cx + 0.25 * s, cy + 0.25 * s],
              fill=SKY)
    sprout(d, cx + 0.9 * s, cy + 0.65 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ demi- video
def _w_demigod(d, cx, cy, s):
    # half god, half human: a hero with a gold halo and a bolt
    figure(d, cx, cy + 0.25 * s, 0.8 * s, WHITE)
    _smile(d, cx, cy + 0.25 * s, 0.8 * s)
    ring(d, cx, cy - 0.75 * s, 0.35 * s, GOLD, 7)
    _bolt(d, cx + 0.85 * s, cy - 0.3 * s, 0.45 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_demitasse(d, cx, cy, s):
    # a half-size cup: a small cup on a saucer, steam rising
    cup(d, cx, cy + 0.1 * s, 0.65 * s, WHITE)
    d.ellipse([cx - 0.75 * s, cy + 0.75 * s, cx + 0.75 * s, cy + 0.9 * s],
              fill=GOLD)
    d.line([(cx - 0.2 * s, cy - 0.75 * s), (cx - 0.3 * s, cy - 1.0 * s)],
           fill=SKY, width=6)
    d.line([(cx + 0.2 * s, cy - 0.75 * s), (cx + 0.3 * s, cy - 1.0 * s)],
           fill=SKY, width=6)
    _dot(d, cx + 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ demi- added
def _w_demilune(d, cx, cy, s):
    # a half moon: a crescent moon in an arched window
    d.rectangle([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
                outline=WHITE, width=8)
    moon(d, cx, cy - 0.05 * s, 0.55 * s)
    d.line([(cx, cy - 0.85 * s), (cx, cy + 0.85 * s)], fill=WHITE, width=6)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.08 * s, GOLD)


def _w_demimonde(d, cx, cy, s):
    # the half-world behind society: a grand hall, half in shadow
    d.rectangle([cx - 0.9 * s, cy - 0.5 * s, cx + 0.9 * s, cy + 0.85 * s],
                fill=WHITE)
    d.rectangle([cx, cy - 0.5 * s, cx + 0.9 * s, cy + 0.85 * s], fill=NAVY)
    d.rectangle([cx, cy - 0.5 * s, cx + 0.9 * s, cy + 0.85 * s],
                outline=WHITE, width=6)
    for dx in (-0.6, -0.2, 0.2, 0.6):
        d.line([(cx + dx * s, cy - 0.5 * s), (cx + dx * s, cy + 0.85 * s)],
               fill=GOLD, width=5)
    _woman(d, cx - 0.45 * s, cy - 0.55 * s, 0.45 * s, SKY)
    music_note(d, cx + 0.55 * s, cy - 0.75 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.9 * s, 0.08 * s, GOLD)


def _w_demirep(d, cx, cy, s):
    # only half a reputation left: a figure with a half-gold badge
    _woman(d, cx - 0.15 * s, cy + 0.25 * s, 0.8 * s, SKY)
    _frown(d, cx - 0.15 * s, cy + 0.25 * s, 0.8 * s)
    d.ellipse([cx + 0.55 * s, cy - 0.85 * s, cx + 1.15 * s, cy - 0.25 * s],
              outline=GOLD, width=7)
    d.pieslice([cx + 0.55 * s, cy - 0.85 * s, cx + 1.15 * s, cy - 0.25 * s],
               270, 90, fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_demisemiquaver(d, cx, cy, s):
    # a thirty-second note: a note head with three beams
    d.ellipse([cx - 0.45 * s, cy + 0.25 * s, cx + 0.05 * s, cy + 0.75 * s],
              fill=WHITE)
    d.line([(cx + 0.05 * s, cy + 0.5 * s), (cx + 0.05 * s, cy - 0.85 * s)],
           fill=WHITE, width=8)
    for dy in (-0.85, -0.6, -0.35):
        d.line([(cx + 0.05 * s, cy + dy * s), (cx + 0.65 * s, cy + dy * s)],
               fill=GOLD, width=7)
    music_note(d, cx + 0.85 * s, cy - 0.6 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ vice- video
def _w_vice_president(d, cx, cy, s):
    # the president's deputy: figure + national flag + "2" badge
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.75 * s)
    flag(d, cx + 0.6 * s, cy - 0.3 * s, 0.6 * s, GOLD)
    _badge2(d, cx + 0.85 * s, cy + 0.65 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_vice_chairman(d, cx, cy, s):
    # the chairman's deputy: figure + the chair's board + "2" badge
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.25 * s, 0.75 * s)
    sign_board(d, cx + 0.6 * s, cy - 0.25 * s, 0.6 * s)
    _badge2(d, cx + 0.85 * s, cy + 0.65 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_vice_versa(d, cx, cy, s):
    # the other way round: two figures swapping places, arrows cross
    figure(d, cx - 0.65 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    figure(d, cx + 0.65 * s, cy + 0.3 * s, 0.6 * s, SKY)
    arrow_right(d, cx - 0.9 * s, cx + 0.9 * s, cy - 0.55 * s, GOLD, w=7)
    arrow_left(d, cx + 0.9 * s, cx - 0.9 * s, cy + 0.75 * s, SKY, w=7)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ vice- added
def _w_viceroy(d, cx, cy, s):
    # the king's deputy abroad: crowned figure + globe
    figure(d, cx - 0.25 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.3 * s, 0.75 * s)
    _crown(d, cx - 0.25 * s, cy - 0.55 * s, 0.45 * s)
    globe(d, cx + 0.8 * s, cy - 0.4 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_vice_admiral(d, cx, cy, s):
    # the admiral's deputy at sea: figure + warship + "2" badge
    figure(d, cx - 0.45 * s, cy + 0.3 * s, 0.65 * s, WHITE)
    ship(d, cx + 0.45 * s, cy + 0.15 * s, 0.6 * s)
    _badge2(d, cx + 0.9 * s, cy - 0.75 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_vice_principal(d, cx, cy, s):
    # the head teacher's deputy: figure + school + book + "2" badge
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s)
    house(d, cx + 0.6 * s, cy - 0.25 * s, 0.55 * s)
    book(d, cx + 0.65 * s, cy + 0.6 * s, 0.4 * s, SKY)
    _badge2(d, cx + 0.95 * s, cy - 0.8 * s, 0.45 * s)


def _w_vice_chancellor(d, cx, cy, s):
    # the university head's deputy: figure + mortarboard + "2" badge
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.3 * s, 0.7 * s)
    d.polygon([(cx - 0.75 * s, cy - 0.5 * s), (cx - 0.35 * s, cy - 0.25 * s),
               (cx + 0.05 * s, cy - 0.5 * s), (cx - 0.35 * s, cy - 0.75 * s)],
              fill=WHITE)
    d.line([(cx + 0.05 * s, cy - 0.5 * s), (cx + 0.05 * s, cy - 0.1 * s)],
           fill=GOLD, width=6)
    book(d, cx + 0.65 * s, cy + 0.45 * s, 0.45 * s, SKY)
    _badge2(d, cx + 0.95 * s, cy + 0.75 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_vice_consul(d, cx, cy, s):
    # the consul's deputy abroad: figure + flag + globe + "2" badge
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s)
    flag(d, cx + 0.5 * s, cy - 0.5 * s, 0.5 * s, SKY)
    globe(d, cx + 0.65 * s, cy + 0.55 * s, 0.4 * s)
    _badge2(d, cx + 0.95 * s, cy - 0.85 * s, 0.45 * s)


def _w_vice_captain(d, cx, cy, s):
    # the captain's deputy on the team: figure + trophy + "2" badge
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s)
    trophy(d, cx + 0.6 * s, cy - 0.25 * s, 0.6 * s)
    _badge2(d, cx + 0.9 * s, cy + 0.65 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_viceregal(d, cx, cy, s):
    # of the viceroy: a crown + flag at a grand reception hall
    _crown(d, cx - 0.2 * s, cy - 0.65 * s, 0.6 * s)
    flag(d, cx + 0.7 * s, cy - 0.3 * s, 0.55 * s, GOLD)
    buildings(d, cx - 0.2 * s, cy + 0.5 * s, 0.6 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ hind- video
def _w_hindsight(d, cx, cy, s):
    # seeing the past: an eye looking back + a clock
    eye(d, cx - 0.2 * s, cy - 0.15 * s, 0.75 * s)
    arrow_left(d, cx + 0.9 * s, cx - 0.1 * s, cy - 0.85 * s, GOLD, w=7)
    clock(d, cx + 0.7 * s, cy + 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_hindleg(d, cx, cy, s):
    # the back legs: a dog, its rear legs ringed in gold
    dog(d, cx, cy + 0.05 * s, 0.9 * s)
    ring(d, cx - 0.7 * s, cy + 0.65 * s, 0.35 * s, GOLD, 7)
    arrow_left(d, cx + 1.1 * s, cx + 0.4 * s, cy - 0.85 * s, SKY, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ hind- added
def _w_hindquarters(d, cx, cy, s):
    # the rear half of a four-legged animal: a horse, rear ringed
    _horse(d, cx - 0.05 * s, cy + 0.05 * s, 0.85 * s)
    ring(d, cx - 0.65 * s, cy + 0.15 * s, 0.4 * s, GOLD, 7)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_hindmost(d, cx, cy, s):
    # the very last one: three in a row, the last ringed in gold
    figure(d, cx - 0.75 * s, cy + 0.15 * s, 0.55 * s, WHITE)
    figure(d, cx, cy + 0.15 * s, 0.6 * s, WHITE)
    figure(d, cx + 0.75 * s, cy + 0.15 * s, 0.65 * s, SKY)
    ring(d, cx + 0.75 * s, cy + 0.05 * s, 0.55 * s, GOLD, 7)
    arrow_left(d, cx + 1.15 * s, cx + 0.3 * s, cy - 0.85 * s, GOLD, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_hindbrain(d, cx, cy, s):
    # the back part of the brain: a brain, its rear half gold
    _brain(d, cx - 0.1 * s, cy, 0.85 * s)
    d.pieslice([cx - 0.95 * s, cy - 0.55 * s, cx + 0.75 * s, cy + 0.55 * s],
               90, 270, fill=GOLD)
    d.arc([cx - 0.95 * s, cy - 0.55 * s, cx + 0.75 * s, cy + 0.55 * s],
          start=0, end=360, fill=WHITE, width=6)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hindgut(d, cx, cy, s):
    # the back part of the gut: a coiled tube, its end gold
    d.arc([cx - 0.8 * s, cy - 0.7 * s, cx + 0.4 * s, cy + 0.5 * s],
          start=90, end=270, fill=WHITE, width=12)
    d.arc([cx - 0.4 * s, cy - 0.5 * s, cx + 0.8 * s, cy + 0.7 * s],
          start=270, end=90, fill=WHITE, width=12)
    d.arc([cx - 0.8 * s, cy - 0.7 * s, cx + 0.4 * s, cy + 0.5 * s],
          start=90, end=180, fill=GOLD, width=14)
    drop(d, cx + 0.85 * s, cy + 0.55 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hindwing(d, cx, cy, s):
    # the back wings: a butterfly, its lower wings gold
    _butterfly(d, cx, cy + 0.05 * s, 1.0 * s, WHITE, GOLD)
    d.line([(cx, cy - 0.85 * s), (cx, cy + 0.85 * s)], fill=WHITE, width=5)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.08 * s, SKY)
    _dot(d, cx + 1.05 * s, cy - 0.85 * s, 0.08 * s, SKY)


# ------------------------------------------------------------------ step- video
def _w_stepmother(d, cx, cy, s):
    # the new mother: a woman + a child, the woman ringed in gold
    _woman(d, cx - 0.45 * s, cy + 0.15 * s, 0.8 * s, SKY)
    _smile(d, cx - 0.45 * s, cy + 0.15 * s, 0.8 * s)
    _child(d, cx + 0.55 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    ring(d, cx - 0.45 * s, cy + 0.05 * s, 0.75 * s, GOLD, 7)
    heart(d, cx + 0.9 * s, cy - 0.75 * s, 0.25 * s, RED)


def _w_stepfather(d, cx, cy, s):
    # the new father: a man + a child, the man ringed in gold
    _man(d, cx - 0.45 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.15 * s, 0.8 * s)
    _child(d, cx + 0.55 * s, cy + 0.35 * s, 0.55 * s, SKY)
    ring(d, cx - 0.45 * s, cy + 0.05 * s, 0.75 * s, GOLD, 7)
    heart(d, cx + 0.9 * s, cy - 0.75 * s, 0.25 * s, RED)


def _w_stepbrother(d, cx, cy, s):
    # the new brother: two boys side by side, one ringed in gold
    _man(d, cx - 0.5 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _man(d, cx + 0.5 * s, cy + 0.2 * s, 0.7 * s, SKY)
    ring(d, cx + 0.5 * s, cy + 0.1 * s, 0.65 * s, GOLD, 7)
    _plus(d, cx, cy - 0.7 * s, 0.3 * s, GOLD, w=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ step- added
def _w_stepsister(d, cx, cy, s):
    # the new sister: two girls side by side, one ringed in gold
    _woman(d, cx - 0.5 * s, cy + 0.2 * s, 0.7 * s, SKY)
    _woman(d, cx + 0.5 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    ring(d, cx + 0.5 * s, cy + 0.1 * s, 0.65 * s, GOLD, 7)
    _plus(d, cx, cy - 0.7 * s, 0.3 * s, GOLD, w=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_stepson(d, cx, cy, s):
    # the new son: a parent + a boy, the boy ringed in gold
    _man(d, cx - 0.45 * s, cy + 0.15 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.15 * s, 0.75 * s)
    _child(d, cx + 0.55 * s, cy + 0.35 * s, 0.55 * s, SKY)
    ring(d, cx + 0.55 * s, cy + 0.25 * s, 0.5 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_stepdaughter(d, cx, cy, s):
    # the new daughter: a parent + a girl, the girl ringed in gold
    _woman(d, cx - 0.45 * s, cy + 0.15 * s, 0.75 * s, SKY)
    _smile(d, cx - 0.45 * s, cy + 0.15 * s, 0.75 * s)
    _child(d, cx + 0.55 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    # skirt mark on the small girl
    d.polygon([(cx + 0.3 * s, cy + 0.6 * s), (cx + 0.8 * s, cy + 0.6 * s),
               (cx + 0.95 * s, cy + 0.95 * s), (cx + 0.15 * s, cy + 0.95 * s)],
              fill=WHITE)
    ring(d, cx + 0.55 * s, cy + 0.25 * s, 0.5 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_stepchild(d, cx, cy, s):
    # the new child: two parents + one child, the child ringed in gold
    _man(d, cx - 0.75 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    _woman(d, cx - 0.05 * s, cy + 0.2 * s, 0.6 * s, SKY)
    _child(d, cx + 0.7 * s, cy + 0.4 * s, 0.5 * s, GOLD)
    ring(d, cx + 0.7 * s, cy + 0.3 * s, 0.48 * s, GOLD, 7)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, SKY)


def _w_stepparent(d, cx, cy, s):
    # the new parent: one parent ringed in gold + a child
    _man(d, cx - 0.4 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.15 * s, 0.8 * s)
    ring(d, cx - 0.4 * s, cy + 0.05 * s, 0.75 * s, GOLD, 7)
    _child(d, cx + 0.6 * s, cy + 0.4 * s, 0.5 * s, SKY)
    heart(d, cx + 0.95 * s, cy - 0.75 * s, 0.25 * s, RED)


def _w_stepfamily(d, cx, cy, s):
    # the remarried family: a home with parents and children
    house(d, cx - 0.55 * s, cy - 0.35 * s, 0.55 * s)
    _man(d, cx + 0.35 * s, cy + 0.1 * s, 0.55 * s, WHITE)
    _woman(d, cx + 0.85 * s, cy + 0.1 * s, 0.55 * s, SKY)
    _child(d, cx + 0.35 * s, cy + 0.65 * s, 0.4 * s, GOLD)
    _child(d, cx + 0.85 * s, cy + 0.65 * s, 0.4 * s, WHITE)
    ring(d, cx + 0.35 * s, cy + 0.6 * s, 0.38 * s, GOLD, 6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_stepgrandmother(d, cx, cy, s):
    # the new grandmother: an older woman + a child, the elder ringed
    _elder(d, cx - 0.4 * s, cy + 0.15 * s, 0.8 * s, SKY)
    d.polygon([(cx - 0.72 * s, cy + 0.45 * s), (cx - 0.08 * s, cy + 0.45 * s),
               (cx + 0.15 * s, cy + 1.0 * s), (cx - 0.95 * s, cy + 1.0 * s)],
              fill=SKY)
    ring(d, cx - 0.4 * s, cy + 0.05 * s, 0.75 * s, GOLD, 7)
    _child(d, cx + 0.6 * s, cy + 0.4 * s, 0.5 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_stepgrandfather(d, cx, cy, s):
    # the new grandfather: an older man + a child, the elder ringed
    _elder(d, cx - 0.4 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    ring(d, cx - 0.4 * s, cy + 0.05 * s, 0.75 * s, GOLD, 7)
    _child(d, cx + 0.6 * s, cy + 0.4 * s, 0.5 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_stepgrandchild(d, cx, cy, s):
    # the new grandchild: an elder + a small child, the child ringed
    _elder(d, cx - 0.45 * s, cy + 0.15 * s, 0.75 * s, WHITE)
    _child(d, cx + 0.55 * s, cy + 0.4 * s, 0.5 * s, SKY)
    ring(d, cx + 0.55 * s, cy + 0.3 * s, 0.48 * s, GOLD, 7)
    heart(d, cx + 0.95 * s, cy - 0.75 * s, 0.25 * s, RED)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_grade2_syn(d, cx, cy, s):
    """syn- thumbnail: together — two figures + a heart."""
    figure(d, cx - 0.5 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    figure(d, cx + 0.5 * s, cy + 0.2 * s, 0.7 * s, SKY)
    heart(d, cx, cy - 0.65 * s, 0.4 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_grade2_auto(d, cx, cy, s):
    """auto- thumbnail: by itself — a gear with a circling arrow."""
    gear(d, cx, cy, 0.75 * s)
    d.arc([cx - 1.05 * s, cy - 1.05 * s, cx + 1.05 * s, cy + 1.05 * s],
          start=300, end=120, fill=GOLD, width=8)
    d.polygon([(cx + 0.85 * s, cy - 1.0 * s), (cx + 1.15 * s, cy - 0.7 * s),
               (cx + 0.8 * s, cy - 0.6 * s)], fill=GOLD)


def _p_prefix_grade2_hemi(d, cx, cy, s):
    """hemi- thumbnail: half — a half-disc, gold on one side."""
    half_disc(d, cx, cy, 0.9 * s, GOLD)
    d.ellipse([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.9 * s],
              outline=WHITE, width=8)
    d.line([(cx, cy - 0.9 * s), (cx, cy + 0.9 * s)], fill=WHITE, width=7)


def _p_prefix_grade2_demi(d, cx, cy, s):
    """demi- thumbnail: half — a crescent moon over a small cup."""
    moon(d, cx - 0.15 * s, cy - 0.35 * s, 0.5 * s)
    cup(d, cx + 0.1 * s, cy + 0.55 * s, 0.5 * s, WHITE)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_grade2_vice(d, cx, cy, s):
    """vice- thumbnail: the deputy — a figure with a '2' badge."""
    figure(d, cx - 0.2 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.2 * s, 0.8 * s)
    _badge2(d, cx + 0.75 * s, cy - 0.6 * s, 0.6 * s)


def _p_prefix_grade2_hind(d, cx, cy, s):
    """hind- thumbnail: behind — an eye looking back."""
    eye(d, cx, cy - 0.1 * s, 0.85 * s)
    arrow_left(d, cx + 1.05 * s, cx - 0.2 * s, cy - 0.9 * s, GOLD, w=8)
    _dot(d, cx - 1.0 * s, cy + 0.8 * s, 0.09 * s, SKY)


def _p_prefix_grade2_step(d, cx, cy, s):
    """step- thumbnail: the new family — a home with parents and child."""
    house(d, cx - 0.55 * s, cy - 0.35 * s, 0.55 * s)
    _man(d, cx + 0.35 * s, cy + 0.1 * s, 0.55 * s, WHITE)
    _woman(d, cx + 0.85 * s, cy + 0.1 * s, 0.55 * s, SKY)
    _child(d, cx + 0.6 * s, cy + 0.65 * s, 0.4 * s, GOLD)
    ring(d, cx + 0.6 * s, cy + 0.6 * s, 0.38 * s, GOLD, 6)


# ------------------------------------------------------------------ registry
PICTOS = {
    'symbol': _w_symbol, 'sympathy': _w_sympathy,
    'system': _w_system, 'synchronize': _w_synchronize,
    'synonym': _w_synonym, 'syntax': _w_syntax,
    'synthesis': _w_synthesis, 'synthetic': _w_synthetic,
    'syndicate': _w_syndicate, 'synergy': _w_synergy,
    'synagogue': _w_synagogue, 'symphony': _w_symphony,
    'symmetry': _w_symmetry, 'symposium': _w_symposium,
    'symptom': _w_symptom, 'symbiosis': _w_symbiosis,
    'symmetrical': _w_symmetrical, 'synapse': _w_synapse,
    'sync': _w_sync, 'syndrome': _w_syndrome,
    'synonymous': _w_synonymous, 'synchro': _w_synchro,
    'automatic': _w_automatic, 'automobile': _w_automobile,
    'autograph': _w_autograph, 'autobiography': _w_autobiography,
    'autopilot': _w_autopilot, 'automate': _w_automate,
    'automation': _w_automation, 'autonomous': _w_autonomous,
    'autonomy': _w_autonomy, 'autofocus': _w_autofocus,
    'autosave': _w_autosave, 'autopsy': _w_autopsy,
    'autorickshaw': _w_autorickshaw, 'autotroph': _w_autotroph,
    'autoimmune': _w_autoimmune, 'autoreply': _w_autoreply,
    'autostart': _w_autostart, 'autocorrect': _w_autocorrect,
    'autodial': _w_autodial, 'autostop': _w_autostop,
    'autovaccine': _w_autovaccine,
    'hemisphere': _w_hemisphere, 'hemicircle': _w_hemicircle,
    'hemistich': _w_hemistich, 'hemitrope': _w_hemitrope,
    'hemiplegia': _w_hemiplegia, 'hemiptera': _w_hemiptera,
    'hemimetabolous': _w_hemimetabolous, 'hemisection': _w_hemisection,
    'hemicellulose': _w_hemicellulose,
    'demigod': _w_demigod, 'demitasse': _w_demitasse,
    'demilune': _w_demilune, 'demimonde': _w_demimonde,
    'demirep': _w_demirep, 'demisemiquaver': _w_demisemiquaver,
    'vice-president': _w_vice_president,
    'vice-chairman': _w_vice_chairman,
    'vice-versa': _w_vice_versa,
    'viceroy': _w_viceroy, 'vice-admiral': _w_vice_admiral,
    'vice-principal': _w_vice_principal,
    'vice-chancellor': _w_vice_chancellor,
    'vice-consul': _w_vice_consul, 'vice-captain': _w_vice_captain,
    'viceregal': _w_viceregal,
    'hindsight': _w_hindsight, 'hindleg': _w_hindleg,
    'hindquarters': _w_hindquarters, 'hindmost': _w_hindmost,
    'hindbrain': _w_hindbrain, 'hindgut': _w_hindgut,
    'hindwing': _w_hindwing,
    'stepmother': _w_stepmother, 'stepfather': _w_stepfather,
    'stepbrother': _w_stepbrother, 'stepsister': _w_stepsister,
    'stepson': _w_stepson, 'stepdaughter': _w_stepdaughter,
    'stepchild': _w_stepchild, 'stepparent': _w_stepparent,
    'stepfamily': _w_stepfamily, 'stepgrandmother': _w_stepgrandmother,
    'stepgrandfather': _w_stepgrandfather,
    'stepgrandchild': _w_stepgrandchild,
    'prefix-grade2-syn': _p_prefix_grade2_syn,
    'prefix-grade2-auto': _p_prefix_grade2_auto,
    'prefix-grade2-hemi': _p_prefix_grade2_hemi,
    'prefix-grade2-demi': _p_prefix_grade2_demi,
    'prefix-grade2-vice': _p_prefix_grade2_vice,
    'prefix-grade2-hind': _p_prefix_grade2_hind,
    'prefix-grade2-step': _p_prefix_grade2_step,
}
