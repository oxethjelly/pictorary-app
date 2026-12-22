#!/usr/bin/env python3
"""Pictograms for Pictorary Batch 1 group 2: suffixes -er/-or and -ly.

46 words (20 added -er/-or, 3 video -er/-or, 20 added -ly, 3 video -ly)
+ 2 thumbnails (prefix-suf-er-or, prefix-suf-ly).

Style: same flat pictogram style as picto_v11/picto_v12 (navy +
gold/white/sky/red/green, faceless, no busy background). Reuses
picto_v11 helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.

-er/-or person words = figure + the relevant object/action, so each
person is distinguishable by its object. -ly adverbs = the base
action/scene + motion lines / manner cue.

Each fn(d, cx, cy, s): draws one meaning-picture centred at (cx, cy).
s is the half-width unit; the picture spans roughly cx +/- 1.6*s.

Render: tools/render_v14_eror_ly.py (same crop/pad/resize as render_v12).
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import picto_v11 as V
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


# ------------------------------------------------------------------ helpers
def _arms_up(d, cx, cy, s, color=WHITE):
    """Two raised arms from the figure's shoulders."""
    d.line([(cx - 0.3 * s, cy - 0.2 * s), (cx - 0.75 * s, cy - 0.75 * s)],
           fill=color, width=max(5, int(0.07 * s)))
    d.line([(cx + 0.3 * s, cy - 0.2 * s), (cx + 0.75 * s, cy - 0.75 * s)],
           fill=color, width=max(5, int(0.07 * s)))


def _arms_out(d, cx, cy, s, color=WHITE):
    d.line([(cx - 0.3 * s, cy - 0.1 * s), (cx - 0.8 * s, cy - 0.35 * s)],
           fill=color, width=max(5, int(0.07 * s)))
    d.line([(cx + 0.3 * s, cy - 0.1 * s), (cx + 0.8 * s, cy - 0.35 * s)],
           fill=color, width=max(5, int(0.07 * s)))


def _sound_arcs(d, cx, cy, s, color=GOLD, radii=(0.3, 0.55, 0.8), w=6):
    for r in radii:
        d.arc([cx - r * s, cy - r * s, cx + r * s, cy + r * s],
              start=300, end=60, fill=color, width=w)


def _ball(d, cx, cy, r, color=WHITE):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=7)
    d.polygon([(cx, cy - 0.35 * r), (cx + 0.33 * r, cy - 0.1 * r),
               (cx + 0.2 * r, cy + 0.3 * r), (cx - 0.2 * r, cy + 0.3 * r),
               (cx - 0.33 * r, cy - 0.1 * r)], fill=GOLD)
    d.line([(cx, cy - r), (cx, cy - 0.35 * r)], fill=color, width=5)
    d.line([(cx + 0.33 * r, cy - 0.1 * r), (cx + r, cy - 0.3 * r)],
           fill=color, width=5)
    d.line([(cx - 0.33 * r, cy - 0.1 * r), (cx - r, cy - 0.3 * r)],
           fill=color, width=5)


def _wheel(d, cx, cy, r, color=WHITE):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=7)
    d.ellipse([cx - 0.18 * r, cy - 0.18 * r, cx + 0.18 * r, cy + 0.18 * r],
              fill=GOLD)
    for ang in (90, 210, 330):
        a = math.radians(ang)
        d.line([(cx, cy), (cx + math.cos(a) * 0.85 * r,
                           cy - math.sin(a) * 0.85 * r)],
               fill=color, width=6)


def _loaf(d, cx, cy, s, color=GOLD):
    d.rounded_rectangle([cx - 0.75 * s, cy - 0.35 * s, cx + 0.75 * s,
                         cy + 0.35 * s], radius=int(0.3 * s), fill=color)
    for dx in (-0.35, 0.0, 0.35):
        d.line([(cx + (dx - 0.12) * s, cy - 0.15 * s),
                (cx + (dx + 0.12) * s, cy + 0.15 * s)], fill=WHITE, width=5)


