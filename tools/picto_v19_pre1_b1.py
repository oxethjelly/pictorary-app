#!/usr/bin/env python3
"""Pictograms for Pictorary v1.10.0 — Batch 5 prefixes hetero-, hexa-,
homo- (Group B1: 64 words + 3 thumbnails).

Style: same flat pictogram style as picto_v18_grade2_a (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only. NO star shape
anywhere (user decision 2026-12-23 「星はなくそう」): the star()
helper is not imported; small gold dots / plus marks are used as
accents instead.

Meanings follow data.json v1.10.0 packs pre1-hetero (22 words),
pre1-hexa (22 words), pre1-homo (20 words) with
tools/batch5-run2-decisions.md applied:
- DROPS respected (not drawn): heterogenous, homogenous,
  homoiothermal, hexapody.
- FIXES applied: homophone = 「同音異字語」 (not 「同音異義語」);
  homonym's note records the distinction from homophone.
- hetero- vs homo- are a contrast pair, so their pictures are kept
  visually distinct on purpose: hetero- pictures always mix
  DIFFERENT shapes / colours (different things together), while
  homo- pictures always repeat the SAME shape / colour (same things
  together). The four same-meaning pairs are drawn as matching
  compositions with the colour rule flipped:
  heterosexual (white + sky figures + heart) vs homosexual
  (white + white figures + heart); heterosexuality / homosexuality
  add a gold ring round the pair; heteronym (two identical tiles,
  sun vs moon below) vs homograph (two identical tiles, book vs
  fish below); homonym (two identical notes, book vs fish) vs
  homophone (two identical notes, square vs circle tiles).
- hexagram （六芒星） is drawn as two overlapping triangles: that is
  the word's own shape (not a decorative star accent), and no star()
  helper is used anywhere.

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


def _piano(d, cx, cy, s, n=5):
    """White keys + black keys (n white keys)."""
    for i in range(n):
        x0 = cx - 1.0 * s + i * (2.0 * s / n)
        d.rectangle([x0, cy - 0.5 * s, x0 + 2.0 * s / n, cy + 0.5 * s],
                    outline=WHITE, width=5)
    for i in (0, 1, 3):
        if i >= n - 1:
            continue
        x0 = cx - 1.0 * s + (i + 0.75) * (2.0 * s / n)
        d.rectangle([x0, cy - 0.5 * s, x0 + 0.25 * s, cy + 0.05 * s],
                    fill=WHITE)


def _hexagon(d, cx, cy, r, fill=None, outline=None, w=7):
    """Regular hexagon, pointy top (vertex at top)."""
    pts = []
    for k in range(6):
        a = math.radians(-90 + 60 * k)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    if fill is not None:
        d.polygon(pts, fill=fill)
    if outline is not None:
        d.line(pts + [pts[0]], fill=outline, width=w, joint='curve')


def _triangle(d, cx, cy, s, color, up=True):
    """Filled triangle, point up (up=True) or down."""
    if up:
        d.polygon([(cx, cy - 0.55 * s), (cx + 0.55 * s, cy + 0.45 * s),
                   (cx - 0.55 * s, cy + 0.45 * s)], fill=color)
    else:
        d.polygon([(cx, cy + 0.55 * s), (cx + 0.55 * s, cy - 0.45 * s),
                   (cx - 0.55 * s, cy - 0.45 * s)], fill=color)


def _tile(d, cx, cy, s, color=WHITE):
    """A word tile: plain rounded rectangle (no letters inside)."""
    d.rounded_rectangle([cx - 0.5 * s, cy - 0.32 * s,
                         cx + 0.5 * s, cy + 0.32 * s],
                        radius=int(0.1 * s), fill=color)


def _sine(d, cx, cy, s, amp, cycles, color, w=6):
    """One horizontal sine wave across cx +/- s."""
    pts = []
    for k in range(41):
        t = k / 40
        x = cx - s + t * 2 * s
        y = cy + amp * math.sin(t * math.pi * 2 * cycles)
        pts.append((x, y))
    d.line(pts, fill=color, width=w, joint='curve')


def _cube(d, cx, cy, s):
    """A cube: front square + offset back square + connectors."""
    ox, oy = 0.45 * s, -0.45 * s
    d.rectangle([cx - 0.6 * s, cy - 0.15 * s, cx + 0.6 * s, cy + 0.95 * s],
                outline=WHITE, width=7)
    d.rectangle([cx - 0.6 * s + ox, cy - 0.15 * s + oy,
                 cx + 0.6 * s + ox, cy + 0.95 * s + oy],
                outline=GOLD, width=7)
    for (x0, y0) in ((-0.6, -0.15), (0.6, -0.15), (0.6, 0.95)):
        d.line([(cx + x0 * s, cy + y0 * s),
                (cx + x0 * s + ox, cy + y0 * s + oy)], fill=WHITE, width=6)


def _thermo(d, cx, cy, s, color=GOLD):
    """Thermometer: tube + bulb + steady gold column."""
    d.rectangle([cx - 0.18 * s, cy - 0.85 * s, cx + 0.18 * s, cy + 0.55 * s],
                outline=WHITE, width=7)
    d.ellipse([cx - 0.35 * s, cy + 0.35 * s, cx + 0.35 * s, cy + 1.05 * s],
              fill=WHITE)
    d.line([(cx, cy + 0.2 * s), (cx, cy + 0.7 * s)], fill=color, width=10)
    d.ellipse([cx - 0.18 * s, cy + 0.5 * s, cx + 0.18 * s, cy + 0.88 * s],
              fill=color)
    for dy in (-0.5, -0.15, 0.2):
        d.line([(cx + 0.18 * s, cy + dy * s), (cx + 0.38 * s, cy + dy * s)],
               fill=WHITE, width=5)

# ------------------------------------------------------------------ hetero- video
def _w_heterodox(d, cx, cy, s):
    # one different opinion: two identical white figures + one gold
    # figure standing apart, with its own gold bubble
    figure(d, cx - 0.7 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    figure(d, cx - 0.05 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    figure(d, cx + 0.7 * s, cy + 0.35 * s, 0.55 * s, GOLD)
    _bubble(d, cx + 0.7 * s, cy - 0.6 * s, 0.35 * s, GOLD)
    _dot(d, cx - 0.7 * s, cy - 0.6 * s, 0.09 * s, WHITE)
    _dot(d, cx - 0.05 * s, cy - 0.6 * s, 0.09 * s, WHITE)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_heterogeneous(d, cx, cy, s):
    # different kinds together: circle, square, triangle, all different
    d.ellipse([cx - 1.05 * s, cy - 0.55 * s, cx - 0.45 * s, cy + 0.05 * s],
              fill=WHITE)
    d.rectangle([cx - 0.25 * s, cy - 0.55 * s, cx + 0.35 * s, cy + 0.05 * s],
                fill=SKY)
    _triangle(d, cx + 0.75 * s, cy - 0.15 * s, 0.55 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.75 * s), (cx + 1.05 * s, cy + 0.75 * s)],
           fill=GOLD, width=6)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, RED)


def _w_heterosexual(d, cx, cy, s):
    # different sexes: a white figure + a sky figure, heart between
    # (contrast: homosexual uses two white figures)
    figure(d, cx - 0.65 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.65 * s, cy + 0.3 * s, 0.6 * s)
    figure(d, cx + 0.65 * s, cy + 0.3 * s, 0.6 * s, SKY)
    _smile(d, cx + 0.65 * s, cy + 0.3 * s, 0.6 * s)
    heart(d, cx, cy - 0.55 * s, 0.4 * s, RED)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


# ------------------------------------------------------------------ hetero- added
def _w_heterochromia(d, cx, cy, s):
    # two eyes of different colours: sky iris vs gold iris
    for dx, iris in ((-0.55, SKY), (0.55, GOLD)):
        ex = cx + dx * s
        d.ellipse([ex - 0.45 * s, cy - 0.4 * s, ex + 0.45 * s, cy + 0.4 * s],
                  outline=WHITE, width=7)
        d.ellipse([ex - 0.2 * s, cy - 0.2 * s, ex + 0.2 * s, cy + 0.2 * s],
                  fill=iris)
        d.ellipse([ex - 0.07 * s, cy - 0.07 * s, ex + 0.07 * s, cy + 0.07 * s],
                  fill=NAVY)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, GOLD)
    d.line([(cx - 1.05 * s, cy + 0.85 * s), (cx + 1.05 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)


def _w_heteroclite(d, cx, cy, s):
    # irregular inflection: two straight tiles, one tilted tile
    _tile(d, cx - 0.7 * s, cy - 0.2 * s, 0.5 * s, WHITE)
    _tile(d, cx, cy - 0.2 * s, 0.5 * s, WHITE)
    # tilted gold tile drawn as a rotated rectangle (polygon)
    import math as _m
    ang = _m.radians(18)
    c, sn = _m.cos(ang), _m.sin(ang)
    tcx, tcy = cx + 0.7 * s, cy - 0.2 * s
    hw, hh = 0.25 * s, 0.16 * s
    pts = []
    for dx, dy in ((-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)):
        pts.append((tcx + dx * c - dy * sn, tcy + dx * sn + dy * c))
    d.polygon(pts, fill=GOLD)
    redx(d, cx + 0.7 * s, cy + 0.55 * s, 0.28 * s, RED, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_heterocyclic(d, cx, cy, s):
    # a ring of mixed atoms: hexagon outline, alternating gold/sky dots
    _hexagon(d, cx, cy, 0.85 * s, outline=WHITE, w=8)
    for k, col in enumerate((GOLD, SKY, GOLD, SKY, GOLD, SKY)):
        a = math.radians(-90 + 60 * k)
        _dot(d, cx + 0.85 * s * math.cos(a), cy + 0.85 * s * math.sin(a),
             0.13 * s, col)
    _dot(d, cx, cy, 0.1 * s, RED)


def _w_heterodont(d, cx, cy, s):
    # teeth of different kinds: triangles of different sizes/colours
    for i, (h, col) in enumerate(((0.5, WHITE), (0.8, SKY), (0.35, GOLD),
                                  (0.65, WHITE))):
        x = cx - 0.9 * s + i * 0.5 * s
        d.polygon([(x, cy - 0.3 * s), (x + 0.2 * s, cy - 0.3 * s),
                   (x + 0.1 * s, cy - 0.3 * s + h * s)], fill=col)
    d.line([(cx - 1.05 * s, cy + 0.7 * s), (cx + 1.05 * s, cy + 0.7 * s)],
           fill=GOLD, width=6)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, RED)


def _w_heterodoxy(d, cx, cy, s):
    # a doctrine apart: two white bubbles + one red bubble (different)
    _bubble(d, cx - 0.6 * s, cy - 0.35 * s, 0.45 * s, WHITE)
    _bubble(d, cx + 0.6 * s, cy - 0.35 * s, 0.45 * s, WHITE)
    _bubble(d, cx, cy + 0.55 * s, 0.45 * s, RED)
    _dot(d, cx - 0.6 * s, cy - 0.35 * s, 0.1 * s, SKY)
    _dot(d, cx + 0.6 * s, cy - 0.35 * s, 0.1 * s, SKY)
    _dot(d, cx, cy + 0.55 * s, 0.1 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_heterodyne(d, cx, cy, s):
    # two waves of different frequency crossing, making a new wave
    _sine(d, cx, cy - 0.35 * s, 0.95 * s, 0.22 * s, 2, SKY, w=6)
    _sine(d, cx, cy + 0.05 * s, 0.95 * s, 0.22 * s, 4, GOLD, w=6)
    _bolt(d, cx + 0.85 * s, cy - 0.6 * s, 0.3 * s, RED)
    d.line([(cx - 1.05 * s, cy + 0.85 * s), (cx + 1.05 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)


def _w_heteroecious(d, cx, cy, s):
    # lives on two different hosts: green tree + gold tree, a small
    # red dot moving between them
    tree(d, cx - 0.6 * s, cy + 0.2 * s, 0.55 * s, GREEN)
    tree(d, cx + 0.6 * s, cy + 0.2 * s, 0.55 * s, GOLD)
    arrow_right(d, cx - 0.25 * s, cx + 0.25 * s, cy - 0.7 * s, RED, w=6)
    _dot(d, cx, cy - 0.7 * s, 0.12 * s, RED)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_heterogamous(d, cx, cy, s):
    # mating of different forms: a circle figure + a square figure,
    # heart between
    d.ellipse([cx - 1.0 * s, cy - 0.45 * s, cx - 0.4 * s, cy + 0.15 * s],
              fill=WHITE)
    d.rectangle([cx + 0.4 * s, cy - 0.45 * s, cx + 1.0 * s, cy + 0.15 * s],
                fill=SKY)
    heart(d, cx, cy - 0.55 * s, 0.32 * s, RED)
    figure(d, cx - 0.7 * s, cy + 0.6 * s, 0.35 * s, WHITE)
    figure(d, cx + 0.7 * s, cy + 0.6 * s, 0.35 * s, SKY)
    _dot(d, cx, cy + 0.95 * s, 0.09 * s, GOLD)


def _w_heterogamy(d, cx, cy, s):
    # different forms joined: circle + triangle inside a gold ring
    ring(d, cx, cy, 0.85 * s, GOLD, 7)
    d.ellipse([cx - 0.65 * s, cy - 0.5 * s, cx - 0.05 * s, cy + 0.1 * s],
              fill=WHITE)
    _triangle(d, cx + 0.4 * s, cy - 0.1 * s, 0.5 * s, SKY)
    heart(d, cx, cy + 0.55 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_heterogeneity(d, cx, cy, s):
    # a mixed set: different shapes and colours inside one frame
    d.rectangle([cx - 1.0 * s, cy - 0.85 * s, cx + 1.0 * s, cy + 0.85 * s],
                outline=GOLD, width=8)
    d.ellipse([cx - 0.8 * s, cy - 0.6 * s, cx - 0.3 * s, cy - 0.1 * s],
              fill=WHITE)
    d.rectangle([cx + 0.05 * s, cy - 0.6 * s, cx + 0.55 * s, cy - 0.1 * s],
                fill=SKY)
    _triangle(d, cx + 0.55 * s, cy + 0.4 * s, 0.45 * s, GOLD)
    d.ellipse([cx - 0.8 * s, cy + 0.2 * s, cx - 0.3 * s, cy + 0.6 * s],
              fill=RED)
    _dot(d, cx + 0.1 * s, cy + 0.45 * s, 0.1 * s, WHITE)


def _w_heteromorphic(d, cx, cy, s):
    # a different form: a circle turning into a triangle
    d.ellipse([cx - 1.0 * s, cy - 0.5 * s, cx - 0.4 * s, cy + 0.1 * s],
              fill=WHITE)
    arrow_right(d, cx - 0.25 * s, cx + 0.25 * s, cy - 0.2 * s, GOLD, w=7)
    _triangle(d, cx + 0.7 * s, cy - 0.15 * s, 0.55 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.75 * s), (cx + 1.05 * s, cy + 0.75 * s)],
           fill=GOLD, width=6)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, RED)


def _w_heteronym(d, cx, cy, s):
    # same spelling, different meaning: two identical tiles, a sun
    # under one and a moon under the other
    _tile(d, cx - 0.55 * s, cy - 0.45 * s, 0.6 * s, WHITE)
    _tile(d, cx + 0.55 * s, cy - 0.45 * s, 0.6 * s, WHITE)
    sun(d, cx - 0.55 * s, cy + 0.45 * s, 0.32 * s)
    moon(d, cx + 0.55 * s, cy + 0.45 * s, 0.32 * s)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_heteroplasty(d, cx, cy, s):
    # a graft from another: a gold patch being placed on a white body
    d.rounded_rectangle([cx - 0.9 * s, cy - 0.3 * s, cx + 0.9 * s,
                         cy + 0.9 * s], radius=int(0.15 * s), fill=WHITE)
    d.rectangle([cx - 0.45 * s, cy - 0.05 * s, cx + 0.15 * s, cy + 0.55 * s],
                fill=GOLD)
    arrow_down(d, cx + 0.7 * s, cy - 0.85 * s, cy - 0.2 * s, RED, w=7)
    _dot(d, cx - 0.7 * s, cy - 0.7 * s, 0.09 * s, SKY)


def _w_heterosexuality(d, cx, cy, s):
    # different sexes in love: white + sky figures + heart, ringed
    ring(d, cx, cy + 0.05 * s, 0.95 * s, GOLD, 7)
    figure(d, cx - 0.55 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.35 * s, 0.55 * s)
    figure(d, cx + 0.55 * s, cy + 0.35 * s, 0.55 * s, SKY)
    _smile(d, cx + 0.55 * s, cy + 0.35 * s, 0.55 * s)
    heart(d, cx, cy - 0.5 * s, 0.35 * s, RED)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, GOLD)


def _w_heterosis(d, cx, cy, s):
    # hybrid vigour: two different sprouts crossing into one big sprout
    sprout(d, cx - 0.6 * s, cy + 0.15 * s, 0.45 * s, GREEN)
    sprout(d, cx - 0.05 * s, cy + 0.15 * s, 0.45 * s, GOLD)
    arrow_right(d, cx + 0.15 * s, cx + 0.5 * s, cy + 0.15 * s, GOLD, w=6)
    sprout(d, cx + 0.8 * s, cy + 0.1 * s, 0.7 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)


def _w_heterosphere(d, cx, cy, s):
    # the upper, unlike layer of air: globe split into two different
    # layers by a wavy boundary
    d.pieslice([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
               180, 360, fill=GOLD)
    d.pieslice([cx - 0.85 * s, cy - 0.85 * s, cx + 0.85 * s, cy + 0.85 * s],
               0, 180, fill=SKY)
    pts = []
    for k in range(21):
        t = k / 20
        x = cx - 0.85 * s + t * 1.7 * s
        y = cy + 0.1 * s * math.sin(t * math.pi * 3)
        pts.append((x, y))
    d.line(pts, fill=WHITE, width=6, joint='curve')
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, RED)


def _w_heterotopic(d, cx, cy, s):
    # in the wrong place: a figure with a red dot outside its body
    figure(d, cx - 0.2 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    d.ellipse([cx - 0.45 * s, cy - 0.05 * s, cx + 0.05 * s, cy + 0.45 * s],
              outline=SKY, width=5)
    _dot(d, cx + 0.85 * s, cy - 0.55 * s, 0.14 * s, RED)
    arrow_right(d, cx + 0.35 * s, cx + 0.65 * s, cy - 0.55 * s, GOLD, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_heterotrophic(d, cx, cy, s):
    # feeds on another: a sprout feeding a figure through an arrow
    sprout(d, cx - 0.65 * s, cy + 0.1 * s, 0.6 * s, GREEN)
    arrow_right(d, cx - 0.25 * s, cx + 0.35 * s, cy - 0.1 * s, GOLD, w=7)
    figure(d, cx + 0.7 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    drop(d, cx + 0.7 * s, cy - 0.65 * s, 0.22 * s, SKY)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_heterozygous(d, cx, cy, s):
    # two different genes paired: a gold dot + a sky dot joined
    _dot(d, cx - 0.45 * s, cy - 0.1 * s, 0.22 * s, GOLD)
    _dot(d, cx + 0.45 * s, cy - 0.1 * s, 0.22 * s, SKY)
    d.line([(cx - 0.45 * s, cy - 0.1 * s), (cx + 0.45 * s, cy - 0.1 * s)],
           fill=WHITE, width=6)
    d.ellipse([cx - 0.85 * s, cy - 0.55 * s, cx + 0.85 * s, cy + 0.35 * s],
              outline=WHITE, width=6)
    _dot(d, cx, cy + 0.75 * s, 0.09 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)

# ------------------------------------------------------------------ hexa- video
def _w_hexagon(d, cx, cy, s):
    # six angles: a hexagon outline with a gold hexagon inside
    _hexagon(d, cx, cy, 0.9 * s, outline=WHITE, w=9)
    _hexagon(d, cx, cy, 0.45 * s, fill=GOLD)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, RED)


def _w_hexagonal(d, cx, cy, s):
    # of the hexagon: a filled gold hexagon, white hexagon inside
    _hexagon(d, cx, cy, 0.9 * s, fill=GOLD)
    _hexagon(d, cx, cy, 0.5 * s, fill=WHITE)
    _hexagon(d, cx, cy, 0.2 * s, fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_hexameter(d, cx, cy, s):
    # six metrical feet: six bars + a music note + the number 6
    for i in range(6):
        x0 = cx - 0.95 * s + i * 0.34 * s
        d.rectangle([x0, cy - 0.1 * s, x0 + 0.22 * s, cy + 0.5 * s],
                    fill=WHITE if i % 2 == 0 else GOLD)
    music_note(d, cx + 0.75 * s, cy - 0.6 * s, 0.4 * s)
    txt(d, cx - 0.75 * s, cy - 0.6 * s, '6', 56)
    d.line([(cx - 1.05 * s, cy + 0.85 * s), (cx + 1.05 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)


# ------------------------------------------------------------------ hexa- added
def _w_hexachlorophene(d, cx, cy, s):
    # a six-chlorine compound: hexagon ring with six dots at the corners
    _hexagon(d, cx, cy, 0.8 * s, outline=SKY, w=8)
    for k in range(6):
        a = math.radians(-90 + 60 * k)
        _dot(d, cx + 0.8 * s * math.cos(a), cy + 0.8 * s * math.sin(a),
             0.13 * s, GOLD)
    _dot(d, cx, cy, 0.12 * s, WHITE)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_hexacord(d, cx, cy, s):
    # six notes of the scale: six piano keys + a music note
    _piano(d, cx - 0.1 * s, cy + 0.15 * s, 0.85 * s, n=6)
    music_note(d, cx + 0.9 * s, cy - 0.65 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hexadecimal(d, cx, cy, s):
    # base sixteen: the number 16 inside a small hexagon
    _hexagon(d, cx, cy, 0.9 * s, outline=WHITE, w=9)
    txt(d, cx, cy - 0.05 * s, '16', 64)
    _dot(d, cx, cy + 0.95 * s, 0.09 * s, GOLD)


def _w_hexagram(d, cx, cy, s):
    # six lines crossing: two overlapping triangles (the word's own
    # shape; no star() helper is used)
    d.polygon([(cx, cy - 0.85 * s), (cx + 0.85 * s, cy + 0.65 * s),
               (cx - 0.85 * s, cy + 0.65 * s)], outline=WHITE, width=8)
    d.polygon([(cx, cy + 0.85 * s), (cx + 0.85 * s, cy - 0.65 * s),
               (cx - 0.85 * s, cy - 0.65 * s)], outline=GOLD, width=8)
    _dot(d, cx, cy, 0.1 * s, RED)


def _w_hexahedron(d, cx, cy, s):
    # a six-faced solid: a cube
    _cube(d, cx, cy - 0.05 * s, 0.75 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_hexamer(d, cx, cy, s):
    # six units joined in a ring: six dots in a hexagon, linked
    pts = []
    for k in range(6):
        a = math.radians(-90 + 60 * k)
        pts.append((cx + 0.7 * s * math.cos(a), cy + 0.7 * s * math.sin(a)))
    d.line(pts + [pts[0]], fill=WHITE, width=6, joint='curve')
    for i, (x, y) in enumerate(pts):
        _dot(d, x, y, 0.16 * s, GOLD if i % 2 == 0 else SKY)
    _dot(d, cx, cy, 0.09 * s, RED)


def _w_hexane(d, cx, cy, s):
    # a six-carbon chain: six dots joined in a zigzag
    pts = []
    for i in range(6):
        x = cx - 0.9 * s + i * 0.36 * s
        y = cy + (0.35 * s if i % 2 == 0 else -0.35 * s)
        pts.append((x, y))
    d.line(pts, fill=WHITE, width=7, joint='curve')
    for x, y in pts:
        _dot(d, x, y, 0.15 * s, GOLD)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, SKY)


def _w_hexangular(d, cx, cy, s):
    # six-cornered: a hexagon with one corner angle marked in gold
    _hexagon(d, cx, cy, 0.85 * s, outline=WHITE, w=8)
    ax, ay = cx, cy - 0.85 * s
    d.arc([ax - 0.35 * s, ay - 0.1 * s, ax + 0.35 * s, ay + 0.6 * s],
          30, 150, fill=GOLD, width=7)
    _dot(d, ax, ay, 0.11 * s, RED)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_hexapla(d, cx, cy, s):
    # six languages side by side: six small books in a row
    for i in range(6):
        x = cx - 0.95 * s + i * 0.36 * s
        d.rectangle([x, cy - 0.5 * s, x + 0.26 * s, cy + 0.5 * s],
                    fill=WHITE if i % 2 == 0 else GOLD)
    d.line([(cx - 1.05 * s, cy + 0.85 * s), (cx + 1.05 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, RED)


def _w_hexaplaric(d, cx, cy, s):
    # of the six-language bible: a book + the number 6
    book(d, cx - 0.15 * s, cy + 0.05 * s, 0.8 * s)
    txt(d, cx + 0.8 * s, cy - 0.6 * s, '6', 56)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_hexapod(d, cx, cy, s):
    # a six-legged creature: oval body + three legs each side
    d.ellipse([cx - 0.5 * s, cy - 0.3 * s, cx + 0.5 * s, cy + 0.45 * s],
              fill=WHITE)
    for dy in (-0.15, 0.05, 0.25):
        d.line([(cx - 0.45 * s, cy + dy * s), (cx - 1.05 * s, cy + dy * s + 0.3 * s)],
               fill=GOLD, width=6)
        d.line([(cx + 0.45 * s, cy + dy * s), (cx + 1.05 * s, cy + dy * s + 0.3 * s)],
               fill=GOLD, width=6)
    _dot(d, cx - 0.2 * s, cy - 0.1 * s, 0.07 * s, NAVY)
    _dot(d, cx + 0.2 * s, cy - 0.1 * s, 0.07 * s, NAVY)
    d.line([(cx - 0.3 * s, cy - 0.3 * s), (cx - 0.55 * s, cy - 0.75 * s)],
           fill=WHITE, width=5)
    d.line([(cx + 0.3 * s, cy - 0.3 * s), (cx + 0.55 * s, cy - 0.75 * s)],
           fill=WHITE, width=5)


def _w_hexarch(d, cx, cy, s):
    # the chief of six rulers: six small figures, the first crowned
    for i in range(6):
        x = cx - 0.9 * s + i * 0.36 * s
        figure(d, x, cy + 0.35 * s, 0.32 * s,
               GOLD if i == 0 else WHITE)
    _crown(d, cx - 0.9 * s, cy - 0.35 * s, 0.3 * s)
    _dot(d, cx + 0.9 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_hexarchy(d, cx, cy, s):
    # rule by six: six small crowns in a row
    for i in range(6):
        x = cx - 0.9 * s + i * 0.36 * s
        _crown(d, x, cy, 0.3 * s, GOLD if i % 2 == 0 else WHITE)
    d.line([(cx - 1.05 * s, cy + 0.85 * s), (cx + 1.05 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, RED)


def _w_hexastyle(d, cx, cy, s):
    # six columns: six pillars with capitals
    for i in range(6):
        x = cx - 0.9 * s + i * 0.36 * s
        d.rectangle([x - 0.1 * s, cy - 0.55 * s, x + 0.1 * s, cy + 0.7 * s],
                    fill=WHITE)
        d.rectangle([x - 0.16 * s, cy - 0.7 * s, x + 0.16 * s, cy - 0.55 * s],
                    fill=GOLD)
        d.rectangle([x - 0.16 * s, cy + 0.7 * s, x + 0.16 * s, cy + 0.85 * s],
                    fill=GOLD)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, SKY)


def _w_hexathlete(d, cx, cy, s):
    # a six-event athlete: a figure + a trophy + the number 6
    figure(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.25 * s, 0.7 * s)
    trophy(d, cx + 0.6 * s, cy + 0.1 * s, 0.55 * s)
    txt(d, cx + 0.6 * s, cy - 0.75 * s, '6', 56)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_hexathlon(d, cx, cy, s):
    # six events: six bars of rising height + a trophy
    for i in range(6):
        x0 = cx - 0.95 * s + i * 0.3 * s
        h = (0.3 + 0.12 * i) * s
        d.rectangle([x0, cy + 0.55 * s - h, x0 + 0.2 * s, cy + 0.55 * s],
                    fill=WHITE if i % 2 == 0 else GOLD)
    trophy(d, cx + 0.8 * s, cy - 0.6 * s, 0.35 * s)
    d.line([(cx - 1.05 * s, cy + 0.85 * s), (cx + 1.05 * s, cy + 0.85 * s)],
           fill=GOLD, width=6)


def _w_hexatomic(d, cx, cy, s):
    # six atoms: six dots round a centre, joined by bonds
    for k in range(6):
        a = math.radians(-90 + 60 * k)
        x, y = cx + 0.65 * s * math.cos(a), cy + 0.65 * s * math.sin(a)
        d.line([(cx, cy), (x, y)], fill=WHITE, width=5)
        _dot(d, x, y, 0.15 * s, GOLD)
    _dot(d, cx, cy, 0.18 * s, SKY)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_hexavalent(d, cx, cy, s):
    # six bonds: a centre with six arms reaching out
    for k in range(6):
        a = math.radians(-90 + 60 * k)
        x, y = cx + 0.9 * s * math.cos(a), cy + 0.9 * s * math.sin(a)
        d.line([(cx, cy), (x, y)], fill=GOLD, width=7)
        _dot(d, x, y, 0.11 * s, WHITE)
    _dot(d, cx, cy, 0.2 * s, RED)
    _dot(d, cx - 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_hexose(d, cx, cy, s):
    # a six-carbon sugar ring: five white dots + one gold dot in a ring
    pts = []
    for k in range(6):
        a = math.radians(-90 + 60 * k)
        pts.append((cx + 0.7 * s * math.cos(a), cy + 0.7 * s * math.sin(a)))
    d.line(pts + [pts[0]], fill=WHITE, width=6, joint='curve')
    for i, (x, y) in enumerate(pts):
        _dot(d, x, y, 0.15 * s, GOLD if i == 0 else WHITE)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, SKY)

# ------------------------------------------------------------------ homo- video
def _w_homogeneous(d, cx, cy, s):
    # all the same kind: three identical white circles in a row
    # (contrast: heterogeneous mixes different shapes)
    for dx in (-0.65, 0, 0.65):
        d.ellipse([cx + (dx - 0.28) * s, cy - 0.28 * s,
                   cx + (dx + 0.28) * s, cy + 0.28 * s], fill=WHITE)
    d.line([(cx - 1.05 * s, cy + 0.75 * s), (cx + 1.05 * s, cy + 0.75 * s)],
           fill=GOLD, width=6)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, SKY)


def _w_homonym(d, cx, cy, s):
    # same sound, different meaning: two identical notes, a book
    # under one and a fish under the other
    music_note(d, cx - 0.55 * s, cy - 0.5 * s, 0.4 * s)
    music_note(d, cx + 0.55 * s, cy - 0.5 * s, 0.4 * s)
    book(d, cx - 0.55 * s, cy + 0.45 * s, 0.5 * s)
    fish(d, cx + 0.55 * s, cy + 0.45 * s, 0.5 * s, SKY)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_homosexual(d, cx, cy, s):
    # same sex: two white figures (same colour), heart between
    # (contrast: heterosexual uses white + sky figures)
    figure(d, cx - 0.65 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.65 * s, cy + 0.3 * s, 0.6 * s)
    figure(d, cx + 0.65 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _smile(d, cx + 0.65 * s, cy + 0.3 * s, 0.6 * s)
    heart(d, cx, cy - 0.55 * s, 0.4 * s, RED)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


# ------------------------------------------------------------------ homo- added
def _w_homocentric(d, cx, cy, s):
    # the same centre: three rings sharing one centre
    ring(d, cx, cy, 0.35 * s, WHITE, 7)
    ring(d, cx, cy, 0.6 * s, GOLD, 7)
    ring(d, cx, cy, 0.85 * s, SKY, 7)
    _dot(d, cx, cy, 0.1 * s, RED)


def _w_homochromatic(d, cx, cy, s):
    # one colour only: three identical gold squares in a row
    for dx in (-0.65, 0, 0.65):
        d.rectangle([cx + (dx - 0.28) * s, cy - 0.28 * s,
                     cx + (dx + 0.28) * s, cy + 0.28 * s], fill=GOLD)
    d.line([(cx - 1.05 * s, cy + 0.75 * s), (cx + 1.05 * s, cy + 0.75 * s)],
           fill=WHITE, width=6)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, SKY)


def _w_homodromous(d, cx, cy, s):
    # the same direction: three identical arrows all pointing right
    for dy in (-0.55, 0, 0.55):
        arrow_right(d, cx - 0.9 * s, cx + 0.9 * s, cy + dy * s, GOLD, w=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_homogamy(d, cx, cy, s):
    # marriage of the same kind: two identical figures + heart, ringed
    ring(d, cx, cy + 0.05 * s, 0.95 * s, GOLD, 7)
    figure(d, cx - 0.55 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.35 * s, 0.55 * s)
    figure(d, cx + 0.55 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    _smile(d, cx + 0.55 * s, cy + 0.35 * s, 0.55 * s)
    heart(d, cx, cy - 0.5 * s, 0.35 * s, RED)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, SKY)


def _w_homogeneity(d, cx, cy, s):
    # uniform throughout: identical white circles filling one frame
    d.rectangle([cx - 1.0 * s, cy - 0.85 * s, cx + 1.0 * s, cy + 0.85 * s],
                outline=GOLD, width=8)
    for dx, dy in ((-0.55, -0.4), (0.05, -0.4), (0.55, -0.4),
                   (-0.55, 0.3), (0.05, 0.3), (0.55, 0.3)):
        d.ellipse([cx + (dx - 0.2) * s, cy + (dy - 0.2) * s,
                   cx + (dx + 0.2) * s, cy + (dy + 0.2) * s], fill=WHITE)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, SKY)


def _w_homogenize(d, cx, cy, s):
    # make uniform: mixed shapes on the left, an arrow, then three
    # identical circles on the right
    d.ellipse([cx - 1.05 * s, cy - 0.4 * s, cx - 0.75 * s, cy - 0.1 * s],
              fill=WHITE)
    d.rectangle([cx - 0.7 * s, cy - 0.4 * s, cx - 0.4 * s, cy - 0.1 * s],
                fill=SKY)
    _triangle(d, cx - 0.25 * s, cy - 0.25 * s, 0.28 * s, GOLD)
    arrow_right(d, cx - 0.1 * s, cx + 0.25 * s, cy - 0.25 * s, GOLD, w=7)
    for dx in (0.5, 0.78, 1.02):
        d.ellipse([cx + (dx - 0.1) * s, cy - 0.4 * s,
                   cx + (dx + 0.1) * s, cy - 0.1 * s], fill=WHITE)
    d.line([(cx - 1.05 * s, cy + 0.7 * s), (cx + 1.05 * s, cy + 0.7 * s)],
           fill=GOLD, width=6)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, RED)


def _w_homograph(d, cx, cy, s):
    # same spelling, different meaning: two identical tiles, a book
    # under one and a fish under the other
    _tile(d, cx - 0.55 * s, cy - 0.45 * s, 0.6 * s, WHITE)
    _tile(d, cx + 0.55 * s, cy - 0.45 * s, 0.6 * s, WHITE)
    book(d, cx - 0.55 * s, cy + 0.45 * s, 0.5 * s)
    fish(d, cx + 0.55 * s, cy + 0.45 * s, 0.5 * s, SKY)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_homologous(d, cx, cy, s):
    # the same form: two identical white squares, an equals sign
    d.rectangle([cx - 0.95 * s, cy - 0.5 * s, cx - 0.35 * s, cy + 0.1 * s],
                fill=WHITE)
    d.rectangle([cx + 0.35 * s, cy - 0.5 * s, cx + 0.95 * s, cy + 0.1 * s],
                fill=WHITE)
    d.line([(cx - 0.2 * s, cy + 0.55 * s), (cx + 0.2 * s, cy + 0.55 * s)],
           fill=GOLD, width=7)
    d.line([(cx - 0.2 * s, cy + 0.8 * s), (cx + 0.2 * s, cy + 0.8 * s)],
           fill=GOLD, width=7)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, RED)


def _w_homomorphic(d, cx, cy, s):
    # the same shape, another size: a small triangle growing into a
    # big triangle of the same shape
    _triangle(d, cx - 0.65 * s, cy + 0.05 * s, 0.45 * s, WHITE)
    arrow_right(d, cx - 0.2 * s, cx + 0.2 * s, cy + 0.05 * s, GOLD, w=7)
    _triangle(d, cx + 0.65 * s, cy, 0.8 * s, WHITE)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, SKY)


def _w_homonymy(d, cx, cy, s):
    # same sound, different meanings: two identical sound waves above
    # two different dots
    _sine(d, cx - 0.55 * s, cy - 0.5 * s, 0.45 * s, 0.15 * s, 2, GOLD, w=6)
    _sine(d, cx + 0.55 * s, cy - 0.5 * s, 0.45 * s, 0.15 * s, 2, GOLD, w=6)
    _dot(d, cx - 0.55 * s, cy + 0.45 * s, 0.16 * s, SKY)
    _dot(d, cx + 0.55 * s, cy + 0.45 * s, 0.16 * s, RED)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, WHITE)


def _w_homophobia(d, cx, cy, s):
    # fear / hatred of the same sex: two white figures, the heart
    # between them crossed out (homo- here is short for homosexual)
    figure(d, cx - 0.65 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    figure(d, cx + 0.65 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    heart(d, cx, cy - 0.55 * s, 0.4 * s, RED)
    redx(d, cx, cy - 0.55 * s, 0.4 * s, RED, 11)
    d.line([(cx - 1.05 * s, cy + 0.95 * s), (cx + 1.05 * s, cy + 0.95 * s)],
           fill=GOLD, width=6)


def _w_homophobic(d, cx, cy, s):
    # hating the same sex: one frowning figure turning from a heart
    # crossed out
    figure(d, cx - 0.35 * s, cy + 0.3 * s, 0.65 * s, WHITE)
    _frown(d, cx - 0.35 * s, cy + 0.3 * s, 0.65 * s)
    heart(d, cx + 0.7 * s, cy - 0.35 * s, 0.35 * s, RED)
    redx(d, cx + 0.7 * s, cy - 0.35 * s, 0.35 * s, RED, 10)
    arrow_left(d, cx + 1.15 * s, cx + 0.35 * s, cy + 0.7 * s, SKY, w=6)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_homophone(d, cx, cy, s):
    # same sound, different spelling: two identical notes above two
    # different-shaped tiles (square vs circle)
    music_note(d, cx - 0.55 * s, cy - 0.5 * s, 0.4 * s)
    music_note(d, cx + 0.55 * s, cy - 0.5 * s, 0.4 * s)
    d.rectangle([cx - 0.85 * s, cy + 0.15 * s, cx - 0.25 * s, cy + 0.75 * s],
                fill=WHITE)
    d.ellipse([cx + 0.25 * s, cy + 0.15 * s, cx + 0.85 * s, cy + 0.75 * s],
              fill=SKY)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_homopolar(d, cx, cy, s):
    # the same pole: two magnets side by side, both red ends up
    magnet(d, cx - 0.55 * s, cy + 0.1 * s, 0.55 * s, RED)
    magnet(d, cx + 0.55 * s, cy + 0.1 * s, 0.55 * s, RED)
    _plus(d, cx - 0.55 * s, cy - 0.75 * s, 0.18 * s, RED, w=7)
    _plus(d, cx + 0.55 * s, cy - 0.75 * s, 0.18 * s, RED, w=7)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, GOLD)


def _w_homorganic(d, cx, cy, s):
    # made at the same place: two identical speech bubbles from one
    # point
    _bubble(d, cx - 0.5 * s, cy - 0.35 * s, 0.5 * s, WHITE)
    _bubble(d, cx + 0.5 * s, cy - 0.35 * s, 0.5 * s, WHITE)
    _dot(d, cx, cy + 0.55 * s, 0.12 * s, GOLD)
    d.line([(cx, cy + 0.55 * s), (cx - 0.5 * s, cy + 0.1 * s)],
           fill=GOLD, width=5)
    d.line([(cx, cy + 0.55 * s), (cx + 0.5 * s, cy + 0.1 * s)],
           fill=GOLD, width=5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_homosexuality(d, cx, cy, s):
    # same-sex love: two white figures + heart, ringed
    ring(d, cx, cy + 0.05 * s, 0.95 * s, GOLD, 7)
    figure(d, cx - 0.55 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.35 * s, 0.55 * s)
    figure(d, cx + 0.55 * s, cy + 0.35 * s, 0.55 * s, WHITE)
    _smile(d, cx + 0.55 * s, cy + 0.35 * s, 0.55 * s)
    heart(d, cx, cy - 0.5 * s, 0.35 * s, RED)
    _dot(d, cx, cy - 0.95 * s, 0.09 * s, SKY)


def _w_homothermic(d, cx, cy, s):
    # the same heat kept steady: a thermometer with a steady column,
    # sun and snow balanced on either side
    _thermo(d, cx, cy - 0.05 * s, 0.7 * s)
    sun(d, cx - 0.95 * s, cy - 0.7 * s, 0.28 * s)
    snow(d, cx + 0.95 * s, cy - 0.7 * s, 0.28 * s)
    d.line([(cx - 1.05 * s, cy + 0.9 * s), (cx + 1.05 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_pre1_hetero(d, cx, cy, s):
    """hetero- thumbnail: different things — circle, square, triangle."""
    d.ellipse([cx - 1.05 * s, cy - 0.4 * s, cx - 0.45 * s, cy + 0.2 * s],
              fill=WHITE)
    d.rectangle([cx - 0.25 * s, cy - 0.4 * s, cx + 0.35 * s, cy + 0.2 * s],
                fill=SKY)
    _triangle(d, cx + 0.75 * s, cy - 0.1 * s, 0.55 * s, GOLD)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, RED)


def _p_prefix_pre1_hexa(d, cx, cy, s):
    """hexa- thumbnail: six — a hexagon with the number 6 inside."""
    _hexagon(d, cx, cy, 0.9 * s, outline=WHITE, w=9)
    txt(d, cx, cy - 0.02 * s, '6', 72)
    _dot(d, cx, cy + 0.95 * s, 0.09 * s, GOLD)


def _p_prefix_pre1_homo(d, cx, cy, s):
    """homo- thumbnail: the same things — three identical circles."""
    for dx in (-0.65, 0, 0.65):
        d.ellipse([cx + (dx - 0.28) * s, cy - 0.28 * s,
                   cx + (dx + 0.28) * s, cy + 0.28 * s], fill=WHITE)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ registry
PICTOS = {
    'heterodox': _w_heterodox, 'heterogeneous': _w_heterogeneous,
    'heterosexual': _w_heterosexual, 'heterochromia': _w_heterochromia,
    'heteroclite': _w_heteroclite, 'heterocyclic': _w_heterocyclic,
    'heterodont': _w_heterodont, 'heterodoxy': _w_heterodoxy,
    'heterodyne': _w_heterodyne, 'heteroecious': _w_heteroecious,
    'heterogamous': _w_heterogamous, 'heterogamy': _w_heterogamy,
    'heterogeneity': _w_heterogeneity, 'heteromorphic': _w_heteromorphic,
    'heteronym': _w_heteronym, 'heteroplasty': _w_heteroplasty,
    'heterosexuality': _w_heterosexuality, 'heterosis': _w_heterosis,
    'heterosphere': _w_heterosphere, 'heterotopic': _w_heterotopic,
    'heterotrophic': _w_heterotrophic, 'heterozygous': _w_heterozygous,
    'hexagon': _w_hexagon, 'hexagonal': _w_hexagonal,
    'hexameter': _w_hexameter, 'hexachlorophene': _w_hexachlorophene,
    'hexacord': _w_hexacord, 'hexadecimal': _w_hexadecimal,
    'hexagram': _w_hexagram, 'hexahedron': _w_hexahedron,
    'hexamer': _w_hexamer, 'hexane': _w_hexane,
    'hexangular': _w_hexangular, 'hexapla': _w_hexapla,
    'hexaplaric': _w_hexaplaric, 'hexapod': _w_hexapod,
    'hexarch': _w_hexarch, 'hexarchy': _w_hexarchy,
    'hexastyle': _w_hexastyle, 'hexathlete': _w_hexathlete,
    'hexathlon': _w_hexathlon, 'hexatomic': _w_hexatomic,
    'hexavalent': _w_hexavalent, 'hexose': _w_hexose,
    'homogeneous': _w_homogeneous, 'homonym': _w_homonym,
    'homosexual': _w_homosexual, 'homocentric': _w_homocentric,
    'homochromatic': _w_homochromatic, 'homodromous': _w_homodromous,
    'homogamy': _w_homogamy, 'homogeneity': _w_homogeneity,
    'homogenize': _w_homogenize, 'homograph': _w_homograph,
    'homologous': _w_homologous, 'homomorphic': _w_homomorphic,
    'homonymy': _w_homonymy, 'homophobia': _w_homophobia,
    'homophobic': _w_homophobic, 'homophone': _w_homophone,
    'homopolar': _w_homopolar, 'homorganic': _w_homorganic,
    'homosexuality': _w_homosexuality, 'homothermic': _w_homothermic,
    'prefix-pre1-hetero': _p_prefix_pre1_hetero,
    'prefix-pre1-hexa': _p_prefix_pre1_hexa,
    'prefix-pre1-homo': _p_prefix_pre1_homo,
}
