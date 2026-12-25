#!/usr/bin/env python3
"""Pictograms for Pictorary — Batch 6 Run 6C: 2級 suffixes -ism, -ist,
-ology/-logy, -ess, -th, -ile (121 words + 6 thumbnails).

Style: same flat pictogram style as picto_v19_pre1_a
(navy + gold/white/sky/red/green/orange, faceless, no busy
background). Reuses picto_v12's helpers and the video module's
primitives (P.*). Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
the star() helper is not imported; small gold dots / plus marks are
used as accents instead.

Meanings follow tools/batch6-run3-clean.json (video + added words).
Abstract / technical words are drawn as symbolic core-meaning
pictures (see comments).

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


def _barbell(d, cx, cy, s, color=GOLD):
    d.line([(cx - 1.0 * s, cy), (cx + 1.0 * s, cy)], fill=color, width=8)
    for dx in (-1.05, 1.05):
        d.ellipse([cx + dx * s - 0.24 * s, cy - 0.24 * s,
                   cx + dx * s + 0.24 * s, cy + 0.24 * s], fill=color)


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


def _tooth(d, cx, cy, s, color=WHITE):
    d.ellipse([cx - 0.55 * s, cy - 0.55 * s, cx + 0.05 * s, cy + 0.35 * s],
              fill=color)
    d.ellipse([cx - 0.05 * s, cy - 0.55 * s, cx + 0.55 * s, cy + 0.35 * s],
              fill=color)
    d.polygon([(cx - 0.5 * s, cy + 0.05 * s), (cx + 0.5 * s, cy + 0.05 * s),
               (cx + 0.25 * s, cy + 0.75 * s), (cx, cy + 0.25 * s),
               (cx - 0.25 * s, cy + 0.75 * s)], fill=color)


def _flower(d, cx, cy, s, petal=RED):
    """Simple five-petal flower on a stem."""
    d.line([(cx, cy + 0.05 * s), (cx, cy + 0.95 * s)], fill=GREEN, width=8)
    d.ellipse([cx - 0.45 * s, cy + 0.35 * s, cx - 0.05 * s, cy + 0.6 * s],
              fill=GREEN)
    for dx, dy in ((0.0, -0.55), (0.52, -0.17), (0.32, 0.44),
                   (-0.32, 0.44), (-0.52, -0.17)):
        d.ellipse([cx + (dx - 0.28) * s, cy - 0.45 * s + (dy - 0.28) * s,
                   cx + (dx + 0.28) * s, cy - 0.45 * s + (dy + 0.28) * s],
                  fill=petal)
    d.ellipse([cx - 0.25 * s, cy - 0.7 * s, cx + 0.25 * s, cy - 0.2 * s],
              fill=GOLD)


def _big_cat(d, cx, cy, s, mane=ORANGE, stripes=False):
    """Lion / tiger head: mane circle, face, ears, striped if tiger."""
    d.ellipse([cx - 0.95 * s, cy - 0.95 * s, cx + 0.95 * s, cy + 0.95 * s],
              fill=mane)
    d.polygon([(cx - 0.75 * s, cy - 0.6 * s), (cx - 0.4 * s, cy - 0.95 * s),
               (cx - 0.25 * s, cy - 0.5 * s)], fill=mane)
    d.polygon([(cx + 0.75 * s, cy - 0.6 * s), (cx + 0.4 * s, cy - 0.95 * s),
               (cx + 0.25 * s, cy - 0.5 * s)], fill=mane)
    d.ellipse([cx - 0.6 * s, cy - 0.6 * s, cx + 0.6 * s, cy + 0.6 * s],
              fill=WHITE)
    _dot(d, cx, cy + 0.25 * s, 0.1 * s, NAVY)
    d.arc([cx - 0.2 * s, cy + 0.25 * s, cx + 0.2 * s, cy + 0.55 * s],
          start=0, end=180, fill=NAVY, width=5)
    if stripes:
        for dx in (-0.45, 0.0, 0.45):
            d.line([(cx + dx * s, cy - 0.95 * s), (cx + dx * s, cy - 0.6 * s)],
                   fill=NAVY, width=6)


# ------------------------------------------------------------------ -ism video
def _w_tourism(d, cx, cy, s):
    # travel business: a plane, a camera and the sun
    plane(d, cx - 0.35 * s, cy - 0.45 * s, 0.7 * s)
    photo(d, cx + 0.55 * s, cy + 0.35 * s, 0.6 * s)
    sun(d, cx + 0.85 * s, cy - 0.8 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_realism(d, cx, cy, s):
    # seeing things as they really are: an eye on the real world
    eye(d, cx - 0.15 * s, cy - 0.25 * s, 0.8 * s)
    globe(d, cx + 0.65 * s, cy + 0.55 * s, 0.45 * s)
    check(d, cx - 0.85 * s, cy + 0.6 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_optimism(d, cx, cy, s):
    # looking on the bright side: arms up under the sun
    figure(d, cx, cy + 0.35 * s, 0.75 * s, WHITE)
    _smile(d, cx, cy + 0.35 * s, 0.75 * s)
    _arms_up(d, cx, cy + 0.35 * s, 0.75 * s)
    sun(d, cx, cy - 0.75 * s, 0.4 * s)
    sprout(d, cx - 1.0 * s, cy + 0.7 * s, 0.35 * s)
    _dot(d, cx + 1.0 * s, cy + 0.7 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ -ism added
def _w_heroism(d, cx, cy, s):
    # brave deeds: a shield-bearer standing tall
    shield(d, cx - 0.2 * s, cy - 0.15 * s, 0.9 * s)
    figure(d, cx + 0.65 * s, cy + 0.5 * s, 0.5 * s, SKY)
    _smile(d, cx + 0.65 * s, cy + 0.5 * s, 0.5 * s)
    trophy(d, cx + 0.9 * s, cy - 0.75 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_patriotism(d, cx, cy, s):
    # love of one's country: a flag held close to the heart
    flag(d, cx - 0.35 * s, cy - 0.25 * s, 0.85 * s, RED)
    heart(d, cx + 0.65 * s, cy + 0.45 * s, 0.4 * s, GOLD)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_capitalism(d, cx, cy, s):
    # private business and money: coins rising over the city
    coin(d, cx - 0.2 * s, cy - 0.1 * s, 0.7 * s)
    arrow_up(d, cx + 0.85 * s, cy + 0.45 * s, cy - 0.75 * s, GOLD, w=7)
    buildings(d, cx - 0.55 * s, cy + 0.65 * s, 0.45 * s, SKY)
    coin(d, cx + 0.35 * s, cy + 0.75 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_socialism(d, cx, cy, s):
    # shared by society: a group sharing one coin
    fig3(d, cx, cy - 0.1 * s, 0.75 * s)
    coin(d, cx, cy + 0.8 * s, 0.35 * s)
    heart(d, cx + 0.95 * s, cy - 0.75 * s, 0.28 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_communism(d, cx, cy, s):
    # common ownership: a balanced scale over the group
    scale(d, cx - 0.15 * s, cy - 0.1 * s, 0.85 * s)
    fig3(d, cx + 0.15 * s, cy + 0.7 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_idealism(d, cx, cy, s):
    # holding to ideals: a bright idea above the clouds
    bulb(d, cx - 0.15 * s, cy - 0.35 * s, 0.7 * s)
    cloud(d, cx - 0.75 * s, cy + 0.6 * s, 0.4 * s, SKY)
    heart(d, cx + 0.8 * s, cy + 0.55 * s, 0.35 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pessimism(d, cx, cy, s):
    # expecting the worst: a downcast figure under a dark cloud
    figure(d, cx, cy + 0.35 * s, 0.75 * s, WHITE)
    _frown(d, cx, cy + 0.35 * s, 0.75 * s)
    cloud(d, cx, cy - 0.65 * s, 0.55 * s, SKY)
    drop(d, cx - 0.85 * s, cy + 0.6 * s, 0.25 * s)
    drop(d, cx + 0.9 * s, cy + 0.55 * s, 0.2 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_journalism(d, cx, cy, s):
    # the press: a newspaper and a reporter's pencil
    doc(d, cx - 0.2 * s, cy - 0.05 * s, 0.85 * s)
    pencil(d, cx + 0.75 * s, cy + 0.45 * s, 0.55 * s)
    megaphone(d, cx + 0.85 * s, cy - 0.7 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_criticism(d, cx, cy, s):
    # pointing out faults: a speech bubble marked with a red X
    _bubble(d, cx - 0.15 * s, cy - 0.2 * s, 0.85 * s)
    redx(d, cx - 0.15 * s, cy - 0.2 * s, 0.45 * s, RED, 11)
    figure(d, cx + 0.75 * s, cy + 0.6 * s, 0.45 * s, WHITE)
    _frown(d, cx + 0.75 * s, cy + 0.6 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_racism(d, cx, cy, s):
    # judging by race: two figures divided by a red X
    fig2(d, cx, cy + 0.1 * s, 0.8 * s)
    redx(d, cx, cy - 0.75 * s, 0.35 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_sexism(d, cx, cy, s):
    # judging by sex: two figures, one pushed down by a red bar
    figure(d, cx - 0.55 * s, cy + 0.15 * s, 0.75 * s, WHITE)
    figure(d, cx + 0.55 * s, cy + 0.15 * s, 0.75 * s, SKY)
    d.rectangle([cx - 0.15 * s, cy - 0.95 * s, cx + 0.15 * s, cy + 0.95 * s],
                fill=RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_egoism(d, cx, cy, s):
    # self first: a figure ringed in gold, keeping the coin
    figure(d, cx, cy + 0.15 * s, 0.75 * s, WHITE)
    ring(d, cx, cy + 0.15 * s, 0.95 * s, GOLD, 7)
    coin(d, cx + 0.85 * s, cy - 0.65 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_altruism(d, cx, cy, s):
    # others first: one figure giving a heart to another
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.2 * s, 0.75 * s)
    figure(d, cx + 0.6 * s, cy + 0.35 * s, 0.6 * s, SKY)
    _smile(d, cx + 0.6 * s, cy + 0.35 * s, 0.6 * s)
    heart(d, cx + 0.05 * s, cy - 0.55 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_vegetarianism(d, cx, cy, s):
    # living on plants: sprouts and leaves, no meat
    sprout(d, cx - 0.45 * s, cy - 0.2 * s, 0.7 * s)
    tree(d, cx + 0.6 * s, cy + 0.15 * s, 0.6 * s)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GREEN, width=6)


def _w_veganism(d, cx, cy, s):
    # no animal food at all: a sprout, milk crossed out
    sprout(d, cx - 0.4 * s, cy - 0.15 * s, 0.75 * s)
    bottle(d, cx + 0.65 * s, cy + 0.1 * s, 0.6 * s, WHITE)
    redx(d, cx + 0.65 * s, cy + 0.1 * s, 0.4 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_terrorism(d, cx, cy, s):
    # using fear and violence: flame and a bolt over the city
    flame(d, cx - 0.4 * s, cy - 0.1 * s, 0.7 * s)
    _bolt(d, cx + 0.6 * s, cy - 0.45 * s, 0.45 * s, RED)
    buildings(d, cx - 0.3 * s, cy + 0.65 * s, 0.45 * s, SKY)
    figure(d, cx + 0.85 * s, cy + 0.6 * s, 0.4 * s, WHITE)
    _frown(d, cx + 0.85 * s, cy + 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_vandalism(d, cx, cy, s):
    # breaking public things: a wall crossed out in red
    d.rectangle([cx - 0.9 * s, cy - 0.7 * s, cx + 0.9 * s, cy + 0.7 * s],
                outline=WHITE, width=8)
    d.line([(cx - 0.9 * s, cy - 0.2 * s), (cx - 0.2 * s, cy + 0.2 * s),
            (cx - 0.5 * s, cy + 0.6 * s), (cx + 0.2 * s, cy + 0.7 * s)],
           fill=GOLD, width=7, joint='curve')
    redx(d, cx + 0.85 * s, cy - 0.7 * s, 0.35 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_organism(d, cx, cy, s):
    # a living thing: a sprout, a fish and the sun over the globe
    globe(d, cx - 0.15 * s, cy + 0.15 * s, 0.7 * s)
    sprout(d, cx - 0.75 * s, cy - 0.65 * s, 0.4 * s)
    fish(d, cx + 0.75 * s, cy + 0.55 * s, 0.4 * s)
    sun(d, cx + 0.85 * s, cy - 0.75 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_mechanism(d, cx, cy, s):
    # how a machine works: meshing gears and a wheel
    gear(d, cx - 0.35 * s, cy - 0.2 * s, 0.65 * s)
    gear(d, cx + 0.55 * s, cy + 0.3 * s, 0.5 * s, GOLD)
    wheel(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ -ist video
def _w_artist(d, cx, cy, s):
    # one who makes art: a brush, a palette of colour dots
    pencil(d, cx - 0.45 * s, cy - 0.15 * s, 0.7 * s, GOLD)
    for dx, dy, c in ((-0.6, 0.55, RED), (0.0, 0.7, GOLD), (0.6, 0.55, SKY),
                      (-0.3, 0.85, GREEN), (0.3, 0.85, WHITE)):
        _dot(d, cx + dx * s, cy + dy * s, 0.14 * s, c)
    bulb(d, cx + 0.8 * s, cy - 0.65 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_scientist(d, cx, cy, s):
    # one who studies science: a flask, a bulb and a magnifier
    bottle(d, cx - 0.35 * s, cy - 0.05 * s, 0.8 * s)
    bulb(d, cx + 0.65 * s, cy - 0.55 * s, 0.45 * s)
    mag(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_tourist(d, cx, cy, s):
    # one who travels: a traveller with a camera under the sun
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.25 * s, 0.75 * s)
    photo(d, cx + 0.6 * s, cy - 0.15 * s, 0.55 * s)
    sun(d, cx + 0.85 * s, cy - 0.8 * s, 0.3 * s)
    bag(d, cx - 0.85 * s, cy + 0.7 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ -ist added
def _w_dentist(d, cx, cy, s):
    # one who treats teeth: a big healthy tooth, checked
    _tooth(d, cx - 0.15 * s, cy - 0.1 * s, 0.9 * s)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.32 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_pianist(d, cx, cy, s):
    # one who plays the piano: keys and a music note
    d.rectangle([cx - 1.0 * s, cy - 0.35 * s, cx + 1.0 * s, cy + 0.45 * s],
                fill=WHITE)
    for dx in (-0.6, -0.2, 0.2, 0.6):
        d.rectangle([cx + (dx - 0.1) * s, cy - 0.35 * s,
                     cx + (dx + 0.1) * s, cy + 0.05 * s], fill=NAVY)
    music_note(d, cx + 0.85 * s, cy - 0.75 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.85 * s), (cx + 1.05 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)


def _w_guitarist(d, cx, cy, s):
    # one who plays the guitar: a guitar body and a note
    d.ellipse([cx - 0.75 * s, cy - 0.1 * s, cx + 0.55 * s, cy + 0.85 * s],
              fill=GOLD)
    d.ellipse([cx - 0.3 * s, cy + 0.2 * s, cx + 0.1 * s, cy + 0.55 * s],
              fill=NAVY)
    d.line([(cx + 0.3 * s, cy - 0.05 * s), (cx + 0.95 * s, cy - 0.85 * s)],
           fill=WHITE, width=9)
    music_note(d, cx - 0.85 * s, cy - 0.75 * s, 0.4 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_cyclist(d, cx, cy, s):
    # one who rides a bicycle: two wheels and a rider
    wheel(d, cx - 0.6 * s, cy + 0.45 * s, 0.45 * s)
    wheel(d, cx + 0.6 * s, cy + 0.45 * s, 0.45 * s)
    d.line([(cx - 0.6 * s, cy + 0.45 * s), (cx, cy - 0.2 * s),
            (cx + 0.6 * s, cy + 0.45 * s)], fill=WHITE, width=7,
           joint='curve')
    figure(d, cx, cy - 0.35 * s, 0.45 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_journalist(d, cx, cy, s):
    # one who writes news: a notebook, a pencil and a microphone
    doc(d, cx - 0.35 * s, cy - 0.05 * s, 0.8 * s)
    pencil(d, cx + 0.6 * s, cy + 0.4 * s, 0.5 * s)
    d.ellipse([cx + 0.55 * s, cy - 1.0 * s, cx + 1.05 * s, cy - 0.5 * s],
              fill=WHITE)
    d.rectangle([cx + 0.7 * s, cy - 0.5 * s, cx + 0.9 * s, cy - 0.05 * s],
                fill=WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_novelist(d, cx, cy, s):
    # one who writes novels: a thick book and a pencil
    book(d, cx - 0.2 * s, cy + 0.05 * s, 0.9 * s)
    pencil(d, cx + 0.75 * s, cy - 0.5 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_chemist(d, cx, cy, s):
    # one who works with chemicals: flasks and drops
    bottle(d, cx - 0.4 * s, cy - 0.1 * s, 0.8 * s)
    drop(d, cx + 0.55 * s, cy - 0.4 * s, 0.35 * s, GOLD)
    drop(d, cx + 0.85 * s, cy + 0.45 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=SKY, width=6)


def _w_physicist(d, cx, cy, s):
    # one who studies matter and energy: an atom ringed in gold
    ring(d, cx, cy - 0.1 * s, 0.8 * s, GOLD, 7)
    _dot(d, cx, cy - 0.1 * s, 0.2 * s, RED)
    _dot(d, cx - 0.55 * s, cy - 0.65 * s, 0.12 * s, SKY)
    _dot(d, cx + 0.55 * s, cy + 0.45 * s, 0.12 * s, WHITE)
    _bolt(d, cx + 0.85 * s, cy - 0.7 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_biologist(d, cx, cy, s):
    # one who studies living things: a fish under the magnifier
    fish(d, cx - 0.3 * s, cy + 0.1 * s, 0.7 * s)
    mag(d, cx + 0.6 * s, cy - 0.4 * s, 0.45 * s)
    sprout(d, cx - 0.9 * s, cy + 0.65 * s, 0.35 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_psychologist(d, cx, cy, s):
    # one who studies the mind: a head with a bulb and a heart
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s)
    bulb(d, cx + 0.75 * s, cy - 0.6 * s, 0.4 * s)
    heart(d, cx + 0.75 * s, cy + 0.45 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_economist(d, cx, cy, s):
    # one who studies the economy: a coin chart climbing up
    coin(d, cx - 0.4 * s, cy + 0.15 * s, 0.6 * s)
    d.line([(cx - 0.9 * s, cy + 0.8 * s), (cx - 0.2 * s, cy + 0.3 * s),
            (cx + 0.5 * s, cy + 0.5 * s), (cx + 1.0 * s, cy - 0.5 * s)],
           fill=GOLD, width=8, joint='curve')
    arrow_up(d, cx + 0.95 * s, cy + 0.1 * s, cy - 0.6 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_receptionist(d, cx, cy, s):
    # one who greets at the desk: a desk, a phone and a smile
    figure(d, cx - 0.4 * s, cy - 0.15 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy - 0.15 * s, 0.65 * s)
    d.rectangle([cx - 1.0 * s, cy + 0.45 * s, cx + 1.0 * s, cy + 0.9 * s],
                fill=GOLD)
    phone(d, cx + 0.7 * s, cy - 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_typist(d, cx, cy, s):
    # one who types: a keyboard of keys and a checked page
    d.rectangle([cx - 1.0 * s, cy - 0.5 * s, cx + 1.0 * s, cy + 0.5 * s],
                fill=WHITE)
    for row, dy in enumerate((-0.25, 0.1)):
        for i in range(5):
            d.rectangle([cx + (-0.8 + i * 0.4) * s, cy + dy * s,
                         cx + (-0.55 + i * 0.4) * s, cy + (dy + 0.2) * s],
                        fill=NAVY if row == 0 else SKY)
    doc(d, cx + 0.85 * s, cy - 0.75 * s, 0.3 * s, GOLD)
    check(d, cx - 0.85 * s, cy + 0.7 * s, 0.28 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_florist(d, cx, cy, s):
    # one who sells flowers: a bright flower and a second bud
    _flower(d, cx - 0.3 * s, cy - 0.15 * s, 0.8 * s, RED)
    _flower(d, cx + 0.75 * s, cy + 0.25 * s, 0.45 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_optometrist(d, cx, cy, s):
    # one who tests eyesight: an eye seen through a lens
    eye(d, cx - 0.15 * s, cy + 0.05 * s, 0.8 * s)
    ring(d, cx - 0.15 * s, cy + 0.05 * s, 0.95 * s, GOLD, 7)
    check(d, cx + 0.9 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_specialist(d, cx, cy, s):
    # one who knows one field deeply: a magnifier on a single gear
    mag(d, cx - 0.15 * s, cy - 0.2 * s, 0.7 * s)
    gear(d, cx - 0.15 * s, cy - 0.2 * s, 0.35 * s, GOLD)
    check(d, cx + 0.85 * s, cy + 0.6 * s, 0.32 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_optimist(d, cx, cy, s):
    # one who expects the best: a smiling figure under the sun
    figure(d, cx, cy + 0.3 * s, 0.75 * s, WHITE)
    _smile(d, cx, cy + 0.3 * s, 0.75 * s)
    sun(d, cx, cy - 0.75 * s, 0.4 * s)
    sprout(d, cx - 1.0 * s, cy + 0.7 * s, 0.35 * s)
    _dot(d, cx + 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_pessimist(d, cx, cy, s):
    # one who expects the worst: a downcast figure under a cloud
    figure(d, cx, cy + 0.3 * s, 0.75 * s, WHITE)
    _frown(d, cx, cy + 0.3 * s, 0.75 * s)
    cloud(d, cx, cy - 0.7 * s, 0.5 * s, SKY)
    drop(d, cx + 0.9 * s, cy + 0.6 * s, 0.22 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_realist(d, cx, cy, s):
    # one who sees things as they are: an eye and the globe
    eye(d, cx - 0.15 * s, cy - 0.3 * s, 0.75 * s)
    globe(d, cx + 0.55 * s, cy + 0.5 * s, 0.5 * s)
    check(d, cx - 0.85 * s, cy + 0.6 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ -ology video
def _w_geology(d, cx, cy, s):
    # the study of the earth: layered rock and a mountain
    d.polygon([(cx - 1.0 * s, cy + 0.85 * s), (cx, cy - 0.85 * s),
               (cx + 1.0 * s, cy + 0.85 * s)], fill=WHITE)
    d.polygon([(cx - 0.45 * s, cy - 0.1 * s), (cx, cy - 0.85 * s),
               (cx + 0.45 * s, cy - 0.1 * s)], fill=SKY)
    d.line([(cx - 0.75 * s, cy + 0.3 * s), (cx + 0.75 * s, cy + 0.3 * s)],
           fill=GOLD, width=7)
    d.line([(cx - 0.9 * s, cy + 0.65 * s), (cx + 0.9 * s, cy + 0.65 * s)],
           fill=GOLD, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ecology(d, cx, cy, s):
    # the study of living things and their home: globe + tree
    globe(d, cx - 0.25 * s, cy + 0.1 * s, 0.7 * s)
    tree(d, cx + 0.7 * s, cy + 0.25 * s, 0.5 * s)
    sprout(d, cx - 0.9 * s, cy + 0.65 * s, 0.35 * s)
    sun(d, cx + 0.85 * s, cy - 0.8 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_psychology(d, cx, cy, s):
    # the study of the mind: a head with a bulb and a heart
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s)
    bulb(d, cx + 0.75 * s, cy - 0.6 * s, 0.4 * s)
    heart(d, cx + 0.75 * s, cy + 0.45 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ -ology added
def _w_zoology(d, cx, cy, s):
    # the study of animals: a dog and a fish
    dog(d, cx - 0.4 * s, cy + 0.1 * s, 0.7 * s)
    fish(d, cx + 0.65 * s, cy - 0.35 * s, 0.45 * s)
    mag(d, cx + 0.8 * s, cy + 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_archaeology(d, cx, cy, s):
    # the study of ancient things: broken columns and a find
    d.rectangle([cx - 0.9 * s, cy - 0.8 * s, cx - 0.5 * s, cy + 0.8 * s],
                fill=WHITE)
    d.rectangle([cx - 0.2 * s, cy - 0.5 * s, cx + 0.2 * s, cy + 0.8 * s],
                fill=SKY)
    d.rectangle([cx + 0.5 * s, cy - 0.8 * s, cx + 0.9 * s, cy + 0.8 * s],
                fill=WHITE)
    d.polygon([(cx - 1.05 * s, cy - 0.8 * s), (cx, cy - 1.1 * s),
               (cx + 1.05 * s, cy - 0.8 * s)], fill=GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.95 * s, 0.09 * s, GOLD)


def _w_meteorology(d, cx, cy, s):
    # the study of the weather: cloud, sun, rain and wind
    cloud(d, cx - 0.2 * s, cy - 0.4 * s, 0.7 * s)
    sun(d, cx + 0.8 * s, cy - 0.75 * s, 0.32 * s)
    drop(d, cx - 0.55 * s, cy + 0.55 * s, 0.25 * s)
    drop(d, cx + 0.15 * s, cy + 0.65 * s, 0.3 * s)
    wind_lines(d, cx + 0.85 * s, cy + 0.35 * s, 0.3 * s, direction=1,
               color=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_sociology(d, cx, cy, s):
    # the study of society: a group ringed around the globe
    fig3(d, cx, cy + 0.15 * s, 0.7 * s)
    globe(d, cx, cy - 0.75 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_anthropology(d, cx, cy, s):
    # the study of humans: people across the globe and a book
    globe(d, cx - 0.45 * s, cy - 0.15 * s, 0.55 * s)
    fig2(d, cx + 0.35 * s, cy + 0.35 * s, 0.6 * s)
    book(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_technology(d, cx, cy, s):
    # the study and use of tools: a gear, a phone and a bulb
    gear(d, cx - 0.4 * s, cy - 0.15 * s, 0.65 * s)
    phone(d, cx + 0.6 * s, cy + 0.2 * s, 0.6 * s)
    bulb(d, cx + 0.8 * s, cy - 0.7 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_mythology(d, cx, cy, s):
    # the study of myths: a crowned god-figure under the moon
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _crown(d, cx - 0.15 * s, cy - 0.55 * s, 0.45 * s)
    moon(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _bolt(d, cx + 0.85 * s, cy + 0.55 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_pathology(d, cx, cy, s):
    # the study of disease: a drop under the magnifier, marked ill
    drop(d, cx - 0.2 * s, cy - 0.1 * s, 0.6 * s, SKY)
    mag(d, cx - 0.2 * s, cy - 0.1 * s, 0.85 * s)
    redx(d, cx + 0.8 * s, cy - 0.6 * s, 0.3 * s, RED, 10)
    bottle(d, cx + 0.8 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hydrology(d, cx, cy, s):
    # the study of water: a river running to the sea
    waves(d, cx, cy + 0.55 * s, 0.9 * s, SKY, n=3, w=6)
    drop(d, cx - 0.3 * s, cy - 0.55 * s, 0.5 * s)
    d.line([(cx - 0.3 * s, cy + 0.05 * s), (cx - 0.3 * s, cy + 0.4 * s)],
           fill=SKY, width=7)
    globe(d, cx + 0.75 * s, cy - 0.65 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_physiology(d, cx, cy, s):
    # the study of how the body works: a heart and a moving figure
    heart(d, cx - 0.25 * s, cy - 0.25 * s, 0.7 * s, RED)
    figure(d, cx + 0.6 * s, cy + 0.4 * s, 0.6 * s, WHITE)
    _smile(d, cx + 0.6 * s, cy + 0.4 * s, 0.6 * s)
    _arms_up(d, cx + 0.6 * s, cy + 0.4 * s, 0.6 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pharmacology(d, cx, cy, s):
    # the study of medicines: pills and a bottle, checked safe
    bottle(d, cx - 0.4 * s, cy - 0.05 * s, 0.8 * s)
    for dx, dy in ((0.55, -0.5), (0.85, 0.0), (0.55, 0.5)):
        d.ellipse([cx + (dx - 0.18) * s, cy + (dy - 0.18) * s,
                   cx + (dx + 0.18) * s, cy + (dy + 0.18) * s], fill=GOLD)
    check(d, cx - 0.85 * s, cy - 0.75 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_criminology(d, cx, cy, s):
    # the study of crime: a magnifier over the scales of justice
    scale(d, cx - 0.15 * s, cy - 0.05 * s, 0.85 * s)
    mag(d, cx + 0.7 * s, cy - 0.6 * s, 0.4 * s)
    lock(d, cx + 0.8 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_mineralogy(d, cx, cy, s):
    # the study of minerals: a shining crystal
    d.polygon([(cx, cy - 0.95 * s), (cx + 0.6 * s, cy - 0.25 * s),
               (cx + 0.35 * s, cy + 0.85 * s), (cx - 0.35 * s, cy + 0.85 * s),
               (cx - 0.6 * s, cy - 0.25 * s)], fill=SKY)
    d.line([(cx - 0.6 * s, cy - 0.25 * s), (cx + 0.6 * s, cy - 0.25 * s)],
           fill=WHITE, width=6)
    d.line([(cx, cy - 0.95 * s), (cx, cy + 0.85 * s)], fill=WHITE, width=6)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.12 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_immunology(d, cx, cy, s):
    # the study of immunity: a shield guarding against drops
    shield(d, cx - 0.15 * s, cy - 0.1 * s, 0.9 * s)
    drop(d, cx + 0.85 * s, cy - 0.6 * s, 0.28 * s, RED)
    drop(d, cx + 0.9 * s, cy + 0.5 * s, 0.22 * s, SKY)
    check(d, cx - 0.85 * s, cy + 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_entomology(d, cx, cy, s):
    # the study of insects: an ant with six legs
    d.ellipse([cx - 0.75 * s, cy - 0.3 * s, cx + 0.75 * s, cy + 0.3 * s],
              fill=WHITE)
    d.ellipse([cx - 0.55 * s, cy - 0.15 * s, cx - 0.05 * s, cy + 0.15 * s],
              fill=RED)
    d.ellipse([cx + 0.15 * s, cy - 0.15 * s, cx + 0.65 * s, cy + 0.15 * s],
              fill=RED)
    for dx in (-0.4, 0.0, 0.4):
        d.line([(cx + dx * s, cy + 0.25 * s), (cx + dx * s, cy + 0.85 * s)],
               fill=GOLD, width=6)
    mag(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ontology(d, cx, cy, s):
    # the study of being: the globe ringed by a question of light
    globe(d, cx - 0.1 * s, cy + 0.1 * s, 0.7 * s)
    ring(d, cx - 0.1 * s, cy + 0.1 * s, 0.95 * s, GOLD, 7)
    bulb(d, cx + 0.85 * s, cy - 0.7 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_terminology(d, cx, cy, s):
    # the system of special words: a book of terms, indexed
    book(d, cx - 0.2 * s, cy + 0.05 * s, 0.85 * s)
    for dy in (-0.4, -0.1, 0.2):
        d.line([(cx - 0.55 * s, cy + dy * s), (cx + 0.05 * s, cy + dy * s)],
               fill=NAVY, width=5)
    mag(d, cx + 0.8 * s, cy - 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ -ess video
def _w_actress(d, cx, cy, s):
    # a woman who acts: on stage, bowing with a trophy and a heart
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s, SKY)
    _smile(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s)
    _arms_up(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s, SKY)
    trophy(d, cx + 0.8 * s, cy - 0.6 * s, 0.4 * s)
    heart(d, cx - 0.95 * s, cy - 0.7 * s, 0.28 * s, RED)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_waitress(d, cx, cy, s):
    # a woman who serves food and drink: a tray with a cup
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s, SKY)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s)
    d.line([(cx + 0.1 * s, cy + 0.15 * s), (cx + 1.1 * s, cy + 0.15 * s)],
           fill=GOLD, width=7)
    cup(d, cx + 0.65 * s, cy - 0.25 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, RED)


def _w_princess(d, cx, cy, s):
    # a king's daughter: a crowned figure with a heart
    figure(d, cx, cy + 0.35 * s, 0.75 * s, SKY)
    _smile(d, cx, cy + 0.35 * s, 0.75 * s)
    _crown(d, cx, cy - 0.5 * s, 0.5 * s)
    heart(d, cx + 0.9 * s, cy - 0.65 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ -ess added
def _w_lioness(d, cx, cy, s):
    # a female lion: a lioness head, no mane
    d.ellipse([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
              fill=GOLD)
    d.polygon([(cx - 0.65 * s, cy - 0.55 * s), (cx - 0.35 * s, cy - 0.9 * s),
               (cx - 0.15 * s, cy - 0.45 * s)], fill=GOLD)
    d.polygon([(cx + 0.65 * s, cy - 0.55 * s), (cx + 0.35 * s, cy - 0.9 * s),
               (cx + 0.15 * s, cy - 0.45 * s)], fill=GOLD)
    d.ellipse([cx - 0.55 * s, cy - 0.5 * s, cx + 0.55 * s, cy + 0.55 * s],
              fill=WHITE)
    _dot(d, cx, cy + 0.2 * s, 0.1 * s, NAVY)
    d.arc([cx - 0.2 * s, cy + 0.2 * s, cx + 0.2 * s, cy + 0.5 * s],
          start=0, end=180, fill=NAVY, width=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_tigress(d, cx, cy, s):
    # a female tiger: a striped tiger head
    _big_cat(d, cx, cy, 0.85 * s, mane=ORANGE, stripes=True)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_duchess(d, cx, cy, s):
    # a duke's wife / a woman duke: a crowned figure with a ring
    figure(d, cx - 0.15 * s, cy + 0.35 * s, 0.75 * s, SKY)
    _smile(d, cx - 0.15 * s, cy + 0.35 * s, 0.75 * s)
    _crown(d, cx - 0.15 * s, cy - 0.5 * s, 0.45 * s)
    ring(d, cx + 0.8 * s, cy + 0.5 * s, 0.3 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_empress(d, cx, cy, s):
    # a woman emperor: a big crown over the globe
    figure(d, cx - 0.2 * s, cy + 0.35 * s, 0.7 * s, SKY)
    _crown(d, cx - 0.2 * s, cy - 0.5 * s, 0.55 * s)
    globe(d, cx + 0.75 * s, cy + 0.5 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, RED)


def _w_goddess(d, cx, cy, s):
    # a female god: a crowned figure under the moon
    figure(d, cx - 0.15 * s, cy + 0.35 * s, 0.75 * s, SKY)
    _smile(d, cx - 0.15 * s, cy + 0.35 * s, 0.75 * s)
    _crown(d, cx - 0.15 * s, cy - 0.5 * s, 0.45 * s)
    moon(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    heart(d, cx + 0.85 * s, cy + 0.55 * s, 0.28 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hostess(d, cx, cy, s):
    # a woman who welcomes guests: at home with tea
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s, SKY)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s)
    house(d, cx + 0.6 * s, cy - 0.35 * s, 0.5 * s)
    cup(d, cx + 0.65 * s, cy + 0.55 * s, 0.35 * s)
    heart(d, cx - 0.95 * s, cy - 0.7 * s, 0.26 * s, RED)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_poetess(d, cx, cy, s):
    # a woman poet: a book of poems and a pencil
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s, SKY)
    _smile(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s)
    book(d, cx + 0.55 * s, cy - 0.1 * s, 0.55 * s)
    pencil(d, cx + 0.85 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_heiress(d, cx, cy, s):
    # a woman who inherits: a key to the family house
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s, SKY)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s)
    key(d, cx + 0.6 * s, cy - 0.35 * s, 0.5 * s)
    house(d, cx + 0.65 * s, cy + 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_stewardess(d, cx, cy, s):
    # a woman cabin attendant: a plane and a travel bag
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s, SKY)
    _smile(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s)
    plane(d, cx + 0.6 * s, cy - 0.5 * s, 0.5 * s)
    bag(d, cx + 0.65 * s, cy + 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_countess(d, cx, cy, s):
    # a count's wife / a woman count: a crowned figure at dinner
    figure(d, cx - 0.15 * s, cy + 0.35 * s, 0.75 * s, SKY)
    _smile(d, cx - 0.15 * s, cy + 0.35 * s, 0.75 * s)
    _crown(d, cx - 0.15 * s, cy - 0.5 * s, 0.45 * s)
    cup(d, cx + 0.8 * s, cy + 0.45 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_baroness(d, cx, cy, s):
    # a baron's wife / a woman baron: a crowned figure speaking
    figure(d, cx - 0.15 * s, cy + 0.35 * s, 0.75 * s, SKY)
    _smile(d, cx - 0.15 * s, cy + 0.35 * s, 0.75 * s)
    _crown(d, cx - 0.15 * s, cy - 0.5 * s, 0.45 * s)
    speech(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_abbess(d, cx, cy, s):
    # the head of a convent: a figure with a cross and a book
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s, SKY)
    _smile(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s)
    _plus(d, cx + 0.75 * s, cy - 0.55 * s, 0.3 * s, RED, w=8)
    book(d, cx + 0.75 * s, cy + 0.5 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_governess(d, cx, cy, s):
    # a live-in woman teacher: teaching a child at home
    figure(d, cx - 0.45 * s, cy + 0.2 * s, 0.75 * s, SKY)
    _smile(d, cx - 0.45 * s, cy + 0.2 * s, 0.75 * s)
    figure(d, cx + 0.6 * s, cy + 0.45 * s, 0.45 * s, WHITE)
    book(d, cx + 0.05 * s, cy - 0.65 * s, 0.4 * s)
    house(d, cx - 0.95 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_seamstress(d, cx, cy, s):
    # a woman who sews: a needle and thread over cloth
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s, SKY)
    _smile(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s)
    d.line([(cx + 0.1 * s, cy - 0.7 * s), (cx + 1.0 * s, cy + 0.3 * s)],
           fill=GOLD, width=7)
    d.ellipse([cx + 0.35 * s, cy - 0.05 * s, cx + 0.75 * s, cy + 0.35 * s],
              outline=WHITE, width=6)
    d.line([(cx + 0.1 * s, cy + 0.75 * s), (cx + 1.0 * s, cy + 0.75 * s)],
           fill=SKY, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_huntress(d, cx, cy, s):
    # a woman who hunts: a bow drawn in the forest
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s, SKY)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s)
    d.arc([cx + 0.15 * s, cy - 0.85 * s, cx + 1.05 * s, cy + 0.85 * s],
          270, 90, fill=GOLD, width=7)
    arrow_right(d, cx + 0.15 * s, cx + 1.15 * s, cy - 0.4 * s, GOLD, w=6)
    tree(d, cx - 0.95 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_authoress(d, cx, cy, s):
    # a woman author: signing a book she wrote
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s, SKY)
    _smile(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s)
    book(d, cx + 0.55 * s, cy - 0.1 * s, 0.55 * s)
    pencil(d, cx + 0.85 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_patroness(d, cx, cy, s):
    # a woman who supports art or music: a coin and a heart
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s, SKY)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s)
    coin(d, cx + 0.65 * s, cy - 0.35 * s, 0.45 * s)
    heart(d, cx + 0.65 * s, cy + 0.5 * s, 0.32 * s, RED)
    music_note(d, cx - 0.95 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_prophetess(d, cx, cy, s):
    # a woman who foretells: a bulb of vision under the moon
    figure(d, cx - 0.15 * s, cy + 0.35 * s, 0.75 * s, SKY)
    bulb(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s)
    moon(d, cx - 0.95 * s, cy - 0.75 * s, 0.28 * s)
    _dot(d, cx + 0.9 * s, cy + 0.65 * s, 0.09 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_priestess(d, cx, cy, s):
    # a woman priest: lighting the sacred flame
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s, SKY)
    _smile(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s)
    flame(d, cx + 0.8 * s, cy - 0.5 * s, 0.4 * s)
    moon(d, cx + 0.85 * s, cy + 0.55 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ -th video
def _w_strength(d, cx, cy, s):
    # the state of being strong: lifting a heavy barbell
    figure(d, cx, cy + 0.45 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.45 * s, 0.7 * s)
    _arms_up(d, cx, cy + 0.45 * s, 0.7 * s)
    _barbell(d, cx, cy - 0.65 * s, 0.8 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.05 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_growth(d, cx, cy, s):
    # the state of growing: a sprout rising toward the sun
    sprout(d, cx - 0.15 * s, cy + 0.2 * s, 0.8 * s)
    arrow_up(d, cx + 0.85 * s, cy + 0.5 * s, cy - 0.7 * s, GOLD, w=7)
    sun(d, cx - 0.95 * s, cy - 0.8 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, GREEN)


def _w_length(d, cx, cy, s):
    # the state of being long: a ruler measured end to end
    ruler(d, cx, cy - 0.15 * s, 0.9 * s)
    arrow_both(d, cx - 1.15 * s, cx + 1.15 * s, cy + 0.75 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ -th added
def _w_width(d, cx, cy, s):
    # the state of being wide: a box measured across
    box(d, cx, cy - 0.1 * s, 0.8 * s)
    arrow_both(d, cx - 1.15 * s, cx + 1.15 * s, cy + 0.75 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_depth(d, cx, cy, s):
    # the state of being deep: an arrow plunging into the water
    waves(d, cx, cy + 0.35 * s, 0.9 * s, SKY, n=3, w=6)
    arrow_down(d, cx - 0.3 * s, cy - 0.9 * s, cy + 0.3 * s, GOLD, w=8)
    drop(d, cx + 0.8 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_health(d, cx, cy, s):
    # the state of being well: a healthy heart, checked
    heart(d, cx - 0.15 * s, cy - 0.15 * s, 0.8 * s, RED)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.32 * s)
    figure(d, cx + 0.7 * s, cy + 0.6 * s, 0.45 * s, WHITE)
    _smile(d, cx + 0.7 * s, cy + 0.6 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_wealth(d, cx, cy, s):
    # the state of having much money: a pile of coins and a bag
    coin(d, cx - 0.25 * s, cy - 0.25 * s, 0.65 * s)
    coin(d, cx - 0.65 * s, cy + 0.5 * s, 0.4 * s)
    coin(d, cx + 0.45 * s, cy + 0.5 * s, 0.4 * s)
    bag(d, cx + 0.85 * s, cy - 0.65 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_truth(d, cx, cy, s):
    # the state of being true: an eye that sees it, checked
    eye(d, cx - 0.15 * s, cy - 0.2 * s, 0.8 * s)
    check(d, cx + 0.8 * s, cy - 0.65 * s, 0.32 * s)
    sun(d, cx + 0.8 * s, cy + 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_youth(d, cx, cy, s):
    # the state of being young: a small figure with a sprout
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.3 * s, 0.6 * s)
    sprout(d, cx + 0.7 * s, cy - 0.45 * s, 0.45 * s)
    sun(d, cx - 0.95 * s, cy - 0.75 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_death(d, cx, cy, s):
    # the state of being dead: a gravestone under the moon
    _gravestone(d, cx - 0.2 * s, cy + 0.1 * s, 0.8 * s)
    moon(d, cx + 0.9 * s, cy - 0.75 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_birth(d, cx, cy, s):
    # the state of being born: a tiny figure with a heart
    figure(d, cx - 0.15 * s, cy + 0.35 * s, 0.55 * s, SKY)
    _smile(d, cx - 0.15 * s, cy + 0.35 * s, 0.55 * s)
    heart(d, cx + 0.7 * s, cy - 0.5 * s, 0.4 * s, RED)
    sun(d, cx - 0.95 * s, cy - 0.75 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_breadth(d, cx, cy, s):
    # the state of being broad: a wide span over the globe
    arrow_both(d, cx - 1.15 * s, cx + 1.15 * s, cy - 0.6 * s, GOLD, w=8)
    globe(d, cx, cy + 0.35 * s, 0.6 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_stealth(d, cx, cy, s):
    # moving in secret: a figure slipping past under the moon
    figure(d, cx - 0.2 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    moon(d, cx + 0.85 * s, cy - 0.75 * s, 0.3 * s)
    wind_lines(d, cx + 0.7 * s, cy + 0.55 * s, 0.3 * s, direction=1,
               color=SKY)
    for dx in (-0.9, -0.5, -0.1):
        _dot(d, cx + dx * s, cy + 0.9 * s, 0.07 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_filth(d, cx, cy, s):
    # the state of being dirty: a muddy puddle, crossed out
    d.ellipse([cx - 0.95 * s, cy - 0.1 * s, cx + 0.95 * s, cy + 0.7 * s],
              fill=ORANGE)
    for dx, dy in ((-0.5, 0.2), (0.1, 0.4), (0.55, 0.15)):
        _dot(d, cx + dx * s, cy + dy * s, 0.1 * s, NAVY)
    redx(d, cx + 0.85 * s, cy - 0.65 * s, 0.3 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_mirth(d, cx, cy, s):
    # cheerful laughter: a laughing figure with music and sun
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s)
    _arms_up(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s)
    music_note(d, cx + 0.8 * s, cy - 0.6 * s, 0.4 * s)
    sun(d, cx - 0.95 * s, cy - 0.75 * s, 0.28 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_sloth(d, cx, cy, s):
    # slowness itself: a sloth hanging from a branch
    d.line([(cx - 1.05 * s, cy - 0.55 * s), (cx + 1.05 * s, cy - 0.55 * s)],
           fill=GREEN, width=8)
    d.ellipse([cx - 0.55 * s, cy - 0.55 * s, cx + 0.55 * s, cy + 0.55 * s],
              fill=WHITE)
    d.ellipse([cx - 0.35 * s, cy - 0.35 * s, cx + 0.35 * s, cy + 0.05 * s],
              fill=SKY)
    _dot(d, cx - 0.15 * s, cy - 0.15 * s, 0.07 * s, NAVY)
    _dot(d, cx + 0.15 * s, cy - 0.15 * s, 0.07 * s, NAVY)
    d.line([(cx - 0.3 * s, cy + 0.55 * s), (cx - 0.3 * s, cy + 0.9 * s)],
           fill=WHITE, width=6)
    d.line([(cx + 0.3 * s, cy + 0.55 * s), (cx + 0.3 * s, cy + 0.9 * s)],
           fill=WHITE, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dearth(d, cx, cy, s):
    # the state of lacking: an empty box, one drop left
    box(d, cx - 0.15 * s, cy - 0.05 * s, 0.85 * s)
    redx(d, cx + 0.75 * s, cy - 0.65 * s, 0.3 * s, RED, 10)
    drop(d, cx - 0.15 * s, cy + 0.75 * s, 0.22 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ -ile video
def _w_fragile(d, cx, cy, s):
    # easily broken: a glass with a crack running through it
    cup(d, cx - 0.15 * s, cy - 0.05 * s, 0.85 * s)
    d.line([(cx - 0.5 * s, cy - 0.75 * s), (cx - 0.1 * s, cy - 0.2 * s),
            (cx - 0.35 * s, cy + 0.3 * s), (cx + 0.05 * s, cy + 0.75 * s)],
           fill=RED, width=7, joint='curve')
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_mobile(d, cx, cy, s):
    # able to move: a phone on wheels, going somewhere
    phone(d, cx - 0.25 * s, cy - 0.25 * s, 0.7 * s)
    wheel(d, cx - 0.55 * s, cy + 0.65 * s, 0.32 * s)
    wheel(d, cx + 0.45 * s, cy + 0.65 * s, 0.32 * s)
    arrow_right(d, cx + 0.55 * s, cx + 1.15 * s, cy - 0.7 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_fertile(d, cx, cy, s):
    # able to bear much: rich soil, a sprout and a drop
    sprout(d, cx - 0.15 * s, cy - 0.2 * s, 0.8 * s)
    drop(d, cx + 0.8 * s, cy - 0.6 * s, 0.3 * s)
    sun(d, cx - 0.95 * s, cy - 0.75 * s, 0.3 * s)
    d.line([(cx - 1.05 * s, cy + 0.85 * s), (cx + 1.05 * s, cy + 0.85 * s)],
           fill=GREEN, width=7)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ -ile added
def _w_agile(d, cx, cy, s):
    # able to move quickly: a figure darting along a zigzag path
    figure(d, cx - 0.3 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.2 * s, 0.65 * s)
    d.line([(cx - 0.9 * s, cy + 0.85 * s), (cx - 0.3 * s, cy + 0.2 * s),
            (cx + 0.3 * s, cy + 0.85 * s), (cx + 0.9 * s, cy + 0.2 * s)],
           fill=GOLD, width=7, joint='curve')
    wind_lines(d, cx + 0.75 * s, cy - 0.7 * s, 0.3 * s, direction=1,
               color=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hostile(d, cx, cy, s):
    # full of enmity: an angry figure, flame and a red X
    figure(d, cx - 0.2 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _frown(d, cx - 0.2 * s, cy + 0.3 * s, 0.75 * s)
    flame(d, cx + 0.8 * s, cy - 0.6 * s, 0.4 * s)
    redx(d, cx + 0.85 * s, cy + 0.55 * s, 0.28 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_docile(d, cx, cy, s):
    # easy to teach, gentle: a calm dog with a heart
    dog(d, cx - 0.25 * s, cy + 0.15 * s, 0.75 * s)
    heart(d, cx + 0.8 * s, cy - 0.6 * s, 0.32 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, SKY)


def _w_juvenile(d, cx, cy, s):
    # of the young: a small figure with a book and a ball
    figure(d, cx - 0.2 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.25 * s, 0.6 * s)
    book(d, cx + 0.6 * s, cy - 0.45 * s, 0.4 * s)
    d.ellipse([cx + 0.45 * s, cy + 0.35 * s, cx + 1.05 * s, cy + 0.95 * s],
              fill=ORANGE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_senile(d, cx, cy, s):
    # weakened by old age: an old figure with a clock and a heart
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    clock(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s)
    heart(d, cx + 0.75 * s, cy + 0.5 * s, 0.3 * s, RED)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_ductile(d, cx, cy, s):
    # able to be drawn out thin: a wire pulled both ways
    d.line([(cx - 1.1 * s, cy), (cx + 1.1 * s, cy)], fill=GOLD, width=8)
    arrow_left(d, cx - 0.2 * s, cx - 1.25 * s, cy - 0.55 * s, WHITE, w=7)
    arrow_right(d, cx + 0.2 * s, cx + 1.25 * s, cy + 0.55 * s, SKY, w=7)
    coin(d, cx, cy - 0.75 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_tactile(d, cx, cy, s):
    # of touch: a hand reaching for a textured box
    box(d, cx + 0.25 * s, cy + 0.1 * s, 0.7 * s)
    for dx, dy in ((-0.15, -0.35), (0.25, 0.0), (0.65, -0.35),
                   (0.15, 0.45), (0.55, 0.45)):
        _dot(d, cx + dx * s, cy + dy * s, 0.09 * s, GOLD)
    figure(d, cx - 0.75 * s, cy + 0.3 * s, 0.5 * s, WHITE)
    _smile(d, cx - 0.75 * s, cy + 0.3 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_versatile(d, cx, cy, s):
    # able to do many things: a gear, a book and a note
    gear(d, cx - 0.45 * s, cy - 0.25 * s, 0.55 * s)
    book(d, cx + 0.55 * s, cy + 0.3 * s, 0.55 * s)
    music_note(d, cx + 0.75 * s, cy - 0.7 * s, 0.4 * s)
    pencil(d, cx - 0.85 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_volatile(d, cx, cy, s):
    # likely to evaporate or change: a bottle, flame and rising air
    bottle(d, cx - 0.35 * s, cy + 0.1 * s, 0.75 * s)
    flame(d, cx + 0.65 * s, cy - 0.5 * s, 0.45 * s)
    arrow_up(d, cx + 0.65 * s, cy + 0.3 * s, cy - 0.85 * s, GOLD, w=7)
    wind_lines(d, cx - 0.9 * s, cy - 0.7 * s, 0.3 * s, direction=1,
               color=SKY)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, RED)


def _w_futile(d, cx, cy, s):
    # useless, in vain: water leaking out of a cup
    cup(d, cx - 0.25 * s, cy - 0.3 * s, 0.75 * s)
    drop(d, cx - 0.25 * s, cy + 0.55 * s, 0.3 * s)
    drop(d, cx + 0.35 * s, cy + 0.75 * s, 0.22 * s, GOLD)
    redx(d, cx + 0.85 * s, cy - 0.65 * s, 0.3 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_sterile(d, cx, cy, s):
    # free of germs / bearing nothing: a clean drop, checked
    drop(d, cx - 0.15 * s, cy - 0.15 * s, 0.7 * s, WHITE)
    check(d, cx + 0.85 * s, cy - 0.65 * s, 0.32 * s)
    _dot(d, cx - 0.85 * s, cy - 0.75 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.9 * s, cy + 0.6 * s, 0.1 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=SKY, width=6)


def _w_infantile(d, cx, cy, s):
    # of a baby, childish: a tiny figure with a ball
    figure(d, cx - 0.15 * s, cy + 0.35 * s, 0.5 * s, SKY)
    _smile(d, cx - 0.15 * s, cy + 0.35 * s, 0.5 * s)
    d.ellipse([cx + 0.45 * s, cy + 0.2 * s, cx + 1.05 * s, cy + 0.8 * s],
              fill=RED)
    d.line([(cx + 0.45 * s, cy + 0.5 * s), (cx + 1.05 * s, cy + 0.5 * s)],
           fill=WHITE, width=6)
    heart(d, cx - 0.85 * s, cy - 0.7 * s, 0.28 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_febrile(d, cx, cy, s):
    # of fever: a hot figure with flame and a red mark
    figure(d, cx - 0.15 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.15 * s, cy + 0.25 * s, 0.7 * s)
    flame(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s)
    _dot(d, cx - 0.15 * s, cy + 0.45 * s, 0.14 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_virile(d, cx, cy, s):
    # manly and strong: a figure lifting a barbell
    figure(d, cx, cy + 0.45 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.45 * s, 0.7 * s)
    _arms_up(d, cx, cy + 0.45 * s, 0.7 * s)
    _barbell(d, cx, cy - 0.65 * s, 0.8 * s, GOLD)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_servile(d, cx, cy, s):
    # slavish, cringing: a small figure bowing low before a big one
    figure(d, cx - 0.55 * s, cy + 0.35 * s, 0.75 * s, WHITE)
    figure(d, cx + 0.6 * s, cy + 0.05 * s, 0.5 * s, SKY)
    arrow_down(d, cx - 0.55 * s, cy - 0.7 * s, cy - 0.15 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_grade2_ism(d, cx, cy, s):
    """-ism thumbnail: a shared belief — a group under one bulb."""
    fig3(d, cx, cy + 0.3 * s, 0.7 * s)
    bulb(d, cx, cy - 0.75 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_grade2_ist(d, cx, cy, s):
    """-ist thumbnail: a person — a figure with a tool and a bulb."""
    figure(d, cx, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx, cy + 0.25 * s, 0.75 * s)
    pencil(d, cx + 0.85 * s, cy - 0.5 * s, 0.45 * s)
    bulb(d, cx - 0.9 * s, cy - 0.7 * s, 0.35 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _p_prefix_grade2_ology(d, cx, cy, s):
    """-ology thumbnail: a field of study — a book and a magnifier."""
    book(d, cx - 0.2 * s, cy + 0.1 * s, 0.8 * s)
    mag(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_grade2_ess(d, cx, cy, s):
    """-ess thumbnail: a woman — a figure with a crown."""
    figure(d, cx, cy + 0.35 * s, 0.75 * s, SKY)
    _smile(d, cx, cy + 0.35 * s, 0.75 * s)
    _crown(d, cx, cy - 0.5 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_grade2_th(d, cx, cy, s):
    """-th thumbnail: a state or measure — a ruler and a scale."""
    ruler(d, cx - 0.15 * s, cy - 0.4 * s, 0.7 * s)
    scale(d, cx, cy + 0.45 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_grade2_ile(d, cx, cy, s):
    """-ile thumbnail: able to — a figure climbing up, checked."""
    figure(d, cx - 0.2 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.3 * s, 0.7 * s)
    arrow_up(d, cx + 0.7 * s, cy + 0.5 * s, cy - 0.7 * s, GOLD, w=7)
    check(d, cx + 0.9 * s, cy - 0.8 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ registry
PICTOS = {
    'tourism': _w_tourism, 'realism': _w_realism,
    'optimism': _w_optimism, 'heroism': _w_heroism,
    'patriotism': _w_patriotism, 'capitalism': _w_capitalism,
    'socialism': _w_socialism, 'communism': _w_communism,
    'idealism': _w_idealism, 'pessimism': _w_pessimism,
    'journalism': _w_journalism, 'criticism': _w_criticism,
    'racism': _w_racism, 'sexism': _w_sexism,
    'egoism': _w_egoism, 'altruism': _w_altruism,
    'vegetarianism': _w_vegetarianism, 'veganism': _w_veganism,
    'terrorism': _w_terrorism, 'vandalism': _w_vandalism,
    'organism': _w_organism, 'mechanism': _w_mechanism,
    'artist': _w_artist, 'scientist': _w_scientist,
    'tourist': _w_tourist, 'dentist': _w_dentist,
    'pianist': _w_pianist, 'guitarist': _w_guitarist,
    'cyclist': _w_cyclist, 'journalist': _w_journalist,
    'novelist': _w_novelist, 'chemist': _w_chemist,
    'physicist': _w_physicist, 'biologist': _w_biologist,
    'psychologist': _w_psychologist, 'economist': _w_economist,
    'receptionist': _w_receptionist, 'typist': _w_typist,
    'florist': _w_florist, 'optometrist': _w_optometrist,
    'specialist': _w_specialist, 'optimist': _w_optimist,
    'pessimist': _w_pessimist, 'realist': _w_realist,
    'geology': _w_geology, 'ecology': _w_ecology,
    'psychology': _w_psychology, 'zoology': _w_zoology,
    'archaeology': _w_archaeology, 'meteorology': _w_meteorology,
    'sociology': _w_sociology, 'anthropology': _w_anthropology,
    'technology': _w_technology, 'mythology': _w_mythology,
    'pathology': _w_pathology, 'hydrology': _w_hydrology,
    'physiology': _w_physiology, 'pharmacology': _w_pharmacology,
    'criminology': _w_criminology, 'mineralogy': _w_mineralogy,
    'immunology': _w_immunology, 'entomology': _w_entomology,
    'ontology': _w_ontology, 'terminology': _w_terminology,
    'actress': _w_actress, 'waitress': _w_waitress,
    'princess': _w_princess, 'lioness': _w_lioness,
    'tigress': _w_tigress, 'duchess': _w_duchess,
    'empress': _w_empress, 'goddess': _w_goddess,
    'hostess': _w_hostess, 'poetess': _w_poetess,
    'heiress': _w_heiress, 'stewardess': _w_stewardess,
    'countess': _w_countess, 'baroness': _w_baroness,
    'abbess': _w_abbess, 'governess': _w_governess,
    'seamstress': _w_seamstress, 'huntress': _w_huntress,
    'authoress': _w_authoress, 'patroness': _w_patroness,
    'prophetess': _w_prophetess, 'priestess': _w_priestess,
    'strength': _w_strength, 'growth': _w_growth,
    'length': _w_length, 'width': _w_width,
    'depth': _w_depth, 'health': _w_health,
    'wealth': _w_wealth, 'truth': _w_truth,
    'youth': _w_youth, 'death': _w_death,
    'birth': _w_birth, 'breadth': _w_breadth,
    'stealth': _w_stealth, 'filth': _w_filth,
    'mirth': _w_mirth, 'sloth': _w_sloth,
    'dearth': _w_dearth,
    'fragile': _w_fragile, 'mobile': _w_mobile,
    'fertile': _w_fertile, 'agile': _w_agile,
    'hostile': _w_hostile, 'docile': _w_docile,
    'juvenile': _w_juvenile, 'senile': _w_senile,
    'ductile': _w_ductile, 'tactile': _w_tactile,
    'versatile': _w_versatile, 'volatile': _w_volatile,
    'futile': _w_futile, 'sterile': _w_sterile,
    'infantile': _w_infantile, 'febrile': _w_febrile,
    'virile': _w_virile, 'servile': _w_servile,
    'prefix-grade2-ism': _p_prefix_grade2_ism,
    'prefix-grade2-ist': _p_prefix_grade2_ist,
    'prefix-grade2-ology': _p_prefix_grade2_ology,
    'prefix-grade2-ess': _p_prefix_grade2_ess,
    'prefix-grade2-th': _p_prefix_grade2_th,
    'prefix-grade2-ile': _p_prefix_grade2_ile,
}
