#!/usr/bin/env python3
"""Pictograms for Pictorary v1.10.0 — Batch 5 prefixes ambi-, arch-,
be-, cata-, di-, dys- (Group 5A: 60 words + 6 thumbnails).

Style: same flat pictogram style as picto_v18_grade2_a
(navy + gold/white/sky/red/green/orange, faceless, no busy
background). Reuses picto_v12's helpers and the video module's
primitives (P.*). Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
the star() helper is not imported; small gold dots / plus marks are
used as accents instead.

Meanings follow data.json v1.10.0 packs pre1-ambi, pre1-arch,
pre1-be, pre1-cata, pre1-di, pre1-dys with
tools/batch5-run1-decisions.md applied:
- DROPS respected (not drawn): ambitious (already in data.json),
  monarch (already in data.json), catapulting (not a headword).
- FIXES applied: cataclasm = 「破砕・崩壊」 (not 「地殻変動」);
  cataract = 「大滝」; cataclysm = 「大変動」; archive = 「公文書保管所」;
  betray = 「裏切る」; catacomb = 「地下墓所」.
- Note-driven pictures: dys- medical words and other abstract /
  technical words are drawn as symbolic core-meaning pictures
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


def _gravestone(d, cx, cy, s, color=WHITE):
    """Rounded-top gravestone with two inscription lines."""
    d.pieslice([cx - 0.7 * s, cy - 0.9 * s, cx + 0.7 * s, cy + 0.5 * s],
               180, 360, fill=color)
    d.rectangle([cx - 0.7 * s, cy - 0.2 * s, cx + 0.7 * s, cy + 0.9 * s],
                fill=color)
    for dy in (0.15, 0.45):
        d.line([(cx - 0.4 * s, cy + dy * s), (cx + 0.4 * s, cy + dy * s)],
               fill=NAVY, width=5)


def _island(d, cx, cy, s, color=WHITE):
    """Small island hill rising out of the water."""
    d.pieslice([cx - 0.9 * s, cy - 0.7 * s, cx + 0.9 * s, cy + 0.7 * s],
               180, 360, fill=color)
    tree(d, cx, cy - 0.55 * s, 0.3 * s, GREEN)

# ------------------------------------------------------------------ ambi- video
def _w_ambiguous(d, cx, cy, s):
    # unclear which way: a fork in the road, two ways to go
    figure(d, cx, cy + 0.55 * s, 0.55 * s, WHITE)
    _frown(d, cx, cy + 0.55 * s, 0.55 * s)
    d.line([(cx, cy + 0.1 * s), (cx - 0.85 * s, cy - 0.75 * s)],
           fill=WHITE, width=8)
    d.line([(cx, cy + 0.1 * s), (cx + 0.85 * s, cy - 0.75 * s)],
           fill=GOLD, width=8)
    arrow_left(d, cx - 0.15 * s, cx - 1.1 * s, cy - 0.8 * s, WHITE, w=7)
    arrow_right(d, cx + 0.15 * s, cx + 1.1 * s, cy - 0.8 * s, GOLD, w=7)
    _dot(d, cx, cy + 0.95 * s, 0.09 * s, SKY)


def _w_ambivalent(d, cx, cy, s):
    # two feelings at once: a heart pulled in opposite directions
    heart(d, cx, cy + 0.1 * s, 0.65 * s, RED)
    arrow_left(d, cx + 0.2 * s, cx - 1.15 * s, cy - 0.7 * s, SKY, w=7)
    arrow_right(d, cx - 0.2 * s, cx + 1.15 * s, cy + 0.8 * s, GOLD, w=7)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, WHITE)
    _dot(d, cx - 1.05 * s, cy + 0.85 * s, 0.08 * s, GOLD)


def _w_ambiguity(d, cx, cy, s):
    # two meanings at once: two speech bubbles, one question between
    _bubble(d, cx - 0.5 * s, cy - 0.35 * s, 0.55 * s)
    _bubble(d, cx + 0.5 * s, cy + 0.25 * s, 0.55 * s, GOLD)
    _dot(d, cx - 0.5 * s, cy - 0.35 * s, 0.12 * s, SKY)
    _dot(d, cx + 0.5 * s, cy + 0.25 * s, 0.12 * s, RED)
    arrow_both(d, cx - 0.35 * s, cx + 0.35 * s, cy - 0.85 * s, GOLD, w=6)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, WHITE)


# ------------------------------------------------------------------ ambi- added
def _w_ambidextrous(d, cx, cy, s):
    # both hands write: two pencils, mirrored, both in use
    pencil(d, cx - 0.55 * s, cy - 0.1 * s, 0.55 * s, GOLD)
    d.line([(cx + 0.25 * s, cy - 0.55 * s), (cx + 0.85 * s, cy + 0.05 * s)],
           fill=SKY, width=9)
    d.polygon([(cx + 0.85 * s, cy + 0.05 * s), (cx + 0.55 * s, cy - 0.15 * s),
               (cx + 0.55 * s, cy + 0.25 * s)], fill=SKY)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)


def _w_ambient(d, cx, cy, s):
    # all around: a figure ringed by the air around it
    figure(d, cx, cy + 0.1 * s, 0.65 * s, WHITE)
    _smile(d, cx, cy + 0.1 * s, 0.65 * s)
    ring(d, cx, cy + 0.1 * s, 1.0 * s, GOLD, 6)
    waves(d, cx - 0.95 * s, cy - 0.75 * s, 0.25 * s, SKY, n=2, w=5)
    waves(d, cx + 0.95 * s, cy - 0.75 * s, 0.25 * s, SKY, n=2, w=5)
    _dot(d, cx, cy - 1.0 * s, 0.09 * s, RED)


def _w_ambivert(d, cx, cy, s):
    # turns both ways: a figure between an inward and outward arrow
    figure(d, cx, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.2 * s, 0.7 * s)
    arrow_left(d, cx + 1.1 * s, cx + 0.35 * s, cy - 0.6 * s, SKY, w=7)
    arrow_right(d, cx - 1.1 * s, cx - 0.35 * s, cy - 0.6 * s, GOLD, w=7)
    _dot(d, cx - 1.05 * s, cy + 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.05 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_ambition(d, cx, cy, s):
    # reaching high: stairs climbing to a trophy at the top
    stairs_up(d, cx - 1.05 * s, cy + 0.1 * s, 0.55 * s, 0.32 * s, n=3,
              color=WHITE)
    figure(d, cx - 0.4 * s, cy - 0.3 * s, 0.5 * s, SKY)
    trophy(d, cx + 0.75 * s, cy - 0.5 * s, 0.5 * s, GOLD)
    sun(d, cx - 0.95 * s, cy - 0.8 * s, 0.25 * s)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, RED)


# ------------------------------------------------------------------ arch- video
def _w_architectural(d, cx, cy, s):
    # of building design: tall buildings + a ruler
    buildings(d, cx - 0.45 * s, cy - 0.1 * s, 0.6 * s, WHITE)
    buildings(d, cx + 0.55 * s, cy + 0.05 * s, 0.45 * s, SKY)
    ruler(d, cx, cy + 0.75 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_archipelago(d, cx, cy, s):
    # a chain of islands: three islands in the waves
    _island(d, cx - 0.7 * s, cy - 0.15 * s, 0.4 * s, WHITE)
    _island(d, cx + 0.1 * s, cy - 0.4 * s, 0.5 * s, SKY)
    _island(d, cx + 0.8 * s, cy - 0.05 * s, 0.35 * s, WHITE)
    waves(d, cx, cy + 0.55 * s, 0.8 * s, SKY, n=3, w=6)
    sun(d, cx - 0.95 * s, cy - 0.8 * s, 0.25 * s)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_architect(d, cx, cy, s):
    # the one who designs buildings: figure + blueprint + ruler
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s)
    doc(d, cx + 0.6 * s, cy - 0.25 * s, 0.6 * s, SKY)
    ruler(d, cx + 0.6 * s, cy + 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ arch- added
def _w_patriarch(d, cx, cy, s):
    # the head of the family: a crowned figure with a staff
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _crown(d, cx - 0.15 * s, cy - 0.55 * s, 0.45 * s)
    d.line([(cx + 0.75 * s, cy - 0.8 * s), (cx + 0.75 * s, cy + 0.9 * s)],
           fill=GOLD, width=7)
    _dot(d, cx + 0.75 * s, cy - 0.85 * s, 0.12 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_matriarch(d, cx, cy, s):
    # the mother head of the family: a crowned figure + heart
    figure(d, cx - 0.2 * s, cy + 0.3 * s, 0.75 * s, SKY)
    _crown(d, cx - 0.2 * s, cy - 0.55 * s, 0.45 * s)
    heart(d, cx + 0.7 * s, cy - 0.45 * s, 0.35 * s, RED)
    _dot(d, cx + 0.85 * s, cy + 0.7 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_hierarchy(d, cx, cy, s):
    # layers of rank: a pyramid of three steps, one figure at the top
    d.rectangle([cx - 0.95 * s, cy + 0.45 * s, cx + 0.95 * s, cy + 0.85 * s],
                fill=SKY)
    d.rectangle([cx - 0.65 * s, cy + 0.05 * s, cx + 0.65 * s, cy + 0.45 * s],
                fill=WHITE)
    d.rectangle([cx - 0.35 * s, cy - 0.35 * s, cx + 0.35 * s, cy + 0.05 * s],
                fill=GOLD)
    figure(d, cx, cy - 0.65 * s, 0.35 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_anarchy(d, cx, cy, s):
    # no ruler at all: a crown thrown down and crossed out
    _crown(d, cx - 0.15 * s, cy + 0.35 * s, 0.6 * s)
    redx(d, cx - 0.15 * s, cy + 0.1 * s, 0.55 * s, RED, 11)
    figure(d, cx + 0.75 * s, cy + 0.35 * s, 0.5 * s, WHITE)
    _frown(d, cx + 0.75 * s, cy + 0.35 * s, 0.5 * s)
    _dot(d, cx - 0.95 * s, cy - 0.8 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.9 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_archbishop(d, cx, cy, s):
    # the chief bishop: a figure with a tall hat and a cross
    figure(d, cx - 0.15 * s, cy + 0.35 * s, 0.75 * s, WHITE)
    d.polygon([(cx - 0.45 * s, cy - 0.75 * s), (cx + 0.15 * s, cy - 0.75 * s),
               (cx - 0.15 * s, cy - 0.35 * s)], fill=GOLD)
    _plus(d, cx + 0.75 * s, cy - 0.5 * s, 0.3 * s, RED, w=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_archetype(d, cx, cy, s):
    # symbolic: the perfect model — a figure ringed in gold + check
    ring(d, cx, cy + 0.05 * s, 0.9 * s, GOLD, 8)
    figure(d, cx, cy + 0.15 * s, 0.65 * s, WHITE)
    _smile(d, cx, cy + 0.15 * s, 0.65 * s)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_archive(d, cx, cy, s):
    # where public records are kept: a box of documents + a key
    box(d, cx - 0.3 * s, cy + 0.1 * s, 0.75 * s)
    doc(d, cx - 0.3 * s, cy - 0.45 * s, 0.4 * s, SKY)
    doc(d, cx + 0.15 * s, cy - 0.55 * s, 0.35 * s, GOLD)
    key(d, cx + 0.8 * s, cy + 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ be- video
def _w_bewilder(d, cx, cy, s):
    # lost in confusion: a figure with swirling arcs overhead
    figure(d, cx, cy + 0.35 * s, 0.7 * s, WHITE)
    _frown(d, cx, cy + 0.35 * s, 0.7 * s)
    d.arc([cx - 0.6 * s, cy - 0.95 * s, cx + 0.6 * s, cy - 0.2 * s],
          200, 340, fill=GOLD, width=6)
    d.arc([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.05 * s],
          20, 160, fill=SKY, width=6)
    _dot(d, cx + 0.95 * s, cy - 0.7 * s, 0.09 * s, RED)
    _dot(d, cx - 1.0 * s, cy + 0.7 * s, 0.09 * s, GOLD)


def _w_belittle(d, cx, cy, s):
    # make small: a big figure looking down at a small one
    figure(d, cx - 0.55 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    figure(d, cx + 0.65 * s, cy + 0.5 * s, 0.4 * s, SKY)
    _frown(d, cx + 0.65 * s, cy + 0.5 * s, 0.4 * s)
    arrow_down(d, cx + 0.65 * s, cy - 0.55 * s, cy + 0.05 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_befriend(d, cx, cy, s):
    # become friends: two figures with a heart between them
    fig2(d, cx, cy + 0.25 * s, 0.75 * s)
    heart(d, cx, cy - 0.55 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ be- added
def _w_beloved(d, cx, cy, s):
    # dearly loved: a heart ringed in gold over a figure
    figure(d, cx, cy + 0.35 * s, 0.65 * s, WHITE)
    _smile(d, cx, cy + 0.35 * s, 0.65 * s)
    heart(d, cx, cy - 0.5 * s, 0.45 * s, RED)
    ring(d, cx, cy - 0.5 * s, 0.65 * s, GOLD, 6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_besiege(d, cx, cy, s):
    # surround a place: a house ringed by a wall of dots
    house(d, cx, cy + 0.05 * s, 0.55 * s)
    ring(d, cx, cy + 0.05 * s, 1.0 * s, GOLD, 6)
    for dx, dy in ((-0.71, -0.71), (0.71, -0.71), (-0.71, 0.71),
                   (0.71, 0.71), (0, -1.0), (0, 1.0)):
        _dot(d, cx + dx * s, cy + 0.05 * s + dy * s, 0.09 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_beside(d, cx, cy, s):
    # right next to: two figures standing side by side
    fig2(d, cx, cy + 0.15 * s, 0.85 * s)
    _dot(d, cx, cy - 0.9 * s, 0.1 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_betray(d, cx, cy, s):
    # hand over to the enemy: a figure walks away from a heart
    heart(d, cx - 0.7 * s, cy - 0.2 * s, 0.4 * s, RED)
    redx(d, cx - 0.7 * s, cy - 0.2 * s, 0.3 * s, RED, 9)
    figure(d, cx + 0.45 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    arrow_right(d, cx + 0.1 * s, cx + 1.2 * s, cy - 0.65 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_beware(d, cx, cy, s):
    # watch out: an eye, a shield and a warning bolt
    eye(d, cx - 0.35 * s, cy - 0.35 * s, 0.65 * s, WHITE)
    shield(d, cx + 0.6 * s, cy + 0.3 * s, 0.55 * s, SKY)
    _bolt(d, cx - 0.35 * s, cy + 0.55 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_bedazzle(d, cx, cy, s):
    # dazzle with light: a bursting sun over a figure with arms up
    sun(d, cx, cy - 0.55 * s, 0.4 * s)
    for dx, dy in ((-0.75, -0.75), (0.75, -0.75), (-0.95, 0), (0.95, 0)):
        d.line([(cx + dx * 0.6 * s, cy - 0.55 * s + dy * 0.6 * s),
                (cx + dx * s, cy - 0.55 * s + dy * s)], fill=GOLD, width=6)
    figure(d, cx, cy + 0.5 * s, 0.55 * s, WHITE)
    _arms_up(d, cx, cy + 0.5 * s, 0.55 * s)
    _smile(d, cx, cy + 0.5 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_behead(d, cx, cy, s):
    # symbolic: a crown knocked off — crown fallen, figure stands on
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s)
    arrow_down(d, cx + 0.7 * s, cy - 0.7 * s, cy - 0.1 * s, GOLD, w=7)
    _crown(d, cx + 0.7 * s, cy + 0.45 * s, 0.4 * s)
    redx(d, cx + 0.7 * s, cy + 0.45 * s, 0.3 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_bejewel(d, cx, cy, s):
    # deck with jewels: a ring with a red gem + a golden crown
    ring(d, cx - 0.25 * s, cy + 0.1 * s, 0.7 * s, GOLD, 8)
    _dot(d, cx - 0.25 * s, cy - 0.6 * s, 0.16 * s, RED)
    _crown(d, cx + 0.7 * s, cy - 0.5 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_bemuse(d, cx, cy, s):
    # leave dazed: a figure under a drifting cloud, mind adrift
    figure(d, cx, cy + 0.4 * s, 0.7 * s, WHITE)
    _frown(d, cx, cy + 0.4 * s, 0.7 * s)
    cloud(d, cx - 0.55 * s, cy - 0.65 * s, 0.4 * s, SKY)
    d.arc([cx - 0.6 * s, cy - 0.95 * s, cx + 0.6 * s, cy - 0.2 * s],
          200, 340, fill=GOLD, width=6)
    wind_lines(d, cx + 0.7 * s, cy - 0.7 * s, 0.3 * s, direction=1,
               color=GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.8 * s, 0.09 * s, SKY)

# ------------------------------------------------------------------ cata- video
def _w_catastrophe(d, cx, cy, s):
    # a great disaster: buildings struck by lightning in a storm
    buildings(d, cx - 0.5 * s, cy + 0.35 * s, 0.5 * s, WHITE)
    buildings(d, cx + 0.55 * s, cy + 0.4 * s, 0.45 * s, SKY)
    _bolt(d, cx, cy - 0.45 * s, 0.5 * s, RED)
    cloud(d, cx - 0.8 * s, cy - 0.75 * s, 0.35 * s, SKY)
    cloud(d, cx + 0.8 * s, cy - 0.75 * s, 0.3 * s, WHITE)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_catalogue(d, cx, cy, s):
    # a list of items: a book with list lines and a check
    book(d, cx - 0.2 * s, cy - 0.05 * s, 0.85 * s)
    for dy in (-0.4, -0.1, 0.2):
        d.line([(cx - 0.55 * s, cy + dy * s), (cx + 0.05 * s, cy + dy * s)],
               fill=NAVY, width=5)
    check(d, cx + 0.8 * s, cy - 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_catalyst(d, cx, cy, s):
    # the spark that starts a change: flame, then a sprout
    flame(d, cx - 0.55 * s, cy - 0.3 * s, 0.5 * s)
    arrow_right(d, cx - 0.05 * s, cx + 0.45 * s, cy - 0.3 * s, GOLD, w=7)
    sprout(d, cx + 0.7 * s, cy + 0.15 * s, 0.6 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)


# ------------------------------------------------------------------ cata- added
def _w_catacomb(d, cx, cy, s):
    # an underground burial place: stairs down to a gravestone
    d.line([(cx - 1.1 * s, cy - 0.35 * s), (cx + 1.1 * s, cy - 0.35 * s)],
           fill=GOLD, width=8)
    tree(d, cx - 0.8 * s, cy - 0.7 * s, 0.3 * s, GREEN)
    stairs_down(d, cx - 0.9 * s, cy - 0.15 * s, 0.5 * s, 0.28 * s, n=3,
                color=WHITE)
    _gravestone(d, cx + 0.5 * s, cy + 0.45 * s, 0.45 * s)
    moon(d, cx + 0.95 * s, cy - 0.75 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_catapult(d, cx, cy, s):
    # a stone-throwing engine: a frame, a long arm, a stone
    d.polygon([(cx - 0.9 * s, cy + 0.85 * s), (cx - 0.2 * s, cy - 0.6 * s),
               (cx + 0.3 * s, cy + 0.85 * s)], outline=WHITE, width=7)
    d.line([(cx - 0.2 * s, cy - 0.6 * s), (cx + 0.95 * s, cy - 0.85 * s)],
           fill=GOLD, width=8)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.2 * s, SKY)
    d.arc([cx + 0.1 * s, cy - 1.0 * s, cx + 1.1 * s, cy - 0.2 * s],
          270, 30, fill=WHITE, width=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cataract(d, cx, cy, s):
    # a great waterfall: water falling off a cliff into waves
    d.rectangle([cx - 1.0 * s, cy - 0.85 * s, cx - 0.2 * s, cy + 0.85 * s],
                fill=WHITE)
    for i, x in enumerate((-0.05, 0.25, 0.55)):
        pts = []
        for k in range(21):
            t = k / 20
            y = cy - 0.85 * s + t * 1.2 * s
            xx = cx + x * s + 0.06 * s * math.sin(t * math.pi * 3)
            pts.append((xx, y))
        d.line(pts, fill=SKY if i % 2 == 0 else WHITE, width=7,
               joint='curve')
    waves(d, cx + 0.4 * s, cy + 0.65 * s, 0.55 * s, SKY, n=3, w=6)
    sun(d, cx - 0.95 * s, cy - 0.75 * s, 0.22 * s)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cataclysm(d, cx, cy, s):
    # a violent upheaval: the globe cracked by a bolt
    globe(d, cx, cy + 0.1 * s, 0.7 * s, SKY)
    d.line([(cx - 0.3 * s, cy - 0.5 * s), (cx + 0.1 * s, cy - 0.1 * s),
            (cx - 0.2 * s, cy + 0.3 * s), (cx + 0.25 * s, cy + 0.7 * s)],
           fill=RED, width=7, joint='curve')
    _bolt(d, cx + 0.85 * s, cy - 0.55 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_catatonic(d, cx, cy, s):
    # frozen stiff, unable to move: a rigid figure barred in red
    figure(d, cx - 0.2 * s, cy + 0.15 * s, 0.75 * s, WHITE)
    d.rectangle([cx + 0.5 * s, cy - 0.85 * s, cx + 0.7 * s, cy + 0.85 * s],
                fill=RED)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_cataclasm(d, cx, cy, s):
    # rock shattered: a square cracked, fragments falling away
    d.rectangle([cx - 0.8 * s, cy - 0.8 * s, cx + 0.8 * s, cy + 0.8 * s],
                outline=WHITE, width=8)
    d.line([(cx - 0.8 * s, cy - 0.3 * s), (cx - 0.1 * s, cy + 0.1 * s),
            (cx - 0.4 * s, cy + 0.5 * s), (cx + 0.3 * s, cy + 0.8 * s)],
           fill=GOLD, width=7, joint='curve')
    d.rectangle([cx + 0.85 * s, cy - 0.6 * s, cx + 1.1 * s, cy - 0.35 * s],
                fill=SKY)
    d.rectangle([cx + 0.9 * s, cy + 0.4 * s, cx + 1.15 * s, cy + 0.65 * s],
                fill=RED)
    _dot(d, cx - 0.95 * s, cy - 0.95 * s, 0.09 * s, GOLD)


def _w_cataphoresis(d, cx, cy, s):
    # particles carried by an electric field: dots moving down
    _bolt(d, cx - 0.85 * s, cy - 0.6 * s, 0.35 * s, GOLD)
    d.line([(cx - 1.0 * s, cy - 0.15 * s), (cx + 1.0 * s, cy - 0.15 * s)],
           fill=WHITE, width=7)
    d.line([(cx - 1.0 * s, cy + 0.55 * s), (cx + 1.0 * s, cy + 0.55 * s)],
           fill=WHITE, width=7)
    for dx, dy in ((-0.6, 0.2), (0, 0.2), (0.6, 0.2)):
        _dot(d, cx + dx * s, cy + dy * s, 0.1 * s, SKY)
    arrow_down(d, cx, cy - 0.1 * s, cy + 0.85 * s, GOLD, w=7)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)

# ------------------------------------------------------------------ di- video
def _w_dilemma(d, cx, cy, s):
    # caught between two bad choices: a figure squeezed by two walls
    figure(d, cx, cy + 0.2 * s, 0.7 * s, WHITE)
    _frown(d, cx, cy + 0.2 * s, 0.7 * s)
    d.rectangle([cx - 1.05 * s, cy - 0.85 * s, cx - 0.8 * s, cy + 0.85 * s],
                fill=SKY)
    d.rectangle([cx + 0.8 * s, cy - 0.85 * s, cx + 1.05 * s, cy + 0.85 * s],
                fill=GOLD)
    arrow_right(d, cx - 0.75 * s, cx - 0.35 * s, cy - 0.6 * s, SKY, w=7)
    arrow_left(d, cx + 0.75 * s, cx + 0.35 * s, cy - 0.6 * s, GOLD, w=7)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, RED)


def _w_dichotomy(d, cx, cy, s):
    # a split into two: one square divided into a white and a gold half
    d.rectangle([cx - 0.85 * s, cy - 0.85 * s, cx, cy + 0.85 * s],
                fill=WHITE)
    d.rectangle([cx, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
                fill=GOLD)
    d.line([(cx, cy - 0.85 * s), (cx, cy + 0.85 * s)], fill=NAVY, width=6)
    _dot(d, cx - 0.45 * s, cy, 0.1 * s, RED)
    _dot(d, cx + 0.45 * s, cy, 0.1 * s, SKY)


def _w_dioxide(d, cx, cy, s):
    # one carbon, two oxygens: a molecule of three bonded dots
    d.line([(cx - 0.65 * s, cy), (cx + 0.65 * s, cy)], fill=WHITE, width=7)
    _dot(d, cx, cy, 0.3 * s, GOLD)
    _dot(d, cx - 0.65 * s, cy, 0.22 * s, SKY)
    _dot(d, cx + 0.65 * s, cy, 0.22 * s, SKY)
    txt(d, cx, cy - 0.65 * s, '2', 48)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ di- added
def _w_digraph(d, cx, cy, s):
    # two letters, one sound: two tiles joined by one bracket
    d.rectangle([cx - 0.9 * s, cy - 0.4 * s, cx - 0.1 * s, cy + 0.4 * s],
                fill=WHITE)
    d.rectangle([cx + 0.1 * s, cy - 0.4 * s, cx + 0.9 * s, cy + 0.4 * s],
                fill=SKY)
    d.line([(cx - 0.9 * s, cy + 0.65 * s), (cx + 0.9 * s, cy + 0.65 * s)],
           fill=GOLD, width=7)
    d.line([(cx - 0.9 * s, cy + 0.65 * s), (cx - 0.9 * s, cy + 0.45 * s)],
           fill=GOLD, width=7)
    d.line([(cx + 0.9 * s, cy + 0.65 * s), (cx + 0.9 * s, cy + 0.45 * s)],
           fill=GOLD, width=7)
    music_note(d, cx, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_diphthong(d, cx, cy, s):
    # two vowel sounds gliding together: two notes joined by a line
    music_note(d, cx - 0.5 * s, cy - 0.2 * s, 0.45 * s, GOLD)
    music_note(d, cx + 0.5 * s, cy + 0.1 * s, 0.45 * s, SKY)
    d.line([(cx - 0.5 * s, cy - 0.65 * s), (cx + 0.5 * s, cy - 0.35 * s)],
           fill=WHITE, width=6)
    arrow_right(d, cx - 0.9 * s, cx + 0.9 * s, cy + 0.75 * s, GOLD, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_dimetric(d, cx, cy, s):
    # two measures: two axes, horizontal and vertical, both marked 2
    arrow_right(d, cx - 1.05 * s, cx + 1.05 * s, cy + 0.35 * s, WHITE, w=7)
    arrow_up(d, cx - 0.35 * s, cy + 0.9 * s, cy - 0.9 * s, GOLD, w=7)
    txt(d, cx + 0.35 * s, cy + 0.35 * s, '2', 44)
    txt(d, cx - 0.35 * s, cy - 0.55 * s, '2', 44, color=SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_diatomic(d, cx, cy, s):
    # two atoms bonded: two circles joined by one bond
    d.line([(cx - 0.55 * s, cy), (cx + 0.55 * s, cy)], fill=WHITE, width=8)
    d.ellipse([cx - 1.0 * s, cy - 0.45 * s, cx - 0.1 * s, cy + 0.45 * s],
              fill=SKY)
    d.ellipse([cx + 0.1 * s, cy - 0.45 * s, cx + 1.0 * s, cy + 0.45 * s],
              fill=GOLD)
    _dot(d, cx - 0.55 * s, cy, 0.1 * s, WHITE)
    _dot(d, cx + 0.55 * s, cy, 0.1 * s, WHITE)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, RED)


def _w_disyllable(d, cx, cy, s):
    # a word of two syllables: two speech bubbles side by side
    _bubble(d, cx - 0.5 * s, cy - 0.2 * s, 0.55 * s)
    _bubble(d, cx + 0.5 * s, cy + 0.2 * s, 0.55 * s, GOLD)
    _dot(d, cx - 0.5 * s, cy - 0.2 * s, 0.1 * s, SKY)
    _dot(d, cx + 0.5 * s, cy + 0.2 * s, 0.1 * s, RED)
    txt(d, cx, cy - 0.85 * s, '2', 44)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_diptych(d, cx, cy, s):
    # two panels hinged together: a folding pair of pictures
    d.rectangle([cx - 0.9 * s, cy - 0.8 * s, cx - 0.05 * s, cy + 0.8 * s],
                fill=WHITE)
    d.rectangle([cx + 0.05 * s, cy - 0.8 * s, cx + 0.9 * s, cy + 0.8 * s],
                fill=GOLD)
    d.line([(cx, cy - 0.8 * s), (cx, cy + 0.8 * s)], fill=NAVY, width=6)
    sun(d, cx - 0.48 * s, cy - 0.3 * s, 0.2 * s)
    moon(d, cx + 0.48 * s, cy - 0.3 * s, 0.2 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_digamy(d, cx, cy, s):
    # a second marriage: two rings linked together
    ring(d, cx - 0.35 * s, cy - 0.1 * s, 0.55 * s, GOLD, 8)
    ring(d, cx + 0.35 * s, cy + 0.1 * s, 0.55 * s, WHITE, 8)
    heart(d, cx, cy - 0.7 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ dys- video
def _w_dysfunction(d, cx, cy, s):
    # not working as it should: a gear crossed out in red
    gear(d, cx, cy, 0.75 * s, WHITE)
    redx(d, cx, cy, 0.6 * s, RED, 12)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dyslexia(d, cx, cy, s):
    # words that will not stay in order: a book of jumbled wavy lines
    book(d, cx - 0.15 * s, cy - 0.05 * s, 0.85 * s)
    for i, dy in enumerate((-0.4, -0.1, 0.2)):
        pts = []
        for k in range(13):
            t = k / 12
            x = cx - 0.55 * s + t * 0.6 * s
            y = cy + dy * s + 0.05 * s * math.sin(t * math.pi * 3)
            pts.append((x, y))
        d.line(pts, fill=RED if i == 1 else NAVY, width=5, joint='curve')
    redx(d, cx + 0.8 * s, cy - 0.6 * s, 0.28 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_dystopia(d, cx, cy, s):
    # a dark, broken future city: black towers under a cold moon
    buildings(d, cx - 0.55 * s, cy + 0.25 * s, 0.5 * s, WHITE)
    buildings(d, cx + 0.5 * s, cy + 0.3 * s, 0.45 * s, SKY)
    moon(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    d.line([(cx - 0.5 * s, cy - 0.4 * s), (cx - 0.2 * s, cy - 0.1 * s),
            (cx - 0.45 * s, cy + 0.2 * s)], fill=RED, width=6,
           joint='curve')
    _dot(d, cx - 0.9 * s, cy - 0.85 * s, 0.09 * s, RED)
    _dot(d, cx + 0.1 * s, cy - 0.9 * s, 0.08 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ dys- added
def _w_dyspepsia(d, cx, cy, s):
    # the stomach will not settle: a figure, a red mark on the belly
    figure(d, cx - 0.15 * s, cy + 0.15 * s, 0.75 * s, WHITE)
    _frown(d, cx - 0.15 * s, cy + 0.15 * s, 0.75 * s)
    _dot(d, cx - 0.15 * s, cy + 0.35 * s, 0.16 * s, RED)
    cup(d, cx + 0.8 * s, cy - 0.45 * s, 0.35 * s)
    redx(d, cx + 0.8 * s, cy - 0.45 * s, 0.25 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dyspnea(d, cx, cy, s):
    # hard to breathe: a figure, the air blocked by a red bar
    figure(d, cx - 0.2 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.2 * s, cy + 0.2 * s, 0.7 * s)
    wind_lines(d, cx + 0.65 * s, cy - 0.5 * s, 0.35 * s, direction=1,
               color=SKY)
    d.rectangle([cx + 0.45 * s, cy - 0.85 * s, cx + 0.65 * s, cy + 0.85 * s],
                fill=RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dysphagia(d, cx, cy, s):
    # hard to swallow: a cup whose way down is blocked
    cup(d, cx - 0.25 * s, cy - 0.45 * s, 0.7 * s)
    arrow_down(d, cx - 0.25 * s, cy + 0.1 * s, cy + 0.6 * s, GOLD, w=7)
    redx(d, cx - 0.25 * s, cy + 0.35 * s, 0.3 * s, RED, 10)
    figure(d, cx + 0.75 * s, cy + 0.4 * s, 0.5 * s, WHITE)
    _frown(d, cx + 0.75 * s, cy + 0.4 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_dysphasia(d, cx, cy, s):
    # words will not come out: a speech bubble crossed out
    _bubble(d, cx - 0.15 * s, cy - 0.2 * s, 0.85 * s)
    redx(d, cx - 0.15 * s, cy - 0.2 * s, 0.5 * s, RED, 11)
    figure(d, cx + 0.75 * s, cy + 0.6 * s, 0.45 * s, WHITE)
    _frown(d, cx + 0.75 * s, cy + 0.6 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dysuria(d, cx, cy, s):
    # painful to pass water: a drop crossed out in red
    drop(d, cx - 0.2 * s, cy - 0.15 * s, 0.6 * s, SKY)
    redx(d, cx - 0.2 * s, cy - 0.15 * s, 0.45 * s, RED, 11)
    figure(d, cx + 0.75 * s, cy + 0.45 * s, 0.5 * s, WHITE)
    _frown(d, cx + 0.75 * s, cy + 0.45 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dystrophy(d, cx, cy, s):
    # wasting away for lack of nourishment: a wilting sprout
    d.line([(cx - 0.4 * s, cy + 0.85 * s), (cx - 0.55 * s, cy + 0.1 * s)],
           fill=GREEN, width=7)
    d.ellipse([cx - 0.85 * s, cy - 0.15 * s, cx - 0.35 * s, cy + 0.15 * s],
              fill=GREEN)
    d.ellipse([cx - 0.5 * s, cy - 0.35 * s, cx - 0.2 * s, cy - 0.05 * s],
              fill=SKY)
    redx(d, cx + 0.55 * s, cy - 0.5 * s, 0.35 * s, RED, 10)
    figure(d, cx + 0.6 * s, cy + 0.5 * s, 0.45 * s, WHITE)
    _frown(d, cx + 0.6 * s, cy + 0.5 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dysentery(d, cx, cy, s):
    # a gut infection: a figure with red spots and a drop
    figure(d, cx - 0.2 * s, cy + 0.15 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.2 * s, cy + 0.15 * s, 0.7 * s)
    _dot(d, cx - 0.2 * s, cy + 0.4 * s, 0.12 * s, RED)
    _dot(d, cx + 0.55 * s, cy - 0.55 * s, 0.1 * s, RED)
    _dot(d, cx + 0.85 * s, cy - 0.2 * s, 0.1 * s, RED)
    drop(d, cx + 0.8 * s, cy + 0.6 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dyspraxia(d, cx, cy, s):
    # movements that will not coordinate: a figure on a wobbly path
    pts = []
    for k in range(25):
        t = k / 24
        x = cx - 1.0 * s + t * 2.0 * s
        y = cy + 0.75 * s + 0.12 * s * math.sin(t * math.pi * 3)
        pts.append((x, y))
    d.line(pts, fill=GOLD, width=7, joint='curve')
    figure(d, cx, cy + 0.05 * s, 0.6 * s, WHITE)
    _frown(d, cx, cy + 0.05 * s, 0.6 * s)
    redx(d, cx + 0.9 * s, cy - 0.65 * s, 0.28 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)

# ------------------------------------------------------------------ thumbnails
def _p_prefix_pre1_ambi(d, cx, cy, s):
    """ambi- thumbnail: both ways — two arrows pointing apart."""
    arrow_left(d, cx + 0.2 * s, cx - 1.25 * s, cy - 0.35 * s, SKY, w=9)
    arrow_right(d, cx - 0.2 * s, cx + 1.25 * s, cy + 0.35 * s, GOLD, w=9)
    _dot(d, cx, cy - 0.95 * s, 0.1 * s, RED)


def _p_prefix_pre1_arch(d, cx, cy, s):
    """arch- thumbnail: chief / highest — a big gold crown."""
    _crown(d, cx, cy + 0.1 * s, 1.0 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_pre1_be(d, cx, cy, s):
    """be- thumbnail: around — a figure ringed all around."""
    figure(d, cx, cy + 0.1 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.1 * s, 0.7 * s)
    ring(d, cx, cy + 0.1 * s, 1.05 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _p_prefix_pre1_cata(d, cx, cy, s):
    """cata- thumbnail: down — a gold arrow plunging down."""
    d.line([(cx - 1.0 * s, cy - 0.55 * s), (cx + 1.0 * s, cy - 0.55 * s)],
           fill=WHITE, width=8)
    arrow_down(d, cx, cy - 0.55 * s, cy + 1.0 * s, GOLD, w=9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_pre1_di(d, cx, cy, s):
    """di- thumbnail: two — a big '2' with two dots."""
    txt(d, cx, cy - 0.1 * s, '2', 200)
    _dot(d, cx - 0.75 * s, cy + 0.8 * s, 0.12 * s, SKY)
    _dot(d, cx + 0.75 * s, cy + 0.8 * s, 0.12 * s, WHITE)


def _p_prefix_pre1_dys(d, cx, cy, s):
    """dys- thumbnail: bad / broken — a gear crossed out."""
    gear(d, cx, cy, 0.85 * s, WHITE)
    redx(d, cx, cy, 0.65 * s, RED, 13)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ registry
PICTOS = {
    'ambiguous': _w_ambiguous, 'ambivalent': _w_ambivalent,
    'ambiguity': _w_ambiguity, 'ambidextrous': _w_ambidextrous,
    'ambient': _w_ambient, 'ambivert': _w_ambivert,
    'ambition': _w_ambition,
    'architectural': _w_architectural, 'archipelago': _w_archipelago,
    'architect': _w_architect, 'patriarch': _w_patriarch,
    'matriarch': _w_matriarch, 'hierarchy': _w_hierarchy,
    'anarchy': _w_anarchy, 'archbishop': _w_archbishop,
    'archetype': _w_archetype, 'archive': _w_archive,
    'bewilder': _w_bewilder, 'belittle': _w_belittle,
    'befriend': _w_befriend, 'beloved': _w_beloved,
    'besiege': _w_besiege, 'beside': _w_beside,
    'betray': _w_betray, 'beware': _w_beware,
    'bedazzle': _w_bedazzle, 'behead': _w_behead,
    'bejewel': _w_bejewel, 'bemuse': _w_bemuse,
    'catastrophe': _w_catastrophe, 'catalogue': _w_catalogue,
    'catalyst': _w_catalyst, 'catacomb': _w_catacomb,
    'catapult': _w_catapult, 'cataract': _w_cataract,
    'cataclysm': _w_cataclysm, 'catatonic': _w_catatonic,
    'cataclasm': _w_cataclasm, 'cataphoresis': _w_cataphoresis,
    'dilemma': _w_dilemma, 'dichotomy': _w_dichotomy,
    'dioxide': _w_dioxide, 'digraph': _w_digraph,
    'diphthong': _w_diphthong, 'dimetric': _w_dimetric,
    'diatomic': _w_diatomic, 'disyllable': _w_disyllable,
    'diptych': _w_diptych, 'digamy': _w_digamy,
    'dysfunction': _w_dysfunction, 'dyslexia': _w_dyslexia,
    'dystopia': _w_dystopia, 'dyspepsia': _w_dyspepsia,
    'dyspnea': _w_dyspnea, 'dysphagia': _w_dysphagia,
    'dysphasia': _w_dysphasia, 'dysuria': _w_dysuria,
    'dystrophy': _w_dystrophy, 'dysentery': _w_dysentery,
    'dyspraxia': _w_dyspraxia,
    'prefix-pre1-ambi': _p_prefix_pre1_ambi,
    'prefix-pre1-arch': _p_prefix_pre1_arch,
    'prefix-pre1-be': _p_prefix_pre1_be,
    'prefix-pre1-cata': _p_prefix_pre1_cata,
    'prefix-pre1-di': _p_prefix_pre1_di,
    'prefix-pre1-dys': _p_prefix_pre1_dys,
}
