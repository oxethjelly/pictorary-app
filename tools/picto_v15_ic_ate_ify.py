#!/usr/bin/env python3
"""Pictograms for Pictorary v1.5.0 — 準2級 suffixes -ic, -ate, -ify
(Batch 2, group B: 65 words + 3 thumbnails).

Style: same flat pictogram style as picto_v11/v12/v14 (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.

Each fn(d, cx, cy, s): draws one meaning-picture centred at (cx, cy).
s is the half-width unit; the picture spans roughly cx +/- 1.6*s.

Word lists follow tools/batch2-decisions.md (authoritative):
  -ic:  video historic/electric/scientific + added 20 = 23
        (magnet -> magnetic, giant -> gigantic; meanings unchanged)
  -ate: video create/celebrate/decorate + added 17 = 20
        (translate, concentrate, pollute DROPPED)
  -ify: video identify/satisfy/simplify + added 19 = 22
        (unify DROPPED)
Meanings follow gemini-output-grade-pre2-suffix-run1-part2.md (-ic)
and part3.md (-ate, -ify).

Render: tools/render_v15_ic_ate_ify.py (same crop/pad/resize as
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


def _flask(d, cx, cy, s, liquid=None):
    """Erlenmeyer flask, white, with optional liquid fill + bubbles."""
    d.polygon([(cx - 0.22 * s, cy - 0.85 * s), (cx + 0.22 * s, cy - 0.85 * s),
               (cx + 0.22 * s, cy - 0.35 * s), (cx + 0.75 * s, cy + 0.8 * s),
               (cx - 0.75 * s, cy + 0.8 * s), (cx - 0.22 * s, cy - 0.35 * s)],
              fill=WHITE)
    if liquid is not None:
        d.polygon([(cx - 0.52 * s, cy + 0.1 * s), (cx + 0.52 * s, cy + 0.1 * s),
                   (cx + 0.62 * s, cy + 0.65 * s),
                   (cx - 0.62 * s, cy + 0.65 * s)], fill=liquid)
        for dx, dy in ((-0.28, 0.32), (0.12, 0.42), (0.32, 0.25)):
            d.ellipse([cx + dx * s - 0.07 * s, cy + dy * s - 0.07 * s,
                       cx + dx * s + 0.07 * s, cy + dy * s + 0.07 * s],
                      outline=NAVY, width=3)


def _pin(d, cx, cy, s, color=RED):
    """Map pin centred at (cx, cy)."""
    d.ellipse([cx - 0.35 * s, cy - 0.55 * s, cx + 0.35 * s, cy + 0.15 * s],
              fill=color)
    d.polygon([(cx - 0.35 * s, cy - 0.05 * s), (cx + 0.35 * s, cy - 0.05 * s),
               (cx, cy + 0.6 * s)], fill=color)
    d.ellipse([cx - 0.12 * s, cy - 0.32 * s, cx + 0.12 * s, cy - 0.08 * s],
              fill=WHITE)


def _bell(d, cx, cy, s, color=GOLD):
    """Hand bell centred at (cx, cy)."""
    d.pieslice([cx - 0.7 * s, cy - 0.7 * s, cx + 0.7 * s, cy + 0.7 * s],
               start=180, end=360, fill=color)
    d.rectangle([cx - 0.75 * s, cy + 0.55 * s, cx + 0.75 * s, cy + 0.8 * s],
                fill=color)
    d.ellipse([cx - 0.15 * s, cy + 0.8 * s, cx + 0.15 * s, cy + 1.05 * s],
              fill=color)


def _cap(d, cx, cy, s):
    """Graduation mortarboard centred at (cx, cy)."""
    d.polygon([(cx - 0.95 * s, cy - 0.35 * s), (cx, cy - 0.85 * s),
               (cx + 0.95 * s, cy - 0.35 * s), (cx, cy + 0.15 * s)],
              fill=WHITE)
    d.polygon([(cx - 0.45 * s, cy - 0.05 * s), (cx + 0.45 * s, cy - 0.05 * s),
               (cx + 0.45 * s, cy + 0.35 * s), (cx - 0.45 * s, cy + 0.35 * s)],
              fill=GOLD)
    d.line([(cx + 0.95 * s, cy - 0.35 * s), (cx + 0.95 * s, cy + 0.35 * s)],
           fill=GOLD, width=6)
    d.ellipse([cx + 0.85 * s, cy + 0.3 * s, cx + 1.05 * s, cy + 0.5 * s],
              fill=GOLD)


def _flower(d, cx, cy, s, petal=RED):
    """Simple flower: stem + leaves + 5 petals + gold centre."""
    d.line([(cx, cy + 0.05 * s), (cx, cy + 0.95 * s)], fill=GREEN, width=8)
    d.ellipse([cx - 0.45 * s, cy + 0.35 * s, cx - 0.05 * s, cy + 0.6 * s],
              fill=GREEN)
    d.ellipse([cx + 0.05 * s, cy + 0.5 * s, cx + 0.45 * s, cy + 0.75 * s],
              fill=GREEN)
    for dx, dy in ((0.0, -0.55), (0.52, -0.17), (0.32, 0.44),
                   (-0.32, 0.44), (-0.52, -0.17)):
        d.ellipse([cx + (dx - 0.28) * s, cy - 0.45 * s + (dy - 0.28) * s,
                   cx + (dx + 0.28) * s, cy - 0.45 * s + (dy + 0.28) * s],
                  fill=petal)
    d.ellipse([cx - 0.25 * s, cy - 0.7 * s, cx + 0.25 * s, cy - 0.2 * s],
              fill=GOLD)


def _wrench(d, cx, cy, s):
    """Diagonal wrench: handle + open jaw."""
    d.line([(cx - 0.8 * s, cy + 0.7 * s), (cx + 0.45 * s, cy - 0.55 * s)],
           fill=WHITE, width=12)
    d.arc([cx + 0.35 * s, cy - 0.85 * s, cx + 1.05 * s, cy - 0.15 * s],
          start=120, end=300, fill=WHITE, width=12)


def _compass(d, cx, cy, s):
    """Compass rose: gold ring + red/white 4-point star."""
    ring(d, cx, cy, 0.55 * s, GOLD, w=7)
    d.polygon([(cx, cy - 0.5 * s), (cx + 0.14 * s, cy), (cx, cy + 0.5 * s),
               (cx - 0.14 * s, cy)], fill=RED)
    d.polygon([(cx - 0.5 * s, cy), (cx, cy - 0.14 * s), (cx + 0.5 * s, cy),
               (cx, cy + 0.14 * s)], fill=WHITE)


# ------------------------------------------------------------------ -ic video
def _w_historic(d, cx, cy, s):
    # old castle with a flag and a gold star: a historic place
    d.rectangle([cx - 1.0 * s, cy - 0.7 * s, cx - 0.55 * s, cy + 0.9 * s],
                fill=WHITE)
    d.rectangle([cx + 0.55 * s, cy - 0.7 * s, cx + 1.0 * s, cy + 0.9 * s],
                fill=WHITE)
    d.rectangle([cx - 0.9 * s, cy - 0.1 * s, cx + 0.9 * s, cy + 0.9 * s],
                fill=WHITE)
    for dx in (-0.95, -0.7, 0.7, 0.95):
        d.rectangle([cx + (dx - 0.1) * s, cy - 0.95 * s,
                     cx + (dx + 0.1) * s, cy - 0.7 * s], fill=WHITE)
    d.rectangle([cx - 0.2 * s, cy + 0.3 * s, cx + 0.2 * s, cy + 0.9 * s],
                fill=NAVY)
    flag(d, cx, cy - 0.75 * s, 0.35 * s, GOLD)
    star(d, cx + 1.05 * s, cy - 0.85 * s, 0.2 * s)


def _w_electric(d, cx, cy, s):
    # electric car with a big gold bolt
    car(d, cx - 0.1 * s, cy + 0.35 * s, 0.85 * s)
    _bolt(d, cx + 0.85 * s, cy - 0.6 * s, 0.55 * s)
    star(d, cx - 1.05 * s, cy - 0.75 * s, 0.18 * s, SKY)


def _w_scientific(d, cx, cy, s):
    # flask with liquid + magnifier: scientific research
    _flask(d, cx - 0.2 * s, cy + 0.05 * s, 0.85 * s, SKY)
    mag(d, cx + 0.85 * s, cy - 0.55 * s, 0.45 * s)
    star(d, cx - 1.05 * s, cy - 0.75 * s, 0.18 * s)


# ------------------------------------------------------------------ -ic added
def _w_volcanic(d, cx, cy, s):
    # volcano with red lava cap and smoke: a volcanic island
    d.polygon([(cx - 1.15 * s, cy + 0.9 * s), (cx - 0.3 * s, cy - 0.65 * s),
               (cx + 0.3 * s, cy - 0.65 * s), (cx + 1.15 * s, cy + 0.9 * s)],
              fill=WHITE)
    d.polygon([(cx - 0.3 * s, cy - 0.65 * s), (cx + 0.3 * s, cy - 0.65 * s),
               (cx + 0.18 * s, cy - 0.3 * s), (cx - 0.18 * s, cy - 0.3 * s)],
              fill=RED)
    d.line([(cx - 0.1 * s, cy - 0.3 * s), (cx - 0.25 * s, cy + 0.25 * s)],
           fill=RED, width=7)
    d.line([(cx + 0.12 * s, cy - 0.3 * s), (cx + 0.3 * s, cy + 0.35 * s)],
           fill=RED, width=7)
    cloud(d, cx, cy - 0.95 * s, 0.45 * s, SKY)
    star(d, cx + 1.05 * s, cy - 0.8 * s, 0.16 * s, GOLD)


def _w_atomic(d, cx, cy, s):
    # atom: gold nucleus + two orbit rings + electrons
    d.ellipse([cx - 1.05 * s, cy - 0.38 * s, cx + 1.05 * s, cy + 0.38 * s],
              outline=SKY, width=7)
    d.ellipse([cx - 0.38 * s, cy - 1.05 * s, cx + 0.38 * s, cy + 1.05 * s],
              outline=WHITE, width=7)
    d.ellipse([cx - 0.28 * s, cy - 0.28 * s, cx + 0.28 * s, cy + 0.28 * s],
              fill=GOLD)
    for dx, dy in ((1.05, 0.0), (0.0, -1.05), (-0.7, 0.28)):
        d.ellipse([cx + dx * s - 0.12 * s, cy + dy * s - 0.12 * s,
                   cx + dx * s + 0.12 * s, cy + dy * s + 0.12 * s],
                  fill=RED)


def _w_magnetic(d, cx, cy, s):
    # horseshoe magnet with paper clips pulled to it
    magnet(d, cx, cy - 0.35 * s, 0.8 * s, RED)
    for dx in (-0.55, 0.0, 0.55):
        d.rectangle([cx + (dx - 0.09) * s, cy + 0.55 * s,
                     cx + (dx + 0.09) * s, cy + 0.95 * s], fill=GOLD)
    d.line([(cx - 0.55 * s, cy + 0.35 * s), (cx - 0.55 * s, cy + 0.55 * s)],
           fill=GOLD, width=5)
    d.line([(cx + 0.55 * s, cy + 0.35 * s), (cx + 0.55 * s, cy + 0.55 * s)],
           fill=GOLD, width=5)
    star(d, cx + 1.0 * s, cy - 0.85 * s, 0.18 * s)


def _w_metallic(d, cx, cy, s):
    # a shiny gold coin with sparkles: metallic colour
    coin(d, cx, cy, 0.7 * s)
    d.arc([cx - 0.45 * s, cy - 0.45 * s, cx + 0.1 * s, cy + 0.1 * s],
          start=180, end=320, fill=WHITE, width=6)
    star(d, cx - 0.95 * s, cy - 0.8 * s, 0.22 * s)
    star(d, cx + 0.95 * s, cy - 0.75 * s, 0.18 * s, SKY)
    star(d, cx + 1.0 * s, cy + 0.55 * s, 0.16 * s)


def _w_plastic(d, cx, cy, s):
    # a plastic bottle and a shopping bag
    bottle(d, cx - 0.5 * s, cy + 0.05 * s, 0.75 * s, SKY)
    bag(d, cx + 0.65 * s, cy + 0.15 * s, 0.65 * s, WHITE)
    star(d, cx + 0.65 * s, cy - 0.8 * s, 0.18 * s)


def _w_athletic(d, cx, cy, s):
    # runner on a track, speed lines behind
    figure(d, cx - 0.1 * s, cy - 0.05 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.1 * s, cy - 0.05 * s, 0.8 * s)
    wind_lines(d, cx - 0.95 * s, cy + 0.35 * s, 0.5 * s)
    road_h(d, cx, cy + 0.85 * s, 0.85 * s)
    star(d, cx + 0.95 * s, cy - 0.8 * s, 0.2 * s)


def _w_artistic(d, cx, cy, s):
    # painter's palette with colour dots + a brush
    d.ellipse([cx - 0.95 * s, cy - 0.55 * s, cx + 0.75 * s, cy + 0.55 * s],
              fill=WHITE)
    for dx, dy, c in ((-0.55, -0.25, RED), (-0.1, -0.35, GOLD),
                      (0.35, -0.2, GREEN), (-0.35, 0.2, SKY)):
        d.ellipse([cx + (dx - 0.14) * s, cy + (dy - 0.14) * s,
                   cx + (dx + 0.14) * s, cy + (dy + 0.14) * s], fill=c)
    pencil(d, cx + 0.75 * s, cy + 0.55 * s, 0.5 * s)
    star(d, cx - 0.95 * s, cy - 0.85 * s, 0.18 * s)


def _w_heroic(d, cx, cy, s):
    # hero with a red cape and a shield, star above
    d.polygon([(cx - 0.3 * s, cy - 0.45 * s), (cx + 0.3 * s, cy - 0.45 * s),
               (cx + 0.65 * s, cy + 0.85 * s), (cx - 0.65 * s, cy + 0.85 * s)],
              fill=RED)
    figure(d, cx, cy + 0.15 * s, 0.8 * s, WHITE)
    _smile(d, cx, cy + 0.15 * s, 0.8 * s)
    _arms_up(d, cx, cy + 0.15 * s, 0.8 * s)
    shield(d, cx + 0.9 * s, cy + 0.45 * s, 0.4 * s)
    star(d, cx, cy - 0.9 * s, 0.26 * s)


def _w_comic(d, cx, cy, s):
    # a comic book with a speech bubble holding a star
    book(d, cx - 0.2 * s, cy + 0.15 * s, 0.85 * s)
    speech(d, cx + 0.8 * s, cy - 0.6 * s, 0.45 * s)
    star(d, cx + 0.8 * s, cy - 0.6 * s, 0.2 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.16 * s, SKY)


def _w_gigantic(d, cx, cy, s):
    # a huge wave towering over a tiny figure: gigantic
    waves(d, cx + 0.1 * s, cy - 0.15 * s, 1.0 * s, SKY, n=3, w=8)
    d.ellipse([cx - 0.5 * s, cy + 0.45 * s, cx + 0.7 * s, cy + 0.95 * s],
              fill=SKY)
    figure(d, cx - 0.85 * s, cy + 0.7 * s, 0.28 * s, WHITE)
    star(d, cx + 0.95 * s, cy - 0.85 * s, 0.18 * s)


def _w_basic(d, cx, cy, s):
    # foundation blocks: the gold base block + two white blocks
    d.rectangle([cx - 0.9 * s, cy + 0.4 * s, cx + 0.9 * s, cy + 0.9 * s],
                fill=GOLD)
    d.rectangle([cx - 0.65 * s, cy - 0.1 * s, cx + 0.65 * s, cy + 0.4 * s],
                fill=WHITE)
    d.rectangle([cx - 0.4 * s, cy - 0.6 * s, cx + 0.4 * s, cy - 0.1 * s],
                fill=WHITE)
    check(d, cx + 1.0 * s, cy - 0.7 * s, 0.32 * s)


def _w_classic(d, cx, cy, s):
    # a film reel: a classic movie
    d.ellipse([cx - 0.75 * s, cy - 0.75 * s, cx + 0.75 * s, cy + 0.75 * s],
              outline=WHITE, width=8)
    d.ellipse([cx - 0.2 * s, cy - 0.2 * s, cx + 0.2 * s, cy + 0.2 * s],
              fill=GOLD)
    for dx, dy in ((0.0, -0.48), (0.46, -0.15), (0.28, 0.4),
                   (-0.28, 0.4), (-0.46, -0.15)):
        d.ellipse([cx + (dx - 0.12) * s, cy + (dy - 0.12) * s,
                   cx + (dx + 0.12) * s, cy + (dy + 0.12) * s], fill=SKY)
    star(d, cx + 1.0 * s, cy - 0.85 * s, 0.2 * s)


def _w_dramatic(d, cx, cy, s):
    # theatre stage: red curtains, a figure, a star burst
    d.polygon([(cx - 1.25 * s, cy - 0.9 * s), (cx - 0.6 * s, cy - 0.9 * s),
               (cx - 0.75 * s, cy + 0.9 * s), (cx - 1.25 * s, cy + 0.9 * s)],
              fill=RED)
    d.polygon([(cx + 1.25 * s, cy - 0.9 * s), (cx + 0.6 * s, cy - 0.9 * s),
               (cx + 0.75 * s, cy + 0.9 * s), (cx + 1.25 * s, cy + 0.9 * s)],
              fill=RED)
    d.line([(cx - 1.25 * s, cy + 0.9 * s), (cx + 1.25 * s, cy + 0.9 * s)],
           fill=GOLD, width=8)
    figure(d, cx, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.25 * s, 0.7 * s)
    _arms_up(d, cx, cy + 0.25 * s, 0.7 * s)
    star(d, cx, cy - 0.85 * s, 0.28 * s)


def _w_organic(d, cx, cy, s):
    # an organic carrot with leaves, green check
    d.polygon([(cx - 0.4 * s, cy - 0.3 * s), (cx + 0.4 * s, cy - 0.3 * s),
               (cx, cy + 0.9 * s)], fill=ORANGE)
    sprout(d, cx, cy - 0.45 * s, 0.45 * s)
    check(d, cx + 0.9 * s, cy + 0.55 * s, 0.35 * s)


def _w_economic(d, cx, cy, s):
    # coins under a rising gold arrow: economic growth
    coin(d, cx - 0.55 * s, cy + 0.45 * s, 0.4 * s)
    coin(d, cx + 0.25 * s, cy + 0.6 * s, 0.4 * s)
    d.line([(cx - 1.0 * s, cy + 0.2 * s), (cx + 0.9 * s, cy - 0.75 * s)],
           fill=GOLD, width=8)
    d.polygon([(cx + 0.9 * s, cy - 0.75 * s), (cx + 0.55 * s, cy - 0.7 * s),
               (cx + 0.85 * s, cy - 0.4 * s)], fill=GOLD)
    star(d, cx - 1.0 * s, cy - 0.75 * s, 0.16 * s, SKY)


def _w_historical(d, cx, cy, s):
    # an old book with a quill and a clock: a historical novel
    book(d, cx - 0.2 * s, cy + 0.2 * s, 0.85 * s)
    d.polygon([(cx + 0.55 * s, cy - 0.95 * s), (cx + 1.1 * s, cy - 0.4 * s),
               (cx + 0.7 * s, cy - 0.2 * s)], fill=WHITE)
    d.line([(cx + 0.6 * s, cy - 0.5 * s), (cx + 1.0 * s, cy - 0.1 * s)],
           fill=WHITE, width=5)
    clock(d, cx - 0.95 * s, cy - 0.7 * s, 0.28 * s)


def _w_chemical(d, cx, cy, s):
    # flask with green liquid + a drop: chemicals
    _flask(d, cx - 0.15 * s, cy + 0.05 * s, 0.85 * s, GREEN)
    drop(d, cx + 0.95 * s, cy - 0.55 * s, 0.22 * s, SKY)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.18 * s)


def _w_logical(d, cx, cy, s):
    # two puzzle pieces fitting together + a check
    d.rounded_rectangle([cx - 0.95 * s, cy - 0.45 * s, cx - 0.05 * s,
                         cy + 0.45 * s], radius=int(0.1 * s), fill=WHITE)
    d.rounded_rectangle([cx + 0.05 * s, cy - 0.45 * s, cx + 0.95 * s,
                         cy + 0.45 * s], radius=int(0.1 * s), fill=SKY)
    d.ellipse([cx - 0.22 * s, cy - 0.22 * s, cx + 0.22 * s, cy + 0.22 * s],
              fill=GOLD)
    check(d, cx + 0.95 * s, cy + 0.7 * s, 0.32 * s)


def _w_practical(d, cx, cy, s):
    # a wrench + a gear: a practical tool
    _wrench(d, cx - 0.25 * s, cy - 0.1 * s, 0.85 * s)
    gear(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s)
    check(d, cx - 0.95 * s, cy - 0.75 * s, 0.32 * s)


def _w_typical(d, cx, cy, s):
    # three identical cups; the middle one is gold-ringed: the typical one
    cup(d, cx - 0.85 * s, cy + 0.1 * s, 0.45 * s)
    cup(d, cx, cy + 0.1 * s, 0.45 * s, GOLD)
    cup(d, cx + 0.85 * s, cy + 0.1 * s, 0.45 * s)
    ring(d, cx, cy + 0.1 * s, 0.62 * s, GOLD, w=7)
    check(d, cx, cy - 0.75 * s, 0.3 * s)

# ------------------------------------------------------------------ -ate video
def _w_create(d, cx, cy, s):
    # an artist painting a gold star on a canvas
    figure(d, cx - 0.75 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.75 * s, cy + 0.3 * s, 0.7 * s)
    d.rectangle([cx - 0.15 * s, cy - 0.9 * s, cx + 1.15 * s, cy + 0.1 * s],
                fill=WHITE)
    star(d, cx + 0.5 * s, cy - 0.4 * s, 0.32 * s)
    d.line([(cx - 0.15 * s, cy + 0.1 * s), (cx - 0.4 * s, cy + 0.9 * s)],
           fill=WHITE, width=6)
    d.line([(cx + 1.15 * s, cy + 0.1 * s), (cx + 1.4 * s, cy + 0.9 * s)],
           fill=WHITE, width=6)
    pencil(d, cx - 0.35 * s, cy - 0.35 * s, 0.4 * s)


def _w_celebrate(d, cx, cy, s):
    # a cheering figure with balloons and confetti stars
    figure(d, cx, cy + 0.4 * s, 0.75 * s, WHITE)
    _smile(d, cx, cy + 0.4 * s, 0.75 * s)
    _arms_up(d, cx, cy + 0.4 * s, 0.75 * s)
    for dx, dy, c in ((-0.75, -0.65, RED), (0.0, -0.9, GOLD),
                      (0.75, -0.65, SKY)):
        d.ellipse([cx + (dx - 0.22) * s, cy + (dy - 0.3) * s,
                   cx + (dx + 0.22) * s, cy + (dy + 0.3) * s], fill=c)
        d.line([(cx + dx * s, cy + (dy + 0.3) * s),
                (cx + dx * s, cy + (dy + 0.75) * s)], fill=WHITE, width=4)
    star(d, cx - 1.1 * s, cy - 0.2 * s, 0.18 * s)
    star(d, cx + 1.1 * s, cy - 0.2 * s, 0.16 * s, SKY)


def _w_decorate(d, cx, cy, s):
    # a house with a garland of coloured dots over the roof
    house(d, cx, cy + 0.15 * s, 0.85 * s)
    for dx, dy, c in ((-0.75, -0.75, RED), (-0.38, -0.95, GOLD),
                      (0.0, -1.0, GREEN), (0.38, -0.95, SKY),
                      (0.75, -0.75, RED)):
        d.ellipse([cx + (dx - 0.11) * s, cy + (dy - 0.11) * s,
                   cx + (dx + 0.11) * s, cy + (dy + 0.11) * s], fill=c)
    star(d, cx, cy - 0.55 * s, 0.2 * s)


# ------------------------------------------------------------------ -ate added
def _w_educate(d, cx, cy, s):
    # a teacher at a board, a small student, an upward arrow
    figure(d, cx - 0.65 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.65 * s, cy + 0.25 * s, 0.75 * s)
    d.line([(cx - 0.35 * s, cy + 0.1 * s), (cx + 0.05 * s, cy - 0.15 * s)],
           fill=WHITE, width=7)
    sign_board(d, cx + 0.55 * s, cy - 0.4 * s, 0.55 * s)
    figure(d, cx + 0.85 * s, cy + 0.55 * s, 0.45 * s, SKY)
    _smile(d, cx + 0.85 * s, cy + 0.55 * s, 0.45 * s)
    arrow_up(d, cx - 1.05 * s, cy - 0.1 * s, cy - 0.6 * s, GOLD, w=6)


def _w_operate(d, cx, cy, s):
    # a machine with buttons and a gear: operate the machine
    d.rectangle([cx - 0.9 * s, cy - 0.5 * s, cx + 0.9 * s, cy + 0.7 * s],
                outline=WHITE, width=7)
    for dx, c in ((-0.55, RED), (0.0, GOLD), (0.55, GREEN)):
        d.ellipse([cx + (dx - 0.16) * s, cy - 0.4 * s,
                   cx + (dx + 0.16) * s, cy - 0.08 * s], fill=c)
    d.line([(cx - 0.6 * s, cy + 0.3 * s), (cx + 0.6 * s, cy + 0.3 * s)],
           fill=SKY, width=6)
    gear(d, cx + 0.85 * s, cy - 0.75 * s, 0.35 * s)
    check(d, cx - 0.95 * s, cy + 0.7 * s, 0.3 * s)


def _w_separate(d, cx, cy, s):
    # two boxes kept apart by a gold divider, arrows pointing away
    box(d, cx - 0.7 * s, cy + 0.15 * s, 0.55 * s)
    box(d, cx + 0.7 * s, cy + 0.15 * s, 0.55 * s, SKY)
    d.line([(cx, cy - 0.6 * s), (cx, cy + 0.85 * s)], fill=GOLD, width=8)
    arrow_left(d, cx - 1.25 * s, cx - 0.45 * s, cy - 0.75 * s, GOLD, w=6)
    arrow_right(d, cx + 0.45 * s, cx + 1.25 * s, cy - 0.75 * s, GOLD, w=6)


def _w_graduate(d, cx, cy, s):
    # a mortarboard above a diploma scroll
    _cap(d, cx, cy - 0.4 * s, 0.85 * s)
    d.rounded_rectangle([cx - 0.7 * s, cy + 0.45 * s, cx + 0.7 * s,
                         cy + 0.95 * s], radius=int(0.1 * s), fill=WHITE)
    d.line([(cx - 0.45 * s, cy + 0.62 * s), (cx + 0.45 * s, cy + 0.62 * s)],
           fill=SKY, width=5)
    d.line([(cx - 0.45 * s, cy + 0.8 * s), (cx + 0.2 * s, cy + 0.8 * s)],
           fill=GOLD, width=5)
    star(d, cx + 1.05 * s, cy - 0.85 * s, 0.18 * s)


def _w_locate(d, cx, cy, s):
    # a map with a route and a red pin: locate the place
    d.rectangle([cx - 0.95 * s, cy - 0.65 * s, cx + 0.95 * s, cy + 0.75 * s],
                outline=WHITE, width=6)
    d.line([(cx - 0.95 * s, cy - 0.1 * s), (cx + 0.95 * s, cy - 0.1 * s)],
           fill=SKY, width=5)
    d.line([(cx - 0.95 * s, cy + 0.35 * s), (cx + 0.95 * s, cy + 0.35 * s)],
           fill=SKY, width=5)
    d.line([(cx - 0.7 * s, cy + 0.5 * s), (cx - 0.1 * s, cy),
            (cx + 0.3 * s, cy + 0.2 * s)], fill=GOLD, width=6,
           joint='curve')
    _pin(d, cx + 0.45 * s, cy - 0.35 * s, 0.45 * s)
    mag(d, cx - 0.85 * s, cy - 0.75 * s, 0.3 * s)


def _w_donate(d, cx, cy, s):
    # two figures sharing a red heart, a gift box below
    fig2(d, cx, cy + 0.4 * s, 0.85 * s)
    _smile(d, cx - 0.47 * s, cy + 0.4 * s, 0.53 * s)
    _smile(d, cx + 0.47 * s, cy + 0.4 * s, 0.53 * s)
    heart(d, cx, cy - 0.65 * s, 0.4 * s, RED)
    box(d, cx, cy + 0.95 * s, 0.3 * s, GOLD)
    star(d, cx + 1.05 * s, cy - 0.7 * s, 0.16 * s)


def _w_calculate(d, cx, cy, s):
    # a calculator showing 123 with a grid of buttons
    d.rounded_rectangle([cx - 0.8 * s, cy - 0.9 * s, cx + 0.8 * s,
                         cy + 0.9 * s], radius=int(0.12 * s),
                        outline=WHITE, width=7)
    d.rectangle([cx - 0.6 * s, cy - 0.7 * s, cx + 0.6 * s, cy - 0.3 * s],
                fill=SKY)
    txt(d, cx, cy - 0.5 * s, '123', 0.32 * s, NAVY)
    for row, ry in enumerate((0.0, 0.35, 0.7)):
        for col, dx in enumerate((-0.45, 0.0, 0.45)):
            c = GOLD if (row + col) % 2 == 0 else WHITE
            d.rectangle([cx + (dx - 0.14) * s, cy + (ry - 0.12) * s,
                         cx + (dx + 0.14) * s, cy + (ry + 0.12) * s], fill=c)


def _w_activate(d, cx, cy, s):
    # a big gold power button with a white bolt
    d.ellipse([cx - 0.75 * s, cy - 0.75 * s, cx + 0.75 * s, cy + 0.75 * s],
              fill=GOLD)
    _bolt(d, cx, cy, 0.7 * s, WHITE)
    ring(d, cx, cy, 0.95 * s, GOLD, w=7)
    star(d, cx + 1.05 * s, cy - 0.85 * s, 0.18 * s, SKY)


def _w_communicate(d, cx, cy, s):
    # two figures with speech bubbles, a double arrow below
    fig2(d, cx, cy + 0.45 * s, 0.8 * s)
    _smile(d, cx - 0.44 * s, cy + 0.45 * s, 0.5 * s)
    _smile(d, cx + 0.44 * s, cy + 0.45 * s, 0.5 * s)
    speech(d, cx - 0.75 * s, cy - 0.65 * s, 0.38 * s)
    speech(d, cx + 0.75 * s, cy - 0.65 * s, 0.38 * s, SKY)
    arrow_both(d, cx - 0.9 * s, cx + 0.9 * s, cy + 0.95 * s, GOLD, w=6)


def _w_navigate(d, cx, cy, s):
    # a ship on waves with a compass rose above
    ship(d, cx - 0.1 * s, cy + 0.4 * s, 0.8 * s)
    _compass(d, cx + 0.85 * s, cy - 0.65 * s, 0.5 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.16 * s)


def _w_rotate(d, cx, cy, s):
    # a wheel with a gold circular arrow around it
    wheel(d, cx, cy, 0.65 * s)
    d.arc([cx - 1.1 * s, cy - 1.1 * s, cx + 1.1 * s, cy + 1.1 * s],
          start=30, end=300, fill=GOLD, width=8)
    d.polygon([(cx + 0.95 * s, cy - 0.55 * s), (cx + 1.25 * s, cy - 0.75 * s),
               (cx + 1.15 * s, cy - 0.3 * s)], fill=GOLD)


def _w_vibrate(d, cx, cy, s):
    # a phone shaking: zigzag lines on both sides
    phone(d, cx, cy, 0.85 * s)
    for sgn in (-1, 1):
        d.line([(cx + sgn * 0.95 * s, cy - 0.6 * s),
                (cx + sgn * 1.15 * s, cy - 0.3 * s),
                (cx + sgn * 0.95 * s, cy),
                (cx + sgn * 1.15 * s, cy + 0.3 * s),
                (cx + sgn * 0.95 * s, cy + 0.6 * s)],
               fill=GOLD, width=6, joint='curve')
    star(d, cx, cy - 0.95 * s, 0.16 * s)


def _w_investigate(d, cx, cy, s):
    # a magnifier following a trail of footprints
    for dx, dy in ((-0.95, 0.75), (-0.65, 0.45), (-0.35, 0.6),
                   (-0.05, 0.3), (0.25, 0.45)):
        d.ellipse([cx + (dx - 0.1) * s, cy + (dy - 0.14) * s,
                   cx + (dx + 0.1) * s, cy + (dy + 0.14) * s], fill=WHITE)
    mag(d, cx + 0.6 * s, cy - 0.45 * s, 0.6 * s)
    star(d, cx + 0.6 * s, cy - 0.45 * s, 0.2 * s, SKY)


def _w_eliminate(d, cx, cy, s):
    # waste going out of a bin, arrow out + check
    d.polygon([(cx - 0.65 * s, cy - 0.2 * s), (cx + 0.65 * s, cy - 0.2 * s),
               (cx + 0.45 * s, cy + 0.9 * s), (cx - 0.45 * s, cy + 0.9 * s)],
              fill=WHITE)
    d.rectangle([cx - 0.75 * s, cy - 0.4 * s, cx + 0.75 * s, cy - 0.2 * s],
                fill=GOLD)
    arrow_right(d, cx + 0.55 * s, cx + 1.3 * s, cy - 0.7 * s, GOLD, w=6)
    check(d, cx - 0.95 * s, cy - 0.7 * s, 0.3 * s)


def _w_demonstrate(d, cx, cy, s):
    # a figure pointing at a board with a star on it
    figure(d, cx - 0.7 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.7 * s, cy + 0.25 * s, 0.75 * s)
    d.line([(cx - 0.4 * s, cy + 0.1 * s), (cx + 0.05 * s, cy - 0.2 * s)],
           fill=WHITE, width=7)
    sign_board(d, cx + 0.6 * s, cy - 0.35 * s, 0.55 * s)
    star(d, cx + 0.6 * s, cy - 0.35 * s, 0.22 * s)
    star(d, cx - 1.05 * s, cy - 0.8 * s, 0.16 * s, SKY)


def _w_motivate(d, cx, cy, s):
    # a coach with a megaphone cheering a runner on
    megaphone(d, cx - 0.65 * s, cy - 0.35 * s, 0.6 * s)
    figure(d, cx - 0.65 * s, cy + 0.5 * s, 0.55 * s, WHITE)
    _smile(d, cx - 0.65 * s, cy + 0.5 * s, 0.55 * s)
    figure(d, cx + 0.55 * s, cy + 0.3 * s, 0.7 * s, SKY)
    _smile(d, cx + 0.55 * s, cy + 0.3 * s, 0.7 * s)
    wind_lines(d, cx + 0.15 * s, cy + 0.55 * s, 0.4 * s)
    star(d, cx + 0.95 * s, cy - 0.8 * s, 0.2 * s)


def _w_hesitate(d, cx, cy, s):
    # a worried figure between two opposite arrows: which way?
    figure(d, cx, cy + 0.25 * s, 0.8 * s, WHITE)
    _frown(d, cx, cy + 0.25 * s, 0.8 * s)
    arrow_left(d, cx - 1.25 * s, cx - 0.25 * s, cy - 0.7 * s, GOLD, w=6)
    arrow_right(d, cx + 0.25 * s, cx + 1.25 * s, cy - 0.7 * s, SKY, w=6)
    drop(d, cx - 0.7 * s, cy - 0.35 * s, 0.16 * s)

# ------------------------------------------------------------------ -ify video
def _w_identify(d, cx, cy, s):
    # an ID card (figure + lines) with a magnifier over it
    d.rectangle([cx - 0.95 * s, cy - 0.7 * s, cx + 0.95 * s, cy + 0.7 * s],
                outline=WHITE, width=7)
    figure(d, cx - 0.55 * s, cy + 0.05 * s, 0.55 * s, SKY)
    for dy in (-0.35, 0.0, 0.35):
        d.line([(cx - 0.05 * s, cy + dy * s), (cx + 0.75 * s, cy + dy * s)],
               fill=GOLD, width=6)
    mag(d, cx + 0.55 * s, cy - 0.5 * s, 0.4 * s)
    check(d, cx + 0.9 * s, cy + 0.65 * s, 0.3 * s)


def _w_satisfy(d, cx, cy, s):
    # a smiling figure with a full cup and a heart: satisfied
    figure(d, cx - 0.25 * s, cy + 0.3 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.3 * s, 0.8 * s)
    cup(d, cx + 0.8 * s, cy + 0.45 * s, 0.5 * s, GOLD)
    heart(d, cx + 0.55 * s, cy - 0.7 * s, 0.32 * s, RED)
    star(d, cx - 1.0 * s, cy - 0.7 * s, 0.18 * s)


def _w_simplify(d, cx, cy, s):
    # a tangled zigzag becomes a straight line: simplify
    d.line([(cx - 1.25 * s, cy - 0.35 * s), (cx - 0.95 * s, cy + 0.35 * s),
            (cx - 0.65 * s, cy - 0.35 * s), (cx - 0.35 * s, cy + 0.35 * s)],
           fill=SKY, width=7, joint='curve')
    arrow_right(d, cx - 0.3 * s, cx + 0.3 * s, cy, GOLD, w=7)
    d.line([(cx + 0.4 * s, cy), (cx + 1.2 * s, cy)], fill=GOLD, width=8)
    check(d, cx + 0.9 * s, cy + 0.55 * s, 0.32 * s)


# ------------------------------------------------------------------ -ify added
def _w_purify(d, cx, cy, s):
    # a funnel dripping one clean drop, green check
    d.polygon([(cx - 0.8 * s, cy - 0.85 * s), (cx + 0.8 * s, cy - 0.85 * s),
               (cx, cy + 0.05 * s)], outline=WHITE, width=7)
    d.line([(cx, cy + 0.05 * s), (cx, cy + 0.35 * s)], fill=WHITE, width=7)
    drop(d, cx, cy + 0.65 * s, 0.28 * s, SKY)
    check(d, cx + 0.95 * s, cy + 0.6 * s, 0.32 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.16 * s)


def _w_beautify(d, cx, cy, s):
    # a flower made beautiful: sparkles around it
    _flower(d, cx - 0.1 * s, cy + 0.05 * s, 0.85 * s)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.2 * s)
    star(d, cx + 0.95 * s, cy - 0.75 * s, 0.18 * s, SKY)
    star(d, cx + 1.05 * s, cy + 0.5 * s, 0.16 * s)


def _w_classify(d, cx, cy, s):
    # three boxes, each with its own shape on top: sorted
    box(d, cx - 0.85 * s, cy + 0.35 * s, 0.45 * s)
    box(d, cx, cy + 0.35 * s, 0.45 * s, SKY)
    box(d, cx + 0.85 * s, cy + 0.35 * s, 0.45 * s)
    d.ellipse([cx - 1.05 * s, cy - 0.55 * s, cx - 0.65 * s, cy - 0.15 * s],
              fill=RED)
    d.rectangle([cx - 0.2 * s, cy - 0.55 * s, cx + 0.2 * s, cy - 0.15 * s],
                fill=GOLD)
    d.polygon([(cx + 0.85 * s, cy - 0.55 * s), (cx + 1.1 * s, cy - 0.15 * s),
               (cx + 0.6 * s, cy - 0.15 * s)], fill=GREEN)
    check(d, cx, cy - 0.85 * s, 0.28 * s)


def _w_clarify(d, cx, cy, s):
    # the sun coming out of a cloud, an open eye below: clear
    cloud(d, cx - 0.35 * s, cy - 0.55 * s, 0.6 * s, SKY)
    sun(d, cx + 0.8 * s, cy - 0.65 * s, 0.35 * s)
    eye(d, cx, cy + 0.5 * s, 0.45 * s)
    check(d, cx + 0.95 * s, cy + 0.6 * s, 0.3 * s)


def _w_solidify(d, cx, cy, s):
    # a drop becomes an ice cube: solidify
    drop(d, cx - 0.75 * s, cy - 0.2 * s, 0.3 * s, SKY)
    arrow_right(d, cx - 0.35 * s, cx + 0.25 * s, cy - 0.2 * s, GOLD, w=7)
    d.rectangle([cx + 0.35 * s, cy - 0.55 * s, cx + 1.05 * s, cy + 0.15 * s],
                fill=SKY)
    d.rectangle([cx + 0.35 * s, cy - 0.55 * s, cx + 1.05 * s, cy + 0.15 * s],
                outline=WHITE, width=5)
    star(d, cx + 0.7 * s, cy - 0.2 * s, 0.18 * s, WHITE)
    star(d, cx + 0.7 * s, cy + 0.55 * s, 0.16 * s)


def _w_liquefy(d, cx, cy, s):
    # an ice cube melting in the sun into a drop
    d.rectangle([cx - 1.05 * s, cy - 0.15 * s, cx - 0.35 * s, cy + 0.55 * s],
                fill=SKY)
    d.rectangle([cx - 1.05 * s, cy - 0.15 * s, cx - 0.35 * s, cy + 0.55 * s],
                outline=WHITE, width=5)
    sun(d, cx + 0.35 * s, cy - 0.6 * s, 0.4 * s)
    drop(d, cx + 0.55 * s, cy + 0.55 * s, 0.28 * s, SKY)
    arrow_down(d, cx + 0.55 * s, cy - 0.05 * s, cy + 0.2 * s, GOLD, w=6)


def _w_magnify(d, cx, cy, s):
    # a magnifier over tiny dots, a big star beside it: enlarged
    mag(d, cx - 0.15 * s, cy - 0.2 * s, 0.7 * s)
    for dx, dy in ((-0.35, -0.35), (0.0, -0.15), (-0.1, 0.1)):
        d.ellipse([cx + (dx - 0.07) * s, cy + (dy - 0.07) * s,
                   cx + (dx + 0.07) * s, cy + (dy + 0.07) * s], fill=NAVY)
    star(d, cx + 0.95 * s, cy + 0.55 * s, 0.35 * s)


def _w_amplify(d, cx, cy, s):
    # a megaphone with big gold sound waves
    megaphone(d, cx - 0.55 * s, cy, 0.7 * s)
    for r in (0.45, 0.7):
        d.arc([cx + 0.45 * s - r * s, cy - r * s,
               cx + 0.45 * s + r * s, cy + r * s],
              start=300, end=60, fill=GOLD, width=7)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.16 * s, SKY)


def _w_terrify(d, cx, cy, s):
    # a frightened figure under a thundercloud
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _frown(d, cx - 0.35 * s, cy + 0.3 * s, 0.75 * s)
    cloud(d, cx + 0.65 * s, cy - 0.75 * s, 0.5 * s, SKY)
    _bolt(d, cx + 0.65 * s, cy - 0.1 * s, 0.5 * s)
    drop(d, cx - 0.85 * s, cy - 0.5 * s, 0.15 * s)


def _w_horrify(d, cx, cy, s):
    # a shocked figure, arms up, at terrible news (a document)
    figure(d, cx - 0.45 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _frown(d, cx - 0.45 * s, cy + 0.3 * s, 0.75 * s)
    _arms_up(d, cx - 0.45 * s, cy + 0.3 * s, 0.75 * s)
    doc(d, cx + 0.65 * s, cy - 0.35 * s, 0.55 * s)
    _bolt(d, cx + 0.65 * s, cy - 0.35 * s, 0.4 * s, RED)
    star(d, cx + 0.65 * s, cy - 0.95 * s, 0.14 * s, RED)


def _w_notify(d, cx, cy, s):
    # a bell ringing over an envelope: notify by mail
    _bell(d, cx - 0.35 * s, cy - 0.55 * s, 0.55 * s)
    envelope(d, cx + 0.15 * s, cy + 0.55 * s, 0.55 * s)
    for r in (0.35, 0.55):
        d.arc([cx + 0.35 * s - r * s, cy - 0.55 * s - r * s,
               cx + 0.35 * s + r * s, cy - 0.55 * s + r * s],
              start=300, end=60, fill=GOLD, width=5)
    star(d, cx - 1.05 * s, cy - 0.8 * s, 0.16 * s, SKY)


def _w_verify(d, cx, cy, s):
    # a document with a big green check: verified
    doc(d, cx - 0.15 * s, cy - 0.1 * s, 0.85 * s)
    check(d, cx + 0.8 * s, cy + 0.6 * s, 0.45 * s)
    star(d, cx - 0.95 * s, cy - 0.8 * s, 0.18 * s)


def _w_modify(d, cx, cy, s):
    # a pencil editing a document: modify the plan
    doc(d, cx - 0.2 * s, cy + 0.05 * s, 0.8 * s)
    pencil(d, cx + 0.7 * s, cy - 0.55 * s, 0.5 * s)
    d.line([(cx - 0.65 * s, cy + 0.5 * s), (cx + 0.25 * s, cy + 0.5 * s)],
           fill=GOLD, width=6)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.16 * s, SKY)


def _w_certify(d, cx, cy, s):
    # a certificate with a gold seal and ribbon
    doc(d, cx, cy - 0.15 * s, 0.85 * s)
    d.ellipse([cx + 0.35 * s, cy + 0.35 * s, cx + 0.85 * s, cy + 0.85 * s],
              fill=GOLD)
    d.polygon([(cx + 0.45 * s, cy + 0.8 * s), (cx + 0.75 * s, cy + 0.8 * s),
               (cx + 0.6 * s, cy + 1.1 * s)], fill=RED)
    star(d, cx, cy - 0.15 * s, 0.25 * s)
    star(d, cx - 0.95 * s, cy - 0.85 * s, 0.16 * s, SKY)


def _w_justify(d, cx, cy, s):
    # balanced scales with a check: justified
    scale(d, cx, cy - 0.1 * s, 0.8 * s)
    d.ellipse([cx - 1.12 * s, cy + 0.28 * s, cx - 0.88 * s, cy + 0.52 * s],
              fill=GOLD)
    d.ellipse([cx + 0.88 * s, cy + 0.28 * s, cx + 1.12 * s, cy + 0.52 * s],
              fill=GOLD)
    check(d, cx + 0.95 * s, cy + 0.7 * s, 0.3 * s)


def _w_glorify(d, cx, cy, s):
    # a hero on a pedestal, arms up, rays and stars
    d.rectangle([cx - 0.7 * s, cy + 0.55 * s, cx + 0.7 * s, cy + 0.95 * s],
                fill=WHITE)
    figure(d, cx, cy - 0.15 * s, 0.7 * s, GOLD)
    _smile(d, cx, cy - 0.15 * s, 0.7 * s)
    _arms_up(d, cx, cy - 0.15 * s, 0.7 * s, GOLD)
    star(d, cx - 1.0 * s, cy - 0.8 * s, 0.2 * s)
    star(d, cx + 1.0 * s, cy - 0.8 * s, 0.18 * s, SKY)
    star(d, cx + 1.05 * s, cy + 0.4 * s, 0.15 * s)


def _w_electrify(d, cx, cy, s):
    # a train under a big gold bolt: electrified railway
    train(d, cx - 0.1 * s, cy + 0.35 * s, 0.8 * s)
    _bolt(d, cx + 0.9 * s, cy - 0.6 * s, 0.55 * s)
    d.line([(cx - 1.1 * s, cy + 0.85 * s), (cx + 1.1 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)


def _w_humidify(d, cx, cy, s):
    # a humidifier box steaming mist into a cloud
    d.rounded_rectangle([cx - 0.7 * s, cy - 0.05 * s, cx + 0.7 * s,
                         cy + 0.9 * s], radius=int(0.12 * s),
                        outline=WHITE, width=7)
    d.ellipse([cx - 0.2 * s, cy + 0.25 * s, cx + 0.2 * s, cy + 0.65 * s],
              fill=SKY)
    for dx in (-0.35, 0.0, 0.35):
        d.arc([cx + (dx - 0.15) * s, cy - 0.75 * s,
               cx + (dx + 0.15) * s, cy - 0.25 * s],
              start=180, end=360, fill=SKY, width=5)
    cloud(d, cx + 0.85 * s, cy - 0.75 * s, 0.35 * s, SKY)


def _w_quantify(d, cx, cy, s):
    # a bar chart with numbers 1, 2, 3: quantify
    d.line([(cx - 1.1 * s, cy + 0.85 * s), (cx + 1.1 * s, cy + 0.85 * s)],
           fill=WHITE, width=7)
    for dx, h, c, n in ((-0.7, 0.4, SKY, '1'), (0.0, 0.75, WHITE, '2'),
                        (0.7, 1.1, GOLD, '3')):
        d.rectangle([cx + (dx - 0.25) * s, cy + (0.85 - h) * s,
                     cx + (dx + 0.25) * s, cy + 0.85 * s], fill=c)
        txt(d, cx + dx * s, cy + (0.6 - h) * s, n, 0.32 * s, GOLD)

# ------------------------------------------------------------------ thumbnails
def _p_prefix_suf_ic(d, cx, cy, s):
    """-ic thumbnail: an atom — the science/adjective suffix."""
    d.ellipse([cx - 1.0 * s, cy - 0.35 * s, cx + 1.0 * s, cy + 0.35 * s],
              outline=SKY, width=8)
    d.ellipse([cx - 0.35 * s, cy - 1.0 * s, cx + 0.35 * s, cy + 1.0 * s],
              outline=WHITE, width=8)
    d.ellipse([cx - 0.28 * s, cy - 0.28 * s, cx + 0.28 * s, cy + 0.28 * s],
              fill=GOLD)
    d.ellipse([cx + 0.93 * s - 0.12 * s, cy - 0.12 * s,
               cx + 0.93 * s + 0.12 * s, cy + 0.12 * s], fill=RED)


def _p_prefix_suf_ate(d, cx, cy, s):
    """-ate thumbnail: a gear with a gold arrow — the making/doing suffix."""
    gear(d, cx, cy - 0.1 * s, 0.85 * s)
    arrow_right(d, cx - 1.15 * s, cx + 1.15 * s, cy + 0.85 * s, GOLD, w=8)
    star(d, cx + 1.05 * s, cy - 0.85 * s, 0.2 * s)


def _p_prefix_suf_ify(d, cx, cy, s):
    """-ify thumbnail: a wand turning a plain circle into a gold star."""
    d.ellipse([cx - 1.05 * s, cy - 0.15 * s, cx - 0.45 * s, cy + 0.45 * s],
              outline=WHITE, width=7)
    arrow_right(d, cx - 0.35 * s, cx + 0.35 * s, cy + 0.15 * s, GOLD, w=7)
    star(d, cx + 0.75 * s, cy + 0.15 * s, 0.35 * s)
    d.line([(cx + 0.35 * s, cy - 0.9 * s), (cx + 0.85 * s, cy - 0.35 * s)],
           fill=GOLD, width=8)
    star(d, cx + 0.9 * s, cy - 0.5 * s, 0.22 * s)


# ------------------------------------------------------------------ registry
PICTOS = {
    # -ic (23)
    'historic': _w_historic, 'electric': _w_electric,
    'scientific': _w_scientific, 'volcanic': _w_volcanic,
    'atomic': _w_atomic, 'magnetic': _w_magnetic,
    'metallic': _w_metallic, 'plastic': _w_plastic,
    'athletic': _w_athletic, 'artistic': _w_artistic,
    'heroic': _w_heroic, 'comic': _w_comic,
    'gigantic': _w_gigantic, 'basic': _w_basic,
    'classic': _w_classic, 'dramatic': _w_dramatic,
    'organic': _w_organic, 'economic': _w_economic,
    'historical': _w_historical, 'chemical': _w_chemical,
    'logical': _w_logical, 'practical': _w_practical,
    'typical': _w_typical,
    # -ate (20)
    'create': _w_create, 'celebrate': _w_celebrate,
    'decorate': _w_decorate, 'educate': _w_educate,
    'operate': _w_operate, 'separate': _w_separate,
    'graduate': _w_graduate, 'locate': _w_locate,
    'donate': _w_donate, 'calculate': _w_calculate,
    'activate': _w_activate, 'communicate': _w_communicate,
    'navigate': _w_navigate, 'rotate': _w_rotate,
    'vibrate': _w_vibrate, 'investigate': _w_investigate,
    'eliminate': _w_eliminate, 'demonstrate': _w_demonstrate,
    'motivate': _w_motivate, 'hesitate': _w_hesitate,
    # -ify (22)
    'identify': _w_identify, 'satisfy': _w_satisfy,
    'simplify': _w_simplify, 'purify': _w_purify,
    'beautify': _w_beautify, 'classify': _w_classify,
    'clarify': _w_clarify, 'solidify': _w_solidify,
    'liquefy': _w_liquefy, 'magnify': _w_magnify,
    'amplify': _w_amplify, 'terrify': _w_terrify,
    'horrify': _w_horrify, 'notify': _w_notify,
    'verify': _w_verify, 'modify': _w_modify,
    'certify': _w_certify, 'justify': _w_justify,
    'glorify': _w_glorify, 'electrify': _w_electrify,
    'humidify': _w_humidify, 'quantify': _w_quantify,
    # thumbnails (3)
    'prefix-suf-ic': _p_prefix_suf_ic,
    'prefix-suf-ate': _p_prefix_suf_ate,
    'prefix-suf-ify': _p_prefix_suf_ify,
}
