#!/usr/bin/env python3
"""Pictograms for Pictorary — Batch 8 Run 8C: 2級 new roots
viv- / scrib- / duc- / mit- / flu- / gen- (107 words + 6 thumbnails).

Style: same flat pictogram style as picto_v21_run1 (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
the star() helper is not imported; small gold dots / plus marks are
used as accents instead.

Meanings follow tools/batch8-run3-clean.json (meaning / how /
example / note). Hard-to-picture abstract words use a simple
concrete symbol, object or diagram/arrow motif, never blank.
Near-synonyms are told apart by a different motif.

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


def _bars(d, cx, cy, s, heights=(0.5, 0.9, 0.7), color=GOLD):
    """Small bar chart, three bars."""
    for i, h in enumerate(heights):
        x = cx + (i - 1) * 0.55 * s
        d.rectangle([x - 0.2 * s, cy + 0.5 * s - h * s,
                     x + 0.2 * s, cy + 0.5 * s], fill=color)
    d.line([(cx - 0.9 * s, cy + 0.5 * s), (cx + 0.9 * s, cy + 0.5 * s)],
           fill=WHITE, width=6)


def _pulse(d, cx, cy, s, color=GOLD):
    """Heartbeat line: flat, spike, flat."""
    pts = [(cx - 1.0 * s, cy), (cx - 0.45 * s, cy),
           (cx - 0.2 * s, cy - 0.5 * s), (cx + 0.05 * s, cy + 0.45 * s),
           (cx + 0.3 * s, cy - 0.2 * s), (cx + 0.5 * s, cy),
           (cx + 1.0 * s, cy)]
    d.line(pts, fill=color, width=8, joint='curve')


def _helix(d, cx, cy, s, color=SKY):
    """DNA double helix: two sine strands + rungs."""
    pts1, pts2 = [], []
    for k in range(25):
        t = k / 24
        x = cx + (t - 0.5) * 1.6 * s
        y = cy + (t - 0.5) * 1.4 * s
        off = 0.4 * s * math.sin(t * math.pi * 2 * 1.5)
        pts1.append((x - off, y))
        pts2.append((x + off, y))
    d.line(pts1, fill=color, width=7, joint='curve')
    d.line(pts2, fill=GOLD, width=7, joint='curve')
    for k in (3, 8, 13, 18, 22):
        x1, y1 = pts1[k]
        x2, y2 = pts2[k]
        d.line([(x1, y1), (x2, y2)], fill=WHITE, width=5)


def _turbine(d, cx, cy, s, color=WHITE):
    """Wind turbine: pole + three blades."""
    d.line([(cx, cy), (cx, cy + 1.0 * s)], fill=color, width=8)
    for a in (90, 210, 330):
        r = math.radians(a)
        d.polygon([(cx, cy),
                   (cx + 0.7 * s * math.cos(r - 0.12),
                    cy + 0.7 * s * math.sin(r - 0.12)),
                   (cx + 0.7 * s * math.cos(r + 0.12),
                    cy + 0.7 * s * math.sin(r + 0.12))], fill=color)
    _dot(d, cx, cy, 0.1 * s, GOLD)


def _apple(d, cx, cy, s, color=RED):
    """A red apple with a leaf."""
    d.ellipse([cx - 0.55 * s, cy - 0.4 * s, cx + 0.55 * s, cy + 0.6 * s],
              fill=color)
    d.line([(cx, cy - 0.4 * s), (cx + 0.1 * s, cy - 0.75 * s)],
           fill=GREEN, width=7)
    d.ellipse([cx + 0.05 * s, cy - 0.85 * s, cx + 0.55 * s, cy - 0.55 * s],
              fill=GREEN)


def _scalpel(d, cx, cy, s, color=WHITE):
    """A thin scalpel blade, angled."""
    d.polygon([(cx - 0.5 * s, cy + 0.1 * s), (cx + 0.3 * s, cy - 0.7 * s),
               (cx + 0.55 * s, cy - 0.55 * s), (cx - 0.2 * s, cy + 0.35 * s)],
              fill=color)
    d.line([(cx - 0.5 * s, cy + 0.1 * s), (cx - 0.85 * s, cy + 0.45 * s)],
           fill=GOLD, width=8)


def _mouse(d, cx, cy, s, color=WHITE):
    """A schematic mouse (dotted outline): body + ears + tail."""
    d.ellipse([cx - 0.55 * s, cy - 0.25 * s, cx + 0.55 * s, cy + 0.45 * s],
              outline=color, width=6)
    d.ellipse([cx - 0.45 * s, cy - 0.6 * s, cx - 0.05 * s, cy - 0.2 * s],
              outline=color, width=5)
    d.ellipse([cx + 0.05 * s, cy - 0.6 * s, cx + 0.45 * s, cy - 0.2 * s],
              outline=color, width=5)
    d.arc([cx + 0.4 * s, cy + 0.2 * s, cx + 1.1 * s, cy + 0.8 * s],
          start=270, end=90, fill=color, width=5)


def _tooth(d, cx, cy, s, color=WHITE):
    """A simple tooth: crown + two roots."""
    d.ellipse([cx - 0.55 * s, cy - 0.6 * s, cx + 0.55 * s, cy + 0.2 * s],
              fill=color)
    d.polygon([(cx - 0.45 * s, cy + 0.05 * s), (cx - 0.1 * s, cy + 0.05 * s),
               (cx - 0.25 * s, cy + 0.8 * s), (cx - 0.5 * s, cy + 0.8 * s)],
              fill=color)
    d.polygon([(cx + 0.1 * s, cy + 0.05 * s), (cx + 0.45 * s, cy + 0.05 * s),
               (cx + 0.5 * s, cy + 0.8 * s), (cx + 0.25 * s, cy + 0.8 * s)],
              fill=color)


def _record(d, cx, cy, s, color=NAVY):
    """A vinyl record: dark disc + grooves + gold label."""
    d.ellipse([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
              fill=color, outline=WHITE, width=5)
    ring(d, cx, cy, 0.6 * s, WHITE, 4)
    ring(d, cx, cy, 0.45 * s, WHITE, 4)
    d.ellipse([cx - 0.25 * s, cy - 0.25 * s, cx + 0.25 * s, cy + 0.25 * s],
              fill=GOLD)
    _dot(d, cx, cy, 0.07 * s, NAVY)


def _tower(d, cx, cy, s, color=WHITE):
    """A radio tower: triangle mast + cross bars + beacon dot."""
    d.line([(cx - 0.5 * s, cy + 0.9 * s), (cx, cy - 0.9 * s)], fill=color,
           width=8)
    d.line([(cx + 0.5 * s, cy + 0.9 * s), (cx, cy - 0.9 * s)], fill=color,
           width=8)
    d.line([(cx - 0.35 * s, cy + 0.35 * s), (cx + 0.35 * s, cy + 0.35 * s)],
           fill=color, width=6)
    d.line([(cx - 0.2 * s, cy - 0.25 * s), (cx + 0.2 * s, cy - 0.25 * s)],
           fill=color, width=6)
    _dot(d, cx, cy - 0.95 * s, 0.1 * s, RED)


def _factory(d, cx, cy, s, color=WHITE):
    """A small factory: shed + chimney."""
    d.rectangle([cx - 0.9 * s, cy - 0.1 * s, cx + 0.9 * s, cy + 0.8 * s],
                fill=color)
    d.polygon([(cx - 0.9 * s, cy - 0.1 * s), (cx, cy - 0.7 * s),
               (cx + 0.9 * s, cy - 0.1 * s)], fill=color)
    d.rectangle([cx + 0.45 * s, cy - 0.9 * s, cx + 0.8 * s, cy - 0.1 * s],
                fill=color)
    d.rectangle([cx - 0.5 * s, cy + 0.25 * s, cx - 0.1 * s, cy + 0.65 * s],
                fill=NAVY)
    d.rectangle([cx + 0.15 * s, cy + 0.25 * s, cx + 0.55 * s, cy + 0.65 * s],
                fill=NAVY)


def _clapper(d, cx, cy, s, color=WHITE):
    """A film clapperboard."""
    d.rectangle([cx - 0.8 * s, cy - 0.3 * s, cx + 0.8 * s, cy + 0.8 * s],
                fill=color)
    d.polygon([(cx - 0.8 * s, cy - 0.3 * s), (cx + 0.8 * s, cy - 0.3 * s),
               (cx + 0.65 * s, cy - 0.75 * s), (cx - 0.65 * s, cy - 0.75 * s)],
              fill=NAVY)
    for k in range(4):
        x = cx - 0.6 * s + k * 0.4 * s
        d.line([(x, cy - 0.3 * s), (x + 0.15 * s, cy - 0.75 * s)],
               fill=GOLD, width=6)
    d.line([(cx - 0.8 * s, cy + 0.15 * s), (cx + 0.8 * s, cy + 0.15 * s)],
           fill=NAVY, width=6)


def _tophat(d, cx, cy, s, color=WHITE):
    """A gentleman's top hat (white so it reads on the navy app bg)."""
    d.rectangle([cx - 0.55 * s, cy - 0.7 * s, cx + 0.55 * s, cy + 0.35 * s],
                fill=color)
    d.rectangle([cx - 0.85 * s, cy + 0.35 * s, cx + 0.85 * s, cy + 0.5 * s],
                fill=color)
    d.rectangle([cx - 0.55 * s, cy + 0.05 * s, cx + 0.55 * s, cy + 0.35 * s],
                fill=GOLD)


