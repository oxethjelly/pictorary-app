#!/usr/bin/env python3
"""Pictograms for Pictorary — suffix batch 1, group 4: -en and -ness
(46 words + 2 suffix thumbnails).

Style: same flat pictogram style as picto_v11/v12 (navy + gold/white/
sky/red/green/orange, faceless, no busy background). Reuses picto_v11's
helpers plus the video module's primitives (P.*). Text inside pictures
is numbers / unit symbols only.

-en verbs mean "to make ~": each is drawn as a BEFORE -> AFTER change
(small picture left, gold arrow, changed picture right).
-ness nouns are abstract states: each is drawn as the most concrete
scene / object that shows the state.

Each fn(d, cx, cy, s): draws one meaning-picture centred at (cx, cy).
s is the half-width unit; the picture spans roughly cx +/- 1.6*s.

Render: tools/render_v14.py (same crop/pad/resize as render_v12.py).
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import picto_v11 as V
import picto_v12 as V12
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
drop = V12.drop
flame = V12.flame
snow = V12.snow
cup = V12.cup
bottle = V12.bottle
ring = V12.ring
redx = V12.redx
mag = V12.mag
half_disc = V12.half_disc
dots = V12.dots
uline = V12.uline
across = V12.across
out_a = V12.out_a
in_a = V12.in_a
wrong = V12.wrong
down_a = V12.down_a
up_a = V12.up_a
scale = V12.scale
magnet = V12.magnet
car = V12.car
ship = V12.ship
bridge = V12.bridge


# ------------------------------------------------------------------ helpers
def _hbar(d, cx, cy, w, h, color):
    d.rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], fill=color)


def _vbar(d, cx, cy, w, h, color):
    d.rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], fill=color)


def _mid_arrow(d, cx, cy, s, color=GOLD):
    """Gold arrow between a before (left) and after (right) picture."""
    arrow_right(d, cx - 0.30 * s, cx + 0.30 * s, cy, color, 9)


def _disc(d, cx, cy, r, color):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


def _knot(d, cx, cy, r, color, s, slack=0.0):
    """A rope knot: loop + two loose ends. slack stretches the ends."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=8)
    d.line([(cx - r, cy + 0.3 * r), (cx - r - 0.45 * s - slack,
                                     cy + 0.55 * s)],
           fill=color, width=8)
    d.line([(cx + r, cy - 0.3 * r), (cx + r + 0.45 * s + slack,
                                     cy - 0.55 * s)],
           fill=color, width=8)


def _pencil_h(d, cx, cy, s, sharp, color=GOLD):
    """Horizontal pencil. sharp=True: long pointed tip + star."""
    d.rectangle([cx - 0.55 * s, cy - 0.14 * s, cx + 0.15 * s, cy + 0.14 * s],
                fill=color)
    if sharp:
        d.polygon([(cx + 0.15 * s, cy - 0.14 * s),
                   (cx + 0.15 * s, cy + 0.14 * s),
                   (cx + 0.62 * s, cy)], fill=CREAM)
        star(d, cx + 0.45 * s, cy - 0.45 * s, 0.16 * s, GOLD)
    else:
        d.rectangle([cx + 0.15 * s, cy - 0.14 * s, cx + 0.30 * s,
                     cy + 0.14 * s], fill=CREAM)


def _bow_fig(d, cx, cy, s, color=WHITE):
    """Figure bowing forward (head low, body slanted)."""
    d.ellipse([cx - 0.55 * s, cy - 0.30 * s, cx - 0.05 * s, cy + 0.20 * s],
              fill=color)
    d.polygon([(cx - 0.30 * s, cy + 0.05 * s),
               (cx + 0.10 * s, cy - 0.05 * s),
               (cx + 0.45 * s, cy + 0.85 * s),
               (cx + 0.05 * s, cy + 0.85 * s)], fill=color)


def _bent_fig(d, cx, cy, s, color=SKY):
    """Thin figure bent over (weak)."""
    d.ellipse([cx - 0.28 * s, cy - 0.55 * s, cx + 0.12 * s, cy - 0.15 * s],
              fill=color)
    d.polygon([(cx - 0.12 * s, cy - 0.25 * s),
               (cx + 0.18 * s, cy - 0.35 * s),
               (cx + 0.42 * s, cy + 0.85 * s),
               (cx + 0.18 * s, cy + 0.85 * s)], fill=color)


