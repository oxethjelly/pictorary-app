#!/usr/bin/env python3
"""Pictograms for Pictorary v1.10.0 — Batch 5 prefixes intra-, macro-,
mega- (Group B2: 66 words + 3 thumbnails).

Style: same flat pictogram style as picto_v18 (navy + gold/white/sky/
red/green/orange, faceless, no busy background). Reuses picto_v12's
helpers and the video module's primitives (P.*). Text inside pictures
is numbers / unit symbols only. NO star shape anywhere (user decision
2026-12-23 「星はなくそう」): the star() helper is not imported.

Meanings follow data.json v1.10.0 packs pre1-intra (22), pre1-macro
(21), pre1-mega (23), with tools/batch5-run2-decisions.md applied:
- intrapersonal = 「自己内の」 (not 「対話的な」).
- macro- vs mega- distinction: macro- = a big overall picture / a
  long thing (wide lens, long chain, large-scale view); mega- = a
  gigantic thing, orders of magnitude bigger (towering buildings,
  giant wave, huge animal next to a tiny figure for scale).
- megastar = 「大スター」 is drawn as a figure on a stage under a
  spotlight — no star shape.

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
arrow_right = V.arrow_right
arrow_up = V.arrow_up
arrow_down = V.arrow_down
coin = V.coin
waves = V.waves
wind_lines = V.wind_lines
cloud = V.cloud
boat = V.boat
tree = V.tree
dog = V.dog
ship = V.ship
plane = V.plane
shield = V.shield
check = V.check
music_note = V.music_note
book = V.book
target = V.target
box = V.box
sign_board = V.sign_board
clock = V.clock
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
calendar = P.calendar
ruler = P.ruler
fish = P.fish
pencil = P.pencil
sprout = P.sprout
bulb = P.bulb
eye = P.eye
bag = P.bag
phone = V.phone
photo = V.photo
house = V.house
clipboard = V.clipboard
fig2 = V.fig2
fig3 = V.fig3
envelope = V.envelope
doc = V.doc
gear = V.gear
drop = V.drop
flame = V.flame
cup = V.cup
bottle = V.bottle
ring = V.ring
redx = V.redx
mag = V.mag
bridge = V.bridge
road_h = V.road_h
car = V.car
scale = V.scale
lock = V.lock


# ------------------------------------------------------------------ local helpers
def _dot(d, cx, cy, r, color=GOLD):
    """Small filled accent dot (replaces star accents)."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


def _smile(d, cx, cy, s, color=NAVY):
    d.arc([cx - 0.13 * s, cy - 0.68 * s, cx + 0.13 * s, cy - 0.42 * s],
          start=0, end=180, fill=color, width=5)


def _frown(d, cx, cy, s, color=NAVY):
    d.arc([cx - 0.13 * s, cy - 0.62 * s, cx + 0.13 * s, cy - 0.36 * s],
          start=180, end=360, fill=color, width=5)


def _frame(d, cx, cy, s, color=GOLD, w=8):
    """Gold rounded frame: the 'within' container for intra- words."""
    d.rounded_rectangle([cx - 1.0 * s, cy - 0.9 * s, cx + 1.0 * s,
                         cy + 0.9 * s], radius=int(0.15 * s),
                        outline=color, width=w)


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


def _molecule(d, cx, cy, s, n=3, color=SKY, dot_color=GOLD):
    """n dots joined in a row: a molecule chain."""
    xs = [cx - 0.7 * s + i * (1.4 * s / (n - 1)) for i in range(n)]
    for i in range(n - 1):
        d.line([(xs[i], cy), (xs[i + 1], cy)], fill=color, width=6)
    for x in xs:
        _dot(d, x, cy, 0.16 * s, dot_color)


def _layers(d, cx, cy, s):
    """Three stacked skin / ground layers."""
    for i, c in enumerate((GOLD, WHITE, SKY)):
        y0 = cy - 0.6 * s + i * 0.42 * s
        d.rounded_rectangle([cx - 0.95 * s, y0, cx + 0.95 * s, y0 + 0.36 * s],
                            radius=int(0.08 * s), fill=c)


def _chip(d, cx, cy, s):
    """A square data chip with pins (for megabyte)."""
    d.rectangle([cx - 0.6 * s, cy - 0.6 * s, cx + 0.6 * s, cy + 0.6 * s],
                fill=WHITE)
    d.rectangle([cx - 0.35 * s, cy - 0.35 * s, cx + 0.35 * s, cy + 0.35 * s],
                fill=GOLD)
    for dx in (-0.4, 0.0, 0.4):
        d.line([(cx + dx * s, cy - 0.85 * s), (cx + dx * s, cy - 0.6 * s)],
               fill=SKY, width=6)
        d.line([(cx + dx * s, cy + 0.6 * s), (cx + dx * s, cy + 0.85 * s)],
               fill=SKY, width=6)


def _capsule(d, cx, cy, s, c1=WHITE, c2=RED):
    """A big pill capsule, tilted slightly."""
    d.rounded_rectangle([cx - 0.85 * s, cy - 0.35 * s, cx + 0.85 * s,
                         cy + 0.35 * s], radius=int(0.35 * s), fill=c1)
    d.rectangle([cx, cy - 0.35 * s, cx + 0.85 * s, cy + 0.35 * s],
                fill=c2)
    d.rounded_rectangle([cx - 0.85 * s, cy - 0.35 * s, cx + 0.85 * s,
                         cy + 0.35 * s], radius=int(0.35 * s), outline=GOLD,
                        width=6)