def _ticket(d, cx, cy, s, color=GOLD):
    """An admission ticket with a notch."""
    d.rectangle([cx - 0.9 * s, cy - 0.45 * s, cx + 0.9 * s, cy + 0.45 * s],
                fill=color)
    d.ellipse([cx - 0.15 * s, cy - 0.6 * s, cx + 0.15 * s, cy - 0.3 * s],
              fill=NAVY)
    d.ellipse([cx - 0.15 * s, cy + 0.3 * s, cx + 0.15 * s, cy + 0.6 * s],
              fill=NAVY)
    d.line([(cx + 0.4 * s, cy - 0.45 * s), (cx + 0.4 * s, cy + 0.45 * s)],
           fill=NAVY, width=5)


def _zigzag(d, cx, cy, s, color=GOLD, w=8):
    """A wavy up-down line (fluctuation)."""
    pts = [(cx - 1.0 * s, cy + 0.3 * s), (cx - 0.5 * s, cy - 0.4 * s),
           (cx, cy + 0.3 * s), (cx + 0.5 * s, cy - 0.4 * s),
           (cx + 1.0 * s, cy + 0.3 * s)]
    d.line(pts, fill=color, width=w, joint='curve')


def _trough(d, cx, cy, s, color=WHITE):
    """A wooden flume channel seen from the side."""
    d.polygon([(cx - 1.0 * s, cy - 0.3 * s), (cx + 1.0 * s, cy - 0.3 * s),
               (cx + 0.8 * s, cy + 0.4 * s), (cx - 0.8 * s, cy + 0.4 * s)],
              outline=color, width=7)
    d.line([(cx - 1.0 * s, cy + 0.4 * s), (cx - 0.8 * s, cy + 0.9 * s)],
           fill=color, width=7)
    d.line([(cx + 1.0 * s, cy + 0.4 * s), (cx + 0.8 * s, cy + 0.9 * s)],
           fill=color, width=7)


def _table(d, cx, cy, s, color=WHITE):
    """A dinner table: top + legs."""
    d.rectangle([cx - 0.95 * s, cy - 0.15 * s, cx + 0.95 * s, cy + 0.1 * s],
                fill=color)
    d.line([(cx - 0.75 * s, cy + 0.1 * s), (cx - 0.75 * s, cy + 0.9 * s)],
           fill=color, width=7)
    d.line([(cx + 0.75 * s, cy + 0.1 * s), (cx + 0.75 * s, cy + 0.9 * s)],
           fill=color, width=7)


def _tank(d, cx, cy, s, color=WHITE):
    """A glass tank: outline + water line."""
    d.rectangle([cx - 0.9 * s, cy - 0.7 * s, cx + 0.9 * s, cy + 0.9 * s],
                outline=color, width=7)
    d.line([(cx - 0.9 * s, cy + 0.2 * s), (cx + 0.9 * s, cy + 0.2 * s)],
           fill=SKY, width=7)
    d.rectangle([cx - 0.9 * s, cy + 0.2 * s, cx + 0.9 * s, cy + 0.9 * s],
                outline=SKY, width=4)


def _diamond(d, cx, cy, s, color=SKY):
    """A cut gem: faceted diamond."""
    d.polygon([(cx - 0.7 * s, cy - 0.3 * s), (cx + 0.7 * s, cy - 0.3 * s),
               (cx, cy + 0.8 * s)], fill=color)
    d.polygon([(cx - 0.7 * s, cy - 0.3 * s), (cx - 0.35 * s, cy - 0.75 * s),
               (cx + 0.35 * s, cy - 0.75 * s), (cx + 0.7 * s, cy - 0.3 * s)],
              fill=WHITE)
    d.line([(cx - 0.35 * s, cy - 0.75 * s), (cx - 0.2 * s, cy - 0.3 * s),
            (cx, cy + 0.8 * s)], fill=NAVY, width=5)
    d.line([(cx + 0.35 * s, cy - 0.75 * s), (cx + 0.2 * s, cy - 0.3 * s),
            (cx, cy + 0.8 * s)], fill=NAVY, width=5)


def _missile(d, cx, cy, s, color=WHITE):
    """A missile flying up-right with a flame trail."""
    a = math.radians(-45)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    bx, by = cx + ux * 0.7 * s, cy + uy * 0.7 * s
    d.polygon([(cx + px * 0.18 * s, cy + py * 0.18 * s),
               (bx + px * 0.18 * s, by + py * 0.18 * s),
               (bx + ux * 0.35 * s, by + uy * 0.35 * s),
               (bx - px * 0.18 * s, by - py * 0.18 * s),
               (cx - px * 0.18 * s, cy - py * 0.18 * s)], fill=color)
    hx, hy = cx - ux * 0.25 * s, cy - uy * 0.25 * s
    d.polygon([(hx + px * 0.35 * s, hy + py * 0.35 * s),
               (hx - ux * 0.35 * s, hy - uy * 0.35 * s),
               (hx - px * 0.35 * s, hy - py * 0.35 * s)], fill=RED)
    flame(d, hx - ux * 0.55 * s, hy - uy * 0.55 * s, 0.3 * s)


def _pipe(d, cx, cy, s, color=WHITE):
    """A horizontal duct pipe with airflow lines."""
    d.rectangle([cx - 1.0 * s, cy - 0.4 * s, cx + 1.0 * s, cy + 0.4 * s],
                fill=color)
    d.rectangle([cx - 1.0 * s, cy - 0.4 * s, cx - 0.75 * s, cy + 0.4 * s],
                fill=SKY)
    d.rectangle([cx + 0.75 * s, cy - 0.4 * s, cx + 1.0 * s, cy + 0.4 * s],
                fill=SKY)
    wind_lines(d, cx + 0.1 * s, cy, 0.35 * s, 1, NAVY)


def _seed(d, cx, cy, s, color=ORANGE):
    """A seed: small oval with a sprout line."""
    d.ellipse([cx - 0.4 * s, cy - 0.25 * s, cx + 0.4 * s, cy + 0.35 * s],
              fill=color)
    d.line([(cx, cy - 0.25 * s), (cx, cy - 0.7 * s)], fill=GREEN, width=6)


def _tag(d, cx, cy, s, color=GOLD):
    """A price tag with a hole."""
    d.polygon([(cx - 0.7 * s, cy - 0.4 * s), (cx + 0.3 * s, cy - 0.4 * s),
               (cx + 0.8 * s, cy + 0.1 * s), (cx + 0.3 * s, cy + 0.6 * s),
               (cx - 0.7 * s, cy + 0.6 * s)], fill=color)
    _dot(d, cx - 0.45 * s, cy + 0.1 * s, 0.09 * s, NAVY)


# ------------------------------------------------------------------ viv-
def _w_vivid(d, cx, cy, s):
    # vivid colours: a 2x2 palette of bright swatches + a small sun
    d.rectangle([cx - 0.85 * s, cy - 0.7 * s, cx - 0.05 * s, cy + 0.1 * s],
                fill=RED)
    d.rectangle([cx + 0.05 * s, cy - 0.7 * s, cx + 0.85 * s, cy + 0.1 * s],
                fill=GOLD)
    d.rectangle([cx - 0.85 * s, cy + 0.2 * s, cx - 0.05 * s, cy + 1.0 * s],
                fill=GREEN)
    d.rectangle([cx + 0.05 * s, cy + 0.2 * s, cx + 0.85 * s, cy + 1.0 * s],
                fill=SKY)
    sun(d, cx + 0.85 * s, cy - 0.75 * s, 0.22 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, WHITE)


