# Harsh-critic review — Pictorary v1.3.0 (corpus enrichment + star display)

Date: 2026-12-22. Reviewer role: harsh critic. Scope: data.json enrichment
(CEFR-J + NGSL), word-page corpus mark, star display replacing all Eiken
grade labels, community cards (see §4).

## 1. What was checked
- tools/enrich_corpus.py + its --check report vs tools/verify_data.py
  (7,414 OK checks, 0 failures, exit 0).
- tools/e2e_check.mjs (full run, ALL PASSED) + eye check of screenshots
  01-home-desktop, 03-word-coworker, 03b-word-cooperate,
  03c-word-international, 07-home-mobile, 09-word-mobile.
- Grep of index.html/app.js/styles.css for rendered grade-label strings.

## 2. Findings

### MUST-FIX (found and fixed during the review)
1. `renderPrefix` pre2 video card still said 「準2級のショート動画は…」 —
   user-visible grade text missed in the first pass. Fixed to
   「ショート動画はこちらのリストにまとめています。」. Lesson: the
   E2E grade-text sweep (`/(英検|3級|準2級)/`) is what caught the
   remaining instances; the sweep now runs on home, both prefix pages,
   three word pages, quiz Q1, quiz result, settings, and mobile word page.
2. `verify_data.py` meta check initially failed (popped `version` before
   the set comparison). Test bug, not data bug; fixed and re-run green.
3. E2E navigation: word pages have no home button — the new
   international section first tried to click a non-existent home /
   prefix button. Fixed by routing via the page's own back button.
   No app change needed; the app never promised a home button on word
   pages.

### Minor (accepted, not fixed)
4. The legend says ★5 is the hardest, but the app currently has only
   ★1/★2 packs. The wording is the user's own example and the mapping
   is forward-looking (★3–★5 exist in the design); a user seeing only
   ★1/★2 may wonder where ★3–★5 are. Acceptable — the legend's job is
   to explain the scale, and future grades will fill it.
5. Two different "level" systems sit on the same word page: difficulty
   stars (★1/★2) and the CEFR level (A2/B2) inside the corpus mark.
   A learner could conflate "★2 pack" with "B2". Mitigated: the legend
   defines stars as difficulty, and the CEFR level is never shown with
   a star. No change.
6. The corpus mark itself ("頻度 高 · A2") has no on-page explanation;
   the full source/rule text lives only in Settings. The mark is meant
   to be compact; a word-page footnote would add clutter. Acceptable.
7. Coverage is honestly low (376/561 in neither list) and the UI shows
   nothing for those words — by design, per the brief. The "no mark"
   state is indistinguishable from "data missing", but inventing a
   mark would be worse. Acceptable; the Settings note states the
   coverage numbers.

### Checked and clean
8. Enrichment join is exact case-insensitive match only; no invented
   values. Lowest-CEFR-level rule applied (573 multi-level headwords
   in the source; verified in the join). No 低 band invented.
9. Every non-corpus field is byte-identical to v1.2.0 (verified
   programmatically against tools/data-v1.2.0.json, all 27 prefixes);
   meta identical except version + corpusNote.
10. No grade-label text remains in any rendered UI (grep + E2E sweep on
    8 screens). Remaining occurrences are code comments only, which
    document the star mapping. meta.gradeLabel / meta.source are no
    longer rendered anywhere (settings now shows the generic出典 line
    + corpusNote).
11. Quiz logic, routing, progress storage, grade grouping untouched
    (E2E quiz/persistence/import-export checks all still pass).
12. Mobile 390px: no horizontal overflow on home, prefix, or word
    pages (with and without the mark).

## 3. Verdict
**使える (usable after the fixes in §2, all applied and re-verified).**
verify_data 7,414/7,414 passed; E2E ALL PASSED; eye check clean on
desktop + mobile. No blocking issue remains in the app.

## 4. Community cards (separate work, same release)
- All 27 cards rebuilt with the corpus mark (see
  ~/workspace/goals/youtube/work/community_cards_stars.py, v1.3.0
  section); eye-checked via contact sheet (see §5 of the task report).
- Grade3 v3 cards keep the v2 artwork + star badge; the mark is drawn
  under each video word's meaning. Pre2 v1 cards were rebuilt with a
  tightened layout (picto max_h 76→64 in the added grid) to fit the
  mark without overlap.

## 5. Open items (not blockers)
- The printed textbook confirmation for 「どうもうな／どう猛な」
  (Treasure Hunt U10) is still owed — unrelated to this release.
- When 準2級プラス / 2級 packs arrive, gradeStars() needs the new
  mapping (currently hardcoded 1 for 3級, 2 for pre2); the comment
  records the full mapping.
