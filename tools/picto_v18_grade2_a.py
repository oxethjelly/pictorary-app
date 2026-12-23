#!/usr/bin/env python3
"""Pictograms for Pictorary v1.8.0 — Batch 4 prefixes in-, dia-, epi-,
para-, meta-, ana-, apo- (Group 4A: 96 words + 7 thumbnails).

Style: same flat pictogram style as picto_v16_ab_ad_bene_contra
(navy + gold/white/sky/red/green/orange, faceless, no busy
background). Reuses picto_v12's helpers and the video module's
primitives (P.*). Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
the star() helper is not imported; small gold dots / plus marks are
used as accents instead.

Meanings follow tools/batch4-run1-clean.json (in- 23, dia- 22,
epi- 11, para- 13, meta- 12, ana- 8, apo- 7 words) with
tools/batch4-run1-decisions.md applied:
- DROPS respected (not drawn): apologize (already in data.json),
  epic, diurnal, anemia, anesthesia, anarchy, apathy (not the
  prefix's words).
- FIXES applied: diapason = 「基準音」 (not 「音階」); parts
  completed so they build the word (see decisions doc).
- KEPT (surface splits kept as etymology display): parallel
  (para-+allel, one a merged), diocesan (dia-+oik, from dioikesis),
  episode (epi-+sode, true form epi-+eis-+hodos), diatribe
  (dia-+tribe「こする」, dia- = "thoroughly"), diapason
  (dia-+pason「すべて」), dioptic / diuretic (dia- before vowels is
  di-), apostle (apo-+stle, linking -o- omitted).
- Note-driven pictures: words marked 「絵にしにくい」 in the clean
  JSON are drawn as symbolic core-meaning pictures (see comments).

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


def _ring_dot(d, cx, cy, r, color=GOLD, w=6):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=w)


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


def _tuning_fork(d, cx, cy, s, color=GOLD):
    """Tuning fork: U shape with a stem."""
    d.arc([cx - 0.45 * s, cy - 0.6 * s, cx + 0.45 * s, cy + 0.3 * s],
          0, 180, fill=color, width=9)
    d.line([(cx - 0.45 * s, cy - 0.6 * s), (cx - 0.45 * s, cy - 0.95 * s)],
           fill=color, width=9)
    d.line([(cx + 0.45 * s, cy - 0.6 * s), (cx + 0.45 * s, cy - 0.95 * s)],
           fill=color, width=9)
    d.line([(cx, cy + 0.3 * s), (cx, cy + 0.95 * s)], fill=color, width=9)


def _butterfly(d, cx, cy, s, c1=SKY, c2=GOLD):
    """Flat butterfly: two wing pairs + body."""
    d.ellipse([cx - 0.85 * s, cy - 0.7 * s, cx - 0.05 * s, cy + 0.05 * s],
              fill=c1)
    d.ellipse([cx + 0.05 * s, cy - 0.7 * s, cx + 0.85 * s, cy + 0.05 * s],
              fill=c1)
    d.ellipse([cx - 0.6 * s, cy + 0.05 * s, cx - 0.05 * s, cy + 0.55 * s],
              fill=c2)
    d.ellipse([cx + 0.05 * s, cy + 0.05 * s, cx + 0.6 * s, cy + 0.55 * s],
              fill=c2)
    d.line([(cx, cy - 0.6 * s), (cx, cy + 0.6 * s)], fill=NAVY, width=7)


def _gravestone(d, cx, cy, s, color=WHITE):
    """Rounded-top gravestone with two inscription lines."""
    d.pieslice([cx - 0.7 * s, cy - 0.9 * s, cx + 0.7 * s, cy + 0.5 * s],
               180, 360, fill=color)
    d.rectangle([cx - 0.7 * s, cy - 0.2 * s, cx + 0.7 * s, cy + 0.9 * s],
                fill=color)
    for dy in (0.15, 0.45):
        d.line([(cx - 0.4 * s, cy + dy * s), (cx + 0.4 * s, cy + dy * s)],
               fill=NAVY, width=5)


def _ghost(d, cx, cy, s, color=WHITE):
    """Floating sheet ghost (no face): rounded top, wavy hem."""
    d.pieslice([cx - 0.7 * s, cy - 0.9 * s, cx + 0.7 * s, cy + 0.5 * s],
               180, 360, fill=color)
    d.polygon([(cx - 0.7 * s, cy - 0.2 * s), (cx + 0.7 * s, cy - 0.2 * s),
               (cx + 0.7 * s, cy + 0.7 * s), (cx + 0.35 * s, cy + 0.45 * s),
               (cx, cy + 0.7 * s), (cx - 0.35 * s, cy + 0.45 * s),
               (cx - 0.7 * s, cy + 0.7 * s)], fill=color)


def _ladder(d, cx, cy, s, tilt=0.25, color=WHITE):
    """Ladder leaning: two rails + rungs, tilted by `tilt` (radians)."""
    import math as _m
    c, sn = _m.cos(tilt), _m.sin(tilt)

    def _rot(x, y):
        return (cx + x * c - y * sn, cy + x * sn + y * c)
    for dx in (-0.35, 0.35):
        p0, p1 = _rot(dx * s, -0.9 * s), _rot(dx * s, 0.9 * s)
        d.line([p0, p1], fill=color, width=7)
    for dy in (-0.6, -0.2, 0.2, 0.6):
        p0, p1 = _rot(-0.35 * s, dy * s), _rot(0.35 * s, dy * s)
        d.line([p0, p1], fill=color, width=6)


def _piano(d, cx, cy, s):
    """Five white keys + three black keys."""
    for i in range(5):
        x0 = cx - 1.0 * s + i * 0.4 * s
        d.rectangle([x0, cy - 0.5 * s, x0 + 0.4 * s, cy + 0.5 * s],
                    outline=WHITE, width=5)
    for i in (0, 1, 3):
        x0 = cx - 1.0 * s + (i + 0.75) * 0.4 * s
        d.rectangle([x0, cy - 0.5 * s, x0 + 0.25 * s, cy + 0.05 * s],
                    fill=WHITE)

# ------------------------------------------------------------------ in- video
def _w_impossible(d, cx, cy, s):
    # a peak too steep to climb: mountain + red X
    d.polygon([(cx - 1.0 * s, cy + 0.85 * s), (cx, cy - 0.9 * s),
               (cx + 1.0 * s, cy + 0.85 * s)], fill=WHITE)
    d.polygon([(cx - 0.28 * s, cy - 0.35 * s), (cx, cy - 0.9 * s),
               (cx + 0.28 * s, cy - 0.35 * s)], fill=SKY)
    redx(d, cx + 0.55 * s, cy - 0.55 * s, 0.45 * s, RED, 11)
    figure(d, cx - 0.75 * s, cy + 0.5 * s, 0.45 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_invisible(d, cx, cy, s):
    # the eye sees nothing: a figure drawn in outline only
    eye(d, cx - 0.35 * s, cy - 0.55 * s, 0.6 * s, WHITE)
    d.ellipse([cx + 0.45 * s - 0.2 * s, cy + 0.15 * s - 0.22 * s,
               cx + 0.45 * s + 0.2 * s, cy + 0.15 * s + 0.22 * s],
              outline=SKY, width=6)
    d.rounded_rectangle([cx + 0.45 * s - 0.26 * s, cy + 0.42 * s,
                         cx + 0.45 * s + 0.26 * s, cy + 0.95 * s],
                        radius=int(0.13 * s), outline=SKY, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_irregular(d, cx, cy, s):
    # one shape breaks the pattern: squares in a row, one circle off
    for dx in (-0.8, -0.1):
        d.rectangle([cx + (dx - 0.28) * s, cy - 0.28 * s,
                     cx + (dx + 0.28) * s, cy + 0.28 * s], fill=WHITE)
    d.ellipse([cx + 0.35 * s, cy - 0.55 * s, cx + 0.95 * s, cy + 0.05 * s],
              fill=RED)
    d.line([(cx - 1.05 * s, cy + 0.75 * s), (cx + 1.05 * s, cy + 0.75 * s)],
           fill=GOLD, width=6)
    _dot(d, cx + 0.65 * s, cy - 0.75 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ in- added
def _w_illegal(d, cx, cy, s):
    # against the law: sign board crossed out, figure turned away
    sign_board(d, cx - 0.25 * s, cy - 0.1 * s, 0.8 * s)
    redx(d, cx - 0.25 * s, cy - 0.1 * s, 0.55 * s, RED, 12)
    figure(d, cx + 0.8 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    _frown(d, cx + 0.8 * s, cy + 0.35 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_illiterate(d, cx, cy, s):
    # cannot read: open book with blank pages, crossed out
    book(d, cx - 0.2 * s, cy - 0.15 * s, 0.85 * s)
    redx(d, cx + 0.75 * s, cy - 0.55 * s, 0.35 * s, RED, 10)
    figure(d, cx + 0.7 * s, cy + 0.6 * s, 0.5 * s, WHITE)
    _frown(d, cx + 0.7 * s, cy + 0.6 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_illogical(d, cx, cy, s):
    # pieces that do not fit: two puzzle blocks that cannot join
    d.rounded_rectangle([cx - 1.0 * s, cy - 0.6 * s, cx - 0.1 * s,
                         cy + 0.3 * s], radius=int(0.12 * s), fill=WHITE)
    d.rounded_rectangle([cx + 0.1 * s, cy - 0.1 * s, cx + 1.0 * s,
                         cy + 0.8 * s], radius=int(0.12 * s), fill=SKY)
    redx(d, cx, cy - 0.65 * s, 0.3 * s, RED, 10)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_immature(d, cx, cy, s):
    # not ripe yet: small green fruit on a young sprout
    sprout(d, cx - 0.15 * s, cy + 0.4 * s, 0.7 * s)
    d.ellipse([cx + 0.45 * s, cy - 0.75 * s, cx + 0.95 * s, cy - 0.25 * s],
              fill=GREEN)
    sun(d, cx - 0.85 * s, cy - 0.7 * s, 0.3 * s)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_immortal(d, cx, cy, s):
    # never dies: figure inside an endless gold ring
    ring(d, cx, cy - 0.05 * s, 0.95 * s, GOLD, 8)
    figure(d, cx, cy + 0.15 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.15 * s, 0.7 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_impatient(d, cx, cy, s):
    # cannot wait: clock + frowning figure, fast lines
    clock(d, cx - 0.45 * s, cy - 0.3 * s, 0.55 * s)
    figure(d, cx + 0.6 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _frown(d, cx + 0.6 * s, cy + 0.3 * s, 0.6 * s)
    wind_lines(d, cx - 0.4 * s, cy - 0.9 * s, 0.35 * s, direction=1,
               color=GOLD)


def _w_impolite(d, cx, cy, s):
    # rude staring: an eye crossed out, figure turning away
    eye(d, cx - 0.35 * s, cy - 0.35 * s, 0.65 * s, WHITE)
    redx(d, cx - 0.35 * s, cy - 0.35 * s, 0.45 * s, RED, 11)
    figure(d, cx + 0.7 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    arrow_left(d, cx + 1.15 * s, cx + 0.35 * s, cy - 0.7 * s, SKY, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_inaccurate(d, cx, cy, s):
    # off the mark: arrow flies past the target
    target(d, cx - 0.2 * s, cy + 0.1 * s, 0.75 * s)
    arrow_right(d, cx - 1.1 * s, cx + 1.1 * s, cy - 0.85 * s, GOLD, w=7)
    redx(d, cx + 0.85 * s, cy + 0.7 * s, 0.28 * s, RED, 9)


def _w_inactive(d, cx, cy, s):
    # a sleeping volcano: snow-capped peak, no flame, no smoke
    d.polygon([(cx - 1.0 * s, cy + 0.85 * s), (cx, cy - 0.85 * s),
               (cx + 1.0 * s, cy + 0.85 * s)], fill=WHITE)
    d.polygon([(cx - 0.3 * s, cy - 0.35 * s), (cx, cy - 0.85 * s),
               (cx + 0.3 * s, cy - 0.35 * s)], fill=SKY)
    cloud(d, cx + 0.75 * s, cy - 0.75 * s, 0.35 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_inadequate(d, cx, cy, s):
    # not enough: a cup only a little full, one small coin
    cup(d, cx - 0.25 * s, cy - 0.05 * s, 0.8 * s)
    d.line([(cx - 0.75 * s, cy + 0.35 * s), (cx + 0.25 * s, cy + 0.35 * s)],
           fill=GOLD, width=6)
    coin(d, cx + 0.8 * s, cy + 0.55 * s, 0.28 * s)
    redx(d, cx + 0.8 * s, cy - 0.55 * s, 0.3 * s, RED, 10)


def _w_incomplete(d, cx, cy, s):
    # a piece missing: frame with a gap, the piece set aside
    d.line([(cx - 0.9 * s, cy - 0.85 * s), (cx + 0.9 * s, cy - 0.85 * s)],
           fill=GOLD, width=8)
    d.line([(cx - 0.9 * s, cy - 0.85 * s), (cx - 0.9 * s, cy + 0.85 * s)],
           fill=GOLD, width=8)
    d.line([(cx - 0.9 * s, cy + 0.85 * s), (cx + 0.9 * s, cy + 0.85 * s)],
           fill=GOLD, width=8)
    d.line([(cx + 0.9 * s, cy + 0.1 * s), (cx + 0.9 * s, cy + 0.85 * s)],
           fill=GOLD, width=8)
    d.rectangle([cx + 0.35 * s, cy - 0.85 * s, cx + 0.9 * s, cy - 0.3 * s],
                fill=SKY)
    _dot(d, cx - 0.5 * s, cy, 0.12 * s, RED)


def _w_incorrect(d, cx, cy, s):
    # a wrong answer: document + red X
    doc(d, cx - 0.25 * s, cy - 0.05 * s, 0.8 * s)
    redx(d, cx + 0.7 * s, cy - 0.55 * s, 0.4 * s, RED, 11)
    figure(d, cx + 0.75 * s, cy + 0.6 * s, 0.45 * s, WHITE)
    _frown(d, cx + 0.75 * s, cy + 0.6 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_independent(d, cx, cy, s):
    # stands alone: one figure + its own flag under the sun
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.75 * s)
    flag(d, cx + 0.7 * s, cy - 0.2 * s, 0.6 * s, GOLD)
    sun(d, cx - 0.95 * s, cy - 0.75 * s, 0.3 * s)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_indirect(d, cx, cy, s):
    # the long way round: a winding path between two points
    _dot(d, cx - 0.95 * s, cy + 0.55 * s, 0.12 * s, WHITE)
    _dot(d, cx + 0.95 * s, cy + 0.55 * s, 0.12 * s, GOLD)
    pts = []
    for k in range(25):
        t = k / 24
        x = cx - 0.9 * s + t * 1.8 * s
        y = cy + 0.55 * s - (0.9 * s * math.sin(t * math.pi * 2) + 0.45 * s)
        pts.append((x, y))
    d.line(pts, fill=GOLD, width=7, joint='curve')
    arrow_right(d, cx + 0.75 * s, cx + 1.2 * s, cy - 0.55 * s, GOLD, w=7)
    d.line([(cx - 1.05 * s, cy + 0.85 * s), (cx + 1.05 * s, cy + 0.85 * s)],
           fill=SKY, width=5)


def _w_inefficient(d, cx, cy, s):
    # wasteful: a cup leaking drops, little flame left
    cup(d, cx - 0.3 * s, cy - 0.25 * s, 0.75 * s)
    drop(d, cx - 0.3 * s, cy + 0.65 * s, 0.2 * s, SKY)
    drop(d, cx + 0.35 * s, cy + 0.75 * s, 0.16 * s, GOLD)
    flame(d, cx + 0.75 * s, cy - 0.5 * s, 0.35 * s)
    redx(d, cx + 0.75 * s, cy + 0.55 * s, 0.28 * s, RED, 9)


def _w_informal(d, cx, cy, s):
    # no tie needed: a tie crossed out, relaxed figure
    d.polygon([(cx - 0.45 * s, cy - 0.85 * s), (cx - 0.15 * s, cy - 0.85 * s),
               (cx - 0.25 * s, cy + 0.2 * s), (cx - 0.45 * s, cy + 0.6 * s),
               (cx - 0.65 * s, cy + 0.2 * s)], fill=GOLD)
    redx(d, cx - 0.4 * s, cy - 0.1 * s, 0.45 * s, RED, 11)
    figure(d, cx + 0.6 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _smile(d, cx + 0.6 * s, cy + 0.3 * s, 0.6 * s)
    sun(d, cx + 0.9 * s, cy - 0.8 * s, 0.28 * s)


def _w_insane(d, cx, cy, s):
    # symbolic: a mind spinning — figure with swirling arcs + bolt
    figure(d, cx, cy + 0.3 * s, 0.7 * s, WHITE)
    d.arc([cx - 0.55 * s, cy - 0.95 * s, cx + 0.55 * s, cy - 0.25 * s],
          200, 340, fill=RED, width=6)
    d.arc([cx - 0.8 * s, cy - 0.85 * s, cx + 0.8 * s, cy + 0.05 * s],
          20, 160, fill=GOLD, width=6)
    _bolt(d, cx + 0.9 * s, cy - 0.5 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy + 0.7 * s, 0.09 * s, SKY)


def _w_insecure(d, cx, cy, s):
    # a wobbly ladder: tilted ladder + figure holding on
    _ladder(d, cx - 0.15 * s, cy - 0.05 * s, 0.28)
    figure(d, cx + 0.75 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    _frown(d, cx + 0.75 * s, cy + 0.35 * s, 0.55 * s)
    wind_lines(d, cx + 0.55 * s, cy - 0.85 * s, 0.3 * s, direction=-1,
               color=GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_irrelevant(d, cx, cy, s):
    # symbolic: two things with nothing between them — book and fish
    book(d, cx - 0.6 * s, cy - 0.2 * s, 0.6 * s)
    fish(d, cx + 0.6 * s, cy + 0.15 * s, 0.55 * s, SKY)
    redx(d, cx, cy - 0.7 * s, 0.3 * s, RED, 10)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)


def _w_irresponsible(d, cx, cy, s):
    # walked away from the job: figure leaving a dropped document
    doc(d, cx - 0.55 * s, cy + 0.55 * s, 0.5 * s)
    redx(d, cx - 0.55 * s, cy + 0.55 * s, 0.3 * s, RED, 9)
    figure(d, cx + 0.45 * s, cy + 0.1 * s, 0.65 * s, WHITE)
    arrow_right(d, cx + 0.1 * s, cx + 1.2 * s, cy - 0.7 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)

# ------------------------------------------------------------------ dia- video
def _w_diagram(d, cx, cy, s):
    # a chart drawn out: frame + three bars
    d.rectangle([cx - 1.0 * s, cy - 0.85 * s, cx + 1.0 * s, cy + 0.85 * s],
                outline=GOLD, width=8)
    for i, (h, c) in enumerate(((0.5, SKY), (0.9, WHITE), (0.65, GOLD))):
        x0 = cx - 0.75 * s + i * 0.55 * s
        d.rectangle([x0, cy + 0.55 * s - h * s, x0 + 0.4 * s, cy + 0.55 * s],
                    fill=c)
    d.line([(cx - 0.85 * s, cy + 0.55 * s), (cx + 0.85 * s, cy + 0.55 * s)],
           fill=NAVY, width=5)
    _dot(d, cx + 0.85 * s, cy - 0.7 * s, 0.09 * s, RED)


def _w_dialogue(d, cx, cy, s):
    # words passing between two people: two figures, two bubbles
    figure(d, cx - 0.65 * s, cy + 0.4 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.65 * s, cy + 0.4 * s, 0.6 * s)
    figure(d, cx + 0.65 * s, cy + 0.4 * s, 0.6 * s, SKY)
    _smile(d, cx + 0.65 * s, cy + 0.4 * s, 0.6 * s)
    _bubble(d, cx - 0.65 * s, cy - 0.6 * s, 0.38 * s)
    _bubble(d, cx + 0.65 * s, cy - 0.6 * s, 0.38 * s, GOLD)
    arrow_both(d, cx - 0.25 * s, cx + 0.25 * s, cy - 0.6 * s, GOLD, w=5)


def _w_diameter(d, cx, cy, s):
    # the line across the middle: circle + diameter line + "10 cm"
    ring(d, cx, cy, 0.85 * s, WHITE, 8)
    d.line([(cx - 0.85 * s, cy), (cx + 0.85 * s, cy)], fill=GOLD, width=7)
    _dot(d, cx - 0.85 * s, cy, 0.09 * s, GOLD)
    _dot(d, cx + 0.85 * s, cy, 0.09 * s, GOLD)
    txt(d, cx, cy - 0.55 * s, '10', 44)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ dia- added
def _w_diachronic(d, cx, cy, s):
    # symbolic: through time — clock, a long arrow, calendar
    clock(d, cx - 0.75 * s, cy - 0.15 * s, 0.45 * s)
    arrow_right(d, cx - 0.35 * s, cx + 0.35 * s, cy - 0.15 * s, GOLD, w=7)
    calendar(d, cx + 0.75 * s, cy - 0.1 * s, 0.45 * s)
    _dot(d, cx, cy + 0.75 * s, 0.1 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)


def _w_diacritic(d, cx, cy, s):
    # a mark set over a letter: a bar with an accent stroke above
    d.line([(cx - 0.8 * s, cy + 0.2 * s), (cx + 0.8 * s, cy + 0.2 * s)],
           fill=WHITE, width=10)
    d.line([(cx - 0.1 * s, cy - 0.5 * s), (cx + 0.35 * s, cy - 0.85 * s)],
           fill=GOLD, width=9)
    _dot(d, cx - 0.75 * s, cy - 0.6 * s, 0.1 * s, RED)
    _dot(d, cx + 0.75 * s, cy + 0.65 * s, 0.09 * s, SKY)


def _w_diadem(d, cx, cy, s):
    # a crown worn round the head: gold crown + red gem
    _crown(d, cx, cy - 0.15 * s, 0.9 * s)
    d.ellipse([cx - 0.25 * s, cy + 0.55 * s, cx + 0.25 * s, cy + 0.85 * s],
              fill=WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_diagnosis(d, cx, cy, s):
    # symbolic: finding what is wrong — clipboard + check + heart
    clipboard(d, cx - 0.35 * s, cy - 0.1 * s, 0.75 * s)
    check(d, cx + 0.65 * s, cy - 0.6 * s, 0.35 * s)
    heart(d, cx + 0.65 * s, cy + 0.5 * s, 0.4 * s, RED)
    figure(d, cx - 0.85 * s, cy + 0.6 * s, 0.45 * s, WHITE)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_diagonal(d, cx, cy, s):
    # corner to corner: square + gold diagonal
    d.rectangle([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
                outline=WHITE, width=8)
    d.line([(cx - 0.85 * s, cy - 0.85 * s), (cx + 0.85 * s, cy + 0.85 * s)],
           fill=GOLD, width=9)
    _dot(d, cx - 0.85 * s, cy - 0.85 * s, 0.1 * s, RED)
    _dot(d, cx + 0.85 * s, cy + 0.85 * s, 0.1 * s, GOLD)


def _w_diagonally(d, cx, cy, s):
    # cut on the slant: square split into two triangles
    d.polygon([(cx - 0.85 * s, cy - 0.85 * s), (cx + 0.85 * s, cy - 0.85 * s),
               (cx - 0.85 * s, cy + 0.85 * s)], fill=WHITE)
    d.polygon([(cx + 0.85 * s, cy - 0.85 * s), (cx + 0.85 * s, cy + 0.85 * s),
               (cx - 0.85 * s, cy + 0.85 * s)], fill=GOLD)
    d.line([(cx - 0.85 * s, cy - 0.85 * s), (cx + 0.85 * s, cy + 0.85 * s)],
           fill=NAVY, width=6)
    _dot(d, cx, cy - 1.0 * s, 0.09 * s, SKY)


def _w_dialect(d, cx, cy, s):
    # symbolic: one language, many ways of speaking — globe + bubbles
    globe(d, cx - 0.3 * s, cy + 0.15 * s, 0.7 * s, SKY)
    _bubble(d, cx + 0.7 * s, cy - 0.6 * s, 0.4 * s)
    _bubble(d, cx + 0.85 * s, cy + 0.55 * s, 0.32 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_diapason(d, cx, cy, s):
    # the standard pitch: a tuning fork + sound waves + a note
    _tuning_fork(d, cx - 0.3 * s, cy - 0.05 * s, 0.7 * s)
    waves(d, cx + 0.75 * s, cy - 0.45 * s, 0.3 * s, SKY, n=3, w=5)
    music_note(d, cx + 0.8 * s, cy + 0.5 * s, 0.4 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_diaphanous(d, cx, cy, s):
    # light shining through: sun + sheer wavy cloth, rays passing
    sun(d, cx - 0.7 * s, cy - 0.6 * s, 0.4 * s)
    for i, dy in enumerate((-0.1, 0.3, 0.7)):
        pts = []
        for k in range(21):
            t = k / 20
            x = cx - 0.4 * s + t * 1.5 * s
            y = cy + dy * s + 0.08 * s * math.sin(t * math.pi * 2)
            pts.append((x, y))
        d.line(pts, fill=WHITE if i % 2 == 0 else SKY, width=6,
               joint='curve')
    arrow_right(d, cx - 1.1 * s, cx + 1.1 * s, cy - 0.6 * s, GOLD, w=6)


def _w_diaphragm(d, cx, cy, s):
    # the wall across the body: two lungs + the dome below them
    d.ellipse([cx - 0.75 * s, cy - 0.85 * s, cx - 0.1 * s, cy + 0.05 * s],
              fill=SKY)
    d.ellipse([cx + 0.1 * s, cy - 0.85 * s, cx + 0.75 * s, cy + 0.05 * s],
              fill=SKY)
    d.arc([cx - 0.85 * s, cy - 0.1 * s, cx + 0.85 * s, cy + 0.9 * s],
          180, 360, fill=GOLD, width=8)
    arrow_up(d, cx, cy + 0.9 * s, cy + 0.55 * s, WHITE, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_diarrhea(d, cx, cy, s):
    # symbolic: water flowing straight through — waves + down arrow
    waves(d, cx, cy - 0.3 * s, 0.7 * s, SKY, n=3, w=6)
    arrow_down(d, cx, cy + 0.1 * s, cy + 0.85 * s, GOLD, w=7)
    drop(d, cx + 0.85 * s, cy + 0.55 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_diastole(d, cx, cy, s):
    # symbolic: the heart opening wide — heart + outward arrows
    heart(d, cx, cy + 0.05 * s, 0.7 * s, RED)
    arrow_left(d, cx + 0.15 * s, cx - 1.1 * s, cy - 0.6 * s, SKY, w=7)
    arrow_right(d, cx - 0.15 * s, cx + 1.1 * s, cy + 0.6 * s, GOLD, w=7)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_diathermy(d, cx, cy, s):
    # symbolic: heat sent through tissue — wavy heat lines + flame
    d.rectangle([cx - 1.0 * s, cy - 0.35 * s, cx + 1.0 * s, cy + 0.35 * s],
                fill=WHITE)
    for i, dy in enumerate((-0.15, 0.15)):
        pts = []
        for k in range(21):
            t = k / 20
            x = cx - 0.9 * s + t * 1.8 * s
            y = cy + dy * s + 0.08 * s * math.sin(t * math.pi * 2)
            pts.append((x, y))
        d.line(pts, fill=RED if i == 0 else ORANGE, width=6, joint='curve')
    flame(d, cx - 0.85 * s, cy - 0.75 * s, 0.35 * s)
    arrow_right(d, cx - 1.1 * s, cx + 1.1 * s, cy + 0.75 * s, GOLD, w=6)


def _w_diatom(d, cx, cy, s):
    # a two-part shell: two half-discs joined + tiny dots
    half_disc(d, cx - 0.15 * s, cy - 0.25 * s, 0.7 * s, GOLD)
    d.pieslice([cx - 0.55 * s, cy - 0.45 * s, cx + 0.85 * s, cy + 0.95 * s],
               270, 90, fill=SKY)
    d.line([(cx - 0.15 * s, cy - 0.95 * s), (cx - 0.15 * s, cy + 0.95 * s)],
           fill=WHITE, width=6)
    _dot(d, cx + 0.85 * s, cy - 0.75 * s, 0.08 * s, GOLD)
    _dot(d, cx - 0.95 * s, cy + 0.75 * s, 0.08 * s, SKY)


def _w_diatonic(d, cx, cy, s):
    # symbolic: the notes of the scale — piano keys + a note
    _piano(d, cx - 0.1 * s, cy + 0.15 * s, 0.8 * s)
    music_note(d, cx + 0.85 * s, cy - 0.65 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_diatribe(d, cx, cy, s):
    # symbolic: a fierce verbal attack — big bubble + red bolt
    _bubble(d, cx - 0.2 * s, cy - 0.45 * s, 0.75 * s, WHITE)
    _bolt(d, cx - 0.2 * s, cy - 0.45 * s, 0.45 * s, RED)
    figure(d, cx + 0.75 * s, cy + 0.5 * s, 0.5 * s, WHITE)
    _frown(d, cx + 0.75 * s, cy + 0.5 * s, 0.5 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_diocesan(d, cx, cy, s):
    # symbolic: the church's district — church + ring of the district
    d.rectangle([cx - 0.6 * s, cy - 0.1 * s, cx + 0.6 * s, cy + 0.8 * s],
                fill=WHITE)
    d.polygon([(cx - 0.8 * s, cy - 0.1 * s), (cx, cy - 0.85 * s),
               (cx + 0.8 * s, cy - 0.1 * s)], fill=GOLD)
    _plus(d, cx, cy - 0.55 * s, 0.22 * s, RED, w=7)
    ring(d, cx, cy + 0.05 * s, 1.05 * s, SKY, 6)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dioptic(d, cx, cy, s):
    # symbolic: light bent through a lens — rays in straight, out bent
    d.ellipse([cx - 0.35 * s, cy - 0.9 * s, cx + 0.35 * s, cy + 0.9 * s],
              outline=SKY, width=8)
    arrow_right(d, cx - 1.2 * s, cx - 0.35 * s, cy - 0.3 * s, GOLD, w=7)
    d.line([(cx + 0.35 * s, cy - 0.3 * s), (cx + 1.15 * s, cy + 0.45 * s)],
           fill=GOLD, width=7)
    d.polygon([(cx + 1.15 * s - 16, cy + 0.45 * s - 16),
               (cx + 1.15 * s - 16, cy + 0.45 * s + 16),
               (cx + 1.15 * s + 16, cy + 0.45 * s)], fill=GOLD)
    arrow_right(d, cx - 1.2 * s, cx - 0.35 * s, cy + 0.45 * s, WHITE, w=7)
    d.line([(cx + 0.35 * s, cy + 0.45 * s), (cx + 1.15 * s, cy - 0.3 * s)],
           fill=WHITE, width=7)
    d.polygon([(cx + 1.15 * s - 16, cy - 0.3 * s - 16),
               (cx + 1.15 * s - 16, cy - 0.3 * s + 16),
               (cx + 1.15 * s + 16, cy - 0.3 * s)], fill=WHITE)


def _w_diuretic(d, cx, cy, s):
    # symbolic: coffee that sends water through — cup + drop + down
    cup(d, cx - 0.3 * s, cy - 0.3 * s, 0.75 * s)
    arrow_down(d, cx + 0.75 * s, cy - 0.7 * s, cy + 0.1 * s, GOLD, w=7)
    drop(d, cx + 0.75 * s, cy + 0.55 * s, 0.3 * s, SKY)
    check(d, cx - 0.95 * s, cy + 0.7 * s, 0.28 * s)

# ------------------------------------------------------------------ epi- video
def _w_epicenter(d, cx, cy, s):
    # the centre above the quake: rings spreading from a red point
    ring(d, cx, cy + 0.1 * s, 0.45 * s, RED, 8)
    ring(d, cx, cy + 0.1 * s, 0.8 * s, GOLD, 7)
    _dot(d, cx, cy + 0.1 * s, 0.12 * s, RED)
    buildings(d, cx - 0.75 * s, cy + 0.7 * s, 0.35 * s, WHITE)
    buildings(d, cx + 0.75 * s, cy + 0.7 * s, 0.35 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_epidemic(d, cx, cy, s):
    # spreading among people: three figures + red dots fanning out
    fig3(d, cx, cy + 0.3 * s, 0.75 * s)
    _dot(d, cx - 0.95 * s, cy - 0.7 * s, 0.1 * s, RED)
    _dot(d, cx, cy - 0.9 * s, 0.1 * s, RED)
    _dot(d, cx + 0.95 * s, cy - 0.7 * s, 0.1 * s, RED)
    wind_lines(d, cx, cy - 0.55 * s, 0.45 * s, direction=1, color=GOLD)


def _w_episode(d, cx, cy, s):
    # one scene in the story: a TV scene + a figure watching
    tv(d, cx - 0.25 * s, cy - 0.25 * s, 0.8 * s)
    figure(d, cx + 0.85 * s, cy + 0.55 * s, 0.45 * s, WHITE)
    _smile(d, cx + 0.85 * s, cy + 0.55 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ epi- added
def _w_epidermis(d, cx, cy, s):
    # the topmost skin: stacked layers, the top one gold
    d.rounded_rectangle([cx - 0.95 * s, cy + 0.35 * s, cx + 0.95 * s,
                         cy + 0.85 * s], radius=int(0.1 * s), fill=SKY)
    d.rounded_rectangle([cx - 0.95 * s, cy - 0.2 * s, cx + 0.95 * s,
                         cy + 0.3 * s], radius=int(0.1 * s), fill=WHITE)
    d.rounded_rectangle([cx - 0.95 * s, cy - 0.8 * s, cx + 0.95 * s,
                         cy - 0.25 * s], radius=int(0.1 * s), fill=GOLD)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, RED)


def _w_epigram(d, cx, cy, s):
    # symbolic: a short sharp saying — bubble + gold bolt
    _bubble(d, cx - 0.1 * s, cy - 0.1 * s, 0.85 * s)
    _bolt(d, cx - 0.1 * s, cy - 0.1 * s, 0.5 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)
    _dot(d, cx - 1.0 * s, cy + 0.8 * s, 0.09 * s, SKY)


def _w_epigraph(d, cx, cy, s):
    # words carved on stone: a slab + inscription lines
    d.rounded_rectangle([cx - 0.9 * s, cy - 0.8 * s, cx + 0.9 * s,
                         cy + 0.8 * s], radius=int(0.12 * s), fill=WHITE)
    for dy in (-0.45, -0.1, 0.25, 0.55):
        d.line([(cx - 0.6 * s, cy + dy * s), (cx + 0.6 * s, cy + dy * s)],
               fill=NAVY, width=6)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, GOLD)


def _w_epilepsy(d, cx, cy, s):
    # symbolic: a seizure striking — figure + bolt + circling waves
    figure(d, cx, cy + 0.3 * s, 0.7 * s, WHITE)
    _bolt(d, cx + 0.85 * s, cy - 0.45 * s, 0.35 * s, RED)
    d.arc([cx - 0.8 * s, cy - 0.9 * s, cx + 0.8 * s, cy + 0.05 * s],
          200, 340, fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy + 0.7 * s, 0.09 * s, SKY)


def _w_epilogue(d, cx, cy, s):
    # symbolic: the closing words — a book + a flag at the end
    book(d, cx - 0.2 * s, cy - 0.05 * s, 0.85 * s)
    flag(d, cx + 0.85 * s, cy - 0.45 * s, 0.4 * s, GOLD)
    arrow_right(d, cx - 1.1 * s, cx + 1.1 * s, cy + 0.85 * s, GOLD, w=6)


def _w_epiphany(d, cx, cy, s):
    # a sudden flash: bulb lights up over a figure's arms
    bulb(d, cx, cy - 0.55 * s, 0.6 * s)
    figure(d, cx, cy + 0.45 * s, 0.6 * s, WHITE)
    _arms_up(d, cx, cy + 0.45 * s, 0.6 * s)
    _smile(d, cx, cy + 0.45 * s, 0.6 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_epitaph(d, cx, cy, s):
    # words carved on a gravestone: stone + lines + a small flower
    _gravestone(d, cx - 0.2 * s, cy - 0.05 * s, 0.75 * s)
    d.line([(cx + 0.75 * s, cy + 0.5 * s), (cx + 0.75 * s, cy + 0.95 * s)],
           fill=GREEN, width=6)
    d.ellipse([cx + 0.55 * s, cy + 0.25 * s, cx + 0.95 * s, cy + 0.55 * s],
              fill=RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_epitome(d, cx, cy, s):
    # symbolic: the perfect example — a figure framed in gold + check
    d.rectangle([cx - 0.85 * s, cy - 0.9 * s, cx + 0.85 * s, cy + 0.9 * s],
                outline=GOLD, width=8)
    figure(d, cx - 0.1 * s, cy + 0.15 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.1 * s, cy + 0.15 * s, 0.7 * s)
    check(d, cx + 0.75 * s, cy - 0.65 * s, 0.3 * s)
    _dot(d, cx + 0.75 * s, cy + 0.75 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ para- video
def _w_parachute(d, cx, cy, s):
    # a canopy that stops the fall: half-disc + lines + figure
    d.pieslice([cx - 0.95 * s, cy - 0.95 * s, cx + 0.95 * s, cy + 0.55 * s],
               180, 360, fill=WHITE)
    d.line([(cx - 0.95 * s, cy - 0.2 * s), (cx, cy + 0.45 * s)],
           fill=GOLD, width=6)
    d.line([(cx + 0.95 * s, cy - 0.2 * s), (cx, cy + 0.45 * s)],
           fill=GOLD, width=6)
    d.line([(cx, cy - 0.95 * s), (cx, cy + 0.45 * s)], fill=GOLD, width=6)
    figure(d, cx, cy + 0.65 * s, 0.45 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paragraph(d, cx, cy, s):
    # a block of writing: a document with an indented first line
    doc(d, cx, cy - 0.05 * s, 0.85 * s)
    d.line([(cx - 0.25 * s, cy - 0.5 * s), (cx + 0.4 * s, cy - 0.5 * s)],
           fill=RED, width=6)
    _dot(d, cx + 0.9 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_parallel(d, cx, cy, s):
    # running side by side, never meeting: two lines, two arrows
    d.line([(cx - 1.05 * s, cy - 0.35 * s), (cx + 1.05 * s, cy - 0.35 * s)],
           fill=WHITE, width=9)
    d.line([(cx - 1.05 * s, cy + 0.35 * s), (cx + 1.05 * s, cy + 0.35 * s)],
           fill=GOLD, width=9)
    arrow_right(d, cx - 1.0 * s, cx + 1.0 * s, cy - 0.85 * s, SKY, w=6)
    _dot(d, cx, cy + 0.85 * s, 0.1 * s, RED)


# ------------------------------------------------------------------ para- added
def _w_paradigm(d, cx, cy, s):
    # symbolic: a model to follow — a figure framed in gold + check
    d.rectangle([cx - 0.85 * s, cy - 0.9 * s, cx + 0.85 * s, cy + 0.9 * s],
                outline=GOLD, width=8)
    figure(d, cx - 0.1 * s, cy + 0.15 * s, 0.7 * s, SKY)
    _smile(d, cx - 0.1 * s, cy + 0.15 * s, 0.7 * s)
    check(d, cx + 0.75 * s, cy + 0.65 * s, 0.3 * s)
    _dot(d, cx - 0.75 * s, cy - 0.7 * s, 0.09 * s, RED)


def _w_paradox(d, cx, cy, s):
    # symbolic: sense against sense — two arrows meeting a red X
    arrow_left(d, cx + 1.1 * s, cx + 0.15 * s, cy - 0.4 * s, SKY, w=8)
    arrow_right(d, cx - 1.1 * s, cx - 0.15 * s, cy + 0.4 * s, GOLD, w=8)
    redx(d, cx, cy, 0.35 * s, RED, 11)
    _dot(d, cx, cy - 0.9 * s, 0.1 * s, WHITE)
    _dot(d, cx, cy + 0.9 * s, 0.1 * s, GOLD)


def _w_paralegal(d, cx, cy, s):
    # beside the law: a figure + a document + scales
    figure(d, cx - 0.55 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.25 * s, 0.65 * s)
    doc(d, cx + 0.55 * s, cy - 0.15 * s, 0.55 * s, SKY)
    scale(d, cx + 0.55 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paralyze(d, cx, cy, s):
    # cannot move: a figure stopped by a red bar
    figure(d, cx - 0.15 * s, cy + 0.15 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.15 * s, cy + 0.15 * s, 0.7 * s)
    d.rectangle([cx + 0.55 * s, cy - 0.85 * s, cx + 0.75 * s, cy + 0.85 * s],
                fill=RED)
    redx(d, cx + 0.9 * s, cy - 0.6 * s, 0.3 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paramedic(d, cx, cy, s):
    # beside the doctor: a medical box + red cross + figure
    box(d, cx - 0.3 * s, cy - 0.05 * s, 0.75 * s, WHITE)
    _plus(d, cx - 0.3 * s, cy - 0.05 * s, 0.4 * s, RED, w=10)
    figure(d, cx + 0.75 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    _smile(d, cx + 0.75 * s, cy + 0.35 * s, 0.55 * s)
    check(d, cx + 0.9 * s, cy - 0.75 * s, 0.28 * s)


def _w_paranormal(d, cx, cy, s):
    # beyond the normal: a floating sheet + moon + gold dots
    _ghost(d, cx - 0.2 * s, cy + 0.05 * s, 0.7 * s)
    moon(d, cx + 0.85 * s, cy - 0.65 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.9 * s, cy + 0.7 * s, 0.08 * s, SKY)
    _dot(d, cx - 0.9 * s, cy + 0.85 * s, 0.08 * s, GOLD)


def _w_parapet(d, cx, cy, s):
    # a chest-high guard wall: wall + railing + a figure leaning
    d.rectangle([cx - 1.0 * s, cy + 0.1 * s, cx + 1.0 * s, cy + 0.9 * s],
                fill=WHITE)
    for i in range(5):
        x = cx - 0.8 * s + i * 0.4 * s
        d.line([(x, cy - 0.55 * s), (x, cy + 0.1 * s)], fill=GOLD, width=6)
    d.line([(cx - 1.0 * s, cy - 0.55 * s), (cx + 1.0 * s, cy - 0.55 * s)],
           fill=GOLD, width=7)
    figure(d, cx - 0.45 * s, cy - 0.25 * s, 0.45 * s, SKY)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_paraphrase(d, cx, cy, s):
    # symbolic: the same said another way — two bubbles, a two-way arrow
    _bubble(d, cx - 0.55 * s, cy - 0.35 * s, 0.5 * s)
    _bubble(d, cx + 0.55 * s, cy + 0.25 * s, 0.5 * s, GOLD)
    arrow_both(d, cx - 0.35 * s, cx + 0.35 * s, cy + 0.8 * s, SKY, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_parasite(d, cx, cy, s):
    # living off another: a big host + a small bug clinging to it
    d.ellipse([cx - 0.85 * s, cy - 0.7 * s, cx + 0.55 * s, cy + 0.85 * s],
              fill=WHITE)
    d.ellipse([cx + 0.35 * s, cy - 0.35 * s, cx + 0.85 * s, cy + 0.15 * s],
              fill=RED)
    for dy in (-0.2, 0.0, 0.2):
        d.line([(cx + 0.6 * s, cy + dy * s), (cx + 1.05 * s, cy + dy * s)],
               fill=RED, width=5)
    _dot(d, cx - 0.5 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_parasol(d, cx, cy, s):
    # a shield against the sun: a canopy + stick + sun
    d.pieslice([cx - 0.95 * s, cy - 0.85 * s, cx + 0.95 * s, cy + 0.45 * s],
               180, 360, fill=GOLD)
    d.line([(cx, cy - 0.2 * s), (cx, cy + 0.95 * s)], fill=WHITE, width=7)
    sun(d, cx + 0.9 * s, cy - 0.75 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)

# ------------------------------------------------------------------ meta- video
def _w_metabolism(d, cx, cy, s):
    # the body changing food to energy: figure + cup + bolt
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.2 * s, 0.7 * s)
    cup(d, cx + 0.65 * s, cy - 0.45 * s, 0.45 * s)
    _bolt(d, cx + 0.65 * s, cy + 0.5 * s, 0.45 * s, GOLD)
    arrow_right(d, cx - 1.1 * s, cx + 1.1 * s, cy - 0.85 * s, SKY, w=6)


def _w_metamorphosis(d, cx, cy, s):
    # a great change of form: caterpillar -> butterfly
    pts = []
    for k in range(21):
        t = k / 20
        x = cx - 1.0 * s + t * 0.8 * s
        y = cy + 0.45 * s + 0.12 * s * math.sin(t * math.pi * 3)
        pts.append((x, y))
    d.line(pts, fill=GREEN, width=10, joint='curve')
    _dot(d, cx - 1.0 * s, cy + 0.45 * s, 0.12 * s, GREEN)
    arrow_right(d, cx - 0.1 * s, cx + 0.35 * s, cy + 0.45 * s, GOLD, w=7)
    _butterfly(d, cx + 0.75 * s, cy - 0.25 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_metaphor(d, cx, cy, s):
    # symbolic: meaning carried over — a heart carried to the sun
    heart(d, cx - 0.5 * s, cy - 0.1 * s, 0.65 * s, RED)
    arrow_right(d, cx + 0.05 * s, cx + 0.5 * s, cy - 0.1 * s, GOLD, w=7)
    sun(d, cx + 0.85 * s, cy - 0.1 * s, 0.4 * s)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ meta- added
def _w_metabolic(d, cx, cy, s):
    # symbolic: of the body's change — gear + flame + figure
    gear(d, cx - 0.3 * s, cy - 0.15 * s, 0.7 * s)
    flame(d, cx + 0.7 * s, cy - 0.45 * s, 0.4 * s)
    figure(d, cx + 0.7 * s, cy + 0.55 * s, 0.45 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_metacognition(d, cx, cy, s):
    # symbolic: thinking about thinking — bubble inside a bubble
    figure(d, cx - 0.6 * s, cy + 0.4 * s, 0.6 * s, WHITE)
    _bubble(d, cx + 0.35 * s, cy - 0.35 * s, 0.7 * s)
    _bubble(d, cx + 0.35 * s, cy - 0.35 * s, 0.32 * s, GOLD)
    bulb(d, cx + 0.35 * s, cy - 0.35 * s, 0.18 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_metadata(d, cx, cy, s):
    # symbolic: data about data — a document on a document
    doc(d, cx - 0.15 * s, cy + 0.1 * s, 0.8 * s)
    d.rectangle([cx + 0.15 * s - 0.45 * s, cy - 0.95 * s + 0.1 * s,
                 cx + 0.15 * s + 0.45 * s, cy - 0.95 * s + 0.85 * s],
                fill=GOLD)
    for dy in (-0.55, -0.3):
        d.line([(cx + 0.15 * s - 0.28 * s, cy + dy * s),
                (cx + 0.15 * s + 0.28 * s, cy + dy * s)], fill=NAVY, width=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_metalanguage(d, cx, cy, s):
    # symbolic: language about language — bubble in a bubble + pencil
    _bubble(d, cx - 0.1 * s, cy - 0.2 * s, 0.85 * s)
    _bubble(d, cx - 0.1 * s, cy - 0.2 * s, 0.38 * s, GOLD)
    pencil(d, cx + 0.8 * s, cy + 0.6 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_metamorphose(d, cx, cy, s):
    # changing form: tadpole -> frog
    d.ellipse([cx - 1.05 * s, cy + 0.2 * s, cx - 0.65 * s, cy + 0.6 * s],
              fill=GREEN)
    pts = []
    for k in range(11):
        t = k / 10
        x = cx - 0.65 * s + t * 0.45 * s
        y = cy + 0.4 * s + 0.1 * s * math.sin(t * math.pi * 2)
        pts.append((x, y))
    d.line(pts, fill=GREEN, width=7, joint='curve')
    arrow_right(d, cx - 0.1 * s, cx + 0.35 * s, cy + 0.4 * s, GOLD, w=7)
    d.ellipse([cx + 0.45 * s, cy - 0.5 * s, cx + 1.0 * s, cy + 0.4 * s],
              fill=GREEN)
    d.ellipse([cx + 0.5 * s, cy - 0.65 * s, cx + 0.68 * s, cy - 0.4 * s],
              fill=WHITE)
    d.ellipse([cx + 0.78 * s, cy - 0.65 * s, cx + 0.96 * s, cy - 0.4 * s],
              fill=WHITE)
    d.line([(cx + 0.45 * s, cy + 0.4 * s), (cx + 0.35 * s, cy + 0.85 * s)],
           fill=GREEN, width=7)
    d.line([(cx + 1.0 * s, cy + 0.4 * s), (cx + 1.1 * s, cy + 0.85 * s)],
           fill=GREEN, width=7)


def _w_metaphorical(d, cx, cy, s):
    # symbolic: figurative language — a book carrying a heart to a sun
    book(d, cx - 0.15 * s, cy + 0.15 * s, 0.8 * s)
    heart(d, cx - 0.15 * s, cy - 0.7 * s, 0.4 * s, RED)
    sun(d, cx + 0.85 * s, cy - 0.7 * s, 0.32 * s)
    arrow_right(d, cx + 0.25 * s, cx + 0.55 * s, cy - 0.7 * s, GOLD, w=6)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_metaphysics(d, cx, cy, s):
    # symbolic: beyond the physical world — globe + an arrow upward
    globe(d, cx, cy + 0.3 * s, 0.65 * s, SKY)
    arrow_up(d, cx, cy + 0.85 * s, cy - 0.75 * s, GOLD, w=7)
    _dot(d, cx - 0.7 * s, cy - 0.85 * s, 0.09 * s, WHITE)
    _dot(d, cx + 0.7 * s, cy - 0.85 * s, 0.09 * s, WHITE)
    _dot(d, cx, cy - 0.95 * s, 0.1 * s, RED)


def _w_metastasis(d, cx, cy, s):
    # symbolic: moving to another place — one dot spreading to many
    _dot(d, cx - 0.6 * s, cy - 0.1 * s, 0.16 * s, RED)
    for dx, dy in ((0.5, -0.6), (0.9, 0.1), (0.5, 0.65), (-0.1, -0.75)):
        d.line([(cx - 0.6 * s, cy - 0.1 * s), (cx + dx * s, cy + dy * s)],
               fill=GOLD, width=5)
        _dot(d, cx + dx * s, cy + dy * s, 0.1 * s, RED)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_metaverse(d, cx, cy, s):
    # a world beyond the real one: VR headset + globe
    d.rounded_rectangle([cx - 0.95 * s, cy - 0.5 * s, cx + 0.95 * s,
                         cy + 0.5 * s], radius=int(0.25 * s), fill=WHITE)
    d.ellipse([cx - 0.6 * s, cy - 0.25 * s, cx - 0.1 * s, cy + 0.25 * s],
              fill=SKY)
    d.ellipse([cx + 0.1 * s, cy - 0.25 * s, cx + 0.6 * s, cy + 0.25 * s],
              fill=SKY)
    d.line([(cx - 0.95 * s, cy - 0.5 * s), (cx - 1.15 * s, cy - 0.75 * s)],
           fill=GOLD, width=7)
    d.line([(cx + 0.95 * s, cy - 0.5 * s), (cx + 1.15 * s, cy - 0.75 * s)],
           fill=GOLD, width=7)
    globe(d, cx, cy + 0.75 * s, 0.22 * s, GOLD)


# ------------------------------------------------------------------ ana- video
def _w_analysis(d, cx, cy, s):
    # taking apart to study: a square split into four + magnifier
    d.rectangle([cx - 0.85 * s, cy - 0.85 * s, cx - 0.08 * s, cy - 0.08 * s],
                fill=WHITE)
    d.rectangle([cx + 0.08 * s, cy - 0.85 * s, cx + 0.85 * s, cy - 0.08 * s],
                fill=SKY)
    d.rectangle([cx - 0.85 * s, cy + 0.08 * s, cx - 0.08 * s, cy + 0.85 * s],
                fill=GOLD)
    d.rectangle([cx + 0.08 * s, cy + 0.08 * s, cx + 0.85 * s, cy + 0.85 * s],
                fill=RED)
    mag(d, cx + 0.85 * s, cy - 0.85 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_analyze(d, cx, cy, s):
    # studying the pieces: magnifier over split pieces + pencil
    mag(d, cx - 0.25 * s, cy - 0.25 * s, 0.75 * s)
    d.rectangle([cx + 0.5 * s, cy - 0.7 * s, cx + 0.95 * s, cy - 0.25 * s],
                fill=SKY)
    d.rectangle([cx + 0.5 * s, cy - 0.1 * s, cx + 0.95 * s, cy + 0.35 * s],
                fill=GOLD)
    d.rectangle([cx + 0.5 * s, cy + 0.5 * s, cx + 0.95 * s, cy + 0.95 * s],
                fill=RED)
    pencil(d, cx - 0.85 * s, cy + 0.7 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_anatomy(d, cx, cy, s):
    # the body's structure: a figure + spine and rib lines
    figure(d, cx, cy + 0.15 * s, 0.8 * s, WHITE)
    d.line([(cx, cy - 0.25 * s), (cx, cy + 0.85 * s)], fill=RED, width=6)
    for dy in (0.0, 0.25, 0.5):
        d.line([(cx - 0.25 * s, cy + dy * s), (cx + 0.25 * s, cy + dy * s)],
               fill=RED, width=5)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ ana- added
def _w_anabasis(d, cx, cy, s):
    # marching upward: stairs + a figure climbing to a flag
    stairs_up(d, cx - 1.0 * s, cy - 0.1 * s, 0.55 * s, 0.32 * s, n=3,
              color=WHITE)
    figure(d, cx - 0.35 * s, cy - 0.35 * s, 0.5 * s, SKY)
    flag(d, cx + 0.75 * s, cy - 0.55 * s, 0.5 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_anachronism(d, cx, cy, s):
    # out of its time: a phone beside a crown, crossed out
    phone(d, cx - 0.5 * s, cy - 0.05 * s, 0.7 * s)
    _crown(d, cx + 0.6 * s, cy - 0.35 * s, 0.5 * s)
    redx(d, cx + 0.6 * s, cy + 0.55 * s, 0.3 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_anagram(d, cx, cy, s):
    # symbolic: letters put in a new order — tiles swapping places
    for i, c in enumerate((WHITE, GOLD, SKY)):
        x0 = cx - 0.9 * s + i * 0.65 * s
        d.rectangle([x0, cy - 0.35 * s, x0 + 0.5 * s, cy + 0.35 * s],
                    fill=c)
    d.arc([cx - 0.65 * s, cy - 0.85 * s, cx + 0.65 * s, cy - 0.35 * s],
          180, 360, fill=RED, width=6)
    d.polygon([(cx + 0.65 * s - 14, cy - 0.85 * s - 14),
               (cx + 0.65 * s - 14, cy - 0.85 * s + 14),
               (cx + 0.65 * s + 14, cy - 0.85 * s)], fill=RED)
    d.arc([cx - 0.65 * s, cy + 0.35 * s, cx + 0.65 * s, cy + 0.85 * s],
          0, 180, fill=GOLD, width=6)
    d.polygon([(cx - 0.65 * s - 14, cy + 0.85 * s - 14),
               (cx - 0.65 * s - 14, cy + 0.85 * s + 14),
               (cx - 0.65 * s + 14, cy + 0.85 * s)], fill=GOLD)


def _w_analog(d, cx, cy, s):
    # a clock with hands: the old-style watch
    clock(d, cx - 0.15 * s, cy - 0.1 * s, 0.75 * s)
    gear(d, cx + 0.8 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_analogy(d, cx, cy, s):
    # symbolic: likening one thing to another — heart and gear, compared
    heart(d, cx - 0.55 * s, cy - 0.1 * s, 0.55 * s, RED)
    gear(d, cx + 0.6 * s, cy - 0.1 * s, 0.5 * s)
    arrow_both(d, cx - 0.15 * s, cx + 0.15 * s, cy + 0.7 * s, GOLD, w=6)
    _dot(d, cx, cy - 0.9 * s, 0.1 * s, SKY)


# ------------------------------------------------------------------ apo- video
def _w_apology(d, cx, cy, s):
    # words that take the blame away: a bowing figure + a bubble
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _bubble(d, cx + 0.55 * s, cy - 0.55 * s, 0.5 * s)
    heart(d, cx + 0.55 * s, cy - 0.55 * s, 0.25 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_apostle(d, cx, cy, s):
    # one sent far away: a figure + a letter + a long arrow
    figure(d, cx - 0.6 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.6 * s, cy + 0.25 * s, 0.65 * s)
    envelope(d, cx + 0.45 * s, cy - 0.35 * s, 0.5 * s, GOLD)
    arrow_right(d, cx - 0.1 * s, cx + 1.2 * s, cy + 0.75 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ apo- added
def _w_apocalypse(d, cx, cy, s):
    # the covering taken away: curtains parting, light breaking through
    d.polygon([(cx - 1.0 * s, cy - 0.9 * s), (cx - 0.25 * s, cy - 0.9 * s),
               (cx - 0.55 * s, cy + 0.9 * s), (cx - 1.0 * s, cy + 0.9 * s)],
              fill=RED)
    d.polygon([(cx + 0.25 * s, cy - 0.9 * s), (cx + 1.0 * s, cy - 0.9 * s),
               (cx + 1.0 * s, cy + 0.9 * s), (cx + 0.55 * s, cy + 0.9 * s)],
              fill=RED)
    sun(d, cx, cy - 0.1 * s, 0.45 * s)
    _bolt(d, cx, cy + 0.6 * s, 0.3 * s, GOLD)


def _w_apocryphal(d, cx, cy, s):
    # symbolic: a story of doubtful truth — document + lens + small X
    doc(d, cx - 0.2 * s, cy - 0.1 * s, 0.8 * s)
    mag(d, cx + 0.7 * s, cy - 0.55 * s, 0.4 * s)
    redx(d, cx + 0.8 * s, cy + 0.6 * s, 0.28 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_apogee(d, cx, cy, s):
    # farthest from Earth: globe + moon at the far end of an orbit
    globe(d, cx - 0.65 * s, cy + 0.25 * s, 0.5 * s, SKY)
    d.ellipse([cx - 1.1 * s, cy - 0.55 * s, cx + 1.1 * s, cy + 0.85 * s],
              outline=GOLD, width=6)
    moon(d, cx + 0.8 * s, cy - 0.35 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_apostrophe(d, cx, cy, s):
    # the mark itself: a big gold apostrophe over a document
    d.polygon([(cx - 0.35 * s, cy - 0.95 * s), (cx + 0.35 * s, cy - 0.95 * s),
               (cx + 0.15 * s, cy - 0.15 * s), (cx - 0.1 * s, cy - 0.15 * s)],
              fill=GOLD)
    d.ellipse([cx - 0.2 * s, cy - 0.2 * s, cx + 0.2 * s, cy + 0.15 * s],
              fill=GOLD)
    doc(d, cx, cy + 0.55 * s, 0.45 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_apotheosis(d, cx, cy, s):
    # symbolic: raised to the highest — a figure on steps, ringed in gold
    d.rectangle([cx - 0.9 * s, cy + 0.55 * s, cx + 0.9 * s, cy + 0.85 * s],
                fill=WHITE)
    d.rectangle([cx - 0.6 * s, cy + 0.25 * s, cx + 0.6 * s, cy + 0.55 * s],
                fill=WHITE)
    figure(d, cx, cy - 0.25 * s, 0.6 * s, WHITE)
    _arms_up(d, cx, cy - 0.25 * s, 0.6 * s, GOLD)
    ring(d, cx, cy - 0.35 * s, 0.85 * s, GOLD, 6)
    _dot(d, cx, cy - 0.95 * s, 0.1 * s, RED)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_grade2_in(d, cx, cy, s):
    """in- thumbnail: not — a figure crossed out."""
    figure(d, cx - 0.2 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    redx(d, cx - 0.2 * s, cy - 0.1 * s, 0.8 * s, RED, 13)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_grade2_dia(d, cx, cy, s):
    """dia- thumbnail: through — an arrow passing through a ring."""
    ring(d, cx, cy, 0.8 * s, WHITE, 8)
    arrow_right(d, cx - 1.25 * s, cx + 1.25 * s, cy, GOLD, w=9)
    _dot(d, cx, cy - 0.95 * s, 0.1 * s, RED)


def _p_prefix_grade2_epi(d, cx, cy, s):
    """epi- thumbnail: on — a gold ball resting on a box."""
    box(d, cx, cy + 0.15 * s, 0.8 * s)
    d.ellipse([cx - 0.4 * s, cy - 0.95 * s, cx + 0.4 * s, cy - 0.15 * s],
              fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_grade2_para(d, cx, cy, s):
    """para- thumbnail: beside — two figures side by side."""
    fig2(d, cx, cy + 0.15 * s, 0.85 * s)
    _dot(d, cx, cy - 0.9 * s, 0.1 * s, GOLD)


def _p_prefix_grade2_meta(d, cx, cy, s):
    """meta- thumbnail: beyond — an arrow arcing over a wall."""
    d.rectangle([cx - 0.35 * s, cy - 0.35 * s, cx + 0.35 * s, cy + 0.9 * s],
                fill=WHITE)
    d.arc([cx - 0.95 * s, cy - 0.85 * s, cx + 0.95 * s, cy + 0.55 * s],
          180, 360, fill=GOLD, width=9)
    d.polygon([(cx + 0.95 * s - 14, cy - 0.15 * s - 14),
               (cx + 0.95 * s - 14, cy - 0.15 * s + 14),
               (cx + 0.95 * s + 14, cy - 0.15 * s)], fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _p_prefix_grade2_ana(d, cx, cy, s):
    """ana- thumbnail: up — stairs climbing to an arrow."""
    stairs_up(d, cx - 1.0 * s, cy + 0.05 * s, 0.55 * s, 0.3 * s, n=3,
              color=WHITE)
    arrow_up(d, cx + 0.75 * s, cy + 0.35 * s, cy - 0.85 * s, GOLD, w=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_grade2_apo(d, cx, cy, s):
    """apo- thumbnail: away from — a figure leaving home."""
    house(d, cx - 0.7 * s, cy - 0.05 * s, 0.6 * s)
    figure(d, cx + 0.55 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    arrow_right(d, cx + 0.15 * s, cx + 1.2 * s, cy - 0.7 * s, GOLD, w=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


# ------------------------------------------------------------------ registry
PICTOS = {
    'impossible': _w_impossible, 'invisible': _w_invisible,
    'irregular': _w_irregular, 'illegal': _w_illegal,
    'illiterate': _w_illiterate, 'illogical': _w_illogical,
    'immature': _w_immature, 'immortal': _w_immortal,
    'impatient': _w_impatient, 'impolite': _w_impolite,
    'inaccurate': _w_inaccurate, 'inactive': _w_inactive,
    'inadequate': _w_inadequate, 'incomplete': _w_incomplete,
    'incorrect': _w_incorrect, 'independent': _w_independent,
    'indirect': _w_indirect, 'inefficient': _w_inefficient,
    'informal': _w_informal, 'insane': _w_insane,
    'insecure': _w_insecure, 'irrelevant': _w_irrelevant,
    'irresponsible': _w_irresponsible,
    'diagram': _w_diagram, 'dialogue': _w_dialogue,
    'diameter': _w_diameter, 'diachronic': _w_diachronic,
    'diacritic': _w_diacritic, 'diadem': _w_diadem,
    'diagnosis': _w_diagnosis, 'diagonal': _w_diagonal,
    'diagonally': _w_diagonally, 'dialect': _w_dialect,
    'diapason': _w_diapason, 'diaphanous': _w_diaphanous,
    'diaphragm': _w_diaphragm, 'diarrhea': _w_diarrhea,
    'diastole': _w_diastole, 'diathermy': _w_diathermy,
    'diatom': _w_diatom, 'diatonic': _w_diatonic,
    'diatribe': _w_diatribe, 'diocesan': _w_diocesan,
    'dioptic': _w_dioptic, 'diuretic': _w_diuretic,
    'epicenter': _w_epicenter, 'epidemic': _w_epidemic,
    'episode': _w_episode, 'epidermis': _w_epidermis,
    'epigram': _w_epigram, 'epigraph': _w_epigraph,
    'epilepsy': _w_epilepsy, 'epilogue': _w_epilogue,
    'epiphany': _w_epiphany, 'epitaph': _w_epitaph,
    'epitome': _w_epitome,
    'parachute': _w_parachute, 'paragraph': _w_paragraph,
    'parallel': _w_parallel, 'paradigm': _w_paradigm,
    'paradox': _w_paradox, 'paralegal': _w_paralegal,
    'paralyze': _w_paralyze, 'paramedic': _w_paramedic,
    'paranormal': _w_paranormal, 'parapet': _w_parapet,
    'paraphrase': _w_paraphrase, 'parasite': _w_parasite,
    'parasol': _w_parasol,
    'metabolism': _w_metabolism, 'metamorphosis': _w_metamorphosis,
    'metaphor': _w_metaphor, 'metabolic': _w_metabolic,
    'metacognition': _w_metacognition, 'metadata': _w_metadata,
    'metalanguage': _w_metalanguage, 'metamorphose': _w_metamorphose,
    'metaphorical': _w_metaphorical, 'metaphysics': _w_metaphysics,
    'metastasis': _w_metastasis, 'metaverse': _w_metaverse,
    'analysis': _w_analysis, 'analyze': _w_analyze,
    'anatomy': _w_anatomy, 'anabasis': _w_anabasis,
    'anachronism': _w_anachronism, 'anagram': _w_anagram,
    'analog': _w_analog, 'analogy': _w_analogy,
    'apology': _w_apology, 'apostle': _w_apostle,
    'apocalypse': _w_apocalypse, 'apocryphal': _w_apocryphal,
    'apogee': _w_apogee, 'apostrophe': _w_apostrophe,
    'apotheosis': _w_apotheosis,
    'prefix-grade2-in': _p_prefix_grade2_in,
    'prefix-grade2-dia': _p_prefix_grade2_dia,
    'prefix-grade2-epi': _p_prefix_grade2_epi,
    'prefix-grade2-para': _p_prefix_grade2_para,
    'prefix-grade2-meta': _p_prefix_grade2_meta,
    'prefix-grade2-ana': _p_prefix_grade2_ana,
    'prefix-grade2-apo': _p_prefix_grade2_apo,
}
