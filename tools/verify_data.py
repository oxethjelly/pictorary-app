#!/usr/bin/env python3
"""Verify pictogram-vocab-app data.json.

v1.10.0 (2026-12-24): 23 new 準1級 prefix packs (Batch 5:
ambi/arch/be/cata/di/dys/hetero/hexa/homo/intra/macro/mega/meso/neo/
octo/omni/pan/proto/pseudo/retro/supra/fore/bio; 386 words: 69 video
+ 317 added).
Total 110 packs, 2028 words: 315 video + 1713 added. gradeLabel now
'英検3級・準2級・準2級プラス・2級・準1級'. The 87 pre-existing packs
are byte-identical to tools/data-v1.9.0.json. New in v1.10.0: the 23
pre1 prefix packs appended to the prefixes array as their own chain
(grade2-quadri.next stays null); per-word corpus fields on the new
words (same CEFR-J + NGSL join as v1.3.0); the ambi/arch/be/cata/di/
fore/bio video words come from the v3/v4 scripts (fixed), the rest are
Gemini-selected and dictionary-verified only (grade re-check owed at
video production). fore- video is 3 words (forecast promoted from
added: script v4, user decision 2026-12-23 21:34 "3語に減らさない").
bio- video is 3 words (biomimicry added from script v4 FACTS, OED
confirmed, grade conditional). dys- video is dysfunction/dyslexia/
dystopia (dyspepsia is added). proto- video is prototype/protocol/
protagonist (proton is added). supersonic is kept (super- is a variant
form of supra-). Capitalized headwords (Mesolithic, Mesoamerica,
Mesopotamia, Mesozoic, Neolithic) stay capitalized; their picto
filenames keep the capital (microSD.png precedent).
retrograde-amnesia's example uses the spaced form "retrograde amnesia"
(WORD_FORM_EXCEPTIONS).

v1.9.0 (2026-12-24): long-video word top-up — 23 added words for
hypo- (+11: hypocrisy/hypocrite/hypotenuse/hypochondria/hypothalamus/
hypoglycemic/hypotensive/hypothermic/hypomania/hypochondriac/
hypothyroidism), with- (+7: withdrawal/withholding/without/withdrawn/
withholder/withstander/withdrawer), cent- (+5: centenary/centisecond/
sesquicentennial/centipedal/cental). Total 87 packs, 1642 words:
246 video + 1396 added. with- reaches only 12 words (useful with-
words do not exist in English beyond these; archaic withal/withsay
and obscure withy/withers excluded). cent- reaches 20 (centipedal/
cental are rare words, marked conditional). All 23 new words are
dictionary-verified for etymology (hypnosis is hypnos 'sleep', not
hypo-; centaur/central/concentrate are not centum '100'; centenarian/
centime/centavo/tercentenary duplicate the grade2-cent pack and were
not reused). New pictograms in tools/picto_v19_hypo_with_cent.py.
The three touched packs are exempt from the v1.1.0 / v1.2.0 /
v1.7.0 byte-identity checks below; every other pack is byte-identical
to v1.8.0 (tools/data-v1.8.0.json).

v1.8.0 (2026-12-24): 18 new 2級 prefix packs (Batch 4:
in/dia/epi/para/meta/ana/apo/syn/auto/hemi/demi/vice/hind/step/cent/
deca/penta/quadri; 252 words: 48 video + 204 added).
Total 87 packs, 1619 words: 246 video + 1373 added. gradeLabel now
'英検3級・準2級・準2級プラス・2級'. The 69 pre-existing packs are
byte-identical to tools/data-v1.7.0.json. New in v1.8.0: the 18
grade2 prefix packs appended to the prefixes array as their own
chain (pre2plus-photo.next stays null); per-word corpus fields on the
new words (same CEFR-J + NGSL join as v1.3.0); all video words are
Gemini-selected and dictionary-verified only (grade re-check owed at
video production). cent- video is 1 word (centenarian, promoted from
added: Gemini's 3 video words all duplicate the grade-3 cent pack).
vice- headwords with spaces use hyphenated picto names
(vice-president.png etc.).

v1.7.0 (2026-12-23): 20 new 準2級プラス prefix packs (Batch 3:
ab/ad/bene/contra/counter/endo/eu/hyper/hypo/infra/intro/iso/mal/ob/
per/peri/poly/sur/ultra/photo; 314 words: 55 video + 259 added).
Total 69 packs, 1367 words: 198 video + 1169 added. gradeLabel now
'英検3級・準2級・準2級プラス'. The 49 pre-existing packs are
byte-identical to tools/data-v1.6.0.json. New in v1.7.0: the 20
pre2plus prefix packs appended to the prefixes array as their own
chain (pre2-uni.next stays null); per-word corpus fields on the new
words (same CEFR-J + NGSL join as v1.3.0); the ab/ad/bene/contra/
photo video words come from the v3 scripts (fixed), the rest are
Gemini-selected and dictionary-verified only (grade re-check owed at
video production).

v1.6.0 (2026-12-23): star difficulty system removed entirely (user
decision 「星はなくそう」). No pack carries a 'stars' field; the check
below asserts its absence on every pack. Home groups by kind only
(接頭辞／接尾辞) in chain order; corpus marks are unchanged.

v1.5.0 (3級 7 prefixes, 148 words + 準2級 20 prefixes, 413 words +
10 3級 suffixes, 225 words + 12 準2級 suffixes, 267 words; total
49 packs, 1053 words: 143 video + 910 added).
New in v1.5.0: the 12 準2級 suffix packs (kind 'suffix')
appended to the suffix chain after suf-ous; per-word corpus fields
on the new words (same CEFR-J + NGSL join as v1.3.0). The 27 prefixes
+ 10 suffixes are byte-identical to tools/data-v1.4.0.json.

3級 part (unchanged from v1.1.0):
  * 7 prefixes byte-identical to tools/data-v1.1.0.json
  * Method A/B for the 21 video words (v3 scripts + ASR) as in v1.1.0

準2級 part:
  * per-prefix word counts == expected (see EXPECTED_COUNTS_PRE2)
  * video words first: exactly 3 per prefix, except pre2-en / pre2-extra /
    pre2-with which have 2
  * every word has >= 1 example; every picto file and every
    prefix-pre2-*.png exists
  * no word / meaning duplicates within a prefix
  * next chain: co→de→en→ex→extra→mis→with→inter→micro→mono→multi→
    non→post→pro→semi→sub→tele→trans→tri→uni→null; 3級 chain untouched
  * run1 video words (7 prefixes WITH videos): Method A' — v3 scripts
    (gemini-roadmaps/grade-pre2/v3-prefix-7/*-script-v2.md):
    S1 statement verbatim; decomposition line's morpheme texts + final
    word match data (glosses were normalised at build time, see NOTES);
    S5/S6 example-card English appears among the video words' examples.
    Method B — union of v3 ASR + v1 ASR + compilation-tail ASR display
    texts: statement, each word, each meaning (or how core), each
    example sentence appear.
  * run2/run3 video words: dictionary-only verification (no scripts/ASR
    exist yet); structural checks only, plus the poster/train
    replacements (post video == postpone/postgame/postwar; trans video
    == transfer/translate/transport).

3級 suffix part (new in v1.4.0):
  * per-suffix word counts == expected (see EXPECTED_COUNTS_SUF)
  * video words first: exactly 3 per suffix, except suf-less which has 2
  * every word has >= 1 example; every picto file and every
    prefix-suf-*.png exists; kind == 'suffix'
  * no word / meaning duplicates within a suffix
  * next chain: ful→less→er-or→ly→y→ish→en→ness→ment→ous→null
  * run1A video words (5 suffixes WITH videos): Method A'' — v3a suffix
    scripts (gemini-roadmaps/grade3/v3a-suffix-5/*-script-v2.md):
    each word + meaning appears in the S3/S4/S5 introduction lines;
    each decomposition base text appears in the diagram notes.
    Example sentences are app-written standard examples (the suffix
    videos contain no example cards) — structural check only.
  * run1B video words: dictionary-only verification (no scripts/ASR
    exist yet); structural checks only, plus the ish replacement
    (ish video == childish/foolish/selfish; English/Spanish dropped).

Known exception: mislead's example "Don't be misled by appearances."
contains 'misled', not the substring 'mislead'.

Usage: python3 tools/verify_data.py  (exit 0 = all pass)
"""
import csv
import json
import re
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent
DATA = json.loads((APP / 'data.json').read_text(encoding='utf-8'))
V3 = Path.home() / 'workspace/goals/youtube/gemini-roadmaps/grade3/v3-prefix-7'
V3_PRE2 = Path.home() / 'workspace/goals/youtube/gemini-roadmaps/grade-pre2/v3-prefix-7'
WORK = Path.home() / 'workspace/goals/youtube/work'

