#!/usr/bin/env python3
"""Pictograms for Pictorary — Batch 7 Run 7B: 1級 prefixes
eco- / electro- / geo- / hydro- / ideo- (100 words + 5 thumbnails).

Style: same flat pictogram style as picto_v20_run1 (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
the star() helper is not imported; small gold dots / plus marks are
used as accents instead.

Meanings follow data.json (packs eco, electro, geo, hydro, ideo)
with tools/batch7-run2-clean.json notes applied. Abstract words use
a simple diagram / arrow / symbol motif, never a blank picture.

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


def _bird(d, cx, cy, s, color=SKY):
    """Simple bird: round body, wing, beak."""
    d.ellipse([cx - 0.5 * s, cy - 0.35 * s, cx + 0.5 * s, cy + 0.35 * s],
              fill=color)
    d.ellipse([cx - 0.25 * s, cy - 0.15 * s, cx + 0.25 * s, cy + 0.2 * s],
              fill=WHITE)
    d.polygon([(cx + 0.45 * s, cy - 0.1 * s), (cx + 0.85 * s, cy + 0.05 * s),
               (cx + 0.45 * s, cy + 0.2 * s)], fill=GOLD)
    _dot(d, cx + 0.2 * s, cy - 0.15 * s, 0.06 * s, NAVY)


def _ecg(d, x0, x1, cy, s, color=GOLD, w=7):
    """Zigzag heartbeat / brain-wave trace line."""
    n = 6
    step = (x1 - x0) / n
    pts = [(x0, cy)]
    for i in range(n):
        x = x0 + step * (i + 0.5)
        pts.append((x, cy - 0.45 * s if i % 2 == 0 else cy + 0.3 * s))
        pts.append((x0 + step * (i + 1), cy))
    d.line(pts, fill=color, width=w, joint='curve')


def _mountain(d, cx, cy, s, color=WHITE):
    """Simple triangle mountain with a snow cap."""
    d.polygon([(cx - s, cy + 0.8 * s), (cx, cy - 0.9 * s),
               (cx + s, cy + 0.8 * s)], fill=color)
    d.polygon([(cx - 0.35 * s, cy - 0.25 * s), (cx, cy - 0.9 * s),
               (cx + 0.35 * s, cy - 0.25 * s)], fill=SKY)


def _satellite(d, cx, cy, s, color=WHITE):
    """Small satellite: body box + two solar panels."""
    d.rectangle([cx - 0.35 * s, cy - 0.3 * s, cx + 0.35 * s, cy + 0.3 * s],
                fill=color)
    d.rectangle([cx - 1.0 * s, cy - 0.18 * s, cx - 0.4 * s, cy + 0.18 * s],
                fill=SKY)
    d.rectangle([cx + 0.4 * s, cy - 0.18 * s, cx + 1.0 * s, cy + 0.18 * s],
                fill=SKY)
    _dot(d, cx, cy, 0.1 * s, GOLD)


# ------------------------------------------------------------------ eco- video
def _w_ecosystem(d, cx, cy, s):
    # the whole living system: globe with tree, fish and sun
    globe(d, cx, cy + 0.1 * s, 0.7 * s, SKY)
    tree(d, cx - 0.3 * s, cy + 0.25 * s, 0.4 * s)
    fish(d, cx + 0.35 * s, cy + 0.4 * s, 0.3 * s)
    sun(d, cx - 0.85 * s, cy - 0.7 * s, 0.25 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ecotourism(d, cx, cy, s):
    # nature-friendly travel: a traveller with a camera by a tree
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.25 * s, 0.65 * s)
    bag(d, cx + 0.75 * s, cy + 0.55 * s, 0.4 * s)
    tree(d, cx + 0.65 * s, cy - 0.5 * s, 0.4 * s)
    photo(d, cx - 0.85 * s, cy - 0.5 * s, 0.35 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_eco_friendly(d, cx, cy, s):
    # kind to the environment: a sprout, a heart and a check
    sprout(d, cx - 0.2 * s, cy + 0.15 * s, 0.75 * s)
    heart(d, cx + 0.75 * s, cy - 0.55 * s, 0.32 * s, RED)
    check(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ecosphere(d, cx, cy, s):
    # the whole living sphere of Earth: globe ringed in gold
    globe(d, cx, cy + 0.1 * s, 0.65 * s, SKY)
    ring(d, cx, cy + 0.1 * s, 0.95 * s, GOLD, 7)
    tree(d, cx - 0.25 * s, cy + 0.25 * s, 0.35 * s)
    sun(d, cx - 0.9 * s, cy - 0.7 * s, 0.25 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_ecocide(d, cx, cy, s):
    # large-scale destruction of nature: globe, flame, red X
    globe(d, cx - 0.1 * s, cy + 0.15 * s, 0.65 * s, SKY)
    flame(d, cx + 0.8 * s, cy - 0.55 * s, 0.35 * s)
    redx(d, cx - 0.1 * s, cy + 0.15 * s, 0.5 * s, RED, 11)
    tree(d, cx - 0.85 * s, cy + 0.6 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_ecotone(d, cx, cy, s):
    # the border belt where two ecosystems meet: forest | water
    tree(d, cx - 0.55 * s, cy + 0.05 * s, 0.55 * s)
    tree(d, cx - 0.85 * s, cy + 0.45 * s, 0.35 * s)
    waves(d, cx + 0.55 * s, cy + 0.2 * s, 0.45 * s, SKY, n=3, w=6)
    d.rectangle([cx - 0.05 * s, cy - 0.9 * s, cx + 0.05 * s, cy + 0.9 * s],
                fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_ecotype(d, cx, cy, s):
    # a local form of one species: two same trees, slightly different
    tree(d, cx - 0.55 * s, cy + 0.1 * s, 0.55 * s)
    tree(d, cx + 0.55 * s, cy + 0.25 * s, 0.4 * s)
    d.line([(cx - 0.55 * s, cy - 0.75 * s), (cx + 0.55 * s, cy - 0.6 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 0.55 * s, cy - 0.75 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.55 * s, cy - 0.6 * s, 0.1 * s, SKY)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, RED)


def _w_eco_labelling(d, cx, cy, s):
    # the eco label on a product: a tag with a sprout and a check
    d.rectangle([cx - 0.85 * s, cy - 0.7 * s, cx + 0.85 * s, cy + 0.7 * s],
                outline=WHITE, width=8)
    sprout(d, cx - 0.25 * s, cy - 0.05 * s, 0.55 * s)
    check(d, cx + 0.6 * s, cy + 0.35 * s, 0.3 * s)
    ring(d, cx - 0.55 * s, cy - 0.45 * s, 0.18 * s, GOLD, 6)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ecovillage(d, cx, cy, s):
    # a village built to live with nature: houses, trees, sun
    house(d, cx - 0.55 * s, cy + 0.25 * s, 0.5 * s)
    house(d, cx + 0.45 * s, cy + 0.35 * s, 0.45 * s, SKY)
    tree(d, cx + 0.9 * s, cy - 0.3 * s, 0.35 * s)
    tree(d, cx - 0.95 * s, cy - 0.35 * s, 0.3 * s)
    sun(d, cx, cy - 0.75 * s, 0.28 * s)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_ecohouse(d, cx, cy, s):
    # an eco home: a house with a sprout on the roof, in the sun
    house(d, cx - 0.1 * s, cy + 0.25 * s, 0.7 * s)
    sprout(d, cx - 0.1 * s, cy - 0.55 * s, 0.4 * s)
    sun(d, cx + 0.85 * s, cy - 0.7 * s, 0.28 * s)
    tree(d, cx - 0.95 * s, cy + 0.4 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_eco_warrior(d, cx, cy, s):
    # one who fights for the environment: figure, green flag, tree
    figure(d, cx - 0.25 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.25 * s, 0.7 * s)
    flag(d, cx + 0.75 * s, cy - 0.5 * s, 0.45 * s, GREEN)
    tree(d, cx - 0.9 * s, cy - 0.45 * s, 0.35 * s)
    shield(d, cx + 0.8 * s, cy + 0.6 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_ecofascism(d, cx, cy, s):
    # green ideas forced by power: a crowned figure pressing a sprout
    figure(d, cx - 0.2 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _crown(d, cx - 0.2 * s, cy - 0.6 * s, 0.4 * s)
    sprout(d, cx + 0.75 * s, cy + 0.45 * s, 0.4 * s)
    arrow_down(d, cx + 0.75 * s, cy - 0.5 * s, cy + 0.05 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_eco_anxiety(d, cx, cy, s):
    # worry about the planet: a frowning figure under a troubled globe
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.15 * s, cy + 0.3 * s, 0.7 * s)
    globe(d, cx + 0.8 * s, cy - 0.55 * s, 0.32 * s, SKY)
    wind_lines(d, cx - 0.15 * s, cy - 0.75 * s, 0.4 * s, 1, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, RED)


def _w_ecocriticism(d, cx, cy, s):
    # reading literature through ecology: a book, a sprout, a lens
    book(d, cx - 0.2 * s, cy + 0.1 * s, 0.75 * s)
    sprout(d, cx + 0.7 * s, cy - 0.5 * s, 0.4 * s)
    mag(d, cx + 0.7 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ecohydrology(d, cx, cy, s):
    # water and living things together: a drop, a tree, waves
    drop(d, cx, cy - 0.6 * s, 0.4 * s, SKY)
    tree(d, cx - 0.35 * s, cy + 0.3 * s, 0.55 * s)
    waves(d, cx + 0.55 * s, cy + 0.55 * s, 0.4 * s, SKY, n=2, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ecophysiology(d, cx, cy, s):
    # how living things work inside: a figure, a heart, a sprout
    figure(d, cx - 0.25 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    heart(d, cx + 0.75 * s, cy - 0.5 * s, 0.32 * s, RED)
    sprout(d, cx + 0.75 * s, cy + 0.5 * s, 0.4 * s)
    mag(d, cx - 0.9 * s, cy - 0.6 * s, 0.3 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ecotoxicology(d, cx, cy, s):
    # poisons in nature: a bottle, a fish, a red X
    bottle(d, cx - 0.55 * s, cy - 0.1 * s, 0.6 * s)
    fish(d, cx + 0.5 * s, cy + 0.3 * s, 0.5 * s)
    redx(d, cx + 0.5 * s, cy + 0.3 * s, 0.35 * s, RED, 9)
    drop(d, cx + 0.85 * s, cy - 0.65 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ecoterrorism(d, cx, cy, s):
    # violence claimed for the environment: flame, tree, red X
    tree(d, cx - 0.3 * s, cy + 0.2 * s, 0.6 * s)
    flame(d, cx + 0.75 * s, cy - 0.5 * s, 0.35 * s)
    redx(d, cx - 0.3 * s, cy + 0.2 * s, 0.4 * s, RED, 10)
    figure(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s, SKY)
    _frown(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ecozone(d, cx, cy, s):
    # a world region of life: a globe banded into zones
    globe(d, cx, cy + 0.05 * s, 0.7 * s, SKY)
    d.line([(cx - 0.65 * s, cy - 0.25 * s), (cx + 0.65 * s, cy - 0.25 * s)],
           fill=GOLD, width=6)
    d.line([(cx - 0.65 * s, cy + 0.35 * s), (cx + 0.65 * s, cy + 0.35 * s)],
           fill=GOLD, width=6)
    _dot(d, cx - 0.3 * s, cy - 0.5 * s, 0.1 * s, GREEN)
    _dot(d, cx + 0.35 * s, cy + 0.6 * s, 0.1 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_ecofeminism(d, cx, cy, s):
    # women and nature together: two figures, a sprout, a heart
    fig2(d, cx, cy + 0.2 * s, 0.75 * s)
    sprout(d, cx, cy - 0.65 * s, 0.4 * s)
    heart(d, cx + 0.95 * s, cy - 0.7 * s, 0.25 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ecotopia(d, cx, cy, s):
    # an ideal green world: a globe with sun, house and trees
    globe(d, cx, cy + 0.1 * s, 0.7 * s, SKY)
    tree(d, cx - 0.3 * s, cy + 0.25 * s, 0.4 * s)
    house(d, cx + 0.4 * s, cy + 0.35 * s, 0.35 * s)
    sun(d, cx - 0.85 * s, cy - 0.7 * s, 0.25 * s)
    ring(d, cx, cy + 0.1 * s, 0.95 * s, GOLD, 6)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GREEN)

# ------------------------------------------------------------------ electro- video
def _w_electromagnetic(d, cx, cy, s):
    # electricity + magnetism: a magnet, a bolt, field waves
    magnet(d, cx - 0.3 * s, cy + 0.1 * s, 0.7 * s)
    _bolt(d, cx + 0.65 * s, cy - 0.35 * s, 0.45 * s, GOLD)
    waves(d, cx + 0.65 * s, cy + 0.55 * s, 0.35 * s, SKY, n=2, w=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_electrocute(d, cx, cy, s):
    # killed by electric shock: a bolt striking a figure, red X
    figure(d, cx - 0.1 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.1 * s, cy + 0.3 * s, 0.7 * s)
    _bolt(d, cx + 0.8 * s, cy - 0.5 * s, 0.45 * s, GOLD)
    redx(d, cx + 0.8 * s, cy + 0.6 * s, 0.28 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_electrolysis(d, cx, cy, s):
    # splitting water with electricity: two rods in a cup, bubbles
    cup(d, cx - 0.1 * s, cy + 0.25 * s, 0.75 * s)
    d.rectangle([cx - 0.5 * s, cy - 0.75 * s, cx - 0.3 * s, cy + 0.25 * s],
                fill=WHITE)
    d.rectangle([cx + 0.2 * s, cy - 0.75 * s, cx + 0.4 * s, cy + 0.25 * s],
                fill=SKY)
    _dot(d, cx - 0.4 * s, cy - 0.35 * s, 0.08 * s, SKY)
    _dot(d, cx + 0.3 * s, cy - 0.5 * s, 0.08 * s, SKY)
    _bolt(d, cx + 0.9 * s, cy - 0.55 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_electrode(d, cx, cy, s):
    # the rod that carries current in or out: a rod, a wire, a bolt
    d.rectangle([cx - 0.18 * s, cy - 0.85 * s, cx + 0.18 * s, cy + 0.85 * s],
                fill=WHITE)
    d.line([(cx, cy - 0.85 * s), (cx + 1.05 * s, cy - 0.85 * s)],
           fill=GOLD, width=7)
    _bolt(d, cx + 0.85 * s, cy - 0.55 * s, 0.3 * s, GOLD)
    _dot(d, cx, cy + 0.85 * s, 0.12 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_electrolyte(d, cx, cy, s):
    # the conducting liquid in a battery or drink: bottle + bolt
    bottle(d, cx - 0.2 * s, cy + 0.1 * s, 0.75 * s)
    _bolt(d, cx + 0.75 * s, cy - 0.5 * s, 0.4 * s, GOLD)
    drop(d, cx + 0.75 * s, cy + 0.55 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_electromagnet(d, cx, cy, s):
    # a magnet made by electricity: a horseshoe magnet + a bolt
    magnet(d, cx - 0.15 * s, cy + 0.1 * s, 0.8 * s)
    _bolt(d, cx + 0.8 * s, cy - 0.55 * s, 0.35 * s, GOLD)
    _dot(d, cx + 0.8 * s, cy + 0.6 * s, 0.1 * s, SKY)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_electron(d, cx, cy, s):
    # the tiny charged particle: a nucleus with an orbiting dot
    _dot(d, cx, cy, 0.16 * s, GOLD)
    ring(d, cx, cy, 0.8 * s, WHITE, 7)
    _dot(d, cx + 0.8 * s, cy - 0.35 * s, 0.12 * s, SKY)
    _dot(d, cx - 0.7 * s, cy + 0.45 * s, 0.1 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_electrocardiogram(d, cx, cy, s):
    # the heart's electric trace: a heart with a zigzag line
    heart(d, cx - 0.35 * s, cy - 0.15 * s, 0.55 * s, RED)
    _ecg(d, cx - 0.95 * s, cx + 1.05 * s, cy + 0.65 * s, 0.5 * s, GOLD, 7)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_electroencephalogram(d, cx, cy, s):
    # the brain's electric trace: a figure with a zigzag above
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _ecg(d, cx - 0.95 * s, cx + 1.05 * s, cy - 0.7 * s, 0.4 * s, SKY, 6)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_electroplate(d, cx, cy, s):
    # coating metal with electricity: a cup gilt gold, a bolt
    cup(d, cx - 0.15 * s, cy + 0.15 * s, 0.75 * s)
    d.rectangle([cx - 0.75 * s, cy - 0.45 * s, cx + 0.45 * s, cy - 0.25 * s],
                fill=GOLD)
    _bolt(d, cx + 0.85 * s, cy - 0.55 * s, 0.35 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_electroshock(d, cx, cy, s):
    # shock treatment: a bolt by a figure's head, a zigzag
    figure(d, cx - 0.2 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _bolt(d, cx + 0.75 * s, cy - 0.5 * s, 0.4 * s, GOLD)
    _ecg(d, cx - 0.9 * s, cx + 0.3 * s, cy - 0.75 * s, 0.3 * s, SKY, 5)
    _plus(d, cx + 0.85 * s, cy + 0.6 * s, 0.25 * s, RED, w=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_electrostatic(d, cx, cy, s):
    # still electricity that clings: a rod pulling small dots
    d.rectangle([cx - 0.55 * s, cy - 0.85 * s, cx - 0.25 * s, cy + 0.85 * s],
                fill=WHITE)
    _dot(d, cx + 0.35 * s, cy - 0.5 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.6 * s, cy + 0.05 * s, 0.1 * s, SKY)
    _dot(d, cx + 0.4 * s, cy + 0.6 * s, 0.1 * s, GOLD)
    _bolt(d, cx + 0.85 * s, cy - 0.75 * s, 0.25 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, RED)


def _w_electrophoresis(d, cx, cy, s):
    # sorting molecules by electricity: a gel slab with bands
    d.rectangle([cx - 1.0 * s, cy - 0.75 * s, cx + 1.0 * s, cy + 0.75 * s],
                outline=WHITE, width=8)
    for dy, col in ((-0.4, GOLD), (0.0, SKY), (0.4, WHITE)):
        d.line([(cx - 0.8 * s, cy + dy * s), (cx + 0.8 * s, cy + dy * s)],
               fill=col, width=7)
    _bolt(d, cx + 0.9 * s, cy - 0.85 * s, 0.25 * s, GOLD)
    arrow_right(d, cx - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s, GOLD, w=6)


def _w_electrochemical(d, cx, cy, s):
    # chemistry driven by electricity: a beaker, a bolt, bubbles
    cup(d, cx - 0.15 * s, cy + 0.2 * s, 0.75 * s)
    _bolt(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s, GOLD)
    _dot(d, cx - 0.4 * s, cy - 0.4 * s, 0.09 * s, SKY)
    _dot(d, cx + 0.1 * s, cy - 0.6 * s, 0.09 * s, SKY)
    gear(d, cx + 0.8 * s, cy + 0.55 * s, 0.3 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_electrodynamics(d, cx, cy, s):
    # moving charges and their forces: a gear, a bolt, motion arrows
    gear(d, cx - 0.2 * s, cy + 0.05 * s, 0.7 * s, WHITE)
    _bolt(d, cx + 0.75 * s, cy - 0.5 * s, 0.4 * s, GOLD)
    arrow_both(d, cx - 0.9 * s, cx + 0.9 * s, cy + 0.8 * s, SKY, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_electroluminescence(d, cx, cy, s):
    # light made by electricity: a glowing bulb with rays
    bulb(d, cx, cy + 0.1 * s, 0.7 * s)
    _bolt(d, cx + 0.85 * s, cy - 0.6 * s, 0.3 * s, GOLD)
    for ang in (200, 250, 290, 340):
        a = math.radians(ang)
        d.line([(cx + 0.9 * s * math.cos(a), cy + 0.1 * s + 0.9 * s * math.sin(a)),
                (cx + 1.15 * s * math.cos(a), cy + 0.1 * s + 1.15 * s * math.sin(a))],
               fill=GOLD, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_electromotive(d, cx, cy, s):
    # the force that drives current: a bolt, a V, a forward arrow
    _bolt(d, cx - 0.35 * s, cy + 0.05 * s, 0.7 * s, GOLD)
    txt(d, cx + 0.8 * s, cy - 0.55 * s, 'V', 64)
    arrow_right(d, cx - 0.9 * s, cx + 0.9 * s, cy + 0.8 * s, SKY, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_electronegativity(d, cx, cy, s):
    # how strongly an atom pulls electrons: an atom pulled to gold
    _dot(d, cx - 0.25 * s, cy, 0.16 * s, GOLD)
    ring(d, cx - 0.25 * s, cy, 0.7 * s, WHITE, 7)
    _dot(d, cx + 0.45 * s, cy - 0.45 * s, 0.11 * s, SKY)
    arrow_right(d, cx + 0.1 * s, cx + 0.75 * s, cy + 0.55 * s, GOLD, w=6)
    _plus(d, cx + 0.9 * s, cy - 0.6 * s, 0.22 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_electroporation(d, cx, cy, s):
    # opening a cell with electricity: a ring with a gap, dots in
    d.arc([cx - 0.7 * s, cy - 0.7 * s, cx + 0.7 * s, cy + 0.7 * s],
          start=40, end=320, fill=WHITE, width=9)
    _bolt(d, cx, cy - 0.75 * s, 0.3 * s, GOLD)
    _dot(d, cx + 0.85 * s, cy - 0.2 * s, 0.1 * s, SKY)
    _dot(d, cx + 0.55 * s, cy + 0.2 * s, 0.1 * s, SKY)
    _dot(d, cx + 0.2 * s, cy + 0.45 * s, 0.1 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_electrosurgery(d, cx, cy, s):
    # cutting with electricity: a bolt tool, a red plus, a patient
    figure(d, cx - 0.35 * s, cy + 0.35 * s, 0.6 * s, WHITE)
    _bolt(d, cx + 0.7 * s, cy - 0.45 * s, 0.4 * s, GOLD)
    _plus(d, cx + 0.85 * s, cy + 0.55 * s, 0.28 * s, RED, w=8)
    d.line([(cx + 0.35 * s, cy - 0.1 * s), (cx + 0.95 * s, cy - 0.1 * s)],
           fill=SKY, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_electrotherapy(d, cx, cy, s):
    # healing with electricity: a smiling figure, a bolt, a plus
    figure(d, cx - 0.15 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.25 * s, 0.7 * s)
    _bolt(d, cx + 0.8 * s, cy - 0.5 * s, 0.4 * s, GOLD)
    _plus(d, cx + 0.8 * s, cy + 0.55 * s, 0.28 * s, RED, w=8)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_electrovibration(d, cx, cy, s):
    # a touch surface that buzzes: a phone with vibration waves
    phone(d, cx - 0.15 * s, cy + 0.1 * s, 0.7 * s)
    waves(d, cx + 0.75 * s, cy - 0.4 * s, 0.3 * s, GOLD, n=2, w=5)
    waves(d, cx - 0.95 * s, cy + 0.5 * s, 0.3 * s, SKY, n=2, w=5)
    _bolt(d, cx + 0.85 * s, cy + 0.6 * s, 0.25 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)

# ------------------------------------------------------------------ geo- video
def _w_geopolitics(d, cx, cy, s):
    # politics shaped by place: a globe, a flag, a parliament
    globe(d, cx - 0.2 * s, cy + 0.1 * s, 0.65 * s, SKY)
    flag(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s, GOLD)
    buildings(d, cx + 0.75 * s, cy + 0.5 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_geothermal(d, cx, cy, s):
    # heat from inside the Earth: a globe over a flame, heat rising
    globe(d, cx, cy - 0.25 * s, 0.6 * s, SKY)
    flame(d, cx, cy + 0.6 * s, 0.4 * s)
    arrow_up(d, cx + 0.85 * s, cy + 0.3 * s, cy - 0.6 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_geocentric(d, cx, cy, s):
    # Earth at the centre: a globe ringed by the sun and moon
    globe(d, cx, cy, 0.55 * s, SKY)
    ring(d, cx, cy, 0.95 * s, GOLD, 6)
    sun(d, cx - 0.85 * s, cy - 0.75 * s, 0.22 * s)
    moon(d, cx + 0.9 * s, cy + 0.7 * s, 0.22 * s)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_geophysics(d, cx, cy, s):
    # the physics of the Earth: a globe, a gear, a lens
    globe(d, cx - 0.2 * s, cy + 0.05 * s, 0.65 * s, SKY)
    gear(d, cx + 0.75 * s, cy - 0.5 * s, 0.4 * s, WHITE)
    mag(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_geochemistry(d, cx, cy, s):
    # the chemistry of the Earth: a globe, a bottle, a drop
    globe(d, cx - 0.2 * s, cy + 0.05 * s, 0.65 * s, SKY)
    bottle(d, cx + 0.75 * s, cy - 0.4 * s, 0.45 * s)
    drop(d, cx + 0.75 * s, cy + 0.55 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_geodesic(d, cx, cy, s):
    # the shortest line on a curved Earth: an arc across a globe
    globe(d, cx, cy + 0.05 * s, 0.7 * s, SKY)
    d.arc([cx - 0.9 * s, cy - 0.5 * s, cx + 0.9 * s, cy + 1.1 * s],
          start=200, end=340, fill=GOLD, width=8)
    _dot(d, cx - 0.55 * s, cy - 0.15 * s, 0.1 * s, RED)
    _dot(d, cx + 0.55 * s, cy - 0.15 * s, 0.1 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_geode(d, cx, cy, s):
    # a plain rock hiding crystals: two halves, gold dots inside
    d.pieslice([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
               90, 270, fill=WHITE)
    d.pieslice([cx - 0.6 * s, cy - 0.6 * s, cx + 0.6 * s, cy + 0.6 * s],
               90, 270, fill=SKY)
    _dot(d, cx - 0.35 * s, cy - 0.3 * s, 0.09 * s, GOLD)
    _dot(d, cx - 0.4 * s, cy + 0.25 * s, 0.09 * s, GOLD)
    _dot(d, cx - 0.2 * s, cy + 0.45 * s, 0.08 * s, GOLD)
    _dot(d, cx + 0.85 * s, cy - 0.75 * s, 0.09 * s, RED)


def _w_geomagnetic(d, cx, cy, s):
    # the Earth's magnetism: a globe, a magnet, a compass needle
    globe(d, cx - 0.15 * s, cy + 0.1 * s, 0.65 * s, SKY)
    magnet(d, cx + 0.8 * s, cy - 0.5 * s, 0.35 * s)
    arrow_both(d, cx - 0.9 * s, cx + 0.9 * s, cy + 0.85 * s, GOLD, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_geostationary(d, cx, cy, s):
    # a satellite that stays over one spot: globe, ring, satellite
    globe(d, cx - 0.15 * s, cy + 0.15 * s, 0.6 * s, SKY)
    ring(d, cx - 0.15 * s, cy + 0.15 * s, 0.95 * s, GOLD, 6)
    _satellite(d, cx + 0.75 * s, cy - 0.65 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_geotag(d, cx, cy, s):
    # adding a place to a photo: a globe, a flag, a tag
    globe(d, cx - 0.15 * s, cy + 0.1 * s, 0.65 * s, SKY)
    flag(d, cx + 0.8 * s, cy - 0.55 * s, 0.4 * s, GOLD)
    d.rectangle([cx + 0.5 * s, cy + 0.3 * s, cx + 1.0 * s, cy + 0.7 * s],
                fill=WHITE)
    _dot(d, cx + 0.75 * s, cy + 0.5 * s, 0.09 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_geofence(d, cx, cy, s):
    # a virtual fence on the map: a globe inside a fence frame
    d.rectangle([cx - 1.0 * s, cy - 0.85 * s, cx + 1.0 * s, cy + 0.85 * s],
                outline=GOLD, width=8)
    globe(d, cx, cy + 0.05 * s, 0.55 * s, SKY)
    flag(d, cx + 0.75 * s, cy - 0.6 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_geolocation(d, cx, cy, s):
    # finding where something is: a globe with a target on it
    globe(d, cx, cy + 0.05 * s, 0.7 * s, SKY)
    target(d, cx + 0.35 * s, cy - 0.25 * s, 0.4 * s)
    _dot(d, cx + 0.35 * s, cy - 0.25 * s, 0.1 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_geomorphology(d, cx, cy, s):
    # the study of landforms: mountains, a river, a ruler
    _mountain(d, cx - 0.35 * s, cy - 0.1 * s, 0.6 * s)
    _mountain(d, cx + 0.55 * s, cy + 0.1 * s, 0.45 * s, SKY)
    waves(d, cx, cy + 0.75 * s, 0.7 * s, SKY, n=2, w=6)
    ruler(d, cx + 0.85 * s, cy - 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_geosphere(d, cx, cy, s):
    # the solid Earth in layers: a globe with concentric rings
    globe(d, cx, cy, 0.65 * s, SKY)
    ring(d, cx, cy, 0.45 * s, GOLD, 6)
    ring(d, cx, cy, 0.25 * s, WHITE, 6)
    _dot(d, cx, cy, 0.1 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_geotextile(d, cx, cy, s):
    # woven cloth that holds the ground: a grid over the soil
    net_grid(d, cx, cy - 0.1 * s, 0.8 * s)
    d.line([(cx - 1.05 * s, cy + 0.8 * s), (cx + 1.05 * s, cy + 0.8 * s)],
           fill=GOLD, width=7)
    sprout(d, cx + 0.85 * s, cy + 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_geoblocking(d, cx, cy, s):
    # blocking by region: a globe, a red X, a lock
    globe(d, cx - 0.15 * s, cy + 0.05 * s, 0.65 * s, SKY)
    redx(d, cx - 0.15 * s, cy + 0.05 * s, 0.5 * s, RED, 11)
    lock(d, cx + 0.85 * s, cy - 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_geohazard(d, cx, cy, s):
    # danger from the ground: a mountain cracked, a flame
    _mountain(d, cx - 0.15 * s, cy + 0.05 * s, 0.7 * s)
    d.line([(cx - 0.4 * s, cy - 0.5 * s), (cx - 0.1 * s, cy),
            (cx - 0.35 * s, cy + 0.45 * s)], fill=RED, width=7,
           joint='curve')
    flame(d, cx + 0.8 * s, cy - 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_geopark(d, cx, cy, s):
    # a park of famous geology: a mountain, a tree, a sign
    _mountain(d, cx - 0.25 * s, cy - 0.05 * s, 0.65 * s)
    tree(d, cx + 0.8 * s, cy + 0.4 * s, 0.35 * s)
    sign_board(d, cx - 0.85 * s, cy + 0.45 * s, 0.35 * s)
    flag(d, cx + 0.85 * s, cy - 0.65 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_georeference(d, cx, cy, s):
    # pinning a map to real places: a globe, a grid, a target
    globe(d, cx, cy + 0.05 * s, 0.65 * s, SKY)
    net_grid(d, cx, cy + 0.05 * s, 0.65 * s)
    target(d, cx + 0.75 * s, cy - 0.55 * s, 0.35 * s)
    _dot(d, cx + 0.75 * s, cy - 0.55 * s, 0.09 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_geosynchronous(d, cx, cy, s):
    # matching the Earth's spin: globe, ring, satellite, a clock
    globe(d, cx - 0.15 * s, cy + 0.15 * s, 0.6 * s, SKY)
    ring(d, cx - 0.15 * s, cy + 0.15 * s, 0.95 * s, GOLD, 6)
    _satellite(d, cx + 0.75 * s, cy - 0.65 * s, 0.28 * s)
    clock(d, cx - 0.85 * s, cy - 0.65 * s, 0.28 * s)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_geotourism(d, cx, cy, s):
    # travel to see the land itself: a mountain, a traveller, a camera
    _mountain(d, cx - 0.2 * s, cy - 0.05 * s, 0.65 * s)
    figure(d, cx + 0.7 * s, cy + 0.35 * s, 0.5 * s, WHITE)
    _smile(d, cx + 0.7 * s, cy + 0.35 * s, 0.5 * s)
    photo(d, cx + 0.75 * s, cy - 0.55 * s, 0.32 * s)
    sun(d, cx - 0.9 * s, cy - 0.7 * s, 0.25 * s)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ hydro- video
def _w_hydroelectric(d, cx, cy, s):
    # power from falling water: a dam wall, falling water, a bolt
    d.rectangle([cx - 1.0 * s, cy - 0.85 * s, cx - 0.2 * s, cy + 0.85 * s],
                fill=WHITE)
    waves(d, cx + 0.45 * s, cy - 0.5 * s, 0.45 * s, SKY, n=2, w=6)
    d.line([(cx + 0.2 * s, cy - 0.2 * s), (cx + 0.2 * s, cy + 0.85 * s)],
           fill=SKY, width=8)
    _bolt(d, cx + 0.75 * s, cy + 0.45 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_hydraulic(d, cx, cy, s):
    # power through water pressure: a pipe, a drop, a down arrow
    d.rectangle([cx - 1.05 * s, cy - 0.5 * s, cx + 1.05 * s, cy],
                fill=WHITE)
    d.rectangle([cx + 0.55 * s, cy, cx + 0.85 * s, cy + 0.85 * s],
                fill=SKY)
    drop(d, cx + 0.7 * s, cy + 0.55 * s, 0.25 * s, SKY)
    arrow_down(d, cx - 0.6 * s, cy + 0.1 * s, cy + 0.85 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_hydrogen(d, cx, cy, s):
    # the lightest element: one atom, one electron, marked H
    _dot(d, cx - 0.1 * s, cy, 0.16 * s, GOLD)
    ring(d, cx - 0.1 * s, cy, 0.75 * s, WHITE, 7)
    _dot(d, cx + 0.65 * s, cy - 0.35 * s, 0.12 * s, SKY)
    txt(d, cx + 0.85 * s, cy - 0.6 * s, 'H', 56)
    drop(d, cx - 0.9 * s, cy + 0.6 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hydrant(d, cx, cy, s):
    # the red street water post: a hydrant with a drop
    d.rectangle([cx - 0.3 * s, cy - 0.55 * s, cx + 0.3 * s, cy + 0.85 * s],
                fill=RED)
    d.pieslice([cx - 0.35 * s, cy - 1.0 * s, cx + 0.35 * s, cy - 0.3 * s],
               180, 360, fill=RED)
    d.rectangle([cx - 0.6 * s, cy - 0.1 * s, cx - 0.3 * s, cy + 0.15 * s],
                fill=RED)
    d.rectangle([cx + 0.3 * s, cy - 0.1 * s, cx + 0.6 * s, cy + 0.15 * s],
                fill=RED)
    drop(d, cx + 0.85 * s, cy - 0.55 * s, 0.28 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hydrate(d, cx, cy, s):
    # giving the body water: a figure drinking, a drop, a check
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.25 * s, 0.65 * s)
    cup(d, cx + 0.65 * s, cy - 0.15 * s, 0.55 * s)
    drop(d, cx + 0.65 * s, cy - 0.75 * s, 0.28 * s, SKY)
    check(d, cx + 0.85 * s, cy + 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hydroplane(d, cx, cy, s):
    # a tyre skimming on water: a car over waves, sliding on
    car(d, cx - 0.1 * s, cy - 0.3 * s, 0.7 * s)
    waves(d, cx, cy + 0.6 * s, 0.9 * s, SKY, n=2, w=6)
    arrow_right(d, cx - 0.9 * s, cx + 0.9 * s, cy - 0.85 * s, GOLD, w=6)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, RED)


def _w_hydroponics(d, cx, cy, s):
    # growing plants in water, no soil: a sprout in a cup of water
    cup(d, cx, cy + 0.35 * s, 0.7 * s)
    sprout(d, cx, cy - 0.35 * s, 0.6 * s)
    drop(d, cx + 0.85 * s, cy - 0.6 * s, 0.28 * s, SKY)
    waves(d, cx, cy + 0.55 * s, 0.5 * s, SKY, n=2, w=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hydrofoil(d, cx, cy, s):
    # a boat that lifts on underwater wings: a boat over a foil
    boat(d, cx - 0.1 * s, cy - 0.35 * s, 0.7 * s)
    d.line([(cx - 0.6 * s, cy + 0.5 * s), (cx + 0.6 * s, cy + 0.5 * s)],
           fill=GOLD, width=7)
    d.line([(cx - 0.3 * s, cy + 0.1 * s), (cx - 0.3 * s, cy + 0.5 * s)],
           fill=WHITE, width=6)
    d.line([(cx + 0.3 * s, cy + 0.1 * s), (cx + 0.3 * s, cy + 0.5 * s)],
           fill=WHITE, width=6)
    waves(d, cx, cy + 0.8 * s, 0.8 * s, SKY, n=2, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hydrosphere(d, cx, cy, s):
    # all the water on Earth: a globe covered in waves
    globe(d, cx, cy + 0.05 * s, 0.7 * s, SKY)
    waves(d, cx, cy + 0.2 * s, 0.6 * s, WHITE, n=2, w=6)
    drop(d, cx - 0.85 * s, cy - 0.7 * s, 0.28 * s, SKY)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hydrophobia(d, cx, cy, s):
    # fear of water: a frowning figure, a drop, a red X
    figure(d, cx - 0.15 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _frown(d, cx - 0.15 * s, cy + 0.25 * s, 0.7 * s)
    drop(d, cx + 0.8 * s, cy - 0.5 * s, 0.35 * s, SKY)
    redx(d, cx + 0.8 * s, cy - 0.5 * s, 0.28 * s, RED, 9)
    waves(d, cx - 0.15 * s, cy + 0.9 * s, 0.7 * s, SKY, n=2, w=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hydrophilic(d, cx, cy, s):
    # loving water: a drop sinking into the water, arrows in
    drop(d, cx, cy - 0.45 * s, 0.4 * s, SKY)
    arrow_down(d, cx, cy - 0.05 * s, cy + 0.35 * s, GOLD, w=7)
    waves(d, cx, cy + 0.65 * s, 0.8 * s, SKY, n=3, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_hydrophobic(d, cx, cy, s):
    # hating water: a drop beading up, pushed away from the water
    drop(d, cx, cy - 0.45 * s, 0.4 * s, SKY)
    arrow_up(d, cx, cy - 0.05 * s, cy - 0.55 * s, GOLD, w=7)
    waves(d, cx, cy + 0.65 * s, 0.8 * s, SKY, n=3, w=6)
    d.line([(cx - 1.0 * s, cy + 0.3 * s), (cx + 1.0 * s, cy + 0.3 * s)],
           fill=RED, width=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hydrocarbon(d, cx, cy, s):
    # a molecule of carbon and hydrogen: dots joined by lines
    _dot(d, cx, cy, 0.18 * s, GOLD)
    for dx, dy, col in ((-0.7, -0.55, WHITE), (0.7, -0.55, WHITE),
                        (-0.7, 0.55, SKY), (0.7, 0.55, SKY)):
        d.line([(cx, cy), (cx + dx * s, cy + dy * s)], fill=WHITE, width=6)
        _dot(d, cx + dx * s, cy + dy * s, 0.14 * s, col)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_hydrolysis(d, cx, cy, s):
    # splitting with water: a molecule pulled apart by a drop
    _dot(d, cx - 0.55 * s, cy - 0.1 * s, 0.16 * s, GOLD)
    _dot(d, cx + 0.55 * s, cy - 0.1 * s, 0.16 * s, WHITE)
    arrow_left(d, cx - 0.15 * s, cx - 0.85 * s, cy - 0.5 * s, SKY, w=6)
    arrow_right(d, cx + 0.15 * s, cx + 0.85 * s, cy - 0.5 * s, SKY, w=6)
    drop(d, cx, cy + 0.6 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hydrometer(d, cx, cy, s):
    # a gauge that floats in liquid: a tube in a cup, scale ticks
    cup(d, cx, cy + 0.35 * s, 0.75 * s)
    d.rectangle([cx - 0.15 * s, cy - 0.85 * s, cx + 0.15 * s, cy + 0.7 * s],
                fill=WHITE)
    for dy in (-0.5, -0.2, 0.1, 0.4):
        d.line([(cx + 0.15 * s, cy + dy * s), (cx + 0.4 * s, cy + dy * s)],
               fill=GOLD, width=5)
    _dot(d, cx, cy + 0.7 * s, 0.12 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_hydrophone(d, cx, cy, s):
    # a microphone under water: a mic ringed by sound waves
    ring(d, cx, cy, 0.55 * s, WHITE, 8)
    _dot(d, cx, cy, 0.16 * s, GOLD)
    waves(d, cx - 0.7 * s, cy - 0.6 * s, 0.3 * s, SKY, n=2, w=5)
    waves(d, cx + 0.7 * s, cy + 0.6 * s, 0.3 * s, SKY, n=2, w=5)
    waves(d, cx, cy + 0.85 * s, 0.7 * s, SKY, n=2, w=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hydrotherapy(d, cx, cy, s):
    # healing in water: a figure in a bath, a drop, a plus
    waves(d, cx, cy + 0.55 * s, 0.85 * s, SKY, n=3, w=6)
    figure(d, cx - 0.2 * s, cy - 0.1 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy - 0.1 * s, 0.65 * s)
    drop(d, cx + 0.85 * s, cy - 0.6 * s, 0.28 * s, SKY)
    _plus(d, cx - 0.9 * s, cy - 0.6 * s, 0.25 * s, RED, w=8)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_hydrothermal(d, cx, cy, s):
    # hot water from the Earth: a spring, steam, a flame
    waves(d, cx, cy + 0.5 * s, 0.85 * s, SKY, n=3, w=6)
    flame(d, cx - 0.5 * s, cy - 0.35 * s, 0.35 * s)
    drop(d, cx + 0.6 * s, cy - 0.4 * s, 0.3 * s, SKY)
    _dot(d, cx + 0.6 * s, cy - 0.75 * s, 0.08 * s, WHITE)
    _dot(d, cx + 0.85 * s, cy - 0.55 * s, 0.08 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hydropower(d, cx, cy, s):
    # power from water itself: falling waves and a bolt
    waves(d, cx - 0.2 * s, cy - 0.55 * s, 0.6 * s, SKY, n=2, w=6)
    d.line([(cx - 0.2 * s, cy - 0.2 * s), (cx - 0.2 * s, cy + 0.6 * s)],
           fill=SKY, width=8)
    d.line([(cx + 0.25 * s, cy - 0.2 * s), (cx + 0.25 * s, cy + 0.6 * s)],
           fill=SKY, width=8)
    _bolt(d, cx + 0.8 * s, cy + 0.3 * s, 0.45 * s, GOLD)
    waves(d, cx - 0.2 * s, cy + 0.8 * s, 0.6 * s, SKY, n=2, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_hydrodynamic(d, cx, cy, s):
    # how water flows around things: a boat with flow arrows
    boat(d, cx - 0.1 * s, cy - 0.3 * s, 0.7 * s)
    arrow_right(d, cx - 1.0 * s, cx + 1.0 * s, cy + 0.45 * s, SKY, w=7)
    waves(d, cx, cy + 0.8 * s, 0.8 * s, SKY, n=2, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ ideo- video
def _w_ideology(d, cx, cy, s):
    # a system of ideas: a book, a bulb, a gold ring
    book(d, cx - 0.2 * s, cy + 0.25 * s, 0.7 * s)
    bulb(d, cx + 0.65 * s, cy - 0.55 * s, 0.4 * s)
    ring(d, cx - 0.2 * s, cy + 0.25 * s, 0.95 * s, GOLD, 6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_ideologue(d, cx, cy, s):
    # one who preaches an ideology: a figure with book and megaphone
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    book(d, cx + 0.6 * s, cy - 0.35 * s, 0.5 * s)
    megaphone(d, cx + 0.6 * s, cy + 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_ideal(d, cx, cy, s):
    # perfect, as good as it can be: a sun, a heart, a ring, a check
    sun(d, cx - 0.5 * s, cy - 0.45 * s, 0.4 * s)
    heart(d, cx + 0.35 * s, cy + 0.05 * s, 0.5 * s, RED)
    ring(d, cx + 0.35 * s, cy + 0.05 * s, 0.75 * s, GOLD, 6)
    check(d, cx + 0.85 * s, cy + 0.65 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_idealist(d, cx, cy, s):
    # one who chases the ideal: a figure reaching for the sun
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _arms_up(d, cx - 0.15 * s, cy + 0.3 * s, 0.7 * s)
    _smile(d, cx - 0.15 * s, cy + 0.3 * s, 0.7 * s)
    sun(d, cx + 0.8 * s, cy - 0.6 * s, 0.32 * s)
    heart(d, cx - 0.9 * s, cy - 0.55 * s, 0.25 * s, RED)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_idealize(d, cx, cy, s):
    # making something seem perfect: a figure lifting a heart up
    figure(d, cx - 0.2 * s, cy + 0.35 * s, 0.65 * s, WHITE)
    heart(d, cx + 0.55 * s, cy - 0.5 * s, 0.4 * s, RED)
    arrow_up(d, cx + 0.55 * s, cy + 0.1 * s, cy - 0.7 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_ideograph(d, cx, cy, s):
    # a character that pictures its meaning: a tree glyph in a frame
    d.rectangle([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
                outline=WHITE, width=8)
    tree(d, cx, cy + 0.1 * s, 0.55 * s)
    sun(d, cx + 0.55 * s, cy - 0.55 * s, 0.22 * s)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_ideogram(d, cx, cy, s):
    # a written sign for an idea: a sun glyph inside a ring
    ring(d, cx, cy, 0.9 * s, GOLD, 8)
    sun(d, cx, cy, 0.45 * s)
    _dot(d, cx - 0.55 * s, cy + 0.55 * s, 0.1 * s, SKY)
    _dot(d, cx + 0.55 * s, cy + 0.55 * s, 0.1 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ideological(d, cx, cy, s):
    # of an ideology: a book, a flag, the globe
    book(d, cx - 0.25 * s, cy + 0.2 * s, 0.7 * s)
    flag(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s, GOLD)
    globe(d, cx + 0.75 * s, cy + 0.55 * s, 0.32 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_ideate(d, cx, cy, s):
    # coming up with an idea: a figure with a bulb and sparks
    figure(d, cx - 0.3 * s, cy + 0.3 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.3 * s, cy + 0.3 * s, 0.65 * s)
    bulb(d, cx + 0.7 * s, cy - 0.45 * s, 0.4 * s)
    _dot(d, cx + 0.9 * s, cy + 0.2 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.45 * s, cy + 0.25 * s, 0.08 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ideation(d, cx, cy, s):
    # the forming of an idea: a bulb with ideas spreading out
    bulb(d, cx, cy - 0.1 * s, 0.6 * s)
    _dot(d, cx - 0.85 * s, cy - 0.6 * s, 0.1 * s, GOLD)
    _dot(d, cx + 0.85 * s, cy - 0.6 * s, 0.1 * s, SKY)
    _dot(d, cx - 0.95 * s, cy + 0.45 * s, 0.1 * s, RED)
    _dot(d, cx + 0.95 * s, cy + 0.45 * s, 0.1 * s, GOLD)
    arrow_up(d, cx - 0.85 * s, cy - 0.2 * s, cy - 0.8 * s, SKY, w=5)
    arrow_up(d, cx + 0.85 * s, cy - 0.2 * s, cy - 0.8 * s, GOLD, w=5)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, GOLD)


def _w_idealistic(d, cx, cy, s):
    # full of ideals: a figure with a heart under the sun
    figure(d, cx - 0.2 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.2 * s, cy + 0.3 * s, 0.7 * s)
    heart(d, cx + 0.8 * s, cy - 0.5 * s, 0.32 * s, RED)
    sun(d, cx - 0.9 * s, cy - 0.7 * s, 0.25 * s)
    _dot(d, cx + 0.95 * s, cy + 0.8 * s, 0.09 * s, GOLD)


def _w_idealization(d, cx, cy, s):
    # the act of making ideal: a heart rising in a gold ring
    heart(d, cx, cy - 0.35 * s, 0.45 * s, RED)
    ring(d, cx, cy - 0.35 * s, 0.7 * s, GOLD, 6)
    arrow_up(d, cx - 0.85 * s, cy + 0.5 * s, cy - 0.5 * s, SKY, w=6)
    figure(d, cx + 0.8 * s, cy + 0.55 * s, 0.35 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ideomotor(d, cx, cy, s):
    # movement moved by an idea: a figure, a bulb, a forward arrow
    figure(d, cx - 0.35 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    bulb(d, cx + 0.6 * s, cy - 0.55 * s, 0.35 * s)
    arrow_right(d, cx - 0.2 * s, cx + 1.0 * s, cy + 0.6 * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_ideophone(d, cx, cy, s):
    # a word that sounds like what it means: speech + music notes
    _bubble(d, cx - 0.2 * s, cy - 0.2 * s, 0.8 * s)
    music_note(d, cx - 0.35 * s, cy - 0.2 * s, 0.35 * s)
    music_note(d, cx + 0.75 * s, cy + 0.45 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_ideography(d, cx, cy, s):
    # the writing of idea-characters: a book of glyphs and a pencil
    book(d, cx - 0.2 * s, cy + 0.1 * s, 0.75 * s)
    tree(d, cx - 0.35 * s, cy - 0.05 * s, 0.3 * s)
    sun(d, cx + 0.05 * s, cy + 0.35 * s, 0.2 * s)
    pencil(d, cx + 0.8 * s, cy - 0.45 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_ideocratic(d, cx, cy, s):
    # ruled by an ideology: a crown, a book, the globe
    _crown(d, cx, cy - 0.5 * s, 0.6 * s)
    book(d, cx - 0.15 * s, cy + 0.35 * s, 0.55 * s)
    globe(d, cx + 0.85 * s, cy - 0.55 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)

# ------------------------------------------------------------------ thumbnails
def _p_prefix_eco(d, cx, cy, s):
    """eco- thumbnail: the living Earth — a globe, a tree, a sprout."""
    globe(d, cx, cy + 0.1 * s, 0.65 * s, SKY)
    tree(d, cx - 0.2 * s, cy + 0.25 * s, 0.4 * s)
    sprout(d, cx + 0.85 * s, cy - 0.6 * s, 0.35 * s)
    sun(d, cx - 0.85 * s, cy - 0.7 * s, 0.25 * s)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_electro(d, cx, cy, s):
    """electro- thumbnail: electric charge — a bolt in a ring."""
    _bolt(d, cx, cy + 0.05 * s, 0.7 * s, GOLD)
    ring(d, cx, cy + 0.05 * s, 0.95 * s, WHITE, 7)
    _dot(d, cx - 0.9 * s, cy - 0.75 * s, 0.1 * s, SKY)
    _dot(d, cx + 0.9 * s, cy + 0.8 * s, 0.1 * s, RED)


def _p_prefix_geo(d, cx, cy, s):
    """geo- thumbnail: the Earth itself — a globe over a mountain."""
    globe(d, cx, cy - 0.3 * s, 0.55 * s, SKY)
    _mountain(d, cx, cy + 0.55 * s, 0.6 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_hydro(d, cx, cy, s):
    """hydro- thumbnail: water — a drop over waves."""
    drop(d, cx, cy - 0.35 * s, 0.5 * s, SKY)
    waves(d, cx, cy + 0.55 * s, 0.85 * s, SKY, n=3, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_ideo(d, cx, cy, s):
    """ideo- thumbnail: an idea — a bulb over a book."""
    bulb(d, cx, cy - 0.4 * s, 0.55 * s)
    book(d, cx, cy + 0.5 * s, 0.6 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)

# ------------------------------------------------------------------ registry
PICTOS = {
    'ecosystem': _w_ecosystem, 'ecotourism': _w_ecotourism,
    'eco-friendly': _w_eco_friendly, 'ecosphere': _w_ecosphere,
    'ecocide': _w_ecocide, 'ecotone': _w_ecotone,
    'ecotype': _w_ecotype, 'eco-labelling': _w_eco_labelling,
    'ecovillage': _w_ecovillage, 'ecohouse': _w_ecohouse,
    'eco-warrior': _w_eco_warrior, 'ecofascism': _w_ecofascism,
    'eco-anxiety': _w_eco_anxiety, 'ecocriticism': _w_ecocriticism,
    'ecohydrology': _w_ecohydrology, 'ecophysiology': _w_ecophysiology,
    'ecotoxicology': _w_ecotoxicology, 'ecoterrorism': _w_ecoterrorism,
    'ecozone': _w_ecozone, 'ecofeminism': _w_ecofeminism,
    'ecotopia': _w_ecotopia,
    'electromagnetic': _w_electromagnetic, 'electrocute': _w_electrocute,
    'electrolysis': _w_electrolysis, 'electrode': _w_electrode,
    'electrolyte': _w_electrolyte, 'electromagnet': _w_electromagnet,
    'electron': _w_electron, 'electrocardiogram': _w_electrocardiogram,
    'electroencephalogram': _w_electroencephalogram,
    'electroplate': _w_electroplate, 'electroshock': _w_electroshock,
    'electrostatic': _w_electrostatic,
    'electrophoresis': _w_electrophoresis,
    'electrochemical': _w_electrochemical,
    'electrodynamics': _w_electrodynamics,
    'electroluminescence': _w_electroluminescence,
    'electromotive': _w_electromotive,
    'electronegativity': _w_electronegativity,
    'electroporation': _w_electroporation,
    'electrosurgery': _w_electrosurgery,
    'electrotherapy': _w_electrotherapy,
    'electrovibration': _w_electrovibration,
    'geopolitics': _w_geopolitics, 'geothermal': _w_geothermal,
    'geocentric': _w_geocentric, 'geophysics': _w_geophysics,
    'geochemistry': _w_geochemistry, 'geodesic': _w_geodesic,
    'geode': _w_geode, 'geomagnetic': _w_geomagnetic,
    'geostationary': _w_geostationary, 'geotag': _w_geotag,
    'geofence': _w_geofence, 'geolocation': _w_geolocation,
    'geomorphology': _w_geomorphology, 'geosphere': _w_geosphere,
    'geotextile': _w_geotextile, 'geoblocking': _w_geoblocking,
    'geohazard': _w_geohazard, 'geopark': _w_geopark,
    'georeference': _w_georeference, 'geosynchronous': _w_geosynchronous,
    'geotourism': _w_geotourism,
    'hydroelectric': _w_hydroelectric, 'hydraulic': _w_hydraulic,
    'hydrogen': _w_hydrogen, 'hydrant': _w_hydrant,
    'hydrate': _w_hydrate, 'hydroplane': _w_hydroplane,
    'hydroponics': _w_hydroponics, 'hydrofoil': _w_hydrofoil,
    'hydrosphere': _w_hydrosphere, 'hydrophobia': _w_hydrophobia,
    'hydrophilic': _w_hydrophilic, 'hydrophobic': _w_hydrophobic,
    'hydrocarbon': _w_hydrocarbon, 'hydrolysis': _w_hydrolysis,
    'hydrometer': _w_hydrometer, 'hydrophone': _w_hydrophone,
    'hydrotherapy': _w_hydrotherapy, 'hydrothermal': _w_hydrothermal,
    'hydropower': _w_hydropower, 'hydrodynamic': _w_hydrodynamic,
    'ideology': _w_ideology, 'ideologue': _w_ideologue,
    'ideal': _w_ideal, 'idealist': _w_idealist,
    'idealize': _w_idealize, 'ideograph': _w_ideograph,
    'ideogram': _w_ideogram, 'ideological': _w_ideological,
    'ideate': _w_ideate, 'ideation': _w_ideation,
    'idealistic': _w_idealistic, 'idealization': _w_idealization,
    'ideomotor': _w_ideomotor, 'ideophone': _w_ideophone,
    'ideography': _w_ideography, 'ideocratic': _w_ideocratic,
    'prefix-eco': _p_prefix_eco,
    'prefix-electro': _p_prefix_electro,
    'prefix-geo': _p_prefix_geo,
    'prefix-hydro': _p_prefix_hydro,
    'prefix-ideo': _p_prefix_ideo,
}
