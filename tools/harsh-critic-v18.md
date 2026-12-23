# Harsh critic — v1.8.0 Batch 4 (2026-12-24)

Critic's job: attack the Batch 4 build (18 2級 prefix packs,
252 words). Verdicts below; anything marked ACCEPT is a considered
trade-off, not an oversight.

## 1. 36 of 48 video words are "conditional" (grade unconfirmed)

Only 12 video words are CEFR-confirmed at 2級 level or better
(4A 11, 4B hemisphere 1, 4C 0); the other 36 (4A 9, 4B 17,
4C 9 + centenarian) carry a "条件付き" note because no dictionary
confirms them at 2級 level. If the grade check later fails, the
videos built from these words need rework — the app is lending
credibility to words whose grade is unverified. Two of the 4C
"conditional" words (decade B2, pentagon B2) are actually confirmed
ABOVE 2級 level (B1), which is the opposite problem: they may be
too hard for a 2級 video.
- Verdict: ACCEPT, per the established handling (Batch 1 v1.2.0
  run2/run3, Batch 2 v1.5.0, Batch 3 v1.7.0). The app verifies only
  that the word is real, the decomposition is transparent and the
  base is a basic word; every conditional word carries the note, and
  grade re-check is owed at video production. Nothing here claims a
  grade the data does not support. The alternative — dropping 36
  words — would gut the packs. The B2-confirmed video words are kept
  on the same rule (Batch 3 kept B2 words the same way).

## 2. Weak pictograms for abstract / technical words

Several pictograms are symbolic at best: irregular reads as two
blocks + a red dot, parasite as a white circle + red dot, synthesis
as shapes + a head, hindgut as a C-shape + drop, pentahedron as a
sailboat, demimonde as a person behind bars, autostop as a sun with
a stop sign, hemisection as a split disc, quadrivium as four books.
A learner relying on the picture alone would not get the meaning.
- Verdict: ACCEPT, with the weak ones recorded (see §9). The picture
  is one of three cues (word + decomposition + example); Batches 1–3
  set the same bar for abstract words (e.g. abolish, euphemism,
  malignant). All 270 tiles were eye-checked on the contact sheets:
  none is empty, broken, or misleading in a way that teaches a wrong
  meaning. Redrawing the weakest few is a polish task, not a blocker.

## 3. gradeLabel changed to '英検3級・準2級・準2級プラス・2級'

The dataset now claims a new grade in its provenance label. If any UI
ever renders gradeLabel, a grade label appears in the app — which the
v1.6.0 star removal was trying to keep out.
- Verdict: ACCEPT. app.js never reads gradeLabel (verified by grep);
  the E2E no-grade-label regex checks pass on every visited screen
  including the new packs. The label is the honest provenance record
  (which grades' words the dataset covers), exactly the reason the
  v1.7.0 critic kept it. If the user wants zero grade mentions even in
  data, that's a further decision — not taken unilaterally.

## 4. The driver's state file had wrong 4C video words

expansion-driver-state.md recorded 4C video words as decade・decimal・
decathlon and quadrilateral・quadruple・quadrant; the PDF contains
neither decimal nor quadrant (0 occurrences). The real Gemini output
is decagon and quadruped. The driver copied a wrong summary (probably
from an early or misread response).
- Verdict: ACCEPT as a process catch, not a data defect. The clean
  JSONs follow the PDF itself (decagon・quadruped, verified by grep),
  the correction is recorded in tools/batch4-run3-decisions.md and
  tools/batch4-decisions.md, and the state file's 4C entry must be
  corrected. Lesson (same as Batch 3 §5): never trust a summary;
  count the JSON. The same applies to the 4A conditional count (state
  file said 5, verification found 9).

## 5. cent- video is 1 word (centenarian, promoted from added)

Gemini's 3 cent- video words all duplicate the grade-3 cent pack, so
the coordinator promoted centenarian from added to video. centenarian
is CEFR-J/NGSL-unrecorded and specialist-leaning — a weak video word
for a 2級 video. The pack now has 1 video word where every other pack
has 2–3, and the remaining 2 video words are undecided.
- Verdict: ACCEPT. Batch 2 set the precedent for coordinator video
  swaps (-ity city→electricity, -ery library/factory→gallery/pottery,
  -ance distance→importance). The promotion is documented in the
  decisions doc and in centenarian's note (conditional, remaining 2
  words decided at video production). The alternative — a video-0 pack
  — has no precedent and would leave the 2級 cent video with no
  starting word. centime was considered and rejected (foreign coin
  unit, weaker than centenarian).

## 6. 28 words are duplicated across packs (1619 entries, 1591 unique)

