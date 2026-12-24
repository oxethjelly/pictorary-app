# Harsh critic — v1.10.0 Batch 5 (2026-12-24)

Critic's job: attack the Batch 5 build (23 準1級 prefix packs,
386 words). Verdicts below; anything marked ACCEPT is a considered
trade-off, not an oversight.

## 1. 51 of 69 video words carry a "条件付き" note (grade unconfirmed)

51 of the 69 video words carry a 条件付き note because no dictionary
confirms them at 準1級 level. 12 video words are CEFR-J-confirmed at
B1/B2 (ambiguous, ambiguity, architect, bewilder, catastrophe,
catalyst, dilemma, dioxide, intravenous, pandemic, foresee,
forecast); 4 of those 12 still record a source disagreement in their
note (bewilder, catastrophe, catalyst, dilemma: CEFR-J says B2, the
v3/v4 scripts' FACTS say C1 — the note honestly refuses to pick a
side). 6 video words have neither a CEFR level nor a 条件付き note
(heterosexual, homosexual, retrospective, foreshadow, biodiversity,
biodegradable); 4 of those 6 cite C1 from other sources in their
notes, and heterosexual/homosexual rest on Gemini's say-so alone
(their non-conditional status has no citable root in the PDF).
If the grade check later fails, the videos built from these words
need rework — the app is lending credibility to words whose grade is
unverified.
- Verdict: ACCEPT, per the established handling (Batch 1 v1.2.0
  run2/run3, Batch 2 v1.5.0, Batch 3 v1.7.0, Batch 4 v1.8.0). The app
  verifies only that the word is real, the decomposition is
  transparent and the base is a basic word; every conditional word
  carries the note, and grade re-check is owed at video production.
  Nothing here claims a grade the data does not support. The
  alternative — dropping 51 words — would gut the packs. The
  C1-citing notes (retrospective, foreshadow, biodiversity,
  biodegradable) are honest about their sources; heterosexual and
  homosexual are the thinnest two, and their grade should be the
  first thing checked at video production.

## 2. Weak pictograms for abstract / technical words

Several pictograms are symbolic at best: intramolecular and
macromolecule were near-empty on first render (a helper-argument bug
— see §9 — now fixed and re-checked), supradural is a circle with a
dot, suprasellar a bowl shape, supraspinal dots + an arrow,
supranasal a triangle, megaton a white ball, neomycin a bottle with
a red X (which reads as "don't take it"), pseudocyesis a person with
a ring, retromingent a person with a drop, forearm a matchstick-like
shape, forefinger an oval with lines. A learner relying on the
picture alone would not get the meaning. The hexagram pictogram is
two overlapping triangles — literally a six-pointed star shape.
- Verdict: ACCEPT, with the weak ones recorded (see §9). The picture
  is one of three cues (word + decomposition + example); Batches 1–4
  set the same bar for abstract words (e.g. abolish, euphemism,
  malignant, irregular). All 409 tiles were eye-checked on the
  contact sheets: after the three fixes in §9, none is empty, broken,
  or misleading in a way that teaches a wrong meaning. The hexagram
  is the word's own shape (a six-pointed star figure), not a
  difficulty star — the v1.6.0 star removal was about ★ ratings, and
  no ★/☆ character or star-rating element exists anywhere in the
  app. Redrawing the weakest few is a polish task, not a blocker.

## 3. gradeLabel changed to '英検3級・準2級・準2級プラス・2級・準1級'

The dataset now claims a new grade in its provenance label. If any UI
ever renders gradeLabel, a grade label appears in the app — which the
v1.6.0 star removal was trying to keep out.
- Verdict: ACCEPT. app.js never reads gradeLabel (verified by grep);
  the E2E no-grade-label regex checks pass on every visited screen
  including the new packs. The label is the honest provenance record
  (which grades' words the dataset covers), exactly the reason the
  v1.7.0 and v1.8.0 critics kept it. If the user wants zero grade
  mentions even in data, that's a further decision — not taken
  unilaterally.

## 4. The task text and the state file had wrong 5A/5D video words

The task text said dys- video is dyslexia・dyspepsia・dysfunction;
the PDF's JSON video is dysfunction・dyslexia・dystopia (dyspepsia is
added) — the state file repeats the wrong three. The task text also
said fore-/bio- video is 2 words only and "変更不可", while the v4
scripts (2026-12-23, user decision 2026-12-23 21:34 "3語に減らさない")
already have 3 words each. The state file has no 5D completion record
at all (the PDF/txt exist since 2026-12-24 12:42 UTC).
- Verdict: ACCEPT as a process catch, not a data defect. The clean
  JSONs follow the PDF itself and the v4 scripts (dysfunction・
  dyslexia・dystopia; forecast promoted; biomimicry added — see §5),
  the corrections are recorded in tools/batch5-run1-decisions.md,
  tools/batch5-run4-decisions.md and tools/batch5-decisions.md, and
  the state file's 5A/5C/5D entries must be corrected. Lesson (same
  as Batch 3 §5 and Batch 4 §4): never trust a summary; count the
  JSON — and never trust a brief over a newer script.

