#!/usr/bin/env python3
"""Pictograms for Pictorary v1.7.0 — Batch 3 prefixes counter-, endo-,
eu- (run 3A) and hyper- (run 3B). Group B: 52 words + 4 thumbnails.

Style: same flat pictogram style as picto_v15_ive_ity_al (navy +
gold/white/sky/red/green/orange, faceless, no busy background).
Reuses picto_v12's helpers and the video module's primitives (P.*).
Text inside pictures is numbers / unit symbols only. No star shape
anywhere (user decision 2026-12-23: "星はなくそう" — V.star is not
imported and not used).

Meanings follow tools/batch3-run1-clean.json (counter- 11 words,
endo- 8 words, eu- 10 words) and tools/batch3-run2-clean.json
(hyper- 23 words), with tools/batch3-run1-decisions.md and
tools/batch3-run2-decisions.md applied:
- run1: the 9 conditional video words (counterattack, counterpart,
  counterbalance, endoskeleton, endoscope, endorphin, euphoria,
  euphemism, eulogy) are kept — all verified real words with
  transparent decomposition; grade re-check is for video production.
- endorphin is a blend (endogenous + morphine), not endo- + morphine:
  parts endo- + orphin, how null (decisions.md).
- counterweight was reconstructed from the PDF layout text.
- eucalyptus: eu- + kalyptos ("covered") confirmed via Etymonline /
  Oxford (decisions.md).
- run2: the 3 conditional video words (hyperactive, hyperlink,
  hypertension) are kept on the same terms as Batch 1/2.
- hyperthermia: example translation fixed to "高体温症" (decisions.md).
- hyperinflation: note says a graph/abstract expression is needed —
  drawn as a steeply rising chart.
- Words whose note says "絵にしにくい" are drawn as a symbolic
  picture of the meaning's core (e.g. counterclaim = two opposing
  speech bubbles; hypercritical = magnifier over a document with a
  red X; hyperaware = eyes in every direction).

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
def _bolt(d, cx, cy, s, color=GOLD):
    d.polygon([(cx - 0.15 * s, cy - 0.55 * s), (cx + 0.3 * s, cy - 0.55 * s),
               (cx + 0.05 * s, cy - 0.05 * s), (cx + 0.35 * s, cy - 0.05 * s),
               (cx - 0.25 * s, cy + 0.55 * s), (cx - 0.02 * s, cy + 0.05 * s),
               (cx - 0.3 * s, cy + 0.05 * s)], fill=color)


def _arms_up(d, cx, cy, s, color=WHITE, w=7):
    d.line([(cx - 0.28 * s, cy - 0.1 * s), (cx - 0.62 * s, cy - 0.75 * s)],
           fill=color, width=w)
    d.line([(cx + 0.28 * s, cy - 0.1 * s), (cx + 0.62 * s, cy - 0.75 * s)],
           fill=color, width=w)


def _arrow_to(d, x0, y0, x1, y1, color=GOLD, w=8):
    """Straight arrow from (x0, y0) to (x1, y1), head at the end."""
    d.line([(x0, y0), (x1, y1)], fill=color, width=w)
    dx, dy = x1 - x0, y1 - y0
    ln = math.hypot(dx, dy) or 1.0
    ux, uy = dx / ln, dy / ln
    px, py = -uy, ux
    bx, by = x1 - ux * 26, y1 - uy * 26
    d.polygon([(bx + px * 18, by + py * 18), (bx - px * 18, by - py * 18),
               (x1 + ux * 16, y1 + uy * 16)], fill=color)


def _dna(d, cx, cy, s):
    """Double helix: two sine strands (gold / sky) with rungs."""
    n = 41
    pts1, pts2 = [], []
    for k in range(n):
        t = k / (n - 1)
        x = cx - 0.8 * s + t * 1.6 * s
        y1 = cy + 0.45 * s * math.sin(t * math.pi * 3)
        y2 = cy + 0.45 * s * math.sin(t * math.pi * 3 + math.pi)
        pts1.append((x, y1))
        pts2.append((x, y2))
        if k % 5 == 0:
            d.line([(x, y1), (x, y2)], fill=WHITE, width=4)
    d.line(pts1, fill=GOLD, width=7, joint='curve')
    d.line(pts2, fill=SKY, width=7, joint='curve')


def _rocket(d, cx, cy, s):
    """Upright rocket with flame."""
    d.rounded_rectangle([cx - 0.3 * s, cy - 0.55 * s, cx + 0.3 * s, cy + 0.5 * s],
                        radius=int(0.12 * s), fill=WHITE)
    d.polygon([(cx - 0.3 * s, cy - 0.55 * s), (cx + 0.3 * s, cy - 0.55 * s),
               (cx, cy - 1.0 * s)], fill=GOLD)
    d.polygon([(cx - 0.3 * s, cy + 0.1 * s), (cx - 0.65 * s, cy + 0.6 * s),
               (cx - 0.3 * s, cy + 0.5 * s)], fill=SKY)
    d.polygon([(cx + 0.3 * s, cy + 0.1 * s), (cx + 0.65 * s, cy + 0.6 * s),
               (cx + 0.3 * s, cy + 0.5 * s)], fill=SKY)
    d.ellipse([cx - 0.13 * s, cy - 0.35 * s, cx + 0.13 * s, cy - 0.09 * s],
              fill=SKY)
    flame(d, cx, cy + 0.85 * s, 0.35 * s)


def _pin(d, cx, cy, s, color=GOLD):
    """Map pin: circle + point below."""
    d.ellipse([cx - 0.32 * s, cy - 0.55 * s, cx + 0.32 * s, cy + 0.09 * s],
              fill=color)
    d.polygon([(cx - 0.32 * s, cy - 0.05 * s), (cx + 0.32 * s, cy - 0.05 * s),
               (cx, cy + 0.55 * s)], fill=color)
    d.ellipse([cx - 0.12 * s, cy - 0.35 * s, cx + 0.12 * s, cy - 0.11 * s],
              fill=NAVY)


# ------------------------------------------------------------------ counter- (反対に / 対抗して)
def _w_counterattack(d, cx, cy, s):
    # 反撃: two arrows crossing head-on (gold vs red).
    _arrow_to(d, cx - 1.25 * s, cy - 0.55 * s, cx + 0.15 * s, cy + 0.35 * s,
              GOLD)
    _arrow_to(d, cx + 1.25 * s, cy - 0.55 * s, cx - 0.15 * s, cy + 0.35 * s,
              RED)
    dots(d, cx, cy + 0.85 * s, 0.22 * s, 3, GOLD)


def _w_counterpart(d, cx, cy, s):
    # 対応するもの: two identical figures, double arrow between them.
    fig2(d, cx, cy + 0.15 * s, s, WHITE, WHITE)
    arrow_both(d, cx - 0.9 * s, cx + 0.9 * s, cy - 1.0 * s, GOLD)


def _w_counterbalance(d, cx, cy, s):
    # 相殺する: a balance with equal weights on both pans.
    scale(d, cx, cy, 0.9 * s)
    coin(d, cx - 0.9 * s, cy + 0.15 * s, 0.22 * s)
    coin(d, cx + 0.9 * s, cy + 0.15 * s, 0.22 * s)


def _w_counterclaim(d, cx, cy, s):
    # 反訴・逆請求: two speech bubbles facing off, double arrow above.
    speech(d, cx - 0.62 * s, cy - 0.05 * s, 0.5 * s, WHITE)
    speech(d, cx + 0.62 * s, cy - 0.05 * s, 0.5 * s, SKY)
    arrow_both(d, cx - 0.85 * s, cx + 0.85 * s, cy - 0.95 * s, GOLD)


def _w_counterclockwise(d, cx, cy, s):
    # 反時計回りの: clock; top arrow points left, bottom arrow right.
    clock(d, cx, cy, 0.75 * s)
    arrow_left(d, cx - 0.55 * s, cx + 0.55 * s, cy - 1.15 * s, GOLD)
    arrow_right(d, cx - 0.55 * s, cx + 0.55 * s, cy + 1.15 * s, GOLD)


def _w_counterculture(d, cx, cy, s):
    # 対抗文化: music (the counter-culture's voice) turning away.
    music_note(d, cx - 0.35 * s, cy - 0.1 * s, 0.8 * s, GOLD)
    arrow_left(d, cx + 0.35 * s, cx + 1.25 * s, cy + 0.55 * s, RED)
    figure(d, cx + 0.95 * s, cy - 0.6 * s, 0.4 * s, WHITE)


def _w_counterfeit(d, cx, cy, s):
    # 偽造の: a coin crossed out, next to a genuine checked coin.
    coin(d, cx - 0.15 * s, cy - 0.1 * s, 0.8 * s)
    redx(d, cx - 0.15 * s, cy - 0.1 * s, 0.8 * s)
    coin(d, cx + 0.9 * s, cy + 0.75 * s, 0.32 * s)
    check(d, cx + 0.9 * s, cy + 0.75 * s, 0.3 * s)


def _w_countermeasure(d, cx, cy, s):
    # 対抗策: a shield stopping an incoming red arrow; check = it works.
    shield(d, cx, cy + 0.1 * s, 0.85 * s)
    arrow_right(d, cx - 1.5 * s, cx - 0.75 * s, cy - 0.2 * s, RED)
    check(d, cx + 0.95 * s, cy - 0.75 * s, 0.35 * s)


def _w_counteroffer(d, cx, cy, s):
    # 対案: two documents exchanged, double arrow above.
    doc(d, cx - 0.62 * s, cy + 0.05 * s, 0.5 * s, WHITE)
    doc(d, cx + 0.62 * s, cy + 0.05 * s, 0.5 * s, SKY)
    arrow_both(d, cx - 0.85 * s, cx + 0.85 * s, cy - 0.95 * s, GOLD)


def _w_counterproductive(d, cx, cy, s):
    # 逆効果の: effort goes up (gold) while the result goes down (red).
    arrow_up(d, cx - 0.55 * s, cy + 0.9 * s, cy - 0.9 * s, GOLD)
    arrow_down(d, cx + 0.55 * s, cy - 0.9 * s, cy + 0.9 * s, RED)
    figure(d, cx, cy + 0.6 * s, 0.45 * s, WHITE)


def _w_counterweight(d, cx, cy, s):
    # おもり: a heavy kettlebell-style weight, labelled "10".
    d.arc([cx - 0.3 * s, cy - 1.05 * s, cx + 0.3 * s, cy - 0.45 * s],
          180, 360, fill=GOLD, width=10)
    d.ellipse([cx - 0.75 * s, cy - 0.6 * s, cx + 0.75 * s, cy + 0.9 * s],
              fill=GOLD)
    txt(d, cx, cy + 0.15 * s, '10', 90, NAVY)


# ------------------------------------------------------------------ endo- (内に / 内部の)
def _w_endoskeleton(d, cx, cy, s):
    # 内骨格: body outline with skull, spine and ribs inside.
    d.rounded_rectangle([cx - 0.85 * s, cy - 1.05 * s, cx + 0.85 * s,
                         cy + 1.05 * s], radius=int(0.25 * s),
                        outline=WHITE, width=7)
    d.ellipse([cx - 0.28 * s, cy - 0.9 * s, cx + 0.28 * s, cy - 0.34 * s],
              outline=GOLD, width=6)
    d.line([(cx, cy - 0.3 * s), (cx, cy + 0.75 * s)], fill=GOLD, width=7)
    for y in (-0.05, 0.25, 0.55):
        d.line([(cx - 0.55 * s, cy + y * s), (cx + 0.55 * s, cy + y * s)],
               fill=GOLD, width=6)


def _w_endoscope(d, cx, cy, s):
    # 内視鏡: a tube curving into a body outline, lens at its tip.
    d.rounded_rectangle([cx - 0.1 * s, cy - 0.9 * s, cx + 1.1 * s,
                         cy + 0.9 * s], radius=int(0.2 * s),
                        outline=SKY, width=7)
    d.line([(cx - 1.3 * s, cy - 0.7 * s), (cx - 0.6 * s, cy - 0.7 * s),
            (cx - 0.1 * s, cy - 0.2 * s), (cx + 0.35 * s, cy + 0.1 * s)],
           fill=GOLD, width=10, joint='curve')
    d.ellipse([cx + 0.17 * s, cy - 0.08 * s, cx + 0.53 * s, cy + 0.28 * s],
              fill=GOLD)
    d.ellipse([cx + 0.27 * s, cy + 0.02 * s, cx + 0.43 * s, cy + 0.18 * s],
              fill=WHITE)


def _w_endorphin(d, cx, cy, s):
    # エンドルフィン: feel-good chemical inside the body — heart in
    # the figure, molecule dots around (blend: endo- + orphin).
    figure(d, cx, cy + 0.15 * s, 0.9 * s, WHITE)
    heart(d, cx, cy + 0.1 * s, 0.4 * s, RED)
    dots(d, cx - 0.9 * s, cy - 0.8 * s, 0.22 * s, 2, GOLD)
    dots(d, cx + 0.9 * s, cy + 0.65 * s, 0.22 * s, 2, SKY)


def _w_endocarp(d, cx, cy, s):
    # 内果皮: a fruit in section — skin, flesh, and the hard pit
    # (endocarp) at the centre.
    d.ellipse([cx - 0.95 * s, cy - 0.85 * s, cx + 0.95 * s, cy + 1.05 * s],
              fill=ORANGE)
    d.ellipse([cx - 0.62 * s, cy - 0.52 * s, cx + 0.62 * s, cy + 0.72 * s],
              fill=CREAM)
    d.ellipse([cx - 0.32 * s, cy - 0.22 * s, cx + 0.32 * s, cy + 0.42 * s],
              fill=GOLD)
    sprout(d, cx, cy - 1.05 * s, 0.3 * s)


def _w_endocrine(d, cx, cy, s):
    # 内分泌の: a gland releasing drops into the bloodstream below.
    d.ellipse([cx - 0.35 * s, cy - 1.1 * s, cx + 0.35 * s, cy - 0.4 * s],
              fill=GOLD)
    drop(d, cx - 0.3 * s, cy + 0.05 * s, 0.28 * s, SKY)
    drop(d, cx + 0.3 * s, cy + 0.35 * s, 0.28 * s, SKY)
    waves(d, cx, cy + 0.95 * s, 0.6 * s)


def _w_endoderm(d, cx, cy, s):
    # 内胚葉: three layers; the innermost (bottom) one is the endoderm.
    d.rounded_rectangle([cx - 1.0 * s, cy - 0.95 * s, cx + 1.0 * s,
                         cy - 0.35 * s], radius=int(0.08 * s), fill=WHITE)
    d.rounded_rectangle([cx - 1.0 * s, cy - 0.3 * s, cx + 1.0 * s,
                         cy + 0.3 * s], radius=int(0.08 * s), fill=SKY)
    d.rounded_rectangle([cx - 1.0 * s, cy + 0.35 * s, cx + 1.0 * s,
                         cy + 0.95 * s], radius=int(0.08 * s), fill=GOLD)
    arrow_left(d, cx + 1.05 * s, cx + 1.45 * s, cy + 0.65 * s, GOLD)


def _w_endogenous(d, cx, cy, s):
    # 内因性の: something arising from within — a sprout growing out
    # of a body outline, roots inside.
    d.rounded_rectangle([cx - 0.85 * s, cy - 0.7 * s, cx + 0.85 * s,
                         cy + 0.95 * s], radius=int(0.2 * s),
                        outline=WHITE, width=7)
    sprout(d, cx, cy - 0.55 * s, 0.7 * s)
    dots(d, cx - 0.95 * s, cy + 0.75 * s, 0.2 * s, 2, GOLD)


def _w_endothermic(d, cx, cy, s):
    # 吸熱の: heat arrows flow INTO the ice (it takes heat in).
    d.rectangle([cx - 0.55 * s, cy - 0.55 * s, cx + 0.55 * s, cy + 0.55 * s],
                outline=WHITE, width=7)
    snow(d, cx, cy, 0.4 * s, SKY)
    arrow_right(d, cx - 1.45 * s, cx - 0.65 * s, cy, GOLD)
    arrow_left(d, cx + 0.65 * s, cx + 1.45 * s, cy, GOLD)


# ------------------------------------------------------------------ eu- (よい)
def _w_euphoria(d, cx, cy, s):
    # 多幸感: figure with arms up, sun and a heart, gold sparks.
    figure(d, cx, cy + 0.25 * s, 0.85 * s, WHITE)
    _arms_up(d, cx, cy + 0.25 * s, 0.85 * s)
    sun(d, cx + 0.95 * s, cy - 0.85 * s, 0.3 * s)
    heart(d, cx - 0.85 * s, cy - 0.6 * s, 0.35 * s, RED)
    dots(d, cx + 0.85 * s, cy + 0.7 * s, 0.2 * s, 2, GOLD)


def _w_euphemism(d, cx, cy, s):
    # 婉曲表現: a harsh word (crossed-out bubble) replaced by a
    # softer one (bubble with a heart).
    speech(d, cx - 0.62 * s, cy - 0.05 * s, 0.5 * s, RED)
    redx(d, cx - 0.62 * s, cy - 0.05 * s, 0.28 * s, RED, 10)
    speech(d, cx + 0.62 * s, cy - 0.05 * s, 0.5 * s, WHITE)
    heart(d, cx + 0.62 * s, cy - 0.05 * s, 0.28 * s, RED)
    arrow_right(d, cx - 0.7 * s, cx + 0.7 * s, cy - 0.85 * s, GOLD)


def _w_eulogy(d, cx, cy, s):
    # 賛辞: words of praise — a speech bubble holding a heart.
    speech(d, cx, cy - 0.35 * s, 0.85 * s, WHITE)
    heart(d, cx, cy - 0.35 * s, 0.45 * s, RED)
    figure(d, cx - 0.85 * s, cy + 0.75 * s, 0.45 * s, SKY)
    sprout(d, cx + 0.85 * s, cy + 0.7 * s, 0.35 * s)


def _w_eucalyptus(d, cx, cy, s):
    # ユーカリ: a tree with round leaf clusters and gold blossoms.
    d.rectangle([cx - 0.12 * s, cy + 0.2 * s, cx + 0.12 * s, cy + 1.0 * s],
                fill=ORANGE)
    for dx, dy, r in ((-0.4, -0.35, 0.45), (0.4, -0.35, 0.45),
                      (0.0, -0.7, 0.5)):
        d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s,
                   cx + (dx + r) * s, cy + (dy + r) * s], fill=GREEN)
    dots(d, cx, cy - 0.85 * s, 0.18 * s, 3, GOLD)


def _w_eugenics(d, cx, cy, s):
    # 優生学: the genetics symbol (DNA helix); check = studied science.
    _dna(d, cx, cy - 0.1 * s, 0.85 * s)
    check(d, cx + 1.0 * s, cy + 0.8 * s, 0.3 * s)


def _w_eukaryote(d, cx, cy, s):
    # 真核生物: a cell with a clear, true nucleus at its centre.
    d.ellipse([cx - 0.95 * s, cy - 0.95 * s, cx + 0.95 * s, cy + 0.95 * s],
              outline=WHITE, width=8)
    d.ellipse([cx - 0.4 * s, cy - 0.4 * s, cx + 0.4 * s, cy + 0.4 * s],
              fill=GOLD)
    for dx, dy in ((-0.6, -0.5), (0.62, 0.45), (-0.55, 0.55)):
        d.ellipse([cx + dx * s - 0.09 * s, cy + dy * s - 0.09 * s,
                   cx + dx * s + 0.09 * s, cy + dy * s + 0.09 * s],
                  fill=SKY)


def _w_eupeptic(d, cx, cy, s):
    # 消化のよい: a body that feels good inside — heart at the belly,
    # check, and a cup beside it.
    figure(d, cx - 0.15 * s, cy + 0.15 * s, 0.85 * s, WHITE)
    heart(d, cx - 0.15 * s, cy + 0.25 * s, 0.35 * s, RED)
    check(d, cx + 0.95 * s, cy - 0.6 * s, 0.35 * s)
    cup(d, cx + 0.9 * s, cy + 0.6 * s, 0.35 * s, SKY)


def _w_euphonious(d, cx, cy, s):
    # 語調のよい: a pleasant voice — figure, a music note, sound waves.
    figure(d, cx - 0.5 * s, cy + 0.2 * s, 0.75 * s, WHITE)
    music_note(d, cx + 0.55 * s, cy - 0.35 * s, 0.6 * s, GOLD)
    waves(d, cx + 0.55 * s, cy + 0.75 * s, 0.4 * s, SKY)


def _w_euphony(d, cx, cy, s):
    # 美音: one beautiful note, ringed in gold.
    music_note(d, cx, cy - 0.05 * s, 0.85 * s, GOLD)
    ring(d, cx, cy, 1.05 * s, GOLD, 8)
    dots(d, cx - 1.05 * s, cy + 0.85 * s, 0.2 * s, 2, SKY)


def _w_eutopia(d, cx, cy, s):
    # 理想郷: a rainbow over a house and a tree — a perfect place.
    acx, acy = cx, cy + 0.55 * s
    for r, c in ((1.3, RED), (1.1, GOLD), (0.9, GREEN)):
        d.arc([acx - r * s, acy - r * s, acx + r * s, acy + r * s],
              180, 360, fill=c, width=10)
    house(d, cx - 0.45 * s, cy + 0.55 * s, 0.45 * s)
    tree(d, cx + 0.55 * s, cy + 0.6 * s, 0.45 * s)
    sun(d, cx + 1.0 * s, cy - 0.85 * s, 0.25 * s)


# ------------------------------------------------------------------ hyper- (超えて / 過度に)
def _w_hyperactive(d, cx, cy, s):
    # 過度に活動的な: a figure full of energy — motion lines, a bolt.
    figure(d, cx - 0.1 * s, cy + 0.15 * s, 0.85 * s, WHITE)
    wind_lines(d, cx - 0.9 * s, cy - 0.3 * s, 0.4 * s)
    _bolt(d, cx + 0.95 * s, cy - 0.5 * s, 0.45 * s)
    dots(d, cx + 0.9 * s, cy + 0.75 * s, 0.2 * s, 2, SKY)


def _w_hyperlink(d, cx, cy, s):
    # ハイパーリンク: two interlocked links, an arrow pointing at them.
    ring(d, cx - 0.35 * s, cy, 0.6 * s, GOLD, 10)
    ring(d, cx + 0.35 * s, cy, 0.6 * s, SKY, 10)
    arrow_up(d, cx - 0.95 * s, cy + 1.15 * s, cy + 0.6 * s, GOLD)


def _w_hypertension(d, cx, cy, s):
    # 高血圧: a pressure gauge with the needle in the red zone,
    # reading "180".
    d.ellipse([cx - 0.85 * s, cy - 0.95 * s, cx + 0.85 * s, cy + 0.75 * s],
              outline=WHITE, width=8)
    d.arc([cx - 0.85 * s, cy - 0.95 * s, cx + 0.85 * s, cy + 0.75 * s],
          300, 30, fill=RED, width=12)
    d.line([(cx, cy - 0.1 * s), (cx + 0.55 * s, cy - 0.65 * s)],
           fill=GOLD, width=8)
    d.ellipse([cx - 0.1 * s, cy - 0.2 * s, cx + 0.1 * s, cy], fill=GOLD)
    txt(d, cx, cy + 0.35 * s, '180', 48, RED)


def _w_hypermarket(d, cx, cy, s):
    # 超大型スーパーマーケット: a huge storefront with a shopping bag.
    buildings(d, cx - 0.15 * s, cy - 0.15 * s, 0.9 * s)
    bag(d, cx + 0.75 * s, cy + 0.6 * s, 0.5 * s, GOLD)


def _w_hypersonic(d, cx, cy, s):
    # 極超音速の: a plane breaking the sound barrier (ring at its tail).
    plane(d, cx, cy - 0.1 * s, 0.8 * s)
    wind_lines(d, cx - 0.7 * s, cy + 0.55 * s, 0.5 * s)
    ring(d, cx - 1.05 * s, cy - 0.1 * s, 0.35 * s, SKY, 8)


def _w_hyperbole(d, cx, cy, s):
    # 誇張法: a tiny sprout exaggerated into a huge tree.
    sprout(d, cx - 0.85 * s, cy + 0.55 * s, 0.4 * s)
    arrow_right(d, cx - 0.45 * s, cx + 0.45 * s, cy + 0.3 * s, GOLD)
    tree(d, cx + 0.85 * s, cy + 0.35 * s, 0.75 * s)


def _w_hyperventilate(d, cx, cy, s):
    # 過呼吸になる: lungs with fast air rushing in and out.
    d.ellipse([cx - 0.75 * s, cy - 0.6 * s, cx - 0.1 * s, cy + 0.6 * s],
              fill=SKY)
    d.ellipse([cx + 0.1 * s, cy - 0.6 * s, cx + 0.75 * s, cy + 0.6 * s],
              fill=SKY)
    wind_lines(d, cx, cy - 0.95 * s, 0.6 * s)
    arrow_both(d, cx - 0.7 * s, cx + 0.7 * s, cy + 0.95 * s, GOLD)


def _w_hypercritical(d, cx, cy, s):
    # 過度に批判的な: a magnifier hunting a tiny flaw in a document.
    mag(d, cx - 0.1 * s, cy - 0.15 * s, 0.85 * s)
    doc(d, cx - 0.23 * s, cy - 0.28 * s, 0.35 * s, WHITE)
    redx(d, cx - 0.23 * s, cy - 0.28 * s, 0.25 * s, RED, 10)


def _w_hypersensitive(d, cx, cy, s):
    # 過敏な: an eye reacting to the smallest red speck, alert lines.
    eye(d, cx, cy, 0.85 * s)
    d.ellipse([cx + 0.75 * s, cy - 0.85 * s, cx + 0.95 * s, cy - 0.65 * s],
              fill=RED)
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        d.line([(cx + dx * 1.0 * s, cy + dy * 0.5 * s),
                (cx + dx * 1.25 * s, cy + dy * 0.65 * s)],
               fill=GOLD, width=6)


def _w_hypertext(d, cx, cy, s):
    # ハイパーテキスト: a document with linked words (chain rings).
    doc(d, cx, cy, 0.8 * s, WHITE)
    ring(d, cx - 0.18 * s, cy + 0.1 * s, 0.28 * s, GOLD, 8)
    ring(d, cx + 0.18 * s, cy + 0.1 * s, 0.28 * s, SKY, 8)
    arrow_right(d, cx - 1.2 * s, cx + 1.2 * s, cy - 1.05 * s, GOLD)


def _w_hyperinflation(d, cx, cy, s):
    # 超インフレ: a price chart shooting steeply upward.
    d.line([(cx - 1.1 * s, cy + 0.8 * s), (cx + 1.1 * s, cy + 0.8 * s)],
           fill=WHITE, width=7)
    d.line([(cx - 1.1 * s, cy + 0.8 * s), (cx - 1.1 * s, cy - 1.0 * s)],
           fill=WHITE, width=7)
    d.line([(cx - 0.9 * s, cy + 0.6 * s), (cx - 0.3 * s, cy + 0.5 * s),
            (cx + 0.3 * s, cy + 0.1 * s), (cx + 0.9 * s, cy - 0.8 * s)],
           fill=RED, width=10, joint='curve')
    _arrow_to(d, cx + 0.55 * s, cy - 0.45 * s, cx + 1.05 * s, cy - 0.95 * s,
              RED)
    coin(d, cx - 0.85 * s, cy + 0.45 * s, 0.25 * s)


def _w_hyperglycemia(d, cx, cy, s):
    # 高血糖: a blood drop with too much sugar, arrow up.
    drop(d, cx - 0.25 * s, cy - 0.15 * s, 0.7 * s, RED)
    for x0, y0 in ((0.45, -0.5), (0.55, 0.0), (0.35, 0.5)):
        d.rectangle([cx + x0 * s, cy + y0 * s, cx + (x0 + 0.4) * s,
                     cy + (y0 + 0.4) * s], fill=WHITE)
    arrow_up(d, cx + 1.15 * s, cy + 0.9 * s, cy - 0.9 * s, GOLD)


def _w_hyperthermia(d, cx, cy, s):
    # 高体温症: a thermometer with the mercury far too high ("40").
    d.rounded_rectangle([cx - 0.28 * s, cy - 1.0 * s, cx + 0.28 * s,
                         cy + 0.6 * s], radius=int(0.14 * s),
                        outline=WHITE, width=7)
    d.rectangle([cx - 0.14 * s, cy - 0.75 * s, cx + 0.14 * s, cy + 0.6 * s],
                fill=RED)
    d.ellipse([cx - 0.35 * s, cy + 0.4 * s, cx + 0.35 * s, cy + 1.1 * s],
              fill=RED)
    sun(d, cx + 0.95 * s, cy - 0.8 * s, 0.28 * s)
    txt(d, cx - 0.72 * s, cy - 0.5 * s, '40', 55, RED)


def _w_hyperdrive(d, cx, cy, s):
    # 超光速航法: a rocket at full speed, motion lines behind it.
    _rocket(d, cx, cy - 0.1 * s, 0.8 * s)
    wind_lines(d, cx - 0.9 * s, cy + 0.6 * s, 0.45 * s)
    dots(d, cx + 0.9 * s, cy - 0.8 * s, 0.2 * s, 2, GOLD)


def _w_hyperextend(d, cx, cy, s):
    # 過伸展させる: a joint bent too far past straight; the red arrow
    # shows the over-extension.
    d.line([(cx - 1.0 * s, cy + 0.5 * s), (cx, cy + 0.3 * s)], fill=WHITE,
           width=14)
    d.line([(cx, cy + 0.3 * s), (cx + 0.9 * s, cy - 0.5 * s)], fill=WHITE,
           width=14)
    d.ellipse([cx - 0.18 * s, cy + 0.12 * s, cx + 0.18 * s, cy + 0.48 * s],
              fill=GOLD)
    arrow_up(d, cx + 0.95 * s, cy - 0.1 * s, cy - 0.9 * s, RED)


def _w_hyperfocus(d, cx, cy, s):
    # 過集中: one target, one eye on it — nothing else.
    target(d, cx, cy - 0.15 * s, 0.9 * s)
    eye(d, cx, cy + 0.95 * s, 0.4 * s)


def _w_hyperrealistic(d, cx, cy, s):
    # 超写実的な: a photo that looks exactly like the real thing.
    photo(d, cx - 0.6 * s, cy, 0.55 * s)
    fish(d, cx + 0.65 * s, cy + 0.05 * s, 0.5 * s, SKY)
    check(d, cx + 0.15 * s, cy - 0.85 * s, 0.3 * s)


def _w_hyperlocal(d, cx, cy, s):
    # 超地域密着型の: a tiny map with a pin on one spot.
    d.rounded_rectangle([cx - 0.95 * s, cy - 0.95 * s, cx + 0.95 * s,
                         cy + 0.95 * s], radius=int(0.12 * s),
                        outline=WHITE, width=7)
    d.line([(cx - 0.95 * s, cy + 0.2 * s), (cx + 0.95 * s, cy + 0.2 * s)],
           fill=SKY, width=6)
    d.line([(cx - 0.2 * s, cy - 0.95 * s), (cx - 0.2 * s, cy + 0.95 * s)],
           fill=SKY, width=6)
    _pin(d, cx + 0.25 * s, cy - 0.25 * s, 0.55 * s, GOLD)
    house(d, cx - 0.55 * s, cy + 0.6 * s, 0.3 * s, WHITE)


def _w_hyperaware(d, cx, cy, s):
    # 過度に意識している: eyes in every direction.
    eye(d, cx, cy, 0.8 * s)
    eye(d, cx - 0.95 * s, cy - 0.7 * s, 0.4 * s)
    eye(d, cx + 0.95 * s, cy - 0.7 * s, 0.4 * s)
    eye(d, cx - 0.95 * s, cy + 0.75 * s, 0.4 * s)
    eye(d, cx + 0.95 * s, cy + 0.75 * s, 0.4 * s)


def _w_hypervitaminosis(d, cx, cy, s):
    # ビタミン過剰症: too many vitamin pills spilling from the bottle.
    bottle(d, cx - 0.55 * s, cy - 0.1 * s, 0.8 * s, SKY)
    d.rounded_rectangle([cx + 0.35 * s, cy + 0.3 * s, cx + 0.95 * s,
                         cy + 0.6 * s], radius=int(0.15 * s), fill=GOLD)
    d.rounded_rectangle([cx + 0.5 * s, cy + 0.65 * s, cx + 1.1 * s,
                         cy + 0.95 * s], radius=int(0.15 * s), fill=WHITE)
    d.rounded_rectangle([cx + 0.2 * s, cy + 0.75 * s, cx + 0.7 * s,
                         cy + 1.0 * s], radius=int(0.12 * s), fill=SKY)
    redx(d, cx + 1.0 * s, cy - 0.8 * s, 0.3 * s, RED, 10)


def _w_hyperbolic(d, cx, cy, s):
    # 誇張的な: a tiny figure with an enormous speech bubble.
    figure(d, cx - 0.85 * s, cy + 0.7 * s, 0.4 * s, WHITE)
    speech(d, cx + 0.25 * s, cy - 0.35 * s, 0.9 * s, GOLD)
    arrow_up(d, cx - 0.55 * s, cy + 0.4 * s, cy - 0.5 * s, GOLD)


def _w_hypergrowth(d, cx, cy, s):
    # 超急成長: bars rising steeply, a sprout on the tallest one.
    d.rectangle([cx - 1.05 * s, cy + 0.3 * s, cx - 0.6 * s, cy + 0.9 * s],
                fill=WHITE)
    d.rectangle([cx - 0.45 * s, cy - 0.2 * s, cx, cy + 0.9 * s], fill=SKY)
    d.rectangle([cx + 0.15 * s, cy - 0.9 * s, cx + 0.6 * s, cy + 0.9 * s],
                fill=GOLD)
    arrow_up(d, cx + 0.95 * s, cy + 0.9 * s, cy - 0.9 * s, RED)
    sprout(d, cx + 0.37 * s, cy - 1.1 * s, 0.25 * s)


def _w_hyperlinked(d, cx, cy, s):
    # ハイパーリンクでつながれた: two pages joined by chain links.
    doc(d, cx - 0.62 * s, cy, 0.5 * s, WHITE)
    doc(d, cx + 0.62 * s, cy, 0.5 * s, SKY)
    ring(d, cx - 0.15 * s, cy, 0.3 * s, GOLD, 8)
    ring(d, cx + 0.15 * s, cy, 0.3 * s, RED, 8)


# ------------------------------------------------------------------ thumbnails
def _p_prefix_pre2plus_counter(d, cx, cy, s):
    """counter- thumbnail: a shield met by arrows from both sides —
    "against / opposing"."""
    shield(d, cx, cy, 0.9 * s)
    arrow_right(d, cx - 1.45 * s, cx - 0.8 * s, cy - 0.35 * s, RED)
    arrow_left(d, cx + 0.8 * s, cx + 1.45 * s, cy - 0.35 * s, GOLD)


def _p_prefix_pre2plus_endo(d, cx, cy, s):
    """endo- thumbnail: an arrow pointing INTO a ring, gold core —
    "inside"."""
    ring(d, cx, cy, 1.0 * s, WHITE, 10)
    d.ellipse([cx - 0.3 * s, cy - 0.3 * s, cx + 0.3 * s, cy + 0.3 * s],
              fill=GOLD)
    arrow_down(d, cx, cy - 1.35 * s, cy - 0.55 * s, GOLD)


def _p_prefix_pre2plus_eu(d, cx, cy, s):
    """eu- thumbnail: a heart under the sun, checked — "good"."""
    heart(d, cx, cy + 0.1 * s, 0.75 * s, RED)
    sun(d, cx + 0.95 * s, cy - 0.85 * s, 0.3 * s)
    check(d, cx + 0.95 * s, cy + 0.75 * s, 0.35 * s)


def _p_prefix_pre2plus_hyper(d, cx, cy, s):
    """hyper- thumbnail: an arrow bursting up through a barrier —
    "beyond / excessive"."""
    d.line([(cx - 1.2 * s, cy + 0.35 * s), (cx + 1.2 * s, cy + 0.35 * s)],
           fill=WHITE, width=10)
    arrow_up(d, cx, cy + 1.1 * s, cy - 1.05 * s, GOLD, w=10)
    _bolt(d, cx + 0.85 * s, cy - 0.6 * s, 0.4 * s, RED)


# ------------------------------------------------------------------ registry
PICTOS = {
    'counterattack': _w_counterattack, 'counterpart': _w_counterpart,
    'counterbalance': _w_counterbalance, 'counterclaim': _w_counterclaim,
    'counterclockwise': _w_counterclockwise,
    'counterculture': _w_counterculture, 'counterfeit': _w_counterfeit,
    'countermeasure': _w_countermeasure, 'counteroffer': _w_counteroffer,
    'counterproductive': _w_counterproductive,
    'counterweight': _w_counterweight,
    'endoskeleton': _w_endoskeleton, 'endoscope': _w_endoscope,
    'endorphin': _w_endorphin, 'endocarp': _w_endocarp,
    'endocrine': _w_endocrine, 'endoderm': _w_endoderm,
    'endogenous': _w_endogenous, 'endothermic': _w_endothermic,
    'euphoria': _w_euphoria, 'euphemism': _w_euphemism,
    'eulogy': _w_eulogy, 'eucalyptus': _w_eucalyptus,
    'eugenics': _w_eugenics, 'eukaryote': _w_eukaryote,
    'eupeptic': _w_eupeptic, 'euphonious': _w_euphonious,
    'euphony': _w_euphony, 'eutopia': _w_eutopia,
    'hyperactive': _w_hyperactive, 'hyperlink': _w_hyperlink,
    'hypertension': _w_hypertension, 'hypermarket': _w_hypermarket,
    'hypersonic': _w_hypersonic, 'hyperbole': _w_hyperbole,
    'hyperventilate': _w_hyperventilate,
    'hypercritical': _w_hypercritical,
    'hypersensitive': _w_hypersensitive, 'hypertext': _w_hypertext,
    'hyperinflation': _w_hyperinflation,
    'hyperglycemia': _w_hyperglycemia, 'hyperthermia': _w_hyperthermia,
    'hyperdrive': _w_hyperdrive, 'hyperextend': _w_hyperextend,
    'hyperfocus': _w_hyperfocus, 'hyperrealistic': _w_hyperrealistic,
    'hyperlocal': _w_hyperlocal, 'hyperaware': _w_hyperaware,
    'hypervitaminosis': _w_hypervitaminosis, 'hyperbolic': _w_hyperbolic,
    'hypergrowth': _w_hypergrowth, 'hyperlinked': _w_hyperlinked,
    'prefix-pre2plus-counter': _p_prefix_pre2plus_counter,
    'prefix-pre2plus-endo': _p_prefix_pre2plus_endo,
    'prefix-pre2plus-eu': _p_prefix_pre2plus_eu,
    'prefix-pre2plus-hyper': _p_prefix_pre2plus_hyper,
}
