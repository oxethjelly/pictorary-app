#!/usr/bin/env python3
"""Pictograms for Pictorary — Batch 8 Run 8D: 準1級・新規語根6本
manu- / struct- / rupt- / sens- / nov- / vol- (109 words + 6 thumbnails).

Style: same flat pictogram style as picto_v21_run1 (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
small gold dots / plus marks are used as accents instead.

Meanings follow tools/batch8-run4-clean.json (meaning / how / note).
Hard-to-picture abstract words use a simple concrete symbol, object
or diagram/arrow motif, never blank. Near-synonyms are told apart
by a different motif (e.g. corrupt vs corruption vs corruptible,
emancipate vs emancipation vs manumit, innovate vs innovation vs
innovative, renew vs renewal vs renovate vs renovation).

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


def _plus(d, cx, cy, s, color=GOLD, w=10):
    d.line([(cx - 0.5 * s, cy), (cx + 0.5 * s, cy)], fill=color, width=w)
    d.line([(cx, cy - 0.5 * s), (cx, cy + 0.5 * s)], fill=color, width=w)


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


def _ballot(d, cx, cy, s, color=WHITE):
    """A ballot box with a slot and a paper going in."""
    d.rectangle([cx - 0.7 * s, cy - 0.2 * s, cx + 0.7 * s, cy + 0.85 * s],
                fill=color)
    d.line([(cx - 0.35 * s, cy - 0.2 * s), (cx + 0.35 * s, cy - 0.2 * s)],
           fill=NAVY, width=7)
    d.polygon([(cx - 0.3 * s, cy - 0.2 * s), (cx + 0.25 * s, cy - 0.2 * s),
               (cx + 0.15 * s, cy - 0.85 * s), (cx - 0.4 * s, cy - 0.85 * s)],
              fill=SKY)
    check(d, cx, cy + 0.35 * s, 0.3 * s, GREEN)


def _podium(d, cx, cy, s, color=WHITE):
    d.polygon([(cx - 0.6 * s, cy - 0.5 * s), (cx + 0.6 * s, cy - 0.5 * s),
               (cx + 0.45 * s, cy + 0.9 * s), (cx - 0.45 * s, cy + 0.9 * s)],
              fill=color)
    d.line([(cx - 0.6 * s, cy - 0.5 * s), (cx + 0.6 * s, cy - 0.5 * s)],
           fill=GOLD, width=8)


def _bubble(d, cx, cy, s, color=WHITE):
    d.ellipse([cx - 0.55 * s, cy - 0.45 * s, cx + 0.55 * s, cy + 0.45 * s],
              outline=color, width=6)
    d.polygon([(cx - 0.3 * s, cy + 0.35 * s), (cx - 0.55 * s, cy + 0.8 * s),
               (cx + 0.05 * s, cy + 0.42 * s)], outline=color, width=5)


def _hand(d, cx, cy, s, color=WHITE):
    """Open hand, palm up: rounded palm + four fingers + thumb."""
    d.rounded_rectangle([cx - 0.55 * s, cy - 0.1 * s,
                         cx + 0.55 * s, cy + 0.75 * s],
                        radius=int(0.25 * s), fill=color)
    for i in range(4):
        fx = cx + (i - 1.5) * 0.28 * s
        d.rounded_rectangle([fx - 0.11 * s, cy - 0.85 * s,
                             fx + 0.11 * s, cy - 0.05 * s],
                            radius=int(0.1 * s), fill=color)
    d.rounded_rectangle([cx - 0.95 * s, cy - 0.15 * s,
                         cx - 0.5 * s, cy + 0.15 * s],
                        radius=int(0.1 * s), fill=color)


def _fist(d, cx, cy, s, color=WHITE):
    """Closed fist: rounded block + knuckle bumps."""
    d.rounded_rectangle([cx - 0.55 * s, cy - 0.35 * s,
                         cx + 0.55 * s, cy + 0.55 * s],
                        radius=int(0.2 * s), fill=color)
    for i in range(4):
        fx = cx + (i - 1.5) * 0.26 * s
        d.ellipse([fx - 0.12 * s, cy - 0.55 * s,
                   fx + 0.12 * s, cy - 0.2 * s], fill=color)
    d.rectangle([cx - 0.35 * s, cy + 0.55 * s, cx + 0.35 * s, cy + 0.9 * s],
                fill=color)


def _crack(d, cx, cy, s, color=RED, w=8):
    """A jagged crack line across the picture."""
    d.line([(cx - 0.9 * s, cy - 0.7 * s), (cx - 0.3 * s, cy - 0.25 * s),
            (cx - 0.6 * s, cy + 0.15 * s), (cx, cy + 0.45 * s),
            (cx - 0.3 * s, cy + 0.75 * s), (cx + 0.3 * s, cy + 1.0 * s)],
           fill=color, width=w, joint='curve')


def _volcano(d, cx, cy, s, color=ORANGE):
    """A volcano cone with lava + smoke puffs."""
    d.polygon([(cx - 0.9 * s, cy + 0.9 * s), (cx - 0.35 * s, cy - 0.5 * s),
               (cx + 0.35 * s, cy - 0.5 * s), (cx + 0.9 * s, cy + 0.9 * s)],
              fill=color)
    d.polygon([(cx - 0.35 * s, cy - 0.5 * s), (cx + 0.35 * s, cy - 0.5 * s),
               (cx + 0.15 * s, cy - 0.1 * s), (cx - 0.15 * s, cy - 0.1 * s)],
              fill=RED)
    d.ellipse([cx - 0.45 * s, cy - 1.0 * s, cx - 0.05 * s, cy - 0.6 * s],
              fill=WHITE)
    d.ellipse([cx + 0.05 * s, cy - 0.85 * s, cx + 0.45 * s, cy - 0.45 * s],
              fill=WHITE)


def _ear(d, cx, cy, s, color=WHITE):
    """A simple ear: outer arc + inner curve."""
    d.arc([cx - 0.5 * s, cy - 0.7 * s, cx + 0.5 * s, cy + 0.7 * s],
          start=270, end=90, fill=color, width=8)
    d.line([(cx + 0.35 * s, cy - 0.7 * s), (cx + 0.35 * s, cy + 0.7 * s)],
           fill=color, width=8)
    d.arc([cx - 0.25 * s, cy - 0.35 * s, cx + 0.25 * s, cy + 0.35 * s],
          start=90, end=270, fill=color, width=6)
    d.ellipse([cx - 0.08 * s, cy - 0.1 * s, cx + 0.08 * s, cy + 0.1 * s],
              fill=color)


def _chain(d, cx, cy, s, color=WHITE, broken=False):
    """Two chain links side by side; broken adds a red crack gap."""
    d.ellipse([cx - 0.7 * s, cy - 0.35 * s, cx + 0.05 * s, cy + 0.35 * s],
              outline=color, width=8)
    d.ellipse([cx - 0.05 * s, cy - 0.35 * s, cx + 0.7 * s, cy + 0.35 * s],
              outline=color, width=8)
    if broken:
        d.line([(cx - 0.15 * s, cy - 0.45 * s), (cx + 0.15 * s, cy + 0.45 * s)],
               fill=RED, width=9)


def _burst(d, cx, cy, s, color=GOLD):
    """A bright new star-like burst WITHOUT a star shape: round core
    + radiating straight rays (nova / supernova)."""
    d.ellipse([cx - 0.35 * s, cy - 0.35 * s, cx + 0.35 * s, cy + 0.35 * s],
              fill=color)
    for a in range(0, 360, 45):
        r = math.radians(a)
        d.line([(cx + 0.5 * s * math.cos(r), cy + 0.5 * s * math.sin(r)),
                (cx + 0.95 * s * math.cos(r), cy + 0.95 * s * math.sin(r))],
               fill=color, width=8)


def _refresh(d, cx, cy, s, color=GOLD):
    """Circular refresh arrow (renew / renewal)."""
    d.arc([cx - 0.6 * s, cy - 0.6 * s, cx + 0.6 * s, cy + 0.6 * s],
          start=40, end=320, fill=color, width=9)
    d.polygon([(cx + 0.45 * s, cy - 0.75 * s), (cx + 0.85 * s, cy - 0.45 * s),
               (cx + 0.3 * s, cy - 0.3 * s)], fill=color)


def _factory(d, cx, cy, s, color=WHITE):
    """Factory: two sheds + chimney with smoke."""
    d.rectangle([cx - 0.9 * s, cy - 0.1 * s, cx + 0.1 * s, cy + 0.8 * s],
                fill=color)
    d.polygon([(cx - 0.9 * s, cy - 0.1 * s), (cx - 0.4 * s, cy - 0.55 * s),
               (cx + 0.1 * s, cy - 0.1 * s)], fill=color)
    d.rectangle([cx + 0.2 * s, cy + 0.2 * s, cx + 0.9 * s, cy + 0.8 * s],
                fill=color)
    d.rectangle([cx + 0.55 * s, cy - 0.7 * s, cx + 0.85 * s, cy + 0.2 * s],
                fill=color)
    d.ellipse([cx + 0.45 * s, cy - 1.0 * s, cx + 0.75 * s, cy - 0.7 * s],
              fill=SKY)
    d.ellipse([cx + 0.75 * s, cy - 1.15 * s, cx + 1.05 * s, cy - 0.85 * s],
              fill=SKY)


def _bricks(d, cx, cy, s, color=ORANGE, rows=3):
    """A small stack of bricks."""
    for r in range(rows):
        for c in range(2):
            x = cx + (c - 0.5) * 0.55 * s + (0.27 * s if r % 2 else 0)
            y = cy + (r - 1) * 0.45 * s
            d.rectangle([x - 0.25 * s, y - 0.18 * s,
                         x + 0.25 * s, y + 0.18 * s], fill=color)


def _frame_building(d, cx, cy, s, color=WHITE):
    """A building skeleton: outline frame + floor beams."""
    d.rectangle([cx - 0.8 * s, cy - 0.9 * s, cx + 0.8 * s, cy + 0.9 * s],
                outline=color, width=8)
    for y in (-0.3, 0.3):
        d.line([(cx - 0.8 * s, cy + y * s), (cx + 0.8 * s, cy + y * s)],
               fill=color, width=7)
    d.line([(cx, cy - 0.9 * s), (cx, cy + 0.9 * s)], fill=color, width=7)


def _door(d, cx, cy, s, color=WHITE):
    """A doorway frame."""
    d.rectangle([cx - 0.6 * s, cy - 0.9 * s, cx + 0.6 * s, cy + 0.9 * s],
                outline=color, width=9)
    d.ellipse([cx + 0.3 * s, cy - 0.05 * s, cx + 0.45 * s, cy + 0.1 * s],
              fill=GOLD)


def _cuffs(d, cx, cy, s, color=WHITE):
    """Handcuffs: two separated rings joined by a visible chain of
    small links; the right ring is open at the top (an unlocked cuff).
    The old version drew two touching rings, which read as eyeglasses
    (eye check 2026-12-27)."""
    r = 0.36 * s
    # left ring (closed)
    d.ellipse([cx - 0.62 * s - r, cy - r, cx - 0.62 * s + r, cy + r],
              outline=color, width=9)
    # right ring, open at the top (gap 250-290 deg)
    d.arc([cx + 0.62 * s - r, cy - r, cx + 0.62 * s + r, cy + r],
          start=290, end=250, fill=color, width=9)
    # chain: three small links between the rings
    for lx in (-0.28, 0.0, 0.28):
        d.ellipse([cx + lx * s - 0.11 * s, cy - 0.11 * s,
                   cx + lx * s + 0.11 * s, cy + 0.11 * s],
                  outline=GOLD, width=6)
    key(d, cx + 0.55 * s, cy + 0.75 * s, 0.3 * s, GOLD)



# ------------------------------------------------------------------ manu- (hand)
def _w_manipulate(d, cx, cy, s):
    # operating / pulling strings: a hand above, strings down to a gear
    _hand(d, cx, cy - 0.55 * s, 0.55 * s, WHITE)
    for x in (-0.5, 0, 0.5):
        d.line([(cx + x * s, cy - 0.1 * s), (cx + x * s, cy + 0.35 * s)],
               fill=SKY, width=5)
    gear(d, cx, cy + 0.65 * s, 0.5 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_manufacture(d, cx, cy, s):
    # making by hand: factory + gear
    _factory(d, cx - 0.15 * s, cy - 0.1 * s, 0.75 * s)
    gear(d, cx + 0.75 * s, cy + 0.6 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_manuscript(d, cx, cy, s):
    # handwritten draft: a hand holding a pencil over a document
    doc(d, cx - 0.2 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    pencil(d, cx + 0.55 * s, cy - 0.35 * s, 0.45 * s, GOLD)
    _hand(d, cx - 0.75 * s, cy - 0.5 * s, 0.4 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_amanuensis(d, cx, cy, s):
    # one who writes for another: dictating figure + writing figure
    figure(d, cx - 0.55 * s, cy - 0.25 * s, 0.55 * s, WHITE)
    speech(d, cx - 0.55 * s, cy - 0.95 * s, 0.3 * s, SKY)
    figure(d, cx + 0.55 * s, cy + 0.15 * s, 0.55 * s, SKY)
    doc(d, cx + 0.55 * s, cy + 0.75 * s, 0.35 * s, GOLD)
    _dot(d, cx, cy - 1.0 * s, 0.08 * s, GOLD)


def _w_command(d, cx, cy, s):
    # ordering: a figure on a podium with a megaphone
    _podium(d, cx - 0.15 * s, cy + 0.5 * s, 0.6 * s)
    figure(d, cx - 0.15 * s, cy - 0.15 * s, 0.5 * s, WHITE)
    megaphone(d, cx + 0.65 * s, cy - 0.55 * s, 0.35 * s, GOLD)
    flag(d, cx + 0.8 * s, cy + 0.55 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_countermand(d, cx, cy, s):
    # cancelling an order: a document with a red X + a back arrow
    doc(d, cx, cy + 0.1 * s, 0.8 * s, WHITE)
    redx(d, cx, cy + 0.1 * s, 0.55 * s)
    arrow_left(d, cx - 0.9 * s, cx - 0.1 * s, cy - 0.85 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_demand(d, cx, cy, s):
    # strongly asking: a figure reaching for a rising coin
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    coin(d, cx + 0.6 * s, cy - 0.3 * s, 0.35 * s, GOLD)
    arrow_up(d, cx + 0.6 * s, cy + 0.15 * s, cy - 0.75 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_emancipate(d, cx, cy, s):
    # setting free from the hand: broken chain + arms-up figure
    _chain(d, cx, cy - 0.55 * s, 0.55 * s, WHITE, broken=True)
    figure(d, cx, cy + 0.35 * s, 0.6 * s, WHITE)
    d.line([(cx - 0.28 * s, cy + 0.25 * s), (cx - 0.62 * s, cy - 0.4 * s)],
           fill=WHITE, width=7)
    d.line([(cx + 0.28 * s, cy + 0.25 * s), (cx + 0.62 * s, cy - 0.4 * s)],
           fill=WHITE, width=7)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_emancipation(d, cx, cy, s):
    # the state of being freed: an open lock + a rising sun
    lock(d, cx - 0.35 * s, cy + 0.1 * s, 0.6 * s, GOLD)
    sun(d, cx + 0.65 * s, cy - 0.55 * s, 0.35 * s)
    _chain(d, cx + 0.55 * s, cy + 0.6 * s, 0.35 * s, WHITE, broken=True)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_handicraft(d, cx, cy, s):
    # hand skill: a hand holding a small crafted cup
    _hand(d, cx - 0.3 * s, cy + 0.35 * s, 0.6 * s, WHITE)
    cup(d, cx + 0.45 * s, cy - 0.45 * s, 0.45 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.55 * s, 0.08 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_manacle(d, cx, cy, s):
    # a handcuff: two rings + chain + key
    _cuffs(d, cx, cy, 0.75 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_manciple(d, cx, cy, s):
    # a steward in charge of provisions: figure + money bag + key
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.6 * s, WHITE)
    bag(d, cx + 0.6 * s, cy + 0.35 * s, 0.45 * s, GOLD)
    key(d, cx + 0.7 * s, cy - 0.55 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_mandate(d, cx, cy, s):
    # an authoritative order: a sealed document with a check
    doc(d, cx, cy + 0.1 * s, 0.8 * s, WHITE)
    d.ellipse([cx - 0.28 * s, cy - 0.55 * s, cx + 0.28 * s, cy + 0.01 * s],
              fill=GOLD)
    check(d, cx, cy + 0.45 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_maneuver(d, cx, cy, s):
    # steering / handling: a ship's wheel + a turning arrow
    wheel(d, cx, cy + 0.1 * s, 0.8 * s, WHITE)
    d.arc([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.9 * s],
          start=200, end=330, fill=GOLD, width=8)
    d.polygon([(cx + 0.75 * s, cy - 0.75 * s), (cx + 1.0 * s, cy - 0.45 * s),
               (cx + 0.55 * s, cy - 0.4 * s)], fill=GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_manicure(d, cx, cy, s):
    # caring for the hands/nails: a hand + a small brush
    _hand(d, cx - 0.15 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    pencil(d, cx + 0.7 * s, cy - 0.55 * s, 0.4 * s, RED)
    _dot(d, cx + 0.15 * s, cy - 0.75 * s, 0.08 * s, GOLD)
    _dot(d, cx - 0.4 * s, cy - 0.75 * s, 0.08 * s, GOLD)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_manipulation(d, cx, cy, s):
    # the act of operating (strings): a hand + a puppet figure on strings
    _hand(d, cx, cy - 0.6 * s, 0.5 * s, WHITE)
    for x in (-0.4, 0.4):
        d.line([(cx + x * s, cy - 0.2 * s), (cx + x * s, cy + 0.1 * s)],
               fill=SKY, width=5)
    figure(d, cx, cy + 0.45 * s, 0.5 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_manumit(d, cx, cy, s):
    # freeing a slave: an open hand releasing a bird
    _hand(d, cx - 0.25 * s, cy + 0.45 * s, 0.6 * s, WHITE)
    d.ellipse([cx + 0.35 * s, cy - 0.75 * s, cx + 0.95 * s, cy - 0.25 * s],
              fill=SKY)
    d.polygon([(cx + 0.9 * s, cy - 0.6 * s), (cx + 1.2 * s, cy - 0.45 * s),
               (cx + 0.9 * s, cy - 0.35 * s)], fill=GOLD)
    d.line([(cx + 0.35 * s, cy - 0.35 * s), (cx + 0.95 * s, cy - 0.35 * s)],
           fill=WHITE, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_recommend(d, cx, cy, s):
    # entrusting as good: a figure offering a heart to another figure
    figure(d, cx - 0.5 * s, cy + 0.15 * s, 0.55 * s, WHITE)
    heart(d, cx + 0.15 * s, cy - 0.35 * s, 0.35 * s, RED)
    figure(d, cx + 0.7 * s, cy + 0.25 * s, 0.45 * s, SKY)
    arrow_right(d, cx + 0.35 * s, cx + 0.55 * s, cy - 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_remand(d, cx, cy, s):
    # holding in custody: a figure behind bars + a lock
    figure(d, cx, cy + 0.1 * s, 0.55 * s, SKY)
    for x in (-0.75, -0.25, 0.25, 0.75):
        d.line([(cx + x * s, cy - 0.9 * s), (cx + x * s, cy + 0.9 * s)],
               fill=WHITE, width=8)
    lock(d, cx + 0.75 * s, cy + 0.75 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


# ------------------------------------------------------------------ struct- (build)
def _w_destruction(d, cx, cy, s):
    # built things collapsing: a building with a crack + falling pieces
    buildings(d, cx - 0.1 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    _crack(d, cx - 0.1 * s, cy + 0.1 * s, 0.8 * s, RED)
    d.rectangle([cx - 0.9 * s, cy + 0.75 * s, cx - 0.6 * s, cy + 1.0 * s],
                fill=GOLD)
    d.rectangle([cx + 0.6 * s, cy + 0.8 * s, cx + 0.9 * s, cy + 1.05 * s],
                fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_instruct(d, cx, cy, s):
    # building knowledge inside: teacher figure -> student figure + book
    figure(d, cx - 0.55 * s, cy - 0.1 * s, 0.55 * s, WHITE)
    book(d, cx - 0.55 * s, cy + 0.55 * s, 0.35 * s, GOLD)
    figure(d, cx + 0.55 * s, cy + 0.1 * s, 0.55 * s, SKY)
    arrow_right(d, cx - 0.1 * s, cx + 0.25 * s, cy - 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_structure(d, cx, cy, s):
    # what is built: a building frame + a ruler
    _frame_building(d, cx - 0.15 * s, cy, 0.75 * s)
    ruler(d, cx + 0.75 * s, cy + 0.55 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_constructive(d, cx, cy, s):
    # building up (positive): stacked bricks + a green plus
    _bricks(d, cx - 0.2 * s, cy + 0.1 * s, 0.7 * s, ORANGE, rows=3)
    _plus(d, cx + 0.75 * s, cy - 0.55 * s, 0.35 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_deconstruct(d, cx, cy, s):
    # taking a structure apart to analyse: separated blocks + magnifier
    d.rectangle([cx - 0.85 * s, cy - 0.6 * s, cx - 0.25 * s, cy - 0.1 * s],
                fill=WHITE)
    d.rectangle([cx + 0.25 * s, cy - 0.6 * s, cx + 0.85 * s, cy - 0.1 * s],
                fill=SKY)
    d.rectangle([cx - 0.3 * s, cy + 0.3 * s, cx + 0.3 * s, cy + 0.8 * s],
                fill=GOLD)
    mag(d, cx + 0.65 * s, cy + 0.55 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_indestructible(d, cx, cy, s):
    # cannot be broken: a shield in front of a building
    buildings(d, cx, cy + 0.25 * s, 0.65 * s, SKY)
    shield(d, cx, cy - 0.35 * s, 0.55 * s, WHITE)
    check(d, cx, cy - 0.35 * s, 0.25 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_industrial(d, cx, cy, s):
    # of industry: a factory + a gear
    _factory(d, cx - 0.15 * s, cy - 0.05 * s, 0.75 * s)
    gear(d, cx + 0.75 * s, cy + 0.6 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_industry(d, cx, cy, s):
    # productive activity: a factory + a rising bar chart
    _factory(d, cx - 0.2 * s, cy + 0.05 * s, 0.65 * s)
    _bars(d, cx + 0.7 * s, cy - 0.5 * s, 0.35 * s, (0.5, 0.9, 0.7), GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_instruction(d, cx, cy, s):
    # a written direction: a document with a check + a pencil
    doc(d, cx - 0.15 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    check(d, cx - 0.15 * s, cy + 0.3 * s, 0.3 * s, GREEN)
    pencil(d, cx + 0.7 * s, cy - 0.5 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_instructor(d, cx, cy, s):
    # one who teaches: a figure at a podium holding a book
    _podium(d, cx - 0.1 * s, cy + 0.5 * s, 0.6 * s)
    figure(d, cx - 0.1 * s, cy - 0.15 * s, 0.5 * s, WHITE)
    book(d, cx + 0.55 * s, cy - 0.35 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_instrument(d, cx, cy, s):
    # a tool: a gear + a ruler + a magnifier (tools of the trade)
    gear(d, cx - 0.35 * s, cy - 0.25 * s, 0.55 * s, WHITE)
    ruler(d, cx + 0.35 * s, cy + 0.45 * s, 0.5 * s, GOLD)
    mag(d, cx + 0.65 * s, cy - 0.55 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_misconstrue(d, cx, cy, s):
    # building it wrong: two misaligned blocks + a red X
    d.rectangle([cx - 0.8 * s, cy - 0.5 * s, cx - 0.1 * s, cy + 0.1 * s],
                fill=WHITE)
    d.rectangle([cx + 0.15 * s, cy - 0.1 * s, cx + 0.85 * s, cy + 0.5 * s],
                fill=SKY)
    redx(d, cx + 0.6 * s, cy - 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_obstruction(d, cx, cy, s):
    # something blocking the way: a road stopped by a box barrier
    road_h(d, cx, cy + 0.45 * s, 0.8 * s, WHITE)
    box(d, cx, cy - 0.25 * s, 0.55 * s, ORANGE)
    redx(d, cx, cy - 0.25 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_reconstruct(d, cx, cy, s):
    # building again: a rising building + an up arrow
    buildings(d, cx - 0.1 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    arrow_up(d, cx + 0.75 * s, cy + 0.6 * s, cy - 0.6 * s, GOLD)
    _bricks(d, cx - 0.75 * s, cy + 0.7 * s, 0.3 * s, ORANGE, rows=2)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_restructure(d, cx, cy, s):
    # building it differently: blocks being swapped by a two-way arrow
    d.rectangle([cx - 0.8 * s, cy - 0.5 * s, cx - 0.1 * s, cy + 0.1 * s],
                fill=SKY)
    d.rectangle([cx + 0.1 * s, cy - 0.5 * s, cx + 0.8 * s, cy + 0.1 * s],
                fill=WHITE)
    arrow_both(d, cx - 0.8 * s, cx + 0.8 * s, cy + 0.55 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_structural(d, cx, cy, s):
    # of the structure itself: the bare skeleton frame, gold joints
    _frame_building(d, cx, cy, 0.8 * s)
    _dot(d, cx - 0.64 * s, cy - 0.72 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.64 * s, cy - 0.72 * s, 0.09 * s, GOLD)
    _dot(d, cx - 0.64 * s, cy + 0.72 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.64 * s, cy + 0.72 * s, 0.09 * s, GOLD)


def _w_substructure(d, cx, cy, s):
    # the lower structure: a building with its base highlighted gold
    buildings(d, cx, cy - 0.15 * s, 0.75 * s, WHITE)
    d.rectangle([cx - 0.75 * s, cy + 0.55 * s, cx + 0.75 * s, cy + 0.9 * s],
                fill=GOLD)
    arrow_down(d, cx, cy - 0.95 * s, cy - 0.55 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_superstructure(d, cx, cy, s):
    # the upper structure: a building with its top highlighted gold
    buildings(d, cx, cy + 0.15 * s, 0.75 * s, WHITE)
    d.rectangle([cx - 0.6 * s, cy - 0.85 * s, cx + 0.6 * s, cy - 0.45 * s],
                fill=GOLD)
    arrow_up(d, cx, cy + 0.35 * s, cy + 0.95 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_unstructured(d, cx, cy, s):
    # no framework: blocks scattered at random + a small red X
    d.rectangle([cx - 0.85 * s, cy - 0.7 * s, cx - 0.35 * s, cy - 0.3 * s],
                fill=WHITE)
    d.rectangle([cx + 0.3 * s, cy - 0.55 * s, cx + 0.85 * s, cy - 0.05 * s],
                fill=SKY)
    d.rectangle([cx - 0.6 * s, cy + 0.25 * s, cx + 0.05 * s, cy + 0.75 * s],
                fill=GOLD)
    d.rectangle([cx + 0.35 * s, cy + 0.45 * s, cx + 0.8 * s, cy + 0.9 * s],
                fill=WHITE)
    redx(d, cx + 0.7 * s, cy - 0.85 * s, 0.25 * s)


# ------------------------------------------------------------------ rupt- (break)
def _w_corrupt(d, cx, cy, s):
    # thoroughly broken (morally): a coin with a crack + a red X
    coin(d, cx, cy + 0.1 * s, 0.7 * s, GOLD)
    _crack(d, cx, cy + 0.1 * s, 0.6 * s, RED)
    redx(d, cx + 0.75 * s, cy - 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_disrupt(d, cx, cy, s):
    # tearing apart: a ringed circle split by a lightning crack
    d.ellipse([cx - 0.7 * s, cy - 0.7 * s, cx + 0.7 * s, cy + 0.7 * s],
              outline=WHITE, width=9)
    _bolt(d, cx, cy, 0.6 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_erupt(d, cx, cy, s):
    # bursting out: a volcano with lava and flame
    _volcano(d, cx, cy + 0.1 * s, 0.85 * s)
    flame(d, cx + 0.55 * s, cy - 0.65 * s, 0.35 * s, ORANGE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_abruptly(d, cx, cy, s):
    # suddenly: a clock struck by a lightning bolt
    clock(d, cx, cy + 0.15 * s, 0.65 * s, WHITE)
    _bolt(d, cx + 0.55 * s, cy - 0.55 * s, 0.45 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_bankrupt(d, cx, cy, s):
    # the money table broken: an empty bag + a falling coin + red X
    bag(d, cx - 0.25 * s, cy - 0.1 * s, 0.6 * s, GOLD)
    coin(d, cx + 0.65 * s, cy + 0.55 * s, 0.3 * s, SKY)
    redx(d, cx + 0.65 * s, cy - 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_bankruptcy(d, cx, cy, s):
    # the state of being bankrupt: a document stamped with a red X
    doc(d, cx - 0.15 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    redx(d, cx - 0.15 * s, cy + 0.1 * s, 0.55 * s)
    coin(d, cx + 0.75 * s, cy + 0.65 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_corruptible(d, cx, cy, s):
    # easily corrupted: a coin already starting to crack
    coin(d, cx, cy + 0.1 * s, 0.7 * s, GOLD)
    d.line([(cx - 0.4 * s, cy - 0.4 * s), (cx - 0.1 * s, cy),
            (cx - 0.4 * s, cy + 0.4 * s)], fill=RED, width=7, joint='curve')
    _dot(d, cx + 0.8 * s, cy - 0.6 * s, 0.09 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_corruption(d, cx, cy, s):
    # bribery in action: a hand passing a coin to another hand
    _hand(d, cx - 0.45 * s, cy + 0.35 * s, 0.5 * s, WHITE)
    coin(d, cx + 0.15 * s, cy - 0.15 * s, 0.35 * s, GOLD)
    _hand(d, cx + 0.6 * s, cy - 0.35 * s, 0.4 * s, SKY)
    redx(d, cx + 0.85 * s, cy + 0.55 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_disrupter(d, cx, cy, s):
    # one who throws things into confusion: a figure with a bolt
    figure(d, cx - 0.2 * s, cy + 0.15 * s, 0.6 * s, WHITE)
    _bolt(d, cx + 0.65 * s, cy - 0.5 * s, 0.45 * s, RED)
    _frown(d, cx - 0.2 * s, cy + 0.15 * s, 0.6 * s, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_disruption(d, cx, cy, s):
    # confusion itself: tangled wavy lines crossed by a crack
    for y, c in ((-0.4, SKY), (0.1, WHITE), (0.6, GOLD)):
        pts = []
        for i in range(9):
            x = cx + (i - 4) * 0.22 * s
            yy = cy + y * s + (0.15 * s if i % 2 else -0.15 * s)
            pts.append((x, yy))
        d.line(pts, fill=c, width=6, joint='curve')
    _crack(d, cx, cy, 0.7 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_disruptive(d, cx, cy, s):
    # tending to disrupt: a megaphone with a crack through it
    megaphone(d, cx - 0.1 * s, cy + 0.1 * s, 0.7 * s, GOLD)
    _crack(d, cx - 0.1 * s, cy + 0.1 * s, 0.6 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_eruption(d, cx, cy, s):
    # the event of erupting: a volcano + a rising ash cloud
    _volcano(d, cx - 0.1 * s, cy + 0.25 * s, 0.7 * s)
    cloud(d, cx + 0.55 * s, cy - 0.6 * s, 0.45 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_eruptive(d, cx, cy, s):
    # of the erupting kind: a small volcano + sparks
    _volcano(d, cx, cy + 0.25 * s, 0.6 * s)
    for a in (200, 250, 290, 340):
        r = math.radians(a)
        d.line([(cx + 0.3 * s * math.cos(r), cy - 0.3 * s + 0.3 * s * math.sin(r)),
                (cx + 0.6 * s * math.cos(r), cy - 0.3 * s + 0.6 * s * math.sin(r))],
               fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_incorruptible(d, cx, cy, s):
    # cannot be bought: a shield guarding a coin + a check
    shield(d, cx - 0.15 * s, cy + 0.05 * s, 0.7 * s, WHITE)
    coin(d, cx - 0.15 * s, cy + 0.15 * s, 0.35 * s, GOLD)
    check(d, cx + 0.7 * s, cy - 0.55 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_interruption(d, cx, cy, s):
    # a break in the flow: a speech bubble cut by a pause bar
    speech(d, cx - 0.2 * s, cy - 0.1 * s, 0.7 * s, WHITE)
    d.line([(cx + 0.55 * s, cy - 0.7 * s), (cx + 0.55 * s, cy + 0.5 * s)],
           fill=RED, width=9)
    d.line([(cx + 0.8 * s, cy - 0.7 * s), (cx + 0.8 * s, cy + 0.5 * s)],
           fill=RED, width=9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_irrupt(d, cx, cy, s):
    # bursting in: a figure pushing through a doorway
    _door(d, cx + 0.15 * s, cy, 0.8 * s, WHITE)
    figure(d, cx - 0.35 * s, cy + 0.15 * s, 0.55 * s, GOLD)
    _bolt(d, cx + 0.7 * s, cy - 0.65 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_irruption(d, cx, cy, s):
    # a sudden inrush: a crowd pushing through a doorway
    _door(d, cx + 0.3 * s, cy, 0.7 * s, WHITE)
    fig3(d, cx - 0.35 * s, cy + 0.2 * s, 0.5 * s)
    arrow_right(d, cx - 0.1 * s, cx + 0.45 * s, cy - 0.55 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_rupture(d, cx, cy, s):
    # a burst: a round balloon splitting open
    d.ellipse([cx - 0.7 * s, cy - 0.7 * s, cx + 0.7 * s, cy + 0.7 * s],
              outline=SKY, width=9)
    _crack(d, cx, cy, 0.65 * s, RED)
    drop(d, cx - 0.75 * s, cy + 0.7 * s, 0.3 * s, SKY)
    drop(d, cx + 0.75 * s, cy + 0.7 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ruptured(d, cx, cy, s):
    # already burst: a cracked round shape with red drops
    d.ellipse([cx - 0.7 * s, cy - 0.7 * s, cx + 0.7 * s, cy + 0.7 * s],
              outline=WHITE, width=9)
    _crack(d, cx, cy, 0.65 * s, RED)
    drop(d, cx - 0.55 * s, cy + 0.75 * s, 0.3 * s, RED)
    drop(d, cx + 0.55 * s, cy + 0.75 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_uninterrupted(d, cx, cy, s):
    # never broken: one long straight road + a green check
    road_h(d, cx - 0.1 * s, cy + 0.2 * s, 0.9 * s, WHITE)
    check(d, cx + 0.75 * s, cy - 0.55 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ sens- (feel)
def _w_consensus(d, cx, cy, s):
    # feeling the same together: three figures + one shared check
    fig3(d, cx, cy + 0.25 * s, 0.6 * s)
    check(d, cx, cy - 0.65 * s, 0.35 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sense(d, cx, cy, s):
    # the five senses: an eye, an ear and a hand
    eye(d, cx - 0.5 * s, cy - 0.35 * s, 0.4 * s, WHITE)
    _ear(d, cx + 0.5 * s, cy - 0.35 * s, 0.4 * s, WHITE)
    _hand(d, cx, cy + 0.5 * s, 0.5 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sensible(d, cx, cy, s):
    # good sense: a figure with a light bulb + a check
    figure(d, cx - 0.25 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    bulb(d, cx + 0.6 * s, cy - 0.55 * s, 0.4 * s, GOLD)
    check(d, cx + 0.6 * s, cy + 0.55 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_consent(d, cx, cy, s):
    # agreeing together: two figures + a check between them
    fig2(d, cx, cy + 0.25 * s, 0.6 * s)
    check(d, cx, cy - 0.65 * s, 0.35 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_desensitize(d, cx, cy, s):
    # making feeling duller: an ear with a down arrow
    _ear(d, cx, cy - 0.1 * s, 0.7 * s, WHITE)
    arrow_down(d, cx + 0.7 * s, cy - 0.7 * s, cy + 0.5 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_dissent(d, cx, cy, s):
    # feeling differently: two figures with opposing arrows
    figure(d, cx - 0.55 * s, cy + 0.15 * s, 0.55 * s, WHITE)
    figure(d, cx + 0.55 * s, cy + 0.15 * s, 0.55 * s, SKY)
    arrow_left(d, cx - 0.95 * s, cx - 0.35 * s, cy - 0.65 * s, GOLD)
    d.line([(cx + 0.35 * s, cy - 0.65 * s), (cx + 0.95 * s, cy - 0.65 * s)],
           fill=RED, width=8)
    d.polygon([(cx + 0.8 * s, cy - 0.83 * s), (cx + 0.8 * s, cy - 0.47 * s),
               (cx + 1.12 * s, cy - 0.65 * s)], fill=RED)
    _dot(d, cx, cy - 0.95 * s, 0.08 * s, GOLD)


def _w_insensible(d, cx, cy, s):
    # no feeling at all: a figure lying flat + a moon
    figure(d, cx - 0.2 * s, cy + 0.35 * s, 0.55 * s, SKY)
    d.line([(cx - 0.75 * s, cy + 0.85 * s), (cx + 0.75 * s, cy + 0.85 * s)],
           fill=WHITE, width=7)
    moon(d, cx + 0.65 * s, cy - 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_insensitive(d, cx, cy, s):
    # not feeling others: an ear crossed out
    _ear(d, cx, cy, 0.75 * s, WHITE)
    redx(d, cx + 0.65 * s, cy - 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_oversensitive(d, cx, cy, s):
    # feeling too much: a big ear + strong waves
    _ear(d, cx - 0.15 * s, cy, 0.65 * s, WHITE)
    waves(d, cx + 0.7 * s, cy - 0.4 * s, 0.35 * s, RED, n=3)
    _bolt(d, cx + 0.7 * s, cy + 0.5 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_presentiment(d, cx, cy, s):
    # feeling beforehand: an eye looking at a clock ahead
    eye(d, cx - 0.4 * s, cy - 0.2 * s, 0.45 * s, WHITE)
    clock(d, cx + 0.55 * s, cy - 0.35 * s, 0.35 * s, GOLD)
    arrow_right(d, cx - 0.05 * s, cx + 0.3 * s, cy - 0.2 * s, SKY)
    cloud(d, cx + 0.4 * s, cy + 0.6 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_resent(d, cx, cy, s):
    # feeling it again and again (anger): a frowning figure + a red heart
    figure(d, cx - 0.3 * s, cy + 0.15 * s, 0.6 * s, WHITE)
    _frown(d, cx - 0.3 * s, cy + 0.15 * s, 0.6 * s, NAVY)
    heart(d, cx + 0.65 * s, cy - 0.45 * s, 0.35 * s, RED)
    _crack(d, cx + 0.65 * s, cy - 0.45 * s, 0.3 * s, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_resentment(d, cx, cy, s):
    # the grudge itself: a cracked heart under a dark cloud
    heart(d, cx, cy + 0.15 * s, 0.65 * s, RED)
    _crack(d, cx, cy + 0.15 * s, 0.55 * s, NAVY)
    cloud(d, cx, cy - 0.7 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sensation(d, cx, cy, s):
    # something felt: an eye + radiating waves
    eye(d, cx, cy + 0.1 * s, 0.6 * s, WHITE)
    waves(d, cx - 0.75 * s, cy - 0.6 * s, 0.3 * s, GOLD, n=3)
    waves(d, cx + 0.75 * s, cy - 0.6 * s, 0.3 * s, GOLD, n=3)
    _dot(d, cx, cy - 0.95 * s, 0.08 * s, SKY)


def _w_sensational(d, cx, cy, s):
    # causing a stir: a megaphone + a bolt + an eye
    megaphone(d, cx - 0.25 * s, cy + 0.15 * s, 0.6 * s, GOLD)
    _bolt(d, cx + 0.65 * s, cy - 0.55 * s, 0.4 * s, RED)
    eye(d, cx + 0.55 * s, cy + 0.55 * s, 0.3 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sensitivity(d, cx, cy, s):
    # the power to feel: an ear + gentle waves + a small heart
    _ear(d, cx - 0.25 * s, cy, 0.6 * s, WHITE)
    waves(d, cx + 0.65 * s, cy - 0.4 * s, 0.3 * s, SKY, n=3)
    heart(d, cx + 0.65 * s, cy + 0.45 * s, 0.25 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sensitize(d, cx, cy, s):
    # making feeling sharper: an ear with an up arrow
    _ear(d, cx, cy + 0.1 * s, 0.7 * s, WHITE)
    arrow_up(d, cx + 0.7 * s, cy + 0.6 * s, cy - 0.6 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sentient(d, cx, cy, s):
    # having perception: a figure + an eye + a light bulb
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.55 * s, WHITE)
    eye(d, cx + 0.55 * s, cy - 0.45 * s, 0.35 * s, SKY)
    bulb(d, cx + 0.6 * s, cy + 0.5 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_sentiment(d, cx, cy, s):
    # a feeling put into words: a heart inside a speech bubble
    _bubble(d, cx, cy, 0.85 * s, WHITE)
    heart(d, cx, cy - 0.05 * s, 0.45 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ nov- (new)
def _w_innovation(d, cx, cy, s):
    # making something new: a light bulb sprouting
    bulb(d, cx - 0.1 * s, cy - 0.2 * s, 0.6 * s, GOLD)
    sprout(d, cx + 0.55 * s, cy + 0.55 * s, 0.4 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_novel(d, cx, cy, s):
    # a new story: a book with a sprout
    book(d, cx - 0.15 * s, cy + 0.15 * s, 0.7 * s, WHITE)
    sprout(d, cx + 0.6 * s, cy - 0.55 * s, 0.4 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_renovate(d, cx, cy, s):
    # making new again: a house + a paint brush + an up arrow
    house(d, cx - 0.2 * s, cy + 0.15 * s, 0.65 * s, WHITE)
    pencil(d, cx + 0.65 * s, cy - 0.5 * s, 0.4 * s, GOLD)
    arrow_up(d, cx + 0.65 * s, cy + 0.55 * s, cy + 0.05 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_innovate(d, cx, cy, s):
    # bringing in something new: a bulb + an up arrow + a gear
    bulb(d, cx - 0.25 * s, cy - 0.1 * s, 0.55 * s, GOLD)
    arrow_up(d, cx + 0.65 * s, cy + 0.5 * s, cy - 0.6 * s, GREEN)
    gear(d, cx + 0.55 * s, cy + 0.6 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_innovative(d, cx, cy, s):
    # having the quality of newness: a bulb + a green plus
    bulb(d, cx - 0.15 * s, cy, 0.65 * s, GOLD)
    _plus(d, cx + 0.7 * s, cy - 0.55 * s, 0.35 * s, GREEN)
    sprout(d, cx + 0.6 * s, cy + 0.55 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_innovatively(d, cx, cy, s):
    # in a new way: a bulb with speed lines
    bulb(d, cx - 0.2 * s, cy, 0.6 * s, GOLD)
    wind_lines(d, cx + 0.6 * s, cy, 0.4 * s, 1, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_innovator(d, cx, cy, s):
    # one who brings new things: a figure with arms up + a bulb
    figure(d, cx, cy + 0.3 * s, 0.6 * s, WHITE)
    d.line([(cx - 0.28 * s, cy + 0.2 * s), (cx - 0.62 * s, cy - 0.45 * s)],
           fill=WHITE, width=7)
    d.line([(cx + 0.28 * s, cy + 0.2 * s), (cx + 0.62 * s, cy - 0.45 * s)],
           fill=WHITE, width=7)
    bulb(d, cx, cy - 0.65 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_nonnovel(d, cx, cy, s):
    # not a novel: a plain document (not a story book) + a red X on a sprout
    doc(d, cx - 0.15 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    sprout(d, cx + 0.65 * s, cy - 0.5 * s, 0.3 * s, GREEN)
    redx(d, cx + 0.65 * s, cy - 0.5 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_nouveau(d, cx, cy, s):
    # newly rich / new: a figure + a coin + a sprout
    figure(d, cx - 0.4 * s, cy + 0.2 * s, 0.55 * s, WHITE)
    coin(d, cx + 0.55 * s, cy - 0.45 * s, 0.35 * s, GOLD)
    sprout(d, cx + 0.6 * s, cy + 0.5 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_nova(d, cx, cy, s):
    # a newly shining star (no star shape): a round burst with rays
    _burst(d, cx, cy, 0.8 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_novelle(d, cx, cy, s):
    # a short new story: a small book + a small sprout
    book(d, cx - 0.1 * s, cy + 0.15 * s, 0.55 * s, SKY)
    sprout(d, cx + 0.55 * s, cy - 0.45 * s, 0.35 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_novelty(d, cx, cy, s):
    # a new curious thing: a gift box with a sprout popping out
    box(d, cx - 0.1 * s, cy + 0.3 * s, 0.6 * s, GOLD)
    sprout(d, cx - 0.1 * s, cy - 0.5 * s, 0.4 * s, GREEN)
    _dot(d, cx + 0.7 * s, cy - 0.6 * s, 0.09 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_novice(d, cx, cy, s):
    # a newcomer: a small figure + a sprout + a book
    figure(d, cx - 0.35 * s, cy + 0.15 * s, 0.5 * s, SKY)
    sprout(d, cx + 0.5 * s, cy - 0.45 * s, 0.35 * s, GREEN)
    book(d, cx + 0.55 * s, cy + 0.5 * s, 0.3 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_novitiate(d, cx, cy, s):
    # the training period of a newcomer: a figure + a calendar
    figure(d, cx - 0.4 * s, cy + 0.15 * s, 0.55 * s, WHITE)
    calendar(d, cx + 0.55 * s, cy - 0.2 * s, 0.5 * s, None, GOLD)
    sprout(d, cx + 0.6 * s, cy + 0.6 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_renew(d, cx, cy, s):
    # making new again (the act): a circular refresh arrow + a sprout
    _refresh(d, cx - 0.1 * s, cy - 0.1 * s, 0.7 * s, GOLD)
    sprout(d, cx + 0.6 * s, cy + 0.55 * s, 0.35 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_renewal(d, cx, cy, s):
    # the renewal itself: a document + a circular refresh arrow
    doc(d, cx - 0.25 * s, cy + 0.15 * s, 0.65 * s, WHITE)
    _refresh(d, cx + 0.55 * s, cy - 0.4 * s, 0.4 * s, GOLD)
    check(d, cx - 0.25 * s, cy + 0.4 * s, 0.25 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_renovation(d, cx, cy, s):
    # the refurbishment (the thing): a house + a gear + an up arrow
    house(d, cx - 0.2 * s, cy + 0.1 * s, 0.65 * s, WHITE)
    gear(d, cx + 0.65 * s, cy - 0.5 * s, 0.35 * s, GOLD)
    arrow_up(d, cx + 0.65 * s, cy + 0.6 * s, cy + 0.1 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_renovator(d, cx, cy, s):
    # one who refurbishes: a figure + a house + a gear
    figure(d, cx - 0.45 * s, cy + 0.2 * s, 0.55 * s, WHITE)
    house(d, cx + 0.5 * s, cy - 0.2 * s, 0.45 * s, SKY)
    gear(d, cx + 0.65 * s, cy + 0.55 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_supernova(d, cx, cy, s):
    # a giant new star (no star shape): a huge burst, gold + red rays
    _burst(d, cx, cy, 0.7 * s, GOLD)
    for a in (22, 67, 112, 157, 202, 247, 292, 337):
        r = math.radians(a)
        d.line([(cx + 0.75 * s * math.cos(r), cy + 0.75 * s * math.sin(r)),
                (cx + 1.05 * s * math.cos(r), cy + 1.05 * s * math.sin(r))],
               fill=RED, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_unrenovated(d, cx, cy, s):
    # not yet refurbished: an old cracked house + a red X
    house(d, cx, cy + 0.1 * s, 0.75 * s, SKY)
    _crack(d, cx, cy + 0.1 * s, 0.6 * s, RED)
    redx(d, cx + 0.75 * s, cy - 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ vol- (wish / will)
def _w_benevolence(d, cx, cy, s):
    # wishing good: open hands offering a heart
    _hand(d, cx - 0.35 * s, cy + 0.45 * s, 0.55 * s, WHITE)
    heart(d, cx + 0.3 * s, cy - 0.35 * s, 0.5 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_benevolently(d, cx, cy, s):
    # in a kindly way: a figure giving a coin with a heart
    figure(d, cx - 0.4 * s, cy + 0.15 * s, 0.55 * s, WHITE)
    heart(d, cx + 0.3 * s, cy - 0.5 * s, 0.3 * s, RED)
    coin(d, cx + 0.55 * s, cy + 0.4 * s, 0.35 * s, GOLD)
    _smile(d, cx - 0.4 * s, cy + 0.15 * s, 0.55 * s, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_involuntary(d, cx, cy, s):
    # not willed: a figure + a bolt + a red X over a hand
    figure(d, cx - 0.25 * s, cy + 0.15 * s, 0.6 * s, WHITE)
    _bolt(d, cx + 0.6 * s, cy - 0.55 * s, 0.4 * s, GOLD)
    _hand(d, cx + 0.6 * s, cy + 0.5 * s, 0.35 * s, SKY)
    redx(d, cx + 0.6 * s, cy + 0.5 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_malevolence(d, cx, cy, s):
    # wishing ill: a dark heart + a frowning figure under a cloud
    heart(d, cx - 0.1 * s, cy + 0.1 * s, 0.6 * s, RED)
    _crack(d, cx - 0.1 * s, cy + 0.1 * s, 0.5 * s, NAVY)
    cloud(d, cx + 0.6 * s, cy - 0.65 * s, 0.35 * s, SKY)
    figure(d, cx + 0.6 * s, cy + 0.55 * s, 0.35 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_malevolently(d, cx, cy, s):
    # with ill will: a frowning figure + a red heart + a bolt
    figure(d, cx - 0.3 * s, cy + 0.15 * s, 0.6 * s, WHITE)
    _frown(d, cx - 0.3 * s, cy + 0.15 * s, 0.6 * s, NAVY)
    heart(d, cx + 0.6 * s, cy - 0.45 * s, 0.3 * s, RED)
    _bolt(d, cx + 0.65 * s, cy + 0.5 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_nonvoluntary(d, cx, cy, s):
    # not voluntary: a figure + a red X over a heart
    figure(d, cx - 0.2 * s, cy + 0.15 * s, 0.6 * s, WHITE)
    heart(d, cx + 0.6 * s, cy - 0.4 * s, 0.35 * s, RED)
    redx(d, cx + 0.6 * s, cy - 0.4 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_volition(d, cx, cy, s):
    # the will itself: a figure + a heart + a check
    figure(d, cx - 0.35 * s, cy + 0.15 * s, 0.6 * s, WHITE)
    heart(d, cx + 0.55 * s, cy - 0.45 * s, 0.35 * s, RED)
    check(d, cx + 0.55 * s, cy + 0.5 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_volitional(d, cx, cy, s):
    # based on will: a figure + a heart + an up arrow
    figure(d, cx - 0.35 * s, cy + 0.15 * s, 0.6 * s, WHITE)
    heart(d, cx + 0.55 * s, cy - 0.4 * s, 0.35 * s, RED)
    arrow_up(d, cx + 0.55 * s, cy + 0.55 * s, cy + 0.05 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_volitive(d, cx, cy, s):
    # of the will (grammatical): a heart on a scale
    scale(d, cx - 0.15 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    heart(d, cx - 0.15 * s, cy - 0.45 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_voluntarily(d, cx, cy, s):
    # of one's own free will: a figure with arms up + a heart
    figure(d, cx, cy + 0.3 * s, 0.6 * s, WHITE)
    d.line([(cx - 0.28 * s, cy + 0.2 * s), (cx - 0.62 * s, cy - 0.45 * s)],
           fill=WHITE, width=7)
    d.line([(cx + 0.28 * s, cy + 0.2 * s), (cx + 0.62 * s, cy - 0.45 * s)],
           fill=WHITE, width=7)
    heart(d, cx, cy - 0.65 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_voluntarism(d, cx, cy, s):
    # the idea of free will: a crowd + a big heart
    fig3(d, cx, cy + 0.35 * s, 0.55 * s)
    heart(d, cx, cy - 0.55 * s, 0.4 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_voluntarist(d, cx, cy, s):
    # a supporter of voluntarism: a figure + a flag + a heart
    figure(d, cx - 0.3 * s, cy + 0.15 * s, 0.6 * s, WHITE)
    flag(d, cx + 0.6 * s, cy - 0.4 * s, 0.4 * s, RED)
    heart(d, cx + 0.6 * s, cy + 0.5 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_voluntaryism(d, cx, cy, s):
    # the doctrine of voluntary action: a document + a heart + a check
    doc(d, cx - 0.2 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    heart(d, cx - 0.2 * s, cy - 0.35 * s, 0.3 * s, RED)
    check(d, cx + 0.65 * s, cy + 0.5 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_manu(d, cx, cy, s):
    """manu- thumbnail: an open hand."""
    _hand(d, cx, cy + 0.1 * s, 0.85 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_struct(d, cx, cy, s):
    """struct- thumbnail: a building skeleton frame."""
    _frame_building(d, cx, cy, 0.85 * s)
    _dot(d, cx - 0.68 * s, cy - 0.77 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.68 * s, cy - 0.77 * s, 0.09 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_rupt(d, cx, cy, s):
    """rupt- thumbnail: a cracked ring + a bolt."""
    d.ellipse([cx - 0.7 * s, cy - 0.7 * s, cx + 0.7 * s, cy + 0.7 * s],
              outline=WHITE, width=9)
    _crack(d, cx, cy, 0.65 * s, RED)
    _bolt(d, cx, cy + 0.85 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_sens(d, cx, cy, s):
    """sens- thumbnail: an eye + an ear."""
    eye(d, cx - 0.45 * s, cy - 0.3 * s, 0.45 * s, WHITE)
    _ear(d, cx + 0.45 * s, cy - 0.3 * s, 0.45 * s, WHITE)
    waves(d, cx, cy + 0.65 * s, 0.35 * s, SKY, n=3)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_nov(d, cx, cy, s):
    """nov- thumbnail: a bulb + a sprout (something new)."""
    bulb(d, cx - 0.25 * s, cy - 0.2 * s, 0.55 * s, GOLD)
    sprout(d, cx + 0.55 * s, cy + 0.45 * s, 0.4 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_vol(d, cx, cy, s):
    """vol- thumbnail: open hands offering a heart."""
    _hand(d, cx - 0.3 * s, cy + 0.45 * s, 0.55 * s, WHITE)
    heart(d, cx + 0.25 * s, cy - 0.35 * s, 0.45 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ registry
PICTOS = {
    'manipulate': _w_manipulate, 'manufacture': _w_manufacture,
    'manuscript': _w_manuscript, 'amanuensis': _w_amanuensis,
    'command': _w_command, 'countermand': _w_countermand,
    'demand': _w_demand, 'emancipate': _w_emancipate,
    'emancipation': _w_emancipation, 'handicraft': _w_handicraft,
    'manacle': _w_manacle, 'manciple': _w_manciple,
    'mandate': _w_mandate, 'maneuver': _w_maneuver,
    'manicure': _w_manicure, 'manipulation': _w_manipulation,
    'manumit': _w_manumit, 'recommend': _w_recommend,
    'remand': _w_remand,
    'destruction': _w_destruction, 'instruct': _w_instruct,
    'structure': _w_structure, 'constructive': _w_constructive,
    'deconstruct': _w_deconstruct, 'indestructible': _w_indestructible,
    'industrial': _w_industrial, 'industry': _w_industry,
    'instruction': _w_instruction, 'instructor': _w_instructor,
    'instrument': _w_instrument, 'misconstrue': _w_misconstrue,
    'obstruction': _w_obstruction, 'reconstruct': _w_reconstruct,
    'restructure': _w_restructure, 'structural': _w_structural,
    'substructure': _w_substructure, 'superstructure': _w_superstructure,
    'unstructured': _w_unstructured,
    'corrupt': _w_corrupt, 'disrupt': _w_disrupt,
    'erupt': _w_erupt, 'abruptly': _w_abruptly,
    'bankrupt': _w_bankrupt, 'bankruptcy': _w_bankruptcy,
    'corruptible': _w_corruptible, 'corruption': _w_corruption,
    'disrupter': _w_disrupter, 'disruption': _w_disruption,
    'disruptive': _w_disruptive, 'eruption': _w_eruption,
    'eruptive': _w_eruptive, 'incorruptible': _w_incorruptible,
    'interruption': _w_interruption, 'irrupt': _w_irrupt,
    'irruption': _w_irruption, 'rupture': _w_rupture,
    'ruptured': _w_ruptured, 'uninterrupted': _w_uninterrupted,
    'consensus': _w_consensus, 'sense': _w_sense,
    'sensible': _w_sensible, 'consent': _w_consent,
    'desensitize': _w_desensitize, 'dissent': _w_dissent,
    'insensible': _w_insensible, 'insensitive': _w_insensitive,
    'oversensitive': _w_oversensitive, 'presentiment': _w_presentiment,
    'resent': _w_resent, 'resentment': _w_resentment,
    'sensation': _w_sensation, 'sensational': _w_sensational,
    'sensitivity': _w_sensitivity, 'sensitize': _w_sensitize,
    'sentient': _w_sentient, 'sentiment': _w_sentiment,
    'innovation': _w_innovation, 'novel': _w_novel,
    'renovate': _w_renovate, 'innovate': _w_innovate,
    'innovative': _w_innovative, 'innovatively': _w_innovatively,
    'innovator': _w_innovator, 'nonnovel': _w_nonnovel,
    'nouveau': _w_nouveau, 'nova': _w_nova,
    'novelle': _w_novelle, 'novelty': _w_novelty,
    'novice': _w_novice, 'novitiate': _w_novitiate,
    'renew': _w_renew, 'renewal': _w_renewal,
    'renovation': _w_renovation, 'renovator': _w_renovator,
    'supernova': _w_supernova, 'unrenovated': _w_unrenovated,
    'benevolence': _w_benevolence, 'benevolently': _w_benevolently,
    'involuntary': _w_involuntary, 'malevolence': _w_malevolence,
    'malevolently': _w_malevolently, 'nonvoluntary': _w_nonvoluntary,
    'volition': _w_volition, 'volitional': _w_volitional,
    'volitive': _w_volitive, 'voluntarily': _w_voluntarily,
    'voluntarism': _w_voluntarism, 'voluntarist': _w_voluntarist,
    'voluntaryism': _w_voluntaryism,
    'prefix-manu': _p_prefix_manu, 'prefix-struct': _p_prefix_struct,
    'prefix-rupt': _p_prefix_rupt, 'prefix-sens': _p_prefix_sens,
    'prefix-nov': _p_prefix_nov, 'prefix-vol': _p_prefix_vol,
}
