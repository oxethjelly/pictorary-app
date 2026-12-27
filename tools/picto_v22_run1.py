#!/usr/bin/env python3
"""Pictograms for Pictorary — Batch 8 Run 8A: 準2級 new roots
vis- / phon- / aqua- / audi- / sci- / techn- (97 words + 6 thumbnails).

Style: same flat pictogram style as picto_v21_run1 (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
small gold dots / plus marks are used as accents instead.

Meanings follow tools/batch8-run1-clean.json words[].meaning.
Hard-to-picture abstract words use a simple concrete symbol, object
or diagram/arrow motif, never blank. Near-synonyms are told apart
by a different motif (e.g. vision = eye + check, view = eye + sea).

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


def _dot(d, cx, cy, r, color=GOLD):
    """Small filled accent dot (replaces star accents)."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


def _bolt(d, cx, cy, s, color=GOLD):
    d.polygon([(cx - 0.15 * s, cy - 0.55 * s), (cx + 0.3 * s, cy - 0.55 * s),
               (cx + 0.05 * s, cy - 0.05 * s), (cx + 0.35 * s, cy - 0.05 * s),
               (cx - 0.25 * s, cy + 0.55 * s), (cx - 0.02 * s, cy + 0.05 * s),
               (cx - 0.3 * s, cy + 0.05 * s)], fill=color)


def _bars(d, cx, cy, s, heights=(0.5, 0.9, 0.7), color=GOLD):
    """Small bar chart, three bars."""
    for i, h in enumerate(heights):
        x = cx + (i - 1) * 0.55 * s
        d.rectangle([x - 0.2 * s, cy + 0.5 * s - h * s,
                     x + 0.2 * s, cy + 0.5 * s], fill=color)
    d.line([(cx - 0.9 * s, cy + 0.5 * s), (cx + 0.9 * s, cy + 0.5 * s)],
           fill=WHITE, width=6)


def _flask(d, cx, cy, s, color=SKY):
    """Erlenmeyer flask with liquid."""
    d.polygon([(cx - 0.15 * s, cy - 0.9 * s), (cx + 0.15 * s, cy - 0.9 * s),
               (cx + 0.7 * s, cy + 0.7 * s), (cx - 0.7 * s, cy + 0.7 * s)],
              outline=color, width=7)
    d.polygon([(cx - 0.45 * s, cy + 0.15 * s), (cx + 0.45 * s, cy + 0.15 * s),
               (cx + 0.6 * s, cy + 0.6 * s), (cx - 0.6 * s, cy + 0.6 * s)],
              fill=color)


def _speaker(d, cx, cy, s, color=WHITE):
    """A loudspeaker: box + cone, facing right."""
    d.rectangle([cx - 0.55 * s, cy - 0.3 * s, cx - 0.2 * s, cy + 0.3 * s],
                fill=color)
    d.polygon([(cx - 0.2 * s, cy - 0.55 * s), (cx + 0.55 * s, cy - 0.85 * s),
               (cx + 0.55 * s, cy + 0.85 * s), (cx - 0.2 * s, cy + 0.55 * s)],
              fill=color)
    d.ellipse([cx + 0.15 * s, cy - 0.25 * s, cx + 0.55 * s, cy + 0.25 * s],
              fill=NAVY)
    d.ellipse([cx + 0.28 * s, cy - 0.12 * s, cx + 0.42 * s, cy + 0.12 * s],
              fill=GOLD)


def _ear(d, cx, cy, s, color=WHITE):
    """A simple ear: outer C arc + inner arc."""
    d.arc([cx - 0.55 * s, cy - 0.8 * s, cx + 0.55 * s, cy + 0.8 * s],
          start=300, end=240, fill=color, width=9)
    d.arc([cx - 0.3 * s, cy - 0.45 * s, cx + 0.3 * s, cy + 0.45 * s],
          start=300, end=180, fill=color, width=7)
    _dot(d, cx - 0.1 * s, cy + 0.1 * s, 0.09 * s, color)


def _tank(d, cx, cy, s, color=WHITE, water=SKY):
    """A fish tank: glass box with water level."""
    d.rectangle([cx - 0.9 * s, cy - 0.6 * s, cx + 0.9 * s, cy + 0.7 * s],
                outline=color, width=7)
    d.rectangle([cx - 0.82 * s, cy + 0.05 * s, cx + 0.82 * s, cy + 0.62 * s],
                fill=water)
    d.line([(cx - 0.9 * s, cy + 0.7 * s), (cx + 0.9 * s, cy + 0.7 * s)],
           fill=color, width=7)


def _atom(d, cx, cy, s, color=SKY):
    """An atom: nucleus + two orbit rings."""
    d.ellipse([cx - 0.8 * s, cy - 0.8 * s, cx + 0.8 * s, cy + 0.8 * s],
              outline=color, width=6)
    d.ellipse([cx - 0.8 * s, cy - 0.35 * s, cx + 0.8 * s, cy + 0.35 * s],
              outline=GOLD, width=6)
    _dot(d, cx, cy, 0.22 * s, RED)


def _mic(d, cx, cy, s, color=WHITE):
    """A microphone: round head + stand."""
    d.ellipse([cx - 0.4 * s, cy - 0.85 * s, cx + 0.4 * s, cy - 0.05 * s],
              fill=color)
    d.line([(cx - 0.25 * s, cy - 0.45 * s), (cx + 0.25 * s, cy - 0.45 * s)],
           fill=NAVY, width=5)
    d.line([(cx, cy - 0.05 * s), (cx, cy + 0.85 * s)], fill=color, width=8)


def _mountain(d, cx, cy, s, color=WHITE):
    d.polygon([(cx - 0.9 * s, cy + 0.8 * s), (cx, cy - 0.8 * s),
               (cx + 0.9 * s, cy + 0.8 * s)], fill=color)
    d.polygon([(cx - 0.25 * s, cy - 0.55 * s), (cx, cy - 0.8 * s),
               (cx + 0.25 * s, cy - 0.55 * s), (cx, cy - 0.3 * s)],
              fill=SKY)


def _head(d, cx, cy, s, color=WHITE):
    """A plain head circle (no face) for abstract 'mind' words."""
    d.ellipse([cx - 0.55 * s, cy - 0.55 * s, cx + 0.55 * s, cy + 0.55 * s],
              fill=color)


