#!/usr/bin/env python3
"""Pictograms for Pictorary v1.4.0 — 3級 suffixes -ful and -less (Batch 1,
group 1: 44 words + 2 thumbnails).

Style: same flat pictogram style as picto_v11/v12 (navy + gold/white/
sky/red/green/orange, faceless, no busy background). Reuses picto_v12's
helpers and the video module's primitives (P.*). Text inside pictures
is numbers / unit symbols only.

Each fn(d, cx, cy, s): draws one meaning-picture centred at (cx, cy).
s is the half-width unit; the picture spans roughly cx +/- 1.6*s.

Motifs:
  -ful: base concept, often with a gold "full" cue (full cup, filled
        heart, stars, many dots).
  -less: base concept + red X over the missing thing (redx), or a
        scene showing the absence.
  Meanings follow the Gemini run1A part files (ful/less) and the
  build_v14.py decisions (grateful dropped; helpless = "助けがなく
  困っている", distinct from powerless "無力な").

Render: tools/render_v14.py (same crop/pad/resize as render_v12.py).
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


def _cup_outline(d, cx, cy, s, color=WHITE):
    """Empty cup: outline only, nothing inside."""
    d.polygon([(cx - 0.7 * s, cy - 0.5 * s), (cx + 0.7 * s, cy - 0.5 * s),
               (cx + 0.5 * s, cy + 0.8 * s), (cx - 0.5 * s, cy + 0.8 * s)],
              outline=color, width=7)
    d.arc([cx + 0.55 * s, cy - 0.3 * s, cx + 1.15 * s, cy + 0.5 * s],
          270, 90, fill=color, width=7)


def _barbell(d, cx, cy, s, color=GOLD):
    d.line([(cx - 1.0 * s, cy), (cx + 1.0 * s, cy)], fill=color, width=8)
    for dx in (-1.05, 1.05):
        d.ellipse([cx + dx * s - 0.24 * s, cy - 0.24 * s,
                   cx + dx * s + 0.24 * s, cy + 0.24 * s], fill=color)


# ------------------------------------------------------------------ -ful added
def _w_colorful(d, cx, cy, s):
    # rainbow arcs over a low horizon line
    for r, c in ((1.25, RED), (1.0, ORANGE), (0.75, GOLD), (0.5, GREEN)):
        d.arc([cx - r * s, cy + 0.55 * s - r * s,
               cx + r * s, cy + 0.55 * s + r * s],
              start=180, end=360, fill=c, width=11)
    d.arc([cx - 0.25 * s, cy + 0.55 * s - 0.25 * s,
           cx + 0.25 * s, cy + 0.55 * s + 0.25 * s],
          start=180, end=360, fill=SKY, width=11)
    cloud(d, cx - 1.25 * s, cy + 0.5 * s, 0.32 * s)
    cloud(d, cx + 1.25 * s, cy + 0.5 * s, 0.32 * s)
    star(d, cx, cy - 0.95 * s, 0.22 * s)


def _w_powerful(d, cx, cy, s):
    # figure pressing a barbell overhead
    figure(d, cx, cy + 0.45 * s, 0.75 * s, WHITE)
    _smile(d, cx, cy + 0.45 * s, 0.75 * s)
    _arms_up(d, cx, cy + 0.45 * s, 0.75 * s)
    _barbell(d, cx, cy - 0.75 * s, 0.75 * s)
    star(d, cx + 1.1 * s, cy - 0.85 * s, 0.2 * s)


def _w_wonderful(d, cx, cy, s):
    # amazed figure, arms up, stars all around
    figure(d, cx, cy + 0.35 * s, 0.8 * s, WHITE)
    _smile(d, cx, cy + 0.35 * s, 0.8 * s)
    _arms_up(d, cx, cy + 0.35 * s, 0.8 * s)
    star(d, cx - 1.1 * s, cy - 0.7 * s, 0.26 * s)
    star(d, cx + 1.1 * s, cy - 0.85 * s, 0.22 * s)
    star(d, cx + 1.05 * s, cy + 0.45 * s, 0.18 * s, SKY)
    star(d, cx - 1.0 * s, cy + 0.55 * s, 0.16 * s, SKY)


def _w_peaceful(d, cx, cy, s):
    # white dove flying right, wing raised, olive branch in beak
    d.ellipse([cx - 0.75 * s, cy - 0.05 * s, cx + 0.45 * s, cy + 0.5 * s],
              fill=WHITE)
    d.polygon([(cx - 0.45 * s, cy + 0.0 * s), (cx - 0.15 * s, cy - 0.75 * s),
               (cx + 0.15 * s, cy + 0.0 * s)], fill=WHITE, outline=SKY)
    d.ellipse([cx + 0.35 * s, cy - 0.55 * s, cx + 0.85 * s, cy - 0.05 * s],
              fill=WHITE)
    d.polygon([(cx + 0.8 * s, cy - 0.4 * s), (cx + 1.15 * s, cy - 0.28 * s),
               (cx + 0.8 * s, cy - 0.16 * s)], fill=GOLD)
    # tail feathers fanning left
    for dy in (-0.05, 0.15, 0.35):
        d.line([(cx - 0.7 * s, cy + dy * s),
                (cx - 1.2 * s, cy + (dy - 0.15) * s)], fill=WHITE, width=6)
    # olive branch in the beak
    d.line([(cx + 0.95 * s, cy - 0.2 * s), (cx + 1.25 * s, cy + 0.4 * s)],
           fill=GREEN, width=6)
    d.ellipse([cx + 1.05 * s, cy + 0.1 * s, cx + 1.35 * s, cy + 0.4 * s],
              fill=GREEN)
    d.ellipse([cx + 0.9 * s, cy + 0.35 * s, cx + 1.2 * s, cy + 0.65 * s],
              fill=GREEN)
    sun(d, cx - 1.0 * s, cy - 0.8 * s, 0.28 * s)


def _w_hopeful(d, cx, cy, s):
    # figure looking up at the sun, sprout at the feet
    figure(d, cx - 0.25 * s, cy + 0.35 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.35 * s, 0.8 * s)
    sun(d, cx + 0.85 * s, cy - 0.75 * s, 0.4 * s)
    arrow_up(d, cx + 0.35 * s, cy - 0.05 * s, cy - 0.55 * s, GOLD, w=7)
    sprout(d, cx - 1.0 * s, cy + 0.7 * s, 0.4 * s)


def _w_painful(d, cx, cy, s):
    # figure with a red bolt of pain at the ankle
    figure(d, cx, cy + 0.15 * s, 0.8 * s, WHITE)
    _frown(d, cx, cy + 0.15 * s, 0.8 * s)
    _bolt(d, cx + 0.55 * s, cy + 0.65 * s, 0.55 * s, RED)
    star(d, cx - 0.95 * s, cy - 0.7 * s, 0.18 * s, RED)


def _w_joyful(d, cx, cy, s):
    # figure, arms up, music notes and a star
    figure(d, cx, cy + 0.3 * s, 0.8 * s, WHITE)
    _smile(d, cx, cy + 0.3 * s, 0.8 * s)
    _arms_up(d, cx, cy + 0.3 * s, 0.8 * s)
    music_note(d, cx - 1.05 * s, cy - 0.55 * s, 0.6 * s)
    music_note(d, cx + 1.05 * s, cy - 0.7 * s, 0.5 * s, SKY)
    star(d, cx + 0.95 * s, cy + 0.55 * s, 0.2 * s)


def _w_thankful(d, cx, cy, s):
    # two figures, a red heart between them
    fig2(d, cx, cy + 0.35 * s, 0.9 * s)
    _smile(d, cx - 0.5 * s, cy + 0.35 * s, 0.62 * s)
    _smile(d, cx + 0.5 * s, cy + 0.35 * s, 0.62 * s)
    heart(d, cx, cy - 0.7 * s, 0.45 * s)
    star(d, cx + 1.05 * s, cy - 0.75 * s, 0.18 * s)


def _w_playful(d, cx, cy, s):
    # kitten playing with a ball of yarn
    d.ellipse([cx - 0.55 * s, cy + 0.05 * s, cx + 0.6 * s, cy + 0.65 * s],
              fill=WHITE)
    d.ellipse([cx + 0.4 * s, cy - 0.5 * s, cx + 1.0 * s, cy + 0.1 * s],
              fill=WHITE)
    d.polygon([(cx + 0.45 * s, cy - 0.45 * s), (cx + 0.5 * s, cy - 0.85 * s),
               (cx + 0.7 * s, cy - 0.5 * s)], fill=WHITE)
    d.polygon([(cx + 0.75 * s, cy - 0.48 * s), (cx + 0.9 * s, cy - 0.85 * s),
               (cx + 1.0 * s, cy - 0.45 * s)], fill=WHITE)
    # tail rising from the rear of the body
    d.line([(cx - 0.5 * s, cy + 0.35 * s), (cx - 0.95 * s, cy + 0.1 * s),
            (cx - 1.1 * s, cy - 0.4 * s)], fill=WHITE, width=7,
           joint='curve')
    # ball of yarn + loose yarn line to the paws
    d.ellipse([cx - 1.15 * s, cy + 0.45 * s, cx - 0.55 * s, cy + 1.05 * s],
              fill=GOLD)
    d.arc([cx - 1.15 * s, cy + 0.45 * s, cx - 0.55 * s, cy + 1.05 * s],
          start=200, end=340, fill=NAVY, width=4)
    d.line([(cx - 0.65 * s, cy + 0.75 * s), (cx - 0.3 * s, cy + 0.55 * s)],
           fill=GOLD, width=5)
    star(d, cx + 0.85 * s, cy - 0.9 * s, 0.18 * s)


def _w_cheerful(d, cx, cy, s):
    # smiling figure under a bright sun, sprout at the feet
    figure(d, cx, cy + 0.3 * s, 0.8 * s, WHITE)
    _smile(d, cx, cy + 0.3 * s, 0.8 * s)
    _arms_up(d, cx, cy + 0.3 * s, 0.8 * s)
    sun(d, cx + 0.95 * s, cy - 0.8 * s, 0.35 * s)
    sprout(d, cx - 0.95 * s, cy + 0.7 * s, 0.4 * s)
    star(d, cx - 1.05 * s, cy - 0.75 * s, 0.18 * s, SKY)


def _w_fearful(d, cx, cy, s):
    # trembling figure under a thundercloud
    figure(d, cx - 0.2 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    _frown(d, cx - 0.2 * s, cy + 0.25 * s, 0.8 * s)
    cloud(d, cx + 0.75 * s, cy - 0.75 * s, 0.45 * s, SKY)
    _bolt(d, cx + 0.75 * s, cy - 0.15 * s, 0.45 * s)
    # tremble zigzags beside the figure
    d.line([(cx - 1.05 * s, cy - 0.6 * s), (cx - 0.9 * s, cy - 0.3 * s),
            (cx - 1.05 * s, cy), (cx - 0.9 * s, cy + 0.3 * s)],
           fill=GOLD, width=5, joint='curve')
    drop(d, cx - 0.6 * s, cy - 0.75 * s, 0.16 * s)


def _w_harmful(d, cx, cy, s):
    # a cigarette under a red X: smoking is harmful
    d.rectangle([cx - 0.95 * s, cy - 0.18 * s, cx + 0.55 * s, cy + 0.18 * s],
                fill=WHITE)
    d.rectangle([cx + 0.55 * s, cy - 0.18 * s, cx + 0.8 * s, cy + 0.18 * s],
                fill=ORANGE)
    d.line([(cx + 0.8 * s, cy - 0.1 * s), (cx + 0.8 * s, cy - 0.55 * s)],
           fill=SKY, width=5)
    d.arc([cx + 0.55 * s, cy - 0.9 * s, cx + 1.05 * s, cy - 0.4 * s],
          start=180, end=360, fill=SKY, width=5)
    redx(d, cx, cy, 1.0 * s)


def _w_useful(d, cx, cy, s):
    # a dictionary with a big green check
    book(d, cx - 0.15 * s, cy - 0.1 * s, 0.9 * s)
    check(d, cx + 0.85 * s, cy + 0.55 * s, 0.4 * s)
    star(d, cx + 0.8 * s, cy - 0.75 * s, 0.24 * s)


def _w_successful(d, cx, cy, s):
    # trophy between two cheering figures
    trophy(d, cx, cy - 0.25 * s, 0.85 * s)
    figure(d, cx - 0.95 * s, cy + 0.55 * s, 0.5 * s, WHITE)
    _smile(d, cx - 0.95 * s, cy + 0.55 * s, 0.5 * s)
    _arms_up(d, cx - 0.95 * s, cy + 0.55 * s, 0.5 * s, WHITE, w=6)
    figure(d, cx + 0.95 * s, cy + 0.55 * s, 0.5 * s, SKY)
    _smile(d, cx + 0.95 * s, cy + 0.55 * s, 0.5 * s)
    _arms_up(d, cx + 0.95 * s, cy + 0.55 * s, 0.5 * s, SKY, w=6)
    star(d, cx - 0.85 * s, cy - 0.85 * s, 0.2 * s)
    star(d, cx + 0.85 * s, cy - 0.85 * s, 0.2 * s)


def _w_stressful(d, cx, cy, s):
    # figure under a red zigzag storm, clock ticking
    figure(d, cx, cy + 0.25 * s, 0.8 * s, WHITE)
    _frown(d, cx, cy + 0.25 * s, 0.8 * s)
    d.line([(cx - 0.95 * s, cy - 0.65 * s), (cx - 0.55 * s, cy - 0.95 * s),
            (cx - 0.15 * s, cy - 0.65 * s), (cx + 0.25 * s, cy - 0.95 * s),
            (cx + 0.65 * s, cy - 0.65 * s), (cx + 0.95 * s, cy - 0.9 * s)],
           fill=RED, width=7, joint='curve')
    clock(d, cx + 0.95 * s, cy + 0.6 * s, 0.35 * s)
    drop(d, cx - 0.75 * s, cy - 0.35 * s, 0.16 * s)


def _w_thoughtful(d, cx, cy, s):
    # one figure holds an umbrella over another in the rain
    d.pieslice([cx - 0.25 * s, cy - 1.2 * s, cx + 1.65 * s, cy + 0.0 * s],
               start=180, end=360, fill=GOLD)
    d.line([(cx + 0.7 * s, cy - 0.6 * s), (cx + 0.7 * s, cy + 0.15 * s)],
           fill=WHITE, width=6)
    figure(d, cx - 0.7 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.7 * s, cy + 0.25 * s, 0.7 * s)
    figure(d, cx + 0.7 * s, cy + 0.35 * s, 0.65 * s, SKY)
    _smile(d, cx + 0.7 * s, cy + 0.35 * s, 0.65 * s)
    heart(d, cx - 0.05 * s, cy - 0.35 * s, 0.24 * s, GOLD)
    for dx, dy in ((-1.2, -0.3), (-1.0, 0.3), (-1.25, 0.7)):
        drop(d, cx + dx * s, cy + dy * s, 0.13 * s)


def _w_forgetful(d, cx, cy, s):
    # figure scratching the head, empty thought bubble, dropped key
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    d.line([(cx - 0.05 * s, cy - 0.35 * s), (cx + 0.2 * s, cy - 0.7 * s)],
           fill=WHITE, width=7)
    d.ellipse([cx + 0.65 * s, cy - 1.0 * s, cx + 1.25 * s, cy - 0.4 * s],
              outline=WHITE, width=6)
    d.ellipse([cx + 0.3 * s, cy - 0.45 * s, cx + 0.5 * s, cy - 0.25 * s],
              outline=WHITE, width=5)
    d.ellipse([cx + 0.1 * s, cy - 0.2 * s, cx + 0.24 * s, cy - 0.06 * s],
              outline=WHITE, width=4)
    key(d, cx + 0.85 * s, cy + 0.75 * s, 0.4 * s)
    arrow_down(d, cx + 0.85 * s, cy + 0.2 * s, cy + 0.45 * s, GOLD, w=6)


def _w_respectful(d, cx, cy, s):
    # younger figure bows (arm out) to an elder with a cane
    figure(d, cx - 0.65 * s, cy + 0.3 * s, 0.7 * s, SKY)
    _smile(d, cx - 0.65 * s, cy + 0.3 * s, 0.7 * s)
    d.line([(cx - 0.35 * s, cy + 0.15 * s), (cx + 0.15 * s, cy - 0.05 * s)],
           fill=SKY, width=7)
    figure(d, cx + 0.7 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx + 0.7 * s, cy + 0.25 * s, 0.75 * s)
    d.line([(cx + 1.2 * s, cy + 0.05 * s), (cx + 1.2 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)
    d.arc([cx + 1.05 * s, cy - 0.2 * s, cx + 1.35 * s, cy + 0.1 * s],
          start=180, end=360, fill=GOLD, width=6)
    star(d, cx, cy - 0.8 * s, 0.26 * s)


def _w_skillful(d, cx, cy, s):
    # pianist at the piano, music note and star
    figure(d, cx, cy - 0.55 * s, 0.55 * s, WHITE)
    _smile(d, cx, cy - 0.55 * s, 0.55 * s)
    d.rectangle([cx - 1.2 * s, cy - 0.15 * s, cx + 1.2 * s, cy + 0.15 * s],
                fill=GOLD)
    d.rectangle([cx - 1.2 * s, cy + 0.15 * s, cx + 1.2 * s, cy + 0.55 * s],
                fill=WHITE)
    for i in range(6):
        x = cx - 0.8 * s + i * 0.32 * s
        d.line([(x, cy + 0.15 * s), (x, cy + 0.55 * s)], fill=NAVY, width=4)
    for dx in (-0.95, 0.95):
        d.rectangle([cx + dx * s - 0.06 * s, cy + 0.55 * s,
                     cx + dx * s + 0.06 * s, cy + 0.95 * s], fill=WHITE)
    music_note(d, cx + 0.95 * s, cy - 0.85 * s, 0.45 * s)
    star(d, cx - 1.05 * s, cy - 0.85 * s, 0.2 * s)


# ------------------------------------------------------------------ -ful video
def _w_helpful(d, cx, cy, s):
    # standing figure gives a hand to a seated figure; gold heart
    figure(d, cx - 0.6 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.6 * s, cy + 0.2 * s, 0.75 * s)
    figure(d, cx + 0.65 * s, cy + 0.5 * s, 0.55 * s, SKY)
    _smile(d, cx + 0.65 * s, cy + 0.5 * s, 0.55 * s)
    d.line([(cx - 0.3 * s, cy + 0.1 * s), (cx + 0.35 * s, cy + 0.3 * s)],
           fill=GOLD, width=7)
    heart(d, cx + 0.1 * s, cy - 0.75 * s, 0.3 * s, GOLD)
    check(d, cx + 1.05 * s, cy - 0.6 * s, 0.3 * s)


def _w_careful(d, cx, cy, s):
    # magnifier over an eye, careful figure, green check
    mag(d, cx - 0.3 * s, cy - 0.45 * s, 0.65 * s)
    eye(d, cx - 0.45 * s, cy - 0.6 * s, 0.4 * s)
    figure(d, cx + 0.7 * s, cy + 0.45 * s, 0.6 * s, WHITE)
    _smile(d, cx + 0.7 * s, cy + 0.45 * s, 0.6 * s)
    check(d, cx - 0.95 * s, cy + 0.6 * s, 0.35 * s)


def _w_beautiful(d, cx, cy, s):
    # a red flower with a gold centre, butterfly star
    d.line([(cx, cy + 0.05 * s), (cx, cy + 0.95 * s)], fill=GREEN, width=8)
    d.ellipse([cx - 0.45 * s, cy + 0.35 * s, cx - 0.05 * s, cy + 0.6 * s],
              fill=GREEN)
    d.ellipse([cx + 0.05 * s, cy + 0.5 * s, cx + 0.45 * s, cy + 0.75 * s],
              fill=GREEN)
    for dx, dy in ((0.0, -0.55), (0.52, -0.17), (0.32, 0.44),
                   (-0.32, 0.44), (-0.52, -0.17)):
        d.ellipse([cx + (dx - 0.28) * s, cy - 0.45 * s + (dy - 0.28) * s,
                   cx + (dx + 0.28) * s, cy - 0.45 * s + (dy + 0.28) * s],
                  fill=RED)
    d.ellipse([cx - 0.25 * s, cy - 0.7 * s, cx + 0.25 * s, cy - 0.2 * s],
              fill=GOLD)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.2 * s)
    star(d, cx + 1.0 * s, cy - 0.6 * s, 0.16 * s, SKY)


# ------------------------------------------------------------------ -less added
def _w_helpless(d, cx, cy, s):
    # small figure reaching up to an empty ring: no helping hand
    figure(d, cx, cy + 0.4 * s, 0.65 * s, WHITE)
    _frown(d, cx, cy + 0.4 * s, 0.65 * s)
    _arms_up(d, cx, cy + 0.4 * s, 0.65 * s)
    ring(d, cx, cy - 0.75 * s, 0.42 * s, GOLD, w=8)
    redx(d, cx, cy - 0.75 * s, 0.5 * s, RED, 10)
    drop(d, cx - 0.75 * s, cy - 0.55 * s, 0.15 * s)


def _w_homeless(d, cx, cy, s):
    house(d, cx - 0.1 * s, cy - 0.05 * s, 0.9 * s)
    redx(d, cx, cy, 1.0 * s)


def _w_endless(d, cx, cy, s):
    # a road running on past the horizon, arrow going on
    road_h(d, cx, cy + 0.45 * s, 1.0 * s)
    arrow_right(d, cx - 1.0 * s, cx + 1.25 * s, cy - 0.55 * s, GOLD)
    sun(d, cx + 0.95 * s, cy - 0.9 * s, 0.28 * s)
    for i, dx in enumerate((-0.6, 0.0, 0.6)):
        d.ellipse([cx + (dx - 0.08) * s, cy + 0.85 * s,
                   cx + (dx + 0.08) * s, cy + 1.01 * s], fill=GOLD)


def _w_harmless(d, cx, cy, s):
    # a spider with a green check: it cannot hurt you
    d.ellipse([cx - 0.45 * s, cy - 0.25 * s, cx + 0.25 * s, cy + 0.45 * s],
              fill=WHITE)
    d.ellipse([cx + 0.2 * s, cy - 0.3 * s, cx + 0.6 * s, cy + 0.1 * s],
              fill=WHITE)
    for dy, ddy in ((-0.2, -0.5), (0.05, 0.0), (0.25, 0.5)):
        d.line([(cx - 0.4 * s, cy + dy * s), (cx - 1.0 * s, cy + ddy * s)],
               fill=WHITE, width=5)
        d.line([(cx + 0.2 * s, cy + dy * s), (cx + 0.8 * s, cy + ddy * s)],
               fill=WHITE, width=5)
    check(d, cx + 0.95 * s, cy + 0.65 * s, 0.35 * s)


def _w_hopeless(d, cx, cy, s):
    # head-down figure under a rain cloud, wilted sprout
    figure(d, cx, cy + 0.3 * s, 0.8 * s, WHITE)
    _frown(d, cx, cy + 0.3 * s, 0.8 * s)
    cloud(d, cx, cy - 0.75 * s, 0.7 * s, SKY)
    for dx in (-0.45, 0.0, 0.45):
        d.line([(cx + dx * s, cy - 0.35 * s), (cx + dx * s, cy - 0.05 * s)],
               fill=SKY, width=5)
    sprout(d, cx + 0.95 * s, cy + 0.65 * s, 0.35 * s)
    arrow_down(d, cx + 0.95 * s, cy + 0.05 * s, cy + 0.35 * s, GOLD, w=6)


def _w_fearless(d, cx, cy, s):
    # climber standing on a mountain peak, flag planted
    d.polygon([(cx - 1.25 * s, cy + 0.9 * s), (cx, cy - 0.8 * s),
               (cx + 1.25 * s, cy + 0.9 * s)], fill=GREEN)
    d.polygon([(cx - 0.3 * s, cy - 0.35 * s), (cx, cy - 0.8 * s),
               (cx + 0.3 * s, cy - 0.35 * s)], fill=WHITE)
    figure(d, cx - 0.2 * s, cy - 0.3 * s, 0.5 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy - 0.3 * s, 0.5 * s)
    _arms_up(d, cx - 0.2 * s, cy - 0.3 * s, 0.5 * s, WHITE, w=6)
    flag(d, cx + 0.45 * s, cy - 0.75 * s, 0.4 * s, GOLD)
    sun(d, cx + 1.0 * s, cy - 0.85 * s, 0.26 * s)


def _w_wireless(d, cx, cy, s):
    # phone with radio waves; the wire below is cut
    phone(d, cx - 0.35 * s, cy + 0.05 * s, 0.9 * s)
    for r in (0.4, 0.65):
        d.arc([cx + 0.55 * s - r * s, cy - 0.1 * s - r * s,
               cx + 0.55 * s + r * s, cy - 0.1 * s + r * s],
              start=300, end=60, fill=GOLD, width=6)
    d.line([(cx - 0.15 * s, cy + 0.85 * s), (cx + 0.3 * s, cy + 0.85 * s)],
           fill=WHITE, width=6)
    d.line([(cx + 0.75 * s, cy + 0.85 * s), (cx + 1.2 * s, cy + 0.85 * s)],
           fill=WHITE, width=6)
    redx(d, cx + 0.52 * s, cy + 0.85 * s, 0.24 * s, RED, 9)


def _w_cloudless(d, cx, cy, s):
    # big sun; the one small cloud is crossed out
    sun(d, cx - 0.2 * s, cy - 0.15 * s, 0.55 * s)
    cloud(d, cx + 0.85 * s, cy + 0.6 * s, 0.4 * s)
    redx(d, cx + 0.85 * s, cy + 0.6 * s, 0.45 * s)


def _w_sleepless(d, cx, cy, s):
    # awake in bed at night: open eye, moon outside
    d.rectangle([cx - 1.2 * s, cy + 0.2 * s, cx + 1.2 * s, cy + 0.65 * s],
                fill=WHITE)
    d.rectangle([cx - 1.15 * s, cy - 0.05 * s, cx - 0.55 * s, cy + 0.25 * s],
                fill=GOLD)
    d.ellipse([cx - 0.95 * s, cy - 0.35 * s, cx - 0.45 * s, cy + 0.15 * s],
              fill=WHITE)
    eye(d, cx - 0.7 * s, cy - 0.1 * s, 0.22 * s, NAVY)
    d.rectangle([cx - 0.5 * s, cy + 0.2 * s, cx + 0.9 * s, cy + 0.65 * s],
                fill=SKY)
    moon(d, cx + 0.95 * s, cy - 0.75 * s, 0.32 * s)
    for dx in (-0.15, 0.05, 0.25):
        d.line([(cx + dx * s, cy - 0.75 * s), (cx + dx * s, cy - 0.5 * s)],
               fill=GOLD, width=5)


def _w_worthless(d, cx, cy, s):
    # a coin under a red X, price 0
    coin(d, cx, cy - 0.15 * s, 0.6 * s)
    redx(d, cx, cy - 0.15 * s, 0.7 * s)
    txt(d, cx, cy + 0.75 * s, '0', 0.5 * s, WHITE)


def _w_meaningless(d, cx, cy, s):
    # a document under a red X: it means nothing
    doc(d, cx - 0.15 * s, cy - 0.05 * s, 0.9 * s)
    redx(d, cx - 0.15 * s, cy - 0.05 * s, 0.95 * s)


def _w_speechless(d, cx, cy, s):
    # figure with an empty speech bubble, crossed out
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _bubble_outline(d, cx + 0.75 * s, cy - 0.6 * s, 0.55 * s)
    redx(d, cx + 0.75 * s, cy - 0.6 * s, 0.42 * s)


def _w_breathless(d, cx, cy, s):
    # figure rushing up the stairs, sweat drops flying
    stairs_up(d, cx - 1.15 * s, cy - 0.1 * s, 0.65 * s, 0.4 * s, n=3)
    figure(d, cx + 0.5 * s, cy - 0.35 * s, 0.6 * s, WHITE)
    _frown(d, cx + 0.5 * s, cy - 0.35 * s, 0.6 * s)
    drop(d, cx + 1.05 * s, cy - 0.7 * s, 0.17 * s)
    drop(d, cx + 1.15 * s, cy - 0.1 * s, 0.14 * s)
    wind_lines(d, cx + 0.35 * s, cy + 0.55 * s, 0.6 * s)


def _w_countless(d, cx, cy, s):
    # a night sky crowded with stars
    moon(d, cx + 0.9 * s, cy - 0.8 * s, 0.3 * s)
    for (dx, dy, r, c) in ((-1.1, -0.8, 0.22, GOLD), (-0.6, -0.95, 0.16, WHITE),
                          (-0.1, -0.8, 0.24, GOLD), (0.4, -0.95, 0.15, WHITE),
                          (-1.0, -0.2, 0.16, WHITE), (-0.5, -0.3, 0.2, GOLD),
                          (0.0, -0.15, 0.15, WHITE), (0.55, -0.3, 0.22, GOLD),
                          (1.05, -0.1, 0.15, WHITE), (-0.85, 0.35, 0.2, GOLD),
                          (-0.25, 0.45, 0.15, WHITE), (0.35, 0.35, 0.2, GOLD),
                          (0.9, 0.4, 0.16, WHITE), (-0.55, 0.9, 0.18, GOLD),
                          (0.15, 0.85, 0.22, WHITE), (0.8, 0.9, 0.15, GOLD)):
        star(d, cx + dx * s, cy + dy * s, r * s, c)


def _w_painless(d, cx, cy, s):
    # a syringe with a green check: it does not hurt
    d.rectangle([cx - 0.95 * s, cy - 0.3 * s, cx + 0.25 * s, cy + 0.1 * s],
                fill=WHITE)
    d.rectangle([cx - 0.85 * s, cy - 0.2 * s, cx + 0.15 * s, cy, ],
                fill=SKY)
    d.line([(cx - 1.15 * s, cy - 0.1 * s), (cx - 0.95 * s, cy - 0.1 * s)],
           fill=GOLD, width=7)
    d.line([(cx + 0.25 * s, cy - 0.1 * s), (cx + 0.95 * s, cy - 0.1 * s)],
           fill=SKY, width=5)
    d.line([(cx - 0.95 * s, cy - 0.45 * s), (cx - 0.95 * s, cy + 0.25 * s)],
           fill=GOLD, width=6)
    check(d, cx + 0.55 * s, cy + 0.55 * s, 0.45 * s)


def _w_powerless(d, cx, cy, s):
    # figure cannot lift the barbell: red X over it
    figure(d, cx - 0.15 * s, cy + 0.05 * s, 0.75 * s, WHITE)
    _frown(d, cx - 0.15 * s, cy + 0.05 * s, 0.75 * s)
    _barbell(d, cx, cy + 0.85 * s, 0.75 * s)
    redx(d, cx, cy + 0.85 * s, 0.45 * s)
    arrow_down(d, cx + 1.05 * s, cy - 0.7 * s, cy - 0.2 * s, GOLD, w=6)


def _w_priceless(d, cx, cy, s):
    # a painting in a gold frame, sparkling: too precious to price
    d.rectangle([cx - 0.9 * s, cy - 0.8 * s, cx + 0.9 * s, cy + 0.7 * s],
                outline=GOLD, width=8)
    star(d, cx, cy - 0.05 * s, 0.42 * s)
    d.polygon([(cx - 0.9 * s, cy + 0.7 * s), (cx - 0.2 * s, cy + 0.1 * s),
               (cx + 0.4 * s, cy + 0.7 * s)], fill=SKY)
    d.polygon([(cx + 0.1 * s, cy + 0.7 * s), (cx + 0.55 * s, cy + 0.25 * s),
               (cx + 0.9 * s, cy + 0.7 * s)], fill=GREEN)
    star(d, cx - 1.05 * s, cy - 0.9 * s, 0.18 * s)
    star(d, cx + 1.05 * s, cy - 0.85 * s, 0.2 * s)
    star(d, cx + 1.05 * s, cy + 0.85 * s, 0.16 * s, SKY)


def _w_restless(d, cx, cy, s):
    # figure pacing back and forth, clock ticking
    figure(d, cx, cy + 0.2 * s, 0.75 * s, WHITE)
    _frown(d, cx, cy + 0.2 * s, 0.75 * s)
    arrow_both(d, cx - 1.0 * s, cx + 1.0 * s, cy - 0.75 * s, GOLD, w=6)
    clock(d, cx + 0.95 * s, cy + 0.65 * s, 0.35 * s)
    for dx in (-0.5, 0.3):
        d.ellipse([cx + (dx - 0.12) * s, cy + 0.85 * s,
                   cx + (dx + 0.12) * s, cy + 1.05 * s], fill=SKY)


def _w_spotless(d, cx, cy, s):
    # a shining plate, sparkling clean, green check
    d.ellipse([cx - 0.9 * s, cy - 0.35 * s, cx + 0.9 * s, cy + 0.35 * s],
              fill=WHITE)
    d.ellipse([cx - 0.55 * s, cy - 0.2 * s, cx + 0.55 * s, cy + 0.2 * s],
              outline=SKY, width=5)
    star(d, cx - 0.95 * s, cy - 0.75 * s, 0.2 * s)
    star(d, cx + 0.85 * s, cy - 0.8 * s, 0.18 * s)
    star(d, cx + 1.05 * s, cy - 0.1 * s, 0.15 * s, SKY)
    check(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s)


def _w_tasteless(d, cx, cy, s):
    # a bowl of soup with no taste: small red X at the corner
    d.pieslice([cx - 0.8 * s, cy - 0.35 * s, cx + 0.8 * s, cy + 0.95 * s],
               start=0, end=180, fill=WHITE)
    d.rectangle([cx - 0.8 * s, cy - 0.35 * s, cx + 0.8 * s, cy - 0.15 * s],
                fill=WHITE)
    d.arc([cx - 0.6 * s, cy - 0.35 * s, cx + 0.6 * s, cy + 0.35 * s],
          start=180, end=360, fill=SKY, width=5)
    d.line([(cx + 0.75 * s, cy - 0.35 * s), (cx + 1.05 * s, cy - 0.75 * s)],
           fill=GOLD, width=6)
    d.ellipse([cx + 0.95 * s, cy - 0.95 * s, cx + 1.25 * s, cy - 0.65 * s],
              fill=GOLD)
    redx(d, cx - 0.85 * s, cy - 0.7 * s, 0.3 * s, RED, 10)


# ------------------------------------------------------------------ -less video
def _w_careless(d, cx, cy, s):
    # figure walks on, tipped cup spilling, papers flying
    figure(d, cx - 0.45 * s, cy + 0.15 * s, 0.75 * s, WHITE)
    d.polygon([(cx - 1.05 * s, cy - 0.75 * s), (cx - 0.75 * s, cy - 0.95 * s),
               (cx - 0.55 * s, cy - 0.65 * s), (cx - 0.85 * s, cy - 0.45 * s)],
              fill=WHITE)
    d.polygon([(cx - 0.15 * s, cy - 0.95 * s), (cx + 0.15 * s, cy - 1.05 * s),
               (cx + 0.3 * s, cy - 0.75 * s), (cx + 0.0 * s, cy - 0.65 * s)],
              fill=SKY)
    # tipped cup (P.cup_tipped) + spill drops
    d.polygon([(cx + 0.35 * s, cy + 0.3 * s), (cx + 1.05 * s, cy + 0.3 * s),
               (cx + 0.9 * s, cy + 0.75 * s), (cx + 0.5 * s, cy + 0.75 * s)],
              fill=WHITE)
    d.line([(cx + 0.35 * s, cy + 0.3 * s), (cx + 1.05 * s, cy + 0.3 * s)],
           fill=GOLD, width=6)
    for dx in (0.45, 0.7, 0.95):
        d.ellipse([cx + dx * s - 6, cy + 0.85 * s,
                   cx + dx * s + 6, cy + 1.0 * s], fill=SKY)


def _w_useless(d, cx, cy, s):
    # a pencil snapped in two, red X over the break
    d.polygon([(cx - 1.15 * s, cy - 0.3 * s), (cx - 0.2 * s, cy - 0.3 * s),
               (cx - 0.2 * s, cy + 0.0 * s), (cx - 1.15 * s, cy + 0.0 * s)],
              fill=GOLD)
    d.polygon([(cx - 1.15 * s, cy - 0.3 * s), (cx - 1.15 * s, cy + 0.0 * s),
               (cx - 1.45 * s, cy - 0.15 * s)], fill=SKY)
    d.polygon([(cx + 0.2 * s, cy + 0.1 * s), (cx + 1.15 * s, cy + 0.1 * s),
               (cx + 1.15 * s, cy + 0.4 * s), (cx + 0.2 * s, cy + 0.4 * s)],
              fill=GOLD)
    d.rectangle([cx + 1.0 * s, cy + 0.1 * s, cx + 1.15 * s, cy + 0.4 * s],
                fill=RED)
    redx(d, cx, cy + 0.05 * s, 0.42 * s)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_suf_ful(d, cx, cy, s):
    """-ful thumbnail: a cup filled to the brim, gold heart above."""
    cup(d, cx, cy + 0.15 * s, 0.95 * s)
    d.rectangle([cx - 0.55 * s, cy - 0.2 * s, cx + 0.55 * s, cy + 0.0 * s],
                fill=GOLD)
    heart(d, cx, cy - 0.85 * s, 0.35 * s, GOLD)


def _p_prefix_suf_less(d, cx, cy, s):
    """-less thumbnail: an empty cup, and an empty ring crossed out."""
    _cup_outline(d, cx, cy + 0.3 * s, 0.9 * s)
    ring(d, cx, cy - 0.75 * s, 0.4 * s, GOLD, w=8)
    redx(d, cx, cy - 0.75 * s, 0.48 * s, RED, 10)


# ------------------------------------------------------------------ registry
PICTOS = {
    'colorful': _w_colorful, 'powerful': _w_powerful,
    'wonderful': _w_wonderful, 'peaceful': _w_peaceful,
    'hopeful': _w_hopeful, 'painful': _w_painful,
    'joyful': _w_joyful, 'thankful': _w_thankful,
    'playful': _w_playful, 'cheerful': _w_cheerful,
    'fearful': _w_fearful, 'harmful': _w_harmful,
    'useful': _w_useful, 'successful': _w_successful,
    'stressful': _w_stressful, 'thoughtful': _w_thoughtful,
    'forgetful': _w_forgetful, 'respectful': _w_respectful,
    'skillful': _w_skillful,
    'helpful': _w_helpful, 'careful': _w_careful,
    'beautiful': _w_beautiful,
    'helpless': _w_helpless, 'homeless': _w_homeless,
    'endless': _w_endless, 'harmless': _w_harmless,
    'hopeless': _w_hopeless, 'fearless': _w_fearless,
    'wireless': _w_wireless, 'cloudless': _w_cloudless,
    'sleepless': _w_sleepless, 'worthless': _w_worthless,
    'meaningless': _w_meaningless, 'speechless': _w_speechless,
    'breathless': _w_breathless, 'countless': _w_countless,
    'painless': _w_painless, 'powerless': _w_powerless,
    'priceless': _w_priceless, 'restless': _w_restless,
    'spotless': _w_spotless, 'tasteless': _w_tasteless,
    'careless': _w_careless, 'useless': _w_useless,
    'prefix-suf-ful': _p_prefix_suf_ful,
    'prefix-suf-less': _p_prefix_suf_less,
}
