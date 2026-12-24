#!/usr/bin/env python3
"""Pictograms for Pictorary v1.10.0 — Batch 5 prefixes pseudo-, retro-,
supra-, fore-, bio- (Group 5D: 109 words + 5 thumbnails).

Style: same flat pictogram style as picto_v18_grade2_a (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only. NO star shape
anywhere (user decision 2026-12-23 「星はなくそう」): the star()
helper is not imported; small gold dots / plus marks are used as
accents instead.

Meanings follow data.json v1.10.0 (pre1-pseudo 22, pre1-retro 20,
pre1-supra 23, pre1-fore 22, pre1-bio 22 words) with
tools/batch5-run4-decisions.md and tools/batch5-decisions.md applied:
- DROPS respected (not drawn): biodegradable (bio- added duplicate of
  video), pseudopregnancy, retrospective-study, retrozone,
  retrospeaker.
- FIXES applied: "retro Rocket" -> retrorocket; supersonic parts are
  super- + sonic (same-root variant of supra-); retrograde-amnesia
  parts retro- + grade + amnesia.
- fore- video is 3 words (forecast promoted from added) and bio-
  video is 3 words (biomimicry added from script v4), per the
  coordinator decision in tools/batch5-decisions.md.
- Note-driven pictures: words marked 「絵にしにくい」 in the decisions
  doc are drawn as symbolic core-meaning pictures (see comments).
- biomimicry follows script v4: lotus leaf with drops -> gold arrow
  -> artificial surface that repels drops. forecast is a weather
  forecast: rain cloud + forecast chart.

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


def _mask(d, cx, cy, s, color=GOLD):
    """A false-name mask: rounded mask with two eye holes + ties."""
    d.rounded_rectangle([cx - 0.85 * s, cy - 0.45 * s, cx + 0.85 * s,
                         cy + 0.45 * s], radius=int(0.3 * s), fill=color)
    d.ellipse([cx - 0.55 * s, cy - 0.2 * s, cx - 0.15 * s, cy + 0.1 * s],
              fill=NAVY)
    d.ellipse([cx + 0.15 * s, cy - 0.2 * s, cx + 0.55 * s, cy + 0.1 * s],
              fill=NAVY)
    d.line([(cx - 0.85 * s, cy), (cx - 1.15 * s, cy - 0.25 * s)],
           fill=color, width=6)
    d.line([(cx + 0.85 * s, cy), (cx + 1.15 * s, cy - 0.25 * s)],
           fill=color, width=6)


def _virus(d, cx, cy, s, color=RED):
    """Spiky virus ball: centre disc + eight spikes."""
    for k in range(8):
        a = k * math.pi / 4
        x0 = cx + 0.55 * s * math.cos(a)
        y0 = cy + 0.55 * s * math.sin(a)
        x1 = cx + 0.95 * s * math.cos(a)
        y1 = cy + 0.95 * s * math.sin(a)
        d.line([(x0, y0), (x1, y1)], fill=color, width=6)
        _dot(d, x1, y1, 0.08 * s, color)
    d.ellipse([cx - 0.55 * s, cy - 0.55 * s, cx + 0.55 * s, cy + 0.55 * s],
              fill=color)
    _dot(d, cx - 0.2 * s, cy - 0.15 * s, 0.08 * s, WHITE)
    _dot(d, cx + 0.2 * s, cy + 0.15 * s, 0.08 * s, WHITE)


def _helix(d, cx, cy, s, color=SKY):
    """DNA double helix: two sine strands + rungs."""
    for ph, c in ((0, color), (math.pi, GOLD)):
        pts = []
        for k in range(25):
            t = k / 24
            x = cx - 0.7 * s + t * 1.4 * s
            y = cy - 0.8 * s + t * 1.6 * s
            x += 0.35 * s * math.sin(t * math.pi * 3 + ph)
            pts.append((x, y))
        d.line(pts, fill=c, width=6, joint='curve')
    for k in range(1, 6):
        t = k / 6
        y = cy - 0.8 * s + t * 1.6 * s
        x = cx - 0.7 * s + t * 1.4 * s
        wdt = 0.35 * s * math.sin(t * math.pi * 3)
        d.line([(x - wdt, y), (x + wdt, y)], fill=WHITE, width=5)


def _lotus(d, cx, cy, s, color=GREEN):
    """Lotus leaf: wide fan leaf with a notch + stem."""
    d.pieslice([cx - 0.9 * s, cy - 0.7 * s, cx + 0.9 * s, cy + 0.7 * s],
               200, 340, fill=color)
    d.polygon([(cx, cy - 0.15 * s), (cx - 0.9 * s, cy - 0.55 * s),
               (cx - 0.9 * s, cy + 0.15 * s)], fill=color)
    d.polygon([(cx, cy - 0.15 * s), (cx + 0.9 * s, cy - 0.55 * s),
               (cx + 0.9 * s, cy + 0.15 * s)], fill=color)
    d.line([(cx, cy - 0.15 * s), (cx, cy + 0.9 * s)], fill=color, width=7)


# ------------------------------------------------------------------ pseudo- video
def _w_pseudonym(d, cx, cy, s):
    # a false name: a mask over a pen that signs
    _mask(d, cx - 0.1 * s, cy - 0.35 * s, 0.7 * s)
    pencil(d, cx + 0.7 * s, cy + 0.6 * s, 0.45 * s)
    d.line([(cx - 1.0 * s, cy + 0.9 * s), (cx + 0.4 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_pseudoscience(d, cx, cy, s):
    # looks like science but is not: a flask crossed out
    bottle(d, cx - 0.15 * s, cy - 0.05 * s, 0.8 * s, SKY)
    redx(d, cx - 0.15 * s, cy - 0.05 * s, 0.6 * s, RED, 12)
    _dot(d, cx + 0.9 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_pseudocode(d, cx, cy, s):
    # code that is not real code: a document with code lines + brackets
    doc(d, cx - 0.15 * s, cy - 0.05 * s, 0.85 * s)
    for dy in (-0.45, -0.1, 0.25):
        d.line([(cx - 0.55 * s, cy + dy * s), (cx + 0.15 * s, cy + dy * s)],
               fill=NAVY, width=5)
    d.line([(cx + 0.45 * s, cy - 0.6 * s), (cx + 0.3 * s, cy - 0.6 * s),
            (cx + 0.3 * s, cy + 0.6 * s), (cx + 0.45 * s, cy + 0.6 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ pseudo- added
def _w_pseudo_event(d, cx, cy, s):
    # a staged event: a TV scene with a red X over it
    tv(d, cx - 0.2 * s, cy - 0.1 * s, 0.8 * s)
    redx(d, cx - 0.2 * s, cy - 0.1 * s, 0.45 * s, RED, 11)
    figure(d, cx + 0.85 * s, cy + 0.6 * s, 0.45 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pseudo_intellectual(d, cx, cy, s):
    # plays the intellectual: a figure with big glasses + a thick book
    figure(d, cx - 0.25 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    ring(d, cx - 0.45 * s, cy - 0.35 * s, 0.22 * s, GOLD, 6)
    ring(d, cx - 0.05 * s, cy - 0.35 * s, 0.22 * s, GOLD, 6)
    d.line([(cx - 0.23 * s, cy - 0.35 * s), (cx - 0.27 * s, cy - 0.35 * s)],
           fill=GOLD, width=5)
    book(d, cx + 0.75 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_pseudoclassic(d, cx, cy, s):
    # fake classical style: a Greek column with a gold capital
    d.rectangle([cx - 0.35 * s, cy - 0.7 * s, cx + 0.35 * s, cy + 0.7 * s],
                fill=WHITE)
    d.rectangle([cx - 0.6 * s, cy - 0.9 * s, cx + 0.6 * s, cy - 0.65 * s],
                fill=GOLD)
    d.rectangle([cx - 0.6 * s, cy + 0.7 * s, cx + 0.6 * s, cy + 0.9 * s],
                fill=GOLD)
    for dy in (-0.4, 0.0, 0.4):
        d.line([(cx - 0.35 * s, cy + dy * s), (cx + 0.35 * s, cy + dy * s)],
               fill=NAVY, width=4)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_pseudepigrapha(d, cx, cy, s):
    # false writings: a stack of old books crossed out
    for i, dy in enumerate((-0.5, -0.05, 0.4)):
        c = (WHITE, SKY, GOLD)[i]
        d.rectangle([cx - 0.85 * s, cy + (dy - 0.18) * s,
                     cx + 0.85 * s, cy + (dy + 0.18) * s], fill=c)
    redx(d, cx + 0.8 * s, cy - 0.6 * s, 0.3 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pseudocarp(d, cx, cy, s):
    # a false fruit: an apple-like fruit with a leaf, core outside
    d.ellipse([cx - 0.55 * s, cy - 0.4 * s, cx + 0.55 * s, cy + 0.7 * s],
              fill=RED)
    d.ellipse([cx + 0.35 * s, cy - 0.75 * s, cx + 0.85 * s, cy - 0.35 * s],
              fill=GREEN)
    d.line([(cx, cy - 0.4 * s), (cx, cy - 0.85 * s)], fill=GREEN, width=6)
    _dot(d, cx - 0.25 * s, cy + 0.15 * s, 0.1 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pseudomorph(d, cx, cy, s):
    # a false crystal form: one crystal turning into another shape
    d.polygon([(cx - 0.95 * s, cy - 0.6 * s), (cx - 0.55 * s, cy - 0.9 * s),
               (cx - 0.15 * s, cy - 0.6 * s), (cx - 0.15 * s, cy + 0.3 * s),
               (cx - 0.95 * s, cy + 0.3 * s)], fill=SKY)
    arrow_right(d, cx - 0.05 * s, cx + 0.35 * s, cy - 0.15 * s, GOLD, w=7)
    d.polygon([(cx + 0.45 * s, cy - 0.7 * s), (cx + 0.95 * s, cy - 0.2 * s),
               (cx + 0.95 * s, cy + 0.5 * s), (cx + 0.45 * s, cy + 0.5 * s)],
              fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_pseudonymity(d, cx, cy, s):
    # the state of using a false name: a mask + an outline-only figure
    _mask(d, cx - 0.15 * s, cy - 0.5 * s, 0.6 * s)
    d.ellipse([cx + 0.55 * s - 0.2 * s, cy + 0.25 * s - 0.22 * s,
               cx + 0.55 * s + 0.2 * s, cy + 0.25 * s + 0.22 * s],
              outline=SKY, width=6)
    d.rounded_rectangle([cx + 0.55 * s - 0.26 * s, cy + 0.52 * s,
                         cx + 0.55 * s + 0.26 * s, cy + 0.95 * s],
                        radius=int(0.13 * s), outline=SKY, width=6)
    figure(d, cx - 0.75 * s, cy + 0.55 * s, 0.5 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pseudopodia(d, cx, cy, s):
    # false feet: an amoeba blob reaching out with bumps
    d.ellipse([cx - 0.7 * s, cy - 0.4 * s, cx + 0.5 * s, cy + 0.6 * s],
              fill=SKY)
    d.ellipse([cx + 0.3 * s, cy - 0.65 * s, cx + 0.95 * s, cy - 0.05 * s],
              fill=SKY)
    d.ellipse([cx - 0.95 * s, cy + 0.2 * s, cx - 0.35 * s, cy + 0.8 * s],
              fill=SKY)
    _dot(d, cx - 0.1 * s, cy + 0.1 * s, 0.12 * s, NAVY)
    _dot(d, cx + 0.6 * s, cy - 0.35 * s, 0.08 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pseudoscorpion(d, cx, cy, s):
    # a book scorpion: a tiny body with two pincers, no tail sting
    d.ellipse([cx - 0.45 * s, cy - 0.25 * s, cx + 0.45 * s, cy + 0.35 * s],
              fill=ORANGE)
    d.line([(cx - 0.45 * s, cy - 0.1 * s), (cx - 0.95 * s, cy - 0.45 * s)],
           fill=ORANGE, width=7)
    d.line([(cx + 0.45 * s, cy - 0.1 * s), (cx + 0.95 * s, cy - 0.45 * s)],
           fill=ORANGE, width=7)
    d.ellipse([cx - 1.05 * s, cy - 0.6 * s, cx - 0.8 * s, cy - 0.35 * s],
              fill=RED)
    d.ellipse([cx + 0.8 * s, cy - 0.6 * s, cx + 1.05 * s, cy - 0.35 * s],
              fill=RED)
    for dx in (-0.3, 0.0, 0.3):
        d.line([(cx + dx * s, cy + 0.35 * s), (cx + dx * s, cy + 0.75 * s)],
               fill=ORANGE, width=6)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_pseudotumor(d, cx, cy, s):
    # looks like a tumour but is not: a lump crossed out
    d.ellipse([cx - 0.6 * s, cy - 0.35 * s, cx + 0.6 * s, cy + 0.75 * s],
              fill=WHITE)
    d.ellipse([cx - 0.3 * s, cy - 0.1 * s, cx + 0.3 * s, cy + 0.5 * s],
              fill=RED)
    redx(d, cx + 0.75 * s, cy - 0.55 * s, 0.35 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pseudovector(d, cx, cy, s):
    # a false vector: an arrow whose head bends back on itself
    arrow_right(d, cx - 1.05 * s, cx + 0.55 * s, cy, GOLD, w=8)
    d.arc([cx + 0.15 * s, cy - 0.55 * s, cx + 1.05 * s, cy + 0.35 * s],
          270, 90, fill=SKY, width=7)
    d.polygon([(cx + 0.55 * s, cy + 0.35 * s - 14),
               (cx + 0.55 * s, cy + 0.35 * s + 14),
               (cx + 0.35 * s, cy + 0.35 * s)], fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_pseudoword(d, cx, cy, s):
    # a word-like non-word: a document with word lines crossed out
    doc(d, cx - 0.15 * s, cy - 0.05 * s, 0.85 * s)
    for dy in (-0.45, -0.1, 0.25):
        d.line([(cx - 0.55 * s, cy + dy * s), (cx + 0.25 * s, cy + dy * s)],
               fill=NAVY, width=5)
    redx(d, cx + 0.75 * s, cy - 0.55 * s, 0.3 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_pseudocyesis(d, cx, cy, s):
    # imagined pregnancy: a figure with an outlined belly + red X
    figure(d, cx - 0.2 * s, cy + 0.15 * s, 0.75 * s, WHITE)
    d.ellipse([cx - 0.45 * s, cy + 0.25 * s, cx + 0.25 * s, cy + 0.75 * s],
              outline=SKY, width=6)
    redx(d, cx + 0.75 * s, cy - 0.6 * s, 0.35 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pseudoclass(d, cx, cy, s):
    # a fake class in code: a monitor with code lines + gold brackets
    tv(d, cx - 0.15 * s, cy - 0.1 * s, 0.85 * s)
    for dy in (-0.35, -0.05, 0.25):
        d.line([(cx - 0.55 * s, cy + dy * s), (cx + 0.15 * s, cy + dy * s)],
               fill=NAVY, width=5)
    d.line([(cx + 0.45 * s, cy - 0.55 * s), (cx + 0.3 * s, cy - 0.55 * s),
            (cx + 0.3 * s, cy + 0.45 * s), (cx + 0.45 * s, cy + 0.45 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_pseudogene(d, cx, cy, s):
    # a false gene: a DNA helix with a red X
    _helix(d, cx - 0.15 * s, cy - 0.05 * s, 0.75 * s)
    redx(d, cx + 0.8 * s, cy - 0.6 * s, 0.3 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pseudomembrane(d, cx, cy, s):
    # a false membrane: stacked sheets with a red X
    for i, dy in enumerate((-0.45, 0.0, 0.45)):
        c = (WHITE, SKY, GOLD)[i]
        d.rounded_rectangle([cx - 0.9 * s, cy + (dy - 0.18) * s,
                             cx + 0.9 * s, cy + (dy + 0.18) * s],
                            radius=int(0.1 * s), fill=c)
    redx(d, cx + 0.85 * s, cy - 0.65 * s, 0.28 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_pseudoparenchyma(d, cx, cy, s):
    # false tissue: a cluster of round cells in a gold ring
    for dx, dy in ((-0.45, -0.35), (0.15, -0.45), (0.55, 0.05),
                   (-0.15, 0.25), (0.35, 0.5), (-0.6, 0.4)):
        d.ellipse([cx + (dx - 0.28) * s, cy + (dy - 0.28) * s,
                   cx + (dx + 0.28) * s, cy + (dy + 0.28) * s], fill=SKY)
    ring(d, cx, cy + 0.05 * s, 0.95 * s, GOLD, 6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_pseudosymmetry(d, cx, cy, s):
    # almost symmetric: two mirrored halves, one side off by a dot
    d.polygon([(cx - 0.85 * s, cy + 0.7 * s), (cx, cy - 0.7 * s),
               (cx, cy + 0.7 * s)], fill=WHITE)
    d.polygon([(cx + 0.85 * s, cy + 0.7 * s), (cx, cy - 0.7 * s),
               (cx, cy + 0.7 * s)], fill=GOLD)
    _dot(d, cx + 0.55 * s, cy - 0.35 * s, 0.12 * s, RED)
    _dot(d, cx - 0.55 * s, cy - 0.35 * s, 0.12 * s, SKY)
    d.line([(cx, cy - 0.85 * s), (cx, cy + 0.85 * s)], fill=NAVY, width=5)


def _w_pseudocroup(d, cx, cy, s):
    # false croup: a small figure coughing, a cloud at the mouth
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.35 * s, cy + 0.3 * s, 0.7 * s)
    cloud(d, cx + 0.65 * s, cy - 0.45 * s, 0.4 * s, SKY)
    redx(d, cx + 0.9 * s, cy + 0.55 * s, 0.28 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ retro- video
def _w_retrospective(d, cx, cy, s):
    # looking back: an eye with a backward arrow
    eye(d, cx - 0.15 * s, cy - 0.1 * s, 0.7 * s, WHITE)
    arrow_left(d, cx + 1.15 * s, cx + 0.35 * s, cy - 0.75 * s, GOLD, w=7)
    clock(d, cx + 0.75 * s, cy + 0.6 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_retrograde(d, cx, cy, s):
    # moving backward: a big backward arrow + a small figure stepping back
    arrow_left(d, cx + 1.15 * s, cx - 1.05 * s, cy - 0.3 * s, GOLD, w=9)
    figure(d, cx + 0.55 * s, cy + 0.55 * s, 0.5 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, RED)


def _w_retrofit(d, cx, cy, s):
    # fitting something new into the old: a gear going into a box
    box(d, cx - 0.25 * s, cy + 0.1 * s, 0.8 * s)
    gear(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s, GOLD)
    arrow_left(d, cx + 0.55 * s, cx - 0.25 * s, cy - 0.55 * s, SKY, w=6)
    check(d, cx - 0.85 * s, cy + 0.75 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ retro- added
def _w_retrospect(d, cx, cy, s):
    # a look back: an eye + a clock behind it
    eye(d, cx - 0.2 * s, cy - 0.25 * s, 0.65 * s, WHITE)
    clock(d, cx + 0.7 * s, cy + 0.5 * s, 0.4 * s, GOLD)
    arrow_left(d, cx + 1.1 * s, cx + 0.3 * s, cy - 0.8 * s, SKY, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_retroactive(d, cx, cy, s):
    # taking effect from the past: a calendar + a backward arrow
    calendar(d, cx - 0.2 * s, cy - 0.1 * s, 0.7 * s)
    arrow_left(d, cx + 1.15 * s, cx + 0.35 * s, cy - 0.75 * s, GOLD, w=7)
    check(d, cx + 0.8 * s, cy + 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_retrocognition(d, cx, cy, s):
    # seeing the past: an eye + waves reaching back in time
    eye(d, cx, cy - 0.2 * s, 0.65 * s, WHITE)
    waves(d, cx - 0.75 * s, cy - 0.75 * s, 0.3 * s, GOLD, n=3, w=5)
    arrow_left(d, cx + 1.15 * s, cx + 0.4 * s, cy + 0.65 * s, SKY, w=6)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_retroflex(d, cx, cy, s):
    # the tongue curled back: a mouth arc with a curling arrow
    d.arc([cx - 0.8 * s, cy - 0.5 * s, cx + 0.8 * s, cy + 0.7 * s],
          0, 180, fill=WHITE, width=8)
    d.arc([cx - 0.45 * s, cy - 0.75 * s, cx + 0.45 * s, cy + 0.15 * s],
          180, 360, fill=GOLD, width=7)
    arrow_up(d, cx + 0.75 * s, cy + 0.15 * s, cy - 0.7 * s, SKY, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_retrofire(d, cx, cy, s):
    # firing backward: a rocket with the flame at its front
    d.polygon([(cx - 0.9 * s, cy - 0.25 * s), (cx - 0.2 * s, cy - 0.55 * s),
               (cx + 0.9 * s, cy), (cx - 0.2 * s, cy + 0.55 * s),
               (cx - 0.9 * s, cy + 0.25 * s)], fill=WHITE)
    flame(d, cx - 1.05 * s, cy, 0.35 * s, ORANGE)
    arrow_left(d, cx + 1.1 * s, cx + 0.4 * s, cy - 0.75 * s, GOLD, w=6)
    _dot(d, cx, cy + 0.85 * s, 0.09 * s, SKY)


def _w_retroflection(d, cx, cy, s):
    # curling the tongue back: a mouth arc + sound waves
    d.arc([cx - 0.8 * s, cy - 0.4 * s, cx + 0.8 * s, cy + 0.8 * s],
          0, 180, fill=WHITE, width=8)
    d.arc([cx - 0.45 * s, cy - 0.65 * s, cx + 0.45 * s, cy + 0.25 * s],
          180, 360, fill=GOLD, width=7)
    waves(d, cx + 0.85 * s, cy - 0.6 * s, 0.3 * s, SKY, n=3, w=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_retrograde_amnesia(d, cx, cy, s):
    # memory of the past lost: a head outline + a backward arrow + X
    d.ellipse([cx - 0.6 * s, cy - 0.85 * s, cx + 0.6 * s, cy + 0.35 * s],
              outline=WHITE, width=7)
    arrow_left(d, cx + 1.1 * s, cx + 0.3 * s, cy - 0.4 * s, GOLD, w=6)
    redx(d, cx - 0.35 * s, cy - 0.25 * s, 0.3 * s, RED, 10)
    d.line([(cx - 0.4 * s, cy + 0.65 * s), (cx + 0.4 * s, cy + 0.65 * s)],
           fill=SKY, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_retroinfection(d, cx, cy, s):
    # infection coming back: a drop + a curving arrow returning
    drop(d, cx - 0.4 * s, cy - 0.4 * s, 0.35 * s, RED)
    d.arc([cx - 0.7 * s, cy - 0.3 * s, cx + 0.9 * s, cy + 0.9 * s],
          300, 60, fill=GOLD, width=7)
    d.polygon([(cx + 0.85 * s - 14, cy + 0.25 * s - 14),
               (cx + 0.85 * s - 14, cy + 0.25 * s + 14),
               (cx + 0.85 * s + 14, cy + 0.25 * s)], fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_retromingent(d, cx, cy, s):
    # urinating backward: a figure + a backward arrow + a drop
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    arrow_left(d, cx + 1.1 * s, cx + 0.35 * s, cy - 0.6 * s, GOLD, w=6)
    drop(d, cx + 0.85 * s, cy + 0.6 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_retroperitoneal(d, cx, cy, s):
    # behind the belly lining: a body outline + a gold layer behind
    d.ellipse([cx - 0.55 * s, cy - 0.85 * s, cx + 0.55 * s, cy + 0.85 * s],
              outline=WHITE, width=7)
    d.arc([cx - 0.85 * s, cy - 0.95 * s, cx + 0.85 * s, cy + 0.95 * s],
          270, 90, fill=GOLD, width=7)
    _dot(d, cx, cy, 0.12 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_retroreflector(d, cx, cy, s):
    # light sent straight back: an arrow in and the same arrow out
    d.rectangle([cx - 0.35 * s, cy - 0.5 * s, cx + 0.35 * s, cy + 0.5 * s],
                fill=WHITE)
    arrow_both(d, cx - 1.15 * s, cx + 1.15 * s, cy, GOLD, w=8)
    sun(d, cx - 0.95 * s, cy - 0.7 * s, 0.25 * s)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, SKY)


def _w_retrorocket(d, cx, cy, s):
    # a backward-firing rocket: a rocket pointing right, flame at front
    d.polygon([(cx - 0.9 * s, cy - 0.3 * s), (cx - 0.1 * s, cy - 0.6 * s),
               (cx + 0.95 * s, cy), (cx - 0.1 * s, cy + 0.6 * s),
               (cx - 0.9 * s, cy + 0.3 * s)], fill=WHITE)
    d.polygon([(cx - 0.9 * s, cy - 0.3 * s), (cx - 0.5 * s, cy - 0.85 * s),
               (cx - 0.5 * s, cy - 0.3 * s)], fill=GOLD)
    d.polygon([(cx - 0.9 * s, cy + 0.3 * s), (cx - 0.5 * s, cy + 0.85 * s),
               (cx - 0.5 * s, cy + 0.3 * s)], fill=GOLD)
    flame(d, cx + 1.05 * s, cy, 0.35 * s, ORANGE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_retrosigmoid(d, cx, cy, s):
    # behind the S-bend: an S curve + a gold dot behind it
    pts = []
    for k in range(25):
        t = k / 24
        x = cx - 0.7 * s + t * 1.4 * s
        y = cy - 0.6 * s + t * 1.2 * s
        x += 0.35 * s * math.sin(t * math.pi * 2)
        pts.append((x, y))
    d.line(pts, fill=WHITE, width=8, joint='curve')
    _dot(d, cx + 0.75 * s, cy - 0.75 * s, 0.12 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_retrospectively(d, cx, cy, s):
    # in hindsight: an eye + a clock + a backward arrow
    eye(d, cx - 0.2 * s, cy - 0.35 * s, 0.6 * s, WHITE)
    clock(d, cx + 0.7 * s, cy + 0.5 * s, 0.38 * s, GOLD)
    arrow_left(d, cx + 1.1 * s, cx + 0.3 * s, cy - 0.8 * s, SKY, w=6)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_retroversion(d, cx, cy, s):
    # bent backward: a figure leaning back under a curving arrow
    figure(d, cx - 0.2 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    d.arc([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.3 * s],
          200, 340, fill=GOLD, width=7)
    d.polygon([(cx + 0.9 * s - 14, cy - 0.3 * s - 14),
               (cx + 0.9 * s - 14, cy - 0.3 * s + 14),
               (cx + 0.9 * s + 14, cy - 0.3 * s)], fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_retroviral(d, cx, cy, s):
    # of a retrovirus: a spiky virus ball + a backward arrow
    _virus(d, cx - 0.15 * s, cy + 0.05 * s, 0.6 * s)
    arrow_left(d, cx + 1.15 * s, cx + 0.45 * s, cy - 0.75 * s, GOLD, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_retrovirus(d, cx, cy, s):
    # a virus that works backward: a spiky ball + a reverse arrow
    _virus(d, cx, cy + 0.1 * s, 0.7 * s)
    arrow_left(d, cx + 1.15 * s, cx + 0.5 * s, cy - 0.8 * s, GOLD, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)

# ------------------------------------------------------------------ supra- video
def _w_supersonic(d, cx, cy, s):
    # faster than sound: a jet breaking past a sound ring
    plane(d, cx - 0.15 * s, cy - 0.1 * s, 0.7 * s, WHITE)
    ring(d, cx + 0.55 * s, cy - 0.1 * s, 0.45 * s, GOLD, 7)
    wind_lines(d, cx - 0.55 * s, cy - 0.75 * s, 0.4 * s, direction=-1,
               color=SKY)
    arrow_right(d, cx - 1.1 * s, cx + 1.1 * s, cy + 0.75 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_supranational(d, cx, cy, s):
    # above nations: a globe with a gold arc over it
    globe(d, cx, cy + 0.25 * s, 0.65 * s, SKY)
    d.arc([cx - 0.95 * s, cy - 0.85 * s, cx + 0.95 * s, cy + 0.55 * s],
          180, 360, fill=GOLD, width=8)
    _dot(d, cx, cy - 0.95 * s, 0.1 * s, RED)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, WHITE)


def _w_supramolecular(d, cx, cy, s):
    # above molecules: linked circles with an upward arrow
    for dx, dy in ((-0.55, 0.3), (0.0, -0.1), (0.55, 0.35), (0.0, 0.65)):
        d.ellipse([cx + (dx - 0.28) * s, cy + (dy - 0.28) * s,
                   cx + (dx + 0.28) * s, cy + (dy + 0.28) * s], fill=WHITE)
    d.line([(cx - 0.55 * s, cy + 0.3 * s), (cx, cy - 0.1 * s)],
           fill=GOLD, width=6)
    d.line([(cx, cy - 0.1 * s), (cx + 0.55 * s, cy + 0.35 * s)],
           fill=GOLD, width=6)
    d.line([(cx, cy - 0.1 * s), (cx, cy + 0.65 * s)], fill=GOLD, width=6)
    arrow_up(d, cx + 0.85 * s, cy + 0.15 * s, cy - 0.85 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ supra- added
def _w_suprasegmental(d, cx, cy, s):
    # above the sound segments: sound waves over three bars
    for i, h in enumerate((0.4, 0.7, 0.5)):
        x0 = cx - 0.75 * s + i * 0.55 * s
        d.rectangle([x0, cy + 0.55 * s - h * s, x0 + 0.4 * s, cy + 0.55 * s],
                    fill=WHITE)
    waves(d, cx, cy - 0.55 * s, 0.55 * s, GOLD, n=3, w=6)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_suprarenal(d, cx, cy, s):
    # above the kidney: a bean shape with a gold cap on top
    d.ellipse([cx - 0.55 * s, cy - 0.1 * s, cx + 0.55 * s, cy + 0.85 * s],
              fill=RED)
    d.ellipse([cx - 0.55 * s, cy - 0.75 * s, cx + 0.55 * s, cy - 0.15 * s],
              fill=GOLD)
    _dot(d, cx, cy + 0.35 * s, 0.1 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_supraorbital(d, cx, cy, s):
    # above the eye socket: an eye with a gold bar above it
    eye(d, cx, cy + 0.2 * s, 0.7 * s, WHITE)
    d.line([(cx - 0.8 * s, cy - 0.6 * s), (cx + 0.8 * s, cy - 0.6 * s)],
           fill=GOLD, width=9)
    arrow_up(d, cx + 0.9 * s, cy - 0.35 * s, cy - 0.85 * s, SKY, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_supraglottic(d, cx, cy, s):
    # above the voice box: a speech bubble with an upward arrow
    speech(d, cx - 0.2 * s, cy - 0.2 * s, 0.7 * s)
    arrow_up(d, cx + 0.85 * s, cy + 0.1 * s, cy - 0.85 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_supraspinal(d, cx, cy, s):
    # above the spine: a vertical line of dots with an upward arrow
    for dy in (-0.5, -0.1, 0.3, 0.7):
        _dot(d, cx - 0.35 * s, cy + dy * s, 0.1 * s, WHITE)
    d.line([(cx - 0.35 * s, cy - 0.5 * s), (cx - 0.35 * s, cy + 0.7 * s)],
           fill=WHITE, width=5)
    arrow_up(d, cx + 0.55 * s, cy + 0.35 * s, cy - 0.85 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_supraliminal(d, cx, cy, s):
    # above the threshold: an arrow crossing a gold bar upward
    d.line([(cx - 1.0 * s, cy + 0.2 * s), (cx + 1.0 * s, cy + 0.2 * s)],
           fill=GOLD, width=9)
    arrow_up(d, cx, cy + 0.85 * s, cy - 0.85 * s, SKY, w=8)
    _dot(d, cx - 0.9 * s, cy - 0.7 * s, 0.1 * s, RED)
    _dot(d, cx + 0.9 * s, cy - 0.7 * s, 0.1 * s, WHITE)


def _w_supramaximal(d, cx, cy, s):
    # beyond the maximum: bars with one rising above the top line
    d.line([(cx - 1.0 * s, cy - 0.35 * s), (cx + 1.0 * s, cy - 0.35 * s)],
           fill=RED, width=7)
    for i, h in enumerate((0.5, 0.8, 1.15)):
        x0 = cx - 0.75 * s + i * 0.55 * s
        c = (WHITE, SKY, GOLD)[i]
        d.rectangle([x0, cy + 0.8 * s - h * s, x0 + 0.4 * s, cy + 0.8 * s],
                    fill=c)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_suprapubic(d, cx, cy, s):
    # above the pubic bone: a figure with a gold dot above the hips
    figure(d, cx, cy + 0.1 * s, 0.8 * s, WHITE)
    _dot(d, cx, cy + 0.55 * s, 0.12 * s, GOLD)
    arrow_up(d, cx + 0.85 * s, cy + 0.5 * s, cy - 0.7 * s, SKY, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_suprascapular(d, cx, cy, s):
    # above the shoulder blade: a figure with a gold dot at the shoulder
    figure(d, cx - 0.1 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    _dot(d, cx - 0.5 * s, cy - 0.15 * s, 0.12 * s, GOLD)
    arrow_up(d, cx + 0.85 * s, cy + 0.1 * s, cy - 0.85 * s, SKY, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_suprastructural(d, cx, cy, s):
    # the upper structure: a building with its top floor in gold
    d.rectangle([cx - 0.7 * s, cy - 0.3 * s, cx + 0.7 * s, cy + 0.85 * s],
                fill=WHITE)
    d.rectangle([cx - 0.7 * s, cy - 0.9 * s, cx + 0.7 * s, cy - 0.35 * s],
                fill=GOLD)
    for dy in (0.0, 0.4):
        for dx in (-0.4, 0.0, 0.4):
            d.rectangle([cx + (dx - 0.1) * s, cy + (dy - 0.1) * s,
                         cx + (dx + 0.1) * s, cy + (dy + 0.1) * s],
                        fill=NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_supralegal(d, cx, cy, s):
    # above the law: scales with an upward arrow
    scale(d, cx - 0.25 * s, cy + 0.1 * s, 0.7 * s)
    arrow_up(d, cx + 0.85 * s, cy + 0.35 * s, cy - 0.85 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_supramundane(d, cx, cy, s):
    # beyond the worldly: a globe with an arrow rising to the sky
    globe(d, cx - 0.15 * s, cy + 0.35 * s, 0.6 * s, SKY)
    arrow_up(d, cx - 0.15 * s, cy + 0.75 * s, cy - 0.85 * s, GOLD, w=7)
    _dot(d, cx + 0.85 * s, cy - 0.75 * s, 0.1 * s, WHITE)
    _dot(d, cx - 0.95 * s, cy - 0.75 * s, 0.09 * s, SKY)


def _w_suprapersonal(d, cx, cy, s):
    # beyond the individual: figures with a ring above them
    fig3(d, cx, cy + 0.35 * s, 0.7 * s)
    ring(d, cx, cy - 0.55 * s, 0.4 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_supraterrestrial(d, cx, cy, s):
    # beyond the earth: a globe with an arrow up to the moon
    globe(d, cx - 0.2 * s, cy + 0.35 * s, 0.6 * s, SKY)
    moon(d, cx + 0.85 * s, cy - 0.65 * s, 0.35 * s)
    arrow_up(d, cx + 0.35 * s, cy + 0.2 * s, cy - 0.85 * s, GOLD, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_suprathermal(d, cx, cy, s):
    # beyond hot: a flame with an upward arrow
    flame(d, cx - 0.15 * s, cy + 0.1 * s, 0.7 * s)
    arrow_up(d, cx + 0.85 * s, cy + 0.35 * s, cy - 0.85 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_supradural(d, cx, cy, s):
    # above the dura: a head outline with a gold layer on top
    d.ellipse([cx - 0.6 * s, cy - 0.55 * s, cx + 0.6 * s, cy + 0.65 * s],
              outline=WHITE, width=7)
    d.arc([cx - 0.75 * s, cy - 0.9 * s, cx + 0.75 * s, cy + 0.3 * s],
          180, 360, fill=GOLD, width=8)
    _dot(d, cx, cy + 0.05 * s, 0.1 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_suprahyoid(d, cx, cy, s):
    # above the hyoid bone: a head with a gold dot at the upper neck
    d.ellipse([cx - 0.55 * s, cy - 0.85 * s, cx + 0.55 * s, cy + 0.25 * s],
              outline=WHITE, width=7)
    d.rectangle([cx - 0.3 * s, cy + 0.25 * s, cx + 0.3 * s, cy + 0.9 * s],
                fill=WHITE)
    _dot(d, cx, cy + 0.1 * s, 0.12 * s, GOLD)
    arrow_up(d, cx + 0.85 * s, cy + 0.4 * s, cy - 0.7 * s, SKY, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_supramarginal(d, cx, cy, s):
    # above the margin: a brain edge arc with a gold dot above it
    d.arc([cx - 0.85 * s, cy - 0.6 * s, cx + 0.85 * s, cy + 0.9 * s],
          180, 360, fill=WHITE, width=8)
    d.line([(cx - 0.85 * s, cy + 0.15 * s), (cx + 0.85 * s, cy + 0.15 * s)],
           fill=WHITE, width=7)
    _dot(d, cx, cy - 0.85 * s, 0.12 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_supranasal(d, cx, cy, s):
    # above the nose: a nose triangle with a gold dot above it
    d.polygon([(cx - 0.3 * s, cy - 0.2 * s), (cx + 0.3 * s, cy - 0.2 * s),
               (cx, cy + 0.6 * s)], fill=WHITE)
    _dot(d, cx, cy - 0.55 * s, 0.12 * s, GOLD)
    d.arc([cx - 0.6 * s, cy - 0.85 * s, cx + 0.6 * s, cy + 0.05 * s],
          180, 360, fill=SKY, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_suprasellar(d, cx, cy, s):
    # above the saddle: a saddle curve with a gold dot above it
    d.arc([cx - 0.85 * s, cy - 0.7 * s, cx + 0.85 * s, cy + 0.7 * s],
          0, 180, fill=WHITE, width=8)
    d.line([(cx - 0.85 * s, cy), (cx + 0.85 * s, cy)], fill=GOLD, width=7)
    _dot(d, cx, cy - 0.85 * s, 0.12 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)

# ------------------------------------------------------------------ fore- video
def _w_foresee(d, cx, cy, s):
    # seeing ahead: an eye with a forward arrow
    eye(d, cx - 0.15 * s, cy - 0.1 * s, 0.7 * s, WHITE)
    arrow_right(d, cx + 0.35 * s, cx + 1.15 * s, cy - 0.75 * s, GOLD, w=7)
    sun(d, cx + 0.75 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_foreshadow(d, cx, cy, s):
    # a shadow cast ahead: a dark cloud ahead of a figure
    figure(d, cx - 0.55 * s, cy + 0.35 * s, 0.65 * s, WHITE)
    cloud(d, cx + 0.55 * s, cy - 0.5 * s, 0.45 * s, SKY)
    d.ellipse([cx + 0.15 * s, cy + 0.75 * s, cx + 1.0 * s, cy + 0.95 * s],
              fill=GOLD)
    arrow_right(d, cx - 0.1 * s, cx + 0.5 * s, cy - 0.75 * s, GOLD, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_forecast(d, cx, cy, s):
    # a weather forecast: a rain cloud over a forecast chart
    cloud(d, cx - 0.25 * s, cy - 0.55 * s, 0.6 * s, WHITE)
    for dx in (-0.55, -0.25, 0.05):
        drop(d, cx + dx * s, cy + 0.05 * s, 0.16 * s, SKY)
    for i, h in enumerate((0.3, 0.5, 0.4)):
        x0 = cx + 0.35 * s + i * 0.35 * s
        d.rectangle([x0, cy + 0.85 * s - h * s, x0 + 0.25 * s, cy + 0.85 * s],
                    fill=GOLD)
    sun(d, cx - 0.9 * s, cy - 0.85 * s, 0.25 * s)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


# ------------------------------------------------------------------ fore- added
def _w_forehead(d, cx, cy, s):
    # the front of the head: a head with a gold band at the forehead
    d.ellipse([cx - 0.6 * s, cy - 0.85 * s, cx + 0.6 * s, cy + 0.35 * s],
              outline=WHITE, width=7)
    d.rectangle([cx - 0.6 * s, cy - 0.55 * s, cx + 0.6 * s, cy - 0.25 * s],
                fill=GOLD)
    d.line([(cx - 0.4 * s, cy + 0.65 * s), (cx + 0.4 * s, cy + 0.65 * s)],
           fill=SKY, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_forefront(d, cx, cy, s):
    # the very front line: a flag planted at the front of a line
    d.line([(cx - 1.05 * s, cy + 0.5 * s), (cx + 1.05 * s, cy + 0.5 * s)],
           fill=WHITE, width=8)
    flag(d, cx + 0.55 * s, cy - 0.3 * s, 0.6 * s, GOLD)
    figure(d, cx - 0.55 * s, cy + 0.1 * s, 0.55 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_forearm(d, cx, cy, s):
    # the front of the arm: an arm with a gold band at the forearm
    d.line([(cx - 0.9 * s, cy - 0.5 * s), (cx + 0.6 * s, cy + 0.5 * s)],
           fill=WHITE, width=16)
    d.line([(cx - 0.1 * s, cy - 0.05 * s), (cx + 0.3 * s, cy + 0.25 * s)],
           fill=GOLD, width=18)
    d.ellipse([cx + 0.55 * s, cy + 0.4 * s, cx + 1.0 * s, cy + 0.85 * s],
              fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_foretell(d, cx, cy, s):
    # telling the future: a figure gazing into a crystal ball
    d.ellipse([cx - 0.55 * s, cy - 0.7 * s, cx + 0.55 * s, cy + 0.4 * s],
              outline=SKY, width=7)
    _dot(d, cx, cy - 0.15 * s, 0.12 * s, GOLD)
    d.line([(cx - 0.4 * s, cy + 0.4 * s), (cx + 0.4 * s, cy + 0.4 * s)],
           fill=GOLD, width=7)
    d.line([(cx, cy + 0.4 * s), (cx, cy + 0.9 * s)], fill=GOLD, width=7)
    figure(d, cx - 0.85 * s, cy + 0.55 * s, 0.45 * s, WHITE)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_forewarn(d, cx, cy, s):
    # warning beforehand: a sign board with a lightning bolt
    sign_board(d, cx - 0.2 * s, cy - 0.1 * s, 0.8 * s)
    _bolt(d, cx - 0.2 * s, cy - 0.1 * s, 0.4 * s, RED)
    arrow_right(d, cx + 0.45 * s, cx + 1.15 * s, cy - 0.7 * s, GOLD, w=6)
    figure(d, cx + 0.75 * s, cy + 0.6 * s, 0.45 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_foreground(d, cx, cy, s):
    # the front of the scene: a big figure in front of a small house
    house(d, cx + 0.55 * s, cy - 0.35 * s, 0.45 * s, SKY)
    tree(d, cx - 0.85 * s, cy - 0.3 * s, 0.4 * s)
    figure(d, cx - 0.1 * s, cy + 0.35 * s, 0.8 * s, WHITE)
    _smile(d, cx - 0.1 * s, cy + 0.35 * s, 0.8 * s)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_foremost(d, cx, cy, s):
    # first in importance: a crowned figure with the number 1
    figure(d, cx - 0.2 * s, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.25 * s, 0.75 * s)
    _crown(d, cx - 0.2 * s, cy - 0.6 * s, 0.5 * s)
    txt(d, cx + 0.8 * s, cy - 0.6 * s, '1', 52)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_forefather(d, cx, cy, s):
    # an ancestor: a family tree with a figure at its root
    tree(d, cx, cy - 0.35 * s, 0.6 * s)
    figure(d, cx, cy + 0.6 * s, 0.5 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_foreword(d, cx, cy, s):
    # the words at the front of a book: an open book with a front arrow
    book(d, cx - 0.15 * s, cy - 0.05 * s, 0.85 * s)
    arrow_right(d, cx - 1.05 * s, cx + 1.05 * s, cy - 0.85 * s, GOLD, w=6)
    _dot(d, cx + 0.9 * s, cy + 0.8 * s, 0.09 * s, SKY)


def _w_foreleg(d, cx, cy, s):
    # a front leg: a dog with its front leg marked in gold
    dog(d, cx, cy + 0.1 * s, 0.75 * s, WHITE)
    d.line([(cx - 0.55 * s, cy + 0.45 * s), (cx - 0.55 * s, cy + 0.85 * s)],
           fill=GOLD, width=9)
    arrow_right(d, cx - 1.05 * s, cx + 1.05 * s, cy - 0.8 * s, SKY, w=6)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_forefinger(d, cx, cy, s):
    # the pointing finger: a hand with one finger pointing ahead
    d.ellipse([cx - 0.45 * s, cy - 0.3 * s, cx + 0.15 * s, cy + 0.6 * s],
              fill=WHITE)
    d.line([(cx + 0.15 * s, cy - 0.1 * s), (cx + 1.0 * s, cy - 0.1 * s)],
           fill=WHITE, width=14)
    for dy in (0.2, 0.45):
        d.line([(cx + 0.15 * s, cy + dy * s), (cx + 0.65 * s, cy + dy * s)],
               fill=WHITE, width=12)
    arrow_right(d, cx + 0.55 * s, cx + 1.2 * s, cy - 0.1 * s, GOLD, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_foretaste(d, cx, cy, s):
    # a taste beforehand: a cup with a small drop rising to the mouth
    cup(d, cx - 0.25 * s, cy + 0.1 * s, 0.75 * s)
    drop(d, cx + 0.65 * s, cy - 0.55 * s, 0.25 * s, SKY)
    arrow_right(d, cx - 1.05 * s, cx + 1.05 * s, cy - 0.85 * s, GOLD, w=6)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, RED)


def _w_forebode(d, cx, cy, s):
    # a sign of trouble ahead: a dark cloud with a bolt over a figure
    cloud(d, cx - 0.1 * s, cy - 0.55 * s, 0.6 * s, SKY)
    _bolt(d, cx - 0.1 * s, cy - 0.1 * s, 0.4 * s, RED)
    figure(d, cx + 0.75 * s, cy + 0.55 * s, 0.5 * s, WHITE)
    _frown(d, cx + 0.75 * s, cy + 0.55 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_foregone(d, cx, cy, s):
    # already decided: a clock with a check over it
    clock(d, cx - 0.15 * s, cy - 0.05 * s, 0.7 * s)
    check(d, cx + 0.8 * s, cy - 0.6 * s, 0.35 * s)
    arrow_right(d, cx - 1.05 * s, cx + 1.05 * s, cy + 0.85 * s, GOLD, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_foreman(d, cx, cy, s):
    # the boss of the workers: a figure in a hard hat + megaphone
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.25 * s, 0.7 * s)
    half_disc(d, cx - 0.3 * s, cy - 0.45 * s, 0.45 * s, GOLD)
    megaphone(d, cx + 0.75 * s, cy - 0.35 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_foredeck(d, cx, cy, s):
    # the front deck: a ship with its front deck in gold
    ship(d, cx - 0.1 * s, cy + 0.1 * s, 0.8 * s)
    d.rectangle([cx + 0.35 * s, cy - 0.35 * s, cx + 1.0 * s, cy - 0.05 * s],
                fill=GOLD)
    arrow_right(d, cx - 1.05 * s, cx + 1.05 * s, cy - 0.8 * s, SKY, w=6)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_forenoon(d, cx, cy, s):
    # the morning: a rising sun + a clock
    sun(d, cx - 0.45 * s, cy - 0.35 * s, 0.45 * s)
    clock(d, cx + 0.55 * s, cy + 0.15 * s, 0.5 * s)
    arrow_up(d, cx - 0.45 * s, cy + 0.35 * s, cy - 0.75 * s, GOLD, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_forepart(d, cx, cy, s):
    # the front part: a box with its front half in gold
    d.rectangle([cx - 0.9 * s, cy - 0.7 * s, cx - 0.05 * s, cy + 0.7 * s],
                fill=GOLD)
    d.rectangle([cx - 0.05 * s, cy - 0.7 * s, cx + 0.9 * s, cy + 0.7 * s],
                outline=WHITE, width=7)
    arrow_right(d, cx - 1.05 * s, cx + 1.05 * s, cy - 0.9 * s, SKY, w=6)
    _dot(d, cx, cy + 0.95 * s, 0.09 * s, RED)


def _w_forequarter(d, cx, cy, s):
    # the front quarter: a circle with one quarter in gold
    d.ellipse([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
              outline=WHITE, width=7)
    d.pieslice([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
               180, 270, fill=GOLD)
    d.line([(cx, cy - 0.85 * s), (cx, cy + 0.85 * s)], fill=NAVY, width=5)
    d.line([(cx - 0.85 * s, cy), (cx + 0.85 * s, cy)], fill=NAVY, width=5)
    _dot(d, cx - 0.5 * s, cy - 0.5 * s, 0.1 * s, WHITE)

# ------------------------------------------------------------------ bio- video
def _w_biodiversity(d, cx, cy, s):
    # many kinds of life: a fish, a tree, a butterfly and a figure
    fish(d, cx - 0.65 * s, cy - 0.45 * s, 0.45 * s, SKY)
    tree(d, cx + 0.6 * s, cy - 0.45 * s, 0.45 * s)
    _butterfly(d, cx - 0.55 * s, cy + 0.5 * s, 0.4 * s)
    figure(d, cx + 0.6 * s, cy + 0.5 * s, 0.45 * s, WHITE)
    _smile(d, cx + 0.6 * s, cy + 0.5 * s, 0.45 * s)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_biodegradable(d, cx, cy, s):
    # broken down by nature: a leaf falling to the soil, a sprout rising
    d.ellipse([cx - 0.75 * s, cy - 0.85 * s, cx - 0.25 * s, cy - 0.35 * s],
              fill=GREEN)
    arrow_down(d, cx - 0.5 * s, cy - 0.3 * s, cy + 0.45 * s, GOLD, w=6)
    d.line([(cx - 1.0 * s, cy + 0.55 * s), (cx + 1.0 * s, cy + 0.55 * s)],
           fill=WHITE, width=7)
    sprout(d, cx + 0.5 * s, cy + 0.15 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_biomimicry(d, cx, cy, s):
    # script v4: lotus leaf with drops -> gold arrow -> artificial
    # surface that repels drops
    _lotus(d, cx - 0.65 * s, cy - 0.25 * s, 0.45 * s)
    drop(d, cx - 0.8 * s, cy - 0.7 * s, 0.16 * s, SKY)
    drop(d, cx - 0.45 * s, cy - 0.75 * s, 0.14 * s, SKY)
    arrow_right(d, cx - 0.1 * s, cx + 0.3 * s, cy - 0.25 * s, GOLD, w=7)
    d.rectangle([cx + 0.45 * s, cy - 0.5 * s, cx + 1.05 * s, cy + 0.5 * s],
                fill=WHITE)
    d.line([(cx + 0.45 * s, cy - 0.5 * s), (cx + 1.05 * s, cy + 0.5 * s)],
           fill=SKY, width=6)
    drop(d, cx + 0.75 * s, cy - 0.75 * s, 0.16 * s, SKY)
    _dot(d, cx + 0.75 * s, cy + 0.75 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ bio- added
def _w_biology(d, cx, cy, s):
    # the study of life: a book + a sprout + a fish
    book(d, cx - 0.2 * s, cy + 0.15 * s, 0.8 * s)
    sprout(d, cx - 0.55 * s, cy - 0.65 * s, 0.4 * s)
    fish(d, cx + 0.75 * s, cy - 0.6 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_biography(d, cx, cy, s):
    # a life written down: a book + a figure
    book(d, cx - 0.25 * s, cy - 0.1 * s, 0.8 * s)
    figure(d, cx + 0.7 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    _smile(d, cx + 0.7 * s, cy + 0.35 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_biomass(d, cx, cy, s):
    # living matter as fuel: a tree + a bolt of energy
    tree(d, cx - 0.35 * s, cy + 0.1 * s, 0.7 * s)
    _bolt(d, cx + 0.7 * s, cy - 0.3 * s, 0.5 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_biome(d, cx, cy, s):
    # a large life zone: a globe with a tree and the sun
    globe(d, cx, cy + 0.15 * s, 0.7 * s, SKY)
    tree(d, cx - 0.35 * s, cy + 0.15 * s, 0.4 * s)
    sun(d, cx + 0.75 * s, cy - 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_biosphere(d, cx, cy, s):
    # the sphere of life: a globe in a gold ring with a sprout
    globe(d, cx, cy + 0.1 * s, 0.65 * s, SKY)
    ring(d, cx, cy + 0.1 * s, 0.95 * s, GOLD, 7)
    sprout(d, cx + 0.8 * s, cy + 0.6 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_biopsy(d, cx, cy, s):
    # a small piece taken to look at: a magnifier over a tissue dot
    mag(d, cx - 0.2 * s, cy - 0.2 * s, 0.7 * s)
    _dot(d, cx - 0.2 * s, cy - 0.2 * s, 0.14 * s, RED)
    drop(d, cx + 0.8 * s, cy + 0.6 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_biotech(d, cx, cy, s):
    # life + technology: a gear with a sprout
    gear(d, cx - 0.15 * s, cy - 0.05 * s, 0.7 * s)
    sprout(d, cx + 0.7 * s, cy + 0.5 * s, 0.4 * s)
    _bolt(d, cx + 0.75 * s, cy - 0.65 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_biofuel(d, cx, cy, s):
    # fuel from life: a bottle + a flame + a leaf
    bottle(d, cx - 0.3 * s, cy - 0.05 * s, 0.75 * s, GREEN)
    flame(d, cx + 0.7 * s, cy - 0.5 * s, 0.35 * s)
    d.ellipse([cx + 0.5 * s, cy + 0.5 * s, cx + 1.0 * s, cy + 0.85 * s],
              fill=GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_biopic(d, cx, cy, s):
    # a life on film: a TV with a figure on screen
    tv(d, cx - 0.15 * s, cy - 0.1 * s, 0.85 * s)
    figure(d, cx - 0.15 * s, cy - 0.1 * s, 0.45 * s, SKY)
    _smile(d, cx - 0.15 * s, cy - 0.1 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_biohazard(d, cx, cy, s):
    # a biological danger: a warning triangle + three dots
    d.polygon([(cx, cy - 0.9 * s), (cx + 0.95 * s, cy + 0.7 * s),
               (cx - 0.95 * s, cy + 0.7 * s)], outline=GOLD, width=8)
    _dot(d, cx, cy - 0.25 * s, 0.13 * s, RED)
    _dot(d, cx - 0.35 * s, cy + 0.35 * s, 0.13 * s, RED)
    _dot(d, cx + 0.35 * s, cy + 0.35 * s, 0.13 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_biometrics(d, cx, cy, s):
    # measuring the body: a fingerprint of arcs + a check
    for r in (0.35, 0.6, 0.85):
        d.arc([cx - 0.2 * s - r * s, cy - 0.2 * s - r * s,
               cx - 0.2 * s + r * s, cy - 0.2 * s + r * s],
              200, 340, fill=WHITE, width=6)
    check(d, cx + 0.8 * s, cy + 0.6 * s, 0.32 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_bionics(d, cx, cy, s):
    # life joined to machines: a figure + a gear + a bolt
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.7 * s, WHITE)
    gear(d, cx + 0.65 * s, cy - 0.45 * s, 0.4 * s, GOLD)
    _bolt(d, cx + 0.65 * s, cy + 0.55 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_bioluminescent(d, cx, cy, s):
    # living light: a glowing fish with gold dots around it
    fish(d, cx, cy + 0.1 * s, 0.7 * s, SKY)
    _dot(d, cx - 0.85 * s, cy - 0.7 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.85 * s, cy - 0.7 * s, 0.1 * s, GOLD)
    _dot(d, cx - 0.95 * s, cy + 0.5 * s, 0.08 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.5 * s, 0.08 * s, GOLD)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_biochemistry(d, cx, cy, s):
    # the chemistry of life: a flask + a sprout
    bottle(d, cx - 0.3 * s, cy - 0.05 * s, 0.75 * s, SKY)
    sprout(d, cx + 0.7 * s, cy + 0.45 * s, 0.4 * s)
    _dot(d, cx + 0.85 * s, cy - 0.75 * s, 0.1 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_bioethics(d, cx, cy, s):
    # right and wrong in life science: scales + a heart
    scale(d, cx - 0.3 * s, cy - 0.05 * s, 0.7 * s)
    heart(d, cx + 0.7 * s, cy - 0.5 * s, 0.4 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_bioweapon(d, cx, cy, s):
    # life used as a weapon: a bottle crossed out
    bottle(d, cx - 0.15 * s, cy - 0.05 * s, 0.8 * s, GREEN)
    redx(d, cx - 0.15 * s, cy - 0.05 * s, 0.6 * s, RED, 12)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_biogeography(d, cx, cy, s):
    # where life lives: a globe with a tree and map lines
    globe(d, cx, cy + 0.1 * s, 0.7 * s, SKY)
    tree(d, cx - 0.35 * s, cy + 0.1 * s, 0.4 * s)
    d.line([(cx + 0.2 * s, cy - 0.4 * s), (cx + 0.6 * s, cy - 0.1 * s),
            (cx + 0.3 * s, cy + 0.3 * s)], fill=GOLD, width=6)
    _dot(d, cx + 0.6 * s, cy - 0.1 * s, 0.1 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_biofilm(d, cx, cy, s):
    # a thin living layer: stacked sheets with tiny dots
    for i, dy in enumerate((-0.4, 0.05, 0.5)):
        c = (WHITE, SKY, GOLD)[i]
        d.rounded_rectangle([cx - 0.9 * s, cy + (dy - 0.18) * s,
                             cx + 0.9 * s, cy + (dy + 0.18) * s],
                            radius=int(0.1 * s), fill=c)
    _dot(d, cx - 0.4 * s, cy - 0.4 * s, 0.09 * s, RED)
    _dot(d, cx + 0.3 * s, cy + 0.05 * s, 0.09 * s, RED)
    _dot(d, cx - 0.1 * s, cy + 0.5 * s, 0.09 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_biorhythm(d, cx, cy, s):
    # the body's natural cycle: a sine wave + sun and moon
    pts = []
    for k in range(25):
        t = k / 24
        x = cx - 1.0 * s + t * 2.0 * s
        y = cy + 0.3 * s * math.sin(t * math.pi * 2)
        pts.append((x, y))
    d.line(pts, fill=GOLD, width=7, joint='curve')
    sun(d, cx - 0.8 * s, cy - 0.7 * s, 0.28 * s)
    moon(d, cx + 0.8 * s, cy - 0.7 * s, 0.28 * s)
    _dot(d, cx, cy + 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ prefix thumbnails
def _p_prefix_pre1_pseudo(d, cx, cy, s):
    """pseudo- thumbnail: false — a mask."""
    _mask(d, cx, cy - 0.1 * s, 0.8 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_pre1_retro(d, cx, cy, s):
    """retro- thumbnail: backward — a big backward arrow + clock."""
    arrow_left(d, cx + 1.2 * s, cx - 1.05 * s, cy - 0.2 * s, GOLD, w=10)
    clock(d, cx + 0.75 * s, cy + 0.6 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _p_prefix_pre1_supra(d, cx, cy, s):
    """supra- thumbnail: above — a big upward arrow over a globe."""
    globe(d, cx, cy + 0.45 * s, 0.55 * s, SKY)
    arrow_up(d, cx, cy + 0.35 * s, cy - 0.95 * s, GOLD, w=10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _p_prefix_pre1_fore(d, cx, cy, s):
    """fore- thumbnail: ahead — a big forward arrow + eye."""
    eye(d, cx - 0.45 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    arrow_right(d, cx - 0.2 * s, cx + 1.2 * s, cy - 0.55 * s, GOLD, w=10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_pre1_bio(d, cx, cy, s):
    """bio- thumbnail: life — a sprout + a fish."""
    sprout(d, cx - 0.4 * s, cy - 0.2 * s, 0.6 * s)
    fish(d, cx + 0.55 * s, cy + 0.45 * s, 0.5 * s, SKY)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ registry
PICTOS = {
    'pseudonym': _w_pseudonym, 'pseudoscience': _w_pseudoscience,
    'pseudocode': _w_pseudocode, 'pseudo-event': _w_pseudo_event,
    'pseudo-intellectual': _w_pseudo_intellectual,
    'pseudoclassic': _w_pseudoclassic,
    'pseudepigrapha': _w_pseudepigrapha, 'pseudocarp': _w_pseudocarp,
    'pseudomorph': _w_pseudomorph, 'pseudonymity': _w_pseudonymity,
    'pseudopodia': _w_pseudopodia, 'pseudoscorpion': _w_pseudoscorpion,
    'pseudotumor': _w_pseudotumor, 'pseudovector': _w_pseudovector,
    'pseudoword': _w_pseudoword, 'pseudocyesis': _w_pseudocyesis,
    'pseudoclass': _w_pseudoclass, 'pseudogene': _w_pseudogene,
    'pseudomembrane': _w_pseudomembrane,
    'pseudoparenchyma': _w_pseudoparenchyma,
    'pseudosymmetry': _w_pseudosymmetry, 'pseudocroup': _w_pseudocroup,
    'retrospective': _w_retrospective, 'retrograde': _w_retrograde,
    'retrofit': _w_retrofit, 'retrospect': _w_retrospect,
    'retroactive': _w_retroactive, 'retrocognition': _w_retrocognition,
    'retroflex': _w_retroflex, 'retrofire': _w_retrofire,
    'retroflection': _w_retroflection,
    'retrograde-amnesia': _w_retrograde_amnesia,
    'retroinfection': _w_retroinfection, 'retromingent': _w_retromingent,
    'retroperitoneal': _w_retroperitoneal,
    'retroreflector': _w_retroreflector, 'retrorocket': _w_retrorocket,
    'retrosigmoid': _w_retrosigmoid,
    'retrospectively': _w_retrospectively, 'retroversion': _w_retroversion,
    'retroviral': _w_retroviral, 'retrovirus': _w_retrovirus,
    'supersonic': _w_supersonic, 'supranational': _w_supranational,
    'supramolecular': _w_supramolecular,
    'suprasegmental': _w_suprasegmental, 'suprarenal': _w_suprarenal,
    'supraorbital': _w_supraorbital, 'supraglottic': _w_supraglottic,
    'supraspinal': _w_supraspinal, 'supraliminal': _w_supraliminal,
    'supramaximal': _w_supramaximal, 'suprapubic': _w_suprapubic,
    'suprascapular': _w_suprascapular,
    'suprastructural': _w_suprastructural, 'supralegal': _w_supralegal,
    'supramundane': _w_supramundane, 'suprapersonal': _w_suprapersonal,
    'supraterrestrial': _w_supraterrestrial,
    'suprathermal': _w_suprathermal, 'supradural': _w_supradural,
    'suprahyoid': _w_suprahyoid, 'supramarginal': _w_supramarginal,
    'supranasal': _w_supranasal, 'suprasellar': _w_suprasellar,
    'foresee': _w_foresee, 'foreshadow': _w_foreshadow,
    'forecast': _w_forecast, 'forehead': _w_forehead,
    'forefront': _w_forefront, 'forearm': _w_forearm,
    'foretell': _w_foretell, 'forewarn': _w_forewarn,
    'foreground': _w_foreground, 'foremost': _w_foremost,
    'forefather': _w_forefather, 'foreword': _w_foreword,
    'foreleg': _w_foreleg, 'forefinger': _w_forefinger,
    'foretaste': _w_foretaste, 'forebode': _w_forebode,
    'foregone': _w_foregone, 'foreman': _w_foreman,
    'foredeck': _w_foredeck, 'forenoon': _w_forenoon,
    'forepart': _w_forepart, 'forequarter': _w_forequarter,
    'biodiversity': _w_biodiversity, 'biodegradable': _w_biodegradable,
    'biomimicry': _w_biomimicry, 'biology': _w_biology,
    'biography': _w_biography, 'biomass': _w_biomass,
    'biome': _w_biome, 'biosphere': _w_biosphere, 'biopsy': _w_biopsy,
    'biotech': _w_biotech, 'biofuel': _w_biofuel, 'biopic': _w_biopic,
    'biohazard': _w_biohazard, 'biometrics': _w_biometrics,
    'bionics': _w_bionics, 'bioluminescent': _w_bioluminescent,
    'biochemistry': _w_biochemistry, 'bioethics': _w_bioethics,
    'bioweapon': _w_bioweapon, 'biogeography': _w_biogeography,
    'biofilm': _w_biofilm, 'biorhythm': _w_biorhythm,
    'prefix-pre1-pseudo': _p_prefix_pre1_pseudo,
    'prefix-pre1-retro': _p_prefix_pre1_retro,
    'prefix-pre1-supra': _p_prefix_pre1_supra,
    'prefix-pre1-fore': _p_prefix_pre1_fore,
    'prefix-pre1-bio': _p_prefix_pre1_bio,
}
