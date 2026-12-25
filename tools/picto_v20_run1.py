#!/usr/bin/env python3
"""Pictograms for Pictorary — Batch 6 Run 6A: 準2級プラス接尾辞
-age / -arian / -ary / -dom / -ee / -eer (119 words + 6 thumbnails).

Style: same flat pictogram style as picto_v19_pre1_a (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
the star() helper is not imported; small gold dots / plus marks are
used as accents instead.

Meanings follow tools/batch6-run1-clean.json with
tools/batch6-run1-decisions.md applied (119 words: video 18 +
added 101; DROPS respected — not drawn).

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


def _chair(d, cx, cy, s, color=WHITE):
    """Simple chair outline (seat + back), for absentee."""
    d.rectangle([cx - 0.55 * s, cy - 0.1 * s, cx + 0.55 * s, cy + 0.15 * s],
                fill=color)
    d.rectangle([cx - 0.55 * s, cy - 0.9 * s, cx - 0.35 * s, cy - 0.1 * s],
                fill=color)
    d.line([(cx - 0.45 * s, cy + 0.15 * s), (cx - 0.45 * s, cy + 0.9 * s)],
           fill=color, width=7)
    d.line([(cx + 0.45 * s, cy + 0.15 * s), (cx + 0.45 * s, cy + 0.9 * s)],
           fill=color, width=7)


def _bird(d, cx, cy, s, color=SKY):
    """Simple bird: round body, wing, beak."""
    d.ellipse([cx - 0.5 * s, cy - 0.35 * s, cx + 0.5 * s, cy + 0.35 * s],
              fill=color)
    d.ellipse([cx - 0.25 * s, cy - 0.15 * s, cx + 0.25 * s, cy + 0.2 * s],
              fill=WHITE)
    d.polygon([(cx + 0.45 * s, cy - 0.1 * s), (cx + 0.85 * s, cy + 0.05 * s),
               (cx + 0.45 * s, cy + 0.2 * s)], fill=GOLD)
    _dot(d, cx + 0.2 * s, cy - 0.15 * s, 0.06 * s, NAVY)


def _rocket(d, cx, cy, s, color=WHITE):
    """Small rocket pointing up-right."""
    d.polygon([(cx - 0.35 * s, cy + 0.6 * s), (cx, cy - 0.9 * s),
               (cx + 0.35 * s, cy + 0.6 * s)], fill=color)
    d.polygon([(cx - 0.35 * s, cy + 0.6 * s), (cx - 0.7 * s, cy + 0.9 * s),
               (cx - 0.15 * s, cy + 0.6 * s)], fill=RED)
    d.polygon([(cx + 0.35 * s, cy + 0.6 * s), (cx + 0.7 * s, cy + 0.9 * s),
               (cx + 0.15 * s, cy + 0.6 * s)], fill=RED)
    d.ellipse([cx - 0.14 * s, cy - 0.35 * s, cx + 0.14 * s, cy - 0.07 * s],
              fill=SKY)


# ------------------------------------------------------------------ -age video
def _w_marriage(d, cx, cy, s):
    # two rings joined, a heart above
    ring(d, cx - 0.35 * s, cy + 0.15 * s, 0.55 * s, GOLD, 8)
    ring(d, cx + 0.35 * s, cy + 0.15 * s, 0.55 * s, WHITE, 8)
    heart(d, cx, cy - 0.6 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_baggage(d, cx, cy, s):
    # bags together: a big bag and a small one
    bag(d, cx - 0.3 * s, cy + 0.15 * s, 0.8 * s)
    bag(d, cx + 0.7 * s, cy + 0.45 * s, 0.45 * s, SKY)
    _dot(d, cx - 0.95 * s, cy - 0.8 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_orphanage(d, cx, cy, s):
    # a home for children: a house, a small figure, a heart
    house(d, cx - 0.25 * s, cy + 0.1 * s, 0.7 * s)
    figure(d, cx + 0.75 * s, cy + 0.4 * s, 0.45 * s, SKY)
    heart(d, cx + 0.75 * s, cy - 0.5 * s, 0.28 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_breakage(d, cx, cy, s):
    # broken: a box cracked open, fragments falling away
    box(d, cx - 0.15 * s, cy + 0.05 * s, 0.8 * s)
    d.line([(cx - 0.5 * s, cy - 0.7 * s), (cx - 0.1 * s, cy - 0.1 * s),
            (cx - 0.4 * s, cy + 0.4 * s), (cx + 0.1 * s, cy + 0.8 * s)],
           fill=RED, width=7, joint='curve')
    d.rectangle([cx + 0.8 * s, cy - 0.6 * s, cx + 1.05 * s, cy - 0.35 * s],
                fill=SKY)
    d.rectangle([cx + 0.85 * s, cy + 0.4 * s, cx + 1.1 * s, cy + 0.65 * s],
                fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_package(d, cx, cy, s):
    # a wrapped parcel: a box tied with a gold ribbon
    box(d, cx, cy + 0.05 * s, 0.8 * s)
    d.line([(cx, cy - 0.75 * s), (cx, cy + 0.85 * s)], fill=GOLD, width=8)
    d.line([(cx - 0.8 * s, cy + 0.05 * s), (cx + 0.8 * s, cy + 0.05 * s)],
           fill=GOLD, width=8)
    _dot(d, cx, cy - 0.75 * s, 0.14 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_carriage(d, cx, cy, s):
    # a horse-drawn coach: body, roof and two wheels
    d.rectangle([cx - 0.95 * s, cy - 0.45 * s, cx + 0.95 * s, cy + 0.35 * s],
                fill=WHITE)
    d.pieslice([cx - 0.95 * s, cy - 1.0 * s, cx + 0.95 * s, cy + 0.1 * s],
               180, 360, fill=SKY)
    wheel(d, cx - 0.55 * s, cy + 0.55 * s, 0.32 * s)
    wheel(d, cx + 0.55 * s, cy + 0.55 * s, 0.32 * s)
    _dot(d, cx, cy - 0.15 * s, 0.1 * s, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cottage(d, cx, cy, s):
    # a small house by a tree in the sun
    house(d, cx - 0.15 * s, cy + 0.2 * s, 0.7 * s)
    tree(d, cx + 0.8 * s, cy + 0.25 * s, 0.45 * s)
    sun(d, cx - 0.9 * s, cy - 0.7 * s, 0.28 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_village(d, cx, cy, s):
    # a cluster of small houses
    house(d, cx - 0.65 * s, cy + 0.25 * s, 0.45 * s)
    house(d, cx + 0.15 * s, cy + 0.05 * s, 0.55 * s, SKY)
    house(d, cx + 0.85 * s, cy + 0.35 * s, 0.4 * s)
    tree(d, cx - 0.95 * s, cy - 0.55 * s, 0.3 * s)
    sun(d, cx + 0.85 * s, cy - 0.8 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_voyage(d, cx, cy, s):
    # a long sea journey: a ship on the waves
    ship(d, cx, cy - 0.15 * s, 0.85 * s)
    waves(d, cx, cy + 0.75 * s, 0.8 * s, SKY, n=3, w=6)
    sun(d, cx - 0.95 * s, cy - 0.8 * s, 0.25 * s)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_passage(d, cx, cy, s):
    # a way through: a doorway with an arrow passing along it
    d.rectangle([cx - 1.0 * s, cy - 0.85 * s, cx + 1.0 * s, cy + 0.85 * s],
                outline=WHITE, width=9)
    d.rectangle([cx - 0.55 * s, cy - 0.85 * s, cx + 0.55 * s, cy + 0.85 * s],
                outline=GOLD, width=7)
    arrow_right(d, cx - 0.85 * s, cx + 0.85 * s, cy, GOLD, w=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_storage(d, cx, cy, s):
    # kept away in boxes: stacked boxes with a key
    box(d, cx - 0.45 * s, cy + 0.4 * s, 0.55 * s)
    box(d, cx + 0.5 * s, cy + 0.4 * s, 0.5 * s, SKY)
    box(d, cx, cy - 0.5 * s, 0.5 * s, GOLD)
    key(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_drainage(d, cx, cy, s):
    # water led away: a pipe with drops falling down
    d.rectangle([cx - 1.05 * s, cy - 0.55 * s, cx + 1.05 * s, cy - 0.05 * s],
                fill=WHITE)
    d.rectangle([cx + 0.55 * s, cy - 0.05 * s, cx + 0.85 * s, cy + 0.85 * s],
                fill=SKY)
    drop(d, cx + 0.7 * s, cy + 0.55 * s, 0.25 * s, SKY)
    arrow_down(d, cx - 0.6 * s, cy + 0.05 * s, cy + 0.85 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_leakage(d, cx, cy, s):
    # water escaping: a cracked pipe with a drop getting out
    d.rectangle([cx - 1.05 * s, cy - 0.5 * s, cx + 1.05 * s, cy],
                fill=WHITE)
    d.line([(cx - 0.2 * s, cy - 0.5 * s), (cx + 0.1 * s, cy),
            (cx - 0.1 * s, cy + 0.4 * s)], fill=RED, width=7,
           joint='curve')
    drop(d, cx, cy + 0.55 * s, 0.3 * s, SKY)
    drop(d, cx + 0.5 * s, cy + 0.75 * s, 0.2 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_bandage(d, cx, cy, s):
    # a strip that covers a wound: a bandage with a red plus
    d.rectangle([cx - 1.05 * s, cy - 0.3 * s, cx + 1.05 * s, cy + 0.3 * s],
                fill=WHITE)
    d.rectangle([cx - 1.05 * s, cy - 0.3 * s, cx - 0.75 * s, cy + 0.3 * s],
                fill=SKY)
    d.rectangle([cx + 0.75 * s, cy - 0.3 * s, cx + 1.05 * s, cy + 0.3 * s],
                fill=SKY)
    _plus(d, cx, cy, 0.3 * s, RED, w=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_foliage(d, cx, cy, s):
    # a mass of leaves: a tree ringed by leaf shapes
    tree(d, cx, cy + 0.25 * s, 0.7 * s)
    d.ellipse([cx - 1.0 * s, cy - 0.7 * s, cx - 0.5 * s, cy - 0.2 * s],
              fill=GREEN)
    d.ellipse([cx + 0.5 * s, cy - 0.7 * s, cx + 1.0 * s, cy - 0.2 * s],
              fill=SKY)
    sprout(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_plumage(d, cx, cy, s):
    # a bird's coat of feathers: a big feather + a bird
    d.ellipse([cx - 0.55 * s, cy - 0.95 * s, cx + 0.25 * s, cy + 0.75 * s],
              fill=SKY)
    d.ellipse([cx - 0.3 * s, cy - 0.7 * s, cx + 0.5 * s, cy + 0.5 * s],
              fill=WHITE)
    d.line([(cx - 0.15 * s, cy - 0.95 * s), (cx + 0.1 * s, cy + 0.75 * s)],
           fill=GOLD, width=6)
    _bird(d, cx + 0.7 * s, cy + 0.5 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_mileage(d, cx, cy, s):
    # how far a car has run: a car on a road with a number
    road_h(d, cx, cy + 0.55 * s, 0.9 * s)
    car(d, cx - 0.15 * s, cy - 0.25 * s, 0.7 * s)
    txt(d, cx + 0.85 * s, cy - 0.7 * s, '100', 44)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_voltage(d, cx, cy, s):
    # electric pressure: a bolt on a wire, marked V
    d.line([(cx - 1.05 * s, cy - 0.85 * s), (cx + 1.05 * s, cy - 0.85 * s)],
           fill=WHITE, width=8)
    _bolt(d, cx - 0.2 * s, cy + 0.1 * s, 0.7 * s, GOLD)
    txt(d, cx + 0.85 * s, cy - 0.5 * s, 'V', 64)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, RED)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_shortage(d, cx, cy, s):
    # not enough: an empty box, crossed out, running low
    d.rectangle([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
                outline=WHITE, width=9)
    redx(d, cx, cy, 0.55 * s, RED, 11)
    arrow_down(d, cx + 0.95 * s, cy - 0.7 * s, cy + 0.7 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_coverage(d, cx, cy, s):
    # news reaching everywhere: a TV + the globe
    tv(d, cx - 0.2 * s, cy + 0.15 * s, 0.8 * s)
    globe(d, cx + 0.8 * s, cy - 0.6 * s, 0.35 * s, SKY)
    waves(d, cx - 0.2 * s, cy - 0.85 * s, 0.5 * s, GOLD, n=2, w=5)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, RED)

# ------------------------------------------------------------------ -arian video
def _w_vegetarian(d, cx, cy, s):
    # one who eats plants, not meat: a sprout + a figure + a check
    sprout(d, cx - 0.45 * s, cy - 0.2 * s, 0.75 * s)
    figure(d, cx + 0.6 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _smile(d, cx + 0.6 * s, cy + 0.3 * s, 0.6 * s)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_humanitarian(d, cx, cy, s):
    # one who helps people: a figure, a heart and the globe
    figure(d, cx, cy + 0.35 * s, 0.65 * s, WHITE)
    _smile(d, cx, cy + 0.35 * s, 0.65 * s)
    heart(d, cx, cy - 0.5 * s, 0.4 * s, RED)
    globe(d, cx + 0.85 * s, cy - 0.6 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_librarian(d, cx, cy, s):
    # the keeper of the library: a figure with books
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s)
    book(d, cx + 0.55 * s, cy - 0.15 * s, 0.6 * s)
    book(d, cx + 0.55 * s, cy + 0.55 * s, 0.45 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_authoritarian(d, cx, cy, s):
    # rule by one strong hand: a crowned figure pressing down
    figure(d, cx - 0.2 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _crown(d, cx - 0.2 * s, cy - 0.55 * s, 0.45 * s)
    figure(d, cx + 0.75 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _frown(d, cx + 0.75 * s, cy + 0.55 * s, 0.4 * s)
    arrow_down(d, cx + 0.75 * s, cy - 0.5 * s, cy + 0.05 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_egalitarian(d, cx, cy, s):
    # all equal: a balanced scale with two figures
    scale(d, cx, cy - 0.1 * s, 0.85 * s)
    figure(d, cx - 0.55 * s, cy + 0.75 * s, 0.35 * s, WHITE)
    figure(d, cx + 0.55 * s, cy + 0.75 * s, 0.35 * s, SKY)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, GOLD)


def _w_utilitarian(d, cx, cy, s):
    # what is useful matters: a gear that works + a check
    gear(d, cx - 0.15 * s, cy + 0.05 * s, 0.75 * s, WHITE)
    check(d, cx + 0.85 * s, cy - 0.7 * s, 0.32 * s)
    coin(d, cx + 0.8 * s, cy + 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_disciplinarian(d, cx, cy, s):
    # strict about rules: a figure with a ruler and a clock
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    ruler(d, cx + 0.65 * s, cy - 0.3 * s, 0.5 * s)
    clock(d, cx + 0.65 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_parliamentarian(d, cx, cy, s):
    # a person of parliament: the assembly hall + a figure
    buildings(d, cx - 0.35 * s, cy + 0.35 * s, 0.55 * s)
    figure(d, cx + 0.75 * s, cy + 0.3 * s, 0.55 * s, SKY)
    flag(d, cx - 0.85 * s, cy - 0.55 * s, 0.35 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_sectarian(d, cx, cy, s):
    # divided by party or sect: two figures split by a wall
    figure(d, cx - 0.65 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    figure(d, cx + 0.65 * s, cy + 0.2 * s, 0.6 * s, SKY)
    d.rectangle([cx - 0.06 * s, cy - 0.9 * s, cx + 0.06 * s, cy + 0.9 * s],
                fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_libertarian(d, cx, cy, s):
    # freedom above all: a figure with arms up, free of the lock
    figure(d, cx, cy + 0.3 * s, 0.7 * s, WHITE)
    _arms_up(d, cx, cy + 0.3 * s, 0.7 * s)
    _smile(d, cx, cy + 0.3 * s, 0.7 * s)
    lock(d, cx + 0.85 * s, cy - 0.55 * s, 0.35 * s)
    redx(d, cx + 0.85 * s, cy - 0.55 * s, 0.25 * s, RED, 9)
    sun(d, cx - 0.9 * s, cy - 0.7 * s, 0.25 * s)


def _w_egalitarianism(d, cx, cy, s):
    # the belief that all are equal: a scale ringed in gold
    scale(d, cx, cy + 0.05 * s, 0.8 * s)
    ring(d, cx, cy + 0.05 * s, 1.0 * s, GOLD, 6)
    globe(d, cx, cy - 0.75 * s, 0.28 * s, SKY)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_totalitarian(d, cx, cy, s):
    # total control by one power: one big eye over a small figure
    eye(d, cx, cy - 0.55 * s, 0.65 * s, WHITE)
    figure(d, cx - 0.35 * s, cy + 0.45 * s, 0.55 * s, SKY)
    _frown(d, cx - 0.35 * s, cy + 0.45 * s, 0.55 * s)
    _crown(d, cx + 0.7 * s, cy + 0.35 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_sanitarian(d, cx, cy, s):
    # a public-health expert: a figure, a cross and clean water
    figure(d, cx - 0.15 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.25 * s, 0.7 * s)
    _plus(d, cx + 0.8 * s, cy - 0.55 * s, 0.3 * s, RED, w=8)
    drop(d, cx - 0.85 * s, cy - 0.5 * s, 0.28 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_agrarian(d, cx, cy, s):
    # of farming and fields: a tree, a sprout and the sun
    tree(d, cx - 0.5 * s, cy + 0.2 * s, 0.6 * s)
    sprout(d, cx + 0.55 * s, cy + 0.3 * s, 0.55 * s)
    sun(d, cx + 0.85 * s, cy - 0.7 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_unitarian(d, cx, cy, s):
    # one God, one belief: one sun over one figure, marked 1
    sun(d, cx, cy - 0.55 * s, 0.5 * s)
    figure(d, cx, cy + 0.45 * s, 0.6 * s, WHITE)
    txt(d, cx + 0.9 * s, cy - 0.6 * s, '1', 56)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_latitudinarian(d, cx, cy, s):
    # wide and tolerant: a figure with open arms and the globe
    figure(d, cx, cy + 0.25 * s, 0.7 * s, WHITE)
    _arms_up(d, cx, cy + 0.25 * s, 0.7 * s)
    _smile(d, cx, cy + 0.25 * s, 0.7 * s)
    globe(d, cx + 0.85 * s, cy - 0.6 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_predestinarian(d, cx, cy, s):
    # all is decided in advance: fate arrows down to a figure
    figure(d, cx, cy + 0.35 * s, 0.7 * s, WHITE)
    arrow_down(d, cx - 0.55 * s, cy - 0.9 * s, cy - 0.15 * s, GOLD, w=7)
    arrow_down(d, cx + 0.55 * s, cy - 0.9 * s, cy - 0.15 * s, SKY, w=7)
    book(d, cx + 0.9 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, RED)


# ------------------------------------------------------------------ -ary video
def _w_library(d, cx, cy, s):
    # a house of books: a building with books in front
    buildings(d, cx - 0.2 * s, cy + 0.1 * s, 0.6 * s)
    book(d, cx + 0.65 * s, cy - 0.45 * s, 0.5 * s)
    book(d, cx + 0.65 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dictionary(d, cx, cy, s):
    # the word book: a big book under a magnifier
    book(d, cx - 0.15 * s, cy + 0.05 * s, 0.85 * s)
    mag(d, cx + 0.75 * s, cy - 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_diary(d, cx, cy, s):
    # a private daily book: a book locked with a key
    book(d, cx - 0.15 * s, cy + 0.05 * s, 0.8 * s)
    key(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s)
    heart(d, cx + 0.8 * s, cy + 0.6 * s, 0.28 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_secretary(d, cx, cy, s):
    # the one who keeps the office running: figure + phone + papers
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s)
    phone(d, cx + 0.6 * s, cy - 0.35 * s, 0.55 * s)
    doc(d, cx + 0.6 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_boundary(d, cx, cy, s):
    # the line where one side ends: two posts and a fence line
    d.rectangle([cx - 1.0 * s, cy - 0.85 * s, cx - 0.8 * s, cy + 0.85 * s],
                fill=WHITE)
    d.rectangle([cx + 0.8 * s, cy - 0.85 * s, cx + 1.0 * s, cy + 0.85 * s],
                fill=SKY)
    d.line([(cx - 0.8 * s, cy), (cx + 0.8 * s, cy)], fill=GOLD, width=8)
    flag(d, cx, cy - 0.55 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_summary(d, cx, cy, s):
    # the short version: a document shrunk to a few lines + a check
    doc(d, cx - 0.2 * s, cy - 0.05 * s, 0.8 * s)
    for dy in (-0.4, -0.1, 0.2):
        d.line([(cx - 0.55 * s, cy + dy * s), (cx + 0.05 * s, cy + dy * s)],
               fill=NAVY, width=5)
    check(d, cx + 0.8 * s, cy - 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_anniversary(d, cx, cy, s):
    # a day remembered every year: a calendar + a heart
    calendar(d, cx - 0.15 * s, cy + 0.05 * s, 0.85 * s)
    heart(d, cx + 0.8 * s, cy - 0.6 * s, 0.32 * s, RED)
    ring(d, cx + 0.8 * s, cy + 0.6 * s, 0.3 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_sanctuary(d, cx, cy, s):
    # a safe holy place: a house guarded by a shield
    house(d, cx - 0.15 * s, cy + 0.2 * s, 0.6 * s)
    shield(d, cx + 0.75 * s, cy - 0.5 * s, 0.4 * s, SKY)
    tree(d, cx - 0.85 * s, cy + 0.35 * s, 0.35 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aviary(d, cx, cy, s):
    # a big house for birds: a cage with a bird inside
    d.rectangle([cx - 0.9 * s, cy - 0.85 * s, cx + 0.9 * s, cy + 0.85 * s],
                outline=WHITE, width=8)
    for x in (-0.45, 0.0, 0.45):
        d.line([(cx + x * s, cy - 0.85 * s), (cx + x * s, cy + 0.85 * s)],
               fill=WHITE, width=5)
    _bird(d, cx, cy + 0.1 * s, 0.4 * s)
    sun(d, cx - 0.95 * s, cy - 0.8 * s, 0.22 * s)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_granary(d, cx, cy, s):
    # where grain is stored: a storehouse + a sprout + a box
    house(d, cx - 0.15 * s, cy + 0.15 * s, 0.65 * s)
    sprout(d, cx + 0.8 * s, cy - 0.45 * s, 0.4 * s)
    box(d, cx - 0.85 * s, cy + 0.55 * s, 0.35 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_glossary(d, cx, cy, s):
    # a list of words with meanings: a book + a word list
    book(d, cx - 0.3 * s, cy + 0.05 * s, 0.7 * s)
    doc(d, cx + 0.65 * s, cy - 0.15 * s, 0.5 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_vocabulary(d, cx, cy, s):
    # the words you know: speech + a book of words
    speech(d, cx - 0.2 * s, cy - 0.25 * s, 0.8 * s)
    book(d, cx + 0.6 * s, cy + 0.55 * s, 0.45 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_ordinary(d, cx, cy, s):
    # everyday and normal: a figure, a house and the sun
    figure(d, cx - 0.3 * s, cy + 0.3 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.3 * s, 0.65 * s)
    house(d, cx + 0.75 * s, cy + 0.35 * s, 0.4 * s)
    sun(d, cx - 0.9 * s, cy - 0.7 * s, 0.28 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_primary(d, cx, cy, s):
    # first and main: a big 1 ringed in gold
    txt(d, cx, cy - 0.05 * s, '1', 200)
    ring(d, cx, cy - 0.05 * s, 0.95 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, RED)


def _w_secondary(d, cx, cy, s):
    # second in line: a big 2 with a smaller 1 ahead of it
    txt(d, cx + 0.2 * s, cy - 0.05 * s, '2', 200)
    txt(d, cx - 0.9 * s, cy - 0.6 * s, '1', 56, WHITE)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_temporary(d, cx, cy, s):
    # only for a short time: a clock with time running on
    clock(d, cx - 0.15 * s, cy - 0.1 * s, 0.7 * s)
    arrow_right(d, cx - 0.9 * s, cx + 0.9 * s, cy + 0.8 * s, GOLD, w=7)
    calendar(d, cx + 0.8 * s, cy - 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_voluntary(d, cx, cy, s):
    # done freely, by choice: a figure offering a heart
    figure(d, cx, cy + 0.3 * s, 0.7 * s, WHITE)
    _arms_up(d, cx, cy + 0.3 * s, 0.7 * s)
    _smile(d, cx, cy + 0.3 * s, 0.7 * s)
    heart(d, cx, cy - 0.6 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_military(d, cx, cy, s):
    # of soldiers and war: a figure, a flag and a shield
    figure(d, cx - 0.2 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    flag(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s, GOLD)
    shield(d, cx - 0.85 * s, cy - 0.4 * s, 0.35 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, RED)


def _w_solitary(d, cx, cy, s):
    # all alone: one figure under the moon
    figure(d, cx, cy + 0.25 * s, 0.7 * s, WHITE)
    _frown(d, cx, cy + 0.25 * s, 0.7 * s)
    moon(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_stationary(d, cx, cy, s):
    # not moving at all: an arrow of movement crossed out
    arrow_right(d, cx - 1.0 * s, cx + 1.0 * s, cy, SKY, w=8)
    redx(d, cx, cy, 0.55 * s, RED, 11)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_culinary(d, cx, cy, s):
    # of cooking: a pot over a flame
    cup(d, cx - 0.15 * s, cy + 0.1 * s, 0.8 * s)
    flame(d, cx + 0.75 * s, cy - 0.55 * s, 0.35 * s)
    sprout(d, cx - 0.85 * s, cy - 0.5 * s, 0.35 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ -dom video
def _w_kingdom(d, cx, cy, s):
    # the land a king rules: a crown over the castle town
    _crown(d, cx, cy - 0.45 * s, 0.7 * s)
    buildings(d, cx - 0.2 * s, cy + 0.5 * s, 0.5 * s)
    flag(d, cx + 0.9 * s, cy - 0.6 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_freedom(d, cx, cy, s):
    # free at last: a figure with arms up under the sun
    figure(d, cx, cy + 0.3 * s, 0.7 * s, WHITE)
    _arms_up(d, cx, cy + 0.3 * s, 0.7 * s)
    _smile(d, cx, cy + 0.3 * s, 0.7 * s)
    sun(d, cx - 0.9 * s, cy - 0.7 * s, 0.28 * s)
    _bird(d, cx + 0.85 * s, cy - 0.55 * s, 0.3 * s)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_wisdom(d, cx, cy, s):
    # deep knowledge: a bright idea over a book
    bulb(d, cx, cy - 0.45 * s, 0.55 * s)
    book(d, cx, cy + 0.5 * s, 0.6 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_boredom(d, cx, cy, s):
    # nothing to do: a drooping figure watching a slow clock
    figure(d, cx - 0.2 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.2 * s, cy + 0.25 * s, 0.7 * s)
    clock(d, cx + 0.8 * s, cy - 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_stardom(d, cx, cy, s):
    # the place of a star: a figure in the spotlight + a trophy
    figure(d, cx - 0.3 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _arms_up(d, cx - 0.3 * s, cy + 0.3 * s, 0.7 * s)
    trophy(d, cx + 0.75 * s, cy - 0.4 * s, 0.5 * s)
    sun(d, cx - 0.9 * s, cy - 0.7 * s, 0.28 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, RED)


def _w_fandom(d, cx, cy, s):
    # the world of fans: a crowd with a heart above
    fig3(d, cx, cy + 0.25 * s, 0.8 * s)
    heart(d, cx, cy - 0.65 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_dukedom(d, cx, cy, s):
    # a duke's land and rank: a crown over a house and a flag
    _crown(d, cx, cy - 0.5 * s, 0.55 * s)
    house(d, cx - 0.15 * s, cy + 0.4 * s, 0.6 * s)
    flag(d, cx + 0.85 * s, cy - 0.5 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_earldom(d, cx, cy, s):
    # an earl's land and rank: a crown over the town
    _crown(d, cx, cy - 0.55 * s, 0.5 * s)
    buildings(d, cx, cy + 0.35 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_chiefdom(d, cx, cy, s):
    # a chief's land: a crowned chief with a flag
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _crown(d, cx - 0.15 * s, cy - 0.55 * s, 0.4 * s)
    flag(d, cx + 0.85 * s, cy - 0.5 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_fiefdom(d, cx, cy, s):
    # a lord's own patch of land: a house, a tree, a fence
    house(d, cx - 0.15 * s, cy + 0.2 * s, 0.6 * s)
    tree(d, cx + 0.8 * s, cy + 0.3 * s, 0.4 * s)
    d.line([(cx - 1.05 * s, cy + 0.85 * s), (cx + 1.05 * s, cy + 0.85 * s)],
           fill=GOLD, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_officialdom(d, cx, cy, s):
    # the world of officials: the government building + papers
    buildings(d, cx - 0.25 * s, cy + 0.25 * s, 0.6 * s)
    doc(d, cx + 0.75 * s, cy - 0.4 * s, 0.45 * s, SKY)
    figure(d, cx + 0.75 * s, cy + 0.55 * s, 0.4 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_martyrdom(d, cx, cy, s):
    # dying for a belief: a figure, a cross and a flame
    figure(d, cx - 0.15 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _plus(d, cx + 0.8 * s, cy - 0.55 * s, 0.3 * s, RED, w=8)
    flame(d, cx - 0.85 * s, cy - 0.5 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_serfdom(d, cx, cy, s):
    # the life of a serf: a figure working the field, locked in
    figure(d, cx - 0.2 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    sprout(d, cx + 0.75 * s, cy + 0.3 * s, 0.45 * s)
    lock(d, cx + 0.8 * s, cy - 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_thralldom(d, cx, cy, s):
    # held in bondage: a figure with a lock and a red ring
    figure(d, cx - 0.15 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.15 * s, cy + 0.2 * s, 0.7 * s)
    lock(d, cx + 0.8 * s, cy - 0.5 * s, 0.35 * s)
    ring(d, cx - 0.85 * s, cy - 0.5 * s, 0.25 * s, RED, 6)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_christendom(d, cx, cy, s):
    # the Christian world: the globe with a cross above
    # (no buildings: at 0.3*s they read as letter fragments "E E F"
    # at thumbnail size — eye check 2026-12-25)
    globe(d, cx, cy + 0.15 * s, 0.65 * s, SKY)
    _plus(d, cx, cy - 0.75 * s, 0.3 * s, GOLD, w=8)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_heathendom(d, cx, cy, s):
    # the non-Christian world: the globe under the moon
    globe(d, cx, cy + 0.15 * s, 0.65 * s, SKY)
    moon(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    tree(d, cx - 0.9 * s, cy - 0.5 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_popedom(d, cx, cy, s):
    # the pope's land and office: a crown, a cross, a building
    _crown(d, cx, cy - 0.5 * s, 0.55 * s)
    _plus(d, cx + 0.85 * s, cy - 0.6 * s, 0.25 * s, RED, w=8)
    buildings(d, cx, cy + 0.4 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_rebeldom(d, cx, cy, s):
    # a state of rebellion: a figure raising a red flag
    figure(d, cx - 0.2 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    flag(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s, RED)
    flame(d, cx - 0.85 * s, cy - 0.5 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_princedom(d, cx, cy, s):
    # a prince's land and rank: a small crown over a house
    _crown(d, cx, cy - 0.55 * s, 0.5 * s)
    house(d, cx, cy + 0.35 * s, 0.65 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)

# ------------------------------------------------------------------ -ee video
def _w_employee(d, cx, cy, s):
    # one who is employed: a figure with work papers
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s)
    doc(d, cx + 0.65 * s, cy - 0.2 * s, 0.5 * s, SKY)
    check(d, cx + 0.65 * s, cy - 0.75 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_interviewee(d, cx, cy, s):
    # one who is interviewed: a figure answering a question
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    speech(d, cx + 0.75 * s, cy - 0.5 * s, 0.45 * s)
    _dot(d, cx + 0.75 * s, cy - 0.5 * s, 0.1 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_refugee(d, cx, cy, s):
    # one forced to flee: a figure with a bag, leaving home
    figure(d, cx - 0.1 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _frown(d, cx - 0.1 * s, cy + 0.25 * s, 0.65 * s)
    bag(d, cx + 0.75 * s, cy + 0.5 * s, 0.4 * s)
    house(d, cx - 0.85 * s, cy - 0.55 * s, 0.35 * s, SKY)
    arrow_right(d, cx - 0.5 * s, cx + 0.5 * s, cy - 0.8 * s, GOLD, w=7)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, RED)


def _w_trainee(d, cx, cy, s):
    # one being trained: a figure learning with book and gear
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    book(d, cx + 0.65 * s, cy - 0.35 * s, 0.5 * s)
    gear(d, cx + 0.65 * s, cy + 0.55 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_nominee(d, cx, cy, s):
    # one named for a prize: a figure by a ballot box
    figure(d, cx - 0.3 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.2 * s, 0.7 * s)
    box(d, cx + 0.75 * s, cy + 0.4 * s, 0.4 * s, GOLD)
    check(d, cx + 0.75 * s, cy - 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_attendee(d, cx, cy, s):
    # one who attends: a figure present, checked in
    figure(d, cx - 0.15 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.2 * s, 0.7 * s)
    check(d, cx + 0.8 * s, cy - 0.6 * s, 0.32 * s)
    clipboard(d, cx - 0.85 * s, cy - 0.4 * s, 0.35 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_examinee(d, cx, cy, s):
    # one taking an exam: a figure with a test paper and pencil
    figure(d, cx - 0.5 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    doc(d, cx + 0.6 * s, cy - 0.2 * s, 0.55 * s)
    pencil(d, cx + 0.6 * s, cy + 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_absentee(d, cx, cy, s):
    # one who is absent: an empty chair, crossed out
    _chair(d, cx - 0.15 * s, cy + 0.05 * s, 0.8 * s)
    redx(d, cx - 0.15 * s, cy + 0.05 * s, 0.55 * s, RED, 11)
    _dot(d, cx + 0.9 * s, cy - 0.8 * s, 0.09 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_addressee(d, cx, cy, s):
    # one a letter is addressed to: a figure receiving a letter
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s)
    envelope(d, cx + 0.65 * s, cy - 0.2 * s, 0.55 * s)
    arrow_right(d, cx + 0.1 * s, cx + 0.45 * s, cy - 0.75 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_payee(d, cx, cy, s):
    # one money is paid to: a figure with coins coming in
    figure(d, cx, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.25 * s, 0.7 * s)
    coin(d, cx + 0.85 * s, cy - 0.6 * s, 0.35 * s)
    coin(d, cx - 0.85 * s, cy - 0.6 * s, 0.3 * s, SKY)
    arrow_down(d, cx + 0.85 * s, cy - 0.85 * s, cy - 0.2 * s, GOLD, w=6)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_trustee(d, cx, cy, s):
    # one trusted with care: a figure with papers and a key
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    doc(d, cx + 0.65 * s, cy - 0.3 * s, 0.5 * s, SKY)
    key(d, cx + 0.65 * s, cy + 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_detainee(d, cx, cy, s):
    # one held in custody: a figure behind bars
    figure(d, cx, cy + 0.2 * s, 0.7 * s, WHITE)
    _frown(d, cx, cy + 0.2 * s, 0.7 * s)
    for x in (-0.9, -0.45, 0.45, 0.9):
        d.line([(cx + x * s, cy - 0.9 * s), (cx + x * s, cy + 0.9 * s)],
               fill=RED, width=7)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, GOLD)


def _w_evacuee(d, cx, cy, s):
    # one moved to safety: a figure with a bag, hurrying away
    figure(d, cx - 0.1 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    bag(d, cx - 0.85 * s, cy + 0.5 * s, 0.4 * s)
    arrow_right(d, cx - 0.3 * s, cx + 1.1 * s, cy - 0.8 * s, GOLD, w=7)
    house(d, cx + 0.85 * s, cy - 0.55 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_retiree(d, cx, cy, s):
    # one who has stopped working: a figure at ease in the sun
    figure(d, cx - 0.15 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.25 * s, 0.65 * s)
    clock(d, cx + 0.8 * s, cy - 0.55 * s, 0.35 * s)
    sun(d, cx - 0.9 * s, cy - 0.7 * s, 0.28 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_appointee(d, cx, cy, s):
    # one appointed to a post: a figure with an appointment paper
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s)
    doc(d, cx + 0.65 * s, cy - 0.2 * s, 0.55 * s)
    check(d, cx + 0.65 * s, cy - 0.75 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_awardee(d, cx, cy, s):
    # one given an award: a figure holding up a trophy
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s)
    trophy(d, cx + 0.7 * s, cy - 0.3 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, RED)


def _w_devotee(d, cx, cy, s):
    # one devoted to a cause: a figure with a big heart
    figure(d, cx, cy + 0.35 * s, 0.65 * s, WHITE)
    _smile(d, cx, cy + 0.35 * s, 0.65 * s)
    heart(d, cx, cy - 0.5 * s, 0.45 * s, RED)
    ring(d, cx, cy - 0.5 * s, 0.65 * s, GOLD, 6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_divorcee(d, cx, cy, s):
    # one whose marriage has ended: two figures apart, a broken ring
    figure(d, cx - 0.7 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    _frown(d, cx - 0.7 * s, cy + 0.2 * s, 0.6 * s)
    figure(d, cx + 0.7 * s, cy + 0.2 * s, 0.6 * s, SKY)
    _frown(d, cx + 0.7 * s, cy + 0.2 * s, 0.6 * s)
    ring(d, cx, cy - 0.6 * s, 0.35 * s, GOLD, 7)
    redx(d, cx, cy - 0.6 * s, 0.25 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_escapee(d, cx, cy, s):
    # one who has escaped: a figure out of the box, running on
    box(d, cx - 0.7 * s, cy + 0.15 * s, 0.5 * s)
    figure(d, cx + 0.5 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    arrow_right(d, cx - 0.3 * s, cx + 0.3 * s, cy - 0.7 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_honoree(d, cx, cy, s):
    # one honoured in public: a figure with a medal
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.3 * s, 0.65 * s)
    ring(d, cx + 0.8 * s, cy - 0.5 * s, 0.3 * s, GOLD, 7)
    _dot(d, cx + 0.8 * s, cy - 0.5 * s, 0.1 * s, RED)
    trophy(d, cx + 0.8 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_inductee(d, cx, cy, s):
    # one newly taken in: a figure stepping through a door
    d.rectangle([cx + 0.35 * s, cy - 0.85 * s, cx + 1.0 * s, cy + 0.85 * s],
                outline=GOLD, width=8)
    figure(d, cx - 0.3 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.2 * s, 0.7 * s)
    check(d, cx - 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_licensee(d, cx, cy, s):
    # one holding a licence: a figure with a licence card
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s)
    doc(d, cx + 0.65 * s, cy - 0.2 * s, 0.55 * s, GOLD)
    check(d, cx + 0.65 * s, cy - 0.75 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_mentee(d, cx, cy, s):
    # one guided by a mentor: a small figure learning from a big one
    figure(d, cx + 0.55 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    _smile(d, cx + 0.55 * s, cy + 0.1 * s, 0.75 * s)
    figure(d, cx - 0.6 * s, cy + 0.35 * s, 0.5 * s, SKY)
    arrow_right(d, cx - 0.35 * s, cx + 0.25 * s, cy - 0.75 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ -eer video
def _w_volunteer(d, cx, cy, s):
    # one who gives time freely: a figure offering a heart
    figure(d, cx, cy + 0.3 * s, 0.7 * s, WHITE)
    _arms_up(d, cx, cy + 0.3 * s, 0.7 * s)
    _smile(d, cx, cy + 0.3 * s, 0.7 * s)
    heart(d, cx, cy - 0.6 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_engineer(d, cx, cy, s):
    # one who builds machines: a figure with a gear and a ruler
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    gear(d, cx + 0.65 * s, cy - 0.35 * s, 0.5 * s)
    ruler(d, cx + 0.65 * s, cy + 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pioneer(d, cx, cy, s):
    # the first to go ahead: a figure planting a flag
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.7 * s)
    flag(d, cx + 0.75 * s, cy - 0.5 * s, 0.45 * s, GOLD)
    sun(d, cx - 0.9 * s, cy - 0.7 * s, 0.28 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, RED)


def _w_mountaineer(d, cx, cy, s):
    # one who climbs mountains: a figure on a peak with a flag
    d.polygon([(cx - 1.05 * s, cy + 0.85 * s), (cx, cy - 0.85 * s),
               (cx + 1.05 * s, cy + 0.85 * s)], fill=WHITE)
    d.polygon([(cx - 0.55 * s, cy + 0.35 * s), (cx, cy - 0.85 * s),
               (cx + 0.55 * s, cy + 0.35 * s)], fill=SKY)
    figure(d, cx, cy - 0.35 * s, 0.45 * s, WHITE)
    flag(d, cx + 0.15 * s, cy - 0.75 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_auctioneer(d, cx, cy, s):
    # one who runs the auction: a figure calling out with a coin
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    megaphone(d, cx + 0.65 * s, cy - 0.4 * s, 0.5 * s)
    coin(d, cx + 0.65 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_musketeer(d, cx, cy, s):
    # a soldier with a musket: a figure in a plumed hat
    figure(d, cx, cy + 0.3 * s, 0.7 * s, WHITE)
    d.polygon([(cx - 0.5 * s, cy - 0.6 * s), (cx + 0.5 * s, cy - 0.6 * s),
               (cx, cy - 1.0 * s)], fill=GOLD)
    d.line([(cx + 0.6 * s, cy - 0.5 * s), (cx + 1.05 * s, cy + 0.3 * s)],
           fill=SKY, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_charioteer(d, cx, cy, s):
    # the driver of a war chariot: a figure holding the reins
    figure(d, cx - 0.2 * s, cy + 0.1 * s, 0.65 * s, WHITE)
    wheel(d, cx + 0.8 * s, cy + 0.5 * s, 0.4 * s)
    d.line([(cx + 0.2 * s, cy - 0.1 * s), (cx + 0.85 * s, cy - 0.7 * s)],
           fill=GOLD, width=6)
    d.line([(cx + 0.2 * s, cy + 0.2 * s), (cx + 0.85 * s, cy - 0.3 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_puppeteer(d, cx, cy, s):
    # one who works the puppets: a figure pulling strings
    figure(d, cx - 0.5 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.1 * s, 0.7 * s)
    figure(d, cx + 0.7 * s, cy + 0.45 * s, 0.45 * s, SKY)
    d.line([(cx - 0.5 * s, cy - 0.4 * s), (cx + 0.7 * s, cy + 0.05 * s)],
           fill=GOLD, width=5)
    d.line([(cx - 0.2 * s, cy - 0.4 * s), (cx + 0.7 * s, cy + 0.3 * s)],
           fill=GOLD, width=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_racketeer(d, cx, cy, s):
    # one who extorts money: a frowning figure with a bag of coins
    figure(d, cx - 0.15 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.15 * s, cy + 0.2 * s, 0.7 * s)
    coin(d, cx + 0.85 * s, cy - 0.55 * s, 0.35 * s)
    bag(d, cx - 0.85 * s, cy + 0.5 * s, 0.4 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, RED)


def _w_profiteer(d, cx, cy, s):
    # one who makes unfair profits: a figure piling up coins
    figure(d, cx - 0.45 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    coin(d, cx + 0.65 * s, cy - 0.35 * s, 0.45 * s)
    coin(d, cx + 0.65 * s, cy + 0.45 * s, 0.35 * s, SKY)
    arrow_up(d, cx + 0.95 * s, cy + 0.1 * s, cy - 0.8 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_mutineer(d, cx, cy, s):
    # one who rebels against authority: a figure with a red flag
    figure(d, cx - 0.2 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.2 * s, cy + 0.25 * s, 0.7 * s)
    flag(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s, RED)
    flame(d, cx - 0.85 * s, cy - 0.5 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_sonneteer(d, cx, cy, s):
    # one who writes sonnets: a figure with pencil and paper
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    pencil(d, cx + 0.65 * s, cy - 0.35 * s, 0.55 * s)
    doc(d, cx + 0.65 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pamphleteer(d, cx, cy, s):
    # one who writes pamphlets: a figure handing out papers
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    doc(d, cx + 0.65 * s, cy - 0.35 * s, 0.5 * s)
    megaphone(d, cx + 0.65 * s, cy + 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_privateer(d, cx, cy, s):
    # a licensed pirate captain: a figure with a ship and a flag
    figure(d, cx - 0.55 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    ship(d, cx + 0.5 * s, cy + 0.1 * s, 0.6 * s)
    flag(d, cx + 0.9 * s, cy - 0.6 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_balladeer(d, cx, cy, s):
    # one who sings ballads: a figure with music notes
    figure(d, cx, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.3 * s, 0.7 * s)
    music_note(d, cx + 0.8 * s, cy - 0.6 * s, 0.4 * s)
    music_note(d, cx - 0.85 * s, cy - 0.5 * s, 0.35 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_rocketeer(d, cx, cy, s):
    # one who works with rockets: a figure launching a rocket
    figure(d, cx - 0.55 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _rocket(d, cx + 0.55 * s, cy - 0.3 * s, 0.5 * s)
    flame(d, cx + 0.55 * s, cy + 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_marketeer(d, cx, cy, s):
    # one who sells in the market: a figure with a sign and a coin
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s)
    sign_board(d, cx + 0.7 * s, cy - 0.35 * s, 0.5 * s)
    coin(d, cx + 0.7 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_gadgeteer(d, cx, cy, s):
    # one who loves gadgets: a figure with gear and phone
    figure(d, cx, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.25 * s, 0.7 * s)
    gear(d, cx + 0.85 * s, cy - 0.55 * s, 0.35 * s)
    phone(d, cx - 0.85 * s, cy - 0.5 * s, 0.35 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_sloganeer(d, cx, cy, s):
    # one who makes slogans: a figure speaking through a megaphone
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    speech(d, cx + 0.65 * s, cy - 0.5 * s, 0.5 * s)
    megaphone(d, cx + 0.65 * s, cy + 0.5 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_pre2plus_age(d, cx, cy, s):
    """-age thumbnail: a collection — a tied parcel with items."""
    box(d, cx, cy + 0.1 * s, 0.8 * s)
    d.line([(cx, cy - 0.7 * s), (cx, cy + 0.9 * s)], fill=GOLD, width=8)
    d.line([(cx - 0.8 * s, cy + 0.1 * s), (cx + 0.8 * s, cy + 0.1 * s)],
           fill=GOLD, width=8)
    dots(d, cx, cy - 0.85 * s, 0.3 * s, 3)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_pre2plus_arian(d, cx, cy, s):
    """-arian thumbnail: a person of a belief — a figure ringed."""
    figure(d, cx, cy + 0.15 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.15 * s, 0.7 * s)
    ring(d, cx, cy + 0.15 * s, 1.0 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _p_prefix_pre2plus_ary(d, cx, cy, s):
    """-ary thumbnail: a place / thing of a kind — a book + a key."""
    book(d, cx - 0.15 * s, cy + 0.05 * s, 0.85 * s)
    key(d, cx + 0.8 * s, cy - 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_pre2plus_dom(d, cx, cy, s):
    """-dom thumbnail: a realm — a crown over the globe."""
    _crown(d, cx, cy - 0.35 * s, 0.7 * s)
    globe(d, cx, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_pre2plus_ee(d, cx, cy, s):
    """-ee thumbnail: one who receives — an arrow down to a figure."""
    figure(d, cx, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.25 * s, 0.7 * s)
    arrow_down(d, cx, cy - 0.95 * s, cy - 0.35 * s, GOLD, w=9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_pre2plus_eer(d, cx, cy, s):
    """-eer thumbnail: one who does — a figure with a gear."""
    figure(d, cx - 0.3 * s, cy + 0.15 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.15 * s, 0.7 * s)
    gear(d, cx + 0.75 * s, cy - 0.4 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ registry
PICTOS = {
    'marriage': _w_marriage, 'baggage': _w_baggage,
    'orphanage': _w_orphanage, 'breakage': _w_breakage,
    'package': _w_package, 'carriage': _w_carriage,
    'cottage': _w_cottage, 'village': _w_village,
    'voyage': _w_voyage, 'passage': _w_passage,
    'storage': _w_storage, 'drainage': _w_drainage,
    'leakage': _w_leakage, 'bandage': _w_bandage,
    'foliage': _w_foliage, 'plumage': _w_plumage,
    'mileage': _w_mileage, 'voltage': _w_voltage,
    'shortage': _w_shortage, 'coverage': _w_coverage,
    'vegetarian': _w_vegetarian, 'humanitarian': _w_humanitarian,
    'librarian': _w_librarian, 'authoritarian': _w_authoritarian,
    'egalitarian': _w_egalitarian, 'utilitarian': _w_utilitarian,
    'disciplinarian': _w_disciplinarian,
    'parliamentarian': _w_parliamentarian, 'sectarian': _w_sectarian,
    'libertarian': _w_libertarian, 'egalitarianism': _w_egalitarianism,
    'totalitarian': _w_totalitarian, 'sanitarian': _w_sanitarian,
    'agrarian': _w_agrarian, 'unitarian': _w_unitarian,
    'latitudinarian': _w_latitudinarian,
    'predestinarian': _w_predestinarian,
    'library': _w_library, 'dictionary': _w_dictionary,
    'diary': _w_diary, 'secretary': _w_secretary,
    'boundary': _w_boundary, 'summary': _w_summary,
    'anniversary': _w_anniversary, 'sanctuary': _w_sanctuary,
    'aviary': _w_aviary, 'granary': _w_granary,
    'glossary': _w_glossary, 'vocabulary': _w_vocabulary,
    'ordinary': _w_ordinary, 'primary': _w_primary,
    'secondary': _w_secondary, 'temporary': _w_temporary,
    'voluntary': _w_voluntary, 'military': _w_military,
    'solitary': _w_solitary, 'stationary': _w_stationary,
    'culinary': _w_culinary,
    'kingdom': _w_kingdom, 'freedom': _w_freedom,
    'wisdom': _w_wisdom, 'boredom': _w_boredom,
    'stardom': _w_stardom, 'fandom': _w_fandom,
    'dukedom': _w_dukedom, 'earldom': _w_earldom,
    'chiefdom': _w_chiefdom, 'fiefdom': _w_fiefdom,
    'officialdom': _w_officialdom, 'martyrdom': _w_martyrdom,
    'serfdom': _w_serfdom, 'thralldom': _w_thralldom,
    'christendom': _w_christendom, 'heathendom': _w_heathendom,
    'popedom': _w_popedom, 'rebeldom': _w_rebeldom,
    'princedom': _w_princedom,
    'employee': _w_employee, 'interviewee': _w_interviewee,
    'refugee': _w_refugee, 'trainee': _w_trainee,
    'nominee': _w_nominee, 'attendee': _w_attendee,
    'examinee': _w_examinee, 'absentee': _w_absentee,
    'addressee': _w_addressee, 'payee': _w_payee,
    'trustee': _w_trustee, 'detainee': _w_detainee,
    'evacuee': _w_evacuee, 'retiree': _w_retiree,
    'appointee': _w_appointee, 'awardee': _w_awardee,
    'devotee': _w_devotee, 'divorcee': _w_divorcee,
    'escapee': _w_escapee, 'honoree': _w_honoree,
    'inductee': _w_inductee, 'licensee': _w_licensee,
    'mentee': _w_mentee,
    'volunteer': _w_volunteer, 'engineer': _w_engineer,
    'pioneer': _w_pioneer, 'mountaineer': _w_mountaineer,
    'auctioneer': _w_auctioneer, 'musketeer': _w_musketeer,
    'charioteer': _w_charioteer, 'puppeteer': _w_puppeteer,
    'racketeer': _w_racketeer, 'profiteer': _w_profiteer,
    'mutineer': _w_mutineer, 'sonneteer': _w_sonneteer,
    'pamphleteer': _w_pamphleteer, 'privateer': _w_privateer,
    'balladeer': _w_balladeer, 'rocketeer': _w_rocketeer,
    'marketeer': _w_marketeer, 'gadgeteer': _w_gadgeteer,
    'sloganeer': _w_sloganeer,
    'prefix-pre2plus-age': _p_prefix_pre2plus_age,
    'prefix-pre2plus-arian': _p_prefix_pre2plus_arian,
    'prefix-pre2plus-ary': _p_prefix_pre2plus_ary,
    'prefix-pre2plus-dom': _p_prefix_pre2plus_dom,
    'prefix-pre2plus-ee': _p_prefix_pre2plus_ee,
    'prefix-pre2plus-eer': _p_prefix_pre2plus_eer,
}
