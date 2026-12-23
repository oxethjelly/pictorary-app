#!/usr/bin/env python3
"""Pictograms for Pictorary v1.8.0 — Batch 4 prefixes cent-, deca-,
penta-, quadri- (Group C: 69 words + 4 thumbnails).

Style: same flat pictogram style as picto_v16_ab_ad_bene_contra
(navy + gold/white/sky/red/green/orange, faceless, no busy
background). Reuses picto_v12's helpers and the video module's
primitives (P.*). Text inside pictures is numbers / unit symbols
only (digits are the core of the meaning for these number
prefixes: cent- 100, deca- 10, penta- 5, quadri- 4).
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
the star() helper is not imported; small gold dots / plus marks
are used as accents instead. Exception: pentagram / pentacle are
drawn as the five-pointed-star FIGURE itself, which is the meaning
of the word (the user decision bans difficulty stars, not the
pentagram shape).

Meanings follow tools/batch4-run3-clean.json (cent- 11, deca- 17,
penta- 19, quadri- 22 words) with tools/batch4-run3-decisions.md
applied:
- DROPS respected (not drawn): the 8 words overlapping the 3級
  cent pack (centipede, centennial, centurion, centigrade,
  centuple, bicentennial, centigram, centiliter) and the 15
  non-words / spelling variants (centum, centifold, centuple-fold,
  centigramme, decametre, decalitre, decagramme, decarchy-rule,
  decatyl, decad, pentapody, pentacost, pentasphere,
  pentagonal-prism, quadrienniality).
- FIXES applied: pentacle = 「五芒星の護符」 (not the bare figure,
  which stays pentagram); pentaglot = 「五か国語の本」;
  centurionship (hyphen removed); quadriliteral example typo fixed.
- centenarian was promoted from added to video in data.json
  (v1.8.0); it is drawn like any other word here (one pictogram).
- Note-driven pictures: words marked 「絵にしにくい」 in the
  clean JSON are drawn as symbolic core-meaning pictures
  (see comments): centillion, centumvir, centenarianism,
  centurionship, decalogue, decasyllable, decarchy, decennial,
  pentameter, pentatonic, pentarchy, pentamerous, pentoxide,
  quadrillion, quadripartite, quadriennial, quadrivalent,
  quadriliteral, quadrisyllable, quadrivium, quadriphonic,
  quadripolar, quadrille, quadriplegic.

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


def _ring_dot(d, cx, cy, r, color=GOLD, w=6):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=w)


def _plus(d, cx, cy, s, color=GOLD, w=10):
    d.line([(cx - 0.5 * s, cy), (cx + 0.5 * s, cy)], fill=color, width=w)
    d.line([(cx, cy - 0.5 * s), (cx, cy + 0.5 * s)], fill=color, width=w)


def _bubble(d, cx, cy, s, color=WHITE):
    d.ellipse([cx - 0.55 * s, cy - 0.45 * s, cx + 0.55 * s, cy + 0.45 * s],
              outline=color, width=6)
    d.polygon([(cx - 0.3 * s, cy + 0.35 * s), (cx - 0.55 * s, cy + 0.8 * s),
               (cx + 0.05 * s, cy + 0.42 * s)], outline=color, width=5)


def _ngon_pts(cx, cy, r, n, rot=-math.pi / 2):
    return [(cx + r * math.cos(rot + 2 * math.pi * i / n),
             cy + r * math.sin(rot + 2 * math.pi * i / n))
            for i in range(n)]


def _ngon(d, cx, cy, r, n, color, w=10, fill=None):
    """Regular n-gon: outline only, or filled with outline."""
    pts = _ngon_pts(cx, cy, r, n)
    if fill is not None:
        d.polygon(pts, fill=fill, outline=color, width=w)
    else:
        d.line(pts + [pts[0]], fill=color, width=w, joint='curve')


def _pentagram(d, cx, cy, r, color=GOLD, w=10):
    """Five-pointed star figure (the meaning of pentagram/pentacle)."""
    pts = _ngon_pts(cx, cy, r, 5)
    seq = [pts[i] for i in (0, 2, 4, 1, 3, 0)]
    d.line(seq, fill=color, width=w, joint='curve')


def _flower_n(d, cx, cy, s, n, petal=RED):
    """Flat flower with n petals around a gold centre."""
    d.line([(cx, cy + 0.1 * s), (cx, cy + 1.0 * s)], fill=GREEN, width=7)
    d.ellipse([cx - 0.45 * s, cy + 0.5 * s, cx - 0.05 * s, cy + 0.75 * s],
              fill=GREEN)
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * i / n
        px = cx + 0.5 * s * math.cos(a)
        py = cy - 0.35 * s + 0.5 * s * math.sin(a)
        d.ellipse([px - 0.26 * s, py - 0.26 * s,
                   px + 0.26 * s, py + 0.26 * s], fill=petal)
    d.ellipse([cx - 0.25 * s, cy - 0.6 * s, cx + 0.25 * s, cy - 0.1 * s],
              fill=GOLD)


def _temple(d, cx, cy, s, ncols, color=WHITE):
    """Greek temple front with ncols columns."""
    d.polygon([(cx - 1.1 * s, cy - 0.75 * s), (cx + 1.1 * s, cy - 0.75 * s),
               (cx, cy - 1.05 * s)], fill=GOLD)
    x0, x1 = cx - 0.95 * s, cx + 0.95 * s
    for i in range(ncols):
        x = x0 + (x1 - x0) * i / (ncols - 1) if ncols > 1 else cx
        d.line([(x, cy - 0.7 * s), (x, cy + 0.6 * s)], fill=color, width=10)
    d.line([(cx - 1.1 * s, cy + 0.7 * s), (cx + 1.1 * s, cy + 0.7 * s)],
           fill=color, width=10)
    d.line([(cx - 1.1 * s, cy + 0.9 * s), (cx + 1.1 * s, cy + 0.9 * s)],
           fill=GOLD, width=8)


def _polyhedron(d, cx, cy, s, n, color=GOLD, inner=SKY):
    """Faceted solid: outer n-gon + facet lines to a small inner n-gon."""
    pts = _ngon_pts(cx, cy, 0.9 * s, n)
    d.line(pts + [pts[0]], fill=color, width=9, joint='curve')
    inner_pts = _ngon_pts(cx, cy, 0.35 * s, n, rot=-math.pi / 2 + math.pi / n)
    d.line(inner_pts + [inner_pts[0]], fill=inner, width=6, joint='curve')
    for p, q in zip(pts, inner_pts):
        d.line([p, q], fill=inner, width=5)


def _crab(d, cx, cy, s):
    """Ten-legged crab: body + 5 legs per side + 2 claws."""
    d.ellipse([cx - 0.6 * s, cy - 0.35 * s, cx + 0.6 * s, cy + 0.35 * s],
              fill=ORANGE)
    _dot(d, cx - 0.25 * s, cy - 0.45 * s, 0.08 * s, WHITE)
    _dot(d, cx + 0.25 * s, cy - 0.45 * s, 0.08 * s, WHITE)
    for side in (-1, 1):
        for i in range(5):
            y = cy + (-0.25 + i * 0.13) * s
            d.line([(cx + side * 0.55 * s, y),
                    (cx + side * 1.05 * s, y + 0.15 * s)],
                   fill=ORANGE, width=7)
    d.ellipse([cx - 1.15 * s, cy - 0.75 * s, cx - 0.75 * s, cy - 0.35 * s],
              fill=ORANGE)
    d.ellipse([cx + 0.75 * s, cy - 0.75 * s, cx + 1.15 * s, cy - 0.35 * s],
              fill=ORANGE)


def _hand5(d, cx, cy, s):
    """Open hand with five fingers."""
    for i in range(5):
        x = cx + (-0.4 + i * 0.2) * s
        h = (0.55 if i == 0 else 0.8) * s
        d.rounded_rectangle([x - 0.09 * s, cy - h, x + 0.09 * s, cy - 0.1 * s],
                            radius=int(0.09 * s), fill=WHITE)
    d.rounded_rectangle([cx - 0.5 * s, cy - 0.2 * s, cx + 0.5 * s,
                         cy + 0.7 * s], radius=int(0.2 * s), fill=WHITE)


# ------------------------------------------------------------------ cent- added
def _w_centenarian(d, cx, cy, s):
    # a person who lived 100 years: figure under a big 100
    txt(d, cx, cy - 0.75 * s, '100', 95, GOLD)
    figure(d, cx, cy + 0.35 * s, 0.75 * s, WHITE)
    _smile(d, cx, cy + 0.35 * s, 0.75 * s)
    heart(d, cx + 0.95 * s, cy + 0.6 * s, 0.25 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_centime(d, cx, cy, s):
    # a hundredth of a franc: gold coin marked 1/100
    coin(d, cx - 0.1 * s, cy - 0.1 * s, 0.8 * s)
    txt(d, cx - 0.1 * s, cy - 0.1 * s, '1/100', 52, NAVY)
    coin(d, cx + 0.85 * s, cy + 0.7 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_centavo(d, cx, cy, s):
    # a hundredth of a peso/real: sky coin marked 100, small gold coin
    coin(d, cx - 0.15 * s, cy - 0.1 * s, 0.8 * s, SKY)
    txt(d, cx - 0.15 * s, cy - 0.1 * s, '100', 72, NAVY)
    coin(d, cx + 0.85 * s, cy + 0.65 * s, 0.32 * s)
    d.line([(cx - 1.0 * s, cy + 0.95 * s), (cx + 1.0 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_centillion(d, cx, cy, s):
    # symbolic: 10 to the 303rd power, a number too big to write
    txt(d, cx - 0.25 * s, cy - 0.15 * s, '10', 120, GOLD)
    txt(d, cx + 0.55 * s, cy - 0.65 * s, '303', 48, SKY)
    _dot(d, cx - 0.95 * s, cy + 0.65 * s, 0.08 * s, WHITE)
    _dot(d, cx - 0.6 * s, cy + 0.75 * s, 0.08 * s, GOLD)
    _dot(d, cx - 0.25 * s, cy + 0.65 * s, 0.08 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.6 * s, 0.08 * s, WHITE)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_tercentenary(d, cx, cy, s):
    # 300th anniversary festival: calendar + 300 + flag
    txt(d, cx, cy - 0.75 * s, '300', 80, GOLD)
    calendar(d, cx - 0.3 * s, cy + 0.25 * s, 0.7 * s)
    flag(d, cx + 0.85 * s, cy - 0.15 * s, 0.55 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_centimo(d, cx, cy, s):
    # a hundredth of a peseta: white coin marked 1/100, gold coin pair
    coin(d, cx - 0.25 * s, cy - 0.1 * s, 0.75 * s, WHITE)
    txt(d, cx - 0.25 * s, cy - 0.1 * s, '1/100', 48, NAVY)
    coin(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s)
    arrow_right(d, cx - 0.9 * s, cx - 0.1 * s, cy - 0.9 * s, SKY, w=6)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_centumvir(d, cx, cy, s):
    # symbolic: one of a hundred Roman judges — group + 100
    txt(d, cx, cy - 0.8 * s, '100', 80, GOLD)
    fig3(d, cx, cy + 0.35 * s, 0.65 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_centenarianism(d, cx, cy, s):
    # symbolic: the state of living to 100 — figure + 100 + heart + sun
    txt(d, cx, cy - 0.8 * s, '100', 80, GOLD)
    figure(d, cx - 0.25 * s, cy + 0.35 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.35 * s, 0.7 * s)
    heart(d, cx + 0.75 * s, cy - 0.1 * s, 0.35 * s, RED)
    sun(d, cx + 0.9 * s, cy - 0.8 * s, 0.28 * s)
    sprout(d, cx - 0.95 * s, cy + 0.65 * s, 0.35 * s)


def _w_centifolious(d, cx, cy, s):
    # hundred-leaved rose: big rose with many leaves + 100
    txt(d, cx, cy - 0.85 * s, '100', 70, GOLD)
    d.line([(cx, cy - 0.15 * s), (cx, cy + 1.0 * s)], fill=GREEN, width=7)
    for dx, dy in ((-0.5, 0.35), (0.5, 0.35), (-0.55, 0.65), (0.55, 0.65)):
        d.ellipse([cx + (dx - 0.22) * s, cy + (dy - 0.12) * s,
                   cx + (dx + 0.22) * s, cy + (dy + 0.12) * s], fill=GREEN)
    for dx, dy in ((0.0, -0.55), (0.52, -0.17), (0.32, 0.44),
                   (-0.32, 0.44), (-0.52, -0.17)):
        d.ellipse([cx + (dx - 0.3) * s, cy - 0.45 * s + (dy - 0.3) * s,
                   cx + (dx + 0.3) * s, cy - 0.45 * s + (dy + 0.3) * s],
                  fill=RED)
    d.ellipse([cx - 0.22 * s, cy - 0.67 * s, cx + 0.22 * s, cy - 0.23 * s],
              fill=GOLD)


def _w_centenier(d, cx, cy, s):
    # captain of a hundred: figure + shield + 100
    txt(d, cx, cy - 0.8 * s, '100', 75, GOLD)
    figure(d, cx - 0.35 * s, cy + 0.35 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.35 * s, cy + 0.35 * s, 0.7 * s)
    shield(d, cx + 0.65 * s, cy + 0.25 * s, 0.55 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_centurionship(d, cx, cy, s):
    # symbolic: the office of a centurion — figure + shield + record
    figure(d, cx - 0.4 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.3 * s, 0.7 * s)
    shield(d, cx + 0.5 * s, cy - 0.35 * s, 0.55 * s, GOLD)
    doc(d, cx + 0.75 * s, cy + 0.6 * s, 0.4 * s, SKY)
    check(d, cx - 0.95 * s, cy - 0.7 * s, 0.3 * s)
    txt(d, cx - 0.95 * s, cy + 0.75 * s, '100', 40, GOLD)

# ------------------------------------------------------------------ deca- video
def _w_decade(d, cx, cy, s):
    # ten years: calendar + 10 + arrow across the years
    txt(d, cx, cy - 0.8 * s, '10', 80, GOLD)
    calendar(d, cx - 0.25 * s, cy + 0.25 * s, 0.7 * s)
    arrow_both(d, cx - 1.0 * s, cx + 1.0 * s, cy + 0.9 * s, GOLD, w=6)
    _dot(d, cx + 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_decathlon(d, cx, cy, s):
    # ten events: athlete + trophy + 10
    figure(d, cx - 0.5 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.3 * s, 0.7 * s)
    trophy(d, cx + 0.6 * s, cy - 0.1 * s, 0.65 * s)
    txt(d, cx + 0.85 * s, cy - 0.85 * s, '10', 48, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_decagon(d, cx, cy, s):
    # ten-sided figure: gold decagon + inner sky decagon
    _ngon(d, cx, cy, 0.95 * s, 10, GOLD, w=10)
    _ngon(d, cx, cy, 0.5 * s, 10, SKY, w=6)
    _dot(d, cx, cy, 0.1 * s, GOLD)


# ------------------------------------------------------------------ deca- added
def _w_decameter(d, cx, cy, s):
    # ten metres: ruler + 10m
    ruler(d, cx - 0.2 * s, cy - 0.1 * s, 0.85 * s)
    txt(d, cx + 0.25 * s, cy + 0.75 * s, '10m', 62, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_decaliter(d, cx, cy, s):
    # ten litres: bottle + 10L
    bottle(d, cx - 0.25 * s, cy - 0.05 * s, 0.85 * s)
    txt(d, cx + 0.55 * s, cy + 0.7 * s, '10L', 62, GOLD)
    drop(d, cx + 0.9 * s, cy - 0.75 * s, 0.25 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_decagram(d, cx, cy, s):
    # ten grams: scales + 10g
    scale(d, cx - 0.15 * s, cy - 0.05 * s, 0.85 * s)
    txt(d, cx + 0.55 * s, cy + 0.75 * s, '10g', 62, GOLD)
    coin(d, cx + 0.9 * s, cy - 0.7 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_decahedron(d, cx, cy, s):
    # ten-faced solid: faceted hexagon-like solid
    _polyhedron(d, cx, cy, s, 6, GOLD, SKY)
    txt(d, cx + 0.95 * s, cy - 0.85 * s, '10', 42, GOLD)


def _w_decapod(d, cx, cy, s):
    # ten-footed animal: crab with ten legs
    _crab(d, cx, cy - 0.1 * s, 0.85 * s)
    txt(d, cx + 0.95 * s, cy - 0.85 * s, '10', 42, GOLD)
    waves(d, cx, cy + 0.95 * s, 0.5 * s, SKY, n=2, w=5)


def _w_decalogue(d, cx, cy, s):
    # symbolic: the Ten Commandments — two stone tablets + 10
    txt(d, cx, cy - 0.9 * s, '10', 62, GOLD)
    for dx in (-0.5, 0.5):
        d.rounded_rectangle([cx + (dx - 0.42) * s, cy - 0.55 * s,
                             cx + (dx + 0.42) * s, cy + 0.85 * s],
                            radius=int(0.15 * s), fill=WHITE)
        for j in range(3):
            y = cy + (-0.2 + j * 0.4) * s
            d.line([(cx + (dx - 0.25) * s, y),
                    (cx + (dx + 0.25) * s, y)], fill=NAVY, width=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_decasyllable(d, cx, cy, s):
    # symbolic: a verse line of ten syllables — book + ten beats
    book(d, cx - 0.15 * s, cy - 0.35 * s, 0.7 * s)
    music_note(d, cx + 0.85 * s, cy - 0.7 * s, 0.4 * s)
    for i in range(10):
        x = cx + (-0.9 + i * 0.2) * s
        _dot(d, x, cy + 0.55 * s, 0.08 * s, GOLD if i % 2 == 0 else SKY)
    d.line([(cx - 1.0 * s, cy + 0.85 * s), (cx + 1.0 * s, cy + 0.85 * s)],
           fill=WHITE, width=5)


def _w_decarchy(d, cx, cy, s):
    # symbolic: rule by ten — ten heads in two rows over a city
    for row in range(2):
        for i in range(5):
            x = cx + (-0.8 + i * 0.4) * s
            y = cy + (-0.45 + row * 0.5) * s
            d.ellipse([x - 0.15 * s, y - 0.15 * s, x + 0.15 * s,
                       y + 0.15 * s], fill=WHITE)
    buildings(d, cx, cy + 0.75 * s, 0.45 * s)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_decastyle(d, cx, cy, s):
    # temple front with ten columns
    _temple(d, cx, cy, s, 10)
    _dot(d, cx + 1.05 * s, cy - 0.85 * s, 0.08 * s, GOLD)


def _w_decennial(d, cx, cy, s):
    # symbolic: every ten years — calendar + 10 + return arrow
    txt(d, cx, cy - 0.8 * s, '10', 80, GOLD)
    calendar(d, cx - 0.25 * s, cy + 0.25 * s, 0.7 * s)
    d.arc([cx + 0.45 * s, cy - 0.95 * s, cx + 1.15 * s, cy - 0.25 * s],
          start=200, end=20, fill=SKY, width=6)
    d.polygon([(cx + 0.5 * s, cy - 0.95 * s), (cx + 0.75 * s, cy - 0.7 * s),
               (cx + 0.45 * s, cy - 0.6 * s)], fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_decahedral(d, cx, cy, s):
    # ten-faced (adjective): sky faceted solid
    _polyhedron(d, cx, cy, s, 6, SKY, WHITE)
    txt(d, cx + 0.95 * s, cy - 0.85 * s, '10', 42, SKY)


def _w_decagonal(d, cx, cy, s):
    # ten-sided (adjective): decagon outline + check
    _ngon(d, cx, cy, 0.9 * s, 10, GOLD, w=10)
    _ngon(d, cx, cy, 0.55 * s, 10, WHITE, w=6)
    check(d, cx + 0.95 * s, cy - 0.85 * s, 0.3 * s)


def _w_decapetalous(d, cx, cy, s):
    # flower with ten petals
    _flower_n(d, cx, cy, s, 10, RED)
    txt(d, cx + 1.0 * s, cy - 0.85 * s, '10', 42, GOLD)


def _w_decachord(d, cx, cy, s):
    # ten-stringed instrument: lyre with ten strings
    d.line([(cx - 0.7 * s, cy - 0.2 * s), (cx - 0.7 * s, cy - 0.9 * s)],
           fill=GOLD, width=8)
    d.line([(cx + 0.7 * s, cy - 0.2 * s), (cx + 0.7 * s, cy - 0.9 * s)],
           fill=GOLD, width=8)
    d.line([(cx - 0.7 * s, cy - 0.9 * s), (cx + 0.7 * s, cy - 0.9 * s)],
           fill=GOLD, width=8)
    d.arc([cx - 0.7 * s, cy - 0.2 * s, cx + 0.7 * s, cy + 1.0 * s],
          start=0, end=180, fill=GOLD, width=8)
    for i in range(10):
        x = cx + (-0.55 + i * 0.122) * s
        d.line([(x, cy - 0.85 * s), (x, cy + 0.35 * s)], fill=WHITE, width=4)
    music_note(d, cx + 1.0 * s, cy - 0.75 * s, 0.35 * s)

# ------------------------------------------------------------------ penta- video
def _w_pentagon(d, cx, cy, s):
    # five-sided figure: gold pentagon + inner sky pentagon
    _ngon(d, cx, cy, 0.95 * s, 5, GOLD, w=10)
    _ngon(d, cx, cy, 0.5 * s, 5, SKY, w=6)
    _dot(d, cx, cy, 0.1 * s, GOLD)


def _w_pentathlon(d, cx, cy, s):
    # five events: athlete + medal + five gold dots (the five events)
    figure(d, cx - 0.45 * s, cy + 0.3 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.45 * s, cy + 0.3 * s, 0.7 * s)
    trophy(d, cx + 0.6 * s, cy - 0.15 * s, 0.6 * s)
    for i in range(5):
        a = -math.pi / 2 + 2 * math.pi * i / 5
        _dot(d, cx + 0.15 * s + 0.75 * s * math.cos(a),
             cy - 0.25 * s + 0.75 * s * math.sin(a), 0.07 * s, GOLD)
    txt(d, cx + 0.95 * s, cy + 0.75 * s, '5', 48, GOLD)


def _w_pentagram(d, cx, cy, s):
    # five-pointed star figure: the pentagram itself
    _pentagram(d, cx, cy, 0.95 * s, GOLD, w=10)
    _dot(d, cx, cy - 0.55 * s, 0.08 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.55 * s, 0.08 * s, WHITE)


# ------------------------------------------------------------------ penta- added
def _w_pentameter(d, cx, cy, s):
    # symbolic: five metrical feet — book + five pairs of beats
    book(d, cx - 0.15 * s, cy - 0.45 * s, 0.65 * s)
    for i in range(5):
        x = cx + (-0.8 + i * 0.4) * s
        d.ellipse([x - 0.13 * s, cy + 0.25 * s, x + 0.02 * s, cy + 0.55 * s],
                  fill=WHITE)
        d.ellipse([x + 0.04 * s, cy + 0.35 * s, x + 0.19 * s, cy + 0.65 * s],
                  fill=SKY)
    d.line([(cx - 1.0 * s, cy + 0.9 * s), (cx + 1.0 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)


def _w_pentahedron(d, cx, cy, s):
    # five-faced solid: square pyramid with facet lines
    d.polygon([(cx, cy - 0.9 * s), (cx - 0.9 * s, cy + 0.6 * s),
               (cx + 0.9 * s, cy + 0.6 * s)], fill=GOLD)
    d.line([(cx, cy - 0.9 * s), (cx, cy + 0.6 * s)], fill=NAVY, width=6)
    d.polygon([(cx - 0.9 * s, cy + 0.6 * s), (cx + 0.9 * s, cy + 0.6 * s),
               (cx + 0.7 * s, cy + 0.9 * s), (cx - 0.7 * s, cy + 0.9 * s)],
              fill=SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.08 * s, WHITE)


def _w_pentachord(d, cx, cy, s):
    # five-stringed instrument: guitar body + five strings
    d.ellipse([cx - 0.55 * s, cy + 0.05 * s, cx + 0.45 * s, cy + 0.95 * s],
              fill=ORANGE)
    d.ellipse([cx - 0.3 * s, cy + 0.3 * s, cx + 0.2 * s, cy + 0.7 * s],
              fill=NAVY)
    d.line([(cx - 0.05 * s, cy + 0.05 * s), (cx - 0.05 * s, cy - 0.95 * s)],
           fill=WHITE, width=9)
    d.line([(cx - 0.3 * s, cy - 0.95 * s), (cx + 0.2 * s, cy - 0.95 * s)],
           fill=WHITE, width=7)
    for i in range(5):
        x = cx + (-0.25 + i * 0.1) * s
        d.line([(x, cy - 0.9 * s), (x, cy + 0.9 * s)], fill=WHITE, width=3)
    music_note(d, cx + 0.9 * s, cy - 0.6 * s, 0.4 * s)


def _w_pentacle(d, cx, cy, s):
    # a pentagram amulet: pentagram inside a ring, worn as a pendant
    ring(d, cx, cy, 0.95 * s, GOLD, 8)
    _pentagram(d, cx, cy, 0.7 * s, GOLD, w=8)
    _ring_dot(d, cx, cy - 1.1 * s, 0.14 * s, GOLD, 6)
    _dot(d, cx + 1.05 * s, cy + 0.7 * s, 0.08 * s, SKY)


def _w_pentatonic(d, cx, cy, s):
    # symbolic: a five-note scale — staff with five notes
    for j in range(5):
        y = cy + (-0.5 + j * 0.25) * s
        d.line([(cx - 1.0 * s, y), (cx + 1.0 * s, y)], fill=WHITE, width=4)
    for i in range(5):
        x = cx + (-0.7 + i * 0.35) * s
        y = cy + (-0.5 + (i % 5) * 0.25) * s
        d.ellipse([x - 0.11 * s, y - 0.08 * s, x + 0.11 * s, y + 0.08 * s],
                  fill=GOLD)
        d.line([(x + 0.1 * s, y), (x + 0.1 * s, y - 0.35 * s)],
               fill=GOLD, width=4)
    _dot(d, cx + 1.05 * s, cy - 0.85 * s, 0.08 * s, SKY)


def _w_pentarchy(d, cx, cy, s):
    # symbolic: rule by five — five figures in a row
    for i in range(5):
        x = cx + (-0.8 + i * 0.4) * s
        figure(d, x, cy + 0.35 * s, 0.38 * s, WHITE if i != 2 else SKY)
    buildings(d, cx, cy + 0.85 * s, 0.4 * s)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_pentaptych(d, cx, cy, s):
    # five-panel altarpiece: five hinged panels, centre tallest
    heights = (0.55, 0.75, 0.95, 0.75, 0.55)
    for i, h in enumerate(heights):
        x = cx + (-0.88 + i * 0.44) * s
        d.rectangle([x - 0.2 * s, cy - h * s, x + 0.2 * s, cy + 0.75 * s],
                    fill=WHITE if i != 2 else GOLD,
                    outline=GOLD if i != 2 else WHITE, width=5)
        d.ellipse([x - 0.08 * s, cy - (h - 0.25) * s, x + 0.08 * s,
                   cy - (h - 0.45) * s], fill=NAVY if i != 2 else WHITE)
    d.line([(cx - 1.1 * s, cy + 0.9 * s), (cx + 1.1 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)


def _w_pentad(d, cx, cy, s):
    # a group of five: five coins clustered
    for dx, dy in ((0.0, -0.55), (-0.55, 0.1), (0.55, 0.1),
                   (-0.3, 0.6), (0.3, 0.6)):
        coin(d, cx + dx * s, cy + dy * s, 0.3 * s,
             GOLD if (dx, dy) != (0.0, -0.55) else SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.08 * s, WHITE)


def _w_pentagonal(d, cx, cy, s):
    # five-sided (adjective): pentagon outline + inner pentagon
    _ngon(d, cx, cy, 0.9 * s, 5, GOLD, w=10)
    _ngon(d, cx, cy, 0.55 * s, 5, WHITE, w=6)
    check(d, cx + 0.95 * s, cy - 0.85 * s, 0.3 * s)


def _w_pentamerous(d, cx, cy, s):
    # symbolic: five-parted (flowers) — five-petal flower + 5
    _flower_n(d, cx, cy, s, 5, SKY)
    txt(d, cx + 1.0 * s, cy - 0.85 * s, '5', 48, GOLD)


def _w_pentathlete(d, cx, cy, s):
    # five-event athlete: figure with a medal + 5
    figure(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s, WHITE)
    _smile(d, cx - 0.15 * s, cy + 0.3 * s, 0.75 * s)
    coin(d, cx - 0.15 * s, cy + 0.35 * s, 0.3 * s)
    trophy(d, cx + 0.85 * s, cy - 0.3 * s, 0.45 * s)
    txt(d, cx + 0.95 * s, cy + 0.7 * s, '5', 48, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_pentoxide(d, cx, cy, s):
    # symbolic: an oxide with five oxygens — flask + five bubbles
    bottle(d, cx - 0.25 * s, cy + 0.1 * s, 0.8 * s)
    for dx, dy in ((-0.6, -0.75), (0.1, -0.9), (0.7, -0.7),
                   (-0.1, -0.45), (0.85, -0.2)):
        _ring_dot(d, cx + dx * s, cy + dy * s, 0.12 * s, SKY, 5)
    txt(d, cx + 0.95 * s, cy + 0.75 * s, '5', 48, GOLD)


def _w_pentastyle(d, cx, cy, s):
    # temple front with five columns
    _temple(d, cx, cy, s, 5)
    _dot(d, cx + 1.05 * s, cy - 0.85 * s, 0.08 * s, GOLD)


def _w_pentaphyllous(d, cx, cy, s):
    # five leaves on one stem
    d.line([(cx, cy - 0.1 * s), (cx, cy + 1.0 * s)], fill=GREEN, width=7)
    for dx, dy in ((-0.45, -0.35), (0.45, -0.35), (-0.5, 0.15),
                   (0.5, 0.15), (0.0, -0.75)):
        d.ellipse([cx + (dx - 0.22) * s, cy + (dy - 0.28) * s,
                   cx + (dx + 0.22) * s, cy + (dy + 0.28) * s], fill=GREEN)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.08 * s, GOLD)


def _w_pentadactyl(d, cx, cy, s):
    # five-fingered: an open hand with five fingers
    _hand5(d, cx, cy - 0.1 * s, 0.9 * s)
    txt(d, cx + 1.0 * s, cy - 0.85 * s, '5', 48, GOLD)
    _dot(d, cx - 1.0 * s, cy + 0.8 * s, 0.08 * s, SKY)


def _w_pentaglot(d, cx, cy, s):
    # a book in five languages: book + 5 + globe
    book(d, cx - 0.35 * s, cy + 0.1 * s, 0.8 * s)
    txt(d, cx + 0.55 * s, cy - 0.55 * s, '5', 62, GOLD)
    globe(d, cx + 0.85 * s, cy + 0.65 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ quadri- video
def _w_quadrilateral(d, cx, cy, s):
    # four-sided figure: gold square + inner sky square
    d.rectangle([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
                outline=GOLD, width=10)
    d.rectangle([cx - 0.45 * s, cy - 0.45 * s, cx + 0.45 * s, cy + 0.45 * s],
                outline=SKY, width=6)
    _dot(d, cx, cy, 0.1 * s, GOLD)


def _w_quadruped(d, cx, cy, s):
    # four-footed animal: a dog + 4
    dog(d, cx - 0.1 * s, cy + 0.1 * s, 0.85 * s)
    txt(d, cx + 0.95 * s, cy - 0.85 * s, '4', 48, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.8 * s, 0.09 * s, SKY)


def _w_quadruple(d, cx, cy, s):
    # make four times as big: one coin grows into four
    coin(d, cx - 0.8 * s, cy - 0.1 * s, 0.45 * s)
    arrow_right(d, cx - 0.25 * s, cx + 0.15 * s, cy - 0.1 * s, GOLD, w=8)
    for dx, dy in ((0.45, -0.45), (0.95, -0.45), (0.45, 0.35), (0.95, 0.35)):
        coin(d, cx + dx * s, cy + dy * s, 0.28 * s, SKY)
    txt(d, cx + 0.7 * s, cy + 0.85 * s, 'x4', 52, GOLD)


# ------------------------------------------------------------------ quadri- added
def _w_quadriceps(d, cx, cy, s):
    # the four-headed thigh muscle: thigh with four strands
    d.rounded_rectangle([cx - 0.55 * s, cy - 0.9 * s, cx + 0.55 * s,
                         cy + 0.5 * s], radius=int(0.25 * s), fill=WHITE)
    for i in range(4):
        x = cx + (-0.33 + i * 0.22) * s
        d.line([(x, cy - 0.75 * s), (x, cy + 0.35 * s)], fill=RED, width=6)
    d.ellipse([cx - 0.3 * s, cy + 0.45 * s, cx + 0.3 * s, cy + 0.95 * s],
              fill=SKY)
    txt(d, cx + 1.0 * s, cy - 0.85 * s, '4', 44, GOLD)


def _w_quadrillion(d, cx, cy, s):
    # symbolic: 10 to the 15th power, a number too big to write
    txt(d, cx - 0.25 * s, cy - 0.15 * s, '10', 120, GOLD)
    txt(d, cx + 0.55 * s, cy - 0.65 * s, '15', 48, SKY)
    _dot(d, cx - 0.95 * s, cy + 0.65 * s, 0.08 * s, WHITE)
    _dot(d, cx - 0.6 * s, cy + 0.75 * s, 0.08 * s, GOLD)
    _dot(d, cx - 0.25 * s, cy + 0.65 * s, 0.08 * s, SKY)
    _dot(d, cx + 0.95 * s, cy + 0.6 * s, 0.08 * s, WHITE)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_quadrille(d, cx, cy, s):
    # a square dance for four couples: four dancers in a square
    for dx, dy in ((-0.65, -0.55), (0.65, -0.55), (-0.65, 0.55),
                   (0.65, 0.55)):
        figure(d, cx + dx * s, cy + dy * s, 0.38 * s,
               WHITE if dy < 0 else SKY)
    d.rectangle([cx - 0.65 * s, cy - 0.55 * s, cx + 0.65 * s, cy + 0.55 * s],
                outline=GOLD, width=5)
    music_note(d, cx, cy - 0.05 * s, 0.35 * s)
    _dot(d, cx, cy - 0.95 * s, 0.08 * s, GOLD)


def _w_quadripartite(d, cx, cy, s):
    # symbolic: in four parts / between four parties — circle in four
    d.ellipse([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
              outline=GOLD, width=9)
    d.line([(cx, cy - 0.85 * s), (cx, cy + 0.85 * s)], fill=GOLD, width=7)
    d.line([(cx - 0.85 * s, cy), (cx + 0.85 * s, cy)], fill=GOLD, width=7)
    for dx, dy in ((-0.42, -0.42), (0.42, -0.42), (-0.42, 0.42),
                   (0.42, 0.42)):
        _dot(d, cx + dx * s, cy + dy * s, 0.1 * s, SKY)


def _w_quadriennial(d, cx, cy, s):
    # symbolic: every four years — calendar + 4 + return arrow
    txt(d, cx, cy - 0.8 * s, '4', 80, GOLD)
    calendar(d, cx - 0.25 * s, cy + 0.25 * s, 0.7 * s)
    d.arc([cx + 0.45 * s, cy - 0.95 * s, cx + 1.15 * s, cy - 0.25 * s],
          start=200, end=20, fill=SKY, width=6)
    d.polygon([(cx + 0.5 * s, cy - 0.95 * s), (cx + 0.75 * s, cy - 0.7 * s),
               (cx + 0.45 * s, cy - 0.6 * s)], fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_quadrivalent(d, cx, cy, s):
    # symbolic: four bonds — a central atom with four bonds
    d.ellipse([cx - 0.35 * s, cy - 0.35 * s, cx + 0.35 * s, cy + 0.35 * s],
              fill=GOLD)
    for dx, dy in ((-0.75, -0.75), (0.75, -0.75), (-0.75, 0.75),
                   (0.75, 0.75)):
        d.line([(cx + dx * 0.4 * s, cy + dy * 0.4 * s),
                (cx + dx * s, cy + dy * s)], fill=WHITE, width=7)
        d.ellipse([cx + (dx - 0.18) * s, cy + (dy - 0.18) * s,
                   cx + (dx + 0.18) * s, cy + (dy + 0.18) * s], fill=SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.08 * s, GOLD)


def _w_quadriliteral(d, cx, cy, s):
    # symbolic: a word of four letters — four blank letter blocks
    for i in range(4):
        x = cx + (-0.75 + i * 0.5) * s
        d.rectangle([x - 0.2 * s, cy - 0.45 * s, x + 0.2 * s, cy + 0.45 * s],
                    fill=WHITE if i % 2 == 0 else SKY,
                    outline=GOLD, width=5)
    txt(d, cx, cy + 0.85 * s, '4', 48, GOLD)


def _w_quadriplegic(d, cx, cy, s):
    # a person with all four limbs paralysed: seated figure + wheel
    d.ellipse([cx - 0.75 * s, cy - 0.05 * s, cx + 0.15 * s, cy + 0.85 * s],
              outline=WHITE, width=8)
    d.ellipse([cx + 0.5 * s, cy + 0.5 * s, cx + 0.95 * s, cy + 0.95 * s],
              fill=WHITE)
    d.line([(cx - 0.3 * s, cy + 0.2 * s), (cx + 0.65 * s, cy + 0.2 * s)],
           fill=WHITE, width=8)
    d.line([(cx + 0.65 * s, cy + 0.2 * s), (cx + 0.65 * s, cy - 0.55 * s)],
           fill=WHITE, width=8)
    figure(d, cx + 0.15 * s, cy - 0.1 * s, 0.55 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_quadrisyllable(d, cx, cy, s):
    # symbolic: a word of four syllables — document + four beats
    doc(d, cx - 0.15 * s, cy - 0.35 * s, 0.7 * s)
    for i in range(4):
        x = cx + (-0.6 + i * 0.4) * s
        _dot(d, x, cy + 0.55 * s, 0.1 * s, GOLD if i % 2 == 0 else SKY)
    d.line([(cx - 1.0 * s, cy + 0.85 * s), (cx + 1.0 * s, cy + 0.85 * s)],
           fill=WHITE, width=5)


def _w_quadrangular(d, cx, cy, s):
    # four-angled (adjective): filled square + inner square
    d.rectangle([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
                fill=WHITE, outline=GOLD, width=9)
    d.rectangle([cx - 0.45 * s, cy - 0.45 * s, cx + 0.45 * s, cy + 0.45 * s],
                outline=SKY, width=6)
    check(d, cx + 0.95 * s, cy - 0.85 * s, 0.3 * s)


def _w_quadricycle(d, cx, cy, s):
    # four-wheeled vehicle: body + four wheels
    d.rounded_rectangle([cx - 0.95 * s, cy - 0.45 * s, cx + 0.95 * s,
                         cy + 0.35 * s], radius=int(0.2 * s), fill=WHITE)
    d.polygon([(cx - 0.5 * s, cy - 0.45 * s), (cx - 0.3 * s, cy - 0.85 * s),
               (cx + 0.4 * s, cy - 0.85 * s), (cx + 0.6 * s, cy - 0.45 * s)],
              fill=SKY)
    for i in range(4):
        x = cx + (-0.75 + i * 0.5) * s
        wheel(d, x, cy + 0.55 * s, 0.22 * s, NAVY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.08 * s, GOLD)


def _w_quadrivium(d, cx, cy, s):
    # symbolic: the four roads / four subjects — four books in a row
    for i, col in enumerate((WHITE, SKY, GOLD, RED)):
        book(d, cx + (-0.75 + i * 0.5) * s, cy + 0.1 * s, 0.45 * s, col)
    txt(d, cx, cy + 0.85 * s, '4', 48, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, WHITE)


def _w_quadriphonic(d, cx, cy, s):
    # symbolic: four-channel stereo — four speakers around sound
    for dx, dy in ((-0.75, -0.75), (0.75, -0.75), (-0.75, 0.75),
                   (0.75, 0.75)):
        box(d, cx + dx * s, cy + dy * s, 0.35 * s, WHITE)
        d.ellipse([cx + (dx - 0.12) * s, cy + (dy - 0.12) * s,
                   cx + (dx + 0.12) * s, cy + (dy + 0.12) * s], fill=NAVY)
    waves(d, cx, cy, 0.5 * s, GOLD, n=2, w=6)


def _w_quadruplet(d, cx, cy, s):
    # one of four babies: four small figures, one in red
    for i in range(4):
        x = cx + (-0.75 + i * 0.5) * s
        figure(d, x, cy + 0.3 * s, 0.45 * s, RED if i == 1 else WHITE)
    txt(d, cx, cy - 0.8 * s, '4', 60, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.08 * s, SKY)


def _w_quadripolar(d, cx, cy, s):
    # symbolic: four poles — a magnet with four poles around it
    magnet(d, cx, cy, 0.7 * s)
    for dx, dy in ((-0.9, -0.8), (0.9, -0.8), (-0.9, 0.8), (0.9, 0.8)):
        _dot(d, cx + dx * s, cy + dy * s, 0.11 * s, GOLD)
    _plus(d, cx + 0.95 * s, cy - 0.95 * s, 0.2 * s, RED, w=7)


def _w_quadrisect(d, cx, cy, s):
    # cut into four equal parts: circle with a cross + 4
    d.ellipse([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
              outline=GOLD, width=9)
    d.line([(cx, cy - 0.85 * s), (cx, cy + 0.85 * s)], fill=WHITE, width=7)
    d.line([(cx - 0.85 * s, cy), (cx + 0.85 * s, cy)], fill=WHITE, width=7)
    txt(d, cx + 1.0 * s, cy - 0.9 * s, '4', 48, GOLD)


def _w_quadriform(d, cx, cy, s):
    # fourfold in shape: four overlapping shapes
    d.rectangle([cx - 0.9 * s, cy - 0.6 * s, cx - 0.1 * s, cy + 0.6 * s],
                outline=WHITE, width=7)
    d.ellipse([cx - 0.4 * s, cy - 0.9 * s, cx + 0.8 * s, cy + 0.3 * s],
              outline=SKY, width=7)
    d.polygon([(cx + 0.1 * s, cy - 0.5 * s), (cx + 0.9 * s, cy + 0.7 * s),
               (cx - 0.5 * s, cy + 0.7 * s)], outline=GOLD, width=7)
    d.polygon([(cx + 0.35 * s, cy - 0.95 * s), (cx + 0.95 * s, cy - 0.35 * s),
               (cx + 0.35 * s, cy + 0.25 * s), (cx - 0.25 * s, cy - 0.35 * s)],
              outline=RED, width=6)


def _w_quadricentennial(d, cx, cy, s):
    # 400th anniversary festival: calendar + 400 + flag
    txt(d, cx, cy - 0.75 * s, '400', 80, GOLD)
    calendar(d, cx - 0.3 * s, cy + 0.25 * s, 0.7 * s)
    flag(d, cx + 0.85 * s, cy - 0.15 * s, 0.55 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_quadrumanous(d, cx, cy, s):
    # four-handed: a primate figure with four arms
    figure(d, cx, cy + 0.25 * s, 0.75 * s, WHITE)
    _smile(d, cx, cy + 0.25 * s, 0.75 * s)
    for dx, dy in ((-0.75, -0.35), (0.75, -0.35), (-0.75, 0.45),
                   (0.75, 0.45)):
        d.line([(cx + dx * 0.5 * s, cy + dy * 0.7 * s),
                (cx + dx * s, cy + dy * s)], fill=WHITE, width=7)
        _dot(d, cx + dx * s, cy + dy * s, 0.09 * s, GOLD)
    tree(d, cx + 1.0 * s, cy + 0.6 * s, 0.35 * s)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_grade2_cent(d, cx, cy, s):
    """cent- thumbnail (grade 2): a hundred — big 100 over a coin."""
    txt(d, cx, cy - 0.55 * s, '100', 110, GOLD)
    coin(d, cx, cy + 0.55 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, WHITE)


def _p_prefix_grade2_deca(d, cx, cy, s):
    """deca- thumbnail: ten — 10 over a decagon."""
    txt(d, cx, cy - 0.6 * s, '10', 110, GOLD)
    _ngon(d, cx, cy + 0.55 * s, 0.6 * s, 10, SKY, w=8)
    _dot(d, cx, cy + 0.55 * s, 0.1 * s, GOLD)


def _p_prefix_grade2_penta(d, cx, cy, s):
    """penta- thumbnail: five — 5 over a pentagon."""
    txt(d, cx, cy - 0.6 * s, '5', 120, GOLD)
    _ngon(d, cx, cy + 0.55 * s, 0.6 * s, 5, SKY, w=8)
    _dot(d, cx, cy + 0.55 * s, 0.1 * s, GOLD)


def _p_prefix_grade2_quadri(d, cx, cy, s):
    """quadri- thumbnail: four — 4 over a square."""
    txt(d, cx, cy - 0.6 * s, '4', 120, GOLD)
    d.rectangle([cx - 0.6 * s, cy - 0.05 * s, cx + 0.6 * s, cy + 1.15 * s],
                outline=SKY, width=8)
    _dot(d, cx, cy + 0.55 * s, 0.1 * s, GOLD)


# ------------------------------------------------------------------ registry
PICTOS = {
    'centenarian': _w_centenarian, 'centime': _w_centime,
    'centavo': _w_centavo, 'centillion': _w_centillion,
    'tercentenary': _w_tercentenary, 'centimo': _w_centimo,
    'centumvir': _w_centumvir, 'centenarianism': _w_centenarianism,
    'centifolious': _w_centifolious, 'centenier': _w_centenier,
    'centurionship': _w_centurionship,
    'decade': _w_decade, 'decathlon': _w_decathlon,
    'decagon': _w_decagon, 'decameter': _w_decameter,
    'decaliter': _w_decaliter, 'decagram': _w_decagram,
    'decahedron': _w_decahedron, 'decapod': _w_decapod,
    'decalogue': _w_decalogue, 'decasyllable': _w_decasyllable,
    'decarchy': _w_decarchy, 'decastyle': _w_decastyle,
    'decennial': _w_decennial, 'decahedral': _w_decahedral,
    'decagonal': _w_decagonal, 'decapetalous': _w_decapetalous,
    'decachord': _w_decachord,
    'pentagon': _w_pentagon, 'pentathlon': _w_pentathlon,
    'pentagram': _w_pentagram, 'pentameter': _w_pentameter,
    'pentahedron': _w_pentahedron, 'pentachord': _w_pentachord,
    'pentacle': _w_pentacle, 'pentatonic': _w_pentatonic,
    'pentarchy': _w_pentarchy, 'pentaptych': _w_pentaptych,
    'pentad': _w_pentad, 'pentagonal': _w_pentagonal,
    'pentamerous': _w_pentamerous, 'pentathlete': _w_pentathlete,
    'pentoxide': _w_pentoxide, 'pentastyle': _w_pentastyle,
    'pentaphyllous': _w_pentaphyllous, 'pentadactyl': _w_pentadactyl,
    'pentaglot': _w_pentaglot,
    'quadrilateral': _w_quadrilateral, 'quadruped': _w_quadruped,
    'quadruple': _w_quadruple, 'quadriceps': _w_quadriceps,
    'quadrillion': _w_quadrillion, 'quadrille': _w_quadrille,
    'quadripartite': _w_quadripartite, 'quadriennial': _w_quadriennial,
    'quadrivalent': _w_quadrivalent, 'quadriliteral': _w_quadriliteral,
    'quadriplegic': _w_quadriplegic, 'quadrisyllable': _w_quadrisyllable,
    'quadrangular': _w_quadrangular, 'quadricycle': _w_quadricycle,
    'quadrivium': _w_quadrivium, 'quadriphonic': _w_quadriphonic,
    'quadruplet': _w_quadruplet, 'quadripolar': _w_quadripolar,
    'quadrisect': _w_quadrisect, 'quadriform': _w_quadriform,
    'quadricentennial': _w_quadricentennial,
    'quadrumanous': _w_quadrumanous,
    'prefix-grade2-cent': _p_prefix_grade2_cent,
    'prefix-grade2-deca': _p_prefix_grade2_deca,
    'prefix-grade2-penta': _p_prefix_grade2_penta,
    'prefix-grade2-quadri': _p_prefix_grade2_quadri,
}
