# Harsh critic — v1.7.0 Batch 3 (2026-12-23)

Critic's job: attack the Batch 3 build (20 準2級プラス prefix packs,
314 words). Verdicts below; anything marked ACCEPT is a considered
trade-off, not an oversight.

## 1. 42 of 55 video words are "conditional" (grade unconfirmed)

Only 13 video words are fixed from v3 scripts (ab/ad/bene/contra/photo)
or CEFR-confirmed; the other 42 (counter/endo/eu 9, hyper–ob 19,
per–ultra 14) carry a "条件付き" note because no dictionary confirms
them at 準2級プラス level. If the grade check later fails, the videos
built from these words need rework — the app is lending credibility
to words whose grade is unverified.
- Verdict: ACCEPT, per the established handling (Batch 1 v1.2.0 run2/run3,
  Batch 2 v1.5.0, v1.4.0 run1B). The app verifies only that the word is
  real, the decomposition is transparent and the base is a basic word;
  every conditional word carries the note, and grade re-check is owed at
  video production. Nothing here claims a grade the data does not support.
  The alternative — dropping 42 words — would gut the packs.

## 2. Weak pictograms for abstract / technical words

Several pictograms are symbolic at best: malignant reads as a red sun,
hypothyroid as a bow tie, contrabass as a ring (banjo/lollipop risk),
endocarp as a boiled egg, photomicrograph as an abstract tube,
pervade as a sun/compass, peristalsis as a box with dots. A learner
relying on the picture alone would not get the meaning.
- Verdict: ACCEPT, with the weak ones recorded (see §9). The picture is
  one of three cues (word + decomposition + example); Batch 1/2 set the
  same bar for abstract words (e.g. abolish, euphemism). All 334 tiles
  were eye-checked on the contact sheets: none is empty, broken, or
  misleading in a way that teaches a wrong meaning. Redrawing the
  weakest few is a polish task, not a blocker.

## 3. gradeLabel changed to '英検3級・準2級・準2級プラス'

The dataset now claims a new grade in its provenance label. If any UI
ever renders gradeLabel, a grade label appears in the app — which the
v1.6.0 star removal was trying to keep out.
- Verdict: ACCEPT. app.js never reads gradeLabel (verified by grep);
  the E2E no-grade-label regex checks pass on every visited screen
  including the new packs. The label is the honest provenance record
  (which grades' words the dataset covers), exactly the reason the
  v1.6.0 critic kept it. If the user wants zero grade mentions even in
  data, that's a further decision — not taken unilaterally.

## 4. Pictogram modules are named picto_v16_* for a v1.7.0 release

The batch was named v16 when it started, before the v1.6.0 star-removal
version was assigned to the build scripts. A future maintainer will
wonder why v16 pictograms ship in v1.7.0.
- Verdict: ACCEPT (cosmetic). Every module's docstring says v1.7.0 /
  Batch 3; the render and contact-sheet scripts match the module names.
  Renaming mid-flight would have risked breaking the five parallel
  drawing subagents' imports. Next batch: name the picto modules after
  the release version (Batch 4 → v18).

## 5. The driver's state file had wrong 3A numbers

expansion-driver-state.md recorded 3A as 90 words (ab- 21, contra- 19,
counter- 10); verification found 91 raw words (ab- has no abnormal/
absorb in the PDF, contra- has 13 not 19, counter- added has 9 not 10).
Gemini's own confirmation table miscounted, and the driver copied it.
- Verdict: ACCEPT as a process catch, not a data defect. The clean JSONs
  are authoritative (95 final words, verified by grep + structure checks),
  the correction is recorded in tools/batch3-run1-decisions.md and
  tools/batch3-decisions.md, and the state file's Batch 3 build entry
  must carry the corrected numbers. Lesson: never trust Gemini's counts;
  count the JSON.

## 6. 28 words are duplicated across packs (1367 entries, 1339 unique)

Same 28 duplicates as v1.6.0 (1053 entries / 1025 unique). Batch 3
added zero new cross-pack duplicates (verified), but the dataset still
contains e.g. the same word in two packs.
- Verdict: ACCEPT. Pre-existing condition, unchanged by this batch;
  quizzes are within-pack, so duplicates do not collide. Fixing it
  would mean deleting words from older packs — out of scope here.

## 7. E2E visits only 2 of the 20 new packs

The E2E covers pre2plus-ab, pre2plus-ad and pre2plus-photo plus the
abnormal word page. The other 17 packs are covered only by
verify_data.py's structural checks (counts, video flags, pictogram
existence) and the contact-sheet eye check — no live render check.
- Verdict: ACCEPT. verify_data.py checks every pack's structure and
  every pictogram file; the E2E's purpose is the app's behaviour, not
  re-rendering all 69 packs. The three new-pack screens exercised
  (first pack, second pack via next, chain end) cover the chain logic.

