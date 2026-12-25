#!/usr/bin/env python3
"""Pictograms for Pictorary — Batch 6 suffixes -ian, -ure, -acy,
-ancy, -esque (Run 6B: 98 words + 5 thumbnails).

Style: same flat pictogram style as picto_v19_pre1_a
(navy + gold/white/sky/red/green/orange, faceless, no busy
background). Reuses picto_v12's helpers and the video module's
primitives (P.*). Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
the star() helper is not imported; small gold dots are used as
accents instead.

Meanings follow tools/batch6-run2-clean.json (coordinator decisions
applied: -ian video is musician / politician / historian;
vegetarian and librarian are NOT in this run). Abstract / technical
words are drawn as symbolic core-meaning pictures (see comments).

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


def _flag_person(d, cx, cy, s, flag_color, accent_fn=None):
    """Nationality pattern: a person + a flag. accent_fn draws one
    distinguishing motif at (d, cx, cy, s)."""
    figure(d, cx - 0.25 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.2 * s, 0.8 * s)
    flag(d, cx + 0.75 * s, cy - 0.45 * s, 0.55 * s, flag_color)
    if accent_fn is not None:
        accent_fn(d, cx, cy, s)


# ------------------------------------------------------------------ -ian video
def _w_musician(d, cx, cy, s):
    figure(d, cx - 0.25 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.2 * s, 0.8 * s)
    music_note(d, cx + 0.7 * s, cy - 0.55 * s, 0.6 * s)
    music_note(d, cx + 0.95 * s, cy + 0.5 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_politician(d, cx, cy, s):
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s)
    megaphone(d, cx + 0.65 * s, cy - 0.4 * s, 0.6 * s)
    flag(d, cx + 0.85 * s, cy + 0.55 * s, 0.4 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_historian(d, cx, cy, s):
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s)
    book(d, cx + 0.65 * s, cy - 0.35 * s, 0.6 * s)
    clock(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)


# ------------------------------------------------------------------ -ian added (nationalities)
def _w_American(d, cx, cy, s):
    _flag_person(d, cx, cy, s, RED,
                 lambda d, cx, cy, s: coin(d, cx + 0.7 * s, cy + 0.6 * s,
                                           0.35 * s))


def _w_Canadian(d, cx, cy, s):
    _flag_person(d, cx, cy, s, RED,
                 lambda d, cx, cy, s: tree(d, cx + 0.7 * s, cy + 0.55 * s,
                                           0.4 * s))


def _w_Italian(d, cx, cy, s):
    _flag_person(d, cx, cy, s, GREEN,
                 lambda d, cx, cy, s: cup(d, cx + 0.7 * s, cy + 0.6 * s,
                                          0.35 * s))


def _w_Asian(d, cx, cy, s):
    figure(d, cx - 0.25 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.2 * s, 0.8 * s)
    globe(d, cx + 0.7 * s, cy - 0.4 * s, 0.55 * s)
    sun(d, cx + 0.95 * s, cy + 0.55 * s, 0.3 * s)


def _w_European(d, cx, cy, s):
    figure(d, cx - 0.25 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.2 * s, 0.8 * s)
    _ring_dot(d, cx + 0.7 * s, cy - 0.35 * s, 0.45 * s, GOLD, 6)
    for k in range(6):
        a = k * math.pi / 3
        _dot(d, cx + 0.7 * s + 0.45 * s * math.cos(a),
             cy - 0.35 * s + 0.45 * s * math.sin(a), 0.08 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.6 * s, 0.14 * s, SKY)


def _w_Australian(d, cx, cy, s):
    figure(d, cx - 0.25 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.2 * s, 0.8 * s)
    sun(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s)
    waves(d, cx + 0.55 * s, cy + 0.6 * s, 0.55 * s)


def _w_African(d, cx, cy, s):
    figure(d, cx - 0.25 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.2 * s, 0.8 * s)
    sun(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s)
    tree(d, cx + 0.7 * s, cy + 0.55 * s, 0.45 * s)


def _w_Brazilian(d, cx, cy, s):
    figure(d, cx - 0.25 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.2 * s, 0.8 * s)
    d.ellipse([cx + 0.4 * s, cy - 0.75 * s, cx + 1.1 * s, cy - 0.05 * s],
              fill=GREEN)
    d.ellipse([cx + 0.55 * s, cy - 0.6 * s, cx + 0.95 * s, cy - 0.2 * s],
              fill=GOLD)
    sprout(d, cx + 0.7 * s, cy + 0.6 * s, 0.35 * s)


def _w_Indian(d, cx, cy, s):
    _flag_person(d, cx, cy, s, ORANGE,
                 lambda d, cx, cy, s: sprout(d, cx + 0.7 * s, cy + 0.6 * s,
                                             0.35 * s))


def _w_Korean(d, cx, cy, s):
    figure(d, cx - 0.25 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.2 * s, 0.8 * s)
    _ring_dot(d, cx + 0.7 * s, cy - 0.4 * s, 0.4 * s, RED, 6)
    d.pieslice([cx + 0.3 * s, cy - 0.8 * s, cx + 1.1 * s, cy],
               start=270, end=90, fill=SKY)
    _dot(d, cx + 0.95 * s, cy + 0.6 * s, 0.14 * s, GOLD)


def _w_Russian(d, cx, cy, s):
    _flag_person(d, cx, cy, s, SKY,
                 lambda d, cx, cy, s: snow(d, cx + 0.7 * s, cy + 0.6 * s,
                                           0.35 * s))


# ------------------------------------------------------------------ -ian added (professions)
def _w_physician(d, cx, cy, s):
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s)
    _plus(d, cx + 0.7 * s, cy - 0.5 * s, 0.45 * s, RED, w=12)
    bag(d, cx + 0.75 * s, cy + 0.55 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_magician(d, cx, cy, s):
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s)
    pencil(d, cx + 0.7 * s, cy - 0.35 * s, 0.65 * s)
    dots(d, cx + 0.85 * s, cy + 0.55 * s, 0.35 * s, 3, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_comedian(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.8 * s)
    speech(d, cx + 0.65 * s, cy - 0.5 * s, 0.55 * s)
    speech(d, cx + 0.95 * s, cy + 0.45 * s, 0.35 * s, GOLD)
    heart(d, cx - 0.95 * s, cy - 0.6 * s, 0.25 * s, RED)


def _w_mathematician(d, cx, cy, s):
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s)
    txt(d, cx + 0.7 * s, cy - 0.45 * s, '2+2', 0.42 * s, GOLD)
    ruler(d, cx + 0.7 * s, cy + 0.55 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_electrician(d, cx, cy, s):
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s)
    bulb(d, cx + 0.7 * s, cy - 0.45 * s, 0.55 * s)
    _bolt(d, cx + 0.85 * s, cy + 0.55 * s, 0.45 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_technician(d, cx, cy, s):
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s)
    gear(d, cx + 0.7 * s, cy - 0.4 * s, 0.55 * s)
    _bolt(d, cx + 0.85 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_veterinarian(d, cx, cy, s):
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s)
    dog(d, cx + 0.65 * s, cy + 0.45 * s, 0.6 * s)
    heart(d, cx + 0.85 * s, cy - 0.55 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_guardian(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.2 * s, 0.8 * s)
    shield(d, cx + 0.55 * s, cy - 0.15 * s, 0.7 * s)
    figure(d, cx + 0.95 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _smile(d, cx + 0.95 * s, cy + 0.55 * s, 0.4 * s)

# ------------------------------------------------------------------ -ure video
def _w_adventure(d, cx, cy, s):
    plane(d, cx - 0.35 * s, cy - 0.35 * s, 0.75 * s)
    flag(d, cx + 0.75 * s, cy - 0.55 * s, 0.5 * s, GOLD)
    road_h(d, cx, cy + 0.6 * s, 0.9 * s)
    sun(d, cx + 0.95 * s, cy + 0.75 * s, 0.25 * s)
    _dot(d, cx - 1.05 * s, cy - 0.8 * s, 0.14 * s, SKY)


# ------------------------------------------------------------------ -ure added
def _w_picture(d, cx, cy, s):
    photo(d, cx - 0.15 * s, cy - 0.1 * s, 0.95 * s)
    tree(d, cx - 0.15 * s, cy - 0.05 * s, 0.45 * s)
    sun(d, cx + 0.4 * s, cy - 0.55 * s, 0.25 * s)
    _dot(d, cx + 0.95 * s, cy + 0.7 * s, 0.14 * s, GOLD)


def _w_nature(d, cx, cy, s):
    tree(d, cx - 0.35 * s, cy + 0.1 * s, 0.85 * s)
    sun(d, cx + 0.85 * s, cy - 0.75 * s, 0.35 * s)
    sprout(d, cx + 0.7 * s, cy + 0.65 * s, 0.45 * s)
    d.line([(cx - 1.15 * s, cy + 0.95 * s), (cx + 1.15 * s, cy + 0.95 * s)],
           fill=GREEN, width=7)


def _w_future(d, cx, cy, s):
    clock(d, cx - 0.25 * s, cy - 0.15 * s, 0.8 * s)
    arrow_right(d, cx + 0.35 * s, cx + 1.25 * s, cy + 0.6 * s, GOLD, w=8)
    sun(d, cx + 0.9 * s, cy - 0.8 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.14 * s, SKY)


def _w_culture(d, cx, cy, s):
    globe(d, cx - 0.55 * s, cy - 0.15 * s, 0.6 * s)
    book(d, cx + 0.55 * s, cy + 0.35 * s, 0.6 * s)
    music_note(d, cx + 0.65 * s, cy - 0.7 * s, 0.45 * s)
    flag(d, cx - 0.95 * s, cy + 0.55 * s, 0.4 * s, GOLD)


def _w_failure(d, cx, cy, s):
    # a missed target: figure frowns, red X over the target
    figure(d, cx - 0.45 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _frown(d, cx - 0.45 * s, cy + 0.3 * s, 0.75 * s)
    target(d, cx + 0.6 * s, cy - 0.35 * s, 0.6 * s)
    redx(d, cx + 0.6 * s, cy - 0.35 * s, 0.45 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_pleasure(d, cx, cy, s):
    figure(d, cx - 0.2 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.25 * s, 0.8 * s)
    _arms_up(d, cx - 0.2 * s, cy + 0.25 * s, 0.8 * s)
    heart(d, cx + 0.85 * s, cy - 0.55 * s, 0.4 * s, RED)
    sun(d, cx - 1.0 * s, cy - 0.75 * s, 0.28 * s)


def _w_pressure(d, cx, cy, s):
    # weight pressing down on a box
    box(d, cx, cy + 0.35 * s, 0.75 * s)
    arrow_down(d, cx, cy - 1.0 * s, cy - 0.25 * s, RED, w=9)
    d.line([(cx - 1.1 * s, cy + 0.95 * s), (cx + 1.1 * s, cy + 0.95 * s)],
           fill=GOLD, width=7)
    _dot(d, cx + 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_measure(d, cx, cy, s):
    ruler(d, cx - 0.2 * s, cy - 0.1 * s, 0.9 * s)
    doc(d, cx + 0.8 * s, cy + 0.5 * s, 0.5 * s)
    txt(d, cx + 0.8 * s, cy - 0.75 * s, '10', 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_treasure(d, cx, cy, s):
    box(d, cx - 0.15 * s, cy + 0.15 * s, 0.9 * s)
    coin(d, cx - 0.15 * s, cy - 0.65 * s, 0.5 * s)
    coin(d, cx + 0.75 * s, cy + 0.6 * s, 0.35 * s)
    coin(d, cx - 0.9 * s, cy + 0.65 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy - 0.75 * s, 0.16 * s, GOLD)


def _w_furniture(d, cx, cy, s):
    # a table + a chair inside a house outline
    house(d, cx, cy - 0.15 * s, 1.0 * s)
    d.rectangle([cx - 0.55 * s, cy + 0.1 * s, cx + 0.55 * s, cy + 0.25 * s],
                fill=GOLD)
    d.line([(cx - 0.45 * s, cy + 0.25 * s), (cx - 0.45 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)
    d.line([(cx + 0.45 * s, cy + 0.25 * s), (cx + 0.45 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)
    box(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s)


def _w_departure(d, cx, cy, s):
    plane(d, cx - 0.25 * s, cy - 0.2 * s, 0.85 * s)
    arrow_up(d, cx + 0.9 * s, cy + 0.5 * s, cy - 0.7 * s, GOLD, w=8)
    road_h(d, cx, cy + 0.85 * s, 0.9 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.14 * s, SKY)


def _w_closure(d, cx, cy, s):
    # a shut building: lock on the door
    buildings(d, cx - 0.15 * s, cy + 0.1 * s, 0.85 * s)
    lock(d, cx + 0.75 * s, cy + 0.55 * s, 0.5 * s)
    redx(d, cx - 0.95 * s, cy - 0.7 * s, 0.3 * s, RED, 9)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_exposure(d, cx, cy, s):
    # out in the open under sun and wind, nothing covering
    figure(d, cx - 0.15 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.25 * s, 0.8 * s)
    sun(d, cx + 0.85 * s, cy - 0.7 * s, 0.4 * s)
    wind_lines(d, cx - 1.05 * s, cy - 0.3 * s, 0.5 * s)
    wind_lines(d, cx + 0.3 * s, cy + 0.75 * s, 0.4 * s, )


def _w_mixture(d, cx, cy, s):
    cup(d, cx, cy + 0.25 * s, 0.85 * s)
    drop(d, cx - 0.4 * s, cy - 0.55 * s, 0.3 * s, SKY)
    drop(d, cx + 0.4 * s, cy - 0.55 * s, 0.3 * s, GOLD)
    arrow_down(d, cx, cy - 0.95 * s, cy - 0.35 * s, WHITE, w=6)
    _dot(d, cx + 1.0 * s, cy - 0.7 * s, 0.14 * s, RED)


def _w_fixture(d, cx, cy, s):
    # a lamp fixed to the house wall
    house(d, cx - 0.35 * s, cy + 0.1 * s, 0.85 * s)
    bulb(d, cx + 0.75 * s, cy - 0.45 * s, 0.5 * s)
    d.line([(cx + 0.35 * s, cy - 0.2 * s), (cx + 0.75 * s, cy - 0.2 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_capture(d, cx, cy, s):
    net_grid(d, cx - 0.2 * s, cy - 0.15 * s, 0.85 * s)
    fish(d, cx + 0.7 * s, cy + 0.55 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_lecture(d, cx, cy, s):
    figure(d, cx - 0.55 * s, cy + 0.15 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.15 * s, 0.75 * s)
    megaphone(d, cx + 0.45 * s, cy - 0.45 * s, 0.55 * s)
    fig2(d, cx + 0.3 * s, cy + 0.75 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_sculpture(d, cx, cy, s):
    # a statue figure standing on a pedestal
    figure(d, cx, cy - 0.25 * s, 0.85 * s, WHITE)
    d.rectangle([cx - 0.7 * s, cy + 0.6 * s, cx + 0.7 * s, cy + 0.95 * s],
                fill=GOLD)
    sun(d, cx + 0.95 * s, cy - 0.8 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.7 * s, 0.14 * s, SKY)


def _w_architecture(d, cx, cy, s):
    buildings(d, cx - 0.35 * s, cy + 0.15 * s, 0.85 * s)
    ruler(d, cx + 0.75 * s, cy - 0.5 * s, 0.5 * s)
    pencil(d, cx + 0.85 * s, cy + 0.6 * s, 0.45 * s)
    _dot(d, cx - 1.05 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_signature(d, cx, cy, s):
    doc(d, cx - 0.2 * s, cy - 0.1 * s, 0.9 * s)
    d.line([(cx - 0.7 * s, cy + 0.45 * s), (cx - 0.3 * s, cy + 0.15 * s),
            (cx + 0.1 * s, cy + 0.55 * s), (cx + 0.5 * s, cy + 0.1 * s),
            (cx + 0.85 * s, cy + 0.45 * s)], fill=GOLD, width=6,
           joint='curve')
    pencil(d, cx + 0.9 * s, cy - 0.7 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)

# ------------------------------------------------------------------ -acy video
def _w_privacy(d, cx, cy, s):
    # private: a locked eye — nobody may look in
    eye(d, cx - 0.25 * s, cy - 0.15 * s, 0.75 * s)
    redx(d, cx - 0.25 * s, cy - 0.15 * s, 0.55 * s, RED, 10)
    lock(d, cx + 0.8 * s, cy + 0.55 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.14 * s, SKY)


def _w_accuracy(d, cx, cy, s):
    target(d, cx - 0.15 * s, cy - 0.1 * s, 0.9 * s)
    check(d, cx + 0.8 * s, cy + 0.6 * s, 0.4 * s)
    _dot(d, cx - 0.15 * s, cy - 0.1 * s, 0.16 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.14 * s, SKY)


def _w_democracy(d, cx, cy, s):
    fig3(d, cx - 0.2 * s, cy - 0.05 * s, 0.8 * s)
    box(d, cx + 0.85 * s, cy + 0.55 * s, 0.45 * s)
    check(d, cx + 0.85 * s, cy - 0.65 * s, 0.35 * s)
    flag(d, cx - 0.95 * s, cy - 0.75 * s, 0.35 * s, GOLD)


# ------------------------------------------------------------------ -acy added
def _w_piracy(d, cx, cy, s):
    ship(d, cx - 0.25 * s, cy + 0.2 * s, 0.9 * s)
    flag(d, cx + 0.7 * s, cy - 0.55 * s, 0.5 * s, RED)
    coin(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_legacy(d, cx, cy, s):
    # what is handed down: an old box + key + clock
    box(d, cx - 0.2 * s, cy + 0.15 * s, 0.85 * s)
    key(d, cx + 0.75 * s, cy - 0.55 * s, 0.45 * s)
    clock(d, cx + 0.8 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_diplomacy(d, cx, cy, s):
    fig2(d, cx - 0.15 * s, cy + 0.15 * s, 0.75 * s)
    flag(d, cx + 0.85 * s, cy - 0.6 * s, 0.45 * s, GOLD)
    envelope(d, cx + 0.8 * s, cy + 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_literacy(d, cx, cy, s):
    book(d, cx - 0.25 * s, cy - 0.05 * s, 0.9 * s)
    pencil(d, cx + 0.8 * s, cy - 0.5 * s, 0.5 * s)
    eye(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.14 * s, GOLD)


def _w_obstinacy(d, cx, cy, s):
    # stubborn: a figure pushing against a wall that will not move
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _frown(d, cx - 0.45 * s, cy + 0.25 * s, 0.75 * s)
    d.rectangle([cx + 0.35 * s, cy - 0.9 * s, cx + 0.6 * s, cy + 0.95 * s],
                fill=GOLD)
    redx(d, cx + 0.9 * s, cy - 0.6 * s, 0.3 * s, RED, 9)
    arrow_left(d, cx + 0.3 * s, cx - 0.5 * s, cy + 0.85 * s, SKY, w=6)


def _w_delicacy(d, cx, cy, s):
    # fragile and fine: a small sprout with a single drop
    sprout(d, cx - 0.15 * s, cy + 0.1 * s, 0.8 * s)
    drop(d, cx + 0.75 * s, cy - 0.55 * s, 0.3 * s, SKY)
    heart(d, cx + 0.8 * s, cy + 0.6 * s, 0.28 * s, RED)
    _dot(d, cx - 0.95 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_intimacy(d, cx, cy, s):
    fig2(d, cx - 0.1 * s, cy + 0.2 * s, 0.8 * s)
    heart(d, cx - 0.1 * s, cy - 0.75 * s, 0.4 * s, RED)
    _dot(d, cx + 1.0 * s, cy - 0.7 * s, 0.14 * s, GOLD)
    _dot(d, cx - 1.05 * s, cy - 0.7 * s, 0.14 * s, SKY)


def _w_adequacy(d, cx, cy, s):
    # enough: the scale balances
    scale(d, cx, cy - 0.05 * s, 0.9 * s)
    check(d, cx + 0.9 * s, cy - 0.75 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_fallacy(d, cx, cy, s):
    # a wrong idea: a document crossed out
    doc(d, cx - 0.15 * s, cy - 0.1 * s, 0.9 * s)
    redx(d, cx + 0.75 * s, cy + 0.5 * s, 0.45 * s, RED, 10)
    wrong(d, cx - 0.9 * s, cy - 0.75 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_conspiracy(d, cx, cy, s):
    # a secret plot: two figures whispering behind a lock
    fig2(d, cx - 0.2 * s, cy + 0.1 * s, 0.75 * s)
    speech(d, cx + 0.75 * s, cy - 0.6 * s, 0.45 * s, SKY)
    lock(d, cx + 0.85 * s, cy + 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_supremacy(d, cx, cy, s):
    _crown(d, cx - 0.15 * s, cy - 0.55 * s, 0.7 * s)
    trophy(d, cx + 0.75 * s, cy + 0.55 * s, 0.5 * s)
    figure(d, cx - 0.55 * s, cy + 0.55 * s, 0.5 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.55 * s, 0.5 * s)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_aristocracy(d, cx, cy, s):
    _crown(d, cx, cy - 0.6 * s, 0.6 * s)
    buildings(d, cx - 0.15 * s, cy + 0.45 * s, 0.7 * s)
    fig3(d, cx, cy + 0.85 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_autocracy(d, cx, cy, s):
    # rule by one: a single crowned figure with a megaphone
    figure(d, cx - 0.25 * s, cy + 0.2 * s, 0.85 * s, WHITE)
    _crown(d, cx - 0.25 * s, cy - 0.6 * s, 0.45 * s)
    megaphone(d, cx + 0.7 * s, cy - 0.35 * s, 0.55 * s)
    fig3(d, cx + 0.2 * s, cy + 0.85 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.14 * s, SKY)


def _w_bureaucracy(d, cx, cy, s):
    buildings(d, cx - 0.35 * s, cy - 0.1 * s, 0.8 * s)
    doc(d, cx + 0.7 * s, cy + 0.4 * s, 0.55 * s)
    clipboard(d, cx + 0.7 * s, cy - 0.65 * s, 0.4 * s)
    gear(d, cx - 0.95 * s, cy + 0.7 * s, 0.3 * s)


def _w_pharmacy(d, cx, cy, s):
    bottle(d, cx - 0.3 * s, cy - 0.05 * s, 0.85 * s)
    _plus(d, cx + 0.7 * s, cy - 0.55 * s, 0.45 * s, RED, w=12)
    _plus(d, cx - 0.3 * s, cy - 0.05 * s, 0.35 * s, WHITE, w=9)
    coin(d, cx + 0.85 * s, cy + 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_lunacy(d, cx, cy, s):
    moon(d, cx + 0.75 * s, cy - 0.6 * s, 0.45 * s)
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    _frown(d, cx - 0.3 * s, cy + 0.25 * s, 0.8 * s)
    wind_lines(d, cx - 1.05 * s, cy - 0.4 * s, 0.45 * s)
    _dot(d, cx + 0.95 * s, cy + 0.6 * s, 0.16 * s, GOLD)


def _w_celibacy(d, cx, cy, s):
    # single life: one figure alone, ring crossed out
    figure(d, cx - 0.3 * s, cy + 0.2 * s, 0.85 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.2 * s, 0.85 * s)
    ring(d, cx + 0.75 * s, cy - 0.4 * s, 0.4 * s, GOLD, 7)
    redx(d, cx + 0.75 * s, cy - 0.4 * s, 0.35 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_efficacy(d, cx, cy, s):
    # it works: medicine + check + rising arrow
    bottle(d, cx - 0.35 * s, cy + 0.05 * s, 0.85 * s)
    check(d, cx + 0.7 * s, cy - 0.5 * s, 0.45 * s)
    arrow_up(d, cx + 0.85 * s, cy + 0.7 * s, cy - 0.1 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)

# ------------------------------------------------------------------ -ancy video
def _w_emergency(d, cx, cy, s):
    _plus(d, cx - 0.25 * s, cy - 0.4 * s, 0.55 * s, RED, w=14)
    flame(d, cx + 0.75 * s, cy + 0.5 * s, 0.5 * s)
    _bolt(d, cx + 0.8 * s, cy - 0.7 * s, 0.4 * s, GOLD)
    figure(d, cx - 0.55 * s, cy + 0.6 * s, 0.45 * s, WHITE)
    _frown(d, cx - 0.55 * s, cy + 0.6 * s, 0.45 * s)


def _w_pregnancy(d, cx, cy, s):
    figure(d, cx - 0.15 * s, cy + 0.15 * s, 0.85 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.15 * s, 0.85 * s)
    d.ellipse([cx - 0.15 * s, cy + 0.25 * s, cx + 0.55 * s, cy + 0.85 * s],
              outline=GOLD, width=6)
    heart(d, cx + 0.85 * s, cy - 0.55 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_frequency(d, cx, cy, s):
    # how often: repeated waves + clock
    waves(d, cx - 0.25 * s, cy - 0.25 * s, 0.8 * s)
    waves(d, cx - 0.25 * s, cy + 0.55 * s, 0.6 * s)
    clock(d, cx + 0.85 * s, cy - 0.65 * s, 0.35 * s)
    _dot(d, cx + 0.95 * s, cy + 0.7 * s, 0.14 * s, GOLD)


# ------------------------------------------------------------------ -ancy added
def _w_vacancy(d, cx, cy, s):
    # an empty room: house + key, nobody inside
    house(d, cx - 0.25 * s, cy - 0.05 * s, 0.9 * s)
    key(d, cx + 0.8 * s, cy - 0.6 * s, 0.45 * s)
    sign_board(d, cx + 0.8 * s, cy + 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.14 * s, GOLD)


def _w_buoyancy(d, cx, cy, s):
    boat(d, cx - 0.2 * s, cy - 0.15 * s, 0.85 * s)
    waves(d, cx, cy + 0.65 * s, 0.9 * s)
    arrow_up(d, cx + 0.95 * s, cy + 0.5 * s, cy - 0.7 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_latency(d, cx, cy, s):
    # hidden for a while: a clock behind a lock
    clock(d, cx - 0.25 * s, cy - 0.15 * s, 0.8 * s)
    lock(d, cx + 0.75 * s, cy + 0.5 * s, 0.45 * s)
    _dot(d, cx - 0.25 * s, cy - 0.15 * s, 0.16 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.14 * s, SKY)


def _w_fluency(d, cx, cy, s):
    figure(d, cx - 0.45 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.2 * s, 0.75 * s)
    speech(d, cx + 0.55 * s, cy - 0.5 * s, 0.55 * s)
    waves(d, cx + 0.55 * s, cy + 0.6 * s, 0.6 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_efficiency(d, cx, cy, s):
    gear(d, cx - 0.3 * s, cy - 0.2 * s, 0.7 * s)
    clock(d, cx + 0.65 * s, cy + 0.45 * s, 0.5 * s)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.32 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_consistency(d, cx, cy, s):
    # always the same: three identical gold dots in a row + check
    for dx in (-0.6, 0.0, 0.6):
        _dot(d, cx + dx * s, cy - 0.1 * s, 0.22 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.55 * s), (cx + 1.05 * s, cy + 0.55 * s)],
           fill=WHITE, width=6)
    check(d, cx + 0.95 * s, cy - 0.75 * s, 0.3 * s)


def _w_currency(d, cx, cy, s):
    coin(d, cx - 0.3 * s, cy - 0.1 * s, 0.8 * s)
    globe(d, cx + 0.7 * s, cy + 0.45 * s, 0.5 * s)
    coin(d, cx + 0.85 * s, cy - 0.65 * s, 0.3 * s)
    arrow_both(d, cx - 0.9 * s, cx + 0.9 * s, cy + 0.9 * s, GOLD)


def _w_agency(d, cx, cy, s):
    buildings(d, cx - 0.35 * s, cy - 0.05 * s, 0.8 * s)
    key(d, cx + 0.75 * s, cy - 0.55 * s, 0.45 * s)
    doc(d, cx + 0.8 * s, cy + 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.14 * s, GOLD)


def _w_urgency(d, cx, cy, s):
    clock(d, cx - 0.2 * s, cy - 0.1 * s, 0.85 * s)
    _bolt(d, cx + 0.8 * s, cy + 0.5 * s, 0.45 * s, RED)
    arrow_down(d, cx + 0.85 * s, cy - 0.85 * s, cy - 0.1 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_tendency(d, cx, cy, s):
    # a leaning direction: steps rising to the right
    stairs_up(d, cx - 0.9 * s, cy + 0.5 * s, 0.55 * s, 0.5 * s, 3, GOLD)
    arrow_right(d, cx - 0.5 * s, cx + 1.15 * s, cy - 0.65 * s, SKY, w=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.14 * s, GOLD)


def _w_decency(d, cx, cy, s):
    figure(d, cx - 0.2 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.2 * s, 0.8 * s)
    heart(d, cx + 0.8 * s, cy - 0.55 * s, 0.35 * s, RED)
    check(d, cx + 0.9 * s, cy + 0.6 * s, 0.32 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_constancy(d, cx, cy, s):
    # never changes: a ring around a clock
    ring(d, cx, cy, 0.95 * s, GOLD, 9)
    clock(d, cx, cy, 0.6 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.14 * s, SKY)


def _w_brilliancy(d, cx, cy, s):
    sun(d, cx - 0.15 * s, cy - 0.15 * s, 0.7 * s)
    _dot(d, cx + 0.85 * s, cy - 0.7 * s, 0.16 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.5 * s, 0.13 * s, GOLD)
    _dot(d, cx - 0.95 * s, cy + 0.6 * s, 0.13 * s, WHITE)
    bulb(d, cx - 0.85 * s, cy + 0.7 * s, 0.3 * s)


def _w_elegancy(d, cx, cy, s):
    figure(d, cx - 0.2 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.2 * s, 0.8 * s)
    sprout(d, cx + 0.85 * s, cy - 0.6 * s, 0.4 * s)
    ring(d, cx + 0.8 * s, cy + 0.6 * s, 0.3 * s, GOLD, 6)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_infancy(d, cx, cy, s):
    # babyhood: a small figure + a milk bottle
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.55 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.3 * s, 0.55 * s)
    bottle(d, cx + 0.65 * s, cy - 0.1 * s, 0.7 * s)
    heart(d, cx + 0.85 * s, cy - 0.75 * s, 0.28 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_redundancy(d, cx, cy, s):
    # the same thing twice: two overlapping documents, one crossed out
    doc(d, cx - 0.4 * s, cy - 0.15 * s, 0.7 * s)
    doc(d, cx + 0.4 * s, cy + 0.1 * s, 0.7 * s, SKY)
    redx(d, cx + 0.4 * s, cy + 0.1 * s, 0.4 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.14 * s, GOLD)


def _w_dependency(d, cx, cy, s):
    # leaning on another: two figures, one holding the other
    figure(d, cx - 0.5 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.2 * s, 0.75 * s)
    figure(d, cx + 0.55 * s, cy + 0.3 * s, 0.65 * s, SKY)
    _smile(d, cx + 0.55 * s, cy + 0.3 * s, 0.65 * s)
    d.line([(cx - 0.2 * s, cy + 0.05 * s), (cx + 0.25 * s, cy + 0.15 * s)],
           fill=GOLD, width=7)
    heart(d, cx + 0.05 * s, cy - 0.7 * s, 0.28 * s, GOLD)


def _w_occupancy(d, cx, cy, s):
    house(d, cx - 0.3 * s, cy - 0.05 * s, 0.85 * s)
    figure(d, cx + 0.7 * s, cy + 0.35 * s, 0.55 * s, SKY)
    _smile(d, cx + 0.7 * s, cy + 0.35 * s, 0.55 * s)
    key(d, cx + 0.9 * s, cy - 0.65 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.14 * s, GOLD)


def _w_hesitancy(d, cx, cy, s):
    # torn between two ways: a figure with a two-way arrow
    figure(d, cx, cy + 0.3 * s, 0.8 * s, WHITE)
    _frown(d, cx, cy + 0.3 * s, 0.8 * s)
    arrow_both(d, cx - 1.1 * s, cx + 1.1 * s, cy - 0.75 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.14 * s, SKY)

# ------------------------------------------------------------------ -esque video
def _w_picturesque(d, cx, cy, s):
    photo(d, cx - 0.15 * s, cy - 0.1 * s, 0.95 * s)
    tree(d, cx - 0.3 * s, cy + 0.05 * s, 0.5 * s)
    sun(d, cx + 0.35 * s, cy - 0.5 * s, 0.25 * s)
    waves(d, cx - 0.1 * s, cy + 0.55 * s, 0.5 * s)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_grotesque(d, cx, cy, s):
    # ugly and strange: a frowning figure under a crooked moon
    figure(d, cx - 0.25 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    _frown(d, cx - 0.25 * s, cy + 0.25 * s, 0.8 * s)
    moon(d, cx + 0.8 * s, cy - 0.6 * s, 0.4 * s)
    d.line([(cx - 1.05 * s, cy + 0.85 * s), (cx - 0.55 * s, cy + 0.45 * s),
            (cx - 0.05 * s, cy + 0.85 * s), (cx + 0.45 * s, cy + 0.45 * s),
            (cx + 0.95 * s, cy + 0.85 * s)], fill=RED, width=6,
           joint='curve')
    _dot(d, cx + 0.95 * s, cy + 0.35 * s, 0.14 * s, GOLD)


def _w_statuesque(d, cx, cy, s):
    # tall and dignified like a statue
    figure(d, cx, cy - 0.35 * s, 0.9 * s, WHITE)
    d.rectangle([cx - 0.7 * s, cy + 0.55 * s, cx + 0.7 * s, cy + 0.95 * s],
                fill=GOLD)
    _crown(d, cx, cy - 0.95 * s, 0.3 * s)
    sun(d, cx + 0.95 * s, cy - 0.8 * s, 0.25 * s)


# ------------------------------------------------------------------ -esque added
def _w_burlesque(d, cx, cy, s):
    # a mocking comedy: a laughing figure with a megaphone
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.2 * s, 0.8 * s)
    megaphone(d, cx + 0.6 * s, cy - 0.4 * s, 0.55 * s)
    speech(d, cx + 0.9 * s, cy + 0.5 * s, 0.35 * s, GOLD)
    heart(d, cx - 0.95 * s, cy - 0.6 * s, 0.25 * s, RED)


def _w_arabesque(d, cx, cy, s):
    # flowing interlaced pattern: rings and dots in a curl
    ring(d, cx - 0.35 * s, cy - 0.25 * s, 0.5 * s, GOLD, 7)
    ring(d, cx + 0.4 * s, cy + 0.3 * s, 0.5 * s, SKY, 7)
    _dot(d, cx - 0.35 * s, cy - 0.25 * s, 0.14 * s, GOLD)
    _dot(d, cx + 0.4 * s, cy + 0.3 * s, 0.14 * s, SKY)
    d.arc([cx - 1.05 * s, cy - 0.95 * s, cx + 1.05 * s, cy + 0.95 * s],
          start=300, end=60, fill=WHITE, width=6)


def _w_Kafkaesque(d, cx, cy, s):
    # nightmarish bureaucracy: a small frowning figure before
    # locked towers
    figure(d, cx - 0.55 * s, cy + 0.35 * s, 0.6 * s, WHITE)
    _frown(d, cx - 0.55 * s, cy + 0.35 * s, 0.6 * s)
    buildings(d, cx + 0.35 * s, cy - 0.15 * s, 0.8 * s)
    lock(d, cx + 0.85 * s, cy + 0.6 * s, 0.4 * s)
    moon(d, cx - 0.95 * s, cy - 0.8 * s, 0.25 * s)


def _w_Romanesque(d, cx, cy, s):
    # round-arched stone church: arch + two pillars
    d.arc([cx - 0.85 * s, cy - 0.9 * s, cx + 0.85 * s, cy + 0.7 * s],
          start=180, end=360, fill=GOLD, width=10)
    d.rectangle([cx - 0.95 * s, cy - 0.1 * s, cx - 0.65 * s, cy + 0.95 * s],
                fill=WHITE)
    d.rectangle([cx + 0.65 * s, cy - 0.1 * s, cx + 0.95 * s, cy + 0.95 * s],
                fill=WHITE)
    d.ellipse([cx - 0.2 * s, cy + 0.2 * s, cx + 0.2 * s, cy + 0.6 * s],
              fill=SKY)
    _dot(d, cx, cy - 0.85 * s, 0.14 * s, GOLD)


def _w_Disneyesque(d, cx, cy, s):
    # a fairy-tale castle under the moon
    buildings(d, cx - 0.2 * s, cy + 0.15 * s, 0.85 * s)
    moon(d, cx + 0.8 * s, cy - 0.65 * s, 0.35 * s)
    _dot(d, cx - 0.95 * s, cy - 0.8 * s, 0.14 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.6 * s, 0.13 * s, GOLD)
    _dot(d, cx - 0.85 * s, cy + 0.7 * s, 0.12 * s, SKY)


def _w_rembrandtesque(d, cx, cy, s):
    # a portrait in warm candlelight: framed figure + flame
    photo(d, cx - 0.15 * s, cy - 0.1 * s, 0.95 * s)
    figure(d, cx - 0.15 * s, cy, 0.6 * s, WHITE)
    flame(d, cx + 0.7 * s, cy - 0.6 * s, 0.35 * s)
    _dot(d, cx + 0.9 * s, cy + 0.65 * s, 0.14 * s, GOLD)


def _w_chaplinesque(d, cx, cy, s):
    # a little tramp: figure with a cane and a bow tie
    figure(d, cx - 0.15 * s, cy + 0.2 * s, 0.85 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.2 * s, 0.85 * s)
    d.line([(cx + 0.55 * s, cy - 0.6 * s), (cx + 0.55 * s, cy + 0.95 * s)],
           fill=GOLD, width=7)
    d.polygon([(cx - 0.45 * s, cy - 0.25 * s), (cx - 0.15 * s, cy - 0.05 * s),
               (cx - 0.45 * s, cy + 0.15 * s)], fill=RED)
    d.polygon([(cx + 0.15 * s, cy - 0.25 * s), (cx - 0.15 * s, cy - 0.05 * s),
               (cx + 0.15 * s, cy + 0.15 * s)], fill=RED)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, SKY)


def _w_balladesque(d, cx, cy, s):
    # a slow sad song: music under the moon
    music_note(d, cx - 0.3 * s, cy - 0.2 * s, 0.85 * s)
    moon(d, cx + 0.8 * s, cy - 0.65 * s, 0.4 * s)
    heart(d, cx + 0.75 * s, cy + 0.6 * s, 0.32 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


def _w_cartoonesque(d, cx, cy, s):
    # like a cartoon: a bold figure with a speech bubble
    figure(d, cx - 0.3 * s, cy + 0.2 * s, 0.85 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.2 * s, 0.85 * s)
    _bubble(d, cx + 0.7 * s, cy - 0.5 * s, 0.5 * s)
    sun(d, cx + 0.95 * s, cy + 0.6 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.14 * s, GOLD)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_pre2plus_ian(d, cx, cy, s):
    """-ian thumbnail: people — three figures, one ringed in gold."""
    fig3(d, cx, cy + 0.1 * s, 0.85 * s)
    _ring_dot(d, cx - 0.55 * s, cy - 0.05 * s, 0.5 * s, GOLD, 7)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.16 * s, SKY)


def _p_prefix_pre2plus_ure(d, cx, cy, s):
    """-ure thumbnail: an act and its result — a box with a check
    and a forward arrow."""
    box(d, cx - 0.2 * s, cy - 0.05 * s, 0.8 * s)
    check(d, cx + 0.75 * s, cy - 0.6 * s, 0.4 * s)
    arrow_right(d, cx - 0.9 * s, cx + 1.15 * s, cy + 0.8 * s, GOLD, w=8)


def _p_prefix_pre2plus_acy(d, cx, cy, s):
    """-acy thumbnail: a state — a gold ring holding a heart."""
    ring(d, cx, cy, 0.95 * s, GOLD, 10)
    heart(d, cx, cy, 0.5 * s, RED)
    _dot(d, cx, cy, 0.16 * s, WHITE)


def _p_prefix_pre2plus_ancy(d, cx, cy, s):
    """-ancy thumbnail: a state over time — a clock inside a ring."""
    ring(d, cx, cy, 0.95 * s, GOLD, 10)
    clock(d, cx, cy, 0.55 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.14 * s, SKY)


def _p_prefix_pre2plus_esque(d, cx, cy, s):
    """-esque thumbnail: 'like' something — a framed picture with
    a moon, in the style of a picture."""
    photo(d, cx - 0.15 * s, cy - 0.05 * s, 0.9 * s)
    moon(d, cx + 0.45 * s, cy - 0.55 * s, 0.3 * s)
    sun(d, cx - 0.55 * s, cy + 0.5 * s, 0.25 * s)
    _dot(d, cx + 0.95 * s, cy + 0.7 * s, 0.14 * s, GOLD)


# ------------------------------------------------------------------ registry
PICTOS = {
    'musician': _w_musician, 'politician': _w_politician,
    'historian': _w_historian, 'American': _w_American,
    'Canadian': _w_Canadian, 'Italian': _w_Italian,
    'Asian': _w_Asian, 'European': _w_European,
    'Australian': _w_Australian, 'African': _w_African,
    'Brazilian': _w_Brazilian, 'Indian': _w_Indian,
    'Korean': _w_Korean, 'Russian': _w_Russian,
    'physician': _w_physician, 'magician': _w_magician,
    'comedian': _w_comedian, 'mathematician': _w_mathematician,
    'electrician': _w_electrician, 'technician': _w_technician,
    'veterinarian': _w_veterinarian, 'guardian': _w_guardian,
    'adventure': _w_adventure, 'picture': _w_picture,
    'nature': _w_nature, 'future': _w_future,
    'culture': _w_culture, 'failure': _w_failure,
    'pleasure': _w_pleasure, 'pressure': _w_pressure,
    'measure': _w_measure, 'treasure': _w_treasure,
    'furniture': _w_furniture, 'departure': _w_departure,
    'closure': _w_closure, 'exposure': _w_exposure,
    'mixture': _w_mixture, 'fixture': _w_fixture,
    'capture': _w_capture, 'lecture': _w_lecture,
    'sculpture': _w_sculpture, 'architecture': _w_architecture,
    'signature': _w_signature,
    'privacy': _w_privacy, 'accuracy': _w_accuracy,
    'democracy': _w_democracy, 'piracy': _w_piracy,
    'legacy': _w_legacy, 'diplomacy': _w_diplomacy,
    'literacy': _w_literacy, 'obstinacy': _w_obstinacy,
    'delicacy': _w_delicacy, 'intimacy': _w_intimacy,
    'adequacy': _w_adequacy, 'fallacy': _w_fallacy,
    'conspiracy': _w_conspiracy, 'supremacy': _w_supremacy,
    'aristocracy': _w_aristocracy, 'autocracy': _w_autocracy,
    'bureaucracy': _w_bureaucracy, 'pharmacy': _w_pharmacy,
    'lunacy': _w_lunacy, 'celibacy': _w_celibacy,
    'efficacy': _w_efficacy,
    'emergency': _w_emergency, 'pregnancy': _w_pregnancy,
    'frequency': _w_frequency, 'vacancy': _w_vacancy,
    'buoyancy': _w_buoyancy, 'latency': _w_latency,
    'fluency': _w_fluency, 'efficiency': _w_efficiency,
    'consistency': _w_consistency, 'currency': _w_currency,
    'agency': _w_agency, 'urgency': _w_urgency,
    'tendency': _w_tendency, 'decency': _w_decency,
    'constancy': _w_constancy, 'brilliancy': _w_brilliancy,
    'elegancy': _w_elegancy, 'infancy': _w_infancy,
    'redundancy': _w_redundancy, 'dependency': _w_dependency,
    'occupancy': _w_occupancy, 'hesitancy': _w_hesitancy,
    'picturesque': _w_picturesque, 'grotesque': _w_grotesque,
    'statuesque': _w_statuesque, 'burlesque': _w_burlesque,
    'arabesque': _w_arabesque, 'Kafkaesque': _w_Kafkaesque,
    'Romanesque': _w_Romanesque, 'Disneyesque': _w_Disneyesque,
    'rembrandtesque': _w_rembrandtesque, 'chaplinesque': _w_chaplinesque,
    'balladesque': _w_balladesque, 'cartoonesque': _w_cartoonesque,
    'prefix-pre2plus-ian': _p_prefix_pre2plus_ian,
    'prefix-pre2plus-ure': _p_prefix_pre2plus_ure,
    'prefix-pre2plus-acy': _p_prefix_pre2plus_acy,
    'prefix-pre2plus-ancy': _p_prefix_pre2plus_ancy,
    'prefix-pre2plus-esque': _p_prefix_pre2plus_esque,
}
