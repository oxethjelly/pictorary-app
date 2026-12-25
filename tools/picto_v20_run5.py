#!/usr/bin/env python3
"""Pictograms for Pictorary — Batch 6 suffixes, Run 6E (Group 6E):
pre1-ette, pre1-ics, pre1-let, pre1-like, pre1-ling, pre1-oid,
pre1-wise (151 words + 7 thumbnails).

Style: same flat pictogram style as picto_v19_pre1_a
(navy + gold/white/sky/red/green/orange, faceless, no busy
background). Reuses picto_v12's helpers and the video module's
primitives (P.*). Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23): the star() helper
is not imported; small gold dots / plus marks are used as accents
instead. 'starlike' is drawn as a five-petal flower (petal ellipses,
never a star polygon); 'starlet' as a figure in a spotlight ring.

Meanings follow tools/batch6-run5-clean.json (video + added words).
Abstract / technical words are drawn as symbolic core-meaning
pictures (see comments).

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


def _bubble(d, cx, cy, s, color=WHITE):
    d.ellipse([cx - 0.55 * s, cy - 0.45 * s, cx + 0.55 * s, cy + 0.45 * s],
              outline=color, width=6)
    d.polygon([(cx - 0.3 * s, cy + 0.35 * s), (cx - 0.55 * s, cy + 0.8 * s),
               (cx + 0.05 * s, cy + 0.42 * s)], outline=color, width=5)


def _bolt(d, cx, cy, s, color=GOLD):
    d.polygon([(cx - 0.15 * s, cy - 0.55 * s), (cx + 0.3 * s, cy - 0.55 * s),
               (cx + 0.05 * s, cy - 0.05 * s), (cx + 0.35 * s, cy - 0.05 * s),
               (cx - 0.25 * s, cy + 0.55 * s), (cx - 0.02 * s, cy + 0.05 * s),
               (cx - 0.3 * s, cy + 0.05 * s)], fill=color)


def _plus(d, cx, cy, s, color=GOLD, w=10):
    d.line([(cx - 0.5 * s, cy), (cx + 0.5 * s, cy)], fill=color, width=w)
    d.line([(cx, cy - 0.5 * s), (cx, cy + 0.5 * s)], fill=color, width=w)


def _flower(d, cx, cy, s, petal=SKY, center=GOLD):
    """Five-petal flower: petal ellipses around a centre (no star)."""
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5
        px = cx + 0.45 * s * math.cos(a)
        py = cy + 0.45 * s * math.sin(a)
        d.ellipse([px - 0.28 * s, py - 0.28 * s, px + 0.28 * s,
                   py + 0.28 * s], fill=petal)
    _dot(d, cx, cy, 0.22 * s, center)


def _bird(d, cx, cy, s, color=WHITE):
    """Small side-on bird: round body, wing, beak, tail."""
    d.ellipse([cx - 0.7 * s, cy - 0.45 * s, cx + 0.7 * s, cy + 0.55 * s],
              fill=color)
    d.ellipse([cx - 0.35 * s, cy - 0.25 * s, cx + 0.35 * s, cy + 0.25 * s],
              fill=SKY)
    d.polygon([(cx + 0.6 * s, cy - 0.15 * s), (cx + 1.05 * s, cy),
               (cx + 0.6 * s, cy + 0.15 * s)], fill=GOLD)
    d.line([(cx - 0.6 * s, cy + 0.2 * s), (cx - 1.0 * s, cy + 0.55 * s)],
           fill=color, width=7)
    _dot(d, cx + 0.35 * s, cy - 0.2 * s, 0.07 * s, NAVY)
    d.line([(cx - 0.25 * s, cy + 0.55 * s), (cx - 0.25 * s, cy + 0.9 * s)],
           fill=color, width=6)
    d.line([(cx + 0.25 * s, cy + 0.55 * s), (cx + 0.25 * s, cy + 0.9 * s)],
           fill=color, width=6)


def _cat(d, cx, cy, s, color=WHITE):
    """Sitting cat: body, head, two ears, tail curve."""
    d.ellipse([cx - 0.55 * s, cy - 0.1 * s, cx + 0.55 * s, cy + 0.9 * s],
              fill=color)
    d.ellipse([cx - 0.4 * s, cy - 0.75 * s, cx + 0.4 * s, cy + 0.05 * s],
              fill=color)
    d.polygon([(cx - 0.35 * s, cy - 0.65 * s), (cx - 0.25 * s, cy - 1.0 * s),
               (cx - 0.05 * s, cy - 0.65 * s)], fill=color)
    d.polygon([(cx + 0.05 * s, cy - 0.65 * s), (cx + 0.25 * s, cy - 1.0 * s),
               (cx + 0.35 * s, cy - 0.65 * s)], fill=color)
    d.arc([cx + 0.3 * s, cy + 0.3 * s, cx + 1.1 * s, cy + 1.0 * s],
          270, 90, fill=color, width=8)
    _dot(d, cx - 0.15 * s, cy - 0.4 * s, 0.06 * s, NAVY)
    _dot(d, cx + 0.15 * s, cy - 0.4 * s, 0.06 * s, NAVY)


def _small_house(d, cx, cy, s, color=WHITE):
    """House smaller than P.house's footprint, for -ette/-let words."""
    house(d, cx, cy, s, color)


def _plate(d, cx, cy, s, color=WHITE):
    d.ellipse([cx - 1.0 * s, cy - 0.35 * s, cx + 1.0 * s, cy + 0.35 * s],
              outline=color, width=7)
    d.ellipse([cx - 0.7 * s, cy - 0.2 * s, cx + 0.7 * s, cy + 0.2 * s],
              outline=color, width=5)


def _clock_arrow(d, cx, cy, s, clockwise=True, color=GOLD):
    """Clock face with a curved direction arrow around it."""
    clock(d, cx, cy, 0.65 * s)
    if clockwise:
        d.arc([cx - 0.95 * s, cy - 0.95 * s, cx + 0.95 * s, cy + 0.95 * s],
              200, 20, fill=color, width=8)
        d.polygon([(cx + 0.95 * s, cy - 0.35 * s), (cx + 0.7 * s, cy - 0.1 * s),
                   (cx + 1.05 * s, cy + 0.05 * s)], fill=color)
    else:
        d.arc([cx - 0.95 * s, cy - 0.95 * s, cx + 0.95 * s, cy + 0.95 * s],
              160, 340, fill=color, width=8)
        d.polygon([(cx - 0.95 * s, cy - 0.35 * s), (cx - 0.7 * s, cy - 0.1 * s),
                   (cx - 1.05 * s, cy + 0.05 * s)], fill=color)


def _bars(d, cx, cy, s, heights=(0.5, 0.9, 0.65), color=WHITE):
    """Three vertical bars (statistics chart)."""
    for i, h in enumerate(heights):
        x = cx + (i - 1) * 0.7 * s
        d.rectangle([x - 0.25 * s, cy + 0.8 * s - h * s, x + 0.25 * s,
                     cy + 0.8 * s], fill=color if i != 1 else GOLD)
    d.line([(cx - 1.1 * s, cy + 0.8 * s), (cx + 1.1 * s, cy + 0.8 * s)],
           fill=color, width=6)


# ------------------------------------------------------------------ -ette video
def _w_cigarette(d, cx, cy, s):
    # a thin white cigarette with a glowing tip and curling smoke
    d.rectangle([cx - 1.0 * s, cy - 0.18 * s, cx + 0.7 * s, cy + 0.18 * s],
                fill=WHITE)
    d.rectangle([cx + 0.7 * s, cy - 0.18 * s, cx + 1.0 * s, cy + 0.18 * s],
                fill=ORANGE)
    pts = []
    for k in range(21):
        t = k / 20
        pts.append((cx + 0.85 * s + 0.15 * s * math.sin(t * math.pi * 3),
                    cy - 0.35 * s - t * 0.7 * s))
    d.line(pts, fill=SKY, width=6, joint='curve')
    _dot(d, cx - 1.0 * s, cy + 0.7 * s, 0.09 * s, GOLD)