def _steam(d, cx, cy, s, color=GOLD):
    for dx in (-0.25, 0.25):
        pts = []
        for k in range(13):
            t = k / 12
            pts.append((cx + dx * s + 0.08 * s * math.sin(t * math.pi * 2),
                        cy - 0.5 * s + t * 1.0 * s))
        d.line(pts, fill=color, width=6, joint='curve')


# ------------------------------------------------------------------ -en
def _w_brighten(d, cx, cy, s):
    _disc(d, cx - 0.78 * s, cy, 0.30 * s, CREAM)          # dim disc
    _mid_arrow(d, cx, cy, s)
    sun(d, cx + 0.78 * s, cy, 0.34 * s)                   # bright sun


def _w_soften(d, cx, cy, s):
    d.rectangle([cx - 1.15 * s, cy - 0.38 * s, cx - 0.41 * s, cy + 0.38 * s],
                fill=WHITE)                              # hard square
    _mid_arrow(d, cx, cy, s)
    d.ellipse([cx + 0.42 * s, cy - 0.34 * s, cx + 1.16 * s, cy + 0.34 * s],
              fill=SKY)                                  # soft round blob


def _w_harden(d, cx, cy, s):
    d.ellipse([cx - 1.16 * s, cy - 0.34 * s, cx - 0.42 * s, cy + 0.34 * s],
              fill=SKY)                                  # soft blob
    _mid_arrow(d, cx, cy, s)
    d.rectangle([cx + 0.41 * s, cy - 0.38 * s, cx + 1.15 * s, cy + 0.38 * s],
                fill=WHITE)                              # hard square


def _w_tighten(d, cx, cy, s):
    _knot(d, cx - 0.78 * s, cy, 0.38 * s, WHITE, s, slack=0.25 * s)  # loose knot
    _mid_arrow(d, cx, cy, s)
    _knot(d, cx + 0.78 * s, cy, 0.20 * s, GOLD, s, slack=0.0)       # tight knot


def _w_loosen(d, cx, cy, s):
    _knot(d, cx - 0.78 * s, cy, 0.20 * s, WHITE, s, slack=0.0)      # tight knot
    _mid_arrow(d, cx, cy, s)
    _knot(d, cx + 0.78 * s, cy, 0.38 * s, GOLD, s, slack=0.25 * s)  # loose knot


def _w_strengthen(d, cx, cy, s):
    _vbar(d, cx - 0.78 * s, cy, 0.16 * s, 0.85 * s, SKY)  # thin bar
    _mid_arrow(d, cx, cy, s)
    _vbar(d, cx + 0.78 * s, cy, 0.45 * s, 1.05 * s, GOLD)  # thick bar
    star(d, cx + 0.78 * s, cy - 0.75 * s, 0.17 * s, GOLD)


def _w_weaken(d, cx, cy, s):
    _vbar(d, cx - 0.78 * s, cy, 0.45 * s, 1.05 * s, GOLD)  # strong bar
    _mid_arrow(d, cx, cy, s)
    _vbar(d, cx + 0.78 * s, cy, 0.16 * s, 0.85 * s, SKY)   # thin bar
    arrow_down(d, cx + 1.25 * s, cy - 0.75 * s, cy - 0.15 * s, SKY, 7)


def _w_lengthen(d, cx, cy, s):
    _hbar(d, cx - 0.78 * s, cy, 0.65 * s, 0.22 * s, WHITE)  # short bar
    _mid_arrow(d, cx, cy, s)
    _hbar(d, cx + 0.78 * s, cy, 1.15 * s, 0.22 * s, GOLD)   # long bar


def _w_broaden(d, cx, cy, s):
    d.rectangle([cx - 1.05 * s, cy - 0.40 * s, cx - 0.51 * s, cy + 0.40 * s],
                outline=WHITE, width=7)                   # narrow box
    _mid_arrow(d, cx, cy, s)
    d.rectangle([cx + 0.30 * s, cy - 0.40 * s, cx + 1.30 * s, cy + 0.40 * s],
                outline=GOLD, width=7)                    # wide box


