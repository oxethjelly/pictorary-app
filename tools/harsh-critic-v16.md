# Harsh critic — v1.6.0 star removal (2026-12-23)

Critic's job: attack the removal. Verdicts below; anything marked ACCEPT is
a considered trade-off, not an oversight.

## 1. Home organization: chain order, no map
Home is now two kind sections (接頭辞 / 接尾辞) in chain order. The grade
headings were the only "map" of the home; without them a learner hunting
for a specific prefix (e.g. trans-) must scroll 27 cards in an order they
don't know, and there is no search. Alphabetical would fix lookup but
scatter the teaching sequence (the compilation chapter order / rotation
order the lessons follow).
- Verdict: ACCEPT. The daily entry point is the 「今日の3分」 button, not
  browsing; chain order is the teaching sequence, and alphabetical was
  never requested. If the user wants alphabetical later, that's a
  separate decision — do not add it unasked.

## 2. GRADE3_COMPILATION hardcoded in app.js
The 3級-compilation playlist rule used to read pack.stars; it now reads a
hardcoded set of 17 pack ids in app.js. That duplicates knowledge that
used to live in data — a future maintainer adding a 3級 pack must edit
app.js or the playlist link silently won't appear.
- Verdict: ACCEPT. 3級 is closed (7 prefixes + 10 suffixes all exist),
  so the set cannot drift. The comment above it says so. If a new grade
  ever needs a compilation link, the rule must be revisited then.

## 3. meta.gradeLabel "英検3級・準2級" still in data.json
A strict reading of "no grade anywhere" would flag it. It is dataset
provenance (which grades' words the dataset covers), never rendered, and
verify_data.py still asserts it. The E2E no-grade-label checks cover only
the rendered UI.
- Verdict: ACCEPT, with a note. Removing it would also remove the only
  record of the dataset's coverage. If the user wants zero grade mentions
  even in data, that's a further decision — not taken unilaterally.

## 4. The inter- pictogram draws a star
The inter- pictogram is a star between two flags ("between"). It is
pictogram art, not a ★ character and not a rating — but a user could
momentarily read it as a star. Same shape appears in the app home,
word pages, and cards.
- Verdict: ACCEPT. Redrawing the pictogram would change the teaching
  image for a phantom problem; in context (between flags) it reads as
  "between", not as a difficulty mark.

## 5. Pre2 cards: empty top band
Removing the badge leaves ~85px of empty navy above the root chip
(bottom margin ~55px). Slightly top-heavy. Shifting the tree up would
have rebalanced it but would violate "keep layout identical".
- Verdict: ACCEPT. Eye-checked: plain navy, clean, nothing broken.
  The band is invisible as a defect at normal viewing distance.

## 6. Leftover names: community_cards_stars.py, drafts file v2
The card script keeps its "stars" filename and the drafts file keeps its
"-v2" filename while its title now says v3. Both are internal names kept
to avoid breaking references; both docstrings/headers explain the state.
- Verdict: ACCEPT. Renaming would break the parent's paths.

## 7. MASTER-PREFIX-LIST.md still uses ★ as a marker
★ there means "implemented" (completion), not difficulty, and the doc
defines it. It is an internal planning doc, never user-facing.
- Verdict: ACCEPT, flagged. If it ever confuses a future build
  coordinator, swap ★ for ✓ in that doc. Not changed now: out of scope
  and a different semantic from the removed difficulty stars.

## 8. Card-Shorts pilot still has stars (out of scope)
`card_shorts_pilot_inter_v1.py` (STARS = 1, stars_row) and its spec still
carry the star system, and the pilot mp4 renders them. The format is a
local one-off test; the user decided it does NOT go to batch production.
- Verdict: ACCEPT, flagged. If the pilot is ever revived, the star row
  must be removed first. Not rebuilt now.

## 9. What was actually verified
- verify_data.py: 13,743 checks, ALL PASSED (no stars field anywhere,
  49 packs / 1053 words, v1.5.0 comparison ignoring stars).
- E2E: ALL PASSED (desktop + mobile 390px, 0 overflow, 0 console errors;
  no-star checks on home, prefix, suffix, word, quiz, settings).
- Cards: pixel-diff — v4 vs v3 differs ONLY in the badge band
  (x 494–586, y 14–66) on all 7; v4 vs v2 ONLY in mark rows (y 443–466);
  pre2 v2 vs v1 ONLY in the badge band (x 472–608, y 14–66) on all 20.
- Eye: home desktop + mobile, prefix pre2-co, word helpful, card co- v2,
  card inter- v4 — all clean, no stars, corpus marks intact.
- No Gemini review pack made (not instructed for this change; the change
  is mechanical removal, verified by program + eye + pixel-diff).
