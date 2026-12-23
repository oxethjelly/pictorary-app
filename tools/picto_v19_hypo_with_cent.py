#!/usr/bin/env python3
"""Pictograms for Pictorary v1.9.0 — added words for hypo- / with- / cent-
(11 + 7 + 5 = 23 words).

Style: same flat pictogram style as picto_v16 (navy + gold/white/sky/
red/green/orange, faceless, no busy background). Reuses picto_v12's
helpers and the video module's primitives (P.*). Text inside pictures
is numbers / unit symbols only. No star shapes.

Each fn(d, cx, cy, s): draws one meaning-picture centred at (cx, cy).
s is the half-width unit; the picture spans roughly cx +/- 1.6*s.

Render: tools/render_v19_hypo_with_cent.py (transparent 480px canvas,
S=130, crop to content bbox + 16px pad, resize 2x — same as render_v16).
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
figure = P.figure
heart = P.heart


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


def _left_arrow(d, x0, x1, cy, color=GOLD, w=10):
    """Gold arrow pointing left, from x0 (tail) to x1 (head)."""
    d.line([(x0, cy), (x1 + 0.3 * abs(x0 - x1) * 0.1, cy)], fill=color, width=w)
    ah = 0.28 * abs(x0 - x1)
    d.polygon([(x1, cy), (x1 + ah, cy - 0.22 * ah), (x1 + ah, cy + 0.22 * ah)],
              fill=color)


def _confetti(d, cx, cy, s):
    """Three small gold dots (celebration confetti)."""
    for dx, dy, r in [(-0.7, -0.3, 0.09), (0.0, 0.35, 0.11), (0.7, -0.25, 0.08)]:
        d.ellipse([cx + dx * s - r * s, cy + dy * s - r * s,
                   cx + dx * s + r * s, cy + dy * s + r * s], fill=GOLD)


# ------------------------------------------------------------------ hypo-
def _w_hypocrisy(d, cx, cy, s):
    """Hypocrisy: two faces — gold circle behind, white circle front."""
    d.ellipse([cx - 1.05 * s, cy - 0.95 * s, cx + 0.35 * s, cy + 0.45 * s],
              fill=GOLD)
    d.ellipse([cx - 0.35 * s, cy - 0.45 * s, cx + 1.05 * s, cy + 0.95 * s],
              fill=WHITE)


def _w_hypocrite(d, cx, cy, s):
    """Hypocrite: a person wearing a gold mask over the face."""
    figure(d, cx, cy + 0.15 * s, 0.95 * s, WHITE)
    # gold mask band over the head (head centre cy-0.41s, r 0.25s)
    d.ellipse([cx - 0.28 * s, cy - 0.62 * s, cx + 0.28 * s, cy - 0.30 * s],
              fill=GOLD)


def _w_hypotenuse(d, cx, cy, s):
    """Hypotenuse: right triangle, hypotenuse in gold."""
    # right triangle (white outline)
    d.line([(cx - 0.9 * s, cy + 0.7 * s), (cx - 0.9 * s, cy - 0.7 * s),
            (cx + 0.9 * s, cy + 0.7 * s), (cx - 0.9 * s, cy + 0.7 * s)],
           fill=WHITE, width=10, joint='curve')
    # hypotenuse (gold, thicker, drawn over)
    d.line([(cx - 0.9 * s, cy - 0.7 * s), (cx + 0.9 * s, cy + 0.7 * s)],
           fill=GOLD, width=14)
    # right-angle mark at the bottom-left corner
    d.line([(cx - 0.9 * s, cy + 0.35 * s), (cx - 0.55 * s, cy + 0.35 * s),
            (cx - 0.55 * s, cy + 0.7 * s)], fill=WHITE, width=6)


def _w_hypochondria(d, cx, cy, s):
    """Hypochondria: magnifier over a heart (examining one's health)."""
    heart(d, cx - 0.25 * s, cy + 0.15 * s, 0.75 * s)
    V.mag(d, cx + 0.35 * s, cy - 0.25 * s, 0.85 * s)


def _w_hypothalamus(d, cx, cy, s):
    """Hypothalamus: brain (three lobes) with a gold dot below it."""
    for dx, dy, r in [(-0.45, -0.15, 0.55), (0.4, -0.25, 0.55), (0.0, 0.35, 0.6)]:
        d.ellipse([cx + dx * s - r * s, cy + dy * s - r * s,
                   cx + dx * s + r * s, cy + dy * s + r * s], fill=WHITE)
    d.ellipse([cx - 0.20 * s, cy + 0.75 * s, cx + 0.20 * s, cy + 1.15 * s],
              fill=GOLD)


def _w_hypoglycemic(d, cx, cy, s):
    """Hypoglycemic: a blood drop with a down arrow (sugar low)."""
    V.drop(d, cx - 0.35 * s, cy, 0.95 * s)
    V.down_a(d, cx + 0.75 * s, cy, 0.7 * s)


def _w_hypotensive(d, cx, cy, s):
    """Hypotensive: a pressure gauge, needle pointing low."""
    d.ellipse([cx - 0.9 * s, cy - 0.9 * s, cx + 0.9 * s, cy + 0.9 * s],
              outline=WHITE, width=8)
    d.line([(cx, cy), (cx - 0.55 * s, cy + 0.55 * s)], fill=GOLD, width=10)
    d.ellipse([cx - 0.12 * s, cy - 0.12 * s, cx + 0.12 * s, cy + 0.12 * s],
              fill=GOLD)


def _w_hypothermic(d, cx, cy, s):
    """Hypothermic: thermometer nearly empty + snowflake."""
    _thermo(d, cx - 0.35 * s, cy, 0.85 * s, 0.2)
    V.snow(d, cx + 0.85 * s, cy + 0.35 * s, 0.55 * s)


def _w_hypomania(d, cx, cy, s):
    """Hypomania: a person with a small up arrow (mildly elevated)."""
    figure(d, cx - 0.15 * s, cy + 0.25 * s, 0.9 * s, WHITE)
    V.up_a(d, cx + 0.85 * s, cy - 0.45 * s, 0.55 * s)


def _w_hypochondriac(d, cx, cy, s):
    """Hypochondriac: a person holding their heart, worry dots above."""
    figure(d, cx - 0.1 * s, cy + 0.2 * s, 0.9 * s, WHITE)
    heart(d, cx - 0.1 * s, cy + 0.35 * s, 0.35 * s)
    V.dots(d, cx - 0.1 * s, cy - 0.95 * s, 0.45 * s, n=3)


def _w_hypothyroidism(d, cx, cy, s):
    """Hypothyroidism: a person, gold dot at the throat, down arrow."""
    figure(d, cx - 0.3 * s, cy + 0.2 * s, 0.9 * s, WHITE)
    d.ellipse([cx - 0.45 * s, cy - 0.28 * s, cx - 0.15 * s, cy + 0.02 * s],
              fill=GOLD)
    V.down_a(d, cx + 0.8 * s, cy, 0.65 * s)


# ------------------------------------------------------------------ with-
def _w_withdrawal(d, cx, cy, s):
    """Withdrawal: a box with an arrow coming out (taking out)."""
    V.out_a(d, cx, cy, 1.0 * s)


def _w_withholding(d, cx, cy, s):
    """Withholding: a document with a lock (held back)."""
    V.doc(d, cx - 0.25 * s, cy, 0.9 * s)
    V.lock(d, cx + 0.7 * s, cy + 0.35 * s, 0.6 * s)


def _w_without(d, cx, cy, s):
    """Without: an empty cup (nothing inside)."""
    V.cup(d, cx, cy, 1.05 * s)


def _w_withdrawn(d, cx, cy, s):
    """Withdrawn: a person inside a gold ring (withdrawn into oneself)."""
    figure(d, cx, cy + 0.1 * s, 0.85 * s, WHITE)
    V.ring(d, cx, cy + 0.1 * s, 1.15 * s, GOLD, 8)


def _w_withholder(d, cx, cy, s):
    """Withholder: a person with a lock (holding something back)."""
    figure(d, cx - 0.3 * s, cy + 0.2 * s, 0.9 * s, WHITE)
    V.lock(d, cx + 0.7 * s, cy + 0.3 * s, 0.6 * s)


def _w_withstander(d, cx, cy, s):
    """Withstander: a person with a shield (standing firm)."""
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.9 * s, WHITE)
    V.shield(d, cx + 0.7 * s, cy, 0.8 * s)