def _wheat(d, cx, cy, s, color=GOLD):
    d.line([(cx, cy + 0.9 * s), (cx, cy - 0.7 * s)], fill=color, width=6)
    for i, y in enumerate((-0.55, -0.25, 0.05, 0.35)):
        d.ellipse([cx - 0.28 * s, cy + y * s - 0.1 * s,
                   cx - 0.02 * s, cy + y * s + 0.1 * s], fill=color)
        d.ellipse([cx + 0.02 * s, cy + y * s - 0.1 * s,
                   cx + 0.28 * s, cy + y * s + 0.1 * s], fill=color)
    d.ellipse([cx - 0.12 * s, cy - 0.85 * s, cx + 0.12 * s, cy - 0.55 * s],
              fill=color)


def _brush(d, cx, cy, s, color=GOLD):
    d.line([(cx - 0.5 * s, cy + 0.6 * s), (cx + 0.2 * s, cy - 0.3 * s)],
           fill=color, width=8)
    d.polygon([(cx + 0.2 * s, cy - 0.3 * s), (cx + 0.55 * s, cy - 0.75 * s),
               (cx + 0.75 * s, cy - 0.35 * s)], fill=WHITE)
    d.ellipse([cx + 0.45 * s - 0.1 * s, cy - 0.75 * s - 0.1 * s,
               cx + 0.45 * s + 0.1 * s, cy - 0.75 * s + 0.1 * s], fill=RED)


def _palette(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD)
    d.ellipse([cx + 0.45 * r, cy + 0.15 * r, cx + 0.75 * r, cy + 0.45 * r],
              fill=NAVY)
    for (dx, dy, c) in ((-0.45, -0.4, RED), (0.15, -0.55, SKY),
                        (0.55, -0.15, GREEN), (-0.55, 0.25, WHITE)):
        d.ellipse([cx + (dx - 0.16) * r, cy + (dy - 0.16) * r,
                   cx + (dx + 0.16) * r, cy + (dy + 0.16) * r], fill=c)


def _mic(d, cx, cy, s, color=WHITE):
    d.ellipse([cx - 0.3 * s, cy - 0.7 * s, cx + 0.3 * s, cy - 0.1 * s],
              fill=color)
    d.line([(cx, cy - 0.1 * s), (cx, cy + 0.55 * s)], fill=color, width=8)
    d.arc([cx - 0.3 * s, cy + 0.15 * s, cx + 0.3 * s, cy + 0.75 * s],
          start=0, end=180, fill=GOLD, width=6)


def _bolt(d, cx, cy, s, color=GOLD):
    d.polygon([(cx + 0.2 * s, cy - 0.9 * s), (cx - 0.4 * s, cy + 0.1 * s),
               (cx - 0.05 * s, cy + 0.1 * s), (cx - 0.2 * s, cy + 0.9 * s),
               (cx + 0.4 * s, cy - 0.1 * s), (cx + 0.05 * s, cy - 0.1 * s)],
              fill=color)


def _feather_small(d, cx, cy, s, color=WHITE):
    """Small drifting feather, tilted, with a visible stem."""
    d.polygon([(cx - 0.1 * s, cy - 0.5 * s), (cx + 0.4 * s, cy - 0.35 * s),
               (cx + 0.45 * s, cy + 0.15 * s), (cx + 0.1 * s, cy + 0.5 * s),
               (cx - 0.25 * s, cy + 0.25 * s), (cx - 0.3 * s, cy - 0.2 * s)],
              fill=color)
    d.line([(cx - 0.05 * s, cy - 0.45 * s), (cx + 0.1 * s, cy + 0.45 * s)],
           fill=SKY, width=4)


def _snail(d, cx, cy, s):
    d.rounded_rectangle([cx - 1.0 * s, cy + 0.35 * s, cx + 1.0 * s,
                         cy + 0.7 * s], radius=int(0.15 * s), fill=GOLD)
    d.ellipse([cx - 0.55 * s, cy - 0.55 * s, cx + 0.55 * s, cy + 0.55 * s],
              outline=WHITE, width=8)
    d.arc([cx - 0.3 * s, cy - 0.3 * s, cx + 0.3 * s, cy + 0.3 * s],
          start=0, end=300, fill=WHITE, width=6)
    d.line([(cx + 0.85 * s, cy + 0.35 * s), (cx + 0.85 * s, cy - 0.15 * s)],
           fill=GOLD, width=6)
    d.ellipse([cx + 0.75 * s - 0.09 * s, cy - 0.25 * s,
               cx + 0.75 * s + 0.09 * s, cy - 0.07 * s], fill=WHITE)
    d.ellipse([cx + 0.95 * s - 0.09 * s, cy - 0.25 * s,
               cx + 0.95 * s + 0.09 * s, cy - 0.07 * s], fill=WHITE)


