#!/usr/bin/env python3
"""Pictograms for Pictorary Batch 1 group 5 — suffixes -ment and -ous.

45 word pictograms + 2 suffix thumbnails (47 total).

Style: same flat pictogram style as picto_v11/picto_v12 (navy +
gold/white/sky/red/green, faceless, no busy background). Reuses
picto_v12's helpers plus the video module's primitives (P.*). Text
inside pictures is numbers / unit symbols only.

Each fn(d, cx, cy, s): draws one meaning-picture centred at (cx, cy).
s is the half-width unit; the picture spans roughly cx +/- 1.6*s.

Render: tools/render_v14_ment_ous.py (same crop/pad/resize as
render_v12.py; thumbnails: crop to bbox, pad to square, no upscale).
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
star = V.star
coin = V.coin
waves = V.waves
wind_lines = V.wind_lines
cloud = V.cloud
road_h = V.road_h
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
doc = V.doc
fig2 = V.fig2
fig3 = V.fig3
redx = V.redx
mag = V.mag
bottle = V.bottle
gear = V.gear
cup = V.cup
ring = V.ring
dots = V.dots
scale = V.scale
drop = V.drop
flame = V.flame
envelope = V.envelope
car = V.car
lock = V.lock


# ------------------------------------------------------------------ helpers
def warn_triangle(d, cx, cy, s, color=RED):
    """Warning triangle sign with '!' (symbol, not a word)."""
    d.polygon([(cx, cy - 0.95 * s), (cx + 0.95 * s, cy + 0.7 * s),
               (cx - 0.95 * s, cy + 0.7 * s)], outline=color, width=10)
    txt(d, cx, cy + 0.05 * s, '!', 0.55 * s, color)


def gem(d, cx, cy, s, color=SKY):
    """Diamond / gem: faceted top + pointed bottom."""
    d.polygon([(cx - 0.7 * s, cy - 0.35 * s), (cx + 0.7 * s, cy - 0.35 * s),
               (cx + 0.45 * s, cy + 0.15 * s), (cx, cy + 0.85 * s),
               (cx - 0.45 * s, cy + 0.15 * s)], fill=color)
    d.line([(cx - 0.7 * s, cy - 0.35 * s), (cx + 0.7 * s, cy - 0.35 * s)],
           fill=WHITE, width=6)
    d.line([(cx - 0.35 * s, cy - 0.35 * s), (cx - 0.2 * s, cy + 0.15 * s)],
           fill=WHITE, width=5)
    d.line([(cx + 0.35 * s, cy - 0.35 * s), (cx + 0.2 * s, cy + 0.15 * s)],
           fill=WHITE, width=5)


def mountains(d, cx, cy, s, color=WHITE):
    """Two peaks, the taller one snow-capped."""
    d.polygon([(cx - 1.3 * s, cy + 0.8 * s), (cx - 0.55 * s, cy - 0.6 * s),
               (cx + 0.2 * s, cy + 0.8 * s)], fill=SKY)
    d.polygon([(cx - 0.3 * s, cy + 0.8 * s), (cx + 0.55 * s, cy - 0.95 * s),
               (cx + 1.3 * s, cy + 0.8 * s)], fill=color)
    d.polygon([(cx + 0.55 * s, cy - 0.95 * s), (cx + 0.85 * s, cy - 0.4 * s),
               (cx + 0.55 * s, cy - 0.15 * s), (cx + 0.25 * s, cy - 0.4 * s)],
              fill=NAVY)


def mask(d, cx, cy, s, color=WHITE):
    """Comedy-mask prop: rounded mask with navy eye holes + smile arc."""
    d.ellipse([cx - 0.7 * s, cy - 0.55 * s, cx + 0.7 * s, cy + 0.55 * s],
              fill=color)
    d.ellipse([cx - 0.45 * s, cy - 0.3 * s, cx - 0.05 * s, cy - 0.05 * s],
              fill=NAVY)
    d.ellipse([cx + 0.05 * s, cy - 0.3 * s, cx + 0.45 * s, cy - 0.05 * s],
              fill=NAVY)
    d.arc([cx - 0.3 * s, cy - 0.05 * s, cx + 0.3 * s, cy + 0.45 * s],
          start=0, end=180, fill=NAVY, width=6)


def crown(d, cx, cy, s, color=GOLD):
    d.polygon([(cx - 0.7 * s, cy + 0.35 * s), (cx - 0.7 * s, cy - 0.4 * s),
               (cx - 0.35 * s, cy - 0.05 * s), (cx, cy - 0.55 * s),
               (cx + 0.35 * s, cy - 0.05 * s), (cx + 0.7 * s, cy - 0.4 * s),
               (cx + 0.7 * s, cy + 0.35 * s)], fill=color)


def gavel(d, cx, cy, s, color=GOLD):
    d.rectangle([cx - 0.7 * s, cy - 0.9 * s, cx + 0.7 * s, cy - 0.3 * s],
                fill=color)
    d.line([(cx, cy - 0.3 * s), (cx + 0.35 * s, cy + 0.9 * s)],
           fill=WHITE, width=10)


def podium(d, cx, cy, s, color=WHITE):
    d.polygon([(cx - 0.7 * s, cy - 0.5 * s), (cx + 0.7 * s, cy - 0.5 * s),
               (cx + 0.5 * s, cy + 0.8 * s), (cx - 0.5 * s, cy + 0.8 * s)],
              fill=color)
    d.line([(cx - 0.4 * s, cy), (cx + 0.4 * s, cy)], fill=NAVY, width=5)


def worry_lines(d, cx, cy, s, color=SKY):
    """Three short wavy worry strokes above a head."""
    for i, dy in enumerate((-0.3, 0.0, 0.3)):
        pts = []
        for k in range(11):
            t = k / 10
            x = cx - 0.35 * s + t * 0.7 * s
            y = cy + dy * s + 0.06 * s * math.sin(t * math.pi * 2)
            pts.append((x, y))
        d.line(pts, fill=color, width=5, joint='curve')


def raised_arms(d, cx, cy, s, color):
    """Two raised arms on a figure centred at (cx, cy) with size s."""
    d.line([(cx - 0.25 * s, cy - 0.1 * s), (cx - 0.75 * s, cy - 0.85 * s)],
           fill=color, width=10)
    d.line([(cx + 0.25 * s, cy - 0.1 * s), (cx + 0.75 * s, cy - 0.85 * s)],
           fill=color, width=10)


def sparkles(d, cx, cy, s):
    star(d, cx - 0.55 * s, cy - 0.55 * s, 0.2 * s)
    star(d, cx + 0.55 * s, cy - 0.6 * s, 0.16 * s)
    star(d, cx + 0.6 * s, cy + 0.45 * s, 0.18 * s)


# ------------------------------------------------------------------ -ment
def _w_agreement(d, cx, cy, s):
    # two figures shake hands: clasped hands + check above
    figure(d, cx - 0.85 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    figure(d, cx + 0.85 * s, cy + 0.1 * s, 0.7 * s, SKY)
    d.ellipse([cx - 0.22 * s, cy - 0.05 * s, cx + 0.22 * s, cy + 0.35 * s],
              fill=GOLD)
    check(d, cx, cy - 0.75 * s, 0.4 * s)


def _w_development(d, cx, cy, s):
    # small building growing into a tall one + sprout
    buildings(d, cx - 0.35 * s, cy + 0.15 * s, 0.8 * s)
    sprout(d, cx + 0.95 * s, cy - 0.35 * s, 0.5 * s)
    arrow_up(d, cx + 0.95 * s, cy + 0.5 * s, cy - 0.55 * s, GOLD, w=7)


def _w_government(d, cx, cy, s):
    # official building (columns + pediment) with a flag
    d.polygon([(cx - 1.0 * s, cy - 0.45 * s), (cx, cy - 1.0 * s),
               (cx + 1.0 * s, cy - 0.45 * s)], fill=WHITE)
    for dx in (-0.7, 0.0, 0.7):
        d.rectangle([cx + (dx - 0.09) * s, cy - 0.45 * s,
                     cx + (dx + 0.09) * s, cy + 0.75 * s], fill=WHITE)
    d.rectangle([cx - 1.0 * s, cy + 0.75 * s, cx + 1.0 * s, cy + 0.95 * s],
                fill=WHITE)
    flag(d, cx, cy - 1.05 * s, 0.45 * s, GOLD)


def _w_apartment(d, cx, cy, s):
    # apartment block: tall building with many lit windows
    d.rectangle([cx - 0.85 * s, cy - 1.0 * s, cx + 0.85 * s, cy + 0.95 * s],
                fill=WHITE)
    for r in range(4):
        for c in range(3):
            x = cx + (c - 1) * 0.5 * s - 0.12 * s
            y = cy - 0.8 * s + r * 0.45 * s
            d.rectangle([x, y, x + 0.24 * s, y + 0.24 * s],
                        fill=GOLD if (r + c) % 2 == 0 else NAVY)
    d.rectangle([cx - 0.25 * s, cy + 0.55 * s, cx + 0.25 * s, cy + 0.95 * s],
                fill=NAVY)


def _w_treatment(d, cx, cy, s):
    # doctor (white) + patient (sky, lying) + medicine bottle
    figure(d, cx - 0.6 * s, cy - 0.1 * s, 0.75 * s, WHITE)
    d.rounded_rectangle([cx + 0.05 * s, cy + 0.35 * s, cx + 1.15 * s,
                         cy + 0.8 * s], radius=14, fill=SKY)
    d.ellipse([cx + 0.05 * s, cy + 0.05 * s, cx + 0.45 * s, cy + 0.45 * s],
              fill=SKY)
    bottle(d, cx + 0.85 * s, cy - 0.55 * s, 0.45 * s, GOLD)
    d.line([(cx - 0.6 * s, cy - 0.5 * s), (cx - 0.6 * s, cy - 0.75 * s)],
           fill=RED, width=6)
    d.line([(cx - 0.72 * s, cy - 0.62 * s), (cx - 0.48 * s, cy - 0.62 * s)],
           fill=RED, width=6)


def _w_punishment(d, cx, cy, s):
    # scales of justice + gavel
    scale(d, cx - 0.25 * s, cy + 0.05 * s, 0.8 * s)
    gavel(d, cx + 0.85 * s, cy - 0.45 * s, 0.5 * s)


def _w_statement(d, cx, cy, s):
    # person at a podium with a speech bubble
    figure(d, cx - 0.35 * s, cy - 0.35 * s, 0.65 * s, WHITE)
    podium(d, cx - 0.35 * s, cy + 0.55 * s, 0.6 * s)
    speech(d, cx + 0.65 * s, cy - 0.55 * s, 0.55 * s)


def _w_argument(d, cx, cy, s):
    # two figures facing off, speech bubbles, clash star between
    figure(d, cx - 0.9 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    figure(d, cx + 0.9 * s, cy + 0.25 * s, 0.65 * s, SKY)
    speech(d, cx - 0.75 * s, cy - 0.65 * s, 0.45 * s)
    speech(d, cx + 0.75 * s, cy - 0.65 * s, 0.45 * s)
    star(d, cx, cy - 0.45 * s, 0.28 * s, RED)


def _w_investment(d, cx, cy, s):
    # coins growing: small coin -> big coin with up arrow
    coin(d, cx - 0.75 * s, cy + 0.5 * s, 0.35 * s)
    coin(d, cx, cy + 0.55 * s, 0.5 * s)
    coin(d, cx + 0.7 * s, cy + 0.35 * s, 0.65 * s)
    arrow_up(d, cx + 0.85 * s, cy + 0.1 * s, cy - 0.85 * s, GOLD, w=7)


def _w_improvement(d, cx, cy, s):
    # steps going up + rising arrow
    stairs_up(d, cx - 1.15 * s, cy - 0.1 * s, 0.55 * s, 0.35 * s, n=3)
    arrow_up(d, cx + 0.85 * s, cy + 0.7 * s, cy - 0.8 * s, GOLD)


def _w_equipment(d, cx, cy, s):
    # camping gear: bag + bottle + box (tools of the trade)
    bag(d, cx - 0.55 * s, cy + 0.15 * s, 0.7 * s)
    bottle(d, cx + 0.45 * s, cy - 0.1 * s, 0.6 * s, SKY)
    box(d, cx + 0.75 * s, cy + 0.6 * s, 0.4 * s, GOLD)


def _w_advertisement(d, cx, cy, s):
    # poster board on a stand with a star
    sign_board(d, cx, cy - 0.1 * s, 0.95 * s)
    star(d, cx, cy - 0.25 * s, 0.45 * s)
    d.line([(cx - 0.5 * s, cy + 0.35 * s), (cx + 0.5 * s, cy + 0.35 * s)],
           fill=GOLD, width=7)


def _w_announcement(d, cx, cy, s):
    # megaphone + sound arcs
    megaphone(d, cx - 0.25 * s, cy, 0.9 * s)
    for r in (0.55, 0.85):
        d.arc([cx + 0.35 * s - r * s, cy - r * s,
               cx + 0.35 * s + r * s, cy + r * s],
              start=300, end=60, fill=GOLD, width=6)


def _w_replacement(d, cx, cy, s):
    # old box swapped for a new gold box; two curved swap arrows
    box(d, cx - 0.65 * s, cy + 0.35 * s, 0.55 * s, SKY)
    box(d, cx + 0.65 * s, cy + 0.35 * s, 0.55 * s, GOLD)
    d.arc([cx - 0.9 * s, cy - 1.05 * s, cx + 0.9 * s, cy - 0.05 * s],
          start=180, end=360, fill=GOLD, width=7)
    d.polygon([(cx + 0.9 * s, cy - 0.55 * s), (cx + 0.65 * s, cy - 0.3 * s),
               (cx + 1.05 * s, cy - 0.25 * s)], fill=GOLD)
    d.arc([cx - 0.9 * s, cy + 0.05 * s, cx + 0.9 * s, cy + 1.05 * s],
          start=0, end=180, fill=WHITE, width=7)
    d.polygon([(cx - 0.9 * s, cy + 0.55 * s), (cx - 0.65 * s, cy + 0.3 * s),
               (cx - 1.05 * s, cy + 0.25 * s)], fill=WHITE)


def _w_settlement(d, cx, cy, s):
    # reconciliation: two figures + heart + check
    figure(d, cx - 0.75 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    figure(d, cx + 0.75 * s, cy + 0.2 * s, 0.65 * s, SKY)
    heart(d, cx, cy - 0.55 * s, 0.4 * s)
    check(d, cx, cy + 0.85 * s, 0.3 * s, GREEN)


def _w_management(d, cx, cy, s):
    # manager with clipboard directing the building + up arrow
    buildings(d, cx - 0.55 * s, cy + 0.35 * s, 0.6 * s)
    figure(d, cx + 0.6 * s, cy - 0.05 * s, 0.7 * s, WHITE)
    clipboard(d, cx + 0.6 * s, cy + 0.45 * s, 0.4 * s)
    arrow_up(d, cx + 1.05 * s, cy + 0.2 * s, cy - 0.7 * s, GOLD, w=6)


def _w_measurement(d, cx, cy, s):
    # ruler + the thing being measured (box) with a span arrow
    ruler(d, cx, cy + 0.55 * s, 0.95 * s)
    box(d, cx, cy - 0.35 * s, 0.55 * s)
    arrow_both(d, cx - 0.55 * s, cx + 0.55 * s, cy - 0.95 * s, GOLD, w=7)


def _w_excitement(d, cx, cy, s):
    # figure with raised arms + stars bursting around
    figure(d, cx, cy + 0.15 * s, 0.8 * s, WHITE)
    raised_arms(d, cx, cy + 0.15 * s, 0.8 * s, WHITE)
    star(d, cx - 1.0 * s, cy - 0.7 * s, 0.25 * s)
    star(d, cx + 1.0 * s, cy - 0.7 * s, 0.25 * s)
    star(d, cx, cy - 1.0 * s, 0.3 * s)


def _w_disappointment(d, cx, cy, s):
    # drooping figure (sky, head bowed) + down arrow + small cloud
    figure(d, cx - 0.15 * s, cy + 0.15 * s, 0.8 * s, SKY)
    arrow_down(d, cx + 0.85 * s, cy - 0.9 * s, cy + 0.6 * s, GOLD)
    cloud(d, cx - 0.55 * s, cy - 0.85 * s, 0.35 * s, WHITE)


def _w_document(d, cx, cy, s):
    doc(d, cx, cy, 1.0 * s)
    star(d, cx + 0.85 * s, cy - 0.8 * s, 0.28 * s)


def _w_enjoyment(d, cx, cy, s):
    # happy figure + music note + sun
    figure(d, cx - 0.35 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    music_note(d, cx + 0.65 * s, cy - 0.5 * s, 0.6 * s)
    sun(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s)


def _w_payment(d, cx, cy, s):
    # coin handed over: coin + arrow to a receiving figure
    coin(d, cx - 0.7 * s, cy - 0.1 * s, 0.6 * s)
    arrow_right(d, cx - 0.1 * s, cx + 0.55 * s, cy - 0.1 * s, GOLD)
    figure(d, cx + 0.95 * s, cy + 0.15 * s, 0.65 * s, SKY)
    doc(d, cx - 0.7 * s, cy + 0.75 * s, 0.35 * s)


def _w_movement(d, cx, cy, s):
    # figure striding right + motion lines + forward arrow
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    wind_lines(d, cx + 0.35 * s, cy - 0.3 * s, 0.55 * s)
    arrow_right(d, cx - 0.9 * s, cx + 1.1 * s, cy + 0.85 * s, GOLD)


# ------------------------------------------------------------------ -ous
def _w_poisonous(d, cx, cy, s):
    # bottle + red X (a sign, not a skull face)
    bottle(d, cx - 0.15 * s, cy, 0.95 * s, RED)
    redx(d, cx + 0.55 * s, cy - 0.55 * s, 0.55 * s)
    d.line([(cx - 0.45 * s, cy + 0.3 * s), (cx + 0.15 * s, cy + 0.3 * s)],
           fill=WHITE, width=6)


def _w_mountainous(d, cx, cy, s):
    mountains(d, cx, cy + 0.25 * s, 0.95 * s)
    sun(d, cx + 0.9 * s, cy - 0.75 * s, 0.35 * s)


def _w_humorous(d, cx, cy, s):
    # figure holding up a comedy mask + laugh star
    figure(d, cx - 0.55 * s, cy + 0.15 * s, 0.75 * s, WHITE)
    mask(d, cx + 0.6 * s, cy - 0.35 * s, 0.55 * s)
    star(d, cx + 0.95 * s, cy + 0.5 * s, 0.25 * s)


def _w_generous(d, cx, cy, s):
    # figure giving a coin to another figure + heart
    figure(d, cx - 0.8 * s, cy + 0.15 * s, 0.7 * s, WHITE)
    figure(d, cx + 0.8 * s, cy + 0.15 * s, 0.7 * s, SKY)
    coin(d, cx, cy - 0.25 * s, 0.35 * s)
    heart(d, cx, cy - 0.85 * s, 0.32 * s)


def _w_curious(d, cx, cy, s):
    # figure with a magnifier looking at a star
    figure(d, cx - 0.5 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    mag(d, cx + 0.55 * s, cy - 0.3 * s, 0.6 * s)
    star(d, cx + 0.95 * s, cy + 0.55 * s, 0.22 * s)


def _w_jealous(d, cx, cy, s):
    # green-tinted figure looking sideways at a starred figure
    figure(d, cx - 0.75 * s, cy + 0.15 * s, 0.7 * s, GREEN)
    figure(d, cx + 0.7 * s, cy + 0.15 * s, 0.7 * s, GOLD)
    star(d, cx + 0.7 * s, cy - 0.75 * s, 0.35 * s)


def _w_anxious(d, cx, cy, s):
    # figure with wavy worry lines + small cloud overhead
    figure(d, cx, cy + 0.15 * s, 0.8 * s, WHITE)
    worry_lines(d, cx, cy - 0.85 * s, 0.4 * s)
    cloud(d, cx + 0.85 * s, cy - 0.7 * s, 0.35 * s, SKY)


def _w_cautious(d, cx, cy, s):
    # figure looking carefully: big eye + small warning triangle
    figure(d, cx - 0.45 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    eye(d, cx + 0.65 * s, cy - 0.5 * s, 0.5 * s)
    warn_triangle(d, cx + 0.75 * s, cy + 0.6 * s, 0.35 * s, GOLD)


def _w_ambitious(d, cx, cy, s):
    # figure climbing stairs toward a star
    stairs_up(d, cx - 1.15 * s, cy + 0.1 * s, 0.55 * s, 0.4 * s, n=3)
    figure(d, cx + 0.35 * s, cy - 0.35 * s, 0.6 * s, WHITE)
    star(d, cx + 0.85 * s, cy - 0.85 * s, 0.35 * s)


def _w_delicious(d, cx, cy, s):
    # steaming bowl of food + heart
    cup(d, cx - 0.15 * s, cy + 0.15 * s, 0.9 * s)
    for dx in (-0.3, 0.1):
        d.line([(cx + dx * s, cy - 0.75 * s), (cx + dx * s, cy - 0.45 * s)],
               fill=SKY, width=6)
    heart(d, cx + 0.85 * s, cy - 0.6 * s, 0.35 * s)


def _w_precious(d, cx, cy, s):
    # gem + sparkles
    gem(d, cx, cy + 0.1 * s, 0.9 * s)
    sparkles(d, cx, cy + 0.1 * s, 0.9 * s)


def _w_enormous(d, cx, cy, s):
    # huge box towering over a tiny box
    box(d, cx - 0.35 * s, cy, 0.9 * s)
    box(d, cx + 0.95 * s, cy + 0.65 * s, 0.28 * s, GOLD)


def _w_glorious(d, cx, cy, s):
    # sun with rays + crown + star
    sun(d, cx, cy + 0.15 * s, 0.6 * s)
    crown(d, cx, cy - 0.85 * s, 0.55 * s)
    star(d, cx + 0.95 * s, cy - 0.7 * s, 0.25 * s)


def _w_marvelous(d, cx, cy, s):
    # big star + sparkles
    star(d, cx, cy, 0.85 * s)
    star(d, cx - 1.0 * s, cy - 0.7 * s, 0.25 * s)
    star(d, cx + 1.0 * s, cy + 0.6 * s, 0.22 * s)
    star(d, cx + 0.95 * s, cy - 0.75 * s, 0.18 * s)


def _w_victorious(d, cx, cy, s):
    # trophy + star + flag
    trophy(d, cx - 0.15 * s, cy + 0.1 * s, 0.9 * s)
    star(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    flag(d, cx - 0.95 * s, cy - 0.35 * s, 0.45 * s, GOLD)


def _w_mysterious(d, cx, cy, s):
    # closed box with sparkles under a crescent moon (no '?' text)
    box(d, cx - 0.15 * s, cy + 0.3 * s, 0.8 * s, SKY)
    star(d, cx + 0.65 * s, cy - 0.55 * s, 0.25 * s)
    star(d, cx - 0.85 * s, cy - 0.35 * s, 0.2 * s)
    moon(d, cx + 0.85 * s, cy + 0.55 * s, 0.35 * s)


def _w_ridiculous(d, cx, cy, s):
    # silly figure: tilted party hat + mismatched star + wavy lines
    figure(d, cx, cy + 0.2 * s, 0.8 * s, WHITE)
    d.polygon([(cx - 0.25 * s, cy - 0.65 * s), (cx + 0.35 * s, cy - 0.7 * s),
               (cx + 0.55 * s, cy - 1.15 * s)], fill=GOLD)
    star(d, cx + 0.85 * s, cy - 0.55 * s, 0.3 * s, RED)
    wind_lines(d, cx, cy + 0.95 * s, 0.6 * s, color=SKY)


def _w_spacious(d, cx, cy, s):
    # wide open room: big outline, small figure, wide span arrows
    d.rectangle([cx - 1.25 * s, cy - 0.9 * s, cx + 1.25 * s, cy + 0.9 * s],
                outline=WHITE, width=8)
    d.line([(cx - 1.25 * s, cy + 0.55 * s), (cx + 1.25 * s, cy + 0.55 * s)],
           fill=GOLD, width=6)
    figure(d, cx - 0.7 * s, cy + 0.05 * s, 0.45 * s, SKY)
    arrow_both(d, cx - 0.9 * s, cx + 0.9 * s, cy - 0.55 * s, GOLD, w=7)


def _w_hazardous(d, cx, cy, s):
    # warning triangle sign, large
    warn_triangle(d, cx, cy, 1.0 * s, RED)
    d.line([(cx - 0.9 * s, cy + 0.95 * s), (cx + 0.9 * s, cy + 0.95 * s)],
           fill=WHITE, width=7)


def _w_famous(d, cx, cy, s):
    # figure with a big star + small crowd below
    figure(d, cx, cy - 0.25 * s, 0.75 * s, WHITE)
    star(d, cx, cy - 1.0 * s, 0.35 * s)
    fig3(d, cx, cy + 0.75 * s, 0.45 * s)


def _w_dangerous(d, cx, cy, s):
    # warning triangle + flame
    warn_triangle(d, cx - 0.15 * s, cy - 0.15 * s, 0.85 * s, RED)
    flame(d, cx + 0.75 * s, cy + 0.55 * s, 0.45 * s)


def _w_nervous(d, cx, cy, s):
    # figure with wavy shake lines + sweat drops
    figure(d, cx, cy + 0.1 * s, 0.8 * s, WHITE)
    worry_lines(d, cx - 0.85 * s, cy - 0.4 * s, 0.35 * s, SKY)
    worry_lines(d, cx + 0.85 * s, cy - 0.4 * s, 0.35 * s, SKY)
    drop(d, cx + 0.75 * s, cy - 0.85 * s, 0.3 * s)
    drop(d, cx - 0.8 * s, cy - 0.8 * s, 0.25 * s)


# ------------------------------------------------------------------ thumbs
def _p_prefix_suf_ment(d, cx, cy, s):
    """-ment thumbnail: a document (the 'thing / act') + a small gear."""
    doc(d, cx - 0.15 * s, cy, 0.9 * s)
    gear(d, cx + 0.85 * s, cy - 0.75 * s, 0.4 * s, GOLD)


def _p_prefix_suf_ous(d, cx, cy, s):
    """-ous thumbnail: a star 'filled' with smaller stars ('full of')."""
    star(d, cx, cy, 0.95 * s)
    star(d, cx - 0.3 * s, cy - 0.15 * s, 0.28 * s, WHITE)
    star(d, cx + 0.25 * s, cy + 0.3 * s, 0.2 * s, WHITE)
    star(d, cx + 0.35 * s, cy - 0.4 * s, 0.16 * s, WHITE)


# ------------------------------------------------------------------ registry
PICTOS = {
    'agreement': _w_agreement, 'development': _w_development,
    'government': _w_government, 'apartment': _w_apartment,
    'treatment': _w_treatment, 'punishment': _w_punishment,
    'statement': _w_statement, 'argument': _w_argument,
    'investment': _w_investment, 'improvement': _w_improvement,
    'equipment': _w_equipment, 'advertisement': _w_advertisement,
    'announcement': _w_announcement, 'replacement': _w_replacement,
    'settlement': _w_settlement, 'management': _w_management,
    'measurement': _w_measurement, 'excitement': _w_excitement,
    'disappointment': _w_disappointment, 'document': _w_document,
    'enjoyment': _w_enjoyment, 'payment': _w_payment,
    'movement': _w_movement,
    'poisonous': _w_poisonous, 'mountainous': _w_mountainous,
    'humorous': _w_humorous, 'generous': _w_generous,
    'curious': _w_curious, 'jealous': _w_jealous,
    'anxious': _w_anxious, 'cautious': _w_cautious,
    'ambitious': _w_ambitious, 'delicious': _w_delicious,
    'precious': _w_precious, 'enormous': _w_enormous,
    'glorious': _w_glorious, 'marvelous': _w_marvelous,
    'victorious': _w_victorious, 'mysterious': _w_mysterious,
    'ridiculous': _w_ridiculous, 'spacious': _w_spacious,
    'hazardous': _w_hazardous,
    'famous': _w_famous, 'dangerous': _w_dangerous,
    'nervous': _w_nervous,
    'prefix-suf-ment': _p_prefix_suf_ment,
    'prefix-suf-ous': _p_prefix_suf_ous,
}
