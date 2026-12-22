# Harsh-critic review — Pictorary v1.2.0 (2026-12-22)

Reviewer stance: assume something is wrong; find it. Verdict: **ship it** —
no blocking issue found. Non-blocking notes below.

## Data (data.json v1.2.0, 561 words: 148 3級 + 413 準2級)

- [x] 3級 7 prefixes byte-identical to v1.1.0 (verify_data.py compares
      whole prefix dicts; ALL CHECKS PASSED, 3,450 OKs).
- [x] 413 new words: every word/meaning verified against online
      dictionaries before the build; 21 dropped + 19 fixed (see
      build_v12.py DROPS/FIXES).
- [x] Every word has >= 1 example; every example contains its word or a
      documented inflected form (mislead→misled, misunderstand→
      misunderstood, withdraw→withdrew, transmute→transmuting).
- [x] No duplicate words/meanings inside any prefix (quiz choices stay distinct).
- [x] `word.video` on exactly the first 3 per prefix, except pre2-en /
      pre2-extra / pre2-with with exactly 2.
- [x] poster/train replacements verified: post video ==
      postpone/postgame/postwar; trans video == transfer/translate/transport.
- [x] Next chains: 3級 inter→…→up→null untouched; pre2
      co→de→en→ex→extra→mis→with→inter→micro→mono→multi→non→post→
      pro→semi→sub→tele→trans→tri→uni→null.
- Criticisms (non-blocking):
  - run2/run3 video words are dictionary-only (no scripts/ASR exist yet)
    and Gemini marked them 条件付き on Eiken grade. The app does not claim
    a grade for them (the user relaxed the grade rule), but the grade
    re-check is still owed at future video production. Recorded in
    meta.verifyNote and in the final report. Accept — the app's contract
    is "real word, correct meaning", which is verified.
  - 5 run1 video-word `how` phrases differ from the v3 scripts'
    分解図 how (depart, encourage, decrease, destroy, envelope). In each
    case the data how is built from the parts (the app's how format)
    while the script paraphrases; verify_data.py checks each against its
    documented divergence. Accept.
  - 3 run1 v3 scripts' 次動画 sections are stale (extra: 未定; mis names
    co-/con-; with names mis-) — they reflect the older video order, not
    the data chain. Documented in verify_data.py; the chain is
    authoritative. Accept.
  - `meta.grade` is still "3" while the app now covers 3級・準2級.
    Nothing reads `meta.grade` (only `gradeLabel` is used), so it is
    cosmetic. Accept; do not invent a new schema value without a spec.
  - Register / part of speech are never marked (same as v1.1.0).
    `downer`-class informality does not apply to the new words; the
    loosest are `trivial` (adjective used as a noun-ish headword) and
    `extra` (adjective/adverb/noun). The app never claims a part of
    speech. Accept.
  - `extra` has a single-part decomposition and how=None; `within` has
    how=None. Both are honest (the with- script itself says 無理に分解
    しない). Accept.

## Pictograms (405 new PNGs: 367 word drawings + 18 run1 video words
## from the v3 module + 20 prefix thumbnails; 28 reuse 3級 PNGs)

- Eye check: 7 contact sheets, all 433 tiles read at 200px. 17 fixed
  after review (enact, extract, exhume, miscalculate, mishear,
  microchip, monosyllable, monogram, nonrenewable, nonpayment,
  postgame, semiconductor, telegraph, telekinesis, transfer,
  transform, withdraw — mostly same-prefix near-duplicates and
  house-like `V.box` readings). All 17 re-rendered and re-checked.
- Sharpest remaining criticism: in multi-, three fig3 pictograms are
  close — multicultural (3 figures), multigenerational (3 figures,
  varied heights), multitude (3 figures + dots). A quiz picto question
  for one of them could be read as another. The differences exist
  (heights, dots) and the word list shows the meaning next to every
  pictogram on word pages; the quiz prompt is a single pictogram, so
  the risk is real but small. Non-blocking; if a student reports
  confusion, redraw multitude first (crowd + dots is the weakest cue).
- Remaining weak-but-acceptable (word + meaning text sits next to every
  pictogram in the app, so 80% readability is enough):
  - `collect` (house + coins), `compact` (car + ring), `decline`
    (downward slope), `debug` (bug reads snowman-ish),
    `extracurricular` (book + dot), `microeconomy` (coin + diagonal),
    `multidimensional` (house + square), `telescope` (diagonal tube),
    `interplay` (sun + ring; 3級 reuse, already live).
  - Near-duplicates across different prefixes do not affect the quiz
    (quiz choices come from one prefix): postnuptial vs intermarriage
    (rings + heart), propose vs semi-precious (ring + star).
- No pictogram misleads (none shows the wrong meaning). No word was
  dropped for being unpicturable — all 413 got a readable picture.

## UI (app.js / styles.css / index.html)

- [x] Home: 27 cards grouped under 英検3級 / 英検準2級 headings;
      27 thumbnails load; counts dynamic (0/561, 0/23 … 0/5).
- [x] Prefix pages: pre2-co 23 rows / 3 badges, pre2-en 22 rows /
      2 badges; pre2 video card links only the vocab playlist;
      3級 video card still links both playlists.
- [x] Word pages: `w.examples` only; video badge on video words only.
- [x] Quiz: 6 questions sampled from all words, 4 choices each, 6-point
      scoring kept; alt text does not leak answers.
- [x] E2E ALL PASSED (102 checks: home → pre2-co / pre2-en / inter →
      word ×2 → quiz 6Q on pre2-co → result 5/6 → reload persistence →
      settings import/export → mobile 390px).
- [x] Mobile 390px: no overflow on home / pre2-uni prefix / word page.
- Criticisms (non-blocking):
  - Settings "出典" shows the full meta.source sentence (long). It is
    the accurate source text; settings is the right place for it. Accept.
  - `tools/data-v1.1.0.json` (v1.1.0 reference for verify_data.py) ships
    as a public static file. It contains no secrets. Accept.
  - e2e-shots/ and contact-sheet-v12/ are verification artifacts and are
    NOT committed.
  - The "今日の3分" recommendation now picks across all 27 prefixes;
    a 3級-only learner may be routed to a 準2級 prefix. That is the
    intended behaviour for the combined app (progress is per prefix).
    Accept.

## Push

- Local git repo exists (created for v1.1.0). Commit with author
  oxethjelly, path-specified adds only; push via push-pictorary.py
  after a remote-HEAD check; verify production after the push.