def _w_withdrawer(d, cx, cy, s):
    """Withdrawer: a person with a money bag (taking money out)."""
    figure(d, cx - 0.35 * s, cy + 0.2 * s, 0.9 * s, WHITE)
    P.bag(d, cx + 0.75 * s, cy + 0.25 * s, 0.65 * s)


# ------------------------------------------------------------------ cent-
def _w_centenary(d, cx, cy, s):
    """Centenary: '100' with confetti (100th anniversary)."""
    txt(d, cx, cy - 0.25 * s, '100', 150, GOLD)
    _confetti(d, cx, cy + 0.65 * s, 0.9 * s)


def _w_centisecond(d, cx, cy, s):
    """Centisecond: a clock with '0.01' (1/100 second)."""
    V.clock(d, cx, cy - 0.25 * s, 0.85 * s)
    txt(d, cx, cy + 0.85 * s, '0.01', 62, SKY)


def _w_sesquicentennial(d, cx, cy, s):
    """Sesquicentennial: '150' with confetti (150th anniversary)."""
    txt(d, cx, cy - 0.25 * s, '150', 140, GOLD)
    _confetti(d, cx, cy + 0.65 * s, 0.9 * s)


def _w_centipedal(d, cx, cy, s):
    """Centipedal: a centipede (segmented body + many legs)."""
    for i in range(5):
        seg_cx = cx - 0.9 * s + i * 0.45 * s
        d.ellipse([seg_cx - 0.24 * s, cy - 0.24 * s,
                   seg_cx + 0.24 * s, cy + 0.24 * s], fill=WHITE)
        d.line([(seg_cx, cy + 0.24 * s), (seg_cx - 0.12 * s, cy + 0.55 * s)],
               fill=WHITE, width=6)
        d.line([(seg_cx, cy + 0.24 * s), (seg_cx + 0.12 * s, cy + 0.55 * s)],
               fill=WHITE, width=6)
    # antennae at the front (right end)
    d.line([(cx + 0.9 * s, cy - 0.1 * s), (cx + 1.25 * s, cy - 0.5 * s)],
           fill=WHITE, width=6)
    d.line([(cx + 0.9 * s, cy), (cx + 1.25 * s, cy - 0.25 * s)],
           fill=WHITE, width=6)


