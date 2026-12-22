#!/usr/bin/env python3
"""Pictograms for Pictorary v1.2.0 — 準2級 20 prefixes (367 new word
pictograms + 20 prefix thumbnails).

Style: same flat pictogram style as picto_v11 (navy + gold/white/sky/
red/green, faceless, no busy background). Reuses picto_v11's helpers
and its PICTOS dict as bases (V.PICTOS['interact'] etc.) plus the video
module's primitives (P.*). Text inside pictures is numbers / unit
symbols only (same rule as the video pictograms).

Each fn(d, cx, cy, s): draws one meaning-picture centred at (cx, cy).
s is the half-width unit; the picture spans roughly cx +/- 1.6*s.

Prefix composers (small motif added to the base concept):
  two()    two figures side by side (co- / inter- "together")
  mag()    magnifier ring + handle (micro- "small")
  redx()   red X over the picture (non- "not")
  half()   gold half-disc (semi- "half")
  dots3()  three gold dots (tri- "three")
  dots5()  five gold dots (multi- "many")
  dot1()   one gold dot (mono- / uni- "one")
  uline()  gold line above the picture (sub- "under")
  waves_r() radio waves (tele- "far")
  across() gold arrow across (trans- "across")
  out_a()  arrow out of a box (ex- "out")
  in_a()   arrow into a box (en- "in / make")
  wrong()  small red X at the corner (mis- "wrongly")
  down_a() gold down arrow (de- "down / remove")

Render: tools/render_v12.py (same crop/pad/resize as render_v11.py).
The 18 run1 video words are NOT drawn here — they are exported from
the video module (grade_pre2_prefix_v3_picto.draw_picto_pre2).
The 28 words that already have a PNG (3級 inter-/pro- overlaps) are
NOT drawn here either — render_v12 skips existing files.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import picto_v11 as V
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


# ------------------------------------------------------------------ helpers
def fig2(d, cx, cy, s, c1=WHITE, c2=SKY):
    figure(d, cx - 0.55 * s, cy, 0.62 * s, c1)
    figure(d, cx + 0.55 * s, cy, 0.62 * s, c2)


def fig3(d, cx, cy, s):
    figure(d, cx - 0.85 * s, cy + 0.1 * s, 0.55 * s, WHITE)
    figure(d, cx, cy - 0.15 * s, 0.6 * s, GOLD)
    figure(d, cx + 0.85 * s, cy + 0.1 * s, 0.55 * s, SKY)


def envelope(d, cx, cy, s, color=WHITE):
    d.rectangle([cx - 1.0 * s, cy - 0.65 * s, cx + 1.0 * s, cy + 0.65 * s],
                fill=color)
    d.polygon([(cx - 1.0 * s, cy - 0.65 * s), (cx + 1.0 * s, cy - 0.65 * s),
               (cx, cy + 0.15 * s)], outline=NAVY, width=6)
    d.line([(cx - 1.0 * s, cy + 0.65 * s), (cx, cy + 0.05 * s),
            (cx + 1.0 * s, cy + 0.65 * s)], fill=NAVY, width=6)


def doc(d, cx, cy, s, color=WHITE):
    d.rectangle([cx - 0.7 * s, cy - 0.95 * s, cx + 0.7 * s, cy + 0.95 * s],
                fill=color)
    for i, dy in enumerate((-0.55, -0.2, 0.15, 0.5)):
        d.line([(cx - 0.45 * s, cy + dy * s), (cx + 0.45 * s, cy + dy * s)],
               fill=NAVY, width=6)


def lock(d, cx, cy, s, color=GOLD):
    d.arc([cx - 0.45 * s, cy - 0.9 * s, cx + 0.45 * s, cy + 0.1 * s],
          180, 360, fill=color, width=10)
    d.rectangle([cx - 0.7 * s, cy - 0.35 * s, cx + 0.7 * s, cy + 0.75 * s],
                fill=color)
    d.ellipse([cx - 0.12 * s, cy - 0.05 * s, cx + 0.12 * s, cy + 0.2 * s],
              fill=NAVY)


def gear(d, cx, cy, s, color=WHITE):
    for k in range(8):
        a = k * math.pi / 4
        x0, y0 = cx + 0.75 * s * math.cos(a), cy + 0.75 * s * math.sin(a)
        x1, y1 = cx + 1.05 * s * math.cos(a), cy + 1.05 * s * math.sin(a)
        d.line([(x0, y0), (x1, y1)], fill=color, width=12)
    d.ellipse([cx - 0.6 * s, cy - 0.6 * s, cx + 0.6 * s, cy + 0.6 * s],
              outline=color, width=10)
    d.ellipse([cx - 0.18 * s, cy - 0.18 * s, cx + 0.18 * s, cy + 0.18 * s],
              fill=color)


def wheel(d, cx, cy, s, color=WHITE):
    d.ellipse([cx - 0.8 * s, cy - 0.8 * s, cx + 0.8 * s, cy + 0.8 * s],
              outline=color, width=10)
    for k in range(3):
        a = k * math.pi / 3
        d.line([(cx - 0.7 * s * math.cos(a), cy - 0.7 * s * math.sin(a)),
                (cx + 0.7 * s * math.cos(a), cy + 0.7 * s * math.sin(a))],
               fill=color, width=7)
    d.ellipse([cx - 0.15 * s, cy - 0.15 * s, cx + 0.15 * s, cy + 0.15 * s],
              fill=GOLD)


def drop(d, cx, cy, s, color=SKY):
    d.polygon([(cx, cy - 1.0 * s), (cx + 0.7 * s, cy + 0.1 * s),
               (cx - 0.7 * s, cy + 0.1 * s)], fill=color)
    d.ellipse([cx - 0.7 * s, cy - 0.1 * s, cx + 0.7 * s, cy + 0.9 * s],
              fill=color)


def flame(d, cx, cy, s, color=ORANGE):
    d.polygon([(cx, cy - 1.0 * s), (cx + 0.65 * s, cy + 0.05 * s),
               (cx - 0.65 * s, cy + 0.05 * s)], fill=color)
    d.ellipse([cx - 0.65 * s, cy - 0.15 * s, cx + 0.65 * s, cy + 0.85 * s],
              fill=color)
    d.ellipse([cx - 0.3 * s, cy + 0.15 * s, cx + 0.3 * s, cy + 0.7 * s],
              fill=GOLD)


def snow(d, cx, cy, s, color=WHITE):
    for k in range(3):
        a = k * math.pi / 3
        d.line([(cx - 0.85 * s * math.cos(a), cy - 0.85 * s * math.sin(a)),
                (cx + 0.85 * s * math.cos(a), cy + 0.85 * s * math.sin(a))],
               fill=color, width=8)


def cup(d, cx, cy, s, color=WHITE):
    d.polygon([(cx - 0.7 * s, cy - 0.5 * s), (cx + 0.7 * s, cy - 0.5 * s),
               (cx + 0.5 * s, cy + 0.8 * s), (cx - 0.5 * s, cy + 0.8 * s)],
              fill=color)
    d.arc([cx + 0.55 * s, cy - 0.3 * s, cx + 1.15 * s, cy + 0.5 * s],
          270, 90, fill=color, width=8)


def bottle(d, cx, cy, s, color=SKY):
    d.rectangle([cx - 0.18 * s, cy - 1.0 * s, cx + 0.18 * s, cy - 0.55 * s],
                fill=color)
    d.polygon([(cx - 0.55 * s, cy - 0.55 * s), (cx + 0.55 * s, cy - 0.55 * s),
               (cx + 0.55 * s, cy + 0.9 * s), (cx - 0.55 * s, cy + 0.9 * s)],
              fill=color)


def ring(d, cx, cy, r, color=GOLD, w=10):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=w)


def redx(d, cx, cy, s, color=RED, w=14):
    d.line([(cx - 0.7 * s, cy - 0.7 * s), (cx + 0.7 * s, cy + 0.7 * s)],
           fill=color, width=w)
    d.line([(cx + 0.7 * s, cy - 0.7 * s), (cx - 0.7 * s, cy + 0.7 * s)],
           fill=color, width=w)


def mag(d, cx, cy, s, color=GOLD):
    ring(d, cx - 0.15 * s, cy - 0.15 * s, 0.75 * s, color, 10)
    d.line([(cx + 0.4 * s, cy + 0.4 * s), (cx + 1.0 * s, cy + 1.0 * s)],
           fill=color, width=12)


def half_disc(d, cx, cy, s, color=GOLD):
    d.pieslice([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.9 * s],
               90, 270, fill=color)


def dots(d, cx, cy, s, n=3, color=GOLD):
    for i in range(n):
        x = cx + (i - (n - 1) / 2) * 0.75 * s
        d.ellipse([x - 0.22 * s, cy - 0.22 * s, x + 0.22 * s, cy + 0.22 * s],
                  fill=color)


def uline(d, cx, cy, s, color=GOLD):
    d.line([(cx - 1.3 * s, cy), (cx + 1.3 * s, cy)], fill=color, width=10)


def across(d, cx, cy, s, color=GOLD):
    arrow_right(d, cx - 1.3 * s, cx + 1.3 * s, cy, color)


def out_a(d, cx, cy, s):
    box(d, cx - 0.3 * s, cy, 0.7 * s)
    arrow_right(d, cx + 0.2 * s, cx + 1.4 * s, cy, GOLD)


def in_a(d, cx, cy, s):
    box(d, cx + 0.3 * s, cy, 0.7 * s)
    arrow_right(d, cx - 1.4 * s, cx - 0.2 * s, cy, GOLD)


def wrong(d, cx, cy, s):
    redx(d, cx + 1.0 * s, cy - 1.0 * s, 0.45 * s, RED, 12)


def down_a(d, cx, cy, s):
    arrow_down(d, cx, cy - 1.2 * s, cy + 1.2 * s, GOLD)


def up_a(d, cx, cy, s):
    arrow_up(d, cx, cy - 1.2 * s, cy + 1.2 * s, GOLD)


def scale(d, cx, cy, s, color=WHITE):
    d.line([(cx, cy - 0.9 * s), (cx, cy + 0.9 * s)], fill=color, width=8)
    d.line([(cx - 1.0 * s, cy - 0.9 * s), (cx + 1.0 * s, cy - 0.9 * s)],
           fill=color, width=8)
    for dx in (-1.0, 1.0):
        d.line([(cx + dx * s, cy - 0.9 * s), (cx + dx * s, cy - 0.1 * s)],
               fill=color, width=6)
        d.polygon([(cx + dx * s - 0.45 * s, cy - 0.1 * s),
                   (cx + dx * s + 0.45 * s, cy - 0.1 * s),
                   (cx + dx * s, cy + 0.45 * s)], outline=color, width=6)


def magnet(d, cx, cy, s, color=RED):
    d.arc([cx - 0.8 * s, cy - 0.8 * s, cx + 0.8 * s, cy + 0.8 * s],
          180, 360, fill=color, width=16)
    d.rectangle([cx - 0.95 * s, cy - 0.1 * s, cx - 0.55 * s, cy + 0.8 * s],
                fill=color)
    d.rectangle([cx + 0.55 * s, cy - 0.1 * s, cx + 0.95 * s, cy + 0.8 * s],
                fill=color)


def car(d, cx, cy, s, color=WHITE):
    d.rectangle([cx - 1.0 * s, cy - 0.1 * s, cx + 1.0 * s, cy + 0.5 * s],
                fill=color)
    d.polygon([(cx - 0.6 * s, cy - 0.1 * s), (cx - 0.3 * s, cy - 0.7 * s),
               (cx + 0.5 * s, cy - 0.7 * s), (cx + 0.8 * s, cy - 0.1 * s)],
              fill=color)
    wheel(d, cx - 0.55 * s, cy + 0.55 * s, 0.32 * s)
    wheel(d, cx + 0.55 * s, cy + 0.55 * s, 0.32 * s)


def ship(d, cx, cy, s, color=WHITE):
    boat(d, cx, cy - 0.1 * s, 0.9 * s, color)
    waves(d, cx, cy + 0.85 * s, 0.7 * s)


def bridge(d, cx, cy, s, color=WHITE):
    d.arc([cx - 1.1 * s, cy - 0.2 * s, cx + 1.1 * s, cy + 1.4 * s],
          180, 360, fill=color, width=12)
    d.line([(cx - 1.3 * s, cy + 0.6 * s), (cx + 1.3 * s, cy + 0.6 * s)],
           fill=color, width=10)

# ------------------------------------------------------------------ co-
def _w_cooperate(d, cx, cy, s):
    fig2(d, cx, cy - 0.1 * s, s)
    check(d, cx, cy + 1.0 * s, 0.35 * s)


def _w_coexist(d, cx, cy, s):
    figure(d, cx - 0.6 * s, cy, 0.7 * s, WHITE)
    tree(d, cx + 0.6 * s, cy + 0.1 * s, 0.7 * s)


def _w_copilot(d, cx, cy, s):
    figure(d, cx - 0.5 * s, cy + 0.2 * s, 0.8 * s, WHITE)
    plane(d, cx + 0.45 * s, cy - 0.55 * s, 0.55 * s)


def _w_coauthor(d, cx, cy, s):
    fig2(d, cx, cy - 0.25 * s, 0.85 * s)
    book(d, cx, cy + 0.95 * s, 0.5 * s)


def _w_co_founder(d, cx, cy, s):
    fig2(d, cx, cy - 0.15 * s, 0.9 * s)
    flag(d, cx, cy + 0.95 * s, 0.5 * s, GOLD)


def _w_connect(d, cx, cy, s):
    figure(d, cx - 0.85 * s, cy, 0.7 * s, WHITE)
    figure(d, cx + 0.85 * s, cy, 0.7 * s, SKY)
    arrow_both(d, cx - 0.45 * s, cx + 0.45 * s, cy, GOLD, 8)


def _w_collect(d, cx, cy, s):
    box(d, cx, cy + 0.25 * s, 0.9 * s)
    coin(d, cx - 0.5 * s, cy - 0.75 * s, 0.3 * s)
    star(d, cx + 0.1 * s, cy - 0.85 * s, 0.3 * s)
    coin(d, cx + 0.6 * s, cy - 0.6 * s, 0.28 * s)


def _w_combine(d, cx, cy, s):
    d.ellipse([cx - 1.1 * s, cy - 0.7 * s, cx + 0.1 * s, cy + 0.7 * s],
              outline=WHITE, width=9)
    d.rectangle([cx - 0.1 * s, cy - 0.7 * s, cx + 1.1 * s, cy + 0.7 * s],
                outline=GOLD, width=9)
    check(d, cx, cy + 1.05 * s, 0.3 * s)


def _w_contact(d, cx, cy, s):
    figure(d, cx - 0.55 * s, cy, 0.75 * s, WHITE)
    phone(d, cx + 0.65 * s, cy, 0.8 * s)


def _w_concert(d, cx, cy, s):
    music_note(d, cx - 0.5 * s, cy - 0.3 * s, 0.8 * s)
    fig2(d, cx + 0.15 * s, cy + 0.55 * s, 0.55 * s)


def _w_construct(d, cx, cy, s):
    buildings(d, cx - 0.4 * s, cy + 0.2 * s, 0.8 * s)
    up_a(d, cx + 0.75 * s, cy - 0.2 * s, 0.55 * s)


def _w_compose(d, cx, cy, s):
    music_note(d, cx - 0.45 * s, cy - 0.2 * s, 0.85 * s)
    pencil(d, cx + 0.7 * s, cy + 0.35 * s, 0.7 * s)


def _w_compress(d, cx, cy, s):
    box(d, cx, cy + 0.35 * s, 0.75 * s)
    arrow_down(d, cx, cy - 1.15 * s, cy - 0.35 * s, GOLD, 10)


def _w_concentrate(d, cx, cy, s):
    target(d, cx, cy, 0.9 * s)
    d.ellipse([cx - 0.18 * s, cy - 0.18 * s, cx + 0.18 * s, cy + 0.18 * s],
              fill=GOLD)


def _w_converge(d, cx, cy, s):
    arrow_right(d, cx - 1.35 * s, cx - 0.25 * s, cy, WHITE, 8)
    arrow_left(d, cx + 1.35 * s, cx + 0.25 * s, cy, WHITE, 8)
    arrow_down(d, cx, cy - 1.35 * s, cy - 0.25 * s, GOLD, 8)
    d.ellipse([cx - 0.2 * s, cy - 0.2 * s, cx + 0.2 * s, cy + 0.2 * s],
              fill=GOLD)


def _w_collaborate(d, cx, cy, s):
    fig2(d, cx, cy - 0.2 * s, 0.85 * s)
    doc(d, cx, cy + 0.85 * s, 0.45 * s)


def _w_collapse(d, cx, cy, s):
    buildings(d, cx - 0.35 * s, cy + 0.15 * s, 0.75 * s)
    d.line([(cx + 0.35 * s, cy - 1.0 * s), (cx + 0.95 * s, cy + 0.2 * s)],
           fill=RED, width=10)
    down_a(d, cx + 0.7 * s, cy - 0.1 * s, 0.5 * s)


def _w_collide(d, cx, cy, s):
    car(d, cx - 0.45 * s, cy + 0.15 * s, 0.62 * s, WHITE)
    car(d, cx + 0.45 * s, cy + 0.15 * s, 0.62 * s, SKY)
    star(d, cx, cy - 0.75 * s, 0.4 * s, GOLD)


def _w_compact(d, cx, cy, s):
    car(d, cx, cy + 0.1 * s, 0.72 * s, WHITE)
    ring(d, cx + 0.85 * s, cy - 0.85 * s, 0.3 * s, GOLD, 8)


def _w_company(d, cx, cy, s):
    buildings(d, cx - 0.55 * s, cy + 0.1 * s, 0.8 * s)
    fig2(d, cx + 0.55 * s, cy + 0.25 * s, 0.55 * s)


# ------------------------------------------------------------------ de-
def _w_delete(d, cx, cy, s):
    doc(d, cx, cy, 0.95 * s)
    redx(d, cx, cy, 0.8 * s)


def _w_defrost(d, cx, cy, s):
    snow(d, cx - 0.45 * s, cy, 0.7 * s)
    sun(d, cx + 0.65 * s, cy - 0.3 * s, 0.45 * s)


def _w_dehydrate(d, cx, cy, s):
    drop(d, cx, cy, 0.9 * s)
    redx(d, cx + 0.55 * s, cy - 0.55 * s, 0.5 * s)


def _w_deforest(d, cx, cy, s):
    tree(d, cx - 0.35 * s, cy, 0.8 * s)
    redx(d, cx + 0.6 * s, cy - 0.5 * s, 0.55 * s)


def _w_decode(d, cx, cy, s):
    lock(d, cx - 0.35 * s, cy, 0.8 * s)
    key(d, cx + 0.65 * s, cy + 0.3 * s, 0.65 * s)


def _w_debug(d, cx, cy, s):
    d.ellipse([cx - 0.7 * s, cy - 0.4 * s, cx + 0.7 * s, cy + 0.5 * s],
              fill=WHITE)
    d.ellipse([cx - 0.35 * s, cy - 0.85 * s, cx + 0.35 * s, cy - 0.25 * s],
              fill=WHITE)
    for dx in (-0.5, 0.0, 0.5):
        d.line([(cx + dx * s, cy + 0.4 * s), (cx + dx * s, cy + 0.95 * s)],
               fill=WHITE, width=7)
    redx(d, cx + 0.75 * s, cy - 0.75 * s, 0.45 * s)


def _w_deactivate(d, cx, cy, s):
    bulb(d, cx, cy, 0.9 * s)
    redx(d, cx + 0.6 * s, cy - 0.6 * s, 0.5 * s)


def _w_detox(d, cx, cy, s):
    bottle(d, cx, cy, 0.85 * s)
    down_a(d, cx + 0.75 * s, cy, 0.5 * s)


def _w_decelerate(d, cx, cy, s):
    car(d, cx, cy - 0.15 * s, 0.85 * s)
    down_a(d, cx + 0.85 * s, cy + 0.45 * s, 0.45 * s)


def _w_descend(d, cx, cy, s):
    stairs_down(d, cx - 1.1 * s, cy - 1.0 * s, 0.7 * s, 0.65 * s, 3)


def _w_decline(d, cx, cy, s):
    d.line([(cx - 1.2 * s, cy - 0.9 * s), (cx - 0.4 * s, cy - 0.3 * s),
            (cx + 0.4 * s, cy + 0.2 * s), (cx + 1.2 * s, cy + 0.9 * s)],
           fill=RED, width=10, joint='curve')


def _w_depress(d, cx, cy, s):
    figure(d, cx, cy + 0.1 * s, 0.85 * s, WHITE)
    arrow_down(d, cx, cy - 1.15 * s, cy - 0.35 * s, SKY, 10)


def _w_detach(d, cx, cy, s):
    box(d, cx - 0.75 * s, cy, 0.6 * s)
    box(d, cx + 0.75 * s, cy, 0.6 * s, SKY)
    arrow_both(d, cx - 0.45 * s, cx + 0.45 * s, cy - 1.0 * s, GOLD, 8)


def _w_defend(d, cx, cy, s):
    shield(d, cx, cy, 0.95 * s)


def _w_delay(d, cx, cy, s):
    clock(d, cx - 0.25 * s, cy, 0.85 * s)
    arrow_right(d, cx + 0.45 * s, cx + 1.3 * s, cy + 0.6 * s, GOLD, 8)


def _w_detect(d, cx, cy, s):
    eye(d, cx, cy, 0.9 * s)
    check(d, cx + 0.75 * s, cy - 0.75 * s, 0.4 * s)


def _w_defect(d, cx, cy, s):
    box(d, cx, cy, 0.9 * s)
    d.line([(cx - 0.3 * s, cy - 0.9 * s), (cx + 0.1 * s, cy - 0.3 * s),
            (cx - 0.2 * s, cy + 0.3 * s), (cx + 0.3 * s, cy + 0.9 * s)],
           fill=RED, width=8, joint='curve')


def _w_deflate(d, cx, cy, s):
    d.ellipse([cx - 0.75 * s, cy - 0.9 * s, cx + 0.75 * s, cy + 0.4 * s],
              outline=SKY, width=10)
    wind_lines(d, cx, cy + 0.75 * s, 0.7 * s)
    arrow_down(d, cx + 0.9 * s, cy - 0.6 * s, cy + 0.6 * s, GOLD, 8)


def _w_derail(d, cx, cy, s):
    train(d, cx - 0.2 * s, cy - 0.2 * s, 0.85 * s)
    road_h(d, cx, cy + 0.85 * s, 0.8 * s)
    redx(d, cx + 0.8 * s, cy - 0.7 * s, 0.4 * s)


def _w_deduct(d, cx, cy, s):
    coin(d, cx - 0.3 * s, cy - 0.2 * s, 0.7 * s)
    arrow_down(d, cx + 0.85 * s, cy - 0.7 * s, cy + 0.7 * s, GOLD, 8)

# ------------------------------------------------------------------ en-
def _w_enable(d, cx, cy, s):
    in_a(d, cx, cy, s)
    check(d, cx + 0.85 * s, cy - 0.85 * s, 0.4 * s)


def _w_enrich(d, cx, cy, s):
    coin(d, cx - 0.25 * s, cy + 0.1 * s, 0.7 * s)
    up_a(d, cx + 0.8 * s, cy, 0.5 * s)


def _w_enlarge(d, cx, cy, s):
    box(d, cx - 0.65 * s, cy + 0.25 * s, 0.45 * s, SKY)
    box(d, cx + 0.45 * s, cy, 0.85 * s)
    arrow_right(d, cx - 0.2 * s, cx + 0.4 * s, cy - 0.95 * s, GOLD, 8)


def _w_ensure(d, cx, cy, s):
    shield(d, cx - 0.15 * s, cy, 0.85 * s)
    check(d, cx + 0.75 * s, cy - 0.7 * s, 0.42 * s)


def _w_endanger(d, cx, cy, s):
    figure(d, cx, cy + 0.15 * s, 0.8 * s, WHITE)
    d.polygon([(cx, cy - 1.15 * s), (cx + 0.9 * s, cy + 0.1 * s),
               (cx - 0.9 * s, cy + 0.1 * s)], outline=RED, width=9)
    flame(d, cx, cy - 0.55 * s, 0.4 * s)


def _w_encode(d, cx, cy, s):
    doc(d, cx - 0.35 * s, cy, 0.8 * s)
    lock(d, cx + 0.65 * s, cy + 0.35 * s, 0.55 * s)


def _w_encircle(d, cx, cy, s):
    ring(d, cx, cy, 0.95 * s, GOLD, 10)
    d.ellipse([cx - 0.2 * s, cy - 0.2 * s, cx + 0.2 * s, cy + 0.2 * s],
              fill=SKY)


def _w_enclose(d, cx, cy, s):
    envelope(d, cx, cy, 0.95 * s)
    photo(d, cx, cy - 0.15 * s, 0.4 * s)


def _w_embed(d, cx, cy, s):
    box(d, cx, cy, 0.95 * s)
    coin(d, cx, cy, 0.45 * s)


def _w_empower(d, cx, cy, s):
    figure(d, cx, cy + 0.15 * s, 0.85 * s, WHITE)
    star(d, cx + 0.75 * s, cy - 0.75 * s, 0.4 * s, GOLD)


def _w_employ(d, cx, cy, s):
    figure(d, cx - 0.5 * s, cy, 0.8 * s, WHITE)
    doc(d, cx + 0.65 * s, cy, 0.7 * s)


def _w_embrace(d, cx, cy, s):
    fig2(d, cx, cy - 0.1 * s, 0.9 * s)
    heart(d, cx, cy - 0.75 * s, 0.35 * s)


def _w_entitle(d, cx, cy, s):
    book(d, cx, cy + 0.1 * s, 0.9 * s)
    star(d, cx + 0.7 * s, cy - 0.8 * s, 0.35 * s)


def _w_endear(d, cx, cy, s):
    heart(d, cx - 0.3 * s, cy, 0.8 * s)
    figure(d, cx + 0.65 * s, cy + 0.1 * s, 0.7 * s, WHITE)


def _w_enlist(d, cx, cy, s):
    clipboard(d, cx, cy, 0.95 * s)
    check(d, cx + 0.6 * s, cy - 0.6 * s, 0.4 * s)


def _w_entangle(d, cx, cy, s):
    for k in range(21):
        t = k / 20
        x = cx - 1.0 * s + t * 2.0 * s
        y1 = cy - 0.35 * s + 0.3 * s * math.sin(t * math.pi * 4)
        y2 = cy + 0.35 * s - 0.3 * s * math.sin(t * math.pi * 4)
        if k == 0:
            pts1, pts2 = [(x, y1)], [(x, y2)]
        else:
            pts1.append((x, y1)); pts2.append((x, y2))
    d.line(pts1, fill=WHITE, width=7, joint='curve')
    d.line(pts2, fill=GOLD, width=7, joint='curve')


def _w_engulf(d, cx, cy, s):
    waves(d, cx, cy + 0.3 * s, 1.0 * s, SKY, 3, 8)
    figure(d, cx, cy - 0.45 * s, 0.55 * s, WHITE)


def _w_enrage(d, cx, cy, s):
    figure(d, cx, cy + 0.15 * s, 0.85 * s, WHITE)
    flame(d, cx + 0.7 * s, cy - 0.7 * s, 0.5 * s)


def _w_engrave(d, cx, cy, s):
    ring(d, cx - 0.2 * s, cy, 0.85 * s, GOLD, 10)
    pencil(d, cx + 0.8 * s, cy + 0.3 * s, 0.6 * s)


def _w_enact(d, cx, cy, s):
    clipboard(d, cx - 0.2 * s, cy, 0.9 * s)
    star(d, cx + 0.7 * s, cy - 0.65 * s, 0.42 * s)


# ------------------------------------------------------------------ ex-
def _w_exit(d, cx, cy, s):
    d.rectangle([cx - 1.0 * s, cy - 1.0 * s, cx + 1.0 * s, cy + 1.0 * s],
                outline=WHITE, width=10)
    arrow_right(d, cx - 0.5 * s, cx + 1.45 * s, cy, GOLD, 10)


def _w_expand(d, cx, cy, s):
    box(d, cx, cy, 0.7 * s)
    arrow_both(d, cx - 1.3 * s, cx + 1.3 * s, cy - 0.9 * s, GOLD, 8)


def _w_extend(d, cx, cy, s):
    arrow_both(d, cx - 1.3 * s, cx + 1.3 * s, cy, GOLD, 10)
    d.ellipse([cx - 0.25 * s, cy - 0.25 * s, cx + 0.25 * s, cy + 0.25 * s],
              fill=WHITE)


def _w_extract(d, cx, cy, s):
    d.rectangle([cx - 0.7 * s, cy - 0.2 * s, cx + 0.7 * s, cy + 1.0 * s],
                outline=WHITE, width=8)
    star(d, cx, cy - 0.55 * s, 0.45 * s)
    up_a(d, cx + 0.85 * s, cy - 0.1 * s, 0.5 * s)


def _w_exclude(d, cx, cy, s):
    ring(d, cx - 0.3 * s, cy, 0.8 * s, GOLD, 10)
    figure(d, cx + 0.85 * s, cy + 0.15 * s, 0.6 * s, WHITE)


def _w_explode(d, cx, cy, s):
    star(d, cx, cy, 0.8 * s, GOLD)
    for k in range(8):
        a = k * math.pi / 4
        d.line([(cx + 0.95 * s * math.cos(a), cy + 0.95 * s * math.sin(a)),
                (cx + 1.35 * s * math.cos(a), cy + 1.35 * s * math.sin(a))],
               fill=ORANGE, width=8)


def _w_expose(d, cx, cy, s):
    sun(d, cx - 0.3 * s, cy - 0.3 * s, 0.55 * s)
    eye(d, cx + 0.35 * s, cy + 0.5 * s, 0.6 * s)


def _w_exhale(d, cx, cy, s):
    figure(d, cx - 0.55 * s, cy, 0.8 * s, WHITE)
    wind_lines(d, cx + 0.45 * s, cy, 0.65 * s)


def _w_exhaust(d, cx, cy, s):
    figure(d, cx, cy + 0.1 * s, 0.85 * s, WHITE)
    d.line([(cx - 0.9 * s, cy - 0.95 * s), (cx + 0.9 * s, cy - 0.95 * s)],
           fill=SKY, width=8)
    arrow_down(d, cx + 0.8 * s, cy - 0.85 * s, cy + 0.5 * s, SKY, 8)


def _w_exile(d, cx, cy, s):
    house(d, cx - 0.55 * s, cy + 0.1 * s, 0.75 * s)
    figure(d, cx + 0.6 * s, cy + 0.1 * s, 0.65 * s, WHITE)
    arrow_right(d, cx + 0.35 * s, cx + 1.35 * s, cy - 0.8 * s, GOLD, 8)


def _w_expel(d, cx, cy, s):
    d.rectangle([cx - 1.0 * s, cy - 1.0 * s, cx + 0.3 * s, cy + 1.0 * s],
                outline=WHITE, width=10)
    figure(d, cx + 0.75 * s, cy + 0.1 * s, 0.65 * s, WHITE)
    arrow_right(d, cx - 0.1 * s, cx + 1.35 * s, cy - 0.8 * s, GOLD, 8)


def _w_exhibit(d, cx, cy, s):
    photo(d, cx - 0.25 * s, cy - 0.1 * s, 0.9 * s)
    star(d, cx + 0.75 * s, cy - 0.75 * s, 0.35 * s)


def _w_expandable(d, cx, cy, s):
    box(d, cx, cy, 0.7 * s, SKY)
    arrow_both(d, cx - 1.3 * s, cx + 1.3 * s, cy, GOLD, 8)


def _w_excrete(d, cx, cy, s):
    drop(d, cx - 0.25 * s, cy - 0.3 * s, 0.7 * s)
    arrow_down(d, cx + 0.75 * s, cy - 0.6 * s, cy + 0.7 * s, GOLD, 8)


def _w_extinguish(d, cx, cy, s):
    flame(d, cx - 0.3 * s, cy - 0.1 * s, 0.7 * s)
    drop(d, cx + 0.65 * s, cy - 0.5 * s, 0.55 * s, SKY)


def _w_exhume(d, cx, cy, s):
    d.line([(cx - 1.3 * s, cy + 0.55 * s), (cx + 1.3 * s, cy + 0.55 * s)],
           fill=WHITE, width=10)
    d.rectangle([cx - 0.7 * s, cy + 0.65 * s, cx + 0.1 * s, cy + 1.05 * s],
                outline=SKY, width=8)
    up_a(d, cx + 0.75 * s, cy + 0.35 * s, 0.5 * s)


def _w_exterior(d, cx, cy, s):
    house(d, cx, cy, 0.95 * s)
    arrow_right(d, cx + 0.55 * s, cx + 1.4 * s, cy - 0.75 * s, GOLD, 8)


def _w_exodus(d, cx, cy, s):
    fig3(d, cx - 0.1 * s, cy, 0.85 * s)
    arrow_right(d, cx - 0.2 * s, cx + 1.35 * s, cy - 0.95 * s, GOLD, 8)


def _w_exfoliate(d, cx, cy, s):
    figure(d, cx, cy, 0.85 * s, WHITE)
    dots(d, cx + 0.85 * s, cy + 0.6 * s, 0.35 * s, 3, SKY)


def _w_extricate(d, cx, cy, s):
    figure(d, cx, cy + 0.15 * s, 0.8 * s, WHITE)
    d.line([(cx - 1.1 * s, cy - 0.9 * s), (cx - 0.5 * s, cy - 0.4 * s)],
           fill=RED, width=8)
    check(d, cx + 0.8 * s, cy - 0.8 * s, 0.4 * s)

# ------------------------------------------------------------------ extra-
def _w_extraordinary(d, cx, cy, s):
    star(d, cx, cy + 0.1 * s, 0.75 * s, GOLD)
    d.line([(cx - 1.2 * s, cy - 0.95 * s), (cx + 1.2 * s, cy - 0.95 * s)],
           fill=WHITE, width=8)
    up_a(d, cx, cy - 0.5 * s, 0.5 * s)


def _w_extracurricular(d, cx, cy, s):
    book(d, cx - 0.55 * s, cy, 0.75 * s)
    d.ellipse([cx + 0.35 * s, cy - 0.55 * s, cx + 1.05 * s, cy + 0.15 * s],
              fill=ORANGE)


def _w_extramarital(d, cx, cy, s):
    ring(d, cx - 0.55 * s, cy, 0.55 * s, GOLD, 9)
    ring(d, cx + 0.55 * s, cy, 0.55 * s, SKY, 9)


def _w_extraterrestrial(d, cx, cy, s):
    globe(d, cx - 0.25 * s, cy + 0.15 * s, 0.7 * s)
    star(d, cx + 0.8 * s, cy - 0.7 * s, 0.35 * s)


def _w_extrovert(d, cx, cy, s):
    figure(d, cx, cy + 0.1 * s, 0.85 * s, WHITE)
    arrow_left(d, cx - 0.4 * s, cx - 1.3 * s, cy - 0.6 * s, GOLD, 8)
    arrow_right(d, cx + 0.4 * s, cx + 1.3 * s, cy - 0.6 * s, GOLD, 8)


def _w_extravagant(d, cx, cy, s):
    coin(d, cx, cy - 0.35 * s, 0.7 * s)
    coin(d, cx - 0.55 * s, cy + 0.55 * s, 0.4 * s)
    coin(d, cx + 0.55 * s, cy + 0.55 * s, 0.4 * s)
    down_a(d, cx + 0.95 * s, cy - 0.2 * s, 0.45 * s)


def _w_extrapolate(d, cx, cy, s):
    d.line([(cx - 1.2 * s, cy + 0.8 * s), (cx - 0.4 * s, cy + 0.2 * s),
            (cx + 0.4 * s, cy - 0.3 * s)], fill=WHITE, width=9,
           joint='curve')
    d.line([(cx + 0.4 * s, cy - 0.3 * s), (cx + 1.2 * s, cy - 0.9 * s)],
           fill=GOLD, width=9)


def _w_extroverted(d, cx, cy, s):
    figure(d, cx, cy + 0.15 * s, 0.85 * s, WHITE)
    sun(d, cx + 0.7 * s, cy - 0.7 * s, 0.4 * s)


def _w_extravagance(d, cx, cy, s):
    coin(d, cx - 0.45 * s, cy + 0.45 * s, 0.45 * s)
    coin(d, cx + 0.45 * s, cy + 0.45 * s, 0.45 * s)
    coin(d, cx, cy - 0.35 * s, 0.55 * s)
    star(d, cx + 0.85 * s, cy - 0.8 * s, 0.3 * s)


def _w_extrasensory(d, cx, cy, s):
    eye(d, cx, cy + 0.15 * s, 0.85 * s)
    waves(d, cx, cy - 0.85 * s, 0.7 * s, SKY, 2, 6)


# ------------------------------------------------------------------ mis-
def _w_misuse(d, cx, cy, s):
    phone(d, cx, cy, 0.9 * s)
    wrong(d, cx, cy, s)


def _w_misplace(d, cx, cy, s):
    key(d, cx, cy, 0.9 * s)
    wrong(d, cx, cy, s)


def _w_misspell(d, cx, cy, s):
    doc(d, cx, cy, 0.9 * s)
    wrong(d, cx, cy, s)


def _w_misread(d, cx, cy, s):
    book(d, cx, cy, 0.9 * s)
    wrong(d, cx, cy, s)


def _w_misjudge(d, cx, cy, s):
    scale(d, cx, cy, 0.9 * s)
    wrong(d, cx, cy, s)


def _w_misfortune(d, cx, cy, s):
    cloud(d, cx, cy - 0.3 * s, 0.9 * s)
    drop(d, cx - 0.3 * s, cy + 0.7 * s, 0.35 * s)
    drop(d, cx + 0.4 * s, cy + 0.75 * s, 0.3 * s)


def _w_mistrust(d, cx, cy, s):
    fig2(d, cx, cy, 0.85 * s)
    redx(d, cx, cy - 0.1 * s, 0.45 * s)


def _w_misinform(d, cx, cy, s):
    speech(d, cx, cy, 0.95 * s)
    wrong(d, cx, cy, s)


def _w_misinterpret(d, cx, cy, s):
    speech(d, cx - 0.2 * s, cy, 0.85 * s)
    arrow_both(d, cx - 0.5 * s, cx + 0.5 * s, cy - 0.95 * s, GOLD, 7)
    wrong(d, cx + 0.3 * s, cy + 0.2 * s, 0.8 * s)


def _w_misbehave(d, cx, cy, s):
    figure(d, cx, cy, 0.85 * s, WHITE)
    star(d, cx + 0.8 * s, cy - 0.7 * s, 0.35 * s, RED)


def _w_miscalculate(d, cx, cy, s):
    d.rectangle([cx - 0.75 * s, cy - 0.9 * s, cx + 0.75 * s, cy + 0.9 * s],
                outline=WHITE, width=8)
    dots(d, cx, cy - 0.45 * s, 0.28 * s, 3)
    d.line([(cx - 0.4 * s, cy + 0.25 * s), (cx + 0.4 * s, cy + 0.25 * s)],
           fill=GOLD, width=7)
    redx(d, cx + 0.8 * s, cy - 0.8 * s, 0.4 * s)


def _w_misprint(d, cx, cy, s):
    doc(d, cx, cy, 0.9 * s)
    d.line([(cx - 0.45 * s, cy + 0.1 * s), (cx + 0.45 * s, cy + 0.1 * s)],
           fill=RED, width=8)
    wrong(d, cx, cy, s)


def _w_mismatch(d, cx, cy, s):
    d.ellipse([cx - 1.0 * s, cy - 0.6 * s, cx - 0.1 * s, cy + 0.6 * s],
              outline=WHITE, width=9)
    d.rectangle([cx + 0.1 * s, cy - 0.6 * s, cx + 1.0 * s, cy + 0.6 * s],
                outline=GOLD, width=9)
    redx(d, cx, cy, 0.4 * s)


def _w_mismanage(d, cx, cy, s):
    buildings(d, cx, cy + 0.1 * s, 0.85 * s)
    wrong(d, cx, cy, s)


def _w_misdirect(d, cx, cy, s):
    sign_board(d, cx, cy, 0.9 * s)
    arrow_left(d, cx + 0.3 * s, cx - 0.9 * s, cy - 0.6 * s, RED, 8)


def _w_misquote(d, cx, cy, s):
    speech(d, cx, cy, 0.9 * s)
    wrong(d, cx, cy, s)


def _w_mishear(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    waves(d, cx + 0.7 * s, cy - 0.45 * s, 0.4 * s, GOLD, 2, 6)
    redx(d, cx + 0.7 * s, cy + 0.55 * s, 0.4 * s)


def _w_miscount(d, cx, cy, s):
    coin(d, cx - 0.4 * s, cy - 0.2 * s, 0.55 * s)
    coin(d, cx + 0.45 * s, cy + 0.25 * s, 0.55 * s)
    wrong(d, cx, cy, s)


def _w_misstep(d, cx, cy, s):
    stairs_down(d, cx - 1.0 * s, cy - 0.9 * s, 0.65 * s, 0.6 * s, 3)
    wrong(d, cx + 0.35 * s, cy + 0.35 * s, 0.7 * s)


def _w_misspend(d, cx, cy, s):
    coin(d, cx, cy - 0.2 * s, 0.7 * s)
    down_a(d, cx + 0.8 * s, cy, 0.45 * s)
    wrong(d, cx - 0.2 * s, cy + 0.2 * s, 0.8 * s)


# ------------------------------------------------------------------ with-
def _w_withdraw(d, cx, cy, s):
    d.rectangle([cx - 0.95 * s, cy - 0.15 * s, cx + 0.35 * s, cy + 0.85 * s],
                outline=WHITE, width=8)
    coin(d, cx + 0.35 * s, cy - 0.55 * s, 0.5 * s)
    up_a(d, cx + 0.75 * s, cy - 0.1 * s, 0.45 * s)


def _w_withstand(d, cx, cy, s):
    shield(d, cx - 0.2 * s, cy, 0.85 * s)
    figure(d, cx + 0.7 * s, cy + 0.2 * s, 0.6 * s, WHITE)


def _w_withdrawable(d, cx, cy, s):
    coin(d, cx - 0.2 * s, cy, 0.7 * s)
    check(d, cx + 0.75 * s, cy - 0.65 * s, 0.4 * s)

# ------------------------------------------------------------------ inter- (run2)
def _w_intercom(d, cx, cy, s):
    phone(d, cx - 0.35 * s, cy, 0.85 * s)
    speech(d, cx + 0.65 * s, cy - 0.35 * s, 0.55 * s)


def _w_interdisciplinary(d, cx, cy, s):
    book(d, cx - 0.75 * s, cy + 0.15 * s, 0.6 * s)
    bulb(d, cx, cy - 0.35 * s, 0.5 * s)
    gear(d, cx + 0.75 * s, cy + 0.15 * s, 0.5 * s)


def _w_intergenerational(d, cx, cy, s):
    figure(d, cx - 0.8 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    figure(d, cx, cy, 0.85 * s, GOLD)
    figure(d, cx + 0.8 * s, cy + 0.25 * s, 0.55 * s, SKY)


def _w_intermarriage(d, cx, cy, s):
    ring(d, cx - 0.45 * s, cy, 0.6 * s, GOLD, 9)
    ring(d, cx + 0.45 * s, cy, 0.6 * s, GOLD, 9)
    heart(d, cx, cy - 0.85 * s, 0.35 * s)


def _w_intermingle(d, cx, cy, s):
    figure(d, cx - 0.6 * s, cy - 0.15 * s, 0.65 * s, WHITE)
    figure(d, cx + 0.6 * s, cy - 0.15 * s, 0.65 * s, SKY)
    figure(d, cx - 0.2 * s, cy + 0.45 * s, 0.6 * s, GOLD)
    figure(d, cx + 0.65 * s, cy + 0.45 * s, 0.6 * s, WHITE)


def _w_interpersonal(d, cx, cy, s):
    fig2(d, cx, cy - 0.1 * s, 0.9 * s)
    heart(d, cx, cy - 0.8 * s, 0.35 * s)


def _w_interplay(d, cx, cy, s):
    sun(d, cx - 0.45 * s, cy - 0.35 * s, 0.5 * s)
    moon(d, cx + 0.5 * s, cy + 0.35 * s, 0.5 * s)


def _w_interpose(d, cx, cy, s):
    figure(d, cx - 0.95 * s, cy, 0.6 * s, WHITE)
    figure(d, cx + 0.95 * s, cy, 0.6 * s, SKY)
    figure(d, cx, cy, 0.75 * s, GOLD)


def _w_interpret(d, cx, cy, s):
    speech(d, cx - 0.45 * s, cy - 0.15 * s, 0.8 * s)
    arrow_both(d, cx - 0.6 * s, cx + 0.6 * s, cy + 0.75 * s, GOLD, 8)


def _w_intervene(d, cx, cy, s):
    figure(d, cx - 0.9 * s, cy + 0.1 * s, 0.65 * s, WHITE)
    figure(d, cx + 0.9 * s, cy + 0.1 * s, 0.65 * s, SKY)
    figure(d, cx, cy - 0.15 * s, 0.75 * s, GOLD)
    d.line([(cx - 0.55 * s, cy + 0.85 * s), (cx + 0.55 * s, cy + 0.85 * s)],
           fill=RED, width=8)


# ------------------------------------------------------------------ micro-
def _w_microwave(d, cx, cy, s):
    box(d, cx, cy, 0.9 * s)
    waves(d, cx, cy, 0.5 * s, GOLD, 2, 6)


def _w_microscope(d, cx, cy, s):
    ring(d, cx - 0.2 * s, cy - 0.5 * s, 0.55 * s, SKY, 9)
    d.line([(cx - 0.2 * s, cy + 0.05 * s), (cx - 0.2 * s, cy + 0.9 * s)],
           fill=WHITE, width=10)
    d.line([(cx - 0.8 * s, cy + 0.9 * s), (cx + 0.4 * s, cy + 0.9 * s)],
           fill=WHITE, width=10)
    d.ellipse([cx + 0.45 * s, cy + 0.55 * s, cx + 0.75 * s, cy + 0.85 * s],
              fill=GOLD)


def _w_microphone(d, cx, cy, s):
    d.ellipse([cx - 0.55 * s, cy - 1.0 * s, cx + 0.55 * s, cy + 0.1 * s],
              fill=WHITE)
    d.rectangle([cx - 0.25 * s, cy + 0.0 * s, cx + 0.25 * s, cy + 0.95 * s],
                fill=WHITE)
    waves(d, cx + 0.75 * s, cy - 0.5 * s, 0.4 * s, SKY, 2, 6)


def _w_microchip(d, cx, cy, s):
    d.rectangle([cx - 0.6 * s, cy - 0.6 * s, cx + 0.6 * s, cy + 0.6 * s],
                outline=WHITE, width=8)
    for dy in (-0.4, 0.0, 0.4):
        d.line([(cx - 0.95 * s, cy + dy * s), (cx - 0.6 * s, cy + dy * s)],
               fill=GOLD, width=7)
        d.line([(cx + 0.6 * s, cy + dy * s), (cx + 0.95 * s, cy + dy * s)],
               fill=GOLD, width=7)
    d.ellipse([cx - 0.2 * s, cy - 0.2 * s, cx + 0.2 * s, cy + 0.2 * s],
              fill=GOLD)


def _w_microorganism(d, cx, cy, s):
    mag(d, cx - 0.1 * s, cy - 0.1 * s, 0.85 * s)
    d.ellipse([cx - 0.35 * s, cy - 0.35 * s, cx + 0.05 * s, cy + 0.05 * s],
              fill=GREEN)


def _w_microbus(d, cx, cy, s):
    d.rectangle([cx - 1.0 * s, cy - 0.5 * s, cx + 1.0 * s, cy + 0.5 * s],
                fill=WHITE)
    d.rectangle([cx - 0.8 * s, cy - 0.3 * s, cx - 0.1 * s, cy + 0.1 * s],
                fill=NAVY)
    d.rectangle([cx + 0.1 * s, cy - 0.3 * s, cx + 0.8 * s, cy + 0.1 * s],
                fill=NAVY)
    wheel(d, cx - 0.55 * s, cy + 0.55 * s, 0.28 * s)
    wheel(d, cx + 0.55 * s, cy + 0.55 * s, 0.28 * s)


def _w_microcar(d, cx, cy, s):
    car(d, cx, cy + 0.1 * s, 0.65 * s, SKY)
    mag(d, cx + 0.6 * s, cy - 0.5 * s, 0.5 * s)


def _w_microcomputer(d, cx, cy, s):
    tv(d, cx - 0.15 * s, cy, 0.8 * s)
    mag(d, cx + 0.7 * s, cy - 0.6 * s, 0.45 * s)


def _w_microclimate(d, cx, cy, s):
    cloud(d, cx - 0.25 * s, cy - 0.15 * s, 0.8 * s)
    sun(d, cx + 0.65 * s, cy - 0.6 * s, 0.4 * s)


def _w_microeconomy(d, cx, cy, s):
    coin(d, cx - 0.35 * s, cy + 0.2 * s, 0.6 * s)
    d.line([(cx - 0.1 * s, cy + 0.6 * s), (cx + 0.5 * s, cy + 0.1 * s),
            (cx + 1.0 * s, cy - 0.4 * s)], fill=GOLD, width=8,
           joint='curve')


def _w_microfilm(d, cx, cy, s):
    d.rectangle([cx - 1.1 * s, cy - 0.45 * s, cx + 1.1 * s, cy + 0.45 * s],
                fill=WHITE)
    for dx in (-0.75, 0.0, 0.75):
        d.rectangle([cx + dx * s - 0.22 * s, cy - 0.28 * s,
                     cx + dx * s + 0.22 * s, cy + 0.28 * s], fill=NAVY)


def _w_microfiber(d, cx, cy, s):
    for dy in (-0.5, 0.0, 0.5):
        d.line([(cx - 1.1 * s, cy + dy * s), (cx + 1.1 * s, cy + dy * s)],
               fill=SKY, width=6)
    mag(d, cx + 0.55 * s, cy - 0.45 * s, 0.5 * s)


def _w_microplastic(d, cx, cy, s):
    bottle(d, cx - 0.25 * s, cy - 0.1 * s, 0.6 * s)
    waves(d, cx, cy + 0.85 * s, 0.8 * s)


def _w_micrometer(d, cx, cy, s):
    ruler(d, cx, cy + 0.15 * s, 0.9 * s)
    mag(d, cx + 0.6 * s, cy - 0.55 * s, 0.45 * s)


def _w_microsecond(d, cx, cy, s):
    clock(d, cx - 0.2 * s, cy, 0.8 * s)
    mag(d, cx + 0.65 * s, cy - 0.6 * s, 0.45 * s)


def _w_microsurgery(d, cx, cy, s):
    d.line([(cx - 0.55 * s, cy - 0.2 * s), (cx + 0.55 * s, cy - 0.2 * s)],
           fill=RED, width=14)
    d.line([(cx, cy - 0.75 * s), (cx, cy + 0.35 * s)], fill=RED, width=14)
    mag(d, cx + 0.6 * s, cy - 0.55 * s, 0.45 * s)


def _w_microbrewery(d, cx, cy, s):
    house(d, cx - 0.45 * s, cy + 0.1 * s, 0.7 * s)
    bottle(d, cx + 0.65 * s, cy, 0.65 * s)


def _w_microblog(d, cx, cy, s):
    speech(d, cx - 0.25 * s, cy - 0.1 * s, 0.85 * s)
    phone(d, cx + 0.65 * s, cy + 0.35 * s, 0.6 * s)


def _w_microbusiness(d, cx, cy, s):
    bag(d, cx - 0.3 * s, cy, 0.8 * s)
    coin(d, cx + 0.65 * s, cy - 0.55 * s, 0.4 * s)


def _w_microcamera(d, cx, cy, s):
    photo(d, cx - 0.15 * s, cy, 0.85 * s)
    mag(d, cx + 0.7 * s, cy - 0.6 * s, 0.45 * s)


def _w_microdrone(d, cx, cy, s):
    box(d, cx, cy, 0.5 * s)
    for dx, dy in ((-0.8, -0.5), (0.8, -0.5), (-0.8, 0.5), (0.8, 0.5)):
        d.line([(cx + dx * s - 0.3 * s, cy + dy * s),
                (cx + dx * s + 0.3 * s, cy + dy * s)], fill=WHITE, width=8)
        d.line([(cx + dx * s, cy + dy * s), (cx + dx * s * 0.55,
                                             cy + dy * s * 0.55)],
               fill=WHITE, width=6)


def _w_microSD(d, cx, cy, s):
    d.rectangle([cx - 0.7 * s, cy - 0.9 * s, cx + 0.7 * s, cy + 0.9 * s],
                fill=WHITE)
    d.polygon([(cx - 0.7 * s, cy - 0.9 * s), (cx - 0.2 * s, cy - 0.9 * s),
               (cx - 0.7 * s, cy - 0.4 * s)], fill=NAVY)
    for i in range(3):
        d.line([(cx - 0.45 * s + i * 0.3 * s, cy + 0.45 * s),
                (cx - 0.45 * s + i * 0.3 * s, cy + 0.75 * s)],
               fill=GOLD, width=7)


# ------------------------------------------------------------------ mono-
def _w_monorail(d, cx, cy, s):
    train(d, cx, cy - 0.25 * s, 0.85 * s)
    d.line([(cx - 1.3 * s, cy + 0.75 * s), (cx + 1.3 * s, cy + 0.75 * s)],
           fill=GOLD, width=10)


def _w_monotone(d, cx, cy, s):
    speech(d, cx, cy - 0.2 * s, 0.9 * s)
    d.line([(cx - 1.1 * s, cy + 0.85 * s), (cx + 1.1 * s, cy + 0.85 * s)],
           fill=GOLD, width=8)


def _w_monologue(d, cx, cy, s):
    figure(d, cx - 0.4 * s, cy + 0.1 * s, 0.85 * s, WHITE)
    speech(d, cx + 0.65 * s, cy - 0.5 * s, 0.55 * s)


def _w_monochrome(d, cx, cy, s):
    photo(d, cx, cy, 0.9 * s)
    d.ellipse([cx - 0.2 * s, cy - 0.2 * s, cx + 0.2 * s, cy + 0.2 * s],
              fill=WHITE)


def _w_monolingual(d, cx, cy, s):
    speech(d, cx, cy, 0.95 * s)
    dots(d, cx, cy + 0.85 * s, 0.3 * s, 1)


def _w_monopoly(d, cx, cy, s):
    coin(d, cx, cy - 0.3 * s, 0.75 * s)
    coin(d, cx - 0.5 * s, cy + 0.55 * s, 0.42 * s)
    coin(d, cx + 0.5 * s, cy + 0.55 * s, 0.42 * s)
    figure(d, cx, cy + 0.55 * s, 0.45 * s, WHITE)


def _w_monotheism(d, cx, cy, s):
    sun(d, cx, cy - 0.45 * s, 0.55 * s)
    figure(d, cx, cy + 0.55 * s, 0.6 * s, WHITE)


def _w_monarch(d, cx, cy, s):
    figure(d, cx, cy + 0.25 * s, 0.85 * s, WHITE)
    d.polygon([(cx - 0.5 * s, cy - 1.05 * s), (cx - 0.25 * s, cy - 0.6 * s),
               (cx, cy - 1.0 * s), (cx + 0.25 * s, cy - 0.6 * s),
               (cx + 0.5 * s, cy - 1.05 * s)], fill=GOLD)


def _w_monarchy(d, cx, cy, s):
    d.polygon([(cx - 0.5 * s, cy - 1.0 * s), (cx - 0.25 * s, cy - 0.55 * s),
               (cx, cy - 0.95 * s), (cx + 0.25 * s, cy - 0.55 * s),
               (cx + 0.5 * s, cy - 1.0 * s)], fill=GOLD)
    flag(d, cx, cy + 0.35 * s, 0.7 * s, WHITE)


def _w_monocle(d, cx, cy, s):
    eye(d, cx, cy, 0.9 * s)
    ring(d, cx, cy, 0.75 * s, GOLD, 9)


def _w_monopod(d, cx, cy, s):
    photo(d, cx, cy - 0.5 * s, 0.7 * s)
    d.line([(cx, cy + 0.1 * s), (cx, cy + 1.0 * s)], fill=WHITE, width=10)


def _w_monosyllable(d, cx, cy, s):
    speech(d, cx, cy - 0.1 * s, 0.9 * s)
    d.line([(cx - 0.6 * s, cy + 0.85 * s), (cx + 0.6 * s, cy + 0.85 * s)],
           fill=GOLD, width=9)


def _w_monogamy(d, cx, cy, s):
    ring(d, cx - 0.4 * s, cy, 0.55 * s, GOLD, 9)
    ring(d, cx + 0.4 * s, cy, 0.55 * s, GOLD, 9)


def _w_monogram(d, cx, cy, s):
    ring(d, cx, cy, 0.9 * s, GOLD, 9)
    star(d, cx, cy, 0.45 * s)


def _w_monolith(d, cx, cy, s):
    d.rectangle([cx - 0.45 * s, cy - 1.0 * s, cx + 0.45 * s, cy + 1.0 * s],
                fill=WHITE)
    d.rectangle([cx - 0.45 * s, cy - 1.0 * s, cx - 0.1 * s, cy + 1.0 * s],
                fill=SKY)


def _w_monopsony(d, cx, cy, s):
    figure(d, cx - 0.55 * s, cy, 0.75 * s, GOLD)
    coin(d, cx - 0.55 * s, cy + 0.85 * s, 0.3 * s)
    dots(d, cx + 0.55 * s, cy, 0.45 * s, 3, SKY)


def _w_monosaccharide(d, cx, cy, s):
    for i, (dx, dy) in enumerate(((-0.6, -0.4), (0.6, -0.4), (-0.6, 0.5),
                                  (0.6, 0.5), (0.0, -0.75), (0.0, 0.85))):
        d.ellipse([cx + dx * s - 0.22 * s, cy + dy * s - 0.22 * s,
                   cx + dx * s + 0.22 * s, cy + dy * s + 0.22 * s],
                  fill=WHITE if i % 2 == 0 else SKY)


def _w_monoxide(d, cx, cy, s):
    d.ellipse([cx - 0.95 * s, cy - 0.5 * s, cx + 0.05 * s, cy + 0.5 * s],
              fill=WHITE)
    d.ellipse([cx + 0.15 * s, cy - 0.35 * s, cx + 0.85 * s, cy + 0.35 * s],
              fill=SKY)


def _w_monophonic(d, cx, cy, s):
    music_note(d, cx, cy, 0.9 * s)
    dots(d, cx, cy + 0.95 * s, 0.3 * s, 1)


def _w_monopole(d, cx, cy, s):
    magnet(d, cx, cy, 0.9 * s)
    dots(d, cx, cy - 0.95 * s, 0.3 * s, 1)


def _w_monoculture(d, cx, cy, s):
    tree(d, cx - 0.85 * s, cy, 0.6 * s)
    tree(d, cx, cy, 0.6 * s)
    tree(d, cx + 0.85 * s, cy, 0.6 * s)


def _w_monomania(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.15 * s, 0.8 * s, WHITE)
    star(d, cx + 0.7 * s, cy - 0.6 * s, 0.55 * s, GOLD)

# ------------------------------------------------------------------ multi-
def _w_multilingual(d, cx, cy, s):
    speech(d, cx, cy - 0.1 * s, 0.9 * s)
    dots(d, cx, cy + 0.85 * s, 0.28 * s, 3)


def _w_multipurpose(d, cx, cy, s):
    box(d, cx, cy, 0.85 * s)
    dots(d, cx, cy - 0.95 * s, 0.28 * s, 3)


def _w_multiply(d, cx, cy, s):
    txt(d, cx, cy, '×', 150, GOLD)
    coin(d, cx - 0.85 * s, cy + 0.75 * s, 0.3 * s)
    coin(d, cx + 0.85 * s, cy + 0.75 * s, 0.3 * s)


def _w_multicolor(d, cx, cy, s):
    d.ellipse([cx - 1.0 * s, cy - 0.6 * s, cx + 0.0 * s, cy + 0.6 * s],
              fill=RED)
    d.ellipse([cx - 0.5 * s, cy - 0.6 * s, cx + 0.5 * s, cy + 0.6 * s],
              fill=GOLD)
    d.ellipse([cx + 0.0 * s, cy - 0.6 * s, cx + 1.0 * s, cy + 0.6 * s],
              fill=SKY)


def _w_multimedia(d, cx, cy, s):
    tv(d, cx - 0.25 * s, cy - 0.15 * s, 0.85 * s)
    music_note(d, cx + 0.7 * s, cy - 0.6 * s, 0.5 * s)


def _w_multinational(d, cx, cy, s):
    globe(d, cx - 0.2 * s, cy + 0.1 * s, 0.75 * s)
    flag(d, cx + 0.7 * s, cy - 0.55 * s, 0.5 * s, GOLD)


def _w_multitask(d, cx, cy, s):
    clipboard(d, cx - 0.5 * s, cy, 0.7 * s)
    phone(d, cx + 0.6 * s, cy + 0.1 * s, 0.65 * s)


def _w_multimillionaire(d, cx, cy, s):
    coin(d, cx, cy - 0.35 * s, 0.7 * s)
    coin(d, cx - 0.5 * s, cy + 0.5 * s, 0.42 * s)
    coin(d, cx + 0.5 * s, cy + 0.5 * s, 0.42 * s)
    star(d, cx + 0.85 * s, cy - 0.8 * s, 0.3 * s)


def _w_multistory(d, cx, cy, s):
    buildings(d, cx - 0.3 * s, cy + 0.15 * s, 0.85 * s)
    up_a(d, cx + 0.8 * s, cy - 0.2 * s, 0.5 * s)


def _w_multilateral(d, cx, cy, s):
    flag(d, cx - 0.85 * s, cy, 0.5 * s, WHITE)
    flag(d, cx, cy - 0.15 * s, 0.55 * s, GOLD)
    flag(d, cx + 0.85 * s, cy, 0.5 * s, SKY)


def _w_multicultural(d, cx, cy, s):
    fig3(d, cx, cy, 0.85 * s)


def _w_multifaceted(d, cx, cy, s):
    d.polygon([(cx, cy - 1.0 * s), (cx + 0.8 * s, cy - 0.3 * s),
               (cx + 0.5 * s, cy + 0.9 * s), (cx - 0.5 * s, cy + 0.9 * s),
               (cx - 0.8 * s, cy - 0.3 * s)], outline=GOLD, width=9)
    d.line([(cx - 0.8 * s, cy - 0.3 * s), (cx + 0.8 * s, cy - 0.3 * s)],
           fill=GOLD, width=7)
    d.line([(cx, cy - 1.0 * s), (cx, cy + 0.9 * s)], fill=GOLD, width=7)


def _w_multivitamin(d, cx, cy, s):
    bottle(d, cx - 0.3 * s, cy, 0.8 * s)
    dots(d, cx + 0.65 * s, cy - 0.5 * s, 0.3 * s, 3, ORANGE)


def _w_multisport(d, cx, cy, s):
    d.ellipse([cx - 0.7 * s, cy - 0.7 * s, cx + 0.7 * s, cy + 0.7 * s],
              outline=WHITE, width=10)
    d.line([(cx - 0.7 * s, cy), (cx + 0.7 * s, cy)], fill=WHITE, width=7)
    trophy(d, cx + 0.75 * s, cy - 0.55 * s, 0.45 * s)


def _w_multicellular(d, cx, cy, s):
    for dx, dy in ((-0.6, -0.5), (0.6, -0.5), (0.0, 0.1), (-0.6, 0.6),
                   (0.6, 0.6)):
        d.ellipse([cx + dx * s - 0.35 * s, cy + dy * s - 0.35 * s,
                   cx + dx * s + 0.35 * s, cy + dy * s + 0.35 * s],
                  outline=WHITE, width=7)
    d.ellipse([cx - 0.12 * s, cy - 0.02 * s, cx + 0.12 * s, cy + 0.22 * s],
              fill=GOLD)


def _w_multidirectional(d, cx, cy, s):
    arrow_up(d, cx, cy - 1.2 * s, cy - 0.3 * s, GOLD, 8)
    arrow_down(d, cx, cy + 0.3 * s, cy + 1.2 * s, WHITE, 8)
    arrow_left(d, cx + 0.3 * s, cx - 1.2 * s, cy, SKY, 8)
    arrow_right(d, cx - 0.3 * s, cx + 1.2 * s, cy, GOLD, 8)


def _w_multidimensional(d, cx, cy, s):
    box(d, cx - 0.25 * s, cy + 0.25 * s, 0.65 * s)
    d.rectangle([cx - 0.05 * s, cy - 0.95 * s, cx + 1.05 * s, cy + 0.15 * s],
                outline=SKY, width=9)


def _w_multigenerational(d, cx, cy, s):
    figure(d, cx - 0.85 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    figure(d, cx, cy, 0.85 * s, GOLD)
    figure(d, cx + 0.85 * s, cy + 0.25 * s, 0.55 * s, SKY)


def _w_multichannel(d, cx, cy, s):
    tv(d, cx, cy - 0.1 * s, 0.9 * s)
    dots(d, cx, cy + 0.9 * s, 0.26 * s, 3)


def _w_multistage(d, cx, cy, s):
    d.rectangle([cx - 0.5 * s, cy - 1.0 * s, cx + 0.5 * s, cy - 0.2 * s],
                fill=WHITE)
    d.rectangle([cx - 0.35 * s, cy - 0.2 * s, cx + 0.35 * s, cy + 0.6 * s],
                fill=SKY)
    flame(d, cx, cy + 0.95 * s, 0.35 * s)


def _w_multiband(d, cx, cy, s):
    for i, c in enumerate((RED, GOLD, SKY)):
        y = cy + (i - 1) * 0.65 * s
        d.line([(cx - 1.15 * s, y), (cx + 1.15 * s, y)], fill=c, width=14)


def _w_multitude(d, cx, cy, s):
    fig3(d, cx, cy - 0.15 * s, 0.8 * s)
    dots(d, cx, cy + 0.85 * s, 0.28 * s, 5, SKY)


# ------------------------------------------------------------------ non-
def _w_nonsense(d, cx, cy, s):
    speech(d, cx, cy, 0.95 * s)
    redx(d, cx, cy, 0.7 * s)


def _w_nonprofit(d, cx, cy, s):
    coin(d, cx, cy, 0.85 * s)
    redx(d, cx, cy, 0.6 * s)


def _w_nonstop(d, cx, cy, s):
    plane(d, cx, cy - 0.1 * s, 0.85 * s)
    arrow_right(d, cx - 1.2 * s, cx + 1.2 * s, cy + 0.8 * s, GOLD, 8)


def _w_nonfiction(d, cx, cy, s):
    book(d, cx, cy, 0.9 * s)
    check(d, cx + 0.7 * s, cy - 0.7 * s, 0.4 * s)


def _w_nonsmoking(d, cx, cy, s):
    d.rectangle([cx - 0.9 * s, cy - 0.25 * s, cx + 0.9 * s, cy + 0.25 * s],
                fill=WHITE)
    d.rectangle([cx + 0.6 * s, cy - 0.25 * s, cx + 0.9 * s, cy + 0.25 * s],
                fill=ORANGE)
    redx(d, cx, cy, 0.75 * s)


def _w_nonalcoholic(d, cx, cy, s):
    bottle(d, cx, cy, 0.9 * s)
    redx(d, cx, cy, 0.65 * s)


def _w_nonverbal(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy, 0.85 * s, WHITE)
    speech(d, cx + 0.65 * s, cy - 0.4 * s, 0.5 * s)
    redx(d, cx + 0.65 * s, cy - 0.4 * s, 0.35 * s)


def _w_nonnative(d, cx, cy, s):
    globe(d, cx - 0.25 * s, cy + 0.1 * s, 0.75 * s)
    speech(d, cx + 0.7 * s, cy - 0.55 * s, 0.5 * s)


def _w_nonviolent(d, cx, cy, s):
    heart(d, cx, cy, 0.9 * s)
    figure(d, cx + 0.75 * s, cy + 0.45 * s, 0.55 * s, WHITE)


def _w_nonrenewable(d, cx, cy, s):
    flame(d, cx, cy, 0.9 * s)
    redx(d, cx + 0.55 * s, cy - 0.55 * s, 0.45 * s)


def _w_nonstick(d, cx, cy, s):
    d.ellipse([cx - 1.0 * s, cy - 0.4 * s, cx + 0.6 * s, cy + 0.6 * s],
              outline=WHITE, width=10)
    d.line([(cx + 0.6 * s, cy + 0.1 * s), (cx + 1.3 * s, cy + 0.1 * s)],
           fill=WHITE, width=10)
    drop(d, cx - 0.2 * s, cy - 0.1 * s, 0.35 * s)


def _w_nonfat(d, cx, cy, s):
    bottle(d, cx - 0.2 * s, cy, 0.85 * s, WHITE)
    drop(d, cx + 0.7 * s, cy - 0.6 * s, 0.35 * s, SKY)
    redx(d, cx + 0.7 * s, cy - 0.6 * s, 0.3 * s)


def _w_nondairy(d, cx, cy, s):
    bottle(d, cx - 0.25 * s, cy, 0.85 * s, WHITE)
    sprout(d, cx + 0.65 * s, cy - 0.35 * s, 0.5 * s)


def _w_nongovernmental(d, cx, cy, s):
    buildings(d, cx, cy + 0.1 * s, 0.9 * s)
    redx(d, cx, cy, 0.6 * s)


def _w_nonstandard(d, cx, cy, s):
    ruler(d, cx, cy, 0.95 * s)
    redx(d, cx, cy, 0.6 * s)


def _w_nonexistent(d, cx, cy, s):
    box(d, cx, cy, 0.85 * s)
    redx(d, cx, cy, 0.65 * s)


def _w_nonmember(d, cx, cy, s):
    figure(d, cx - 0.45 * s, cy, 0.8 * s, WHITE)
    doc(d, cx + 0.6 * s, cy, 0.65 * s)
    redx(d, cx + 0.6 * s, cy, 0.45 * s)


def _w_nonpayment(d, cx, cy, s):
    doc(d, cx - 0.25 * s, cy, 0.8 * s)
    coin(d, cx + 0.6 * s, cy + 0.5 * s, 0.4 * s)
    redx(d, cx + 0.6 * s, cy - 0.6 * s, 0.4 * s)


def _w_nonconductor(d, cx, cy, s):
    d.polygon([(cx + 0.2 * s, cy - 1.0 * s), (cx - 0.5 * s, cy + 0.1 * s),
               (cx + 0.05 * s, cy + 0.1 * s), (cx - 0.2 * s, cy + 1.0 * s),
               (cx + 0.5 * s, cy - 0.1 * s), (cx - 0.05 * s, cy - 0.1 * s)],
              fill=GOLD)
    redx(d, cx + 0.55 * s, cy - 0.55 * s, 0.4 * s)


def _w_nonessential(d, cx, cy, s):
    bag(d, cx, cy, 0.9 * s)
    redx(d, cx, cy, 0.6 * s)


def _w_noncommercial(d, cx, cy, s):
    tv(d, cx, cy, 0.9 * s)
    redx(d, cx, cy, 0.6 * s)


def _w_nonbinding(d, cx, cy, s):
    clipboard(d, cx, cy, 0.9 * s)
    redx(d, cx, cy, 0.6 * s)


def _w_nontoxic(d, cx, cy, s):
    bottle(d, cx - 0.2 * s, cy, 0.85 * s, SKY)
    check(d, cx + 0.65 * s, cy - 0.6 * s, 0.42 * s)


# ------------------------------------------------------------------ post-
def _w_postpone(d, cx, cy, s):
    calendar(d, cx - 0.25 * s, cy, 0.85 * s)
    arrow_right(d, cx + 0.45 * s, cx + 1.3 * s, cy + 0.5 * s, GOLD, 8)


def _w_postgame(d, cx, cy, s):
    trophy(d, cx - 0.25 * s, cy + 0.1 * s, 0.85 * s)
    clock(d, cx + 0.75 * s, cy - 0.6 * s, 0.45 * s)


def _w_postwar(d, cx, cy, s):
    flag(d, cx - 0.3 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    sun(d, cx + 0.65 * s, cy - 0.6 * s, 0.45 * s)


def _w_postscript(d, cx, cy, s):
    envelope(d, cx - 0.15 * s, cy + 0.1 * s, 0.85 * s)
    pencil(d, cx + 0.7 * s, cy - 0.5 * s, 0.55 * s)


def _w_postgraduate(d, cx, cy, s):
    d.polygon([(cx - 0.9 * s, cy - 0.6 * s), (cx, cy - 0.1 * s),
               (cx + 0.9 * s, cy - 0.6 * s), (cx, cy - 1.1 * s)],
              fill=WHITE)
    d.line([(cx + 0.9 * s, cy - 0.6 * s), (cx + 0.9 * s, cy + 0.2 * s)],
           fill=GOLD, width=7)
    book(d, cx, cy + 0.65 * s, 0.5 * s)


def _w_postmortem(d, cx, cy, s):
    clipboard(d, cx - 0.3 * s, cy, 0.85 * s)
    clock(d, cx + 0.7 * s, cy - 0.55 * s, 0.45 * s)


def _w_postpartum(d, cx, cy, s):
    figure(d, cx - 0.45 * s, cy, 0.8 * s, WHITE)
    figure(d, cx + 0.55 * s, cy + 0.35 * s, 0.5 * s, SKY)
    heart(d, cx, cy - 0.85 * s, 0.35 * s)


def _w_postdate(d, cx, cy, s):
    calendar(d, cx - 0.2 * s, cy, 0.85 * s)
    pencil(d, cx + 0.7 * s, cy - 0.4 * s, 0.55 * s)


def _w_postseason(d, cx, cy, s):
    trophy(d, cx - 0.25 * s, cy, 0.85 * s)
    calendar(d, cx + 0.7 * s, cy - 0.5 * s, 0.45 * s)


def _w_postelection(d, cx, cy, s):
    box(d, cx, cy + 0.15 * s, 0.85 * s)
    d.line([(cx - 0.6 * s, cy - 0.75 * s), (cx + 0.6 * s, cy - 0.75 * s)],
           fill=GOLD, width=10)
    check(d, cx, cy - 0.95 * s, 0.35 * s)


def _w_postindustrial(d, cx, cy, s):
    buildings(d, cx - 0.4 * s, cy + 0.1 * s, 0.75 * s)
    sprout(d, cx + 0.7 * s, cy + 0.3 * s, 0.5 * s)


def _w_postmodern(d, cx, cy, s):
    buildings(d, cx, cy + 0.15 * s, 0.85 * s)
    star(d, cx + 0.75 * s, cy - 0.7 * s, 0.35 * s)


def _w_postnatal(d, cx, cy, s):
    figure(d, cx, cy + 0.15 * s, 0.55 * s, SKY)
    heart(d, cx + 0.65 * s, cy - 0.6 * s, 0.4 * s)


def _w_postoperative(d, cx, cy, s):
    d.line([(cx - 0.5 * s, cy - 0.2 * s), (cx + 0.5 * s, cy - 0.2 * s)],
           fill=RED, width=14)
    d.line([(cx, cy - 0.7 * s), (cx, cy + 0.3 * s)], fill=RED, width=14)
    clock(d, cx + 0.7 * s, cy - 0.55 * s, 0.42 * s)


def _w_postdoctoral(d, cx, cy, s):
    doc(d, cx - 0.2 * s, cy, 0.85 * s)
    star(d, cx + 0.7 * s, cy - 0.65 * s, 0.4 * s)


def _w_postnuptial(d, cx, cy, s):
    ring(d, cx - 0.45 * s, cy, 0.6 * s, GOLD, 9)
    ring(d, cx + 0.45 * s, cy, 0.6 * s, GOLD, 9)
    heart(d, cx, cy - 0.85 * s, 0.35 * s)


def _w_postcolonial(d, cx, cy, s):
    globe(d, cx - 0.2 * s, cy + 0.1 * s, 0.75 * s)
    flag(d, cx + 0.7 * s, cy - 0.55 * s, 0.5 * s, GOLD)


def _w_posttest(d, cx, cy, s):
    doc(d, cx, cy, 0.9 * s)
    check(d, cx + 0.65 * s, cy - 0.65 * s, 0.4 * s)


def _w_postprandial(d, cx, cy, s):
    d.ellipse([cx - 0.9 * s, cy - 0.1 * s, cx + 0.9 * s, cy + 0.7 * s],
              outline=WHITE, width=10)
    cup(d, cx + 0.55 * s, cy - 0.6 * s, 0.5 * s)

# ------------------------------------------------------------------ pro- (run2)
def _w_profuse(d, cx, cy, s):
    speech(d, cx, cy - 0.1 * s, 0.9 * s)
    dots(d, cx, cy + 0.85 * s, 0.26 * s, 5, GOLD)


def _w_proliferate(d, cx, cy, s):
    sprout(d, cx - 0.8 * s, cy + 0.1 * s, 0.5 * s)
    sprout(d, cx, cy - 0.1 * s, 0.6 * s)
    sprout(d, cx + 0.8 * s, cy + 0.1 * s, 0.5 * s)


def _w_pronounce(d, cx, cy, s):
    figure(d, cx - 0.45 * s, cy + 0.1 * s, 0.85 * s, WHITE)
    speech(d, cx + 0.65 * s, cy - 0.45 * s, 0.55 * s)


def _w_prosecute(d, cx, cy, s):
    scale(d, cx - 0.25 * s, cy, 0.85 * s)
    doc(d, cx + 0.7 * s, cy - 0.4 * s, 0.5 * s)


def _w_proverb(d, cx, cy, s):
    speech(d, cx, cy, 0.9 * s)
    star(d, cx + 0.7 * s, cy - 0.65 * s, 0.35 * s)


def _w_provoke(d, cx, cy, s):
    speech(d, cx - 0.2 * s, cy, 0.85 * s)
    flame(d, cx + 0.7 * s, cy - 0.5 * s, 0.5 * s)


# ------------------------------------------------------------------ semi-
def _w_semicircle(d, cx, cy, s):
    d.pieslice([cx - 0.95 * s, cy - 0.95 * s, cx + 0.95 * s, cy + 0.95 * s],
               180, 360, fill=GOLD)
    d.line([(cx - 0.95 * s, cy), (cx + 0.95 * s, cy)], fill=GOLD, width=9)


def _w_semifinal(d, cx, cy, s):
    trophy(d, cx - 0.15 * s, cy + 0.1 * s, 0.85 * s)
    half_disc(d, cx + 0.75 * s, cy - 0.7 * s, 0.35 * s)


def _w_semicolon(d, cx, cy, s):
    d.ellipse([cx - 0.25 * s, cy - 0.95 * s, cx + 0.25 * s, cy - 0.45 * s],
              fill=GOLD)
    d.ellipse([cx - 0.25 * s, cy - 0.15 * s, cx + 0.25 * s, cy + 0.35 * s],
              fill=GOLD)
    d.arc([cx - 0.25 * s, cy + 0.25 * s, cx + 0.45 * s, cy + 0.95 * s],
          0, 180, fill=GOLD, width=9)


def _w_semiannual(d, cx, cy, s):
    calendar(d, cx, cy, 0.9 * s)
    half_disc(d, cx + 0.7 * s, cy - 0.65 * s, 0.35 * s)


def _w_semi_automatic(d, cx, cy, s):
    gear(d, cx, cy, 0.9 * s)
    half_disc(d, cx + 0.7 * s, cy - 0.7 * s, 0.35 * s)


def _w_semiconductor(d, cx, cy, s):
    d.rectangle([cx - 0.6 * s, cy - 0.6 * s, cx + 0.6 * s, cy + 0.6 * s],
                outline=WHITE, width=8)
    for dx in (-0.4, 0.0, 0.4):
        d.line([(cx + dx * s, cy - 0.95 * s), (cx + dx * s, cy - 0.6 * s)],
               fill=GOLD, width=7)
    half_disc(d, cx + 0.7 * s, cy - 0.7 * s, 0.3 * s)


def _w_semiconscious(d, cx, cy, s):
    figure(d, cx, cy + 0.15 * s, 0.85 * s, WHITE)
    half_disc(d, cx + 0.55 * s, cy - 0.75 * s, 0.4 * s, SKY)


def _w_semi_detached(d, cx, cy, s):
    house(d, cx - 0.5 * s, cy + 0.1 * s, 0.65 * s)
    house(d, cx + 0.5 * s, cy + 0.1 * s, 0.65 * s, SKY)


def _w_semidarkness(d, cx, cy, s):
    moon(d, cx - 0.25 * s, cy - 0.2 * s, 0.55 * s)
    cloud(d, cx + 0.55 * s, cy + 0.35 * s, 0.5 * s, SKY)


def _w_semidesert(d, cx, cy, s):
    sun(d, cx - 0.3 * s, cy - 0.4 * s, 0.55 * s)
    sprout(d, cx + 0.45 * s, cy + 0.5 * s, 0.5 * s)


def _w_semi_dry(d, cx, cy, s):
    cup(d, cx, cy, 0.9 * s)
    half_disc(d, cx + 0.6 * s, cy - 0.6 * s, 0.35 * s, GOLD)


def _w_semi_formal(d, cx, cy, s):
    figure(d, cx, cy + 0.15 * s, 0.85 * s, WHITE)
    d.polygon([(cx - 0.3 * s, cy - 0.55 * s), (cx + 0.3 * s, cy - 0.55 * s),
               (cx, cy - 0.15 * s)], fill=GOLD)


def _w_semi_gloss(d, cx, cy, s):
    box(d, cx, cy, 0.85 * s)
    star(d, cx + 0.65 * s, cy - 0.65 * s, 0.35 * s)


def _w_semiliquid(d, cx, cy, s):
    drop(d, cx - 0.2 * s, cy - 0.1 * s, 0.7 * s)
    box(d, cx + 0.6 * s, cy + 0.4 * s, 0.45 * s, SKY)


def _w_semimonthly(d, cx, cy, s):
    calendar(d, cx, cy, 0.9 * s)
    dots(d, cx, cy - 0.95 * s, 0.25 * s, 2, GOLD)


def _w_semiofficial(d, cx, cy, s):
    doc(d, cx, cy, 0.9 * s)
    half_disc(d, cx + 0.65 * s, cy - 0.65 * s, 0.35 * s, GOLD)


def _w_semipermanent(d, cx, cy, s):
    house(d, cx, cy + 0.1 * s, 0.85 * s)
    clock(d, cx + 0.7 * s, cy - 0.65 * s, 0.4 * s)


def _w_semi_precious(d, cx, cy, s):
    ring(d, cx, cy, 0.85 * s, GOLD, 10)
    star(d, cx, cy - 0.1 * s, 0.4 * s, SKY)


def _w_semiprivate(d, cx, cy, s):
    house(d, cx - 0.2 * s, cy + 0.1 * s, 0.85 * s)
    figure(d, cx + 0.7 * s, cy + 0.2 * s, 0.55 * s, WHITE)


def _w_semiprofessional(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    d.ellipse([cx + 0.35 * s, cy - 0.35 * s, cx + 1.05 * s, cy + 0.35 * s],
              outline=GOLD, width=9)


def _w_semi_retired(d, cx, cy, s):
    figure(d, cx - 0.3 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    clock(d, cx + 0.65 * s, cy - 0.5 * s, 0.45 * s)


def _w_semisweet(d, cx, cy, s):
    box(d, cx, cy, 0.85 * s)
    heart(d, cx, cy - 0.1 * s, 0.4 * s)


# ------------------------------------------------------------------ sub-
def _w_subway(d, cx, cy, s):
    uline(d, cx, cy - 0.95 * s, 0.9 * s)
    train(d, cx, cy + 0.2 * s, 0.85 * s)


def _w_submarine(d, cx, cy, s):
    waves(d, cx, cy - 0.7 * s, 0.9 * s, SKY, 3, 7)
    boat(d, cx, cy + 0.35 * s, 0.75 * s)


def _w_subtitle(d, cx, cy, s):
    tv(d, cx, cy - 0.35 * s, 0.85 * s)
    d.line([(cx - 0.7 * s, cy + 0.75 * s), (cx + 0.7 * s, cy + 0.75 * s)],
           fill=GOLD, width=8)
    d.line([(cx - 0.4 * s, cy + 1.0 * s), (cx + 0.4 * s, cy + 1.0 * s)],
           fill=WHITE, width=8)


def _w_subcommittee(d, cx, cy, s):
    fig3(d, cx, cy, 0.85 * s)
    ring(d, cx, cy - 0.15 * s, 0.55 * s, GOLD, 8)


def _w_subcontinent(d, cx, cy, s):
    globe(d, cx, cy, 0.85 * s)
    d.ellipse([cx - 0.1 * s, cy - 0.1 * s, cx + 0.45 * s, cy + 0.35 * s],
              fill=GOLD)


def _w_subculture(d, cx, cy, s):
    figure(d, cx - 0.4 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    music_note(d, cx + 0.6 * s, cy - 0.45 * s, 0.5 * s)


def _w_subdivide(d, cx, cy, s):
    box(d, cx, cy, 0.9 * s)
    d.line([(cx, cy - 0.9 * s), (cx, cy + 0.9 * s)], fill=GOLD, width=8)
    d.line([(cx - 0.9 * s, cy), (cx + 0.9 * s, cy)], fill=GOLD, width=8)


def _w_subdue(d, cx, cy, s):
    figure(d, cx, cy + 0.15 * s, 0.85 * s, WHITE)
    down_a(d, cx + 0.8 * s, cy - 0.2 * s, 0.45 * s)


def _w_subfloor(d, cx, cy, s):
    house(d, cx, cy - 0.35 * s, 0.8 * s)
    d.line([(cx - 1.1 * s, cy + 0.75 * s), (cx + 1.1 * s, cy + 0.75 * s)],
           fill=GOLD, width=10)


def _w_subheading(d, cx, cy, s):
    doc(d, cx - 0.25 * s, cy - 0.25 * s, 0.75 * s)
    doc(d, cx + 0.45 * s, cy + 0.55 * s, 0.5 * s, SKY)


def _w_subject(d, cx, cy, s):
    book(d, cx, cy, 0.9 * s)
    star(d, cx + 0.7 * s, cy - 0.7 * s, 0.35 * s)


def _w_submerge(d, cx, cy, s):
    waves(d, cx, cy - 0.55 * s, 0.95 * s, SKY, 3, 7)
    figure(d, cx, cy + 0.45 * s, 0.6 * s, WHITE)


def _w_submission(d, cx, cy, s):
    doc(d, cx, cy - 0.2 * s, 0.85 * s)
    down_a(d, cx + 0.8 * s, cy + 0.3 * s, 0.45 * s)


def _w_submit(d, cx, cy, s):
    doc(d, cx - 0.3 * s, cy - 0.45 * s, 0.7 * s)
    box(d, cx + 0.15 * s, cy + 0.55 * s, 0.6 * s, SKY)
    arrow_down(d, cx - 0.3 * s, cy + 0.05 * s, cy + 0.45 * s, GOLD, 8)


def _w_subordinate(d, cx, cy, s):
    figure(d, cx, cy - 0.45 * s, 0.85 * s, GOLD)
    figure(d, cx, cy + 0.55 * s, 0.6 * s, WHITE)


def _w_subscribe(d, cx, cy, s):
    doc(d, cx - 0.25 * s, cy, 0.85 * s)
    pencil(d, cx + 0.7 * s, cy + 0.2 * s, 0.6 * s)


def _w_subscript(d, cx, cy, s):
    doc(d, cx, cy - 0.15 * s, 0.85 * s)
    d.ellipse([cx + 0.4 * s, cy + 0.8 * s, cx + 0.7 * s, cy + 1.1 * s],
              fill=GOLD)


def _w_subsoil(d, cx, cy, s):
    tree(d, cx, cy - 0.35 * s, 0.7 * s)
    d.line([(cx - 1.1 * s, cy + 0.45 * s), (cx + 1.1 * s, cy + 0.45 * s)],
           fill=WHITE, width=9)
    dots(d, cx, cy + 0.8 * s, 0.25 * s, 3, GOLD)


def _w_subspecies(d, cx, cy, s):
    dog(d, cx - 0.4 * s, cy, 0.75 * s)
    dog(d, cx + 0.55 * s, cy + 0.25 * s, 0.5 * s, SKY)


def _w_subtract(d, cx, cy, s):
    coin(d, cx - 0.3 * s, cy - 0.1 * s, 0.7 * s)
    arrow_down(d, cx + 0.85 * s, cy - 0.7 * s, cy + 0.7 * s, GOLD, 8)


def _w_suburb(d, cx, cy, s):
    house(d, cx - 0.55 * s, cy + 0.15 * s, 0.7 * s)
    buildings(d, cx + 0.65 * s, cy + 0.1 * s, 0.5 * s)


def _w_subzero(d, cx, cy, s):
    snow(d, cx, cy - 0.1 * s, 0.85 * s)
    down_a(d, cx + 0.85 * s, cy + 0.3 * s, 0.4 * s)


def _w_substandard(d, cx, cy, s):
    ruler(d, cx, cy - 0.2 * s, 0.9 * s)
    down_a(d, cx + 0.8 * s, cy + 0.3 * s, 0.45 * s)

# ------------------------------------------------------------------ tele-
def _w_telescope(d, cx, cy, s):
    d.line([(cx - 0.9 * s, cy + 0.5 * s), (cx + 0.5 * s, cy - 0.5 * s)],
           fill=WHITE, width=16)
    ring(d, cx + 0.65 * s, cy - 0.6 * s, 0.4 * s, SKY, 8)
    star(d, cx - 0.75 * s, cy - 0.75 * s, 0.35 * s)


def _w_telegram(d, cx, cy, s):
    envelope(d, cx, cy + 0.1 * s, 0.85 * s)
    waves(d, cx + 0.75 * s, cy - 0.65 * s, 0.35 * s, SKY, 2, 6)


def _w_telegraph(d, cx, cy, s):
    key(d, cx, cy + 0.1 * s, 0.9 * s)
    waves(d, cx + 0.75 * s, cy - 0.65 * s, 0.35 * s, SKY, 2, 6)


def _w_telecast(d, cx, cy, s):
    tv(d, cx, cy, 0.9 * s)
    waves(d, cx + 0.85 * s, cy - 0.7 * s, 0.35 * s, SKY, 2, 6)


def _w_teleconference(d, cx, cy, s):
    tv(d, cx - 0.2 * s, cy - 0.2 * s, 0.8 * s)
    fig2(d, cx + 0.15 * s, cy + 0.7 * s, 0.5 * s)


def _w_telepathy(d, cx, cy, s):
    fig2(d, cx, cy, 0.85 * s)
    waves(d, cx, cy - 0.95 * s, 0.55 * s, GOLD, 2, 6)


def _w_telephoto(d, cx, cy, s):
    photo(d, cx - 0.15 * s, cy, 0.85 * s)
    mag(d, cx + 0.7 * s, cy - 0.6 * s, 0.45 * s)


def _w_teleplay(d, cx, cy, s):
    tv(d, cx - 0.2 * s, cy, 0.85 * s)
    figure(d, cx + 0.7 * s, cy + 0.15 * s, 0.6 * s, WHITE)


def _w_teleprompter(d, cx, cy, s):
    tv(d, cx, cy - 0.2 * s, 0.85 * s)
    doc(d, cx, cy + 0.75 * s, 0.4 * s)


def _w_telesales(d, cx, cy, s):
    phone(d, cx - 0.3 * s, cy, 0.85 * s)
    coin(d, cx + 0.7 * s, cy - 0.55 * s, 0.4 * s)


def _w_teletext(d, cx, cy, s):
    tv(d, cx - 0.15 * s, cy - 0.25 * s, 0.85 * s)
    d.line([(cx - 0.7 * s, cy + 0.75 * s), (cx + 0.7 * s, cy + 0.75 * s)],
           fill=GOLD, width=8)


def _w_telework(d, cx, cy, s):
    house(d, cx - 0.35 * s, cy + 0.1 * s, 0.75 * s)
    tv(d, cx + 0.65 * s, cy - 0.2 * s, 0.5 * s)


def _w_telemedicine(d, cx, cy, s):
    d.line([(cx - 0.5 * s, cy - 0.3 * s), (cx + 0.5 * s, cy - 0.3 * s)],
           fill=RED, width=14)
    d.line([(cx, cy - 0.8 * s), (cx, cy + 0.2 * s)], fill=RED, width=14)
    phone(d, cx + 0.7 * s, cy + 0.4 * s, 0.55 * s)


def _w_telemarketing(d, cx, cy, s):
    phone(d, cx - 0.35 * s, cy, 0.85 * s)
    megaphone(d, cx + 0.65 * s, cy - 0.4 * s, 0.55 * s)


def _w_teleprinter(d, cx, cy, s):
    box(d, cx, cy + 0.3 * s, 0.8 * s)
    doc(d, cx, cy - 0.55 * s, 0.5 * s)


def _w_telethon(d, cx, cy, s):
    tv(d, cx, cy - 0.1 * s, 0.85 * s)
    heart(d, cx + 0.7 * s, cy - 0.6 * s, 0.4 * s)


def _w_telegenic(d, cx, cy, s):
    tv(d, cx, cy - 0.1 * s, 0.85 * s)
    star(d, cx + 0.7 * s, cy - 0.65 * s, 0.4 * s)


def _w_telekinesis(d, cx, cy, s):
    d.rectangle([cx - 0.6 * s, cy - 0.8 * s, cx + 0.6 * s, cy + 0.2 * s],
                outline=WHITE, width=8)
    waves(d, cx, cy - 0.95 * s, 0.6 * s, GOLD, 2, 6)
    star(d, cx + 0.8 * s, cy + 0.5 * s, 0.3 * s)


def _w_telemetry(d, cx, cy, s):
    ring(d, cx - 0.2 * s, cy, 0.8 * s, WHITE, 9)
    d.line([(cx - 0.2 * s, cy), (cx + 0.35 * s, cy - 0.55 * s)],
           fill=GOLD, width=8)
    waves(d, cx + 0.8 * s, cy - 0.7 * s, 0.35 * s, SKY, 2, 6)


def _w_telecourse(d, cx, cy, s):
    tv(d, cx - 0.25 * s, cy - 0.2 * s, 0.8 * s)
    book(d, cx + 0.4 * s, cy + 0.6 * s, 0.5 * s)


def _w_televiewer(d, cx, cy, s):
    tv(d, cx + 0.25 * s, cy - 0.25 * s, 0.75 * s)
    figure(d, cx - 0.6 * s, cy + 0.35 * s, 0.7 * s, WHITE)


# ------------------------------------------------------------------ trans-
def _w_transfer(d, cx, cy, s):
    d.rectangle([cx - 1.15 * s, cy - 0.7 * s, cx + 0.05 * s, cy + 0.7 * s],
                outline=WHITE, width=8)
    arrow_right(d, cx - 0.1 * s, cx + 1.3 * s, cy, GOLD, 9)


def _w_translate(d, cx, cy, s):
    speech(d, cx - 0.3 * s, cy - 0.1 * s, 0.8 * s)
    arrow_right(d, cx - 0.5 * s, cx + 1.25 * s, cy + 0.8 * s, GOLD, 8)


def _w_transport(d, cx, cy, s):
    car(d, cx - 0.15 * s, cy + 0.1 * s, 0.8 * s)
    arrow_right(d, cx - 0.6 * s, cx + 1.3 * s, cy - 0.85 * s, GOLD, 8)


def _w_transatlantic(d, cx, cy, s):
    globe(d, cx, cy, 0.85 * s)
    waves(d, cx, cy + 0.9 * s, 0.7 * s)


def _w_transcontinental(d, cx, cy, s):
    globe(d, cx - 0.1 * s, cy, 0.8 * s)
    road_h(d, cx, cy + 0.85 * s, 0.6 * s)


def _w_transform(d, cx, cy, s):
    d.rectangle([cx - 1.25 * s, cy - 0.65 * s, cx - 0.05 * s, cy + 0.65 * s],
                outline=WHITE, width=8)
    arrow_right(d, cx - 0.05 * s, cx + 0.55 * s, cy, GOLD, 8)
    star(d, cx + 0.85 * s, cy, 0.45 * s)


def _w_transfusion(d, cx, cy, s):
    drop(d, cx - 0.5 * s, cy - 0.3 * s, 0.6 * s, RED)
    figure(d, cx + 0.55 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    arrow_right(d, cx - 0.1 * s, cx + 0.45 * s, cy - 0.6 * s, GOLD, 7)


def _w_transit(d, cx, cy, s):
    train(d, cx, cy - 0.1 * s, 0.85 * s)
    arrow_right(d, cx - 1.2 * s, cx + 1.2 * s, cy + 0.85 * s, GOLD, 8)


def _w_transition(d, cx, cy, s):
    sun(d, cx - 0.6 * s, cy, 0.5 * s)
    arrow_right(d, cx - 0.15 * s, cx + 0.35 * s, cy, GOLD, 8)
    moon(d, cx + 0.7 * s, cy, 0.45 * s)


def _w_transmit(d, cx, cy, s):
    waves(d, cx - 0.3 * s, cy, 0.8 * s)
    arrow_right(d, cx + 0.2 * s, cx + 1.3 * s, cy, GOLD, 8)


def _w_transparent(d, cx, cy, s):
    d.rectangle([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.9 * s],
                outline=SKY, width=9)
    eye(d, cx, cy, 0.7 * s)


def _w_transplant(d, cx, cy, s):
    sprout(d, cx - 0.35 * s, cy, 0.7 * s)
    arrow_right(d, cx + 0.1 * s, cx + 1.25 * s, cy + 0.5 * s, GOLD, 8)


def _w_transcribe(d, cx, cy, s):
    doc(d, cx - 0.3 * s, cy, 0.8 * s)
    pencil(d, cx + 0.65 * s, cy + 0.2 * s, 0.6 * s)
    arrow_right(d, cx - 0.6 * s, cx + 0.4 * s, cy - 0.9 * s, GOLD, 7)


def _w_transfuse(d, cx, cy, s):
    drop(d, cx - 0.45 * s, cy - 0.2 * s, 0.6 * s, RED)
    figure(d, cx + 0.55 * s, cy + 0.1 * s, 0.7 * s, WHITE)


def _w_transgress(d, cx, cy, s):
    d.line([(cx, cy - 1.1 * s), (cx, cy + 1.1 * s)], fill=RED, width=9)
    figure(d, cx + 0.55 * s, cy + 0.1 * s, 0.7 * s, WHITE)
    arrow_right(d, cx - 1.1 * s, cx - 0.1 * s, cy - 0.7 * s, GOLD, 8)


def _w_transient(d, cx, cy, s):
    cloud(d, cx, cy - 0.1 * s, 0.85 * s)
    arrow_right(d, cx - 1.1 * s, cx + 1.1 * s, cy + 0.8 * s, GOLD, 8)


def _w_transmute(d, cx, cy, s):
    coin(d, cx - 0.55 * s, cy, 0.6 * s)
    arrow_right(d, cx - 0.05 * s, cx + 0.45 * s, cy, GOLD, 8)
    star(d, cx + 0.8 * s, cy, 0.45 * s)


def _w_transnational(d, cx, cy, s):
    globe(d, cx - 0.2 * s, cy + 0.1 * s, 0.75 * s)
    flag(d, cx + 0.7 * s, cy - 0.55 * s, 0.5 * s, GOLD)


def _w_transoceanic(d, cx, cy, s):
    ship(d, cx - 0.1 * s, cy, 0.9 * s)
    arrow_right(d, cx - 0.9 * s, cx + 1.2 * s, cy - 0.9 * s, GOLD, 8)


def _w_transship(d, cx, cy, s):
    boat(d, cx - 0.55 * s, cy, 0.65 * s)
    boat(d, cx + 0.55 * s, cy, 0.65 * s, SKY)
    arrow_right(d, cx - 0.2 * s, cx + 0.7 * s, cy - 0.85 * s, GOLD, 8)


def _w_transverse(d, cx, cy, s):
    road_h(d, cx, cy, 0.9 * s)
    road_v(d, cx, cy, 0.9 * s, SKY)


def _w_transcend(d, cx, cy, s):
    d.line([(cx - 1.2 * s, cy + 0.5 * s), (cx + 1.2 * s, cy + 0.5 * s)],
           fill=WHITE, width=10)
    figure(d, cx, cy - 0.15 * s, 0.75 * s, WHITE)
    up_a(d, cx, cy - 0.6 * s, 0.5 * s)

# ------------------------------------------------------------------ tri-
def _w_triangle(d, cx, cy, s):
    d.polygon([(cx, cy - 1.0 * s), (cx + 1.0 * s, cy + 0.8 * s),
               (cx - 1.0 * s, cy + 0.8 * s)], outline=GOLD, width=10)


def _w_tricycle(d, cx, cy, s):
    wheel(d, cx - 0.75 * s, cy + 0.5 * s, 0.42 * s)
    wheel(d, cx + 0.75 * s, cy + 0.5 * s, 0.42 * s)
    wheel(d, cx, cy - 0.35 * s, 0.42 * s)
    d.line([(cx - 0.75 * s, cy + 0.5 * s), (cx, cy - 0.35 * s),
            (cx + 0.75 * s, cy + 0.5 * s)], fill=WHITE, width=8)


def _w_trio(d, cx, cy, s):
    fig3(d, cx, cy, 0.85 * s)


def _w_triathlon(d, cx, cy, s):
    waves(d, cx - 0.7 * s, cy - 0.55 * s, 0.4 * s, SKY, 2, 5)
    wheel(d, cx + 0.1 * s, cy - 0.4 * s, 0.4 * s)
    figure(d, cx + 0.35 * s, cy + 0.45 * s, 0.6 * s, WHITE)


def _w_triceratops(d, cx, cy, s):
    d.ellipse([cx - 1.0 * s, cy - 0.3 * s, cx + 0.6 * s, cy + 0.6 * s],
              fill=GREEN)
    d.ellipse([cx + 0.4 * s, cy - 0.6 * s, cx + 1.1 * s, cy + 0.1 * s],
              fill=GREEN)
    for dx in (0.55, 0.8, 1.05):
        d.polygon([(cx + dx * s - 0.12 * s, cy - 0.6 * s),
                   (cx + dx * s + 0.12 * s, cy - 0.6 * s),
                   (cx + dx * s, cy - 1.05 * s)], fill=GOLD)
    d.polygon([(cx - 1.0 * s, cy - 0.1 * s), (cx - 1.4 * s, cy - 0.5 * s),
               (cx - 1.3 * s, cy + 0.2 * s)], fill=GREEN)
    for dx in (-0.6, -0.1, 0.4):
        d.rectangle([cx + dx * s, cy + 0.5 * s, cx + (dx + 0.14) * s,
                     cy + 0.95 * s], fill=GREEN)


def _w_tricolor(d, cx, cy, s):
    d.rectangle([cx - 1.0 * s, cy - 0.7 * s, cx - 0.33 * s, cy + 0.7 * s],
                fill=WHITE)
    d.rectangle([cx - 0.33 * s, cy - 0.7 * s, cx + 0.33 * s, cy + 0.7 * s],
                fill=GOLD)
    d.rectangle([cx + 0.33 * s, cy - 0.7 * s, cx + 1.0 * s, cy + 0.7 * s],
                fill=SKY)


def _w_trident(d, cx, cy, s):
    for dx in (-0.6, 0.0, 0.6):
        d.line([(cx + dx * s, cy - 1.0 * s), (cx + dx * s, cy + 0.1 * s)],
               fill=GOLD, width=9)
        d.polygon([(cx + dx * s - 0.14 * s, cy - 1.0 * s),
                   (cx + dx * s + 0.14 * s, cy - 1.0 * s),
                   (cx + dx * s, cy - 0.65 * s)], fill=GOLD)
    d.line([(cx, cy + 0.1 * s), (cx, cy + 1.0 * s)], fill=GOLD, width=10)


def _w_trilateral(d, cx, cy, s):
    flag(d, cx - 0.85 * s, cy, 0.5 * s, WHITE)
    flag(d, cx, cy - 0.15 * s, 0.55 * s, GOLD)
    flag(d, cx + 0.85 * s, cy, 0.5 * s, SKY)


def _w_trilingual(d, cx, cy, s):
    speech(d, cx, cy - 0.1 * s, 0.9 * s)
    dots(d, cx, cy + 0.85 * s, 0.28 * s, 3)


def _w_trillion(d, cx, cy, s):
    coin(d, cx - 0.6 * s, cy - 0.35 * s, 0.5 * s)
    coin(d, cx + 0.6 * s, cy - 0.35 * s, 0.5 * s)
    coin(d, cx, cy + 0.5 * s, 0.5 * s)
    star(d, cx + 0.8 * s, cy - 0.8 * s, 0.3 * s)


def _w_trilogy(d, cx, cy, s):
    book(d, cx - 0.75 * s, cy, 0.6 * s)
    book(d, cx, cy - 0.15 * s, 0.65 * s, GOLD)
    book(d, cx + 0.75 * s, cy, 0.6 * s, SKY)


def _w_trimaran(d, cx, cy, s):
    boat(d, cx - 0.8 * s, cy + 0.1 * s, 0.5 * s)
    boat(d, cx, cy - 0.15 * s, 0.55 * s, SKY)
    boat(d, cx + 0.8 * s, cy + 0.1 * s, 0.5 * s)
    waves(d, cx, cy + 0.85 * s, 0.8 * s)


def _w_trimester(d, cx, cy, s):
    calendar(d, cx, cy, 0.9 * s)
    dots(d, cx, cy - 0.95 * s, 0.25 * s, 3)


def _w_triplane(d, cx, cy, s):
    plane(d, cx, cy, 0.85 * s)
    d.line([(cx - 0.9 * s, cy - 0.55 * s), (cx + 0.9 * s, cy - 0.55 * s)],
           fill=WHITE, width=8)
    d.line([(cx - 0.9 * s, cy + 0.35 * s), (cx + 0.9 * s, cy + 0.35 * s)],
           fill=WHITE, width=8)


def _w_triplet(d, cx, cy, s):
    figure(d, cx - 0.8 * s, cy + 0.15 * s, 0.55 * s, WHITE)
    figure(d, cx, cy, 0.6 * s, GOLD)
    figure(d, cx + 0.8 * s, cy + 0.15 * s, 0.55 * s, SKY)


def _w_triplex(d, cx, cy, s):
    for i, dy in enumerate((-0.65, 0.0, 0.65)):
        d.rectangle([cx - 0.8 * s, cy + dy * s - 0.28 * s,
                     cx + 0.8 * s, cy + dy * s + 0.28 * s],
                    outline=(WHITE, GOLD, SKY)[i], width=8)


def _w_tripod(d, cx, cy, s):
    photo(d, cx, cy - 0.55 * s, 0.65 * s)
    for dx in (-0.6, 0.0, 0.6):
        d.line([(cx, cy - 0.05 * s), (cx + dx * s, cy + 1.0 * s)],
               fill=WHITE, width=8)


def _w_trisect(d, cx, cy, s):
    d.ellipse([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
              outline=GOLD, width=9)
    for k in range(3):
        a = -math.pi / 2 + k * 2 * math.pi / 3
        d.line([(cx, cy), (cx + 0.85 * s * math.cos(a),
                           cy + 0.85 * s * math.sin(a))],
               fill=GOLD, width=8)


def _w_trivial(d, cx, cy, s):
    figure(d, cx - 0.3 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    d.ellipse([cx + 0.6 * s, cy - 0.7 * s, cx + 0.9 * s, cy - 0.4 * s],
              fill=SKY)


# ------------------------------------------------------------------ uni-
def _w_uniform(d, cx, cy, s):
    figure(d, cx, cy + 0.1 * s, 0.85 * s, WHITE)
    star(d, cx, cy - 0.35 * s, 0.35 * s, GOLD)


def _w_unicorn(d, cx, cy, s):
    d.ellipse([cx - 0.9 * s, cy - 0.2 * s, cx + 0.5 * s, cy + 0.5 * s],
              fill=WHITE)
    d.ellipse([cx + 0.35 * s, cy - 0.6 * s, cx + 0.95 * s, cy + 0.0 * s],
              fill=WHITE)
    d.polygon([(cx + 0.55 * s, cy - 0.6 * s), (cx + 0.75 * s, cy - 0.6 * s),
               (cx + 0.65 * s, cy - 1.15 * s)], fill=GOLD)
    for dx in (-0.7, -0.25, 0.2):
        d.rectangle([cx + dx * s, cy + 0.4 * s, cx + (dx + 0.13) * s,
                     cy + 0.95 * s], fill=WHITE)
    d.polygon([(cx - 0.9 * s, cy - 0.1 * s), (cx - 1.3 * s, cy - 0.45 * s),
               (cx - 1.25 * s, cy + 0.15 * s)], fill=WHITE)


def _w_unite(d, cx, cy, s):
    fig2(d, cx, cy, 0.85 * s)
    ring(d, cx, cy, 1.05 * s, GOLD, 9)


def _w_unicycle(d, cx, cy, s):
    wheel(d, cx, cy + 0.35 * s, 0.7 * s)
    figure(d, cx, cy - 0.55 * s, 0.6 * s, WHITE)


def _w_unify(d, cx, cy, s):
    box(d, cx - 0.7 * s, cy - 0.3 * s, 0.5 * s, SKY)
    box(d, cx + 0.7 * s, cy - 0.3 * s, 0.5 * s, WHITE)
    arrow_down(d, cx, cy + 0.1 * s, cy + 0.7 * s, GOLD, 8)
    box(d, cx, cy + 0.85 * s, 0.35 * s, GOLD)


def _w_union(d, cx, cy, s):
    ring(d, cx - 0.4 * s, cy, 0.6 * s, GOLD, 9)
    ring(d, cx + 0.4 * s, cy, 0.6 * s, WHITE, 9)


def _w_unique(d, cx, cy, s):
    star(d, cx, cy, 0.85 * s, GOLD)
    ring(d, cx, cy, 1.1 * s, SKY, 8)


def _w_unit(d, cx, cy, s):
    box(d, cx, cy, 0.85 * s)
    dots(d, cx, cy - 0.95 * s, 0.28 * s, 1)


def _w_universe(d, cx, cy, s):
    globe(d, cx, cy, 0.8 * s)
    star(d, cx - 0.85 * s, cy - 0.8 * s, 0.3 * s)
    star(d, cx + 0.85 * s, cy + 0.6 * s, 0.25 * s)
    star(d, cx + 0.8 * s, cy - 0.85 * s, 0.2 * s)


def _w_university(d, cx, cy, s):
    buildings(d, cx - 0.3 * s, cy - 0.1 * s, 0.8 * s)
    book(d, cx + 0.65 * s, cy + 0.55 * s, 0.45 * s)


def _w_unilateral(d, cx, cy, s):
    figure(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s, WHITE)
    arrow_right(d, cx + 0.1 * s, cx + 1.3 * s, cy - 0.5 * s, GOLD, 9)


def _w_unisex(d, cx, cy, s):
    figure(d, cx - 0.55 * s, cy, 0.7 * s, WHITE)
    figure(d, cx + 0.55 * s, cy, 0.7 * s, WHITE)


def _w_unison(d, cx, cy, s):
    fig2(d, cx, cy + 0.15 * s, 0.8 * s)
    music_note(d, cx, cy - 0.8 * s, 0.45 * s)


def _w_unidirectional(d, cx, cy, s):
    arrow_right(d, cx - 1.3 * s, cx + 1.3 * s, cy, GOLD, 12)


def _w_unidimensional(d, cx, cy, s):
    d.line([(cx - 1.3 * s, cy), (cx + 1.3 * s, cy)], fill=GOLD, width=10)
    d.ellipse([cx - 0.2 * s, cy - 0.2 * s, cx + 0.2 * s, cy + 0.2 * s],
              fill=WHITE)


def _w_unipolar(d, cx, cy, s):
    magnet(d, cx, cy, 0.9 * s)
    dots(d, cx, cy - 1.0 * s, 0.28 * s, 1)


def _w_univalve(d, cx, cy, s):
    d.pieslice([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.9 * s],
               180, 360, fill=SKY)
    d.line([(cx - 0.9 * s, cy), (cx + 0.9 * s, cy)], fill=SKY, width=9)
    d.ellipse([cx - 0.25 * s, cy - 0.35 * s, cx + 0.25 * s, cy + 0.15 * s],
              fill=GOLD)


def _w_universal(d, cx, cy, s):
    globe(d, cx, cy, 0.8 * s)
    ring(d, cx, cy, 1.05 * s, GOLD, 8)


def _w_unanimous(d, cx, cy, s):
    fig3(d, cx, cy - 0.1 * s, 0.8 * s)
    check(d, cx, cy + 0.9 * s, 0.35 * s)


def _w_unibody(d, cx, cy, s):
    car(d, cx, cy + 0.1 * s, 0.9 * s, WHITE)
    ring(d, cx, cy, 1.05 * s, GOLD, 8)


def _w_unicolor(d, cx, cy, s):
    d.ellipse([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.9 * s],
              fill=GOLD)


def _w_unilinear(d, cx, cy, s):
    d.line([(cx - 1.3 * s, cy), (cx + 1.3 * s, cy)], fill=WHITE, width=10)
    arrow_right(d, cx - 0.6 * s, cx + 1.3 * s, cy, GOLD, 8)


def _w_unilateralism(d, cx, cy, s):
    flag(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s, GOLD)
    arrow_right(d, cx + 0.2 * s, cx + 1.3 * s, cy - 0.6 * s, GOLD, 8)

# ------------------------------------------------------------------ prefix thumbnails
def _p_pre2_co(d, cx, cy, s):
    fig2(d, cx, cy - 0.1 * s, 0.95 * s)
    arrow_both(d, cx - 0.55 * s, cx + 0.55 * s, cy + 0.95 * s, GOLD, 9)


def _p_pre2_de(d, cx, cy, s):
    box(d, cx - 0.25 * s, cy + 0.25 * s, 0.7 * s)
    down_a(d, cx + 0.65 * s, cy - 0.35 * s, 0.5 * s)


def _p_pre2_en(d, cx, cy, s):
    in_a(d, cx, cy, s)


def _p_pre2_ex(d, cx, cy, s):
    out_a(d, cx, cy, s)


def _p_pre2_extra(d, cx, cy, s):
    box(d, cx - 0.25 * s, cy + 0.1 * s, 0.8 * s)
    star(d, cx + 0.75 * s, cy - 0.7 * s, 0.4 * s)


def _p_pre2_mis(d, cx, cy, s):
    redx(d, cx, cy, 0.95 * s)


def _p_pre2_with(d, cx, cy, s):
    fig2(d, cx, cy, 0.9 * s)
    arrow_left(d, cx - 0.35 * s, cx - 1.25 * s, cy - 0.85 * s, GOLD, 8)
    arrow_right(d, cx + 0.35 * s, cx + 1.25 * s, cy - 0.85 * s, GOLD, 8)


def _p_pre2_inter(d, cx, cy, s):
    fig2(d, cx, cy, 0.9 * s)
    arrow_both(d, cx - 0.6 * s, cx + 0.6 * s, cy - 0.95 * s, GOLD, 9)


def _p_pre2_micro(d, cx, cy, s):
    mag(d, cx - 0.1 * s, cy - 0.1 * s, 0.95 * s)
    d.ellipse([cx - 0.45 * s, cy - 0.45 * s, cx - 0.05 * s, cy - 0.05 * s],
              fill=SKY)


def _p_pre2_mono(d, cx, cy, s):
    figure(d, cx, cy + 0.1 * s, 0.9 * s, WHITE)
    dots(d, cx, cy - 0.95 * s, 0.3 * s, 1)


def _p_pre2_multi(d, cx, cy, s):
    dots(d, cx, cy - 0.35 * s, 0.42 * s, 5)
    star(d, cx, cy + 0.75 * s, 0.4 * s)


def _p_pre2_non(d, cx, cy, s):
    ring(d, cx, cy, 0.9 * s, WHITE, 10)
    redx(d, cx, cy, 0.65 * s)


def _p_pre2_post(d, cx, cy, s):
    clock(d, cx - 0.3 * s, cy, 0.85 * s)
    arrow_right(d, cx + 0.4 * s, cx + 1.3 * s, cy, GOLD, 9)


def _p_pre2_pro(d, cx, cy, s):
    arrow_right(d, cx - 1.2 * s, cx + 0.3 * s, cy - 0.2 * s, GOLD, 10)
    flag(d, cx + 0.7 * s, cy + 0.1 * s, 0.7 * s, WHITE)


def _p_pre2_semi(d, cx, cy, s):
    d.ellipse([cx - 0.95 * s, cy - 0.95 * s, cx + 0.95 * s, cy + 0.95 * s],
              outline=GOLD, width=10)
    half_disc(d, cx, cy, 0.95 * s)


def _p_pre2_sub(d, cx, cy, s):
    uline(d, cx, cy - 0.8 * s, 1.1 * s)
    box(d, cx, cy + 0.35 * s, 0.7 * s)


def _p_pre2_tele(d, cx, cy, s):
    waves(d, cx - 0.25 * s, cy + 0.15 * s, 0.85 * s, SKY, 3, 8)
    star(d, cx + 0.8 * s, cy - 0.75 * s, 0.35 * s)


def _p_pre2_trans(d, cx, cy, s):
    across(d, cx, cy, 1.1 * s)
    d.ellipse([cx - 0.2 * s, cy - 0.2 * s, cx + 0.2 * s, cy + 0.2 * s],
              fill=WHITE)


def _p_pre2_tri(d, cx, cy, s):
    d.polygon([(cx, cy - 0.85 * s), (cx + 0.85 * s, cy + 0.65 * s),
               (cx - 0.85 * s, cy + 0.65 * s)], outline=GOLD, width=10)
    dots(d, cx, cy + 1.0 * s, 0.26 * s, 3)


def _p_pre2_uni(d, cx, cy, s):
    ring(d, cx, cy, 0.95 * s, GOLD, 10)
    d.ellipse([cx - 0.25 * s, cy - 0.25 * s, cx + 0.25 * s, cy + 0.25 * s],
              fill=GOLD)


PICTOS = {
    # co- (20)
    'cooperate': _w_cooperate, 'coexist': _w_coexist,
    'copilot': _w_copilot, 'coauthor': _w_coauthor,
    'co-founder': _w_co_founder, 'connect': _w_connect,
    'collect': _w_collect, 'combine': _w_combine,
    'contact': _w_contact, 'concert': _w_concert,
    'construct': _w_construct, 'compose': _w_compose,
    'compress': _w_compress, 'concentrate': _w_concentrate,
    'converge': _w_converge, 'collaborate': _w_collaborate,
    'collapse': _w_collapse, 'collide': _w_collide,
    'compact': _w_compact, 'company': _w_company,
    # de- (20)
    'delete': _w_delete, 'defrost': _w_defrost,
    'dehydrate': _w_dehydrate, 'deforest': _w_deforest,
    'decode': _w_decode, 'debug': _w_debug,
    'deactivate': _w_deactivate, 'detox': _w_detox,
    'decelerate': _w_decelerate, 'descend': _w_descend,
    'decline': _w_decline, 'depress': _w_depress,
    'detach': _w_detach, 'defend': _w_defend,
    'delay': _w_delay, 'detect': _w_detect,
    'defect': _w_defect, 'deflate': _w_deflate,
    'derail': _w_derail, 'deduct': _w_deduct,
    # en- (20)
    'enable': _w_enable, 'enrich': _w_enrich,
    'enlarge': _w_enlarge, 'ensure': _w_ensure,
    'endanger': _w_endanger, 'encode': _w_encode,
    'encircle': _w_encircle, 'enclose': _w_enclose,
    'embed': _w_embed, 'empower': _w_empower,
    'employ': _w_employ, 'embrace': _w_embrace,
    'entitle': _w_entitle, 'endear': _w_endear,
    'enlist': _w_enlist, 'entangle': _w_entangle,
    'engulf': _w_engulf, 'enrage': _w_enrage,
    'engrave': _w_engrave, 'enact': _w_enact,
    # ex- (20)
    'exit': _w_exit, 'expand': _w_expand,
    'extend': _w_extend, 'extract': _w_extract,
    'exclude': _w_exclude, 'explode': _w_explode,
    'expose': _w_expose, 'exhale': _w_exhale,
    'exhaust': _w_exhaust, 'exile': _w_exile,
    'expel': _w_expel, 'exhibit': _w_exhibit,
    'expandable': _w_expandable, 'excrete': _w_excrete,
    'extinguish': _w_extinguish, 'exhume': _w_exhume,
    'exterior': _w_exterior, 'exodus': _w_exodus,
    'exfoliate': _w_exfoliate, 'extricate': _w_extricate,
    # extra- (10)
    'extraordinary': _w_extraordinary,
    'extracurricular': _w_extracurricular,
    'extramarital': _w_extramarital,
    'extraterrestrial': _w_extraterrestrial,
    'extrovert': _w_extrovert, 'extravagant': _w_extravagant,
    'extrapolate': _w_extrapolate, 'extroverted': _w_extroverted,
    'extravagance': _w_extravagance, 'extrasensory': _w_extrasensory,
    # mis- (20)
    'misuse': _w_misuse, 'misplace': _w_misplace,
    'misspell': _w_misspell, 'misread': _w_misread,
    'misjudge': _w_misjudge, 'misfortune': _w_misfortune,
    'mistrust': _w_mistrust, 'misinform': _w_misinform,
    'misinterpret': _w_misinterpret, 'misbehave': _w_misbehave,
    'miscalculate': _w_miscalculate, 'misprint': _w_misprint,
    'mismatch': _w_mismatch, 'mismanage': _w_mismanage,
    'misdirect': _w_misdirect, 'misquote': _w_misquote,
    'mishear': _w_mishear, 'miscount': _w_miscount,
    'misstep': _w_misstep, 'misspend': _w_misspend,
    # with- (3)
    'withdraw': _w_withdraw, 'withstand': _w_withstand,
    'withdrawable': _w_withdrawable,
    # inter- (10)
    'intercom': _w_intercom, 'interdisciplinary': _w_interdisciplinary,
    'intergenerational': _w_intergenerational,
    'intermarriage': _w_intermarriage, 'intermingle': _w_intermingle,
    'interpersonal': _w_interpersonal, 'interplay': _w_interplay,
    'interpose': _w_interpose, 'interpret': _w_interpret,
    'intervene': _w_intervene,
    # micro- (22)
    'microwave': _w_microwave, 'microscope': _w_microscope,
    'microphone': _w_microphone, 'microchip': _w_microchip,
    'microorganism': _w_microorganism, 'microbus': _w_microbus,
    'microcar': _w_microcar, 'microcomputer': _w_microcomputer,
    'microclimate': _w_microclimate, 'microeconomy': _w_microeconomy,
    'microfilm': _w_microfilm, 'microfiber': _w_microfiber,
    'microplastic': _w_microplastic, 'micrometer': _w_micrometer,
    'microsecond': _w_microsecond, 'microsurgery': _w_microsurgery,
    'microbrewery': _w_microbrewery, 'microblog': _w_microblog,
    'microbusiness': _w_microbusiness, 'microcamera': _w_microcamera,
    'microdrone': _w_microdrone, 'microSD': _w_microSD,
    # mono- (22)
    'monorail': _w_monorail, 'monotone': _w_monotone,
    'monologue': _w_monologue, 'monochrome': _w_monochrome,
    'monolingual': _w_monolingual, 'monopoly': _w_monopoly,
    'monotheism': _w_monotheism, 'monarch': _w_monarch,
    'monarchy': _w_monarchy, 'monocle': _w_monocle,
    'monopod': _w_monopod, 'monosyllable': _w_monosyllable,
    'monogamy': _w_monogamy, 'monogram': _w_monogram,
    'monolith': _w_monolith, 'monopsony': _w_monopsony,
    'monosaccharide': _w_monosaccharide, 'monoxide': _w_monoxide,
    'monophonic': _w_monophonic, 'monopole': _w_monopole,
    'monoculture': _w_monoculture, 'monomania': _w_monomania,
    # multi- (22)
    'multilingual': _w_multilingual, 'multipurpose': _w_multipurpose,
    'multiply': _w_multiply, 'multicolor': _w_multicolor,
    'multimedia': _w_multimedia, 'multinational': _w_multinational,
    'multitask': _w_multitask, 'multimillionaire': _w_multimillionaire,
    'multistory': _w_multistory, 'multilateral': _w_multilateral,
    'multicultural': _w_multicultural, 'multifaceted': _w_multifaceted,
    'multivitamin': _w_multivitamin, 'multisport': _w_multisport,
    'multicellular': _w_multicellular,
    'multidirectional': _w_multidirectional,
    'multidimensional': _w_multidimensional,
    'multigenerational': _w_multigenerational,
    'multichannel': _w_multichannel, 'multistage': _w_multistage,
    'multiband': _w_multiband, 'multitude': _w_multitude,
    # non- (23)
    'nonsense': _w_nonsense, 'nonprofit': _w_nonprofit,
    'nonstop': _w_nonstop, 'nonfiction': _w_nonfiction,
    'nonsmoking': _w_nonsmoking, 'nonalcoholic': _w_nonalcoholic,
    'nonverbal': _w_nonverbal, 'nonnative': _w_nonnative,
    'nonviolent': _w_nonviolent, 'nonrenewable': _w_nonrenewable,
    'nonstick': _w_nonstick, 'nonfat': _w_nonfat,
    'nondairy': _w_nondairy, 'nongovernmental': _w_nongovernmental,
    'nonstandard': _w_nonstandard, 'nonexistent': _w_nonexistent,
    'nonmember': _w_nonmember, 'nonpayment': _w_nonpayment,
    'nonconductor': _w_nonconductor, 'nonessential': _w_nonessential,
    'noncommercial': _w_noncommercial, 'nonbinding': _w_nonbinding,
    'nontoxic': _w_nontoxic,
    # post- (19)
    'postpone': _w_postpone, 'postgame': _w_postgame,
    'postwar': _w_postwar, 'postscript': _w_postscript,
    'postgraduate': _w_postgraduate, 'postmortem': _w_postmortem,
    'postpartum': _w_postpartum, 'postdate': _w_postdate,
    'postseason': _w_postseason, 'postelection': _w_postelection,
    'postindustrial': _w_postindustrial, 'postmodern': _w_postmodern,
    'postnatal': _w_postnatal, 'postoperative': _w_postoperative,
    'postdoctoral': _w_postdoctoral, 'postnuptial': _w_postnuptial,
    'postcolonial': _w_postcolonial, 'posttest': _w_posttest,
    'postprandial': _w_postprandial,
    # pro- (6)
    'profuse': _w_profuse, 'proliferate': _w_proliferate,
    'pronounce': _w_pronounce, 'prosecute': _w_prosecute,
    'proverb': _w_proverb, 'provoke': _w_provoke,
    # semi- (22)
    'semicircle': _w_semicircle, 'semifinal': _w_semifinal,
    'semicolon': _w_semicolon, 'semiannual': _w_semiannual,
    'semi-automatic': _w_semi_automatic,
    'semiconductor': _w_semiconductor,
    'semiconscious': _w_semiconscious,
    'semi-detached': _w_semi_detached,
    'semidarkness': _w_semidarkness, 'semidesert': _w_semidesert,
    'semi-dry': _w_semi_dry, 'semi-formal': _w_semi_formal,
    'semi-gloss': _w_semi_gloss, 'semiliquid': _w_semiliquid,
    'semimonthly': _w_semimonthly, 'semiofficial': _w_semiofficial,
    'semipermanent': _w_semipermanent,
    'semi-precious': _w_semi_precious,
    'semiprivate': _w_semiprivate,
    'semiprofessional': _w_semiprofessional,
    'semi-retired': _w_semi_retired, 'semisweet': _w_semisweet,
    # sub- (23)
    'subway': _w_subway, 'submarine': _w_submarine,
    'subtitle': _w_subtitle, 'subcommittee': _w_subcommittee,
    'subcontinent': _w_subcontinent, 'subculture': _w_subculture,
    'subdivide': _w_subdivide, 'subdue': _w_subdue,
    'subfloor': _w_subfloor, 'subheading': _w_subheading,
    'subject': _w_subject, 'submerge': _w_submerge,
    'submission': _w_submission, 'submit': _w_submit,
    'subordinate': _w_subordinate, 'subscribe': _w_subscribe,
    'subscript': _w_subscript, 'subsoil': _w_subsoil,
    'subspecies': _w_subspecies, 'subtract': _w_subtract,
    'suburb': _w_suburb, 'subzero': _w_subzero,
    'substandard': _w_substandard,
    # tele- (21)
    'telescope': _w_telescope, 'telegram': _w_telegram,
    'telegraph': _w_telegraph, 'telecast': _w_telecast,
    'teleconference': _w_teleconference, 'telepathy': _w_telepathy,
    'telephoto': _w_telephoto, 'teleplay': _w_teleplay,
    'teleprompter': _w_teleprompter, 'telesales': _w_telesales,
    'teletext': _w_teletext, 'telework': _w_telework,
    'telemedicine': _w_telemedicine, 'telemarketing': _w_telemarketing,
    'teleprinter': _w_teleprinter, 'telethon': _w_telethon,
    'telegenic': _w_telegenic, 'telekinesis': _w_telekinesis,
    'telemetry': _w_telemetry, 'telecourse': _w_telecourse,
    'televiewer': _w_televiewer,
    # trans- (22)
    'transfer': _w_transfer, 'translate': _w_translate,
    'transport': _w_transport, 'transatlantic': _w_transatlantic,
    'transcontinental': _w_transcontinental,
    'transform': _w_transform, 'transfusion': _w_transfusion,
    'transit': _w_transit, 'transition': _w_transition,
    'transmit': _w_transmit, 'transparent': _w_transparent,
    'transplant': _w_transplant, 'transcribe': _w_transcribe,
    'transfuse': _w_transfuse, 'transgress': _w_transgress,
    'transient': _w_transient, 'transmute': _w_transmute,
    'transnational': _w_transnational,
    'transoceanic': _w_transoceanic, 'transship': _w_transship,
    'transverse': _w_transverse, 'transcend': _w_transcend,
    # tri- (19)
    'triangle': _w_triangle, 'tricycle': _w_tricycle,
    'trio': _w_trio, 'triathlon': _w_triathlon,
    'triceratops': _w_triceratops, 'tricolor': _w_tricolor,
    'trident': _w_trident, 'trilateral': _w_trilateral,
    'trilingual': _w_trilingual, 'trillion': _w_trillion,
    'trilogy': _w_trilogy, 'trimaran': _w_trimaran,
    'trimester': _w_trimester, 'triplane': _w_triplane,
    'triplet': _w_triplet, 'triplex': _w_triplex,
    'tripod': _w_tripod, 'trisect': _w_trisect,
    'trivial': _w_trivial,
    # uni- (23)
    'uniform': _w_uniform, 'unicorn': _w_unicorn,
    'unite': _w_unite, 'unicycle': _w_unicycle,
    'unify': _w_unify, 'union': _w_union,
    'unique': _w_unique, 'unit': _w_unit,
    'universe': _w_universe, 'university': _w_university,
    'unilateral': _w_unilateral, 'unisex': _w_unisex,
    'unison': _w_unison, 'unidirectional': _w_unidirectional,
    'unidimensional': _w_unidimensional, 'unipolar': _w_unipolar,
    'univalve': _w_univalve, 'universal': _w_universal,
    'unanimous': _w_unanimous, 'unibody': _w_unibody,
    'unicolor': _w_unicolor, 'unilinear': _w_unilinear,
    'unilateralism': _w_unilateralism,
    # prefix thumbnails (20)
    'prefix-pre2-co': _p_pre2_co, 'prefix-pre2-de': _p_pre2_de,
    'prefix-pre2-en': _p_pre2_en, 'prefix-pre2-ex': _p_pre2_ex,
    'prefix-pre2-extra': _p_pre2_extra, 'prefix-pre2-mis': _p_pre2_mis,
    'prefix-pre2-with': _p_pre2_with,
    'prefix-pre2-inter': _p_pre2_inter,
    'prefix-pre2-micro': _p_pre2_micro,
    'prefix-pre2-mono': _p_pre2_mono,
    'prefix-pre2-multi': _p_pre2_multi,
    'prefix-pre2-non': _p_pre2_non, 'prefix-pre2-post': _p_pre2_post,
    'prefix-pre2-pro': _p_pre2_pro, 'prefix-pre2-semi': _p_pre2_semi,
    'prefix-pre2-sub': _p_pre2_sub, 'prefix-pre2-tele': _p_pre2_tele,
    'prefix-pre2-trans': _p_pre2_trans,
    'prefix-pre2-tri': _p_pre2_tri, 'prefix-pre2-uni': _p_pre2_uni,
}
