# Batch 8 Run 8F — Verification Decisions（バッチ1接頭辞：pre- / un- / re- / dis- / over-）

Verified 2026-12-27. Every word checked directly against dictionaries
(Merriam-Webster, Oxford Learner's, Cambridge, Collins, Dictionary.com,
Etymonline, Wiktionary); Gemini's claims were not trusted.
Source: `gemini-grade-batch1-prefix-run1-recovered-20261227.md`
(PDF は存在しないため回収ファイルが唯一のソース。JSON 本体を正とし、
確認表と食い違う場合は JSON を優先した。会話テキストからの書き写しの
ため、pre- の preventive／preface など一部の how の細部は画面読み取り
である旨の注記があるが、検証は辞書で直接行ったので影響はない）。
Duplicates checked case-insensitively against `data.json` (2,925 words,
152 packs) and within the run. `data.json` は変更していない。

## Counts

| prefix | raw video | raw added | final video | final added | final total |
|--------|----------:|----------:|------------:|------------:|------------:|
| pre-   | 3 | 20 | 3 | 20 | 23 |
| un-    | 3 | 20 | 3 | 20 | 23 |
| re-    | 3 | 20 | 3 | 20 | 23 |
| dis-   | 3 | 20 | 3 | 20 | 23 |
| over-  | 3 | 20 | 3 | 20 | 23 |
| **total** | **15** | **100** | **15** | **100** | **115** |

Raw 115 (15 video + 100 added) → final **115 (15 video + 100 added)**.
**Drops: 0.** No word was dropped. The over- swap (overlook → overgrow)
was already done by Gemini in the second exchange and is taken as given;
the final over- added list contains overgrow and not overlook.

## Grades

The brief's grade is 「3級・準2級」 with no per-word distinction, so every
word (video and added alike) carries `grades: ["g3", "pre2"]`, and every
video word additionally carries `videoGrades: ["g3", "pre2"]`. No per-word
grade override was needed and none is recorded.
CEFR-J check (`tools/cefr-j-wordlist-v1.5.csv`): added/video words found
are A1–B2 (e.g. predict A2, prefer A2, preserve B1, prevent A2, unable B1,
uncertain A2, rebuild B1, recall B1, record A2, disable B1, disadvantage
A2, overall B2, overseas A2, overtake B2, prepare A2, previous B1,
unhappy A2, unlucky B1, uncommon B2, return A2, repeat A1, review B2,
disagree A2, disappear A2, dishonest A2, overcome B1, overlook B2,
overnight B1). Words NOT in CEFR-J v1.5 (no level confirmation either
way): preview, preface, prepaid, pretest, prewar, preheat, pregame,
preplan, precook, preselect, unwelcome, uncertainly, unequal, unfit,
untrue, recharge, recheck, reenter, refill, reopen, replay, restart,
retreat, disqualify, disrespect, dissatisfied, distrust, divide (verb
sense listed as B1 under NGSL, not CEFR-J), overpass, oversea, overhang,
overland, overbridge, overarch, overfly, overleap, overreach, overrun,
overstep, overcast, overgrow, and others. CEFR-J absence is recorded
only as reference (per the task, level/freqRank/freqBand are NOT in the
clean JSON; the enrich script adds them later). No video word is marked
conditional on grade — all 15 are standard 3級／準2級 vocabulary
(preview is Oxford 3000 A2 though absent from CEFR-J v1.5).

## Video-word changes

None. All 15 brief-fixed video words are kept as-is (meanings and
decompositions per the brief; examples are newly written natural English
containing the headword, since the recovered file contains only added
words). No video word dropped, so no promotion question arises.

Three brief-mandated video decompositions do NOT assemble to the word
by simple concatenation, and are kept exactly as the brief requires
(台本の分解に沿って書くこと — the brief explicitly orders this):
- **prepare**: pre- + parare（用意する、ラテン語）→ "preparare", not
  "prepare". Script form kept.
- **repeat**: re- + petere（求める、ラテン語）→ "repetere", not "repeat".
  The brief itself notes petere is not an independent morpheme and orders
  the parts written as in the script. Script form kept.
- **overcome**: over- + ofer（越えて、古英語）+ cuman（来る、古英語）,
  3-part form per the brief. Script form kept.

One video decomposition WAS completed to assemble: **unlucky**
(un- + luck → "unluck") gained the third part `-y` ("〜な"), so
un- + luck + -y = "unlucky". The brief's un- + luck core is untouched.

## DROPS (0)

- Duplicates against data.json: none. All 100 added words and all 15
  video words are absent from data.json (2,925 words). The five packs
  (pre / un / re / dis / over) do not exist yet in data.json — this run
  creates them.
- Video/added overlap: none (overlook was already swapped to overgrow by
  Gemini; the added overlook is not in the clean JSON).
- Within-run duplicates: none.
- Constraint violations: none. No added un- word is a "reverse-action"
  word (no untie/unwrap type); no added over- word is an "excess" word
  (no overeat/oversleep type). overreach and overrun are discussed under
  KEPT — both are framed as crossing a limit ("越えて"), not excess.
- Not-real / fabricated words: none. The least common words were verified
  directly: oversea (Dictionary.com / Cambridge: chiefly British variant
  of overseas, "UK old-fashioned also oversea"), overbridge (Oxford
  Learner's C2, British: "a bridge over a railway or road"), overarch
  (Collins: "to form an arch over"), overfly (Merriam-Webster: "to fly
  over"), overleap (Merriam-Webster: "to leap over or across"),
  pretest (Merriam-Webster / Oxford: preliminary test), pregame (noun:
  period preceding a game), preplan ("to plan in advance"), precook
  ("to cook beforehand"), preselect (Merriam-Webster: "to choose in
  advance", first known use c. 1859).

## FIXES

### Parts that did not assemble to the word (3)

- **preventive**: pre- + vent → "prevent", not "preventive". Added the
  third part `-ive` ("〜の"), so pre- + vent + -ive = "preventive".
- **divide**: dis- + vide → "disvide", not "divide". First part changed
  to `di-` ("離れて") — the assimilated form of dis- (Etymonline:
  Latin dividere, from assimilated dis- "apart" + -videre "to separate").
  Note added.
- **divorce**: dis- + vorce → "disvorce", not "divorce". First part
  changed to `di-` ("離れて") — the assimilated form of dis- (Etymonline:
  Latin divortium, from divertere "to separate, turn aside", assimilated
  dis- "aside" + vertere "to turn"). Note added.

### Duplicate meanings inside a pack (verify gate: no duplicate meanings) (2)

- **unkind**: meaning "不親切な" duplicated unfriendly's "不親切な".
  Changed to "意地悪な" (Oxford: unkind = not kind, cruel); example ja
  changed to match ("笑うのは意地悪だった。"). unfriendly's meaning
  widened to "愛想のない、不親切な" to keep the two apart.
- **unusual**: meaning "珍しい" duplicated video word uncommon's "珍しい".
  Changed to "めったにない"; example ja changed to match
  ("それはめったにいない鳥だ。").

### Examples not containing the headword (verify gate: substring check) (3)

- **disqualify**: "He was disqualified." does not contain "disqualify".
  → "Cheating can disqualify a player." / 「不正をすれば選手は失格になる。」
- **overrun**: "Costs overran the plan." does not contain "overrun".
  → "Costs overrun the budget every year." / 「費用は毎年予算を超える。」
  (Meaning also changed — see below.)
- **overthrow**: "They overthrew the regime." does not contain "overthrow".
  → "They tried to overthrow the regime." / 「彼らは体制を打倒しようとした。」

### Meaning corrections (2)

- **overrun**: meaning "あふれ出る・超過する" overlapped overflow's
  "あふれ出る" (quiz-confusion risk; brief rule 3). Changed to
  "限度を超える" and how to "「枠を越えて走る」→「限度を超える」".
  (Overflow keeps "あふれ出る".)
- **dismiss**: how "「散らす」→「解散させる」" did not follow from the
  parts (dis- + miss "送る"). Changed to "「送り出す」→「解散させる」".

### Honest-note additions (decomposition-uncertain or rare words)

- **preface**: note — 語源はラテン語 praefatio（prae-＋fari「話す」）；
  face は綴り上の分解 (Etymonline: praefari "to say beforehand",
  prae + fari "speak"; the resemblance to "face" is a spelling
  coincidence). Parts pre- + face kept (they assemble; mnemonic).
- **present**: note — 語源はラテン語 praesens（prae-＋esse「ある」）.
  Parts pre- + sent kept.
- **recover**: note — 語源はラテン語 recuperare；re-＋cover は綴り上の分解.
- **refuse**: note — 語源はラテン語 refusare（re-＋fundere「注ぐ」）.
  How kept as the meaning bridge.
- **retreat**: note — 語源はラテン語 retrahere（re-＋trahere「引く」）.
- **display**: note — 語源はラテン語 displicare（dis-＋plicare
  「折りたたむ」）；play は綴り上の分解.
- **record**: note — 語源はラテン語 recordari（re-＋cor「心」）.
  (Replaces Gemini's vague "語源の分解に注意".)
- **overseas**: note — oversea＋-s の形（-s は副詞化）(Dictionary.com
  etymology: oversea + -s).
- **overarch / overleap**: note "ややまれな語" added to both (both are
  real MW/Collins headwords, but uncommon).
- **oversea**: note — 英ではまれな形（通常は overseas）；Cambridge では
  UK old-fashioned also oversea.
- **overbridge**: note — 英・豪の語（米では overpass が一般的）；
  Oxford Learner's C2.
- **recall / reconsider**: note "やや抽象的で絵にしにくい" (from the
  confirmation table; was not in the JSON notes).
- **preventive / prejudge / dishonesty / uncertainly / overreach**:
  picture-difficulty notes kept from the source
  (preventive・prejudge "抽象的で絵にしにくい", dishonesty "抽象的で
  絵にしにくい", uncertainly "副詞で絵にしにくい", overreach "やや抽象的
  で絵にしにくい").

### Systematic clean-ups

- Leading/trailing spaces trimmed; "→ " normalised to "→" in how fields
  (same as batch 7).
- Example en "Preheat the oven to 180C." kept verbatim from the recovered
  file.

## KEPT — conditional-but-kept, with reasoning

- **overreach** (over- added): borderline against the "越えて only"
  constraint — its gloss "手を伸ばしすぎる" touches the "やりすぎ"
  sense (MW sense 2: "to defeat oneself by trying to do or gain too
  much"). Kept because MW sense 1 is "to reach above or beyond:
  overtop" — literally "越えて" — and the entry is framed as "限度を
  超えて届く". Note records the boundary. If the coordinator wants a
  strict reading, drop it (no replacement proposed).
- **overrun** (over- added): "限度を超える" is excess-adjacent, but the
  form is "run beyond a limit" — the "越えて" reading. Kept with the
  reframed meaning (see FIXES).
- **oversea / overbridge / overarch / overleap**: uncommon or regional
  words, but all confirmed dictionary headwords (see DROPS section).
  Kept with honest notes. oversea in particular is the rarer twin of
  overseas in the same pack — the meanings differ ("海を越えた" vs
  "海外の") and the quiz will show both; acceptable, flagged here.
- **overpass vs overbridge**: near-synonyms in one pack (both "bridge
  over something"). Meanings differ in Japanese (跨線橋 vs 歩道橋) and
  overbridge is the British term, overpass the general one. Kept.
- **unfriendly vs unkind**: meanings now distinct (see FIXES). Kept.
- **preventive / prejudge / dishonesty / uncertainly / recall /
  reconsider / overreach**: hard to picture (abstract or adverb), but
  real words with correct decompositions; kept with notes, per the
  brief's "note にその旨を書くこと" rule.
- **preface / present / recover / refuse / retreat / display / record**:
  folk/spelling decompositions kept with honest etymology notes (same
  treatment as the batch-7 "encrypt" precedent). The parts assemble to
  the word in every case.
- **pregame / preplan / precook / preselect / pretest**: productive
  pre- formations, all confirmed headwords (see DROPS section). Kept.
- **dis- video trio (disagree / disappear / dishonest) and re- video
  trio (return / repeat / review)**: brief-fixed; kept as-is.
- **All 15 video words**: no conditional video word. Grade re-check at
  video production as usual (preview is the only video word absent from
  CEFR-J v1.5; it is Oxford 3000 A2).

## Open items for the coordinator

1. **No video slot is empty** — all 5 packs have 3 video words, so no
   promotion decision is needed.
2. **overreach**: if the "越えて only" constraint is read strictly, it
   is the one candidate for a drop (see KEPT). No replacement proposed;
   the pack would then have 19 added words.
3. **oversea vs overseas in the same pack**: both kept, but the pair is
   easy to confuse in a quiz (oversea is the rare British variant of
   overseas). Consider dropping oversea if quiz confusion is a concern.
4. **Grade re-check at video production**: all words carry
   ["g3", "pre2"] per the brief, which gives no per-word distinction.
   Words absent from CEFR-J v1.5 are listed above; grade confirmation
   for those is owed at video production as usual.
5. **Source caveat**: the recovered file is a transcription of Gemini
   chat text, not a PDF extraction. One how-field detail (pre- preventive
   / preface) was flagged by the transcriber as read from small on-screen
   text; all entries were verified against dictionaries here, so no
   transcription error survives into the clean JSON as far as this
   verification can tell. The Gemini conversation itself
   (https://gemini.google.com/app/e02f0a8699b4e831) remains the ultimate
   source if the coordinator wants to re-check.
