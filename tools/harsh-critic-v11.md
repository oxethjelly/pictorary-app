# Harsh-critic review — Pictorary v1.1.0 (2026-12-22)

Reviewer stance: assume something is wrong; find it. Verdict: **ship it** —
no blocking issue found. Non-blocking notes below.

## Data (data.json v1.1.0, 148 words)

- [x] 21 video words byte-identical to v1.0.0 (verify_data.py checks all 5
      fields + statement/label/meaning; ALL CHECKS PASSED).
- [x] 127 added words: every word/meaning verified against online
      dictionaries before the build; 6 dropped + 1 duplicate removed.
- [x] Every word has >= 1 example; every example contains its word
      (case-insensitive check).
- [x] No duplicate words/meanings inside any prefix (quiz choices stay distinct).
- [x] `prefix.examples` gone; `word.video` on exactly the first 3 per prefix.
- Criticisms (non-blocking):
  - `downer` is informal/slang ("気落ちさせるもの"). Real word (MW), but
    the app never marks register. Same is true of v1.0.0 words (e.g. `upset`).
    Accept: the app is not a video; no register claim is made.
  - `upstage` / `downstage`-family words are adverbs/adjectives; the app
    never marks part of speech (same as v1.0.0). Accept.
  - `cent` (the coin) and `century` (video word) sit in the same prefix;
    meanings differ ("セント" vs "世紀"). Accept.
  - The 7 missingExamples (international/download/alive/underline/produce/
    centimeter/upset) are Gemini-sourced, not from the video scripts.
    They are verified only by Method A3 (card match) for the 2 script cards;
    the 3rd word's example is checked for word-presence only. This matches
    the v1.0.0 verification level (the same 7 sentences shipped in v1.0.0
    via prefix.examples). Accept.

## Pictograms (128 new: 127 words + prefix-a)

- Eye check: 2 contact sheets, all 128 tiles read. 4 fixed after review
  (downcast, ashamed, underpass, undercut — NAVY-on-navy invisibility
  and misplaced blush dots).
- Remaining weak-but-acceptable (word + meaning text sits next to every
  pictogram in the app, so 80% readability is enough):
  - `downwind` (waves + down arrow), `downdraft` (abstract building),
    `intercity` (small buildings), `upstroke` (abstract brush),
    `underfoot` (shoes read as ovals).
  - `pro-` home thumbnail is small at 64px (flag + arrow survive) —
    already rated △/acceptable in the phase-1 plan.
- No pictogram misleads (none shows the wrong meaning). No word was
  dropped for being unpicturable — all 127 got a readable picture.

## UI (app.js / styles.css / index.html)

- [x] Home: 7 thumbnails load; counts dynamic (0/148, 0/23 … 0/15).
- [x] Prefix pages: 23/20/22/22/23/15/23 rows; exactly 3 video badges each.
- [x] Word pages: `w.examples` only; video badge on video words only.
- [x] Quiz: 6 questions sampled from all words, 4 choices each, 6-point
      scoring kept; alt text does not leak answers.
- [x] E2E ALL PASSED (home → prefix → word ×2 → quiz 6Q → result 5/6 →
      reload persistence → settings import/export → mobile 390px).
- [x] Mobile 390px: no overflow on home / up- prefix / word page; targeted
      check on inter- (longest word `intercontinental` + badge): scrollWidth 390.
- Criticisms (non-blocking):
  - Settings "出典" now shows the full meta.source sentence (long). It is
    the accurate source text; settings is the right place for it. Accept.
  - `tools/data-v1.0.0.json` (v1.0.0 reference for verify_data.py) ships
    as a public static file. It contains no secrets. Accept.
  - e2e-shots/ and contact-sheet-v11/ are verification artifacts and are
    NOT committed.

## Push

- No local git repo existed (initial publish went up via the Git Data API).
  Local repo created for this push: remote HEAD reconstructed from the API
  (commits 832b7e5f → b42938b, SHAs asserted), then one local commit
  (author oxethjelly) with path-specified adds only, replicated to the
  remote via the API with SHA assertion, ref fast-forwarded and verified.
