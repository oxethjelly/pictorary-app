#!/usr/bin/env python3
"""Pictograms for Pictorary v1.7.0 — Batch 3 (Run 2) prefixes
hypo-, infra-, intro-, iso- (Group C: 38 words + 4 thumbnails).

Style: same flat pictogram style as picto_v15_ive_ity_al (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only. No star shapes
(user decision 2026-12-23: "no stars") — V.star is NOT imported.

Meanings follow tools/batch3-run2-clean.json with
tools/batch3-run2-decisions.md applied:
- hypo- = "under / below / deficient" (hypothermia / hypoglycemia /
  hypotension video; hypoxia parts fixed to hyp- + oxia; hypothetical
  how is null; hypothyroid / hypoxia / hypoactive are specialist
  terms, drawn as symbolic core images).
- infra- = "below / under" (infrastructure / infrared video;
  infraspecific / infrahuman are specialist terms, drawn symbolically).
- intro- = "into / within" (introduce / introduction / introvert
  video; introjection how is null; introit is a church term).
- iso- = "equal / same" (isosceles / isotope video; isolate DROPPED
  — not an iso- word, see decisions file; added iso- words are
  science terms, drawn from their transparent decompositions).

Abstract words (note "抽象的で絵にしにくい" / "専門用語・絵にしにくい")
are drawn as a symbolic core image, not a literal scene:
hypothesis (idea + paper), hypothetical (idea ringed as imagined),
hypoactive (low battery), infraspecific (two sprouts in one ring),
infrahuman (lower step), introversion (concentric inward rings),
introspection (eye over heart in a ring), introspective (eye + heart),
isomorphism (two identical shapes, double arrow), isomer (same parts,
different arrangement), isochromatic (three identical colour swatches).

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


def _plus(d, cx, cy, s, color=GOLD, w=10):
    d.line([(cx - 0.5 * s, cy), (cx + 0.5 * s, cy)], fill=color, width=w)
    d.line([(cx, cy - 0.5 * s), (cx, cy + 0.5 * s)], fill=color, width=w)


def _thermo(d, cx, cy, s, frac, color=SKY):
    """Thermometer, filled to frac (0..1) from the bottom."""
    d.rounded_rectangle([cx - 0.18 * s, cy - 0.9 * s,
                         cx + 0.18 * s, cy + 0.55 * s],
                        radius=int(0.18 * s), outline=WHITE, width=6)
    d.ellipse([cx - 0.38 * s, cy + 0.35 * s, cx + 0.38 * s, cy + 1.0 * s],
              fill=color)
    top = cy + 0.55 * s - frac * 1.35 * s
    d.rectangle([cx - 0.12 * s, top, cx + 0.12 * s, cy + 0.55 * s],
                fill=color)


def _battery(d, cx, cy, s, frac, color=GOLD):
    """Battery outline, filled to frac from the left."""
    d.rounded_rectangle([cx - 0.9 * s, cy - 0.55 * s,
                         cx + 0.7 * s, cy + 0.55 * s],
                        radius=int(0.12 * s), outline=WHITE, width=6)
    d.rectangle([cx + 0.7 * s, cy - 0.25 * s, cx + 0.95 * s, cy + 0.25 * s],
                fill=WHITE)
    w = 1.4 * s * frac
    if w > 0.05 * s:
        d.rectangle([cx - 0.78 * s, cy - 0.43 * s,
                     cx - 0.78 * s + w, cy + 0.43 * s], fill=color)


def _mountain(d, cx, cy, s, color=WHITE):
    d.polygon([(cx - 1.1 * s, cy + 0.9 * s), (cx, cy - 0.9 * s),
               (cx + 1.1 * s, cy + 0.9 * s)], outline=color, width=7)
    d.polygon([(cx - 0.38 * s, cy - 0.28 * s), (cx, cy - 0.9 * s),
               (cx + 0.38 * s, cy - 0.28 * s)], fill=SKY)


def _cup_fill(d, cx, cy, s, frac, color=SKY):
    """Cup (trapezoid) with liquid filled to frac from the bottom."""
    d.polygon([(cx - 0.7 * s, cy - 0.5 * s), (cx + 0.7 * s, cy - 0.5 * s),
               (cx + 0.5 * s, cy + 0.8 * s), (cx - 0.5 * s, cy + 0.8 * s)],
              outline=WHITE, width=6)
    top = cy + 0.8 * s - frac * 1.1 * s
    d.polygon([(cx - 0.58 * s, top), (cx + 0.58 * s, top),
               (cx + 0.48 * s, cy + 0.68 * s),
               (cx - 0.48 * s, cy + 0.68 * s)], fill=color)


def _door(d, cx, cy, s, color=WHITE):
    d.rectangle([cx - 0.55 * s, cy - 0.95 * s, cx + 0.55 * s, cy + 0.95 * s],
                outline=color, width=7)
    d.ellipse([cx + 0.28 * s, cy - 0.08 * s, cx + 0.42 * s, cy + 0.08 * s],
              fill=GOLD)


def _speaker(d, cx, cy, s, color=WHITE):
    d.rectangle([cx - 0.7 * s, cy - 0.5 * s, cx - 0.1 * s, cy + 0.5 * s],
                fill=color)
    d.polygon([(cx - 0.1 * s, cy - 0.5 * s), (cx + 0.5 * s, cy - 0.95 * s),
               (cx + 0.5 * s, cy + 0.95 * s), (cx - 0.1 * s, cy + 0.5 * s)],
              fill=color)
    d.ellipse([cx + 0.05 * s, cy - 0.28 * s, cx + 0.45 * s, cy + 0.28 * s],
              fill=NAVY)


def _flower(d, cx, cy, s, color=GOLD):
    for k in range(5):
        a = k * 2 * math.pi / 5 - math.pi / 2
        d.ellipse([cx + 0.42 * s * math.cos(a) - 0.22 * s,
                   cy + 0.42 * s * math.sin(a) - 0.22 * s,
                   cx + 0.42 * s * math.cos(a) + 0.22 * s,
                   cy + 0.42 * s * math.sin(a) + 0.22 * s], fill=color)
    d.ellipse([cx - 0.18 * s, cy - 0.18 * s, cx + 0.18 * s, cy + 0.18 * s],
              fill=ORANGE)


def _gauge(d, cx, cy, s, needle_deg):
    """Round pressure gauge; needle angle in degrees (0=east, -90=north)."""
    ring(d, cx, cy, s, WHITE, 8)
    a = math.radians(needle_deg)
    d.line([(cx, cy), (cx + 0.72 * s * math.cos(a),
                       cy + 0.72 * s * math.sin(a))], fill=RED, width=8)
    d.ellipse([cx - 0.12 * s, cy - 0.12 * s, cx + 0.12 * s, cy + 0.12 * s],
              fill=GOLD)


# ------------------------------------------------------------------ hypo- video
def _w_hypothermia(d, cx, cy, s):
    """Low body temperature: shivering figure, snow, low thermometer (35)."""
    figure(d, cx - 0.5 * s, cy + 0.1 * s, 0.75 * s, WHITE)
    _frown(d, cx - 0.5 * s, cy + 0.1 * s, 0.75 * s)
    snow(d, cx - 1.05 * s, cy - 0.7 * s, 0.28 * s)
    snow(d, cx + 0.15 * s, cy - 0.85 * s, 0.22 * s, SKY)
    _thermo(d, cx + 0.85 * s, cy + 0.05 * s, 0.7 * s, 0.25)
    txt(d, cx + 0.85 * s, cy - 0.85 * s, '35', 40, SKY)


def _w_hypoglycemia(d, cx, cy, s):
    """Low blood sugar: red blood drop falling, low value (70)."""
    drop(d, cx - 0.35 * s, cy - 0.15 * s, 0.85 * s, RED)
    down_a(d, cx + 0.75 * s, cy - 0.1 * s, 0.45 * s)
    txt(d, cx - 0.35 * s, cy + 0.95 * s, '70', 44, GOLD)


def _w_hypotension(d, cx, cy, s):
    """Low blood pressure: gauge needle pointing low (90)."""
    _gauge(d, cx, cy - 0.15 * s, 0.85 * s, 150)
    txt(d, cx, cy + 0.95 * s, '90', 44, GOLD)


# ------------------------------------------------------------------ hypo- added
def _w_hypodermic(d, cx, cy, s):
    """Under the skin: needle passing below the skin surface line."""
    d.rectangle([cx - 1.25 * s, cy - 0.25 * s, cx + 1.25 * s, cy + 0.05 * s],
                fill=CREAM)
    d.rectangle([cx - 1.25 * s, cy + 0.05 * s, cx + 1.25 * s, cy + 0.95 * s],
                fill=SKY)
    d.line([(cx + 0.95 * s, cy - 0.95 * s), (cx - 0.15 * s, cy + 0.45 * s)],
           fill=GOLD, width=9)
    d.polygon([(cx - 0.15 * s, cy + 0.45 * s), (cx + 0.05 * s, cy + 0.3 * s),
               (cx + 0.12 * s, cy + 0.62 * s)], fill=GOLD)


def _w_hypoallergenic(d, cx, cy, s):
    """Low-allergy: detergent bottle, check, flower crossed out."""
    bottle(d, cx - 0.6 * s, cy + 0.05 * s, 0.8 * s, SKY)
    check(d, cx + 0.35 * s, cy + 0.65 * s, 0.4 * s)
    _flower(d, cx + 0.75 * s, cy - 0.6 * s, 0.4 * s)
    redx(d, cx + 0.75 * s, cy - 0.6 * s, 0.45 * s)


def _w_hypothesis(d, cx, cy, s):
    """Hypothesis: a person with an idea (bulb) to test on paper."""
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.2 * s, 0.7 * s)
    bulb(d, cx + 0.55 * s, cy - 0.55 * s, 0.55 * s)
    doc(d, cx + 0.55 * s, cy + 0.55 * s, 0.5 * s)


def _w_hypothetical(d, cx, cy, s):
    """Hypothetical: an imagined idea — bulb ringed as 'in the mind'."""
    figure(d, cx - 0.55 * s, cy + 0.25 * s, 0.7 * s, SKY)
    bulb(d, cx + 0.6 * s, cy - 0.5 * s, 0.5 * s)
    ring(d, cx + 0.6 * s, cy - 0.5 * s, 0.85 * s, GOLD, 6)
    doc(d, cx + 0.6 * s, cy + 0.6 * s, 0.45 * s)


def _w_hypoxia(d, cx, cy, s):
    """Low oxygen at altitude: climber on a mountain, thin air, down."""
    _mountain(d, cx - 0.25 * s, cy + 0.15 * s, 1.0 * s)
    figure(d, cx + 0.7 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    d.ellipse([cx - 0.9 * s, cy - 0.75 * s, cx - 0.66 * s, cy - 0.51 * s],
              outline=SKY, width=5)
    d.ellipse([cx - 0.45 * s, cy - 0.95 * s, cx - 0.25 * s, cy - 0.75 * s],
              outline=SKY, width=5)
    down_a(d, cx + 1.05 * s, cy - 0.55 * s, 0.3 * s)


def _w_hypothyroid(d, cx, cy, s):
    """Underactive thyroid: butterfly-shaped gland at the throat, down."""
    figure(d, cx - 0.3 * s, cy + 0.1 * s, 0.85 * s, WHITE)
    d.ellipse([cx - 0.52 * s, cy - 0.28 * s, cx - 0.3 * s, cy - 0.08 * s],
              fill=GOLD)
    d.ellipse([cx - 0.3 * s, cy - 0.28 * s, cx - 0.08 * s, cy - 0.08 * s],
              fill=GOLD)
    down_a(d, cx + 0.85 * s, cy + 0.1 * s, 0.45 * s)


def _w_hypocenter(d, cx, cy, s):
    """Hypocenter: the quake's centre deep underground, rings spreading."""
    buildings(d, cx - 0.55 * s, cy - 0.55 * s, 0.55 * s)
    d.line([(cx - 1.3 * s, cy + 0.1 * s), (cx + 1.3 * s, cy + 0.1 * s)],
           fill=GOLD, width=8)
    d.ellipse([cx - 0.14 * s, cy + 0.5 * s, cx + 0.14 * s, cy + 0.78 * s],
              fill=RED)
    d.ellipse([cx - 0.45 * s, cy + 0.19 * s, cx + 0.45 * s, cy + 1.09 * s],
              outline=RED, width=6)
    d.ellipse([cx - 0.8 * s, cy - 0.16 * s, cx + 0.8 * s, cy + 1.44 * s],
              outline=SKY, width=5)