SCRIPT = {'inter': 'inter', 'down': 'down', 'a': 'a', 'under': 'under',
          'pro': 'pro', 'cent': 'cent', 'up': 'up'}
EXPECTED_COUNTS = {'inter': 23, 'down': 20, 'a': 22, 'under': 22,
                   'pro': 23, 'cent': 20, 'up': 23}
EXPECTED_COUNTS_PRE2 = {
    'pre2-co': 23, 'pre2-de': 23, 'pre2-en': 22, 'pre2-ex': 23,
    'pre2-extra': 12, 'pre2-mis': 23, 'pre2-with': 12,
    'pre2-inter': 22, 'pre2-micro': 22, 'pre2-mono': 22,
    'pre2-multi': 22, 'pre2-non': 23, 'pre2-post': 19, 'pre2-pro': 22,
    'pre2-semi': 22, 'pre2-sub': 23, 'pre2-tele': 21, 'pre2-trans': 22,
    'pre2-tri': 19, 'pre2-uni': 23,
}
VIDEO_COUNTS_PRE2 = {k: (2 if k in ('pre2-en', 'pre2-extra', 'pre2-with') else 3)
                     for k in EXPECTED_COUNTS_PRE2}
PRE2_CHAIN = ['pre2-co', 'pre2-de', 'pre2-en', 'pre2-ex', 'pre2-extra',
              'pre2-mis', 'pre2-with', 'pre2-inter', 'pre2-micro',
              'pre2-mono', 'pre2-multi', 'pre2-non', 'pre2-post',
              'pre2-pro', 'pre2-semi', 'pre2-sub', 'pre2-tele',
              'pre2-trans', 'pre2-tri', 'pre2-uni']
# --- v1.4.0: 3級 suffixes ---
EXPECTED_COUNTS_SUF = {
    'suf-ful': 22, 'suf-less': 22, 'suf-er-or': 23, 'suf-ly': 23,
    'suf-y': 23, 'suf-ish': 21, 'suf-en': 23, 'suf-ness': 23,
    'suf-ment': 23, 'suf-ous': 22,
    'suf-ive': 23, 'suf-ity': 21, 'suf-al': 23, 'suf-ic': 23,
    'suf-ate': 20, 'suf-ify': 22, 'suf-ize': 22, 'suf-ance': 23,
    'suf-ant': 23, 'suf-ery': 21, 'suf-hood': 23, 'suf-ship': 23,
}
VIDEO_COUNTS_SUF = {k: (2 if k == 'suf-less' else 3)
                    for k in EXPECTED_COUNTS_SUF}
SUF_CHAIN = ['suf-ful', 'suf-less', 'suf-er-or', 'suf-ly', 'suf-y',
             'suf-ish', 'suf-en', 'suf-ness', 'suf-ment', 'suf-ous',
             'suf-ive', 'suf-ity', 'suf-al', 'suf-ic', 'suf-ate',
             'suf-ify', 'suf-ize', 'suf-ance', 'suf-ant', 'suf-ery',
             'suf-hood', 'suf-ship']
# --- v1.7.0: 準2級プラス prefixes ---
EXPECTED_COUNTS_PRE2PLUS = {
    'pre2plus-ab': 19, 'pre2plus-ad': 23, 'pre2plus-bene': 10,
    'pre2plus-contra': 14, 'pre2plus-counter': 11, 'pre2plus-endo': 8,
    'pre2plus-eu': 10, 'pre2plus-hyper': 23, 'pre2plus-hypo': 22,
    'pre2plus-infra': 7, 'pre2plus-intro': 11, 'pre2plus-iso': 9,
    'pre2plus-mal': 23, 'pre2plus-ob': 21, 'pre2plus-per': 23,
    'pre2plus-peri': 12, 'pre2plus-poly': 22, 'pre2plus-sur': 15,
    'pre2plus-ultra': 21, 'pre2plus-photo': 21,
}
VIDEO_COUNTS_PRE2PLUS = {
    k: (2 if k in ('pre2plus-bene', 'pre2plus-infra', 'pre2plus-iso',
                   'pre2plus-peri', 'pre2plus-photo') else 3)
    for k in EXPECTED_COUNTS_PRE2PLUS}
PRE2PLUS_CHAIN = ['pre2plus-ab', 'pre2plus-ad', 'pre2plus-bene',
                  'pre2plus-contra', 'pre2plus-counter', 'pre2plus-endo',
                  'pre2plus-eu', 'pre2plus-hyper', 'pre2plus-hypo',
                  'pre2plus-infra', 'pre2plus-intro', 'pre2plus-iso',
                  'pre2plus-mal', 'pre2plus-ob', 'pre2plus-per',
                  'pre2plus-peri', 'pre2plus-poly', 'pre2plus-sur',
                  'pre2plus-ultra', 'pre2plus-photo']
# --- v1.7.0: 準2級プラス prefix video words (per tools/batch3-decisions.md) ---
RUN_PRE2PLUS_VIDEO = {
    'pre2plus-ab': ['abnormal', 'absorb', 'abstract'],
    'pre2plus-ad': ['adopt', 'adjust', 'adapt'],
    'pre2plus-bene': ['benefit', 'beneficial'],
    'pre2plus-contra': ['contrast', 'contrary', 'controversial'],
    'pre2plus-counter': ['counterattack', 'counterpart', 'counterbalance'],
    'pre2plus-endo': ['endoskeleton', 'endoscope', 'endorphin'],
    'pre2plus-eu': ['euphoria', 'euphemism', 'eulogy'],
    'pre2plus-hyper': ['hyperactive', 'hyperlink', 'hypertension'],
    'pre2plus-hypo': ['hypothermia', 'hypoglycemia', 'hypotension'],
    'pre2plus-infra': ['infrastructure', 'infrared'],
    'pre2plus-intro': ['introduce', 'introduction', 'introvert'],
    'pre2plus-iso': ['isosceles', 'isotope'],
    'pre2plus-mal': ['malfunction', 'malnutrition', 'malware'],
    'pre2plus-ob': ['object', 'observe', 'oppose'],
    'pre2plus-per': ['perfect', 'perform', 'persuade'],
    'pre2plus-peri': ['period', 'perimeter'],
    'pre2plus-poly': ['polygon', 'polyester', 'polytechnic'],
    'pre2plus-sur': ['surface', 'survive', 'surpass'],
    'pre2plus-ultra': ['ultraviolet', 'ultrasonic', 'ultramodern'],
    'pre2plus-photo': ['photography', 'photocopy'],
}
# --- v1.8.0: 2級 prefixes ---
EXPECTED_COUNTS_GRADE2 = {
    'grade2-in': 23, 'grade2-dia': 22, 'grade2-epi': 11,
    'grade2-para': 13, 'grade2-meta': 12, 'grade2-ana': 8,
    'grade2-apo': 7, 'grade2-syn': 22, 'grade2-auto': 21,
    'grade2-hemi': 9, 'grade2-demi': 6, 'grade2-vice': 10,
    'grade2-hind': 7, 'grade2-step': 12, 'grade2-cent': 11,
    'grade2-deca': 17, 'grade2-penta': 19, 'grade2-quadri': 22,
}
VIDEO_COUNTS_GRADE2 = {
    k: (1 if k == 'grade2-cent' else
        2 if k in ('grade2-apo', 'grade2-hemi', 'grade2-demi',
                   'grade2-hind') else 3)
    for k in EXPECTED_COUNTS_GRADE2}
GRADE2_CHAIN = ['grade2-in', 'grade2-dia', 'grade2-epi', 'grade2-para',
                'grade2-meta', 'grade2-ana', 'grade2-apo', 'grade2-syn',
                'grade2-auto', 'grade2-hemi', 'grade2-demi', 'grade2-vice',
                'grade2-hind', 'grade2-step', 'grade2-cent', 'grade2-deca',
                'grade2-penta', 'grade2-quadri']