## 8. counter- and contra- share the pack meaning "反対に"

Two packs have identical meaning strings and identically-shaped
statements. A learner browsing could think they are the same prefix.
- Verdict: ACCEPT. Batch 2 already has identical meanings across packs
  (-ate/-ify/-ize all "〜にする"). The distinction lives in the words
  (counter- = 対抗して, contra- = 反対に) and the brief defines
  counter- as "反対に／対抗して". If the user wants the fuller gloss
  on the counter- card, that's a one-line change later.

## 9. Weakest pictograms (recorded, no redraw in this batch)

- contrabass (ring-like), malignant (red sun), hypothyroid (bow tie),
  endocarp (boiled egg), photomicrograph (abstract tube),
  pervade (sun/compass), peristalsis (box + dots), periphrasis (thin arc),
  maladjustment (door frame), ultralight (white ellipse wing),
  polymer (unexplained white ellipse), ultrasonic (dog looks like cow/sheep),
  ultraviolet (navy sunglasses low contrast on navy), eucalyptus
  (indistinguishable from a generic tree), hyperextend (abstract lines),
  endoscope (tube endpoint unclear), counterattack (thin arrows),
  abhor / abrade / isobar / infraspecific / infrahuman / introversion /
  introspection / isomorphism / isomer / isochromatic (symbolic only).
- Verdict: ACCEPT as noted limitations. None teaches a wrong meaning;
  all are symbolic renderings of abstract or technical words, the same
  compromise Batch 1/2 made. Redraws, if wanted, are a separate polish
  batch — not a gate for this release.

## 10. Three new example sentences are app-written, not sourced

abstract / adapt / controversial have no S5/S6 example in the v3 scripts,
so the verification agent wrote one natural sentence each. They are not
dictionary citations and were not in any script.
- Verdict: ACCEPT, documented. The sentences are simple, natural, and
  contain the headword; the decisions doc flags them for cross-check at
  video production. Same treatment as the 3級 suffix run1A app-written
  examples (v1.4.0).

## 11. "photo-" is a combining form, not a prefix

The brief itself notes photo- is strictly a combining form (Greek
"light"), treated as a prefix in this pack. A purist could object to
calling it a prefix pack.
- Verdict: ACCEPT. The brief explicitly decided this treatment, the
  pack label is "photo-", and the video words (photography, photocopy)
  show the "light" meaning transparently. The note is in the brief, not
  hidden.

## 12. New pack chain is separate from the pre2 chain

pre2-uni.next stays null; the pre2plus chain starts fresh at
pre2plus-ab. A learner finishing pre2-uni gets no "next" button to the
pre2plus packs — the two chains are disconnected in navigation.
- Verdict: ACCEPT. Same as the 3級 chain vs the pre2 chain (up.next is
  null; pre2-co starts a new chain). The home page lists all packs in
  array order, so the new packs are reachable from home. Linking the
  chains would change pre2-uni's established chain end.
