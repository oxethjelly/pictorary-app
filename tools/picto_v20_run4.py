#!/usr/bin/env python3
"""Pictograms for Pictorary — Batch 6 suffixes -some, -ory, -ese,
-ward, -tion, -able (Run 6D: 127 words + 6 thumbnails).

Style: same flat pictogram style as picto_v19_pre1_a
(navy + gold/white/sky/red/green/orange, faceless, no busy
background). Reuses picto_v12's helpers and the video module's
primitives (P.*). Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
the star() helper is not imported; small gold dots / plus marks are
used as accents instead.

Meanings follow tools/batch6-run4-clean.json exactly (video + added
words of each pack). Abstract / technical words are drawn as
symbolic core-meaning pictures (see comments).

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


def _minus(d, cx, cy, s, color=RED, w=10):
    d.line([(cx - 0.5 * s, cy), (cx + 0.5 * s, cy)], fill=color, width=w)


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


def _zigzag(d, x0, y0, x1, y1, color=RED, w=7, n=4):
    """Jagged line from (x0, y0) to (x1, y1): irritation / trouble."""
    pts = []
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        y = y0 + (y1 - y0) * t + (0.12 * abs(x1 - x0) if i % 2 else
                                 -0.12 * abs(x1 - x0))
        pts.append((x, y))
    d.line(pts, fill=color, width=w, joint='curve')


def _fig4(d, cx, cy, s):
    """Four figures in a row."""
    for i, c in enumerate((WHITE, GOLD, SKY, GREEN)):
        figure(d, cx + (i - 1.5) * 0.62 * s, cy, 0.42 * s, c)


def _compass(d, cx, cy, s):
    """Direction dial: ring + gold arrow to the right."""
    d.ellipse([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.9 * s],
              outline=WHITE, width=8)
    arrow_right(d, cx - 0.55 * s, cx + 0.75 * s, cy, GOLD, w=8)
    _dot(d, cx, cy, 0.12 * s, RED)


def _mountain(d, cx, cy, s, color=WHITE):
    """Snow-capped mountain triangle."""
    d.polygon([(cx - 0.9 * s, cy + 0.7 * s), (cx, cy - 0.8 * s),
               (cx + 0.9 * s, cy + 0.7 * s)], fill=color)
    d.polygon([(cx - 0.32 * s, cy - 0.25 * s), (cx, cy - 0.8 * s),
               (cx + 0.32 * s, cy - 0.25 * s)], fill=SKY)


# ------------------------------------------------------------------ -some video
def _w_lonesome(d, cx, cy, s):
    # lonely: one small figure alone under a cold moon
    figure(d, cx, cy + 0.45 * s, 0.6 * s, WHITE)
    _frown(d, cx, cy + 0.45 * s, 0.6 * s)
    moon(d, cx + 0.9 * s, cy - 0.7 * s, 0.32 * s)
    d.line([(cx - 1.1 * s, cy + 0.95 * s), (cx + 1.1 * s, cy + 0.95 * s)],
           fill=SKY, width=6)
    _dot(d, cx - 0.95 * s, cy - 0.75 * s, 0.09 * s, SKY)


def _w_troublesome(d, cx, cy, s):
    # trouble everywhere: figure frowning at a red tangle
    figure(d, cx - 0.35 * s, cy + 0.35 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.35 * s, cy + 0.35 * s, 0.7 * s)
    _zigzag(d, cx + 0.15 * s, cy - 0.8 * s, cx + 1.15 * s, cy - 0.2 * s)
    _zigzag(d, cx + 0.15 * s, cy + 0.1 * s, cx + 1.15 * s, cy + 0.7 * s,
            color=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.7 * s, 0.09 * s, RED)


def _w_awesome(d, cx, cy, s):
    # awe-inspiring: figure cheering under a big sun
    figure(d, cx - 0.1 * s, cy + 0.4 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.1 * s, cy + 0.4 * s, 0.75 * s)
    _arms_up(d, cx - 0.1 * s, cy + 0.4 * s, 0.75 * s)
    sun(d, cx + 0.85 * s, cy - 0.75 * s, 0.4 * s)
    _dot(d, cx - 1.05 * s, cy - 0.6 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.35 * s, cy + 0.9 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ -some added
def _w_handsome(d, cx, cy, s):
    figure(d, cx - 0.2 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.2 * s, 0.8 * s)
    heart(d, cx + 0.7 * s, cy - 0.5 * s, 0.4 * s, RED)
    _dot(d, cx + 0.95 * s, cy + 0.5 * s, 0.1 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.7 * s, 0.09 * s, SKY)


def _w_tiresome(d, cx, cy, s):
    # tiring: drooping figure + a long slow clock
    figure(d, cx - 0.3 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.3 * s, cy + 0.3 * s, 0.7 * s)
    clock(d, cx + 0.75 * s, cy - 0.5 * s, 0.45 * s)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 0.4 * s, cy + 0.9 * s)],
           fill=SKY, width=6)
    _dot(d, cx - 0.95 * s, cy - 0.75 * s, 0.09 * s, GOLD)


def _w_wholesome(d, cx, cy, s):
    # healthy and good: sprout + sun + smiling figure
    sprout(d, cx - 0.7 * s, cy + 0.5 * s, 0.55 * s)
    sun(d, cx + 0.8 * s, cy - 0.7 * s, 0.35 * s)
    figure(d, cx + 0.1 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx + 0.1 * s, cy + 0.25 * s, 0.7 * s)
    heart(d, cx + 0.9 * s, cy + 0.55 * s, 0.28 * s, GOLD)


def _w_bothersome(d, cx, cy, s):
    # annoying little troubles buzzing around a frowning figure
    figure(d, cx, cy + 0.35 * s, 0.7 * s, WHITE)
    _frown(d, cx, cy + 0.35 * s, 0.7 * s)
    _dot(d, cx - 0.95 * s, cy - 0.55 * s, 0.1 * s, RED)
    _dot(d, cx + 0.95 * s, cy - 0.7 * s, 0.09 * s, RED)
    _dot(d, cx + 0.6 * s, cy + 0.85 * s, 0.09 * s, GOLD)
    _zigzag(d, cx - 0.9 * s, cy - 0.15 * s, cx - 0.35 * s, cy - 0.35 * s,
            color=RED, w=5, n=3)
    _zigzag(d, cx + 0.35 * s, cy - 0.4 * s, cx + 0.9 * s, cy - 0.2 * s,
            color=RED, w=5, n=3)


def _w_fearsome(d, cx, cy, s):
    # frightening: cowering figure under a dark cloud + red bolt
    figure(d, cx - 0.2 * s, cy + 0.45 * s, 0.65 * s, WHITE)
    _frown(d, cx - 0.2 * s, cy + 0.45 * s, 0.65 * s)
    cloud(d, cx + 0.1 * s, cy - 0.7 * s, 0.7 * s, SKY)
    _bolt(d, cx + 0.75 * s, cy + 0.15 * s, 0.5 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.7 * s, 0.09 * s, RED)


def _w_quarrelsome(d, cx, cy, s):
    # quick to quarrel: two figures facing off, red zigzag between
    figure(d, cx - 0.6 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _frown(d, cx - 0.6 * s, cy + 0.3 * s, 0.6 * s)
    figure(d, cx + 0.6 * s, cy + 0.3 * s, 0.6 * s, SKY)
    _frown(d, cx + 0.6 * s, cy + 0.3 * s, 0.6 * s)
    _zigzag(d, cx - 0.25 * s, cy - 0.7 * s, cx + 0.25 * s, cy - 0.7 * s,
            color=RED, w=7, n=3)
    _dot(d, cx, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_cumbersome(d, cx, cy, s):
    # hard to handle: a big heavy box the figure can barely carry
    box(d, cx - 0.15 * s, cy - 0.25 * s, 0.9 * s)
    figure(d, cx + 0.75 * s, cy + 0.55 * s, 0.5 * s, WHITE)
    _frown(d, cx + 0.75 * s, cy + 0.55 * s, 0.5 * s)
    arrow_down(d, cx - 0.15 * s, cy + 0.55 * s, cy + 0.95 * s, RED, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_gruesome(d, cx, cy, s):
    # horrifying: pale figure + red drops under a dark cloud
    figure(d, cx, cy + 0.35 * s, 0.7 * s, WHITE)
    _frown(d, cx, cy + 0.35 * s, 0.7 * s)
    cloud(d, cx - 0.75 * s, cy - 0.7 * s, 0.45 * s, SKY)
    drop(d, cx + 0.85 * s, cy - 0.55 * s, 0.3 * s, RED)
    drop(d, cx + 0.95 * s, cy + 0.25 * s, 0.22 * s, RED)
    _dot(d, cx - 0.95 * s, cy + 0.6 * s, 0.09 * s, RED)


def _w_loathsome(d, cx, cy, s):
    # hateful: figure turning away from something crossed out
    figure(d, cx - 0.5 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.5 * s, cy + 0.3 * s, 0.7 * s)
    _dot(d, cx + 0.75 * s, cy - 0.35 * s, 0.42 * s, RED)
    redx(d, cx + 0.75 * s, cy - 0.35 * s, 0.4 * s, RED, 10)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 0.2 * s, cy + 0.9 * s)],
           fill=SKY, width=6)


def _w_noisome(d, cx, cy, s):
    # foul-smelling: green stink cloud + figure holding its nose
    figure(d, cx - 0.45 * s, cy + 0.35 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.45 * s, cy + 0.35 * s, 0.7 * s)
    cloud(d, cx + 0.55 * s, cy - 0.35 * s, 0.6 * s, GREEN)
    wind_lines(d, cx + 0.1 * s, cy + 0.75 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.7 * s, 0.09 * s, GREEN)


def _w_irksome(d, cx, cy, s):
    # irritating: red zigzag sparking above a frowning figure
    figure(d, cx, cy + 0.4 * s, 0.7 * s, WHITE)
    _frown(d, cx, cy + 0.4 * s, 0.7 * s)
    _zigzag(d, cx - 0.7 * s, cy - 0.75 * s, cx + 0.7 * s, cy - 0.75 * s,
            color=RED, w=7, n=4)
    _dot(d, cx - 1.0 * s, cy + 0.5 * s, 0.09 * s, RED)
    _dot(d, cx + 1.0 * s, cy + 0.5 * s, 0.09 * s, RED)


def _w_fulsome(d, cx, cy, s):
    # overdone praise: an oversized heart + too many gold dots
    figure(d, cx - 0.3 * s, cy + 0.3 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.3 * s, 0.65 * s)
    heart(d, cx + 0.55 * s, cy - 0.35 * s, 0.65 * s, RED)
    _dot(d, cx - 0.95 * s, cy - 0.7 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.6 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.1 * s, cy - 0.95 * s, 0.09 * s, GOLD)


def _w_meddlesome(d, cx, cy, s):
    # interfering: one figure leaning in on another with a magnifier
    figure(d, cx - 0.55 * s, cy + 0.3 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.3 * s, 0.65 * s)
    figure(d, cx + 0.6 * s, cy + 0.35 * s, 0.55 * s, SKY)
    _frown(d, cx + 0.6 * s, cy + 0.35 * s, 0.55 * s)
    mag(d, cx + 0.05 * s, cy - 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.75 * s, 0.09 * s, GOLD)


def _w_winsome(d, cx, cy, s):
    # charming: smiling figure ringed with small hearts
    figure(d, cx, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx, cy + 0.25 * s, 0.75 * s)
    heart(d, cx - 0.95 * s, cy - 0.55 * s, 0.28 * s, RED)
    heart(d, cx + 0.95 * s, cy - 0.7 * s, 0.24 * s, RED)
    heart(d, cx + 0.9 * s, cy + 0.6 * s, 0.22 * s, GOLD)
    _dot(d, cx - 0.9 * s, cy + 0.65 * s, 0.09 * s, GOLD)


def _w_wearisome(d, cx, cy, s):
    # wearying: drooping figure + long clock + slow lines
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.35 * s, cy + 0.3 * s, 0.7 * s)
    clock(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=SKY, width=6)
    _dot(d, cx - 0.95 * s, cy - 0.75 * s, 0.09 * s, SKY)


def _w_lissome(d, cx, cy, s):
    # supple and graceful: a figure on a flowing S-curve
    d.line([(cx - 1.0 * s, cy + 0.8 * s), (cx - 0.5 * s, cy + 0.1 * s),
            (cx, cy - 0.4 * s), (cx + 0.5 * s, cy - 0.75 * s),
            (cx + 1.0 * s, cy - 0.35 * s)], fill=GREEN, width=8,
           joint='curve')
    figure(d, cx + 0.15 * s, cy + 0.35 * s, 0.6 * s, WHITE)
    _smile(d, cx + 0.15 * s, cy + 0.35 * s, 0.6 * s)
    sprout(d, cx - 0.85 * s, cy - 0.75 * s, 0.35 * s)


def _w_blithesome(d, cx, cy, s):
    # cheerful: figure cheering with music + sun
    figure(d, cx, cy + 0.35 * s, 0.75 * s, WHITE)
    _smile(d, cx, cy + 0.35 * s, 0.75 * s)
    _arms_up(d, cx, cy + 0.35 * s, 0.75 * s)
    sun(d, cx + 0.95 * s, cy - 0.75 * s, 0.32 * s)
    music_note(d, cx - 0.95 * s, cy - 0.6 * s, 0.4 * s)
    music_note(d, cx + 0.85 * s, cy + 0.55 * s, 0.3 * s, SKY)


def _w_twosome(d, cx, cy, s):
    # a pair: two figures side by side
    fig2(d, cx, cy + 0.15 * s, 0.95 * s)
    _dot(d, cx, cy - 0.9 * s, 0.11 * s, GOLD)
    txt(d, cx, cy + 0.9 * s, '2', 0.35 * s, GOLD)


def _w_foursome(d, cx, cy, s):
    # a group of four: four figures in a row
    _fig4(d, cx, cy + 0.1 * s, 0.95 * s)
    txt(d, cx, cy + 0.9 * s, '4', 0.35 * s, GOLD)

# ------------------------------------------------------------------ -ory video
def _w_laboratory(d, cx, cy, s):
    # a lab: flask + bulb + gear
    bottle(d, cx - 0.35 * s, cy - 0.1 * s, 0.85 * s)
    bulb(d, cx + 0.7 * s, cy - 0.55 * s, 0.45 * s)
    gear(d, cx + 0.75 * s, cy + 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_factory(d, cx, cy, s):
    # a factory: buildings with a smokestack + gear
    buildings(d, cx - 0.2 * s, cy + 0.2 * s, 0.9 * s)
    gear(d, cx + 0.85 * s, cy - 0.6 * s, 0.4 * s)
    cloud(d, cx + 0.75 * s, cy + 0.6 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_memory(d, cx, cy, s):
    # memory: a figure with a thought bubble holding a bulb
    figure(d, cx - 0.45 * s, cy + 0.35 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.35 * s, 0.7 * s)
    _bubble(d, cx + 0.55 * s, cy - 0.5 * s, 0.6 * s)
    bulb(d, cx + 0.55 * s, cy - 0.5 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.75 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ -ory added
def _w_dormitory(d, cx, cy, s):
    # a dorm: house + moon + two figures at home
    house(d, cx - 0.3 * s, cy - 0.15 * s, 0.8 * s)
    moon(d, cx + 0.85 * s, cy - 0.75 * s, 0.3 * s)
    fig2(d, cx + 0.1 * s, cy + 0.75 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_observatory(d, cx, cy, s):
    # an observatory: a dome + a telescope aimed at the moon
    d.pieslice([cx - 0.9 * s, cy - 0.5 * s, cx + 0.9 * s, cy + 0.9 * s],
               start=180, end=360, fill=WHITE)
    d.rectangle([cx - 0.9 * s, cy + 0.15 * s, cx + 0.9 * s, cy + 0.95 * s],
                fill=WHITE)
    d.line([(cx - 0.2 * s, cy - 0.4 * s), (cx + 0.75 * s, cy - 0.95 * s)],
           fill=GOLD, width=10)
    moon(d, cx + 0.95 * s, cy - 0.75 * s, 0.25 * s)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_directory(d, cx, cy, s):
    # a directory: a book of names + check marks
    book(d, cx - 0.2 * s, cy + 0.05 * s, 0.9 * s)
    check(d, cx + 0.8 * s, cy - 0.6 * s, 0.32 * s)
    check(d, cx + 0.85 * s, cy + 0.5 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_inventory(d, cx, cy, s):
    # stock: stacked boxes counted on a clipboard
    box(d, cx - 0.45 * s, cy - 0.3 * s, 0.6 * s)
    box(d, cx + 0.45 * s, cy - 0.3 * s, 0.6 * s, SKY)
    box(d, cx, cy + 0.55 * s, 0.6 * s, GOLD)
    clipboard(d, cx + 0.95 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_lavatory(d, cx, cy, s):
    # a washroom: water drops + a basin line
    drop(d, cx, cy - 0.4 * s, 0.7 * s, SKY)
    drop(d, cx - 0.7 * s, cy + 0.35 * s, 0.35 * s)
    drop(d, cx + 0.7 * s, cy + 0.4 * s, 0.3 * s)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=WHITE, width=8)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_territory(d, cx, cy, s):
    # territory: a flag planted inside a marked border
    flag(d, cx, cy - 0.2 * s, 0.8 * s, RED)
    d.line([(cx - 1.1 * s, cy + 0.85 * s), (cx + 1.1 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)
    for dx in (-0.85, -0.3, 0.25, 0.8):
        d.line([(cx + dx * s, cy + 0.85 * s), (cx + dx * s, cy + 1.05 * s)],
               fill=GOLD, width=5)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_sensory(d, cx, cy, s):
    # of the senses: eye + music note + sun (sight, sound, light)
    eye(d, cx - 0.55 * s, cy - 0.3 * s, 0.5 * s)
    music_note(d, cx + 0.55 * s, cy - 0.35 * s, 0.5 * s)
    sun(d, cx, cy + 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_mandatory(d, cx, cy, s):
    # compulsory: a document stamped with a check in a gold ring
    doc(d, cx - 0.2 * s, cy, 0.9 * s)
    check(d, cx + 0.8 * s, cy - 0.6 * s, 0.35 * s)
    _ring_dot(d, cx + 0.8 * s, cy - 0.6 * s, 0.45 * s, GOLD, 6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_advisory(d, cx, cy, s):
    # advisory: a megaphone + a speech bubble with a bulb
    megaphone(d, cx - 0.4 * s, cy + 0.1 * s, 0.85 * s)
    _bubble(d, cx + 0.75 * s, cy - 0.6 * s, 0.45 * s)
    bulb(d, cx + 0.75 * s, cy - 0.6 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_refectory(d, cx, cy, s):
    # a dining hall: a table set with cup and plate
    d.line([(cx - 1.1 * s, cy + 0.35 * s), (cx + 1.1 * s, cy + 0.35 * s)],
           fill=WHITE, width=8)
    d.line([(cx - 0.9 * s, cy + 0.35 * s), (cx - 0.9 * s, cy + 0.95 * s)],
           fill=WHITE, width=7)
    d.line([(cx + 0.9 * s, cy + 0.35 * s), (cx + 0.9 * s, cy + 0.95 * s)],
           fill=WHITE, width=7)
    cup(d, cx - 0.5 * s, cy - 0.1 * s, 0.45 * s)
    d.ellipse([cx + 0.3 * s, cy - 0.35 * s, cx + 0.95 * s, cy + 0.3 * s],
              outline=GOLD, width=7)
    _dot(d, cx + 0.62 * s, cy - 0.02 * s, 0.1 * s, RED)


def _w_conservatory(d, cx, cy, s):
    # a greenhouse: a glass house with a sprout inside + sun
    house(d, cx, cy + 0.1 * s, 0.85 * s)
    sprout(d, cx, cy + 0.35 * s, 0.45 * s)
    sun(d, cx + 0.95 * s, cy - 0.75 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GREEN)


def _w_promissory(d, cx, cy, s):
    # of a promise: a document + a ring + a heart
    doc(d, cx - 0.3 * s, cy - 0.05 * s, 0.85 * s)
    ring(d, cx + 0.8 * s, cy - 0.55 * s, 0.35 * s, GOLD, 8)
    heart(d, cx + 0.8 * s, cy + 0.55 * s, 0.32 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_explanatory(d, cx, cy, s):
    # explanatory: speech + bulb pointing to a book
    speech(d, cx - 0.55 * s, cy - 0.5 * s, 0.55 * s)
    bulb(d, cx + 0.45 * s, cy - 0.55 * s, 0.45 * s)
    book(d, cx + 0.1 * s, cy + 0.55 * s, 0.65 * s)
    arrow_down(d, cx + 0.45 * s, cy - 0.05 * s, cy + 0.25 * s, GOLD, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_preparatory(d, cx, cy, s):
    # preparatory: a checklist + pencil + gear, ready to start
    clipboard(d, cx - 0.25 * s, cy, 0.9 * s)
    check(d, cx - 0.25 * s, cy - 0.35 * s, 0.3 * s)
    pencil(d, cx + 0.8 * s, cy + 0.55 * s, 0.45 * s)
    gear(d, cx + 0.85 * s, cy - 0.65 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ -ese video
def _w_Chinese(d, cx, cy, s):
    # Chinese (language): speech + a big red disc + globe
    speech(d, cx - 0.35 * s, cy - 0.55 * s, 0.6 * s)
    d.ellipse([cx + 0.3 * s, cy - 0.15 * s, cx + 1.0 * s, cy + 0.55 * s],
              fill=RED)
    globe(d, cx - 0.5 * s, cy + 0.55 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_Japanese(d, cx, cy, s):
    # Japanese (language): speech + white disc with a red dot + globe
    speech(d, cx - 0.35 * s, cy - 0.55 * s, 0.6 * s)
    d.ellipse([cx + 0.3 * s, cy - 0.15 * s, cx + 1.0 * s, cy + 0.55 * s],
              fill=WHITE)
    _dot(d, cx + 0.65 * s, cy + 0.2 * s, 0.16 * s, RED)
    globe(d, cx - 0.5 * s, cy + 0.55 * s, 0.45 * s)


def _w_Portuguese(d, cx, cy, s):
    # Portuguese (language): speech + a sailing ship + globe
    speech(d, cx - 0.4 * s, cy - 0.6 * s, 0.55 * s)
    ship(d, cx + 0.35 * s, cy + 0.35 * s, 0.7 * s)
    globe(d, cx - 0.55 * s, cy + 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ -ese added
def _w_Vietnamese(d, cx, cy, s):
    # Vietnamese (language): speech + a figure in a cone hat
    speech(d, cx - 0.4 * s, cy - 0.6 * s, 0.55 * s)
    figure(d, cx + 0.4 * s, cy + 0.4 * s, 0.6 * s, WHITE)
    _smile(d, cx + 0.4 * s, cy + 0.4 * s, 0.6 * s)
    d.polygon([(cx + 0.4 * s - 0.5 * s, cy + 0.4 * s - 0.62 * s),
               (cx + 0.4 * s, cy + 0.4 * s - 1.05 * s),
               (cx + 0.4 * s + 0.5 * s, cy + 0.4 * s - 0.62 * s)],
              fill=GOLD)
    globe(d, cx - 0.55 * s, cy + 0.6 * s, 0.4 * s)


def _w_Sudanese(d, cx, cy, s):
    # a Sudanese person: figure + sun + globe
    figure(d, cx, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx, cy + 0.2 * s, 0.8 * s)
    sun(d, cx + 0.95 * s, cy - 0.7 * s, 0.32 * s)
    globe(d, cx - 0.95 * s, cy - 0.55 * s, 0.35 * s)
    _dot(d, cx + 0.9 * s, cy + 0.6 * s, 0.09 * s, GOLD)


def _w_Nepalese(d, cx, cy, s):
    # a Nepalese person: figure + mountain + globe
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.3 * s, 0.7 * s)
    _mountain(d, cx + 0.65 * s, cy - 0.15 * s, 0.6 * s)
    globe(d, cx - 0.95 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy + 0.65 * s, 0.09 * s, SKY)


def _w_Burmese(d, cx, cy, s):
    # Burmese (language): speech + a golden temple roof + globe
    speech(d, cx - 0.4 * s, cy - 0.6 * s, 0.55 * s)
    d.polygon([(cx - 0.1 * s, cy + 0.85 * s), (cx + 0.35 * s, cy - 0.35 * s),
               (cx + 0.8 * s, cy + 0.85 * s)], fill=GOLD)
    d.rectangle([cx - 0.2 * s, cy + 0.85 * s, cx + 0.9 * s, cy + 1.0 * s],
                fill=WHITE)
    globe(d, cx - 0.6 * s, cy + 0.6 * s, 0.4 * s)


def _w_Taiwanese(d, cx, cy, s):
    # a Taiwanese person: figure + a cup of bubble tea + globe
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s)
    cup(d, cx + 0.7 * s, cy + 0.15 * s, 0.5 * s)
    _dot(d, cx + 0.7 * s, cy - 0.15 * s, 0.08 * s, RED)
    globe(d, cx - 0.95 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy - 0.7 * s, 0.09 * s, GOLD)


def _w_Lebanese(d, cx, cy, s):
    # a Lebanese person: figure + cedar tree + globe
    figure(d, cx - 0.4 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.3 * s, 0.7 * s)
    tree(d, cx + 0.65 * s, cy - 0.1 * s, 0.6 * s, GREEN)
    globe(d, cx - 0.95 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy + 0.6 * s, 0.09 * s, GREEN)


def _w_Maltese(d, cx, cy, s):
    # Maltese (language): speech + a gold cross + globe
    speech(d, cx - 0.4 * s, cy - 0.6 * s, 0.55 * s)
    _plus(d, cx + 0.55 * s, cy + 0.2 * s, 0.55 * s, GOLD, w=12)
    globe(d, cx - 0.55 * s, cy + 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_Congolese(d, cx, cy, s):
    # a Congolese person: figure + a drum + globe
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s)
    d.ellipse([cx + 0.35 * s, cy - 0.15 * s, cx + 1.0 * s, cy + 0.75 * s],
              fill=ORANGE)
    d.line([(cx + 0.35 * s, cy + 0.1 * s), (cx + 1.0 * s, cy + 0.1 * s)],
           fill=NAVY, width=5)
    globe(d, cx - 0.95 * s, cy - 0.7 * s, 0.3 * s)


def _w_Senegalese(d, cx, cy, s):
    # a Senegalese person: figure + sun + waves + globe
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.7 * s)
    sun(d, cx + 0.8 * s, cy - 0.7 * s, 0.3 * s)
    waves(d, cx + 0.5 * s, cy + 0.75 * s, 0.5 * s)
    globe(d, cx - 0.95 * s, cy - 0.65 * s, 0.3 * s)


def _w_Gabonese(d, cx, cy, s):
    # a Gabonese person: figure + a tall tree + globe
    figure(d, cx - 0.45 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.3 * s, 0.7 * s)
    tree(d, cx + 0.65 * s, cy - 0.2 * s, 0.7 * s, GREEN)
    globe(d, cx - 0.95 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy + 0.65 * s, 0.09 * s, GOLD)


def _w_Togolese(d, cx, cy, s):
    # a Togolese person: figure + speech + globe
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.7 * s)
    speech(d, cx + 0.7 * s, cy - 0.55 * s, 0.45 * s, GREEN)
    globe(d, cx - 0.95 * s, cy - 0.65 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy + 0.65 * s, 0.09 * s, GOLD)


def _w_Bhutanese(d, cx, cy, s):
    # a Bhutanese person: figure + mountain + cloud + globe
    figure(d, cx - 0.4 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.3 * s, 0.7 * s)
    _mountain(d, cx + 0.6 * s, cy - 0.2 * s, 0.55 * s)
    cloud(d, cx + 0.9 * s, cy - 0.75 * s, 0.3 * s)
    globe(d, cx - 0.95 * s, cy - 0.7 * s, 0.3 * s)


def _w_Guyanese(d, cx, cy, s):
    # a Guyanese person: figure + waterfall drops + globe
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s)
    drop(d, cx + 0.6 * s, cy - 0.5 * s, 0.35 * s)
    drop(d, cx + 0.9 * s, cy + 0.1 * s, 0.28 * s)
    drop(d, cx + 0.55 * s, cy + 0.6 * s, 0.25 * s, GOLD)
    globe(d, cx - 0.95 * s, cy - 0.7 * s, 0.3 * s)


def _w_Surinamese(d, cx, cy, s):
    # a Surinamese person: figure + a boat on waves + globe
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s)
    boat(d, cx + 0.6 * s, cy - 0.15 * s, 0.55 * s)
    waves(d, cx + 0.6 * s, cy + 0.65 * s, 0.5 * s)
    globe(d, cx - 0.95 * s, cy - 0.7 * s, 0.3 * s)


def _w_journalese(d, cx, cy, s):
    # newspaper style: a document + pencil + speech bubble
    doc(d, cx - 0.3 * s, cy - 0.05 * s, 0.85 * s)
    pencil(d, cx + 0.8 * s, cy + 0.5 * s, 0.45 * s)
    speech(d, cx + 0.75 * s, cy - 0.65 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_officialese(d, cx, cy, s):
    # bureaucratic style: a document + office buildings + speech
    doc(d, cx - 0.45 * s, cy - 0.05 * s, 0.8 * s)
    buildings(d, cx + 0.65 * s, cy + 0.35 * s, 0.55 * s)
    speech(d, cx + 0.8 * s, cy - 0.65 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_legalese(d, cx, cy, s):
    # legal language: scales of justice + a document
    scale(d, cx - 0.25 * s, cy - 0.1 * s, 0.9 * s)
    doc(d, cx + 0.85 * s, cy + 0.5 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_computerese(d, cx, cy, s):
    # computer jargon: a monitor + gear + speech bubble
    tv(d, cx - 0.25 * s, cy - 0.1 * s, 0.9 * s)
    gear(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s)
    speech(d, cx + 0.8 * s, cy + 0.55 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GREEN)


def _w_Cantonese(d, cx, cy, s):
    # Cantonese (language): speech + a bowl with chopsticks + globe
    speech(d, cx - 0.4 * s, cy - 0.6 * s, 0.55 * s)
    d.pieslice([cx + 0.1 * s, cy - 0.1 * s, cx + 1.0 * s, cy + 0.8 * s],
               start=0, end=180, fill=WHITE)
    d.line([(cx + 0.3 * s, cy - 0.5 * s), (cx + 0.75 * s, cy + 0.15 * s)],
           fill=GOLD, width=6)
    d.line([(cx + 0.55 * s, cy - 0.5 * s), (cx + 0.95 * s, cy + 0.1 * s)],
           fill=GOLD, width=6)
    globe(d, cx - 0.6 * s, cy + 0.6 * s, 0.4 * s)

# ------------------------------------------------------------------ -ward video
def _w_forward(d, cx, cy, s):
    # forward: a road ahead + a big gold arrow to the right
    road_h(d, cx, cy + 0.55 * s, 0.9 * s)
    arrow_right(d, cx - 1.0 * s, cx + 1.0 * s, cy - 0.35 * s, GOLD, w=10)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_backward(d, cx, cy, s):
    # backward: a road behind + a big sky arrow to the left
    road_h(d, cx, cy + 0.55 * s, 0.9 * s)
    arrow_left(d, cx + 1.0 * s, cx - 1.0 * s, cy - 0.35 * s, SKY, w=10)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_toward(d, cx, cy, s):
    # toward: an arrow flying into a target
    target(d, cx + 0.55 * s, cy, 0.7 * s)
    arrow_right(d, cx - 1.1 * s, cx + 0.15 * s, cy, GOLD, w=9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ -ward added
def _w_homeward(d, cx, cy, s):
    # homeward: a house + an arrow pointing to it
    house(d, cx + 0.45 * s, cy + 0.1 * s, 0.8 * s)
    arrow_right(d, cx - 1.1 * s, cx - 0.05 * s, cy - 0.3 * s, GOLD, w=9)
    sun(d, cx - 0.85 * s, cy - 0.85 * s, 0.25 * s)
    _dot(d, cx + 0.95 * s, cy + 0.75 * s, 0.09 * s, GOLD)


def _w_inward(d, cx, cy, s):
    # inward: four arrows pointing into the centre ring
    ring(d, cx, cy, 0.5 * s, GOLD, 8)
    arrow_right(d, cx - 1.15 * s, cx - 0.6 * s, cy, SKY, w=7)
    arrow_left(d, cx + 1.15 * s, cx + 0.6 * s, cy, SKY, w=7)
    arrow_down(d, cx, cy - 1.15 * s, cy - 0.6 * s, WHITE, w=7)
    arrow_up(d, cx, cy + 1.15 * s, cy + 0.6 * s, WHITE, w=7)


def _w_outward(d, cx, cy, s):
    # outward: four arrows pointing out of the centre ring
    ring(d, cx, cy, 0.5 * s, GOLD, 8)
    arrow_left(d, cx - 0.6 * s, cx - 1.15 * s, cy, SKY, w=7)
    arrow_right(d, cx + 0.6 * s, cx + 1.15 * s, cy, SKY, w=7)
    arrow_up(d, cx, cy - 0.6 * s, cy - 1.15 * s, WHITE, w=7)
    arrow_down(d, cx, cy + 0.6 * s, cy + 1.15 * s, WHITE, w=7)


def _w_eastward(d, cx, cy, s):
    # eastward: the rising sun + an arrow to the right
    sun(d, cx - 0.55 * s, cy - 0.35 * s, 0.55 * s)
    d.line([(cx - 1.1 * s, cy + 0.55 * s), (cx + 1.1 * s, cy + 0.55 * s)],
           fill=GOLD, width=7)
    arrow_right(d, cx - 0.2 * s, cx + 1.05 * s, cy + 0.55 * s, GOLD, w=8)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_westward(d, cx, cy, s):
    # westward: the setting sun + an arrow to the left
    sun(d, cx + 0.55 * s, cy - 0.35 * s, 0.55 * s)
    d.line([(cx - 1.1 * s, cy + 0.55 * s), (cx + 1.1 * s, cy + 0.55 * s)],
           fill=ORANGE, width=7)
    arrow_left(d, cx + 0.2 * s, cx - 1.05 * s, cy + 0.55 * s, GOLD, w=8)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_northward(d, cx, cy, s):
    # northward: an arrow up past a snowy mountain
    _mountain(d, cx - 0.35 * s, cy + 0.45 * s, 0.65 * s)
    arrow_up(d, cx + 0.7 * s, cy + 0.9 * s, cy - 0.9 * s, GOLD, w=9)
    snow(d, cx - 0.95 * s, cy - 0.75 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, SKY)


def _w_southward(d, cx, cy, s):
    # southward: an arrow down toward a warm sun
    sun(d, cx + 0.6 * s, cy + 0.65 * s, 0.4 * s)
    arrow_down(d, cx - 0.35 * s, cy - 0.9 * s, cy + 0.9 * s, GOLD, w=9)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_skyward(d, cx, cy, s):
    # skyward: an arrow up into the clouds
    arrow_up(d, cx, cy + 0.95 * s, cy - 0.55 * s, GOLD, w=10)
    cloud(d, cx - 0.75 * s, cy - 0.65 * s, 0.5 * s)
    cloud(d, cx + 0.8 * s, cy - 0.85 * s, 0.35 * s, SKY)
    sun(d, cx + 0.95 * s, cy + 0.6 * s, 0.25 * s)


def _w_seaward(d, cx, cy, s):
    # seaward: waves + an arrow toward the sea
    waves(d, cx + 0.35 * s, cy + 0.5 * s, 0.8 * s)
    arrow_right(d, cx - 1.1 * s, cx + 0.1 * s, cy - 0.45 * s, GOLD, w=9)
    boat(d, cx - 0.55 * s, cy - 0.55 * s, 0.45 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_landward(d, cx, cy, s):
    # landward: a tree on solid ground + an arrow toward land
    tree(d, cx + 0.55 * s, cy - 0.1 * s, 0.7 * s, GREEN)
    d.line([(cx - 1.1 * s, cy + 0.75 * s), (cx + 1.1 * s, cy + 0.75 * s)],
           fill=GREEN, width=7)
    arrow_right(d, cx - 1.1 * s, cx + 0.0 * s, cy - 0.55 * s, GOLD, w=9)
    _dot(d, cx - 0.95 * s, cy + 0.9 * s, 0.09 * s, GOLD)


def _w_windward(d, cx, cy, s):
    # windward: facing into the wind — wind lines + forward arrow
    wind_lines(d, cx - 0.55 * s, cy - 0.3 * s, 0.6 * s)
    arrow_right(d, cx - 0.3 * s, cx + 1.0 * s, cy + 0.45 * s, GOLD, w=9)
    figure(d, cx + 0.55 * s, cy - 0.55 * s, 0.4 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_leeward(d, cx, cy, s):
    # leeward: sheltered from the wind — a house blocking wind lines
    house(d, cx - 0.2 * s, cy + 0.15 * s, 0.8 * s)
    wind_lines(d, cx + 0.85 * s, cy - 0.5 * s, 0.4 * s)
    arrow_right(d, cx + 0.35 * s, cx + 1.05 * s, cy + 0.75 * s, SKY, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_rearward(d, cx, cy, s):
    # rearward: an arrow pointing back along the road
    road_h(d, cx, cy + 0.55 * s, 0.9 * s)
    arrow_left(d, cx + 1.0 * s, cx - 1.0 * s, cy - 0.35 * s, WHITE, w=10)
    figure(d, cx + 0.75 * s, cy - 0.35 * s, 0.4 * s, SKY)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_onward(d, cx, cy, s):
    # onward: a figure striding ahead on the road
    road_h(d, cx, cy + 0.6 * s, 0.9 * s)
    figure(d, cx - 0.35 * s, cy - 0.1 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy - 0.1 * s, 0.7 * s)
    arrow_right(d, cx + 0.25 * s, cx + 1.05 * s, cy - 0.35 * s, GOLD, w=9)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_afterward(d, cx, cy, s):
    # afterward: a clock, then an arrow on to what comes next
    clock(d, cx - 0.5 * s, cy - 0.2 * s, 0.6 * s)
    arrow_right(d, cx + 0.25 * s, cx + 1.05 * s, cy - 0.2 * s, GOLD, w=9)
    d.line([(cx - 1.05 * s, cy + 0.85 * s), (cx + 1.05 * s, cy + 0.85 * s)],
           fill=SKY, width=6)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_heavenward(d, cx, cy, s):
    # heavenward: an arrow rising to the clouds and gold dots above
    arrow_up(d, cx, cy + 0.95 * s, cy - 0.35 * s, GOLD, w=10)
    cloud(d, cx - 0.8 * s, cy - 0.55 * s, 0.5 * s)
    cloud(d, cx + 0.8 * s, cy - 0.8 * s, 0.35 * s, SKY)
    _dot(d, cx, cy - 0.95 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.45 * s, cy - 0.7 * s, 0.08 * s, GOLD)


def _w_earthward(d, cx, cy, s):
    # earthward: an arrow falling toward the globe
    globe(d, cx, cy + 0.6 * s, 0.55 * s)
    arrow_down(d, cx, cy - 0.95 * s, cy + 0.05 * s, GOLD, w=10)
    _dot(d, cx - 0.95 * s, cy - 0.8 * s, 0.09 * s, SKY)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ -tion video
def _w_education(d, cx, cy, s):
    # education: a book + a bulb + a learning figure
    book(d, cx - 0.3 * s, cy + 0.15 * s, 0.85 * s)
    bulb(d, cx + 0.7 * s, cy - 0.6 * s, 0.45 * s)
    figure(d, cx + 0.75 * s, cy + 0.6 * s, 0.4 * s, SKY)
    _smile(d, cx + 0.75 * s, cy + 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_action(d, cx, cy, s):
    # action: a figure striding fast + a bolt + forward arrow
    figure(d, cx - 0.3 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.2 * s, 0.75 * s)
    _bolt(d, cx + 0.7 * s, cy - 0.5 * s, 0.45 * s)
    arrow_right(d, cx - 0.9 * s, cx + 0.9 * s, cy + 0.9 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_decision(d, cx, cy, s):
    # a decision: a fork in the road, one way checked
    d.line([(cx, cy + 0.95 * s), (cx, cy + 0.1 * s)], fill=WHITE, width=8)
    d.line([(cx, cy + 0.1 * s), (cx - 0.85 * s, cy - 0.75 * s)],
           fill=WHITE, width=8)
    d.line([(cx, cy + 0.1 * s), (cx + 0.85 * s, cy - 0.75 * s)],
           fill=GOLD, width=8)
    check(d, cx + 0.95 * s, cy - 0.85 * s, 0.3 * s)
    figure(d, cx - 0.15 * s, cy + 0.55 * s, 0.45 * s, SKY)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ -tion added
def _w_information(d, cx, cy, s):
    # information: a document + a magnifier + a bulb
    doc(d, cx - 0.35 * s, cy + 0.05 * s, 0.85 * s)
    mag(d, cx + 0.7 * s, cy - 0.5 * s, 0.45 * s)
    bulb(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_invitation(d, cx, cy, s):
    # an invitation: an envelope sealed with a heart
    envelope(d, cx - 0.1 * s, cy - 0.05 * s, 0.9 * s)
    heart(d, cx + 0.8 * s, cy + 0.6 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_collection(d, cx, cy, s):
    # a collection: a box full of coins and small finds
    box(d, cx - 0.1 * s, cy + 0.25 * s, 0.85 * s)
    coin(d, cx - 0.5 * s, cy - 0.55 * s, 0.35 * s)
    coin(d, cx + 0.3 * s, cy - 0.7 * s, 0.3 * s)
    coin(d, cx + 0.85 * s, cy - 0.35 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_connection(d, cx, cy, s):
    # a connection: two figures linked by two joined rings
    figure(d, cx - 0.65 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.65 * s, cy + 0.3 * s, 0.6 * s)
    figure(d, cx + 0.65 * s, cy + 0.3 * s, 0.6 * s, SKY)
    _smile(d, cx + 0.65 * s, cy + 0.3 * s, 0.6 * s)
    ring(d, cx - 0.18 * s, cy - 0.55 * s, 0.3 * s, GOLD, 7)
    ring(d, cx + 0.18 * s, cy - 0.55 * s, 0.3 * s, GOLD, 7)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, GOLD)


def _w_direction(d, cx, cy, s):
    # a direction: a compass dial pointing the way
    _compass(d, cx, cy, 0.95 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_protection(d, cx, cy, s):
    # protection: a shield guarding a small figure
    shield(d, cx - 0.2 * s, cy - 0.15 * s, 0.95 * s)
    figure(d, cx + 0.75 * s, cy + 0.55 * s, 0.45 * s, SKY)
    _smile(d, cx + 0.75 * s, cy + 0.55 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_construction(d, cx, cy, s):
    # construction: rising buildings + a gear
    buildings(d, cx - 0.2 * s, cy + 0.15 * s, 0.9 * s)
    gear(d, cx + 0.85 * s, cy - 0.6 * s, 0.4 * s)
    d.line([(cx - 1.1 * s, cy + 0.95 * s), (cx + 1.1 * s, cy + 0.95 * s)],
           fill=GOLD, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_invention(d, cx, cy, s):
    # an invention: a bulb + a gear, a new idea made real
    bulb(d, cx - 0.3 * s, cy - 0.3 * s, 0.8 * s)
    gear(d, cx + 0.65 * s, cy + 0.5 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_prediction(d, cx, cy, s):
    # a prediction: a calendar + a magnifier + a forward arrow
    calendar(d, cx - 0.35 * s, cy - 0.1 * s, 0.85 * s)
    mag(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s)
    arrow_right(d, cx - 0.9 * s, cx + 0.9 * s, cy + 0.85 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_discussion(d, cx, cy, s):
    # a discussion: two figures trading speech bubbles
    figure(d, cx - 0.55 * s, cy + 0.35 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.35 * s, 0.65 * s)
    figure(d, cx + 0.55 * s, cy + 0.35 * s, 0.65 * s, SKY)
    _smile(d, cx + 0.55 * s, cy + 0.35 * s, 0.65 * s)
    speech(d, cx - 0.55 * s, cy - 0.65 * s, 0.4 * s)
    speech(d, cx + 0.55 * s, cy - 0.65 * s, 0.4 * s, GOLD)


def _w_question(d, cx, cy, s):
    # a question: a figure asking, speech bubble + magnifier
    figure(d, cx - 0.4 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.4 * s, cy + 0.3 * s, 0.7 * s)
    _bubble(d, cx + 0.65 * s, cy - 0.55 * s, 0.55 * s)
    mag(d, cx + 0.65 * s, cy - 0.55 * s, 0.32 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_suggestion(d, cx, cy, s):
    # a suggestion: a figure offering a bulb idea in speech
    figure(d, cx - 0.45 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.3 * s, 0.7 * s)
    speech(d, cx + 0.65 * s, cy - 0.5 * s, 0.55 * s)
    bulb(d, cx + 0.65 * s, cy - 0.5 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_competition(d, cx, cy, s):
    # a competition: two figures racing for a trophy
    trophy(d, cx, cy - 0.55 * s, 0.55 * s)
    figure(d, cx - 0.65 * s, cy + 0.45 * s, 0.55 * s, WHITE)
    figure(d, cx + 0.65 * s, cy + 0.45 * s, 0.55 * s, SKY)
    flag(d, cx - 0.95 * s, cy - 0.75 * s, 0.3 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_preparation(d, cx, cy, s):
    # preparation: a checklist + pencil, getting ready
    clipboard(d, cx - 0.25 * s, cy, 0.9 * s)
    check(d, cx - 0.25 * s, cy - 0.35 * s, 0.3 * s)
    pencil(d, cx + 0.8 * s, cy + 0.55 * s, 0.45 * s)
    clock(d, cx + 0.85 * s, cy - 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_translation(d, cx, cy, s):
    # translation: two speech bubbles exchanging meaning
    speech(d, cx - 0.6 * s, cy - 0.35 * s, 0.55 * s)
    speech(d, cx + 0.6 * s, cy + 0.25 * s, 0.55 * s, SKY)
    arrow_both(d, cx - 0.55 * s, cx + 0.55 * s, cy + 0.85 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_celebration(d, cx, cy, s):
    # a celebration: a cheering figure + music + gold dots
    figure(d, cx, cy + 0.35 * s, 0.75 * s, WHITE)
    _smile(d, cx, cy + 0.35 * s, 0.75 * s)
    _arms_up(d, cx, cy + 0.35 * s, 0.75 * s)
    music_note(d, cx - 0.95 * s, cy - 0.6 * s, 0.4 * s)
    music_note(d, cx + 0.95 * s, cy - 0.7 * s, 0.35 * s, SKY)
    _dot(d, cx - 0.9 * s, cy + 0.65 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.9 * s, cy + 0.6 * s, 0.1 * s, GOLD)


def _w_decoration(d, cx, cy, s):
    # decoration: a garland line hung with coloured dots
    d.line([(cx - 1.15 * s, cy - 0.6 * s), (cx + 1.15 * s, cy - 0.6 * s)],
           fill=GOLD, width=6)
    for dx, c in ((-0.9, RED), (-0.45, GOLD), (0.0, SKY), (0.45, GREEN),
                  (0.9, ORANGE)):
        _dot(d, cx + dx * s, cy - 0.15 * s, 0.16 * s, c)
    d.line([(cx - 1.15 * s, cy + 0.55 * s), (cx + 1.15 * s, cy + 0.55 * s)],
           fill=WHITE, width=6)
    heart(d, cx, cy + 0.85 * s, 0.22 * s, RED)


def _w_graduation(d, cx, cy, s):
    # graduation: a figure in a mortarboard holding a diploma
    figure(d, cx, cy + 0.4 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.4 * s, 0.7 * s)
    d.polygon([(cx - 0.55 * s, cy - 0.55 * s), (cx + 0.55 * s, cy - 0.55 * s),
               (cx, cy - 0.15 * s)], fill=NAVY)
    d.rectangle([cx - 0.55 * s, cy - 0.62 * s, cx + 0.55 * s, cy - 0.45 * s],
                fill=GOLD)
    doc(d, cx + 0.9 * s, cy + 0.5 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_donation(d, cx, cy, s):
    # a donation: a coin dropped into a box with a heart
    box(d, cx - 0.1 * s, cy + 0.35 * s, 0.85 * s)
    coin(d, cx - 0.1 * s, cy - 0.55 * s, 0.4 * s)
    heart(d, cx + 0.85 * s, cy - 0.5 * s, 0.3 * s, RED)
    arrow_down(d, cx - 0.1 * s, cy - 0.2 * s, cy + 0.05 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_station(d, cx, cy, s):
    # a station: a train + a clock + a sign board
    train(d, cx - 0.3 * s, cy + 0.1 * s, 0.85 * s)
    clock(d, cx + 0.85 * s, cy - 0.65 * s, 0.32 * s)
    sign_board(d, cx + 0.85 * s, cy + 0.55 * s, 0.4 * s)
    d.line([(cx - 1.1 * s, cy + 0.95 * s), (cx + 1.1 * s, cy + 0.95 * s)],
           fill=GOLD, width=7)

# ------------------------------------------------------------------ -able video
def _w_comfortable(d, cx, cy, s):
    # comfortable: a relaxed smiling figure + sun + heart
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s)
    sun(d, cx + 0.85 * s, cy - 0.7 * s, 0.32 * s)
    heart(d, cx + 0.8 * s, cy + 0.55 * s, 0.3 * s, RED)
    cloud(d, cx - 0.9 * s, cy - 0.7 * s, 0.35 * s, SKY)
    _dot(d, cx - 0.95 * s, cy + 0.6 * s, 0.09 * s, GOLD)


def _w_acceptable(d, cx, cy, s):
    # acceptable: a big green check + a welcoming figure
    check(d, cx - 0.25 * s, cy - 0.3 * s, 0.7 * s)
    figure(d, cx + 0.7 * s, cy + 0.45 * s, 0.5 * s, WHITE)
    _smile(d, cx + 0.7 * s, cy + 0.45 * s, 0.5 * s)
    _arms_up(d, cx + 0.7 * s, cy + 0.45 * s, 0.5 * s, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_valuable(d, cx, cy, s):
    # valuable: a big gold coin + a gem + gold dots
    coin(d, cx - 0.25 * s, cy - 0.1 * s, 0.7 * s)
    d.polygon([(cx + 0.55 * s, cy - 0.75 * s), (cx + 1.0 * s, cy - 0.3 * s),
               (cx + 0.55 * s, cy + 0.15 * s), (cx + 0.1 * s, cy - 0.3 * s)],
              fill=SKY)
    _dot(d, cx + 0.55 * s, cy - 0.3 * s, 0.09 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.7 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ -able added
def _w_available(d, cx, cy, s):
    # available: an open box with a coin inside + a check
    box(d, cx - 0.2 * s, cy + 0.25 * s, 0.85 * s)
    coin(d, cx - 0.2 * s, cy - 0.5 * s, 0.35 * s)
    check(d, cx + 0.85 * s, cy - 0.6 * s, 0.32 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_readable(d, cx, cy, s):
    # readable: a book + an eye + a check
    book(d, cx - 0.25 * s, cy + 0.1 * s, 0.85 * s)
    eye(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s)
    check(d, cx + 0.85 * s, cy + 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_washable(d, cx, cy, s):
    # washable: water drops + waves + a check
    drop(d, cx - 0.3 * s, cy - 0.5 * s, 0.6 * s)
    waves(d, cx, cy + 0.35 * s, 0.8 * s)
    check(d, cx + 0.9 * s, cy - 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_breakable(d, cx, cy, s):
    # breakable: a bottle with a red crack + a red X
    bottle(d, cx - 0.2 * s, cy - 0.05 * s, 0.85 * s)
    _zigzag(d, cx - 0.35 * s, cy - 0.6 * s, cx + 0.05 * s, cy + 0.4 * s,
            color=RED, w=6, n=3)
    redx(d, cx + 0.85 * s, cy - 0.65 * s, 0.3 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_drinkable(d, cx, cy, s):
    # drinkable: a cup + a drop + a check
    cup(d, cx - 0.2 * s, cy + 0.05 * s, 0.85 * s)
    drop(d, cx + 0.7 * s, cy - 0.55 * s, 0.35 * s)
    check(d, cx + 0.85 * s, cy + 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_eatable(d, cx, cy, s):
    # eatable: a red fruit with a leaf + a check
    d.ellipse([cx - 0.7 * s, cy - 0.6 * s, cx + 0.4 * s, cy + 0.5 * s],
              fill=RED)
    d.ellipse([cx + 0.1 * s, cy - 0.75 * s, cx + 0.5 * s, cy - 0.35 * s],
              fill=GREEN)
    check(d, cx + 0.85 * s, cy + 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_portable(d, cx, cy, s):
    # portable: a bag carried along + a forward arrow
    bag(d, cx - 0.25 * s, cy + 0.05 * s, 0.85 * s)
    arrow_right(d, cx + 0.55 * s, cx + 1.05 * s, cy - 0.5 * s, GOLD, w=8)
    check(d, cx + 0.85 * s, cy + 0.6 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_adjustable(d, cx, cy, s):
    # adjustable: a gear + up/down arrows + a check
    gear(d, cx - 0.25 * s, cy - 0.05 * s, 0.75 * s)
    arrow_up(d, cx + 0.8 * s, cy + 0.35 * s, cy - 0.55 * s, GOLD, w=7)
    arrow_down(d, cx + 0.8 * s, cy + 0.55 * s, cy + 0.9 * s, SKY, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_removable(d, cx, cy, s):
    # removable: a part lifting out of a box + a check
    box(d, cx - 0.15 * s, cy + 0.35 * s, 0.85 * s)
    d.rectangle([cx - 0.45 * s, cy - 0.85 * s, cx + 0.15 * s, cy - 0.25 * s],
                fill=GOLD)
    arrow_up(d, cx - 0.15 * s, cy - 0.25 * s, cy - 0.95 * s, GOLD, w=7)
    check(d, cx + 0.9 * s, cy - 0.6 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_reusable(d, cx, cy, s):
    # reusable: two arrows looping back + a check
    arrow_right(d, cx - 0.9 * s, cx + 0.9 * s, cy - 0.45 * s, GOLD, w=8)
    arrow_left(d, cx + 0.9 * s, cx - 0.9 * s, cy + 0.45 * s, SKY, w=8)
    check(d, cx, cy + 0.9 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GREEN)


def _w_recyclable(d, cx, cy, s):
    # recyclable: a ring of three dots + a sprout + a check
    ring(d, cx - 0.15 * s, cy - 0.15 * s, 0.8 * s, GREEN, 8)
    for dx, dy in ((-0.55, -0.55), (0.45, -0.35), (-0.1, 0.55)):
        _dot(d, cx + dx * s, cy + dy * s, 0.12 * s, GOLD)
    sprout(d, cx + 0.85 * s, cy + 0.6 * s, 0.4 * s)
    check(d, cx + 0.9 * s, cy - 0.7 * s, 0.28 * s)


def _w_visible(d, cx, cy, s):
    # visible: a big eye + sun rays + a check
    eye(d, cx - 0.15 * s, cy - 0.1 * s, 0.85 * s)
    sun(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    check(d, cx + 0.85 * s, cy + 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_audible(d, cx, cy, s):
    # audible: a music note + sound arcs + a check
    music_note(d, cx - 0.3 * s, cy - 0.1 * s, 0.8 * s)
    d.arc([cx + 0.35 * s, cy - 0.75 * s, cx + 1.05 * s, cy + 0.55 * s],
          start=270, end=90, fill=SKY, width=7)
    d.arc([cx + 0.55 * s, cy - 0.95 * s, cx + 1.25 * s, cy + 0.75 * s],
          start=270, end=90, fill=SKY, width=7)
    check(d, cx - 0.85 * s, cy + 0.7 * s, 0.28 * s)


def _w_flexible(d, cx, cy, s):
    # flexible: a bending S-curve + a sprout
    d.line([(cx - 1.0 * s, cy - 0.8 * s), (cx - 0.4 * s, cy - 0.2 * s),
            (cx + 0.2 * s, cy + 0.3 * s), (cx + 0.8 * s, cy + 0.85 * s)],
           fill=GREEN, width=10, joint='curve')
    sprout(d, cx - 0.85 * s, cy + 0.65 * s, 0.4 * s)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, GOLD)
    _dot(d, cx - 0.95 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_usable(d, cx, cy, s):
    # usable: a gear that works + a check
    gear(d, cx - 0.2 * s, cy - 0.1 * s, 0.85 * s)
    check(d, cx + 0.85 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_lockable(d, cx, cy, s):
    # lockable: a lock + a key + a check
    lock(d, cx - 0.3 * s, cy - 0.05 * s, 0.85 * s)
    key(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s)
    check(d, cx + 0.85 * s, cy + 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_foldable(d, cx, cy, s):
    # foldable: a sheet folding over + a fold arrow
    d.rectangle([cx - 0.9 * s, cy - 0.8 * s, cx + 0.9 * s, cy + 0.7 * s],
                outline=WHITE, width=8)
    d.line([(cx - 0.9 * s, cy - 0.05 * s), (cx + 0.9 * s, cy - 0.05 * s)],
           fill=GOLD, width=7)
    arrow_down(d, cx + 0.5 * s, cy - 0.8 * s, cy - 0.15 * s, GOLD, w=7)
    _dot(d, cx - 0.95 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_playable(d, cx, cy, s):
    # playable: a play triangle + a music note
    d.polygon([(cx - 0.55 * s, cy - 0.7 * s), (cx - 0.55 * s, cy + 0.7 * s),
               (cx + 0.7 * s, cy)], fill=GOLD)
    music_note(d, cx + 0.9 * s, cy + 0.55 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.75 * s, 0.09 * s, SKY)


def _w_countable(d, cx, cy, s):
    # countable: the numbers 1 2 3 in a row + gold dots
    txt(d, cx - 0.65 * s, cy - 0.25 * s, '1', 0.55 * s, GOLD)
    txt(d, cx, cy - 0.25 * s, '2', 0.55 * s, WHITE)
    txt(d, cx + 0.65 * s, cy - 0.25 * s, '3', 0.55 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.55 * s), (cx + 1.05 * s, cy + 0.55 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 0.65 * s, cy + 0.9 * s, 0.09 * s, GOLD)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, WHITE)
    _dot(d, cx + 0.65 * s, cy + 0.9 * s, 0.09 * s, SKY)


def _w_fashionable(d, cx, cy, s):
    # fashionable: a smiling figure + a heart + a bag + gold dots
    figure(d, cx - 0.2 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.2 * s, 0.75 * s)
    heart(d, cx + 0.75 * s, cy - 0.6 * s, 0.3 * s, RED)
    bag(d, cx + 0.8 * s, cy + 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.75 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_grade2_some(d, cx, cy, s):
    """-some thumbnail: full of something — a figure ringed with dots."""
    figure(d, cx, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx, cy + 0.25 * s, 0.75 * s)
    for dx, dy, c in ((-0.95, -0.6, GOLD), (0.95, -0.7, SKY),
                      (-1.0, 0.5, RED), (1.0, 0.45, GOLD),
                      (0.0, -0.95, GOLD), (-0.45, -0.85, SKY)):
        _dot(d, cx + dx * s, cy + dy * s, 0.11 * s, c)


def _p_prefix_grade2_ory(d, cx, cy, s):
    """-ory thumbnail: a place — a house + a globe."""
    house(d, cx - 0.35 * s, cy + 0.15 * s, 0.8 * s)
    globe(d, cx + 0.75 * s, cy - 0.55 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.7 * s, 0.1 * s, SKY)


def _p_prefix_grade2_ese(d, cx, cy, s):
    """-ese thumbnail: a people / language — globe + speech bubble."""
    globe(d, cx - 0.3 * s, cy + 0.15 * s, 0.75 * s)
    speech(d, cx + 0.75 * s, cy - 0.55 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.65 * s, 0.1 * s, RED)


def _p_prefix_grade2_ward(d, cx, cy, s):
    """-ward thumbnail: toward a direction — a big gold arrow."""
    arrow_right(d, cx - 1.15 * s, cx + 1.15 * s, cy, GOLD, w=12)
    _compass(d, cx - 0.55 * s, cy - 0.75 * s, 0.35 * s)
    _dot(d, cx + 0.95 * s, cy + 0.75 * s, 0.1 * s, SKY)


def _p_prefix_grade2_tion(d, cx, cy, s):
    """-tion thumbnail: an act / thing — a gear + a document."""
    gear(d, cx - 0.3 * s, cy - 0.1 * s, 0.8 * s)
    doc(d, cx + 0.75 * s, cy + 0.45 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.1 * s, SKY)


def _p_prefix_grade2_able(d, cx, cy, s):
    """-able thumbnail: can do — a cheering figure + a big check."""
    figure(d, cx - 0.3 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.3 * s, 0.7 * s)
    _arms_up(d, cx - 0.3 * s, cy + 0.3 * s, 0.7 * s)
    check(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.1 * s, GOLD)


# ------------------------------------------------------------------ registry
PICTOS = {
    'lonesome': _w_lonesome, 'troublesome': _w_troublesome,
    'awesome': _w_awesome, 'handsome': _w_handsome,
    'tiresome': _w_tiresome, 'wholesome': _w_wholesome,
    'bothersome': _w_bothersome, 'fearsome': _w_fearsome,
    'quarrelsome': _w_quarrelsome, 'cumbersome': _w_cumbersome,
    'gruesome': _w_gruesome, 'loathsome': _w_loathsome,
    'noisome': _w_noisome, 'irksome': _w_irksome,
    'fulsome': _w_fulsome, 'meddlesome': _w_meddlesome,
    'winsome': _w_winsome, 'wearisome': _w_wearisome,
    'lissome': _w_lissome, 'blithesome': _w_blithesome,
    'twosome': _w_twosome, 'foursome': _w_foursome,
    'laboratory': _w_laboratory, 'factory': _w_factory,
    'memory': _w_memory, 'dormitory': _w_dormitory,
    'observatory': _w_observatory, 'directory': _w_directory,
    'inventory': _w_inventory, 'lavatory': _w_lavatory,
    'territory': _w_territory, 'sensory': _w_sensory,
    'mandatory': _w_mandatory, 'advisory': _w_advisory,
    'refectory': _w_refectory, 'conservatory': _w_conservatory,
    'promissory': _w_promissory, 'explanatory': _w_explanatory,
    'preparatory': _w_preparatory,
    'Chinese': _w_Chinese, 'Japanese': _w_Japanese,
    'Portuguese': _w_Portuguese, 'Vietnamese': _w_Vietnamese,
    'Sudanese': _w_Sudanese, 'Nepalese': _w_Nepalese,
    'Burmese': _w_Burmese, 'Taiwanese': _w_Taiwanese,
    'Lebanese': _w_Lebanese, 'Maltese': _w_Maltese,
    'Congolese': _w_Congolese, 'Senegalese': _w_Senegalese,
    'Gabonese': _w_Gabonese, 'Togolese': _w_Togolese,
    'Bhutanese': _w_Bhutanese, 'Guyanese': _w_Guyanese,
    'Surinamese': _w_Surinamese, 'journalese': _w_journalese,
    'officialese': _w_officialese, 'legalese': _w_legalese,
    'computerese': _w_computerese, 'Cantonese': _w_Cantonese,
    'forward': _w_forward, 'backward': _w_backward,
    'toward': _w_toward, 'homeward': _w_homeward,
    'inward': _w_inward, 'outward': _w_outward,
    'eastward': _w_eastward, 'westward': _w_westward,
    'northward': _w_northward, 'southward': _w_southward,
    'skyward': _w_skyward, 'seaward': _w_seaward,
    'landward': _w_landward, 'windward': _w_windward,
    'leeward': _w_leeward, 'rearward': _w_rearward,
    'onward': _w_onward, 'afterward': _w_afterward,
    'heavenward': _w_heavenward, 'earthward': _w_earthward,
    'education': _w_education, 'action': _w_action,
    'decision': _w_decision, 'information': _w_information,
    'invitation': _w_invitation, 'collection': _w_collection,
    'connection': _w_connection, 'direction': _w_direction,
    'protection': _w_protection, 'construction': _w_construction,
    'invention': _w_invention, 'prediction': _w_prediction,
    'discussion': _w_discussion, 'question': _w_question,
    'suggestion': _w_suggestion, 'competition': _w_competition,
    'preparation': _w_preparation, 'translation': _w_translation,
    'celebration': _w_celebration, 'decoration': _w_decoration,
    'graduation': _w_graduation, 'donation': _w_donation,
    'station': _w_station,
    'comfortable': _w_comfortable, 'acceptable': _w_acceptable,
    'valuable': _w_valuable, 'available': _w_available,
    'readable': _w_readable, 'washable': _w_washable,
    'breakable': _w_breakable, 'drinkable': _w_drinkable,
    'eatable': _w_eatable, 'portable': _w_portable,
    'adjustable': _w_adjustable, 'removable': _w_removable,
    'reusable': _w_reusable, 'recyclable': _w_recyclable,
    'visible': _w_visible, 'audible': _w_audible,
    'flexible': _w_flexible, 'usable': _w_usable,
    'lockable': _w_lockable, 'foldable': _w_foldable,
    'playable': _w_playable, 'countable': _w_countable,
    'fashionable': _w_fashionable,
    'prefix-grade2-some': _p_prefix_grade2_some,
    'prefix-grade2-ory': _p_prefix_grade2_ory,
    'prefix-grade2-ese': _p_prefix_grade2_ese,
    'prefix-grade2-ward': _p_prefix_grade2_ward,
    'prefix-grade2-tion': _p_prefix_grade2_tion,
    'prefix-grade2-able': _p_prefix_grade2_able,
}