# --- v1.8.0: 2級 prefix video words (per tools/batch4-decisions.md) ---
RUN_GRADE2_VIDEO = {
    'grade2-in': ['impossible', 'invisible', 'irregular'],
    'grade2-dia': ['diagram', 'dialogue', 'diameter'],
    'grade2-epi': ['epicenter', 'epidemic', 'episode'],
    'grade2-para': ['parachute', 'paragraph', 'parallel'],
    'grade2-meta': ['metabolism', 'metamorphosis', 'metaphor'],
    'grade2-ana': ['analysis', 'analyze', 'anatomy'],
    'grade2-apo': ['apology', 'apostle'],
    'grade2-syn': ['symbol', 'sympathy', 'system'],
    'grade2-auto': ['automatic', 'automobile', 'autograph'],
    'grade2-hemi': ['hemisphere', 'hemicircle'],
    'grade2-demi': ['demigod', 'demitasse'],
    'grade2-vice': ['vice president', 'vice chairman', 'vice versa'],
    'grade2-hind': ['hindsight', 'hindleg'],
    'grade2-step': ['stepmother', 'stepfather', 'stepbrother'],
    'grade2-cent': ['centenarian'],
    'grade2-deca': ['decade', 'decathlon', 'decagon'],
    'grade2-penta': ['pentagon', 'pentathlon', 'pentagram'],
    'grade2-quadri': ['quadrilateral', 'quadruped', 'quadruple'],
}
# --- v1.10.0: 準1級 prefixes ---
EXPECTED_COUNTS_PRE1 = {
    'pre1-ambi': 7, 'pre1-arch': 10, 'pre1-be': 12, 'pre1-cata': 10,
    'pre1-di': 10, 'pre1-dys': 11, 'pre1-hetero': 22, 'pre1-hexa': 22,
    'pre1-homo': 20, 'pre1-intra': 22, 'pre1-macro': 21, 'pre1-mega': 23,
    'pre1-meso': 13, 'pre1-neo': 18, 'pre1-octo': 15, 'pre1-omni': 14,
    'pre1-pan': 13, 'pre1-proto': 14, 'pre1-pseudo': 22, 'pre1-retro': 20,
    'pre1-supra': 23, 'pre1-fore': 22, 'pre1-bio': 22,
}
VIDEO_COUNTS_PRE1 = {k: 3 for k in EXPECTED_COUNTS_PRE1}
PRE1_CHAIN = ['pre1-ambi', 'pre1-arch', 'pre1-be', 'pre1-cata',
              'pre1-di', 'pre1-dys', 'pre1-hetero', 'pre1-hexa',
              'pre1-homo', 'pre1-intra', 'pre1-macro', 'pre1-mega',
              'pre1-meso', 'pre1-neo', 'pre1-octo', 'pre1-omni',
              'pre1-pan', 'pre1-proto', 'pre1-pseudo', 'pre1-retro',
              'pre1-supra', 'pre1-fore', 'pre1-bio']
# --- v1.10.0: 準1級 prefix video words (per tools/batch5-decisions.md) ---
RUN_PRE1_VIDEO = {
    'pre1-ambi': ['ambiguous', 'ambivalent', 'ambiguity'],
    'pre1-arch': ['architectural', 'archipelago', 'architect'],
    'pre1-be': ['bewilder', 'belittle', 'befriend'],
    'pre1-cata': ['catastrophe', 'catalogue', 'catalyst'],
    'pre1-di': ['dilemma', 'dichotomy', 'dioxide'],
    'pre1-dys': ['dysfunction', 'dyslexia', 'dystopia'],
    'pre1-hetero': ['heterodox', 'heterogeneous', 'heterosexual'],
    'pre1-hexa': ['hexagon', 'hexagonal', 'hexameter'],
    'pre1-homo': ['homogeneous', 'homonym', 'homosexual'],
    'pre1-intra': ['intramural', 'intranet', 'intravenous'],
    'pre1-macro': ['macrobiotic', 'macrocosm', 'macroeconomics'],
    'pre1-mega': ['megabyte', 'megalomania', 'megaphone'],
    'pre1-meso': ['mesosphere', 'Mesolithic', 'mesoscale'],
    'pre1-neo': ['neon', 'neologism', 'neonatal'],
    'pre1-octo': ['octopus', 'octagon', 'octave'],
    'pre1-omni': ['omnivore', 'omnipotent', 'omniscient'],
    'pre1-pan': ['pandemic', 'panorama', 'panacea'],
    'pre1-proto': ['prototype', 'protocol', 'protagonist'],
    'pre1-pseudo': ['pseudonym', 'pseudoscience', 'pseudocode'],
    'pre1-retro': ['retrospective', 'retrograde', 'retrofit'],
    'pre1-supra': ['supersonic', 'supranational', 'supramolecular'],
    'pre1-fore': ['foresee', 'foreshadow', 'forecast'],
    'pre1-bio': ['biodiversity', 'biodegradable', 'biomimicry'],
}
# --- v1.5.0: 準2級 suffix video words (all Gemini-selected) ---
RUN2_SUF_VIDEO = {
    'suf-ive': ['active', 'creative', 'expensive'],
    'suf-ity': ['electricity', 'ability', 'activity'],
    'suf-al': ['natural', 'national', 'musical'],
    'suf-ic': ['historic', 'electric', 'scientific'],
    'suf-ate': ['create', 'celebrate', 'decorate'],
    'suf-ify': ['identify', 'satisfy', 'simplify'],
    'suf-ize': ['realize', 'organize', 'apologize'],
    'suf-ance': ['chance', 'importance', 'difference'],
    'suf-ant': ['student', 'assistant', 'patient'],
    'suf-ery': ['bakery', 'gallery', 'pottery'],
    'suf-hood': ['childhood', 'neighborhood', 'brotherhood'],
    'suf-ship': ['friendship', 'relationship', 'membership'],
}
# run1A video words (fixed from the v3a suffix scripts + brief).
RUN1A_SUF_VIDEO = {
    'suf-ful': ['helpful', 'careful', 'beautiful'],
    'suf-less': ['careless', 'useless'],
    'suf-er-or': ['teacher', 'singer', 'visitor'],
    'suf-ly': ['quickly', 'slowly', 'friendly'],
    'suf-y': ['rainy', 'sunny', 'cloudy'],
}
# v3a suffix script file slug per suffix (for the Method A'' check).
V3A_SUF = {'suf-ful': 'ful', 'suf-less': 'less', 'suf-er-or': 'er-or',
           'suf-ly': 'ly', 'suf-y': 'y'}
RUN1 = {'pre2-co': 'co-con', 'pre2-de': 'de', 'pre2-en': 'en-em',
        'pre2-ex': 'ex', 'pre2-extra': 'extra', 'pre2-mis': 'mis',
        'pre2-with': 'with'}
# word -> acceptable alternate forms in its example sentence
WORD_FORM_EXCEPTIONS = {'mislead': ['misled'],
                        'misunderstand': ['misunderstood'],
                        'withdraw': ['withdrew'],
                        'transmute': ['transmuting'],
                        # v1.5.0 Batch 2: inflected-form examples kept as
                        # natural English (decisions doc, same type as the
                        # 4 above): -ify verbs + activity (plural).
                        'activity': ['activities'],
                        'satisfy': ['satisfied'],
                        'purify': ['purifies'],
                        'solidify': ['solidified'],
                        'magnify': ['magnifies'],
                        'amplify': ['amplifies'],
                        'terrify': ['terrified'],
                        'horrify': ['horrified'],
                        'modify': ['modified'],
                        'certify': ['certifies'],
                        'glorify': ['glorifies'],
                        'electrify': ['electrified'],
                        # v1.7.0 Batch 3: inflected-form example kept as
                        # natural English (same type as the above):
                        # occupy 'Boxes occupied most of the garage.'
                        'occupy': ['occupied'],
                        # v1.10.0 Batch 5: spaced-form example kept as
                        # natural English (same type as vice versa):
                        # retrograde-amnesia 'retrograde amnesia'
                        'retrograde-amnesia': ['retrograde amnesia']}
# run1 video words whose data how-phrase differs from the v3 script's
# 分解図 how-phrase. In both cases the data how is built from the parts
# (the app's how format), while the script paraphrases:
#   depart: script '離れて出発する' vs data '離れて別れる' (離れて＋別れる)
#   encourage: script '勇気づける' vs data '勇気を持たせる' (〜にする＋勇気)
KNOWN_HOW_DIVERGENCES = {'depart': '離れて出発する',
                         'encourage': '勇気づける',
                         'decrease': '減っていく',
                         'destroy': '建てたものを壊す',
                         'envelope': '包んで入れる'}
# run1 prefixes whose v3 script 次動画 section does not name the chain
# next (scripts reflect the older video order; the data chain is
# authoritative): extra has no next yet (未定); mis names co-/con-;
# with names mis-.
KNOWN_STALE_NEXT = {'pre2-extra': '未定',
                    'pre2-mis': 'co-/con-',
                    'pre2-with': 'mis-'}

failures = []
notes = []


