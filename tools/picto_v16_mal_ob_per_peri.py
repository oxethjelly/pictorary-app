#!/usr/bin/env python3
"""Pictograms for Pictorary v1.7.0 — Batch 3 prefixes mal-, ob-, per-, peri-
(Group D: 79 words + 4 thumbnails).

Style: same flat pictogram style as picto_v15_ive_ity_al (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only. NO star shapes
(user decision 2026-12-23: "star is gone" — star() is never used;
gold dots / rings are used as accents instead).

Meanings follow tools/batch3-run2-clean.json (mal- 23 words, ob- 21
words) and tools/batch3-run3-clean.json (per- 23 words, peri- 12
words), with tools/batch3-run2-decisions.md and
tools/batch3-run3-decisions.md applied:
- run2: object = "物体" (verb sense dropped to avoid clashing with
  oppose); malevolent = "悪意に満ちた" (vs malicious "悪意のある");
  malign = "中傷する" (verb only); malady = "病気、弊害";
  obscure parts = ob- + scure; oblivious how = null (etymology
  uncertain); malefactor / malevolent / malediction parts use male-
  (not mal-); isolate / ostracize / opponent DROPPED (not in this batch).
- run3: pervading parts = per- + vad- + -ing (not vade); permeation
  = "浸透" (not the pervasive copy); periphrasis = "遠回しな表現"
  (not the periodical copy); perseverant "不屈の" vs persevering
  "粘り強い" kept distinct; pervade / pervading / pervasive kept
  distinct (verb / participle / adjective).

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


def _minus(d, cx, cy, s, color=RED, w=10):
    d.line([(cx - 0.5 * s, cy), (cx + 0.5 * s, cy)], fill=color, width=w)


def _bubble(d, cx, cy, s, color=WHITE):
    d.ellipse([cx - 0.55 * s, cy - 0.45 * s, cx + 0.55 * s, cy + 0.45 * s],
              outline=color, width=6)
    d.polygon([(cx - 0.3 * s, cy + 0.35 * s), (cx - 0.55 * s, cy + 0.8 * s),
               (cx + 0.05 * s, cy + 0.42 * s)], outline=color, width=5)


def _dot(d, cx, cy, r, color=GOLD):
    """Small solid accent dot (the star-free accent used in this batch)."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


def _thermo(d, cx, cy, s, color=RED):
    """Simple thermometer: bulb + stem, red = fever / hot."""
    d.ellipse([cx - 0.28 * s, cy + 0.35 * s, cx + 0.28 * s, cy + 0.9 * s],
              fill=color)
    d.rectangle([cx - 0.14 * s, cy - 0.85 * s, cx + 0.14 * s, cy + 0.55 * s],
                fill=color)


def _wilt(d, cx, cy, s, color=GREEN):
    """A drooping sprout: stem bent over, leaves hanging."""
    d.arc([cx - 0.5 * s, cy - 0.9 * s, cx + 0.5 * s, cy + 0.9 * s],
          start=270, end=90, fill=color, width=8)
    d.ellipse([cx - 0.55 * s, cy + 0.15 * s, cx - 0.05 * s, cy + 0.45 * s],
              fill=color)
    d.ellipse([cx - 0.5 * s, cy + 0.5 * s, cx, cy + 0.8 * s], fill=color)


# ------------------------------------------------------------------ mal- video
def _w_malfunction(d, cx, cy, s):
    # a gear that stopped working: red X over it, smoke wisp
    gear(d, cx - 0.15 * s, cy - 0.1 * s, 0.8 * s)
    redx(d, cx - 0.15 * s, cy - 0.1 * s, 0.7 * s, RED, 12)
    wind_lines(d, cx + 0.75 * s, cy - 0.75 * s, 0.35 * s, direction=-1,
               color=SKY)
    _dot(d, cx + 1.0 * s, cy + 0.6 * s, 0.12 * s, GOLD)


def _w_malnutrition(d, cx, cy, s):
    # thin figure + empty plate: too little food
    figure(d, cx - 0.45 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.45 * s, cy + 0.2 * s, 0.7 * s)
    d.ellipse([cx + 0.25 * s, cy + 0.35 * s, cx + 1.15 * s, cy + 0.95 * s],
              outline=WHITE, width=7)
    d.ellipse([cx + 0.45 * s, cy + 0.5 * s, cx + 0.95 * s, cy + 0.8 * s],
              outline=GOLD, width=5)
    _dot(d, cx - 0.95 * s, cy - 0.75 * s, 0.12 * s, SKY)


def _w_malware(d, cx, cy, s):
    # a screen infected: red X on the screen, warning bolt
    tv(d, cx - 0.15 * s, cy - 0.15 * s, 0.85 * s)
    redx(d, cx - 0.15 * s, cy - 0.15 * s, 0.5 * s, RED, 12)
    _bolt(d, cx + 0.9 * s, cy + 0.55 * s, 0.4 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.12 * s, GOLD)


# ------------------------------------------------------------------ mal- added
def _w_malaria(d, cx, cy, s):
    # mosquito (small dot with wings) + feverish figure
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _frown(d, cx - 0.3 * s, cy + 0.25 * s, 0.75 * s)
    _thermo(d, cx + 0.85 * s, cy - 0.1 * s, 0.45 * s)
    _dot(d, cx - 0.95 * s, cy - 0.7 * s, 0.16 * s, RED)
    d.line([(cx - 1.1 * s, cy - 0.85 * s), (cx - 0.8 * s, cy - 0.55 * s)],
           fill=SKY, width=5)
    d.line([(cx - 0.8 * s, cy - 0.85 * s), (cx - 1.1 * s, cy - 0.55 * s)],
           fill=SKY, width=5)


def _w_malpractice(d, cx, cy, s):
    # a medical document gone wrong: red X over the record
    doc(d, cx - 0.25 * s, cy - 0.05 * s, 0.85 * s)
    redx(d, cx - 0.25 * s, cy - 0.05 * s, 0.55 * s, RED, 12)
    _plus(d, cx + 0.9 * s, cy - 0.7 * s, 0.3 * s, RED, 10)
    _dot(d, cx + 0.95 * s, cy + 0.6 * s, 0.12 * s, GOLD)