def _w_cental(d, cx, cy, s):
    """Cental: a balance scale with '100' (100 pounds)."""
    V.scale(d, cx, cy + 0.15 * s, 0.95 * s)
    txt(d, cx, cy - 0.85 * s, '100', 72, GOLD)


# ------------------------------------------------------------------ registry
PICTOS = {
    'hypocrisy': _w_hypocrisy,
    'hypocrite': _w_hypocrite,
    'hypotenuse': _w_hypotenuse,
    'hypochondria': _w_hypochondria,
    'hypothalamus': _w_hypothalamus,
    'hypoglycemic': _w_hypoglycemic,
    'hypotensive': _w_hypotensive,
    'hypothermic': _w_hypothermic,
    'hypomania': _w_hypomania,
    'hypochondriac': _w_hypochondriac,
    'hypothyroidism': _w_hypothyroidism,
    'withdrawal': _w_withdrawal,
    'withholding': _w_withholding,
    'without': _w_without,
    'withdrawn': _w_withdrawn,
    'withholder': _w_withholder,
    'withstander': _w_withstander,
    'withdrawer': _w_withdrawer,
    'centenary': _w_centenary,
    'centisecond': _w_centisecond,
    'sesquicentennial': _w_sesquicentennial,
    'centipedal': _w_centipedal,
    'cental': _w_cental,
}
