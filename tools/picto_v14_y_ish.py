#!/usr/bin/env python3
"""Pictograms for Pictorary — suffixes -y and -ish (Batch 1, group 3).

-y added (20): windy, snowy, foggy, stormy, icy, dirty, dusty, messy,
noisy, spicy, salty, juicy, healthy, sleepy, lucky, funny, muddy,
rusty, hairy, rocky.
-y video (3): rainy, sunny, cloudy.
-ish added (18): bookish, boyish, girlish, bluish, reddish, greenish,
yellowish, blackish, whitish, grayish, brownish, pinkish, smallish,
tallish, oldish, youngish, feverish, snobbish.
-ish video (3): childish, foolish, selfish.
Thumbnails (2): prefix-suf-y, prefix-suf-ish.

Style: same flat pictogram style as picto_v11/picto_v12 (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Text inside pictures is numbers / unit symbols only. For the -ish
colour words the real colour is part of the meaning, so each is drawn
as a colour swatch/blob in that colour plus a small figure.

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

# Real colours for the -ish colour words (the colour IS the meaning).
BLUE = (70, 130, 230)
RED2 = (230, 60, 60)
YELLOW = GOLD
BLACK = (35, 35, 45)
GRAY = (150, 155, 160)
BROWN = (150, 100, 50)
PINK = (255, 150, 190)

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


# ------------------------------------------------------------------ helpers
def swatch(d, cx, cy, s, color):
    """Colour blob (rounded square) with a white outline ring, so even
    black / white blobs read clearly on navy."""
    d.rounded_rectangle([cx - 0.95 * s, cy - 0.95 * s,
                         cx + 0.95 * s, cy + 0.95 * s],
                        radius=int(0.3 * s), fill=color)
    d.rounded_rectangle([cx - 0.95 * s, cy - 0.95 * s,
                         cx + 0.95 * s, cy + 0.95 * s],
                        radius=int(0.3 * s), outline=WHITE, width=6)


def color_word(d, cx, cy, s, color, fig_color=WHITE):
    """-ish colour word: big colour swatch + a small figure in front."""
    swatch(d, cx, cy - 0.1 * s, 0.95 * s, color)
    figure(d, cx, cy + 0.35 * s, 0.55 * s, fig_color)


def lightning(d, cx, cy, s, color=GOLD):
    d.polygon([(cx + 0.15 * s, cy - 0.9 * s), (cx - 0.35 * s, cy + 0.1 * s),
               (cx + 0.05 * s, cy + 0.1 * s), (cx - 0.15 * s, cy + 0.9 * s),
               (cx + 0.4 * s, cy - 0.1 * s), (cx + 0.0 * s, cy - 0.1 * s)],
              fill=color)


def boot(d, cx, cy, s, color=WHITE):
    """Simple boot: shaft + foot."""
    d.rectangle([cx - 0.35 * s, cy - 0.9 * s, cx + 0.35 * s, cy + 0.2 * s],
                fill=color)
    d.polygon([(cx - 0.35 * s, cy - 0.1 * s), (cx + 0.35 * s, cy - 0.1 * s),
               (cx + 0.85 * s, cy + 0.55 * s), (cx + 0.85 * s, cy + 0.85 * s),
               (cx - 0.35 * s, cy + 0.85 * s)], fill=color)
    d.rectangle([cx - 0.35 * s, cy + 0.7 * s, cx + 0.85 * s, cy + 0.9 * s],
                fill=GOLD)


def chili(d, cx, cy, s, color=RED2):
    """Chili pepper: curved red pod + green stem."""
    pts = []
    for k in range(25):
        t = k / 24
        x = cx - 0.9 * s + t * 1.8 * s
        y = cy + 0.35 * s * math.sin(t * math.pi * 0.9) - 0.25 * s * t
        pts.append((x, y))
    d.line(pts, fill=color, width=int(0.42 * s), joint='curve')
    d.polygon([(cx - 0.95 * s, cy - 0.35 * s), (cx - 0.7 * s, cy - 0.75 * s),
               (cx - 0.45 * s, cy - 0.35 * s)], fill=GREEN)


def clover(d, cx, cy, s, color=GREEN):
    """Four-leaf clover."""
    for dx, dy in ((-0.35, -0.35), (0.35, -0.35), (-0.35, 0.35),
                   (0.35, 0.35)):
        d.ellipse([cx + (dx - 0.35) * s, cy + (dy - 0.35) * s,
                   cx + (dx + 0.35) * s, cy + (dy + 0.35) * s],
                  fill=color)
    d.line([(cx, cy + 0.3 * s), (cx + 0.15 * s, cy + 0.95 * s)],
           fill=color, width=8)


def spider(d, cx, cy, s, color=WHITE):
    """Big hairy spider: round body + 8 bent legs + hair strokes."""
    for side in (-1, 1):
        for i, dy in enumerate((-0.45, -0.15, 0.15, 0.45)):
            x0 = cx + side * 0.45 * s
            y0 = cy + dy * s
            x1 = cx + side * 1.05 * s
            y1 = cy + (dy - 0.25) * s
            x2 = cx + side * 1.25 * s
            y2 = cy + (dy + 0.25) * s
            d.line([(x0, y0), (x1, y1), (x2, y2)], fill=color, width=7,
                   joint='curve')
    d.ellipse([cx - 0.55 * s, cy - 0.45 * s, cx + 0.55 * s, cy + 0.45 * s],
              fill=color)
    d.ellipse([cx - 0.35 * s, cy - 0.75 * s, cx + 0.35 * s, cy - 0.15 * s],
              fill=color)
    # hair strokes on the body
    for dx in (-0.3, 0.0, 0.3):
        d.line([(cx + dx * s, cy - 0.4 * s), (cx + dx * s, cy - 0.65 * s)],
               fill=GOLD, width=5)


def bike(d, cx, cy, s, color=WHITE):
    """Simple bicycle, side view."""
    for wx in (-0.75, 0.75):
        d.ellipse([cx + (wx - 0.35) * s, cy + 0.15 * s,
                   cx + (wx + 0.35) * s, cy + 0.85 * s],
                  outline=color, width=8)
    d.line([(cx - 0.75 * s, cy + 0.5 * s), (cx + 0.75 * s, cy + 0.5 * s)],
           fill=color, width=7)
    d.line([(cx - 0.75 * s, cy + 0.5 * s), (cx - 0.1 * s, cy - 0.5 * s)],
           fill=color, width=7)
    d.line([(cx + 0.75 * s, cy + 0.5 * s), (cx - 0.1 * s, cy - 0.5 * s)],
           fill=color, width=7)
    d.line([(cx - 0.1 * s, cy - 0.5 * s), (cx - 0.35 * s, cy - 0.5 * s)],
           fill=color, width=7)
    d.line([(cx + 0.55 * s, cy - 0.55 * s), (cx + 0.75 * s, cy - 0.55 * s)],
           fill=color, width=7)


def shaker(d, cx, cy, s, color=WHITE):
    """Salt shaker: body + cap + holes."""
    d.polygon([(cx - 0.45 * s, cy - 0.5 * s), (cx + 0.45 * s, cy - 0.5 * s),
               (cx + 0.55 * s, cy + 0.8 * s), (cx - 0.55 * s, cy + 0.8 * s)],
              fill=color)
    d.rectangle([cx - 0.45 * s, cy - 0.85 * s, cx + 0.45 * s, cy - 0.5 * s],
                fill=GOLD)
    for dx in (-0.2, 0.0, 0.2):
        d.ellipse([cx + (dx - 0.05) * s, cy - 0.78 * s,
                   cx + (dx + 0.05) * s, cy - 0.68 * s], fill=NAVY)


def sound_arcs(d, cx, cy, s, color=GOLD):
    for r in (0.45, 0.75, 1.05):
        d.arc([cx - r * s, cy - r * s, cx + r * s, cy + r * s],
              start=300, end=60, fill=color, width=6)


# ------------------------------------------------------------------ -y
def _w_windy(d, cx, cy, s):
    # bent tree + wind lines
    d.polygon([(cx - 0.85 * s, cy + 0.9 * s), (cx - 0.65 * s, cy + 0.9 * s),
               (cx - 0.15 * s, cy - 0.2 * s), (cx - 0.35 * s, cy - 0.2 * s)],
              fill=ORANGE)
    d.ellipse([cx - 0.45 * s, cy - 0.85 * s, cx + 0.75 * s, cy + 0.05 * s],
              fill=GREEN)
    d.ellipse([cx - 0.15 * s, cy - 1.05 * s, cx + 0.85 * s, cy - 0.35 * s],
              fill=GREEN)
    wind_lines(d, cx + 0.25 * s, cy - 0.55 * s, 0.75 * s)
    wind_lines(d, cx + 0.25 * s, cy + 0.35 * s, 0.75 * s, direction=-1)


def _w_snowy(d, cx, cy, s):
    cloud(d, cx, cy - 0.55 * s, 0.85 * s)
    V12.snow(d, cx - 0.55 * s, cy + 0.45 * s, 0.3 * s)
    V12.snow(d, cx + 0.1 * s, cy + 0.65 * s, 0.35 * s)
    V12.snow(d, cx + 0.7 * s, cy + 0.4 * s, 0.28 * s)


def _w_foggy(d, cx, cy, s):
    cloud(d, cx, cy - 0.55 * s, 0.85 * s)
    # low mist: three soft horizontal bands
    for i, y in enumerate((0.15, 0.45, 0.75)):
        d.line([(cx - 1.15 * s, cy + y * s), (cx + 1.15 * s, cy + y * s)],
               fill=SKY, width=12)
    d.line([(cx - 0.8 * s, cy + 0.3 * s), (cx + 0.8 * s, cy + 0.3 * s)],
           fill=WHITE, width=8)


def _w_stormy(d, cx, cy, s):
    cloud(d, cx, cy - 0.55 * s, 0.85 * s, color=SKY)
    lightning(d, cx - 0.1 * s, cy + 0.35 * s, 0.7 * s)
    for x in (-0.85, 0.7):
        d.line([(cx + x * s, cy + 0.25 * s), (cx + x * s, cy + 0.8 * s)],
               fill=SKY, width=7)


def _w_icy(d, cx, cy, s):
    # big ice crystal (snowflake) over a frozen surface
    V12.snow(d, cx, cy - 0.25 * s, 0.85 * s, color=SKY)
    d.ellipse([cx - 0.18 * s, cy - 0.43 * s, cx + 0.18 * s, cy - 0.07 * s],
              fill=WHITE)
    d.line([(cx - 1.25 * s, cy + 0.75 * s), (cx + 1.25 * s, cy + 0.75 * s)],
           fill=SKY, width=10)
    d.line([(cx - 0.7 * s, cy + 0.6 * s), (cx + 0.2 * s, cy + 0.6 * s)],
           fill=WHITE, width=6)


def _w_dirty(d, cx, cy, s):
    boot(d, cx - 0.1 * s, cy - 0.1 * s, 0.85 * s)
    # brown dirt spots on the boot
    for dx, dy, r in ((-0.25, -0.5, 0.12), (0.1, -0.2, 0.15),
                      (-0.05, 0.35, 0.13), (0.35, 0.55, 0.11)):
        d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s,
                   cx + (dx + r) * s, cy + (dy + r) * s], fill=BROWN)


def _w_dusty(d, cx, cy, s):
    book(d, cx, cy + 0.15 * s, 0.85 * s)
    # dust puffs above the old book
    for dx, dy, r in ((-0.6, -0.75, 0.16), (0.0, -0.95, 0.2),
                      (0.6, -0.7, 0.15), (-0.25, -0.55, 0.12),
                      (0.35, -0.55, 0.11)):
        d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s,
                   cx + (dx + r) * s, cy + (dy + r) * s], fill=GRAY)


def _w_messy(d, cx, cy, s):
    # jumbled room: tilted box, askew book, pencil, scattered dots
    box(d, cx - 0.45 * s, cy + 0.35 * s, 0.6 * s, GOLD)
    book(d, cx + 0.55 * s, cy - 0.35 * s, 0.55 * s)
    pencil(d, cx + 0.35 * s, cy + 0.65 * s, 0.55 * s)
    for dx, dy in ((-0.9, -0.6), (0.9, 0.1), (-0.2, -0.85), (0.95, -0.7)):
        d.ellipse([cx + (dx - 0.09) * s, cy + (dy - 0.09) * s,
                   cx + (dx + 0.09) * s, cy + (dy + 0.09) * s], fill=SKY)
    d.line([(cx - 1.1 * s, cy + 0.9 * s), (cx + 1.1 * s, cy + 0.9 * s)],
           fill=WHITE, width=6)


def _w_noisy(d, cx, cy, s):
    figure(d, cx - 0.55 * s, cy + 0.15 * s, 0.75 * s, WHITE)
    sound_arcs(d, cx + 0.35 * s, cy - 0.25 * s, 0.55 * s)
    star(d, cx + 0.95 * s, cy - 0.75 * s, 0.22 * s)
    star(d, cx + 0.95 * s, cy + 0.55 * s, 0.18 * s)


def _w_spicy(d, cx, cy, s):
    chili(d, cx, cy + 0.15 * s, 1.0 * s)
    V12.flame(d, cx + 0.75 * s, cy - 0.6 * s, 0.4 * s)


def _w_salty(d, cx, cy, s):
    shaker(d, cx - 0.25 * s, cy - 0.05 * s, 0.85 * s)
    # salt grains falling / piled
    for dx, dy in ((0.55, 0.35), (0.75, 0.6), (0.4, 0.65)):
        d.ellipse([cx + (dx - 0.07) * s, cy + (dy - 0.07) * s,
                   cx + (dx + 0.07) * s, cy + (dy + 0.07) * s],
                  fill=WHITE)
    d.ellipse([cx + 0.25 * s, cy + 0.75 * s, cx + 1.05 * s, cy + 0.95 * s],
              fill=WHITE)


def _w_juicy(d, cx, cy, s):
    # orange with juice drops + a wedge
    d.ellipse([cx - 0.75 * s, cy - 0.75 * s, cx + 0.55 * s, cy + 0.55 * s],
              fill=ORANGE)
    d.ellipse([cx - 0.55 * s, cy - 0.55 * s, cx + 0.35 * s, cy + 0.35 * s],
              fill=GOLD)
    d.line([(cx - 0.1 * s, cy - 0.75 * s), (cx - 0.1 * s, cy + 0.15 * s)],
           fill=ORANGE, width=5)
    d.line([(cx - 0.55 * s, cy - 0.1 * s), (cx + 0.35 * s, cy - 0.1 * s)],
           fill=ORANGE, width=5)
    V12.drop(d, cx + 0.85 * s, cy + 0.35 * s, 0.35 * s, SKY)
    V12.drop(d, cx + 0.65 * s, cy + 0.8 * s, 0.28 * s, SKY)
    sprout(d, cx - 0.1 * s, cy - 0.85 * s, 0.35 * s)


def _w_healthy(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    heart(d, cx + 0.55 * s, cy - 0.55 * s, 0.45 * s)
    check(d, cx + 0.6 * s, cy + 0.55 * s, 0.4 * s)


def _w_sleepy(d, cx, cy, s):
    # drooping figure + crescent moon + stars (no "Z" text)
    figure(d, cx - 0.25 * s, cy + 0.15 * s, 0.85 * s, WHITE)
    moon(d, cx + 0.75 * s, cy - 0.6 * s, 0.42 * s)
    star(d, cx + 0.95 * s, cy + 0.35 * s, 0.18 * s)
    star(d, cx + 0.4 * s, cy - 0.95 * s, 0.14 * s)


def _w_lucky(d, cx, cy, s):
    clover(d, cx - 0.25 * s, cy - 0.1 * s, 0.85 * s)
    star(d, cx + 0.8 * s, cy - 0.7 * s, 0.3 * s)


def _w_funny(d, cx, cy, s):
    # laughing figure: arms raised + big star + red clown nose on the head
    figure(d, cx, cy + 0.15 * s, 0.8 * s, WHITE)
    d.line([(cx - 0.32 * s, cy - 0.1 * s), (cx - 0.75 * s, cy - 0.7 * s)],
           fill=WHITE, width=9)
    d.line([(cx + 0.32 * s, cy - 0.1 * s), (cx + 0.75 * s, cy - 0.7 * s)],
           fill=WHITE, width=9)
    d.ellipse([cx - 0.12 * s, cy - 0.62 * s, cx + 0.12 * s, cy - 0.38 * s],
              fill=RED)
    star(d, cx + 0.95 * s, cy - 0.55 * s, 0.3 * s)


def _w_muddy(d, cx, cy, s):
    # boot standing in a mud puddle
    d.ellipse([cx - 1.15 * s, cy + 0.55 * s, cx + 1.15 * s, cy + 0.95 * s],
              fill=BROWN)
    boot(d, cx - 0.15 * s, cy - 0.35 * s, 0.8 * s)
    for dx, dy, r in ((0.75, 0.7, 0.1), (-0.85, 0.75, 0.09)):
        d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s,
                   cx + (dx + r) * s, cy + (dy + r) * s], fill=BROWN)


def _w_rusty(d, cx, cy, s):
    bike(d, cx, cy - 0.1 * s, 0.9 * s)
    # rust spots on the frame
    for dx, dy, r in ((-0.5, -0.25, 0.12), (0.15, 0.05, 0.14),
                      (0.6, -0.4, 0.1), (-0.2, 0.35, 0.11)):
        d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s,
                   cx + (dx + r) * s, cy + (dy + r) * s], fill=ORANGE)


def _w_hairy(d, cx, cy, s):
    spider(d, cx, cy, 0.9 * s)


def _w_rocky(d, cx, cy, s):
    # pile of rocks
    d.polygon([(cx - 1.1 * s, cy + 0.9 * s), (cx - 0.7 * s, cy - 0.1 * s),
               (cx + 0.1 * s, cy + 0.9 * s)], fill=GRAY)
    d.polygon([(cx - 0.3 * s, cy + 0.9 * s), (cx + 0.2 * s, cy - 0.5 * s),
               (cx + 0.9 * s, cy + 0.9 * s)], fill=WHITE)
    d.polygon([(cx + 0.35 * s, cy + 0.9 * s), (cx + 0.75 * s, cy + 0.1 * s),
               (cx + 1.25 * s, cy + 0.9 * s)], fill=GRAY)


def _w_rainy(d, cx, cy, s):
    cloud(d, cx, cy - 0.5 * s, 0.9 * s)
    for i, x in enumerate((-0.7, -0.25, 0.2, 0.65)):
        V12.drop(d, cx + x * s, cy + 0.5 * s, 0.28 * s, SKY)


def _w_sunny(d, cx, cy, s):
    sun(d, cx, cy, 0.75 * s)


def _w_cloudy(d, cx, cy, s):
    cloud(d, cx - 0.15 * s, cy - 0.1 * s, 0.9 * s)
    cloud(d, cx + 0.7 * s, cy + 0.45 * s, 0.5 * s, color=SKY)


# ------------------------------------------------------------------ -ish
def _w_bookish(d, cx, cy, s):
    figure(d, cx - 0.5 * s, cy + 0.15 * s, 0.75 * s, WHITE)
    # glasses on the figure's head
    for dx in (-0.18, 0.18):
        d.ellipse([cx - 0.5 * s + (dx - 0.14) * s, cy - 0.62 * s,
                   cx - 0.5 * s + (dx + 0.14) * s, cy - 0.34 * s],
                  outline=GOLD, width=5)
    book(d, cx + 0.55 * s, cy + 0.1 * s, 0.65 * s)
    book(d, cx + 0.15 * s, cy + 0.75 * s, 0.45 * s, color=SKY)


def _w_boyish(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    # cap on the small figure
    d.pieslice([cx - 0.35 * s - 0.3 * s, cy - 0.85 * s,
                cx - 0.35 * s + 0.3 * s, cy - 0.25 * s], 180, 360,
               fill=SKY)
    d.ellipse([cx + 0.35 * s, cy - 0.35 * s, cx + 1.25 * s, cy + 0.55 * s],
              outline=WHITE, width=8)  # ball
    d.line([(cx + 0.35 * s, cy + 0.1 * s), (cx + 1.25 * s, cy + 0.1 * s)],
           fill=WHITE, width=5)


def _w_girlish(d, cx, cy, s):
    figure(d, cx - 0.3 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    # pink bow on the head + dress triangle
    d.polygon([(cx - 0.3 * s, cy - 0.75 * s), (cx - 0.65 * s, cy - 0.95 * s),
               (cx - 0.65 * s, cy - 0.55 * s)], fill=PINK)
    d.polygon([(cx - 0.3 * s, cy - 0.75 * s), (cx + 0.05 * s, cy - 0.95 * s),
               (cx + 0.05 * s, cy - 0.55 * s)], fill=PINK)
    d.polygon([(cx - 0.62 * s, cy + 0.15 * s), (cx + 0.02 * s, cy + 0.15 * s),
               (cx + 0.25 * s, cy + 0.95 * s), (cx - 0.85 * s, cy + 0.95 * s)],
              fill=PINK)


def _w_bluish(d, cx, cy, s):
    color_word(d, cx, cy, s, BLUE)


def _w_reddish(d, cx, cy, s):
    color_word(d, cx, cy, s, RED2)


def _w_greenish(d, cx, cy, s):
    color_word(d, cx, cy, s, GREEN)


def _w_yellowish(d, cx, cy, s):
    color_word(d, cx, cy, s, YELLOW)


def _w_blackish(d, cx, cy, s):
    color_word(d, cx, cy, s, BLACK)


def _w_whitish(d, cx, cy, s):
    color_word(d, cx, cy, s, WHITE, fig_color=SKY)


def _w_grayish(d, cx, cy, s):
    color_word(d, cx, cy, s, GRAY)


def _w_brownish(d, cx, cy, s):
    color_word(d, cx, cy, s, BROWN)


def _w_pinkish(d, cx, cy, s):
    color_word(d, cx, cy, s, PINK)


def _w_smallish(d, cx, cy, s):
    figure(d, cx - 0.7 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    figure(d, cx + 0.65 * s, cy + 0.2 * s, 0.6 * s, SKY)


def _w_tallish(d, cx, cy, s):
    figure(d, cx - 0.7 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    figure(d, cx + 0.65 * s, cy + 0.0 * s, 0.92 * s, SKY)


def _w_oldish(d, cx, cy, s):
    figure(d, cx - 0.65 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    figure(d, cx + 0.65 * s, cy + 0.15 * s, 0.7 * s, SKY)
    # grey hair arc + cane for the older figure
    d.arc([cx + 0.65 * s - 0.2 * s, cy - 0.55 * s,
           cx + 0.65 * s + 0.2 * s, cy - 0.15 * s], 180, 360, fill=GRAY,
          width=6)
    d.line([(cx + 1.05 * s, cy - 0.2 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=7)


def _w_youngish(d, cx, cy, s):
    figure(d, cx - 0.6 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    figure(d, cx + 0.7 * s, cy + 0.3 * s, 0.5 * s, SKY)


def _w_feverish(d, cx, cy, s):
    figure(d, cx - 0.2 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    # red cheek + thermometer
    d.ellipse([cx - 0.32 * s, cy - 0.52 * s, cx - 0.08 * s, cy - 0.28 * s],
              fill=RED)
    d.rectangle([cx + 0.6 * s, cy - 0.9 * s, cx + 0.85 * s, cy + 0.4 * s],
                outline=WHITE, width=6)
    d.ellipse([cx + 0.5 * s, cy + 0.3 * s, cx + 0.95 * s, cy + 0.75 * s],
              outline=WHITE, width=6)
    d.rectangle([cx + 0.68 * s, cy - 0.3 * s, cx + 0.77 * s, cy + 0.4 * s],
                fill=RED)
    d.ellipse([cx + 0.58 * s, cy + 0.38 * s, cx + 0.87 * s, cy + 0.67 * s],
              fill=RED)


def _w_snobbish(d, cx, cy, s):
    # figure on a pedestal looking down at a smaller figure
    figure(d, cx - 0.15 * s, cy - 0.35 * s, 0.75 * s, GOLD)
    d.rectangle([cx - 0.75 * s, cy + 0.35 * s, cx + 0.45 * s, cy + 0.6 * s],
                fill=WHITE)
    figure(d, cx + 0.85 * s, cy + 0.45 * s, 0.45 * s, SKY)


def _w_childish(d, cx, cy, s):
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.55 * s, WHITE)
    # toy blocks
    d.rectangle([cx + 0.15 * s, cy + 0.25 * s, cx + 0.65 * s, cy + 0.75 * s],
                fill=GOLD)
    d.rectangle([cx + 0.7 * s, cy + 0.25 * s, cx + 1.2 * s, cy + 0.75 * s],
                fill=SKY)
    d.ellipse([cx + 0.4 * s, cy - 0.35 * s, cx + 0.95 * s, cy + 0.2 * s],
              fill=RED)


def _w_foolish(d, cx, cy, s):
    figure(d, cx, cy + 0.15 * s, 0.8 * s, WHITE)
    # dunce cone on the head
    d.polygon([(cx - 0.3 * s, cy - 0.75 * s), (cx + 0.3 * s, cy - 0.75 * s),
               (cx, cy - 1.25 * s)], fill=GOLD)
    d.ellipse([cx - 0.3 * s, cy - 0.82 * s, cx + 0.3 * s, cy - 0.68 * s],
              fill=ORANGE)


def _w_selfish(d, cx, cy, s):
    # figure hugging a pile of coins/boxes to itself
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    coin(d, cx + 0.55 * s, cy - 0.55 * s, 0.35 * s)
    coin(d, cx + 0.85 * s, cy - 0.05 * s, 0.3 * s)
    box(d, cx + 0.6 * s, cy + 0.55 * s, 0.45 * s, GOLD)
    d.line([(cx - 0.05 * s, cy + 0.0 * s), (cx + 0.5 * s, cy + 0.1 * s)],
           fill=WHITE, width=9)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_suf_y(d, cx, cy, s):
    """-y thumbnail: cloud with lots of rain + sun (``〜の多い``)."""
    cloud(d, cx - 0.1 * s, cy - 0.35 * s, 0.95 * s)
    sun(d, cx + 0.95 * s, cy - 0.75 * s, 0.4 * s)
    for i, x in enumerate((-0.8, -0.35, 0.1, 0.55)):
        V12.drop(d, cx + x * s, cy + 0.55 * s, 0.3 * s, SKY)


def _p_prefix_suf_ish(d, cx, cy, s):
    """-ish thumbnail: colour swatch with a tinted figure (``〜っぽい``)."""
    swatch(d, cx - 0.15 * s, cy - 0.15 * s, 0.9 * s, PINK)
    figure(d, cx + 0.15 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    # tint stripe across the swatch
    d.rectangle([cx - 1.05 * s, cy + 0.35 * s, cx + 0.75 * s, cy + 0.6 * s],
                fill=SKY)


# ------------------------------------------------------------------ registry
PICTOS = {
    'windy': _w_windy, 'snowy': _w_snowy, 'foggy': _w_foggy,
    'stormy': _w_stormy, 'icy': _w_icy, 'dirty': _w_dirty,
    'dusty': _w_dusty, 'messy': _w_messy, 'noisy': _w_noisy,
    'spicy': _w_spicy, 'salty': _w_salty, 'juicy': _w_juicy,
    'healthy': _w_healthy, 'sleepy': _w_sleepy, 'lucky': _w_lucky,
    'funny': _w_funny, 'muddy': _w_muddy, 'rusty': _w_rusty,
    'hairy': _w_hairy, 'rocky': _w_rocky,
    'rainy': _w_rainy, 'sunny': _w_sunny, 'cloudy': _w_cloudy,
    'bookish': _w_bookish, 'boyish': _w_boyish, 'girlish': _w_girlish,
    'bluish': _w_bluish, 'reddish': _w_reddish, 'greenish': _w_greenish,
    'yellowish': _w_yellowish, 'blackish': _w_blackish,
    'whitish': _w_whitish, 'grayish': _w_grayish,
    'brownish': _w_brownish, 'pinkish': _w_pinkish,
    'smallish': _w_smallish, 'tallish': _w_tallish,
    'oldish': _w_oldish, 'youngish': _w_youngish,
    'feverish': _w_feverish, 'snobbish': _w_snobbish,
    'childish': _w_childish, 'foolish': _w_foolish,
    'selfish': _w_selfish,
    'prefix-suf-y': _p_prefix_suf_y, 'prefix-suf-ish': _p_prefix_suf_ish,
}