## 5. fore-/bio- video is 3 words by coordinator decision, not by Gemini

forecast was promoted from added to video and biomimicry was added
from script v4 FACTS — neither came from the Gemini run. biomimicry
is not in any CEFR/NGSL list, has no Oxford Learner's headword, and
its example sentence is newly written by the coordinator (the script
has none). The task text said 2 words, unchangeable.
- Verdict: ACCEPT. The user decision 2026-12-23 21:34 ("3語に
  減らさない", "fore- を forecast 入りで作り直す", bio- 3rd word
  user-specified biomimicry) postdates the brief and outranks it;
  the same call was made for arch-/be-/di- in 5A (brief: 2 words,
  script v4: 3 words). Batch 2 and Batch 4 set the precedent for
  coordinator video swaps (-ity city→electricity, cent-
  centenarian). biomimicry is OED-confirmed (bio- + mimicry, first
  use 1982), its note records the conditional grade and never calls
  it 準1級, and the new example is flagged for cross-check at video
  production. The alternative — video-2 packs contradicting the
  published v4 scripts — would leave the app and the videos
  disagreeing about which words the videos teach.

## 6. 28 words are duplicated across packs (2028 entries, 2000 unique)

Same 28 duplicates as v1.9.0 (1642 entries / 1614 unique). Batch 5
added zero new cross-pack duplicates (verified), but the dataset
still contains e.g. the same word in two packs. The pre1 packs also
re-cover a prefix already covered at another grade (di- already has
a grade2-dia pack; the design is one pack per grade, per
MASTER-PREFIX-LIST.md — the 2級 cent- pack does the same against the
3級 cent pack). fore-/bio- are entirely new prefixes with no
earlier pack.
- Verdict: ACCEPT. Pre-existing condition, unchanged by this batch;
  quizzes are within-pack, so duplicates do not collide. Fixing it
  would mean deleting words from older packs — out of scope here.

## 7. E2E visits only 3 of the 23 new packs

The E2E covers pre1-ambi, pre1-meso (word page) and pre1-bio plus
the ambiguous word page. The other 20 packs are covered only by
verify_data.py's structural checks (counts, video flags, pictogram
existence) and the contact-sheet eye check — no live render check.
The first E2E run also failed 49 checks from the E2E script itself:
a wrong navigation step in the new pre1 section (word pages have no
home button — the script clicked home straight from a word page) and
two stale counts (pre2-with 0/5, left over from the v1.9.0 top-up
that made it 12 words; 1619-word totals in the reload/settings
checks). All three were script bugs, not app bugs; the re-run passed
all 317 checks.
- Verdict: ACCEPT. verify_data.py checks every pack's structure and
  every pictogram file; the E2E's purpose is the app's behaviour, not
  re-rendering all 110 packs. The new-pack screens exercised (first
  pack, second pack via next, capitalized-headword word page, chain
  end) cover the chain logic and the two new mechanics (capitalized
  picto filenames, 7-word pack). Lesson: the E2E script's hardcoded
  counts rot with every version — the v1.9.0 top-up's pre2-with
  change should have updated the E2E then.

## 8. omni-/pan- and macro-/mega- share meanings; be- says "まわりに"