def _w_maltreat(d, cx, cy, s):
    # one figure striking at a smaller, cowering figure
    figure(d, cx - 0.6 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    d.line([(cx - 0.35 * s, cy - 0.15 * s), (cx + 0.15 * s, cy - 0.6 * s)],
           fill=RED, width=8)
    figure(d, cx + 0.65 * s, cy + 0.45 * s, 0.5 * s, SKY)
    _frown(d, cx + 0.65 * s, cy + 0.45 * s, 0.5 * s)
    redx(d, cx + 0.95 * s, cy - 0.75 * s, 0.3 * s, RED, 10)


def _w_maltreatment(d, cx, cy, s):
    # bad treatment: a heart struck through + a frowning figure
    figure(d, cx - 0.45 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.45 * s, cy + 0.3 * s, 0.7 * s)
    heart(d, cx + 0.55 * s, cy - 0.35 * s, 0.5 * s, RED)
    d.line([(cx + 0.1 * s, cy - 0.8 * s), (cx + 1.0 * s, cy + 0.1 * s)],
           fill=WHITE, width=8)
    _dot(d, cx - 1.0 * s, cy - 0.7 * s, 0.12 * s, GOLD)


def _w_malicious(d, cx, cy, s):
    # malice spoken: a speech bubble carrying a red X
    figure(d, cx - 0.5 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.5 * s, cy + 0.3 * s, 0.7 * s)
    _bubble(d, cx + 0.6 * s, cy - 0.5 * s, 0.55 * s)
    redx(d, cx + 0.6 * s, cy - 0.5 * s, 0.35 * s, RED, 10)
    _dot(d, cx + 1.05 * s, cy + 0.55 * s, 0.12 * s, GOLD)


def _w_malice(d, cx, cy, s):
    # bad will itself: a dark heart under a cloud, crossed out
    heart(d, cx, cy - 0.1 * s, 0.75 * s, RED)
    redx(d, cx, cy - 0.1 * s, 0.55 * s, RED, 12)
    cloud(d, cx - 0.75 * s, cy - 0.85 * s, 0.35 * s, SKY)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.12 * s, GOLD)
    d.line([(cx - 1.0 * s, cy + 0.85 * s), (cx + 1.0 * s, cy + 0.85 * s)],
           fill=WHITE, width=6)


def _w_malignant(d, cx, cy, s):
    # a bad growth: spiky red mass, crossed out
    for k in range(8):
        a = k * math.pi / 4
        x0 = cx + 0.45 * s * math.cos(a)
        y0 = cy + 0.45 * s * math.sin(a)
        x1 = cx + 0.95 * s * math.cos(a)
        y1 = cy + 0.95 * s * math.sin(a)
        d.line([(x0, y0), (x1, y1)], fill=RED, width=10)
    d.ellipse([cx - 0.5 * s, cy - 0.5 * s, cx + 0.5 * s, cy + 0.5 * s],
              fill=RED)
    redx(d, cx + 0.85 * s, cy - 0.8 * s, 0.3 * s, RED, 10)
    _dot(d, cx - 0.95 * s, cy + 0.75 * s, 0.12 * s, GOLD)


def _w_malady(d, cx, cy, s):
    # an illness: feverish figure + thermometer + cloud
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _frown(d, cx - 0.3 * s, cy + 0.25 * s, 0.75 * s)
    _thermo(d, cx + 0.85 * s, cy - 0.15 * s, 0.5 * s)
    cloud(d, cx - 0.9 * s, cy - 0.8 * s, 0.35 * s, SKY)
    drop(d, cx + 0.95 * s, cy + 0.65 * s, 0.2 * s)


def _w_malcontent(d, cx, cy, s):
    # a discontented person: frown + minus + crossed bubble
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _frown(d, cx - 0.35 * s, cy + 0.2 * s, 0.75 * s)
    _minus(d, cx + 0.75 * s, cy - 0.6 * s, 0.4 * s, RED, 10)
    _bubble(d, cx + 0.7 * s, cy + 0.55 * s, 0.4 * s)
    redx(d, cx + 0.7 * s, cy + 0.55 * s, 0.25 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.75 * s, 0.12 * s, SKY)


def _w_malformed(d, cx, cy, s):
    # badly formed: a lopsided, tilted shape next to a straight one
    d.rectangle([cx - 1.05 * s, cy - 0.7 * s, cx - 0.15 * s, cy + 0.7 * s],
                outline=WHITE, width=7)
    d.polygon([(cx + 0.35 * s, cy - 0.85 * s), (cx + 1.1 * s, cy - 0.5 * s),
               (cx + 0.85 * s, cy + 0.75 * s), (cx + 0.15 * s, cy + 0.5 * s)],
              outline=RED, width=7)
    redx(d, cx + 0.65 * s, cy - 0.05 * s, 0.35 * s, RED, 10)
    _dot(d, cx - 0.6 * s, cy + 0.95 * s, 0.12 * s, GOLD)


def _w_maladjustment(d, cx, cy, s):
    # not fitting in: a round piece that will not go into a square hole
    d.rectangle([cx - 0.95 * s, cy - 0.75 * s, cx + 0.05 * s, cy + 0.75 * s],
                outline=WHITE, width=7)
    d.ellipse([cx + 0.35 * s, cy - 0.45 * s, cx + 1.05 * s, cy + 0.25 * s],
              outline=RED, width=7)
    redx(d, cx + 0.7 * s, cy - 0.1 * s, 0.3 * s, RED, 10)
    figure(d, cx - 0.45 * s, cy + 0.95 * s, 0.3 * s, SKY)
    _dot(d, cx - 0.95 * s, cy - 0.9 * s, 0.12 * s, GOLD)


def _w_malodorous(d, cx, cy, s):
    # a bad smell: a bin with stink waves rising
    d.rectangle([cx - 0.7 * s, cy - 0.1 * s, cx + 0.7 * s, cy + 0.9 * s],
                fill=WHITE)
    d.rectangle([cx - 0.85 * s, cy - 0.3 * s, cx + 0.85 * s, cy - 0.05 * s],
                fill=GOLD)
    wind_lines(d, cx - 0.1 * s, cy - 0.75 * s, 0.4 * s, direction=-1,
               color=SKY)
    wind_lines(d, cx + 0.55 * s, cy - 0.95 * s, 0.3 * s, direction=-1,
               color=RED)
    _dot(d, cx - 1.0 * s, cy + 0.7 * s, 0.12 * s, GOLD)


