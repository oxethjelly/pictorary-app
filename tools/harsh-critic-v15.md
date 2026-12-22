# Harsh-critic review — Pictorary v1.5.0 (準2級 suffixes, 12 packs)

Date: 2026-12-23. Reviewer role: harsh critic (pre-commit gate).
Verdict: **usable — all valid findings fixed, re-verified.**

## What was checked
- verify_data.py v1.5.0 (full run, 13,729 checks) + verify_suffix_batch2_final.py
  (final data vs tools/batch2-decisions.md) + E2E (e2e_check.mjs, updated for
  v1.5.0: 209 checks) + targeted suffix quiz (e2e_quiz_suf_ive.mjs, 39 checks)
  + eye check of 2 contact sheets (ive-ity-al, ize-ance-ant) + the E2E
  screenshots (home, suf-ive page, electricity word page, mobile 390px
  suf-ive page).
- The 267 new words against the Gemini part files, the decisions doc,
  CEFR-J Wordlist v1.5 and NGSL 1.2. Decomposition re-run on the FINAL
  data with the verify_suffix_batch2.py decomp checker.

## Findings and fixes (all applied before commit)
1. **★2 suffix packs showed the 3級 compilation playlist — REAL BUG,
   CAUGHT BY THE CRITIC.** `app.js` renderPrefix chose the video card by
   `isPre2(p)` (id starts with `pre2-`), so the 12 new ★2 suffix packs
   showed the 「まとめ長編プレイリスト」 link — but DATA.playlists.grade3
   is the 3級 compilation playlist, not a 準2級 one. A student on suf-ive
   was sent to 3級 content. Fixed: the vocab-only card is now shown when
   `isPre2(p) || packStars(p) === 2`; the 3級 card is unchanged for ★1
   packs (3級 prefixes + 3級 suffixes). E2E updated to assert the new
   behaviour (no まとめ長編 link on suf-ive, vocab link present).
   Note: when a 準2級 compilation playlist exists, the card should link
   it — recorded in the app.js comment, not done here.
2. **E2E harness served a stale app.js across runs — TEST BUG, FIXED.**
   After the fix in (1), the E2E still failed the new check: Chrome's
   heuristic cache kept the pre-fix app.js (python http.server sends no
   Cache-Control, profile dir persists). Fixed the harness: both E2E
   scripts now send `Network.setCacheDisabled`. Lesson: any future
   app.js/data.json change must be re-verified with the cache disabled,
   or the "fix verified" claim is worthless.
3. **how-target ≠ meaning in 15 new entries — INVESTIGATED, NOT A
   DEFECT.** e.g. cultural 「文化の」→「文化的な」 vs meaning 「文化の」,
   tropical 「熱帯の」→「熱帯地方の」, fertilize 「肥沃にする」→
   「肥料をやる」. The same looseness exists in 183 of the 786 old
   entries: `how` is a bridge paraphrase, not required to land on the
   exact meaning string. Forcing equality would create tautologies
   (「文化の」→「文化の」) or new glosses, violating the no-new-content
   rule. No fix.
4. **Decomposition still fails for 3 words — DOCUMENTED KEPT EXCEPTIONS.**
   chance (cadere + -ance), balance (bilanx + -ance), worship (worth +
   -ship) do not build from their parts. All three are explicitly KEPT
   in batch2-decisions.md as etymological decompositions (Latin
   cadentia / bilanx, Old English weorþscipe th→sh). No fix.
5. **Bottle-family pictograms look alike — NOTED, NO REDRAW.**
   deodorant / detergent / coolant / solvent / sterilize all use a blue
   bottle with small distinguishing marks (bubbles, waves, drop, red X).
   In the quiz the picto is shown with 4 text choices and the marks are
   visible at quiz size; the word + meaning are always shown next to
   the picture elsewhere. Same acceptance as v1.4.0's -ish colour words.
   No redraw (also per task instruction: pictograms are done).
6. **'manual' meaning 「手の」 is terse — NOT CHANGED.** The example
   ("It requires manual work.") supports 「手動の」 better, but the
   meaning is Gemini's dictionary-verified entry and
   batch2-decisions.md (authoritative) does not list it as a fix.
   Changing it would be new editorial content beyond the approved doc.
   Watch item for a future batch, not a v1.5.0 fix.

## Accepted risks (documented, not fixed)
7. **B1/B2・CEFR-unrecorded video words.** Same handling as v1.2.0
   run2/run3 and v1.4.0 run1B: bases are A1/A2 basic words, the
   base+suffix type is transparent, grade re-check is owed at future
   video production. The app never claims these are 準2級 words —
   packs show ★2 difficulty only, no grade label.
8. **75 of the 267 new words are in neither corpus list** (CEFR-J nor
   NGSL). They show no frequency/level mark — blank, never padded.
   Correct per the standing rule. (New-pack coverage: CEFR 181, NGSL
   125, both 114, neither 75.)
9. **-ify/-ate inflected-form examples kept as natural English.**
   12 examples use an inflected form or plural (purifies, solidified,
   magnifies, terrified, …, activities). Same as the 4 existing
   data.json entries (misunderstand/mislead/withdraw/transmute);
   recorded in WORD_FORM_EXCEPTIONS in verify_data.py.
10. **Quiz samples 6 of ~23 words per pack.** Inherent to the 6-question
    quiz design; the structural checks in verify_data.py cover every
    word. The targeted suf-ive quiz ran 6/6.
11. **verify_suffix_batch2.py (raw pre-build check) still reports its
    16 failures.** Expected: it checks the raw Gemini files before the
    build. The final-data counterpart
    (verify_suffix_batch2_final.py) passes all checks; the raw script
    is superseded, not broken.

## Numbers (final)
- 1053 words (786 + 267), 143 video, 49 packs (27 prefix + 22 suffix).
- verify_data.py v1.5.0: ALL CHECKS PASSED (13,729 checks).
- verify_suffix_batch2_final.py: ALL CHECKS PASSED.
- E2E: ALL PASSED (209 checks, incl. new suffix page/word page/mobile
  checks, 0 console errors). Suffix quiz (suf-ive): 6/6, stars ★★☆☆☆,
  best saved, 0 errors.
- 279 new pictograms (267 words + 12 thumbnails), all eye-checked.
- Drops: city, library, factory, university, translate, concentrate,
  unify, pollute, surmise (9). Fixes: 31 (incl. magnet→magnetic,
  giant→gigantic, finalized→finalize, offensive/security/native
  meanings, 25 parts fixes). Promotions: electricity, gallery, pottery,
  importance (added → video). Moved: distance (video → added).
- Corpus (1053 words): CEFR 523, NGSL 291, both 277, neither 516.
  Video (143): CEFR 116, NGSL 78, both 72, neither 21.