def _w_vital(d, cx, cy, s):
    # essential for life: a heart with a pulse line across it
    heart(d, cx, cy - 0.25 * s, 0.65 * s, RED)
    _pulse(d, cx, cy + 0.55 * s, 0.85 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_revive(d, cx, cy, s):
    # brought back to life: rain drops falling on a rising sprout
    sprout(d, cx - 0.15 * s, cy + 0.3 * s, 0.7 * s)
    drop(d, cx - 0.7 * s, cy - 0.6 * s, 0.3 * s)
    drop(d, cx + 0.55 * s, cy - 0.75 * s, 0.3 * s)
    arrow_up(d, cx + 0.85 * s, cy + 0.7 * s, cy - 0.5 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_vitamin(d, cx, cy, s):
    # vitamin: an orange (vitamin C) + a pill bottle
    d.ellipse([cx - 0.95 * s, cy - 0.5 * s, cx + 0.05 * s, cy + 0.5 * s],
              fill=ORANGE)
    d.ellipse([cx - 0.95 * s, cy - 0.5 * s, cx + 0.05 * s, cy + 0.5 * s],
              outline=GOLD, width=5)
    d.line([(cx - 0.45 * s, cy - 0.5 * s), (cx - 0.35 * s, cy - 0.85 * s)],
           fill=GREEN, width=7)
    bottle(d, cx + 0.6 * s, cy + 0.15 * s, 0.55 * s, WHITE)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_vividly(d, cx, cy, s):
    # remembered vividly: an eye looking at a bright palette
    eye(d, cx - 0.35 * s, cy - 0.35 * s, 0.55 * s)
    d.rectangle([cx + 0.25 * s, cy + 0.15 * s, cx + 0.65 * s, cy + 0.55 * s],
                fill=RED)
    d.rectangle([cx + 0.7 * s, cy + 0.15 * s, cx + 1.1 * s, cy + 0.55 * s],
                fill=GOLD)
    d.rectangle([cx + 0.25 * s, cy + 0.6 * s, cx + 0.65 * s, cy + 1.0 * s],
                fill=GREEN)
    d.rectangle([cx + 0.7 * s, cy + 0.6 * s, cx + 1.1 * s, cy + 1.0 * s],
                fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_vivacious(d, cx, cy, s):
    # lively and cheerful: a figure with raised arms + a smile + sun
    figure(d, cx, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.25 * s, 0.7 * s)
    _arms_up(d, cx, cy + 0.25 * s, 0.7 * s)
    sun(d, cx + 0.9 * s, cy - 0.7 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_revival(d, cx, cy, s):
    # a comeback: a vinyl record rising with an up arrow
    _record(d, cx - 0.2 * s, cy + 0.15 * s, 0.7 * s)
    arrow_up(d, cx + 0.85 * s, cy + 0.7 * s, cy - 0.6 * s, GOLD, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_vitality(d, cx, cy, s):
    # full of life energy: a jumping figure + a heart + sun
    figure(d, cx - 0.2 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.3 * s, 0.7 * s)
    _arms_up(d, cx - 0.2 * s, cy + 0.3 * s, 0.7 * s)
    heart(d, cx + 0.75 * s, cy - 0.5 * s, 0.35 * s, RED)
    sun(d, cx + 0.85 * s, cy + 0.55 * s, 0.22 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_vitalize(d, cx, cy, s):
    # to give life to a place: buildings + a sprout + a rising arrow
    buildings(d, cx - 0.35 * s, cy + 0.2 * s, 0.6 * s)
    sprout(d, cx + 0.6 * s, cy + 0.5 * s, 0.4 * s)
    arrow_up(d, cx + 0.85 * s, cy + 0.4 * s, cy - 0.8 * s, GREEN, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_convivial(d, cx, cy, s):
    # a cheerful shared meal: two figures at a table with cups
    fig2(d, cx, cy - 0.35 * s, 0.55 * s)
    _table(d, cx, cy + 0.45 * s, 0.7 * s)
    cup(d, cx - 0.45 * s, cy + 0.25 * s, 0.25 * s, GOLD)
    cup(d, cx + 0.45 * s, cy + 0.25 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_vividness(d, cx, cy, s):
    # sharpness of colour: a magnifier over a bright palette
    d.rectangle([cx - 0.85 * s, cy - 0.3 * s, cx - 0.05 * s, cy + 0.5 * s],
                fill=RED)
    d.rectangle([cx + 0.05 * s, cy - 0.3 * s, cx + 0.85 * s, cy + 0.5 * s],
                fill=GOLD)
    d.rectangle([cx - 0.85 * s, cy + 0.6 * s, cx - 0.05 * s, cy + 1.0 * s],
                fill=GREEN)
    d.rectangle([cx + 0.05 * s, cy + 0.6 * s, cx + 0.85 * s, cy + 1.0 * s],
                fill=SKY)
    mag(d, cx + 0.7 * s, cy - 0.65 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_vivarium(d, cx, cy, s):
    # a tank for live animals: a glass tank with water + a sprout
    _tank(d, cx, cy + 0.05 * s, 0.75 * s)
    sprout(d, cx - 0.3 * s, cy + 0.45 * s, 0.4 * s)
    _dot(d, cx + 0.4 * s, cy + 0.6 * s, 0.1 * s, ORANGE)
    _dot(d, cx + 0.6 * s, cy + 0.75 * s, 0.08 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_revitalize(d, cx, cy, s):
    # to renew a city: buildings + a gear + a rising arrow
    buildings(d, cx - 0.3 * s, cy + 0.2 * s, 0.65 * s)
    gear(d, cx + 0.7 * s, cy - 0.55 * s, 0.4 * s, GOLD)
    arrow_up(d, cx + 0.85 * s, cy + 0.5 * s, cy - 0.4 * s, GREEN, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_vitalism(d, cx, cy, s):
    # the old life-force doctrine: an old book + a sprout
    book(d, cx - 0.25 * s, cy + 0.15 * s, 0.7 * s)
    sprout(d, cx + 0.7 * s, cy - 0.5 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_vivisection(d, cx, cy, s):
    # dissection of a living animal (schematic, mild): scalpel + a
    # dotted mouse outline + a magnifier
    _mouse(d, cx - 0.25 * s, cy + 0.25 * s, 0.6 * s)
    _scalpel(d, cx + 0.65 * s, cy - 0.45 * s, 0.4 * s)
    mag(d, cx + 0.75 * s, cy + 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_vita(d, cx, cy, s):
    # a curriculum vitae: a document + a figure + a check
    doc(d, cx - 0.35 * s, cy + 0.1 * s, 0.7 * s)
    figure(d, cx + 0.65 * s, cy - 0.3 * s, 0.45 * s, SKY)
    check(d, cx + 0.7 * s, cy + 0.6 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_revivify(d, cx, cy, s):
    # to bring back to life (a nap restores her): figure + moon + bolt
    figure(d, cx - 0.3 * s, cy + 0.3 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.3 * s, 0.65 * s)
    moon(d, cx + 0.75 * s, cy - 0.6 * s, 0.3 * s)
    _bolt(d, cx + 0.7 * s, cy + 0.55 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_viviparous(d, cx, cy, s):
    # giving birth to live young: a dog + a puppy
    dog(d, cx - 0.35 * s, cy + 0.15 * s, 0.65 * s)
    dog(d, cx + 0.7 * s, cy + 0.55 * s, 0.35 * s, SKY)
    heart(d, cx + 0.7 * s, cy - 0.55 * s, 0.25 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_vitally(d, cx, cy, s):
    # to the utmost degree: a pulse line + a big rising arrow
    _pulse(d, cx - 0.1 * s, cy + 0.35 * s, 0.8 * s, GOLD)
    arrow_up(d, cx + 0.8 * s, cy + 0.7 * s, cy - 0.8 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_survivable(d, cx, cy, s):
    # able to be survived: a figure guarded by a shield + a check
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.65 * s)
    shield(d, cx + 0.6 * s, cy - 0.35 * s, 0.45 * s, SKY)
    check(d, cx + 0.7 * s, cy + 0.6 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ scrib-
def _w_inscription(d, cx, cy, s):
    # words carved in stone: a stone tablet with carved lines + chisel
    d.rectangle([cx - 0.8 * s, cy - 0.85 * s, cx + 0.8 * s, cy + 0.9 * s],
                fill=WHITE)
    d.rectangle([cx - 0.8 * s, cy - 0.85 * s, cx + 0.8 * s, cy + 0.9 * s],
                outline=GOLD, width=6)
    dots(d, cx - 0.35 * s, cy - 0.55 * s, 0.25 * s, 3, NAVY)
    dots(d, cx - 0.35 * s, cy - 0.05 * s, 0.25 * s, 3, NAVY)
    dots(d, cx - 0.35 * s, cy + 0.45 * s, 0.25 * s, 3, NAVY)
    pencil(d, cx + 0.85 * s, cy - 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_prescription(d, cx, cy, s):
    # a doctor's written order: a document + a medical cross + a bottle
    doc(d, cx - 0.35 * s, cy + 0.1 * s, 0.7 * s)
    _plus(d, cx + 0.65 * s, cy - 0.55 * s, 0.3 * s, RED, 10)
    bottle(d, cx + 0.6 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_transcript(d, cx, cy, s):
    # a written copy: two documents with an arrow between them
    doc(d, cx - 0.65 * s, cy + 0.05 * s, 0.55 * s)
    doc(d, cx + 0.65 * s, cy + 0.05 * s, 0.55 * s, SKY)
    arrow_right(d, cx - 0.1 * s, cx + 0.1 * s, cy + 0.05 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_describe(d, cx, cy, s):
    # to put into words: a figure speaking + an eye (looking closely)
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.65 * s)
    speech(d, cx + 0.6 * s, cy - 0.5 * s, 0.45 * s, WHITE)
    eye(d, cx + 0.6 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_script(d, cx, cy, s):
    # the written text of a play: a document + a speech bubble + pencil
    doc(d, cx - 0.3 * s, cy + 0.15 * s, 0.7 * s)
    _bubble(d, cx + 0.65 * s, cy - 0.55 * s, 0.4 * s, WHITE)
    pencil(d, cx + 0.7 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_subscription(d, cx, cy, s):
    # a regular order: a magazine + a calendar (it repeats)
    book(d, cx - 0.45 * s, cy + 0.05 * s, 0.65 * s, SKY)
    calendar(d, cx + 0.65 * s, cy - 0.35 * s, 0.45 * s)
    arrow_right(d, cx - 0.2 * s, cx + 0.35 * s, cy + 0.75 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_prescribe(d, cx, cy, s):
    # a doctor writing an order: a figure + a document + a bottle
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.2 * s, 0.65 * s)
    doc(d, cx + 0.5 * s, cy - 0.2 * s, 0.5 * s)
    bottle(d, cx + 0.65 * s, cy + 0.6 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_scribble(d, cx, cy, s):
    # hurried writing: a pencil + wild wavy scribble lines
    pencil(d, cx - 0.55 * s, cy - 0.35 * s, 0.5 * s)
    pts = [(cx - 0.3 * s, cy + 0.3 * s), (cx + 0.1 * s, cy + 0.6 * s),
           (cx + 0.5 * s, cy + 0.25 * s), (cx + 0.9 * s, cy + 0.6 * s)]
    d.line(pts, fill=GOLD, width=7, joint='curve')
    pts2 = [(cx - 0.3 * s, cy + 0.7 * s), (cx + 0.2 * s, cy + 0.35 * s),
            (cx + 0.7 * s, cy + 0.75 * s), (cx + 1.0 * s, cy + 0.4 * s)]
    d.line(pts2, fill=SKY, width=6, joint='curve')
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_scribe(d, cx, cy, s):
    # one who writes by hand: a figure + a pencil + a document
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.2 * s, 0.65 * s)
    pencil(d, cx + 0.45 * s, cy - 0.45 * s, 0.4 * s)
    doc(d, cx + 0.55 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_inscribe(d, cx, cy, s):
    # to carve a name on something: a cup + a pencil carving dots
    cup(d, cx - 0.3 * s, cy + 0.2 * s, 0.65 * s)
    pencil(d, cx + 0.6 * s, cy - 0.45 * s, 0.4 * s)
    dots(d, cx - 0.3 * s, cy - 0.15 * s, 0.2 * s, 3, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_description(d, cx, cy, s):
    # a written account: a document + an eye + text lines
    doc(d, cx - 0.3 * s, cy + 0.1 * s, 0.7 * s)
    eye(d, cx + 0.7 * s, cy - 0.5 * s, 0.35 * s)
    d.line([(cx - 0.6 * s, cy + 0.65 * s), (cx + 0.0 * s, cy + 0.65 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_conscript(d, cx, cy, s):
    # to enlist by name: a list document + a flag + a figure
    doc(d, cx - 0.45 * s, cy + 0.1 * s, 0.6 * s)
    flag(d, cx + 0.6 * s, cy - 0.55 * s, 0.4 * s, RED)
    figure(d, cx + 0.6 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_proscribe(d, cx, cy, s):
    # to forbid in writing: a document + a big red X
    doc(d, cx - 0.2 * s, cy + 0.05 * s, 0.7 * s)
    redx(d, cx + 0.75 * s, cy - 0.55 * s, 0.35 * s, RED, 12)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_superscribe(d, cx, cy, s):
    # to write on the outside: an envelope + a pencil above it
    envelope(d, cx - 0.1 * s, cy + 0.3 * s, 0.7 * s)
    pencil(d, cx + 0.65 * s, cy - 0.55 * s, 0.4 * s)
    dots(d, cx - 0.1 * s, cy + 0.05 * s, 0.2 * s, 3, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_circumscribe(d, cx, cy, s):
    # to draw a line around, to limit: a document inside a ring
    doc(d, cx, cy + 0.05 * s, 0.55 * s)
    ring(d, cx, cy + 0.05 * s, 0.9 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_scripture(d, cx, cy, s):
    # a sacred written text: an old book with golden rays
    book(d, cx, cy + 0.15 * s, 0.7 * s)
    for a in (200, 250, 290, 340):
        r = math.radians(a)
        d.line([(cx + 0.8 * s * math.cos(r), cy + 0.15 * s + 0.8 * s * math.sin(r)),
                (cx + 1.1 * s * math.cos(r), cy + 0.15 * s + 1.1 * s * math.sin(r))],
               fill=GOLD, width=6)
    sun(d, cx, cy - 0.75 * s, 0.2 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_descriptive(d, cx, cy, s):
    # full of description: a document + an eye + colour dots
    doc(d, cx - 0.35 * s, cy + 0.1 * s, 0.7 * s)
    eye(d, cx + 0.65 * s, cy - 0.5 * s, 0.35 * s)
    _dot(d, cx + 0.45 * s, cy + 0.55 * s, 0.1 * s, RED)
    _dot(d, cx + 0.7 * s, cy + 0.55 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.55 * s, 0.1 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_subscriber(d, cx, cy, s):
    # one who subscribes: a figure + a magazine + a check
    figure(d, cx - 0.5 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.2 * s, 0.65 * s)
    book(d, cx + 0.55 * s, cy - 0.3 * s, 0.45 * s, SKY)
    check(d, cx + 0.65 * s, cy + 0.6 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ duc-
def _w_conduct(d, cx, cy, s):
    # to lead / carry out: a conductor with a baton + a music note
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.65 * s)
    d.line([(cx + 0.1 * s, cy - 0.15 * s), (cx + 0.7 * s, cy - 0.75 * s)],
           fill=GOLD, width=8)
    music_note(d, cx + 0.85 * s, cy + 0.45 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_reduce(d, cx, cy, s):
    # to make smaller: bars shrinking + a down arrow
    _bars(d, cx - 0.2 * s, cy + 0.15 * s, 0.5 * s, (0.9, 0.6, 0.3), GOLD)
    arrow_down(d, cx + 0.85 * s, cy - 0.7 * s, cy + 0.7 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_reduction(d, cx, cy, s):
    # a cut in price: a price tag + a down arrow + a coin
    _tag(d, cx - 0.35 * s, cy + 0.05 * s, 0.65 * s)
    arrow_down(d, cx + 0.7 * s, cy - 0.5 * s, cy + 0.6 * s, RED, 9)
    coin(d, cx - 0.35 * s, cy + 0.75 * s, 0.22 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_production(d, cx, cy, s):
    # making things: a factory + a gear + a box
    _factory(d, cx - 0.2 * s, cy + 0.1 * s, 0.65 * s)
    gear(d, cx + 0.75 * s, cy - 0.55 * s, 0.35 * s, GOLD)
    box(d, cx + 0.7 * s, cy + 0.6 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_producer(d, cx, cy, s):
    # one who makes (a film): a figure + a clapperboard
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.2 * s, 0.65 * s)
    _clapper(d, cx + 0.55 * s, cy - 0.1 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_educator(d, cx, cy, s):
    # one who leads out (teaches): a figure + a book + a sprout
    figure(d, cx - 0.5 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.2 * s, 0.65 * s)
    book(d, cx + 0.55 * s, cy - 0.4 * s, 0.45 * s)
    sprout(d, cx + 0.65 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_induce(d, cx, cy, s):
    # to bring about (sleep): a bottle + a moon + an arrow to a figure
    bottle(d, cx - 0.6 * s, cy - 0.2 * s, 0.5 * s, SKY)
    moon(d, cx + 0.15 * s, cy - 0.6 * s, 0.28 * s)
    figure(d, cx + 0.65 * s, cy + 0.45 * s, 0.45 * s, WHITE)
    arrow_right(d, cx - 0.05 * s, cx + 0.35 * s, cy + 0.45 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_deduce(d, cx, cy, s):
    # to work out from clues: footprints + a magnifier + a bulb
    d.ellipse([cx - 0.9 * s, cy + 0.4 * s, cx - 0.5 * s, cy + 0.9 * s],
              fill=WHITE)
    d.ellipse([cx - 0.45 * s, cy + 0.15 * s, cx - 0.05 * s, cy + 0.65 * s],
              fill=SKY)
    mag(d, cx - 0.35 * s, cy - 0.45 * s, 0.4 * s)
    bulb(d, cx + 0.65 * s, cy - 0.35 * s, 0.4 * s)
    arrow_right(d, cx + 0.1 * s, cx + 0.4 * s, cy - 0.35 * s, GOLD, 7)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_deduction(d, cx, cy, s):
    # an amount taken off (tax): a document + a coin + a down arrow
    doc(d, cx - 0.35 * s, cy + 0.05 * s, 0.65 * s)
    coin(d, cx + 0.6 * s, cy - 0.5 * s, 0.3 * s)
    arrow_down(d, cx + 0.65 * s, cy + 0.1 * s, cy + 0.8 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_seduce(d, cx, cy, s):
    # to lead astray by charm: an apple + a reaching figure
    _apple(d, cx - 0.45 * s, cy - 0.25 * s, 0.55 * s)
    figure(d, cx + 0.55 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    d.line([(cx + 0.3 * s, cy + 0.1 * s), (cx - 0.05 * s, cy - 0.1 * s)],
           fill=WHITE, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_viaduct(d, cx, cy, s):
    # a bridge carrying a road: a bridge + a train crossing it
    bridge(d, cx, cy + 0.35 * s, 0.8 * s)
    train(d, cx, cy - 0.45 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_duct(d, cx, cy, s):
    # a tube that leads air: a pipe with airflow lines
    _pipe(d, cx, cy + 0.05 * s, 0.85 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_duke(d, cx, cy, s):
    # a leader of people, a noble: a crown + a castle + a flag
    _crown(d, cx - 0.2 * s, cy - 0.45 * s, 0.55 * s)
    house(d, cx - 0.15 * s, cy + 0.45 * s, 0.6 * s)
    flag(d, cx + 0.75 * s, cy - 0.5 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_induct(d, cx, cy, s):
    # to lead someone in (into office): an arch + a figure + an arrow
    d.arc([cx - 0.7 * s, cy - 0.8 * s, cx + 0.7 * s, cy + 0.8 * s],
          180, 360, fill=WHITE, width=10)
    d.line([(cx - 0.7 * s, cy), (cx - 0.7 * s, cy + 0.9 * s)],
           fill=WHITE, width=10)
    d.line([(cx + 0.7 * s, cy), (cx + 0.7 * s, cy + 0.9 * s)],
           fill=WHITE, width=10)
    figure(d, cx + 0.1 * s, cy + 0.45 * s, 0.45 * s, SKY)
    arrow_right(d, cx - 0.95 * s, cx - 0.35 * s, cy + 0.45 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ mit-
def _w_mission(d, cx, cy, s):
    # a task one is sent to do: an envelope + an arrow + a flag
    envelope(d, cx - 0.4 * s, cy + 0.05 * s, 0.6 * s)
    arrow_right(d, cx + 0.2 * s, cx + 0.55 * s, cy + 0.05 * s, GOLD, 8)
    flag(d, cx + 0.8 * s, cy - 0.4 * s, 0.4 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_admission(d, cx, cy, s):
    # being let in: a ticket + an arch doorway + an inward arrow
    _ticket(d, cx - 0.45 * s, cy - 0.35 * s, 0.55 * s)
    d.arc([cx - 0.15 * s, cy + 0.0 * s, cx + 1.05 * s, cy + 1.0 * s],
          180, 360, fill=WHITE, width=8)
    d.line([(cx - 0.15 * s, cy + 0.5 * s), (cx - 0.15 * s, cy + 0.95 * s)],
           fill=WHITE, width=8)
    d.line([(cx + 1.05 * s, cy + 0.5 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=WHITE, width=8)
    arrow_right(d, cx - 0.95 * s, cx - 0.45 * s, cy + 0.55 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_commit(d, cx, cy, s):
    # to pledge oneself (to do): a document + a pencil + a check
    doc(d, cx - 0.3 * s, cy + 0.1 * s, 0.7 * s)
    pencil(d, cx + 0.6 * s, cy - 0.5 * s, 0.4 * s)
    check(d, cx + 0.65 * s, cy + 0.6 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_committee(d, cx, cy, s):
    # a group entrusted with a task: three figures + a table + a doc
    fig3(d, cx, cy - 0.3 * s, 0.55 * s)
    _table(d, cx, cy + 0.5 * s, 0.7 * s)
    doc(d, cx, cy + 0.45 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_emit(d, cx, cy, s):
    # to send out (exhaust): a car + clouds + an outward arrow
    car(d, cx - 0.3 * s, cy + 0.25 * s, 0.65 * s)
    cloud(d, cx + 0.65 * s, cy - 0.45 * s, 0.4 * s, SKY)
    cloud(d, cx + 0.85 * s, cy + 0.4 * s, 0.3 * s, SKY)
    arrow_right(d, cx + 0.1 * s, cx + 0.5 * s, cy - 0.45 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_emission(d, cx, cy, s):
    # what is sent out: a factory chimney + rising clouds
    _factory(d, cx - 0.25 * s, cy + 0.35 * s, 0.65 * s)
    cloud(d, cx + 0.6 * s, cy - 0.55 * s, 0.4 * s, SKY)
    cloud(d, cx + 0.8 * s, cy - 0.85 * s, 0.25 * s, SKY)
    arrow_up(d, cx + 0.6 * s, cy + 0.0 * s, cy - 0.9 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_permission(d, cx, cy, s):
    # being allowed through: a document + a green check + a key
    doc(d, cx - 0.35 * s, cy + 0.1 * s, 0.7 * s)
    check(d, cx + 0.6 * s, cy - 0.45 * s, 0.4 * s, GREEN)
    key(d, cx + 0.65 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_missile(d, cx, cy, s):
    # a thing sent far away: a missile flying up-right
    _missile(d, cx - 0.15 * s, cy + 0.15 * s, 0.8 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_missionary(d, cx, cy, s):
    # one sent abroad with a mission: a figure + a book + a globe
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.65 * s)
    book(d, cx + 0.5 * s, cy - 0.35 * s, 0.45 * s)
    globe(d, cx + 0.65 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_transmission(d, cx, cy, s):
    # sending across (a broadcast): a radio tower + waves
    _tower(d, cx - 0.3 * s, cy + 0.15 * s, 0.7 * s)
    waves(d, cx + 0.65 * s, cy - 0.5 * s, 0.35 * s, SKY, 3, 5)
    waves(d, cx + 0.65 * s, cy + 0.55 * s, 0.35 * s, GOLD, 3, 5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_remit(d, cx, cy, s):
    # to send money: a coin + an envelope + an arrow
    coin(d, cx - 0.55 * s, cy - 0.35 * s, 0.4 * s)
    envelope(d, cx + 0.3 * s, cy + 0.3 * s, 0.6 * s)
    arrow_right(d, cx - 0.15 * s, cx + 0.15 * s, cy - 0.35 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_compromise(d, cx, cy, s):
    # both sides giving a little: two figures + a balance scale
    fig2(d, cx, cy - 0.35 * s, 0.5 * s)
    scale(d, cx, cy + 0.5 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_message(d, cx, cy, s):
    # a thing sent to someone: an envelope + a speech bubble
    envelope(d, cx - 0.35 * s, cy + 0.2 * s, 0.65 * s)
    _bubble(d, cx + 0.65 * s, cy - 0.5 * s, 0.45 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_messenger(d, cx, cy, s):
    # one who carries messages: a figure + an envelope + speed lines
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.65 * s)
    envelope(d, cx + 0.6 * s, cy - 0.4 * s, 0.45 * s, SKY)
    wind_lines(d, cx + 0.65 * s, cy + 0.55 * s, 0.3 * s, 1, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ flu-
def _w_fluent(d, cx, cy, s):
    # words flowing smoothly: a speech bubble + flowing wave lines
    _bubble(d, cx - 0.2 * s, cy - 0.45 * s, 0.6 * s, WHITE)
    waves(d, cx - 0.2 * s, cy - 0.45 * s, 0.3 * s, SKY, 3, 5)
    waves(d, cx, cy + 0.55 * s, 0.7 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_influence(d, cx, cy, s):
    # a flow reaching into someone: waves flowing into a figure
    waves(d, cx - 0.6 * s, cy - 0.2 * s, 0.5 * s)
    figure(d, cx + 0.55 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    arrow_right(d, cx - 0.15 * s, cx + 0.25 * s, cy - 0.2 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_fluid(d, cx, cy, s):
    # a flowing substance: a bottle pouring + drops + waves
    bottle(d, cx - 0.45 * s, cy - 0.35 * s, 0.55 * s, SKY)
    drop(d, cx + 0.35 * s, cy - 0.1 * s, 0.3 * s)
    drop(d, cx + 0.7 * s, cy + 0.25 * s, 0.25 * s)
    waves(d, cx + 0.2 * s, cy + 0.7 * s, 0.6 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_fluently(d, cx, cy, s):
    # in a flowing way: a speech bubble + waves + a forward arrow
    _bubble(d, cx - 0.25 * s, cy - 0.5 * s, 0.55 * s, WHITE)
    waves(d, cx - 0.25 * s, cy - 0.5 * s, 0.28 * s, SKY, 3, 5)
    arrow_right(d, cx - 0.6 * s, cx + 0.9 * s, cy + 0.55 * s, GOLD, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_influential(d, cx, cy, s):
    # having a spreading effect: a figure + a megaphone + ripples
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.2 * s, 0.65 * s)
    megaphone(d, cx + 0.35 * s, cy - 0.4 * s, 0.4 * s)
    waves(d, cx + 0.7 * s, cy + 0.55 * s, 0.3 * s, GOLD, 3, 5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_flux(d, cx, cy, s):
    # constant flowing change: waves + a two-way arrow above them
    waves(d, cx, cy + 0.45 * s, 0.7 * s)
    arrow_both(d, cx - 1.0 * s, cx + 1.0 * s, cy - 0.55 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_influx(d, cx, cy, s):
    # a flow coming in: waves + arrows pointing into a box
    waves(d, cx - 0.5 * s, cy - 0.3 * s, 0.5 * s)
    box(d, cx + 0.6 * s, cy + 0.2 * s, 0.55 * s)
    arrow_right(d, cx - 0.05 * s, cx + 0.3 * s, cy - 0.3 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_reflux(d, cx, cy, s):
    # a flow going back: waves + a U-turn arrow
    waves(d, cx, cy + 0.5 * s, 0.7 * s)
    d.arc([cx - 0.9 * s, cy - 1.0 * s, cx + 0.9 * s, cy + 0.1 * s],
          start=180, end=360, fill=GOLD, width=8)
    d.polygon([(cx - 0.9 * s, cy - 0.45 * s), (cx - 0.9 * s, cy + 0.05 * s),
               (cx - 1.25 * s, cy - 0.2 * s)], fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_affluent(d, cx, cy, s):
    # wealth flowing in: a house + coins falling into it
    house(d, cx - 0.2 * s, cy + 0.25 * s, 0.7 * s)
    coin(d, cx + 0.6 * s, cy - 0.65 * s, 0.3 * s)
    coin(d, cx + 0.85 * s, cy - 0.2 * s, 0.25 * s)
    arrow_down(d, cx + 0.7 * s, cy - 0.35 * s, cy + 0.1 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_affluence(d, cx, cy, s):
    # the state of wealth: a pile of coins + a house + a sun
    coin(d, cx - 0.4 * s, cy + 0.45 * s, 0.35 * s)
    coin(d, cx + 0.05 * s, cy + 0.6 * s, 0.35 * s)
    coin(d, cx - 0.15 * s, cy + 0.1 * s, 0.3 * s)
    house(d, cx + 0.65 * s, cy - 0.35 * s, 0.5 * s)
    sun(d, cx + 0.85 * s, cy - 0.8 * s, 0.2 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_effluent(d, cx, cy, s):
    # water flowing out: a factory + a pipe + waves flowing out
    _factory(d, cx - 0.35 * s, cy - 0.15 * s, 0.6 * s)
    _pipe(d, cx + 0.15 * s, cy + 0.65 * s, 0.6 * s, SKY)
    waves(d, cx + 0.75 * s, cy + 0.65 * s, 0.25 * s, SKY, 3, 5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_confluence(d, cx, cy, s):
    # two flows joining: two wave lines merging into one
    waves(d, cx - 0.55 * s, cy - 0.5 * s, 0.4 * s)
    waves(d, cx + 0.55 * s, cy - 0.5 * s, 0.4 * s)
    waves(d, cx, cy + 0.55 * s, 0.6 * s)
    d.line([(cx - 0.55 * s, cy - 0.1 * s), (cx, cy + 0.3 * s)], fill=SKY,
           width=7)
    d.line([(cx + 0.55 * s, cy - 0.1 * s), (cx, cy + 0.3 * s)], fill=SKY,
           width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_fluctuate(d, cx, cy, s):
    # to rise and fall like waves: a zigzag line + up/down arrows
    _zigzag(d, cx, cy + 0.1 * s, 0.9 * s, GOLD, 8)
    arrow_up(d, cx - 0.75 * s, cy + 0.7 * s, cy - 0.5 * s, GREEN, 7)
    arrow_down(d, cx + 0.75 * s, cy - 0.5 * s, cy + 0.7 * s, RED, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_fluctuation(d, cx, cy, s):
    # a rise and fall: bars of uneven height + a zigzag above
    _bars(d, cx, cy + 0.35 * s, 0.5 * s, (0.5, 1.0, 0.6), SKY)
    _zigzag(d, cx, cy - 0.5 * s, 0.7 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_superfluous(d, cx, cy, s):
    # more than needed, overflowing: a cup spilling waves
    cup(d, cx - 0.2 * s, cy - 0.1 * s, 0.6 * s)
    waves(d, cx + 0.5 * s, cy + 0.55 * s, 0.45 * s, SKY, 3, 5)
    drop(d, cx + 0.75 * s, cy - 0.5 * s, 0.25 * s)
    d.line([(cx - 0.7 * s, cy + 0.35 * s), (cx - 0.2 * s, cy + 0.6 * s)],
           fill=SKY, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_fluidity(d, cx, cy, s):
    # the quality of flowing smoothly: a smooth S-curve + a drop
    pts = []
    for k in range(25):
        t = k / 24
        x = cx + (t - 0.5) * 2.0 * s
        y = cy + 0.1 * s * math.sin(t * math.pi * 2) * 3
        pts.append((x, y))
    d.line(pts, fill=SKY, width=9, joint='curve')
    drop(d, cx + 0.75 * s, cy - 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_flume(d, cx, cy, s):
    # a channel for flowing water: a trough + a log + waves
    _trough(d, cx, cy + 0.2 * s, 0.8 * s)
    d.ellipse([cx - 0.5 * s, cy - 0.45 * s, cx + 0.5 * s, cy - 0.05 * s],
              fill=ORANGE)
    d.ellipse([cx - 0.5 * s, cy - 0.45 * s, cx + 0.5 * s, cy - 0.05 * s],
              outline=GOLD, width=5)
    waves(d, cx, cy + 0.75 * s, 0.5 * s, SKY, 3, 5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_fluoride(d, cx, cy, s):
    # the compound in toothpaste: a tooth + a tube
    _tooth(d, cx - 0.35 * s, cy - 0.1 * s, 0.6 * s)
    d.rectangle([cx + 0.35 * s, cy - 0.6 * s, cx + 0.95 * s, cy + 0.7 * s],
                fill=SKY)
    d.rectangle([cx + 0.35 * s, cy - 0.6 * s, cx + 0.95 * s, cy - 0.3 * s],
                fill=WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_fluorescent(d, cx, cy, s):
    # glowing like a fluorite lamp: a long tube + rays + a bulb
    d.rectangle([cx - 0.9 * s, cy - 0.35 * s, cx + 0.9 * s, cy + 0.05 * s],
                fill=WHITE)
    d.rectangle([cx - 0.9 * s, cy - 0.35 * s, cx + 0.9 * s, cy + 0.05 * s],
                outline=GOLD, width=6)
    for a in (200, 250, 290, 340):
        r = math.radians(a)
        d.line([(cx + 0.9 * s * math.cos(r), cy - 0.15 * s + 0.5 * s * math.sin(r)),
                (cx + 1.2 * s * math.cos(r), cy - 0.15 * s + 0.7 * s * math.sin(r))],
               fill=GOLD, width=6)
    bulb(d, cx - 0.6 * s, cy + 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_mellifluous(d, cx, cy, s):
    # sweet and smooth like honey: a honey pot + a music note + waves
    d.ellipse([cx - 0.6 * s, cy - 0.1 * s, cx + 0.6 * s, cy + 0.8 * s],
              fill=ORANGE)
    d.ellipse([cx - 0.6 * s, cy - 0.1 * s, cx + 0.6 * s, cy + 0.8 * s],
              outline=GOLD, width=6)
    d.rectangle([cx - 0.35 * s, cy - 0.45 * s, cx + 0.35 * s, cy - 0.1 * s],
                fill=GOLD)
    music_note(d, cx + 0.8 * s, cy - 0.55 * s, 0.35 * s, GOLD)
    waves(d, cx - 0.5 * s, cy + 0.95 * s, 0.35 * s, SKY, 3, 5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_uninfluenced(d, cx, cy, s):
    # untouched by any flow: a figure behind a shield, waves stopped
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.65 * s)
    shield(d, cx + 0.55 * s, cy - 0.3 * s, 0.5 * s, SKY)
    waves(d, cx + 0.65 * s, cy + 0.65 * s, 0.3 * s, SKY, 2, 5)
    redx(d, cx + 0.85 * s, cy + 0.65 * s, 0.22 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ gen-
def _w_generate(d, cx, cy, s):
    # to produce (electricity): a wind turbine + a bolt
    _turbine(d, cx - 0.3 * s, cy - 0.1 * s, 0.7 * s)
    _bolt(d, cx + 0.75 * s, cy - 0.45 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_gene(d, cx, cy, s):
    # the unit of heredity: a DNA double helix
    _helix(d, cx, cy + 0.05 * s, 0.85 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_generation(d, cx, cy, s):
    # people born at one time: three figures, large to small
    figure(d, cx - 0.65 * s, cy + 0.15 * s, 0.7 * s, WHITE)
    figure(d, cx + 0.05 * s, cy + 0.25 * s, 0.55 * s, SKY)
    figure(d, cx + 0.65 * s, cy + 0.4 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_generator(d, cx, cy, s):
    # a machine that produces power: a box + a bolt + a gear
    box(d, cx - 0.2 * s, cy + 0.15 * s, 0.7 * s)
    _bolt(d, cx - 0.2 * s, cy + 0.15 * s, 0.4 * s, GOLD)
    gear(d, cx + 0.75 * s, cy - 0.55 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_genetic(d, cx, cy, s):
    # relating to genes: a DNA helix + a magnifier
    _helix(d, cx - 0.25 * s, cy + 0.1 * s, 0.7 * s)
    mag(d, cx + 0.75 * s, cy - 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_genuine(d, cx, cy, s):
    # the real thing: a cut gem + a green check
    _diamond(d, cx - 0.2 * s, cy + 0.05 * s, 0.7 * s)
    check(d, cx + 0.8 * s, cy + 0.6 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_genius(d, cx, cy, s):
    # born talent: a figure + a bright bulb + rays
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.3 * s, 0.65 * s)
    bulb(d, cx + 0.6 * s, cy - 0.45 * s, 0.45 * s)
    for a in (20, 70, 110, 160):
        r = math.radians(a)
        d.line([(cx + 0.6 * s + 0.5 * s * math.cos(r),
                 cy - 0.45 * s + 0.5 * s * math.sin(r)),
                (cx + 0.6 * s + 0.75 * s * math.cos(r),
                 cy - 0.45 * s + 0.75 * s * math.sin(r))],
               fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_gender(d, cx, cy, s):
    # the category asked on a form: a clipboard + two figures
    clipboard(d, cx - 0.45 * s, cy - 0.1 * s, 0.6 * s)
    fig2(d, cx + 0.6 * s, cy + 0.45 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_genre(d, cx, cy, s):
    # a kind (of music / books): a shelf of coloured books + a note
    d.rectangle([cx - 0.9 * s, cy - 0.6 * s, cx - 0.5 * s, cy + 0.3 * s],
                fill=RED)
    d.rectangle([cx - 0.45 * s, cy - 0.6 * s, cx - 0.05 * s, cy + 0.3 * s],
                fill=GOLD)
    d.rectangle([cx + 0.0 * s, cy - 0.6 * s, cx + 0.4 * s, cy + 0.3 * s],
                fill=GREEN)
    d.rectangle([cx + 0.45 * s, cy - 0.6 * s, cx + 0.85 * s, cy + 0.3 * s],
                fill=SKY)
    d.line([(cx - 0.9 * s, cy + 0.3 * s), (cx + 0.9 * s, cy + 0.3 * s)],
           fill=WHITE, width=7)
    music_note(d, cx + 0.6 * s, cy - 0.7 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_general(d, cx, cy, s):
    # applying to all: a globe + a crowd
    globe(d, cx - 0.3 * s, cy - 0.3 * s, 0.55 * s)
    fig3(d, cx + 0.15 * s, cy + 0.55 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_generally(d, cx, cy, s):
    # usually, as a rule: a clock + a figure + a check
    clock(d, cx - 0.45 * s, cy - 0.35 * s, 0.45 * s)
    figure(d, cx + 0.5 * s, cy + 0.3 * s, 0.55 * s, WHITE)
    _smile(d, cx + 0.5 * s, cy + 0.3 * s, 0.55 * s)
    check(d, cx + 0.85 * s, cy - 0.6 * s, 0.25 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_generic(d, cx, cy, s):
    # a plain no-name product: a bottle with a blank label + a check
    bottle(d, cx - 0.25 * s, cy + 0.05 * s, 0.7 * s, WHITE)
    d.rectangle([cx - 0.6 * s, cy - 0.15 * s, cx + 0.1 * s, cy + 0.35 * s],
                fill=WHITE)
    d.rectangle([cx - 0.6 * s, cy - 0.15 * s, cx + 0.1 * s, cy + 0.35 * s],
                outline=NAVY, width=5)
    check(d, cx + 0.75 * s, cy + 0.6 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_generosity(d, cx, cy, s):
    # giving freely: one figure handing a coin to another + a heart
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.2 * s, 0.6 * s)
    figure(d, cx + 0.55 * s, cy + 0.2 * s, 0.6 * s, SKY)
    coin(d, cx, cy - 0.35 * s, 0.28 * s)
    heart(d, cx, cy - 0.85 * s, 0.22 * s, RED)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_genesis(d, cx, cy, s):
    # the beginning, the origin: a seed + a sprout + a rising sun
    _seed(d, cx - 0.2 * s, cy + 0.5 * s, 0.5 * s)
    sprout(d, cx - 0.2 * s, cy - 0.15 * s, 0.45 * s)
    sun(d, cx + 0.75 * s, cy - 0.6 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_gentle(d, cx, cy, s):
    # kind and soft: a figure + a puppy + a heart
    figure(d, cx - 0.45 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.2 * s, 0.6 * s)
    dog(d, cx + 0.55 * s, cy + 0.45 * s, 0.4 * s, SKY)
    heart(d, cx + 0.55 * s, cy - 0.55 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_gentleman(d, cx, cy, s):
    # a well-bred man: a figure in a top hat + a bow tie
    _tophat(d, cx, cy - 0.52 * s, 0.45 * s)
    figure(d, cx, cy + 0.3 * s, 0.65 * s, WHITE)
    _smile(d, cx, cy + 0.3 * s, 0.65 * s)
    d.polygon([(cx - 0.18 * s, cy + 0.15 * s), (cx + 0.18 * s, cy + 0.15 * s),
               (cx, cy + 0.35 * s)], fill=RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_oxygen(d, cx, cy, s):
    # the gas that makes acids (O2): two linked sky circles + a "2"
    d.ellipse([cx - 0.9 * s, cy - 0.5 * s, cx + 0.1 * s, cy + 0.5 * s],
              fill=SKY)
    d.ellipse([cx - 0.1 * s, cy - 0.5 * s, cx + 0.9 * s, cy + 0.5 * s],
              fill=SKY)
    d.ellipse([cx - 0.9 * s, cy - 0.5 * s, cx + 0.1 * s, cy + 0.5 * s],
              outline=WHITE, width=5)
    d.ellipse([cx - 0.1 * s, cy - 0.5 * s, cx + 0.9 * s, cy + 0.5 * s],
              outline=WHITE, width=5)
    txt(d, cx + 0.75 * s, cy + 0.75 * s, '2', 60, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_regenerate(d, cx, cy, s):
    # to grow back again: a sprout + a circular return arrow
    sprout(d, cx, cy + 0.15 * s, 0.65 * s)
    d.arc([cx - 0.9 * s, cy - 1.0 * s, cx + 0.9 * s, cy + 0.4 * s],
          start=200, end=80, fill=GOLD, width=8)
    d.polygon([(cx + 0.9 * s, cy - 0.55 * s), (cx + 0.55 * s, cy - 0.3 * s),
               (cx + 0.95 * s, cy - 0.15 * s)], fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_degenerate(d, cx, cy, s):
    # to fall away from the original: steps down + a red X
    stairs_down(d, cx - 0.7 * s, cy - 0.7 * s, 0.35 * s, 0.3 * s, 3, WHITE)
    redx(d, cx + 0.55 * s, cy + 0.35 * s, 0.4 * s, RED, 12)
    arrow_down(d, cx + 0.85 * s, cy - 0.7 * s, cy + 0.0 * s, RED, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_indigenous(d, cx, cy, s):
    # born in that land: an island + a tree + a gold pin
    d.ellipse([cx - 1.0 * s, cy + 0.25 * s, cx + 1.0 * s, cy + 0.9 * s],
              fill=GREEN)
    tree(d, cx - 0.25 * s, cy - 0.15 * s, 0.5 * s)
    _dot(d, cx + 0.55 * s, cy - 0.45 * s, 0.16 * s, RED)
    d.line([(cx + 0.55 * s, cy - 0.45 * s), (cx + 0.55 * s, cy - 0.85 * s)],
           fill=GOLD, width=7)
    sprout(d, cx - 0.75 * s, cy + 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_viv(d, cx, cy, s):
    """viv- thumbnail: a sprout under a sun."""
    sprout(d, cx, cy + 0.15 * s, 0.7 * s)
    sun(d, cx + 0.75 * s, cy - 0.65 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_scrib(d, cx, cy, s):
    """scrib- thumbnail: a pencil + a document."""
    doc(d, cx - 0.25 * s, cy + 0.15 * s, 0.7 * s)
    pencil(d, cx + 0.65 * s, cy - 0.5 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_duc(d, cx, cy, s):
    """duc- thumbnail: a road + a forward arrow + a flag."""
    road_h(d, cx, cy + 0.3 * s, 0.7 * s)
    arrow_right(d, cx - 0.8 * s, cx + 0.8 * s, cy + 0.3 * s, GOLD, 9)
    flag(d, cx + 0.7 * s, cy - 0.55 * s, 0.4 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_mit(d, cx, cy, s):
    """mit- thumbnail: an envelope sent on its way."""
    envelope(d, cx - 0.2 * s, cy + 0.05 * s, 0.7 * s)
    arrow_right(d, cx + 0.45 * s, cx + 0.95 * s, cy + 0.05 * s, GOLD, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_flu(d, cx, cy, s):
    """flu- thumbnail: flowing waves + a forward arrow."""
    waves(d, cx, cy + 0.35 * s, 0.8 * s)
    arrow_right(d, cx - 0.8 * s, cx + 0.8 * s, cy - 0.55 * s, GOLD, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_gen(d, cx, cy, s):
    """gen- thumbnail: a DNA helix + a sprout."""
    _helix(d, cx - 0.2 * s, cy - 0.1 * s, 0.6 * s)
    sprout(d, cx + 0.7 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ registry
PICTOS = {
    'vivid': _w_vivid, 'vital': _w_vital, 'revive': _w_revive,
    'vitamin': _w_vitamin, 'vividly': _w_vividly,
    'vivacious': _w_vivacious, 'revival': _w_revival,
    'vitality': _w_vitality, 'vitalize': _w_vitalize,
    'convivial': _w_convivial, 'vividness': _w_vividness,
    'vivarium': _w_vivarium, 'revitalize': _w_revitalize,
    'vitalism': _w_vitalism, 'vivisection': _w_vivisection,
    'vita': _w_vita, 'revivify': _w_revivify,
    'viviparous': _w_viviparous, 'vitally': _w_vitally,
    'survivable': _w_survivable,
    'inscription': _w_inscription, 'prescription': _w_prescription,
    'transcript': _w_transcript, 'describe': _w_describe,
    'script': _w_script, 'subscription': _w_subscription,
    'prescribe': _w_prescribe, 'scribble': _w_scribble,
    'scribe': _w_scribe, 'inscribe': _w_inscribe,
    'description': _w_description, 'conscript': _w_conscript,
    'proscribe': _w_proscribe, 'superscribe': _w_superscribe,
    'circumscribe': _w_circumscribe, 'scripture': _w_scripture,
    'descriptive': _w_descriptive, 'subscriber': _w_subscriber,
    'conduct': _w_conduct, 'reduce': _w_reduce,
    'reduction': _w_reduction, 'production': _w_production,
    'producer': _w_producer, 'educator': _w_educator,
    'induce': _w_induce, 'deduce': _w_deduce,
    'deduction': _w_deduction, 'seduce': _w_seduce,
    'viaduct': _w_viaduct, 'duct': _w_duct, 'duke': _w_duke,
    'induct': _w_induct,
    'mission': _w_mission, 'admission': _w_admission,
    'commit': _w_commit, 'committee': _w_committee,
    'emit': _w_emit, 'emission': _w_emission,
    'permission': _w_permission, 'missile': _w_missile,
    'missionary': _w_missionary, 'transmission': _w_transmission,
    'remit': _w_remit, 'compromise': _w_compromise,
    'message': _w_message, 'messenger': _w_messenger,
    'fluent': _w_fluent, 'influence': _w_influence,
    'fluid': _w_fluid, 'fluently': _w_fluently,
    'influential': _w_influential, 'flux': _w_flux,
    'influx': _w_influx, 'reflux': _w_reflux,
    'affluent': _w_affluent, 'affluence': _w_affluence,
    'effluent': _w_effluent, 'confluence': _w_confluence,
    'fluctuate': _w_fluctuate, 'fluctuation': _w_fluctuation,
    'superfluous': _w_superfluous, 'fluidity': _w_fluidity,
    'flume': _w_flume, 'fluoride': _w_fluoride,
    'fluorescent': _w_fluorescent, 'mellifluous': _w_mellifluous,
    'uninfluenced': _w_uninfluenced,
    'generate': _w_generate, 'gene': _w_gene,
    'generation': _w_generation, 'generator': _w_generator,
    'genetic': _w_genetic, 'genuine': _w_genuine,
    'genius': _w_genius, 'gender': _w_gender,
    'genre': _w_genre, 'general': _w_general,
    'generally': _w_generally, 'generic': _w_generic,
    'generosity': _w_generosity, 'genesis': _w_genesis,
    'gentle': _w_gentle, 'gentleman': _w_gentleman,
    'oxygen': _w_oxygen, 'regenerate': _w_regenerate,
    'degenerate': _w_degenerate, 'indigenous': _w_indigenous,
    'prefix-viv': _p_prefix_viv, 'prefix-scrib': _p_prefix_scrib,
    'prefix-duc': _p_prefix_duc, 'prefix-mit': _p_prefix_mit,
    'prefix-flu': _p_prefix_flu, 'prefix-gen': _p_prefix_gen,
}