def _w_malefactor(d, cx, cy, s):
    # a wrongdoer: masked figure carrying a loot bag
    figure(d, cx - 0.35 * s, cy + 0.15 * s, 0.75 * s, WHITE)
    d.rectangle([cx - 0.62 * s, cy - 0.35 * s, cx - 0.08 * s, cy - 0.15 * s],
                fill=NAVY)
    bag(d, cx + 0.75 * s, cy + 0.5 * s, 0.5 * s)
    redx(d, cx + 0.95 * s, cy - 0.75 * s, 0.28 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.12 * s, SKY)


def _w_malevolent(d, cx, cy, s):
    # full of ill will: frowning figure + dark heart + flame
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _frown(d, cx - 0.35 * s, cy + 0.25 * s, 0.75 * s)
    heart(d, cx + 0.6 * s, cy - 0.5 * s, 0.45 * s, RED)
    flame(d, cx + 0.9 * s, cy + 0.55 * s, 0.35 * s)
    cloud(d, cx - 0.95 * s, cy - 0.8 * s, 0.3 * s, SKY)


def _w_malign(d, cx, cy, s):
    # to slander: a speech bubble hurling a red bolt at a figure
    _bubble(d, cx - 0.45 * s, cy - 0.55 * s, 0.55 * s)
    _bolt(d, cx - 0.45 * s, cy - 0.55 * s, 0.35 * s, RED)
    figure(d, cx + 0.6 * s, cy + 0.35 * s, 0.7 * s, WHITE)
    _frown(d, cx + 0.6 * s, cy + 0.35 * s, 0.7 * s)
    arrow_right(d, cx - 0.05 * s, cx + 0.25 * s, cy - 0.55 * s, RED, 7)


def _w_malnourished(d, cx, cy, s):
    # underfed: a thin figure + an empty cup, wilted sprout
    figure(d, cx - 0.45 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    _frown(d, cx - 0.45 * s, cy + 0.2 * s, 0.65 * s)
    cup(d, cx + 0.65 * s, cy + 0.35 * s, 0.45 * s)
    _wilt(d, cx + 0.9 * s, cy - 0.6 * s, 0.35 * s)
    _dot(d, cx - 0.95 * s, cy - 0.75 * s, 0.12 * s, SKY)


def _w_malfeasance(d, cx, cy, s):
    # official wrongdoing: a document + a coin, crossed out
    doc(d, cx - 0.35 * s, cy - 0.05 * s, 0.8 * s)
    redx(d, cx - 0.35 * s, cy - 0.05 * s, 0.5 * s, RED, 12)
    coin(d, cx + 0.85 * s, cy + 0.55 * s, 0.4 * s)
    figure(d, cx + 0.85 * s, cy - 0.6 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.12 * s, GOLD)


def _w_malediction(d, cx, cy, s):
    # a curse: a speech bubble with a red bolt, dark cloud
    _bubble(d, cx - 0.35 * s, cy - 0.45 * s, 0.6 * s)
    _bolt(d, cx - 0.35 * s, cy - 0.45 * s, 0.4 * s, RED)
    figure(d, cx + 0.6 * s, cy + 0.4 * s, 0.65 * s, WHITE)
    _frown(d, cx + 0.6 * s, cy + 0.4 * s, 0.65 * s)
    cloud(d, cx - 0.95 * s, cy - 0.85 * s, 0.3 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.12 * s, GOLD)


def _w_malapropos(d, cx, cy, s):
    # out of place: a figure before a closed door, crossed out
    figure(d, cx - 0.55 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.55 * s, cy + 0.25 * s, 0.7 * s)
    d.rectangle([cx + 0.15 * s, cy - 0.85 * s, cx + 1.05 * s, cy + 0.85 * s],
                outline=GOLD, width=7)
    d.ellipse([cx + 0.75 * s, cy - 0.05 * s, cx + 0.95 * s, cy + 0.15 * s],
              fill=GOLD)
    redx(d, cx + 0.6 * s, cy, 0.4 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.12 * s, SKY)


def _w_malformation(d, cx, cy, s):
    # bad formation: a tree grown crooked, crossed out
    d.line([(cx - 0.3 * s, cy + 0.95 * s), (cx + 0.35 * s, cy - 0.1 * s),
            (cx - 0.1 * s, cy - 0.85 * s)], fill=GREEN, width=10)
    d.ellipse([cx - 0.55 * s, cy - 1.0 * s, cx + 0.35 * s, cy - 0.5 * s],
              fill=GREEN)
    d.ellipse([cx - 0.15 * s, cy - 0.35 * s, cx + 0.55 * s, cy + 0.05 * s],
              fill=GREEN)
    redx(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s, RED, 10)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 0.95 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)

# ------------------------------------------------------------------ ob- video
def _w_object(d, cx, cy, s):
    # a thing set before the eyes: a box on a table, watched
    box(d, cx - 0.15 * s, cy - 0.2 * s, 0.8 * s)
    d.line([(cx - 1.1 * s, cy + 0.75 * s), (cx + 1.1 * s, cy + 0.75 * s)],
           fill=GOLD, width=7)
    eye(d, cx + 0.9 * s, cy - 0.7 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.75 * s, 0.12 * s, SKY)


def _w_observe(d, cx, cy, s):
    # to watch closely: an eye + a magnifier over a bird in a tree
    tree(d, cx - 0.6 * s, cy + 0.2 * s, 0.7 * s)
    mag(d, cx + 0.55 * s, cy - 0.35 * s, 0.55 * s)
    eye(d, cx - 0.6 * s, cy - 0.75 * s, 0.3 * s)
    _dot(d, cx + 1.0 * s, cy + 0.6 * s, 0.12 * s, GOLD)