def _mountain(d, cx, cy, s, color=GREEN):
    d.polygon([(cx - 1.1 * s, cy + 0.9 * s), (cx, cy - 0.9 * s),
               (cx + 1.1 * s, cy + 0.9 * s)], fill=color)
    d.polygon([(cx - 0.35 * s, cy - 0.35 * s), (cx, cy - 0.9 * s),
               (cx + 0.35 * s, cy - 0.35 * s)], fill=WHITE)


def _clapper(d, cx, cy, s):
    d.rectangle([cx - 0.85 * s, cy - 0.3 * s, cx + 0.85 * s, cy + 0.6 * s],
                fill=WHITE)
    d.polygon([(cx - 0.85 * s, cy - 0.75 * s), (cx + 0.85 * s, cy - 0.75 * s),
               (cx + 0.85 * s, cy - 0.3 * s), (cx - 0.85 * s, cy - 0.3 * s)],
              fill=GOLD)
    for i in range(3):
        x0 = cx - 0.85 * s + i * 0.57 * s
        d.polygon([(x0, cy - 0.3 * s), (x0 + 0.28 * s, cy - 0.3 * s),
                   (x0 + 0.57 * s, cy - 0.75 * s),
                   (x0 + 0.28 * s, cy - 0.75 * s)], fill=NAVY)


def _rain(d, cx, cy, s, color=SKY, w=7, drops=((-0.7, 0.15), (-0.25, 0.35),
                                               (0.2, 0.15), (0.65, 0.35))):
    for dx, dy in drops:
        d.line([(cx + dx * s, cy + dy * s),
                (cx + dx * s, cy + (dy + 0.45) * s)], fill=color, width=w)


def _hard_hat(d, cx, cy, s, color=GOLD):
    """Hard hat sitting on a figure head centred at (cx, cy)."""
    d.pieslice([cx - 0.34 * s, cy - 1.05 * s, cx + 0.34 * s, cy - 0.35 * s],
               start=180, end=360, fill=color)
    d.rectangle([cx - 0.42 * s, cy - 0.62 * s, cx + 0.42 * s, cy - 0.52 * s],
                fill=color)


