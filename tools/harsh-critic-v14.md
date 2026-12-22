# Harsh-critic review — Pictorary v1.4.0 (3級 suffixes, 10 packs)

Date: 2026-12-22. Reviewer role: harsh critic (pre-commit gate).
Verdict: **usable after the fixes below — all applied, verified.**

## What was checked
- verify_data.py v1.4.0 (full run) + E2E (e2e_check.mjs, updated for
  suffixes) + a targeted suffix-quiz run + eye check of all 5 contact
  sheets + the E2E screenshots (home, suf-ful page, helpful word page,
  mobile 390px suffix page).
- The 225 new words against the Gemini part files, the v3a scripts
  (run1A video words), CEFR-J Wordlist v1.5 and NGSL 1.2.

## Findings and fixes (all applied before commit)
1. **Duplicate meanings inside packs — CAUGHT BY verify_data.py.**
   widen/broaden both 「広げる」; dangerous/hazardous both 「危険な」.
   Fixed: broaden → 「幅広くする」 (parts broad「幅広い」+ 例文
   "Travel broadens your mind." に合う), hazardous → 「危険を伴う」.
   Lesson: verify_suffix_batch1.py's duplicate check missed these
   (it flagged marvelous/fabulous only) — it does not catch
   video-vs-added duplicates. The pack-wide check in verify_data.py
   is the real gate; it caught them. Do not rely on the batch-1
   pre-check alone for future batches.
2. **hazardous example was bad English.** Gemini's "Handle chemicals
   as hazardous." is not idiomatic. Replaced with "This chemical is
   hazardous." / 「この化学薬品は危険を伴う。」.
3. **E2E navigation bug (test-side, not app-side).** The new suffix
   word-page section ended on the word page, whose back button goes
   to the pack page, not home — the next "back home" click failed
   and 37 checks cascaded. Fixed the test (back to suf-ful first),
   re-ran: ALL PASSED.
4. **enrich_corpus_v14.py version guard.** It expected to run on a
   1.3.0 data.json and bump to 1.4.0, but build_v14.py already bumps
   the version. Fixed to accept 1.4.0 and enrich in place. Coverage
   numbers recomputed dynamically (342/166/163/441; video 84/47/45/21)
   and match verify_data.py's expected values exactly.

## Accepted risks (documented, not fixed)
5. **run1B video words are B1/B2, not 3級-level.** -en widen/shorten/
   darken, -ness kindness/happiness/darkness, -ment enjoyment/payment/
   movement are B1/B2 in CEFR-J; -ish childish/foolish/selfish are
   B1/B2 and no A1/A2 -ish word exists at all. Bases are all A1/A2
   basic words, so a 3級 student can learn them from base+suffix.
   Grade re-check is owed at future video production (same handling
   as v1.2.0 run2/run3). The app never claims these are 3級 words —
   packs show ★1 difficulty only, no grade label.
6. **run1A video examples are app-written.** The v3a suffix scripts
   and ASR contain no example cards (unlike the prefix scripts), so
   the 14 run1A video examples are standard dictionary-style
   examples written for the app. Recorded in meta.verifyNote.
7. **65 of the 225 new words are in neither corpus list** (CEFR-J nor
   NGSL). They show no frequency/level mark — blank, never padded.
   Correct per the standing rule.
8. **A few pictograms are abstract in isolation** — boyish (umbrella
   + ring), coldness (asterisk + box), mysterious (house + ring),
   ridiculous (paper plane), tightly (knot reads key-like),
   carefully's "box" reads house-like. All acceptable in context:
   the word + meaning are always shown next to the picture, and the
   quiz shows the picture with 4 text choices. No redraw required.
9. **-ish colour words are near-identical by design** (big colour
   swatch + figure). The colour IS the distinction — that is what
   -ish colour words mean. Acceptable.
10. **Suffix chain is separate from the prefix chain.** up.next stays
    null (3級 prefix chain end) and suf-ous.next is null (suffix
    chain end). The 「つぎ」 button on suf-ous correctly disappears.

## Numbers (final)
- 786 words (561 + 225), 107 video, 37 packs (27 prefix + 10 suffix).
- verify_data.py v1.4.0: ALL CHECKS PASSED.
- E2E: ALL PASSED (incl. new suffix page/word page/mobile checks).
- Suffix quiz (suf-ful): 6/6, stars ★☆☆☆☆, best saved, 0 errors.
- 235 new pictograms (225 words + 10 thumbnails), all eye-checked.
- Drops: grateful, fabulous, English, Spanish (4). Fixes: fulness→
  fullness, helpless, strengthen, lengthen, broaden, hazardous (6).
  Promotions: childish, foolish (ish video).
