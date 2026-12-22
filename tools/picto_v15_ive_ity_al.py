#!/usr/bin/env python3
"""Pictograms for Pictorary v1.5.0 — Batch 2 suffixes -ive, -ity, -al
(Group A: 67 words + 3 thumbnails).

Style: same flat pictogram style as picto_v14_ful_less (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.

Meanings follow gemini-output-grade-pre2-suffix-run1-part1.md (-ive,
-ity) and part2.md (-al) with tools/batch2-decisions.md applied:
city DROPPED, university DROPPED, electricity promoted to -ity video;
offensive = "not pleasant" (not aggressive), security = "safety
(guards / guarantee)", native = "inborn".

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


def _barbell(d, cx, cy, s, color=GOLD):
    d.line([(cx - 1.0 * s, cy), (cx + 1.0 * s, cy)], fill=color, width=8)
    for dx in (-1.05, 1.05):
        d.ellipse([cx + dx * s - 0.24 * s, cy - 0.24 * s,
                   cx + dx * s + 0.24 * s, cy + 0.24 * s], fill=color)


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


def _tooth(d, cx, cy, s, color=WHITE):
    d.ellipse([cx - 0.55 * s, cy - 0.55 * s, cx + 0.05 * s, cy + 0.35 * s],
              fill=color)
    d.ellipse([cx - 0.05 * s, cy - 0.55 * s, cx + 0.55 * s, cy + 0.35 * s],
              fill=color)
    d.polygon([(cx - 0.5 * s, cy + 0.05 * s), (cx + 0.5 * s, cy + 0.05 * s),
               (cx + 0.25 * s, cy + 0.75 * s), (cx, cy + 0.25 * s),
               (cx - 0.25 * s, cy + 0.75 * s)], fill=color)


def _traffic(d, cx, cy, s):
    d.rectangle([cx - 0.45 * s, cy - 1.0 * s, cx + 0.45 * s, cy + 1.0 * s],
                fill=WHITE)
    for i, c in enumerate((RED, GOLD, GREEN)):
        y = cy + (i - 1) * 0.62 * s
        d.ellipse([cx - 0.28 * s, y - 0.28 * s, cx + 0.28 * s, y + 0.28 * s],
                  fill=c if i == 2 else NAVY)
        if i == 2:
            d.ellipse([cx - 0.36 * s, y - 0.36 * s, cx + 0.36 * s,
                       y + 0.36 * s], outline=GOLD, width=5)


# ------------------------------------------------------------------ -ive video
def _w_active(d, cx, cy, s):
    figure(d, cx - 0.2 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.15 * s, 0.8 * s)
    wind_lines(d, cx - 0.9 * s, cy - 0.3 * s, 0.5 * s)
    sun(d, cx + 0.95 * s, cy - 0.8 * s, 0.35 * s)
    sprout(d, cx + 0.9 * s, cy + 0.7 * s, 0.4 * s)
    star(d, cx - 1.05 * s, cy - 0.8 * s, 0.18 * s, SKY)


def _w_creative(d, cx, cy, s):
    bulb(d, cx, cy - 0.35 * s, 0.75 * s)
    pencil(d, cx + 0.85 * s, cy + 0.45 * s, 0.6 * s)
    star(d, cx - 0.95 * s, cy - 0.65 * s, 0.24 * s)
    star(d, cx - 0.85 * s, cy + 0.65 * s, 0.18 * s, SKY)
    d.ellipse([cx - 0.35 * s, cy + 0.55 * s, cx + 0.35 * s, cy + 1.0 * s],
              outline=GOLD, width=6)


def _w_expensive(d, cx, cy, s):
    coin(d, cx - 0.2 * s, cy - 0.1 * s, 0.75 * s)
    arrow_up(d, cx + 0.85 * s, cy + 0.45 * s, cy - 0.75 * s, RED, w=8)
    coin(d, cx - 0.85 * s, cy + 0.7 * s, 0.35 * s)
    coin(d, cx + 0.35 * s, cy + 0.75 * s, 0.3 * s)
    star(d, cx + 0.9 * s, cy + 0.75 * s, 0.18 * s)


# ------------------------------------------------------------------ -ive added
def _w_attractive(d, cx, cy, s):
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.2 * s, 0.75 * s)
    heart(d, cx + 0.45 * s, cy - 0.35 * s, 0.55 * s, RED)
    heart(d, cx + 0.95 * s, cy + 0.55 * s, 0.3 * s, GOLD)
    star(d, cx + 0.45 * s, cy + 0.85 * s, 0.2 * s, GOLD)
    star(d, cx - 1.0 * s, cy - 0.75 * s, 0.18 * s)


def _w_effective(d, cx, cy, s):
    bottle(d, cx - 0.35 * s, cy - 0.05 * s, 0.85 * s)
    check(d, cx + 0.75 * s, cy + 0.5 * s, 0.42 * s)
    figure(d, cx + 0.75 * s, cy - 0.65 * s, 0.45 * s, WHITE)
    _smile(d, cx + 0.75 * s, cy - 0.65 * s, 0.45 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.18 * s, SKY)


def _w_protective(d, cx, cy, s):
    shield(d, cx - 0.15 * s, cy - 0.15 * s, 0.95 * s)
    figure(d, cx + 0.55 * s, cy + 0.55 * s, 0.5 * s, SKY)
    _smile(d, cx + 0.55 * s, cy + 0.55 * s, 0.5 * s)
    star(d, cx - 0.95 * s, cy - 0.85 * s, 0.2 * s)


def _w_destructive(d, cx, cy, s):
    cloud(d, cx - 0.2 * s, cy - 0.65 * s, 0.7 * s, SKY)
    _bolt(d, cx - 0.2 * s, cy + 0.0 * s, 0.55 * s, RED)
    tree(d, cx + 0.75 * s, cy + 0.45 * s, 0.55 * s)
    d.line([(cx + 0.35 * s, cy + 0.75 * s), (cx + 1.15 * s, cy + 0.15 * s)],
           fill=RED, width=8)
    d.line([(cx - 1.1 * s, cy + 0.85 * s), (cx - 0.3 * s, cy + 0.85 * s)],
           fill=WHITE, width=7)


def _w_productive(d, cx, cy, s):
    gear(d, cx - 0.35 * s, cy - 0.2 * s, 0.7 * s)
    coin(d, cx + 0.65 * s, cy + 0.45 * s, 0.45 * s)
    arrow_up(d, cx + 0.65 * s, cy - 0.05 * s, cy - 0.75 * s, GOLD, w=7)
    sprout(d, cx - 0.95 * s, cy + 0.65 * s, 0.4 * s)
    check(d, cx + 0.95 * s, cy - 0.75 * s, 0.3 * s)


def _w_informative(d, cx, cy, s):
    book(d, cx - 0.2 * s, cy + 0.05 * s, 0.9 * s)
    bulb(d, cx + 0.8 * s, cy - 0.6 * s, 0.45 * s)
    star(d, cx - 0.95 * s, cy - 0.8 * s, 0.2 * s)
    star(d, cx + 0.95 * s, cy + 0.6 * s, 0.16 * s, SKY)


def _w_talkative(d, cx, cy, s):
    figure(d, cx - 0.45 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.3 * s, 0.75 * s)
    speech(d, cx + 0.65 * s, cy - 0.55 * s, 0.55 * s)
    speech(d, cx + 0.15 * s, cy - 0.95 * s, 0.35 * s, SKY)
    speech(d, cx + 1.05 * s, cy + 0.15 * s, 0.35 * s, GOLD)


def _w_inventive(d, cx, cy, s):
    bulb(d, cx - 0.25 * s, cy - 0.4 * s, 0.7 * s)
    gear(d, cx + 0.65 * s, cy + 0.45 * s, 0.55 * s)
    figure(d, cx - 0.75 * s, cy + 0.55 * s, 0.45 * s, WHITE)
    _smile(d, cx - 0.75 * s, cy + 0.55 * s, 0.45 * s)
    star(d, cx + 0.85 * s, cy - 0.8 * s, 0.22 * s)


def _w_decorative(d, cx, cy, s):
    d.line([(cx - 1.2 * s, cy - 0.6 * s), (cx + 1.2 * s, cy - 0.6 * s)],
           fill=GOLD, width=6)
    for dx, c in ((-0.9, RED), (-0.3, GOLD), (0.3, SKY), (0.9, GREEN)):
        star(d, cx + dx * s, cy - 0.15 * s, 0.26 * s, c)
    d.line([(cx - 1.2 * s, cy + 0.55 * s), (cx + 1.2 * s, cy + 0.55 * s)],
           fill=WHITE, width=6)
    star(d, cx - 0.6 * s, cy + 0.85 * s, 0.2 * s, GOLD)
    star(d, cx + 0.6 * s, cy + 0.85 * s, 0.2 * s, RED)


def _w_explosive(d, cx, cy, s):
    star(d, cx, cy, 0.8 * s, GOLD)
    flame(d, cx - 0.55 * s, cy + 0.55 * s, 0.45 * s)
    for k in range(8):
        a = k * math.pi / 4
        d.line([(cx + 0.95 * s * math.cos(a), cy + 0.95 * s * math.sin(a)),
                (cx + 1.3 * s * math.cos(a), cy + 1.3 * s * math.sin(a))],
               fill=ORANGE, width=8)
    cloud(d, cx + 0.9 * s, cy - 0.85 * s, 0.35 * s)


def _w_impressive(d, cx, cy, s):
    figure(d, cx, cy + 0.35 * s, 0.8 * s, WHITE)
    _smile(d, cx, cy + 0.35 * s, 0.8 * s)
    _arms_up(d, cx, cy + 0.35 * s, 0.8 * s)
    star(d, cx, cy - 0.75 * s, 0.5 * s, GOLD)
    star(d, cx - 1.05 * s, cy - 0.5 * s, 0.18 * s, SKY)
    star(d, cx + 1.05 * s, cy - 0.5 * s, 0.18 * s, SKY)


def _w_aggressive(d, cx, cy, s):
    dog(d, cx - 0.25 * s, cy + 0.25 * s, 0.85 * s)
    d.line([(cx - 0.9 * s, cy - 0.65 * s), (cx - 0.5 * s, cy - 0.95 * s),
            (cx - 0.1 * s, cy - 0.65 * s), (cx + 0.3 * s, cy - 0.95 * s),
            (cx + 0.7 * s, cy - 0.65 * s)], fill=RED, width=7, joint='curve')
    star(d, cx + 0.95 * s, cy - 0.75 * s, 0.22 * s, RED)
    _bolt(d, cx + 0.85 * s, cy + 0.55 * s, 0.4 * s, RED)


def _w_defensive(d, cx, cy, s):
    shield(d, cx, cy - 0.1 * s, 0.9 * s)
    figure(d, cx - 0.85 * s, cy + 0.55 * s, 0.45 * s, WHITE)
    figure(d, cx + 0.85 * s, cy + 0.55 * s, 0.45 * s, SKY)
    d.line([(cx - 1.15 * s, cy + 0.9 * s), (cx + 1.15 * s, cy + 0.9 * s)],
           fill=GOLD, width=7)


def _w_offensive(d, cx, cy, s):
    # "not pleasant": a remark that disgusts the listener
    figure(d, cx - 0.45 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _frown(d, cx - 0.45 * s, cy + 0.3 * s, 0.75 * s)
    d.line([(cx - 0.75 * s, cy + 0.15 * s), (cx - 0.15 * s, cy + 0.15 * s)],
           fill=WHITE, width=6)
    _bubble(d, cx + 0.7 * s, cy - 0.55 * s, 0.55 * s)
    redx(d, cx + 0.7 * s, cy - 0.55 * s, 0.4 * s, RED, 10)
    for dx in (-0.1, 0.25):
        d.line([(cx + dx * s, cy - 0.95 * s), (cx + dx * s, cy - 0.7 * s)],
               fill=SKY, width=5)


def _w_sensitive(d, cx, cy, s):
    figure(d, cx, cy + 0.15 * s, 0.8 * s, WHITE)
    _frown(d, cx, cy + 0.15 * s, 0.8 * s)
    d.ellipse([cx + 0.45 * s, cy - 0.1 * s, cx + 0.75 * s, cy + 0.2 * s],
              fill=RED)
    drop(d, cx - 0.85 * s, cy - 0.6 * s, 0.22 * s)
    drop(d, cx + 0.95 * s, cy - 0.55 * s, 0.18 * s, GOLD)
    d.line([(cx - 1.0 * s, cy + 0.55 * s), (cx - 0.7 * s, cy + 0.55 * s)],
           fill=SKY, width=5)


def _w_positive(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.3 * s, 0.75 * s)
    _plus(d, cx + 0.75 * s, cy - 0.55 * s, 0.55 * s, GOLD)
    sun(d, cx + 0.85 * s, cy + 0.6 * s, 0.3 * s)
    sprout(d, cx - 1.0 * s, cy + 0.7 * s, 0.35 * s)


def _w_negative(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _frown(d, cx - 0.35 * s, cy + 0.3 * s, 0.75 * s)
    _minus(d, cx + 0.75 * s, cy - 0.55 * s, 0.55 * s, RED)
    cloud(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s, SKY)
    drop(d, cx - 1.0 * s, cy - 0.6 * s, 0.18 * s)


def _w_native(d, cx, cy, s):
    # inborn: a baby where it was born, at home
    house(d, cx - 0.55 * s, cy + 0.15 * s, 0.7 * s)
    figure(d, cx + 0.65 * s, cy + 0.35 * s, 0.55 * s, SKY)
    _smile(d, cx + 0.65 * s, cy + 0.35 * s, 0.55 * s)
    heart(d, cx + 0.65 * s, cy - 0.55 * s, 0.3 * s, GOLD)
    star(d, cx - 0.95 * s, cy - 0.85 * s, 0.18 * s)


def _w_massive(d, cx, cy, s):
    d.ellipse([cx - 1.0 * s, cy - 0.75 * s, cx + 0.6 * s, cy + 0.85 * s],
              fill=WHITE)
    d.ellipse([cx - 0.75 * s, cy - 0.5 * s, cx - 0.25 * s, cy, ], fill=SKY)
    figure(d, cx + 0.95 * s, cy + 0.55 * s, 0.35 * s, GOLD)
    _frown(d, cx + 0.95 * s, cy + 0.55 * s, 0.35 * s)
    d.line([(cx - 1.0 * s, cy + 0.95 * s), (cx + 1.0 * s, cy + 0.95 * s)],
           fill=GOLD, width=7)


def _w_supportive(d, cx, cy, s):
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.2 * s, 0.75 * s)
    figure(d, cx + 0.6 * s, cy + 0.45 * s, 0.55 * s, SKY)
    _smile(d, cx + 0.6 * s, cy + 0.45 * s, 0.55 * s)
    d.line([(cx - 0.25 * s, cy + 0.1 * s), (cx + 0.3 * s, cy + 0.3 * s)],
           fill=GOLD, width=7)
    heart(d, cx + 0.1 * s, cy - 0.75 * s, 0.3 * s, GOLD)
    check(d, cx + 1.05 * s, cy - 0.6 * s, 0.3 * s)

# ------------------------------------------------------------------ -ity video
def _w_electricity(d, cx, cy, s):
    bulb(d, cx - 0.15 * s, cy - 0.25 * s, 0.85 * s)
    _bolt(d, cx + 0.85 * s, cy + 0.45 * s, 0.5 * s)
    d.line([(cx - 1.1 * s, cy + 0.85 * s), (cx - 0.3 * s, cy + 0.85 * s)],
           fill=GOLD, width=7)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.18 * s, SKY)


def _w_ability(d, cx, cy, s):
    figure(d, cx, cy + 0.45 * s, 0.75 * s, WHITE)
    _smile(d, cx, cy + 0.45 * s, 0.75 * s)
    _arms_up(d, cx, cy + 0.45 * s, 0.75 * s)
    _barbell(d, cx, cy - 0.75 * s, 0.75 * s)
    star(d, cx + 1.1 * s, cy - 0.85 * s, 0.2 * s)


def _w_activity(d, cx, cy, s):
    fig2(d, cx, cy + 0.25 * s, 0.85 * s)
    d.ellipse([cx, cy - 0.95 * s, cx + 0.7 * s, cy - 0.25 * s], fill=ORANGE)
    d.line([(cx, cy - 0.6 * s), (cx + 0.7 * s, cy - 0.6 * s)], fill=NAVY,
           width=5)
    sun(d, cx + 0.95 * s, cy - 0.8 * s, 0.3 * s)
    sprout(d, cx - 1.05 * s, cy + 0.75 * s, 0.35 * s)


# ------------------------------------------------------------------ -ity added
def _w_security(d, cx, cy, s):
    # safety by guards / guarantee: shield + lock + check
    shield(d, cx - 0.2 * s, cy - 0.15 * s, 0.9 * s)
    lock(d, cx + 0.7 * s, cy + 0.5 * s, 0.5 * s)
    check(d, cx + 0.85 * s, cy - 0.75 * s, 0.32 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.18 * s, SKY)


def _w_community(d, cx, cy, s):
    fig3(d, cx, cy + 0.1 * s, 0.85 * s)
    house(d, cx, cy - 0.85 * s, 0.45 * s)
    heart(d, cx, cy + 0.85 * s, 0.28 * s, GOLD)


def _w_hospitality(d, cx, cy, s):
    house(d, cx - 0.35 * s, cy - 0.05 * s, 0.8 * s)
    cup(d, cx + 0.75 * s, cy + 0.5 * s, 0.5 * s)
    heart(d, cx + 0.75 * s, cy - 0.65 * s, 0.32 * s, GOLD)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.18 * s)


def _w_humidity(d, cx, cy, s):
    cloud(d, cx, cy - 0.45 * s, 0.85 * s)
    drop(d, cx - 0.55 * s, cy + 0.45 * s, 0.3 * s)
    drop(d, cx + 0.05 * s, cy + 0.6 * s, 0.35 * s)
    drop(d, cx + 0.65 * s, cy + 0.4 * s, 0.28 * s)
    txt(d, cx + 0.95 * s, cy - 0.85 * s, '80%', 0.32 * s, GOLD)


def _w_gravity(d, cx, cy, s):
    globe(d, cx - 0.55 * s, cy + 0.45 * s, 0.55 * s)
    d.ellipse([cx + 0.35 * s, cy - 0.85 * s, cx + 0.95 * s, cy - 0.25 * s],
              fill=RED)
    arrow_down(d, cx + 0.65 * s, cy - 0.15 * s, cy + 0.55 * s, GOLD, w=7)
    d.line([(cx - 1.1 * s, cy + 0.95 * s), (cx + 1.1 * s, cy + 0.95 * s)],
           fill=WHITE, width=7)


def _w_density(d, cx, cy, s):
    # many dots packed tight in one small area: high density
    cols = (WHITE, GOLD, SKY)
    i = 0
    for row, dy in enumerate((-0.6, -0.2, 0.2, 0.6)):
        for dx in (-0.6, -0.2, 0.2, 0.6):
            c = cols[i % 3]
            i += 1
            d.ellipse([cx + dx * s - 0.16 * s, cy + dy * s - 0.16 * s,
                       cx + dx * s + 0.16 * s, cy + dy * s + 0.16 * s],
                      fill=c)
    # one lone dot far away: low density by contrast
    d.ellipse([cx + 1.05 * s - 0.14 * s, cy - 0.85 * s - 0.14 * s,
               cx + 1.05 * s + 0.14 * s, cy - 0.85 * s + 0.14 * s],
              fill=SKY)
    d.ellipse([cx - 1.05 * s, cy + 0.85 * s - 0.14 * s,
               cx - 1.05 * s + 0.28 * s, cy + 0.85 * s + 0.14 * s],
              outline=WHITE, width=5)


def _w_purity(d, cx, cy, s):
    drop(d, cx, cy - 0.1 * s, 0.8 * s, WHITE)
    star(d, cx - 0.85 * s, cy - 0.75 * s, 0.22 * s)
    star(d, cx + 0.85 * s, cy - 0.6 * s, 0.18 * s, SKY)
    star(d, cx + 0.9 * s, cy + 0.55 * s, 0.16 * s, GOLD)
    d.line([(cx - 0.9 * s, cy + 0.85 * s), (cx + 0.9 * s, cy + 0.85 * s)],
           fill=SKY, width=6)


def _w_safety(d, cx, cy, s):
    # plain safety (vs security = guards): helmet + green check
    d.pieslice([cx - 0.85 * s, cy - 0.75 * s, cx + 0.85 * s, cy + 0.55 * s],
               start=180, end=360, fill=WHITE)
    d.rectangle([cx - 0.85 * s, cy - 0.15 * s, cx + 0.85 * s, cy + 0.05 * s],
                fill=GOLD)
    check(d, cx + 0.85 * s, cy + 0.65 * s, 0.4 * s)
    figure(d, cx - 0.55 * s, cy + 0.55 * s, 0.45 * s, SKY)
    _smile(d, cx - 0.55 * s, cy + 0.55 * s, 0.45 * s)


def _w_beauty(d, cx, cy, s):
    d.line([(cx, cy + 0.05 * s), (cx, cy + 0.95 * s)], fill=GREEN, width=8)
    d.ellipse([cx - 0.45 * s, cy + 0.35 * s, cx - 0.05 * s, cy + 0.6 * s],
              fill=GREEN)
    for dx, dy in ((0.0, -0.55), (0.52, -0.17), (0.32, 0.44),
                   (-0.32, 0.44), (-0.52, -0.17)):
        d.ellipse([cx + (dx - 0.28) * s, cy - 0.45 * s + (dy - 0.28) * s,
                   cx + (dx + 0.28) * s, cy - 0.45 * s + (dy + 0.28) * s],
                  fill=RED)
    d.ellipse([cx - 0.25 * s, cy - 0.7 * s, cx + 0.25 * s, cy - 0.2 * s],
              fill=GOLD)
    star(d, cx + 1.0 * s, cy - 0.7 * s, 0.2 * s)
    star(d, cx - 1.0 * s, cy - 0.5 * s, 0.16 * s, SKY)


def _w_liberty(d, cx, cy, s):
    figure(d, cx - 0.15 * s, cy + 0.35 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.35 * s, 0.8 * s)
    _arms_up(d, cx - 0.15 * s, cy + 0.35 * s, 0.8 * s)
    flame(d, cx + 0.85 * s, cy - 0.65 * s, 0.45 * s)
    sun(d, cx - 1.0 * s, cy - 0.8 * s, 0.28 * s)
    d.line([(cx - 1.15 * s, cy + 0.95 * s), (cx + 1.15 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_property(d, cx, cy, s):
    house(d, cx - 0.25 * s, cy - 0.1 * s, 0.85 * s)
    d.line([(cx - 1.15 * s, cy + 0.75 * s), (cx + 1.15 * s, cy + 0.75 * s)],
           fill=GOLD, width=6)
    for dx in (-0.85, -0.3, 0.25, 0.8):
        d.line([(cx + dx * s, cy + 0.75 * s), (cx + dx * s, cy + 1.0 * s)],
               fill=GOLD, width=5)
    key(d, cx + 0.9 * s, cy - 0.7 * s, 0.4 * s)


def _w_equality(d, cx, cy, s):
    scale(d, cx, cy, 0.95 * s)
    star(d, cx, cy - 1.05 * s, 0.2 * s, GOLD)
    d.ellipse([cx - 0.15 * s, cy + 0.85 * s, cx + 0.15 * s, cy + 1.05 * s],
              fill=GOLD)


def _w_majority(d, cx, cy, s):
    fig3(d, cx - 0.25 * s, cy - 0.1 * s, 0.8 * s)
    figure(d, cx + 0.95 * s, cy + 0.35 * s, 0.5 * s, GOLD)
    check(d, cx - 0.25 * s, cy - 0.95 * s, 0.3 * s)
    arrow_right(d, cx - 0.9 * s, cx + 0.4 * s, cy + 0.95 * s, GOLD, w=6)


def _w_minority(d, cx, cy, s):
    fig3(d, cx + 0.25 * s, cy - 0.1 * s, 0.8 * s)
    figure(d, cx - 0.95 * s, cy + 0.35 * s, 0.5 * s, GOLD)
    d.ellipse([cx - 0.95 * s, cy - 0.95 * s, cx - 0.55 * s, cy - 0.55 * s],
              outline=GOLD, width=6)
    arrow_left(d, cx + 0.9 * s, cx - 0.4 * s, cy + 0.95 * s, SKY, w=6)


def _w_curiosity(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.75 * s)
    mag(d, cx + 0.55 * s, cy - 0.4 * s, 0.6 * s)
    star(d, cx + 0.55 * s, cy - 0.4 * s, 0.25 * s, GOLD)
    bulb(d, cx + 0.95 * s, cy + 0.6 * s, 0.35 * s)


def _w_popularity(d, cx, cy, s):
    figure(d, cx, cy + 0.25 * s, 0.8 * s, WHITE)
    _smile(d, cx, cy + 0.25 * s, 0.8 * s)
    _arms_up(d, cx, cy + 0.25 * s, 0.8 * s)
    heart(d, cx - 1.0 * s, cy - 0.6 * s, 0.3 * s, RED)
    heart(d, cx + 1.0 * s, cy - 0.75 * s, 0.26 * s, RED)
    star(d, cx - 0.95 * s, cy + 0.55 * s, 0.18 * s)
    star(d, cx + 0.95 * s, cy + 0.5 * s, 0.18 * s, SKY)


def _w_possibility(d, cx, cy, s):
    d.rectangle([cx - 0.85 * s, cy - 0.95 * s, cx + 0.85 * s, cy + 0.95 * s],
                outline=WHITE, width=9)
    sun(d, cx, cy - 0.35 * s, 0.45 * s)
    star(d, cx, cy + 0.55 * s, 0.3 * s, GOLD)
    arrow_right(d, cx - 0.55 * s, cx + 1.3 * s, cy - 0.95 * s, GOLD, w=7)


def _w_priority(d, cx, cy, s):
    clipboard(d, cx - 0.15 * s, cy, 0.9 * s)
    star(d, cx - 0.15 * s, cy - 0.55 * s, 0.3 * s, GOLD)
    check(d, cx - 0.15 * s, cy + 0.15 * s, 0.35 * s)
    arrow_up(d, cx + 0.85 * s, cy + 0.7 * s, cy - 0.7 * s, GOLD, w=7)
    txt(d, cx + 0.85 * s, cy + 0.95 * s, '1', 0.4 * s, GOLD)


# ------------------------------------------------------------------ -al video
def _w_natural(d, cx, cy, s):
    tree(d, cx - 0.35 * s, cy + 0.1 * s, 0.85 * s)
    sun(d, cx + 0.85 * s, cy - 0.75 * s, 0.35 * s)
    sprout(d, cx + 0.7 * s, cy + 0.65 * s, 0.45 * s)
    d.line([(cx - 1.15 * s, cy + 0.95 * s), (cx + 1.15 * s, cy + 0.95 * s)],
           fill=GREEN, width=7)


def _w_national(d, cx, cy, s):
    flag(d, cx - 0.35 * s, cy - 0.25 * s, 0.85 * s, RED)
    buildings(d, cx + 0.45 * s, cy + 0.5 * s, 0.6 * s)
    star(d, cx - 0.95 * s, cy - 0.85 * s, 0.18 * s)
    star(d, cx + 0.95 * s, cy - 0.8 * s, 0.18 * s, SKY)


def _w_musical(d, cx, cy, s):
    music_note(d, cx - 0.45 * s, cy - 0.25 * s, 0.85 * s)
    music_note(d, cx + 0.7 * s, cy + 0.35 * s, 0.55 * s, SKY)
    star(d, cx + 0.85 * s, cy - 0.8 * s, 0.2 * s)
    d.line([(cx - 1.1 * s, cy + 0.85 * s), (cx + 1.1 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)


# ------------------------------------------------------------------ -al added
def _w_personal(d, cx, cy, s):
    figure(d, cx, cy + 0.15 * s, 0.85 * s, WHITE)
    _smile(d, cx, cy + 0.15 * s, 0.85 * s)
    star(d, cx + 0.85 * s, cy - 0.75 * s, 0.3 * s, GOLD)
    heart(d, cx - 0.95 * s, cy - 0.6 * s, 0.28 * s, RED)
    ring(d, cx, cy + 0.15 * s, 0.95 * s, GOLD, 7)


def _w_cultural(d, cx, cy, s):
    globe(d, cx - 0.55 * s, cy - 0.15 * s, 0.6 * s)
    book(d, cx + 0.55 * s, cy + 0.35 * s, 0.6 * s)
    music_note(d, cx + 0.65 * s, cy - 0.7 * s, 0.45 * s)
    flag(d, cx - 0.95 * s, cy + 0.55 * s, 0.4 * s, GOLD)


def _w_central(d, cx, cy, s):
    target(d, cx, cy, 0.95 * s)
    d.ellipse([cx - 0.2 * s, cy - 0.2 * s, cx + 0.2 * s, cy + 0.2 * s],
              fill=GOLD)
    star(d, cx + 1.0 * s, cy - 0.85 * s, 0.18 * s)


def _w_original(d, cx, cy, s):
    d.rectangle([cx - 0.9 * s, cy - 0.8 * s, cx + 0.9 * s, cy + 0.7 * s],
                outline=GOLD, width=8)
    star(d, cx, cy - 0.05 * s, 0.42 * s)
    txt(d, cx, cy + 0.85 * s, '1', 0.4 * s, GOLD)
    d.polygon([(cx - 0.9 * s, cy + 0.7 * s), (cx - 0.2 * s, cy + 0.1 * s),
               (cx + 0.4 * s, cy + 0.7 * s)], fill=SKY)


def _w_global(d, cx, cy, s):
    globe(d, cx - 0.15 * s, cy + 0.1 * s, 0.85 * s)
    plane(d, cx + 0.85 * s, cy - 0.7 * s, 0.45 * s)
    star(d, cx - 1.0 * s, cy - 0.85 * s, 0.18 * s, GOLD)


def _w_tropical(d, cx, cy, s):
    tree(d, cx - 0.35 * s, cy + 0.05 * s, 0.85 * s)
    sun(d, cx + 0.85 * s, cy - 0.8 * s, 0.4 * s)
    waves(d, cx + 0.3 * s, cy + 0.85 * s, 0.7 * s)
    d.ellipse([cx - 1.05 * s, cy + 0.7 * s, cx - 0.55 * s, cy + 1.0 * s],
              fill=GOLD)


def _w_coastal(d, cx, cy, s):
    waves(d, cx - 0.3 * s, cy + 0.55 * s, 0.9 * s)
    road_h(d, cx, cy - 0.45 * s, 0.85 * s)
    house(d, cx + 0.85 * s, cy - 0.7 * s, 0.4 * s)
    sun(d, cx - 0.95 * s, cy - 0.85 * s, 0.28 * s)


def _w_seasonal(d, cx, cy, s):
    sun(d, cx - 0.55 * s, cy - 0.55 * s, 0.35 * s)
    snow(d, cx + 0.55 * s, cy - 0.55 * s, 0.35 * s)
    sprout(d, cx - 0.55 * s, cy + 0.55 * s, 0.4 * s)
    d.ellipse([cx + 0.3 * s, cy + 0.3 * s, cx + 0.8 * s, cy + 0.8 * s],
              fill=ORANGE)
    d.line([(cx, cy - 1.05 * s), (cx, cy + 1.05 * s)], fill=WHITE, width=5)
    d.line([(cx - 1.05 * s, cy), (cx + 1.05 * s, cy)], fill=WHITE, width=5)


def _w_magical(d, cx, cy, s):
    moon(d, cx - 0.55 * s, cy - 0.55 * s, 0.4 * s)
    star(d, cx + 0.45 * s, cy - 0.35 * s, 0.5 * s, GOLD)
    d.line([(cx - 0.9 * s, cy + 0.85 * s), (cx + 0.4 * s, cy - 0.35 * s)],
           fill=WHITE, width=8)
    star(d, cx + 0.95 * s, cy + 0.55 * s, 0.2 * s, SKY)
    star(d, cx - 0.95 * s, cy + 0.5 * s, 0.16 * s)


def _w_medical(d, cx, cy, s):
    _plus(d, cx - 0.2 * s, cy - 0.35 * s, 0.7 * s, RED, w=14)
    bag(d, cx + 0.65 * s, cy + 0.55 * s, 0.55 * s)
    figure(d, cx - 0.55 * s, cy + 0.55 * s, 0.45 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.55 * s, 0.45 * s)
    bottle(d, cx + 0.95 * s, cy - 0.7 * s, 0.35 * s)


def _w_physical(d, cx, cy, s):
    figure(d, cx - 0.15 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.15 * s, 0.8 * s)
    _arms_up(d, cx - 0.15 * s, cy + 0.15 * s, 0.8 * s)
    _barbell(d, cx - 0.15 * s, cy - 0.75 * s, 0.6 * s)
    heart(d, cx + 0.95 * s, cy + 0.6 * s, 0.28 * s, RED)


def _w_arrival(d, cx, cy, s):
    plane(d, cx - 0.2 * s, cy - 0.35 * s, 0.8 * s)
    arrow_down(d, cx + 0.85 * s, cy - 0.7 * s, cy + 0.2 * s, GOLD, w=7)
    road_h(d, cx, cy + 0.75 * s, 0.9 * s)
    clock(d, cx - 0.95 * s, cy - 0.8 * s, 0.3 * s)


def _w_survival(d, cx, cy, s):
    figure(d, cx, cy + 0.25 * s, 0.8 * s, WHITE)
    _smile(d, cx, cy + 0.25 * s, 0.8 * s)
    drop(d, cx + 0.9 * s, cy - 0.6 * s, 0.35 * s)
    sprout(d, cx - 0.95 * s, cy + 0.65 * s, 0.4 * s)
    sun(d, cx - 0.95 * s, cy - 0.8 * s, 0.3 * s)


def _w_signal(d, cx, cy, s):
    _traffic(d, cx - 0.35 * s, cy, 0.9 * s)
    figure(d, cx + 0.85 * s, cy + 0.45 * s, 0.5 * s, WHITE)
    _smile(d, cx + 0.85 * s, cy + 0.45 * s, 0.5 * s)
    check(d, cx + 0.95 * s, cy - 0.8 * s, 0.3 * s)


def _w_facial(d, cx, cy, s):
    d.ellipse([cx - 0.85 * s, cy - 0.95 * s, cx + 0.85 * s, cy + 0.95 * s],
              outline=WHITE, width=8)
    eye(d, cx - 0.3 * s, cy - 0.25 * s, 0.4 * s)
    eye(d, cx + 0.3 * s, cy - 0.25 * s, 0.4 * s)
    d.arc([cx - 0.35 * s, cy + 0.1 * s, cx + 0.35 * s, cy + 0.6 * s],
          start=0, end=180, fill=GOLD, width=6)
    star(d, cx + 0.95 * s, cy - 0.85 * s, 0.18 * s)


def _w_manual(d, cx, cy, s):
    gear(d, cx - 0.4 * s, cy - 0.2 * s, 0.65 * s)
    figure(d, cx + 0.6 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _smile(d, cx + 0.6 * s, cy + 0.3 * s, 0.6 * s)
    d.line([(cx + 0.3 * s, cy + 0.1 * s), (cx + 0.85 * s, cy - 0.35 * s)],
           fill=GOLD, width=7)
    pencil(d, cx - 0.85 * s, cy + 0.7 * s, 0.45 * s)


def _w_vertical(d, cx, cy, s):
    d.line([(cx, cy - 1.0 * s), (cx, cy + 1.0 * s)], fill=GOLD, width=10)
    arrow_up(d, cx - 0.85 * s, cy + 0.2 * s, cy - 0.8 * s, WHITE, w=7)
    arrow_down(d, cx + 0.85 * s, cy - 0.2 * s, cy + 0.8 * s, SKY, w=7)
    star(d, cx, cy - 1.05 * s, 0.16 * s)


def _w_horizontal(d, cx, cy, s):
    d.line([(cx - 1.0 * s, cy), (cx + 1.0 * s, cy)], fill=GOLD, width=10)
    arrow_left(d, cx + 0.2 * s, cx - 0.8 * s, cy - 0.85 * s, WHITE, w=7)
    arrow_right(d, cx - 0.2 * s, cx + 0.8 * s, cy + 0.85 * s, SKY, w=7)
    star(d, cx - 1.05 * s, cy, 0.16 * s)


def _w_dental(d, cx, cy, s):
    _tooth(d, cx, cy - 0.1 * s, 0.9 * s)
    star(d, cx + 0.9 * s, cy - 0.8 * s, 0.22 * s)
    star(d, cx - 0.95 * s, cy - 0.7 * s, 0.16 * s, SKY)
    check(d, cx + 0.85 * s, cy + 0.65 * s, 0.32 * s)


def _w_formal(d, cx, cy, s):
    figure(d, cx, cy + 0.2 * s, 0.85 * s, WHITE)
    _smile(d, cx, cy + 0.2 * s, 0.85 * s)
    d.polygon([(cx - 0.35 * s, cy - 0.25 * s), (cx - 0.05 * s, cy - 0.05 * s),
               (cx - 0.35 * s, cy + 0.15 * s)], fill=GOLD)
    d.polygon([(cx + 0.35 * s, cy - 0.25 * s), (cx + 0.05 * s, cy - 0.05 * s),
               (cx + 0.35 * s, cy + 0.15 * s)], fill=GOLD)
    d.ellipse([cx - 0.08 * s, cy - 0.13 * s, cx + 0.08 * s, cy + 0.03 * s],
              fill=RED)
    doc(d, cx + 0.95 * s, cy + 0.6 * s, 0.35 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.18 * s)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_suf_ive(d, cx, cy, s):
    """-ive thumbnail: figure full of energy, gold star badge."""
    figure(d, cx, cy + 0.3 * s, 0.8 * s, WHITE)
    _smile(d, cx, cy + 0.3 * s, 0.8 * s)
    _arms_up(d, cx, cy + 0.3 * s, 0.8 * s)
    star(d, cx, cy - 0.8 * s, 0.4 * s, GOLD)
    _bolt(d, cx + 0.95 * s, cy + 0.5 * s, 0.4 * s)


def _p_prefix_suf_ity(d, cx, cy, s):
    """-ity thumbnail: a state/quality — gold ring around a star."""
    ring(d, cx, cy, 0.95 * s, GOLD, 10)
    star(d, cx, cy, 0.55 * s, GOLD)
    d.ellipse([cx - 0.18 * s, cy - 0.18 * s, cx + 0.18 * s, cy + 0.18 * s],
              fill=WHITE)


def _p_prefix_suf_al(d, cx, cy, s):
    """-al thumbnail: globe + flag — 'of' a place / thing."""
    globe(d, cx - 0.2 * s, cy + 0.15 * s, 0.75 * s)
    flag(d, cx + 0.7 * s, cy - 0.55 * s, 0.5 * s, GOLD)
    star(d, cx - 0.95 * s, cy - 0.8 * s, 0.18 * s)


# ------------------------------------------------------------------ registry
PICTOS = {
    'active': _w_active, 'creative': _w_creative,
    'expensive': _w_expensive, 'attractive': _w_attractive,
    'effective': _w_effective, 'protective': _w_protective,
    'destructive': _w_destructive, 'productive': _w_productive,
    'informative': _w_informative, 'talkative': _w_talkative,
    'inventive': _w_inventive, 'decorative': _w_decorative,
    'explosive': _w_explosive, 'impressive': _w_impressive,
    'aggressive': _w_aggressive, 'defensive': _w_defensive,
    'offensive': _w_offensive, 'sensitive': _w_sensitive,
    'positive': _w_positive, 'negative': _w_negative,
    'native': _w_native, 'massive': _w_massive,
    'supportive': _w_supportive,
    'electricity': _w_electricity, 'ability': _w_ability,
    'activity': _w_activity, 'security': _w_security,
    'community': _w_community, 'hospitality': _w_hospitality,
    'humidity': _w_humidity, 'gravity': _w_gravity,
    'density': _w_density, 'purity': _w_purity,
    'safety': _w_safety, 'beauty': _w_beauty,
    'liberty': _w_liberty, 'property': _w_property,
    'equality': _w_equality, 'majority': _w_majority,
    'minority': _w_minority, 'curiosity': _w_curiosity,
    'popularity': _w_popularity, 'possibility': _w_possibility,
    'priority': _w_priority,
    'natural': _w_natural, 'national': _w_national,
    'musical': _w_musical, 'personal': _w_personal,
    'cultural': _w_cultural, 'central': _w_central,
    'original': _w_original, 'global': _w_global,
    'tropical': _w_tropical, 'coastal': _w_coastal,
    'seasonal': _w_seasonal, 'magical': _w_magical,
    'medical': _w_medical, 'physical': _w_physical,
    'arrival': _w_arrival, 'survival': _w_survival,
    'signal': _w_signal, 'facial': _w_facial,
    'manual': _w_manual, 'vertical': _w_vertical,
    'horizontal': _w_horizontal, 'dental': _w_dental,
    'formal': _w_formal,
    'prefix-suf-ive': _p_prefix_suf_ive,
    'prefix-suf-ity': _p_prefix_suf_ity,
    'prefix-suf-al': _p_prefix_suf_al,
}