def _w_cassette(d, cx, cy, s):
    # a small tape box: rectangle with two reels and a tape line
    d.rectangle([cx - 1.0 * s, cy - 0.6 * s, cx + 1.0 * s, cy + 0.6 * s],
                fill=WHITE)
    ring(d, cx - 0.45 * s, cy, 0.35 * s, NAVY, 7)
    ring(d, cx + 0.45 * s, cy, 0.35 * s, NAVY, 7)
    d.line([(cx - 0.45 * s, cy + 0.35 * s), (cx + 0.45 * s, cy + 0.35 * s)],
           fill=NAVY, width=5)
    d.rectangle([cx - 1.0 * s, cy + 0.6 * s, cx + 1.0 * s, cy + 0.85 * s],
                fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_statuette(d, cx, cy, s):
    # a small statue on a pedestal
    figure(d, cx, cy - 0.15 * s, 0.65 * s, WHITE)
    _smile(d, cx, cy - 0.15 * s, 0.65 * s)
    d.rectangle([cx - 0.55 * s, cy + 0.5 * s, cx + 0.55 * s, cy + 0.9 * s],
                fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ -ette added
def _w_kitchenette(d, cx, cy, s):
    # a tiny kitchen: small house outline + a pot on a stove line
    house(d, cx - 0.15 * s, cy - 0.1 * s, 0.7 * s)
    d.rectangle([cx + 0.55 * s, cy + 0.35 * s, cx + 1.05 * s, cy + 0.75 * s],
                fill=SKY)
    d.ellipse([cx + 0.55 * s, cy + 0.15 * s, cx + 1.05 * s, cy + 0.45 * s],
              fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dinette(d, cx, cy, s):
    # a small dining nook: a little table with two cups
    d.rectangle([cx - 0.9 * s, cy - 0.05 * s, cx + 0.9 * s, cy + 0.2 * s],
                fill=WHITE)
    d.line([(cx - 0.6 * s, cy + 0.2 * s), (cx - 0.6 * s, cy + 0.9 * s)],
           fill=WHITE, width=7)
    d.line([(cx + 0.6 * s, cy + 0.2 * s), (cx + 0.6 * s, cy + 0.9 * s)],
           fill=WHITE, width=7)
    cup(d, cx - 0.4 * s, cy - 0.45 * s, 0.3 * s, GOLD)
    cup(d, cx + 0.4 * s, cy - 0.45 * s, 0.3 * s, SKY)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, RED)


def _w_novelette(d, cx, cy, s):
    # a short novel: a small thin book with a gold bookmark
    book(d, cx, cy - 0.05 * s, 0.7 * s)
    d.rectangle([cx + 0.35 * s, cy - 0.5 * s, cx + 0.55 * s, cy + 0.1 * s],
                fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_launderette(d, cx, cy, s):
    # a coin laundry: a washer box with a round window of waves
    d.rectangle([cx - 0.7 * s, cy - 0.85 * s, cx + 0.7 * s, cy + 0.85 * s],
                fill=WHITE)
    ring(d, cx, cy + 0.1 * s, 0.45 * s, SKY, 8)
    waves(d, cx, cy + 0.1 * s, 0.3 * s, SKY, n=2, w=5)
    coin(d, cx + 0.85 * s, cy - 0.6 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_majorette(d, cx, cy, s):
    # a baton twirler: a figure with a raised baton
    figure(d, cx - 0.1 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.1 * s, cy + 0.3 * s, 0.7 * s)
    d.line([(cx + 0.35 * s, cy - 0.9 * s), (cx + 0.95 * s, cy - 0.3 * s)],
           fill=GOLD, width=8)
    _dot(d, cx + 0.95 * s, cy - 0.3 * s, 0.12 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_usherette(d, cx, cy, s):
    # a woman usher: a figure pointing to a seat
    figure(d, cx - 0.45 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.2 * s, 0.7 * s)
    d.rectangle([cx + 0.45 * s, cy + 0.35 * s, cx + 1.0 * s, cy + 0.85 * s],
                fill=SKY)
    arrow_right(d, cx - 0.05 * s, cx + 0.45 * s, cy - 0.5 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_bachelorette(d, cx, cy, s):
    # a single woman: a figure with a ring and a party dot
    figure(d, cx - 0.2 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.2 * s, 0.75 * s)
    ring(d, cx + 0.75 * s, cy - 0.5 * s, 0.35 * s, GOLD, 8)
    _dot(d, cx + 0.75 * s, cy - 0.85 * s, 0.12 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_brunette(d, cx, cy, s):
    # a woman with chestnut-brown hair: a figure with a brown arc
    figure(d, cx, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx, cy + 0.25 * s, 0.75 * s)
    d.arc([cx - 0.45 * s, cy - 0.75 * s, cx + 0.45 * s, cy + 0.15 * s],
          180, 360, fill=ORANGE, width=12)
    d.line([(cx - 0.45 * s, cy - 0.3 * s), (cx - 0.45 * s, cy + 0.3 * s)],
           fill=ORANGE, width=10)
    d.line([(cx + 0.45 * s, cy - 0.3 * s), (cx + 0.45 * s, cy + 0.3 * s)],
           fill=ORANGE, width=10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_suffragette(d, cx, cy, s):
    # a woman marching for the vote: a figure with a flag
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.3 * s, 0.7 * s)
    flag(d, cx + 0.55 * s, cy - 0.3 * s, 0.6 * s, GOLD)
    d.line([(cx - 1.0 * s, cy + 0.9 * s), (cx + 1.0 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_maisonette(d, cx, cy, s):
    # a two-storey maisonette: a house stacked on a house
    house(d, cx, cy - 0.45 * s, 0.5 * s, SKY)
    house(d, cx, cy + 0.45 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_towelette(d, cx, cy, s):
    # a moist wipe: a small folded towel with a drop
    d.rectangle([cx - 0.85 * s, cy - 0.5 * s, cx + 0.85 * s, cy + 0.5 * s],
                fill=WHITE)
    d.line([(cx - 0.85 * s, cy), (cx + 0.85 * s, cy)], fill=SKY, width=6)
    drop(d, cx + 0.55 * s, cy - 0.75 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_leatherette(d, cx, cy, s):
    # imitation leather: a bag with a stitched tag
    bag(d, cx - 0.15 * s, cy + 0.1 * s, 0.8 * s)
    d.rectangle([cx + 0.55 * s, cy - 0.6 * s, cx + 1.0 * s, cy - 0.1 * s],
                fill=GOLD)
    d.line([(cx + 0.6 * s, cy - 0.35 * s), (cx + 0.95 * s, cy - 0.35 * s)],
           fill=NAVY, width=4)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_flannelette(d, cx, cy, s):
    # flannel-like cotton cloth: folded soft layers
    d.rectangle([cx - 0.95 * s, cy - 0.55 * s, cx + 0.95 * s, cy - 0.05 * s],
                fill=WHITE)
    d.rectangle([cx - 0.95 * s, cy + 0.05 * s, cx + 0.95 * s, cy + 0.55 * s],
                fill=SKY)
    d.line([(cx - 0.95 * s, cy - 0.3 * s), (cx + 0.95 * s, cy - 0.3 * s)],
           fill=NAVY, width=4)
    d.line([(cx - 0.95 * s, cy + 0.3 * s), (cx + 0.95 * s, cy + 0.3 * s)],
           fill=NAVY, width=4)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_rosette(d, cx, cy, s):
    # a rose decoration: a flower with a ribbon tail
    _flower(d, cx, cy - 0.2 * s, 0.7 * s, RED, GOLD)
    d.polygon([(cx - 0.15 * s, cy + 0.4 * s), (cx + 0.15 * s, cy + 0.4 * s),
               (cx + 0.35 * s, cy + 0.95 * s), (cx, cy + 0.75 * s),
               (cx - 0.35 * s, cy + 0.95 * s)], fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_palette(d, cx, cy, s):
    # a painter's palette: an oval with colour dots and a thumb hole
    d.ellipse([cx - 1.0 * s, cy - 0.7 * s, cx + 1.0 * s, cy + 0.7 * s],
              fill=WHITE)
    _dot(d, cx - 0.55 * s, cy - 0.3 * s, 0.14 * s, RED)
    _dot(d, cx, cy - 0.45 * s, 0.14 * s, GOLD)
    _dot(d, cx + 0.55 * s, cy - 0.3 * s, 0.14 * s, SKY)
    _dot(d, cx - 0.25 * s, cy + 0.25 * s, 0.14 * s, GREEN)
    d.ellipse([cx + 0.35 * s, cy + 0.1 * s, cx + 0.75 * s, cy + 0.5 * s],
              outline=NAVY, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_marionette(d, cx, cy, s):
    # a puppet on strings: a figure hung from a bar
    d.line([(cx - 0.9 * s, cy - 0.95 * s), (cx + 0.9 * s, cy - 0.95 * s)],
           fill=GOLD, width=8)
    figure(d, cx, cy + 0.25 * s, 0.6 * s, WHITE)
    d.line([(cx - 0.5 * s, cy - 0.95 * s), (cx - 0.35 * s, cy - 0.2 * s)],
           fill=WHITE, width=5)
    d.line([(cx + 0.5 * s, cy - 0.95 * s), (cx + 0.35 * s, cy - 0.2 * s)],
           fill=WHITE, width=5)
    d.line([(cx, cy - 0.95 * s), (cx, cy - 0.35 * s)], fill=WHITE, width=5)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_pipette(d, cx, cy, s):
    # a pipette: a thin glass tube with a drop falling
    d.rectangle([cx - 0.18 * s, cy - 0.95 * s, cx + 0.18 * s, cy + 0.45 * s],
                fill=WHITE)
    d.polygon([(cx - 0.18 * s, cy + 0.45 * s), (cx + 0.18 * s, cy + 0.45 * s),
               (cx, cy + 0.85 * s)], fill=WHITE)
    drop(d, cx, cy - 0.6 * s, 0.2 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_vignette(d, cx, cy, s):
    # a small illustration: a framed picture with a tiny tree
    d.rectangle([cx - 0.9 * s, cy - 0.7 * s, cx + 0.9 * s, cy + 0.7 * s],
                outline=GOLD, width=9)
    d.rectangle([cx - 0.7 * s, cy - 0.5 * s, cx + 0.7 * s, cy + 0.5 * s],
                fill=WHITE)
    tree(d, cx - 0.25 * s, cy + 0.05 * s, 0.35 * s, GREEN)
    sun(d, cx + 0.4 * s, cy - 0.25 * s, 0.18 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)

# ------------------------------------------------------------------ -ics video
def _w_economics(d, cx, cy, s):
    # economics: coins and a rising market line over a book
    book(d, cx - 0.15 * s, cy + 0.35 * s, 0.6 * s)
    coin(d, cx - 0.55 * s, cy - 0.55 * s, 0.35 * s)
    d.line([(cx - 0.3 * s, cy - 0.2 * s), (cx + 0.2 * s, cy - 0.55 * s),
            (cx + 0.9 * s, cy - 0.85 * s)], fill=GOLD, width=8,
           joint='curve')
    arrow_up(d, cx + 0.9 * s, cy - 0.85 * s, cy - 0.5 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_politics(d, cx, cy, s):
    # politics: a flag over the parliament buildings
    buildings(d, cx - 0.15 * s, cy + 0.35 * s, 0.55 * s)
    flag(d, cx + 0.7 * s, cy - 0.45 * s, 0.5 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_ethics(d, cx, cy, s):
    # ethics: the scales of right and wrong
    scale(d, cx, cy - 0.05 * s, 0.85 * s)
    heart(d, cx, cy - 0.85 * s, 0.28 * s, RED)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ -ics added
def _w_physics(d, cx, cy, s):
    # physics: an atom — a nucleus ringed by two orbits
    _dot(d, cx, cy, 0.22 * s, GOLD)
    d.ellipse([cx - 0.95 * s, cy - 0.35 * s, cx + 0.95 * s, cy + 0.35 * s],
              outline=WHITE, width=7)
    d.ellipse([cx - 0.35 * s, cy - 0.95 * s, cx + 0.35 * s, cy + 0.95 * s],
              outline=SKY, width=7)
    _dot(d, cx + 0.95 * s, cy, 0.1 * s, SKY)
    _dot(d, cx, cy - 0.95 * s, 0.1 * s, WHITE)


def _w_mathematics(d, cx, cy, s):
    # mathematics: a ruler and the number 2 over a book
    book(d, cx - 0.15 * s, cy + 0.4 * s, 0.55 * s)
    ruler(d, cx - 0.1 * s, cy - 0.45 * s, 0.6 * s)
    txt(d, cx + 0.75 * s, cy - 0.55 * s, '2', 64)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_athletics(d, cx, cy, s):
    # athletics: a runner on a track lane
    figure(d, cx - 0.2 * s, cy - 0.1 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy - 0.1 * s, 0.7 * s)
    d.line([(cx - 1.05 * s, cy + 0.65 * s), (cx + 1.05 * s, cy + 0.65 * s)],
           fill=RED, width=8)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=WHITE, width=6)
    _dot(d, cx + 0.95 * s, cy - 0.75 * s, 0.09 * s, GOLD)


def _w_gymnastics(d, cx, cy, s):
    # gymnastics: a figure hanging from the rings
    d.line([(cx - 0.6 * s, cy - 0.95 * s), (cx - 0.6 * s, cy - 0.35 * s)],
           fill=WHITE, width=7)
    d.line([(cx + 0.6 * s, cy - 0.95 * s), (cx + 0.6 * s, cy - 0.35 * s)],
           fill=WHITE, width=7)
    ring(d, cx - 0.6 * s, cy - 0.15 * s, 0.25 * s, GOLD, 7)
    ring(d, cx + 0.6 * s, cy - 0.15 * s, 0.25 * s, GOLD, 7)
    figure(d, cx, cy + 0.35 * s, 0.55 * s, WHITE)
    _smile(d, cx, cy + 0.35 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_acrobatics(d, cx, cy, s):
    # acrobatics: a figure flipping along a curved arc
    figure(d, cx + 0.35 * s, cy + 0.35 * s, 0.6 * s, WHITE)
    d.arc([cx - 1.0 * s, cy - 0.9 * s, cx + 1.0 * s, cy + 0.9 * s],
          180, 330, fill=GOLD, width=8)
    arrow_right(d, cx + 0.6 * s, cx + 1.1 * s, cy - 0.7 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, RED)


def _w_electronics(d, cx, cy, s):
    # electronics: a chip with pins and a lightning bolt
    d.rectangle([cx - 0.55 * s, cy - 0.55 * s, cx + 0.55 * s, cy + 0.55 * s],
                outline=WHITE, width=8)
    _dot(d, cx, cy, 0.18 * s, GOLD)
    for dy in (-0.35, 0.0, 0.35):
        d.line([(cx - 0.9 * s, cy + dy * s), (cx - 0.55 * s, cy + dy * s)],
               fill=GOLD, width=6)
        d.line([(cx + 0.55 * s, cy + dy * s), (cx + 0.9 * s, cy + dy * s)],
               fill=GOLD, width=6)
    _bolt(d, cx + 0.85 * s, cy - 0.55 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_robotics(d, cx, cy, s):
    # robotics: a robot head with an antenna and a gear body
    d.rectangle([cx - 0.6 * s, cy - 0.75 * s, cx + 0.6 * s, cy + 0.15 * s],
                fill=WHITE)
    _dot(d, cx - 0.3 * s, cy - 0.3 * s, 0.09 * s, NAVY)
    _dot(d, cx + 0.3 * s, cy - 0.3 * s, 0.09 * s, NAVY)
    d.line([(cx, cy - 0.75 * s), (cx, cy - 1.0 * s)], fill=GOLD, width=7)
    _dot(d, cx, cy - 1.0 * s, 0.1 * s, RED)
    gear(d, cx, cy + 0.6 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_genetics(d, cx, cy, s):
    # genetics: a DNA double helix of two crossing waves
    for k in range(25):
        t = k / 24
        y = cy - 0.95 * s + t * 1.9 * s
        x1 = cx + 0.35 * s * math.sin(t * math.pi * 4)
        x2 = cx - 0.35 * s * math.sin(t * math.pi * 4)
        if k:
            d.line([(px1, py), (x1, y)], fill=WHITE, width=7)
            d.line([(px2, py), (x2, y)], fill=GOLD, width=7)
        px1, px2, py = x1, x2, y
    for t in (0.15, 0.4, 0.65, 0.9):
        y = cy - 0.95 * s + t * 1.9 * s
        x = cx + 0.35 * s * math.sin(t * math.pi * 4)
        d.line([(x, y), (cx - (x - cx), y)], fill=SKY, width=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_linguistics(d, cx, cy, s):
    # linguistics: a speech bubble over a book of languages
    _bubble(d, cx - 0.15 * s, cy - 0.45 * s, 0.7 * s)
    book(d, cx, cy + 0.55 * s, 0.5 * s)
    _dot(d, cx - 0.15 * s, cy - 0.45 * s, 0.1 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_acoustics(d, cx, cy, s):
    # acoustics: sound waves spreading from a note in a hall
    music_note(d, cx - 0.45 * s, cy - 0.1 * s, 0.6 * s, GOLD)
    waves(d, cx + 0.55 * s, cy - 0.2 * s, 0.4 * s, SKY, n=3, w=6)
    d.arc([cx - 0.95 * s, cy - 0.95 * s, cx + 0.95 * s, cy + 0.95 * s],
          200, 340, fill=WHITE, width=6)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_optics(d, cx, cy, s):
    # optics: an eye with rays of light passing through
    eye(d, cx - 0.15 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    sun(d, cx + 0.8 * s, cy - 0.6 * s, 0.25 * s)
    d.line([(cx + 0.55 * s, cy - 0.6 * s), (cx - 0.15 * s, cy + 0.1 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_statistics(d, cx, cy, s):
    # statistics: a bar chart rising over a book
    _bars(d, cx, cy - 0.15 * s, 0.7 * s)
    book(d, cx, cy + 0.75 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_mechanics(d, cx, cy, s):
    # mechanics: a gear driving a wheel
    gear(d, cx - 0.35 * s, cy - 0.1 * s, 0.6 * s, WHITE)
    wheel(d, cx + 0.6 * s, cy + 0.35 * s, 0.45 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_aerodynamics(d, cx, cy, s):
    # aerodynamics: a plane cutting through the wind
    plane(d, cx - 0.2 * s, cy - 0.1 * s, 0.7 * s)
    wind_lines(d, cx + 0.6 * s, cy - 0.5 * s, 0.35 * s, direction=1,
               color=SKY)
    wind_lines(d, cx + 0.6 * s, cy + 0.3 * s, 0.35 * s, direction=1,
               color=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_thermodynamics(d, cx, cy, s):
    # thermodynamics: heat rising — a flame with an upward arrow
    flame(d, cx - 0.2 * s, cy + 0.1 * s, 0.7 * s)
    arrow_up(d, cx + 0.75 * s, cy + 0.6 * s, cy - 0.8 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_ceramics(d, cx, cy, s):
    # ceramics: a clay pot on a wheel
    d.ellipse([cx - 0.55 * s, cy - 0.75 * s, cx + 0.55 * s, cy + 0.55 * s],
              fill=WHITE)
    d.rectangle([cx - 0.55 * s, cy - 0.75 * s, cx + 0.55 * s, cy - 0.45 * s],
                fill=SKY)
    d.line([(cx - 0.95 * s, cy + 0.75 * s), (cx + 0.95 * s, cy + 0.75 * s)],
           fill=GOLD, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_graphics(d, cx, cy, s):
    # graphics: a framed picture with a pencil drawing it
    photo(d, cx - 0.2 * s, cy - 0.1 * s, 0.75 * s)
    pencil(d, cx + 0.75 * s, cy + 0.35 * s, 0.55 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_logistics(d, cx, cy, s):
    # logistics: boxes moving — a box, an arrow and a truck wheel
    box(d, cx - 0.4 * s, cy - 0.1 * s, 0.6 * s)
    box(d, cx + 0.5 * s, cy + 0.45 * s, 0.45 * s, SKY)
    arrow_right(d, cx - 0.9 * s, cx + 1.05 * s, cy - 0.75 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, RED)


def _w_phonetics(d, cx, cy, s):
    # phonetics: a speech bubble with a musical sound wave
    _bubble(d, cx - 0.15 * s, cy - 0.3 * s, 0.7 * s)
    music_note(d, cx - 0.15 * s, cy - 0.3 * s, 0.35 * s, GOLD)
    waves(d, cx + 0.75 * s, cy + 0.55 * s, 0.3 * s, SKY, n=2, w=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_aesthetics(d, cx, cy, s):
    # aesthetics: a beautiful flower ringed in gold, watched by an eye
    _flower(d, cx - 0.2 * s, cy - 0.1 * s, 0.7 * s, RED, GOLD)
    ring(d, cx - 0.2 * s, cy - 0.1 * s, 0.95 * s, GOLD, 6)
    eye(d, cx + 0.8 * s, cy + 0.6 * s, 0.3 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)

# ------------------------------------------------------------------ -let video
def _w_leaflet(d, cx, cy, s):
    # a leaflet: a small sheet handed out, with an arrow
    doc(d, cx - 0.15 * s, cy - 0.1 * s, 0.7 * s)
    arrow_right(d, cx + 0.45 * s, cx + 1.1 * s, cy - 0.5 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_booklet(d, cx, cy, s):
    # a small booklet: a thin little book
    book(d, cx, cy, 0.6 * s)
    d.rectangle([cx + 0.3 * s, cy - 0.45 * s, cx + 0.48 * s, cy + 0.1 * s],
                fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_droplet(d, cx, cy, s):
    # a tiny drop falling into small waves
    drop(d, cx, cy - 0.25 * s, 0.55 * s, SKY)
    waves(d, cx, cy + 0.65 * s, 0.6 * s, SKY, n=3, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ -let added
def _w_piglet(d, cx, cy, s):
    # a piglet: a small pig with a snout and curly tail
    d.ellipse([cx - 0.7 * s, cy - 0.3 * s, cx + 0.7 * s, cy + 0.6 * s],
              fill=WHITE)
    d.ellipse([cx - 0.35 * s, cy + 0.15 * s, cx + 0.05 * s, cy + 0.55 * s],
              fill=SKY)
    d.polygon([(cx - 0.55 * s, cy - 0.3 * s), (cx - 0.45 * s, cy - 0.65 * s),
               (cx - 0.2 * s, cy - 0.3 * s)], fill=WHITE)
    d.arc([cx + 0.55 * s, cy + 0.1 * s, cx + 1.05 * s, cy + 0.6 * s],
          270, 90, fill=WHITE, width=7)
    _dot(d, cx - 0.2 * s, cy - 0.1 * s, 0.06 * s, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_owlet(d, cx, cy, s):
    # a baby owl: a small round owl with big eyes
    d.ellipse([cx - 0.6 * s, cy - 0.7 * s, cx + 0.6 * s, cy + 0.7 * s],
              fill=WHITE)
    ring(d, cx - 0.28 * s, cy - 0.25 * s, 0.2 * s, NAVY, 6)
    ring(d, cx + 0.28 * s, cy - 0.25 * s, 0.2 * s, NAVY, 6)
    d.polygon([(cx - 0.08 * s, cy - 0.05 * s), (cx + 0.08 * s, cy - 0.05 * s),
               (cx, cy + 0.15 * s)], fill=GOLD)
    d.polygon([(cx - 0.5 * s, cy - 0.6 * s), (cx - 0.35 * s, cy - 0.95 * s),
               (cx - 0.15 * s, cy - 0.6 * s)], fill=WHITE)
    d.polygon([(cx + 0.15 * s, cy - 0.6 * s), (cx + 0.35 * s, cy - 0.95 * s),
               (cx + 0.5 * s, cy - 0.6 * s)], fill=WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_bracelet(d, cx, cy, s):
    # a bracelet: a ring of beads
    ring(d, cx, cy, 0.85 * s, GOLD, 8)
    for k in range(6):
        a = k * math.pi / 3
        _dot(d, cx + 0.85 * s * math.cos(a), cy + 0.85 * s * math.sin(a),
             0.14 * s, SKY if k % 2 else RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_anklet(d, cx, cy, s):
    # an anklet: a small ring around an ankle
    d.line([(cx, cy - 0.95 * s), (cx, cy + 0.3 * s)], fill=WHITE, width=12)
    ring(d, cx, cy + 0.5 * s, 0.4 * s, GOLD, 8)
    _dot(d, cx, cy + 0.5 * s, 0.1 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_armlet(d, cx, cy, s):
    # an armlet: a band around an arm
    d.line([(cx - 0.7 * s, cy - 0.9 * s), (cx - 0.7 * s, cy + 0.9 * s)],
           fill=WHITE, width=14)
    d.rectangle([cx - 0.95 * s, cy - 0.35 * s, cx - 0.45 * s, cy + 0.05 * s],
                fill=GOLD)
    _dot(d, cx - 0.7 * s, cy - 0.15 * s, 0.09 * s, RED)
    _dot(d, cx + 0.9 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_ringlet(d, cx, cy, s):
    # a ringlet: a curl of hair, a spiral
    d.arc([cx - 0.7 * s, cy - 0.9 * s, cx + 0.7 * s, cy + 0.5 * s],
          90, 450, fill=GOLD, width=9)
    d.arc([cx - 0.4 * s, cy - 0.6 * s, cx + 0.4 * s, cy + 0.2 * s],
          90, 450, fill=SKY, width=8)
    d.arc([cx - 0.15 * s, cy - 0.35 * s, cx + 0.15 * s, cy - 0.05 * s],
          90, 450, fill=WHITE, width=7)
    _dot(d, cx, cy + 0.85 * s, 0.09 * s, RED)


def _w_streamlet(d, cx, cy, s):
    # a little stream winding past a small tree
    pts = []
    for k in range(25):
        t = k / 24
        pts.append((cx - 1.0 * s + t * 2.0 * s,
                    cy + 0.45 * s + 0.2 * s * math.sin(t * math.pi * 3)))
    d.line(pts, fill=SKY, width=9, joint='curve')
    tree(d, cx - 0.7 * s, cy - 0.45 * s, 0.4 * s, GREEN)
    sun(d, cx + 0.8 * s, cy - 0.7 * s, 0.22 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_islet(d, cx, cy, s):
    # a tiny island with one palm in the sea
    d.pieslice([cx - 0.85 * s, cy - 0.2 * s, cx + 0.85 * s, cy + 0.6 * s],
               180, 360, fill=WHITE)
    tree(d, cx, cy - 0.45 * s, 0.35 * s, GREEN)
    waves(d, cx, cy + 0.65 * s, 0.8 * s, SKY, n=3, w=6)
    sun(d, cx - 0.9 * s, cy - 0.8 * s, 0.22 * s)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_flatlet(d, cx, cy, s):
    # a tiny flat: a small one-room house
    house(d, cx, cy + 0.1 * s, 0.6 * s)
    d.rectangle([cx - 0.3 * s, cy + 0.35 * s, cx - 0.05 * s, cy + 0.7 * s],
                fill=NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_starlet(d, cx, cy, s):
    # a rising young actress: a figure in a spotlight ring (no star)
    figure(d, cx, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.2 * s, 0.7 * s)
    ring(d, cx, cy + 0.1 * s, 1.0 * s, GOLD, 6)
    _dot(d, cx, cy - 0.95 * s, 0.1 * s, RED)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_kinglet(d, cx, cy, s):
    # a petty king: a small crown on a small figure
    figure(d, cx, cy + 0.35 * s, 0.6 * s, WHITE)
    _crown(d, cx, cy - 0.45 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_eyelet(d, cx, cy, s):
    # an eyelet: a small ringed hole with a lace through it
    ring(d, cx, cy - 0.1 * s, 0.5 * s, GOLD, 9)
    d.ellipse([cx - 0.3 * s, cy - 0.4 * s, cx + 0.3 * s, cy + 0.2 * s],
              fill=NAVY)
    d.line([(cx, cy - 0.1 * s), (cx + 0.9 * s, cy + 0.85 * s)],
           fill=WHITE, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_cutlet(d, cx, cy, s):
    # a cutlet: a breaded oval on a plate
    _plate(d, cx, cy + 0.35 * s, 0.9 * s)
    d.ellipse([cx - 0.65 * s, cy - 0.45 * s, cx + 0.65 * s, cy + 0.35 * s],
              fill=ORANGE)
    d.line([(cx - 0.4 * s, cy - 0.05 * s), (cx + 0.4 * s, cy - 0.05 * s)],
           fill=GOLD, width=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_wavelet(d, cx, cy, s):
    # small ripples: three tiny wave lines
    waves(d, cx, cy - 0.45 * s, 0.6 * s, SKY, n=3, w=6)
    waves(d, cx, cy + 0.1 * s, 0.45 * s, WHITE, n=2, w=5)
    waves(d, cx, cy + 0.6 * s, 0.3 * s, SKY, n=2, w=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_coverlet(d, cx, cy, s):
    # a bed cover: a bed with a folded blanket
    d.rectangle([cx - 1.0 * s, cy + 0.15 * s, cx + 1.0 * s, cy + 0.75 * s],
                fill=WHITE)
    d.rectangle([cx - 1.0 * s, cy + 0.15 * s, cx + 0.2 * s, cy + 0.75 * s],
                fill=SKY)
    d.rectangle([cx - 0.85 * s, cy - 0.35 * s, cx - 0.35 * s, cy + 0.15 * s],
                fill=GOLD)
    d.line([(cx - 1.0 * s, cy + 0.75 * s), (cx + 1.0 * s, cy + 0.75 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_rootlet(d, cx, cy, s):
    # a fine root: a sprout with thin roots reaching down
    sprout(d, cx, cy - 0.35 * s, 0.6 * s)
    d.line([(cx, cy + 0.1 * s), (cx - 0.35 * s, cy + 0.85 * s)],
           fill=WHITE, width=6)
    d.line([(cx, cy + 0.1 * s), (cx + 0.35 * s, cy + 0.85 * s)],
           fill=WHITE, width=6)
    d.line([(cx, cy + 0.1 * s), (cx, cy + 0.9 * s)], fill=WHITE, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_gauntlet(d, cx, cy, s):
    # a gauntlet: an armoured glove with a wide cuff
    d.ellipse([cx - 0.45 * s, cy - 0.85 * s, cx + 0.45 * s, cy + 0.15 * s],
              fill=WHITE)
    d.rectangle([cx - 0.45 * s, cy + 0.05 * s, cx + 0.45 * s, cy + 0.85 * s],
                fill=SKY)
    d.line([(cx - 0.45 * s, cy + 0.35 * s), (cx + 0.45 * s, cy + 0.35 * s)],
           fill=NAVY, width=5)
    _dot(d, cx, cy - 0.35 * s, 0.1 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)

# ------------------------------------------------------------------ -like video
def _w_lifelike(d, cx, cy, s):
    # lifelike: a statue so real it seems alive — figure + heart
    figure(d, cx - 0.15 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.2 * s, 0.75 * s)
    heart(d, cx + 0.7 * s, cy - 0.55 * s, 0.35 * s, RED)
    d.rectangle([cx - 0.75 * s, cy + 0.85 * s, cx + 0.45 * s, cy + 1.0 * s],
                fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_childlike(d, cx, cy, s):
    # childlike: a small figure full of wonder under the sun
    figure(d, cx, cy + 0.35 * s, 0.6 * s, WHITE)
    _smile(d, cx, cy + 0.35 * s, 0.6 * s)
    sun(d, cx - 0.8 * s, cy - 0.65 * s, 0.3 * s)
    heart(d, cx + 0.75 * s, cy - 0.6 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_businesslike(d, cx, cy, s):
    # businesslike: a brisk figure with a tie and a clipboard
    figure(d, cx - 0.2 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    d.polygon([(cx - 0.2 * s, cy - 0.35 * s), (cx - 0.08 * s, cy - 0.35 * s),
               (cx - 0.05 * s, cy + 0.25 * s), (cx - 0.2 * s, cy + 0.45 * s),
               (cx - 0.35 * s, cy + 0.25 * s), (cx - 0.32 * s, cy - 0.35 * s)],
              fill=RED)
    clipboard(d, cx + 0.7 * s, cy + 0.35 * s, 0.45 * s)
    check(d, cx + 0.7 * s, cy - 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ -like added
def _w_catlike(d, cx, cy, s):
    # catlike: a graceful cat mid-stride
    _cat(d, cx - 0.1 * s, cy - 0.05 * s, 0.75 * s)
    d.line([(cx - 1.0 * s, cy + 0.9 * s), (cx + 1.0 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_doglike(d, cx, cy, s):
    # doglike: a loyal dog sitting beside a heart
    dog(d, cx - 0.2 * s, cy + 0.15 * s, 0.7 * s)
    heart(d, cx + 0.8 * s, cy - 0.6 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_birdlike(d, cx, cy, s):
    # birdlike: a bird in flight with spread wings
    _bird(d, cx, cy + 0.1 * s, 0.7 * s, SKY)
    d.arc([cx - 0.9 * s, cy - 0.8 * s, cx + 0.9 * s, cy + 0.3 * s],
          200, 340, fill=WHITE, width=7)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_apelike(d, cx, cy, s):
    # apelike: a long-armed ape figure
    figure(d, cx, cy + 0.1 * s, 0.7 * s, WHITE)
    d.line([(cx - 0.3 * s, cy + 0.1 * s), (cx - 0.85 * s, cy + 0.8 * s)],
           fill=WHITE, width=9)
    d.line([(cx + 0.3 * s, cy + 0.1 * s), (cx + 0.85 * s, cy + 0.8 * s)],
           fill=WHITE, width=9)
    tree(d, cx + 0.85 * s, cy - 0.6 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_snakelike(d, cx, cy, s):
    # snakelike: a winding snake road
    pts = []
    for k in range(25):
        t = k / 24
        pts.append((cx - 1.0 * s + t * 2.0 * s,
                    cy + 0.15 * s * math.sin(t * math.pi * 3)))
    d.line(pts, fill=GREEN, width=11, joint='curve')
    _dot(d, cx + 1.0 * s, cy + 0.15 * s, 0.16 * s, GREEN)
    _dot(d, cx + 1.0 * s, cy + 0.05 * s, 0.06 * s, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dreamlike(d, cx, cy, s):
    # dreamlike: a moon and cloud drifting over a sleeping figure
    cloud(d, cx - 0.4 * s, cy - 0.5 * s, 0.5 * s, SKY)
    moon(d, cx + 0.7 * s, cy - 0.6 * s, 0.3 * s)
    figure(d, cx, cy + 0.5 * s, 0.55 * s, WHITE)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.08 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.08 * s, SKY)


def _w_warlike(d, cx, cy, s):
    # warlike: a shield crossed by a red banner
    shield(d, cx - 0.1 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    d.line([(cx - 0.9 * s, cy - 0.7 * s), (cx + 0.9 * s, cy + 0.7 * s)],
           fill=RED, width=9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_godlike(d, cx, cy, s):
    # godlike: a figure crowned by rays of light
    figure(d, cx, cy + 0.35 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.35 * s, 0.7 * s)
    sun(d, cx, cy - 0.55 * s, 0.35 * s)
    for dx, dy in ((-0.75, -0.75), (0.75, -0.75), (-0.95, 0), (0.95, 0)):
        d.line([(cx + dx * 0.55 * s, cy - 0.55 * s + dy * 0.55 * s),
                (cx + dx * s, cy - 0.55 * s + dy * s)], fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_ladylike(d, cx, cy, s):
    # ladylike: a graceful figure with a flower
    figure(d, cx - 0.15 * s, cy + 0.25 * s, 0.75 * s, SKY)
    _smile(d, cx - 0.15 * s, cy + 0.25 * s, 0.75 * s)
    _flower(d, cx + 0.7 * s, cy - 0.5 * s, 0.35 * s, RED, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_statesmanlike(d, cx, cy, s):
    # statesmanlike: a figure speaking at a podium with a flag
    figure(d, cx - 0.25 * s, cy - 0.1 * s, 0.65 * s, WHITE)
    d.rectangle([cx - 0.75 * s, cy + 0.45 * s, cx + 0.25 * s, cy + 0.9 * s],
                fill=GOLD)
    flag(d, cx + 0.75 * s, cy - 0.35 * s, 0.45 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_sportsmanlike(d, cx, cy, s):
    # sportsmanlike: two players shaking hands, a trophy above
    fig2(d, cx, cy + 0.3 * s, 0.7 * s)
    trophy(d, cx, cy - 0.65 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_glasslike(d, cx, cy, s):
    # glasslike: a clear pane — a square outline with a light streak
    d.rectangle([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
                outline=SKY, width=9)
    d.line([(cx - 0.5 * s, cy + 0.6 * s), (cx + 0.5 * s, cy - 0.6 * s)],
           fill=WHITE, width=8)
    d.line([(cx - 0.1 * s, cy + 0.6 * s), (cx + 0.7 * s, cy - 0.4 * s)],
           fill=WHITE, width=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_parklike(d, cx, cy, s):
    # parklike: green trees and a winding path
    tree(d, cx - 0.65 * s, cy - 0.15 * s, 0.55 * s, GREEN)
    tree(d, cx + 0.55 * s, cy - 0.3 * s, 0.45 * s, GREEN)
    road_h(d, cx, cy + 0.75 * s, 0.8 * s)
    sun(d, cx + 0.85 * s, cy - 0.8 * s, 0.22 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_boxlike(d, cx, cy, s):
    # boxlike: a square house, as square as a box
    box(d, cx, cy, 0.85 * s)
    d.rectangle([cx - 0.45 * s, cy - 0.45 * s, cx + 0.45 * s, cy + 0.45 * s],
                outline=NAVY, width=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_shelllike(d, cx, cy, s):
    # shelllike: a fan shell with ridges
    d.pieslice([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.9 * s],
               180, 360, fill=WHITE)
    for k in range(5):
        a = math.pi + k * math.pi / 4
        d.line([(cx, cy + 0.2 * s),
                (cx + 0.85 * s * math.cos(a), cy + 0.2 * s + 0.85 * s * math.sin(a))],
               fill=SKY, width=5)
    d.line([(cx - 0.9 * s, cy + 0.2 * s), (cx + 0.9 * s, cy + 0.2 * s)],
           fill=GOLD, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_threadlike(d, cx, cy, s):
    # threadlike: a single fine thread, barely there
    d.line([(cx - 1.05 * s, cy - 0.7 * s), (cx + 1.05 * s, cy + 0.7 * s)],
           fill=WHITE, width=4)
    d.line([(cx - 1.05 * s, cy + 0.7 * s), (cx + 1.05 * s, cy - 0.7 * s)],
           fill=SKY, width=4)
    _dot(d, cx + 1.05 * s, cy + 0.7 * s, 0.09 * s, GOLD)
    _dot(d, cx - 1.05 * s, cy - 0.7 * s, 0.09 * s, RED)


def _w_needlelike(d, cx, cy, s):
    # needlelike: a long sharp needle with a tiny eye
    d.polygon([(cx - 1.0 * s, cy - 0.12 * s), (cx + 0.85 * s, cy - 0.12 * s),
               (cx + 1.1 * s, cy), (cx + 0.85 * s, cy + 0.12 * s),
               (cx - 1.0 * s, cy + 0.12 * s)], fill=WHITE)
    ring(d, cx - 0.85 * s, cy, 0.12 * s, NAVY, 5)
    tree(d, cx + 0.6 * s, cy + 0.6 * s, 0.25 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_starlike(d, cx, cy, s):
    # starlike: a flower shaped like a star (petal ellipses, no star)
    _flower(d, cx, cy, 0.9 * s, GOLD, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_cloudlike(d, cx, cy, s):
    # cloudlike: a soft puffy cloud with drifting dots
    cloud(d, cx, cy - 0.1 * s, 0.8 * s, WHITE)
    _dot(d, cx - 0.9 * s, cy + 0.7 * s, 0.1 * s, SKY)
    _dot(d, cx + 0.9 * s, cy + 0.7 * s, 0.1 * s, SKY)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_homelike(d, cx, cy, s):
    # homelike: a warm house with a heart in the window
    house(d, cx, cy + 0.1 * s, 0.8 * s)
    heart(d, cx, cy - 0.15 * s, 0.3 * s, RED)
    sun(d, cx - 0.85 * s, cy - 0.7 * s, 0.22 * s)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ -ling video
def _w_seedling(d, cx, cy, s):
    # a seedling: a young sprout rising from the soil
    sprout(d, cx, cy - 0.2 * s, 0.7 * s)
    d.line([(cx - 0.9 * s, cy + 0.75 * s), (cx + 0.9 * s, cy + 0.75 * s)],
           fill=GOLD, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_sibling(d, cx, cy, s):
    # siblings: two young figures side by side
    fig2(d, cx, cy + 0.15 * s, 0.85 * s)
    heart(d, cx, cy - 0.75 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_duckling(d, cx, cy, s):
    # a duckling: a small yellow duckling following its mother
    _bird(d, cx - 0.3 * s, cy + 0.25 * s, 0.5 * s, GOLD)
    _bird(d, cx + 0.55 * s, cy - 0.35 * s, 0.65 * s, WHITE)
    waves(d, cx, cy + 0.85 * s, 0.7 * s, SKY, n=3, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


# ------------------------------------------------------------------ -ling added
def _w_sapling(d, cx, cy, s):
    # a sapling: a young tree, small but upright
    tree(d, cx, cy + 0.1 * s, 0.7 * s, GREEN)
    sun(d, cx - 0.85 * s, cy - 0.7 * s, 0.25 * s)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_gosling(d, cx, cy, s):
    # a gosling: a baby goose with a long neck on the pond
    d.ellipse([cx - 0.6 * s, cy - 0.1 * s, cx + 0.6 * s, cy + 0.6 * s],
              fill=WHITE)
    d.line([(cx + 0.45 * s, cy - 0.1 * s), (cx + 0.75 * s, cy - 0.75 * s)],
           fill=WHITE, width=9)
    d.ellipse([cx + 0.55 * s, cy - 0.95 * s, cx + 0.95 * s, cy - 0.55 * s],
              fill=WHITE)
    d.polygon([(cx + 0.9 * s, cy - 0.8 * s), (cx + 1.15 * s, cy - 0.7 * s),
               (cx + 0.9 * s, cy - 0.6 * s)], fill=GOLD)
    waves(d, cx, cy + 0.85 * s, 0.7 * s, SKY, n=3, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_fledgling(d, cx, cy, s):
    # a fledgling: a baby bird trying its wings
    _bird(d, cx - 0.1 * s, cy + 0.1 * s, 0.65 * s, SKY)
    d.arc([cx - 0.9 * s, cy - 0.85 * s, cx + 0.9 * s, cy + 0.4 * s],
          200, 340, fill=GOLD, width=7)
    tree(d, cx + 0.85 * s, cy + 0.6 * s, 0.25 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_hatchling(d, cx, cy, s):
    # a hatchling: a baby just out of a cracked egg
    d.pieslice([cx - 0.75 * s, cy - 0.2 * s, cx + 0.75 * s, cy + 1.0 * s],
               0, 180, fill=WHITE)
    d.line([(cx - 0.75 * s, cy + 0.4 * s), (cx - 0.35 * s, cy + 0.15 * s),
            (cx, cy + 0.4 * s), (cx + 0.35 * s, cy + 0.15 * s),
            (cx + 0.75 * s, cy + 0.4 * s)], fill=NAVY, width=6,
           joint='curve')
    _bird(d, cx, cy - 0.4 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_nestling(d, cx, cy, s):
    # a nestling: a baby bird still in the nest
    d.arc([cx - 0.9 * s, cy - 0.3 * s, cx + 0.9 * s, cy + 1.0 * s],
          0, 180, fill=GOLD, width=10)
    d.line([(cx - 0.9 * s, cy + 0.35 * s), (cx + 0.9 * s, cy + 0.35 * s)],
           fill=GOLD, width=8)
    _bird(d, cx - 0.25 * s, cy - 0.15 * s, 0.4 * s, WHITE)
    _bird(d, cx + 0.35 * s, cy - 0.1 * s, 0.35 * s, SKY)
    tree(d, cx - 0.95 * s, cy - 0.7 * s, 0.25 * s, GREEN)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_yearling(d, cx, cy, s):
    # a yearling: a one-year-old foal, marked with the number 1
    d.ellipse([cx - 0.7 * s, cy - 0.2 * s, cx + 0.7 * s, cy + 0.5 * s],
              fill=WHITE)
    d.ellipse([cx + 0.45 * s, cy - 0.7 * s, cx + 0.95 * s, cy - 0.2 * s],
              fill=WHITE)
    d.line([(cx - 0.5 * s, cy + 0.5 * s), (cx - 0.5 * s, cy + 0.95 * s)],
           fill=WHITE, width=8)
    d.line([(cx + 0.4 * s, cy + 0.5 * s), (cx + 0.4 * s, cy + 0.95 * s)],
           fill=WHITE, width=8)
    txt(d, cx - 0.75 * s, cy - 0.65 * s, '1', 64)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_fingerling(d, cx, cy, s):
    # a fingerling: a tiny fish, about a finger long
    fish(d, cx - 0.1 * s, cy - 0.1 * s, 0.6 * s, SKY)
    d.line([(cx + 0.7 * s, cy - 0.85 * s), (cx + 0.7 * s, cy + 0.85 * s)],
           fill=GOLD, width=7)
    d.line([(cx + 0.55 * s, cy - 0.85 * s), (cx + 0.85 * s, cy - 0.85 * s)],
           fill=GOLD, width=7)
    d.line([(cx + 0.55 * s, cy + 0.85 * s), (cx + 0.85 * s, cy + 0.85 * s)],
           fill=GOLD, width=7)
    waves(d, cx - 0.1 * s, cy + 0.75 * s, 0.6 * s, SKY, n=2, w=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_darling(d, cx, cy, s):
    # a darling: a beloved person — a figure with a big heart
    figure(d, cx, cy + 0.35 * s, 0.65 * s, WHITE)
    _smile(d, cx, cy + 0.35 * s, 0.65 * s)
    heart(d, cx, cy - 0.55 * s, 0.5 * s, RED)
    ring(d, cx, cy - 0.55 * s, 0.7 * s, GOLD, 6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_foundling(d, cx, cy, s):
    # a foundling: an abandoned baby in a basket
    d.pieslice([cx - 0.8 * s, cy - 0.1 * s, cx + 0.8 * s, cy + 0.9 * s],
               0, 180, fill=GOLD)
    d.line([(cx - 0.8 * s, cy + 0.4 * s), (cx + 0.8 * s, cy + 0.4 * s)],
           fill=GOLD, width=8)
    figure(d, cx, cy - 0.35 * s, 0.45 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_underling(d, cx, cy, s):
    # an underling: a small figure standing below a big one
    figure(d, cx - 0.5 * s, cy - 0.15 * s, 0.85 * s, WHITE)
    figure(d, cx + 0.6 * s, cy + 0.45 * s, 0.45 * s, SKY)
    _frown(d, cx + 0.6 * s, cy + 0.45 * s, 0.45 * s)
    arrow_down(d, cx + 0.6 * s, cy - 0.6 * s, cy + 0.05 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_weakling(d, cx, cy, s):
    # a weakling: a thin drooping figure with a frown
    figure(d, cx, cy + 0.15 * s, 0.75 * s, WHITE)
    _frown(d, cx, cy + 0.15 * s, 0.75 * s)
    d.line([(cx - 0.35 * s, cy + 0.25 * s), (cx - 0.6 * s, cy + 0.8 * s)],
           fill=WHITE, width=7)
    d.line([(cx + 0.35 * s, cy + 0.25 * s), (cx + 0.6 * s, cy + 0.8 * s)],
           fill=WHITE, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_earthling(d, cx, cy, s):
    # an earthling: a person standing on the Earth
    globe(d, cx, cy + 0.3 * s, 0.6 * s, SKY)
    figure(d, cx, cy - 0.55 * s, 0.45 * s, WHITE)
    _smile(d, cx, cy - 0.55 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_princeling(d, cx, cy, s):
    # a princeling: a little prince with a small crown
    figure(d, cx, cy + 0.35 * s, 0.6 * s, WHITE)
    _smile(d, cx, cy + 0.35 * s, 0.6 * s)
    _crown(d, cx, cy - 0.45 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_hireling(d, cx, cy, s):
    # a hireling: a worker paid by the coin — a figure and a coin
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    coin(d, cx + 0.65 * s, cy - 0.45 * s, 0.35 * s)
    arrow_right(d, cx + 0.05 * s, cx + 0.4 * s, cy - 0.45 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_codling(d, cx, cy, s):
    # a codling: a young cod, a small fish in the waves
    fish(d, cx, cy - 0.15 * s, 0.7 * s, SKY)
    waves(d, cx, cy + 0.7 * s, 0.7 * s, SKY, n=3, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_starling(d, cx, cy, s):
    # a starling: a dark bird with speckled dots, on a branch
    _bird(d, cx - 0.1 * s, cy - 0.1 * s, 0.7 * s, WHITE)
    _dot(d, cx - 0.3 * s, cy - 0.2 * s, 0.06 * s, GOLD)
    _dot(d, cx + 0.1 * s, cy + 0.1 * s, 0.06 * s, GOLD)
    _dot(d, cx - 0.1 * s, cy + 0.3 * s, 0.06 * s, GOLD)
    d.line([(cx - 1.0 * s, cy + 0.85 * s), (cx + 1.0 * s, cy + 0.85 * s)],
           fill=GOLD, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_suckling(d, cx, cy, s):
    # a suckling: a baby with a milk bottle
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.6 * s)
    bottle(d, cx + 0.6 * s, cy - 0.1 * s, 0.6 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_youngling(d, cx, cy, s):
    # a youngling: a young one growing like a sprout
    figure(d, cx - 0.15 * s, cy + 0.35 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.35 * s, 0.6 * s)
    sprout(d, cx + 0.7 * s, cy - 0.45 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_stripling(d, cx, cy, s):
    # a stripling: a tall thin youth reaching up
    figure(d, cx, cy + 0.15 * s, 0.9 * s, WHITE)
    _smile(d, cx, cy + 0.15 * s, 0.9 * s)
    d.line([(cx - 0.3 * s, cy - 0.35 * s), (cx - 0.6 * s, cy - 0.9 * s)],
           fill=WHITE, width=7)
    d.line([(cx + 0.3 * s, cy - 0.35 * s), (cx + 0.6 * s, cy - 0.9 * s)],
           fill=WHITE, width=7)
    sun(d, cx + 0.9 * s, cy - 0.75 * s, 0.22 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ -oid video
def _w_asteroid(d, cx, cy, s):
    # an asteroid: a cratered rock flying through space
    d.polygon([(cx - 0.7 * s, cy - 0.4 * s), (cx - 0.2 * s, cy - 0.8 * s),
               (cx + 0.6 * s, cy - 0.6 * s), (cx + 0.85 * s, cy + 0.1 * s),
               (cx + 0.4 * s, cy + 0.7 * s), (cx - 0.4 * s, cy + 0.75 * s),
               (cx - 0.85 * s, cy + 0.3 * s)], fill=WHITE)
    _dot(d, cx - 0.3 * s, cy - 0.2 * s, 0.12 * s, NAVY)
    _dot(d, cx + 0.35 * s, cy + 0.25 * s, 0.1 * s, NAVY)
    _dot(d, cx + 0.1 * s, cy - 0.45 * s, 0.08 * s, NAVY)
    d.line([(cx - 1.05 * s, cy + 0.85 * s), (cx - 0.5 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_humanoid(d, cx, cy, s):
    # a humanoid: a robot shaped like a person
    d.rectangle([cx - 0.45 * s, cy - 0.85 * s, cx + 0.45 * s, cy - 0.15 * s],
                fill=WHITE)
    _dot(d, cx - 0.2 * s, cy - 0.5 * s, 0.08 * s, NAVY)
    _dot(d, cx + 0.2 * s, cy - 0.5 * s, 0.08 * s, NAVY)
    figure(d, cx, cy + 0.35 * s, 0.6 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_android(d, cx, cy, s):
    # an android: a human-like robot with an antenna
    figure(d, cx, cy + 0.25 * s, 0.7 * s, WHITE)
    d.line([(cx, cy - 0.55 * s), (cx, cy - 0.95 * s)], fill=GOLD, width=7)
    _dot(d, cx, cy - 0.95 * s, 0.1 * s, RED)
    _dot(d, cx - 0.15 * s, cy - 0.4 * s, 0.06 * s, NAVY)
    _dot(d, cx + 0.15 * s, cy - 0.4 * s, 0.06 * s, NAVY)
    gear(d, cx + 0.85 * s, cy + 0.6 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ -oid added
def _w_celluloid(d, cx, cy, s):
    # celluloid: a strip of film
    d.rectangle([cx - 1.05 * s, cy - 0.45 * s, cx + 1.05 * s, cy + 0.45 * s],
                fill=WHITE)
    for dx in (-0.7, 0.0, 0.7):
        d.rectangle([cx + dx * s - 0.22 * s, cy - 0.28 * s,
                     cx + dx * s + 0.22 * s, cy + 0.28 * s], fill=NAVY)
    d.line([(cx - 1.05 * s, cy + 0.75 * s), (cx + 1.05 * s, cy + 0.75 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cuboid(d, cx, cy, s):
    # a cuboid: a 3-D box drawn with two offset rectangles
    d.rectangle([cx - 0.85 * s, cy - 0.5 * s, cx + 0.35 * s, cy + 0.7 * s],
                outline=WHITE, width=8)
    d.rectangle([cx - 0.35 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.35 * s],
                outline=GOLD, width=8)
    d.line([(cx - 0.85 * s, cy - 0.5 * s), (cx - 0.35 * s, cy - 0.85 * s)],
           fill=WHITE, width=7)
    d.line([(cx + 0.35 * s, cy - 0.5 * s), (cx + 0.85 * s, cy - 0.85 * s)],
           fill=WHITE, width=7)
    d.line([(cx + 0.35 * s, cy + 0.7 * s), (cx + 0.85 * s, cy + 0.35 * s)],
           fill=WHITE, width=7)
    _dot(d, cx - 1.0 * s, cy + 0.9 * s, 0.09 * s, SKY)


def _w_spheroid(d, cx, cy, s):
    # a spheroid: a squashed sphere — a wide ellipse with an axis
    d.ellipse([cx - 1.0 * s, cy - 0.6 * s, cx + 1.0 * s, cy + 0.6 * s],
              fill=WHITE)
    d.line([(cx, cy - 0.95 * s), (cx, cy + 0.95 * s)], fill=GOLD, width=7)
    _dot(d, cx, cy - 0.95 * s, 0.1 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_trapezoid(d, cx, cy, s):
    # a trapezoid: a four-sided figure with one pair of parallel sides
    d.polygon([(cx - 0.55 * s, cy - 0.7 * s), (cx + 0.55 * s, cy - 0.7 * s),
               (cx + 1.0 * s, cy + 0.7 * s), (cx - 1.0 * s, cy + 0.7 * s)],
              fill=WHITE)
    d.line([(cx - 0.55 * s, cy - 0.7 * s), (cx + 0.55 * s, cy - 0.7 * s)],
           fill=GOLD, width=8)
    d.line([(cx - 1.0 * s, cy + 0.7 * s), (cx + 1.0 * s, cy + 0.7 * s)],
           fill=GOLD, width=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_ovoid(d, cx, cy, s):
    # ovoid: egg-shaped — a tall rounded oval
    d.ellipse([cx - 0.65 * s, cy - 0.95 * s, cx + 0.65 * s, cy + 0.95 * s],
              fill=WHITE)
    d.ellipse([cx - 0.4 * s, cy - 0.7 * s, cx + 0.4 * s, cy + 0.1 * s],
              fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cycloid(d, cx, cy, s):
    # a cycloid: the curve traced by a rolling wheel
    pts = []
    for k in range(41):
        t = k / 40
        x = cx - 1.0 * s + t * 2.0 * s
        y = cy + 0.5 * s - 0.55 * s * abs(math.sin(t * math.pi * 2))
        pts.append((x, y))
    d.line(pts, fill=GOLD, width=8, joint='curve')
    wheel(d, cx - 0.5 * s, cy - 0.35 * s, 0.35 * s, WHITE)
    d.line([(cx - 1.05 * s, cy + 0.75 * s), (cx + 1.05 * s, cy + 0.75 * s)],
           fill=WHITE, width=6)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_conoid(d, cx, cy, s):
    # a conoid: cone-shaped — a triangle over an ellipse base
    d.polygon([(cx, cy - 0.95 * s), (cx + 0.8 * s, cy + 0.5 * s),
               (cx - 0.8 * s, cy + 0.5 * s)], fill=WHITE)
    d.ellipse([cx - 0.9 * s, cy + 0.35 * s, cx + 0.9 * s, cy + 0.85 * s],
              fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_metalloid(d, cx, cy, s):
    # a metalloid: half metal, half not — a bar split gold and grey
    d.rectangle([cx - 0.95 * s, cy - 0.4 * s, cx, cy + 0.4 * s], fill=GOLD)
    d.rectangle([cx, cy - 0.4 * s, cx + 0.95 * s, cy + 0.4 * s], fill=SKY)
    _bolt(d, cx, cy - 0.75 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_alkaloid(d, cx, cy, s):
    # an alkaloid: a plant chemical — a leaf over a bottle
    bottle(d, cx - 0.15 * s, cy + 0.25 * s, 0.65 * s, SKY)
    sprout(d, cx + 0.55 * s, cy - 0.45 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GREEN)


def _w_steroid(d, cx, cy, s):
    # a steroid: a medicine bottle with a strong arm
    bottle(d, cx - 0.4 * s, cy - 0.1 * s, 0.7 * s, WHITE)
    d.line([(cx + 0.45 * s, cy - 0.6 * s), (cx + 0.9 * s, cy - 0.6 * s)],
           fill=GOLD, width=10)
    d.ellipse([cx + 0.65 * s, cy - 0.75 * s, cx + 1.0 * s, cy - 0.4 * s],
              fill=RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_thyroid(d, cx, cy, s):
    # the thyroid: a butterfly-shaped gland at the throat
    figure(d, cx, cy + 0.2 * s, 0.8 * s, WHITE)
    d.ellipse([cx - 0.35 * s, cy - 0.25 * s, cx, cy + 0.1 * s], fill=RED)
    d.ellipse([cx, cy - 0.25 * s, cx + 0.35 * s, cy + 0.1 * s], fill=RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_adenoid(d, cx, cy, s):
    # an adenoid: swollen tissue at the back of the nose — a red spot
    figure(d, cx - 0.2 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _frown(d, cx - 0.2 * s, cy + 0.2 * s, 0.75 * s)
    _dot(d, cx - 0.2 * s, cy - 0.25 * s, 0.16 * s, RED)
    _dot(d, cx + 0.85 * s, cy - 0.7 * s, 0.09 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_tabloid(d, cx, cy, s):
    # a tabloid: a small sensational newspaper
    doc(d, cx - 0.15 * s, cy - 0.05 * s, 0.75 * s)
    _bolt(d, cx + 0.7 * s, cy - 0.55 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_polaroid(d, cx, cy, s):
    # a polaroid: an instant photo sliding out of a camera frame
    photo(d, cx - 0.15 * s, cy - 0.25 * s, 0.7 * s)
    d.rectangle([cx - 0.55 * s, cy + 0.45 * s, cx + 0.25 * s, cy + 0.95 * s],
                fill=WHITE)
    sun(d, cx + 0.75 * s, cy + 0.55 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_paranoid(d, cx, cy, s):
    # paranoid: a fearful figure watched by a big eye
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.65 * s, WHITE)
    _frown(d, cx - 0.35 * s, cy + 0.3 * s, 0.65 * s)
    eye(d, cx + 0.6 * s, cy - 0.5 * s, 0.45 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_factoid(d, cx, cy, s):
    # a factoid: a statement passed around as fact, crossed out
    _bubble(d, cx - 0.15 * s, cy - 0.25 * s, 0.8 * s)
    redx(d, cx - 0.15 * s, cy - 0.25 * s, 0.45 * s, RED, 11)
    figure(d, cx + 0.75 * s, cy + 0.55 * s, 0.45 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_petaloid(d, cx, cy, s):
    # petaloid: petal-like — a single large petal
    d.ellipse([cx - 0.5 * s, cy - 0.9 * s, cx + 0.5 * s, cy + 0.9 * s],
              fill=RED)
    d.line([(cx, cy - 0.9 * s), (cx, cy + 0.9 * s)], fill=GOLD, width=6)
    _flower(d, cx + 0.75 * s, cy + 0.6 * s, 0.25 * s, SKY, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)

# ------------------------------------------------------------------ -wise video
def _w_clockwise(d, cx, cy, s):
    # clockwise: a clock with a curved arrow turning right
    _clock_arrow(d, cx, cy, 0.85 * s, clockwise=True)
    _dot(d, cx - 1.0 * s, cy + 0.9 * s, 0.09 * s, SKY)


def _w_otherwise(d, cx, cy, s):
    # otherwise: if not this way, then that way — a fork
    figure(d, cx, cy + 0.55 * s, 0.55 * s, WHITE)
    d.line([(cx, cy + 0.1 * s), (cx - 0.85 * s, cy - 0.75 * s)],
           fill=WHITE, width=8)
    d.line([(cx, cy + 0.1 * s), (cx + 0.85 * s, cy - 0.75 * s)],
           fill=GOLD, width=8)
    arrow_left(d, cx - 0.15 * s, cx - 1.1 * s, cy - 0.8 * s, WHITE, w=7)
    arrow_right(d, cx + 0.15 * s, cx + 1.1 * s, cy - 0.8 * s, GOLD, w=7)
    _dot(d, cx, cy + 0.95 * s, 0.09 * s, RED)


def _w_likewise(d, cx, cy, s):
    # likewise: the same again — two figures doing the same thing
    fig2(d, cx, cy + 0.2 * s, 0.75 * s)
    arrow_right(d, cx - 0.9 * s, cx + 0.9 * s, cy - 0.7 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ -wise added
def _w_anticlockwise(d, cx, cy, s):
    # anticlockwise: a clock with a curved arrow turning left
    _clock_arrow(d, cx, cy, 0.85 * s, clockwise=False)
    _dot(d, cx - 1.0 * s, cy + 0.9 * s, 0.09 * s, GOLD)


def _w_lengthwise(d, cx, cy, s):
    # lengthwise: along the length — a long vertical arrow and ruler
    ruler(d, cx - 0.3 * s, cy, 0.7 * s)
    arrow_up(d, cx + 0.7 * s, cy + 0.85 * s, cy - 0.85 * s, GOLD, w=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_crosswise(d, cx, cy, s):
    # crosswise: across — two arrows crossing
    arrow_right(d, cx - 1.0 * s, cx + 1.0 * s, cy - 0.45 * s, WHITE, w=8)
    arrow_right(d, cx - 1.0 * s, cx + 1.0 * s, cy + 0.45 * s, GOLD, w=8)
    d.line([(cx - 0.85 * s, cy - 0.85 * s), (cx + 0.85 * s, cy + 0.85 * s)],
           fill=RED, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_sidewise(d, cx, cy, s):
    # sidewise: sideways — a figure stepping to the side
    figure(d, cx - 0.2 * s, cy + 0.15 * s, 0.7 * s, WHITE)
    arrow_right(d, cx - 0.9 * s, cx + 1.0 * s, cy - 0.65 * s, GOLD, w=8)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, RED)


def _w_edgewise(d, cx, cy, s):
    # edgewise: from the edge — a thin edge-on board and an arrow
    d.rectangle([cx - 0.12 * s, cy - 0.95 * s, cx + 0.12 * s, cy + 0.95 * s],
                fill=WHITE)
    arrow_right(d, cx - 1.0 * s, cx + 0.9 * s, cy, GOLD, w=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_stepwise(d, cx, cy, s):
    # stepwise: step by step — stairs climbing up
    stairs_up(d, cx - 1.0 * s, cy + 0.1 * s, 0.55 * s, 0.32 * s, n=3,
              color=WHITE)
    figure(d, cx + 0.7 * s, cy - 0.55 * s, 0.45 * s, GOLD)
    check(d, cx + 0.85 * s, cy + 0.75 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_pairwise(d, cx, cy, s):
    # pairwise: in pairs — two linked rings, twice
    ring(d, cx - 0.55 * s, cy - 0.4 * s, 0.45 * s, GOLD, 8)
    ring(d, cx + 0.05 * s, cy - 0.4 * s, 0.45 * s, WHITE, 8)
    ring(d, cx - 0.55 * s, cy + 0.5 * s, 0.45 * s, SKY, 8)
    ring(d, cx + 0.05 * s, cy + 0.5 * s, 0.45 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_piecewise(d, cx, cy, s):
    # piecewise: bit by bit — two squares with a gap between them
    d.rectangle([cx - 0.95 * s, cy - 0.7 * s, cx - 0.15 * s, cy + 0.1 * s],
                fill=WHITE)
    d.rectangle([cx + 0.15 * s, cy + 0.1 * s, cx + 0.95 * s, cy + 0.9 * s],
                fill=GOLD)
    d.rectangle([cx - 0.15 * s, cy - 0.7 * s, cx + 0.65 * s, cy + 0.1 * s],
                outline=SKY, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_coastwise(d, cx, cy, s):
    # coastwise: along the coast — waves beside a curving shore
    waves(d, cx - 0.35 * s, cy + 0.45 * s, 0.6 * s, SKY, n=3, w=6)
    pts = []
    for k in range(21):
        t = k / 20
        pts.append((cx + 0.2 * s + 0.25 * s * math.sin(t * math.pi * 2),
                    cy - 0.9 * s + t * 1.8 * s))
    d.line(pts, fill=GOLD, width=8, joint='curve')
    tree(d, cx + 0.7 * s, cy - 0.5 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_slantwise(d, cx, cy, s):
    # slantwise: diagonally — a long diagonal arrow
    d.line([(cx - 1.0 * s, cy + 0.85 * s), (cx + 0.85 * s, cy - 0.8 * s)],
           fill=GOLD, width=9)
    d.polygon([(cx + 0.85 * s, cy - 0.8 * s), (cx + 0.45 * s, cy - 0.8 * s),
               (cx + 0.85 * s, cy - 0.4 * s)], fill=GOLD)
    ruler(d, cx - 0.5 * s, cy + 0.5 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_weatherwise(d, cx, cy, s):
    # weatherwise: as far as the weather goes — cloud, sun, check
    cloud(d, cx - 0.35 * s, cy - 0.35 * s, 0.55 * s, WHITE)
    sun(d, cx + 0.65 * s, cy - 0.55 * s, 0.3 * s)
    check(d, cx + 0.7 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_timewise(d, cx, cy, s):
    # timewise: as far as time goes — a clock with a check
    clock(d, cx - 0.15 * s, cy - 0.1 * s, 0.7 * s)
    check(d, cx + 0.75 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_moneywise(d, cx, cy, s):
    # moneywise: as far as money goes — a coin with a check
    coin(d, cx - 0.15 * s, cy - 0.1 * s, 0.7 * s)
    check(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_pricewise(d, cx, cy, s):
    # pricewise: as far as price goes — a price tag on a coin
    coin(d, cx - 0.3 * s, cy + 0.15 * s, 0.6 * s)
    d.polygon([(cx + 0.25 * s, cy - 0.75 * s), (cx + 0.95 * s, cy - 0.75 * s),
               (cx + 0.95 * s, cy - 0.15 * s), (cx + 0.6 * s, cy + 0.15 * s),
               (cx + 0.25 * s, cy - 0.15 * s)], fill=GOLD)
    _dot(d, cx + 0.35 * s, cy - 0.45 * s, 0.07 * s, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_healthwise(d, cx, cy, s):
    # healthwise: as far as health goes — a heart with a check
    heart(d, cx - 0.15 * s, cy - 0.1 * s, 0.7 * s, RED)
    check(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_careerwise(d, cx, cy, s):
    # careerwise: as far as career goes — stairs to a trophy
    stairs_up(d, cx - 1.0 * s, cy + 0.3 * s, 0.5 * s, 0.3 * s, n=3,
              color=WHITE)
    trophy(d, cx + 0.7 * s, cy - 0.45 * s, 0.45 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_businesswise(d, cx, cy, s):
    # businesswise: as far as business goes — a briefcase and a coin
    bag(d, cx - 0.25 * s, cy + 0.1 * s, 0.75 * s)
    coin(d, cx + 0.75 * s, cy - 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_budgetwise(d, cx, cy, s):
    # budgetwise: as far as the budget goes — a ledger with a coin
    doc(d, cx - 0.25 * s, cy - 0.05 * s, 0.7 * s)
    coin(d, cx + 0.75 * s, cy + 0.5 * s, 0.3 * s)
    check(d, cx + 0.7 * s, cy - 0.6 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_contrariwise(d, cx, cy, s):
    # contrariwise: on the contrary — two arrows pulling apart
    arrow_left(d, cx + 0.2 * s, cx - 1.2 * s, cy - 0.35 * s, SKY, w=9)
    arrow_right(d, cx - 0.2 * s, cx + 1.2 * s, cy + 0.35 * s, GOLD, w=9)
    redx(d, cx, cy, 0.3 * s, RED, 9)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, WHITE)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_pre1_ette(d, cx, cy, s):
    """-ette thumbnail: smallness — a big box beside a tiny box."""
    box(d, cx - 0.55 * s, cy + 0.1 * s, 0.7 * s)
    box(d, cx + 0.65 * s, cy + 0.45 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_pre1_ics(d, cx, cy, s):
    """-ics thumbnail: a science — a book with an atom above it."""
    book(d, cx, cy + 0.55 * s, 0.55 * s)
    _dot(d, cx, cy - 0.45 * s, 0.2 * s, GOLD)
    d.ellipse([cx - 0.85 * s, cy - 0.75 * s, cx + 0.85 * s, cy - 0.15 * s],
              outline=WHITE, width=7)
    d.ellipse([cx - 0.3 * s, cy - 0.95 * s, cx + 0.3 * s, cy + 0.05 * s],
              outline=SKY, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _p_prefix_pre1_let(d, cx, cy, s):
    """-let thumbnail: a small thing — a tiny drop beside a small box."""
    drop(d, cx - 0.4 * s, cy - 0.2 * s, 0.5 * s, SKY)
    box(d, cx + 0.6 * s, cy + 0.35 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_pre1_like(d, cx, cy, s):
    """-like thumbnail: resemblance — two matching shapes side by side."""
    d.ellipse([cx - 0.95 * s, cy - 0.6 * s, cx - 0.15 * s, cy + 0.6 * s],
              fill=WHITE)
    d.ellipse([cx + 0.15 * s, cy - 0.6 * s, cx + 0.95 * s, cy + 0.6 * s],
              fill=GOLD)
    _dot(d, cx - 0.55 * s, cy, 0.1 * s, NAVY)
    _dot(d, cx + 0.55 * s, cy, 0.1 * s, NAVY)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, SKY)


def _p_prefix_pre1_ling(d, cx, cy, s):
    """-ling thumbnail: a young one — a small bird in a nest."""
    d.arc([cx - 0.85 * s, cy - 0.2 * s, cx + 0.85 * s, cy + 0.9 * s],
          0, 180, fill=GOLD, width=9)
    _bird(d, cx, cy - 0.35 * s, 0.5 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _p_prefix_pre1_oid(d, cx, cy, s):
    """-oid thumbnail: like / resembling — two overlapping ellipses."""
    d.ellipse([cx - 0.9 * s, cy - 0.6 * s, cx + 0.2 * s, cy + 0.6 * s],
              outline=WHITE, width=8)
    d.ellipse([cx - 0.2 * s, cy - 0.6 * s, cx + 0.9 * s, cy + 0.6 * s],
              outline=GOLD, width=8)
    _dot(d, cx, cy, 0.12 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_pre1_wise(d, cx, cy, s):
    """-wise thumbnail: direction / regard — four arrows from a centre."""
    arrow_up(d, cx, cy + 0.35 * s, cy - 1.05 * s, GOLD, w=8)
    arrow_down(d, cx, cy - 0.35 * s, cy + 1.05 * s, WHITE, w=8)
    arrow_left(d, cx + 0.35 * s, cx - 1.05 * s, cy, SKY, w=8)
    arrow_right(d, cx - 0.35 * s, cx + 1.05 * s, cy, GOLD, w=8)
    _dot(d, cx, cy, 0.12 * s, RED)


# ------------------------------------------------------------------ registry
PICTOS = {
    'cigarette': _w_cigarette, 'cassette': _w_cassette,
    'statuette': _w_statuette, 'kitchenette': _w_kitchenette,
    'dinette': _w_dinette, 'novelette': _w_novelette,
    'launderette': _w_launderette, 'majorette': _w_majorette,
    'usherette': _w_usherette, 'bachelorette': _w_bachelorette,
    'brunette': _w_brunette, 'suffragette': _w_suffragette,
    'maisonette': _w_maisonette, 'towelette': _w_towelette,
    'leatherette': _w_leatherette, 'flannelette': _w_flannelette,
    'rosette': _w_rosette, 'palette': _w_palette,
    'marionette': _w_marionette, 'pipette': _w_pipette,
    'vignette': _w_vignette,
    'economics': _w_economics, 'politics': _w_politics,
    'ethics': _w_ethics, 'physics': _w_physics,
    'mathematics': _w_mathematics, 'athletics': _w_athletics,
    'gymnastics': _w_gymnastics, 'acrobatics': _w_acrobatics,
    'electronics': _w_electronics, 'robotics': _w_robotics,
    'genetics': _w_genetics, 'linguistics': _w_linguistics,
    'acoustics': _w_acoustics, 'optics': _w_optics,
    'statistics': _w_statistics, 'mechanics': _w_mechanics,
    'aerodynamics': _w_aerodynamics, 'thermodynamics': _w_thermodynamics,
    'ceramics': _w_ceramics, 'graphics': _w_graphics,
    'logistics': _w_logistics, 'phonetics': _w_phonetics,
    'aesthetics': _w_aesthetics,
    'leaflet': _w_leaflet, 'booklet': _w_booklet,
    'droplet': _w_droplet, 'piglet': _w_piglet,
    'owlet': _w_owlet, 'bracelet': _w_bracelet,
    'anklet': _w_anklet, 'armlet': _w_armlet,
    'ringlet': _w_ringlet, 'streamlet': _w_streamlet,
    'islet': _w_islet, 'flatlet': _w_flatlet,
    'starlet': _w_starlet, 'kinglet': _w_kinglet,
    'eyelet': _w_eyelet, 'cutlet': _w_cutlet,
    'wavelet': _w_wavelet, 'coverlet': _w_coverlet,
    'rootlet': _w_rootlet, 'gauntlet': _w_gauntlet,
    'lifelike': _w_lifelike, 'childlike': _w_childlike,
    'businesslike': _w_businesslike, 'catlike': _w_catlike,
    'doglike': _w_doglike, 'birdlike': _w_birdlike,
    'apelike': _w_apelike, 'snakelike': _w_snakelike,
    'dreamlike': _w_dreamlike, 'warlike': _w_warlike,
    'godlike': _w_godlike, 'ladylike': _w_ladylike,
    'statesmanlike': _w_statesmanlike, 'sportsmanlike': _w_sportsmanlike,
    'glasslike': _w_glasslike, 'parklike': _w_parklike,
    'boxlike': _w_boxlike, 'shelllike': _w_shelllike,
    'threadlike': _w_threadlike, 'needlelike': _w_needlelike,
    'starlike': _w_starlike, 'cloudlike': _w_cloudlike,
    'homelike': _w_homelike,
    'seedling': _w_seedling, 'sibling': _w_sibling,
    'duckling': _w_duckling, 'sapling': _w_sapling,
    'gosling': _w_gosling, 'fledgling': _w_fledgling,
    'hatchling': _w_hatchling, 'nestling': _w_nestling,
    'yearling': _w_yearling, 'fingerling': _w_fingerling,
    'darling': _w_darling, 'foundling': _w_foundling,
    'underling': _w_underling, 'weakling': _w_weakling,
    'earthling': _w_earthling, 'princeling': _w_princeling,
    'hireling': _w_hireling, 'codling': _w_codling,
    'starling': _w_starling, 'suckling': _w_suckling,
    'youngling': _w_youngling, 'stripling': _w_stripling,
    'asteroid': _w_asteroid, 'humanoid': _w_humanoid,
    'android': _w_android, 'celluloid': _w_celluloid,
    'cuboid': _w_cuboid, 'spheroid': _w_spheroid,
    'trapezoid': _w_trapezoid, 'ovoid': _w_ovoid,
    'cycloid': _w_cycloid, 'conoid': _w_conoid,
    'metalloid': _w_metalloid, 'alkaloid': _w_alkaloid,
    'steroid': _w_steroid, 'thyroid': _w_thyroid,
    'adenoid': _w_adenoid, 'tabloid': _w_tabloid,
    'polaroid': _w_polaroid, 'paranoid': _w_paranoid,
    'factoid': _w_factoid, 'petaloid': _w_petaloid,
    'clockwise': _w_clockwise, 'otherwise': _w_otherwise,
    'likewise': _w_likewise, 'anticlockwise': _w_anticlockwise,
    'lengthwise': _w_lengthwise, 'crosswise': _w_crosswise,
    'sidewise': _w_sidewise, 'edgewise': _w_edgewise,
    'stepwise': _w_stepwise, 'pairwise': _w_pairwise,
    'piecewise': _w_piecewise, 'coastwise': _w_coastwise,
    'slantwise': _w_slantwise, 'weatherwise': _w_weatherwise,
    'timewise': _w_timewise, 'moneywise': _w_moneywise,
    'pricewise': _w_pricewise, 'healthwise': _w_healthwise,
    'careerwise': _w_careerwise, 'businesswise': _w_businesswise,
    'budgetwise': _w_budgetwise, 'contrariwise': _w_contrariwise,
    'prefix-pre1-ette': _p_prefix_pre1_ette,
    'prefix-pre1-ics': _p_prefix_pre1_ics,
    'prefix-pre1-let': _p_prefix_pre1_let,
    'prefix-pre1-like': _p_prefix_pre1_like,
    'prefix-pre1-ling': _p_prefix_pre1_ling,
    'prefix-pre1-oid': _p_prefix_pre1_oid,
    'prefix-pre1-wise': _p_prefix_pre1_wise,
}