def _w_oppose(d, cx, cy, s):
    # to stand face to face against: two figures, a barrier between
    figure(d, cx - 0.7 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    _frown(d, cx - 0.7 * s, cy + 0.2 * s, 0.65 * s)
    figure(d, cx + 0.7 * s, cy + 0.2 * s, 0.65 * s, SKY)
    _frown(d, cx + 0.7 * s, cy + 0.2 * s, 0.65 * s)
    d.line([(cx, cy - 0.9 * s), (cx, cy + 0.9 * s)], fill=RED, width=8)
    _dot(d, cx, cy - 1.05 * s, 0.12 * s, GOLD)


# ------------------------------------------------------------------ ob- added
def _w_obstacle(d, cx, cy, s):
    # a thing standing in the way: a rock blocking the road
    road_h(d, cx, cy + 0.35 * s, 0.9 * s)
    d.ellipse([cx - 0.45 * s, cy - 0.85 * s, cx + 0.45 * s, cy + 0.05 * s],
              fill=WHITE)
    d.ellipse([cx - 0.25 * s, cy - 0.65 * s, cx + 0.05 * s, cy - 0.35 * s],
              fill=SKY)
    redx(d, cx, cy - 0.4 * s, 0.35 * s, RED, 10)
    _dot(d, cx - 1.05 * s, cy - 0.8 * s, 0.12 * s, GOLD)


def _w_obtain(d, cx, cy, s):
    # to get hold of: a figure reaching for a coin
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.2 * s, 0.7 * s)
    d.line([(cx - 0.3 * s, cy - 0.05 * s), (cx + 0.25 * s, cy - 0.35 * s)],
           fill=GOLD, width=7)
    coin(d, cx + 0.65 * s, cy - 0.5 * s, 0.45 * s)
    check(d, cx + 0.95 * s, cy + 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.12 * s, SKY)


def _w_occur(d, cx, cy, s):
    # to happen: a bolt strikes, a figure throws its arms up
    _bolt(d, cx - 0.15 * s, cy - 0.55 * s, 0.6 * s, GOLD)
    figure(d, cx, cy + 0.55 * s, 0.65 * s, WHITE)
    _arms_up(d, cx, cy + 0.55 * s, 0.65 * s)
    cloud(d, cx + 0.9 * s, cy - 0.8 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.7 * s, 0.12 * s, GOLD)


def _w_offend(d, cx, cy, s):
    # to hurt feelings: a crossed bubble hits a frowning figure
    _bubble(d, cx - 0.45 * s, cy - 0.55 * s, 0.55 * s)
    redx(d, cx - 0.45 * s, cy - 0.55 * s, 0.35 * s, RED, 10)
    figure(d, cx + 0.6 * s, cy + 0.35 * s, 0.7 * s, WHITE)
    _frown(d, cx + 0.6 * s, cy + 0.35 * s, 0.7 * s)
    arrow_right(d, cx - 0.05 * s, cx + 0.25 * s, cy - 0.55 * s, RED, 7)