def _tower(d, cx, cy, s):
    """A radio tower: triangle mast + signal arcs (for megahertz)."""
    d.polygon([(cx - 0.5 * s, cy + 0.9 * s), (cx + 0.5 * s, cy + 0.9 * s),
               (cx, cy - 0.7 * s)], outline=WHITE, width=7)
    d.line([(cx - 0.5 * s, cy + 0.9 * s), (cx + 0.5 * s, cy + 0.9 * s)],
           fill=WHITE, width=7)
    _dot(d, cx, cy - 0.7 * s, 0.12 * s, RED)
    for r in (0.45, 0.7):
        d.arc([cx - r * s, cy - 0.7 * s - r * s, cx + r * s,
               cy - 0.7 * s + r * s], 200, 340, fill=GOLD, width=6)


def _stone(d, cx, cy, s, color=WHITE):
    """A giant standing stone (megalith): rounded-top slab."""
    d.pieslice([cx - 0.6 * s, cy - 0.95 * s, cx + 0.6 * s, cy + 0.3 * s],
               180, 360, fill=color)
    d.rectangle([cx - 0.6 * s, cy - 0.3 * s, cx + 0.6 * s, cy + 0.95 * s],
                fill=color)


# ------------------------------------------------------------------ intra- video
def _w_intramural(d, cx, cy, s):
    # inside the school walls: a school building inside a gold frame
    _frame(d, cx, cy, s)
    house(d, cx - 0.15 * s, cy + 0.15 * s, 0.65 * s, WHITE)
    flag(d, cx + 0.6 * s, cy - 0.25 * s, 0.45 * s, GOLD)
    _dot(d, cx - 0.85 * s, cy - 0.7 * s, 0.09 * s, SKY)


def _w_intranet(d, cx, cy, s):
    # the net inside: a network grid inside a gold frame
    _frame(d, cx, cy, s)
    net_grid(d, cx, cy + 0.05 * s, 0.7 * s, SKY)
    _dot(d, cx, cy + 0.05 * s, 0.14 * s, GOLD)
    lock(d, cx + 0.75 * s, cy - 0.65 * s, 0.3 * s)


def _w_intravenous(d, cx, cy, s):
    # into a vein: a drip bag, a tube running down to an arm
    bottle(d, cx - 0.6 * s, cy - 0.55 * s, 0.55 * s, SKY)
    d.line([(cx - 0.6 * s, cy - 0.05 * s), (cx - 0.6 * s, cy + 0.35 * s)],
           fill=GOLD, width=6)
    d.line([(cx - 0.6 * s, cy + 0.35 * s), (cx + 0.35 * s, cy + 0.35 * s)],
           fill=GOLD, width=6)
    figure(d, cx + 0.55 * s, cy + 0.35 * s, 0.6 * s, WHITE)
    drop(d, cx - 0.6 * s, cy + 0.65 * s, 0.22 * s, SKY)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


# ------------------------------------------------------------------ intra- added
def _w_intracardiac(d, cx, cy, s):
    # inside the heart: a heart inside a gold frame
    _frame(d, cx, cy, s)
    heart(d, cx, cy + 0.05 * s, 0.65 * s, RED)
    _dot(d, cx - 0.85 * s, cy - 0.7 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.85 * s, cy - 0.7 * s, 0.09 * s, SKY)


def _w_intracellular(d, cx, cy, s):
    # inside a cell: a ring (cell wall) with a nucleus dot inside
    _frame(d, cx, cy, s)
    ring(d, cx, cy + 0.05 * s, 0.6 * s, SKY, 8)
    _dot(d, cx, cy + 0.05 * s, 0.2 * s, GOLD)
    _dot(d, cx + 0.45 * s, cy - 0.35 * s, 0.08 * s, RED)


def _w_intracranial(d, cx, cy, s):
    # inside the skull: a head outline with dots (brain) inside
    _frame(d, cx, cy, s)
    ring(d, cx, cy + 0.05 * s, 0.62 * s, WHITE, 8)
    _dot(d, cx - 0.2 * s, cy - 0.15 * s, 0.12 * s, GOLD)
    _dot(d, cx + 0.2 * s, cy + 0.05 * s, 0.12 * s, SKY)
    _dot(d, cx, cy + 0.3 * s, 0.1 * s, RED)


def _w_intraday(d, cx, cy, s):
    # within the day: sun + clock inside a gold frame
    _frame(d, cx, cy, s)
    sun(d, cx - 0.45 * s, cy - 0.35 * s, 0.35 * s)
    clock(d, cx + 0.35 * s, cy + 0.2 * s, 0.45 * s)
    arrow_right(d, cx - 0.8 * s, cx + 0.8 * s, cy + 0.75 * s, GOLD, w=6)


def _w_intradepartmental(d, cx, cy, s):
    # inside one department: a building split into rooms, one marked
    _frame(d, cx, cy, s)
    d.rectangle([cx - 0.6 * s, cy - 0.55 * s, cx + 0.6 * s, cy + 0.55 * s],
                fill=WHITE)
    for dx in (-0.2, 0.2):
        d.line([(cx + dx * s, cy - 0.55 * s), (cx + dx * s, cy + 0.55 * s)],
               fill=NAVY, width=5)
    d.rectangle([cx - 0.6 * s, cy - 0.55 * s, cx - 0.2 * s, cy - 0.05 * s],
                fill=GOLD)
    _dot(d, cx + 0.4 * s, cy + 0.3 * s, 0.1 * s, RED)


