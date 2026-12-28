#!/usr/bin/env python3
"""Verify pictogram-vocab-app data.json.

v1.21.0 (2026-12-28): P3 vocabulary audit — 3,071 non-video words
audited (Gemini, oxethjelly Plus, parent-verified against data.json).
26 words corrected (see audit-20261228-p3/fixes-p3.json): fake-morpheme
cuts fixed (spirituality/spiritless -it- "魂", hyperbolic bolic,
malicious icious, abolish olish, benign gn, sync c "時間", elucidate
-idate, intraspecific -fic, uninfluenced -enced, withdrawal drawal);
undecomposable words set to parts [] with an etymology note
(balance/pantry/livelihood/automate/sync/exile, following the P2
episode precedent); wrong glosses fixed (pharmacy -acy "〜の場所",
fluoride/fluorescent fluor- "流れる", cental al "ポンド"); example-JA
errors fixed (redundancy "欠如" added, thicken "とろみづく",
homophone 同音異義語); meaning mistranslation fixed (psychotic
"精神病質の" → "精神病の"); how inconsistency fixed
(predestinarian). The packs holding those words that are covered by
a byte-identity check are exempt exactly on the corrected fields
(P3_AUDIT_20261228 + p3_adjusted, the same pattern as the P2 audit);
the corrected values themselves are asserted in main(). The Batch 8
packs (flu/luc/psych/spir) have no byte-identity check covering
them, so they need no exemption. meta.version is now 1.21.0; a
tools/data-v1.20.0.json snapshot is kept for future verifiers.

v1.20.0 (2026-12-27): P2 vocabulary audit — 521 video words audited
(Gemini, oxethjelly Plus, parent-verified against data.json). 20 words
corrected (see audit-20261227-p2/fixes-p2.json): the mismatched-quote
defect in 12 how fields (opening 「 vs closing half-width ":
predict/dictate/dictionary/inspect/expect/respect/project/reject/
inject/transport/import/export), how == the literal string "null"
→ JSON null in 4 words (interpret/generous/curious/jealous — the
string rendered as "null" on the word page), episode parts → []
(the note says the decomposition is null, and app.js does w.parts.map
with no null guard), overcome parts → over- + come (over- and ofer-
double-counted the same OE element), homonym note "同音異字語" →
"同音異義語／同綴異義語", hydrogen hydro- gloss "水（水素）" → "水".
The 5 packs holding those words (inter, grade2-epi, pre1-homo, hydro,
suf-ous) are exempt from the v1.12.0 / v1.17.0-p1 byte-identity checks
exactly on the corrected fields (P2_AUDIT_20261227 + p2_adjusted, the
same pattern as the 2026-12-27 multi-origin audit's
AUDIT_20261227_STATEMENT); the corrected values themselves are
asserted in main(). The other 5 affected packs (spect/dict/ject/port/
over, all Batch 8) have no byte-identity check covering them, so they
need no exemption. meta.version is now 1.20.0; a tools/data-v1.20.0.json
snapshot is kept for future verifiers.

v1.18.0 (2026-12-27): 39 new Batch 8 packs (roots series + Batch 1
prefixes + root Shorts: vis/phon/aqua/audi/sci/techn/chron/psych/mort/
cred/spir/tract/viv/scrib/duc/mit/flu/gen/manu/struct/rupt/sens/nov/
vol/liber/migr/equi/lev/vor/luc/pre/un/re/dis/over/spect/dict/ject/
port; 719 words: 117 video + 602 added). Total 191 packs
(139 prefixes + 52 suffixes), 3644 words: 565 video + 3079 added.
The 152 pre-existing packs are byte-identical to
tools/data-v1.17.0-p1.json (v1.17.0 + the P1 audit's 13-word fix).
The 2026-12-27 multi-origin audit (parent-verified, see
audit-20261227-multi-origin/audit-summary-20261227.md) also corrected
the meaning/statement of 6 pre-existing packs (a, pro, cent, pre2-en,
grade2-in, grade2-para); those two fields are exempt from the
v1.1.0 / v1.2.0 / v1.12.0 byte-identity checks and are asserted
against the audited texts instead (AUDIT_20261227_STATEMENT).
New in v1.18.0: the 39 Batch 8 packs appended to the prefixes array
as their own chain (socio.next stays null); per-word corpus fields on
the new words (same CEFR-J + NGSL join as v1.3.0); all video words
are Gemini-selected / script-fixed and dictionary-verified only
(grade re-check owed at video production). 18 video slots were filled
by promotions from added (Batch 6/7 precedent). Five video words
duplicate existing packs by brief instruction and are kept:
transport (pre2-trans), export (pre2-ex), project (pro),
dictionary (pre2plus-ary video), benevolence (pre2plus-bene added).
scrib- video follows the extraction JSON (inscription /
prescription / transcript); the state file's describe / script /
inscription is wrong. Corpus coverage recomputed: CEFR 1104 /
NGSL 547 / both 519 / neither 2512 (video 321 / 188 / 177 / 233).

v1.17.0 (2026-12-26): 15 new 1級 prefix packs (Batch 7:
astro/back/belli/crypto/demo/eco/electro/geo/hydro/ideo/ortho/paleo/
patho/pyro/socio; 309 words: 45 video + 264 added).
Total 152 packs (100 prefixes + 52 suffixes), 2925 words: 448 video +
2477 added. gradeLabel now '英検3級・準2級・準2級プラス・2級・準1級・
1級'. The 137 pre-existing packs are byte-identical to
tools/data-v1.16.0.json. New in v1.17.0: the 15 g1 prefix packs
appended to the prefixes array as their own chain (pre1-bio.next stays
null); per-word corpus fields on the new words (same CEFR-J + NGSL
join as v1.3.0); all video words are Gemini-selected and
dictionary-verified only (grade re-check owed at video production).
Six video words were dropped as data.json duplicates (asteroid /
ecology / hydrology / idealism / pathology / sociology) and replaced
by promotions from added (astronomy / eco-friendly / hydrogen / ideal /
pathologist / sociologist — Batch 6 historian/geology precedent).
paleontology / paleontologist / paleoceanography carry parts pale- +
onto- / oceanography (paleo- would not assemble). Corpus coverage
recomputed: CEFR 851 / NGSL 440 / both 414 / neither 2048
(video 236 / 144 / 134 / 202).

v1.16.0 (2026-12-25): comprehensive packs + per-word grade tags.
Same-affix grade packs merged into ONE pack per affix:
  inter (g3, 23) + pre2-inter (pre2, 22) -> inter (33 words, 6 video)
  pro   (g3, 23) + pre2-pro   (pre2, 22) -> pro   (29 words, 6 video)
  cent  (g3, 20) + grade2-cent (g2, 11) -> cent  (31 words, 4 video)
28 duplicate words removed (inter- 12, pro- 16; cent- had none).
Total 137 packs (85 prefixes + 52 suffixes), 2616 words: 403 video +
2213 added. Every word carries `grades` (g3/pre2/pre2plus/g2/pre1/g1,
one per source pack; multi-grade words carry all of them) and every
video word carries `videoGrades` (the grades whose video introduced it;
`video` stays the OR for the badge). Old pack ids pre2-inter/pre2-pro/
grade2-cent resolve to the merged packs via LEGACY_PACK_IDS in app.js.
`next` relinked: pre2-with -> pre2-micro, pre2-post -> pre2-semi,
grade2-step -> grade2-deca. All other packs are the v1.12.0 packs with
only `grades` (+ `videoGrades` on video words) added; the merge
equivalence check below proves it against tools/data-v1.12.0.json.
Corpus coverage recomputed: CEFR 840 / NGSL 437 / both 411 / neither
1750 (video 232 / 143 / 133 / 161, unchanged).

v1.12.0 (2026-12-25): 30 new Batch 6 suffix packs (6A: age/arian/ary/
dom/ee/eer; 6B: ian/ure/acy/ancy/esque; 6C: ism/ist/ology/ess/th/ile;
6D: some/ory/ese/ward/tion/able; 6E: ette/ics/let/like/ling/oid/wise;
616 words: 88 video + 528 added).
Total 140 packs, 2644 words: 403 video + 2241 added. The 110
pre-existing packs are byte-identical to tools/data-v1.11.0.json
(data.json v1.11.0 is v1.10.0 data with only meta.version bumped).
New in v1.12.0: the 30 suffix packs appended to the suffix chain
after suf-ship (suf-ship.next becomes pre2plus-age; the suffix chain
stays a single chain); per-word corpus fields on the new words (same
CEFR-J + NGSL join as v1.3.0); all video words are Gemini-selected
and dictionary-verified only (grade re-check owed at video
production), except -tion/-able whose video words are fixed by the
Batch 1 script (education/action/decision,
comfortable/acceptable/valuable). -ian video is musician/politician/
historian (librarian dropped: it is the -arian pack's video word;
historian promoted from added). -ology video is geology/ecology/
psychology (biology dropped: it duplicates pre1-bio; geology
promoted from added). Capitalized headwords (nationalities and
-esque proper-noun derivatives) stay capitalized; their picto
filenames keep the capital (microSD.png precedent).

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
EXPECTED_COUNTS = {'inter': 33, 'down': 20, 'a': 22, 'under': 22,
                   'pro': 29, 'cent': 31, 'up': 23}
# --- v1.16.0: duplicate words removed by the merge (see
# tools/batch-merge-v16-decisions.md). The g3-block comparisons below
# exclude them: their merged entries may carry the other pack's fields.
INTER_DUPS = {'interact', 'interchange', 'interconnect',
              'intercontinental', 'interface', 'interlock', 'intermission',
              'interrupt', 'intersection', 'interstate', 'intertwine',
              'interval'}
PRO_DUPS = {'proceed', 'process', 'proclaim', 'profile', 'progress',
            'prohibit', 'prolong', 'promise', 'promote', 'propel',
            'propose', 'prospect', 'protect', 'protest', 'protrude',
            'provide'}
MERGED_DUPS = {'inter': INTER_DUPS, 'pro': PRO_DUPS}
MERGED_VIDEO = {
    'inter': {'g3': ['international', 'internet', 'interview'],
              'pre2': ['interact', 'interrupt', 'interpret']},
    'pro': {'g3': ['program', 'project', 'produce'],
            'pre2': ['progress', 'promote', 'protect']},
    'cent': {'g3': ['century', 'centimeter', 'percent'],
             'g2': ['centenarian']},
}
EXPECTED_COUNTS_PRE2 = {
    'pre2-co': 23, 'pre2-de': 23, 'pre2-en': 22, 'pre2-ex': 23,
    'pre2-extra': 12, 'pre2-mis': 23, 'pre2-with': 12,
    'pre2-micro': 22, 'pre2-mono': 22,
    'pre2-multi': 22, 'pre2-non': 23, 'pre2-post': 19,
    'pre2-semi': 22, 'pre2-sub': 23, 'pre2-tele': 21, 'pre2-trans': 22,
    'pre2-tri': 19, 'pre2-uni': 23,
}
VIDEO_COUNTS_PRE2 = {k: (2 if k in ('pre2-en', 'pre2-extra', 'pre2-with') else 3)
                     for k in EXPECTED_COUNTS_PRE2}
PRE2_CHAIN = ['pre2-co', 'pre2-de', 'pre2-en', 'pre2-ex', 'pre2-extra',
              'pre2-mis', 'pre2-with', 'pre2-micro',
              'pre2-mono', 'pre2-multi', 'pre2-non', 'pre2-post',
              'pre2-semi', 'pre2-sub', 'pre2-tele',
              'pre2-trans', 'pre2-tri', 'pre2-uni']
# --- v1.16.0: suffix pack grade by id (same rules as app.js packGrade) ---
PRE2_SUFFIX_IDS = {
    'suf-ive', 'suf-ity', 'suf-al', 'suf-ic', 'suf-ate', 'suf-ify',
    'suf-ize', 'suf-ance', 'suf-ant', 'suf-ery', 'suf-hood', 'suf-ship',
}
# --- v1.4.0: 3級 suffixes ---
EXPECTED_COUNTS_SUF = {
    'suf-ful': 22, 'suf-less': 22, 'suf-er-or': 23, 'suf-ly': 23,
    'suf-y': 23, 'suf-ish': 21, 'suf-en': 23, 'suf-ness': 23,
    'suf-ment': 23, 'suf-ous': 22,
    'suf-ive': 23, 'suf-ity': 21, 'suf-al': 23, 'suf-ic': 23,
    'suf-ate': 20, 'suf-ify': 22, 'suf-ize': 22, 'suf-ance': 23,
    'suf-ant': 23, 'suf-ery': 21, 'suf-hood': 23, 'suf-ship': 23,
    # --- v1.12.0: Batch 6 suffixes ---
    'pre2plus-age': 20, 'pre2plus-arian': 17, 'pre2plus-ary': 21,
    'pre2plus-dom': 19, 'pre2plus-ee': 23, 'pre2plus-eer': 19,
    'pre2plus-ian': 22, 'pre2plus-ure': 21, 'pre2plus-acy': 21,
    'pre2plus-ancy': 22, 'pre2plus-esque': 12,
    'grade2-ism': 22, 'grade2-ist': 22, 'grade2-ology': 20,
    'grade2-ess': 22, 'grade2-th': 17, 'grade2-ile': 18,
    'grade2-some': 22, 'grade2-ory': 17, 'grade2-ese': 22,
    'grade2-ward': 20, 'grade2-tion': 23, 'grade2-able': 23,
    'pre1-ette': 21, 'pre1-ics': 23, 'pre1-let': 20, 'pre1-like': 23,
    'pre1-ling': 22, 'pre1-oid': 20, 'pre1-wise': 22,
}
VIDEO_COUNTS_SUF = {k: (1 if k == 'pre2plus-ure' else
                       (2 if k == 'suf-less' else 3))
                    for k in EXPECTED_COUNTS_SUF}
SUF_CHAIN = ['suf-ful', 'suf-less', 'suf-er-or', 'suf-ly', 'suf-y',
             'suf-ish', 'suf-en', 'suf-ness', 'suf-ment', 'suf-ous',
             'suf-ive', 'suf-ity', 'suf-al', 'suf-ic', 'suf-ate',
             'suf-ify', 'suf-ize', 'suf-ance', 'suf-ant', 'suf-ery',
             'suf-hood', 'suf-ship',
             'pre2plus-age', 'pre2plus-arian', 'pre2plus-ary',
             'pre2plus-dom', 'pre2plus-ee', 'pre2plus-eer',
             'pre2plus-ian', 'pre2plus-ure', 'pre2plus-acy',
             'pre2plus-ancy', 'pre2plus-esque',
             'grade2-ism', 'grade2-ist', 'grade2-ology', 'grade2-ess',
             'grade2-th', 'grade2-ile',
             'grade2-some', 'grade2-ory', 'grade2-ese', 'grade2-ward',
             'grade2-tion', 'grade2-able',
             'pre1-ette', 'pre1-ics', 'pre1-let', 'pre1-like',
             'pre1-ling', 'pre1-oid', 'pre1-wise']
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
# --- v1.8.0: 2級 prefixes (v1.16.0: grade2-cent merged into cent) ---
EXPECTED_COUNTS_GRADE2 = {
    'grade2-in': 23, 'grade2-dia': 22, 'grade2-epi': 11,
    'grade2-para': 13, 'grade2-meta': 12, 'grade2-ana': 8,
    'grade2-apo': 7, 'grade2-syn': 22, 'grade2-auto': 21,
    'grade2-hemi': 9, 'grade2-demi': 6, 'grade2-vice': 10,
    'grade2-hind': 7, 'grade2-step': 12,
    'grade2-deca': 17, 'grade2-penta': 19, 'grade2-quadri': 22,
}
VIDEO_COUNTS_GRADE2 = {
    k: (2 if k in ('grade2-apo', 'grade2-hemi', 'grade2-demi',
                   'grade2-hind') else 3)
    for k in EXPECTED_COUNTS_GRADE2}
GRADE2_CHAIN = ['grade2-in', 'grade2-dia', 'grade2-epi', 'grade2-para',
                'grade2-meta', 'grade2-ana', 'grade2-apo', 'grade2-syn',
                'grade2-auto', 'grade2-hemi', 'grade2-demi', 'grade2-vice',
                'grade2-hind', 'grade2-step', 'grade2-deca',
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
# --- v1.17.0: 1級 prefixes ---
EXPECTED_COUNTS_G1 = {
    'astro': 22, 'back': 22, 'belli': 20, 'crypto': 23, 'demo': 18,
    'eco': 21, 'electro': 22, 'geo': 21, 'hydro': 20, 'ideo': 16,
    'ortho': 22, 'paleo': 21, 'patho': 18, 'pyro': 21, 'socio': 22,
}
VIDEO_COUNTS_G1 = {k: 3 for k in EXPECTED_COUNTS_G1}
G1_CHAIN = ['astro', 'back', 'belli', 'crypto', 'demo',
            'eco', 'electro', 'geo', 'hydro', 'ideo',
            'ortho', 'paleo', 'patho', 'pyro', 'socio']
# --- v1.18.0: Batch 8 packs (roots + Batch 1 prefixes + root Shorts) ---
EXPECTED_COUNTS_B8 = {
    'vis': 14, 'phon': 16, 'aqua': 17, 'audi': 17, 'sci': 16,
    'techn': 17, 'chron': 17, 'psych': 20, 'mort': 19, 'cred': 21,
    'spir': 21, 'tract': 20, 'viv': 20, 'scrib': 18, 'duc': 14,
    'mit': 14, 'flu': 21, 'gen': 20, 'manu': 19, 'struct': 19,
    'rupt': 20, 'sens': 18, 'nov': 20, 'vol': 13, 'liber': 16,
    'migr': 20, 'equi': 17, 'lev': 22, 'vor': 18, 'luc': 23,
    'pre': 21, 'un': 23, 're': 22, 'dis': 23, 'over': 23,
    'spect': 17, 'dict': 11, 'ject': 13, 'port': 19,
}
VIDEO_COUNTS_B8 = {k: 3 for k in EXPECTED_COUNTS_B8}
B8_CHAIN = ['vis', 'phon', 'aqua', 'audi', 'sci', 'techn',
            'chron', 'psych', 'mort', 'cred', 'spir', 'tract',
            'viv', 'scrib', 'duc', 'mit', 'flu', 'gen',
            'manu', 'struct', 'rupt', 'sens', 'nov', 'vol',
            'liber', 'migr', 'equi', 'lev', 'vor', 'luc',
            'pre', 'un', 're', 'dis', 'over',
            'spect', 'dict', 'ject', 'port']
# Single grade per pack, except the 8F packs (3級・準2級: ['g3','pre2']).
B8_GRADES = {
    'vis': 'pre2', 'phon': 'pre2', 'aqua': 'pre2', 'audi': 'pre2',
    'sci': 'pre2', 'techn': 'pre2',
    'chron': 'pre1', 'psych': 'pre1', 'mort': 'pre1', 'cred': 'pre1',
    'spir': 'pre1', 'tract': 'pre1',
    'viv': 'g2', 'scrib': 'g2', 'duc': 'g2', 'mit': 'g2',
    'flu': 'g2', 'gen': 'g2',
    'manu': 'pre1', 'struct': 'pre1', 'rupt': 'pre1', 'sens': 'pre1',
    'nov': 'pre1', 'vol': 'pre1',
    'liber': 'pre1', 'migr': 'pre1', 'equi': 'pre1', 'lev': 'pre1',
    'vor': 'pre1', 'luc': 'pre1',
    'pre': None, 'un': None, 're': None, 'dis': None, 'over': None,
    'spect': 'pre2', 'dict': 'pre2', 'ject': 'pre2', 'port': 'pre2',
}
# --- v1.18.0: Batch 8 video words (per tools/batch8-decisions.md) ---
RUN_B8_VIDEO = {
    'vis': ['visit', 'view', 'vision'],
    'phon': ['headphones', 'telephone', 'earphone'],
    'aqua': ['aquarium', 'aquatic', 'aqueduct'],
    'audi': ['audio', 'audit', 'audition'],
    'sci': ['conscience', 'conscious', 'consciousness'],
    'techn': ['technological', 'technically', 'technique'],
    'chron': ['chronic', 'chronology', 'synchronous'],
    'psych': ['psychic', 'psychiatrist', 'psychiatry'],
    'mort': ['mortal', 'mortgage', 'immortality'],
    'cred': ['credible', 'credulous', 'credential'],
    'spir': ['respiratory', 'conspire', 'perspire'],
    'tract': ['tractor', 'contract', 'distract'],
    'viv': ['vivid', 'vital', 'revive'],
    'scrib': ['inscription', 'prescription', 'transcript'],
    'duc': ['conduct', 'reduce', 'reduction'],
    'mit': ['mission', 'admission', 'permission'],
    'flu': ['fluent', 'influence', 'fluid'],
    'gen': ['generate', 'gene', 'generation'],
    'manu': ['manipulate', 'manufacture', 'manuscript'],
    'struct': ['destruction', 'instruct', 'structure'],
    'rupt': ['corrupt', 'disrupt', 'erupt'],
    'sens': ['consensus', 'sense', 'sensible'],
    'nov': ['innovation', 'novel', 'renovate'],
    'vol': ['benevolence', 'volition', 'involuntary'],
    'liber': ['liberal', 'liberation', 'liberate'],
    'migr': ['migrate', 'migration', 'emigrate'],
    'equi': ['equal', 'equivalent', 'equation'],
    'lev': ['elevate', 'elevator', 'relevant'],
    'vor': ['carnivore', 'herbivore', 'devour'],
    'luc': ['lucid', 'illuminate', 'luminous'],
    'pre': ['preview', 'prepare', 'previous'],
    'un': ['unhappy', 'unlucky', 'uncommon'],
    're': ['return', 'repeat', 'review'],
    'dis': ['disagree', 'disappear', 'dishonest'],
    'over': ['overcome', 'overlook', 'overnight'],
    'spect': ['inspect', 'expect', 'respect'],
    'dict': ['predict', 'dictionary', 'dictate'],
    'ject': ['project', 'reject', 'inject'],
    'port': ['transport', 'import', 'export'],
}
# --- v1.17.0: 1級 prefix video words (per tools/batch7-decisions.md) ---
RUN_G1_VIDEO = {
    'astro': ['astrophysics', 'astrobiology', 'astronomy'],
    'back': ['backlash', 'backfire', 'backtrack'],
    'belli': ['belligerent', 'bellicose', 'belligerence'],
    'crypto': ['cryptography', 'cryptic', 'cryptocurrency'],
    'demo': ['demography', 'demagogue', 'democratization'],
    'eco': ['ecosystem', 'ecotourism', 'eco-friendly'],
    'electro': ['electromagnetic', 'electrocute', 'electrolysis'],
    'geo': ['geopolitics', 'geothermal', 'geocentric'],
    'hydro': ['hydroelectric', 'hydraulic', 'hydrogen'],
    'ideo': ['ideology', 'ideologue', 'ideal'],
    'ortho': ['orthodox', 'orthography', 'orthodontics'],
    'paleo': ['paleontology', 'paleolithic', 'paleozoic'],
    'patho': ['pathogen', 'pathological', 'pathologist'],
    'pyro': ['pyrotechnic', 'pyromaniac', 'pyrolysis'],
    'socio': ['sociopath', 'socioeconomic', 'sociologist'],
}
# --- v1.12.0: Batch 6 suffix video words (per tools/batch6-decisions.md) ---
RUN_B6_SUF_VIDEO = {
    'pre2plus-age': ['marriage', 'baggage', 'orphanage'],
    'pre2plus-arian': ['vegetarian', 'humanitarian', 'librarian'],
    'pre2plus-ary': ['library', 'dictionary', 'diary'],
    'pre2plus-dom': ['kingdom', 'freedom', 'wisdom'],
    'pre2plus-ee': ['employee', 'interviewee', 'refugee'],
    'pre2plus-eer': ['volunteer', 'engineer', 'pioneer'],
    'pre2plus-ian': ['musician', 'politician', 'historian'],
    'pre2plus-ure': ['adventure'],
    'pre2plus-acy': ['privacy', 'accuracy', 'democracy'],
    'pre2plus-ancy': ['emergency', 'pregnancy', 'frequency'],
    'pre2plus-esque': ['picturesque', 'grotesque', 'statuesque'],
    'grade2-ism': ['tourism', 'realism', 'optimism'],
    'grade2-ist': ['artist', 'scientist', 'tourist'],
    'grade2-ology': ['geology', 'ecology', 'psychology'],
    'grade2-ess': ['actress', 'waitress', 'princess'],
    'grade2-th': ['strength', 'growth', 'length'],
    'grade2-ile': ['fragile', 'mobile', 'fertile'],
    'grade2-some': ['lonesome', 'troublesome', 'awesome'],
    'grade2-ory': ['laboratory', 'factory', 'memory'],
    'grade2-ese': ['Chinese', 'Japanese', 'Portuguese'],
    'grade2-ward': ['forward', 'backward', 'toward'],
    'grade2-tion': ['education', 'action', 'decision'],
    'grade2-able': ['comfortable', 'acceptable', 'valuable'],
    'pre1-ette': ['cigarette', 'cassette', 'statuette'],
    'pre1-ics': ['economics', 'politics', 'ethics'],
    'pre1-let': ['leaflet', 'booklet', 'droplet'],
    'pre1-like': ['lifelike', 'childlike', 'businesslike'],
    'pre1-ling': ['seedling', 'sibling', 'duckling'],
    'pre1-oid': ['asteroid', 'humanoid', 'android'],
    'pre1-wise': ['clockwise', 'otherwise', 'likewise'],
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
# 2026-12-27 multi-origin audit (audit-20261227-multi-origin/
# audit-summary-20261227.md, parent-verified): 6 packs' meaning /
# statement were corrected in the working data.json. The frozen v3
# scripts and ASR display texts still carry the old wording, and the
# v1.1.0 / v1.2.0 / v1.12.0 snapshots predate the audit. Value is
# (meaning, statement); meaning None means the audit left it unchanged.
# The snapshot checks below exempt exactly these two fields for these
# packs; the statement checks assert the audited text instead of the
# script/ASR wording.
AUDIT_20261227_STATEMENT = {
    'a': ('〜の状態で／〜へ・上に',
          'a- は「〜の状態で／〜へ・上に」という意味です。afraid と alone は厳密にはこの a- ではありません（例外として覚えます）。'),
    'pro': (None,
            'pro- は「前に」という意味です。pro- には「賛成・支持」「代理」など別の用法もありますが、このパックは「前に」だけを扱います。'),
    'cent': ('100（＋100分の1）',
             'cent- は「100」という意味です。単位の centi- は「100分の1」です（centimeter など）。'),
    'pre2-en': ('中に／〜にする',
                'en-、em- は「中に」と「〜にする」の両方の働きがあります。'),
    'grade2-in': (None,
                  'in- は「〜でない」という意味です。このパックは否定の in- だけを扱います。場所・方向の in-（〜の中へ）とは別系統です。'),
    'grade2-para': ('そばに／並んで（＋防ぐ）',
                    'para- は主に「そばに／並んで」ですが、parachute・parapet・parasol の3語は「防ぐ」由来の別の para- です。'),
}


def audit_adjusted(cur, op):
    """Snapshot comparison helper: for a 2026-12-27 multi-origin audit
    pack, restore meaning/statement to the reference snapshot's values
    so the byte-identity check compares everything else. The audited
    values themselves are asserted in main() (see AUDIT_20261227_STATEMENT)."""
    if cur is None or cur.get('id') not in AUDIT_20261227_STATEMENT:
        return cur
    cur = dict(cur)
    audited_meaning, _ = AUDIT_20261227_STATEMENT[cur['id']]
    if audited_meaning is not None:
        cur['meaning'] = op['meaning']
    cur['statement'] = op['statement']
    return cur


# 2026-12-27 P2 audit (audit-20261227-p2/fixes-p2.json,
# parent-verified): 20 words corrected in data.json. Value is the
# CORRECTED fields of the word entry; p2_adjusted restores exactly
# those fields to the reference snapshot's values for byte-identity
# comparison, and main() asserts the corrected values below. Only the
# 5 packs covered by a byte-identity check are listed here (inter,
# grade2-epi, pre1-homo, hydro, suf-ous); the Batch 8 packs
# (spect/dict/ject/port/over) have no such check.
P2_AUDIT_20261227 = {
    ('inter', 'interpret'): {'how': None},
    ('grade2-epi', 'episode'): {'parts': []},
    ('pre1-homo', 'homonym'): {
        'note': '条件付き。homophone（同音異義語）や homograph（同綴異義語）と区別。'},
    ('hydro', 'hydrogen'): {'parts': [{'t': 'hydro-', 'g': '水'},
                                      {'t': '-gen', 'g': '生むもの'}]},
    ('suf-ous', 'generous'): {'how': None},
    ('suf-ous', 'curious'): {'how': None},
    ('suf-ous', 'jealous'): {'how': None},
}


def p2_adjusted(cur, op):
    """Snapshot comparison helper: for a 2026-12-27 P2 audit word,
    restore exactly the corrected fields to the reference snapshot's
    values so the byte-identity check compares everything else. The
    corrected values themselves are asserted in main() (see
    P2_AUDIT_20261227). Deep-copies: call sites may pass the live
    DATA pack (the v1.17.0-p1 check does no stripping)."""
    if cur is None:
        return cur
    import copy
    cur = copy.deepcopy(cur)
    old_by_word = {w['word']: w for w in op.get('words', [])}
    for w in cur.get('words', []):
        key = (cur.get('id'), w['word'])
        if key in P2_AUDIT_20261227 and w['word'] in old_by_word:
            for field in P2_AUDIT_20261227[key]:
                w[field] = copy.deepcopy(old_by_word[w['word']][field])
    return cur


# 2026-12-28 P3 audit (audit-20261228-p3/fixes-p3.json,
# parent-verified): 26 words corrected in data.json. Value is the
# CORRECTED fields of the word entry; p3_adjusted restores exactly
# those fields to the reference snapshot's values for byte-identity
# comparison, and main() asserts the corrected values below. Only
# the packs covered by a byte-identity check need the exemption
# (pre2plus-acy/ancy/arian/ee, suf-ance/en/ery/hood, cent,
# grade2-auto/syn, pre1-homo/intra, pre2-ex/with, pre2plus-ab/bene/
# hyper/mal); the Batch 8 packs (flu/luc/psych/spir) have no such
# check.
P3_AUDIT_20261228 = {
    ('pre2plus-acy', 'pharmacy'): {
        'parts': [{'t': 'pharmac-', 'g': '薬'}, {'t': '-y', 'g': '〜の状態'}],
        'how': '「薬の取り扱い」→「薬局」'},
    ('pre2plus-ancy', 'redundancy'): {
        'examples': [{'en': 'Backup servers prevent redundancy failure.',
                      'ja': 'バックアップサーバーは冗長構成の障害を防ぐ。'}]},
    ('pre2plus-arian', 'predestinarian'): {
        'how': '「あらかじめ運命が定まっていると信じる人」→「予定説信者」'},
    ('pre2plus-ee', 'mentee'): {
        'parts': [{'t': 'mentor', 'g': '助言者'}, {'t': '-ee', 'g': '〜される人'}]},
    ('suf-ance', 'balance'): {
        'parts': [],
        'note': 'ラテン語 bilanx（両皿天秤）由来。-ance による分解ではない'},
    ('suf-en', 'thicken'): {
        'examples': [{'en': 'Stir until the sauce thickens.',
                      'ja': 'ソースがとろみがつくまで混ぜて。'}]},
    ('suf-ery', 'pantry'): {
        'parts': [],
        'note': '古仏語 paneterie（パン室、ラテン語 panis「パン」由来）の借用語。-try による分解ではない'},
    ('suf-hood', 'livelihood'): {
        'parts': [],
        'note': '抽象的で絵にしにくい。古英語 līflād（命・人生の道程）由来。-hood は後世の類推による同化で、lively＋-hood の分解ではない'},
    ('cent', 'cental'): {
        'parts': [{'t': 'cent-', 'g': '100'}, {'t': '-al', 'g': '〜の'}],
        'how': '「100に関する単位」→「100ポンド（重量単位）」'},
    ('flu', 'uninfluenced'): {
        'parts': [{'t': 'un-', 'g': '否定'}, {'t': 'influence', 'g': '影響を与える'},
                  {'t': '-d', 'g': '〜された'}],
        'how': '「影響を与えられていない」→「影響を受けていない」'},
    ('flu', 'fluoride'): {
        'parts': [{'t': 'fluor-', 'g': 'フッ素・蛍石'}, {'t': '-ide', 'g': '化合物'}],
        'how': '「フッ素の化合物」→「フッ化物」'},
    ('flu', 'fluorescent'): {
        'parts': [{'t': 'fluor-', 'g': 'フッ素・蛍石'}, {'t': '-escent', 'g': '〜し始める'}]},
    ('grade2-auto', 'automate'): {
        'parts': [], 'how': None,
        'note': 'automated（自動化された）からの逆成（back-formation）。mate による分解ではない'},
    ('grade2-syn', 'sync'): {
        'parts': [], 'how': None,
        'note': 'synchronize の短縮形（clipping）。syn-＋chron- の派生だが、c を形態素として切り出す分解ではない'},
    ('luc', 'elucidate'): {
        'parts': [{'t': 'e-', 'g': '外へ'}, {'t': 'lucid', 'g': '明快な'},
                  {'t': '-ate', 'g': '〜する'}],
        'how': '「明快にする」→「解明する」'},
    ('pre1-homo', 'homophone'): {
        'examples': [{'en': 'Sea and see are homophones.',
                      'ja': 'seaとseeは同音異字語だ。'}]},
    ('pre1-intra', 'intraspecific'): {
        'parts': [{'t': 'intra-', 'g': '内に'}, {'t': 'specific', 'g': '種の'}],
        'how': '「種の内」→「種内の」'},
    ('pre2-ex', 'exile'): {
        'parts': [],
        'note': '語源はラテン語 exilium（追放）。ex-＋ile の分解ではない（ile は「追放」を意味する形態素ではない）。'},
    ('pre2-with', 'withdrawal'): {
        'parts': [{'t': 'with-', 'g': '離れて・後ろへ'}, {'t': 'draw', 'g': '引く'},
                  {'t': '-al', 'g': '〜すること'}]},
    ('pre2plus-ab', 'abolish'): {
        'parts': [{'t': 'abol-', 'g': '滅ぼす・なくす'}, {'t': '-ish', 'g': '動詞化'}],
        'how': '「滅ぼす」→「廃止する」',
        'note': '語源はラテン語 abolere（滅ぼす・廃止する）。'},
    ('pre2plus-bene', 'benign'): {
        'parts': [{'t': 'bene-', 'g': 'よい'}, {'t': '-ign', 'g': '生まれ・性質の語尾'}],
        'note': '語源はラテン語 benignus（bene-＋genus「生まれ・種類」）。'},
    ('pre2plus-hyper', 'hyperbolic'): {
        'parts': [{'t': 'hyper-', 'g': '超えて'}, {'t': 'bol', 'g': '投げる'},
                  {'t': '-ic', 'g': '〜の性質の'}],
        'how': '「超えて投げる」→「誇張的な」'},
    ('pre2plus-mal', 'malicious'): {
        'parts': [{'t': 'malice', 'g': '悪意'}, {'t': '-ous', 'g': '〜の性質の'}]},
    ('psych', 'psychotic'): {
        'meaning': '精神病の',
        'how': '「精神病に関わる」→「精神病の」',
        'examples': [{'en': 'The character showed psychotic tendencies.',
                      'ja': 'その登場人物は精神病の傾向を示した。'}]},
    ('spir', 'spirituality'): {
        'parts': [{'t': 'spiritual', 'g': '精神的な'}, {'t': '-ity', 'g': '〜性・状態'}],
        'how': '「精神的な性質」→「霊性」'},
    ('spir', 'spiritless'): {
        'parts': [{'t': 'spirit', 'g': '気力・精神'}, {'t': '-less', 'g': '〜のない'}]},
}


def p3_adjusted(cur, op):
    """Snapshot comparison helper: for a 2026-12-28 P3 audit word,
    restore exactly the corrected fields to the reference snapshot's
    values so the byte-identity check compares everything else. The
    corrected values themselves are asserted in main() (see
    P3_AUDIT_20261228). Deep-copies: call sites may pass the live
    DATA pack."""
    if cur is None:
        return cur
    import copy
    cur = copy.deepcopy(cur)
    old_by_word = {w['word']: w for w in op.get('words', [])}
    for w in cur.get('words', []):
        key = (cur.get('id'), w['word'])
        if key in P3_AUDIT_20261228 and w['word'] in old_by_word:
            for field in P3_AUDIT_20261228[key]:
                if field in old_by_word[w['word']]:
                    w[field] = copy.deepcopy(old_by_word[w['word']][field])
                else:
                    # The P3 fix ADDED this field (pantry/automate
                    # gained a note); the old entry has no such key,
                    # so drop it to restore byte-identity.
                    w.pop(field, None)
    return cur


def p3_adjusted_word(pid, w, olds):
    """Word-level variant of p3_adjusted: restore exactly the
    P3-corrected fields of one word to the old entry's values, for
    snapshot comparisons that check word by word (the v1.12.0
    merged-pack check for cent/cental). `olds` is the list of old
    entries for the same word (one per source pack)."""
    import copy
    w = copy.deepcopy(w)
    key = (pid, w['word'])
    if key not in P3_AUDIT_20261228:
        return w
    for old in olds:
        if old is not None and old.get('word') == w['word']:
            for field in P3_AUDIT_20261228[key]:
                if field in old:
                    w[field] = copy.deepcopy(old.get(field))
                else:
                    w.pop(field, None)
            break
    return w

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
    """Deep copy of a prefix with the v1.3.0 corpus fields AND the
    v1.16.0 grade tags removed (for comparison against pre-merge data)."""
    import copy
    p = copy.deepcopy(prefix)
    for w in p['words']:
        for k in ('level', 'freqRank', 'freqBand', 'grades', 'videoGrades'):
            w.pop(k, None)
    return p


def strip_tags(prefix):
    """Deep copy of a pack with the v1.16.0 grade tags removed
    (grades + videoGrades) — for comparison against pre-merge data."""
    import copy
    p = copy.deepcopy(prefix)
    for w in p['words']:
        w.pop('grades', None)
        w.pop('videoGrades', None)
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


GRADE_CODES = {'g3', 'pre2', 'pre2plus', 'g2', 'pre1', 'g1'}
GRADE_ORDER = ['g3', 'pre2', 'pre2plus', 'g2', 'pre1', 'g1']


def structural_checks(p, expected_count, expected_video, tag,
                      expected_grade=None, merged_video=None):
    """Counts / video-first / dups / examples / pictos for one prefix.
    expected_grade: the pack's single grade (grades tags must all equal
    [expected_grade]). merged_video: {grade: [video words]} for a merged
    pack — video words are checked per grade via videoGrades instead of
    the video-first rule (a merged pack's video words sit in two blocks:
    e.g. interact is a pre2 video word but lives in the g3 block)."""
    pid = p['id']
    check(len(p['words']) == expected_count,
          f'{tag} {pid}: {len(p["words"])} words (expected {expected_count})')
    video_words = [w for w in p['words'] if w.get('video') is True]
    if merged_video is not None:
        check(len(video_words) == sum(len(v) for v in merged_video.values()),
              f'{tag} {pid}: {sum(len(v) for v in merged_video.values())} video words (got {len(video_words)})')
        for g, words in merged_video.items():
            got = [w['word'] for w in p['words']
                   if g in (w.get('videoGrades') or [])]
            check(got == words,
                  f'{tag} {pid}: {g} video words == {words} (got {got})')
    else:
        check(len(video_words) == expected_video,
              f'{tag} {pid}: exactly {expected_video} video words (got {len(video_words)})')
        check(p['words'][:len(video_words)] == video_words,
              f'{tag} {pid}: video words are the first {len(video_words)}')
        check(all('video' not in w for w in p['words'][len(video_words):]),
              f'{tag} {pid}: added words carry no video flag')
    ws = [w['word'] for w in p['words']]
    ms = [w['meaning'] for w in p['words']]
    check(len(set(ws)) == len(ws), f'{tag} {pid}: no duplicate words')
    if merged_video is not None:
        # Merged pack: meanings must be unique within each source
        # block (grade tag), not across the whole pack. cent- has a
        # genuine cross-block collision (centurion / centenier, both
        # 「百人隊長」) — the two words keep their dictionary meanings;
        # the quiz can rarely offer both readings (documented in
        # tools/batch-merge-v16-decisions.md). Do not invent a gloss.
        for g in merged_video:
            block = [w for w in p['words'] if g in w['grades']]
            bms = [w['meaning'] for w in block]
            check(len(set(bms)) == len(bms),
                  f'{tag} {pid}: no duplicate meanings in the {g} block')
    else:
        check(len(set(ms)) == len(ms), f'{tag} {pid}: no duplicate meanings')
    for w in p['words']:
        check(set(w) <= {'word', 'meaning', 'parts', 'how', 'picto',
                         'video', 'videoGrades', 'examples', 'note',
                         'level', 'freqRank', 'freqBand', 'grades'},
              f'{tag} {pid}/{w["word"]}: word keys as designed (got {sorted(w)})')
        # v1.16.0 grade tags: every word carries grades; video words
        # carry videoGrades (subset of grades). Single-grade packs have
        # exactly [expected_grade] on every word.
        check(isinstance(w.get('grades'), list) and len(w['grades']) >= 1
              and all(g in GRADE_CODES for g in w['grades'])
              and w['grades'] == sorted(w['grades'], key=GRADE_ORDER.index),
              f'{tag} {pid}/{w["word"]}: grades == {w.get("grades")!r}')
        if expected_grade is not None and merged_video is None:
            check(w['grades'] == [expected_grade],
                  f'{tag} {pid}/{w["word"]}: grades == [{expected_grade}] (got {w["grades"]!r})')
        if w.get('video'):
            check(isinstance(w.get('videoGrades'), list)
                  and len(w['videoGrades']) >= 1
                  and set(w['videoGrades']) <= set(w['grades']),
                  f'{tag} {pid}/{w["word"]}: videoGrades {w.get("videoGrades")!r} subset of grades {w["grades"]!r}')
        else:
            check('videoGrades' not in w,
                  f'{tag} {pid}/{w["word"]}: no videoGrades on a non-video word')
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
    check(len(prefixes) == 139, f'prefix count == 139 (got {len(prefixes)})')
    check(len(suffixes) == 52, f'suffix count == 52 (got {len(suffixes)})')
    check(len(set(by_id)) == len(prefixes) + len(suffixes),
          'pack ids unique across prefixes + suffixes')
    check(DATA.get('meta', {}).get('version') == '1.21.0',
          f"meta.version == 1.21.0 (got {DATA.get('meta', {}).get('version')!r})")
    check(not any('stars' in p for p in prefixes + suffixes),
          'no pack carries a stars field (v1.6.0 star removal)')
    check(DATA.get('meta', {}).get('gradeLabel') == '英検3級・準2級・準2級プラス・2級・準1級・1級',
          f"meta.gradeLabel == 英検3級・準2級・準2級プラス・2級・準1級・1級 (got {DATA.get('meta', {}).get('gradeLabel')!r})")

    # --- 2026-12-27 multi-origin audit values (parent-verified) ---
    for pid, (aud_meaning, aud_statement) in AUDIT_20261227_STATEMENT.items():
        p = by_id[pid]
        if aud_meaning is not None:
            check(p.get('meaning') == aud_meaning,
                  f'{pid}: meaning == audited 2026-12-27 text {aud_meaning!r} (got {p.get("meaning")!r})')
        check(p.get('statement') == aud_statement,
              f'{pid}: statement == audited 2026-12-27 text (got {p.get("statement")!r})')

    # --- 2026-12-27 P2 audit values (parent-verified) ---
    for (pid, word), fields in P2_AUDIT_20261227.items():
        w = next((x for x in by_id[pid]['words'] if x['word'] == word), None)
        check(w is not None, f'{pid}/{word}: P2-audited word present')
        if w is not None:
            for field, expected in fields.items():
                check(w.get(field) == expected,
                      f'{pid}/{word}: {field} == audited 2026-12-27 P2 value {expected!r} (got {w.get(field)!r})')

    # --- 2026-12-28 P3 audit values (parent-verified) ---
    for (pid, word), fields in P3_AUDIT_20261228.items():
        w = next((x for x in by_id[pid]['words'] if x['word'] == word), None)
        check(w is not None, f'{pid}/{word}: P3-audited word present')
        if w is not None:
            for field, expected in fields.items():
                check(w.get(field) == expected,
                      f'{pid}/{word}: {field} == audited 2026-12-28 P3 value {expected!r} (got {w.get(field)!r})')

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
    check(walk('astro') == G1_CHAIN, 'g1 next chain == astro→…→socio')
    check(walk('vis') == B8_CHAIN, 'Batch 8 next chain == vis→…→port')
    check(walk('suf-ful') == SUF_CHAIN,
          'suffix next chain == ful→less→er-or→ly→y→ish→en→ness→ment→ous→ive→ity→al→ic→ate→ify→ize→ance→ant→ery→hood→ship→age→arian→ary→dom→ee→eer→ian→ure→acy→ancy→esque→ism→ist→ology→ess→th→ile→some→ory→ese→ward→tion→able→ette→ics→let→like→ling→oid→wise')
    check(by_id['up']['next'] is None, '3級 chain end: up.next is null')
    check(by_id['pre2-uni']['next'] is None, 'pre2 chain end: uni.next is null')
    check(by_id['pre2plus-photo']['next'] is None, 'pre2plus chain end: photo.next is null')
    check(by_id['grade2-quadri']['next'] is None, 'grade2 chain end: quadri.next is null')
    check(by_id['pre1-bio']['next'] is None, 'pre1 chain end: bio.next is null')
    check(by_id['socio']['next'] is None, 'g1 chain end: socio.next is null')
    check(by_id['port']['next'] is None, 'Batch 8 chain end: port.next is null')
    check(by_id['suf-ous']['next'] == 'suf-ive', 'suffix chain continues: ous.next == suf-ive')
    check(by_id['suf-ship']['next'] == 'pre2plus-age', 'suffix chain continues: ship.next == pre2plus-age')
    check(by_id['pre1-wise']['next'] is None, 'suffix chain end: wise.next is null')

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
            if pid in ('inter', 'pro'):
                # v1.16.0 merged pack: the g3 block is first, in the
                # original order (ignoring corpus fields + grade tags),
                # except the duplicate words (their merged entries may
                # carry the other pack's fields — checked in the
                # merge-equivalence section below).
                cur = strip_corpus(by_id.get(pid))
                cur = audit_adjusted(cur, op)
                dups = MERGED_DUPS[pid]
                check({k: v for k, v in cur.items() if k not in ('words', 'kind')}
                      == {k: v for k, v in op.items() if k != 'words'},
                      f'{pid}: pack fields identical to v1.1.0 (ignoring corpus fields + kind)')
                check([w for w in cur['words'][:len(op['words'])]
                       if w['word'].lower() not in dups]
                      == [w for w in op['words']
                          if w['word'].lower() not in dups],
                      f'{pid}: non-duplicate g3 words byte-identical to v1.1.0 (ignoring v1.3.0 corpus fields)')
                continue
            check(audit_adjusted(strip_corpus(by_id.get(pid)), op) == op,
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
        if pid in MERGED_VIDEO:
            n, v = structural_checks(
                p, EXPECTED_COUNTS[pid],
                sum(len(x) for x in MERGED_VIDEO[pid].values()), '3級',
                expected_grade='g3', merged_video=MERGED_VIDEO[pid])
        else:
            n, v = structural_checks(p, EXPECTED_COUNTS[pid], 3, '3級',
                                     expected_grade='g3')
        total_words += n
        total_video += v
    check(total_words == 180, f'3級 total words == 180 (got {total_words})')
    check(total_video == 28, f'3級 total video words == 28 (got {total_video})')

    # --- Method A/B for the 21 3級 video words (v3 scripts + ASR) ---
    for pid in EXPECTED_COUNTS:
        p = by_id[pid]
        print(f'== 3級 {pid} ({p["label"]}) — video words ==')
        script = (V3 / f'bonus-short-scbt-grade3-{SCRIPT[pid]}-script-v3.md').read_text(encoding='utf-8')
        video = p['words'][:3]
        video_examples = [(w, e) for w in video for e in w['examples']]

        m = re.search(r'\| S1 \| ([^|]+) \|', script)
        if pid in AUDIT_20261227_STATEMENT:
            # 2026-12-27 multi-origin audit corrected the app statement
            # after the video script was frozen; assert the audited text
            # instead of the script's S1 line.
            check(p['statement'] == AUDIT_20261227_STATEMENT[pid][1],
                  f'statement == audited 2026-12-27 text: {p["statement"]!r}')
            notes.append(f'{pid}: statement is the audited 2026-12-27 text; '
                         'v3 script S1 still has the old wording')
        else:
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
        if pid in AUDIT_20261227_STATEMENT:
            check(p['statement'] == AUDIT_20261227_STATEMENT[pid][1],
                  f'[ASR] statement == audited 2026-12-27 text: {p["statement"]!r}')
            notes.append(f'{pid}: ASR display still has the pre-audit statement wording')
        else:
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
                                 VIDEO_COUNTS_PRE2[pid], 'pre2',
                                 expected_grade='pre2')
        total_pre2 += n
        total_pre2_video += v
    check(total_pre2 == 376, f'pre2 total words == 376 (got {total_pre2})')
    check(total_pre2_video == 51,
          f'pre2 total video words == 51 (got {total_pre2_video})')
    check(total_words + total_pre2 == 556,
          f'grand total words == 556 (got {total_words + total_pre2})')
    check(total_video + total_pre2_video == 79,
          f'grand total video words == 79 (got {total_video + total_pre2_video})')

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
                                 VIDEO_COUNTS_PRE2PLUS[pid], 'pre2plus',
                                 expected_grade='pre2plus')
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
                                 VIDEO_COUNTS_GRADE2[pid], 'grade2',
                                 expected_grade='g2')
        total_grade2 += n
        total_grade2_video += v
    check(total_grade2 == 241, f'grade2 total words == 241 (got {total_grade2})')
    check(total_grade2_video == 47,
          f'grade2 total video words == 47 (got {total_grade2_video})')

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
                                 VIDEO_COUNTS_PRE1[pid], 'pre1',
                                 expected_grade='pre1')
        total_pre1 += n
        total_pre1_video += v
    check(total_pre1 == 386, f'pre1 total words == 386 (got {total_pre1})')
    check(total_pre1_video == 69,
          f'pre1 total video words == 69 (got {total_pre1_video})')

    # --- 1級 structure (new in v1.17.0) ---
    print('== 1級 structure ==')
    total_g1 = 0
    total_g1_video = 0
    for pid in G1_CHAIN:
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
        n, v = structural_checks(p, EXPECTED_COUNTS_G1[pid],
                                 VIDEO_COUNTS_G1[pid], 'g1',
                                 expected_grade='g1')
        total_g1 += n
        total_g1_video += v
    check(total_g1 == 309, f'g1 total words == 309 (got {total_g1})')
    check(total_g1_video == 45,
          f'g1 total video words == 45 (got {total_g1_video})')

    # --- Batch 8 structure (new in v1.18.0) ---
    print('== Batch 8 structure ==')
    total_b8 = 0
    total_b8_video = 0
    for pid in B8_CHAIN:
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
        n, v = structural_checks(p, EXPECTED_COUNTS_B8[pid],
                                 VIDEO_COUNTS_B8[pid], 'b8',
                                 expected_grade=B8_GRADES[pid])
        if B8_GRADES[pid] is None:
            # 8F packs (3級・準2級): every word carries both grades.
            for w in p['words']:
                check(w.get('grades') == ['g3', 'pre2'],
                      f'b8 {pid}/{w["word"]}: grades == [g3, pre2] '
                      f'(got {w.get("grades")!r})')
                if w.get('video'):
                    check(w.get('videoGrades') == ['g3', 'pre2'],
                          f'b8 {pid}/{w["word"]}: videoGrades == [g3, pre2] '
                          f'(got {w.get("videoGrades")!r})')
        total_b8 += n
        total_b8_video += v
    check(total_b8 == 719, f'b8 total words == 719 (got {total_b8})')
    check(total_b8_video == 117,
          f'b8 total video words == 117 (got {total_b8_video})')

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
        if pid.startswith('pre1-'):
            suf_grade = 'pre1'
        elif pid.startswith('grade2-'):
            suf_grade = 'g2'
        elif pid.startswith('pre2plus-'):
            suf_grade = 'pre2plus'
        elif pid in PRE2_SUFFIX_IDS:
            suf_grade = 'pre2'
        else:
            suf_grade = 'g3'
        n, v = structural_checks(p, EXPECTED_COUNTS_SUF[pid],
                                 VIDEO_COUNTS_SUF[pid], 'suf',
                                 expected_grade=suf_grade)
        total_suf += n
        total_suf_video += v
    check(total_suf == 1108, f'suffix total words == 1108 (got {total_suf})')
    check(total_suf_video == 153,
          f'suffix total video words == 153 (got {total_suf_video})')
    check(total_words + total_pre2 + total_pre2plus + total_grade2 + total_pre1 + total_g1 + total_suf == 2925,
          f'grand total words == 2925 (got {total_words + total_pre2 + total_pre2plus + total_grade2 + total_pre1 + total_g1 + total_suf})')
    check(total_video + total_pre2_video + total_pre2plus_video + total_grade2_video + total_pre1_video + total_g1_video + total_suf_video == 448,
          f'grand total video words == 448 '
          f'(got {total_video + total_pre2_video + total_pre2plus_video + total_grade2_video + total_pre1_video + total_g1_video + total_suf_video})')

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
    check((n_cefr, n_ngsl, n_both, n_neither) == (1104, 547, 519, 2512),
          f'coverage all == CEFR 1104 / NGSL 547 / both 519 / neither 2512 '
          f'(got {n_cefr} / {n_ngsl} / {n_both} / {n_neither})')
    check((n_v_cefr, n_v_ngsl, n_v_both, n_v_neither) == (321, 188, 177, 233),
          f'coverage video == CEFR 321 / NGSL 188 / both 177 / neither 233 '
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
            if pid in ('pre2-inter', 'pre2-pro', 'grade2-cent'):
                continue  # v1.16.0 merged into inter / pro / cent
            cur = strip_corpus(by_id.get(pid))
            if pid in ('inter', 'pro'):
                # v1.16.0 merged pack: the g3 block is first, in the
                # original order (ignoring corpus fields + grade tags),
                # except the duplicate words (checked in the
                # merge-equivalence section below).
                dups = MERGED_DUPS[pid]
                cur = audit_adjusted(cur, op)
                check({k: v for k, v in cur.items() if k not in ('words', 'kind')}
                      == {k: v for k, v in op.items() if k != 'words'},
                      f'{pid}: pack fields identical to v1.2.0 (ignoring corpus fields + kind)')
                check([w for w in cur['words'][:len(op['words'])]
                       if w['word'].lower() not in dups]
                      == [w for w in op['words']
                          if w['word'].lower() not in dups],
                      f'{pid}: non-duplicate g3 words byte-identical to v1.2.0 (ignoring corpus fields)')
                continue
            if pid == 'pre2-post':
                # v1.16.0 relinked next: pre2-pro -> pre2-semi (the
                # pre2-pro pack merged into pro).
                check({k: v for k, v in cur.items() if k != 'next'}
                      == {k: v for k, v in op.items() if k != 'next'},
                      f'{pid}: identical to v1.2.0 except next (ignoring corpus fields)')
                check(cur.get('next') == 'pre2-semi',
                      f'{pid}: next == pre2-semi')
                continue
            check(p3_adjusted(audit_adjusted(strip_corpus(by_id.get(pid)), op), op) == op,
                  f'{pid}: byte-identical to v1.2.0 (ignoring corpus fields)')
    # v1.16.0: every pack except the 3 merged packs (inter/pro/cent)
    # is the v1.12.0 pack with only `grades` (+ `videoGrades` on video
    # words) added; the 3 relinked `next` fields are the only other
    # change. The merged packs are checked word by word against BOTH
    # source packs: each merged word must match one of the two old
    # entries on (meaning, parts, examples, level, freqRank, freqBand,
    # picto), with how/note taken from either old entry (the merge
    # keeps the most complete entry and fills missing how/note/level/
    # freqRank from the other — see tools/batch-merge-v16-decisions.md),
    # and video must be the OR of the two old entries. This proves the
    # merge lost no word data.
    ref112 = APP / 'tools' / 'data-v1.12.0.json'
    if not ref112.exists():
        check(False, 'v1.12.0 reference tools/data-v1.12.0.json missing')
    else:
        old112 = json.loads(ref112.read_text(encoding='utf-8'))
        check(old112.get('meta', {}).get('version') == '1.12.0',
              'reference data.json is v1.12.0')
        old112_by_id = {p['id']: p for p in
                        old112['prefixes'] + old112['suffixes']}
        merged_from = {'inter': ('inter', 'pre2-inter'),
                       'pro': ('pro', 'pre2-pro'),
                       'cent': ('cent', 'grade2-cent')}
        merged_old_ids = {x for pair in merged_from.values() for x in pair}
        relinked_next = {'pre2-with': 'pre2-micro',
                         'pre2-post': 'pre2-semi',
                         'grade2-step': 'grade2-deca'}
        for pid, op in old112_by_id.items():
            if pid in merged_old_ids:
                continue  # checked via the merged pack below
            cur = strip_tags(by_id.get(pid))
            cur = audit_adjusted(cur, op)
            cur = p2_adjusted(cur, op)
            cur = p3_adjusted(cur, op)
            if pid in relinked_next:
                check({k: v for k, v in cur.items() if k != 'next'} ==
                      {k: v for k, v in op.items() if k != 'next'},
                      f'{pid}: identical to v1.12.0 except next')
                check(by_id.get(pid, {}).get('next') == relinked_next[pid],
                      f'{pid}: next == {relinked_next[pid]}')
                continue
            check(cur == op, f'{pid}: identical to v1.12.0 (ignoring grade tags)')
        for merged_id, (a_id, b_id) in merged_from.items():
            merged = by_id[merged_id]
            a = {w['word'].lower(): w for w in old112_by_id[a_id]['words']}
            b = {w['word'].lower(): w for w in old112_by_id[b_id]['words']}
            check(set(a) | set(b) ==
                  {w['word'].lower() for w in merged['words']},
                  f'{merged_id}: merged words == union of {a_id} + {b_id} words')
            for w in merged['words']:
                k = w['word'].lower()
                olds = [x for x in (a.get(k), b.get(k)) if x is not None]
                w = p3_adjusted_word(merged_id, w, olds)
                core = ('meaning', 'parts', 'examples', 'level',
                        'freqRank', 'freqBand', 'picto')
                check(any(all(w.get(f) == o.get(f) for f in core) for o in olds),
                      f'{merged_id}/{w["word"]}: core fields match one of the two old entries')
                check(any(w.get(f) == o.get(f)
                          for o in olds for f in ('how', 'note')
                          if w.get(f) is not None)
                      or all(o.get('how') in (None, '') and o.get('note') in (None, '')
                             for o in olds),
                      f'{merged_id}/{w["word"]}: how/note taken from one of the old entries')
                check(w.get('video') is True
                      if any(o.get('video') for o in olds) else 'video' not in w,
                      f'{merged_id}/{w["word"]}: video is the OR of the old entries')
    # v1.18.0: every v1.17.0-p1 pack is byte-identical in the current
    # data.json (the Batch 8 build touched only the 39 new packs +
    # meta). Proves the 152 pre-existing packs were not modified.
    # (v1.17.0-p1 = v1.17.0 + the P1 audit's 13-word fix.)
    # v1.20.0: the 5 packs holding P2-audit corrections are exempt
    # exactly on the corrected fields (p2_adjusted); the corrected
    # values are asserted at the top of main().
    # v1.21.0: the 18 packs holding P3-audit corrections are exempt
    # exactly on the corrected fields (p3_adjusted); the corrected
    # values are asserted at the top of main().
    ref117 = APP / 'tools' / 'data-v1.17.0-p1.json'
    if not ref117.exists():
        check(False, 'v1.17.0-p1 reference tools/data-v1.17.0-p1.json missing')
    else:
        old117 = json.loads(ref117.read_text(encoding='utf-8'))
        check(old117.get('meta', {}).get('version') == '1.17.0',
              'reference data.json is v1.17.0')
        old117_by_id = {p['id']: p for p in
                        old117['prefixes'] + old117['suffixes']}
        for pid, op in old117_by_id.items():
            check(p3_adjusted(p2_adjusted(by_id.get(pid), op), op) == op,
                  f'{pid}: byte-identical to v1.17.0-p1')
    # meta: version 1.21.0; source/verifyNote/corpusNote are the new
    # v1.21.0 texts (corpusNote coverage numbers checked above).
    check(DATA.get('meta', {}).get('version') == '1.21.0',
          'meta.version == 1.21.0')
    check('P3語彙監査' in DATA.get('meta', {}).get('source', ''),
          'meta.source mentions the P3 vocabulary audit')
    check('P3語彙監査' in DATA.get('meta', {}).get('verifyNote', ''),
          'meta.verifyNote mentions the P3 vocabulary audit')
    check('P2語彙監査' in DATA.get('meta', {}).get('source', ''),
          'meta.source mentions the P2 vocabulary audit')
    check('P2語彙監査' in DATA.get('meta', {}).get('verifyNote', ''),
          'meta.verifyNote mentions the P2 vocabulary audit')
    check('語根シリーズ' in DATA.get('meta', {}).get('source', ''),
          'meta.source mentions the Batch 8 root/prefix expansion')
    check('語根シリーズ' in DATA.get('meta', {}).get('verifyNote', ''),
          'meta.verifyNote mentions the Batch 8 decisions')
    check('総合パック化' in DATA.get('meta', {}).get('source', ''),
          'meta.source mentions the v1.16.0 comprehensive-pack merge')
    check('総合パック化' in DATA.get('meta', {}).get('verifyNote', ''),
          'meta.verifyNote mentions the v1.16.0 merge decisions')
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
    check('Batch 6 接尾辞拡張' in DATA.get('meta', {}).get('source', ''),
          'meta.source mentions the Batch 6 suffix expansion')
    check('Batch 6 接尾辞' in DATA.get('meta', {}).get('verifyNote', ''),
          'meta.verifyNote mentions the Batch 6 suffix decisions')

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
        if pid in AUDIT_20261227_STATEMENT:
            # 2026-12-27 multi-origin audit corrected the app statement
            # after the video script was frozen; assert the audited text
            # instead of the script's S1 line.
            check(p['statement'] == AUDIT_20261227_STATEMENT[pid][1],
                  f'statement == audited 2026-12-27 text: {p["statement"]!r}')
            notes.append(f'{pid}: statement is the audited 2026-12-27 text; '
                         'v3 script S1 still has the old wording')
        else:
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
        if pid in AUDIT_20261227_STATEMENT:
            check(p['statement'] == AUDIT_20261227_STATEMENT[pid][1],
                  f'[ASR] statement == audited 2026-12-27 text: {p["statement"]!r}')
            notes.append(f'{pid}: ASR display still has the pre-audit statement wording')
        else:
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
    check([w['word'] for w in by_id['cent']['words']
           if 'g2' in (w.get('videoGrades') or [])]
          == ['centenarian'],
          'cent g2 video == centenarian (promoted from added; '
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

    # --- v1.12.0 Batch 6 suffix video words: dictionary-only ---
    print('== Batch 6 suffix video words (dictionary-only) ==')
    notes.append('Batch 6 suffix video words verified against dictionaries '
                 'only (no scripts/ASR exist yet for the Gemini-selected ones; '
                 'the -tion/-able video words are fixed by the Batch 1 script); '
                 'Eiken-grade re-check is owed at future video production.')
    check([w['word'] for w in by_id['pre2plus-ian']['words'][:3]]
          == ['musician', 'politician', 'historian'],
          'pre2plus-ian video == musician/politician/historian (librarian '
          'dropped: it is the -arian pack video word; historian promoted '
          'from added)')
    check([w['word'] for w in by_id['grade2-ology']['words'][:3]]
          == ['geology', 'ecology', 'psychology'],
          'grade2-ology video == geology/ecology/psychology (biology '
          'dropped: it duplicates pre1-bio; geology promoted from added)')
    check([w['word'] for w in by_id['grade2-tion']['words'][:3]]
          == ['education', 'action', 'decision'],
          'grade2-tion video == education/action/decision (fixed by the '
          'Batch 1 script)')
    check([w['word'] for w in by_id['grade2-able']['words'][:3]]
          == ['comfortable', 'acceptable', 'valuable'],
          'grade2-able video == comfortable/acceptable/valuable (fixed by '
          'the Batch 1 script)')
    for pid, words in RUN_B6_SUF_VIDEO.items():
        p = by_id[pid]
        video = [w for w in p['words'] if w.get('video') is True]
        check([w['word'] for w in video] == words,
              f'{pid}: video words == {words}')
        check(len(video) == len(words), f'{pid}: {len(words)} video words flagged')
        check(all(w.get('picto') and picto_ok(w['picto']) for w in video),
              f'{pid}: video pictograms exist')

    # --- v1.17.0 1級 prefix video words: dictionary-only ---
    print('== 1級 prefix video words (dictionary-only) ==')
    notes.append('1級 prefix video words verified against dictionaries '
                 'only (no scripts/ASR exist yet for the Gemini-selected ones); '
                 'Eiken-grade re-check is owed at future video production.')
    check([w['word'] for w in by_id['astro']['words'][:3]]
          == ['astrophysics', 'astrobiology', 'astronomy'],
          'astro video == astrophysics/astrobiology/astronomy (asteroid '
          'dropped: it duplicates pre1-oid; astronomy promoted from added)')
    check([w['word'] for w in by_id['eco']['words'][:3]]
          == ['ecosystem', 'ecotourism', 'eco-friendly'],
          'eco video == ecosystem/ecotourism/eco-friendly (ecology '
          'dropped: it duplicates grade2-ology; eco-friendly promoted '
          'from added)')
    check([w['word'] for w in by_id['hydro']['words'][:3]]
          == ['hydroelectric', 'hydraulic', 'hydrogen'],
          'hydro video == hydroelectric/hydraulic/hydrogen (hydrology '
          'dropped: it duplicates grade2-ology; hydrogen promoted from '
          'added)')
    check([w['word'] for w in by_id['ideo']['words'][:3]]
          == ['ideology', 'ideologue', 'ideal'],
          'ideo video == ideology/ideologue/ideal (idealism dropped: it '
          'duplicates grade2-ism; ideal promoted from added)')
    check([w['word'] for w in by_id['patho']['words'][:3]]
          == ['pathogen', 'pathological', 'pathologist'],
          'patho video == pathogen/pathological/pathologist (pathology '
          'dropped: it duplicates grade2-ology; pathologist promoted '
          'from added)')
    check([w['word'] for w in by_id['socio']['words'][:3]]
          == ['sociopath', 'socioeconomic', 'sociologist'],
          'socio video == sociopath/socioeconomic/sociologist (sociology '
          'dropped: it duplicates grade2-ology; sociologist promoted '
          'from added)')
    for pid, words in RUN_G1_VIDEO.items():
        p = by_id[pid]
        video = [w for w in p['words'] if w.get('video') is True]
        check([w['word'] for w in video] == words,
              f'{pid}: video words == {words}')
        check(len(video) == len(words), f'{pid}: {len(words)} video words flagged')
        check(all(w.get('picto') and picto_ok(w['picto']) for w in video),
              f'{pid}: video pictograms exist')

    # --- v1.18.0 Batch 8 video words: dictionary-only + promotions ---
    print('== Batch 8 video words (dictionary-only + promotions) ==')
    notes.append('Batch 8 video words verified against dictionaries only '
                 '(no scripts/ASR exist yet); Eiken-grade re-check is owed '
                 'at future video production. Five video words duplicate '
                 'existing packs by brief instruction and are kept: '
                 'transport (pre2-trans), export (pre2-ex), project (pro), '
                 'dictionary (pre2plus-ary video), benevolence '
                 '(pre2plus-bene added).')
    for pid, words in RUN_B8_VIDEO.items():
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