def _w_obvious(d, cx, cy, s):
    # right in front of the eyes: an eye + a bright sun + a check
    eye(d, cx - 0.35 * s, cy - 0.25 * s, 0.6 * s)
    sun(d, cx + 0.75 * s, cy - 0.6 * s, 0.4 * s)
    check(d, cx + 0.75 * s, cy + 0.55 * s, 0.4 * s)
    d.line([(cx - 1.05 * s, cy + 0.85 * s), (cx + 1.05 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)


def _w_occupy(d, cx, cy, s):
    # to take and hold a place: a house with a flag planted on it
    house(d, cx - 0.15 * s, cy + 0.15 * s, 0.85 * s)
    flag(d, cx + 0.75 * s, cy - 0.75 * s, 0.45 * s, GOLD)
    figure(d, cx - 0.15 * s, cy + 0.75 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.12 * s, GOLD)


def _w_offer(d, cx, cy, s):
    # to hold out to someone: one figure hands a cup to another
    figure(d, cx - 0.7 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.7 * s, cy + 0.2 * s, 0.65 * s)
    figure(d, cx + 0.75 * s, cy + 0.25 * s, 0.65 * s, SKY)
    _smile(d, cx + 0.75 * s, cy + 0.25 * s, 0.65 * s)
    cup(d, cx, cy - 0.35 * s, 0.4 * s)
    arrow_right(d, cx - 0.25 * s, cx + 0.35 * s, cy + 0.75 * s, GOLD, 7)


def _w_omit(d, cx, cy, s):
    # to leave out: a document with one line struck through in red
    doc(d, cx - 0.15 * s, cy, 0.9 * s)
    d.line([(cx - 0.6 * s, cy + 0.15 * s), (cx + 0.3 * s, cy + 0.15 * s)],
           fill=RED, width=8)
    redx(d, cx + 0.85 * s, cy - 0.7 * s, 0.28 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy + 0.8 * s, 0.12 * s, GOLD)


def _w_oblige(d, cx, cy, s):
    # to bind by duty: a figure + a lock + a rule document
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    lock(d, cx + 0.55 * s, cy - 0.35 * s, 0.5 * s)
    doc(d, cx + 0.6 * s, cy + 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.12 * s, GOLD)


def _w_obscure(d, cx, cy, s):
    # covered over, hard to see: a cloud hiding the sun
    sun(d, cx - 0.2 * s, cy - 0.2 * s, 0.55 * s)
    cloud(d, cx + 0.15 * s, cy - 0.35 * s, 0.7 * s, WHITE)
    wind_lines(d, cx - 0.3 * s, cy + 0.7 * s, 0.5 * s, color=SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.12 * s, GOLD)


def _w_obstruct(d, cx, cy, s):
    # to block the way: a wall built across the road
    road_h(d, cx, cy + 0.35 * s, 0.9 * s)
    d.rectangle([cx - 0.25 * s, cy - 0.95 * s, cx + 0.25 * s, cy + 0.55 * s],
                fill=WHITE)
    d.rectangle([cx - 0.45 * s, cy - 0.95 * s, cx + 0.45 * s, cy - 0.7 * s],
                fill=RED)
    redx(d, cx + 0.85 * s, cy - 0.7 * s, 0.28 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.12 * s, GOLD)


def _w_opportunity(d, cx, cy, s):
    # a fair wind into port: an open door + sun + a following wind
    d.rectangle([cx - 0.85 * s, cy - 0.9 * s, cx + 0.15 * s, cy + 0.9 * s],
                outline=GOLD, width=8)
    sun(d, cx - 0.35 * s, cy - 0.4 * s, 0.35 * s)
    arrow_right(d, cx - 0.35 * s, cx + 1.15 * s, cy + 0.4 * s, GOLD, 8)
    wind_lines(d, cx + 0.75 * s, cy - 0.7 * s, 0.35 * s, color=SKY)
    figure(d, cx + 0.85 * s, cy + 0.75 * s, 0.35 * s, SKY)
    _smile(d, cx + 0.85 * s, cy + 0.75 * s, 0.35 * s)


def _w_oppress(d, cx, cy, s):
    # pressed down from above: a heavy weight on a figure
    figure(d, cx, cy + 0.45 * s, 0.65 * s, WHITE)
    _frown(d, cx, cy + 0.45 * s, 0.65 * s)
    d.rectangle([cx - 0.95 * s, cy - 0.75 * s, cx + 0.95 * s, cy - 0.35 * s],
                fill=RED)
    arrow_down(d, cx, cy - 0.75 * s, cy - 0.05 * s, RED, 8)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_obligatory(d, cx, cy, s):
    # bound by rule: a document + a lock + a gold check
    doc(d, cx - 0.3 * s, cy - 0.05 * s, 0.85 * s)
    lock(d, cx + 0.75 * s, cy - 0.6 * s, 0.45 * s)
    check(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.12 * s, GOLD)


def _w_obsession(d, cx, cy, s):
    # a thought that will not leave the head: coin in a bubble, again
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.35 * s, cy + 0.3 * s, 0.7 * s)
    _bubble(d, cx + 0.6 * s, cy - 0.55 * s, 0.55 * s)
    coin(d, cx + 0.6 * s, cy - 0.55 * s, 0.3 * s)
    dots(d, cx + 0.6 * s, cy + 0.85 * s, 0.25 * s, 3, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.12 * s, SKY)


def _w_offense(d, cx, cy, s):
    # a breach of the rule: a sign board crossed out in red
    sign_board(d, cx - 0.2 * s, cy - 0.1 * s, 0.85 * s)
    redx(d, cx - 0.2 * s, cy - 0.1 * s, 0.55 * s, RED, 12)
    figure(d, cx + 0.9 * s, cy + 0.6 * s, 0.4 * s, WHITE)
    _frown(d, cx + 0.9 * s, cy + 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.12 * s, GOLD)


def _w_occurrence(d, cx, cy, s):
    # something happening: a calendar date + a bolt
    calendar(d, cx - 0.25 * s, cy - 0.05 * s, 0.85 * s)
    _bolt(d, cx + 0.85 * s, cy - 0.6 * s, 0.4 * s, GOLD)
    check(d, cx + 0.9 * s, cy + 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.12 * s, SKY)


def _w_oblivious(d, cx, cy, s):
    # not noticing: a figure turned away while a bolt strikes behind
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _bolt(d, cx + 0.75 * s, cy - 0.55 * s, 0.5 * s, GOLD)
    megaphone(d, cx + 0.8 * s, cy + 0.55 * s, 0.45 * s)
    cloud(d, cx - 0.95 * s, cy - 0.8 * s, 0.3 * s, SKY)
    _dot(d, cx + 0.15 * s, cy + 0.95 * s, 0.12 * s, GOLD)

# ------------------------------------------------------------------ per- video
def _w_perfect(d, cx, cy, s):
    # complete, nothing missing: a full gold ring + a check
    ring(d, cx, cy - 0.1 * s, 0.85 * s, GOLD, 10)
    check(d, cx, cy - 0.1 * s, 0.45 * s)
    sun(d, cx + 0.95 * s, cy - 0.85 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy + 0.75 * s, 0.12 * s, SKY)


def _w_perform(d, cx, cy, s):
    # to carry out on stage: a figure singing, music in the air
    figure(d, cx - 0.2 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.3 * s, 0.75 * s)
    _arms_up(d, cx - 0.2 * s, cy + 0.3 * s, 0.75 * s)
    music_note(d, cx + 0.8 * s, cy - 0.6 * s, 0.5 * s)
    music_note(d, cx + 0.95 * s, cy + 0.5 * s, 0.35 * s, SKY)
    sun(d, cx - 0.95 * s, cy - 0.8 * s, 0.28 * s)


def _w_persuade(d, cx, cy, s):
    # to talk someone round: a speech bubble + an arrow to a nodding figure
    _bubble(d, cx - 0.55 * s, cy - 0.55 * s, 0.55 * s)
    heart(d, cx - 0.55 * s, cy - 0.55 * s, 0.3 * s, RED)
    figure(d, cx + 0.6 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx + 0.6 * s, cy + 0.3 * s, 0.7 * s)
    arrow_right(d, cx - 0.05 * s, cx + 0.3 * s, cy - 0.55 * s, GOLD, 7)
    check(d, cx + 1.0 * s, cy - 0.8 * s, 0.28 * s)


# ------------------------------------------------------------------ per- added
def _w_perceive(d, cx, cy, s):
    # to take in through the senses: an eye + a magnifier + light
    eye(d, cx - 0.35 * s, cy - 0.2 * s, 0.6 * s)
    mag(d, cx + 0.6 * s, cy + 0.4 * s, 0.5 * s)
    sun(d, cx + 0.85 * s, cy - 0.8 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy + 0.7 * s, 0.12 * s, GOLD)


def _w_percolate(d, cx, cy, s):
    # to filter through: a funnel over a cup, drops falling through
    d.polygon([(cx - 0.85 * s, cy - 0.85 * s), (cx + 0.85 * s, cy - 0.85 * s),
               (cx, cy + 0.15 * s)], outline=WHITE, width=7)
    drop(d, cx, cy + 0.45 * s, 0.3 * s)
    cup(d, cx, cy + 0.8 * s, 0.35 * s)
    wind_lines(d, cx + 0.9 * s, cy - 0.7 * s, 0.3 * s, color=SKY)


def _w_perennial(d, cx, cy, s):
    # a plant that lives year after year: sprout + calendar + sun
    sprout(d, cx - 0.35 * s, cy + 0.15 * s, 0.75 * s)
    calendar(d, cx + 0.7 * s, cy - 0.55 * s, 0.5 * s)
    sun(d, cx + 0.85 * s, cy + 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.12 * s, GOLD)


def _w_perennially(d, cx, cy, s):
    # year after year: a calendar inside a cycle ring
    calendar(d, cx - 0.15 * s, cy - 0.05 * s, 0.7 * s)
    ring(d, cx - 0.15 * s, cy - 0.05 * s, 1.05 * s, GOLD, 8)
    arrow_right(d, cx + 0.75 * s, cx + 1.15 * s, cy - 0.85 * s, GOLD, 7)
    sprout(d, cx - 0.95 * s, cy + 0.7 * s, 0.35 * s)


def _w_perforate(d, cx, cy, s):
    # to pierce holes through: a sheet with a row of holes, arrow through
    doc(d, cx - 0.15 * s, cy, 0.85 * s)
    for dx in (-0.5, 0.0, 0.5):
        d.ellipse([cx + (dx - 0.12) * s, cy - 0.12 * s,
                   cx + (dx + 0.12) * s, cy + 0.12 * s], fill=NAVY)
    arrow_right(d, cx - 1.15 * s, cx + 1.15 * s, cy - 0.7 * s, GOLD, 7)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.12 * s, RED)