def _w_intradermal(d, cx, cy, s):
    # inside the skin: layers with a needle line going into the top one
    _layers(d, cx, cy + 0.15 * s, 0.9 * s)
    d.line([(cx - 0.5 * s, cy - 0.85 * s), (cx + 0.1 * s, cy - 0.25 * s)],
           fill=RED, width=7)
    _dot(d, cx + 0.1 * s, cy - 0.25 * s, 0.1 * s, RED)
    _dot(d, cx + 0.9 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_intragenerational(d, cx, cy, s):
    # within one generation: three same-size figures + a two-way arrow
    _frame(d, cx, cy, s)
    fig3(d, cx, cy + 0.3 * s, 0.6 * s)
    arrow_both(d, cx - 0.7 * s, cx + 0.7 * s, cy - 0.6 * s, GOLD, w=6)


def _w_intragroup(d, cx, cy, s):
    # inside one group: figures ringed together
    ring(d, cx, cy + 0.1 * s, 0.85 * s, GOLD, 8)
    fig3(d, cx, cy + 0.25 * s, 0.6 * s)
    _dot(d, cx, cy - 0.85 * s, 0.1 * s, SKY)


def _w_intramolecular(d, cx, cy, s):
    # inside a molecule: a chain of joined dots inside a frame
    _frame(d, cx, cy, s)
    _molecule(d, cx, cy + 0.05 * s, 0.8 * s, n=4)
    _dot(d, cx - 0.85 * s, cy - 0.7 * s, 0.09 * s, RED)


def _w_intramuscular(d, cx, cy, s):
    # inside a muscle: an arm bar with a red core running through it
    _frame(d, cx, cy, s)
    d.rounded_rectangle([cx - 0.7 * s, cy - 0.25 * s, cx + 0.7 * s,
                         cy + 0.25 * s], radius=int(0.25 * s), fill=WHITE)
    d.rounded_rectangle([cx - 0.55 * s, cy - 0.1 * s, cx + 0.55 * s,
                         cy + 0.1 * s], radius=int(0.1 * s), fill=RED)
    figure(d, cx + 0.75 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 0.85 * s, cy - 0.7 * s, 0.09 * s, GOLD)


def _w_intranational(d, cx, cy, s):
    # inside one country: a globe with a flag planted inside a frame
    _frame(d, cx, cy, s)
    globe(d, cx - 0.1 * s, cy + 0.15 * s, 0.55 * s, SKY)
    flag(d, cx + 0.6 * s, cy - 0.35 * s, 0.45 * s, GOLD)
    _dot(d, cx - 0.85 * s, cy - 0.7 * s, 0.09 * s, RED)


def _w_intraocular(d, cx, cy, s):
    # inside the eye: an eye with a gold pupil dot at its centre
    _frame(d, cx, cy, s)
    eye(d, cx, cy + 0.05 * s, 0.7 * s, WHITE)
    _dot(d, cx, cy + 0.05 * s, 0.16 * s, GOLD)
    _dot(d, cx + 0.85 * s, cy - 0.7 * s, 0.09 * s, SKY)


def _w_intraparty(d, cx, cy, s):
    # inside one party: a flag + two figures inside a frame
    _frame(d, cx, cy, s)
    flag(d, cx, cy - 0.45 * s, 0.5 * s, GOLD)
    fig2(d, cx, cy + 0.45 * s, 0.55 * s)
    _dot(d, cx - 0.85 * s, cy - 0.7 * s, 0.09 * s, RED)


def _w_intrapersonal(d, cx, cy, s):
    # inside oneself: a figure thinking of its own heart
    figure(d, cx - 0.45 * s, cy + 0.35 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.35 * s, 0.65 * s)
    _bubble(d, cx + 0.5 * s, cy - 0.45 * s, 0.45 * s)
    heart(d, cx + 0.5 * s, cy - 0.45 * s, 0.22 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_intraschool(d, cx, cy, s):
    # inside one school: a schoolhouse inside a gold frame
    _frame(d, cx, cy, s)
    house(d, cx, cy + 0.15 * s, 0.65 * s, WHITE)
    book(d, cx + 0.65 * s, cy - 0.5 * s, 0.35 * s)
    _dot(d, cx - 0.85 * s, cy - 0.7 * s, 0.09 * s, SKY)


def _w_intraspecific(d, cx, cy, s):
    # within one species: two same fish swimming together in a frame
    _frame(d, cx, cy, s)
    fish(d, cx - 0.4 * s, cy - 0.25 * s, 0.5 * s, SKY)
    fish(d, cx + 0.4 * s, cy + 0.35 * s, 0.5 * s, SKY)
    _dot(d, cx, cy - 0.75 * s, 0.09 * s, GOLD)


def _w_intrastate(d, cx, cy, s):
    # inside one state: a map outline with an inner border + a flag
    _frame(d, cx, cy, s)
    d.rounded_rectangle([cx - 0.6 * s, cy - 0.55 * s, cx + 0.6 * s,
                         cy + 0.55 * s], radius=int(0.12 * s),
                        outline=WHITE, width=7)
    d.rounded_rectangle([cx - 0.3 * s, cy - 0.28 * s, cx + 0.3 * s,
                         cy + 0.28 * s], radius=int(0.08 * s),
                        outline=GOLD, width=6)
    flag(d, cx + 0.55 * s, cy - 0.55 * s, 0.35 * s, RED)
    _dot(d, cx - 0.85 * s, cy - 0.7 * s, 0.09 * s, SKY)


def _w_intrauterine(d, cx, cy, s):
    # inside the womb: a big circle holding one small dot
    ring(d, cx, cy + 0.05 * s, 0.8 * s, WHITE, 8)
    _dot(d, cx, cy + 0.05 * s, 0.22 * s, GOLD)
    _dot(d, cx + 0.4 * s, cy - 0.35 * s, 0.09 * s, RED)
    _dot(d, cx - 0.85 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_intravascular(d, cx, cy, s):
    # inside a blood vessel: a tube with drops flowing through it
    d.line([(cx - 1.0 * s, cy - 0.35 * s), (cx + 1.0 * s, cy - 0.35 * s)],
           fill=WHITE, width=8)
    d.line([(cx - 1.0 * s, cy + 0.35 * s), (cx + 1.0 * s, cy + 0.35 * s)],
           fill=WHITE, width=8)
    drop(d, cx - 0.4 * s, cy, 0.22 * s, RED)
    drop(d, cx + 0.4 * s, cy, 0.22 * s, RED)
    arrow_right(d, cx - 0.9 * s, cx + 0.9 * s, cy - 0.75 * s, GOLD, w=6)

# ------------------------------------------------------------------ macro- video
def _w_macrobiotic(d, cx, cy, s):
    # a long life: a sprout growing along a long gold line, sun above
    sprout(d, cx - 0.5 * s, cy + 0.1 * s, 0.7 * s)
    d.line([(cx - 1.0 * s, cy + 0.75 * s), (cx + 1.0 * s, cy + 0.75 * s)],
           fill=GOLD, width=7)
    arrow_right(d, cx + 0.1 * s, cx + 1.05 * s, cy + 0.75 * s, GOLD, w=7)
    sun(d, cx + 0.75 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 0.95 * s, cy - 0.7 * s, 0.09 * s, SKY)


def _w_macrocosm(d, cx, cy, s):
    # the great universe: a big globe ringed like a planet
    globe(d, cx, cy + 0.05 * s, 0.65 * s, SKY)
    ring(d, cx, cy + 0.05 * s, 0.95 * s, GOLD, 7)
    _dot(d, cx - 0.95 * s, cy - 0.8 * s, 0.09 * s, WHITE)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, WHITE)
    _dot(d, cx, cy - 0.95 * s, 0.1 * s, RED)


def _w_macroeconomics(d, cx, cy, s):
    # the economy at large scale: globe + rising bars + a coin
    globe(d, cx - 0.45 * s, cy - 0.35 * s, 0.5 * s, SKY)
    for i, (h, c) in enumerate(((0.4, SKY), (0.65, WHITE), (0.9, GOLD))):
        x0 = cx - 0.15 * s + i * 0.4 * s
        d.rectangle([x0, cy + 0.6 * s - h * s, x0 + 0.3 * s, cy + 0.6 * s],
                    fill=c)
    coin(d, cx + 0.8 * s, cy - 0.6 * s, 0.25 * s)
    d.line([(cx - 1.0 * s, cy + 0.75 * s), (cx + 1.0 * s, cy + 0.75 * s)],
           fill=GOLD, width=6)


# ------------------------------------------------------------------ macro- added
def _w_macrocephaly(d, cx, cy, s):
    # a large head: a figure whose head is far bigger than its body
    d.ellipse([cx - 0.65 * s, cy - 0.9 * s, cx + 0.65 * s, cy + 0.1 * s],
              fill=WHITE)
    d.rounded_rectangle([cx - 0.3 * s, cy + 0.15 * s, cx + 0.3 * s,
                         cy + 0.9 * s], radius=int(0.15 * s), fill=SKY)
    _dot(d, cx - 0.25 * s, cy - 0.5 * s, 0.09 * s, NAVY)
    _dot(d, cx + 0.25 * s, cy - 0.5 * s, 0.09 * s, NAVY)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, GOLD)


def _w_macroclimate(d, cx, cy, s):
    # climate at large scale: globe + cloud + sun + waves
    globe(d, cx, cy + 0.1 * s, 0.55 * s, SKY)
    cloud(d, cx - 0.55 * s, cy - 0.65 * s, 0.4 * s, WHITE)
    sun(d, cx + 0.65 * s, cy - 0.65 * s, 0.3 * s)
    waves(d, cx, cy + 0.8 * s, 0.5 * s, SKY, n=3, w=6)


def _w_macroeconomic(d, cx, cy, s):
    # of the large economy: tall rising bars + a gold coin
    for i, (h, c) in enumerate(((0.5, SKY), (0.85, WHITE), (1.2, GOLD))):
        x0 = cx - 0.9 * s + i * 0.6 * s
        d.rectangle([x0, cy + 0.6 * s - h * s, x0 + 0.45 * s, cy + 0.6 * s],
                    fill=c)
    coin(d, cx + 0.85 * s, cy - 0.7 * s, 0.28 * s)
    arrow_up(d, cx - 0.85 * s, cy + 0.75 * s, cy - 0.75 * s, RED, w=6)


def _w_macroevolution(d, cx, cy, s):
    # evolution on a grand scale: small fish -> long arrow -> big tree
    fish(d, cx - 0.75 * s, cy + 0.35 * s, 0.45 * s, SKY)
    arrow_right(d, cx - 0.35 * s, cx + 0.25 * s, cy + 0.35 * s, GOLD, w=7)
    tree(d, cx + 0.7 * s, cy - 0.1 * s, 0.75 * s)
    sun(d, cx - 0.9 * s, cy - 0.75 * s, 0.28 * s)


def _w_macrofauna(d, cx, cy, s):
    # large animals: one big dog beside one small dog
    dog(d, cx - 0.45 * s, cy + 0.1 * s, 0.85 * s, WHITE)
    dog(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s, SKY)
    tree(d, cx + 0.95 * s, cy - 0.65 * s, 0.3 * s)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_macroflora(d, cx, cy, s):
    # large plants: one big tree beside one small tree
    tree(d, cx - 0.4 * s, cy + 0.05 * s, 0.9 * s)
    tree(d, cx + 0.7 * s, cy + 0.45 * s, 0.4 * s, GREEN)
    sun(d, cx + 0.85 * s, cy - 0.75 * s, 0.28 * s)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_macrolevel(d, cx, cy, s):
    # at the large level: a wide bar over a globe, seen from above
    d.rectangle([cx - 1.0 * s, cy - 0.7 * s, cx + 1.0 * s, cy - 0.3 * s],
                fill=GOLD)
    globe(d, cx, cy + 0.3 * s, 0.5 * s, SKY)
    arrow_down(d, cx, cy - 0.25 * s, cy - 0.15 * s, WHITE, w=6)
    _dot(d, cx - 0.9 * s, cy + 0.85 * s, 0.09 * s, RED)
    _dot(d, cx + 0.9 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_macromolecule(d, cx, cy, s):
    # a large molecule: a long chain of joined dots
    _molecule(d, cx, cy - 0.3 * s, 0.9 * s, n=5)
    _molecule(d, cx, cy + 0.45 * s, 0.9 * s, n=4, color=GOLD, dot_color=SKY)
    arrow_right(d, cx - 1.05 * s, cx + 1.05 * s, cy - 0.85 * s, GOLD, w=6)


def _w_macronutrient(d, cx, cy, s):
    # nutrients in large amounts: a cup + a big drop + a check
    cup(d, cx - 0.3 * s, cy - 0.1 * s, 0.8 * s)
    drop(d, cx + 0.7 * s, cy - 0.5 * s, 0.35 * s, SKY)
    check(d, cx + 0.7 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_macrophage(d, cx, cy, s):
    # a cell that eats: a big ring-cell engulfing small dots
    ring(d, cx - 0.1 * s, cy + 0.05 * s, 0.75 * s, WHITE, 9)
    _dot(d, cx - 0.1 * s, cy + 0.05 * s, 0.18 * s, GOLD)
    for dx, dy in ((0.55, -0.55), (0.8, 0.15), (0.45, 0.6)):
        _dot(d, cx + dx * s, cy + dy * s, 0.1 * s, RED)
    arrow_left(d, cx + 1.05 * s, cx + 0.45 * s, cy - 0.55 * s, GOLD, w=6)


def _w_macrophotography(d, cx, cy, s):
    # close-up photography: a photo frame under a magnifier
    photo(d, cx - 0.15 * s, cy + 0.2 * s, 0.7 * s)
    mag(d, cx + 0.65 * s, cy - 0.55 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_macropsia(d, cx, cy, s):
    # seeing things too large: an eye + a big ring looming over it
    eye(d, cx - 0.4 * s, cy - 0.3 * s, 0.6 * s, WHITE)
    ring(d, cx + 0.45 * s, cy + 0.35 * s, 0.55 * s, GOLD, 8)
    _dot(d, cx + 0.45 * s, cy + 0.35 * s, 0.14 * s, RED)
    arrow_right(d, cx - 0.9 * s, cx + 0.9 * s, cy - 0.85 * s, SKY, w=6)


def _w_macroregion(d, cx, cy, s):
    # a wide region: a big map split into four parts + a flag
    d.rounded_rectangle([cx - 0.95 * s, cy - 0.8 * s, cx + 0.95 * s,
                         cy + 0.8 * s], radius=int(0.12 * s),
                        outline=WHITE, width=8)
    d.line([(cx, cy - 0.8 * s), (cx, cy + 0.8 * s)], fill=GOLD, width=6)
    d.line([(cx - 0.95 * s, cy), (cx + 0.95 * s, cy)], fill=GOLD, width=6)
    flag(d, cx - 0.45 * s, cy - 0.4 * s, 0.35 * s, RED)
    _dot(d, cx + 0.45 * s, cy + 0.4 * s, 0.1 * s, SKY)


def _w_macroscale(d, cx, cy, s):
    # a large scale: a long ruler + a globe
    ruler(d, cx - 0.1 * s, cy - 0.5 * s, 0.85 * s)
    globe(d, cx - 0.1 * s, cy + 0.5 * s, 0.45 * s, SKY)
    arrow_right(d, cx - 1.05 * s, cx + 1.05 * s, cy + 0.9 * s, GOLD, w=6)


def _w_macroscopic(d, cx, cy, s):
    # visible to the naked eye: an eye + a big plain circle + a check
    eye(d, cx - 0.35 * s, cy - 0.4 * s, 0.6 * s, WHITE)
    d.ellipse([cx + 0.15 * s, cy + 0.05 * s, cx + 0.95 * s, cy + 0.85 * s],
              fill=GOLD)
    check(d, cx - 0.85 * s, cy + 0.65 * s, 0.32 * s)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_macrosomia(d, cx, cy, s):
    # an oversized baby: one very large figure beside a small one
    figure(d, cx - 0.4 * s, cy + 0.1 * s, 0.95 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.1 * s, 0.95 * s)
    figure(d, cx + 0.75 * s, cy + 0.5 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_macrostructure(d, cx, cy, s):
    # a large-scale structure: buildings held inside a big frame
    _frame(d, cx, cy, s, color=WHITE)
    buildings(d, cx - 0.35 * s, cy + 0.3 * s, 0.45 * s, SKY)
    buildings(d, cx + 0.45 * s, cy + 0.3 * s, 0.45 * s, GOLD)
    _dot(d, cx, cy - 0.7 * s, 0.1 * s, RED)


def _w_macrotrend(d, cx, cy, s):
    # a huge trend: tall rising bars + a big upward arrow
    for i, (h, c) in enumerate(((0.4, SKY), (0.7, WHITE), (1.0, GOLD))):
        x0 = cx - 0.85 * s + i * 0.55 * s
        d.rectangle([x0, cy + 0.55 * s - h * s, x0 + 0.4 * s, cy + 0.55 * s],
                    fill=c)
    arrow_up(d, cx + 0.8 * s, cy + 0.75 * s, cy - 0.75 * s, RED, w=8)
    globe(d, cx - 0.75 * s, cy - 0.65 * s, 0.25 * s, SKY)

# ------------------------------------------------------------------ mega- video
def _w_megabyte(d, cx, cy, s):
    # a million bytes: a chip + "10" + six small dots (10^6)
    _chip(d, cx, cy - 0.1 * s, 0.85 * s)
    txt(d, cx, cy + 0.75 * s, '10', 44)
    for i in range(6):
        _dot(d, cx - 0.55 * s + i * 0.22 * s, cy - 0.1 * s, 0.05 * s,
             GOLD if i % 2 == 0 else SKY)


def _w_megalomania(d, cx, cy, s):
    # delusions of grandeur: a figure wearing an oversized crown
    figure(d, cx, cy + 0.35 * s, 0.65 * s, WHITE)
    _crown(d, cx, cy - 0.55 * s, 0.85 * s)
    d.arc([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.1 * s],
          200, 340, fill=GOLD, width=6)
    _dot(d, cx + 0.95 * s, cy + 0.7 * s, 0.09 * s, RED)


def _w_megaphone(d, cx, cy, s):
    # a huge voice: a big megaphone + sound waves
    megaphone(d, cx - 0.2 * s, cy + 0.1 * s, 0.85 * s)
    waves(d, cx + 0.85 * s, cy - 0.4 * s, 0.35 * s, SKY, n=3, w=6)
    waves(d, cx + 0.85 * s, cy + 0.5 * s, 0.3 * s, GOLD, n=3, w=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


# ------------------------------------------------------------------ mega- added
def _w_megabuck(d, cx, cy, s):
    # a huge sum of money: one giant coin + a stack of small coins
    coin(d, cx - 0.25 * s, cy - 0.1 * s, 0.7 * s)
    for i in range(3):
        d.ellipse([cx + 0.55 * s, cy + 0.15 * s + i * 0.22 * s,
                   cx + 1.0 * s, cy + 0.4 * s + i * 0.22 * s], fill=GOLD)
    _dot(d, cx - 0.25 * s, cy - 0.1 * s, 0.14 * s, NAVY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_megacity(d, cx, cy, s):
    # a gigantic city: towering buildings + one tiny house for scale
    buildings(d, cx - 0.45 * s, cy + 0.1 * s, 0.6 * s, WHITE)
    buildings(d, cx + 0.45 * s, cy + 0.1 * s, 0.6 * s, SKY)
    d.rectangle([cx - 0.15 * s, cy - 0.85 * s, cx + 0.15 * s, cy + 0.85 * s],
                fill=GOLD)
    house(d, cx + 0.9 * s, cy + 0.7 * s, 0.2 * s, WHITE)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_megadiverse(d, cx, cy, s):
    # extremely diverse life: globe + tree + fish + dog around it
    globe(d, cx, cy - 0.1 * s, 0.55 * s, SKY)
    tree(d, cx - 0.8 * s, cy + 0.55 * s, 0.4 * s)
    fish(d, cx + 0.75 * s, cy + 0.5 * s, 0.35 * s, SKY)
    dog(d, cx, cy + 0.65 * s, 0.3 * s, WHITE)
    _dot(d, cx - 0.95 * s, cy - 0.8 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.8 * s, 0.09 * s, RED)


def _w_megadose(d, cx, cy, s):
    # a very large dose: a giant capsule + a medicine bottle
    _capsule(d, cx - 0.15 * s, cy - 0.25 * s, 0.8 * s)
    bottle(d, cx + 0.75 * s, cy + 0.5 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.75 * s, 0.09 * s, RED)


def _w_megafauna(d, cx, cy, s):
    # gigantic animals: one huge dog towering over a tiny figure
    dog(d, cx - 0.25 * s, cy + 0.05 * s, 0.95 * s, WHITE)
    figure(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s, SKY)
    tree(d, cx - 0.95 * s, cy + 0.6 * s, 0.3 * s)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_megahertz(d, cx, cy, s):
    # a million cycles a second: a radio tower + big waves
    _tower(d, cx - 0.3 * s, cy + 0.1 * s, 0.8 * s)
    waves(d, cx + 0.75 * s, cy - 0.4 * s, 0.4 * s, SKY, n=3, w=6)
    waves(d, cx + 0.75 * s, cy + 0.5 * s, 0.35 * s, GOLD, n=3, w=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_megahit(d, cx, cy, s):
    # a huge hit: a big trophy + a music note
    trophy(d, cx - 0.2 * s, cy + 0.05 * s, 0.85 * s)
    music_note(d, cx + 0.8 * s, cy - 0.6 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.75 * s, 0.09 * s, GOLD)


def _w_megalith(d, cx, cy, s):
    # a giant stone: one huge standing stone + a tiny figure
    _stone(d, cx - 0.2 * s, cy - 0.05 * s, 0.85 * s)
    figure(d, cx + 0.75 * s, cy + 0.6 * s, 0.35 * s, SKY)
    sun(d, cx - 0.9 * s, cy - 0.75 * s, 0.28 * s)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_megalodon(d, cx, cy, s):
    # a giant shark: one huge fish + a tiny fish + a tiny boat
    fish(d, cx - 0.15 * s, cy + 0.05 * s, 0.9 * s, SKY)
    fish(d, cx + 0.85 * s, cy + 0.65 * s, 0.25 * s, WHITE)
    boat(d, cx - 0.85 * s, cy - 0.7 * s, 0.35 * s, GOLD)
    waves(d, cx, cy + 0.85 * s, 0.5 * s, SKY, n=3, w=6)


def _w_megalomaniac(d, cx, cy, s):
    # a person with delusions of grandeur: figure + huge crown + bolt
    figure(d, cx - 0.1 * s, cy + 0.35 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.1 * s, cy + 0.35 * s, 0.7 * s)
    _crown(d, cx - 0.1 * s, cy - 0.55 * s, 0.9 * s)
    _bolt(d, cx + 0.85 * s, cy - 0.5 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_megalopolis(d, cx, cy, s):
    # a sprawling belt of cities: many buildings across a wide road
    buildings(d, cx - 0.65 * s, cy - 0.1 * s, 0.4 * s, WHITE)
    buildings(d, cx, cy - 0.1 * s, 0.4 * s, SKY)
    buildings(d, cx + 0.65 * s, cy - 0.1 * s, 0.4 * s, GOLD)
    road_h(d, cx, cy + 0.65 * s, 0.8 * s)
    car(d, cx + 0.7 * s, cy + 0.65 * s, 0.3 * s, RED)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_megaproject(d, cx, cy, s):
    # a super-large project: a huge bridge + a tall building
    bridge(d, cx - 0.2 * s, cy + 0.35 * s, 0.9 * s)
    buildings(d, cx + 0.75 * s, cy - 0.5 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, RED)


def _w_megastar(d, cx, cy, s):
    # a huge star (performer): a figure on a stage under spotlights.
    # No star shape is used anywhere.
    d.line([(cx - 0.7 * s, cy - 0.9 * s), (cx - 0.2 * s, cy + 0.1 * s)],
           fill=GOLD, width=7)
    d.line([(cx + 0.7 * s, cy - 0.9 * s), (cx + 0.2 * s, cy + 0.1 * s)],
           fill=GOLD, width=7)
    figure(d, cx, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx, cy + 0.25 * s, 0.7 * s)
    d.line([(cx - 0.55 * s, cy - 0.9 * s), (cx + 0.55 * s, cy - 0.9 * s)],
           fill=WHITE, width=8)
    d.line([(cx - 1.0 * s, cy + 0.85 * s), (cx + 1.0 * s, cy + 0.85 * s)],
           fill=GOLD, width=7)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_megastore(d, cx, cy, s):
    # a super-large shop: a huge storefront + a shopping bag
    house(d, cx - 0.2 * s, cy + 0.05 * s, 0.85 * s, WHITE)
    sign_board(d, cx - 0.2 * s, cy - 0.55 * s, 0.5 * s)
    bag(d, cx + 0.8 * s, cy + 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_megastructure(d, cx, cy, s):
    # a gigantic structure: a huge bridge dwarfing tiny buildings
    bridge(d, cx, cy + 0.2 * s, 1.0 * s)
    buildings(d, cx - 0.7 * s, cy + 0.75 * s, 0.22 * s, SKY)
    buildings(d, cx + 0.7 * s, cy + 0.75 * s, 0.22 * s, WHITE)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_megaton(d, cx, cy, s):
    # a million tons: a giant weight + a tiny figure beside it
    d.ellipse([cx - 0.65 * s, cy - 0.35 * s, cx + 0.65 * s, cy + 0.95 * s],
              fill=WHITE)
    ring(d, cx, cy - 0.45 * s, 0.25 * s, GOLD, 7)
    figure(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_megatrend(d, cx, cy, s):
    # a mega trend: a giant rising arrow over a globe
    globe(d, cx - 0.5 * s, cy + 0.45 * s, 0.45 * s, SKY)
    arrow_up(d, cx + 0.35 * s, cy + 0.8 * s, cy - 0.8 * s, GOLD, w=12)
    for i, (h, c) in enumerate(((0.3, SKY), (0.5, WHITE))):
        x0 = cx - 0.95 * s + i * 0.4 * s
        d.rectangle([x0, cy + 0.8 * s - h * s, x0 + 0.3 * s, cy + 0.8 * s],
                    fill=c)
    _dot(d, cx + 0.9 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_megatsunami(d, cx, cy, s):
    # a gigantic tsunami: a huge wave towering over a tiny house
    d.pieslice([cx - 1.0 * s, cy - 0.9 * s, cx + 1.0 * s, cy + 0.9 * s],
               180, 360, fill=SKY)
    d.ellipse([cx + 0.45 * s, cy - 0.95 * s, cx + 1.0 * s, cy - 0.4 * s],
              fill=SKY)
    house(d, cx + 0.7 * s, cy + 0.65 * s, 0.3 * s, WHITE)
    waves(d, cx - 0.4 * s, cy + 0.85 * s, 0.5 * s, SKY, n=3, w=6)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_megawatt(d, cx, cy, s):
    # a million watts: a giant bolt + a big bulb
    _bolt(d, cx - 0.35 * s, cy - 0.05 * s, 0.9 * s, GOLD)
    bulb(d, cx + 0.7 * s, cy - 0.35 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.75 * s, 0.09 * s, RED)


def _w_megawatt_hour(d, cx, cy, s):
    # a megawatt for an hour: a bolt + a clock + a bulb
    _bolt(d, cx - 0.55 * s, cy - 0.2 * s, 0.6 * s, GOLD)
    clock(d, cx + 0.45 * s, cy - 0.3 * s, 0.5 * s)
    bulb(d, cx + 0.45 * s, cy + 0.6 * s, 0.4 * s)
    arrow_right(d, cx - 1.0 * s, cx + 1.0 * s, cy + 0.9 * s, GOLD, w=6)


# ------------------------------------------------------------------ prefix thumbnails
def _t_prefix_pre1_intra(d, cx, cy, s):
    # within: a gold frame holding a heart at its centre
    _frame(d, cx, cy, s)
    heart(d, cx, cy + 0.05 * s, 0.6 * s, RED)
    _dot(d, cx - 0.85 * s, cy - 0.7 * s, 0.09 * s, SKY)


def _t_prefix_pre1_macro(d, cx, cy, s):
    # large / long: a big magnifier over a wide globe
    globe(d, cx - 0.1 * s, cy + 0.15 * s, 0.55 * s, SKY)
    mag(d, cx + 0.35 * s, cy - 0.35 * s, 0.65 * s)
    arrow_right(d, cx - 1.0 * s, cx + 1.0 * s, cy + 0.85 * s, GOLD, w=6)


def _t_prefix_pre1_mega(d, cx, cy, s):
    # gigantic: one towering building over tiny buildings.
    # (Small buildings are plain silhouettes: the buildings() helper's
    # window details turn into letter-like marks at this scale.)
    d.rectangle([cx - 0.2 * s, cy - 0.95 * s, cx + 0.2 * s, cy + 0.9 * s],
                fill=GOLD)
    d.rectangle([cx - 1.0 * s, cy + 0.25 * s, cx - 0.55 * s, cy + 0.9 * s],
                fill=WHITE)
    d.rectangle([cx + 0.55 * s, cy + 0.4 * s, cx + 1.0 * s, cy + 0.9 * s],
                fill=SKY)
    _dot(d, cx, cy - 0.95 * s, 0.1 * s, RED)


# ------------------------------------------------------------------ PICTOS
PICTOS = {
    'intramural': _w_intramural,
    'intranet': _w_intranet,
    'intravenous': _w_intravenous,
    'intracardiac': _w_intracardiac,
    'intracellular': _w_intracellular,
    'intracranial': _w_intracranial,
    'intraday': _w_intraday,
    'intradepartmental': _w_intradepartmental,
    'intradermal': _w_intradermal,
    'intragenerational': _w_intragenerational,
    'intragroup': _w_intragroup,
    'intramolecular': _w_intramolecular,
    'intramuscular': _w_intramuscular,
    'intranational': _w_intranational,
    'intraocular': _w_intraocular,
    'intraparty': _w_intraparty,
    'intrapersonal': _w_intrapersonal,
    'intraschool': _w_intraschool,
    'intraspecific': _w_intraspecific,
    'intrastate': _w_intrastate,
    'intrauterine': _w_intrauterine,
    'intravascular': _w_intravascular,
    'macrobiotic': _w_macrobiotic,
    'macrocosm': _w_macrocosm,
    'macroeconomics': _w_macroeconomics,
    'macrocephaly': _w_macrocephaly,
    'macroclimate': _w_macroclimate,
    'macroeconomic': _w_macroeconomic,
    'macroevolution': _w_macroevolution,
    'macrofauna': _w_macrofauna,
    'macroflora': _w_macroflora,
    'macrolevel': _w_macrolevel,
    'macromolecule': _w_macromolecule,
    'macronutrient': _w_macronutrient,
    'macrophage': _w_macrophage,
    'macrophotography': _w_macrophotography,
    'macropsia': _w_macropsia,
    'macroregion': _w_macroregion,
    'macroscale': _w_macroscale,
    'macroscopic': _w_macroscopic,
    'macrosomia': _w_macrosomia,
    'macrostructure': _w_macrostructure,
    'macrotrend': _w_macrotrend,
    'megabyte': _w_megabyte,
    'megalomania': _w_megalomania,
    'megaphone': _w_megaphone,
    'megabuck': _w_megabuck,
    'megacity': _w_megacity,
    'megadiverse': _w_megadiverse,
    'megadose': _w_megadose,
    'megafauna': _w_megafauna,
    'megahertz': _w_megahertz,
    'megahit': _w_megahit,
    'megalith': _w_megalith,
    'megalodon': _w_megalodon,
    'megalomaniac': _w_megalomaniac,
    'megalopolis': _w_megalopolis,
    'megaproject': _w_megaproject,
    'megastar': _w_megastar,
    'megastore': _w_megastore,
    'megastructure': _w_megastructure,
    'megaton': _w_megaton,
    'megatrend': _w_megatrend,
    'megatsunami': _w_megatsunami,
    'megawatt': _w_megawatt,
    'megawatt-hour': _w_megawatt_hour,
    'prefix-pre1-intra': _t_prefix_pre1_intra,
    'prefix-pre1-macro': _t_prefix_pre1_macro,
    'prefix-pre1-mega': _t_prefix_pre1_mega,
}
