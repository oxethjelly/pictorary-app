#!/usr/bin/env python3
"""Pictograms for Pictorary — Batch 8 Run 8B: 準1級 new roots
chron- / psych- / mort- / cred- / spir- / tract- (118 words + 6 thumbnails).

Style: same flat pictogram style as picto_v21_run1 (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
small gold dots / plus marks are used as accents instead.

Meanings follow tools/batch8-run2-clean.json (meaning / how /
example / note). Hard-to-picture abstract words use a simple concrete
symbol, object or diagram/arrow motif, never blank. Near-synonyms are
drawn differently so the pictures tell them apart.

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


def _head(d, cx, cy, s, color=WHITE):
    """A faceless head in profile-ish front view: circle + neck."""
    d.ellipse([cx - 0.55 * s, cy - 0.6 * s, cx + 0.55 * s, cy + 0.5 * s],
              fill=color)
    d.rectangle([cx - 0.25 * s, cy + 0.4 * s, cx + 0.25 * s, cy + 0.95 * s],
                fill=color)


def _head_outline(d, cx, cy, s, color=WHITE, w=8):
    d.ellipse([cx - 0.55 * s, cy - 0.6 * s, cx + 0.55 * s, cy + 0.5 * s],
              outline=color, width=w)
    d.line([(cx - 0.2 * s, cy + 0.45 * s), (cx - 0.2 * s, cy + 0.95 * s)],
           fill=color, width=w)
    d.line([(cx + 0.2 * s, cy + 0.45 * s), (cx + 0.2 * s, cy + 0.95 * s)],
           fill=color, width=w)


def _lungs(d, cx, cy, s, color=SKY):
    """Two lung lobes + a windpipe."""
    d.line([(cx, cy - 0.9 * s), (cx, cy - 0.2 * s)], fill=color, width=9)
    d.ellipse([cx - 0.75 * s, cy - 0.35 * s, cx - 0.08 * s, cy + 0.85 * s],
              fill=color)
    d.ellipse([cx + 0.08 * s, cy - 0.35 * s, cx + 0.75 * s, cy + 0.85 * s],
              fill=color)
    d.line([(cx, cy - 0.2 * s), (cx - 0.4 * s, cy + 0.1 * s)],
           fill=NAVY, width=6)
    d.line([(cx, cy - 0.2 * s), (cx + 0.4 * s, cy + 0.1 * s)],
           fill=NAVY, width=6)


def _pendulum(d, cx, cy, s, color=GOLD):
    """A pendulum: pivot, rod, bob, with symmetric swing arcs."""
    d.arc([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.9 * s],
          start=200, end=340, fill=SKY, width=6)
    d.line([(cx, cy - 0.85 * s), (cx + 0.35 * s, cy + 0.45 * s)],
           fill=color, width=8)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, color)
    d.ellipse([cx + 0.15 * s, cy + 0.25 * s, cx + 0.55 * s, cy + 0.65 * s],
              fill=color)
    d.line([(cx, cy - 0.85 * s), (cx - 0.35 * s, cy + 0.45 * s)],
           fill=WHITE, width=5)


def _hourglass(d, cx, cy, s, color=WHITE):
    """An hourglass: two triangles + top/bottom bars + sand."""
    d.polygon([(cx - 0.6 * s, cy - 0.9 * s), (cx + 0.6 * s, cy - 0.9 * s),
               (cx, cy)], fill=color)
    d.polygon([(cx - 0.6 * s, cy + 0.9 * s), (cx + 0.6 * s, cy + 0.9 * s),
               (cx, cy)], fill=color)
    d.polygon([(cx - 0.35 * s, cy - 0.55 * s), (cx + 0.35 * s, cy - 0.55 * s),
               (cx, cy - 0.1 * s)], fill=GOLD)
    d.line([(cx - 0.7 * s, cy - 0.9 * s), (cx + 0.7 * s, cy - 0.9 * s)],
           fill=GOLD, width=7)
    d.line([(cx - 0.7 * s, cy + 0.9 * s), (cx + 0.7 * s, cy + 0.9 * s)],
           fill=GOLD, width=7)


def _skull(d, cx, cy, s, color=WHITE):
    """A skull symbol: cranium + jaw + eye dots + nose triangle."""
    d.ellipse([cx - 0.55 * s, cy - 0.6 * s, cx + 0.55 * s, cy + 0.35 * s],
              fill=color)
    d.rectangle([cx - 0.3 * s, cy + 0.2 * s, cx + 0.3 * s, cy + 0.75 * s],
                fill=color)
    _dot(d, cx - 0.22 * s, cy - 0.1 * s, 0.11 * s, NAVY)
    _dot(d, cx + 0.22 * s, cy - 0.1 * s, 0.11 * s, NAVY)
    d.polygon([(cx, cy + 0.12 * s), (cx - 0.09 * s, cy + 0.32 * s),
               (cx + 0.09 * s, cy + 0.32 * s)], fill=NAVY)


def _tombstone(d, cx, cy, s, color=WHITE):
    """A gravestone: rounded-top slab + small cross."""
    d.pieslice([cx - 0.55 * s, cy - 0.9 * s, cx + 0.55 * s, cy + 0.2 * s],
               180, 360, fill=color)
    d.rectangle([cx - 0.55 * s, cy - 0.35 * s, cx + 0.55 * s, cy + 0.9 * s],
                fill=color)
    _plus(d, cx, cy - 0.15 * s, 0.22 * s, NAVY, 6)


def _coffin(d, cx, cy, s, color=WHITE):
    """A coffin: hexagon + gold cross."""
    d.polygon([(cx - 0.4 * s, cy - 0.9 * s), (cx + 0.4 * s, cy - 0.9 * s),
               (cx + 0.65 * s, cy - 0.2 * s), (cx + 0.45 * s, cy + 0.9 * s),
               (cx - 0.45 * s, cy + 0.9 * s), (cx - 0.65 * s, cy - 0.2 * s)],
              fill=color)
    _plus(d, cx, cy - 0.25 * s, 0.25 * s, GOLD, 7)


def _timeline(d, cx, cy, s, color=GOLD):
    """A horizontal timeline: line + three ticks + three dots."""
    d.line([(cx - 1.05 * s, cy), (cx + 1.05 * s, cy)], fill=WHITE, width=7)
    for x in (-0.7, 0, 0.7):
        d.line([(cx + x * s, cy - 0.25 * s), (cx + x * s, cy + 0.25 * s)],
               fill=color, width=7)
        _dot(d, cx + x * s, cy - 0.45 * s, 0.1 * s, color)


def _pill(d, cx, cy, s, color=WHITE):
    """A capsule pill, half white half red, lying flat."""
    d.rounded_rectangle([cx - 0.8 * s, cy - 0.35 * s, cx + 0.8 * s,
                         cy + 0.35 * s], radius=int(0.35 * s), fill=color)
    d.pieslice([cx - 0.8 * s, cy - 0.35 * s, cx + 0.8 * s, cy + 0.35 * s],
               90, 270, fill=RED)
    d.line([(cx, cy - 0.35 * s), (cx, cy + 0.35 * s)], fill=NAVY, width=5)


def _scroll(d, cx, cy, s, color=WHITE):
    """An old scroll: sheet + two rolled ends."""
    d.rectangle([cx - 0.7 * s, cy - 0.55 * s, cx + 0.7 * s, cy + 0.55 * s],
                fill=color)
    d.ellipse([cx - 0.85 * s, cy - 0.65 * s, cx - 0.55 * s, cy + 0.65 * s],
              fill=GOLD)
    d.ellipse([cx + 0.55 * s, cy - 0.65 * s, cx + 0.85 * s, cy + 0.65 * s],
              fill=GOLD)
    d.line([(cx - 0.4 * s, cy - 0.2 * s), (cx + 0.4 * s, cy - 0.2 * s)],
           fill=NAVY, width=5)
    d.line([(cx - 0.4 * s, cy + 0.15 * s), (cx + 0.4 * s, cy + 0.15 * s)],
           fill=NAVY, width=5)


def _flower(d, cx, cy, s, color=WHITE, center=GOLD):
    """A simple flower: five round petals + gold centre."""
    for k in range(5):
        a = k * math.pi * 2 / 5 - math.pi / 2
        d.ellipse([cx + 0.45 * s * math.cos(a) - 0.28 * s,
                   cy + 0.45 * s * math.sin(a) - 0.28 * s,
                   cx + 0.45 * s * math.cos(a) + 0.28 * s,
                   cy + 0.45 * s * math.sin(a) + 0.28 * s], fill=color)
    _dot(d, cx, cy, 0.22 * s, center)


def _zigzag(d, x0, y0, x1, y1, color=RED, w=7, n=4):
    """A zigzag crack line from (x0, y0) to (x1, y1)."""
    pts = []
    for k in range(n + 1):
        t = k / n
        x = x0 + (x1 - x0) * t
        y = y0 + (y1 - y0) * t + (0.18 * abs(x1 - x0) / max(1, n)
                                 if k % 2 else -0.18 * abs(x1 - x0)
                                 / max(1, n))
        pts.append((x, y))
    d.line(pts, fill=color, width=w, joint='curve')


def _bars_down(d, cx, cy, s, color=RED):
    """Three bars falling left to right."""
    for i, h in enumerate((1.0, 0.65, 0.3)):
        x = cx + (i - 1) * 0.55 * s
        d.rectangle([x - 0.2 * s, cy + 0.5 * s - h * s,
                     x + 0.2 * s, cy + 0.5 * s], fill=color)
    d.line([(cx - 0.9 * s, cy + 0.5 * s), (cx + 0.9 * s, cy + 0.5 * s)],
           fill=WHITE, width=6)


# ------------------------------------------------------------------ chron-
def _w_chronic(d, cx, cy, s):
    # long-lasting: a clock with a looping arrow going round it
    clock(d, cx - 0.1 * s, cy + 0.05 * s, 0.6 * s)
    d.arc([cx - 0.95 * s, cy - 0.85 * s, cx + 0.95 * s, cy + 0.95 * s],
          start=120, end=60, fill=GOLD, width=8)
    d.polygon([(cx + 0.85 * s, cy - 0.75 * s), (cx + 0.95 * s, cy - 0.25 * s),
               (cx + 0.45 * s, cy - 0.5 * s)], fill=GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, RED)


def _w_chronology(d, cx, cy, s):
    # events in time order: a timeline with three dated ticks
    _timeline(d, cx, cy + 0.15 * s, 0.9 * s)
    calendar(d, cx + 0.75 * s, cy - 0.7 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_chronological(d, cx, cy, s):
    # in time order: numbered steps 1-2-3 along a timeline
    d.line([(cx - 1.05 * s, cy + 0.2 * s), (cx + 1.05 * s, cy + 0.2 * s)],
           fill=WHITE, width=7)
    for i, x in enumerate((-0.7, 0, 0.7)):
        _dot(d, cx + x * s, cy + 0.2 * s, 0.24 * s, GOLD)
        txt(d, cx + x * s, cy + 0.2 * s, str(i + 1), 34, NAVY)
    arrow_right(d, cx - 1.0 * s, cx + 1.0 * s, cy - 0.7 * s, SKY, 8)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, GOLD)


def _w_chronicle(d, cx, cy, s):
    # a record of the times: an old book + a quill pencil
    book(d, cx - 0.25 * s, cy + 0.15 * s, 0.7 * s)
    pencil(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_chronometer(d, cx, cy, s):
    # a precision timepiece: a clock in a gold ring with a crown knob
    ring(d, cx, cy + 0.05 * s, 0.8 * s, GOLD, 9)
    clock(d, cx, cy + 0.05 * s, 0.6 * s)
    d.rectangle([cx - 0.12 * s, cy - 0.95 * s, cx + 0.12 * s, cy - 0.75 * s],
                fill=GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_anachronistic(d, cx, cy, s):
    # out of its time: an old pocket watch crossed out, phone beside it
    clock(d, cx - 0.35 * s, cy + 0.05 * s, 0.6 * s)
    redx(d, cx - 0.35 * s, cy + 0.05 * s, 0.55 * s, RED, 12)
    phone(d, cx + 0.8 * s, cy + 0.25 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_asynchronous(d, cx, cy, s):
    # not at the same time: two clocks at different heights, offset
    clock(d, cx - 0.55 * s, cy - 0.45 * s, 0.45 * s)
    clock(d, cx + 0.55 * s, cy + 0.45 * s, 0.45 * s)
    d.line([(cx - 0.55 * s, cy + 0.15 * s), (cx + 0.55 * s, cy - 0.15 * s)],
           fill=RED, width=6)
    _zigzag(d, cx - 0.9 * s, cy + 0.1 * s, cx + 0.9 * s, cy - 0.1 * s,
            RED, 6, 3)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_synchronous(d, cx, cy, s):
    # at the same time: two clocks side by side, linked by both arrows
    clock(d, cx - 0.55 * s, cy + 0.1 * s, 0.45 * s)
    clock(d, cx + 0.55 * s, cy + 0.1 * s, 0.45 * s)
    arrow_both(d, cx - 0.35 * s, cx + 0.35 * s, cy - 0.65 * s, GOLD, 8)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, GREEN)


def _w_synchronization(d, cx, cy, s):
    # making times match: two clocks + a gear turning them together
    clock(d, cx - 0.55 * s, cy + 0.1 * s, 0.42 * s)
    clock(d, cx + 0.55 * s, cy + 0.1 * s, 0.42 * s)
    gear(d, cx, cy - 0.65 * s, 0.35 * s, GOLD)
    arrow_both(d, cx - 0.35 * s, cx + 0.35 * s, cy + 0.75 * s, SKY, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_isochronous(d, cx, cy, s):
    # equal in time: a pendulum with symmetric swing marks
    _pendulum(d, cx, cy + 0.05 * s, 0.8 * s)
    d.arc([cx - 0.95 * s, cy - 0.9 * s, cx + 0.95 * s, cy + 0.9 * s],
          start=200, end=250, fill=GOLD, width=6)
    d.arc([cx - 0.95 * s, cy - 0.9 * s, cx + 0.95 * s, cy + 0.9 * s],
          start=290, end=340, fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_chronograph(d, cx, cy, s):
    # a watch with a stopwatch: clock + top buttons + small sub-dial
    clock(d, cx, cy + 0.1 * s, 0.62 * s)
    d.rectangle([cx - 0.35 * s, cy - 0.75 * s, cx - 0.12 * s, cy - 0.55 * s],
                fill=GOLD)
    d.rectangle([cx + 0.12 * s, cy - 0.75 * s, cx + 0.35 * s, cy - 0.55 * s],
                fill=GOLD)
    ring(d, cx + 0.35 * s, cy + 0.35 * s, 0.22 * s, SKY, 6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_chronobiology(d, cx, cy, s):
    # the biology of time: a clock with a sprout growing from it
    clock(d, cx - 0.2 * s, cy + 0.15 * s, 0.55 * s)
    sprout(d, cx + 0.75 * s, cy - 0.55 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GREEN)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_synchrony(d, cx, cy, s):
    # moving in time together: two figures in step under one clock
    fig2(d, cx, cy + 0.35 * s, 0.55 * s)
    clock(d, cx, cy - 0.65 * s, 0.35 * s)
    arrow_both(d, cx - 0.75 * s, cx + 0.75 * s, cy - 0.15 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_synchronic(d, cx, cy, s):
    # at one point in time: two clocks cut by one vertical time-slice
    clock(d, cx - 0.55 * s, cy + 0.1 * s, 0.42 * s)
    clock(d, cx + 0.55 * s, cy + 0.1 * s, 0.42 * s)
    d.line([(cx, cy - 0.95 * s), (cx, cy + 0.95 * s)], fill=GOLD, width=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_chronogram(d, cx, cy, s):
    # an inscription that hides a year: a stone tablet + a clock
    doc(d, cx - 0.2 * s, cy + 0.1 * s, 0.7 * s)
    clock(d, cx + 0.7 * s, cy - 0.55 * s, 0.35 * s)
    dots(d, cx - 0.2 * s, cy - 0.25 * s, 0.3 * s, 3, NAVY)
    dots(d, cx - 0.2 * s, cy + 0.3 * s, 0.3 * s, 3, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_microchronometer(d, cx, cy, s):
    # a tiny precision timer: a magnifier over a small clock
    clock(d, cx - 0.15 * s, cy + 0.1 * s, 0.45 * s)
    mag(d, cx + 0.6 * s, cy - 0.5 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_chronometric(d, cx, cy, s):
    # of measuring time: a clock measured by a ruler
    clock(d, cx - 0.25 * s, cy + 0.05 * s, 0.55 * s)
    ruler(d, cx + 0.7 * s, cy - 0.35 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ psych-
def _w_psychic(d, cx, cy, s):
    # powers of the mind: a head with waves radiating + a floating dot
    _head(d, cx - 0.15 * s, cy + 0.15 * s, 0.7 * s)
    waves(d, cx - 0.15 * s, cy - 0.15 * s, 0.4 * s, GOLD, 3, 5)
    _dot(d, cx + 0.85 * s, cy - 0.7 * s, 0.14 * s, SKY)
    wind_lines(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s, 1, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_psychiatrist(d, cx, cy, s):
    # a doctor of the mind: a figure + a clipboard + a head with heart
    figure(d, cx - 0.55 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.25 * s, 0.6 * s)
    clipboard(d, cx + 0.55 * s, cy - 0.3 * s, 0.45 * s)
    heart(d, cx + 0.6 * s, cy + 0.55 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_psychiatry(d, cx, cy, s):
    # the medical study of the mind: a head + a medical plus + a book
    _head(d, cx - 0.2 * s, cy - 0.05 * s, 0.65 * s)
    _plus(d, cx + 0.75 * s, cy - 0.55 * s, 0.3 * s, GREEN, 9)
    book(d, cx + 0.65 * s, cy + 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_psyche(d, cx, cy, s):
    # the mind itself: a head outline with a glowing bulb inside
    _head_outline(d, cx, cy + 0.1 * s, 0.75 * s)
    bulb(d, cx, cy - 0.05 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_psychedelic(d, cx, cy, s):
    # mind-revealing colours: swirling coloured arcs over a head
    _head(d, cx, cy + 0.25 * s, 0.6 * s)
    for r, col in ((0.85, RED), (0.7, ORANGE), (0.55, GREEN)):
        d.arc([cx - r * s, cy - 1.15 * s, cx + r * s, cy + 0.35 * s],
              start=180, end=360, fill=col, width=8)
    _dot(d, cx, cy - 0.95 * s, 0.1 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_psychosis(d, cx, cy, s):
    # a disordered mind: a head cracked by a red zigzag
    _head(d, cx, cy + 0.05 * s, 0.7 * s)
    _zigzag(d, cx - 0.4 * s, cy - 0.6 * s, cx + 0.4 * s, cy + 0.5 * s,
            RED, 8, 4)
    _dot(d, cx + 0.9 * s, cy - 0.8 * s, 0.12 * s, RED)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_psychotic(d, cx, cy, s):
    # of a disordered mind: a frowning figure + a cracked head
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _frown(d, cx - 0.5 * s, cy + 0.25 * s, 0.6 * s)
    _head(d, cx + 0.6 * s, cy - 0.35 * s, 0.45 * s)
    _zigzag(d, cx + 0.3 * s, cy - 0.7 * s, cx + 0.9 * s, cy + 0.0 * s,
            RED, 7, 3)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_psychopathy(d, cx, cy, s):
    # a diseased mind: a head with a heart crossed out
    _head(d, cx - 0.15 * s, cy + 0.05 * s, 0.65 * s)
    heart(d, cx + 0.7 * s, cy - 0.5 * s, 0.3 * s, RED)
    redx(d, cx + 0.7 * s, cy - 0.5 * s, 0.28 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_psychosomatic(d, cx, cy, s):
    # mind and body together: a head linked to a body by both arrows
    _head(d, cx, cy - 0.55 * s, 0.5 * s)
    figure(d, cx, cy + 0.55 * s, 0.5 * s, WHITE)
    arrow_both(d, cx - 0.7 * s, cx + 0.7 * s, cy + 0.05 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_psychotherapy(d, cx, cy, s):
    # healing the mind by talking: two figures + a heart speech bubble
    fig2(d, cx - 0.1 * s, cy + 0.35 * s, 0.55 * s)
    speech(d, cx + 0.75 * s, cy - 0.6 * s, 0.4 * s, WHITE)
    heart(d, cx + 0.75 * s, cy - 0.6 * s, 0.18 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_psychotherapist(d, cx, cy, s):
    # one who heals minds by talking: figure + clipboard + speech
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.6 * s)
    clipboard(d, cx + 0.5 * s, cy + 0.35 * s, 0.45 * s)
    speech(d, cx + 0.65 * s, cy - 0.6 * s, 0.38 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_psychometrics(d, cx, cy, s):
    # measuring the mind: a head + a ruler + a bar chart
    _head(d, cx - 0.35 * s, cy - 0.15 * s, 0.55 * s)
    ruler(d, cx + 0.65 * s, cy - 0.6 * s, 0.4 * s)
    for i, h in enumerate((0.5, 0.9, 0.7)):
        x = cx + (i - 1) * 0.45 * s
        d.rectangle([x - 0.16 * s, cy + 0.75 * s - h * s,
                     x + 0.16 * s, cy + 0.75 * s], fill=SKY)
    d.line([(cx - 0.85 * s, cy + 0.75 * s), (cx + 0.85 * s, cy + 0.75 * s)],
           fill=WHITE, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_psycholinguistics(d, cx, cy, s):
    # mind + language: a head + a speech bubble + a book
    _head(d, cx - 0.3 * s, cy - 0.1 * s, 0.55 * s)
    speech(d, cx + 0.7 * s, cy - 0.55 * s, 0.4 * s, WHITE)
    dots(d, cx + 0.7 * s, cy - 0.55 * s, 0.18 * s, 3, NAVY)
    book(d, cx + 0.65 * s, cy + 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_psychomotor(d, cx, cy, s):
    # mind + movement: a figure in motion + a head + speed lines
    figure(d, cx - 0.25 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _head(d, cx + 0.7 * s, cy - 0.6 * s, 0.35 * s, SKY)
    wind_lines(d, cx - 0.85 * s, cy - 0.35 * s, 0.35 * s, 1, GOLD)
    wind_lines(d, cx - 0.85 * s, cy + 0.55 * s, 0.35 * s, 1, GOLD)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_psychodrama(d, cx, cy, s):
    # a play of the mind: stage curtains + a figure on stage
    d.rectangle([cx - 1.05 * s, cy - 0.9 * s, cx - 0.2 * s, cy + 0.9 * s],
                fill=RED)
    d.rectangle([cx + 0.2 * s, cy - 0.9 * s, cx + 1.05 * s, cy + 0.9 * s],
                fill=RED)
    figure(d, cx, cy + 0.3 * s, 0.6 * s, WHITE)
    _head(d, cx, cy - 0.55 * s, 0.3 * s, SKY)
    d.line([(cx - 1.05 * s, cy - 0.9 * s), (cx + 1.05 * s, cy - 0.9 * s)],
           fill=GOLD, width=8)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, GOLD)


def _w_psychohistory(d, cx, cy, s):
    # mind + history: a head + an old scroll + a clock
    _head(d, cx - 0.35 * s, cy - 0.2 * s, 0.55 * s)
    _scroll(d, cx + 0.55 * s, cy + 0.35 * s, 0.45 * s)
    clock(d, cx + 0.7 * s, cy - 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_psychotropic(d, cx, cy, s):
    # acting on the mind: a pill + an arrow into a head
    _pill(d, cx - 0.5 * s, cy + 0.35 * s, 0.5 * s)
    _head(d, cx + 0.55 * s, cy - 0.25 * s, 0.5 * s)
    arrow_right(d, cx - 0.1 * s, cx + 0.35 * s, cy - 0.25 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_psychokinesis(d, cx, cy, s):
    # moving things by mind: a head + a floating ball with motion lines
    _head(d, cx - 0.35 * s, cy + 0.15 * s, 0.6 * s)
    d.ellipse([cx + 0.45 * s, cy - 0.75 * s, cx + 1.0 * s, cy - 0.2 * s],
              fill=SKY)
    wind_lines(d, cx + 0.7 * s, cy - 0.5 * s, 0.3 * s, 1, GOLD)
    waves(d, cx - 0.35 * s, cy - 0.1 * s, 0.35 * s, GOLD, 3, 5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_psychogeography(d, cx, cy, s):
    # mind + place: a head over a globe with a walking path
    globe(d, cx + 0.45 * s, cy + 0.3 * s, 0.55 * s, SKY)
    _head(d, cx - 0.55 * s, cy - 0.45 * s, 0.45 * s)
    d.line([(cx - 0.55 * s, cy + 0.1 * s), (cx + 0.1 * s, cy + 0.35 * s),
            (cx + 0.45 * s, cy + 0.1 * s)], fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_psychoneurosis(d, cx, cy, s):
    # mind + nerves in disorder: a head + a red nerve zigzag
    _head(d, cx, cy + 0.05 * s, 0.65 * s)
    _zigzag(d, cx - 0.9 * s, cy - 0.7 * s, cx + 0.9 * s, cy + 0.7 * s,
            RED, 7, 5)
    _dot(d, cx - 0.35 * s, cy - 0.1 * s, 0.1 * s, NAVY)
    _dot(d, cx + 0.35 * s, cy + 0.1 * s, 0.1 * s, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ mort-
def _w_mortal(d, cx, cy, s):
    # doomed to die: a figure under a running hourglass
    figure(d, cx, cy + 0.35 * s, 0.6 * s, WHITE)
    _hourglass(d, cx, cy - 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, RED)


def _w_mortgage(d, cx, cy, s):
    # a loan on a house: a house + a gold coin + a signed doc
    house(d, cx - 0.25 * s, cy + 0.1 * s, 0.7 * s)
    coin(d, cx + 0.75 * s, cy - 0.55 * s, 0.32 * s)
    doc(d, cx + 0.7 * s, cy + 0.55 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_mortality(d, cx, cy, s):
    # the death rate: falling bars + a small tombstone
    _bars_down(d, cx - 0.25 * s, cy - 0.1 * s, 0.55 * s, RED)
    _tombstone(d, cx + 0.75 * s, cy + 0.5 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_immortality(d, cx, cy, s):
    # never dying: an infinity loop in gold over a skull
    d.ellipse([cx - 0.85 * s, cy - 0.55 * s, cx + 0.05 * s, cy + 0.35 * s],
              outline=GOLD, width=9)
    d.ellipse([cx - 0.05 * s, cy - 0.55 * s, cx + 0.85 * s, cy + 0.35 * s],
              outline=GOLD, width=9)
    _skull(d, cx, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_mortuary(d, cx, cy, s):
    # where the dead rest: a building + a tombstone + a quiet moon
    buildings(d, cx - 0.2 * s, cy + 0.2 * s, 0.6 * s)
    _tombstone(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s)
    moon(d, cx + 0.75 * s, cy - 0.7 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_mortify(d, cx, cy, s):
    # to shame deeply: a blushing figure + a mocking speech bubble
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _frown(d, cx - 0.35 * s, cy + 0.25 * s, 0.65 * s)
    _dot(d, cx - 0.55 * s, cy - 0.05 * s, 0.08 * s, RED)
    _dot(d, cx - 0.15 * s, cy - 0.05 * s, 0.08 * s, RED)
    speech(d, cx + 0.65 * s, cy - 0.55 * s, 0.4 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_mortification(d, cx, cy, s):
    # deep shame: a bowing figure + a red down arrow
    figure(d, cx - 0.15 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _frown(d, cx - 0.15 * s, cy + 0.25 * s, 0.65 * s)
    arrow_down(d, cx + 0.8 * s, cy - 0.7 * s, cy + 0.6 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_moribund(d, cx, cy, s):
    # dying away: a wilting sprout under a dim sun
    d.line([(cx, cy + 0.1 * s), (cx + 0.3 * s, cy - 0.5 * s)],
           fill=GREEN, width=7)
    d.ellipse([cx + 0.05 * s, cy - 0.85 * s, cx + 0.55 * s, cy - 0.4 * s],
              fill=GREEN)
    d.ellipse([cx - 0.15 * s, cy - 0.6 * s, cx + 0.25 * s, cy - 0.25 * s],
              fill=GREEN)
    arrow_down(d, cx - 0.75 * s, cy - 0.7 * s, cy + 0.2 * s, RED, 8)
    sun(d, cx + 0.75 * s, cy - 0.65 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_amortize(d, cx, cy, s):
    # paying a debt off bit by bit: shrinking coins + a calendar
    for i, r in enumerate((0.32, 0.26, 0.2)):
        coin(d, cx - 0.5 * s + i * 0.5 * s, cy + 0.3 * s - i * 0.25 * s,
             r * s)
    arrow_down(d, cx + 0.85 * s, cy - 0.7 * s, cy + 0.1 * s, GREEN, 8)
    calendar(d, cx - 0.7 * s, cy - 0.6 * s, 0.35 * s)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_amortization(d, cx, cy, s):
    # the spreading of a loan cost: falling steps + a coin
    for i, h in enumerate((0.9, 0.6, 0.3)):
        x = cx + (i - 1) * 0.5 * s
        d.rectangle([x - 0.2 * s, cy + 0.6 * s - h * s,
                     x + 0.2 * s, cy + 0.6 * s], fill=GOLD)
    d.line([(cx - 0.9 * s, cy + 0.6 * s), (cx + 0.9 * s, cy + 0.6 * s)],
           fill=WHITE, width=6)
    coin(d, cx + 0.8 * s, cy - 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_immortalize(d, cx, cy, s):
    # to make undying: a statue on a podium + a crown
    _crown(d, cx, cy - 0.65 * s, 0.45 * s)
    figure(d, cx - 0.1 * s, cy - 0.05 * s, 0.55 * s, WHITE)
    d.polygon([(cx - 0.55 * s, cy + 0.45 * s), (cx + 0.45 * s, cy + 0.45 * s),
               (cx + 0.35 * s, cy + 0.9 * s), (cx - 0.45 * s, cy + 0.9 * s)],
              fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_mortmain(d, cx, cy, s):
    # land held by a dead hand: a locked deed + a tombstone
    doc(d, cx - 0.35 * s, cy + 0.05 * s, 0.65 * s)
    lock(d, cx + 0.65 * s, cy - 0.5 * s, 0.35 * s)
    _tombstone(d, cx + 0.7 * s, cy + 0.55 * s, 0.32 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_mortician(d, cx, cy, s):
    # a funeral professional: a figure + a coffin + a flower
    figure(d, cx - 0.55 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _coffin(d, cx + 0.45 * s, cy + 0.15 * s, 0.55 * s)
    _flower(d, cx + 0.9 * s, cy - 0.7 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_mortalize(d, cx, cy, s):
    # to make mortal: an hourglass pouring onto a figure
    _hourglass(d, cx - 0.35 * s, cy - 0.35 * s, 0.45 * s)
    figure(d, cx + 0.55 * s, cy + 0.4 * s, 0.55 * s, WHITE)
    arrow_down(d, cx - 0.35 * s, cy + 0.25 * s, cy + 0.85 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_mortally(d, cx, cy, s):
    # fatally: a skull struck by a red bolt
    _skull(d, cx - 0.15 * s, cy + 0.05 * s, 0.7 * s)
    _bolt(d, cx + 0.8 * s, cy - 0.5 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_mortgagor(d, cx, cy, s):
    # one who pledges a house: a figure handing a doc to a house
    figure(d, cx - 0.6 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    doc(d, cx + 0.1 * s, cy + 0.1 * s, 0.45 * s)
    house(d, cx + 0.75 * s, cy + 0.25 * s, 0.45 * s)
    arrow_right(d, cx + 0.35 * s, cx + 0.55 * s, cy + 0.1 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_mortgagee(d, cx, cy, s):
    # one who holds the pledge: a bank + a key + a doc
    buildings(d, cx - 0.3 * s, cy + 0.15 * s, 0.65 * s)
    key(d, cx + 0.7 * s, cy - 0.55 * s, 0.35 * s)
    doc(d, cx + 0.7 * s, cy + 0.55 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_remortgage(d, cx, cy, s):
    # a new loan on the same house: a house + a circular refresh arrow
    house(d, cx, cy + 0.2 * s, 0.65 * s)
    d.arc([cx - 0.95 * s, cy - 0.95 * s, cx + 0.95 * s, cy + 0.35 * s],
          start=300, end=240, fill=GOLD, width=8)
    d.polygon([(cx - 0.85 * s, cy - 0.55 * s), (cx - 0.4 * s, cy - 0.75 * s),
               (cx - 0.85 * s, cy - 0.95 * s)], fill=GOLD)
    coin(d, cx + 0.85 * s, cy - 0.6 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_mortifying(d, cx, cy, s):
    # shameful, on stage: a figure under a spotlight + red cheeks
    figure(d, cx, cy + 0.3 * s, 0.65 * s, WHITE)
    _frown(d, cx, cy + 0.3 * s, 0.65 * s)
    _dot(d, cx - 0.2 * s, cy + 0.05 * s, 0.08 * s, RED)
    _dot(d, cx + 0.2 * s, cy + 0.05 * s, 0.08 * s, RED)
    d.polygon([(cx - 0.9 * s, cy - 0.95 * s), (cx + 0.9 * s, cy - 0.95 * s),
               (cx + 0.35 * s, cy - 0.35 * s),
               (cx - 0.35 * s, cy - 0.35 * s)], fill=GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, RED)

# ------------------------------------------------------------------ cred-
def _w_credible(d, cx, cy, s):
    # believable: a figure + a doc with a green check
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.6 * s)
    doc(d, cx + 0.55 * s, cy + 0.05 * s, 0.55 * s)
    check(d, cx + 0.55 * s, cy + 0.05 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_credulous(d, cx, cy, s):
    # easily fooled: a figure drawn toward a magnet + a coin
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    magnet(d, cx + 0.6 * s, cy - 0.3 * s, 0.45 * s)
    coin(d, cx + 0.65 * s, cy + 0.55 * s, 0.3 * s)
    arrow_right(d, cx - 0.1 * s, cx + 0.3 * s, cy - 0.3 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_credential(d, cx, cy, s):
    # proof of qualification: a doc with a gold seal + a check
    doc(d, cx - 0.1 * s, cy + 0.05 * s, 0.7 * s)
    ring(d, cx + 0.45 * s, cy + 0.45 * s, 0.28 * s, GOLD, 8)
    check(d, cx - 0.1 * s, cy + 0.05 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_credibility(d, cx, cy, s):
    # how believable something is: a balanced scale + a check
    scale(d, cx - 0.15 * s, cy + 0.05 * s, 0.7 * s)
    check(d, cx + 0.8 * s, cy - 0.6 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_incredulous(d, cx, cy, s):
    # not believing: a frowning figure + a doc crossed out
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _frown(d, cx - 0.5 * s, cy + 0.25 * s, 0.6 * s)
    doc(d, cx + 0.55 * s, cy + 0.05 * s, 0.5 * s)
    redx(d, cx + 0.55 * s, cy + 0.05 * s, 0.35 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_credence(d, cx, cy, s):
    # belief given: a figure offering a heart to a doc
    figure(d, cx - 0.55 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    heart(d, cx + 0.15 * s, cy - 0.35 * s, 0.3 * s, RED)
    doc(d, cx + 0.65 * s, cy + 0.35 * s, 0.45 * s)
    arrow_right(d, cx + 0.3 * s, cx + 0.5 * s, cy + 0.35 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_credo(d, cx, cy, s):
    # what one believes in: a doc with a heart seal
    doc(d, cx - 0.1 * s, cy + 0.05 * s, 0.7 * s)
    heart(d, cx - 0.1 * s, cy - 0.25 * s, 0.3 * s, RED)
    ring(d, cx + 0.5 * s, cy + 0.5 * s, 0.25 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_accredit(d, cx, cy, s):
    # to give official trust: a stamp pressing a seal onto a doc
    doc(d, cx - 0.2 * s, cy + 0.25 * s, 0.65 * s)
    d.rectangle([cx + 0.35 * s, cy - 0.85 * s, cx + 0.95 * s, cy - 0.35 * s],
                fill=GOLD)
    d.rectangle([cx + 0.55 * s, cy - 0.35 * s, cx + 0.75 * s, cy - 0.1 * s],
                fill=ORANGE)
    check(d, cx - 0.2 * s, cy + 0.25 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_accreditation(d, cx, cy, s):
    # official recognition: a ribbon badge + a doc
    doc(d, cx - 0.45 * s, cy + 0.05 * s, 0.55 * s)
    d.ellipse([cx + 0.45 * s, cy - 0.55 * s, cx + 1.0 * s, cy + 0.0 * s],
              fill=GOLD)
    check(d, cx + 0.72 * s, cy - 0.27 * s, 0.2 * s, NAVY)
    d.polygon([(cx + 0.5 * s, cy - 0.05 * s), (cx + 0.95 * s, cy - 0.05 * s),
               (cx + 0.85 * s, cy + 0.55 * s), (cx + 0.72 * s, cy + 0.3 * s),
               (cx + 0.6 * s, cy + 0.55 * s)], fill=RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_discredit(d, cx, cy, s):
    # to take trust away: a doc crossed out + a red down arrow
    doc(d, cx - 0.2 * s, cy + 0.05 * s, 0.65 * s)
    redx(d, cx - 0.2 * s, cy + 0.05 * s, 0.45 * s, RED, 12)
    arrow_down(d, cx + 0.8 * s, cy - 0.7 * s, cy + 0.6 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_credulity(d, cx, cy, s):
    # the habit of believing too easily: open arms + a coin flying in
    figure(d, cx - 0.2 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _arms_up(d, cx - 0.2 * s, cy + 0.25 * s, 0.65 * s)
    coin(d, cx + 0.85 * s, cy - 0.6 * s, 0.3 * s)
    arrow_left(d, cx + 0.2 * s, cx + 0.7 * s, cy - 0.6 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_incredulity(d, cx, cy, s):
    # disbelief: a figure shaking its head, arrows both ways
    figure(d, cx, cy + 0.25 * s, 0.65 * s, WHITE)
    _frown(d, cx, cy + 0.25 * s, 0.65 * s)
    arrow_both(d, cx - 0.85 * s, cx + 0.85 * s, cy - 0.75 * s, RED, 8)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_creditable(d, cx, cy, s):
    # worthy of praise: a trophy with a green check
    trophy(d, cx - 0.15 * s, cy + 0.05 * s, 0.7 * s)
    check(d, cx + 0.75 * s, cy + 0.55 * s, 0.32 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_creditor(d, cx, cy, s):
    # one who lends on trust: a figure + coins + a loan doc
    figure(d, cx - 0.55 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.25 * s, 0.6 * s)
    coin(d, cx + 0.45 * s, cy - 0.4 * s, 0.35 * s)
    coin(d, cx + 0.75 * s, cy + 0.05 * s, 0.28 * s)
    doc(d, cx + 0.5 * s, cy + 0.6 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_credibly(d, cx, cy, s):
    # in a believable way: a figure speaking + a check in the bubble
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    speech(d, cx + 0.6 * s, cy - 0.5 * s, 0.42 * s, WHITE)
    check(d, cx + 0.6 * s, cy - 0.5 * s, 0.2 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_incredibly(d, cx, cy, s):
    # unbelievably: a wide-eyed figure + a bolt + speed lines
    figure(d, cx - 0.15 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _dot(d, cx - 0.3 * s, cy - 0.05 * s, 0.07 * s, NAVY)
    _dot(d, cx + 0.0 * s, cy - 0.05 * s, 0.07 * s, NAVY)
    _bolt(d, cx + 0.8 * s, cy - 0.55 * s, 0.35 * s, GOLD)
    wind_lines(d, cx - 0.95 * s, cy - 0.4 * s, 0.3 * s, 1, SKY)
    wind_lines(d, cx - 0.95 * s, cy + 0.5 * s, 0.3 * s, 1, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, RED)


def _w_unaccredited(d, cx, cy, s):
    # not officially recognised: a badge crossed out in red
    d.ellipse([cx - 0.1 * s, cy - 0.75 * s, cx + 0.7 * s, cy + 0.05 * s],
              fill=GOLD)
    d.polygon([(cx + 0.05 * s, cy + 0.0 * s), (cx + 0.55 * s, cy + 0.0 * s),
               (cx + 0.45 * s, cy + 0.6 * s), (cx + 0.3 * s, cy + 0.35 * s),
               (cx + 0.15 * s, cy + 0.6 * s)], fill=RED)
    doc(d, cx - 0.55 * s, cy + 0.35 * s, 0.45 * s)
    redx(d, cx + 0.3 * s, cy - 0.35 * s, 0.4 * s, RED, 11)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_noncredible(d, cx, cy, s):
    # not to be believed: a doc with a red X and a wrong mark
    doc(d, cx - 0.1 * s, cy + 0.05 * s, 0.7 * s)
    redx(d, cx - 0.1 * s, cy + 0.05 * s, 0.45 * s, RED, 12)
    wrong(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_miscredit(d, cx, cy, s):
    # credit given to the wrong person: an arrow to the wrong figure
    doc(d, cx - 0.55 * s, cy - 0.1 * s, 0.5 * s)
    figure(d, cx + 0.55 * s, cy + 0.25 * s, 0.55 * s, SKY)
    arrow_right(d, cx - 0.15 * s, cx + 0.25 * s, cy - 0.1 * s, GOLD, 8)
    redx(d, cx + 0.55 * s, cy - 0.55 * s, 0.3 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_recredit(d, cx, cy, s):
    # to put money back: a coin returning in a loop into a bag
    bag(d, cx + 0.55 * s, cy + 0.35 * s, 0.55 * s)
    coin(d, cx - 0.5 * s, cy - 0.4 * s, 0.35 * s)
    d.arc([cx - 0.95 * s, cy - 0.9 * s, cx + 0.95 * s, cy + 0.6 * s],
          start=200, end=340, fill=GOLD, width=8)
    d.polygon([(cx + 0.75 * s, cy - 0.35 * s), (cx + 0.95 * s, cy + 0.05 * s),
               (cx + 0.55 * s, cy + 0.0 * s)], fill=GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_credentialed(d, cx, cy, s):
    # holding a qualification: a figure wearing a ribbon badge
    figure(d, cx - 0.15 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.25 * s, 0.65 * s)
    d.ellipse([cx - 0.05 * s, cy + 0.05 * s, cx + 0.45 * s, cy + 0.55 * s],
              fill=GOLD)
    check(d, cx + 0.2 * s, cy + 0.3 * s, 0.15 * s, NAVY)
    d.polygon([(cx + 0.05 * s, cy + 0.5 * s), (cx + 0.35 * s, cy + 0.5 * s),
               (cx + 0.3 * s, cy + 0.85 * s), (cx + 0.2 * s, cy + 0.68 * s),
               (cx + 0.1 * s, cy + 0.85 * s)], fill=RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ spir-
def _w_respiratory(d, cx, cy, s):
    # of breathing: lungs + wind lines flowing through
    _lungs(d, cx - 0.1 * s, cy + 0.05 * s, 0.7 * s)
    wind_lines(d, cx - 0.95 * s, cy - 0.55 * s, 0.3 * s, 1, WHITE)
    wind_lines(d, cx + 0.85 * s, cy - 0.55 * s, 0.3 * s, 1, WHITE)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_conspire(d, cx, cy, s):
    # to plot together: two figures whispering + a lock
    fig2(d, cx - 0.2 * s, cy + 0.3 * s, 0.55 * s)
    _bubble(d, cx + 0.7 * s, cy - 0.6 * s, 0.35 * s, WHITE)
    dots(d, cx + 0.7 * s, cy - 0.6 * s, 0.16 * s, 3, NAVY)
    lock(d, cx + 0.75 * s, cy + 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_perspire(d, cx, cy, s):
    # to sweat: a figure + sweat drops + a hot sun
    figure(d, cx - 0.15 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    sun(d, cx + 0.8 * s, cy - 0.65 * s, 0.3 * s)
    drop(d, cx - 0.75 * s, cy - 0.5 * s, 0.22 * s, SKY)
    drop(d, cx + 0.35 * s, cy - 0.35 * s, 0.18 * s, SKY)
    drop(d, cx - 0.55 * s, cy + 0.75 * s, 0.18 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_inspiration(d, cx, cy, s):
    # a breath of an idea: a bulb lit inside a head, air flowing in
    _head(d, cx, cy + 0.15 * s, 0.65 * s)
    bulb(d, cx, cy - 0.05 * s, 0.35 * s)
    in_a(d, cx - 0.95 * s, cy - 0.6 * s, 0.35 * s)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_expiration(d, cx, cy, s):
    # the end of a term / breathing out: a calendar + air flowing out
    calendar(d, cx - 0.2 * s, cy + 0.05 * s, 0.65 * s)
    out_a(d, cx + 0.75 * s, cy - 0.6 * s, 0.35 * s)
    wind_lines(d, cx + 0.75 * s, cy + 0.6 * s, 0.3 * s, 1, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_expire(d, cx, cy, s):
    # to run out (of time / breath): a card + a clock + a red X
    doc(d, cx - 0.35 * s, cy + 0.1 * s, 0.6 * s)
    clock(d, cx + 0.65 * s, cy - 0.5 * s, 0.35 * s)
    redx(d, cx - 0.35 * s, cy + 0.1 * s, 0.4 * s, RED, 11)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aspiring(d, cx, cy, s):
    # aiming high: a figure reaching up toward a bulb
    figure(d, cx, cy + 0.3 * s, 0.65 * s, WHITE)
    _arms_up(d, cx, cy + 0.3 * s, 0.65 * s)
    bulb(d, cx, cy - 0.75 * s, 0.3 * s)
    arrow_up(d, cx + 0.8 * s, cy + 0.3 * s, cy - 0.7 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_aspiration(d, cx, cy, s):
    # a strong hope: a figure + a heart rising up
    figure(d, cx - 0.2 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.3 * s, 0.6 * s)
    heart(d, cx + 0.65 * s, cy - 0.55 * s, 0.35 * s, RED)
    arrow_up(d, cx + 0.65 * s, cy - 0.1 * s, cy - 0.85 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_perspiration(d, cx, cy, s):
    # sweat itself: three big drops under a hot sun
    sun(d, cx, cy - 0.65 * s, 0.3 * s)
    drop(d, cx - 0.6 * s, cy + 0.3 * s, 0.4 * s, SKY)
    drop(d, cx + 0.15 * s, cy + 0.45 * s, 0.32 * s, SKY)
    drop(d, cx + 0.75 * s, cy + 0.15 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_transpire(d, cx, cy, s):
    # to come to light: a cloud lifting to reveal a sun
    cloud(d, cx - 0.35 * s, cy - 0.35 * s, 0.55 * s, SKY)
    sun(d, cx + 0.55 * s, cy + 0.45 * s, 0.35 * s)
    arrow_up(d, cx - 0.35 * s, cy + 0.0 * s, cy - 0.8 * s, GOLD, 8)
    eye(d, cx + 0.85 * s, cy - 0.7 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_spiritual(d, cx, cy, s):
    # of the soul: a calm figure with a halo ring + a moon
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.65 * s, WHITE)
    ring(d, cx - 0.15 * s, cy - 0.55 * s, 0.35 * s, GOLD, 7)
    moon(d, cx + 0.85 * s, cy - 0.7 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_spirituality(d, cx, cy, s):
    # the quality of the soul: a figure + a halo + a heart + glow
    figure(d, cx, cy + 0.3 * s, 0.6 * s, WHITE)
    ring(d, cx, cy - 0.5 * s, 0.32 * s, GOLD, 7)
    heart(d, cx + 0.8 * s, cy - 0.6 * s, 0.28 * s, RED)
    _dot(d, cx - 0.95 * s, cy - 0.7 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.2 * s, 0.1 * s, SKY)
    _dot(d, cx - 0.95 * s, cy + 0.75 * s, 0.1 * s, GOLD)


def _w_respiration(d, cx, cy, s):
    # breathing in and out: lungs + a both-ways arrow
    _lungs(d, cx, cy + 0.05 * s, 0.7 * s)
    arrow_both(d, cx - 1.0 * s, cx + 1.0 * s, cy - 0.7 * s, GOLD, 8)
    _dot(d, cx, cy + 0.95 * s, 0.09 * s, SKY)


def _w_respirator(d, cx, cy, s):
    # a breathing machine: lungs + a gear + a tube
    _lungs(d, cx - 0.25 * s, cy + 0.1 * s, 0.6 * s)
    gear(d, cx + 0.7 * s, cy - 0.55 * s, 0.38 * s, GOLD)
    d.line([(cx + 0.45 * s, cy - 0.25 * s), (cx + 0.45 * s, cy + 0.35 * s),
            (cx + 0.1 * s, cy + 0.35 * s)], fill=WHITE, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_dispirited(d, cx, cy, s):
    # low in spirits: a drooping figure + a grey cloud + a down arrow
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _frown(d, cx - 0.15 * s, cy + 0.3 * s, 0.6 * s)
    cloud(d, cx + 0.7 * s, cy - 0.6 * s, 0.4 * s, SKY)
    arrow_down(d, cx - 0.85 * s, cy - 0.7 * s, cy + 0.2 * s, RED, 8)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_spirited(d, cx, cy, s):
    # full of life: a figure with arms up + a sun + a music note
    figure(d, cx - 0.1 * s, cy + 0.3 * s, 0.65 * s, WHITE)
    _arms_up(d, cx - 0.1 * s, cy + 0.3 * s, 0.65 * s)
    _smile(d, cx - 0.1 * s, cy + 0.3 * s, 0.65 * s)
    sun(d, cx + 0.85 * s, cy - 0.65 * s, 0.28 * s)
    music_note(d, cx - 0.85 * s, cy - 0.55 * s, 0.35 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GREEN)


def _w_inspirer(d, cx, cy, s):
    # one who inspires: a figure with a megaphone + a bulb
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.6 * s)
    megaphone(d, cx + 0.35 * s, cy - 0.45 * s, 0.4 * s)
    bulb(d, cx + 0.75 * s, cy + 0.45 * s, 0.32 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_conspirator(d, cx, cy, s):
    # one who plots: a figure whispering + a lock + a second figure
    figure(d, cx - 0.55 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    figure(d, cx + 0.55 * s, cy + 0.25 * s, 0.6 * s, SKY)
    _bubble(d, cx, cy - 0.7 * s, 0.32 * s, WHITE)
    dots(d, cx, cy - 0.7 * s, 0.15 * s, 3, NAVY)
    lock(d, cx, cy + 0.75 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_expiratory(d, cx, cy, s):
    # of breathing out: lungs + an arrow out + wind lines leaving
    _lungs(d, cx - 0.25 * s, cy + 0.05 * s, 0.65 * s)
    out_a(d, cx + 0.7 * s, cy - 0.55 * s, 0.35 * s)
    wind_lines(d, cx + 0.7 * s, cy + 0.55 * s, 0.3 * s, 1, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_inspiratory(d, cx, cy, s):
    # of breathing in: lungs + an arrow in + wind lines entering
    _lungs(d, cx - 0.25 * s, cy + 0.05 * s, 0.65 * s)
    in_a(d, cx + 0.7 * s, cy - 0.55 * s, 0.35 * s)
    wind_lines(d, cx - 0.95 * s, cy + 0.55 * s, 0.3 * s, 1, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_spiritless(d, cx, cy, s):
    # without spirit: a drooping figure + an unlit bulb + a down arrow
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _frown(d, cx - 0.15 * s, cy + 0.3 * s, 0.6 * s)
    d.ellipse([cx + 0.55 * s, cy - 0.85 * s, cx + 1.05 * s, cy - 0.35 * s],
              outline=SKY, width=7)
    d.line([(cx + 0.7 * s, cy - 0.35 * s), (cx + 0.9 * s, cy - 0.35 * s)],
           fill=SKY, width=6)
    arrow_down(d, cx - 0.85 * s, cy - 0.7 * s, cy + 0.2 * s, RED, 8)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ tract-
def _w_tractor(d, cx, cy, s):
    # a pulling machine: big rear wheel + small front wheel + cabin
    d.rectangle([cx - 0.75 * s, cy - 0.25 * s, cx + 0.45 * s, cy + 0.35 * s],
                fill=WHITE)
    d.rectangle([cx - 0.55 * s, cy - 0.85 * s, cx + 0.05 * s, cy - 0.25 * s],
                fill=SKY)
    wheel(d, cx - 0.35 * s, cy + 0.55 * s, 0.45 * s)
    wheel(d, cx + 0.65 * s, cy + 0.55 * s, 0.3 * s)
    d.rectangle([cx + 0.45 * s, cy - 0.1 * s, cx + 0.75 * s, cy + 0.35 * s],
                fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GREEN)


def _w_contract(d, cx, cy, s):
    # a deal pulled together: a doc + two arrows pulling inward
    doc(d, cx, cy + 0.15 * s, 0.65 * s)
    arrow_right(d, cx - 1.0 * s, cx - 0.45 * s, cy - 0.6 * s, GOLD, 8)
    arrow_left(d, cx + 0.45 * s, cx + 1.0 * s, cy - 0.6 * s, GOLD, 8)
    check(d, cx, cy + 0.15 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_distract(d, cx, cy, s):
    # to pull attention away: a figure + a book + a buzzing phone
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    book(d, cx - 0.5 * s, cy + 0.7 * s, 0.35 * s, SKY)
    phone(d, cx + 0.65 * s, cy - 0.4 * s, 0.45 * s)
    arrow_right(d, cx + 0.05 * s, cx + 0.4 * s, cy - 0.4 * s, RED, 8)
    waves(d, cx + 0.65 * s, cy - 0.4 * s, 0.3 * s, GOLD, 2, 5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_retract(d, cx, cy, s):
    # to pull back: a doc + a big back arrow + a red X
    doc(d, cx + 0.15 * s, cy + 0.1 * s, 0.6 * s)
    arrow_left(d, cx - 1.0 * s, cx - 0.35 * s, cy - 0.55 * s, GOLD, 9)
    redx(d, cx + 0.15 * s, cy + 0.1 * s, 0.35 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_traction(d, cx, cy, s):
    # grip that pulls forward: a wheel on a road + a forward arrow
    road_h(d, cx, cy + 0.55 * s, 0.8 * s)
    wheel(d, cx - 0.2 * s, cy - 0.1 * s, 0.55 * s)
    arrow_right(d, cx + 0.45 * s, cx + 1.05 * s, cy - 0.55 * s, GOLD, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GREEN)


def _w_contractor(d, cx, cy, s):
    # one who takes the job: a figure + a house + a plan doc
    figure(d, cx - 0.6 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.6 * s, cy + 0.25 * s, 0.6 * s)
    house(d, cx + 0.5 * s, cy + 0.3 * s, 0.5 * s)
    doc(d, cx + 0.65 * s, cy - 0.6 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_contraction(d, cx, cy, s):
    # pulling together / shrinking: a box squeezed by two arrows
    box(d, cx, cy + 0.15 * s, 0.55 * s)
    arrow_right(d, cx - 1.05 * s, cx - 0.5 * s, cy + 0.15 * s, GOLD, 8)
    arrow_left(d, cx + 0.5 * s, cx + 1.05 * s, cy + 0.15 * s, GOLD, 8)
    d.line([(cx - 0.55 * s, cy - 0.6 * s), (cx + 0.55 * s, cy - 0.6 * s)],
           fill=SKY, width=6)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, RED)


def _w_distraction(d, cx, cy, s):
    # something that pulls the mind away: a figure + music + a cup
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    music_note(d, cx + 0.55 * s, cy - 0.55 * s, 0.4 * s, GOLD)
    cup(d, cx + 0.65 * s, cy + 0.55 * s, 0.35 * s)
    wind_lines(d, cx - 0.95 * s, cy - 0.5 * s, 0.3 * s, 1, SKY)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_retraction(d, cx, cy, s):
    # taking words back: a paper being pulled back + a red X
    doc(d, cx + 0.2 * s, cy + 0.1 * s, 0.6 * s)
    redx(d, cx + 0.2 * s, cy + 0.1 * s, 0.4 * s, RED, 11)
    arrow_left(d, cx - 0.35 * s, cx + 0.55 * s, cy + 0.65 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_subtraction(d, cx, cy, s):
    # taking away: digits 5 - 2 = 3 with a minus in gold
    txt(d, cx - 0.55 * s, cy, '5', 90, WHITE)
    txt(d, cx, cy, '-', 90, GOLD)
    txt(d, cx + 0.55 * s, cy, '2', 90, WHITE)
    txt(d, cx - 0.55 * s, cy + 0.75 * s, '=', 70, GOLD)
    txt(d, cx + 0.15 * s, cy + 0.75 * s, '3', 70, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_protract(d, cx, cy, s):
    # to drag out in time: a long road + a clock + a long arrow
    road_h(d, cx, cy + 0.45 * s, 0.8 * s)
    clock(d, cx - 0.6 * s, cy - 0.5 * s, 0.4 * s)
    arrow_right(d, cx - 0.1 * s, cx + 1.05 * s, cy - 0.5 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_protracted(d, cx, cy, s):
    # dragged out long: a long road + a calendar + a clock
    road_h(d, cx, cy + 0.5 * s, 0.8 * s)
    calendar(d, cx - 0.55 * s, cy - 0.4 * s, 0.45 * s)
    clock(d, cx + 0.6 * s, cy - 0.45 * s, 0.38 * s)
    arrow_right(d, cx - 0.1 * s, cx + 1.0 * s, cy + 0.05 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_tractable(d, cx, cy, s):
    # easy to handle: a box pulled along easily + a check
    box(d, cx - 0.25 * s, cy + 0.25 * s, 0.55 * s)
    d.line([(cx - 0.25 * s, cy - 0.05 * s), (cx + 0.55 * s, cy - 0.55 * s)],
           fill=GOLD, width=7)
    check(d, cx + 0.75 * s, cy - 0.55 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_intractable(d, cx, cy, s):
    # hard to handle: a box + a tangled red zigzag + a red X
    box(d, cx - 0.15 * s, cy + 0.15 * s, 0.6 * s)
    _zigzag(d, cx - 0.9 * s, cy - 0.7 * s, cx + 0.9 * s, cy + 0.7 * s,
            RED, 7, 5)
    redx(d, cx + 0.8 * s, cy - 0.6 * s, 0.3 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_abstraction(d, cx, cy, s):
    # pulling out the general idea: three shapes + one gold circle
    d.ellipse([cx - 0.95 * s, cy + 0.35 * s, cx - 0.45 * s, cy + 0.85 * s],
              fill=SKY)
    d.rectangle([cx - 0.25 * s, cy + 0.35 * s, cx + 0.25 * s, cy + 0.85 * s],
                fill=WHITE)
    d.polygon([(cx + 0.45 * s, cy + 0.85 * s), (cx + 0.7 * s, cy + 0.35 * s),
               (cx + 0.95 * s, cy + 0.85 * s)], fill=ORANGE)
    arrow_up(d, cx, cy + 0.15 * s, cy - 0.45 * s, GOLD, 8)
    ring(d, cx, cy - 0.65 * s, 0.28 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_detract(d, cx, cy, s):
    # to pull down the value: a trophy + a red down arrow
    trophy(d, cx - 0.25 * s, cy + 0.05 * s, 0.65 * s)
    arrow_down(d, cx + 0.8 * s, cy - 0.7 * s, cy + 0.6 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_detractor(d, cx, cy, s):
    # one who pulls down: a figure + a speech bubble with a red X
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _frown(d, cx - 0.45 * s, cy + 0.25 * s, 0.6 * s)
    speech(d, cx + 0.6 * s, cy - 0.5 * s, 0.42 * s, WHITE)
    redx(d, cx + 0.6 * s, cy - 0.5 * s, 0.22 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_subtractor(d, cx, cy, s):
    # a subtracting machine: a box + a minus sign + digits
    box(d, cx - 0.15 * s, cy + 0.1 * s, 0.65 * s)
    txt(d, cx - 0.15 * s, cy + 0.1 * s, '-', 80, GOLD)
    txt(d, cx + 0.75 * s, cy - 0.6 * s, '7', 44, WHITE)
    txt(d, cx + 0.75 * s, cy + 0.55 * s, '2', 44, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_contractile(d, cx, cy, s):
    # able to shrink: a spring coil squeezed by two arrows
    pts = []
    for k in range(9):
        t = k / 8
        x = cx - 0.7 * s + 1.4 * s * t
        y = cy + (0.25 * s if k % 2 else -0.25 * s)
        pts.append((x, y))
    d.line(pts, fill=WHITE, width=8, joint='curve')
    arrow_right(d, cx - 1.05 * s, cx - 0.75 * s, cy, GOLD, 8)
    arrow_left(d, cx + 0.75 * s, cx + 1.05 * s, cy, GOLD, 8)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, RED)


def _w_attractant(d, cx, cy, s):
    # something that draws in: a flower + a magnet pulling dots
    _flower(d, cx - 0.35 * s, cy + 0.15 * s, 0.55 * s)
    magnet(d, cx + 0.7 * s, cy - 0.5 * s, 0.4 * s)
    _dot(d, cx + 0.35 * s, cy + 0.55 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.7 * s, cy + 0.7 * s, 0.1 * s, SKY)
    arrow_left(d, cx + 0.3 * s, cx + 0.6 * s, cy + 0.6 * s, GOLD, 6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GREEN)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_chron(d, cx, cy, s):
    """chron- thumbnail: a clock in a gold ring."""
    ring(d, cx, cy + 0.05 * s, 0.8 * s, GOLD, 9)
    clock(d, cx, cy + 0.05 * s, 0.6 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_psych(d, cx, cy, s):
    """psych- thumbnail: a head with a glowing bulb inside."""
    _head_outline(d, cx, cy + 0.1 * s, 0.75 * s)
    bulb(d, cx, cy - 0.05 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_mort(d, cx, cy, s):
    """mort- thumbnail: an hourglass over a skull."""
    _hourglass(d, cx, cy - 0.45 * s, 0.45 * s)
    _skull(d, cx, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _p_prefix_cred(d, cx, cy, s):
    """cred- thumbnail: a doc with a gold seal + a check."""
    doc(d, cx - 0.1 * s, cy + 0.05 * s, 0.7 * s)
    ring(d, cx + 0.45 * s, cy + 0.45 * s, 0.28 * s, GOLD, 8)
    check(d, cx - 0.1 * s, cy + 0.05 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_spir(d, cx, cy, s):
    """spir- thumbnail: lungs with wind lines."""
    _lungs(d, cx, cy + 0.05 * s, 0.7 * s)
    wind_lines(d, cx - 0.95 * s, cy - 0.6 * s, 0.3 * s, 1, WHITE)
    wind_lines(d, cx + 0.95 * s, cy - 0.6 * s, 0.3 * s, 1, WHITE)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, GOLD)


def _p_prefix_tract(d, cx, cy, s):
    """tract- thumbnail: a wheel pulling forward on a road."""
    road_h(d, cx, cy + 0.55 * s, 0.8 * s)
    wheel(d, cx - 0.2 * s, cy - 0.1 * s, 0.55 * s)
    arrow_right(d, cx + 0.45 * s, cx + 1.05 * s, cy - 0.55 * s, GOLD, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GREEN)


# ------------------------------------------------------------------ registry
PICTOS = {
    'chronic': _w_chronic, 'chronology': _w_chronology,
    'chronological': _w_chronological, 'chronicle': _w_chronicle,
    'chronometer': _w_chronometer, 'anachronistic': _w_anachronistic,
    'asynchronous': _w_asynchronous, 'synchronous': _w_synchronous,
    'synchronization': _w_synchronization, 'isochronous': _w_isochronous,
    'chronograph': _w_chronograph, 'chronobiology': _w_chronobiology,
    'synchrony': _w_synchrony, 'synchronic': _w_synchronic,
    'chronogram': _w_chronogram, 'microchronometer': _w_microchronometer,
    'chronometric': _w_chronometric,
    'psychic': _w_psychic, 'psychiatrist': _w_psychiatrist,
    'psychiatry': _w_psychiatry, 'psyche': _w_psyche,
    'psychedelic': _w_psychedelic, 'psychosis': _w_psychosis,
    'psychotic': _w_psychotic, 'psychopathy': _w_psychopathy,
    'psychosomatic': _w_psychosomatic, 'psychotherapy': _w_psychotherapy,
    'psychotherapist': _w_psychotherapist,
    'psychometrics': _w_psychometrics,
    'psycholinguistics': _w_psycholinguistics,
    'psychomotor': _w_psychomotor, 'psychodrama': _w_psychodrama,
    'psychohistory': _w_psychohistory, 'psychotropic': _w_psychotropic,
    'psychokinesis': _w_psychokinesis,
    'psychogeography': _w_psychogeography,
    'psychoneurosis': _w_psychoneurosis,
    'mortal': _w_mortal, 'mortgage': _w_mortgage,
    'mortality': _w_mortality, 'immortality': _w_immortality,
    'mortuary': _w_mortuary, 'mortify': _w_mortify,
    'mortification': _w_mortification, 'moribund': _w_moribund,
    'amortize': _w_amortize, 'amortization': _w_amortization,
    'immortalize': _w_immortalize, 'mortmain': _w_mortmain,
    'mortician': _w_mortician, 'mortalize': _w_mortalize,
    'mortally': _w_mortally, 'mortgagor': _w_mortgagor,
    'mortgagee': _w_mortgagee, 'remortgage': _w_remortgage,
    'mortifying': _w_mortifying,
    'credible': _w_credible, 'credulous': _w_credulous,
    'credential': _w_credential, 'credibility': _w_credibility,
    'incredulous': _w_incredulous, 'credence': _w_credence,
    'credo': _w_credo, 'accredit': _w_accredit,
    'accreditation': _w_accreditation, 'discredit': _w_discredit,
    'credulity': _w_credulity, 'incredulity': _w_incredulity,
    'creditable': _w_creditable, 'creditor': _w_creditor,
    'credibly': _w_credibly, 'incredibly': _w_incredibly,
    'unaccredited': _w_unaccredited, 'noncredible': _w_noncredible,
    'miscredit': _w_miscredit, 'recredit': _w_recredit,
    'credentialed': _w_credentialed,
    'respiratory': _w_respiratory, 'conspire': _w_conspire,
    'perspire': _w_perspire, 'inspiration': _w_inspiration,
    'expiration': _w_expiration, 'expire': _w_expire,
    'aspiring': _w_aspiring, 'aspiration': _w_aspiration,
    'perspiration': _w_perspiration, 'transpire': _w_transpire,
    'spiritual': _w_spiritual, 'spirituality': _w_spirituality,
    'respiration': _w_respiration, 'respirator': _w_respirator,
    'dispirited': _w_dispirited, 'spirited': _w_spirited,
    'inspirer': _w_inspirer, 'conspirator': _w_conspirator,
    'expiratory': _w_expiratory, 'inspiratory': _w_inspiratory,
    'spiritless': _w_spiritless,
    'tractor': _w_tractor, 'contract': _w_contract,
    'distract': _w_distract, 'retract': _w_retract,
    'traction': _w_traction, 'contractor': _w_contractor,
    'contraction': _w_contraction, 'distraction': _w_distraction,
    'retraction': _w_retraction, 'subtraction': _w_subtraction,
    'protract': _w_protract, 'protracted': _w_protracted,
    'tractable': _w_tractable, 'intractable': _w_intractable,
    'abstraction': _w_abstraction, 'detract': _w_detract,
    'detractor': _w_detractor, 'subtractor': _w_subtractor,
    'contractile': _w_contractile, 'attractant': _w_attractant,
    'prefix-chron': _p_prefix_chron, 'prefix-psych': _p_prefix_psych,
    'prefix-mort': _p_prefix_mort, 'prefix-cred': _p_prefix_cred,
    'prefix-spir': _p_prefix_spir, 'prefix-tract': _p_prefix_tract,
}