def _w_perish(d, cx, cy, s):
    # to die away completely: a wilted sprout + a falling drop
    _wilt(d, cx - 0.25 * s, cy - 0.1 * s, 0.8 * s)
    drop(d, cx + 0.8 * s, cy - 0.6 * s, 0.3 * s)
    cloud(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)


def _w_permanent(d, cx, cy, s):
    # lasting for good: a house + a lock + a full ring
    house(d, cx - 0.25 * s, cy + 0.1 * s, 0.8 * s)
    lock(d, cx + 0.8 * s, cy - 0.55 * s, 0.45 * s)
    ring(d, cx + 0.85 * s, cy + 0.6 * s, 0.3 * s, GOLD, 8)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.12 * s, SKY)


def _w_permeate(d, cx, cy, s):
    # to soak right through: a drop sinking past a ground line
    drop(d, cx - 0.15 * s, cy - 0.55 * s, 0.55 * s)
    d.line([(cx - 1.1 * s, cy + 0.2 * s), (cx + 1.1 * s, cy + 0.2 * s)],
           fill=GOLD, width=7)
    dots(d, cx - 0.15 * s, cy + 0.65 * s, 0.3 * s, 3, SKY)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.12 * s, GOLD)


def _w_permeation(d, cx, cy, s):
    # the soaking-through itself: drops spreading inside a box
    box(d, cx, cy - 0.1 * s, 0.85 * s)
    drop(d, cx - 0.4 * s, cy - 0.45 * s, 0.35 * s)
    drop(d, cx + 0.35 * s, cy + 0.35 * s, 0.3 * s, GOLD)
    dots(d, cx, cy + 0.75 * s, 0.25 * s, 3, SKY)
    arrow_down(d, cx + 0.95 * s, cy - 0.8 * s, cy + 0.1 * s, GOLD, 7)


def _w_permissible(d, cx, cy, s):
    # allowed through: a document + a check + an open gate arrow
    doc(d, cx - 0.3 * s, cy - 0.05 * s, 0.8 * s)
    check(d, cx - 0.3 * s, cy - 0.05 * s, 0.45 * s)
    arrow_right(d, cx + 0.45 * s, cx + 1.15 * s, cy - 0.5 * s, GOLD, 7)
    d.rectangle([cx + 0.5 * s, cy + 0.3 * s, cx + 1.1 * s, cy + 0.9 * s],
                outline=WHITE, width=7)


def _w_permit(d, cx, cy, s):
    # to let through: a document with a gold check and a key
    doc(d, cx - 0.25 * s, cy - 0.05 * s, 0.85 * s)
    check(d, cx - 0.25 * s, cy - 0.05 * s, 0.45 * s)
    key(d, cx + 0.85 * s, cy - 0.65 * s, 0.4 * s)
    figure(d, cx + 0.85 * s, cy + 0.6 * s, 0.4 * s, SKY)
    _smile(d, cx + 0.85 * s, cy + 0.6 * s, 0.4 * s)


def _w_pernicious(d, cx, cy, s):
    # deeply harmful: a poison bottle + a wilting sprout
    bottle(d, cx - 0.45 * s, cy - 0.15 * s, 0.8 * s, RED)
    redx(d, cx - 0.45 * s, cy - 0.15 * s, 0.5 * s, RED, 12)
    _wilt(d, cx + 0.7 * s, cy + 0.35 * s, 0.55 * s)
    cloud(d, cx - 0.95 * s, cy - 0.8 * s, 0.3 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.75 * s, 0.12 * s, GOLD)


def _w_perpetuate(d, cx, cy, s):
    # to keep going without end: a cycle ring + a sprout + sun
    ring(d, cx - 0.1 * s, cy - 0.1 * s, 0.9 * s, GOLD, 9)
    arrow_right(d, cx + 0.65 * s, cx + 1.15 * s, cy - 0.9 * s, GOLD, 7)
    sprout(d, cx - 0.1 * s, cy - 0.1 * s, 0.45 * s)
    sun(d, cx - 0.95 * s, cy - 0.85 * s, 0.28 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.12 * s, SKY)


def _w_perseverant(d, cx, cy, s):
    # unyielding: a figure climbing the stairs, sun ahead
    stairs_up(d, cx - 0.9 * s, cy + 0.3 * s, 0.5 * s, 0.35 * s, 3, GOLD)
    figure(d, cx + 0.35 * s, cy - 0.05 * s, 0.65 * s, WHITE)
    _smile(d, cx + 0.35 * s, cy - 0.05 * s, 0.65 * s)
    sun(d, cx + 0.95 * s, cy - 0.8 * s, 0.3 * s)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.12 * s, SKY)


def _w_persevering(d, cx, cy, s):
    # sticking with it: a figure pushing a gear uphill
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s)
    gear(d, cx + 0.6 * s, cy - 0.35 * s, 0.5 * s)
    stairs_up(d, cx - 0.9 * s, cy + 0.75 * s, 0.45 * s, 0.3 * s, 3, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.8 * s, 0.12 * s, GOLD)


def _w_persist(d, cx, cy, s):
    # to stand firm to the end: a figure holding against a down arrow
    figure(d, cx, cy + 0.3 * s, 0.75 * s, WHITE)
    _smile(d, cx, cy + 0.3 * s, 0.75 * s)
    d.line([(cx - 1.0 * s, cy + 0.9 * s), (cx + 1.0 * s, cy + 0.9 * s)],
           fill=GOLD, width=7)
    arrow_down(d, cx + 0.95 * s, cy - 0.9 * s, cy - 0.1 * s, RED, 8)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.12 * s, SKY)


def _w_perspicacious(d, cx, cy, s):
    # seeing right through: a big eye + a magnifier + a bolt of insight
    eye(d, cx - 0.3 * s, cy - 0.2 * s, 0.65 * s)
    mag(d, cx + 0.65 * s, cy + 0.35 * s, 0.5 * s)
    _bolt(d, cx - 0.3 * s, cy - 0.85 * s, 0.3 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.8 * s, 0.12 * s, GOLD)