Same 28 duplicates as v1.7.0 (1367 entries / 1339 unique). Batch 4
added zero new cross-pack duplicates (verified), but the dataset still
contains e.g. the same word in two packs. The 2級 cent- pack also
deliberately re-covers the cent- prefix already covered by the 3級
cent pack (different words, same prefix — a design decision in
MASTER-PREFIX-LIST.md: one pack per grade).
- Verdict: ACCEPT. Pre-existing condition, unchanged by this batch;
  quizzes are within-pack, so duplicates do not collide. Fixing it
  would mean deleting words from older packs — out of scope here.

## 7. E2E visits only 4 of the 18 new packs

The E2E covers grade2-in, grade2-cent, grade2-vice (word page) and
grade2-quadri plus the impossible word page. The other 14 packs are
covered only by verify_data.py's structural checks (counts, video
flags, pictogram existence) and the contact-sheet eye check — no live
render check.
- Verdict: ACCEPT. verify_data.py checks every pack's structure and
  every pictogram file; the E2E's purpose is the app's behaviour, not
  re-rendering all 87 packs. The new-pack screens exercised (first
  pack, second pack via next, 1-video pack, hyphenated-picto word,
  chain end) cover the chain logic and the two new mechanics
  (1-video pack, space headwords).

## 8. hemi-/demi- share the pack meaning "半分"; in- label hides variants

hemi- and demi- both mean "半分" with identically-shaped statements;
a learner browsing could think they are the same prefix. The in-
label is "in-" although the pack covers im-/il-/ir- too, while the
syn pack label is "syn-/sym-" with both spellings shown — inconsistent.
- Verdict: ACCEPT. Batch 3 already has identical meanings across packs
  (contra-/counter- both "反対に"). The hemi-/demi- distinction (Greek
  vs Latin/French origin) lives in the brief, and the words make it
  visible (hemisphere vs demigod). The in- variants are visible in the
  parts display (im-/il-/ir-). If the user wants fuller glosses on the
  cards, that's a one-line change later.

## 9. Weakest pictograms (recorded, no redraw in this batch)

- irregular (two blocks + red dot), parasite (white circle + red dot),
  synthesis (shapes + head), hindgut (C-shape + drop), pentahedron
  (sailboat-like), demimonde (person behind bars), autostop (sun +
  stop sign), hemisection (split disc), quadrivium (four books),
  insecure (person + wavy lines), immature (sun + sprout),
  irrelevant (book + fish), diatribe (speech bubble + lightning),
  hemicellulose (framed disc), pentoxide (flask + bubbles),
  quadriphonic (four houses + waves), quadrumanous (person + tree),
  centifolious (flower, generic), decastyle / pentastyle (temple,
  indistinguishable from each other).
- Verdict: ACCEPT as noted limitations. None teaches a wrong meaning;
  all are symbolic renderings of abstract or technical words, the same
  compromise Batches 1–3 made. Redraws, if wanted, are a separate
  polish batch — not a gate for this release.

## 10. Three example sentences are app-repaired, not sourced

metaphor ("\"Life is a journey\" is a common metaphor." — fixed a
duplicated "is"), autopsy ("An autopsy can determine the cause of
death." — fixed a missing object), pentaglot ("They published a
pentaglot Bible." — fixed meaning + example). They are repairs of
Gemini's text, not dictionary citations.
- Verdict: ACCEPT, documented. The sentences are simple, natural, and
  contain the headword; the decisions docs flag them for cross-check
  at video production. Same treatment as the 3級 suffix run1A
  app-written examples (v1.4.0) and Batch 3's abstract/adapt/
  controversial (v1.7.0).

## 11. "vice versa" is a Latin phrase, not a vice- word in the "副-" sense

vice versa means "交代して", not "副-". Keeping it as a vice- video
word stretches the pack's meaning ("代理の／副-") — a learner could
conclude vice- means "the other way round".
- Verdict: ACCEPT. Etymonline confirms vice is the ablative of Latin
  vicis "change, alternation", the same root as vice- "deputy,
  substitute" — it IS a vice- word etymologically, and it is a
  frequent 2級 phrase. The note records the sense gap, and the
  pictogram (two people swapping) shows the meaning. Batch 3's
  isolate (not iso- at all) is the contrast case: vice versa is in,
  isolate was out.

## 12. New pack chain is separate from the pre2plus chain

pre2plus-photo.next stays null; the grade2 chain starts fresh at
grade2-in. A learner finishing pre2plus-photo gets no "next" button
to the grade2 packs — the two chains are disconnected in navigation.
- Verdict: ACCEPT. Same as the 3級 chain vs the pre2 chain (up.next
  is null; pre2-co starts a new chain) and the pre2 chain vs the
  pre2plus chain. The home page lists all packs in array order, so
  the new packs are reachable from home. Linking the chains would
  change pre2plus-photo's established chain end.