omni- is "すべて" and pan- is "全体／汎-" — nearly the same gloss,
distinguished only by the brief's nuance (omni- = each thing, pan- =
the whole). macro- is "大きい／長い" and mega- is "大きい" — again
nearly identical. The be- pack meaning is "まわりに" per script v4
S1, although be- usually means "〜にする／〜になる" (befriend,
beloved, beware are not "まわりに" words).
- Verdict: ACCEPT. Batch 3 already has identical meanings across
  packs (contra-/counter- both "反対に") and Batch 4 has hemi-/demi-
  both "半分". The omni-/pan- and macro-/mega- distinctions live in
  the words and their pictograms (omni- = all directions / every
  kind, pan- = the whole globe; macro- = a wide view, mega- = a
  towering scale). The be- statement follows the script verbatim
  (Batch 3 precedent: S1 verbatim); the script's "まわりに" covers
  besiege/beside/behead, and the parts display shows the real
  decomposition per word. If the user wants a fuller be- gloss,
  that's a script change first, then a one-line data change.

## 9. Weakest pictograms (recorded, no redraw in this batch)

- intramolecular (near-empty on first render: `_molecule(d, cx, cy,
  4)` passed 4 as the size argument — the molecule drew at 4px;
  fixed to `_molecule(d, cx, cy, 0.8*s, n=4)` and re-rendered),
  macromolecule (same bug in two calls; fixed to `0.9*s` and
  re-rendered), prefix-pre1-mega thumbnail (the `buildings()`
  helper's window details at 0.3*s read as the letters "E E F";
  replaced with plain building silhouettes and re-rendered). All
  three were caught on the contact-sheet eye check, fixed, and
  re-verified by direct image read.
- Remaining weak-but-symbolic tiles: supradural (circle + dot),
  suprasellar (bowl), supraspinal (dots + arrow), supranasal
  (triangle), megaton (white ball), neomycin (bottle + red X),
  pseudocyesis (person + ring), retromingent (person + drop),
  forearm (matchstick-like), forefinger (oval + lines), hexagram
  (two overlapping triangles — the word's own shape, see §2),
  neomort (person on a slab), proto-human (person + drop).
- Verdict: ACCEPT as noted limitations. None teaches a wrong meaning;
  all are symbolic renderings of abstract or technical words, the
  same compromise Batches 1–4 made. The three real defects were
  fixed in this batch, not deferred. Redraws of the merely-weak
  ones, if wanted, are a separate polish batch — not a gate for this
  release. The `_molecule` signature trap (4th positional arg is the
  size, not the count) should be noted for the next batch: always
  pass `n=` by keyword.

## 10. Five example sentences are app-created, not sourced

architect (5A, from script v4 — the script has no example),
ambiguity and catalyst (5A, built from script FACTS collocations),
biomimicry (coordinator-created; the script has no example), plus
the repaired examples (hexachlorophene, megawatt-hour — fixed so the
example contains the headword). They are creations/repairs of
Gemini's or the script's text, not dictionary citations.
- Verdict: ACCEPT, documented. The sentences are simple, natural,
  and contain the headword; the decisions docs flag them for
  cross-check at video production. Same treatment as the 3級 suffix
  run1A app-written examples (v1.4.0), Batch 3's abstract/adapt/
  controversial (v1.7.0) and Batch 4's metaphor/autopsy/pentaglot
  (v1.8.0).

## 11. "supersonic" is super-, not supra-

supersonic is super- + sonic; the pack meaning is "上に／超えて"
(supra-). Keeping it as a supra- video word stretches the pack's
morpheme — a learner could conclude supra- is spelled super-.
- Verdict: ACCEPT. Etymonline confirms super- is a variant form of
  supra- (same root), so it IS a supra- word etymologically, and it
  is the most natural 準1級 supra- word (supranational and
  supramolecular are far more technical). The note records the
  variant-form fact. This is the vice versa case from Batch 4 §11,
  not the isolate case from Batch 3: the word belongs to the prefix
  family, the spelling is the variant. Dropping it would leave
  supra- with 2 video words and no everyday word.

## 12. New pack chain is separate from the grade2 chain

grade2-quadri.next stays null; the pre1 chain starts fresh at
pre1-ambi. A learner finishing grade2-quadri gets no "next" button
to the pre1 packs — the two chains are disconnected in navigation.
- Verdict: ACCEPT. Same as the 3級 chain vs the pre2 chain (up.next
  is null; pre2-co starts a new chain), the pre2 chain vs the
  pre2plus chain, and the pre2plus chain vs the grade2 chain. The
  home page lists all packs in array order, so the new packs are
  reachable from home. Linking the chains would change
  grade2-quadri's established chain end.