def check(cond, msg):
    if cond:
        print(f'  OK  {msg}')
    else:
        print(f'  FAIL {msg}')
        failures.append(msg)


def parse_decomp(line):
    """Parse '分解図「A（g1）＋ B（g2）→ HOW → WORD（MEANING）」'.
    Returns (parts, how, word, meaning) or None."""
    m = re.search(r'分解図(?:（橋渡しなし）)?「(.+?)」', line)
    if not m:
        return None
    inner = m.group(1)
    segs = [s.strip() for s in inner.split('→')]
    if len(segs) not in (2, 3):
        return None
    part_segs = segs[0].split('＋')
    if len(part_segs) != 2:
        return None
    parts = []
    for ps in part_segs:
        mm = re.match(r'^(.+?)（(.+?)）$', ps.strip())
        if not mm:
            return None
        parts.append({'t': mm.group(1), 'g': mm.group(2)})
    # 3 segments = parts → HOW → WORD(MEANING); 2 = parts → WORD(MEANING)
    if len(segs) == 3:
        how = segs[1].strip()
        last = segs[2].strip()
    elif len(segs) == 2:
        how = None
        last = segs[1].strip()
    else:
        return None
    mm = re.match(r'^(.+?)（(.+?)）$', last)
    if not mm:
        return None
    return parts, how, mm.group(1), mm.group(2)


def parse_decomp_pre2(line):
    """Parse a pre2 run1 分解図 line. Returns (morphemes, how, word) or
    None. Morphemes are the raw 'X（gloss）' or bare 'X' segments before
    the first '→'; the final segment's word is taken before any '（'.
    The pre2 scripts put an English collocation (not the meaning) in the
    final parentheses, and some lines have a single morpheme (extra) or
    a bare morpheme without gloss (mis-). Glosses may contain nested 「」
    (e.g. もとは「育つ」), so the outer match is greedy to the last 」."""
    m = re.search(r'分解図「(.+)」', line)
    if not m:
        return None
    inner = m.group(1)
    segs = [s.strip() for s in inner.split('→')]
    if len(segs) < 2:
        return None
    morph_segs = [s.strip() for s in segs[0].split('＋')]
    morphs = []
    for ms in morph_segs:
        mm = re.match(r'^(.+?)（(.+?)）$', ms)
        morphs.append(mm.group(1) if mm else ms)
    last = segs[-1].strip()
    mm = re.match(r'^(.+?)（', last)
    word = mm.group(1) if mm else last.split(' ')[0]
    how = segs[1].strip() if len(segs) == 3 else None
    return morphs, how, word


def load_v120():
    """v1.2.0 data.json reference (tools/data-v1.2.0.json)."""
    ref = APP / 'tools' / 'data-v1.2.0.json'
    if not ref.exists():
        check(False, 'v1.2.0 reference tools/data-v1.2.0.json missing')
        return None
    return json.loads(ref.read_text(encoding='utf-8'))