def _w_pervade(d, cx, cy, s):
    # spreading to every corner: waves radiating from one point
    d.ellipse([cx - 0.25 * s, cy - 0.25 * s, cx + 0.25 * s, cy + 0.25 * s],
              fill=GOLD)
    for k in range(4):
        a = k * math.pi / 2
        d.line([(cx + 0.45 * s * math.cos(a), cy + 0.45 * s * math.sin(a)),
                (cx + 1.25 * s * math.cos(a), cy + 1.25 * s * math.sin(a))],
               fill=SKY, width=7)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.12 * s, WHITE)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.12 * s, WHITE)


def _w_pervading(d, cx, cy, s):
    # spread widely: a globe ringed with dots on every side
    globe(d, cx, cy, 0.75 * s)
    _dot(d, cx - 1.05 * s, cy - 0.5 * s, 0.14 * s, GOLD)
    _dot(d, cx + 1.05 * s, cy - 0.5 * s, 0.14 * s, GOLD)
    _dot(d, cx - 1.05 * s, cy + 0.55 * s, 0.14 * s, SKY)
    _dot(d, cx + 1.05 * s, cy + 0.55 * s, 0.14 * s, SKY)
    _dot(d, cx, cy - 1.05 * s, 0.12 * s, GOLD)


def _w_pervasive(d, cx, cy, s):
    # spread everywhere: a globe + waves + a phone in every hand
    globe(d, cx - 0.3 * s, cy - 0.1 * s, 0.7 * s)
    waves(d, cx + 0.7 * s, cy + 0.6 * s, 0.45 * s)
    phone(d, cx + 0.85 * s, cy - 0.65 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.12 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.8 * s, 0.12 * s, SKY)

# ------------------------------------------------------------------ peri- video
def _w_period(d, cx, cy, s):
    # a stretch of time, one full turn: a calendar in a cycle ring
    calendar(d, cx - 0.1 * s, cy - 0.05 * s, 0.75 * s)
    ring(d, cx - 0.1 * s, cy - 0.05 * s, 1.0 * s, GOLD, 8)
    arrow_right(d, cx + 0.7 * s, cx + 1.15 * s, cy - 0.85 * s, GOLD, 7)
    _dot(d, cx - 0.95 * s, cy + 0.8 * s, 0.12 * s, SKY)


def _w_perimeter(d, cx, cy, s):
    # the length around: a square with a ruler along its edge
    d.rectangle([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
                outline=GOLD, width=8)
    ruler(d, cx, cy - 1.05 * s, 0.35 * s)
    arrow_both(d, cx - 0.85 * s, cx + 0.85 * s, cy + 1.1 * s, WHITE, 7)
    _dot(d, cx + 0.85 * s, cy - 0.85 * s, 0.12 * s, RED)


# ------------------------------------------------------------------ peri- added
def _w_pericardium(d, cx, cy, s):
    # the membrane around the heart: a heart inside a ring
    heart(d, cx, cy, 0.6 * s, RED)
    ring(d, cx, cy, 0.95 * s, GOLD, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.12 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.8 * s, 0.12 * s, GOLD)


def _w_perigee(d, cx, cy, s):
    # the moon closest to Earth: a globe + a moon on an orbit ring
    globe(d, cx - 0.35 * s, cy + 0.15 * s, 0.6 * s)
    ring(d, cx - 0.1 * s, cy, 1.05 * s, GOLD, 7)
    moon(d, cx + 0.85 * s, cy - 0.55 * s, 0.32 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.12 * s, WHITE)


def _w_perihelion(d, cx, cy, s):
    # the point nearest the sun: a sun + a small planet on an orbit
    sun(d, cx - 0.35 * s, cy + 0.1 * s, 0.55 * s)
    ring(d, cx - 0.1 * s, cy, 1.05 * s, GOLD, 7)
    d.ellipse([cx + 0.65 * s, cy - 0.75 * s, cx + 1.05 * s, cy - 0.35 * s],
              fill=SKY)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.12 * s, WHITE)


def _w_periodic(d, cx, cy, s):
    # repeating on a cycle: a calendar + dots going round in a ring
    calendar(d, cx, cy - 0.05 * s, 0.7 * s)
    for k in range(6):
        a = k * math.pi / 3
        _dot(d, cx + 1.0 * s * math.cos(a), cy - 0.05 * s + 1.0 * s * math.sin(a),
             0.11 * s, GOLD if k % 2 == 0 else SKY)
    _dot(d, cx - 0.95 * s, cy + 0.85 * s, 0.12 * s, WHITE)


def _w_periodical(d, cx, cy, s):
    # a magazine that comes out regularly: a book + a calendar
    book(d, cx - 0.35 * s, cy + 0.1 * s, 0.75 * s)
    calendar(d, cx + 0.7 * s, cy - 0.5 * s, 0.45 * s)
    ring(d, cx + 0.7 * s, cy - 0.5 * s, 0.62 * s, GOLD, 6)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.12 * s, SKY)


def _w_peripheral(d, cx, cy, s):
    # at the edge, not the centre: a target with a dot on its rim
    target(d, cx - 0.15 * s, cy, 0.85 * s)
    d.ellipse([cx + 0.75 * s, cy - 0.15 * s, cx + 1.05 * s, cy + 0.15 * s],
              fill=GOLD)
    ring(d, cx - 0.15 * s, cy, 1.0 * s, SKY, 6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.12 * s, WHITE)


def _w_periphery(d, cx, cy, s):
    # the outer edge around a place: buildings inside a ring
    buildings(d, cx, cy - 0.05 * s, 0.6 * s)
    ring(d, cx, cy - 0.05 * s, 1.05 * s, GOLD, 9)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.12 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.12 * s, WHITE)


def _w_periphrasis(d, cx, cy, s):
    # saying it the long way round: a winding arrow around a bubble
    _bubble(d, cx - 0.35 * s, cy - 0.35 * s, 0.5 * s)
    d.arc([cx - 1.0 * s, cy - 0.6 * s, cx + 1.0 * s, cy + 1.0 * s],
          start=200, end=340, fill=GOLD, width=8)
    arrow_right(d, cx + 0.55 * s, cx + 1.1 * s, cy + 0.55 * s, GOLD, 7)
    figure(d, cx + 0.75 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.12 * s, GOLD)