def _w_deepen(d, cx, cy, s):
    _hbar(d, cx - 0.78 * s, cy + 0.30 * s, 0.95 * s, 0.28 * s, SKY)  # shallow
    _mid_arrow(d, cx, cy, s)
    _hbar(d, cx + 0.78 * s, cy + 0.10 * s, 0.95 * s, 0.85 * s, SKY)  # deep
    arrow_down(d, cx + 0.78 * s, cy - 0.75 * s, cy - 0.35 * s, GOLD, 7)


def _w_flatten(d, cx, cy, s):
    _disc(d, cx - 0.78 * s, cy, 0.48 * s, GOLD)           # round ball
    _mid_arrow(d, cx, cy, s)
    d.ellipse([cx + 0.38 * s, cy - 0.12 * s, cx + 1.18 * s, cy + 0.12 * s],
              fill=WHITE)                                # flat shape
    arrow_down(d, cx + 0.78 * s, cy - 0.70 * s, cy - 0.28 * s, GOLD, 7)


def _w_sharpen(d, cx, cy, s):
    _pencil_h(d, cx - 0.78 * s, cy, 0.75 * s, sharp=False)  # blunt pencil
    _mid_arrow(d, cx, cy, s)
    _pencil_h(d, cx + 0.78 * s, cy, 0.75 * s, sharp=True)   # sharp pencil


def _w_whiten(d, cx, cy, s):
    _disc(d, cx - 0.78 * s, cy, 0.48 * s, RED)            # coloured shape
    _mid_arrow(d, cx, cy, s)
    _disc(d, cx + 0.78 * s, cy, 0.48 * s, WHITE)          # white shape


def _w_blacken(d, cx, cy, s):
    _disc(d, cx - 0.78 * s, cy, 0.48 * s, WHITE)          # white shape
    _mid_arrow(d, cx, cy, s)
    # dark shape: navy fill + white outline reads as black on navy
    d.ellipse([cx + 0.30 * s, cy - 0.48 * s, cx + 1.26 * s, cy + 0.48 * s],
              fill=NAVY, outline=WHITE, width=8)


def _w_redden(d, cx, cy, s):
    _disc(d, cx - 0.78 * s, cy, 0.48 * s, CREAM)          # pale shape
    _mid_arrow(d, cx, cy, s)
    _disc(d, cx + 0.78 * s, cy, 0.48 * s, RED)            # red shape


def _w_sweeten(d, cx, cy, s):
    cup(d, cx - 0.78 * s, cy + 0.10 * s, 0.75 * s, WHITE)  # plain cup
    _mid_arrow(d, cx, cy, s)
    cup(d, cx + 0.78 * s, cy + 0.15 * s, 0.75 * s, WHITE)  # sweet cup
    heart(d, cx + 0.78 * s, cy - 0.55 * s, 0.30 * s, RED)


def _w_dampen(d, cx, cy, s):
    d.rectangle([cx - 1.20 * s, cy - 0.30 * s, cx - 0.36 * s, cy + 0.30 * s],
                fill=WHITE)                              # dry cloth
    _mid_arrow(d, cx, cy, s)
    d.rectangle([cx + 0.36 * s, cy - 0.30 * s, cx + 1.20 * s, cy + 0.30 * s],
                fill=SKY)                                # wet cloth
    drop(d, cx + 0.62 * s, cy - 0.62 * s, 0.22 * s, SKY)
    drop(d, cx + 1.00 * s, cy - 0.70 * s, 0.16 * s, SKY)


def _w_roughen(d, cx, cy, s):
    d.line([(cx - 1.20 * s, cy), (cx - 0.36 * s, cy)], fill=WHITE,
           width=10)                                     # smooth surface
    _mid_arrow(d, cx, cy, s)
    pts = []
    for k in range(7):
        x = cx + 0.36 * s + k * (0.84 * s / 6)
        y = cy + (0.12 * s if k % 2 == 0 else -0.12 * s)
        pts.append((x, y))
    d.line(pts, fill=GOLD, width=10, joint='curve')      # rough surface


def _w_quicken(d, cx, cy, s):
    figure(d, cx - 0.78 * s, cy, 0.70 * s, WHITE)         # slow figure
    _mid_arrow(d, cx, cy, s)
    figure(d, cx + 0.82 * s, cy, 0.70 * s, GOLD)          # fast figure
    for i, dy in enumerate((-0.45, 0.0, 0.45)):
        d.line([(cx + 0.30 * s, cy + dy * s),
                (cx + 0.62 * s, cy + dy * s)], fill=SKY, width=7)