def load_corpus():
    """Recompute the CEFR-J (lowest level) + NGSL joins from the CSVs.
    Returns (levels, ranks) keyed by lower-cased headword."""
    order = {'A1': 1, 'A2': 2, 'B1': 3, 'B2': 4, 'C1': 5, 'C2': 6}
    levels = {}
    with open(APP / 'tools' / 'cefr-j-wordlist-v1.5.csv',
              newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            hw = row['headword'].strip().lower()
            lvl = row['CEFR'].strip()
            if hw not in levels or order[lvl] < order[levels[hw]]:
                levels[hw] = lvl
    ranks = {}
    with open(APP / 'tools' / 'ngsl-rank.csv',
              newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            ranks[row['word'].strip().lower()] = int(row['ngsl_rank'])
    return levels, ranks


def strip_corpus(prefix):
    """Deep copy of a prefix with the v1.3.0 corpus fields removed."""
    import copy
    p = copy.deepcopy(prefix)
    for w in p['words']:
        for k in ('level', 'freqRank', 'freqBand'):
            w.pop(k, None)
    return p


def load_v110():
    """v1.1.0 data.json reference (tools/data-v1.1.0.json)."""
    ref = APP / 'tools' / 'data-v1.1.0.json'
    if not ref.exists():
        check(False, 'v1.1.0 reference tools/data-v1.1.0.json missing')
        return None
    return json.loads(ref.read_text(encoding='utf-8'))


def picto_ok(name):
    p = APP / 'assets' / 'pictos' / f'{name}.png'
    return p.exists() and p.stat().st_size > 0


def word_in_example(word, en):
    if word.lower() in en.lower():
        return True
    return any(alt.lower() in en.lower()
               for alt in WORD_FORM_EXCEPTIONS.get(word, []))


def structural_checks(p, expected_count, expected_video, tag):
    """Counts / video-first / dups / examples / pictos for one prefix."""
    pid = p['id']
    check(len(p['words']) == expected_count,
          f'{tag} {pid}: {len(p["words"])} words (expected {expected_count})')
    video_words = [w for w in p['words'] if w.get('video') is True]
    check(len(video_words) == expected_video,
          f'{tag} {pid}: exactly {expected_video} video words (got {len(video_words)})')
    check(p['words'][:len(video_words)] == video_words,
          f'{tag} {pid}: video words are the first {len(video_words)}')
    check(all('video' not in w for w in p['words'][len(video_words):]),
          f'{tag} {pid}: added words carry no video flag')
    ws = [w['word'] for w in p['words']]
    ms = [w['meaning'] for w in p['words']]
    check(len(set(ws)) == len(ws), f'{tag} {pid}: no duplicate words')
    check(len(set(ms)) == len(ms), f'{tag} {pid}: no duplicate meanings')
    for w in p['words']:
        check(set(w) <= {'word', 'meaning', 'parts', 'how', 'picto',
                         'video', 'examples', 'note',
                         'level', 'freqRank', 'freqBand'},
              f'{tag} {pid}/{w["word"]}: word keys as designed (got {sorted(w)})')
        check(len(w.get('examples', [])) >= 1,
              f'{tag} {pid}/{w["word"]}: >= 1 example (got {len(w.get("examples", []))})')
        for e in w.get('examples', []):
            check(set(e) == {'en', 'ja'} and e['en'] and e['ja'],
                  f'{tag} {pid}/{w["word"]}: example has en+ja')
            check(word_in_example(w['word'], e['en']),
                  f'{tag} {pid}/{w["word"]}: example contains the word')
        check(picto_ok(w['picto']),
              f'{tag} {pid}/{w["word"]}: picto {w["picto"]}.png exists')
    return len(p['words']), len(video_words)


def main():
    prefixes = DATA['prefixes']
    suffixes = DATA.get('suffixes', [])
    by_id = {p['id']: p for p in prefixes}
    by_id.update({p['id']: p for p in suffixes})
    check(len(prefixes) == 88, f'prefix count == 88 (got {len(prefixes)})')
    check(len(suffixes) == 22, f'suffix count == 22 (got {len(suffixes)})')
    check(len(set(by_id)) == len(prefixes) + len(suffixes),
          'pack ids unique across prefixes + suffixes')
    check(DATA.get('meta', {}).get('version') == '1.10.0',
          f"meta.version == 1.10.0 (got {DATA.get('meta', {}).get('version')!r})")
    check(not any('stars' in p for p in prefixes + suffixes),
          'no pack carries a stars field (v1.6.0 star removal)')
    check(DATA.get('meta', {}).get('gradeLabel') == '英検3級・準2級・準2級プラス・2級・準1級',
          f"meta.gradeLabel == 英検3級・準2級・準2級プラス・2級・準1級 (got {DATA.get('meta', {}).get('gradeLabel')!r})")

    # --- next chains ---
    def walk(start):
        chain, cur, seen = [], start, set()
        while cur is not None:
            if cur in seen:
                failures.append(f'next chain loops at {cur}')
                break
            seen.add(cur)
            chain.append(cur)
            cur = by_id[cur]['next']
        return chain
    check(walk('inter') == ['inter', 'down', 'a', 'under', 'pro', 'cent', 'up'],
          '3級 next chain == inter→down→a→under→pro→cent→up')
    check(walk('pre2-co') == PRE2_CHAIN, 'pre2 next chain == co→…→uni')
    check(walk('pre2plus-ab') == PRE2PLUS_CHAIN, 'pre2plus next chain == ab→…→photo')
    check(walk('grade2-in') == GRADE2_CHAIN, 'grade2 next chain == in→…→quadri')
    check(walk('pre1-ambi') == PRE1_CHAIN, 'pre1 next chain == ambi→…→bio')
    check(walk('suf-ful') == SUF_CHAIN,
          'suffix next chain == ful→less→er-or→ly→y→ish→en→ness→ment→ous→ive→ity→al→ic→ate→ify→ize→ance→ant→ery→hood→ship')
    check(by_id['up']['next'] is None, '3級 chain end: up.next is null')
    check(by_id['pre2-uni']['next'] is None, 'pre2 chain end: uni.next is null')
    check(by_id['pre2plus-photo']['next'] is None, 'pre2plus chain end: photo.next is null')
    check(by_id['grade2-quadri']['next'] is None, 'grade2 chain end: quadri.next is null')
    check(by_id['pre1-bio']['next'] is None, 'pre1 chain end: bio.next is null')
    check(by_id['suf-ous']['next'] == 'suf-ive', 'suffix chain continues: ous.next == suf-ive')
    check(by_id['suf-ship']['next'] is None, 'suffix chain end: ship.next is null')

    # --- 3級: byte-identical to v1.1.0 + structure + Method A/B ---
    print('== 3級 (v1.1.0) ==')
    old = load_v110()
    old_by_id = {}
    if old is not None:
        old_by_id = {p['id']: p for p in old['prefixes']}
        check(old.get('meta', {}).get('version') == '1.1.0',
              'reference HEAD data.json is v1.1.0')
        for pid, op in old_by_id.items():
            if pid == 'cent':
                continue  # v1.9.0 added 5 words to cent
            check(strip_corpus(by_id.get(pid)) == op,
                  f'{pid}: prefix byte-identical to v1.1.0 (ignoring v1.3.0 corpus fields)')
    total_words = 0
    total_video = 0
    for pid in EXPECTED_COUNTS:
        p = by_id[pid]
        check('examples' not in p, f'{pid}: prefix.examples removed')
        check(p.get('picto') == f'prefix-{pid}',
              f'{pid}: picto == prefix-{pid} (got {p.get("picto")!r})')
        check(picto_ok(p.get('picto', '')),
              f'{pid}: prefix thumbnail prefix-{pid}.png exists')
        n, v = structural_checks(p, EXPECTED_COUNTS[pid], 3, '3級')
        total_words += n
        total_video += v
    check(total_words == 153, f'3級 total words == 153 (got {total_words})')
    check(total_video == 21, f'3級 total video words == 21 (got {total_video})')

    # --- Method A/B for the 21 3級 video words (v3 scripts + ASR) ---
    for pid in EXPECTED_COUNTS:
        p = by_id[pid]
        print(f'== 3級 {pid} ({p["label"]}) — video words ==')
        script = (V3 / f'bonus-short-scbt-grade3-{SCRIPT[pid]}-script-v3.md').read_text(encoding='utf-8')
        video = p['words'][:3]
        video_examples = [(w, e) for w in video for e in w['examples']]

        m = re.search(r'\| S1 \| ([^|]+) \|', script)
        check(m is not None and m.group(1).strip() == p['statement'],
              f'statement verbatim: {p["statement"]!r}')

        decomp_lines = [ln for ln in script.splitlines() if '分解図' in ln and '「' in ln]
        check(len(decomp_lines) == 3, f'3 decomposition lines (got {len(decomp_lines)})')
        for w, ln in zip(video, decomp_lines):
            parsed = parse_decomp(ln)
            if parsed is None:
                check(False, f'{w["word"]}: decomposition line unparsable: {ln.strip()[:80]}')
                continue
            parts, how, word, meaning = parsed
            norm_parts = [{'t': x['t'].rstrip('-'), 'g': x['g']} for x in parts]
            norm_wparts = [{'t': x['t'].rstrip('-'), 'g': x['g']} for x in w['parts']]
            check(norm_parts == norm_wparts, f'{w["word"]}: parts == {w["parts"]}')
            how_core = w['how'].split('→')[0].strip('「」 ') if w['how'] else None
            check(how == how_core, f'{w["word"]}: how == {how_core!r} (script: {how!r})')
            check(word == w['word'], f'{w["word"]}: word matches')
            check(meaning == w['meaning'], f'{w["word"]}: meaning == {w["meaning"]!r}')

        ex_lines = [ln for ln in script.splitlines() if '例文カード' in ln]
        check(len(ex_lines) == 2, f'2 example cards (got {len(ex_lines)})')
        check(len(video_examples) == 3,
              f'3 video-word examples, one per video word (got {len(video_examples)})')
        card_ens = set()
        for ln in ex_lines:
            mm = re.search(r'例文カード「(.+?)」／「(.+?)」', ln)
            if mm is None:
                check(False, f'example unparsable: {ln.strip()[:80]}')
                continue
            en = mm.group(1).replace(' / ', ' ').replace(' /', '').strip()
            ja = mm.group(2).strip()
            hit = [e for _, e in video_examples if e['en'] == en and e['ja'] == ja]
            check(len(hit) == 1, f'example card verbatim in data: {en!r}')
            card_ens.add(en)

        sec = script.split('## 次動画', 1)[1] if '## 次動画' in script else ''
        nxt = p['next']
        if nxt is None:
            notes.append('up: 次動画 section mentions no next prefix (chain end)')
        else:
            check(by_id[nxt]['label'] in sec,
                  f'next {nxt} ({by_id[nxt]["label"]}) named in 次動画 section')

        asr_path = WORK / f'grade3_prefix_v3_{SCRIPT[pid]}_qa_asr.json'
        if not asr_path.exists():
            notes.append(f'{pid}: no ASR file, method B skipped')
            continue
        asr = json.loads(asr_path.read_text(encoding='utf-8'))
        display = ' '.join(item.get('display', '') for item in asr)
        display_n = display.replace(' / ', ' ')
        check(p['statement'] in display, f'[ASR] statement in display text')
        for w in video:
            check(w['word'] in display, f'[ASR] word {w["word"]} in display text')
            how_core = None
            if w['how']:
                how_core = w['how'].split('→')[0].strip('「」 ')
            check(w['meaning'] in display or (how_core and how_core in display),
                  f'[ASR] meaning {w["meaning"]} (or how {how_core!r}) in display text')
        for _, e in video_examples:
            if e['en'] in card_ens:
                check(e['en'] in display_n,
                      f'[ASR] example {e["en"]!r} in display text')

    # --- 準2級 structure ---
    print('== 準2級 structure ==')
    total_pre2 = 0
    total_pre2_video = 0
    for pid in PRE2_CHAIN:
        p = by_id[pid]
        check(p.get('picto') == f'prefix-{pid}',
              f'{pid}: picto == prefix-{pid} (got {p.get("picto")!r})')
        check(picto_ok(p.get('picto', '')),
              f'{pid}: prefix thumbnail prefix-{pid}.png exists')
        check('examples' not in p, f'{pid}: prefix.examples removed')
        n, v = structural_checks(p, EXPECTED_COUNTS_PRE2[pid],
                                 VIDEO_COUNTS_PRE2[pid], 'pre2')
        total_pre2 += n
        total_pre2_video += v
    check(total_pre2 == 420, f'pre2 total words == 420 (got {total_pre2})')
    check(total_pre2_video == 57,
          f'pre2 total video words == 57 (got {total_pre2_video})')
    check(total_words + total_pre2 == 573,
          f'grand total words == 573 (got {total_words + total_pre2})')
    check(total_video + total_pre2_video == 78,
          f'grand total video words == 78 (got {total_video + total_pre2_video})')

    # --- 準2級プラス structure (new in v1.7.0) ---
    print('== 準2級プラス structure ==')
    total_pre2plus = 0
    total_pre2plus_video = 0
    for pid in PRE2PLUS_CHAIN:
        p = by_id[pid]
        check(p.get('kind') == 'prefix',
              f'{pid}: kind == prefix (got {p.get("kind")!r})')
        check('stars' not in p,
              f'{pid}: no stars field (v1.6.0 star removal)')
        check(p.get('picto') == f'prefix-{pid}',
              f'{pid}: picto == prefix-{pid} (got {p.get("picto")!r})')
        check(picto_ok(p.get('picto', '')),
              f'{pid}: prefix thumbnail prefix-{pid}.png exists')
        check('examples' not in p, f'{pid}: prefix.examples removed')
        n, v = structural_checks(p, EXPECTED_COUNTS_PRE2PLUS[pid],
                                 VIDEO_COUNTS_PRE2PLUS[pid], 'pre2plus')
        total_pre2plus += n
        total_pre2plus_video += v
    check(total_pre2plus == 325, f'pre2plus total words == 325 (got {total_pre2plus})')
    check(total_pre2plus_video == 55,
          f'pre2plus total video words == 55 (got {total_pre2plus_video})')

    # --- 2級 structure (new in v1.8.0) ---
    print('== 2級 structure ==')
    total_grade2 = 0
    total_grade2_video = 0
    for pid in GRADE2_CHAIN:
        p = by_id[pid]
        check(p.get('kind') == 'prefix',
              f'{pid}: kind == prefix (got {p.get("kind")!r})')
        check('stars' not in p,
              f'{pid}: no stars field (v1.6.0 star removal)')
        check(p.get('picto') == f'prefix-{pid}',
              f'{pid}: picto == prefix-{pid} (got {p.get("picto")!r})')
        check(picto_ok(p.get('picto', '')),
              f'{pid}: prefix thumbnail prefix-{pid}.png exists')
        check('examples' not in p, f'{pid}: prefix.examples removed')
        n, v = structural_checks(p, EXPECTED_COUNTS_GRADE2[pid],
                                 VIDEO_COUNTS_GRADE2[pid], 'grade2')
        total_grade2 += n
        total_grade2_video += v
    check(total_grade2 == 252, f'grade2 total words == 252 (got {total_grade2})')
    check(total_grade2_video == 48,
          f'grade2 total video words == 48 (got {total_grade2_video})')

    # --- 準1級 structure (new in v1.10.0) ---
    print('== 準1級 structure ==')
    total_pre1 = 0
    total_pre1_video = 0
    for pid in PRE1_CHAIN:
        p = by_id[pid]
        check(p.get('kind') == 'prefix',
              f'{pid}: kind == prefix (got {p.get("kind")!r})')
        check('stars' not in p,
              f'{pid}: no stars field (v1.6.0 star removal)')
        check(p.get('picto') == f'prefix-{pid}',
              f'{pid}: picto == prefix-{pid} (got {p.get("picto")!r})')
        check(picto_ok(p.get('picto', '')),
              f'{pid}: prefix thumbnail prefix-{pid}.png exists')
        check('examples' not in p, f'{pid}: prefix.examples removed')
        n, v = structural_checks(p, EXPECTED_COUNTS_PRE1[pid],
                                 VIDEO_COUNTS_PRE1[pid], 'pre1')
        total_pre1 += n
        total_pre1_video += v
    check(total_pre1 == 386, f'pre1 total words == 386 (got {total_pre1})')
    check(total_pre1_video == 69,
          f'pre1 total video words == 69 (got {total_pre1_video})')

    # --- 3級 suffix structure (new in v1.4.0) + 準2級 suffixes (v1.5.0) ---
    print('== suffix structure ==')
    total_suf = 0
    total_suf_video = 0
    for pid in SUF_CHAIN:
        p = by_id[pid]
        check(p.get('kind') == 'suffix',
              f'{pid}: kind == suffix (got {p.get("kind")!r})')
        check('stars' not in p,
              f'{pid}: no stars field (v1.6.0 star removal)')
        check(p.get('picto') == f'prefix-{pid}',
              f'{pid}: picto == prefix-{pid} (got {p.get("picto")!r})')
        check(picto_ok(p.get('picto', '')),
              f'{pid}: suffix thumbnail prefix-{pid}.png exists')
        check('examples' not in p, f'{pid}: prefix.examples removed')
        n, v = structural_checks(p, EXPECTED_COUNTS_SUF[pid],
                                 VIDEO_COUNTS_SUF[pid], 'suf')
        total_suf += n
        total_suf_video += v
    check(total_suf == 492, f'suffix total words == 492 (got {total_suf})')
    check(total_suf_video == 65,
          f'suffix total video words == 65 (got {total_suf_video})')
    check(total_words + total_pre2 + total_pre2plus + total_grade2 + total_pre1 + total_suf == 2028,
          f'grand total words == 2028 (got {total_words + total_pre2 + total_pre2plus + total_grade2 + total_pre1 + total_suf})')
    check(total_video + total_pre2_video + total_pre2plus_video + total_grade2_video + total_pre1_video + total_suf_video == 315,
          f'grand total video words == 315 '
          f'(got {total_video + total_pre2_video + total_pre2plus_video + total_grade2_video + total_pre1_video + total_suf_video})')

    # --- v1.3.0 corpus fields: types, CSV join, coverage, byte-identity ---
    print('== v1.3.0 corpus (CEFR-J + NGSL) ==')
    note = DATA.get('meta', {}).get('corpusNote', '')
    check('raw.githubusercontent.com/openlanguageprofiles/olp-en-cefrj' in note,
          'meta.corpusNote cites the CEFR-J source URL')
    check('www.wordecks.app/ngsl/wordecks-ngsl-levels.csv' in note,
          'meta.corpusNote cites the NGSL source URL')
    check('最も低いもの' in note and 'リスト外は「低」を作らず空欄' in note,
          'meta.corpusNote records the lowest-level + no-invented-low rules')
    levels, ranks = load_corpus()
    check(len(levels) == 6863, f'CEFR-J lowest-level headwords == 6863 (got {len(levels)})')
    check(len(ranks) == 2809, f'NGSL words == 2809 (got {len(ranks)})')
    all_words = [w for p in prefixes + suffixes for w in p['words']]
    n_cefr = n_ngsl = n_both = n_neither = 0
    n_v_cefr = n_v_ngsl = n_v_both = n_v_neither = 0
    for w in all_words:
        key = w['word'].lower()
        exp_level = levels.get(key)
        exp_rank = ranks.get(key)
        exp_band = '高' if exp_rank is not None and exp_rank <= 1000 else (
            '中' if exp_rank is not None else None)
        check(set(w) >= {'level', 'freqRank', 'freqBand'},
              f"{w['word']}: has level/freqRank/freqBand")
        check(w['level'] == exp_level,
              f"{w['word']}: level == {exp_level!r} (got {w['level']!r})")
        check(w['freqRank'] == exp_rank,
              f"{w['word']}: freqRank == {exp_rank!r} (got {w['freqRank']!r})")
        check(w['freqBand'] == exp_band,
              f"{w['word']}: freqBand == {exp_band!r} (got {w['freqBand']!r})")
        check(w['level'] is None or w['level'] in {'A1', 'A2', 'B1', 'B2', 'C1', 'C2'},
              f"{w['word']}: level value valid")
        check(w['freqRank'] is None or (isinstance(w['freqRank'], int)
                                        and 1 <= w['freqRank'] <= 2809),
              f"{w['word']}: freqRank range valid")
        check(w['freqBand'] in (None, '高', '中'),
              f"{w['word']}: freqBand value valid")
        has_c, has_n = exp_level is not None, exp_rank is not None
        n_cefr += has_c; n_ngsl += has_n
        n_both += has_c and has_n; n_neither += not has_c and not has_n
        if w.get('video'):
            n_v_cefr += has_c; n_v_ngsl += has_n
            n_v_both += has_c and has_n; n_v_neither += not has_c and not has_n
    check((n_cefr, n_ngsl, n_both, n_neither) == (658, 348, 330, 1352),
          f'coverage all == CEFR 658 / NGSL 348 / both 330 / neither 1352 '
          f'(got {n_cefr} / {n_ngsl} / {n_both} / {n_neither})')
    check((n_v_cefr, n_v_ngsl, n_v_both, n_v_neither) == (172, 106, 98, 135),
          f'coverage video == CEFR 172 / NGSL 106 / both 98 / neither 135 '
          f'(got {n_v_cefr} / {n_v_ngsl} / {n_v_both} / {n_v_neither})')
    check(f'CEFR {n_cefr}語' in note and f'NGSL {n_ngsl}語' in note
          and f'両方 {n_both}語' in note and f'どちらもなし {n_neither}語' in note,
          'meta.corpusNote records the measured coverage numbers')
    # every other field byte-identical to v1.2.0
    old120 = load_v120()
    if old120 is not None:
        old120_meta = dict(old120.get('meta', {}))
        check(old120_meta.get('version') == '1.2.0',
              'reference data.json is v1.2.0')
        old120_by_id = {p['id']: p for p in old120['prefixes']}
        for pid, op in old120_by_id.items():
            if pid in ('cent', 'pre2-with'):
                continue  # v1.9.0 added words to cent / pre2-with
            check(strip_corpus(by_id.get(pid)) == op,
                  f'{pid}: byte-identical to v1.2.0 (ignoring corpus fields)')
    # v1.10.0: every pack except the 23 new pre1 packs is
    # byte-identical to v1.9.0 (exact, including corpus fields). This
    # proves the v1.10.0 expansion touched nothing already built.
    # (v1.9.0's own v1.8.0 identity section is superseded by this one:
    # the v1.9.0 packs it covered are all still identical to v1.9.0.)
    ref190 = APP / 'tools' / 'data-v1.9.0.json'
    if not ref190.exists():
        check(False, 'v1.9.0 reference tools/data-v1.9.0.json missing')
    else:
        old190 = json.loads(ref190.read_text(encoding='utf-8'))
        check(old190.get('meta', {}).get('version') == '1.9.0',
              'reference data.json is v1.9.0')
        old190_by_id = {p['id']: p for p in
                        old190['prefixes'] + old190['suffixes']}
        for pid, op in old190_by_id.items():
            check(by_id.get(pid) == op,
                  f'{pid}: identical to v1.9.0')
    # meta: version 1.10.0; source/verifyNote/corpusNote are the new
    # v1.10.0 texts (corpusNote coverage numbers checked above).
    check(DATA.get('meta', {}).get('version') == '1.10.0',
          'meta.version == 1.10.0')
    check('星システムを全面廃止' in DATA.get('meta', {}).get('verifyNote', ''),
          'meta.verifyNote records the star removal')
    check('準2級接尾辞拡張' in DATA.get('meta', {}).get('source', ''),
          'meta.source mentions the 準2級 suffix expansion')
    check('準2級接尾辞' in DATA.get('meta', {}).get('verifyNote', ''),
          'meta.verifyNote mentions the 準2級 suffix decisions')
    check('準2級プラス接頭辞拡張' in DATA.get('meta', {}).get('source', ''),
          'meta.source mentions the 準2級プラス prefix expansion')
    check('準2級プラス接頭辞' in DATA.get('meta', {}).get('verifyNote', ''),
          'meta.verifyNote mentions the 準2級プラス prefix decisions')
    check('2級接頭辞拡張' in DATA.get('meta', {}).get('source', ''),
          'meta.source mentions the 2級 prefix expansion')
    check('2級接頭辞' in DATA.get('meta', {}).get('verifyNote', ''),
          'meta.verifyNote mentions the 2級 prefix decisions')
    check('長編用単語追加' in DATA.get('meta', {}).get('source', ''),
          'meta.source mentions the v1.9.0 long-video word top-up')
    check('準1級接頭辞拡張' in DATA.get('meta', {}).get('source', ''),
          'meta.source mentions the 準1級 prefix expansion')
    check('準1級接頭辞' in DATA.get('meta', {}).get('verifyNote', ''),
          'meta.verifyNote mentions the 準1級 prefix decisions')

    # poster/train replacements (run2/run3 video words)
    check([w['word'] for w in by_id['pre2-post']['words'][:3]]
          == ['postpone', 'postgame', 'postwar'],
          'pre2-post video == postpone/postgame/postwar (poster replaced)')
    check([w['word'] for w in by_id['pre2-trans']['words'][:3]]
          == ['transfer', 'translate', 'transport'],
          'pre2-trans video == transfer/translate/transport (train replaced)')

    # --- Method A'/B for the run1 video words ---
    for pid, slug in RUN1.items():
        p = by_id[pid]
        print(f'== run1 {pid} ({p["label"]}) — video words ==')
        script = (V3_PRE2 / f'bonus-short-scbt-grade-pre2-{slug}-script-v2.md').read_text(encoding='utf-8')
        video = [w for w in p['words'] if w.get('video') is True]
        video_examples = [(w, e) for w in video for e in w['examples']]

        # A1: S1 statement verbatim
        m = re.search(r'\| S1 \| ([^|]+) \|', script)
        check(m is not None and m.group(1).strip() == p['statement'],
              f'statement verbatim: {p["statement"]!r}')

        # A2': decomposition morpheme texts + final word; how is a
        # substring of data how's first segment (or data how is None).
        decomp_lines = [ln for ln in script.splitlines() if '分解図' in ln and '「' in ln]
        check(len(decomp_lines) == len(video),
              f'{len(video)} decomposition lines (got {len(decomp_lines)})')
        for w, ln in zip(video, decomp_lines):
            parsed = parse_decomp_pre2(ln)
            if parsed is None:
                check(False, f'{w["word"]}: decomposition line unparsable: {ln.strip()[:80]}')
                continue
            morphs, how, word = parsed
            # script typo: mis/mistake writes 'taka' for 'take' — the
            # build corrected it; accept either spelling here.
            data_morphs = [x['t'].rstrip('-') for x in w['parts']]
            script_morphs = [x.rstrip('-') for x in morphs]
            if w['word'] == 'mistake':
                script_morphs = ['take' if x == 'taka' else x for x in script_morphs]
            check(script_morphs == data_morphs,
                  f'{w["word"]}: morphemes {script_morphs} == {data_morphs}')
            check(word == w['word'], f'{w["word"]}: word matches')
            if how is None or w['how'] is None:
                check(w['how'] is None or how is None,
                      f'{w["word"]}: how None on one side (script: {how!r}, data: {w["how"]!r})')
            elif w['word'] in KNOWN_HOW_DIVERGENCES:
                check(how == KNOWN_HOW_DIVERGENCES[w['word']],
                      f'{w["word"]}: script how is the documented divergence {how!r}')
                notes.append(f'{w["word"]}: data how {w["how"]!r} differs from '
                             f'script how {how!r} (documented divergence)')
            else:
                how_core = w['how'].split('→')[0].strip('「」 ')
                check(how in how_core or how_core in how,
                      f'{w["word"]}: how {how!r} ~ {how_core!r}')

        # A3: S5/S6 example cards (English) appear among video examples
        ex_lines = [ln for ln in script.splitlines() if '例文カード' in ln]
        check(len(ex_lines) == 2, f'2 example cards (got {len(ex_lines)})')
        for ln in ex_lines:
            mm = re.search(r'例文カード「(.+?)」', ln)
            if mm is None:
                check(False, f'example unparsable: {ln.strip()[:80]}')
                continue
            en = mm.group(1).replace(' / ', ' ').strip()
            hit = [e for _, e in video_examples if e['en'] == en]
            check(len(hit) == 1, f'example card English in data: {en!r}')

        # A4: next chain vs 次動画 section
        sec = script.split('## 次動画', 1)[1] if '## 次動画' in script else ''
        nxt = p['next']
        if nxt is None:
            notes.append(f'{pid}: no next prefix (chain end)')
        elif pid in KNOWN_STALE_NEXT:
            check(KNOWN_STALE_NEXT[pid] in sec,
                  f'{pid}: 次動画 section is the documented stale text {KNOWN_STALE_NEXT[pid]!r}')
            notes.append(f'{pid}: script 次動画 names {KNOWN_STALE_NEXT[pid]!r} '
                         f'(older video order); data chain next is {nxt}')
        else:
            check(by_id[nxt]['label'] in sec,
                  f'next {nxt} ({by_id[nxt]["label"]}) named in 次動画 section')

        # Method B: union of v3 + v1 + compilation-tail ASR display texts
        display_parts = []
        for fname in (f'grade_pre2_prefix_v3_{slug}_qa_asr.json',
                      f'v2a_pre2_{slug}_qa_asr.json',
                      f'grade_pre2_prefix_comp_v2_tail_{slug}_qa_asr.json'):
            fp = WORK / fname
            if not fp.exists():
                notes.append(f'{pid}: no ASR file {fname}')
                continue
            asr = json.loads(fp.read_text(encoding='utf-8'))
            display_parts.append(' '.join(item.get('display', '') for item in asr))
        display = ' '.join(display_parts).replace(' / ', ' ')
        check(p['statement'] in display, f'[ASR] statement in display text')
        for w in video:
            check(w['word'] in display, f'[ASR] word {w["word"]} in display text')
            how_core = None
            if w['how']:
                how_core = w['how'].split('→')[0].strip('「」 ')
            check(w['meaning'] in display or (how_core and how_core in display),
                  f'[ASR] meaning {w["meaning"]} (or how {how_core!r}) in display text')
        for w, e in video_examples:
            check(e['en'] in display,
                  f'[ASR] example {e["en"]!r} in display text')

    # --- run2/run3 video words: dictionary-only (no scripts/ASR yet) ---
    print('== run2/run3 video words (dictionary-only) ==')
    notes.append('run2/run3 video words verified against dictionaries only '
                 '(no scripts/ASR exist yet); Eiken-grade re-check is owed '
                 'at future video production.')
    for pid in PRE2_CHAIN:
        if pid in RUN1:
            continue
        p = by_id[pid]
        video = [w for w in p['words'] if w.get('video') is True]
        check(len(video) == VIDEO_COUNTS_PRE2[pid],
              f'{pid}: {len(video)} video words flagged')
        check(all(w.get('picto') and picto_ok(w['picto']) for w in video),
              f'{pid}: video pictograms exist')

    # --- v1.4.0 run1A suffix video words: Method A'' (v3a scripts) ---
    print('== run1A suffix video words (Method A\'\') ==')
    notes.append('run1A suffix video example sentences are app-written '
                 'standard examples (the v3a suffix videos contain no '
                 'example cards); structural check only for examples.')
    v3a_dir = Path.home() / 'workspace/goals/youtube/gemini-roadmaps/grade3/v3a-suffix-5'
    for pid, slug in V3A_SUF.items():
        p = by_id[pid]
        script = (v3a_dir / f'bonus-short-scbt-grade3-{slug}-script-v2.md').read_text(encoding='utf-8')
        video = [w for w in p['words'] if w.get('video') is True]
        check([w['word'] for w in video] == RUN1A_SUF_VIDEO[pid],
              f'{pid}: video words == {RUN1A_SUF_VIDEO[pid]}')
        for w in video:
            # S3/S4/S5 introduction lines name the word + meaning.
            check(w['word'] in script and w['meaning'] in script,
                  f'{pid}/{w["word"]}: word + meaning in the v3a script')
            # Diagram notes name each decomposition base text.
            for pt in w['parts']:
                base = pt['t'].rstrip('-')
                check(base in script,
                      f'{pid}/{w["word"]}: part base {base!r} in the v3a script')

    # --- v1.4.0 run1B suffix video words: dictionary-only + ish check ---
    print('== run1B suffix video words (dictionary-only) ==')
    notes.append('run1B suffix video words verified against dictionaries '
                 'only (no scripts/ASR exist yet); Eiken-grade re-check is '
                 'owed at future video production.')
    check([w['word'] for w in by_id['suf-ish']['words'][:3]]
          == ['childish', 'foolish', 'selfish'],
          'suf-ish video == childish/foolish/selfish (English/Spanish replaced)')
    for pid in SUF_CHAIN:
        if pid in V3A_SUF:
            continue
        p = by_id[pid]
        video = [w for w in p['words'] if w.get('video') is True]
        check(len(video) == VIDEO_COUNTS_SUF[pid],
              f'{pid}: {len(video)} video words flagged')
        check(all(w.get('picto') and picto_ok(w['picto']) for w in video),
              f'{pid}: video pictograms exist')

    # --- v1.5.0 準2級 suffix video words: dictionary-only + replacements ---
    print('== 準2級 suffix video words (dictionary-only) ==')
    notes.append('準2級 suffix video words verified against dictionaries '
                 'only (no scripts/ASR exist yet); Eiken-grade re-check is '
                 'owed at future video production.')
    check([w['word'] for w in by_id['suf-ity']['words'][:3]]
          == ['electricity', 'ability', 'activity'],
          'suf-ity video == electricity/ability/activity (city replaced)')
    check([w['word'] for w in by_id['suf-ery']['words'][:3]]
          == ['bakery', 'gallery', 'pottery'],
          'suf-ery video == bakery/gallery/pottery (library/factory replaced)')
    check([w['word'] for w in by_id['suf-ance']['words'][:3]]
          == ['chance', 'importance', 'difference'],
          'suf-ance video == chance/importance/difference (distance moved to added)')
    for pid, words in RUN2_SUF_VIDEO.items():
        p = by_id[pid]
        video = [w for w in p['words'] if w.get('video') is True]
        check([w['word'] for w in video] == words,
              f'{pid}: video words == {words}')
        check(len(video) == 3, f'{pid}: 3 video words flagged')
        check(all(w.get('picto') and picto_ok(w['picto']) for w in video),
              f'{pid}: video pictograms exist')

    # --- v1.7.0 準2級プラス prefix video words: dictionary-only ---
    print('== 準2級プラス prefix video words (dictionary-only) ==')
    notes.append('準2級プラス prefix video words verified against dictionaries '
                 'only (no scripts/ASR exist yet for the Gemini-selected ones; '
                 'the ab/ad/bene/contra/photo video words come from the v3 '
                 'scripts); Eiken-grade re-check is owed at future video '
                 'production.')
    check([w['word'] for w in by_id['pre2plus-ab']['words'][:3]]
          == ['abnormal', 'absorb', 'abstract'],
          'pre2plus-ab video == abnormal/absorb/abstract (v3 script, fixed)')
    check([w['word'] for w in by_id['pre2plus-photo']['words'][:2]]
          == ['photography', 'photocopy'],
          'pre2plus-photo video == photography/photocopy (v3 script, fixed)')
    for pid, words in RUN_PRE2PLUS_VIDEO.items():
        p = by_id[pid]
        video = [w for w in p['words'] if w.get('video') is True]
        check([w['word'] for w in video] == words,
              f'{pid}: video words == {words}')
        check(len(video) == len(words), f'{pid}: {len(words)} video words flagged')
        check(all(w.get('picto') and picto_ok(w['picto']) for w in video),
              f'{pid}: video pictograms exist')

    # --- v1.8.0 2級 prefix video words: dictionary-only ---
    print('== 2級 prefix video words (dictionary-only) ==')
    notes.append('2級 prefix video words verified against dictionaries '
                 'only (no scripts/ASR exist yet); Eiken-grade re-check is '
                 'owed at future video production.')
    check([w['word'] for w in by_id['grade2-cent']['words'][:1]]
          == ['centenarian'],
          'grade2-cent video == centenarian (promoted from added; '
          'Gemini 3 video words duplicate the grade-3 cent pack)')
    check([w['word'] for w in by_id['grade2-deca']['words'][:3]]
          == ['decade', 'decathlon', 'decagon'],
          'grade2-deca video == decade/decathlon/decagon (decimal is not '
          'in this run)')
    check([w['word'] for w in by_id['grade2-quadri']['words'][:3]]
          == ['quadrilateral', 'quadruped', 'quadruple'],
          'grade2-quadri video == quadrilateral/quadruped/quadruple '
          '(quadrant is not in this run)')
    for pid, words in RUN_GRADE2_VIDEO.items():
        p = by_id[pid]
        video = [w for w in p['words'] if w.get('video') is True]
        check([w['word'] for w in video] == words,
              f'{pid}: video words == {words}')
        check(len(video) == len(words), f'{pid}: {len(words)} video words flagged')
        check(all(w.get('picto') and picto_ok(w['picto']) for w in video),
              f'{pid}: video pictograms exist')

    # --- v1.10.0 準1級 prefix video words: dictionary-only ---
    print('== 準1級 prefix video words (dictionary-only) ==')
    notes.append('準1級 prefix video words verified against dictionaries '
                 'only (no scripts/ASR exist yet for the Gemini-selected ones; '
                 'the ambi/arch/be/cata/di/fore/bio video words come from the '
                 'v3/v4 scripts); Eiken-grade re-check is owed at future video '
                 'production.')
    check([w['word'] for w in by_id['pre1-dys']['words'][:3]]
          == ['dysfunction', 'dyslexia', 'dystopia'],
          'pre1-dys video == dysfunction/dyslexia/dystopia (dyspepsia is added)')
    check([w['word'] for w in by_id['pre1-proto']['words'][:3]]
          == ['prototype', 'protocol', 'protagonist'],
          'pre1-proto video == prototype/protocol/protagonist (proton is added)')
    check([w['word'] for w in by_id['pre1-fore']['words'][:3]]
          == ['foresee', 'foreshadow', 'forecast'],
          'pre1-fore video == foresee/foreshadow/forecast (forecast promoted '
          'from added; script v4, user decision 2026-12-23 21:34)')
    check([w['word'] for w in by_id['pre1-bio']['words'][:3]]
          == ['biodiversity', 'biodegradable', 'biomimicry'],
          'pre1-bio video == biodiversity/biodegradable/biomimicry '
          '(biomimicry added from script v4 FACTS, OED confirmed, grade '
          'conditional)')
    for pid, words in RUN_PRE1_VIDEO.items():
        p = by_id[pid]
        video = [w for w in p['words'] if w.get('video') is True]
        check([w['word'] for w in video] == words,
              f'{pid}: video words == {words}')
        check(len(video) == len(words), f'{pid}: {len(words)} video words flagged')
        check(all(w.get('picto') and picto_ok(w['picto']) for w in video),
              f'{pid}: video pictograms exist')

    print()
    print('NOTES:')
    for n in notes:
        print(f'  - {n}')
    print()
    if failures:
        print(f'RESULT: {len(failures)} FAILURES')
        for f in failures:
            print(f'  - {f}')
        sys.exit(1)
    print('RESULT: ALL CHECKS PASSED')


if __name__ == '__main__':
    main()
