#!/usr/bin/env python3
"""Pictograms for Pictorary v1.5.0 — 準2級 suffixes -ize, -ance, -ant
(Batch 2, group C: 68 words + 3 thumbnails).

Style: same flat pictogram style as picto_v11/v12/v14 (navy + gold/
white/sky/red/green/orange, faceless, no busy background). Reuses
picto_v12's helpers and the video module's primitives (P.*). Text
inside pictures is numbers / unit symbols only.

Each fn(d, cx, cy, s): draws one meaning-picture centred at (cx, cy).
s is the half-width unit; the picture spans roughly cx +/- 1.6*s.

Motifs:
  -ize: verbs "make / become" — an action scene, often with a gold
        arrow showing the change, or a figure doing the action.
  -ance: nouns "the state / act of" — the thing or scene itself,
        often with a scale, door, or stage cue.
  -ant: people (and a few things) "one who does" — a figure with
        the tools of the job, or the thing itself for -ant objects.
  Meanings follow gemini-output-grade-pre2-suffix-run2-part1.md
  (-ize, -ance) and part2.md (-ant) plus tools/batch2-decisions.md
  (surmise dropped; finalized -> finalize "確定する"; importance
  video, distance added; parts fixes applied).

Render: tools/render_v15_ize_ance_ant.py (same crop/pad/resize as
render_v14.py).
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
    """Smile arc on a figure head (figure head centre is cy - 0.59*s)."""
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
    """Lightning bolt centred at (cx, cy), spanning ~s."""
    d.polygon([(cx - 0.15 * s, cy - 0.55 * s), (cx + 0.3 * s, cy - 0.55 * s),
               (cx + 0.05 * s, cy - 0.05 * s), (cx + 0.35 * s, cy - 0.05 * s),
               (cx - 0.25 * s, cy + 0.55 * s), (cx - 0.02 * s, cy + 0.05 * s),
               (cx - 0.3 * s, cy + 0.05 * s)], fill=color)


def _bubble_outline(d, cx, cy, s, color=WHITE):
    """Empty speech bubble (outline only): nothing to say."""
    d.ellipse([cx - 0.55 * s, cy - 0.45 * s, cx + 0.55 * s, cy + 0.45 * s],
              outline=color, width=6)
    d.polygon([(cx - 0.3 * s, cy + 0.35 * s), (cx - 0.55 * s, cy + 0.8 * s),
               (cx + 0.05 * s, cy + 0.42 * s)], outline=color, width=5)


def _door(d, cx, cy, s, color=WHITE):
    """Standing door: frame + panel + gold knob."""
    d.rectangle([cx - 0.55 * s, cy - 0.95 * s, cx + 0.55 * s, cy + 0.95 * s],
                outline=color, width=8)
    d.line([(cx, cy - 0.95 * s), (cx, cy + 0.95 * s)], fill=color, width=5)
    d.ellipse([cx + 0.3 * s - 7, cy - 7, cx + 0.3 * s + 7, cy + 7],
              fill=GOLD)


# ------------------------------------------------------------------ -ize video
def _w_realize(d, cx, cy, s):
    # figure suddenly gets it: a gold bulb lights above the head
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.3 * s, 0.8 * s)
    bulb(d, cx + 0.75 * s, cy - 0.75 * s, 0.42 * s)
    star(d, cx - 1.05 * s, cy - 0.8 * s, 0.18 * s, SKY)
    star(d, cx + 1.1 * s, cy + 0.15 * s, 0.15 * s)


def _w_organize(d, cx, cy, s):
    # three boxes in a neat row on a shelf, gold check above
    d.line([(cx - 1.25 * s, cy + 0.55 * s), (cx + 1.25 * s, cy + 0.55 * s)],
           fill=GOLD, width=7)
    for dx in (-0.8, 0.0, 0.8):
        box(d, cx + dx * s, cy + 0.28 * s, 0.38 * s)
    check(d, cx, cy - 0.75 * s, 0.35 * s)
    star(d, cx + 1.1 * s, cy - 0.8 * s, 0.18 * s)


def _w_apologize(d, cx, cy, s):
    # one figure bows to another; a gold heart between them
    figure(d, cx - 0.6 * s, cy + 0.25 * s, 0.75 * s, SKY)
    _smile(d, cx - 0.6 * s, cy + 0.25 * s, 0.75 * s)
    d.line([(cx - 0.3 * s, cy + 0.1 * s), (cx + 0.15 * s, cy + 0.35 * s)],
           fill=SKY, width=7)
    figure(d, cx + 0.65 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx + 0.65 * s, cy + 0.25 * s, 0.75 * s)
    heart(d, cx, cy - 0.75 * s, 0.32 * s, GOLD)
    star(d, cx + 1.1 * s, cy - 0.8 * s, 0.16 * s)


# ------------------------------------------------------------------ -ize added
def _w_recognize(d, cx, cy, s):
    # magnifier over two figures; the right one gets the check
    fig2(d, cx - 0.1 * s, cy + 0.3 * s, 0.85 * s)
    _smile(d, cx - 0.65 * s, cy + 0.3 * s, 0.55 * s)
    _smile(d, cx + 0.45 * s, cy + 0.3 * s, 0.55 * s)
    mag(d, cx + 0.35 * s, cy - 0.55 * s, 0.5 * s)
    check(d, cx + 1.05 * s, cy + 0.6 * s, 0.3 * s)


def _w_memorize(d, cx, cy, s):
    # figure studies a book; a gold star shines above the head
    figure(d, cx - 0.3 * s, cy + 0.05 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.05 * s, 0.8 * s)
    book(d, cx + 0.65 * s, cy + 0.55 * s, 0.55 * s)
    star(d, cx - 0.3 * s, cy - 0.95 * s, 0.26 * s)
    star(d, cx + 1.0 * s, cy - 0.75 * s, 0.16 * s, SKY)


def _w_modernize(d, cx, cy, s):
    # small old house -> arrow -> tall new buildings
    house(d, cx - 0.85 * s, cy + 0.3 * s, 0.5 * s)
    arrow_right(d, cx - 0.25 * s, cx + 0.35 * s, cy - 0.35 * s, GOLD)
    buildings(d, cx + 0.8 * s, cy + 0.15 * s, 0.5 * s)
    sun(d, cx + 0.8 * s, cy - 0.85 * s, 0.26 * s)


def _w_specialize(d, cx, cy, s):
    # one target, one arrow dead centre: a single specialty
    target(d, cx, cy, 0.9 * s)
    star(d, cx - 1.05 * s, cy - 0.8 * s, 0.2 * s)
    star(d, cx + 1.05 * s, cy + 0.75 * s, 0.18 * s, SKY)
    check(d, cx + 0.95 * s, cy - 0.8 * s, 0.28 * s)


def _w_criticize(d, cx, cy, s):
    # frowning figure with a speech bubble crossed out in red
    figure(d, cx - 0.45 * s, cy + 0.3 * s, 0.8 * s, WHITE)
    _frown(d, cx - 0.45 * s, cy + 0.3 * s, 0.8 * s)
    speech(d, cx + 0.7 * s, cy - 0.65 * s, 0.55 * s)
    redx(d, cx + 0.7 * s, cy - 0.65 * s, 0.45 * s, RED, 10)
    doc(d, cx + 0.75 * s, cy + 0.6 * s, 0.4 * s)


def _w_summarize(d, cx, cy, s):
    # a long document -> arrow -> a short document
    doc(d, cx - 0.7 * s, cy, 0.75 * s)
    arrow_right(d, cx - 0.05 * s, cx + 0.5 * s, cy, GOLD)
    doc(d, cx + 0.9 * s, cy, 0.42 * s)
    check(d, cx + 0.9 * s, cy - 0.75 * s, 0.26 * s)


def _w_visualize(d, cx, cy, s):
    # figure imagines: a thought bubble holding a bright sun
    figure(d, cx - 0.45 * s, cy + 0.3 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.3 * s, 0.8 * s)
    d.ellipse([cx + 0.35 * s, cy - 1.0 * s, cx + 1.25 * s, cy - 0.1 * s],
              outline=WHITE, width=6)
    sun(d, cx + 0.8 * s, cy - 0.55 * s, 0.28 * s)
    d.ellipse([cx + 0.15 * s, cy - 0.35 * s, cx + 0.35 * s, cy - 0.15 * s],
              outline=WHITE, width=5)
    d.ellipse([cx - 0.05 * s, cy - 0.1 * s, cx + 0.09 * s, cy + 0.04 * s],
              outline=WHITE, width=4)


def _w_equalize(d, cx, cy, s):
    # a balanced scale with one gold coin in each pan
    scale(d, cx, cy, 0.9 * s)
    coin(d, cx - 1.0 * s, cy + 0.05 * s, 0.24 * s)
    coin(d, cx + 1.0 * s, cy + 0.05 * s, 0.24 * s)
    star(d, cx, cy - 0.95 * s, 0.2 * s)


def _w_finalize(d, cx, cy, s):
    # a document stamped with a big green check: decided
    doc(d, cx - 0.15 * s, cy - 0.05 * s, 0.85 * s)
    check(d, cx + 0.8 * s, cy + 0.6 * s, 0.42 * s)
    star(d, cx + 0.85 * s, cy - 0.8 * s, 0.22 * s)


def _w_authorize(d, cx, cy, s):
    # a document, a gold key, and a green check: permission given
    doc(d, cx - 0.25 * s, cy + 0.1 * s, 0.85 * s)
    key(d, cx + 0.8 * s, cy - 0.65 * s, 0.38 * s)
    check(d, cx + 0.8 * s, cy + 0.6 * s, 0.32 * s)


def _w_maximize(d, cx, cy, s):
    # a small box grows into a big box under a rising gold arrow
    box(d, cx - 0.8 * s, cy + 0.6 * s, 0.4 * s)
    arrow_up(d, cx + 0.05 * s, cy + 0.5 * s, cy - 0.5 * s, GOLD, w=7)
    box(d, cx + 0.85 * s, cy - 0.3 * s, 0.6 * s, GOLD)
    star(d, cx + 0.85 * s, cy - 0.95 * s, 0.16 * s)


def _w_minimize(d, cx, cy, s):
    # a big box shrinks into a small box under a falling gold arrow
    box(d, cx - 0.8 * s, cy - 0.35 * s, 0.75 * s)
    arrow_down(d, cx + 0.25 * s, cy - 0.35 * s, cy + 0.55 * s, GOLD, w=7)
    box(d, cx + 0.8 * s, cy + 0.6 * s, 0.42 * s, GOLD)
    star(d, cx - 0.85 * s, cy - 0.95 * s, 0.16 * s)


def _w_privatize(d, cx, cy, s):
    # a house with a gold lock: now privately owned
    house(d, cx - 0.2 * s, cy - 0.05 * s, 0.85 * s)
    lock(d, cx + 0.9 * s, cy + 0.6 * s, 0.42 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.18 * s)


def _w_civilize(d, cx, cy, s):
    # a town rises under the sun, a sprout at its feet
    buildings(d, cx, cy + 0.1 * s, 0.8 * s)
    sun(d, cx + 1.0 * s, cy - 0.85 * s, 0.3 * s)
    sprout(d, cx - 1.05 * s, cy + 0.7 * s, 0.35 * s)
    star(d, cx - 1.0 * s, cy - 0.75 * s, 0.16 * s, SKY)


def _w_fertilize(d, cx, cy, s):
    # a big sprout fed by a water drop, under the sun
    sprout(d, cx, cy + 0.15 * s, 0.9 * s)
    drop(d, cx - 0.95 * s, cy - 0.6 * s, 0.2 * s)
    sun(d, cx + 0.95 * s, cy - 0.8 * s, 0.3 * s)
    star(d, cx + 0.95 * s, cy + 0.65 * s, 0.16 * s)


def _w_sterilize(d, cx, cy, s):
    # a bottle kills the germs: three dots under a red X
    bottle(d, cx - 0.45 * s, cy + 0.05 * s, 0.85 * s)
    for (dx, dy) in ((0.55, -0.45), (0.95, -0.1), (0.6, 0.35)):
        d.ellipse([cx + (dx - 0.13) * s, cy + (dy - 0.13) * s,
                   cx + (dx + 0.13) * s, cy + (dy + 0.13) * s], fill=RED)
    redx(d, cx + 0.75 * s, cy - 0.05 * s, 0.55 * s, RED, 10)
    check(d, cx - 0.95 * s, cy - 0.75 * s, 0.26 * s)


def _w_sympathize(d, cx, cy, s):
    # one sad figure, one kind figure, a red heart between them
    figure(d, cx - 0.6 * s, cy + 0.25 * s, 0.75 * s, SKY)
    _frown(d, cx - 0.6 * s, cy + 0.25 * s, 0.75 * s)
    drop(d, cx - 1.05 * s, cy - 0.55 * s, 0.15 * s)
    figure(d, cx + 0.6 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx + 0.6 * s, cy + 0.25 * s, 0.75 * s)
    heart(d, cx, cy - 0.75 * s, 0.32 * s)
    star(d, cx + 1.1 * s, cy - 0.7 * s, 0.15 * s)


def _w_emphasize(d, cx, cy, s):
    # a megaphone, loud gold stars, a gold underline
    megaphone(d, cx - 0.2 * s, cy - 0.15 * s, 0.85 * s)
    star(d, cx + 0.85 * s, cy - 0.8 * s, 0.28 * s)
    star(d, cx + 0.95 * s, cy + 0.5 * s, 0.2 * s)
    uline(d, cx, cy + 0.85 * s, 0.9 * s)


def _w_advertise(d, cx, cy, s):
    # a sign board with a star, a megaphone below it
    sign_board(d, cx, cy - 0.35 * s, 0.9 * s)
    star(d, cx, cy - 0.35 * s, 0.32 * s)
    megaphone(d, cx + 0.55 * s, cy + 0.65 * s, 0.5 * s)
    star(d, cx - 1.05 * s, cy - 0.8 * s, 0.18 * s)
    star(d, cx + 1.05 * s, cy - 0.8 * s, 0.16 * s, SKY)


# ------------------------------------------------------------------ -ance video
def _w_chance(d, cx, cy, s):
    # an open door with the sun shining through: an opportunity
    _door(d, cx, cy, 0.85 * s)
    sun(d, cx - 0.15 * s, cy - 0.45 * s, 0.3 * s)
    star(d, cx + 0.95 * s, cy - 0.85 * s, 0.2 * s)
    star(d, cx + 1.05 * s, cy + 0.7 * s, 0.16 * s, SKY)
    arrow_right(d, cx - 0.9 * s, cx - 0.2 * s, cy + 0.55 * s, GOLD)


def _w_importance(d, cx, cy, s):
    # one big gold star on top, a figure looking up at it
    star(d, cx, cy - 0.55 * s, 0.62 * s)
    figure(d, cx, cy + 0.5 * s, 0.65 * s, WHITE)
    _smile(d, cx, cy + 0.5 * s, 0.65 * s)
    star(d, cx - 1.05 * s, cy - 0.8 * s, 0.18 * s, SKY)
    star(d, cx + 1.05 * s, cy - 0.75 * s, 0.15 * s)


def _w_difference(d, cx, cy, s):
    # a gold circle and a white triangle: two different shapes
    d.ellipse([cx - 1.15 * s, cy - 0.5 * s, cx - 0.35 * s, cy + 0.3 * s],
              fill=GOLD)
    d.polygon([(cx + 0.75 * s, cy - 0.55 * s), (cx + 1.2 * s, cy + 0.3 * s),
               (cx + 0.3 * s, cy + 0.3 * s)], fill=WHITE)
    arrow_both(d, cx - 0.75 * s, cx + 0.75 * s, cy - 0.85 * s, GOLD, w=6)
    star(d, cx, cy + 0.7 * s, 0.2 * s, SKY)


# ------------------------------------------------------------------ -ance added
def _w_distance(d, cx, cy, s):
    # a road with a flag at each end: the space between them
    road_h(d, cx, cy + 0.5 * s, 1.0 * s)
    flag(d, cx - 1.0 * s, cy - 0.35 * s, 0.4 * s, GOLD)
    flag(d, cx + 1.0 * s, cy - 0.35 * s, 0.4 * s, SKY)
    arrow_both(d, cx - 0.9 * s, cx + 0.9 * s, cy - 0.9 * s, GOLD, w=6)


def _w_appearance(d, cx, cy, s):
    # a figure seen by a big open eye: how someone looks
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.3 * s, 0.8 * s)
    eye(d, cx + 0.75 * s, cy - 0.6 * s, 0.42 * s)
    star(d, cx + 0.95 * s, cy + 0.55 * s, 0.18 * s)
    star(d, cx - 1.05 * s, cy - 0.75 * s, 0.16 * s, SKY)


def _w_entrance(d, cx, cy, s):
    # a door with a gold arrow going in, a welcome mat below
    _door(d, cx - 0.1 * s, cy - 0.05 * s, 0.85 * s)
    arrow_right(d, cx - 1.15 * s, cx - 0.45 * s, cy - 0.05 * s, GOLD)
    d.rectangle([cx - 0.7 * s, cy + 0.85 * s, cx + 0.5 * s, cy + 1.0 * s],
                fill=GOLD)
    star(d, cx + 0.95 * s, cy - 0.8 * s, 0.18 * s)


def _w_balance(d, cx, cy, s):
    # a scale in perfect balance: a coin on one side, a box on the other
    scale(d, cx, cy, 0.9 * s)
    coin(d, cx - 1.0 * s, cy + 0.05 * s, 0.24 * s)
    box(d, cx + 1.0 * s, cy + 0.05 * s, 0.28 * s, GOLD)
    star(d, cx, cy - 0.95 * s, 0.2 * s)


def _w_performance(d, cx, cy, s):
    # a figure on stage, arms up, music notes in the air
    figure(d, cx, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx, cy + 0.2 * s, 0.8 * s)
    _arms_up(d, cx, cy + 0.2 * s, 0.8 * s)
    music_note(d, cx - 1.05 * s, cy - 0.55 * s, 0.55 * s)
    music_note(d, cx + 1.05 * s, cy - 0.7 * s, 0.45 * s, SKY)
    star(d, cx + 0.95 * s, cy + 0.6 * s, 0.18 * s)
    d.line([(cx - 1.25 * s, cy + 0.95 * s), (cx + 1.25 * s, cy + 0.95 * s)],
           fill=GOLD, width=7)


def _w_assistance(d, cx, cy, s):
    # a standing figure gives a hand to a seated figure; gold heart
    figure(d, cx - 0.6 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.6 * s, cy + 0.2 * s, 0.75 * s)
    figure(d, cx + 0.65 * s, cy + 0.5 * s, 0.55 * s, SKY)
    _smile(d, cx + 0.65 * s, cy + 0.5 * s, 0.55 * s)
    d.line([(cx - 0.3 * s, cy + 0.1 * s), (cx + 0.35 * s, cy + 0.3 * s)],
           fill=GOLD, width=7)
    heart(d, cx + 0.1 * s, cy - 0.75 * s, 0.3 * s, GOLD)
    check(d, cx + 1.05 * s, cy - 0.6 * s, 0.28 * s)


def _w_attendance(d, cx, cy, s):
    # a clipboard with a green check: present
    clipboard(d, cx - 0.2 * s, cy - 0.05 * s, 0.85 * s)
    check(d, cx + 0.75 * s, cy + 0.55 * s, 0.38 * s)
    star(d, cx + 0.85 * s, cy - 0.8 * s, 0.2 * s)


def _w_guidance(d, cx, cy, s):
    # a figure points the way: a gold arrow and a flag ahead
    figure(d, cx - 0.7 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.7 * s, cy + 0.25 * s, 0.75 * s)
    d.line([(cx - 0.4 * s, cy + 0.1 * s), (cx + 0.1 * s, cy - 0.1 * s)],
           fill=WHITE, width=7)
    arrow_right(d, cx - 0.05 * s, cx + 0.65 * s, cy - 0.35 * s, GOLD)
    flag(d, cx + 1.0 * s, cy - 0.25 * s, 0.4 * s, GOLD)
    star(d, cx - 1.05 * s, cy - 0.8 * s, 0.16 * s, SKY)


def _w_insurance(d, cx, cy, s):
    # a shield guarding a house, a green check beside it
    shield(d, cx - 0.15 * s, cy - 0.05 * s, 0.9 * s)
    house(d, cx - 0.15 * s, cy + 0.05 * s, 0.45 * s)
    check(d, cx + 0.9 * s, cy + 0.6 * s, 0.32 * s)
    star(d, cx + 0.9 * s, cy - 0.8 * s, 0.18 * s)


def _w_acceptance(d, cx, cy, s):
    # a figure opens both arms wide, a heart and a check above
    figure(d, cx, cy + 0.3 * s, 0.8 * s, WHITE)
    _smile(d, cx, cy + 0.3 * s, 0.8 * s)
    _arms_up(d, cx, cy + 0.3 * s, 0.8 * s)
    heart(d, cx - 0.55 * s, cy - 0.8 * s, 0.28 * s, GOLD)
    check(d, cx + 0.75 * s, cy - 0.75 * s, 0.3 * s)


def _w_existence(d, cx, cy, s):
    # a globe and a figure standing on it: something is there
    globe(d, cx - 0.35 * s, cy - 0.1 * s, 0.6 * s)
    figure(d, cx + 0.8 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _smile(d, cx + 0.8 * s, cy + 0.3 * s, 0.6 * s)
    check(d, cx + 0.85 * s, cy - 0.75 * s, 0.28 * s)
    star(d, cx - 1.05 * s, cy - 0.75 * s, 0.18 * s)


def _w_silence(d, cx, cy, s):
    # the moon out, an empty speech bubble crossed out
    moon(d, cx - 0.55 * s, cy - 0.55 * s, 0.35 * s)
    _bubble_outline(d, cx + 0.55 * s, cy + 0.25 * s, 0.75 * s)
    redx(d, cx + 0.55 * s, cy + 0.25 * s, 0.38 * s, RED, 10)
    star(d, cx + 1.05 * s, cy - 0.85 * s, 0.16 * s, SKY)
    star(d, cx - 1.05 * s, cy + 0.6 * s, 0.15 * s)


def _w_patience(d, cx, cy, s):
    # a figure waits calmly by a clock while a sprout grows
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.2 * s, 0.75 * s)
    clock(d, cx + 0.8 * s, cy - 0.6 * s, 0.35 * s)
    sprout(d, cx + 0.8 * s, cy + 0.6 * s, 0.35 * s)
    star(d, cx - 1.0 * s, cy - 0.75 * s, 0.16 * s, SKY)


def _w_confidence(d, cx, cy, s):
    # a figure stands tall, arms up, under a bright sun
    figure(d, cx, cy + 0.3 * s, 0.8 * s, WHITE)
    _smile(d, cx, cy + 0.3 * s, 0.8 * s)
    _arms_up(d, cx, cy + 0.3 * s, 0.8 * s)
    sun(d, cx + 0.95 * s, cy - 0.8 * s, 0.32 * s)
    star(d, cx - 1.05 * s, cy - 0.75 * s, 0.2 * s)


def _w_independence(d, cx, cy, s):
    # one figure stands alone, a gold flag planted beside them
    figure(d, cx - 0.25 * s, cy + 0.3 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.3 * s, 0.8 * s)
    flag(d, cx + 0.8 * s, cy - 0.3 * s, 0.45 * s, GOLD)
    sun(d, cx + 0.95 * s, cy - 0.85 * s, 0.26 * s)
    star(d, cx - 1.05 * s, cy - 0.8 * s, 0.16 * s, SKY)


def _w_reference(d, cx, cy, s):
    # a book examined through a magnifier: a mention to look up
    book(d, cx - 0.25 * s, cy + 0.15 * s, 0.85 * s)
    mag(d, cx + 0.7 * s, cy - 0.55 * s, 0.5 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.18 * s)
    star(d, cx + 1.0 * s, cy + 0.7 * s, 0.15 * s, SKY)


def _w_preference(d, cx, cy, s):
    # two cups; the favourite wears a gold heart and a check
    cup(d, cx - 0.6 * s, cy + 0.2 * s, 0.7 * s)
    cup(d, cx + 0.6 * s, cy + 0.2 * s, 0.7 * s, GOLD)
    heart(d, cx + 0.6 * s, cy - 0.7 * s, 0.28 * s, GOLD)
    check(d, cx + 1.05 * s, cy - 0.6 * s, 0.26 * s)
    star(d, cx - 1.05 * s, cy - 0.75 * s, 0.16 * s, SKY)


def _w_evidence(d, cx, cy, s):
    # a document under a magnifier, a green check: proof found
    doc(d, cx - 0.25 * s, cy + 0.05 * s, 0.85 * s)
    mag(d, cx + 0.65 * s, cy - 0.55 * s, 0.5 * s)
    check(d, cx + 0.8 * s, cy + 0.65 * s, 0.3 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.16 * s)


def _w_audience(d, cx, cy, s):
    # a crowd of three, a music note above: the people watching
    fig3(d, cx, cy + 0.4 * s, 0.9 * s)
    music_note(d, cx + 1.05 * s, cy - 0.7 * s, 0.5 * s)
    star(d, cx - 1.05 * s, cy - 0.75 * s, 0.2 * s)
    star(d, cx + 0.95 * s, cy + 0.7 * s, 0.15 * s, SKY)


def _w_science(d, cx, cy, s):
    # a flask, a gear, and a bulb: experiment and discovery
    bottle(d, cx - 0.55 * s, cy + 0.15 * s, 0.7 * s)
    gear(d, cx + 0.6 * s, cy - 0.4 * s, 0.55 * s)
    bulb(d, cx + 0.65 * s, cy + 0.6 * s, 0.35 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.18 * s)


# ------------------------------------------------------------------ -ant video
def _w_student(d, cx, cy, s):
    # a learner with a book, a pencil flying above
    figure(d, cx - 0.3 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.15 * s, 0.8 * s)
    book(d, cx + 0.65 * s, cy + 0.5 * s, 0.55 * s)
    pencil(d, cx + 0.8 * s, cy - 0.75 * s, 0.38 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.18 * s, SKY)


def _w_assistant(d, cx, cy, s):
    # two figures working together; the helper holds a clipboard
    fig2(d, cx - 0.15 * s, cy + 0.15 * s, 0.85 * s)
    _smile(d, cx - 0.7 * s, cy + 0.15 * s, 0.55 * s)
    _smile(d, cx + 0.4 * s, cy + 0.15 * s, 0.55 * s)
    clipboard(d, cx + 1.0 * s, cy + 0.45 * s, 0.4 * s)
    check(d, cx + 1.0 * s, cy - 0.7 * s, 0.28 * s)


def _w_patient(d, cx, cy, s):
    # a person resting in bed, a red cross above
    d.rectangle([cx - 1.2 * s, cy + 0.15 * s, cx + 1.2 * s, cy + 0.6 * s],
                fill=WHITE)
    d.rectangle([cx - 1.15 * s, cy - 0.1 * s, cx - 0.55 * s, cy + 0.2 * s],
                fill=GOLD)
    d.ellipse([cx - 0.95 * s, cy - 0.4 * s, cx - 0.45 * s, cy + 0.1 * s],
              fill=WHITE)
    d.rectangle([cx - 0.5 * s, cy + 0.15 * s, cx + 0.9 * s, cy + 0.6 * s],
                fill=SKY)
    d.rectangle([cx + 0.55 * s, cy - 1.0 * s, cx + 0.85 * s, cy - 0.4 * s],
                fill=RED)
    d.rectangle([cx + 0.3 * s, cy - 0.85 * s, cx + 1.1 * s, cy - 0.55 * s],
                fill=RED)
    heart(d, cx - 0.9 * s, cy - 0.85 * s, 0.22 * s, GOLD)


# ------------------------------------------------------------------ -ant added
def _w_accountant(d, cx, cy, s):
    # a figure with a ledger and a gold coin: the money keeper
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.2 * s, 0.75 * s)
    doc(d, cx + 0.55 * s, cy + 0.25 * s, 0.6 * s)
    coin(d, cx + 0.6 * s, cy - 0.65 * s, 0.3 * s)
    star(d, cx + 1.05 * s, cy - 0.7 * s, 0.16 * s, SKY)


def _w_servant(d, cx, cy, s):
    # a bowing figure offering a cup on a tray
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.2 * s, 0.75 * s)
    d.line([(cx - 0.05 * s, cy + 0.1 * s), (cx + 0.55 * s, cy + 0.05 * s)],
           fill=WHITE, width=7)
    cup(d, cx + 0.75 * s, cy - 0.35 * s, 0.42 * s, GOLD)
    star(d, cx + 1.0 * s, cy - 0.85 * s, 0.18 * s)
    star(d, cx - 1.0 * s, cy - 0.75 * s, 0.15 * s, SKY)


def _w_immigrant(d, cx, cy, s):
    # a traveller with a bag, a plane flying to a new home
    figure(d, cx - 0.55 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.3 * s, 0.75 * s)
    bag(d, cx + 0.35 * s, cy + 0.6 * s, 0.45 * s)
    plane(d, cx + 0.65 * s, cy - 0.7 * s, 0.5 * s)
    arrow_right(d, cx - 0.1 * s, cx + 0.5 * s, cy - 0.35 * s, GOLD)
    house(d, cx + 1.0 * s, cy + 0.55 * s, 0.32 * s)


def _w_participant(d, cx, cy, s):
    # two figures, one raising a hand, a flag and a check
    fig2(d, cx, cy + 0.2 * s, 0.85 * s)
    _smile(d, cx - 0.55 * s, cy + 0.2 * s, 0.55 * s)
    _smile(d, cx + 0.55 * s, cy + 0.2 * s, 0.55 * s)
    _arms_up(d, cx + 0.55 * s, cy + 0.2 * s, 0.55 * s, SKY, w=6)
    flag(d, cx - 1.05 * s, cy - 0.5 * s, 0.35 * s, GOLD)
    check(d, cx + 1.05 * s, cy - 0.7 * s, 0.26 * s)


def _w_applicant(d, cx, cy, s):
    # a figure holding out an envelope, pencil ready to sign
    figure(d, cx - 0.6 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.6 * s, cy + 0.2 * s, 0.75 * s)
    envelope(d, cx + 0.55 * s, cy + 0.35 * s, 0.5 * s)
    pencil(d, cx + 0.85 * s, cy - 0.7 * s, 0.38 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.16 * s, SKY)


def _w_consultant(d, cx, cy, s):
    # two figures talking: a speech bubble and a green check
    fig2(d, cx - 0.15 * s, cy + 0.3 * s, 0.85 * s)
    _smile(d, cx - 0.7 * s, cy + 0.3 * s, 0.55 * s)
    _smile(d, cx + 0.4 * s, cy + 0.3 * s, 0.55 * s)
    speech(d, cx + 0.75 * s, cy - 0.75 * s, 0.45 * s)
    check(d, cx + 0.75 * s, cy - 0.75 * s, 0.22 * s)


def _w_merchant(d, cx, cy, s):
    # a trader by a sign board, gold coins in hand
    figure(d, cx - 0.6 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.6 * s, cy + 0.25 * s, 0.75 * s)
    sign_board(d, cx + 0.55 * s, cy - 0.4 * s, 0.55 * s)
    coin(d, cx + 0.35 * s, cy + 0.65 * s, 0.28 * s)
    coin(d, cx + 0.9 * s, cy + 0.65 * s, 0.28 * s)
    star(d, cx + 0.55 * s, cy - 0.4 * s, 0.2 * s)


def _w_resident(d, cx, cy, s):
    # a house with its dweller standing outside, sun above
    house(d, cx - 0.35 * s, cy - 0.1 * s, 0.85 * s)
    figure(d, cx + 0.85 * s, cy + 0.45 * s, 0.55 * s, SKY)
    _smile(d, cx + 0.85 * s, cy + 0.45 * s, 0.55 * s)
    sun(d, cx + 0.85 * s, cy - 0.85 * s, 0.26 * s)
    tree(d, cx - 1.1 * s, cy + 0.55 * s, 0.35 * s)


def _w_president(d, cx, cy, s):
    # a figure with a gold flag and a star: the head of state
    figure(d, cx - 0.25 * s, cy + 0.3 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.3 * s, 0.8 * s)
    flag(d, cx + 0.8 * s, cy - 0.35 * s, 0.45 * s, GOLD)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.22 * s)
    star(d, cx + 1.05 * s, cy - 0.85 * s, 0.16 * s, SKY)


def _w_agent(d, cx, cy, s):
    # a figure acting for another: a document and a gold key
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.2 * s, 0.75 * s)
    doc(d, cx + 0.55 * s, cy + 0.25 * s, 0.6 * s)
    key(d, cx + 0.75 * s, cy - 0.7 * s, 0.35 * s)
    check(d, cx + 1.05 * s, cy + 0.55 * s, 0.24 * s)


def _w_client(d, cx, cy, s):
    # a figure handing over an envelope with a gold coin
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.2 * s, 0.75 * s)
    envelope(d, cx + 0.55 * s, cy + 0.2 * s, 0.55 * s)
    coin(d, cx + 0.95 * s, cy - 0.65 * s, 0.28 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.16 * s, SKY)


def _w_opponent(d, cx, cy, s):
    # two rivals face to face, a red bolt between them
    fig2(d, cx, cy + 0.3 * s, 0.85 * s)
    _frown(d, cx - 0.55 * s, cy + 0.3 * s, 0.55 * s)
    _frown(d, cx + 0.55 * s, cy + 0.3 * s, 0.55 * s)
    _bolt(d, cx, cy - 0.75 * s, 0.5 * s, RED)
    star(d, cx - 1.1 * s, cy - 0.7 * s, 0.15 * s)
    star(d, cx + 1.1 * s, cy - 0.7 * s, 0.15 * s)


def _w_correspondent(d, cx, cy, s):
    # a reporter abroad: a globe, an envelope, a pencil
    figure(d, cx - 0.6 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.6 * s, cy + 0.25 * s, 0.75 * s)
    globe(d, cx + 0.7 * s, cy - 0.65 * s, 0.35 * s)
    envelope(d, cx + 0.6 * s, cy + 0.45 * s, 0.5 * s)
    pencil(d, cx + 1.05 * s, cy - 0.15 * s, 0.3 * s)


def _w_attendant(d, cx, cy, s):
    # a staff member with a gold key and a green check
    figure(d, cx - 0.15 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.2 * s, 0.8 * s)
    key(d, cx + 0.9 * s, cy - 0.6 * s, 0.35 * s)
    check(d, cx + 0.9 * s, cy + 0.6 * s, 0.3 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.18 * s)


def _w_inhabitant(d, cx, cy, s):
    # a dweller waving from the doorway of a house, a tree beside it
    house(d, cx - 0.1 * s, cy - 0.05 * s, 0.85 * s)
    figure(d, cx - 0.1 * s, cy + 0.5 * s, 0.5 * s, SKY)
    _smile(d, cx - 0.1 * s, cy + 0.5 * s, 0.5 * s)
    _arms_up(d, cx - 0.1 * s, cy + 0.5 * s, 0.5 * s, SKY, w=6)
    tree(d, cx + 1.0 * s, cy + 0.55 * s, 0.4 * s)
    sun(d, cx - 1.0 * s, cy - 0.85 * s, 0.24 * s)


def _w_detergent(d, cx, cy, s):
    # a bottle with rising bubbles and a sparkle: washing power
    bottle(d, cx - 0.4 * s, cy + 0.1 * s, 0.85 * s)
    for (dx, dy, r) in ((0.55, -0.6, 0.16), (0.9, -0.25, 0.12),
                        (0.6, 0.1, 0.18), (0.95, 0.45, 0.12)):
        d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s,
                   cx + (dx + r) * s, cy + (dy + r) * s],
                  outline=WHITE, width=5)
    star(d, cx + 0.85 * s, cy - 0.85 * s, 0.18 * s)
    star(d, cx - 1.0 * s, cy - 0.7 * s, 0.15 * s, SKY)


def _w_deodorant(d, cx, cy, s):
    # a spray bottle, fresh wind lines, a gold star
    bottle(d, cx - 0.45 * s, cy + 0.1 * s, 0.85 * s)
    wind_lines(d, cx + 0.6 * s, cy - 0.3 * s, 0.6 * s)
    star(d, cx + 0.95 * s, cy + 0.55 * s, 0.2 * s)
    star(d, cx + 0.6 * s, cy - 0.85 * s, 0.16 * s, SKY)


def _w_coolant(d, cx, cy, s):
    # a snowflake and a bottle: something that cools
    snow(d, cx - 0.55 * s, cy - 0.4 * s, 0.5 * s)
    bottle(d, cx + 0.45 * s, cy + 0.2 * s, 0.7 * s, SKY)
    drop(d, cx + 0.95 * s, cy - 0.7 * s, 0.18 * s)
    star(d, cx - 1.05 * s, cy + 0.6 * s, 0.15 * s, SKY)


def _w_pollutant(d, cx, cy, s):
    # a bottle under a dark cloud, a red X: it dirties the air
    bottle(d, cx - 0.3 * s, cy + 0.25 * s, 0.75 * s)
    cloud(d, cx + 0.55 * s, cy - 0.65 * s, 0.45 * s, SKY)
    redx(d, cx + 0.55 * s, cy - 0.65 * s, 0.4 * s, RED, 10)
    drop(d, cx - 0.95 * s, cy - 0.6 * s, 0.16 * s)
    waves(d, cx + 0.2 * s, cy + 0.85 * s, 0.5 * s)


def _w_solvent(d, cx, cy, s):
    # a bottle drips onto a box, the box dissolving away
    bottle(d, cx - 0.6 * s, cy - 0.3 * s, 0.7 * s)
    drop(d, cx + 0.1 * s, cy + 0.05 * s, 0.2 * s)
    box(d, cx + 0.65 * s, cy + 0.55 * s, 0.5 * s)
    arrow_down(d, cx + 0.65 * s, cy - 0.35 * s, cy - 0.05 * s, GOLD, w=6)
    star(d, cx - 1.0 * s, cy - 0.75 * s, 0.16 * s)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_suf_ize(d, cx, cy, s):
    """-ize thumbnail: an arrow into a box (make it so) + gold star."""
    in_a(d, cx, cy + 0.1 * s, 0.9 * s)
    star(d, cx + 0.9 * s, cy - 0.85 * s, 0.28 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.18 * s, SKY)


def _p_prefix_suf_ance(d, cx, cy, s):
    """-ance thumbnail: a balanced scale (a state of being) + star."""
    scale(d, cx, cy + 0.15 * s, 0.85 * s)
    star(d, cx, cy - 0.85 * s, 0.3 * s)
    coin(d, cx - 0.85 * s, cy + 0.25 * s, 0.2 * s)
    coin(d, cx + 0.85 * s, cy + 0.25 * s, 0.2 * s)


def _p_prefix_suf_ant(d, cx, cy, s):
    """-ant thumbnail: a figure with a gold star (the one who does)."""
    figure(d, cx, cy + 0.2 * s, 0.85 * s, WHITE)
    _smile(d, cx, cy + 0.2 * s, 0.85 * s)
    star(d, cx + 0.9 * s, cy - 0.8 * s, 0.3 * s)
    star(d, cx - 1.0 * s, cy - 0.75 * s, 0.18 * s, SKY)


# ------------------------------------------------------------------ registry
PICTOS = {
    # -ize (22)
    'realize': _w_realize, 'organize': _w_organize,
    'apologize': _w_apologize, 'recognize': _w_recognize,
    'memorize': _w_memorize, 'modernize': _w_modernize,
    'specialize': _w_specialize, 'criticize': _w_criticize,
    'summarize': _w_summarize, 'visualize': _w_visualize,
    'equalize': _w_equalize, 'finalize': _w_finalize,
    'authorize': _w_authorize, 'maximize': _w_maximize,
    'minimize': _w_minimize, 'privatize': _w_privatize,
    'civilize': _w_civilize, 'fertilize': _w_fertilize,
    'sterilize': _w_sterilize, 'sympathize': _w_sympathize,
    'emphasize': _w_emphasize, 'advertise': _w_advertise,
    # -ance (23)
    'chance': _w_chance, 'importance': _w_importance,
    'difference': _w_difference, 'distance': _w_distance,
    'appearance': _w_appearance, 'entrance': _w_entrance,
    'balance': _w_balance, 'performance': _w_performance,
    'assistance': _w_assistance, 'attendance': _w_attendance,
    'guidance': _w_guidance, 'insurance': _w_insurance,
    'acceptance': _w_acceptance, 'existence': _w_existence,
    'silence': _w_silence, 'patience': _w_patience,
    'confidence': _w_confidence, 'independence': _w_independence,
    'reference': _w_reference, 'preference': _w_preference,
    'evidence': _w_evidence, 'audience': _w_audience,
    'science': _w_science,
    # -ant (23)
    'student': _w_student, 'assistant': _w_assistant,
    'patient': _w_patient, 'accountant': _w_accountant,
    'servant': _w_servant, 'immigrant': _w_immigrant,
    'participant': _w_participant, 'applicant': _w_applicant,
    'consultant': _w_consultant, 'merchant': _w_merchant,
    'resident': _w_resident, 'president': _w_president,
    'agent': _w_agent, 'client': _w_client,
    'opponent': _w_opponent, 'correspondent': _w_correspondent,
    'attendant': _w_attendant, 'inhabitant': _w_inhabitant,
    'detergent': _w_detergent, 'deodorant': _w_deodorant,
    'coolant': _w_coolant, 'pollutant': _w_pollutant,
    'solvent': _w_solvent,
    # thumbnails (3)
    'prefix-suf-ize': _p_prefix_suf_ize,
    'prefix-suf-ance': _p_prefix_suf_ance,
    'prefix-suf-ant': _p_prefix_suf_ant,
}