def _w_thicken(d, cx, cy, s):
    d.line([(cx - 1.25 * s, cy), (cx - 0.31 * s, cy)], fill=WHITE,
           width=5)                                      # thin line
    _mid_arrow(d, cx, cy, s)
    _hbar(d, cx + 0.78 * s, cy, 0.95 * s, 0.38 * s, GOLD)  # thick bar


def _w_widen(d, cx, cy, s):
    for dy in (-0.13, 0.13):                              # narrow road
        d.line([(cx - 1.25 * s, cy + dy * s), (cx - 0.31 * s, cy + dy * s)],
               fill=WHITE, width=8)
    _mid_arrow(d, cx, cy, s)
    for dy in (-0.38, 0.38):                              # wide road
        d.line([(cx + 0.31 * s, cy + dy * s), (cx + 1.25 * s, cy + dy * s)],
               fill=GOLD, width=8)
    d.line([(cx + 0.78 * s, cy - 0.26 * s), (cx + 0.78 * s, cy + 0.26 * s)],
           fill=GOLD, width=7)
    d.polygon([(cx + 0.78 * s - 14, cy - 0.26 * s + 14),
               (cx + 0.78 * s + 14, cy - 0.26 * s + 14),
               (cx + 0.78 * s, cy - 0.26 * s - 14)], fill=GOLD)
    d.polygon([(cx + 0.78 * s - 14, cy + 0.26 * s - 14),
               (cx + 0.78 * s + 14, cy + 0.26 * s - 14),
               (cx + 0.78 * s, cy + 0.26 * s + 14)], fill=GOLD)


def _w_shorten(d, cx, cy, s):
    _hbar(d, cx - 0.78 * s, cy, 1.15 * s, 0.22 * s, WHITE)  # long bar
    _mid_arrow(d, cx, cy, s)
    _hbar(d, cx + 0.78 * s, cy, 0.55 * s, 0.22 * s, GOLD)   # short bar


def _w_darken(d, cx, cy, s):
    sun(d, cx - 0.78 * s, cy, 0.34 * s)                   # bright sun
    _mid_arrow(d, cx, cy, s)
    moon(d, cx + 0.78 * s, cy, 0.42 * s)                  # dark moon
    star(d, cx + 1.25 * s, cy - 0.55 * s, 0.14 * s, GOLD)
    star(d, cx + 0.35 * s, cy + 0.55 * s, 0.12 * s, GOLD)


# ------------------------------------------------------------------ -ness
def _w_sadness(d, cx, cy, s):
    figure(d, cx, cy + 0.15 * s, 0.85 * s, WHITE)
    cloud(d, cx, cy - 0.85 * s, 0.55 * s, SKY)            # rain cloud
    drop(d, cx - 0.45 * s, cy - 0.35 * s, 0.18 * s, SKY)
    drop(d, cx + 0.35 * s, cy - 0.15 * s, 0.15 * s, SKY)


def _w_illness(d, cx, cy, s):
    # bed + lying figure + blanket + thermometer
    d.rectangle([cx - 1.30 * s, cy + 0.45 * s, cx + 1.30 * s, cy + 0.70 * s],
                fill=WHITE)
    d.rectangle([cx - 1.30 * s, cy - 0.05 * s, cx - 0.85 * s, cy + 0.45 * s],
                fill=WHITE)                              # pillow
    _disc(d, cx - 0.62 * s, cy + 0.20 * s, 0.24 * s, CREAM)  # head
    d.rounded_rectangle([cx - 0.35 * s, cy + 0.05 * s, cx + 0.55 * s,
                         cy + 0.45 * s], radius=12, fill=SKY)  # body
    d.rounded_rectangle([cx + 0.30 * s, cy + 0.05 * s, cx + 1.05 * s,
                         cy + 0.45 * s], radius=12, fill=GOLD)  # blanket
    d.rectangle([cx + 1.05 * s, cy - 0.85 * s, cx + 1.17 * s, cy - 0.10 * s],
                fill=WHITE)                              # thermometer
    _disc(d, cx + 1.11 * s, cy - 0.02 * s, 0.14 * s, RED)


