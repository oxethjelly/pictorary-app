#!/usr/bin/env python3
"""Pictograms for Pictorary — Batch 8 Run 8G: 語根ショート4本
spect / dict / ject / port (60 words + 4 thumbnails).

Style: same flat pictogram style as picto_v21_run1 (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
the star() helper is not imported; small gold dots / plus marks are
used as accents instead.

Meanings follow tools/batch8-run7-clean.json (meaning / how /
example / note). Hard-to-picture abstract words use a simple
concrete symbol, object or diagram/arrow motif, never blank.
Near-synonyms are drawn differently (see the comment on each fn).

Each fn(d, cx, cy, s): draws one meaning-picture centred at (cx, cy).
s is the half-width unit; the picture spans roughly cx +/- 1.6*s.

NOTE: dictionary / project / transport / export already have PNGs
in assets/pictos/ from earlier packs. They are still registered in
PICTOS here (the run's word list), but render_v22_run7.py skips
existing files and never overwrites them.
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


def _syringe(d, cx, cy, s, angle=-45, color=WHITE):
    """A syringe pointing along `angle` degrees (tip at the far end)."""
    a = math.radians(angle)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    # barrel: from base (cx,cy) to tip end
    bx, by = cx + ux * 0.55 * s, cy + uy * 0.55 * s
    d.polygon([(cx + px * 0.22 * s, cy + py * 0.22 * s),
               (bx + px * 0.22 * s, by + py * 0.22 * s),
               (bx - px * 0.22 * s, by - py * 0.22 * s),
               (cx - px * 0.22 * s, cy - py * 0.22 * s)], fill=color)
    # liquid inside the barrel
    d.line([(cx + ux * 0.1 * s, cy + uy * 0.1 * s),
            (bx - ux * 0.12 * s, by - uy * 0.12 * s)], fill=SKY, width=8)
    # needle
    d.line([(bx, by), (bx + ux * 0.45 * s, by + uy * 0.45 * s)],
           fill=color, width=6)
    # plunger at the back
    hx, hy = cx - ux * 0.15 * s, cy - uy * 0.15 * s
    d.line([(hx + px * 0.3 * s, hy + py * 0.3 * s),
            (hx - px * 0.3 * s, hy - py * 0.3 * s)], fill=GOLD, width=8)
    d.line([(hx, hy), (cx - ux * 0.05 * s, cy - uy * 0.05 * s)],
           fill=color, width=7)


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


def _truck(d, cx, cy, s, color=WHITE):
    """A delivery truck: cargo box + cab + two wheels."""
    d.rectangle([cx - 1.0 * s, cy - 0.55 * s, cx + 0.25 * s, cy + 0.45 * s],
                fill=color)
    d.polygon([(cx + 0.25 * s, cy - 0.25 * s), (cx + 0.75 * s, cy - 0.25 * s),
               (cx + 1.0 * s, cy + 0.45 * s), (cx + 0.25 * s, cy + 0.45 * s)],
              fill=color)
    d.rectangle([cx + 0.35 * s, cy - 0.15 * s, cx + 0.65 * s, cy + 0.1 * s],
                fill=SKY)
    wheel(d, cx - 0.6 * s, cy + 0.6 * s, 0.28 * s)
    wheel(d, cx + 0.6 * s, cy + 0.6 * s, 0.28 * s)


# ------------------------------------------------------------------ spect
def _w_inspect(d, cx, cy, s):
    # 調べる: a document under a magnifier, checked off
    doc(d, cx - 0.25 * s, cy + 0.1 * s, 0.7 * s)
    mag(d, cx + 0.7 * s, cy - 0.5 * s, 0.45 * s)
    check(d, cx - 0.25 * s, cy + 0.45 * s, 0.28 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_expect(d, cx, cy, s):
    # 期待する: a figure looking out toward the rising sun
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.25 * s, 0.65 * s)
    sun(d, cx + 0.75 * s, cy - 0.55 * s, 0.3 * s)
    arrow_right(d, cx + 0.0 * s, cx + 0.55 * s, cy - 0.35 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_respect(d, cx, cy, s):
    # 尊敬する: a figure bowing slightly toward a heart
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.65 * s)
    heart(d, cx + 0.65 * s, cy - 0.4 * s, 0.35 * s, RED)
    _dot(d, cx + 0.65 * s, cy + 0.55 * s, 0.12 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aspect(d, cx, cy, s):
    # 側面: one face of a cube picked out in gold, seen by an eye
    d.rectangle([cx - 0.7 * s, cy - 0.7 * s, cx + 0.7 * s, cy + 0.7 * s],
                outline=WHITE, width=7)
    d.rectangle([cx - 0.7 * s, cy - 0.7 * s, cx, cy + 0.7 * s], fill=GOLD)
    d.line([(cx, cy - 0.7 * s), (cx, cy + 0.7 * s)], fill=NAVY, width=5)
    eye(d, cx + 0.75 * s, cy - 0.75 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_perspective(d, cx, cy, s):
    # 観点: an eye and sight-lines converging on one vanishing point
    eye(d, cx - 0.55 * s, cy - 0.1 * s, 0.5 * s)
    _dot(d, cx + 0.85 * s, cy - 0.1 * s, 0.12 * s, RED)
    d.line([(cx - 0.1 * s, cy - 0.5 * s), (cx + 0.85 * s, cy - 0.1 * s)],
           fill=GOLD, width=6)
    d.line([(cx - 0.1 * s, cy + 0.3 * s), (cx + 0.85 * s, cy - 0.1 * s)],
           fill=GOLD, width=6)
    d.line([(cx - 0.1 * s, cy - 0.1 * s), (cx + 0.85 * s, cy - 0.1 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_suspect(d, cx, cy, s):
    # 疑う: a figure peeking out from behind a box, eye narrowed
    box(d, cx - 0.35 * s, cy + 0.15 * s, 0.65 * s, SKY)
    figure(d, cx + 0.55 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    _frown(d, cx + 0.55 * s, cy + 0.2 * s, 0.6 * s)
    eye(d, cx + 0.55 * s, cy - 0.75 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_spectator(d, cx, cy, s):
    # 観客: a crowd watching, one big eye above them
    fig3(d, cx, cy + 0.35 * s, 0.6 * s)
    eye(d, cx, cy - 0.7 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_spectacle(d, cx, cy, s):
    # 光景: fireworks bursting over a watching eye
    for a in (15, 60, 105, 150, 195, 240, 285, 330):
        r = math.radians(a)
        col = (GOLD, RED, SKY)[(a // 45) % 3]
        d.line([(cx + 0.35 * s * math.cos(r), cy - 0.1 * s + 0.35 * s * math.sin(r)),
                (cx + 0.85 * s * math.cos(r), cy - 0.1 * s + 0.85 * s * math.sin(r))],
               fill=col, width=7)
    _dot(d, cx, cy - 0.1 * s, 0.16 * s, GOLD)
    eye(d, cx, cy + 0.75 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_spectrum(d, cx, cy, s):
    # スペクトル: a prism splitting light into a rainbow band
    d.polygon([(cx - 0.85 * s, cy + 0.55 * s), (cx - 0.35 * s, cy - 0.55 * s),
               (cx + 0.15 * s, cy + 0.55 * s)], fill=SKY)
    for i, col in enumerate((RED, ORANGE, GOLD, GREEN, SKY)):
        r = 0.55 * s + i * 0.16 * s
        d.arc([cx + 0.35 * s - r, cy + 0.55 * s - r,
               cx + 0.35 * s + r, cy + 0.55 * s + r],
              start=270, end=90, fill=col, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_circumspect(d, cx, cy, s):
    # 用心深い: an eye ringed by a careful look-all-around arrow
    eye(d, cx, cy, 0.55 * s)
    d.arc([cx - 1.0 * s, cy - 1.0 * s, cx + 1.0 * s, cy + 1.0 * s],
          start=200, end=110, fill=GOLD, width=8)
    d.polygon([(cx + 0.85 * s, cy - 0.75 * s), (cx + 0.35 * s, cy - 0.55 * s),
               (cx + 0.95 * s, cy - 0.25 * s)], fill=GOLD)
    check(d, cx + 0.75 * s, cy + 0.7 * s, 0.25 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_speculate(d, cx, cy, s):
    # 推測する: a figure thinking, bulb + thought dots above
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    bulb(d, cx + 0.6 * s, cy - 0.45 * s, 0.4 * s)
    dots(d, cx + 0.6 * s, cy + 0.35 * s, 0.25 * s, 3, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_specimen(d, cx, cy, s):
    # 標本: a plant sample kept in a bottle
    bottle(d, cx - 0.1 * s, cy + 0.1 * s, 0.75 * s)
    sprout(d, cx - 0.1 * s, cy + 0.15 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_spectacular(d, cx, cy, s):
    # 壮観な: a big sunset over mountains
    sun(d, cx, cy - 0.45 * s, 0.45 * s)
    for a in (200, 225, 250, 290, 315, 340):
        r = math.radians(a)
        d.line([(cx + 0.6 * s * math.cos(r), cy - 0.45 * s + 0.6 * s * math.sin(r)),
                (cx + 0.9 * s * math.cos(r), cy - 0.45 * s + 0.9 * s * math.sin(r))],
               fill=GOLD, width=6)
    d.polygon([(cx - 1.05 * s, cy + 0.85 * s), (cx - 0.45 * s, cy + 0.1 * s),
               (cx + 0.15 * s, cy + 0.85 * s)], fill=WHITE)
    d.polygon([(cx - 0.15 * s, cy + 0.85 * s), (cx + 0.45 * s, cy + 0.1 * s),
               (cx + 1.05 * s, cy + 0.85 * s)], fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_conspicuous(d, cx, cy, s):
    # 目立つ: a big red sign board that an eye cannot miss
    sign_board(d, cx, cy + 0.2 * s, 0.75 * s, RED)
    _dot(d, cx, cy - 0.05 * s, 0.18 * s, RED)
    eye(d, cx + 0.75 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_expectation(d, cx, cy, s):
    # 期待: a figure waiting with a clock, sun ahead
    # (expect is the outward look; expectation is the waiting)
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.6 * s)
    clock(d, cx + 0.55 * s, cy - 0.45 * s, 0.4 * s)
    sun(d, cx + 0.65 * s, cy + 0.6 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_inspection(d, cx, cy, s):
    # 検査: a clipboard with a green check, magnifier beside it
    # (inspect is doc + magnifier; inspection is the checked clipboard)
    clipboard(d, cx - 0.3 * s, cy + 0.1 * s, 0.7 * s)
    check(d, cx - 0.3 * s, cy + 0.1 * s, 0.35 * s, GREEN)
    mag(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_suspicious(d, cx, cy, s):
    # 疑わしい: a bag under an eye, marked with a red X
    # (suspect is a peeking figure; suspicious is the object itself)
    bag(d, cx - 0.15 * s, cy + 0.15 * s, 0.7 * s, SKY)
    eye(d, cx + 0.7 * s, cy - 0.6 * s, 0.3 * s)
    redx(d, cx + 0.7 * s, cy + 0.6 * s, 0.28 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ dict
def _w_predict(d, cx, cy, s):
    # 予測する: an eye looking ahead along an arrow to the sun
    eye(d, cx - 0.55 * s, cy - 0.1 * s, 0.5 * s)
    arrow_right(d, cx - 0.05 * s, cx + 0.55 * s, cy - 0.1 * s, GOLD, 8)
    sun(d, cx + 0.85 * s, cy - 0.1 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx, cy + 0.85 * s, 0.09 * s, SKY)


def _w_dictionary(d, cx, cy, s):
    # 辞書: an open book under a magnifier
    # (PNG already exists from an earlier pack; kept for the registry)
    book(d, cx - 0.2 * s, cy + 0.15 * s, 0.7 * s)
    mag(d, cx + 0.7 * s, cy - 0.55 * s, 0.42 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dictate(d, cx, cy, s):
    # 口述する: a figure speaking through a megaphone at a document
    figure(d, cx - 0.6 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    megaphone(d, cx + 0.25 * s, cy - 0.4 * s, 0.4 * s)
    doc(d, cx + 0.55 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_predictable(d, cx, cy, s):
    # 予測可能な: a clock with a loop arrow going round and round
    clock(d, cx - 0.15 * s, cy + 0.05 * s, 0.6 * s)
    d.arc([cx - 1.0 * s, cy - 1.0 * s, cx + 0.9 * s, cy + 0.9 * s],
          start=300, end=210, fill=GOLD, width=8)
    d.polygon([(cx + 0.75 * s, cy - 0.75 * s), (cx + 0.35 * s, cy - 0.55 * s),
               (cx + 0.9 * s, cy - 0.3 * s)], fill=GOLD)
    check(d, cx + 0.8 * s, cy + 0.7 * s, 0.25 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_addicted(d, cx, cy, s):
    # 中毒になった: a figure locked onto a phone
    figure(d, cx - 0.45 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    _frown(d, cx - 0.45 * s, cy + 0.2 * s, 0.6 * s)
    phone(d, cx + 0.6 * s, cy - 0.1 * s, 0.5 * s)
    lock(d, cx + 0.65 * s, cy + 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_verdict(d, cx, cy, s):
    # 評決: the scales of justice with a green check
    scale(d, cx - 0.1 * s, cy + 0.05 * s, 0.7 * s)
    check(d, cx + 0.8 * s, cy + 0.65 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dictator(d, cx, cy, s):
    # 独裁者: a crowned figure barking orders through a megaphone
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _frown(d, cx - 0.35 * s, cy + 0.25 * s, 0.65 * s)
    _crown(d, cx - 0.35 * s, cy - 0.75 * s, 0.35 * s)
    megaphone(d, cx + 0.65 * s, cy - 0.3 * s, 0.4 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_diction(d, cx, cy, s):
    # 言葉遣い: a clear speech bubble, checked
    speech(d, cx - 0.15 * s, cy - 0.15 * s, 0.7 * s)
    check(d, cx + 0.7 * s, cy + 0.6 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_indict(d, cx, cy, s):
    # 起訴する: a formal charge document stamped with a red X
    doc(d, cx - 0.2 * s, cy + 0.05 * s, 0.7 * s)
    redx(d, cx + 0.65 * s, cy - 0.55 * s, 0.32 * s, RED, 12)
    scale(d, cx + 0.7 * s, cy + 0.6 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_edict(d, cx, cy, s):
    # 布告: a royal proclamation — document + crown + gold seal
    doc(d, cx - 0.15 * s, cy + 0.1 * s, 0.7 * s)
    _crown(d, cx + 0.7 * s, cy - 0.65 * s, 0.35 * s)
    _dot(d, cx - 0.15 * s, cy + 0.55 * s, 0.18 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dictation(d, cx, cy, s):
    # 書き取り: a pencil writing down what is dictated
    doc(d, cx - 0.25 * s, cy + 0.1 * s, 0.7 * s)
    pencil(d, cx + 0.65 * s, cy - 0.35 * s, 0.45 * s)
    check(d, cx - 0.25 * s, cy + 0.55 * s, 0.28 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ ject
def _w_project(d, cx, cy, s):
    # 計画する: a plan clipboard with a rising arrow and a flag
    # (PNG already exists from the pro pack; kept for the registry)
    clipboard(d, cx - 0.3 * s, cy + 0.1 * s, 0.7 * s)
    arrow_up(d, cx + 0.6 * s, cy + 0.4 * s, cy - 0.7 * s, GREEN, 9)
    flag(d, cx + 0.75 * s, cy + 0.55 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_reject(d, cx, cy, s):
    # 拒否する: a box thrown back, marked with a red X
    box(d, cx + 0.1 * s, cy + 0.1 * s, 0.6 * s)
    redx(d, cx + 0.1 * s, cy + 0.1 * s, 0.3 * s, RED, 12)
    arrow_left(d, cx - 1.05 * s, cx - 0.55 * s, cy - 0.6 * s, GOLD, 9)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_inject(d, cx, cy, s):
    # 注射する: a syringe going into an arm
    d.rounded_rectangle([cx - 1.0 * s, cy + 0.35 * s, cx + 0.1 * s,
                         cy + 0.85 * s], radius=int(0.15 * s), fill=WHITE)
    _syringe(d, cx + 0.35 * s, cy - 0.35 * s, 0.55 * s, angle=45)
    drop(d, cx + 0.85 * s, cy + 0.6 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_eject(d, cx, cy, s):
    # 排出する: a disc popping up out of a box
    box(d, cx, cy + 0.35 * s, 0.65 * s)
    d.ellipse([cx - 0.35 * s, cy - 0.85 * s, cx + 0.35 * s, cy - 0.15 * s],
              fill=SKY)
    d.ellipse([cx - 0.35 * s, cy - 0.85 * s, cx + 0.35 * s, cy - 0.15 * s],
              outline=WHITE, width=5)
    _dot(d, cx, cy - 0.5 * s, 0.09 * s, NAVY)
    arrow_up(d, cx + 0.85 * s, cy + 0.3 * s, cy - 0.7 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_trajectory(d, cx, cy, s):
    # 弾道: a rocket flying along a dotted arc
    d.arc([cx - 1.1 * s, cy - 0.9 * s, cx + 1.1 * s, cy + 1.1 * s],
          start=200, end=340, fill=GOLD, width=7)
    for t in (0.15, 0.35, 0.55, 0.75):
        a = math.radians(200 + t * 140)
        _dot(d, cx + 1.1 * s * math.cos(a), cy + 0.1 * s + 1.0 * s * math.sin(a),
             0.07 * s, SKY)
    _rocket(d, cx + 0.75 * s, cy - 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_interject(d, cx, cy, s):
    # 差し挟む: a speech bubble dropped between two talking figures
    fig2(d, cx, cy + 0.35 * s, 0.55 * s)
    _bubble(d, cx, cy - 0.65 * s, 0.45 * s, GOLD)
    dots(d, cx, cy - 0.65 * s, 0.2 * s, 3, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_deject(d, cx, cy, s):
    # 落胆させる: a downcast figure under a down arrow
    figure(d, cx, cy + 0.25 * s, 0.65 * s, WHITE)
    _frown(d, cx, cy + 0.25 * s, 0.65 * s)
    arrow_down(d, cx + 0.85 * s, cy - 0.7 * s, cy + 0.4 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_conjecture(d, cx, cy, s):
    # 推測: two thought arrows meeting at a bulb
    arrow_right(d, cx - 1.05 * s, cx - 0.35 * s, cy - 0.5 * s, SKY, 7)
    arrow_left(d, cx + 1.05 * s, cx + 0.35 * s, cy - 0.5 * s, SKY, 7)
    bulb(d, cx, cy + 0.15 * s, 0.5 * s)
    dots(d, cx, cy + 0.75 * s, 0.22 * s, 3, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_adjective(d, cx, cy, s):
    # 形容詞: a book (noun) with a gold tag attached to it
    book(d, cx - 0.15 * s, cy + 0.15 * s, 0.7 * s)
    d.rectangle([cx - 0.85 * s, cy - 0.85 * s, cx + 0.15 * s, cy - 0.45 * s],
                fill=GOLD)
    d.line([(cx - 0.85 * s, cy - 0.45 * s), (cx + 0.15 * s, cy - 0.45 * s)],
           fill=NAVY, width=5)
    pencil(d, cx + 0.8 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_rejection(d, cx, cy, s):
    # 拒否: a letter sent back, stamped with a red X
    # (reject is a thrown box; rejection is the returned letter)
    envelope(d, cx - 0.1 * s, cy + 0.05 * s, 0.7 * s)
    redx(d, cx + 0.7 * s, cy - 0.55 * s, 0.3 * s, RED, 12)
    arrow_left(d, cx - 1.0 * s, cx - 0.5 * s, cy + 0.75 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_projection(d, cx, cy, s):
    # 投影: a projector throwing a beam onto a screen
    d.rectangle([cx - 1.0 * s, cy - 0.5 * s, cx - 0.4 * s, cy + 0.1 * s],
                fill=WHITE)
    d.polygon([(cx - 0.4 * s, cy - 0.5 * s), (cx + 0.9 * s, cy - 0.85 * s),
               (cx + 0.9 * s, cy + 0.45 * s), (cx - 0.4 * s, cy + 0.1 * s)],
              fill=GOLD)
    d.rectangle([cx + 0.9 * s, cy - 0.85 * s, cx + 1.05 * s, cy + 0.45 * s],
                fill=WHITE)
    sun(d, cx + 0.25 * s, cy - 0.2 * s, 0.18 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_injection(d, cx, cy, s):
    # 注射: a syringe with its medicine bottle and a drop
    # (inject is the act on an arm; injection is the dose itself)
    _syringe(d, cx - 0.3 * s, cy - 0.1 * s, 0.6 * s, angle=-45)
    bottle(d, cx + 0.75 * s, cy + 0.45 * s, 0.4 * s)
    drop(d, cx + 0.75 * s, cy - 0.55 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ejection(d, cx, cy, s):
    # 放出: flames and sparks bursting out in all directions
    # (eject is one disc out of a box; ejection is the burst itself)
    flame(d, cx, cy + 0.1 * s, 0.6 * s)
    for a in (30, 90, 150, 210, 270, 330):
        r = math.radians(a)
        d.line([(cx + 0.7 * s * math.cos(r), cy + 0.1 * s + 0.7 * s * math.sin(r)),
                (cx + 1.05 * s * math.cos(r), cy + 0.1 * s + 1.05 * s * math.sin(r))],
               fill=GOLD, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ port
def _w_transport(d, cx, cy, s):
    # 輸送する: a loaded truck on the road
    # (PNG already exists from the trans pack; kept for the registry)
    _truck(d, cx, cy + 0.1 * s, 0.7 * s)
    road_h(d, cx, cy + 0.75 * s, 0.5 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_import(d, cx, cy, s):
    # 輸入する: a box coming in from abroad (globe + in-arrow)
    globe(d, cx - 0.55 * s, cy - 0.5 * s, 0.4 * s)
    in_a(d, cx + 0.2 * s, cy + 0.2 * s, 0.6 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_export(d, cx, cy, s):
    # 輸出する: a box going out to a ship
    # (PNG already exists from the ex pack; kept for the registry)
    out_a(d, cx - 0.2 * s, cy - 0.2 * s, 0.6 * s)
    ship(d, cx + 0.45 * s, cy + 0.55 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_airport(d, cx, cy, s):
    # 空港: a plane over the runway, terminal behind
    buildings(d, cx - 0.55 * s, cy + 0.45 * s, 0.45 * s)
    plane(d, cx + 0.15 * s, cy - 0.35 * s, 0.6 * s)
    road_h(d, cx, cy + 0.75 * s, 0.5 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_passport(d, cx, cy, s):
    # パスポート: a booklet with a globe on the cover, checked
    d.rectangle([cx - 0.6 * s, cy - 0.9 * s, cx + 0.6 * s, cy + 0.9 * s],
                fill=RED)
    d.rectangle([cx - 0.6 * s, cy - 0.9 * s, cx + 0.6 * s, cy + 0.9 * s],
                outline=GOLD, width=6)
    globe(d, cx, cy - 0.25 * s, 0.35 * s)
    d.line([(cx - 0.4 * s, cy + 0.45 * s), (cx + 0.4 * s, cy + 0.45 * s)],
           fill=GOLD, width=6)
    d.line([(cx - 0.4 * s, cy + 0.65 * s), (cx + 0.4 * s, cy + 0.65 * s)],
           fill=GOLD, width=6)
    check(d, cx + 0.8 * s, cy + 0.7 * s, 0.28 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_portfolio(d, cx, cy, s):
    # 作品集: a bag of pictures — a photo and a pencil beside it
    bag(d, cx - 0.35 * s, cy + 0.2 * s, 0.65 * s)
    photo(d, cx + 0.6 * s, cy - 0.45 * s, 0.4 * s)
    pencil(d, cx + 0.65 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_porter(d, cx, cy, s):
    # ポーター: a figure carrying a bag and a box
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.2 * s, 0.65 * s)
    bag(d, cx + 0.55 * s, cy + 0.3 * s, 0.45 * s)
    box(d, cx + 0.6 * s, cy - 0.65 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_deport(d, cx, cy, s):
    # 国外追放する: a figure sent away on a plane, arrow out
    figure(d, cx - 0.55 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _frown(d, cx - 0.55 * s, cy + 0.3 * s, 0.6 * s)
    arrow_left(d, cx - 0.35 * s, cx + 0.35 * s, cy - 0.5 * s, RED, 9)
    plane(d, cx + 0.65 * s, cy - 0.5 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_report(d, cx, cy, s):
    # 報告する: one figure handing a document to another
    figure(d, cx - 0.65 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    figure(d, cx + 0.65 * s, cy + 0.2 * s, 0.6 * s, SKY)
    doc(d, cx, cy - 0.45 * s, 0.4 * s)
    arrow_right(d, cx - 0.15 * s, cx + 0.3 * s, cy + 0.55 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_support(d, cx, cy, s):
    # 支える: a figure holding a heavy box up with both arms
    figure(d, cx, cy + 0.3 * s, 0.65 * s, WHITE)
    _arms_up(d, cx, cy + 0.3 * s, 0.65 * s)
    box(d, cx, cy - 0.65 * s, 0.45 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_important(d, cx, cy, s):
    # 重要な: a document with a big red seal and a check
    doc(d, cx - 0.15 * s, cy + 0.05 * s, 0.7 * s)
    _dot(d, cx - 0.15 * s, cy + 0.5 * s, 0.22 * s, RED)
    check(d, cx + 0.7 * s, cy - 0.55 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_port(d, cx, cy, s):
    # 港: a ship at anchor by the harbour buildings
    ship(d, cx - 0.15 * s, cy + 0.1 * s, 0.65 * s)
    buildings(d, cx + 0.75 * s, cy - 0.35 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_teleport(d, cx, cy, s):
    # 瞬間移動する: a figure stepping through a glowing ring
    ring(d, cx, cy - 0.1 * s, 0.85 * s, GOLD, 9)
    figure(d, cx, cy + 0.15 * s, 0.55 * s, WHITE)
    _dot(d, cx - 0.85 * s, cy - 0.75 * s, 0.09 * s, SKY)
    _dot(d, cx + 0.85 * s, cy - 0.75 * s, 0.09 * s, GOLD)
    _dot(d, cx - 0.85 * s, cy + 0.75 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.85 * s, cy + 0.75 * s, 0.09 * s, SKY)
    wind_lines(d, cx, cy + 0.55 * s, 0.3 * s, 1, SKY)


def _w_comport(d, cx, cy, s):
    # 振る舞う: a figure standing tall before a mirror, checked
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.2 * s, 0.65 * s)
    d.rectangle([cx + 0.35 * s, cy - 0.85 * s, cx + 1.0 * s, cy + 0.85 * s],
                outline=SKY, width=7)
    d.ellipse([cx + 0.5 * s, cy - 0.6 * s, cx + 0.85 * s, cy - 0.25 * s],
              fill=SKY)
    check(d, cx + 0.68 * s, cy + 0.45 * s, 0.25 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_purport(d, cx, cy, s):
    # 趣旨: a letter whose main point is a bright bulb
    doc(d, cx - 0.3 * s, cy + 0.1 * s, 0.65 * s)
    arrow_right(d, cx + 0.3 * s, cx + 0.6 * s, cy - 0.3 * s, GOLD, 7)
    bulb(d, cx + 0.85 * s, cy - 0.3 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_importation(d, cx, cy, s):
    # 輸入: a stack of boxes coming in (in-arrow)
    # (import is one box + in-arrow; importation is the stacked trade)
    box(d, cx - 0.1 * s, cy + 0.55 * s, 0.55 * s)
    box(d, cx - 0.1 * s, cy - 0.15 * s, 0.55 * s, SKY)
    box(d, cx - 0.1 * s, cy - 0.85 * s, 0.55 * s)
    in_a(d, cx + 0.75 * s, cy - 0.5 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_exportation(d, cx, cy, s):
    # 輸出: a stack of boxes going out (out-arrow)
    box(d, cx - 0.1 * s, cy + 0.55 * s, 0.55 * s)
    box(d, cx - 0.1 * s, cy - 0.15 * s, 0.55 * s, SKY)
    box(d, cx - 0.1 * s, cy - 0.85 * s, 0.55 * s)
    out_a(d, cx + 0.75 * s, cy - 0.5 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_transportation(d, cx, cy, s):
    # 交通機関: a train and a car sharing one road
    # (transport is one truck; transportation is the whole system)
    train(d, cx - 0.4 * s, cy - 0.25 * s, 0.55 * s)
    car(d, cx + 0.45 * s, cy + 0.45 * s, 0.45 * s, SKY)
    road_h(d, cx, cy + 0.8 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_portage(d, cx, cy, s):
    # 運搬: a figure carrying a boat on the shoulders
    figure(d, cx, cy + 0.35 * s, 0.6 * s, WHITE)
    _arms_up(d, cx, cy + 0.35 * s, 0.6 * s)
    boat(d, cx, cy - 0.65 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_spect(d, cx, cy, s):
    """spect- thumbnail: a big eye."""
    eye(d, cx, cy, 0.85 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_dict(d, cx, cy, s):
    """dict- thumbnail: a speech bubble over a document."""
    speech(d, cx - 0.15 * s, cy - 0.35 * s, 0.6 * s)
    doc(d, cx + 0.35 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_ject(d, cx, cy, s):
    """ject- thumbnail: a ball thrown along an arc."""
    d.arc([cx - 1.0 * s, cy - 0.9 * s, cx + 1.0 * s, cy + 0.9 * s],
          start=200, end=340, fill=GOLD, width=9)
    d.polygon([(cx + 0.85 * s, cy - 0.75 * s), (cx + 0.45 * s, cy - 0.55 * s),
               (cx + 0.95 * s, cy - 0.25 * s)], fill=GOLD)
    _dot(d, cx - 0.75 * s, cy + 0.35 * s, 0.22 * s, SKY)
    _dot(d, cx + 0.75 * s, cy - 0.55 * s, 0.16 * s, RED)


def _p_prefix_port(d, cx, cy, s):
    """port- thumbnail: a ship carrying a box."""
    ship(d, cx - 0.1 * s, cy + 0.15 * s, 0.6 * s)
    box(d, cx + 0.55 * s, cy - 0.55 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ registry
PICTOS = {
    'inspect': _w_inspect, 'expect': _w_expect, 'respect': _w_respect,
    'aspect': _w_aspect, 'perspective': _w_perspective,
    'suspect': _w_suspect, 'spectator': _w_spectator,
    'spectacle': _w_spectacle, 'spectrum': _w_spectrum,
    'circumspect': _w_circumspect, 'speculate': _w_speculate,
    'specimen': _w_specimen, 'spectacular': _w_spectacular,
    'conspicuous': _w_conspicuous, 'expectation': _w_expectation,
    'inspection': _w_inspection, 'suspicious': _w_suspicious,
    'predict': _w_predict, 'dictionary': _w_dictionary,
    'dictate': _w_dictate, 'predictable': _w_predictable,
    'addicted': _w_addicted, 'verdict': _w_verdict,
    'dictator': _w_dictator, 'diction': _w_diction,
    'indict': _w_indict, 'edict': _w_edict, 'dictation': _w_dictation,
    'project': _w_project, 'reject': _w_reject, 'inject': _w_inject,
    'eject': _w_eject, 'trajectory': _w_trajectory,
    'interject': _w_interject, 'deject': _w_deject,
    'conjecture': _w_conjecture, 'adjective': _w_adjective,
    'rejection': _w_rejection, 'projection': _w_projection,
    'injection': _w_injection, 'ejection': _w_ejection,
    'transport': _w_transport, 'import': _w_import,
    'export': _w_export, 'airport': _w_airport,
    'passport': _w_passport, 'portfolio': _w_portfolio,
    'porter': _w_porter, 'deport': _w_deport, 'report': _w_report,
    'support': _w_support, 'important': _w_important,
    'port': _w_port, 'teleport': _w_teleport, 'comport': _w_comport,
    'purport': _w_purport, 'importation': _w_importation,
    'exportation': _w_exportation, 'transportation': _w_transportation,
    'portage': _w_portage,
    'prefix-spect': _p_prefix_spect, 'prefix-dict': _p_prefix_dict,
    'prefix-ject': _p_prefix_ject, 'prefix-port': _p_prefix_port,
}