def _w_periscope(d, cx, cy, s):
    # a tube for looking around from under water: periscope + boat
    d.rectangle([cx - 0.55 * s, cy - 0.95 * s, cx - 0.15 * s, cy + 0.55 * s],
                fill=WHITE)
    d.rectangle([cx - 0.55 * s, cy - 0.95 * s, cx + 0.35 * s, cy - 0.55 * s],
                fill=WHITE)
    eye(d, cx + 0.05 * s, cy - 0.75 * s, 0.22 * s)
    waves(d, cx, cy + 0.75 * s, 0.7 * s)
    boat(d, cx + 0.85 * s, cy - 0.85 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.12 * s, GOLD)


def _w_peristalsis(d, cx, cy, s):
    # waves of squeezing that move food along: a tube with moving dots
    d.rectangle([cx - 1.1 * s, cy - 0.45 * s, cx + 1.1 * s, cy + 0.45 * s],
                outline=WHITE, width=8)
    d.arc([cx - 0.75 * s, cy - 0.45 * s, cx - 0.05 * s, cy + 0.45 * s],
          start=90, end=270, fill=GOLD, width=8)
    d.arc([cx + 0.05 * s, cy - 0.45 * s, cx + 0.75 * s, cy + 0.45 * s],
          start=270, end=90, fill=GOLD, width=8)
    _dot(d, cx - 0.4 * s, cy, 0.13 * s, SKY)
    _dot(d, cx + 0.4 * s, cy, 0.13 * s, GOLD)
    arrow_right(d, cx - 0.9 * s, cx + 1.15 * s, cy - 0.8 * s, GOLD, 7)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_pre2plus_mal(d, cx, cy, s):
    """mal- thumbnail: bad — a gear struck through with a red X."""
    gear(d, cx, cy, 0.85 * s)
    redx(d, cx, cy, 0.7 * s, RED, 14)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.14 * s, GOLD)


def _p_prefix_pre2plus_ob(d, cx, cy, s):
    """ob- thumbnail: against / covering — a figure facing a wall."""
    figure(d, cx - 0.55 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    d.rectangle([cx + 0.15 * s, cy - 0.9 * s, cx + 0.65 * s, cy + 0.9 * s],
                fill=GOLD)
    arrow_right(d, cx - 0.35 * s, cx + 0.05 * s, cy - 0.5 * s, GOLD, 8)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.14 * s, SKY)


def _p_prefix_pre2plus_per(d, cx, cy, s):
    """per- thumbnail: through / completely — an arrow through a ring."""
    ring(d, cx, cy, 0.85 * s, GOLD, 10)
    arrow_right(d, cx - 1.25 * s, cx + 1.25 * s, cy, WHITE, 10)
    check(d, cx, cy, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.14 * s, SKY)


def _p_prefix_pre2plus_peri(d, cx, cy, s):
    """peri- thumbnail: around — a ring circling a centre dot."""
    ring(d, cx, cy, 0.95 * s, GOLD, 10)
    d.ellipse([cx - 0.25 * s, cy - 0.25 * s, cx + 0.25 * s, cy + 0.25 * s],
              fill=SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.14 * s, GOLD)


# ------------------------------------------------------------------ registry
PICTOS = {
    'malfunction': _w_malfunction, 'malnutrition': _w_malnutrition,
    'malware': _w_malware, 'malaria': _w_malaria,
    'malpractice': _w_malpractice, 'maltreat': _w_maltreat,
    'maltreatment': _w_maltreatment, 'malicious': _w_malicious,
    'malice': _w_malice, 'malignant': _w_malignant,
    'malady': _w_malady, 'malcontent': _w_malcontent,
    'malformed': _w_malformed, 'maladjustment': _w_maladjustment,
    'malodorous': _w_malodorous, 'malefactor': _w_malefactor,
    'malevolent': _w_malevolent, 'malign': _w_malign,
    'malnourished': _w_malnourished, 'malfeasance': _w_malfeasance,
    'malediction': _w_malediction, 'malapropos': _w_malapropos,
    'malformation': _w_malformation,
    'object': _w_object, 'observe': _w_observe,
    'oppose': _w_oppose, 'obstacle': _w_obstacle,
    'obtain': _w_obtain, 'occur': _w_occur,
    'offend': _w_offend, 'obvious': _w_obvious,
    'occupy': _w_occupy, 'offer': _w_offer,
    'omit': _w_omit, 'oblige': _w_oblige,
    'obscure': _w_obscure, 'obstruct': _w_obstruct,
    'opportunity': _w_opportunity, 'oppress': _w_oppress,
    'obligatory': _w_obligatory, 'obsession': _w_obsession,
    'offense': _w_offense, 'occurrence': _w_occurrence,
    'oblivious': _w_oblivious,
    'perfect': _w_perfect, 'perform': _w_perform,
    'persuade': _w_persuade, 'perceive': _w_perceive,
    'percolate': _w_percolate, 'perennial': _w_perennial,
    'perennially': _w_perennially, 'perforate': _w_perforate,
    'perish': _w_perish, 'permanent': _w_permanent,
    'permeate': _w_permeate, 'permeation': _w_permeation,
    'permissible': _w_permissible, 'permit': _w_permit,
    'pernicious': _w_pernicious, 'perpetuate': _w_perpetuate,
    'perseverant': _w_perseverant, 'persevering': _w_persevering,
    'persist': _w_persist, 'perspicacious': _w_perspicacious,
    'pervade': _w_pervade, 'pervading': _w_pervading,
    'pervasive': _w_pervasive,
    'period': _w_period, 'perimeter': _w_perimeter,
    'pericardium': _w_pericardium, 'perigee': _w_perigee,
    'perihelion': _w_perihelion, 'periodic': _w_periodic,
    'periodical': _w_periodical, 'peripheral': _w_peripheral,
    'periphery': _w_periphery, 'periphrasis': _w_periphrasis,
    'periscope': _w_periscope, 'peristalsis': _w_peristalsis,
    'prefix-pre2plus-mal': _p_prefix_pre2plus_mal,
    'prefix-pre2plus-ob': _p_prefix_pre2plus_ob,
    'prefix-pre2plus-per': _p_prefix_pre2plus_per,
    'prefix-pre2plus-peri': _p_prefix_pre2plus_peri,
}