def _w_weakness(d, cx, cy, s):
    _bent_fig(d, cx - 0.15 * s, cy, 0.95 * s, SKY)        # thin bent figure
    arrow_down(d, cx + 0.75 * s, cy - 0.80 * s, cy - 0.20 * s, GOLD, 7)
    _disc(d, cx + 0.75 * s, cy + 0.15 * s, 0.22 * s, GOLD)  # weight it cannot lift


def _w_thickness(d, cx, cy, s):
    d.rectangle([cx - 0.95 * s, cy - 0.35 * s, cx + 0.55 * s, cy + 0.35 * s],
                fill=WHITE)                              # thick slab
    d.line([(cx + 0.85 * s, cy - 0.35 * s), (cx + 0.85 * s, cy + 0.35 * s)],
           fill=GOLD, width=7)
    d.polygon([(cx + 0.85 * s - 14, cy - 0.35 * s + 14),
               (cx + 0.85 * s + 14, cy - 0.35 * s + 14),
               (cx + 0.85 * s, cy - 0.35 * s - 14)], fill=GOLD)
    d.polygon([(cx + 0.85 * s - 14, cy + 0.35 * s - 14),
               (cx + 0.85 * s + 14, cy + 0.35 * s - 14),
               (cx + 0.85 * s, cy + 0.35 * s + 14)], fill=GOLD)


def _w_brightness(d, cx, cy, s):
    sun(d, cx, cy, 0.62 * s)                             # bright sun


def _w_softness(d, cx, cy, s):
    cloud(d, cx, cy + 0.10 * s, 0.95 * s, WHITE)          # soft cloud
    d.ellipse([cx - 0.55 * s, cy + 0.55 * s, cx + 0.55 * s, cy + 0.75 * s],
              fill=SKY)                                  # soft pillow hint


def _w_hardness(d, cx, cy, s):
    d.polygon([(cx, cy - 0.85 * s), (cx + 0.75 * s, cy - 0.15 * s),
               (cx, cy + 0.85 * s), (cx - 0.75 * s, cy - 0.15 * s)],
              fill=WHITE)                                # diamond
    d.line([(cx - 0.75 * s, cy - 0.15 * s), (cx + 0.75 * s, cy - 0.15 * s)],
           fill=NAVY, width=6)
    d.line([(cx, cy - 0.85 * s), (cx, cy + 0.85 * s)], fill=NAVY, width=6)


def _w_sweetness(d, cx, cy, s):
    d.ellipse([cx - 0.55 * s, cy - 0.30 * s, cx + 0.55 * s, cy + 0.30 * s],
              fill=GOLD)                                 # candy
    d.polygon([(cx - 0.55 * s, cy), (cx - 1.05 * s, cy - 0.35 * s),
               (cx - 1.05 * s, cy + 0.35 * s)], fill=RED)
    d.polygon([(cx + 0.55 * s, cy), (cx + 1.05 * s, cy - 0.35 * s),
               (cx + 1.05 * s, cy + 0.35 * s)], fill=RED)
    drop(d, cx, cy - 0.75 * s, 0.25 * s, GOLD)            # honey drop


def _w_sharpness(d, cx, cy, s):
    d.polygon([(cx - 0.28 * s, cy + 0.05 * s), (cx + 0.28 * s, cy + 0.05 * s),
               (cx, cy - 0.95 * s)], fill=WHITE)         # sharp blade
    d.rectangle([cx - 0.16 * s, cy + 0.05 * s, cx + 0.16 * s, cy + 0.65 * s],
                fill=GOLD)                               # handle
    d.rectangle([cx - 0.30 * s, cy + 0.65 * s, cx + 0.30 * s, cy + 0.85 * s],
                fill=GOLD)


def _w_dryness(d, cx, cy, s):
    sun(d, cx - 0.85 * s, cy - 0.70 * s, 0.28 * s)        # hot sun
    d.rectangle([cx - 1.30 * s, cy + 0.15 * s, cx + 1.30 * s, cy + 0.85 * s],
                fill=ORANGE)                             # dry ground
    d.line([(cx - 0.80 * s, cy + 0.15 * s), (cx - 0.55 * s, cy + 0.45 * s),
            (cx - 0.70 * s, cy + 0.85 * s)], fill=NAVY, width=7,
           joint='curve')
    d.line([(cx + 0.30 * s, cy + 0.15 * s), (cx + 0.55 * s, cy + 0.50 * s),
            (cx + 0.35 * s, cy + 0.85 * s)], fill=NAVY, width=7,
           joint='curve')