def _w_hypoactive(d, cx, cy, s):
    """Low activity: a person with a nearly empty battery, arrow down."""
    figure(d, cx - 0.55 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    _battery(d, cx + 0.7 * s, cy - 0.35 * s, 0.55 * s, 0.2)
    down_a(d, cx + 0.7 * s, cy + 0.55 * s, 0.35 * s)


# ------------------------------------------------------------------ infra- video
def _w_infrastructure(d, cx, cy, s):
    """Infrastructure: buildings above, road and bridge below them."""
    buildings(d, cx - 0.35 * s, cy - 0.55 * s, 0.7 * s)
    road_h(d, cx - 0.45 * s, cy + 0.35 * s, 0.75 * s)
    bridge(d, cx + 0.75 * s, cy + 0.45 * s, 0.5 * s)


def _w_infrared(d, cx, cy, s):
    """Infrared: below red in the spectrum — red waves under the bar."""
    d.rectangle([cx - 1.2 * s, cy - 0.55 * s, cx - 0.4 * s, cy - 0.15 * s],
                fill=SKY)
    d.rectangle([cx - 0.4 * s, cy - 0.55 * s, cx + 0.4 * s, cy - 0.15 * s],
                fill=GOLD)
    d.rectangle([cx + 0.4 * s, cy - 0.55 * s, cx + 1.2 * s, cy - 0.15 * s],
                fill=RED)
    arrow_down(d, cx + 0.8 * s, cy - 0.05 * s, cy + 0.35 * s, RED, 8)
    waves(d, cx - 0.3 * s, cy + 0.65 * s, 0.8 * s, RED)


# ------------------------------------------------------------------ infra- added
def _w_infrasonic(d, cx, cy, s):
    """Infrasonic: sound too low to hear — speaker, long low waves."""
    _speaker(d, cx - 0.65 * s, cy - 0.05 * s, 0.6 * s)
    d.arc([cx - 0.1 * s, cy - 0.85 * s, cx + 1.1 * s, cy + 0.85 * s],
          -55, 55, fill=SKY, width=6)
    d.arc([cx + 0.35 * s, cy - 1.1 * s, cx + 1.55 * s, cy + 1.1 * s],
          -55, 55, fill=SKY, width=6)
    down_a(d, cx + 0.1 * s, cy + 0.75 * s, 0.25 * s)


def _w_infrasound(d, cx, cy, s):
    """Infrasound: sound waves below the hearing threshold line."""
    figure(d, cx - 0.85 * s, cy - 0.55 * s, 0.5 * s, WHITE)
    d.line([(cx - 1.25 * s, cy - 0.1 * s), (cx + 1.25 * s, cy - 0.1 * s)],
           fill=GOLD, width=7)
    waves(d, cx + 0.15 * s, cy + 0.55 * s, 0.8 * s, SKY)


def _w_infrastructural(d, cx, cy, s):
    """Infrastructural (adj.): bridge + gear + road — of infrastructure."""
    bridge(d, cx - 0.35 * s, cy - 0.15 * s, 0.75 * s)
    gear(d, cx + 0.75 * s, cy - 0.55 * s, 0.5 * s)
    road_h(d, cx - 0.35 * s, cy + 0.75 * s, 0.7 * s)


def _w_infraspecific(d, cx, cy, s):
    """Infraspecific: two plants of one species, ringed as one group."""
    sprout(d, cx - 0.45 * s, cy + 0.15 * s, 0.7 * s)
    sprout(d, cx + 0.45 * s, cy + 0.15 * s, 0.7 * s)
    d.ellipse([cx - 1.05 * s, cy - 0.95 * s, cx + 1.05 * s, cy + 0.95 * s],
              outline=GOLD, width=6)


def _w_infrahuman(d, cx, cy, s):
    """Infrahuman: a lower step of humans — one figure below the other."""
    stairs_up(d, cx - 1.15 * s, cy + 0.85 * s, 0.7 * s, 0.7 * s)
    figure(d, cx + 0.55 * s, cy - 0.45 * s, 0.7 * s, WHITE)
    figure(d, cx - 0.55 * s, cy + 0.45 * s, 0.55 * s, SKY)


# ------------------------------------------------------------------ intro- video
def _w_introduce(d, cx, cy, s):
    """Introduce: leading a person into the circle (the group)."""
    figure(d, cx - 0.75 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    arrow_right(d, cx - 0.2 * s, cx + 0.35 * s, cy - 0.2 * s, GOLD, 8)
    figure(d, cx + 0.8 * s, cy + 0.1 * s, 0.6 * s, SKY)
    ring(d, cx + 0.8 * s, cy + 0.1 * s, 0.85 * s, GOLD, 6)


def _w_introduction(d, cx, cy, s):
    """Introduction: the first page (1) of the book, arrow leading in."""
    book(d, cx + 0.1 * s, cy + 0.15 * s, 0.9 * s)
    txt(d, cx - 0.25 * s, cy - 0.05 * s, '1', 44, GOLD)
    arrow_right(d, cx - 1.35 * s, cx - 0.85 * s, cy - 0.4 * s, GOLD, 8)


def _w_introvert(d, cx, cy, s):
    """Introvert: a person turned inward, ringed, arrow pointing in."""
    figure(d, cx, cy + 0.1 * s, 0.85 * s, WHITE)
    ring(d, cx, cy + 0.1 * s, 1.05 * s, GOLD, 6)
    arrow_left(d, cx + 1.35 * s, cx + 0.95 * s, cy - 0.55 * s, SKY, 7)


# ------------------------------------------------------------------ intro- added
def _w_introverted(d, cx, cy, s):
    """Introverted (adj.): an inward person, ringed, at home."""
    figure(d, cx - 0.3 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    ring(d, cx - 0.3 * s, cy + 0.15 * s, 1.0 * s, SKY, 6)
    house(d, cx + 0.85 * s, cy + 0.55 * s, 0.45 * s)


def _w_introversion(d, cx, cy, s):
    """Introversion: inward-turning — concentric rings, heart inside."""
    figure(d, cx, cy + 0.15 * s, 0.75 * s, WHITE)
    ring(d, cx, cy + 0.15 * s, 0.95 * s, GOLD, 6)
    ring(d, cx, cy + 0.15 * s, 1.25 * s, SKY, 5)
    heart(d, cx, cy - 0.75 * s, 0.28 * s, RED)


def _w_introspect(d, cx, cy, s):
    """Introspect: looking closely into one's own heart."""
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    eye(d, cx + 0.55 * s, cy - 0.6 * s, 0.45 * s)
    heart(d, cx + 0.55 * s, cy + 0.4 * s, 0.5 * s, RED)
    mag(d, cx + 0.55 * s, cy + 0.4 * s, 0.6 * s)


def _w_introspection(d, cx, cy, s):
    """Introspection: the eye above the heart, ringed."""
    heart(d, cx, cy + 0.15 * s, 0.7 * s, RED)
    ring(d, cx, cy + 0.15 * s, 1.0 * s, GOLD, 6)
    eye(d, cx, cy - 0.85 * s, 0.4 * s)


def _w_introspective(d, cx, cy, s):
    """Introspective (adj.): a person, an eye, a heart — inward-looking."""
    figure(d, cx - 0.5 * s, cy + 0.15 * s, 0.75 * s, WHITE)
    eye(d, cx + 0.6 * s, cy - 0.6 * s, 0.4 * s)
    heart(d, cx + 0.6 * s, cy + 0.05 * s, 0.45 * s, RED)
    speech(d, cx + 0.6 * s, cy + 0.75 * s, 0.35 * s, SKY)


def _w_introductory(d, cx, cy, s):
    """Introductory: a door opening onto steps up — the way in."""
    _door(d, cx - 0.55 * s, cy, 0.8 * s)
    stairs_up(d, cx + 0.05 * s, cy + 0.75 * s, 0.55 * s, 0.55 * s)
    arrow_up(d, cx + 0.85 * s, cy + 0.55 * s, cy - 0.7 * s, GOLD, 8)


def _w_introit(d, cx, cy, s):
    """Introit: the choir's song as the service begins (church + notes)."""
    house(d, cx - 0.3 * s, cy + 0.2 * s, 0.85 * s)
    _plus(d, cx - 0.3 * s, cy - 0.85 * s, 0.35 * s, GOLD)
    music_note(d, cx + 0.85 * s, cy - 0.45 * s, 0.5 * s)
    music_note(d, cx + 0.95 * s, cy + 0.55 * s, 0.35 * s, SKY)


def _w_introjection(d, cx, cy, s):
    """Introjection: taking something in — a dot led into the person."""
    d.ellipse([cx - 1.15 * s, cy - 0.5 * s, cx - 0.75 * s, cy - 0.1 * s],
              fill=GOLD)
    arrow_right(d, cx - 0.65 * s, cx - 0.1 * s, cy - 0.3 * s, GOLD, 8)
    figure(d, cx + 0.45 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    d.ellipse([cx + 0.33 * s, cy + 0.08 * s, cx + 0.57 * s, cy + 0.32 * s],
              fill=GOLD)


# ------------------------------------------------------------------ iso- video
def _w_isosceles(d, cx, cy, s):
    """Isosceles: a triangle whose two sides are equal (gold ticks)."""
    d.polygon([(cx, cy - 0.9 * s), (cx - 1.0 * s, cy + 0.8 * s),
               (cx + 1.0 * s, cy + 0.8 * s)], outline=WHITE, width=7)
    d.line([(cx - 0.62 * s, cy - 0.05 * s), (cx - 0.38 * s, cy - 0.05 * s)],
           fill=GOLD, width=7)
    d.line([(cx + 0.38 * s, cy - 0.05 * s), (cx + 0.62 * s, cy - 0.05 * s)],
           fill=GOLD, width=7)


def _w_isotope(d, cx, cy, s):
    """Isotope: two atoms of the same element, different mass (14 / 12)."""
    ring(d, cx - 0.6 * s, cy - 0.2 * s, 0.6 * s, WHITE, 7)
    d.ellipse([cx - 0.72 * s, cy - 0.32 * s, cx - 0.48 * s, cy - 0.08 * s],
              fill=GOLD)
    d.ellipse([cx - 0.52 * s, cy + 0.02 * s, cx - 0.28 * s, cy + 0.26 * s],
              fill=GOLD)
    txt(d, cx - 0.6 * s, cy + 0.75 * s, '14', 40, WHITE)
    ring(d, cx + 0.6 * s, cy - 0.2 * s, 0.6 * s, SKY, 7)
    d.ellipse([cx + 0.48 * s, cy - 0.32 * s, cx + 0.72 * s, cy - 0.08 * s],
              fill=GOLD)
    d.ellipse([cx + 0.68 * s, cy + 0.02 * s, cx + 0.92 * s, cy + 0.26 * s],
              fill=GOLD)
    txt(d, cx + 0.6 * s, cy + 0.75 * s, '12', 40, SKY)


# ------------------------------------------------------------------ iso- added
def _w_isobar(d, cx, cy, s):
    """Isobar: lines of equal pressure on a weather map (1000)."""
    d.rounded_rectangle([cx - 1.15 * s, cy - 0.95 * s,
                         cx + 1.15 * s, cy + 0.95 * s],
                        radius=int(0.15 * s), outline=WHITE, width=7)
    for r, c in ((0.45, GOLD), (0.75, SKY)):
        d.arc([cx - r * s, cy - 0.55 * s - r * s, cx + r * s,
               cy - 0.55 * s + r * s], 200, 340, fill=c, width=6)
    d.arc([cx - 0.9 * s, cy + 0.35 * s, cx + 0.9 * s, cy + 1.55 * s],
          180, 360, fill=WHITE, width=6)
    txt(d, cx, cy + 0.65 * s, '1000', 36, GOLD)


def _w_isotherm(d, cx, cy, s):
    """Isotherm: lines of equal temperature on a map (20) + thermometer."""
    d.rounded_rectangle([cx - 1.15 * s, cy - 0.95 * s,
                         cx + 1.15 * s, cy + 0.95 * s],
                        radius=int(0.15 * s), outline=WHITE, width=7)
    d.arc([cx - 0.7 * s, cy - 0.6 * s, cx + 0.7 * s, cy + 0.6 * s],
          200, 340, fill=GOLD, width=6)
    d.arc([cx - 1.0 * s, cy + 0.1 * s, cx + 1.0 * s, cy + 1.3 * s],
          180, 360, fill=SKY, width=6)
    _thermo(d, cx + 0.8 * s, cy - 0.45 * s, 0.35 * s, 0.55)
    txt(d, cx - 0.45 * s, cy + 0.6 * s, '20', 40, GOLD)


def _w_isometric(d, cx, cy, s):
    """Isometric: a cube drawn with equal measures (three equal edges)."""
    d.polygon([(cx, cy - 0.9 * s), (cx + 0.85 * s, cy - 0.4 * s),
               (cx + 0.85 * s, cy + 0.5 * s), (cx, cy + 1.0 * s),
               (cx - 0.85 * s, cy + 0.5 * s), (cx - 0.85 * s, cy - 0.4 * s)],
              outline=WHITE, width=7)
    d.line([(cx, cy + 0.05 * s), (cx, cy - 0.9 * s)], fill=GOLD, width=6)
    d.line([(cx, cy + 0.05 * s), (cx + 0.85 * s, cy + 0.5 * s)],
           fill=GOLD, width=6)
    d.line([(cx, cy + 0.05 * s), (cx - 0.85 * s, cy + 0.5 * s)],
           fill=GOLD, width=6)


def _w_isomer(d, cx, cy, s):
    """Isomer: the same parts in a different arrangement (= between)."""
    for (x, y) in ((-0.7, -0.35), (-0.95, 0.25), (-0.45, 0.25)):
        d.ellipse([cx + x * s - 0.2 * s, cy + y * s - 0.2 * s,
                   cx + x * s + 0.2 * s, cy + y * s + 0.2 * s], fill=GOLD)
    for x in (0.45, 0.75, 1.05):
        d.ellipse([cx + x * s - 0.2 * s, cy - 0.2 * s,
                   cx + x * s + 0.2 * s, cy + 0.2 * s], fill=SKY)
    d.line([(cx - 0.12 * s, cy - 0.18 * s), (cx + 0.12 * s, cy - 0.18 * s)],
           fill=WHITE, width=7)
    d.line([(cx - 0.12 * s, cy + 0.18 * s), (cx + 0.12 * s, cy + 0.18 * s)],
           fill=WHITE, width=7)


def _w_isomorphism(d, cx, cy, s):
    """Isomorphism: two identical shapes, the same form, double arrow."""
    d.polygon([(cx - 0.7 * s, cy - 0.6 * s), (cx - 1.15 * s, cy + 0.5 * s),
               (cx - 0.25 * s, cy + 0.5 * s)], outline=WHITE, width=7)
    d.polygon([(cx + 0.7 * s, cy - 0.6 * s), (cx + 0.25 * s, cy + 0.5 * s),
               (cx + 1.15 * s, cy + 0.5 * s)], outline=SKY, width=7)
    arrow_both(d, cx - 0.2 * s, cx + 0.2 * s, cy - 0.05 * s, GOLD, 8)


def _w_isotonic(d, cx, cy, s):
    """Isotonic: a sports drink, two cups filled to the same level."""
    bottle(d, cx - 0.8 * s, cy - 0.05 * s, 0.7 * s, SKY)
    _cup_fill(d, cx + 0.3 * s, cy + 0.15 * s, 0.45 * s, 0.5, SKY)
    _cup_fill(d, cx + 0.95 * s, cy + 0.15 * s, 0.45 * s, 0.5, SKY)


def _w_isochromatic(d, cx, cy, s):
    """Isochromatic: three swatches of exactly the same colour."""
    for x in (-0.85, -0.15, 0.55):
        d.rectangle([cx + x * s, cy - 0.45 * s,
                     cx + (x + 0.55) * s, cy + 0.35 * s], fill=SKY)
    check(d, cx, cy + 0.75 * s, 0.35 * s)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_pre2plus_hypo(d, cx, cy, s):
    """hypo- thumbnail: below / deficient — low thermometer, down arrow."""
    _thermo(d, cx - 0.35 * s, cy, 0.8 * s, 0.25)
    down_a(d, cx + 0.8 * s, cy + 0.1 * s, 0.45 * s)


def _p_prefix_pre2plus_infra(d, cx, cy, s):
    """infra- thumbnail: below — buildings above the line, bridge below."""
    buildings(d, cx - 0.45 * s, cy - 0.6 * s, 0.55 * s)
    d.line([(cx - 1.3 * s, cy + 0.05 * s), (cx + 1.3 * s, cy + 0.05 * s)],
           fill=GOLD, width=8)
    bridge(d, cx, cy + 0.55 * s, 0.6 * s)


def _p_prefix_pre2plus_intro(d, cx, cy, s):
    """intro- thumbnail: within — a person led into the ring."""
    ring(d, cx + 0.15 * s, cy + 0.1 * s, 1.0 * s, GOLD, 8)
    figure(d, cx + 0.15 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    arrow_right(d, cx - 1.35 * s, cx - 0.85 * s, cy - 0.4 * s, SKY, 8)


def _p_prefix_pre2plus_iso(d, cx, cy, s):
    """iso- thumbnail: equal — a balanced scale with two equal coins."""
    scale(d, cx, cy - 0.15 * s, 0.9 * s)
    coin(d, cx - 0.9 * s, cy + 0.2 * s, 0.2 * s)
    coin(d, cx + 0.9 * s, cy + 0.2 * s, 0.2 * s)


# ------------------------------------------------------------------ registry
PICTOS = {
    'hypothermia': _w_hypothermia, 'hypoglycemia': _w_hypoglycemia,
    'hypotension': _w_hypotension, 'hypodermic': _w_hypodermic,
    'hypoallergenic': _w_hypoallergenic, 'hypothesis': _w_hypothesis,
    'hypothetical': _w_hypothetical, 'hypoxia': _w_hypoxia,
    'hypothyroid': _w_hypothyroid, 'hypocenter': _w_hypocenter,
    'hypoactive': _w_hypoactive,
    'infrastructure': _w_infrastructure, 'infrared': _w_infrared,
    'infrasonic': _w_infrasonic, 'infrasound': _w_infrasound,
    'infrastructural': _w_infrastructural,
    'infraspecific': _w_infraspecific, 'infrahuman': _w_infrahuman,
    'introduce': _w_introduce, 'introduction': _w_introduction,
    'introvert': _w_introvert, 'introverted': _w_introverted,
    'introversion': _w_introversion, 'introspect': _w_introspect,
    'introspection': _w_introspection, 'introspective': _w_introspective,
    'introductory': _w_introductory, 'introit': _w_introit,
    'introjection': _w_introjection,
    'isosceles': _w_isosceles, 'isotope': _w_isotope,
    'isobar': _w_isobar, 'isotherm': _w_isotherm,
    'isometric': _w_isometric, 'isomer': _w_isomer,
    'isomorphism': _w_isomorphism, 'isotonic': _w_isotonic,
    'isochromatic': _w_isochromatic,
    'prefix-pre2plus-hypo': _p_prefix_pre2plus_hypo,
    'prefix-pre2plus-infra': _p_prefix_pre2plus_infra,
    'prefix-pre2plus-intro': _p_prefix_pre2plus_intro,
    'prefix-pre2plus-iso': _p_prefix_pre2plus_iso,
}
