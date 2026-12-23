#!/usr/bin/env python3
"""Pictograms for Pictorary v1.7.0 — Batch 3 prefixes ab-, ad-, bene-,
contra- (Group A: 66 words + 4 thumbnails).

Style: same flat pictogram style as picto_v15_ive_ity_al (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
the star() helper is not imported; small gold dots / plus marks are
used as accents instead.

Meanings follow tools/batch3-run1-clean.json (ab- 19, ad- 23,
bene- 10, contra- 14 words) with tools/batch3-run1-decisions.md
applied:
- DROPS respected (not drawn): ablaze, aboard (already in data.json),
  abbreviate, abide (not ab- words), contraption (not contra-),
  countdown (not counter-), contradistinction (duplicates contrast),
  abstain「断つ」 (duplicate entry; 「控える」 kept).
- FIXES applied: beneficent = 「善行をする」 (not 「慈悲深い」,
  which stays benevolent); parts completed so they build the word
  (abductee +ee, aberrant +ant, abnegate +ate, abominable +able,
  adequate = ad-+equate, adaptable +able, beneficiary +iary,
  benevolence +ence, beneficent +ent, contraception +ion,
  contraceptive +ive, contradiction +ion, contradictory +ory,
  contravention +ion); example sentences repaired (PDF line-join
  artefacts removed).
- KEPT (surface splits kept as etymology display): abstract
  (ab-+tract; the s comes from abstractus), benefit (bene-+fit is a
  surface split of bene+facere), advice (ad-+vis), benign
  (bene-+gn from gignere「生む」), contrary (contra-+ary, vowel
  merge), controversial (contra-+vers, linking -o- and -ial
  omitted), contralto (contra-+alto, vowel merge).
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


def _tooth(d, cx, cy, s, color=WHITE):
    d.ellipse([cx - 0.55 * s, cy - 0.55 * s, cx + 0.05 * s, cy + 0.35 * s],
              fill=color)
    d.ellipse([cx - 0.05 * s, cy - 0.55 * s, cx + 0.55 * s, cy + 0.35 * s],
              fill=color)
    d.polygon([(cx - 0.5 * s, cy + 0.05 * s), (cx + 0.5 * s, cy + 0.05 * s),
               (cx + 0.25 * s, cy + 0.75 * s), (cx, cy + 0.25 * s),
               (cx - 0.25 * s, cy + 0.75 * s)], fill=color)


def _flower(d, cx, cy, s, petal=RED):
    """Simple flat flower: stem + 5 petals + gold centre."""
    d.line([(cx, cy + 0.1 * s), (cx, cy + 1.0 * s)], fill=GREEN, width=7)
    d.ellipse([cx - 0.45 * s, cy + 0.5 * s, cx - 0.05 * s, cy + 0.75 * s],
              fill=GREEN)
    for dx, dy in ((0.0, -0.55), (0.52, -0.17), (0.32, 0.44),
                   (-0.32, 0.44), (-0.52, -0.17)):
        d.ellipse([cx + (dx - 0.28) * s, cy - 0.35 * s + (dy - 0.28) * s,
                   cx + (dx + 0.28) * s, cy - 0.35 * s + (dy + 0.28) * s],
                  fill=petal)
    d.ellipse([cx - 0.25 * s, cy - 0.6 * s, cx + 0.25 * s, cy - 0.1 * s],
              fill=GOLD)


def _sponge(d, cx, cy, s, color=GOLD):
    """Sponge: rounded rect with holes."""
    d.rounded_rectangle([cx - 0.8 * s, cy - 0.55 * s, cx + 0.8 * s,
                         cy + 0.55 * s], radius=int(0.2 * s), fill=color)
    for dx, dy in ((-0.45, -0.2), (0.1, 0.15), (0.5, -0.25), (-0.05, -0.35),
                   (0.35, 0.3), (-0.55, 0.3)):
        d.ellipse([cx + (dx - 0.12) * s, cy + (dy - 0.12) * s,
                   cx + (dx + 0.12) * s, cy + (dy + 0.12) * s], fill=NAVY)


# ------------------------------------------------------------------ ab- video
def _w_abnormal(d, cx, cy, s):
    # odd one out: two white figures alike, one red figure set apart
    figure(d, cx - 0.75 * s, cy + 0.15 * s, 0.7 * s, WHITE)
    figure(d, cx - 0.05 * s, cy + 0.15 * s, 0.7 * s, WHITE)
    figure(d, cx + 0.85 * s, cy - 0.1 * s, 0.7 * s, RED)
    d.line([(cx + 0.35 * s, cy + 0.85 * s), (cx + 0.35 * s, cy - 0.85 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.05 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_absorb(d, cx, cy, s):
    # sponge drinking in drops
    drop(d, cx - 0.5 * s, cy - 0.85 * s, 0.3 * s)
    drop(d, cx + 0.15 * s, cy - 0.95 * s, 0.35 * s, SKY)
    arrow_down(d, cx + 0.55 * s, cy - 0.75 * s, cy - 0.25 * s, GOLD, w=7)
    _sponge(d, cx, cy + 0.35 * s, 0.85 * s)
    _dot(d, cx + 1.05 * s, cy - 0.6 * s, 0.08 * s, GOLD)


def _w_abstract(d, cx, cy, s):
    # abstract painting: frame with shapes that form nothing real
    d.rectangle([cx - 1.0 * s, cy - 0.85 * s, cx + 1.0 * s, cy + 0.85 * s],
                outline=GOLD, width=8)
    d.ellipse([cx - 0.75 * s, cy - 0.6 * s, cx - 0.05 * s, cy + 0.1 * s],
              fill=RED)
    d.polygon([(cx + 0.15 * s, cy - 0.55 * s), (cx + 0.8 * s, cy - 0.55 * s),
               (cx + 0.45 * s, cy + 0.15 * s)], fill=SKY)
    d.line([(cx - 0.75 * s, cy + 0.55 * s), (cx - 0.2 * s, cy + 0.25 * s),
            (cx + 0.3 * s, cy + 0.6 * s), (cx + 0.8 * s, cy + 0.3 * s)],
           fill=WHITE, width=7, joint='curve')
    _dot(d, cx + 0.85 * s, cy - 0.75 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ ab- added
def _w_abduct(d, cx, cy, s):
    # taken away from home: house left, figure pulled right
    house(d, cx - 0.85 * s, cy - 0.1 * s, 0.6 * s)
    figure(d, cx + 0.35 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _frown(d, cx + 0.35 * s, cy + 0.2 * s, 0.7 * s)
    arrow_right(d, cx + 0.7 * s, cx + 1.25 * s, cy - 0.5 * s, RED, w=7)
    d.line([(cx - 0.4 * s, cy + 0.9 * s), (cx + 1.1 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)


def _w_abductee(d, cx, cy, s):
    # the taken person, found safe: figure + ring + check
    figure(d, cx - 0.1 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.1 * s, cy + 0.2 * s, 0.8 * s)
    ring(d, cx - 0.1 * s, cy + 0.05 * s, 0.95 * s, GOLD, 7)
    check(d, cx + 0.9 * s, cy - 0.7 * s, 0.35 * s)
    _dot(d, cx - 1.05 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_aberrant(d, cx, cy, s):
    # off the normal path: road, figure veering away from it
    road_h(d, cx - 0.1 * s, cy + 0.55 * s, 0.9 * s)
    figure(d, cx - 0.75 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    figure(d, cx + 0.75 * s, cy - 0.55 * s, 0.55 * s, RED)
    d.line([(cx - 0.35 * s, cy + 0.3 * s), (cx + 0.5 * s, cy - 0.35 * s)],
           fill=GOLD, width=6)
    arrow_up(d, cx + 0.95 * s, cy - 0.3 * s, cy - 0.95 * s, RED, w=7)


def _w_abhor(d, cx, cy, s):
    # hate it and turn away: figure frowning at a flame, crossed out
    flame(d, cx - 0.55 * s, cy - 0.1 * s, 0.7 * s)
    redx(d, cx - 0.55 * s, cy - 0.1 * s, 0.55 * s, RED, 12)
    figure(d, cx + 0.65 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _frown(d, cx + 0.65 * s, cy + 0.25 * s, 0.7 * s)
    arrow_left(d, cx + 1.15 * s, cx + 0.35 * s, cy - 0.7 * s, SKY, w=6)


def _w_abject(d, cx, cy, s):
    # miserable: small slumped figure under rain
    cloud(d, cx - 0.1 * s, cy - 0.75 * s, 0.7 * s, SKY)
    drop(d, cx - 0.6 * s, cy + 0.05 * s, 0.2 * s)
    drop(d, cx + 0.4 * s, cy + 0.1 * s, 0.18 * s, GOLD)
    figure(d, cx, cy + 0.45 * s, 0.6 * s, SKY)
    _frown(d, cx, cy + 0.45 * s, 0.6 * s)
    d.line([(cx - 1.0 * s, cy + 0.95 * s), (cx + 1.0 * s, cy + 0.95 * s)],
           fill=WHITE, width=6)


def _w_abnegate(d, cx, cy, s):
    # give up a claim: document pushed away
    doc(d, cx - 0.35 * s, cy - 0.05 * s, 0.8 * s)
    redx(d, cx - 0.35 * s, cy - 0.05 * s, 0.45 * s, RED, 10)
    figure(d, cx + 0.75 * s, cy + 0.3 * s, 0.55 * s, WHITE)
    arrow_right(d, cx + 0.15 * s, cx + 1.2 * s, cy - 0.75 * s, GOLD, w=7)
    _dot(d, cx - 1.05 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_abolish(d, cx, cy, s):
    # a law struck off the books: sign board crossed out
    sign_board(d, cx - 0.15 * s, cy - 0.05 * s, 0.85 * s)
    redx(d, cx - 0.15 * s, cy - 0.05 * s, 0.6 * s, RED, 12)
    figure(d, cx + 0.9 * s, cy + 0.55 * s, 0.45 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_abominable(d, cx, cy, s):
    # dreadful weather: storm cloud + lightning + rain
    cloud(d, cx - 0.1 * s, cy - 0.55 * s, 0.85 * s, SKY)
    _bolt(d, cx - 0.1 * s, cy + 0.15 * s, 0.55 * s, RED)
    drop(d, cx - 0.7 * s, cy + 0.6 * s, 0.22 * s)
    drop(d, cx + 0.6 * s, cy + 0.65 * s, 0.2 * s, GOLD)
    d.line([(cx - 1.0 * s, cy + 0.95 * s), (cx + 1.0 * s, cy + 0.95 * s)],
           fill=WHITE, width=6)


def _w_abort(d, cx, cy, s):
    # mission cut short: plane stopped by a red X
    plane(d, cx - 0.25 * s, cy - 0.25 * s, 0.85 * s)
    redx(d, cx + 0.75 * s, cy - 0.45 * s, 0.45 * s, RED, 12)
    arrow_down(d, cx - 0.9 * s, cy - 0.85 * s, cy + 0.1 * s, GOLD, w=7)
    road_h(d, cx, cy + 0.75 * s, 0.9 * s)


def _w_abrade(d, cx, cy, s):
    # sand wearing a rock down: rock + wind + flying grains
    d.ellipse([cx - 0.9 * s, cy - 0.35 * s, cx + 0.5 * s, cy + 0.75 * s],
              fill=WHITE)
    d.ellipse([cx - 0.6 * s, cy - 0.1 * s, cx - 0.2 * s, cy + 0.3 * s],
              fill=SKY)
    wind_lines(d, cx - 0.9 * s, cy - 0.55 * s, 0.5 * s, direction=1,
               color=GOLD)
    _dot(d, cx + 0.75 * s, cy - 0.5 * s, 0.08 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.1 * s, 0.07 * s, SKY)
    _dot(d, cx + 0.8 * s, cy + 0.3 * s, 0.06 * s, WHITE)
    d.line([(cx - 1.0 * s, cy + 0.95 * s), (cx + 1.0 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_abrupt(d, cx, cy, s):
    # sudden stop: train halted by a red bar
    train(d, cx - 0.25 * s, cy - 0.1 * s, 0.85 * s)
    d.rectangle([cx + 0.75 * s, cy - 0.85 * s, cx + 0.95 * s, cy + 0.65 * s],
                fill=RED)
    wind_lines(d, cx - 1.1 * s, cy - 0.4 * s, 0.4 * s, direction=-1,
               color=SKY)
    _dot(d, cx + 0.85 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_abscess(d, cx, cy, s):
    # swollen tooth, dentist drains it: tooth + red swelling + drop
    _tooth(d, cx - 0.15 * s, cy - 0.15 * s, 0.85 * s)
    d.ellipse([cx + 0.35 * s, cy - 0.15 * s, cx + 0.75 * s, cy + 0.25 * s],
              fill=RED)
    drop(d, cx + 0.85 * s, cy + 0.55 * s, 0.22 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_absent(d, cx, cy, s):
    # one seat empty: two figures + an empty ring where one should be
    figure(d, cx - 0.75 * s, cy + 0.15 * s, 0.65 * s, WHITE)
    figure(d, cx + 0.15 * s, cy + 0.15 * s, 0.65 * s, WHITE)
    _ring_dot(d, cx + 0.9 * s, cy - 0.15 * s, 0.34 * s, GOLD, 6)
    arrow_right(d, cx + 0.35 * s, cx + 1.2 * s, cy - 0.75 * s, SKY, w=6)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)


def _w_absolve(d, cx, cy, s):
    # cleared of blame: report + check, figure free
    doc(d, cx - 0.35 * s, cy - 0.05 * s, 0.8 * s)
    check(d, cx + 0.7 * s, cy - 0.55 * s, 0.45 * s)
    figure(d, cx + 0.75 * s, cy + 0.55 * s, 0.5 * s, WHITE)
    _smile(d, cx + 0.75 * s, cy + 0.55 * s, 0.5 * s)
    _dot(d, cx - 1.05 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_abstain(d, cx, cy, s):
    # hold back from voting: ballot held back from the box
    box(d, cx + 0.45 * s, cy + 0.35 * s, 0.75 * s)
    envelope(d, cx - 0.55 * s, cy - 0.35 * s, 0.55 * s, GOLD)
    redx(d, cx - 0.55 * s, cy - 0.35 * s, 0.35 * s, RED, 9)
    figure(d, cx - 0.85 * s, cy + 0.6 * s, 0.45 * s, WHITE)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_abuse(d, cx, cy, s):
    # power misused: lightning bolt crossed out
    _bolt(d, cx - 0.3 * s, cy - 0.1 * s, 0.8 * s, GOLD)
    redx(d, cx - 0.3 * s, cy - 0.1 * s, 0.6 * s, RED, 12)
    figure(d, cx + 0.8 * s, cy + 0.4 * s, 0.55 * s, WHITE)
    _frown(d, cx + 0.8 * s, cy + 0.4 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)

# ------------------------------------------------------------------ ad- video
def _w_adopt(d, cx, cy, s):
    # take in a new plan: document + check + figure
    doc(d, cx - 0.35 * s, cy - 0.05 * s, 0.8 * s)
    check(d, cx + 0.7 * s, cy - 0.55 * s, 0.45 * s)
    figure(d, cx + 0.75 * s, cy + 0.55 * s, 0.5 * s, WHITE)
    _smile(d, cx + 0.75 * s, cy + 0.55 * s, 0.5 * s)
    _dot(d, cx - 1.05 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_adjust(d, cx, cy, s):
    # tune it right: clock + gear + two-way arrow
    clock(d, cx - 0.35 * s, cy - 0.15 * s, 0.7 * s)
    gear(d, cx + 0.65 * s, cy + 0.45 * s, 0.5 * s)
    arrow_both(d, cx - 0.9 * s, cx + 0.9 * s, cy - 0.95 * s, GOLD, w=6)
    _dot(d, cx + 0.95 * s, cy - 0.6 * s, 0.08 * s, SKY)


def _w_adapt(d, cx, cy, s):
    # fit the new environment: sprout growing under sun and cloud
    sprout(d, cx - 0.15 * s, cy + 0.35 * s, 0.7 * s)
    sun(d, cx + 0.8 * s, cy - 0.7 * s, 0.35 * s)
    cloud(d, cx - 0.85 * s, cy - 0.7 * s, 0.4 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


# ------------------------------------------------------------------ ad- added
def _w_adaptable(d, cx, cy, s):
    # bends either way: figure + two-way arrows
    figure(d, cx, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx, cy + 0.2 * s, 0.75 * s)
    arrow_left(d, cx + 1.15 * s, cx + 0.25 * s, cy - 0.75 * s, SKY, w=6)
    arrow_right(d, cx - 1.15 * s, cx - 0.25 * s, cy - 0.75 * s, GOLD, w=6)
    check(d, cx + 0.95 * s, cy + 0.7 * s, 0.3 * s)
    sprout(d, cx - 1.0 * s, cy + 0.65 * s, 0.35 * s)


def _w_addict(d, cx, cy, s):
    # drawn in and held: magnet pulling a figure toward work
    magnet(d, cx + 0.55 * s, cy - 0.35 * s, 0.6 * s)
    figure(d, cx - 0.65 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    arrow_right(d, cx - 0.35 * s, cx + 0.15 * s, cy - 0.35 * s, GOLD, w=7)
    doc(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.05 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_address(d, cx, cy, s):
    # where it is sent: envelope + arrow to a house
    envelope(d, cx - 0.55 * s, cy - 0.2 * s, 0.7 * s)
    arrow_right(d, cx + 0.1 * s, cx + 0.55 * s, cy - 0.2 * s, GOLD, w=7)
    house(d, cx + 0.85 * s, cy + 0.15 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.85 * s), (cx + 1.05 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)


def _w_adequate(d, cx, cy, s):
    # enough to balance: level scales + coin
    scale(d, cx - 0.15 * s, cy - 0.05 * s, 0.85 * s)
    coin(d, cx + 0.85 * s, cy + 0.6 * s, 0.3 * s)
    check(d, cx + 0.85 * s, cy - 0.75 * s, 0.32 * s)
    _dot(d, cx - 1.05 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_adhere(d, cx, cy, s):
    # stuck fast: tape strip stuck on a glass pane
    d.rectangle([cx - 0.85 * s, cy - 0.8 * s, cx + 0.85 * s, cy + 0.8 * s],
                outline=SKY, width=8)
    d.rectangle([cx - 0.7 * s, cy - 0.25 * s, cx + 0.7 * s, cy + 0.25 * s],
                fill=GOLD)
    _dot(d, cx - 0.5 * s, cy - 0.55 * s, 0.08 * s, WHITE)
    _dot(d, cx + 0.5 * s, cy + 0.55 * s, 0.08 * s, WHITE)
    check(d, cx + 1.0 * s, cy - 0.85 * s, 0.28 * s)


def _w_adjacent(d, cx, cy, s):
    # right next door: two boxes sharing a wall
    box(d, cx - 0.55 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    box(d, cx + 0.55 * s, cy + 0.1 * s, 0.7 * s, SKY)
    d.line([(cx, cy - 0.6 * s), (cx, cy + 0.8 * s)], fill=GOLD, width=7)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=WHITE, width=6)


def _w_adjoin(d, cx, cy, s):
    # touching at the edge: house and tree meet at one point
    house(d, cx - 0.55 * s, cy + 0.1 * s, 0.65 * s)
    tree(d, cx + 0.6 * s, cy + 0.15 * s, 0.65 * s)
    _dot(d, cx + 0.05 * s, cy + 0.45 * s, 0.11 * s, GOLD)
    sun(d, cx + 0.9 * s, cy - 0.8 * s, 0.28 * s)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=GREEN, width=6)


def _w_adjourn(d, cx, cy, s):
    # moved to another day: calendar + arrow to the next day
    calendar(d, cx - 0.35 * s, cy - 0.05 * s, 0.8 * s)
    arrow_right(d, cx + 0.35 * s, cx + 1.15 * s, cy - 0.5 * s, GOLD, w=7)
    clock(d, cx + 0.95 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_administer(d, cx, cy, s):
    # give medicine: nurse figure + bottle + check
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s)
    bottle(d, cx + 0.6 * s, cy - 0.1 * s, 0.7 * s)
    check(d, cx + 0.95 * s, cy - 0.8 * s, 0.3 * s)
    _plus(d, cx + 0.6 * s, cy + 0.65 * s, 0.3 * s, RED, w=8)


def _w_admire(d, cx, cy, s):
    # look up to it: figure gazing at a trophy
    figure(d, cx - 0.5 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.3 * s, 0.7 * s)
    trophy(d, cx + 0.6 * s, cy - 0.15 * s, 0.65 * s)
    heart(d, cx + 0.95 * s, cy + 0.65 * s, 0.25 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_admit(d, cx, cy, s):
    # own it: figure + speech bubble + check
    figure(d, cx - 0.5 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.3 * s, 0.7 * s)
    _bubble(d, cx + 0.6 * s, cy - 0.55 * s, 0.5 * s)
    check(d, cx + 0.6 * s, cy - 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_admonish(d, cx, cy, s):
    # warn firmly: figure + bubble with a red X
    figure(d, cx - 0.5 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.5 * s, cy + 0.3 * s, 0.7 * s)
    _bubble(d, cx + 0.6 * s, cy - 0.55 * s, 0.5 * s, GOLD)
    redx(d, cx + 0.6 * s, cy - 0.55 * s, 0.28 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_adore(d, cx, cy, s):
    # love it dearly: small figure + puppy + hearts
    dog(d, cx + 0.45 * s, cy + 0.25 * s, 0.7 * s)
    figure(d, cx - 0.65 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.65 * s, cy + 0.3 * s, 0.6 * s)
    heart(d, cx + 0.45 * s, cy - 0.65 * s, 0.35 * s, RED)
    heart(d, cx - 0.95 * s, cy - 0.6 * s, 0.22 * s, GOLD)


def _w_adorn(d, cx, cy, s):
    # dress it up: flowers on a table
    d.line([(cx - 1.05 * s, cy + 0.55 * s), (cx + 1.05 * s, cy + 0.55 * s)],
           fill=WHITE, width=8)
    d.line([(cx - 0.8 * s, cy + 0.55 * s), (cx - 0.8 * s, cy + 0.95 * s)],
           fill=WHITE, width=7)
    d.line([(cx + 0.8 * s, cy + 0.55 * s), (cx + 0.8 * s, cy + 0.95 * s)],
           fill=WHITE, width=7)
    _flower(d, cx - 0.45 * s, cy - 0.25 * s, 0.55 * s, RED)
    _flower(d, cx + 0.45 * s, cy - 0.25 * s, 0.55 * s, SKY)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_advice(d, cx, cy, s):
    # show the way: figure + bubble + light bulb
    figure(d, cx - 0.5 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.3 * s, 0.7 * s)
    _bubble(d, cx + 0.55 * s, cy - 0.6 * s, 0.5 * s)
    bulb(d, cx + 0.55 * s, cy - 0.6 * s, 0.35 * s)
    arrow_right(d, cx - 0.1 * s, cx + 0.4 * s, cy + 0.75 * s, GOLD, w=6)


def _w_announce(d, cx, cy, s):
    # tell everyone: figure with a megaphone, sound waves out
    figure(d, cx - 0.55 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.3 * s, 0.7 * s)
    megaphone(d, cx + 0.45 * s, cy - 0.15 * s, 0.6 * s)
    waves(d, cx + 1.0 * s, cy - 0.35 * s, 0.35 * s, GOLD, n=2, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_appoint(d, cx, cy, s):
    # name the captain: figure + flag + check
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.75 * s)
    flag(d, cx + 0.65 * s, cy - 0.35 * s, 0.6 * s, GOLD)
    check(d, cx + 0.9 * s, cy + 0.6 * s, 0.32 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_approve(d, cx, cy, s):
    # say yes to the plan: document + big green check
    doc(d, cx - 0.25 * s, cy - 0.05 * s, 0.85 * s)
    check(d, cx + 0.75 * s, cy - 0.5 * s, 0.5 * s)
    figure(d, cx + 0.8 * s, cy + 0.6 * s, 0.45 * s, SKY)
    _smile(d, cx + 0.8 * s, cy + 0.6 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_arrive(d, cx, cy, s):
    # reach the shore / station: train + clock + check
    train(d, cx - 0.25 * s, cy - 0.15 * s, 0.85 * s)
    clock(d, cx + 0.85 * s, cy - 0.7 * s, 0.35 * s)
    check(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s)
    road_h(d, cx, cy + 0.8 * s, 0.9 * s)


def _w_attract(d, cx, cy, s):
    # pull it in: magnet drawing a coin toward it
    magnet(d, cx - 0.45 * s, cy - 0.25 * s, 0.7 * s)
    coin(d, cx + 0.75 * s, cy + 0.3 * s, 0.4 * s)
    arrow_left(d, cx + 1.1 * s, cx + 0.25 * s, cy + 0.3 * s, GOLD, w=7)
    _dot(d, cx + 0.85 * s, cy - 0.75 * s, 0.08 * s, SKY)
    _dot(d, cx - 0.95 * s, cy + 0.75 * s, 0.08 * s, WHITE)

# ------------------------------------------------------------------ bene- video
def _w_benefit(d, cx, cy, s):
    # gain: coin growing upward like a sprout
    coin(d, cx - 0.25 * s, cy - 0.2 * s, 0.7 * s)
    arrow_up(d, cx + 0.75 * s, cy + 0.5 * s, cy - 0.7 * s, GOLD, w=8)
    sprout(d, cx - 0.85 * s, cy + 0.65 * s, 0.4 * s)
    coin(d, cx + 0.55 * s, cy + 0.75 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_beneficial(d, cx, cy, s):
    # good for health: figure + heart + check
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.75 * s)
    _arms_up(d, cx - 0.3 * s, cy + 0.25 * s, 0.75 * s)
    heart(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s, RED)
    check(d, cx + 0.9 * s, cy + 0.55 * s, 0.32 * s)
    sun(d, cx - 1.0 * s, cy - 0.75 * s, 0.28 * s)


# ------------------------------------------------------------------ bene- added
def _w_benediction(d, cx, cy, s):
    # good words spoken: speech bubble + heart + sun rays
    _bubble(d, cx - 0.15 * s, cy - 0.35 * s, 0.7 * s)
    heart(d, cx - 0.15 * s, cy - 0.35 * s, 0.4 * s, RED)
    sun(d, cx + 0.9 * s, cy - 0.75 * s, 0.3 * s)
    figure(d, cx - 0.15 * s, cy + 0.6 * s, 0.5 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.6 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_benefactor(d, cx, cy, s):
    # a generous giver: figure handing a coin with a heart
    figure(d, cx - 0.5 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.2 * s, 0.75 * s)
    coin(d, cx + 0.55 * s, cy - 0.35 * s, 0.45 * s)
    heart(d, cx + 0.9 * s, cy + 0.55 * s, 0.3 * s, RED)
    arrow_right(d, cx - 0.05 * s, cx + 0.35 * s, cy - 0.35 * s, GOLD, w=6)


def _w_benefice(d, cx, cy, s):
    # a church living: house (church) + coin
    house(d, cx - 0.3 * s, cy + 0.05 * s, 0.8 * s)
    coin(d, cx + 0.8 * s, cy - 0.6 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.0 * s, cy + 0.9 * s), (cx + 1.0 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)


def _w_beneficent(d, cx, cy, s):
    # doing good (the act): one figure giving a coin to another
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.2 * s, 0.7 * s)
    figure(d, cx + 0.6 * s, cy + 0.35 * s, 0.6 * s, SKY)
    _smile(d, cx + 0.6 * s, cy + 0.35 * s, 0.6 * s)
    coin(d, cx + 0.05 * s, cy - 0.5 * s, 0.35 * s)
    heart(d, cx + 0.05 * s, cy - 0.95 * s, 0.22 * s, GOLD)


def _w_beneficiary(d, cx, cy, s):
    # the one who receives the good: coin flowing to a figure
    coin(d, cx - 0.65 * s, cy - 0.45 * s, 0.5 * s)
    arrow_right(d, cx - 0.2 * s, cx + 0.3 * s, cy - 0.45 * s, GOLD, w=7)
    figure(d, cx + 0.6 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx + 0.6 * s, cy + 0.25 * s, 0.7 * s)
    check(d, cx + 0.95 * s, cy - 0.85 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy + 0.7 * s, 0.09 * s, SKY)


def _w_benevolence(d, cx, cy, s):
    # goodwill itself: a big heart with a figure beneath
    heart(d, cx, cy - 0.35 * s, 0.75 * s, RED)
    figure(d, cx, cy + 0.55 * s, 0.55 * s, WHITE)
    _smile(d, cx, cy + 0.55 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_benevolent(d, cx, cy, s):
    # kind-hearted: smiling figure with a heart and sun
    figure(d, cx - 0.2 * s, cy + 0.25 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.25 * s, 0.8 * s)
    heart(d, cx + 0.8 * s, cy - 0.55 * s, 0.35 * s, RED)
    sun(d, cx - 1.0 * s, cy - 0.75 * s, 0.28 * s)
    sprout(d, cx + 0.85 * s, cy + 0.65 * s, 0.35 * s)


def _w_benign(d, cx, cy, s):
    # gentle by nature: figure with a sprout under a soft sun
    figure(d, cx - 0.15 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.25 * s, 0.75 * s)
    sprout(d, cx + 0.75 * s, cy + 0.5 * s, 0.45 * s)
    sun(d, cx + 0.85 * s, cy - 0.75 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ contra- video
def _w_contrast(d, cx, cy, s):
    # opposites side by side: sun against moon
    sun(d, cx - 0.55 * s, cy - 0.15 * s, 0.5 * s)
    moon(d, cx + 0.55 * s, cy - 0.15 * s, 0.5 * s)
    arrow_both(d, cx - 1.0 * s, cx + 1.0 * s, cy + 0.75 * s, GOLD, w=7)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, WHITE)


def _w_contrary(d, cx, cy, s):
    # the opposite way: two arrows pulling apart
    arrow_left(d, cx + 1.1 * s, cx + 0.1 * s, cy - 0.35 * s, SKY, w=8)
    arrow_right(d, cx - 1.1 * s, cx - 0.1 * s, cy + 0.35 * s, GOLD, w=8)
    _dot(d, cx, cy - 0.85 * s, 0.1 * s, RED)
    _dot(d, cx, cy + 0.85 * s, 0.1 * s, WHITE)


def _w_controversial(d, cx, cy, s):
    # sparks debate: two figures arguing, bubble against bubble
    figure(d, cx - 0.6 * s, cy + 0.35 * s, 0.65 * s, WHITE)
    _frown(d, cx - 0.6 * s, cy + 0.35 * s, 0.65 * s)
    figure(d, cx + 0.6 * s, cy + 0.35 * s, 0.65 * s, SKY)
    _frown(d, cx + 0.6 * s, cy + 0.35 * s, 0.65 * s)
    _bubble(d, cx - 0.6 * s, cy - 0.65 * s, 0.4 * s)
    _bubble(d, cx + 0.6 * s, cy - 0.65 * s, 0.4 * s, GOLD)
    _bolt(d, cx, cy - 0.15 * s, 0.35 * s, RED)


# ------------------------------------------------------------------ contra- added
def _w_contraband(d, cx, cy, s):
    # forbidden goods seized: locked box crossed out
    box(d, cx - 0.15 * s, cy - 0.05 * s, 0.8 * s)
    lock(d, cx - 0.15 * s, cy - 0.05 * s, 0.45 * s)
    redx(d, cx + 0.8 * s, cy - 0.65 * s, 0.35 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_contrabass(d, cx, cy, s):
    # the biggest low string: tall bass body + neck + note
    d.ellipse([cx - 0.55 * s, cy - 0.05 * s, cx + 0.45 * s, cy + 0.95 * s],
              fill=ORANGE)
    d.ellipse([cx - 0.3 * s, cy + 0.2 * s, cx + 0.2 * s, cy + 0.7 * s],
              fill=NAVY)
    d.line([(cx - 0.05 * s, cy - 0.05 * s), (cx - 0.05 * s, cy - 0.95 * s)],
           fill=WHITE, width=9)
    d.line([(cx - 0.3 * s, cy - 0.95 * s), (cx + 0.2 * s, cy - 0.95 * s)],
           fill=WHITE, width=7)
    music_note(d, cx + 0.85 * s, cy - 0.6 * s, 0.45 * s)
    arrow_down(d, cx + 0.85 * s, cy - 0.1 * s, cy + 0.6 * s, GOLD, w=6)


def _w_contraception(d, cx, cy, s):
    # symbolic: a shield standing against conception (drop crossed)
    shield(d, cx - 0.2 * s, cy - 0.1 * s, 0.85 * s)
    drop(d, cx + 0.8 * s, cy + 0.55 * s, 0.3 * s, SKY)
    redx(d, cx + 0.8 * s, cy + 0.55 * s, 0.28 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_contraceptive(d, cx, cy, s):
    # symbolic: medicine box + shield
    box(d, cx - 0.35 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    _plus(d, cx - 0.35 * s, cy + 0.1 * s, 0.4 * s, RED, w=10)
    shield(d, cx + 0.7 * s, cy - 0.35 * s, 0.5 * s, SKY)
    check(d, cx + 0.9 * s, cy + 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_contradict(d, cx, cy, s):
    # say the opposite: two bubbles, arrows pointing away from each
    _bubble(d, cx - 0.55 * s, cy - 0.45 * s, 0.55 * s)
    _bubble(d, cx + 0.55 * s, cy - 0.45 * s, 0.55 * s, GOLD)
    arrow_left(d, cx - 0.1 * s, cx - 0.9 * s, cy + 0.35 * s, SKY, w=7)
    arrow_right(d, cx + 0.1 * s, cx + 0.9 * s, cy + 0.35 * s, GOLD, w=7)
    redx(d, cx, cy + 0.75 * s, 0.28 * s, RED, 9)


def _w_contradiction(d, cx, cy, s):
    # the opposite said, on paper: document + opposing arrows + X
    doc(d, cx - 0.15 * s, cy - 0.05 * s, 0.8 * s)
    arrow_left(d, cx + 0.55 * s, cx - 0.15 * s, cy - 0.55 * s, SKY, w=6)
    arrow_right(d, cx - 0.55 * s, cx + 0.15 * s, cy + 0.45 * s, GOLD, w=6)
    redx(d, cx + 0.85 * s, cy + 0.6 * s, 0.3 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_contradictory(d, cx, cy, s):
    # two reports that clash: two documents + red X between
    doc(d, cx - 0.55 * s, cy - 0.15 * s, 0.55 * s)
    doc(d, cx + 0.55 * s, cy + 0.1 * s, 0.55 * s, SKY)
    redx(d, cx, cy + 0.65 * s, 0.3 * s, RED, 10)
    arrow_left(d, cx + 0.5 * s, cx - 0.2 * s, cy - 0.8 * s, GOLD, w=6)
    arrow_right(d, cx - 0.5 * s, cx + 0.2 * s, cy + 0.85 * s, SKY, w=6)


def _w_contraindicate(d, cx, cy, s):
    # forbidden medicine: bottle crossed out, small figure kept away
    bottle(d, cx - 0.35 * s, cy - 0.1 * s, 0.8 * s)
    redx(d, cx - 0.35 * s, cy - 0.1 * s, 0.55 * s, RED, 12)
    figure(d, cx + 0.75 * s, cy + 0.4 * s, 0.5 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_contralto(d, cx, cy, s):
    # a low woman's voice: singer + note + low arrow
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.75 * s)
    music_note(d, cx + 0.65 * s, cy - 0.45 * s, 0.55 * s)
    arrow_down(d, cx + 0.95 * s, cy + 0.05 * s, cy + 0.75 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_contravene(d, cx, cy, s):
    # go against the law: figure stepping past a crossed sign
    sign_board(d, cx - 0.4 * s, cy - 0.2 * s, 0.7 * s)
    redx(d, cx - 0.4 * s, cy - 0.2 * s, 0.45 * s, RED, 11)
    figure(d, cx + 0.65 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    arrow_right(d, cx + 0.15 * s, cx + 1.15 * s, cy + 0.7 * s, GOLD, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_contravention(d, cx, cy, s):
    # the breaking itself, on record: sign + document + X
    sign_board(d, cx - 0.35 * s, cy - 0.35 * s, 0.65 * s)
    redx(d, cx - 0.35 * s, cy - 0.35 * s, 0.4 * s, RED, 10)
    doc(d, cx + 0.6 * s, cy + 0.45 * s, 0.5 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_pre2plus_ab(d, cx, cy, s):
    """ab- thumbnail: away from — one figure leaving the pair."""
    figure(d, cx - 0.6 * s, cy + 0.15 * s, 0.65 * s, WHITE)
    figure(d, cx - 0.05 * s, cy + 0.15 * s, 0.65 * s, WHITE)
    figure(d, cx + 0.85 * s, cy - 0.1 * s, 0.65 * s, RED)
    arrow_right(d, cx + 0.3 * s, cx + 1.25 * s, cy - 0.75 * s, GOLD, w=8)


def _p_prefix_pre2plus_ad(d, cx, cy, s):
    """ad- thumbnail: toward — a figure moving to a flag."""
    figure(d, cx - 0.55 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.25 * s, 0.7 * s)
    arrow_right(d, cx - 0.1 * s, cx + 0.45 * s, cy - 0.35 * s, GOLD, w=8)
    flag(d, cx + 0.75 * s, cy - 0.25 * s, 0.6 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _p_prefix_pre2plus_bene(d, cx, cy, s):
    """bene- thumbnail: good — a heart held up under the sun."""
    heart(d, cx, cy - 0.3 * s, 0.8 * s, RED)
    figure(d, cx, cy + 0.55 * s, 0.5 * s, WHITE)
    _smile(d, cx, cy + 0.55 * s, 0.5 * s)
    sun(d, cx + 0.95 * s, cy - 0.85 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _p_prefix_pre2plus_contra(d, cx, cy, s):
    """contra- thumbnail: opposite — two arrows pulling apart."""
    arrow_left(d, cx + 1.15 * s, cx + 0.1 * s, cy - 0.35 * s, SKY, w=9)
    arrow_right(d, cx - 1.15 * s, cx - 0.1 * s, cy + 0.35 * s, GOLD, w=9)
    _dot(d, cx, cy - 0.9 * s, 0.1 * s, RED)
    _dot(d, cx, cy + 0.9 * s, 0.1 * s, WHITE)


# ------------------------------------------------------------------ registry
PICTOS = {
    'abnormal': _w_abnormal, 'absorb': _w_absorb,
    'abstract': _w_abstract, 'abduct': _w_abduct,
    'abductee': _w_abductee, 'aberrant': _w_aberrant,
    'abhor': _w_abhor, 'abject': _w_abject,
    'abnegate': _w_abnegate, 'abolish': _w_abolish,
    'abominable': _w_abominable, 'abort': _w_abort,
    'abrade': _w_abrade, 'abrupt': _w_abrupt,
    'abscess': _w_abscess, 'absent': _w_absent,
    'absolve': _w_absolve, 'abstain': _w_abstain,
    'abuse': _w_abuse,
    'adopt': _w_adopt, 'adjust': _w_adjust,
    'adapt': _w_adapt, 'adaptable': _w_adaptable,
    'addict': _w_addict, 'address': _w_address,
    'adequate': _w_adequate, 'adhere': _w_adhere,
    'adjacent': _w_adjacent, 'adjoin': _w_adjoin,
    'adjourn': _w_adjourn, 'administer': _w_administer,
    'admire': _w_admire, 'admit': _w_admit,
    'admonish': _w_admonish, 'adore': _w_adore,
    'adorn': _w_adorn, 'advice': _w_advice,
    'announce': _w_announce, 'appoint': _w_appoint,
    'approve': _w_approve, 'arrive': _w_arrive,
    'attract': _w_attract,
    'benefit': _w_benefit, 'beneficial': _w_beneficial,
    'benediction': _w_benediction, 'benefactor': _w_benefactor,
    'benefice': _w_benefice, 'beneficent': _w_beneficent,
    'beneficiary': _w_beneficiary, 'benevolence': _w_benevolence,
    'benevolent': _w_benevolent, 'benign': _w_benign,
    'contrast': _w_contrast, 'contrary': _w_contrary,
    'controversial': _w_controversial, 'contraband': _w_contraband,
    'contrabass': _w_contrabass, 'contraception': _w_contraception,
    'contraceptive': _w_contraceptive, 'contradict': _w_contradict,
    'contradiction': _w_contradiction,
    'contradictory': _w_contradictory,
    'contraindicate': _w_contraindicate, 'contralto': _w_contralto,
    'contravene': _w_contravene, 'contravention': _w_contravention,
    'prefix-pre2plus-ab': _p_prefix_pre2plus_ab,
    'prefix-pre2plus-ad': _p_prefix_pre2plus_ad,
    'prefix-pre2plus-bene': _p_prefix_pre2plus_bene,
    'prefix-pre2plus-contra': _p_prefix_pre2plus_contra,
}