def _w_wetness(d, cx, cy, s):
    drop(d, cx, cy - 0.35 * s, 0.60 * s, SKY)             # big drop
    d.ellipse([cx - 0.95 * s, cy + 0.45 * s, cx + 0.95 * s, cy + 0.80 * s],
              fill=SKY)                                  # puddle
    drop(d, cx - 0.95 * s, cy - 0.55 * s, 0.18 * s, SKY)
    drop(d, cx + 0.95 * s, cy - 0.35 * s, 0.15 * s, SKY)


def _w_loudness(d, cx, cy, s):
    megaphone(d, cx - 0.35 * s, cy, 0.80 * s, GOLD)
    for i, r in enumerate((0.55, 0.85, 1.15)):
        d.arc([cx + 0.45 * s - r * s, cy - r * s,
               cx + 0.45 * s + r * s, cy + r * s],
              start=300, end=60, fill=WHITE, width=8)


def _w_coldness(d, cx, cy, s):
    snow(d, cx - 0.15 * s, cy - 0.15 * s, 0.80 * s, WHITE)  # snowflake
    d.rectangle([cx + 0.55 * s, cy + 0.45 * s, cx + 1.15 * s, cy + 0.95 * s],
                outline=SKY, width=7)                    # ice cube
    d.line([(cx + 0.55 * s, cy + 0.70 * s), (cx + 1.15 * s, cy + 0.70 * s)],
           fill=SKY, width=5)


def _w_warmth(d, cx, cy, s):
    cup(d, cx, cy + 0.25 * s, 0.85 * s, WHITE)            # warm cup
    _steam(d, cx, cy - 0.45 * s, 0.45 * s, GOLD)
    sun(d, cx + 0.95 * s, cy - 0.75 * s, 0.22 * s)        # small sun


def _w_freshness(d, cx, cy, s):
    sprout(d, cx, cy + 0.10 * s, 0.95 * s, GREEN)         # fresh sprout
    drop(d, cx + 0.85 * s, cy - 0.55 * s, 0.18 * s, SKY)  # dew drop


def _w_readiness(d, cx, cy, s):
    bag(d, cx - 0.10 * s, cy + 0.15 * s, 0.85 * s, GOLD)  # packed bag
    check(d, cx + 0.75 * s, cy - 0.70 * s, 0.42 * s, GREEN)


def _w_politeness(d, cx, cy, s):
    _bow_fig(d, cx - 0.10 * s, cy, 0.95 * s, WHITE)       # bowing figure
    check(d, cx + 0.80 * s, cy - 0.75 * s, 0.40 * s, GREEN)


def _w_loneliness(d, cx, cy, s):
    figure(d, cx - 0.55 * s, cy + 0.10 * s, 0.55 * s, WHITE)  # one small figure
    moon(d, cx + 0.75 * s, cy - 0.55 * s, 0.30 * s)       # distant moon
    star(d, cx + 0.30 * s, cy - 0.85 * s, 0.12 * s, GOLD)


def _w_fullness(d, cx, cy, s):
    _disc(d, cx, cy, 0.62 * s, GOLD)                     # full moon
    star(d, cx - 0.95 * s, cy - 0.70 * s, 0.14 * s, GOLD)
    star(d, cx + 0.95 * s, cy - 0.55 * s, 0.12 * s, GOLD)
    star(d, cx + 0.80 * s, cy + 0.75 * s, 0.12 * s, GOLD)


def _w_baldness(d, cx, cy, s):
    _disc(d, cx, cy - 0.30 * s, 0.55 * s, CREAM)          # bare head
    d.rounded_rectangle([cx - 0.65 * s, cy + 0.35 * s, cx + 0.65 * s,
                         cy + 0.90 * s], radius=20, fill=WHITE)  # shoulders
    star(d, cx + 0.35 * s, cy - 0.65 * s, 0.15 * s, GOLD)  # shine


def _w_kindness(d, cx, cy, s):
    figure(d, cx - 0.70 * s, cy + 0.10 * s, 0.70 * s, WHITE)
    figure(d, cx + 0.70 * s, cy + 0.10 * s, 0.70 * s, SKY)
    heart(d, cx, cy - 0.15 * s, 0.38 * s, RED)            # gift of a heart