# ---------------------------------------------------------------- -er/-or
def _w_actor(d, cx, cy, s):
    figure(d, cx - 0.15 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    _arms_up(d, cx - 0.15 * s, cy + 0.15 * s, 0.8 * s)
    star(d, cx - 0.15 * s, cy - 0.85 * s, 0.28 * s)
    d.polygon([(cx - 1.35 * s, cy - 0.95 * s), (cx - 0.75 * s, cy - 0.95 * s),
               (cx - 0.95 * s, cy + 0.95 * s), (cx - 1.35 * s, cy + 0.95 * s)],
              fill=RED)
    d.polygon([(cx + 0.75 * s, cy - 0.95 * s), (cx + 1.35 * s, cy - 0.95 * s),
               (cx + 1.35 * s, cy + 0.95 * s), (cx + 0.95 * s, cy + 0.95 * s)],
              fill=RED)


def _w_player(d, cx, cy, s):
    figure(d, cx - 0.25 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    _arms_out(d, cx - 0.25 * s, cy + 0.1 * s, 0.8 * s)
    _ball(d, cx + 0.85 * s, cy + 0.55 * s, 0.38 * s)
    d.line([(cx - 1.25 * s, cy + 0.85 * s), (cx + 1.25 * s, cy + 0.85 * s)],
           fill=GREEN, width=8)


def _w_runner(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    wind_lines(d, cx + 0.45 * s, cy - 0.3 * s, 0.7 * s)
    arrow_right(d, cx - 0.9 * s, cx + 1.15 * s, cy + 0.75 * s, GOLD, w=7)
    d.line([(cx - 1.1 * s, cy + 0.9 * s), (cx + 1.1 * s, cy + 0.9 * s)],
           fill=GREEN, width=6)


def _w_swimmer(d, cx, cy, s):
    figure(d, cx - 0.1 * s, cy - 0.45 * s, 0.62 * s, WHITE)
    _arms_out(d, cx - 0.1 * s, cy - 0.45 * s, 0.62 * s)
    waves(d, cx, cy + 0.45 * s, 0.95 * s)
    d.ellipse([cx - 0.35 * s, cy - 0.95 * s, cx + 0.15 * s, cy - 0.75 * s],
              fill=GOLD)


def _w_driver(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    _wheel(d, cx + 0.75 * s, cy + 0.25 * s, 0.45 * s)
    road_h(d, cx + 0.15 * s, cy + 0.85 * s, 0.85 * s)


def _w_writer(d, cx, cy, s):
    figure(d, cx - 0.45 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    pencil(d, cx + 0.75 * s, cy - 0.25 * s, 0.55 * s)
    for i, y in enumerate((0.35, 0.6, 0.85)):
        d.line([(cx + 0.35 * s, cy + y * s), (cx + 1.25 * s, cy + y * s)],
               fill=SKY, width=5)


def _w_painter(d, cx, cy, s):
    figure(d, cx - 0.4 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    _brush(d, cx + 0.75 * s, cy - 0.1 * s, 0.55 * s)
    _palette(d, cx + 0.7 * s, cy + 0.6 * s, 0.32 * s)


def _w_baker(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    d.ellipse([cx - 0.62 * s, cy - 0.72 * s, cx - 0.08 * s, cy - 0.45 * s],
              fill=WHITE)
    d.ellipse([cx - 0.5 * s, cy - 0.82 * s, cx - 0.2 * s, cy - 0.55 * s],
              fill=WHITE)
    _loaf(d, cx + 0.7 * s, cy + 0.35 * s, 0.5 * s)
    _wheat(d, cx + 1.15 * s, cy - 0.35 * s, 0.35 * s)


def _w_farmer(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    _wheat(d, cx + 0.65 * s, cy - 0.1 * s, 0.55 * s)
    d.rectangle([cx - 0.1 * s, cy + 0.65 * s, cx + 1.3 * s, cy + 0.85 * s],
                fill=GREEN)
    sprout(d, cx + 1.05 * s, cy + 0.45 * s, 0.3 * s)


def _w_dancer(d, cx, cy, s):
    figure(d, cx - 0.15 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    _arms_up(d, cx - 0.15 * s, cy + 0.15 * s, 0.8 * s)
    music_note(d, cx + 0.85 * s, cy - 0.5 * s, 0.5 * s)
    music_note(d, cx + 1.0 * s, cy + 0.35 * s, 0.35 * s, SKY)
    star(d, cx - 1.05 * s, cy - 0.6 * s, 0.2 * s)


def _w_worker(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    _hard_hat(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s)
    box(d, cx + 0.75 * s, cy + 0.3 * s, 0.5 * s, GOLD)
    d.rectangle([cx + 0.35 * s, cy - 0.75 * s, cx + 1.15 * s, cy - 0.6 * s],
                fill=SKY)


def _w_reader(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    book(d, cx + 0.7 * s, cy + 0.05 * s, 0.55 * s)
    d.line([(cx + 0.45 * s, cy - 0.05 * s), (cx + 0.65 * s, cy - 0.05 * s)],
           fill=SKY, width=4)
    d.line([(cx + 0.75 * s, cy - 0.05 * s), (cx + 0.95 * s, cy - 0.05 * s)],
           fill=SKY, width=4)


def _w_winner(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    _arms_up(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s)
    trophy(d, cx + 0.8 * s, cy - 0.1 * s, 0.55 * s)
    star(d, cx + 0.85 * s, cy - 0.85 * s, 0.22 * s)


def _w_speaker(d, cx, cy, s):
    figure(d, cx - 0.4 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    speech(d, cx + 0.65 * s, cy - 0.4 * s, 0.6 * s)
    _sound_arcs(d, cx + 0.65 * s, cy - 0.4 * s, 0.6 * s,
                radii=(0.35, 0.6), w=5)


def _w_climber(d, cx, cy, s):
    _mountain(d, cx + 0.15 * s, cy + 0.05 * s, 0.85 * s)
    figure(d, cx - 0.55 * s, cy - 0.35 * s, 0.5 * s, WHITE)
    flag(d, cx + 0.15 * s, cy - 0.55 * s, 0.4 * s, GOLD)


def _w_inventor(d, cx, cy, s):
    figure(d, cx, cy + 0.25 * s, 0.75 * s, WHITE)
    bulb(d, cx, cy - 0.75 * s, 0.45 * s)
    for ang in (-50, -25, 0, 25, 50):
        a = math.radians(ang)
        x0 = cx + math.sin(a) * 0.55 * s
        y0 = cy - 0.75 * s - math.cos(a) * 0.55 * s
        x1 = cx + math.sin(a) * 0.8 * s
        y1 = cy - 0.75 * s - math.cos(a) * 0.8 * s
        d.line([(x0, y0), (x1, y1)], fill=GOLD, width=5)


def _w_director(d, cx, cy, s):
    figure(d, cx - 0.45 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    _clapper(d, cx + 0.65 * s, cy - 0.05 * s, 0.5 * s)
    star(d, cx + 0.7 * s, cy - 0.85 * s, 0.2 * s)


def _w_sailor(d, cx, cy, s):
    figure(d, cx - 0.1 * s, cy - 0.35 * s, 0.6 * s, WHITE)
    d.rectangle([cx - 0.38 * s, cy - 0.85 * s, cx + 0.18 * s, cy - 0.72 * s],
                fill=SKY)
    boat(d, cx, cy + 0.35 * s, 0.8 * s)
    waves(d, cx, cy + 0.8 * s, 0.9 * s, n=2)


def _w_creator(d, cx, cy, s):
    figure(d, cx - 0.3 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    d.line([(cx + 0.35 * s, cy - 0.3 * s), (cx + 0.9 * s, cy - 0.85 * s)],
           fill=GOLD, width=7)
    star(d, cx + 0.95 * s, cy - 0.85 * s, 0.3 * s)
    star(d, cx + 0.45 * s, cy + 0.55 * s, 0.2 * s, SKY)
    _palette(d, cx + 0.85 * s, cy + 0.55 * s, 0.28 * s)


def _w_conductor(d, cx, cy, s):
    figure(d, cx - 0.3 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    d.line([(cx + 0.15 * s, cy - 0.35 * s), (cx + 0.85 * s, cy - 0.9 * s)],
           fill=GOLD, width=7)
    music_note(d, cx + 0.85 * s, cy - 0.15 * s, 0.45 * s)
    music_note(d, cx + 1.05 * s, cy + 0.5 * s, 0.3 * s, SKY)


def _w_teacher(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    d.polygon([(cx - 0.39 * s, cy - 0.12 * s), (cx - 0.31 * s, cy - 0.12 * s),
               (cx - 0.35 * s, cy + 0.2 * s)], fill=GOLD)
    book(d, cx + 0.65 * s, cy + 0.15 * s, 0.5 * s)
    speech(d, cx + 0.7 * s, cy - 0.65 * s, 0.45 * s)


def _w_singer(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    _mic(d, cx + 0.7 * s, cy + 0.05 * s, 0.55 * s)
    music_note(d, cx + 0.95 * s, cy - 0.75 * s, 0.4 * s)
    _sound_arcs(d, cx + 0.7 * s, cy + 0.05 * s, 0.55 * s,
                radii=(0.55, 0.8), w=5)


def _w_visitor(d, cx, cy, s):
    figure(d, cx - 0.45 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    house(d, cx + 0.7 * s, cy + 0.1 * s, 0.55 * s)
    bag(d, cx + 0.15 * s, cy + 0.6 * s, 0.35 * s)
    arrow_right(d, cx - 0.05 * s, cx + 0.35 * s, cy - 0.6 * s, GOLD, w=6)


# ---------------------------------------------------------------- -ly
def _w_loudly(d, cx, cy, s):
    figure(d, cx - 0.45 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    megaphone(d, cx + 0.35 * s, cy - 0.15 * s, 0.6 * s)
    _sound_arcs(d, cx + 0.75 * s, cy - 0.15 * s, 0.6 * s,
                radii=(0.35, 0.6, 0.85), w=7)


def _w_quietly(d, cx, cy, s):
    figure(d, cx - 0.45 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    speech(d, cx + 0.65 * s, cy - 0.35 * s, 0.5 * s)
    _sound_arcs(d, cx + 0.65 * s, cy - 0.35 * s, 0.5 * s,
                radii=(0.35,), w=4)
    moon(d, cx + 0.85 * s, cy - 0.85 * s, 0.22 * s)


def _w_happily(d, cx, cy, s):
    figure(d, cx, cy + 0.15 * s, 0.8 * s, WHITE)
    _arms_up(d, cx, cy + 0.15 * s, 0.8 * s)
    sun(d, cx - 0.95 * s, cy - 0.65 * s, 0.32 * s)
    heart(d, cx + 0.95 * s, cy - 0.65 * s, 0.32 * s)


def _w_sadly(d, cx, cy, s):
    figure(d, cx - 0.1 * s, cy + 0.2 * s, 0.75 * s, SKY)
    cloud(d, cx + 0.15 * s, cy - 0.7 * s, 0.6 * s, SKY)
    _rain(d, cx + 0.15 * s, cy - 0.35 * s, 0.6 * s,
          drops=((-0.5, 0.0), (0.0, 0.15), (0.5, 0.0)))
    d.ellipse([cx - 0.9 * s, cy + 0.8 * s, cx + 0.9 * s, cy + 0.95 * s],
              fill=SKY)


def _w_easily(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    check(d, cx + 0.7 * s, cy - 0.1 * s, 0.55 * s)
    star(d, cx + 0.85 * s, cy - 0.8 * s, 0.22 * s)
    star(d, cx + 0.3 * s, cy + 0.65 * s, 0.18 * s, SKY)


def _w_carefully(d, cx, cy, s):
    figure(d, cx - 0.45 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    eye(d, cx + 0.65 * s, cy - 0.45 * s, 0.45 * s)
    box(d, cx + 0.65 * s, cy + 0.45 * s, 0.4 * s, GOLD)
    d.line([(cx + 0.05 * s, cy - 0.45 * s), (cx + 0.25 * s, cy - 0.45 * s)],
           fill=GOLD, width=5)


def _w_safely(d, cx, cy, s):
    figure(d, cx - 0.1 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    shield(d, cx - 0.1 * s, cy - 0.45 * s, 0.55 * s)
    check(d, cx + 0.85 * s, cy + 0.5 * s, 0.4 * s)


def _w_suddenly(d, cx, cy, s):
    figure(d, cx - 0.5 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    _bolt(d, cx + 0.65 * s, cy - 0.1 * s, 0.55 * s)
    star(d, cx + 0.95 * s, cy - 0.8 * s, 0.2 * s)
    star(d, cx + 0.35 * s, cy - 0.85 * s, 0.15 * s)


def _w_angrily(d, cx, cy, s):
    figure(d, cx, cy + 0.15 * s, 0.8 * s, RED)
    for dx in (-0.18, 0.0, 0.18):
        pts = []
        for k in range(13):
            t = k / 12
            pts.append((cx + (dx + 0.12 * math.sin(t * math.pi * 2)) * s,
                        cy - 0.7 * s - t * 0.45 * s))
        d.line(pts, fill=ORANGE, width=6, joint='curve')
    star(d, cx + 0.95 * s, cy - 0.7 * s, 0.25 * s)
    d.line([(cx - 1.0 * s, cy + 0.75 * s), (cx + 1.0 * s, cy + 0.75 * s)],
           fill=RED, width=6)


def _w_softly(d, cx, cy, s):
    figure(d, cx - 0.5 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    _feather_small(d, cx + 0.6 * s, cy - 0.35 * s, 0.7 * s)
    heart(d, cx + 0.85 * s, cy + 0.6 * s, 0.25 * s, CREAM)


def _w_brightly(d, cx, cy, s):
    sun(d, cx, cy - 0.15 * s, 0.55 * s)
    for ang in (-70, -35, 0, 35, 70):
        a = math.radians(ang)
        x0 = cx + math.sin(a) * 0.8 * s
        y0 = cy - 0.15 * s - math.cos(a) * 0.8 * s
        x1 = cx + math.sin(a) * 1.15 * s
        y1 = cy - 0.15 * s - math.cos(a) * 1.15 * s
        d.line([(x0, y0), (x1, y1)], fill=GOLD, width=7)
    d.line([(cx - 1.2 * s, cy + 0.75 * s), (cx + 1.2 * s, cy + 0.75 * s)],
           fill=WHITE, width=6)
    sprout(d, cx - 0.7 * s, cy + 0.55 * s, 0.3 * s)


def _w_clearly(d, cx, cy, s):
    eye(d, cx - 0.3 * s, cy - 0.2 * s, 0.65 * s)
    _mountain(d, cx + 0.35 * s, cy + 0.45 * s, 0.55 * s)
    sun(d, cx + 0.95 * s, cy - 0.7 * s, 0.28 * s)
    check(d, cx - 0.95 * s, cy + 0.55 * s, 0.3 * s)


def _w_heavily(d, cx, cy, s):
    cloud(d, cx, cy - 0.55 * s, 0.85 * s)
    _rain(d, cx, cy - 0.2 * s, 0.9 * s, w=10,
          drops=((-0.7, 0.0), (-0.35, 0.15), (0.0, 0.0), (0.35, 0.15),
                 (0.7, 0.0)))
    d.ellipse([cx - 1.0 * s, cy + 0.75 * s, cx + 1.0 * s, cy + 0.95 * s],
              fill=SKY)


def _w_lightly(d, cx, cy, s):
    _feather_small(d, cx - 0.45 * s, cy - 0.45 * s, 0.7 * s)
    wind_lines(d, cx + 0.2 * s, cy + 0.3 * s, 0.8 * s)
    star(d, cx + 0.95 * s, cy - 0.7 * s, 0.18 * s)
    d.line([(cx - 1.2 * s, cy + 0.85 * s), (cx + 1.2 * s, cy + 0.85 * s)],
           fill=WHITE, width=5)


def _w_tightly(d, cx, cy, s):
    figure(d, cx - 0.55 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    d.line([(cx - 0.1 * s, cy - 0.1 * s), (cx + 0.9 * s, cy - 0.1 * s)],
           fill=GOLD, width=8)
    d.line([(cx + 0.9 * s, cy - 0.1 * s), (cx + 0.9 * s, cy + 0.55 * s)],
           fill=GOLD, width=8)
    d.ellipse([cx + 0.65 * s, cy - 0.35 * s, cx + 1.15 * s, cy + 0.15 * s],
              outline=GOLD, width=7)
    d.line([(cx + 0.7 * s, cy + 0.1 * s), (cx + 1.1 * s, cy - 0.3 * s)],
           fill=GOLD, width=6)
    d.ellipse([cx + 0.8 * s, cy - 0.2 * s, cx + 1.0 * s, cy + 0.0 * s],
              fill=GOLD)


def _w_politely(d, cx, cy, s):
    figure(d, cx - 0.45 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    arrow_down(d, cx - 0.45 * s, cy - 0.95 * s, cy - 0.55 * s, GOLD, w=6)
    heart(d, cx + 0.65 * s, cy - 0.35 * s, 0.4 * s)
    speech(d, cx + 0.7 * s, cy + 0.5 * s, 0.4 * s)


def _w_lovely(d, cx, cy, s):
    heart(d, cx, cy - 0.25 * s, 0.7 * s)
    for dx in (-0.85, 0.85):
        d.line([(cx + dx * s, cy + 0.3 * s), (cx + dx * s, cy + 0.9 * s)],
               fill=GREEN, width=5)
        d.ellipse([cx + (dx - 0.18) * s, cy + 0.05 * s,
                   cx + (dx + 0.18) * s, cy + 0.4 * s],
                  fill=RED if dx < 0 else ORANGE)
    sun(d, cx + 0.95 * s, cy - 0.8 * s, 0.25 * s)


def _w_lonely(d, cx, cy, s):
    figure(d, cx - 0.55 * s, cy + 0.1 * s, 0.6 * s, SKY)
    moon(d, cx + 0.75 * s, cy - 0.6 * s, 0.4 * s)
    star(d, cx + 0.95 * s, cy + 0.35 * s, 0.16 * s)
    d.line([(cx - 1.2 * s, cy + 0.85 * s), (cx + 1.2 * s, cy + 0.85 * s)],
           fill=WHITE, width=5)


def _w_lively(d, cx, cy, s):
    figure(d, cx - 0.85 * s, cy + 0.15 * s, 0.6 * s, WHITE)
    figure(d, cx, cy - 0.05 * s, 0.65 * s, GOLD)
    figure(d, cx + 0.85 * s, cy + 0.15 * s, 0.6 * s, SKY)
    _arms_up(d, cx, cy - 0.05 * s, 0.65 * s, GOLD)
    music_note(d, cx - 0.95 * s, cy - 0.7 * s, 0.35 * s)
    music_note(d, cx + 0.95 * s, cy - 0.7 * s, 0.35 * s, SKY)
    sun(d, cx, cy - 0.85 * s, 0.22 * s)


def _w_weekly(d, cx, cy, s):
    calendar(d, cx, cy - 0.1 * s, 0.85 * s)
    txt(d, cx, cy + 0.55 * s, '7', 0.5 * s, GOLD)
    for i in range(7):
        x = cx - 0.9 * s + i * 0.3 * s
        d.ellipse([x - 0.06 * s, cy + 0.85 * s, x + 0.06 * s, cy + 0.97 * s],
                  fill=GOLD if i == 0 else SKY)


def _w_quickly(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    wind_lines(d, cx + 0.45 * s, cy - 0.35 * s, 0.75 * s)
    wind_lines(d, cx + 0.45 * s, cy + 0.35 * s, 0.75 * s, direction=-1)
    arrow_right(d, cx - 0.9 * s, cx + 1.15 * s, cy + 0.8 * s, GOLD, w=7)


def _w_slowly(d, cx, cy, s):
    _snail(d, cx - 0.1 * s, cy + 0.1 * s, 0.7 * s)
    wind_lines(d, cx + 0.3 * s, cy - 0.75 * s, 0.6 * s, direction=-1)
    clock(d, cx + 0.9 * s, cy - 0.6 * s, 0.3 * s)


def _w_friendly(d, cx, cy, s):
    figure(d, cx - 0.6 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    figure(d, cx + 0.6 * s, cy + 0.1 * s, 0.7 * s, SKY)
    heart(d, cx, cy - 0.7 * s, 0.38 * s)
    d.line([(cx - 0.25 * s, cy + 0.15 * s), (cx + 0.25 * s, cy + 0.15 * s)],
           fill=GOLD, width=7)


# ---------------------------------------------------------------- thumbnails
def _p_prefix_suf_er_or(d, cx, cy, s):
    """-er/-or thumbnail: a figure with a gold star — 'a person who does'."""
    figure(d, cx, cy + 0.15 * s, 0.9 * s, WHITE)
    _arms_up(d, cx, cy + 0.15 * s, 0.9 * s)
    star(d, cx, cy - 0.85 * s, 0.3 * s)
    _ball(d, cx - 1.0 * s, cy + 0.55 * s, 0.28 * s)
    book(d, cx + 1.0 * s, cy + 0.55 * s, 0.3 * s)


def _p_prefix_suf_ly(d, cx, cy, s):
    """-ly thumbnail: motion lines + arrow — 'in the manner of'."""
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    wind_lines(d, cx + 0.35 * s, cy - 0.4 * s, 0.7 * s)
    wind_lines(d, cx + 0.35 * s, cy + 0.3 * s, 0.7 * s, direction=-1)
    arrow_right(d, cx - 1.1 * s, cx + 1.1 * s, cy + 0.85 * s, GOLD, w=7)


# ---------------------------------------------------------------- registry
PICTOS = {
    'actor': _w_actor, 'player': _w_player, 'runner': _w_runner,
    'swimmer': _w_swimmer, 'driver': _w_driver, 'writer': _w_writer,
    'painter': _w_painter, 'baker': _w_baker, 'farmer': _w_farmer,
    'dancer': _w_dancer, 'worker': _w_worker, 'reader': _w_reader,
    'winner': _w_winner, 'speaker': _w_speaker, 'climber': _w_climber,
    'inventor': _w_inventor, 'director': _w_director, 'sailor': _w_sailor,
    'creator': _w_creator, 'conductor': _w_conductor,
    'teacher': _w_teacher, 'singer': _w_singer, 'visitor': _w_visitor,
    'loudly': _w_loudly, 'quietly': _w_quietly, 'happily': _w_happily,
    'sadly': _w_sadly, 'easily': _w_easily, 'carefully': _w_carefully,
    'safely': _w_safely, 'suddenly': _w_suddenly, 'angrily': _w_angrily,
    'softly': _w_softly, 'brightly': _w_brightly, 'clearly': _w_clearly,
    'heavily': _w_heavily, 'lightly': _w_lightly, 'tightly': _w_tightly,
    'politely': _w_politely, 'lovely': _w_lovely, 'lonely': _w_lonely,
    'lively': _w_lively, 'weekly': _w_weekly,
    'quickly': _w_quickly, 'slowly': _w_slowly, 'friendly': _w_friendly,
    'prefix-suf-er-or': _p_prefix_suf_er_or,
    'prefix-suf-ly': _p_prefix_suf_ly,
}