# ------------------------------------------------------------------ vis-
def _w_visit(d, cx, cy, s):
    # going to see someone: a figure + arrow + a house
    figure(d, cx - 0.75 * s, cy + 0.15 * s, 0.55 * s, WHITE)
    arrow_right(d, cx - 0.15 * s, cx + 0.35 * s, cy - 0.1 * s, GOLD, 8)
    house(d, cx + 0.75 * s, cy + 0.15 * s, 0.55 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_view(d, cx, cy, s):
    # a view: an eye above a sea + mountain landscape
    eye(d, cx, cy - 0.55 * s, 0.55 * s, WHITE)
    _mountain(d, cx - 0.55 * s, cy + 0.45 * s, 0.5 * s, WHITE)
    waves(d, cx + 0.55 * s, cy + 0.55 * s, 0.45 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_video(d, cx, cy, s):
    # a video: a screen with a play triangle
    d.rounded_rectangle([cx - 0.95 * s, cy - 0.65 * s, cx + 0.95 * s,
                         cy + 0.65 * s], radius=int(0.12 * s), outline=WHITE,
                        width=8)
    d.polygon([(cx - 0.25 * s, cy - 0.35 * s), (cx - 0.25 * s, cy + 0.35 * s),
               (cx + 0.4 * s, cy)], fill=GOLD)
    d.line([(cx - 0.95 * s, cy + 0.85 * s), (cx + 0.95 * s, cy + 0.85 * s)],
           fill=WHITE, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_vision(d, cx, cy, s):
    # good eyesight: an eye + a green check
    eye(d, cx - 0.15 * s, cy - 0.1 * s, 0.75 * s, WHITE)
    check(d, cx + 0.75 * s, cy + 0.6 * s, 0.35 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_advisor(d, cx, cy, s):
    # one who advises: a figure + a speech bubble with a check
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.3 * s, 0.6 * s)
    speech(d, cx + 0.65 * s, cy - 0.45 * s, 0.4 * s, SKY)
    check(d, cx + 0.65 * s, cy - 0.45 * s, 0.18 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_supervisor(d, cx, cy, s):
    # one who watches from above: an eye over two figures
    eye(d, cx, cy - 0.6 * s, 0.45 * s, GOLD)
    fig2(d, cx, cy + 0.35 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_television(d, cx, cy, s):
    # far-seeing device: a TV + radio waves
    tv(d, cx, cy + 0.15 * s, 0.7 * s, WHITE)
    waves(d, cx, cy - 0.75 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_overview(d, cx, cy, s):
    # a summary seen from above: an eye over a document
    eye(d, cx, cy - 0.6 * s, 0.45 * s, WHITE)
    doc(d, cx, cy + 0.35 * s, 0.55 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_visual(d, cx, cy, s):
    # of sight: an eye + a bar chart
    eye(d, cx - 0.15 * s, cy - 0.45 * s, 0.55 * s, WHITE)
    _bars(d, cx, cy + 0.45 * s, 0.4 * s, (0.5, 0.9, 0.7), SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_evident(d, cx, cy, s):
    # obvious, clear to see: an eye + a bright sun
    eye(d, cx - 0.25 * s, cy + 0.15 * s, 0.65 * s, WHITE)
    sun(d, cx + 0.7 * s, cy - 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_envy(d, cx, cy, s):
    # looking with ill will: a figure frowning at a trophy
    figure(d, cx - 0.6 * s, cy + 0.2 * s, 0.55 * s, WHITE)
    _frown(d, cx - 0.6 * s, cy + 0.2 * s, 0.55 * s)
    trophy(d, cx + 0.6 * s, cy + 0.1 * s, 0.55 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GREEN)


def _w_viewpoint(d, cx, cy, s):
    # a point of view: an eye + a target
    eye(d, cx - 0.2 * s, cy - 0.35 * s, 0.6 * s, WHITE)
    target(d, cx + 0.55 * s, cy + 0.5 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_visor(d, cx, cy, s):
    # a sun visor: a cap dome + a wide brim
    d.pieslice([cx - 0.7 * s, cy - 0.7 * s, cx + 0.7 * s, cy + 0.7 * s],
               180, 360, fill=WHITE)
    d.rectangle([cx - 1.05 * s, cy - 0.05 * s, cx + 1.05 * s, cy + 0.25 * s],
                fill=GOLD)
    d.rectangle([cx - 0.7 * s, cy + 0.25 * s, cx + 0.7 * s, cy + 0.4 * s],
                fill=WHITE)
    sun(d, cx + 0.75 * s, cy - 0.7 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_revise(d, cx, cy, s):
    # look again and fix: a document + a pencil + a return arrow
    doc(d, cx - 0.2 * s, cy + 0.1 * s, 0.6 * s, WHITE)
    pencil(d, cx + 0.65 * s, cy + 0.35 * s, 0.45 * s, GOLD)
    d.arc([cx - 0.9 * s, cy - 1.0 * s, cx + 0.1 * s, cy - 0.1 * s],
          start=180, end=360, fill=SKY, width=8)
    d.polygon([(cx + 0.1 * s, cy - 0.55 * s), (cx + 0.1 * s, cy - 0.1 * s),
               (cx + 0.45 * s, cy - 0.32 * s)], fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ phon-
def _w_headphones(d, cx, cy, s):
    # headphones: a band over the head + two ear cups
    d.arc([cx - 0.85 * s, cy - 0.75 * s, cx + 0.85 * s, cy + 0.55 * s],
          start=180, end=360, fill=WHITE, width=10)
    d.rounded_rectangle([cx - 1.1 * s, cy - 0.1 * s, cx - 0.55 * s,
                         cy + 0.75 * s], radius=int(0.12 * s), fill=GOLD)
    d.rounded_rectangle([cx + 0.55 * s, cy - 0.1 * s, cx + 1.1 * s,
                         cy + 0.75 * s], radius=int(0.12 * s), fill=GOLD)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, SKY)


def _w_telephone(d, cx, cy, s):
    # an old telephone: handset over a base + sound waves
    d.rounded_rectangle([cx - 0.7 * s, cy + 0.3 * s, cx + 0.7 * s,
                         cy + 0.8 * s], radius=int(0.1 * s), fill=WHITE)
    d.arc([cx - 0.75 * s, cy - 0.75 * s, cx + 0.75 * s, cy + 0.25 * s],
          start=180, end=360, fill=GOLD, width=10)
    d.ellipse([cx - 0.85 * s, cy - 0.35 * s, cx - 0.45 * s, cy + 0.05 * s],
              fill=GOLD)
    d.ellipse([cx + 0.45 * s, cy - 0.35 * s, cx + 0.85 * s, cy + 0.05 * s],
              fill=GOLD)
    waves(d, cx, cy - 0.85 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_phonetic(d, cx, cy, s):
    # sound spelling: a speech bubble + sound waves
    speech(d, cx - 0.2 * s, cy - 0.15 * s, 0.65 * s, WHITE)
    waves(d, cx + 0.75 * s, cy - 0.5 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_saxophone(d, cx, cy, s):
    # a saxophone: a curved tube + a flared bell
    d.arc([cx - 0.6 * s, cy - 0.9 * s, cx + 0.6 * s, cy + 0.5 * s],
          start=0, end=270, fill=GOLD, width=12)
    d.polygon([(cx + 0.35 * s, cy + 0.35 * s), (cx + 0.85 * s, cy + 0.1 * s),
               (cx + 0.85 * s, cy + 0.75 * s), (cx + 0.35 * s, cy + 0.55 * s)],
              fill=GOLD)
    d.line([(cx - 0.6 * s, cy - 0.3 * s), (cx - 0.35 * s, cy - 0.3 * s)],
           fill=WHITE, width=8)
    music_note(d, cx - 0.75 * s, cy - 0.75 * s, 0.3 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_xylophone(d, cx, cy, s):
    # a xylophone: wooden bars in a row + two mallets
    for i, h in enumerate((0.5, 0.65, 0.8, 0.65, 0.5)):
        x = cx + (i - 2) * 0.4 * s
        d.rectangle([x - 0.17 * s, cy + 0.3 * s - h * s,
                     x + 0.17 * s, cy + 0.3 * s], fill=ORANGE)
    d.line([(cx - 0.7 * s, cy + 0.55 * s), (cx - 0.35 * s, cy - 0.35 * s)],
           fill=WHITE, width=7)
    d.line([(cx + 0.7 * s, cy + 0.55 * s), (cx + 0.35 * s, cy - 0.35 * s)],
           fill=WHITE, width=7)
    _dot(d, cx - 0.35 * s, cy - 0.35 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.35 * s, cy - 0.35 * s, 0.1 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_gramophone(d, cx, cy, s):
    # an old record player: a big horn + a disc
    d.polygon([(cx - 0.35 * s, cy - 0.55 * s), (cx + 0.35 * s, cy - 0.55 * s),
               (cx + 0.95 * s, cy - 1.0 * s), (cx + 0.95 * s, cy - 0.1 * s)],
              fill=GOLD)
    d.ellipse([cx - 0.75 * s, cy + 0.15 * s, cx + 0.75 * s, cy + 0.85 * s],
              fill=WHITE)
    d.ellipse([cx - 0.35 * s, cy + 0.35 * s, cx + 0.35 * s, cy + 0.65 * s],
              fill=NAVY)
    _dot(d, cx, cy + 0.5 * s, 0.08 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_earphone(d, cx, cy, s):
    # earphones: two earbuds joined by a U-shaped cord
    d.ellipse([cx - 0.9 * s, cy - 0.6 * s, cx - 0.35 * s, cy - 0.05 * s],
              fill=WHITE)
    d.ellipse([cx + 0.35 * s, cy - 0.6 * s, cx + 0.9 * s, cy - 0.05 * s],
              fill=WHITE)
    _dot(d, cx - 0.62 * s, cy - 0.32 * s, 0.08 * s, NAVY)
    _dot(d, cx + 0.62 * s, cy - 0.32 * s, 0.08 * s, NAVY)
    d.line([(cx - 0.62 * s, cy - 0.05 * s), (cx - 0.62 * s, cy + 0.55 * s)],
           fill=GOLD, width=7)
    d.line([(cx + 0.62 * s, cy - 0.05 * s), (cx + 0.62 * s, cy + 0.55 * s)],
           fill=GOLD, width=7)
    d.arc([cx - 0.62 * s, cy + 0.0 * s, cx + 0.62 * s, cy + 1.1 * s],
          start=0, end=180, fill=GOLD, width=8)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, SKY)


def _w_smartphone(d, cx, cy, s):
    # a smartphone: a handset with a glowing screen
    d.rounded_rectangle([cx - 0.55 * s, cy - 0.95 * s, cx + 0.55 * s,
                         cy + 0.95 * s], radius=int(0.15 * s), fill=WHITE)
    d.rectangle([cx - 0.4 * s, cy - 0.7 * s, cx + 0.4 * s, cy + 0.6 * s],
                fill=SKY)
    _dot(d, cx - 0.2 * s, cy - 0.35 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.2 * s, cy - 0.35 * s, 0.09 * s, GOLD)
    _dot(d, cx - 0.2 * s, cy + 0.05 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.2 * s, cy + 0.05 * s, 0.09 * s, GOLD)
    _dot(d, cx, cy + 0.8 * s, 0.08 * s, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_phonics(d, cx, cy, s):
    # learning sounds with letters: a book + a speech bubble
    book(d, cx - 0.3 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    speech(d, cx + 0.6 * s, cy - 0.55 * s, 0.4 * s, GOLD)
    music_note(d, cx + 0.6 * s, cy - 0.55 * s, 0.18 * s, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_phonology(d, cx, cy, s):
    # the study of sound systems: a book + waves + dots
    book(d, cx - 0.15 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    waves(d, cx + 0.15 * s, cy - 0.6 * s, 0.35 * s, GOLD)
    dots(d, cx + 0.75 * s, cy + 0.55 * s, 0.2 * s, 3, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_polyphonic(d, cx, cy, s):
    # many voices together: a choir + three music notes
    fig3(d, cx, cy + 0.4 * s, 0.55 * s)
    music_note(d, cx - 0.7 * s, cy - 0.6 * s, 0.3 * s, GOLD)
    music_note(d, cx, cy - 0.85 * s, 0.3 * s, SKY)
    music_note(d, cx + 0.7 * s, cy - 0.6 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cacophony(d, cx, cy, s):
    # bad, clashing sounds: jumbled notes + a red X
    music_note(d, cx - 0.6 * s, cy - 0.5 * s, 0.35 * s, WHITE)
    music_note(d, cx + 0.55 * s, cy - 0.55 * s, 0.35 * s, ORANGE)
    music_note(d, cx, cy + 0.35 * s, 0.35 * s, SKY)
    redx(d, cx + 0.75 * s, cy + 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dictaphone(d, cx, cy, s):
    # a dictation recorder: a microphone + a recorder box
    _mic(d, cx - 0.45 * s, cy - 0.1 * s, 0.55 * s, WHITE)
    d.rounded_rectangle([cx + 0.15 * s, cy - 0.1 * s, cx + 0.95 * s,
                         cy + 0.7 * s], radius=int(0.1 * s), fill=SKY)
    _dot(d, cx + 0.55 * s, cy + 0.3 * s, 0.12 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_phonograph(d, cx, cy, s):
    # Edison's cylinder player: a horn + a cylinder
    d.polygon([(cx - 0.3 * s, cy - 0.7 * s), (cx + 0.3 * s, cy - 0.7 * s),
               (cx + 0.9 * s, cy - 1.0 * s), (cx + 0.9 * s, cy - 0.4 * s)],
              fill=GOLD)
    d.rounded_rectangle([cx - 0.85 * s, cy + 0.1 * s, cx + 0.65 * s,
                         cy + 0.7 * s], radius=int(0.12 * s), fill=WHITE)
    d.line([(cx - 0.85 * s, cy + 0.4 * s), (cx + 0.65 * s, cy + 0.4 * s)],
           fill=NAVY, width=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_radiotelephone(d, cx, cy, s):
    # a wireless phone: a handset + an antenna + radio waves
    phone(d, cx - 0.1 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    d.line([(cx + 0.55 * s, cy - 0.4 * s), (cx + 0.85 * s, cy - 0.9 * s)],
           fill=GOLD, width=7)
    _dot(d, cx + 0.85 * s, cy - 0.9 * s, 0.09 * s, RED)
    waves(d, cx + 0.75 * s, cy - 0.35 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_symphonic(d, cx, cy, s):
    # of a symphony: a big music note + a conductor's figure
    music_note(d, cx + 0.45 * s, cy - 0.4 * s, 0.55 * s, GOLD)
    figure(d, cx - 0.6 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    d.line([(cx - 0.6 * s, cy - 0.1 * s), (cx - 0.1 * s, cy - 0.55 * s)],
           fill=WHITE, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)

# ------------------------------------------------------------------ aqua-
def _w_aquarium(d, cx, cy, s):
    # a water tank with a fish inside
    _tank(d, cx, cy + 0.1 * s, 0.8 * s)
    fish(d, cx - 0.1 * s, cy + 0.15 * s, 0.45 * s, ORANGE)
    _dot(d, cx + 0.5 * s, cy - 0.15 * s, 0.06 * s, WHITE)
    _dot(d, cx + 0.65 * s, cy - 0.3 * s, 0.05 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aquatic(d, cx, cy, s):
    # living in water: a fish over waves
    fish(d, cx, cy - 0.3 * s, 0.6 * s, SKY)
    waves(d, cx, cy + 0.55 * s, 0.7 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aqueduct(d, cx, cy, s):
    # a bridge carrying water: arches + a channel with a drop
    bridge(d, cx, cy + 0.35 * s, 0.7 * s, WHITE)
    d.rectangle([cx - 0.95 * s, cy - 0.45 * s, cx + 0.95 * s, cy - 0.2 * s],
                fill=SKY)
    drop(d, cx + 0.6 * s, cy - 0.7 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aquamarine(d, cx, cy, s):
    # a sea-blue gem: a ring with an aqua stone
    ring(d, cx, cy + 0.35 * s, 0.7 * s, GOLD, 9)
    d.polygon([(cx - 0.3 * s, cy - 0.35 * s), (cx + 0.3 * s, cy - 0.35 * s),
               (cx + 0.45 * s, cy - 0.75 * s), (cx - 0.45 * s, cy - 0.75 * s)],
              fill=SKY)
    d.polygon([(cx - 0.3 * s, cy - 0.35 * s), (cx + 0.3 * s, cy - 0.35 * s),
               (cx, cy + 0.05 * s)], fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aquarelle(d, cx, cy, s):
    # a watercolour painting: a brush + a paint drop + a frame
    d.line([(cx - 0.5 * s, cy - 0.8 * s), (cx - 0.1 * s, cy + 0.1 * s)],
           fill=ORANGE, width=9)
    d.polygon([(cx - 0.2 * s, cy + 0.1 * s), (cx, cy + 0.1 * s),
               (cx - 0.1 * s, cy + 0.5 * s)], fill=NAVY)
    drop(d, cx + 0.55 * s, cy - 0.55 * s, 0.3 * s, SKY)
    d.rectangle([cx - 0.85 * s, cy + 0.55 * s, cx + 0.85 * s, cy + 0.85 * s],
                outline=WHITE, width=6)
    d.rectangle([cx - 0.7 * s, cy + 0.62 * s, cx + 0.7 * s, cy + 0.78 * s],
                fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aquaculture(d, cx, cy, s):
    # farming in water: fish in a pond + a sprout
    d.ellipse([cx - 0.95 * s, cy + 0.1 * s, cx + 0.95 * s, cy + 0.85 * s],
              fill=SKY)
    fish(d, cx - 0.3 * s, cy + 0.45 * s, 0.4 * s, ORANGE)
    sprout(d, cx + 0.55 * s, cy - 0.35 * s, 0.45 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aquaplane(d, cx, cy, s):
    # a board skimming over water: a board + speed lines + waves
    d.polygon([(cx - 0.9 * s, cy + 0.1 * s), (cx + 0.9 * s, cy + 0.1 * s),
               (cx + 0.6 * s, cy + 0.35 * s), (cx - 0.6 * s, cy + 0.35 * s)],
              fill=GOLD)
    wind_lines(d, cx, cy - 0.35 * s, 0.6 * s, 1, WHITE)
    waves(d, cx, cy + 0.65 * s, 0.7 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aquanaut(d, cx, cy, s):
    # one who lives under water: a diver with a tank + bubbles
    figure(d, cx - 0.2 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    d.rounded_rectangle([cx - 0.85 * s, cy - 0.35 * s, cx - 0.55 * s,
                         cy + 0.45 * s], radius=int(0.1 * s), fill=SKY)
    _dot(d, cx + 0.55 * s, cy - 0.5 * s, 0.07 * s, WHITE)
    _dot(d, cx + 0.7 * s, cy - 0.7 * s, 0.05 * s, WHITE)
    _dot(d, cx + 0.4 * s, cy - 0.75 * s, 0.05 * s, WHITE)
    waves(d, cx, cy + 0.85 * s, 0.6 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aqua(d, cx, cy, s):
    # the colour of water: a big drop + a colour swatch
    drop(d, cx - 0.25 * s, cy - 0.25 * s, 0.7 * s, SKY)
    d.rectangle([cx + 0.35 * s, cy + 0.15 * s, cx + 0.95 * s, cy + 0.75 * s],
                fill=SKY)
    d.rectangle([cx + 0.35 * s, cy + 0.15 * s, cx + 0.95 * s, cy + 0.75 * s],
                outline=WHITE, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aquifer(d, cx, cy, s):
    # a water-bearing layer: ground layers + a well + a drop below
    d.rectangle([cx - 0.95 * s, cy - 0.6 * s, cx + 0.95 * s, cy - 0.2 * s],
                fill=GREEN)
    d.rectangle([cx - 0.95 * s, cy - 0.2 * s, cx + 0.95 * s, cy + 0.2 * s],
                fill=ORANGE)
    d.rectangle([cx - 0.95 * s, cy + 0.2 * s, cx + 0.95 * s, cy + 0.6 * s],
                fill=SKY)
    d.rectangle([cx - 0.15 * s, cy - 0.9 * s, cx + 0.15 * s, cy + 0.6 * s],
                outline=WHITE, width=7)
    drop(d, cx, cy + 0.8 * s, 0.22 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aquatint(d, cx, cy, s):
    # a water-toned print: a framed picture + a drop
    d.rectangle([cx - 0.85 * s, cy - 0.75 * s, cx + 0.85 * s, cy + 0.75 * s],
                outline=GOLD, width=8)
    waves(d, cx, cy + 0.1 * s, 0.55 * s, SKY)
    drop(d, cx + 0.55 * s, cy - 0.5 * s, 0.22 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aquiform(d, cx, cy, s):
    # water-shaped: a drop morphing into a wavy form
    drop(d, cx - 0.35 * s, cy - 0.3 * s, 0.55 * s, SKY)
    arrow_right(d, cx + 0.1 * s, cx + 0.55 * s, cy - 0.1 * s, GOLD, 7)
    waves(d, cx + 0.6 * s, cy + 0.45 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aquacade(d, cx, cy, s):
    # a water show: a pool + a diving figure + rings
    d.ellipse([cx - 0.95 * s, cy + 0.35 * s, cx + 0.95 * s, cy + 0.9 * s],
              fill=SKY)
    figure(d, cx - 0.3 * s, cy - 0.25 * s, 0.5 * s, WHITE)
    ring(d, cx + 0.55 * s, cy - 0.45 * s, 0.3 * s, GOLD, 7)
    ring(d, cx + 0.55 * s, cy + 0.1 * s, 0.22 * s, ORANGE, 6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aqueductal(d, cx, cy, s):
    # of an aqueduct: a single stone arch + a water channel
    d.arc([cx - 0.7 * s, cy - 0.5 * s, cx + 0.7 * s, cy + 0.7 * s],
          180, 360, fill=WHITE, width=10)
    d.line([(cx - 0.7 * s, cy + 0.1 * s), (cx - 0.7 * s, cy + 0.85 * s)],
           fill=WHITE, width=10)
    d.line([(cx + 0.7 * s, cy + 0.1 * s), (cx + 0.7 * s, cy + 0.85 * s)],
           fill=WHITE, width=10)
    d.rectangle([cx - 0.95 * s, cy - 0.75 * s, cx + 0.95 * s, cy - 0.5 * s],
                fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aquaticity(d, cx, cy, s):
    # ability to be active in water: a fish + a gauge arrow
    fish(d, cx - 0.15 * s, cy - 0.3 * s, 0.55 * s, SKY)
    arrow_both(d, cx - 0.8 * s, cx + 0.8 * s, cy + 0.55 * s, GOLD, 7)
    waves(d, cx, cy + 0.85 * s, 0.5 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aquaponic(d, cx, cy, s):
    # fish + plants grown together: a tank with a fish and a sprout
    _tank(d, cx, cy + 0.1 * s, 0.8 * s)
    fish(d, cx - 0.25 * s, cy + 0.35 * s, 0.35 * s, ORANGE)
    sprout(d, cx + 0.45 * s, cy - 0.05 * s, 0.4 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aquarobics(d, cx, cy, s):
    # aerobics in water: a figure with raised arms over waves
    figure(d, cx, cy - 0.15 * s, 0.6 * s, WHITE)
    d.line([(cx - 0.28 * s, cy - 0.25 * s), (cx - 0.6 * s, cy - 0.8 * s)],
           fill=WHITE, width=7)
    d.line([(cx + 0.28 * s, cy - 0.25 * s), (cx + 0.6 * s, cy - 0.8 * s)],
           fill=WHITE, width=7)
    waves(d, cx, cy + 0.7 * s, 0.7 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ audi-
def _w_audio(d, cx, cy, s):
    # sound to hear: a speaker + sound waves
    _speaker(d, cx - 0.15 * s, cy, 0.7 * s, WHITE)
    waves(d, cx + 0.85 * s, cy, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_audit(d, cx, cy, s):
    # a formal check: a clipboard + a check + an ear
    clipboard(d, cx - 0.2 * s, cy + 0.1 * s, 0.65 * s, WHITE)
    check(d, cx - 0.2 * s, cy + 0.1 * s, 0.3 * s, GREEN)
    _ear(d, cx + 0.7 * s, cy - 0.5 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_audition(d, cx, cy, s):
    # a try-out performance: a figure singing into a mic
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _mic(d, cx + 0.5 * s, cy - 0.1 * s, 0.5 * s, GOLD)
    music_note(d, cx + 0.85 * s, cy - 0.75 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_auditorium(d, cx, cy, s):
    # a hall for listening: a stage + rows of seats
    d.rectangle([cx - 0.9 * s, cy - 0.7 * s, cx + 0.9 * s, cy - 0.35 * s],
                fill=GOLD)
    fig3(d, cx, cy + 0.35 * s, 0.6 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_inaudible(d, cx, cy, s):
    # cannot be heard: a speaker + a red X over the waves
    _speaker(d, cx - 0.25 * s, cy, 0.6 * s, WHITE)
    waves(d, cx + 0.7 * s, cy, 0.25 * s, SKY)
    redx(d, cx + 0.7 * s, cy, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_audiobook(d, cx, cy, s):
    # a book you listen to: a book + sound waves
    book(d, cx - 0.25 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    waves(d, cx + 0.65 * s, cy - 0.45 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_audiovisual(d, cx, cy, s):
    # hearing + seeing: an eye + a speaker
    eye(d, cx - 0.35 * s, cy - 0.4 * s, 0.5 * s, WHITE)
    _speaker(d, cx + 0.35 * s, cy + 0.35 * s, 0.5 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_auditory(d, cx, cy, s):
    # of hearing: an ear + sound waves
    _ear(d, cx - 0.2 * s, cy, 0.7 * s, WHITE)
    waves(d, cx + 0.75 * s, cy - 0.2 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_auditor(d, cx, cy, s):
    # one who checks accounts: a figure + a clipboard + a coin
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    clipboard(d, cx + 0.45 * s, cy + 0.2 * s, 0.45 * s, SKY)
    coin(d, cx + 0.7 * s, cy - 0.55 * s, 0.28 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_audiometer(d, cx, cy, s):
    # a hearing meter: a dial + a needle + an earbud
    ring(d, cx, cy - 0.1 * s, 0.7 * s, WHITE, 8)
    d.line([(cx, cy - 0.1 * s), (cx + 0.45 * s, cy - 0.55 * s)],
           fill=RED, width=8)
    _dot(d, cx, cy - 0.1 * s, 0.1 * s, GOLD)
    _ear(d, cx + 0.75 * s, cy + 0.6 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_audiometry(d, cx, cy, s):
    # measuring hearing: a chart + an ear
    _bars(d, cx - 0.25 * s, cy - 0.2 * s, 0.45 * s, (0.4, 0.8, 0.6), SKY)
    _ear(d, cx + 0.65 * s, cy + 0.45 * s, 0.4 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_audibility(d, cx, cy, s):
    # how well sound is heard: a speaker + level bars
    _speaker(d, cx - 0.4 * s, cy, 0.55 * s, WHITE)
    _bars(d, cx + 0.55 * s, cy + 0.1 * s, 0.35 * s, (0.4, 0.8, 1.0), GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_audiocassette(d, cx, cy, s):
    # a cassette tape: a case + two reels
    d.rounded_rectangle([cx - 0.9 * s, cy - 0.55 * s, cx + 0.9 * s,
                         cy + 0.55 * s], radius=int(0.1 * s), fill=WHITE)
    d.ellipse([cx - 0.55 * s, cy - 0.25 * s, cx - 0.05 * s, cy + 0.25 * s],
              outline=NAVY, width=6)
    d.ellipse([cx + 0.05 * s, cy - 0.25 * s, cx + 0.55 * s, cy + 0.25 * s],
              outline=NAVY, width=6)
    _dot(d, cx - 0.3 * s, cy, 0.07 * s, GOLD)
    _dot(d, cx + 0.3 * s, cy, 0.07 * s, GOLD)
    music_note(d, cx + 0.7 * s, cy - 0.75 * s, 0.25 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_audial(d, cx, cy, s):
    # of hearing: an ear + a green check
    _ear(d, cx - 0.15 * s, cy, 0.7 * s, WHITE)
    check(d, cx + 0.7 * s, cy + 0.55 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_auditive(d, cx, cy, s):
    # of hearing: an ear + a music note
    _ear(d, cx - 0.25 * s, cy + 0.1 * s, 0.65 * s, WHITE)
    music_note(d, cx + 0.65 * s, cy - 0.55 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_audiology(d, cx, cy, s):
    # the study of hearing: a book + an ear
    book(d, cx - 0.25 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _ear(d, cx + 0.6 * s, cy - 0.5 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_audiophile(d, cx, cy, s):
    # one who loves good sound: a figure + a heart + a speaker
    figure(d, cx - 0.45 * s, cy + 0.3 * s, 0.55 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.3 * s, 0.55 * s)
    heart(d, cx + 0.15 * s, cy - 0.55 * s, 0.3 * s, RED)
    _speaker(d, cx + 0.65 * s, cy + 0.35 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ sci-
def _w_conscience(d, cx, cy, s):
    # inner knowing of right: a heart + a light bulb
    heart(d, cx - 0.2 * s, cy + 0.2 * s, 0.6 * s, RED)
    bulb(d, cx + 0.55 * s, cy - 0.55 * s, 0.45 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_conscious(d, cx, cy, s):
    # aware: a figure + a lit bulb above the head
    figure(d, cx, cy + 0.3 * s, 0.6 * s, WHITE)
    bulb(d, cx, cy - 0.6 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_subconscious(d, cx, cy, s):
    # below awareness: a figure above a line, a bulb below it
    figure(d, cx, cy - 0.35 * s, 0.5 * s, WHITE)
    d.line([(cx - 0.95 * s, cy + 0.15 * s), (cx + 0.95 * s, cy + 0.15 * s)],
           fill=GOLD, width=7)
    bulb(d, cx, cy + 0.6 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_unconscious(d, cx, cy, s):
    # awareness switched off: a figure lying down + a moon
    d.ellipse([cx - 0.85 * s, cy - 0.1 * s, cx - 0.35 * s, cy + 0.4 * s],
              fill=WHITE)
    d.rectangle([cx - 0.35 * s, cy + 0.1 * s, cx + 0.85 * s, cy + 0.4 * s],
                fill=WHITE)
    moon(d, cx + 0.65 * s, cy - 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_prescient(d, cx, cy, s):
    # knowing beforehand: an eye + a clock + a forward arrow
    eye(d, cx - 0.25 * s, cy - 0.45 * s, 0.5 * s, WHITE)
    clock(d, cx + 0.5 * s, cy + 0.4 * s, 0.45 * s, SKY)
    arrow_right(d, cx - 0.8 * s, cx + 0.8 * s, cy - 0.85 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_nescience(d, cx, cy, s):
    # not knowing: a head + a red X over a dim bulb
    _head(d, cx - 0.15 * s, cy - 0.1 * s, 0.6 * s, WHITE)
    bulb(d, cx + 0.65 * s, cy - 0.5 * s, 0.38 * s, SKY)
    redx(d, cx + 0.65 * s, cy - 0.5 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_conscientious(d, cx, cy, s):
    # working by conscience: a figure + a check + a heart
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    check(d, cx + 0.55 * s, cy - 0.2 * s, 0.35 * s, GREEN)
    heart(d, cx + 0.6 * s, cy + 0.55 * s, 0.25 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_bioscience(d, cx, cy, s):
    # the science of life: a flask + a sprout
    _flask(d, cx - 0.3 * s, cy + 0.1 * s, 0.6 * s, SKY)
    sprout(d, cx + 0.6 * s, cy - 0.4 * s, 0.45 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_geoscience(d, cx, cy, s):
    # the science of the Earth: a globe + a mountain
    globe(d, cx - 0.25 * s, cy - 0.2 * s, 0.55 * s, SKY)
    _mountain(d, cx + 0.5 * s, cy + 0.45 * s, 0.45 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_neuroscience(d, cx, cy, s):
    # the science of nerves: a head + a network of dots
    _head(d, cx, cy, 0.7 * s, WHITE)
    _dot(d, cx - 0.3 * s, cy - 0.2 * s, 0.08 * s, GOLD)
    _dot(d, cx + 0.3 * s, cy - 0.2 * s, 0.08 * s, RED)
    _dot(d, cx, cy + 0.25 * s, 0.08 * s, SKY)
    d.line([(cx - 0.3 * s, cy - 0.2 * s), (cx + 0.3 * s, cy - 0.2 * s)],
           fill=NAVY, width=5)
    d.line([(cx - 0.3 * s, cy - 0.2 * s), (cx, cy + 0.25 * s)],
           fill=NAVY, width=5)
    d.line([(cx + 0.3 * s, cy - 0.2 * s), (cx, cy + 0.25 * s)],
           fill=NAVY, width=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_conscience_stricken(d, cx, cy, s):
    # struck by conscience: a heart hit by a lightning bolt
    heart(d, cx - 0.15 * s, cy + 0.2 * s, 0.6 * s, RED)
    _bolt(d, cx + 0.6 * s, cy - 0.5 * s, 0.45 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_consciousness(d, cx, cy, s):
    # the state of being aware: a head + a bulb + radiating dots
    _head(d, cx, cy + 0.1 * s, 0.6 * s, WHITE)
    bulb(d, cx, cy - 0.7 * s, 0.35 * s, GOLD)
    _dot(d, cx - 0.8 * s, cy - 0.7 * s, 0.07 * s, SKY)
    _dot(d, cx + 0.8 * s, cy - 0.7 * s, 0.07 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_scientifically(d, cx, cy, s):
    # by scientific method: a flask + a check
    _flask(d, cx - 0.25 * s, cy, 0.65 * s, SKY)
    check(d, cx + 0.65 * s, cy + 0.5 * s, 0.35 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sciolism(d, cx, cy, s):
    # shallow knowledge shown off: a small bulb + a big speech bubble
    bulb(d, cx - 0.55 * s, cy - 0.3 * s, 0.3 * s, SKY)
    speech(d, cx + 0.4 * s, cy - 0.4 * s, 0.55 * s, WHITE)
    dots(d, cx + 0.4 * s, cy - 0.4 * s, 0.15 * s, 3, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_conscientiously(d, cx, cy, s):
    # in a conscientious way: a figure working + a check + a clock
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.55 * s, WHITE)
    check(d, cx + 0.45 * s, cy - 0.35 * s, 0.3 * s, GREEN)
    clock(d, cx + 0.55 * s, cy + 0.5 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_nescient(d, cx, cy, s):
    # not knowing: a figure + a red X over an empty book
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.55 * s, WHITE)
    book(d, cx + 0.5 * s, cy + 0.1 * s, 0.45 * s, SKY)
    redx(d, cx + 0.5 * s, cy + 0.1 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ techn-
def _w_technological(d, cx, cy, s):
    # of technology: a gear + a chip
    gear(d, cx - 0.25 * s, cy - 0.1 * s, 0.65 * s, WHITE)
    d.rectangle([cx + 0.45 * s, cy + 0.2 * s, cx + 0.95 * s, cy + 0.7 * s],
                fill=SKY)
    d.line([(cx + 0.7 * s, cy + 0.2 * s), (cx + 0.7 * s, cy + 0.7 * s)],
           fill=NAVY, width=5)
    d.line([(cx + 0.45 * s, cy + 0.45 * s), (cx + 0.95 * s, cy + 0.45 * s)],
           fill=NAVY, width=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_technically(d, cx, cy, s):
    # from a technical point of view: a gear + a document
    gear(d, cx - 0.3 * s, cy - 0.3 * s, 0.5 * s, WHITE)
    doc(d, cx + 0.45 * s, cy + 0.3 * s, 0.5 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_technique(d, cx, cy, s):
    # a way of doing: a target + a pencil
    target(d, cx - 0.2 * s, cy - 0.1 * s, 0.6 * s)
    pencil(d, cx + 0.65 * s, cy + 0.4 * s, 0.45 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_technical(d, cx, cy, s):
    # of technique: a gear + a wrench
    gear(d, cx - 0.25 * s, cy - 0.1 * s, 0.65 * s, WHITE)
    d.line([(cx + 0.5 * s, cy - 0.7 * s), (cx + 0.5 * s, cy + 0.6 * s)],
           fill=GOLD, width=9)
    d.arc([cx + 0.2 * s, cy - 1.0 * s, cx + 0.8 * s, cy - 0.4 * s],
          start=180, end=360, fill=GOLD, width=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_biotechnology(d, cx, cy, s):
    # life + technology: a flask + a sprout + a gear
    _flask(d, cx - 0.4 * s, cy + 0.15 * s, 0.5 * s, SKY)
    sprout(d, cx - 0.4 * s, cy - 0.55 * s, 0.35 * s, GREEN)
    gear(d, cx + 0.5 * s, cy + 0.2 * s, 0.45 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_nanotechnology(d, cx, cy, s):
    # tiny-scale technology: a tiny gear under a magnifier
    gear(d, cx - 0.1 * s, cy + 0.15 * s, 0.35 * s, WHITE)
    mag(d, cx + 0.45 * s, cy - 0.45 * s, 0.45 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_technophile(d, cx, cy, s):
    # one who loves new tech: a figure + a heart + a gear
    figure(d, cx - 0.45 * s, cy + 0.3 * s, 0.55 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.3 * s, 0.55 * s)
    heart(d, cx + 0.15 * s, cy - 0.55 * s, 0.3 * s, RED)
    gear(d, cx + 0.6 * s, cy + 0.35 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_technophobe(d, cx, cy, s):
    # one who dislikes machines: a figure frowning at a gear
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.55 * s, WHITE)
    _frown(d, cx - 0.5 * s, cy + 0.25 * s, 0.55 * s)
    gear(d, cx + 0.55 * s, cy, 0.5 * s, SKY)
    redx(d, cx + 0.55 * s, cy, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_technocracy(d, cx, cy, s):
    # rule by technicians: a gear over government buildings
    gear(d, cx, cy - 0.5 * s, 0.45 * s, GOLD)
    buildings(d, cx, cy + 0.35 * s, 0.6 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_technocrat(d, cx, cy, s):
    # a technical policy-maker: a figure + a gear + a clipboard
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.55 * s, WHITE)
    gear(d, cx + 0.55 * s, cy - 0.45 * s, 0.35 * s, GOLD)
    clipboard(d, cx + 0.5 * s, cy + 0.4 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_technetium(d, cx, cy, s):
    # a man-made element: an atom + a flask
    _atom(d, cx - 0.2 * s, cy - 0.2 * s, 0.6 * s, SKY)
    _flask(d, cx + 0.6 * s, cy + 0.45 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_technicality(d, cx, cy, s):
    # a fine formal detail: a document under a magnifier
    doc(d, cx - 0.15 * s, cy + 0.15 * s, 0.6 * s, WHITE)
    mag(d, cx + 0.6 * s, cy - 0.45 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_technobabble(d, cx, cy, s):
    # jargon nobody understands: a speech bubble full of dots
    speech(d, cx - 0.1 * s, cy - 0.15 * s, 0.7 * s, WHITE)
    dots(d, cx - 0.1 * s, cy - 0.25 * s, 0.15 * s, 3, NAVY)
    dots(d, cx - 0.1 * s, cy + 0.1 * s, 0.15 * s, 3, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_technopark(d, cx, cy, s):
    # a district of tech firms: buildings + a gear
    buildings(d, cx - 0.15 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    gear(d, cx + 0.65 * s, cy - 0.55 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_techno(d, cx, cy, s):
    # electronic dance music: a speaker + a music note + waves
    _speaker(d, cx - 0.3 * s, cy + 0.1 * s, 0.6 * s, WHITE)
    music_note(d, cx + 0.55 * s, cy - 0.5 * s, 0.4 * s, GOLD)
    waves(d, cx + 0.6 * s, cy + 0.55 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_technophobia(d, cx, cy, s):
    # fear of new technology: a figure shrinking from a gear
    figure(d, cx - 0.65 * s, cy + 0.3 * s, 0.5 * s, SKY)
    _frown(d, cx - 0.65 * s, cy + 0.3 * s, 0.5 * s)
    gear(d, cx + 0.45 * s, cy - 0.1 * s, 0.55 * s, WHITE)
    for a in (200, 250, 290):
        r = math.radians(a)
        d.line([(cx - 0.65 * s + 0.35 * s * math.cos(r),
                 cy + 0.05 * s + 0.35 * s * math.sin(r)),
                (cx - 0.65 * s + 0.6 * s * math.cos(r),
                 cy + 0.05 * s + 0.6 * s * math.sin(r))],
               fill=RED, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_techno_optimist(d, cx, cy, s):
    # one who believes tech solves problems: a figure + a gear + a sun
    figure(d, cx - 0.4 * s, cy + 0.3 * s, 0.55 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.3 * s, 0.55 * s)
    gear(d, cx + 0.5 * s, cy + 0.35 * s, 0.4 * s, SKY)
    sun(d, cx + 0.55 * s, cy - 0.55 * s, 0.35 * s)
    arrow_up(d, cx - 0.85 * s, cy + 0.1 * s, cy - 0.6 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_vis(d, cx, cy, s):
    """vis- thumbnail: a big eye."""
    eye(d, cx, cy, 0.85 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_phon(d, cx, cy, s):
    """phon- thumbnail: a music note + sound waves."""
    music_note(d, cx - 0.2 * s, cy - 0.1 * s, 0.7 * s, GOLD)
    waves(d, cx + 0.75 * s, cy + 0.35 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_aqua(d, cx, cy, s):
    """aqua- thumbnail: a big water drop."""
    drop(d, cx, cy, 0.85 * s, SKY)
    waves(d, cx, cy + 0.85 * s, 0.5 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_audi(d, cx, cy, s):
    """audi- thumbnail: an ear + sound waves."""
    _ear(d, cx - 0.15 * s, cy, 0.75 * s, WHITE)
    waves(d, cx + 0.85 * s, cy - 0.3 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_sci(d, cx, cy, s):
    """sci- thumbnail: a light bulb (knowing)."""
    bulb(d, cx, cy, 0.85 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_techn(d, cx, cy, s):
    """techn- thumbnail: a gear."""
    gear(d, cx, cy, 0.85 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ registry
PICTOS = {
    'visit': _w_visit, 'view': _w_view, 'video': _w_video,
    'vision': _w_vision, 'advisor': _w_advisor,
    'supervisor': _w_supervisor, 'television': _w_television,
    'overview': _w_overview, 'visual': _w_visual, 'evident': _w_evident,
    'envy': _w_envy, 'viewpoint': _w_viewpoint, 'visor': _w_visor,
    'revise': _w_revise,
    'headphones': _w_headphones, 'telephone': _w_telephone,
    'phonetic': _w_phonetic, 'saxophone': _w_saxophone,
    'xylophone': _w_xylophone, 'gramophone': _w_gramophone,
    'earphone': _w_earphone, 'smartphone': _w_smartphone,
    'phonics': _w_phonics, 'phonology': _w_phonology,
    'polyphonic': _w_polyphonic, 'cacophony': _w_cacophony,
    'dictaphone': _w_dictaphone, 'phonograph': _w_phonograph,
    'radiotelephone': _w_radiotelephone, 'symphonic': _w_symphonic,
    'aquarium': _w_aquarium, 'aquatic': _w_aquatic,
    'aqueduct': _w_aqueduct, 'aquamarine': _w_aquamarine,
    'aquarelle': _w_aquarelle, 'aquaculture': _w_aquaculture,
    'aquaplane': _w_aquaplane, 'aquanaut': _w_aquanaut,
    'aqua': _w_aqua, 'aquifer': _w_aquifer, 'aquatint': _w_aquatint,
    'aquiform': _w_aquiform, 'aquacade': _w_aquacade,
    'aqueductal': _w_aqueductal, 'aquaticity': _w_aquaticity,
    'aquaponic': _w_aquaponic, 'aquarobics': _w_aquarobics,
    'audio': _w_audio, 'audit': _w_audit, 'audition': _w_audition,
    'auditorium': _w_auditorium, 'inaudible': _w_inaudible,
    'audiobook': _w_audiobook, 'audiovisual': _w_audiovisual,
    'auditory': _w_auditory, 'auditor': _w_auditor,
    'audiometer': _w_audiometer, 'audiometry': _w_audiometry,
    'audibility': _w_audibility, 'audiocassette': _w_audiocassette,
    'audial': _w_audial, 'auditive': _w_auditive,
    'audiology': _w_audiology, 'audiophile': _w_audiophile,
    'conscience': _w_conscience, 'conscious': _w_conscious,
    'subconscious': _w_subconscious, 'unconscious': _w_unconscious,
    'prescient': _w_prescient, 'nescience': _w_nescience,
    'conscientious': _w_conscientious, 'bioscience': _w_bioscience,
    'geoscience': _w_geoscience, 'neuroscience': _w_neuroscience,
    'conscience-stricken': _w_conscience_stricken,
    'consciousness': _w_consciousness, 'scientifically': _w_scientifically,
    'sciolism': _w_sciolism, 'conscientiously': _w_conscientiously,
    'nescient': _w_nescient,
    'technological': _w_technological, 'technically': _w_technically,
    'technique': _w_technique, 'technical': _w_technical,
    'biotechnology': _w_biotechnology, 'nanotechnology': _w_nanotechnology,
    'technophile': _w_technophile, 'technophobe': _w_technophobe,
    'technocracy': _w_technocracy, 'technocrat': _w_technocrat,
    'technetium': _w_technetium, 'technicality': _w_technicality,
    'technobabble': _w_technobabble, 'technopark': _w_technopark,
    'techno': _w_techno, 'technophobia': _w_technophobia,
    'techno-optimist': _w_techno_optimist,
    'prefix-vis': _p_prefix_vis, 'prefix-phon': _p_prefix_phon,
    'prefix-aqua': _p_prefix_aqua, 'prefix-audi': _p_prefix_audi,
    'prefix-sci': _p_prefix_sci, 'prefix-techn': _p_prefix_techn,
}