def _w_happiness(d, cx, cy, s):
    figure(d, cx - 0.10 * s, cy + 0.10 * s, 0.80 * s, GOLD)
    # arms raised
    d.line([(cx - 0.36 * s, cy - 0.10 * s), (cx - 0.62 * s, cy - 0.55 * s)],
           fill=GOLD, width=9)
    d.line([(cx + 0.16 * s, cy - 0.10 * s), (cx + 0.42 * s, cy - 0.55 * s)],
           fill=GOLD, width=9)
    star(d, cx + 0.55 * s, cy - 0.75 * s, 0.18 * s, GOLD)
    music_note(d, cx + 0.95 * s, cy + 0.35 * s, 0.35 * s, SKY)


def _w_darkness(d, cx, cy, s):
    moon(d, cx - 0.15 * s, cy - 0.10 * s, 0.55 * s)       # crescent moon
    star(d, cx + 0.75 * s, cy - 0.70 * s, 0.16 * s, GOLD)
    star(d, cx + 0.85 * s, cy + 0.10 * s, 0.12 * s, GOLD)
    star(d, cx - 0.95 * s, cy + 0.55 * s, 0.12 * s, GOLD)
    cloud(d, cx + 0.45 * s, cy + 0.70 * s, 0.45 * s, SKY)  # dark cloud


# ------------------------------------------------------------------ thumbnails
def _p_suf_en(d, cx, cy, s):
    """-en "make ~": small square -> gold arrow -> big square."""
    d.rectangle([cx - 1.25 * s, cy - 0.30 * s, cx - 0.65 * s, cy + 0.30 * s],
                outline=WHITE, width=8)
    arrow_right(d, cx - 0.45 * s, cx + 0.25 * s, cy, GOLD, 9)
    d.rectangle([cx + 0.45 * s, cy - 0.55 * s, cx + 1.25 * s, cy + 0.55 * s],
                fill=GOLD)


def _p_suf_ness(d, cx, cy, s):
    """-ness "being ~": thought bubble framing a heart."""
    speech(d, cx, cy - 0.05 * s, 1.05 * s, WHITE)
    heart(d, cx, cy - 0.10 * s, 0.45 * s, RED)
    _disc(d, cx - 0.95 * s, cy + 0.85 * s, 0.10 * s, WHITE)
    _disc(d, cx - 0.65 * s, cy + 0.65 * s, 0.16 * s, WHITE)


PICTOS = {
    # -en added (20)
    'brighten': _w_brighten, 'soften': _w_soften, 'harden': _w_harden,
    'tighten': _w_tighten, 'loosen': _w_loosen,
    'strengthen': _w_strengthen, 'weaken': _w_weaken,
    'lengthen': _w_lengthen, 'broaden': _w_broaden, 'deepen': _w_deepen,
    'flatten': _w_flatten, 'sharpen': _w_sharpen, 'whiten': _w_whiten,
    'blacken': _w_blacken, 'redden': _w_redden, 'sweeten': _w_sweeten,
    'dampen': _w_dampen, 'roughen': _w_roughen, 'quicken': _w_quicken,
    'thicken': _w_thicken,
    # -en video (3)
    'widen': _w_widen, 'shorten': _w_shorten, 'darken': _w_darken,
    # -ness added (20)
    'sadness': _w_sadness, 'illness': _w_illness, 'weakness': _w_weakness,
    'thickness': _w_thickness, 'brightness': _w_brightness,
    'softness': _w_softness, 'hardness': _w_hardness,
    'sweetness': _w_sweetness, 'sharpness': _w_sharpness,
    'dryness': _w_dryness, 'wetness': _w_wetness, 'loudness': _w_loudness,
    'coldness': _w_coldness, 'warmth': _w_warmth,
    'freshness': _w_freshness, 'readiness': _w_readiness,
    'politeness': _w_politeness, 'loneliness': _w_loneliness,
    'fullness': _w_fullness, 'baldness': _w_baldness,
    # -ness video (3)
    'kindness': _w_kindness, 'happiness': _w_happiness,
    'darkness': _w_darkness,
    # suffix thumbnails (2)
    'prefix-suf-en': _p_suf_en, 'prefix-suf-ness': _p_suf_ness,
}
