#!/usr/bin/env python3
"""Pictograms for Pictorary — Batch 7 Run 7A: 1級 prefixes
astro- / back- / belli- / crypto- / demo- (105 words + 5 thumbnails).

Style: same flat pictogram style as picto_v20_run1 (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only.
NO star shape anywhere (user decision 2026-12-23 「星はなくそう」):
the star() helper is not imported; small gold dots / plus marks are
used as accents instead.

Meanings follow data.json words[].meaning with the notes in
tools/batch7-run1-clean.json applied. Hard-to-picture abstract words
use a simple concrete symbol, object or diagram/arrow motif, never blank.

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


def _rocket(d, cx, cy, s, color=WHITE):
    """Small rocket pointing up-right."""
    d.polygon([(cx - 0.35 * s, cy + 0.6 * s), (cx, cy - 0.9 * s),
               (cx + 0.35 * s, cy + 0.6 * s)], fill=color)
    d.polygon([(cx - 0.35 * s, cy + 0.6 * s), (cx - 0.7 * s, cy + 0.9 * s),
               (cx - 0.15 * s, cy + 0.6 * s)], fill=RED)
    d.polygon([(cx + 0.35 * s, cy + 0.6 * s), (cx + 0.7 * s, cy + 0.9 * s),
               (cx + 0.15 * s, cy + 0.6 * s)], fill=RED)
    d.ellipse([cx - 0.14 * s, cy - 0.35 * s, cx + 0.14 * s, cy - 0.07 * s],
              fill=SKY)


def _planet(d, cx, cy, s, color=SKY, ring_color=GOLD):
    """A planet with a tilted ring."""
    d.ellipse([cx - 0.6 * s, cy - 0.6 * s, cx + 0.6 * s, cy + 0.6 * s],
              fill=color)
    d.ellipse([cx - 0.6 * s, cy - 0.6 * s, cx + 0.6 * s, cy + 0.6 * s],
              outline=WHITE, width=5)
    d.arc([cx - 1.05 * s, cy - 0.55 * s, cx + 1.05 * s, cy + 0.55 * s],
          start=195, end=345, fill=ring_color, width=8)
    d.arc([cx - 1.05 * s, cy - 0.55 * s, cx + 1.05 * s, cy + 0.55 * s],
          start=15, end=165, fill=ring_color, width=8)


def _telescope(d, cx, cy, s, color=WHITE):
    """A telescope on a tripod, pointing up-left."""
    d.polygon([(cx - 0.55 * s, cy - 0.35 * s), (cx + 0.55 * s, cy - 0.75 * s),
               (cx + 0.75 * s, cy - 0.45 * s), (cx - 0.35 * s, cy - 0.05 * s)],
              fill=color)
    d.ellipse([cx - 0.62 * s, cy - 0.42 * s, cx - 0.28 * s, cy - 0.08 * s],
              fill=SKY)
    d.line([(cx + 0.1 * s, cy - 0.3 * s), (cx + 0.1 * s, cy + 0.9 * s)],
           fill=color, width=7)
    d.line([(cx + 0.1 * s, cy + 0.2 * s), (cx - 0.45 * s, cy + 0.9 * s)],
           fill=color, width=7)
    d.line([(cx + 0.1 * s, cy + 0.2 * s), (cx + 0.65 * s, cy + 0.9 * s)],
           fill=color, width=7)


def _sword(d, cx, cy, s, angle=0, color=WHITE):
    """A simple sword: blade + gold guard + handle. angle in degrees."""
    a = math.radians(angle)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    bx, by = cx + ux * 0.9 * s, cy + uy * 0.9 * s
    d.polygon([(cx + px * 0.12 * s, cy + py * 0.12 * s),
               (bx + px * 0.12 * s, by + py * 0.12 * s),
               (bx + ux * 0.25 * s, by + uy * 0.25 * s),
               (bx - px * 0.12 * s, by - py * 0.12 * s),
               (cx - px * 0.12 * s, cy - py * 0.12 * s)], fill=color)
    gx, gy = cx - ux * 0.05 * s, cy - uy * 0.05 * s
    d.line([(gx + px * 0.35 * s, gy + py * 0.35 * s),
            (gx - px * 0.35 * s, gy - py * 0.35 * s)], fill=GOLD, width=7)
    hx, hy = cx - ux * 0.35 * s, cy - uy * 0.35 * s
    d.line([(hx, hy), (cx - ux * 0.55 * s, cy - uy * 0.55 * s)],
           fill=ORANGE, width=8)


def _crossed_swords(d, cx, cy, s, color=WHITE):
    _sword(d, cx - 0.15 * s, cy, 0.8 * s, angle=-45, color=color)
    _sword(d, cx + 0.15 * s, cy, 0.8 * s, angle=45, color=color)


def _dome(d, cx, cy, s, color=WHITE):
    """Observatory dome: half circle with a slit."""
    d.pieslice([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.9 * s],
               180, 360, fill=color)
    d.rectangle([cx - 0.9 * s, cy + 0.85 * s, cx + 0.9 * s, cy + 1.0 * s],
                fill=color)
    d.rectangle([cx - 0.12 * s, cy - 0.85 * s, cx + 0.12 * s, cy - 0.1 * s],
                fill=NAVY)


def _bars(d, cx, cy, s, heights=(0.5, 0.9, 0.7), color=GOLD):
    """Small bar chart, three bars."""
    for i, h in enumerate(heights):
        x = cx + (i - 1) * 0.55 * s
        d.rectangle([x - 0.2 * s, cy + 0.5 * s - h * s,
                     x + 0.2 * s, cy + 0.5 * s], fill=color)
    d.line([(cx - 0.9 * s, cy + 0.5 * s), (cx + 0.9 * s, cy + 0.5 * s)],
           fill=WHITE, width=6)


def _ballot(d, cx, cy, s, color=WHITE):
    """A ballot box with a slot and a paper going in."""
    d.rectangle([cx - 0.7 * s, cy - 0.2 * s, cx + 0.7 * s, cy + 0.85 * s],
                fill=color)
    d.line([(cx - 0.35 * s, cy - 0.2 * s), (cx + 0.35 * s, cy - 0.2 * s)],
           fill=NAVY, width=7)
    d.polygon([(cx - 0.3 * s, cy - 0.2 * s), (cx + 0.25 * s, cy - 0.2 * s),
               (cx + 0.15 * s, cy - 0.85 * s), (cx - 0.4 * s, cy - 0.85 * s)],
              fill=SKY)
    check(d, cx, cy + 0.35 * s, 0.3 * s, GREEN)


def _podium(d, cx, cy, s, color=WHITE):
    d.polygon([(cx - 0.6 * s, cy - 0.5 * s), (cx + 0.6 * s, cy - 0.5 * s),
               (cx + 0.45 * s, cy + 0.9 * s), (cx - 0.45 * s, cy + 0.9 * s)],
              fill=color)
    d.line([(cx - 0.6 * s, cy - 0.5 * s), (cx + 0.6 * s, cy - 0.5 * s)],
           fill=GOLD, width=8)


def _bench(d, cx, cy, s, color=WHITE):
    """A simple bench: seat + back + legs."""
    d.rectangle([cx - 0.8 * s, cy - 0.1 * s, cx + 0.8 * s, cy + 0.15 * s],
                fill=color)
    d.rectangle([cx - 0.8 * s, cy - 0.85 * s, cx - 0.62 * s, cy - 0.1 * s],
                fill=color)
    d.line([(cx - 0.65 * s, cy + 0.15 * s), (cx - 0.65 * s, cy + 0.9 * s)],
           fill=color, width=7)
    d.line([(cx + 0.65 * s, cy + 0.15 * s), (cx + 0.65 * s, cy + 0.9 * s)],
           fill=color, width=7)


def _racket(d, cx, cy, s, color=WHITE):
    """Tennis racket: ring head + handle."""
    ring(d, cx, cy - 0.3 * s, 0.55 * s, color, 8)
    d.line([(cx, cy + 0.25 * s), (cx, cy + 1.0 * s)], fill=color, width=9)
    d.line([(cx - 0.45 * s, cy - 0.3 * s), (cx + 0.45 * s, cy - 0.3 * s)],
           fill=color, width=5)
    d.line([(cx, cy - 0.8 * s), (cx, cy + 0.2 * s)], fill=color, width=5)


def _footprint(d, cx, cy, s, color=WHITE):
    """One footprint: heel ellipse + four toe dots."""
    d.ellipse([cx - 0.3 * s, cy - 0.1 * s, cx + 0.3 * s, cy + 0.7 * s],
              fill=color)
    for dx in (-0.3, -0.1, 0.1, 0.3):
        _dot(d, cx + dx * s, cy - 0.35 * s, 0.09 * s, color)


def _virus(d, cx, cy, s, color=GREEN):
    """Spiky virus blob."""
    for k in range(8):
        a = k * math.pi / 4
        x0, y0 = cx + 0.55 * s * math.cos(a), cy + 0.55 * s * math.sin(a)
        x1, y1 = cx + 0.9 * s * math.cos(a), cy + 0.9 * s * math.sin(a)
        d.line([(x0, y0), (x1, y1)], fill=color, width=8)
    d.ellipse([cx - 0.55 * s, cy - 0.55 * s, cx + 0.55 * s, cy + 0.55 * s],
              fill=color)
    _dot(d, cx - 0.2 * s, cy - 0.15 * s, 0.1 * s, NAVY)
    _dot(d, cx + 0.2 * s, cy + 0.1 * s, 0.1 * s, NAVY)


def _arch(d, cx, cy, s, color=WHITE):
    """A stone arch doorway."""
    d.arc([cx - 0.7 * s, cy - 0.8 * s, cx + 0.7 * s, cy + 0.8 * s],
          180, 360, fill=color, width=10)
    d.line([(cx - 0.7 * s, cy), (cx - 0.7 * s, cy + 0.9 * s)],
           fill=color, width=10)
    d.line([(cx + 0.7 * s, cy), (cx + 0.7 * s, cy + 0.9 * s)],
           fill=color, width=10)
    d.line([(cx - 0.7 * s, cy + 0.9 * s), (cx + 0.7 * s, cy + 0.9 * s)],
           fill=color, width=8)


def _fist(d, cx, cy, s, color=WHITE):
    """Raised fist: rounded block + thumb bump."""
    d.rounded_rectangle([cx - 0.45 * s, cy - 0.5 * s, cx + 0.45 * s,
                         cy + 0.4 * s], radius=int(0.15 * s), fill=color)
    d.ellipse([cx - 0.5 * s, cy - 0.1 * s, cx - 0.1 * s, cy + 0.3 * s],
              fill=color)
    d.rectangle([cx - 0.15 * s, cy + 0.4 * s, cx + 0.15 * s, cy + 0.95 * s],
                fill=color)


def _crater(d, cx, cy, s, color=WHITE):
    """A meteor crater: rim ring + bowl + impact rays."""
    d.ellipse([cx - 0.9 * s, cy - 0.45 * s, cx + 0.9 * s, cy + 0.45 * s],
              outline=color, width=8)
    d.ellipse([cx - 0.5 * s, cy - 0.25 * s, cx + 0.5 * s, cy + 0.25 * s],
              fill=SKY)
    for a in (200, 250, 290, 340):
        r = math.radians(a)
        d.line([(cx + 0.95 * s * math.cos(r), cy + 0.5 * s * math.sin(r)),
                (cx + 1.3 * s * math.cos(r), cy + 0.7 * s * math.sin(r))],
               fill=GOLD, width=6)


def _compass(d, cx, cy, s, color=WHITE):
    """A compass: ring + needle pointing up."""
    ring(d, cx, cy, 0.8 * s, color, 8)
    d.polygon([(cx, cy - 0.6 * s), (cx + 0.18 * s, cy),
               (cx, cy + 0.6 * s), (cx - 0.18 * s, cy)], fill=RED)
    d.polygon([(cx, cy - 0.6 * s), (cx + 0.18 * s, cy),
               (cx, cy + 0.6 * s), (cx - 0.18 * s, cy)], outline=WHITE,
              width=4)
    _dot(d, cx, cy, 0.1 * s, GOLD)


def _flask(d, cx, cy, s, color=SKY):
    """Erlenmeyer flask with liquid."""
    d.polygon([(cx - 0.15 * s, cy - 0.9 * s), (cx + 0.15 * s, cy - 0.9 * s),
               (cx + 0.7 * s, cy + 0.7 * s), (cx - 0.7 * s, cy + 0.7 * s)],
              outline=color, width=7)
    d.polygon([(cx - 0.45 * s, cy + 0.15 * s), (cx + 0.45 * s, cy + 0.15 * s),
               (cx + 0.6 * s, cy + 0.6 * s), (cx - 0.6 * s, cy + 0.6 * s)],
              fill=color)


def _mountain(d, cx, cy, s, color=WHITE):
    d.polygon([(cx - 0.9 * s, cy + 0.8 * s), (cx, cy - 0.8 * s),
               (cx + 0.9 * s, cy + 0.8 * s)], fill=color)
    d.polygon([(cx - 0.25 * s, cy - 0.55 * s), (cx, cy - 0.8 * s),
               (cx + 0.25 * s, cy - 0.55 * s), (cx, cy - 0.3 * s)],
              fill=SKY)


def _zodiac(d, cx, cy, s, color=GOLD):
    """Zodiac wheel: outer ring + 12 dots + inner ring."""
    ring(d, cx, cy, 0.85 * s, color, 8)
    ring(d, cx, cy, 0.5 * s, color, 6)
    for k in range(12):
        a = k * math.pi / 6
        _dot(d, cx + 0.68 * s * math.cos(a), cy + 0.68 * s * math.sin(a),
             0.07 * s, color)
    _dot(d, cx, cy, 0.1 * s, WHITE)


def _orbit(d, cx, cy, s, color=GOLD):
    """Elliptical orbit with a small planet on it."""
    d.ellipse([cx - 1.1 * s, cy - 0.5 * s, cx + 1.1 * s, cy + 0.5 * s],
              outline=color, width=6)
    _dot(d, cx + 0.85 * s, cy - 0.3 * s, 0.12 * s, SKY)


# ------------------------------------------------------------------ astro-
def _w_astrophysics(d, cx, cy, s):
    # physics of the heavens: planet + orbiting dots (atoms/orbits)
    _planet(d, cx, cy + 0.1 * s, 0.7 * s)
    _orbit(d, cx, cy + 0.1 * s, 0.9 * s)
    _dot(d, cx - 1.05 * s, cy - 0.8 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.05 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_astrobiology(d, cx, cy, s):
    # life in space: a sprout growing on a planet
    _planet(d, cx, cy + 0.25 * s, 0.65 * s)
    sprout(d, cx, cy - 0.75 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_astronomy(d, cx, cy, s):
    # the study of the sky: telescope + moon
    _telescope(d, cx - 0.25 * s, cy + 0.15 * s, 0.8 * s)
    moon(d, cx + 0.85 * s, cy - 0.75 * s, 0.3 * s)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_astronaut(d, cx, cy, s):
    # space traveller: figure in a round helmet, floating
    figure(d, cx, cy + 0.25 * s, 0.7 * s, WHITE)
    ring(d, cx, cy - 0.35 * s, 0.42 * s, WHITE, 8)
    d.ellipse([cx - 0.28 * s, cy - 0.6 * s, cx + 0.28 * s, cy - 0.1 * s],
              fill=SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_astrologer(d, cx, cy, s):
    # one who reads the stars: figure + zodiac wheel
    figure(d, cx - 0.55 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.25 * s, 0.6 * s)
    _zodiac(d, cx + 0.55 * s, cy - 0.15 * s, 0.55 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_astrology(d, cx, cy, s):
    # star lore: zodiac wheel under a crescent moon
    _zodiac(d, cx, cy + 0.15 * s, 0.7 * s)
    moon(d, cx + 0.85 * s, cy - 0.8 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_astrometry(d, cx, cy, s):
    # measuring star positions: planet in crosshairs
    _planet(d, cx, cy, 0.55 * s, SKY, GOLD)
    d.line([(cx - 1.1 * s, cy), (cx - 0.75 * s, cy)], fill=GOLD, width=7)
    d.line([(cx + 0.75 * s, cy), (cx + 1.1 * s, cy)], fill=GOLD, width=7)
    d.line([(cx, cy - 1.1 * s), (cx, cy - 0.75 * s)], fill=GOLD, width=7)
    d.line([(cx, cy + 0.75 * s), (cx, cy + 1.1 * s)], fill=GOLD, width=7)
    _dot(d, cx, cy, 0.09 * s, RED)


def _w_astrophotography(d, cx, cy, s):
    # photographing the sky: camera + moon
    photo(d, cx - 0.25 * s, cy + 0.2 * s, 0.7 * s)
    moon(d, cx + 0.85 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_astrodynamics(d, cx, cy, s):
    # motion of bodies in space: sun + orbit + rocket on it
    sun(d, cx - 0.55 * s, cy + 0.1 * s, 0.35 * s)
    _orbit(d, cx + 0.15 * s, cy + 0.1 * s, 0.8 * s)
    _rocket(d, cx + 0.85 * s, cy - 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_astrochemistry(d, cx, cy, s):
    # chemistry in space: flask + planet
    _flask(d, cx - 0.45 * s, cy + 0.15 * s, 0.7 * s)
    _planet(d, cx + 0.65 * s, cy - 0.5 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_astrogeology(d, cx, cy, s):
    # geology of planets: planet + mountain
    _planet(d, cx, cy - 0.45 * s, 0.5 * s)
    _mountain(d, cx - 0.45 * s, cy + 0.45 * s, 0.55 * s)
    _mountain(d, cx + 0.55 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_astrolabe(d, cx, cy, s):
    # old star-measuring disc: ringed disc with spokes + pointer
    ring(d, cx, cy, 0.85 * s, GOLD, 9)
    ring(d, cx, cy, 0.55 * s, WHITE, 6)
    for a in (0, 45, 90, 135):
        r = math.radians(a)
        d.line([(cx - 0.55 * s * math.cos(r), cy - 0.55 * s * math.sin(r)),
                (cx + 0.55 * s * math.cos(r), cy + 0.55 * s * math.sin(r))],
               fill=WHITE, width=5)
    d.line([(cx, cy), (cx + 0.85 * s, cy - 0.85 * s)], fill=RED, width=7)
    _dot(d, cx, cy, 0.1 * s, GOLD)


def _w_astrobleme(d, cx, cy, s):
    # scar left by a meteor impact: crater + falling rock
    _crater(d, cx, cy + 0.35 * s, 0.8 * s)
    d.ellipse([cx + 0.55 * s, cy - 0.85 * s, cx + 1.05 * s, cy - 0.35 * s],
              fill=ORANGE)
    d.line([(cx + 0.8 * s, cy - 0.35 * s), (cx + 0.45 * s, cy + 0.05 * s)],
           fill=GOLD, width=6)


def _w_astrocompass(d, cx, cy, s):
    # compass that reads the stars: compass + moon
    _compass(d, cx - 0.15 * s, cy + 0.1 * s, 0.75 * s)
    moon(d, cx + 0.9 * s, cy - 0.8 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_astrosphere(d, cx, cy, s):
    # the bubble of a star's wind: sun inside a big ring
    sun(d, cx, cy, 0.4 * s)
    ring(d, cx, cy, 0.95 * s, SKY, 8)
    _dot(d, cx - 0.95 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, GOLD)
    wind_lines(d, cx, cy + 0.55 * s, 0.35 * s, 1, SKY)


def _w_astrograph(d, cx, cy, s):
    # camera-telescope for sky photos: telescope + photo frame
    _telescope(d, cx - 0.3 * s, cy + 0.1 * s, 0.75 * s)
    photo(d, cx + 0.8 * s, cy - 0.6 * s, 0.35 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_astromancy(d, cx, cy, s):
    # fortune-telling by stars: crystal ball + moon + dots
    d.ellipse([cx - 0.6 * s, cy - 0.5 * s, cx + 0.6 * s, cy + 0.7 * s],
              fill=SKY)
    d.ellipse([cx - 0.6 * s, cy - 0.5 * s, cx + 0.6 * s, cy + 0.7 * s],
              outline=WHITE, width=6)
    moon(d, cx, cy - 0.1 * s, 0.22 * s)
    d.rectangle([cx - 0.5 * s, cy + 0.7 * s, cx + 0.5 * s, cy + 0.95 * s],
                fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_astroparticle(d, cx, cy, s):
    # particles from space: two tiny dots colliding in a burst
    _dot(d, cx - 0.45 * s, cy - 0.1 * s, 0.16 * s, SKY)
    _dot(d, cx + 0.45 * s, cy - 0.1 * s, 0.16 * s, GOLD)
    for a in (20, 70, 110, 160, 200, 250, 290, 340):
        r = math.radians(a)
        d.line([(cx + 0.35 * s * math.cos(r), cy - 0.1 * s + 0.35 * s * math.sin(r)),
                (cx + 0.7 * s * math.cos(r), cy - 0.1 * s + 0.7 * s * math.sin(r))],
               fill=WHITE, width=6)
    _dot(d, cx, cy - 0.1 * s, 0.12 * s, RED)


def _w_astrobotany(d, cx, cy, s):
    # plants in space: sprout + planet + sun
    sprout(d, cx - 0.5 * s, cy + 0.3 * s, 0.6 * s)
    _planet(d, cx + 0.55 * s, cy - 0.35 * s, 0.45 * s)
    sun(d, cx + 0.85 * s, cy + 0.6 * s, 0.2 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_astrometeorology(d, cx, cy, s):
    # old star-based weather lore: cloud + sun + moon together
    cloud(d, cx - 0.15 * s, cy + 0.25 * s, 0.7 * s)
    sun(d, cx - 0.85 * s, cy - 0.65 * s, 0.28 * s)
    moon(d, cx + 0.85 * s, cy - 0.65 * s, 0.25 * s)
    _dot(d, cx, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_astroid(d, cx, cy, s):
    # a four-cusped star curve: plotted on axes, so it reads as the
    # maths curve (x^2/3 + y^2/3 = a^2/3), not a star decoration
    d.line([(cx - 1.1 * s, cy), (cx + 1.1 * s, cy)], fill=WHITE, width=5)
    d.line([(cx, cy - 1.1 * s), (cx, cy + 1.1 * s)], fill=WHITE, width=5)
    pts = []
    for k in range(49):
        t = k * math.pi * 2 / 48
        x = cx + 0.85 * s * (math.cos(t) ** 3)
        y = cy + 0.85 * s * (math.sin(t) ** 3)
        pts.append((x, y))
    d.line(pts + [pts[0]], fill=GOLD, width=9, joint='curve')
    _dot(d, cx, cy, 0.1 * s, SKY)


def _w_astrodome(d, cx, cy, s):
    # dome for watching the sky: dome + telescope slit + moon
    _dome(d, cx, cy + 0.15 * s, 0.8 * s)
    moon(d, cx + 0.9 * s, cy - 0.8 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ back-
def _w_backlash(d, cx, cy, s):
    # strong angry reaction: figure recoiling from a big red back-arrow
    figure(d, cx + 0.45 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _frown(d, cx + 0.45 * s, cy + 0.25 * s, 0.6 * s)
    arrow_left(d, cx - 1.0 * s, cx - 0.1 * s, cy - 0.45 * s, RED, 10)
    _bolt(d, cx - 0.55 * s, cy + 0.55 * s, 0.35 * s, RED)


def _w_backfire(d, cx, cy, s):
    # a plan that turns on its maker: flame + U-turn arrow
    flame(d, cx - 0.35 * s, cy + 0.1 * s, 0.6 * s)
    d.arc([cx - 0.6 * s, cy - 0.9 * s, cx + 1.1 * s, cy + 0.4 * s],
          start=270, end=90, fill=RED, width=8)
    d.polygon([(cx + 1.1 * s, cy - 0.25 * s), (cx + 1.1 * s, cy + 0.25 * s),
               (cx + 0.65 * s, cy)], fill=RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_backtrack(d, cx, cy, s):
    # going back over one's path: footprints + U-turn arrow
    _footprint(d, cx - 0.55 * s, cy + 0.3 * s, 0.35 * s, WHITE)
    _footprint(d, cx + 0.15 * s, cy + 0.3 * s, 0.35 * s, SKY)
    d.arc([cx - 0.9 * s, cy - 1.0 * s, cx + 0.9 * s, cy + 0.1 * s],
          start=180, end=360, fill=GOLD, width=8)
    d.polygon([(cx - 0.9 * s, cy - 0.45 * s), (cx - 0.9 * s, cy + 0.05 * s),
               (cx - 1.25 * s, cy - 0.2 * s)], fill=GOLD)


def _w_background(d, cx, cy, s):
    # what lies behind: hills + sun behind a figure in front
    _mountain(d, cx - 0.5 * s, cy - 0.1 * s, 0.6 * s, SKY)
    sun(d, cx + 0.75 * s, cy - 0.6 * s, 0.28 * s)
    figure(d, cx, cy + 0.45 * s, 0.6 * s, WHITE)
    _smile(d, cx, cy + 0.45 * s, 0.6 * s)


def _w_backdrop(d, cx, cy, s):
    # a stage curtain: red drapes + gold rod
    d.rectangle([cx - 1.05 * s, cy - 0.9 * s, cx - 0.15 * s, cy + 0.9 * s],
                fill=RED)
    d.rectangle([cx + 0.15 * s, cy - 0.9 * s, cx + 1.05 * s, cy + 0.9 * s],
                fill=RED)
    d.line([(cx - 1.1 * s, cy - 0.9 * s), (cx + 1.1 * s, cy - 0.9 * s)],
           fill=GOLD, width=8)
    _dot(d, cx, cy, 0.12 * s, GOLD)


def _w_backdoor(d, cx, cy, s):
    # a rear entrance: house + small side door + arrow
    house(d, cx - 0.2 * s, cy + 0.1 * s, 0.75 * s)
    d.rectangle([cx + 0.55 * s, cy + 0.35 * s, cx + 0.95 * s, cy + 0.85 * s],
                fill=ORANGE)
    arrow_left(d, cx + 0.35 * s, cx + 0.95 * s, cy + 0.6 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_backend(d, cx, cy, s):
    # hidden server work: a box server + gear
    box(d, cx - 0.35 * s, cy + 0.15 * s, 0.7 * s)
    d.line([(cx - 0.8 * s, cy - 0.15 * s), (cx + 0.1 * s, cy - 0.15 * s)],
           fill=NAVY, width=6)
    d.line([(cx - 0.8 * s, cy + 0.15 * s), (cx + 0.1 * s, cy + 0.15 * s)],
           fill=NAVY, width=6)
    gear(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_backlog(d, cx, cy, s):
    # work piling up unprocessed: stacked boxes + clock
    box(d, cx - 0.35 * s, cy + 0.55 * s, 0.55 * s)
    box(d, cx - 0.35 * s, cy - 0.15 * s, 0.55 * s, SKY)
    box(d, cx - 0.35 * s, cy - 0.85 * s, 0.55 * s)
    clock(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s)
    _dot(d, cx + 0.95 * s, cy + 0.85 * s, 0.09 * s, RED)


def _w_backup(d, cx, cy, s):
    # a spare copy kept ready: two boxes, one behind, with a check
    box(d, cx + 0.35 * s, cy - 0.15 * s, 0.55 * s, SKY)
    box(d, cx - 0.3 * s, cy + 0.25 * s, 0.6 * s)
    check(d, cx + 0.75 * s, cy + 0.65 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_backwash(d, cx, cy, s):
    # water flowing back: waves + arrow pointing back
    waves(d, cx, cy + 0.4 * s, 0.7 * s)
    arrow_left(d, cx - 1.0 * s, cx + 1.0 * s, cy - 0.55 * s, SKY, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_backwater(d, cx, cy, s):
    # still, left-behind water: a pond + reeds + a lone tree
    d.ellipse([cx - 1.0 * s, cy + 0.2 * s, cx + 1.0 * s, cy + 0.9 * s],
              fill=SKY)
    tree(d, cx + 0.55 * s, cy - 0.25 * s, 0.45 * s)
    d.line([(cx - 0.7 * s, cy - 0.3 * s), (cx - 0.7 * s, cy + 0.25 * s)],
           fill=GREEN, width=7)
    d.line([(cx - 0.5 * s, cy - 0.45 * s), (cx - 0.5 * s, cy + 0.25 * s)],
           fill=GREEN, width=7)


def _w_backwoods(d, cx, cy, s):
    # deep remote forest: three trees + a small cabin
    tree(d, cx - 0.7 * s, cy - 0.1 * s, 0.55 * s)
    tree(d, cx + 0.75 * s, cy - 0.15 * s, 0.5 * s)
    house(d, cx, cy + 0.45 * s, 0.45 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_backbite(d, cx, cy, s):
    # gossip behind someone's back: two figures, whisper bubble behind
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    figure(d, cx + 0.55 * s, cy + 0.2 * s, 0.6 * s, SKY)
    _bubble(d, cx + 0.55 * s, cy - 0.75 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_backbench(d, cx, cy, s):
    # back-row seats: two bench rows, a figure seated at the back
    _bench(d, cx, cy - 0.35 * s, 0.7 * s, SKY)
    _bench(d, cx, cy + 0.55 * s, 0.8 * s)
    figure(d, cx, cy + 0.15 * s, 0.5 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_backbreaker(d, cx, cy, s):
    # crushing hard labour: a figure bent under a huge box
    figure(d, cx - 0.35 * s, cy + 0.35 * s, 0.6 * s, WHITE)
    box(d, cx + 0.35 * s, cy - 0.35 * s, 0.7 * s, ORANGE)
    d.line([(cx - 0.35 * s, cy - 0.15 * s), (cx + 0.35 * s, cy - 0.35 * s)],
           fill=RED, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_backdate(d, cx, cy, s):
    # dating something earlier: calendar + arrow to an earlier day
    calendar(d, cx + 0.15 * s, cy + 0.1 * s, 0.75 * s)
    arrow_left(d, cx - 1.05 * s, cx - 0.45 * s, cy - 0.65 * s, GOLD, 9)
    _dot(d, cx + 0.95 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_backflip(d, cx, cy, s):
    # a backwards somersault: figure under a curved flip arrow
    figure(d, cx, cy + 0.35 * s, 0.6 * s, WHITE)
    _arms_up(d, cx, cy + 0.35 * s, 0.6 * s)
    d.arc([cx - 0.9 * s, cy - 1.0 * s, cx + 0.9 * s, cy + 0.6 * s],
          start=180, end=360, fill=GOLD, width=8)
    d.polygon([(cx - 0.9 * s, cy - 0.2 * s), (cx - 0.9 * s, cy + 0.3 * s),
               (cx - 1.25 * s, cy + 0.05 * s)], fill=GOLD)


def _w_backhand(d, cx, cy, s):
    # a backhand stroke: racket tilted, ball flying off it
    a = math.radians(30)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    hx, hy = cx - 0.25 * s, cy + 0.1 * s
    pts = []
    for k in range(33):
        t = k * math.pi * 2 / 32
        pts.append((hx + (0.55 * s * math.cos(t)) * ux
                    + (0.42 * s * math.sin(t)) * px,
                    hy - 0.35 * s + (0.55 * s * math.cos(t)) * uy
                    + (0.42 * s * math.sin(t)) * py))
    d.line(pts + [pts[0]], fill=WHITE, width=9, joint='curve')
    d.line([(hx + px * 0.45 * s, hy - 0.35 * s + py * 0.45 * s),
            (hx - px * 0.45 * s, hy - 0.35 * s - py * 0.45 * s)],
           fill=WHITE, width=5)
    d.line([(hx + ux * 0.55 * s, hy - 0.35 * s + uy * 0.55 * s),
            (hx - ux * 0.55 * s, hy - 0.35 * s - uy * 0.55 * s)],
           fill=WHITE, width=5)
    d.line([(hx + ux * 0.55 * s, hy - 0.35 * s + uy * 0.55 * s),
            (hx + ux * 1.05 * s, hy - 0.35 * s + uy * 1.05 * s)],
           fill=WHITE, width=9)
    d.ellipse([cx + 0.7 * s, cy - 0.7 * s, cx + 1.1 * s, cy - 0.3 * s],
              fill=GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_backlist(d, cx, cy, s):
    # a publisher's older titles: a stack of books + a list
    d.rectangle([cx - 0.9 * s, cy - 0.7 * s, cx + 0.2 * s, cy - 0.4 * s],
                fill=WHITE)
    d.rectangle([cx - 0.9 * s, cy - 0.3 * s, cx + 0.2 * s, cy],
                fill=SKY)
    d.rectangle([cx - 0.9 * s, cy + 0.1 * s, cx + 0.2 * s, cy + 0.4 * s],
                fill=GOLD)
    doc(d, cx + 0.7 * s, cy + 0.1 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_backpedal(d, cx, cy, s):
    # pedalling backwards / taking words back: wheel + back arrow
    wheel(d, cx - 0.15 * s, cy + 0.15 * s, 0.7 * s)
    arrow_left(d, cx - 0.1 * s, cx + 1.05 * s, cy - 0.75 * s, GOLD, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_backroom(d, cx, cy, s):
    # a secret inner room: a closed door + a lock
    d.rectangle([cx - 0.7 * s, cy - 0.9 * s, cx + 0.7 * s, cy + 0.9 * s],
                fill=WHITE)
    d.rectangle([cx - 0.7 * s, cy - 0.9 * s, cx + 0.7 * s, cy + 0.9 * s],
                outline=NAVY, width=6)
    d.ellipse([cx - 0.12 * s, cy - 0.05 * s, cx + 0.12 * s, cy + 0.2 * s],
              fill=GOLD)
    lock(d, cx + 0.85 * s, cy + 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_backseat(d, cx, cy, s):
    # the rear seat of a car: car + a highlighted back seat
    car(d, cx, cy + 0.1 * s, 0.7 * s)
    d.rectangle([cx - 0.15 * s, cy - 0.45 * s, cx + 0.35 * s, cy - 0.05 * s],
                fill=GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


# ------------------------------------------------------------------ belli-
def _w_belligerent(d, cx, cy, s):
    # warlike and ready to fight: figure raising a sword, red burst
    figure(d, cx - 0.3 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _frown(d, cx - 0.3 * s, cy + 0.25 * s, 0.65 * s)
    _sword(d, cx + 0.55 * s, cy - 0.2 * s, 0.6 * s, angle=-60)
    _bolt(d, cx + 0.95 * s, cy + 0.6 * s, 0.3 * s, RED)


def _w_bellicose(d, cx, cy, s):
    # quarrelsome, spoiling for a fight: two figures facing off
    figure(d, cx - 0.6 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    figure(d, cx + 0.6 * s, cy + 0.2 * s, 0.6 * s, SKY)
    _sword(d, cx - 0.15 * s, cy - 0.35 * s, 0.45 * s, angle=-45)
    _sword(d, cx + 0.15 * s, cy - 0.35 * s, 0.45 * s, angle=45)
    _bolt(d, cx, cy - 0.85 * s, 0.25 * s, RED)


def _w_belligerence(d, cx, cy, s):
    # warlike hostility itself: crossed swords + red burst
    _crossed_swords(d, cx, cy - 0.1 * s, 0.8 * s)
    _bolt(d, cx, cy + 0.75 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_rebel(d, cx, cy, s):
    # one who rises against authority: figure with raised fist + flag
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _fist(d, cx - 0.4 * s, cy - 0.75 * s, 0.3 * s, GOLD)
    flag(d, cx + 0.65 * s, cy - 0.3 * s, 0.55 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_rebellion(d, cx, cy, s):
    # an uprising: a crowd with flags
    fig3(d, cx, cy + 0.3 * s, 0.7 * s)
    flag(d, cx - 0.85 * s, cy - 0.75 * s, 0.4 * s, RED)
    flag(d, cx + 0.85 * s, cy - 0.75 * s, 0.4 * s, GOLD)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, WHITE)


def _w_rebellious(d, cx, cy, s):
    # refusing to obey: figure turning away, arms crossed
    figure(d, cx, cy + 0.2 * s, 0.7 * s, WHITE)
    _frown(d, cx, cy + 0.2 * s, 0.7 * s)
    arrow_left(d, cx - 0.95 * s, cx - 0.2 * s, cy - 0.7 * s, RED, 9)
    d.line([(cx - 0.35 * s, cy + 0.15 * s), (cx + 0.35 * s, cy + 0.15 * s)],
           fill=NAVY, width=7)


def _w_antebellum(d, cx, cy, s):
    # before the (Civil) War: an old columned mansion + sun
    house(d, cx, cy + 0.2 * s, 0.8 * s)
    d.line([(cx - 0.6 * s, cy - 0.2 * s), (cx - 0.6 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)
    d.line([(cx + 0.6 * s, cy - 0.2 * s), (cx + 0.6 * s, cy + 0.9 * s)],
           fill=GOLD, width=6)
    sun(d, cx + 0.9 * s, cy - 0.7 * s, 0.25 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_postbellum(d, cx, cy, s):
    # after the war: a house being rebuilt, a sprout rising
    house(d, cx - 0.25 * s, cy + 0.15 * s, 0.7 * s)
    sprout(d, cx + 0.75 * s, cy + 0.5 * s, 0.4 * s)
    sun(d, cx + 0.8 * s, cy - 0.7 * s, 0.28 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_bellicosity(d, cx, cy, s):
    # a warlike attitude: fist + sword + red burst
    _fist(d, cx - 0.45 * s, cy - 0.1 * s, 0.5 * s, WHITE)
    _sword(d, cx + 0.5 * s, cy - 0.2 * s, 0.6 * s, angle=-45)
    _bolt(d, cx, cy + 0.75 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_belligerently(d, cx, cy, s):
    # in a warlike manner: shouting figure with a sword
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _frown(d, cx - 0.4 * s, cy + 0.25 * s, 0.65 * s)
    speech(d, cx + 0.65 * s, cy - 0.55 * s, 0.45 * s, RED)
    _sword(d, cx + 0.6 * s, cy + 0.55 * s, 0.4 * s, angle=-45)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_bellicosely(d, cx, cy, s):
    # in a quarrelsome tone: figure with a red-crossed speech bubble
    figure(d, cx - 0.45 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _bubble(d, cx + 0.6 * s, cy - 0.55 * s, 0.45 * s, WHITE)
    redx(d, cx + 0.6 * s, cy - 0.55 * s, 0.25 * s, RED, 10)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_bellipotent(d, cx, cy, s):
    # mighty in war: a crown over a sword
    _crown(d, cx, cy - 0.45 * s, 0.6 * s)
    _sword(d, cx, cy + 0.4 * s, 0.65 * s, angle=90)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_debellate(d, cx, cy, s):
    # to conquer / crush: a shield pressing down a broken sword
    shield(d, cx - 0.2 * s, cy - 0.15 * s, 0.65 * s)
    d.line([(cx + 0.55 * s, cy - 0.7 * s), (cx + 0.8 * s, cy - 0.2 * s)],
           fill=WHITE, width=8)
    d.line([(cx + 0.8 * s, cy - 0.2 * s), (cx + 0.65 * s, cy + 0.35 * s)],
           fill=WHITE, width=8)
    redx(d, cx + 0.75 * s, cy + 0.6 * s, 0.25 * s, RED, 10)


def _w_imbellic(d, cx, cy, s):
    # not warlike, peaceful: a white dove + an olive sprout
    _bird(d, cx - 0.15 * s, cy - 0.1 * s, 0.7 * s, WHITE)
    sprout(d, cx + 0.8 * s, cy + 0.5 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_unrebellious(d, cx, cy, s):
    # obedient, not rebelling: a bowing figure + a green check
    figure(d, cx - 0.25 * s, cy + 0.25 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.25 * s, cy + 0.25 * s, 0.65 * s)
    check(d, cx + 0.75 * s, cy - 0.45 * s, 0.4 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_subrebellion(d, cx, cy, s):
    # a small-scale uprising: one small figure + a small flag
    figure(d, cx - 0.3 * s, cy + 0.3 * s, 0.5 * s, WHITE)
    flag(d, cx + 0.55 * s, cy - 0.35 * s, 0.45 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, SKY)


def _w_nonbelligerent(d, cx, cy, s):
    # not taking part in war: a shield + a white dove
    shield(d, cx - 0.3 * s, cy + 0.1 * s, 0.65 * s)
    _bird(d, cx + 0.7 * s, cy - 0.45 * s, 0.4 * s, WHITE)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cobelligerent(d, cx, cy, s):
    # fighting on the same side: two shields + two flags
    shield(d, cx - 0.55 * s, cy + 0.1 * s, 0.55 * s)
    shield(d, cx + 0.55 * s, cy + 0.1 * s, 0.55 * s, SKY)
    flag(d, cx - 0.55 * s, cy - 0.75 * s, 0.35 * s, RED)
    flag(d, cx + 0.55 * s, cy - 0.75 * s, 0.35 * s, GOLD)
    _dot(d, cx, cy + 0.9 * s, 0.09 * s, WHITE)


def _w_belligerency(d, cx, cy, s):
    # the state of being at war: two crossed flags + red burst
    flag(d, cx - 0.45 * s, cy - 0.1 * s, 0.6 * s, RED)
    flag(d, cx + 0.45 * s, cy - 0.1 * s, 0.6 * s, GOLD)
    _bolt(d, cx, cy + 0.7 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_bellicist(d, cx, cy, s):
    # one who argues for war: a figure at a podium with a sword
    figure(d, cx - 0.35 * s, cy - 0.15 * s, 0.55 * s, WHITE)
    _podium(d, cx - 0.1 * s, cy + 0.55 * s, 0.6 * s)
    _sword(d, cx + 0.75 * s, cy - 0.4 * s, 0.45 * s, angle=-45)
    megaphone(d, cx + 0.7 * s, cy + 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


# ------------------------------------------------------------------ crypto-
def _w_cryptography(d, cx, cy, s):
    # the science of secret writing: lock + key + coded doc
    lock(d, cx - 0.4 * s, cy - 0.15 * s, 0.55 * s)
    key(d, cx + 0.65 * s, cy - 0.5 * s, 0.35 * s)
    doc(d, cx + 0.55 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cryptic(d, cx, cy, s):
    # mysterious, hard to read: a magnifier over a dotted doc
    doc(d, cx - 0.15 * s, cy + 0.1 * s, 0.7 * s)
    dots(d, cx - 0.15 * s, cy - 0.25 * s, 0.3 * s, 3, NAVY)
    dots(d, cx - 0.15 * s, cy + 0.25 * s, 0.3 * s, 3, NAVY)
    mag(d, cx + 0.7 * s, cy - 0.5 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cryptocurrency(d, cx, cy, s):
    # money as secret code: a gold coin with a lock
    coin(d, cx - 0.15 * s, cy + 0.05 * s, 0.7 * s)
    lock(d, cx + 0.65 * s, cy + 0.5 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_crypt(d, cx, cy, s):
    # an underground burial vault: stone arch + steps down
    _arch(d, cx, cy - 0.1 * s, 0.75 * s)
    stairs_down(d, cx - 0.5 * s, cy + 0.75 * s, 0.3 * s, 0.25 * s, 3, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cryptogram(d, cx, cy, s):
    # a message in code: a doc of dots + a key
    doc(d, cx - 0.25 * s, cy + 0.05 * s, 0.7 * s)
    dots(d, cx - 0.25 * s, cy - 0.4 * s, 0.3 * s, 3, NAVY)
    dots(d, cx - 0.25 * s, cy + 0.05 * s, 0.3 * s, 3, NAVY)
    dots(d, cx - 0.25 * s, cy + 0.5 * s, 0.3 * s, 3, NAVY)
    key(d, cx + 0.8 * s, cy - 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cryptographer(d, cx, cy, s):
    # one who makes/breaks codes: figure + lock + doc
    figure(d, cx - 0.55 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.25 * s, 0.6 * s)
    lock(d, cx + 0.55 * s, cy - 0.45 * s, 0.4 * s)
    doc(d, cx + 0.55 * s, cy + 0.55 * s, 0.4 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cryptanalysis(d, cx, cy, s):
    # breaking a code: a magnifier cracking a lock open
    lock(d, cx - 0.3 * s, cy + 0.1 * s, 0.6 * s)
    mag(d, cx + 0.6 * s, cy - 0.45 * s, 0.45 * s)
    check(d, cx + 0.7 * s, cy + 0.6 * s, 0.3 * s, GREEN)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cryptozoology(d, cx, cy, s):
    # the study of hidden animals: a big footprint + magnifier
    _footprint(d, cx - 0.3 * s, cy + 0.15 * s, 0.6 * s, WHITE)
    mag(d, cx + 0.7 * s, cy - 0.5 * s, 0.4 * s)
    tree(d, cx + 0.85 * s, cy + 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cryptid(d, cx, cy, s):
    # a hidden creature: a big footprint in the forest + an eye
    _footprint(d, cx - 0.2 * s, cy + 0.35 * s, 0.6 * s, WHITE)
    tree(d, cx - 0.85 * s, cy - 0.35 * s, 0.4 * s)
    tree(d, cx + 0.85 * s, cy - 0.35 * s, 0.4 * s)
    eye(d, cx + 0.2 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_crypticness(d, cx, cy, s):
    # being mysterious: a doc half-hidden in fog
    doc(d, cx, cy + 0.1 * s, 0.7 * s)
    cloud(d, cx, cy + 0.55 * s, 0.55 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cryptically(d, cx, cy, s):
    # speaking in riddles: a speech bubble of dots + a lock
    figure(d, cx - 0.55 * s, cy + 0.3 * s, 0.6 * s, WHITE)
    _bubble(d, cx + 0.55 * s, cy - 0.45 * s, 0.45 * s, WHITE)
    dots(d, cx + 0.55 * s, cy - 0.45 * s, 0.2 * s, 3, NAVY)
    lock(d, cx + 0.75 * s, cy + 0.55 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cryptograph(d, cx, cy, s):
    # a cipher machine: a box with dials + a lock
    box(d, cx, cy + 0.1 * s, 0.7 * s)
    ring(d, cx - 0.3 * s, cy - 0.1 * s, 0.22 * s, GOLD, 6)
    ring(d, cx + 0.3 * s, cy - 0.1 * s, 0.22 * s, SKY, 6)
    lock(d, cx, cy + 0.45 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cryptographic(d, cx, cy, s):
    # relating to secret codes: a lock meshed with a gear
    lock(d, cx - 0.3 * s, cy + 0.1 * s, 0.6 * s)
    gear(d, cx + 0.65 * s, cy - 0.4 * s, 0.4 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _w_cryptomnesia(d, cx, cy, s):
    # a forgotten memory returning as one's own idea: head + bulb + loop
    d.ellipse([cx - 0.55 * s, cy - 0.85 * s, cx + 0.55 * s, cy + 0.25 * s],
              fill=WHITE)
    bulb(d, cx, cy - 0.3 * s, 0.35 * s)
    d.arc([cx - 0.9 * s, cy + 0.15 * s, cx + 0.9 * s, cy + 1.0 * s],
          start=0, end=180, fill=GOLD, width=7)
    arrow_right(d, cx + 0.55 * s, cx + 0.95 * s, cy + 0.55 * s, GOLD, 7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_cryptogenic(d, cx, cy, s):
    # of unknown cause: a magnifier finding nothing (red X)
    mag(d, cx - 0.15 * s, cy - 0.1 * s, 0.65 * s)
    redx(d, cx + 0.75 * s, cy + 0.55 * s, 0.35 * s, RED, 12)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cryptonym(d, cx, cy, s):
    # a secret code name: a name tag written in dots
    d.rectangle([cx - 0.85 * s, cy - 0.4 * s, cx + 0.85 * s, cy + 0.5 * s],
                fill=WHITE)
    d.line([(cx - 0.85 * s, cy - 0.4 * s), (cx + 0.85 * s, cy - 0.4 * s)],
           fill=GOLD, width=8)
    dots(d, cx, cy + 0.05 * s, 0.3 * s, 3, NAVY)
    lock(d, cx + 0.75 * s, cy - 0.7 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_cryptoporticus(d, cx, cy, s):
    # a half-buried vaulted corridor: three receding arches
    _arch(d, cx, cy + 0.1 * s, 0.85 * s)
    _arch(d, cx, cy + 0.1 * s, 0.55 * s, SKY)
    _arch(d, cx, cy + 0.1 * s, 0.3 * s, GOLD)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cryptophyte(d, cx, cy, s):
    # a plant that hides underground: sprout with roots below ground
    d.line([(cx - 1.0 * s, cy + 0.25 * s), (cx + 1.0 * s, cy + 0.25 * s)],
           fill=ORANGE, width=7)
    sprout(d, cx, cy - 0.35 * s, 0.5 * s)
    d.line([(cx, cy + 0.25 * s), (cx - 0.35 * s, cy + 0.8 * s)],
           fill=GREEN, width=7)
    d.line([(cx, cy + 0.25 * s), (cx + 0.35 * s, cy + 0.8 * s)],
           fill=GREEN, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cryptobiosis(d, cx, cy, s):
    # life in deep sleep: a seed resting under a moon
    d.ellipse([cx - 0.5 * s, cy + 0.1 * s, cx + 0.5 * s, cy + 0.8 * s],
              fill=ORANGE)
    d.ellipse([cx - 0.5 * s, cy + 0.1 * s, cx + 0.5 * s, cy + 0.8 * s],
              outline=GOLD, width=6)
    moon(d, cx + 0.7 * s, cy - 0.6 * s, 0.35 * s)
    snow(d, cx - 0.7 * s, cy - 0.6 * s, 0.3 * s, SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cryptochannel(d, cx, cy, s):
    # a secret communication line: a phone + lock + radio waves
    phone(d, cx - 0.35 * s, cy + 0.1 * s, 0.6 * s)
    lock(d, cx + 0.6 * s, cy + 0.35 * s, 0.35 * s)
    waves(d, cx + 0.65 * s, cy - 0.6 * s, 0.3 * s, SKY, 3, 5)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_cryptosystem(d, cx, cy, s):
    # a whole system of codes: a lock inside a network grid
    net_grid(d, cx, cy + 0.05 * s, 0.7 * s)
    lock(d, cx, cy + 0.05 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_cryptoviral(d, cx, cy, s):
    # a virus that hides in code: a spiky virus + a lock
    _virus(d, cx - 0.3 * s, cy - 0.05 * s, 0.6 * s)
    lock(d, cx + 0.7 * s, cy + 0.55 * s, 0.35 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_encrypt(d, cx, cy, s):
    # to turn plain text into code: a doc sliding into a lock
    doc(d, cx - 0.5 * s, cy + 0.05 * s, 0.55 * s)
    arrow_right(d, cx + 0.05 * s, cx + 0.55 * s, cy + 0.05 * s, GOLD, 8)
    lock(d, cx + 0.85 * s, cy + 0.05 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ demo-
def _w_demography(d, cx, cy, s):
    # the study of populations: a crowd + a bar chart
    fig3(d, cx - 0.2 * s, cy - 0.15 * s, 0.55 * s)
    _bars(d, cx + 0.55 * s, cy + 0.55 * s, 0.35 * s, (0.5, 0.9, 0.7), SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_demagogue(d, cx, cy, s):
    # a leader who stirs the crowd: figure + megaphone + crowd
    figure(d, cx - 0.55 * s, cy - 0.1 * s, 0.6 * s, WHITE)
    _frown(d, cx - 0.55 * s, cy - 0.1 * s, 0.6 * s)
    megaphone(d, cx + 0.35 * s, cy - 0.45 * s, 0.4 * s)
    fig2(d, cx + 0.3 * s, cy + 0.65 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_democratization(d, cx, cy, s):
    # becoming a democracy: a ballot box + a rising arrow + a crowd
    _ballot(d, cx - 0.35 * s, cy + 0.15 * s, 0.6 * s)
    arrow_up(d, cx + 0.75 * s, cy + 0.5 * s, cy - 0.7 * s, GREEN, 9)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_democrat(d, cx, cy, s):
    # one who believes in rule by the people: figure + ballot box
    figure(d, cx - 0.5 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    _smile(d, cx - 0.5 * s, cy + 0.2 * s, 0.65 * s)
    _ballot(d, cx + 0.6 * s, cy + 0.15 * s, 0.5 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_democratic(d, cx, cy, s):
    # of rule by the people: a crowd + a checked ballot box
    fig3(d, cx, cy - 0.25 * s, 0.55 * s)
    _ballot(d, cx, cy + 0.6 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_democratize(d, cx, cy, s):
    # to make democratic: a ballot box handed toward a crowd
    _ballot(d, cx - 0.55 * s, cy + 0.1 * s, 0.55 * s)
    arrow_right(d, cx + 0.0 * s, cx + 0.6 * s, cy + 0.1 * s, GOLD, 8)
    fig2(d, cx + 0.75 * s, cy + 0.15 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GREEN)


def _w_demographic(d, cx, cy, s):
    # relating to population statistics: a chart + a crowd
    _bars(d, cx - 0.45 * s, cy - 0.1 * s, 0.45 * s, (0.6, 1.0, 0.8), GOLD)
    fig2(d, cx + 0.55 * s, cy + 0.45 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_demographer(d, cx, cy, s):
    # one who studies populations: figure + clipboard + chart
    figure(d, cx - 0.55 * s, cy + 0.2 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.55 * s, cy + 0.2 * s, 0.6 * s)
    clipboard(d, cx + 0.5 * s, cy - 0.3 * s, 0.45 * s)
    _bars(d, cx + 0.55 * s, cy + 0.55 * s, 0.35 * s, (0.5, 0.9, 0.7), SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_demagoguery(d, cx, cy, s):
    # rule by stirring the crowd: a megaphone + a crowd + flame
    megaphone(d, cx - 0.35 * s, cy - 0.35 * s, 0.55 * s)
    fig3(d, cx, cy + 0.55 * s, 0.5 * s)
    flame(d, cx + 0.85 * s, cy - 0.6 * s, 0.3 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, RED)


def _w_demagogic(d, cx, cy, s):
    # stirring the crowd with words: a shouting figure + megaphone
    figure(d, cx - 0.45 * s, cy + 0.2 * s, 0.65 * s, WHITE)
    _frown(d, cx - 0.45 * s, cy + 0.2 * s, 0.65 * s)
    megaphone(d, cx + 0.6 * s, cy - 0.3 * s, 0.45 * s)
    speech(d, cx + 0.7 * s, cy + 0.5 * s, 0.35 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_endemic(d, cx, cy, s):
    # belonging to one place only: an island + a tree + a gold pin
    d.ellipse([cx - 1.0 * s, cy + 0.25 * s, cx + 1.0 * s, cy + 0.9 * s],
              fill=GREEN)
    tree(d, cx - 0.25 * s, cy - 0.15 * s, 0.5 * s)
    _dot(d, cx + 0.55 * s, cy - 0.45 * s, 0.16 * s, RED)
    d.line([(cx + 0.55 * s, cy - 0.45 * s), (cx + 0.55 * s, cy - 0.85 * s)],
           fill=GOLD, width=7)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _w_syndemic(d, cx, cy, s):
    # several diseases feeding each other: two overlapping sick circles
    d.ellipse([cx - 0.85 * s, cy - 0.6 * s, cx + 0.25 * s, cy + 0.5 * s],
              outline=RED, width=8)
    d.ellipse([cx - 0.25 * s, cy - 0.6 * s, cx + 0.85 * s, cy + 0.5 * s],
              outline=ORANGE, width=8)
    _virus(d, cx - 0.35 * s, cy - 0.05 * s, 0.35 * s, RED)
    _virus(d, cx + 0.35 * s, cy - 0.05 * s, 0.35 * s, ORANGE)
    figure(d, cx, cy + 0.7 * s, 0.35 * s, WHITE)


def _w_demotic(d, cx, cy, s):
    # of the common people: a crowd talking together
    fig3(d, cx, cy + 0.25 * s, 0.6 * s)
    speech(d, cx - 0.85 * s, cy - 0.7 * s, 0.35 * s, WHITE)
    speech(d, cx + 0.85 * s, cy - 0.7 * s, 0.35 * s, SKY)
    _dot(d, cx, cy - 0.9 * s, 0.09 * s, GOLD)


def _w_demophile(d, cx, cy, s):
    # one who loves the people: a figure + a heart over a crowd
    figure(d, cx - 0.4 * s, cy + 0.25 * s, 0.6 * s, WHITE)
    _smile(d, cx - 0.4 * s, cy + 0.25 * s, 0.6 * s)
    heart(d, cx + 0.6 * s, cy - 0.4 * s, 0.35 * s, RED)
    fig2(d, cx + 0.45 * s, cy + 0.65 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_demophobia(d, cx, cy, s):
    # fear of crowds: a small figure shrinking from a big crowd
    fig3(d, cx + 0.35 * s, cy - 0.1 * s, 0.6 * s)
    figure(d, cx - 0.85 * s, cy + 0.5 * s, 0.4 * s, SKY)
    _frown(d, cx - 0.85 * s, cy + 0.5 * s, 0.4 * s)
    for a in (200, 250, 290):
        r = math.radians(a)
        d.line([(cx - 0.85 * s + 0.35 * s * math.cos(r),
                 cy + 0.15 * s + 0.35 * s * math.sin(r)),
                (cx - 0.85 * s + 0.6 * s * math.cos(r),
                 cy + 0.15 * s + 0.6 * s * math.sin(r))],
               fill=RED, width=6)


def _w_demometry(d, cx, cy, s):
    # measuring populations: a ruler + a crowd + a chart
    ruler(d, cx, cy - 0.6 * s, 0.6 * s)
    fig3(d, cx, cy + 0.35 * s, 0.55 * s)
    _bars(d, cx + 0.85 * s, cy + 0.6 * s, 0.28 * s, (0.5, 0.9, 0.7), SKY)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_democratically(d, cx, cy, s):
    # in a democratic way: a crowd voting, a checked ballot box
    fig3(d, cx, cy - 0.3 * s, 0.55 * s)
    _ballot(d, cx, cy + 0.55 * s, 0.45 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _w_demagogism(d, cx, cy, s):
    # the practice of stirring crowds: podium + megaphone + flag
    _podium(d, cx - 0.15 * s, cy + 0.45 * s, 0.6 * s)
    figure(d, cx - 0.3 * s, cy - 0.2 * s, 0.5 * s, WHITE)
    megaphone(d, cx + 0.65 * s, cy - 0.5 * s, 0.35 * s)
    flag(d, cx + 0.75 * s, cy + 0.45 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_astro(d, cx, cy, s):
    """astro- thumbnail: a ringed planet among dots."""
    _planet(d, cx, cy + 0.1 * s, 0.7 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)
    _dot(d, cx + 1.0 * s, cy + 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_back(d, cx, cy, s):
    """back- thumbnail: a U-turn arrow over a box."""
    box(d, cx, cy + 0.35 * s, 0.6 * s)
    d.arc([cx - 0.9 * s, cy - 1.0 * s, cx + 0.9 * s, cy + 0.1 * s],
          start=180, end=360, fill=GOLD, width=9)
    d.polygon([(cx - 0.9 * s, cy - 0.45 * s), (cx - 0.9 * s, cy + 0.05 * s),
               (cx - 1.25 * s, cy - 0.2 * s)], fill=GOLD)
    _dot(d, cx + 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_belli(d, cx, cy, s):
    """belli- thumbnail: crossed swords."""
    _crossed_swords(d, cx, cy, 0.85 * s)
    _bolt(d, cx, cy + 0.85 * s, 0.3 * s, RED)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


def _p_prefix_crypto(d, cx, cy, s):
    """crypto- thumbnail: a lock + a key."""
    lock(d, cx - 0.25 * s, cy + 0.1 * s, 0.65 * s)
    key(d, cx + 0.75 * s, cy - 0.55 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, SKY)


def _p_prefix_demo(d, cx, cy, s):
    """demo- thumbnail: a ballot box + a crowd."""
    _ballot(d, cx - 0.3 * s, cy + 0.2 * s, 0.55 * s)
    fig2(d, cx + 0.6 * s, cy - 0.35 * s, 0.4 * s)
    _dot(d, cx - 1.0 * s, cy - 0.85 * s, 0.09 * s, GOLD)


# ------------------------------------------------------------------ registry
PICTOS = {
    'astrophysics': _w_astrophysics, 'astrobiology': _w_astrobiology,
    'astronomy': _w_astronomy, 'astronaut': _w_astronaut,
    'astrologer': _w_astrologer, 'astrology': _w_astrology,
    'astrometry': _w_astrometry, 'astrophotography': _w_astrophotography,
    'astrodynamics': _w_astrodynamics, 'astrochemistry': _w_astrochemistry,
    'astrogeology': _w_astrogeology, 'astrolabe': _w_astrolabe,
    'astrobleme': _w_astrobleme, 'astrocompass': _w_astrocompass,
    'astrosphere': _w_astrosphere, 'astrograph': _w_astrograph,
    'astromancy': _w_astromancy, 'astroparticle': _w_astroparticle,
    'astrobotany': _w_astrobotany, 'astrometeorology': _w_astrometeorology,
    'astroid': _w_astroid, 'astrodome': _w_astrodome,
    'backlash': _w_backlash, 'backfire': _w_backfire,
    'backtrack': _w_backtrack, 'background': _w_background,
    'backdrop': _w_backdrop, 'backdoor': _w_backdoor,
    'backend': _w_backend, 'backlog': _w_backlog,
    'backup': _w_backup, 'backwash': _w_backwash,
    'backwater': _w_backwater, 'backwoods': _w_backwoods,
    'backbite': _w_backbite, 'backbench': _w_backbench,
    'backbreaker': _w_backbreaker, 'backdate': _w_backdate,
    'backflip': _w_backflip, 'backhand': _w_backhand,
    'backlist': _w_backlist, 'backpedal': _w_backpedal,
    'backroom': _w_backroom, 'backseat': _w_backseat,
    'belligerent': _w_belligerent, 'bellicose': _w_bellicose,
    'belligerence': _w_belligerence, 'rebel': _w_rebel,
    'rebellion': _w_rebellion, 'rebellious': _w_rebellious,
    'antebellum': _w_antebellum, 'postbellum': _w_postbellum,
    'bellicosity': _w_bellicosity, 'belligerently': _w_belligerently,
    'bellicosely': _w_bellicosely, 'bellipotent': _w_bellipotent,
    'debellate': _w_debellate, 'imbellic': _w_imbellic,
    'unrebellious': _w_unrebellious, 'subrebellion': _w_subrebellion,
    'nonbelligerent': _w_nonbelligerent, 'cobelligerent': _w_cobelligerent,
    'belligerency': _w_belligerency, 'bellicist': _w_bellicist,
    'cryptography': _w_cryptography, 'cryptic': _w_cryptic,
    'cryptocurrency': _w_cryptocurrency, 'crypt': _w_crypt,
    'cryptogram': _w_cryptogram, 'cryptographer': _w_cryptographer,
    'cryptanalysis': _w_cryptanalysis, 'cryptozoology': _w_cryptozoology,
    'cryptid': _w_cryptid, 'crypticness': _w_crypticness,
    'cryptically': _w_cryptically, 'cryptograph': _w_cryptograph,
    'cryptographic': _w_cryptographic, 'cryptomnesia': _w_cryptomnesia,
    'cryptogenic': _w_cryptogenic, 'cryptonym': _w_cryptonym,
    'cryptoporticus': _w_cryptoporticus, 'cryptophyte': _w_cryptophyte,
    'cryptobiosis': _w_cryptobiosis, 'cryptochannel': _w_cryptochannel,
    'cryptosystem': _w_cryptosystem, 'cryptoviral': _w_cryptoviral,
    'encrypt': _w_encrypt,
    'demography': _w_demography, 'demagogue': _w_demagogue,
    'democratization': _w_democratization, 'democrat': _w_democrat,
    'democratic': _w_democratic, 'democratize': _w_democratize,
    'demographic': _w_demographic, 'demographer': _w_demographer,
    'demagoguery': _w_demagoguery, 'demagogic': _w_demagogic,
    'endemic': _w_endemic, 'syndemic': _w_syndemic,
    'demotic': _w_demotic, 'demophile': _w_demophile,
    'demophobia': _w_demophobia, 'demometry': _w_demometry,
    'democratically': _w_democratically, 'demagogism': _w_demagogism,
    'prefix-astro': _p_prefix_astro, 'prefix-back': _p_prefix_back,
    'prefix-belli': _p_prefix_belli, 'prefix-crypto': _p_prefix_crypto,
    'prefix-demo': _p_prefix_demo,
}
