# Batch 8 Run 8B — Verification Decisions (準1級 roots: chron- / psych- / mort- / cred- / spir- / tract-)

Verified 2026-12-27. Every word checked directly against dictionaries
(Etymonline, Merriam-Webster, Oxford Learner's, Cambridge, Dictionary.com,
Collins, Wiktionary, Wikipedia, Encyclopedia.com); Gemini's claims were not
trusted. Source: `gemini-grade-roots-run2-pymupdf.txt` (txt JSON authoritative).
Duplicates checked against `data.json` (2,925 words) and within the run.
`data.json` was NOT modified.

## Counts

| prefix | raw video | raw added | final video | final added | final total |
|--------|----------:|----------:|------------:|------------:|------------:|
| chron- | 3 | 20 | 2 | 15 | 17 |
| psych- | 3 | 20 | 2 | 18 | 20 |
| mort- | 3 | 20 | 2 | 17 | 19 |
| cred- | 3 | 20 | 3 | 18 | 21 |
| spir- | 3 | 20 | 3 | 18 | 21 |
| tract- | 3 | 20 | 3 | 17 | 20 |
| **total** | **18** | **120** | **15** | **103** | **118** |

Raw 138 unique words (18 video + 120 added) → final **118 (15 video +
103 added)**. 20 words dropped. (Raw added counts are unique words per pack;
the txt lists each entry twice due to PDF page duplication, and 5 video words
also appear in their pack's added list — see "Video/added overlaps" below.)

CEFR-J check (`tools/cefr-j-wordlist-v1.5.csv`, `tools/ngsl-rank.csv`): of
the 15 kept video words, 5 are B2-confirmed (mortal, mortgage, respiratory,
contract — B2 and NGSL 714 — distract) and **10 are NOT in CEFR-J/NGSL**
(chronic, chronology, psychic, credential, tractor + replacements credible,
credulous, conspire, perspire, psychiatrist) — all marked conditional in
their notes. Grade re-check is owed at video production as usual.

Parsing note: the txt contains each pack JSON twice, with page fragments
interleaved. 9 entries were unparseable in one copy (asynchronous,
psychology, psychedelic, mortality, mortmain, credential, conspiracy,
contractor, abstract) — all recovered complete from the other copy.
3 entries had differing copies (incredulity, recredit, conspire) — the
complete/correct copy was used: incredulity's first copy lacked example +
grades and wrongly carried videoGrades; recredit's first copy carried
incredulity's example sentence ("He shook his head in incredulity.");
conspire's first copy lacked the replacement note.

## Video-word changes

Three video words DROPPED as data.json duplicates (see DROPS). **No
promotion made.** Candidates are listed under "Open items for the
coordinator".

- chron-: chronic, chronology kept; synchronize DROPPED.
- psych-: psychic, psychiatrist kept; psychology DROPPED.
- mort-: mortal, mortgage kept; immortal DROPPED.
- cred-: credible, credulous, credential kept (all three).
- spir-: respiratory, conspire, perspire kept (all three).
- tract-: tractor, contract, distract kept (all three).

## DROPS (20)

### Duplicates against data.json (12)

1. **synchronize** (chron video) — already in pack `grade2-syn` (added,
   g2). Also appears in the chron added list (dropped there too).
2. **psychology** (psych video) — already in pack `grade2-ology` (video,
   g2, videoGrades g2).
3. **immortal** (mort video) — already in pack `grade2-in` (added, g2).
4. **anachronism** (chron added) — already in pack `grade2-ana` (added, g2).
5. **monochrome** (chron added) — already in pack `pre2-mono` (added,
   pre2). Also the wrong root: chrom- "色", not chron- "時間".
6. **diachronic** (chron added) — already in pack `grade2-dia` (added, g2).
7. **psychopath** (psych added) — already in pack `patho` (added, g1).
8. **psychologist** (psych added) — already in pack `grade2-ist` (added, g2).
9. **postmortem** (mort added) — already in pack `pre2-post` (added, pre2).
10. **conspiracy** (spir added) — already in pack `pre2plus-acy` (added,
    pre2plus).
11. **subtract** (tract added) — already in pack `pre2-sub` (added, pre2).
12. **abstract** (tract added) — already in pack `pre2plus-ab` (video,
    pre2plus).

### False etymology (3) — same type as Batch 4 diurnal / epic

13. **morgue** (mort added) — NOT mort- derived. Etymonline: from French
    *morgue* "haughtiness, solemn look" < Old French *morguer* "look
    solemnly" < Vulgar Latin *\*murricare* "make a face" < *\*murrum*
    "muzzle". The Paris building name, not "death".
14. **spiraled** (spir added) — spiral is Latin *spira* "coil" < Greek
    *speira* "a winding, a coil", NOT *spirare* "to breathe". Etymonline
    confirmed. The source note already flagged this.
15. **entracte** (tract added) — French *entr'acte* = *entre* "between" +
    *acte* "act". The "tract" is coincidental (from *acte*, not *tract-*).
    Dictionary.com / Oxford confirmed. Gemini's parts (entre- + tract-) and
    how ("間に引かれる幕") are wrong.

### Hyphen compounds — not dictionary headwords (2)

16. **chronicle-like** (chron added) — hyphenated compound, no headword.
17. **credulity-based** (cred added) — hyphenated compound, no headword.

### No dictionary headword (1)

18. **chronometered** (chron added) — no MW / Oxford / Cambridge headword.
    Only ad-hoc participle use in academic/patent text ("being
    chronometered", "in vivo time of disintegration... (chronometered)").
    Same type as Batch 5 catapulting (participle).

### Obsolete + meaning overlap with a same-pack word (2)

19. **mortalness** (mort added) — Webster 1913 only ("Quality of being
    mortal; mortality"), no modern dictionary entry; its meaning is
    identical to mortality in the same pack, so it would confuse the quiz.
20. **credent** (cred added) — Webster 1913 [R.] / [Obsolete]; no current
    MW headword. Meaning is "believing; credulous" — Gemini's "委任された"
    is wrong (that sense belongs to letters of credence), and the example
    "Diplomatic envoys carry credent papers" is a misuse (correct
    collocation is "letters of credence"). Also overlaps video word
    credulous in the same pack.

### Video/added overlaps within the run (added copy dropped, word kept as video)

- **psychic / psychiatrist** (psych added) — kept as video words.
- **perspire** (spir added) — kept as video word.
- **contract / distract** (tract added) — kept as video words.
- (synchronize also overlapped, but it is dropped entirely as a duplicate —
  see #1 above.)

## FIXES

### chronic — mandatory audit fix (2026-12-26 22:48)

- **chronic**: how was null in the source → set to 「時間に関わるもの」→
  「長く続く・慢性の」 per the audit instruction. (Etymonline/MW: Greek
  *khronikos* "of time".)

### Parts that did not assemble to the word

- **chronology / chronological / chronometer / chronograph / chronogram /
  chronometric / chronobiology / microchronometer**: chron- → **chrono-**
  before -logy / -logical / -meter / -graph / -gram / -metric (chron- +
  -logy gives "chronlogy", not "chronology"). Etymonline/MW confirm
  chrono- as the combining form (cf. chronogram: "chrono- + -gramma").
- **synchronization**: syn- + chron- + -ation → syn- + chron- +
  **-ization** ("synchronation" is wrong; cf. data.json democratization =
  demo- + -crat + -ization).
- **asynchronous**: a- + syn- + chron- → + **-ous** (the -ous was missing).
- **psychedelic**: psych- + del- → **psyche** + del- + -ic
  ("psychdel" is wrong; psyche + del- + -ic = psychedelic; Greek
  *psykhē* + *dēloun* "to make manifest").
- **psychosomatic / psychotherapy / psychotherapist / psychometrics /
  psycholinguistics / psychomotor / psychodrama / psychohistory /
  psychokinesis / psychogeography**: psych- → **psycho-** (psych- +
  therapy gives "psychtherapy", not "psychotherapy").
- **psychotropic**: psych- + trop- → psycho- + trop- + **-ic**.
- **psychoneurosis**: psych- + neuro- + -osis → psycho- + **neur-** +
  -osis ("psychoneuroosis" is wrong; psycho + neur + osis =
  psychoneurosis).
- **psychopathy**: psych- + -pathy → **psycho-** + -pathy.
- **psyche**: parts were [psych-] only ("psych" ≠ "psyche") → single part
  **[psyche]** (the word IS the root; single-part words are precedented in
  data.json, e.g. cent, crypt).
- **immortalize / mortalize**: im-/mort- + -ize → + **-al-** + -ize
  ("immortize" / "mortize" are wrong).
- **mortgagor / mortgagee**: mort- + gage + -or/-ee → **mortgag-** +
  -or/-ee ("mortgageor" / "mortgageee" are wrong; Batch 7 paleo- → pale-
  precedent).
- **accreditation / creditor / unaccredited**: missing **-it-**
  (ac- + cred- + -ation gives "accredation", not "accreditation").
- **miscredit / recredit**: mis-/re- + cred- → + **-it** ("miscred" /
  "recred" are wrong).
- **conspire / perspire / expire / transpire**: con-/per-/ex-/trans- +
  spir- → + **-e** ("conspir" is wrong).
- **spirituality / spiritless**: spir- + -uality/-less → spir- + **-it-** +
  -uality/-less ("spiruality" / "spirless" are wrong).

### Meaning / example corrections (dictionary evidence)

- **miscredit**: meaning "誤って信じる" → **"誤って帰属させる"**.
  Collins: "to credit or attribute to wrongly" (obsolete); OED/Wiktionary:
  "to credit incorrectly; to disbelieve". Example replaced with "The
  discovery was long miscredited to the wrong inventor." (the source example
  "Do not miscredit unverified posts" is not a natural use). Note added:
  やや古い語, distinct from discredit.
- **recredit**: meaning "再入金する・再評価する" → **"再入金する"**
  ("再評価する" is not a sense of recredit; banking/contract term: "to add
  credit back to an account"). Example taken from the correct copy ("The
  bank recredited the fee.") — the other copy wrongly carried incredulity's
  example. Note: 金融・契約用語.
- **mortify**: example "She was mortified by the mistake." → **"Don't
  mortify her in front of her friends."** The verify gate
  (`word_in_example`) requires the base form "mortify" as a substring;
  "mortified" does not contain it.
- **amortization**: example "Amortization lowers monthly cash outflow." →
  **"Amortization spreads the loan cost over many years."** (the source
  sentence is misleading — amortization spreads cost, it does not lower
  cash outflow). Ja updated to match.
- **credential**: example "Check the applicant's credentials carefully." →
  **"Check the applicant's credential carefully."** (singular headword form;
  plural still passes the substring gate, but singular is cleaner).

### Note additions

- Conditional notes added to the 5 replacement video words (none is in
  CEFR-J/NGSL, so their pre1 level is unconfirmed, same as the brief's
  original 6): **credible, credulous, conspire, perspire, psychiatrist**.
- "CEFR-J B2。" added to the 5 B2-confirmed video words: mortal, mortgage,
  respiratory, distract; contract also gained "NGSL 714。".
- s-drop exceptions recorded in notes (parts do not concatenate without
  them; Latin assimilation): **expire / expiration / expiratory** —
  "ex-＋spir- の連結で s が脱落（ラテン語 exspirare → expirare）";
  **transpire** — "trans-＋spir- の連結で s が脱落（ラテン語
  transpirare）"; **dispirited** — "dis-＋spir- の連結で s が脱落。"

### Systematic clean-ups (applied to all words)

- PDF line-wrap newlines removed: joined with a space in English strings,
  joined directly (no space) in Japanese strings, arrows and hyphenated
  parts (e.g. "腰痛に\n悩まされている" → "腰痛に悩まされている";
  "Infant\n\nmortality" → "Infant mortality").
- Parts `t` values with stray spaces fixed (e.g. "- pathy" → "-pathy",
  "- ify" → "-ify", "- ion" → "-ion", "- ited" → "-ited").
- Leading/trailing spaces trimmed in every string field.

## KEPT — conditional-but-kept, with reasoning

- **Conditional video words (10 of 15 kept)**: chronic, chronology,
  psychic, credential, tractor (brief's original conditionals, minus
  dropped synchronize) + credible, credulous, conspire, perspire,
  psychiatrist (replacements; CEFR-J/NGSL になし). All are standard MW
  headwords; grade re-check owed at video production.
- **B2-confirmed video words (5)**: mortal, mortgage, respiratory,
  contract, distract (CEFR-J B2; contract also NGSL 714).
- **Rare/technical words kept with honest notes** (Batch 6/7 precedent:
  "専門語・古語だが辞書確認済み" are kept): chronogram (MW headword:
  "an inscription... in which certain letters express a date or epoch";
  meaning 年紀銘 kept), microchronometer (Webster 1913 / Chambers: "an
  instrument for registering very small periods of time"; a chronoscope),
  mortmain (MW 11th ed.: inalienable ownership, "dead hand" — mortua
  manus), mortalize (Webster 1913 [R.]: "To make mortal"), miscredit (see
  FIXES), recredit (see FIXES), subtractor (Encyclopedia.com: electronic
  logic circuit for binary subtraction), psychogeography (Oxford /
  Wikipedia: Debord 1955, "study of the influence of geographical
  environment on the mind"), psychoneurosis (dated medical term),
  psychodrama, psychokinesis, psychohistory, psychometrics,
  psycholinguistics, psychotropic, expiratory / inspiratory (medical
  adjectives), isochronous, chronobiology, synchrony / synchronic /
  asynchronous / synchronous / synchronization, mortgagor / mortgagee
  (legal terms), credibility / credulity / incredulity.
- **Participles kept as established adjectives** (MW/Oxford adjective
  headwords — distinct from the dropped bare participle chronometered):
  mortifying ("a mortifying moment"), aspiring ("aspiring writers"),
  protracted ("a protracted negotiation"). Also spirited / dispirited /
  spiritless.
- **mortgage**: parts mort- + gage kept (mort + gage = mortgage ✓); how
  "「死の誓い（返済完了か債務不履行で消える担保）」→「住宅ローン」" kept
  per the brief.

## Open items for the coordinator

1. **chron- video slot**: 2 video words left (chronic, chronology).
   Candidates from the pack's added words: **synchronous** (closest
   counterpart to dropped synchronize), synchronization, chronological
   (CEFR-J B1). Coordinator decides; no promotion made here.
2. **psych- video slot**: 2 video words left (psychic, psychiatrist).
   Candidates: **psychiatry**, psychotherapy, psychosis. Coordinator
   decides.
3. **mort- video slot**: 2 video words left (mortal, mortgage).
   Candidates: **immortality** (closest counterpart to dropped immortal),
   mortality, mortify. Coordinator decides.
4. **Grade re-check at video production**: 10 of the 15 kept video words
   are CEFR-J/NGSL-unconfirmed (conditional). Only mortal, mortgage,
   respiratory, contract, distract are B2-confirmed.
5. **Extraction caveat**: the txt interleaves duplicated pages; 3 entries
   had differing copies (incredulity, recredit, conspire). The complete
   copy was used in each case, but if anything looks off in the clean JSON,
   check the PDF (`gemini-grade-roots-run2.pdf`) — recredit's
   wrong-example copy is the trap to watch for.
