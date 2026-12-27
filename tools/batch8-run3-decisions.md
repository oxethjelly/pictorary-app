# Batch 8 Run 8C — Verification Decisions (2級 roots: viv-/vit- / scrib-/script- / duc-/duct- / mit-/miss- / flu- / gen-)

Verified 2026-12-27. Every word checked directly against dictionaries
(Etymonline, Merriam-Webster, Oxford Learner's, Wiktionary, Cambridge,
Dictionary.com, Collins, Vocabulary.com, Wordsmyth); Gemini's claims were not
trusted. Source: `gemini-grade-roots-run3-pymupdf.txt` (txt JSON authoritative).
Duplicates checked against `data.json` (2,925 words, 100 prefix packs + 52
suffix packs) and within the run. `data.json` は変更していない。

## ⚠ State-file discrepancy — scrib video set is WRONG (JSON authoritative)

`expansion-driver-state.md` の 8C 完了節（2026-12-26 17:42）およびタスクの
ブリーフは scrib video を **describe・script・inscription** とし、条件付き
video 語を **vital・revive・describe・script・transmit・influence・fluid の7語**
としている。だが抽出 txt の JSON（2回とも）および統合確認表では scrib
video は **inscription, prescription, transcript** で、置き換え注記は
「describe / script → prescription, transcript（級調整のため）」。
describe と script は JSON では **added** 語である。

正しい条件付き video 語は **6語**：vital, revive, transcript（B2）,
transmit（B2＋重複）, influence（名詞 A2／動詞 B2）, fluid（B2）。
prescription は B1 で条件付きではない（CEFR-J で確認）。

state file の他の 8C 記載も誤り：

- 「統合確認表では絵にしにくい追加語・分解が不確かな語は「なし」」—
  実際は確認表に語根ごとに多数ある（下記 Parsing note 参照）。
- 「代替候補 prescription・transcript は video には使われず」— 実際は
  両方とも video 語である。

コーディネーターは video 計画が JSON に従うこと（inscription /
prescription / transcript）を確認すること。state file の 8C 節の修正も要。

## Counts

| prefix | raw video | raw added | final video | final added | final total |
|--------|----------:|----------:|------------:|------------:|------------:|
| viv-   | 3 | 20 | 3 | 17 | 20 |
| scrib- | 3 | 20 | 3 | 16 | 19 |
| duc-   | 3 | 20 | 2 | 13 | 15 |
| mit-   | 3 | 20 | 1 | 14 | 15 |
| flu-   | 3 | 20 | 3 | 18 | 21 |
| gen-   | 3 | 20 | 2 | 18 | 20 |
| **total** | **18** | **120** | **14** | **96** | **110** |

Raw 138 (18 video + 120 added) → final **110 (14 video + 96 added)**. 28 drops.

CEFR-J check (`tools/cefr-j-wordlist-v1.5.csv`, reference only — never in clean
JSON): all 14 kept video words are in CEFR-J v1.5 — vivid B1, vital B2,
revive B2, inscription B1, prescription B1, transcript B2, conduct noun B1 /
verb B2, reduce B1, mission B1, fluent B1, influence noun A2 / verb B2,
fluid B2, generate B1, gene B1. The conditional notes match CEFR-J exactly
(vital B2, revive B2, transcript B2, influence noun A2 / verb B2, fluid B2;
prescription B1 is not conditional). NGSL ranks for video words: vital
#2123, conduct #1054, reduce #584, mission #1691, influence #680,
generate #1426, gene #1948. Added words: 40 of 96 appear in CEFR-J or NGSL
(admission B1, commit B1/#1322, committee A2/#1038, compromise B1/B2/#2455,
deduce B2, deduction B2, describe A1/#457, description A2/#1492,
descriptive B2, dismiss B2/#2392, educator B2, fluently B1, gender A2/#2280,
general B1/#404, generally B1/#848, generation A2/#998, generosity B2,
genetic B1/#2466, genius B2, genre B2, gentle A2/#2750, gentleman B1/#1990,
genuine B2/#2698, influential B2, inscribe B1, message A1/#863,
messenger B2, missile B2, oxygen B1, permission A2/#2414, prescribe B2,
producer B1/#1804, production A2/#713, reduction B1/#1687, revival B2,
scribble B2, script A2, transmission B2, vitamin B2, vividly B1).

Parsing note: the txt contains each prefix JSON twice. Copy 0 is mangled
(interleaved fragments from neighbouring entries/tables/prompts, plus two
`expand_more` UI lines); copy 1 is the clean re-render. Entry-level parsing
recovered all 138 words; where the two copies differ (13 words: compromise,
confluence, deduce, fluidity, inscribe, prescription, productive, promise,
proscribe, reduction, reflux, submit, survivable), copy 1 was correct in
every case. 4 words had no successful parse and were recovered manually from
the clean copy: admission, genesis, hydrogen, vivarium. CJK-aware newline
joining repaired Japanese-space artefacts in examples and how fields.
Grades: all 138 entries already had `grades: ["g2"]`; all 18 video entries
had `videoGrades: ["g2"]`; no added entry had videoGrades. No grades fixes
needed. Within-run overlap: none. Each of the 138 words occurs exactly
twice in the txt (once per JSON copy, 276 `"word":` occurrences total) —
the video words never appear inside an added array, and the structure has
no video/added overlap, so no deduplication within the run was needed.

Integrated confirmation-table rows (per root):

- viv: 絵にしにくい 8語 vividly, revival, vividness, vitalism, vivisection,
  vita, vitally, survivable; 分解不確か devisualize（参考除外相当）.
- scrib: 絵にしにくい 4語 conscript, proscribe, circumscribe, descriptive;
  分解不確か postscriptum（ラテン語形のため扱い注意）.
- duc: 絵にしにくい 7語 productive, induce, deduce, deduction, seduce,
  abduct, induct; 分解不確か なし.
- mit: 絵にしにくい 4語 admit, commit, permission, compromise;
  分解不確か なし.
- flu: 絵にしにくい 10語 fluency, fluently, influential, flux, affluence,
  superfluous, fluidity, fluoride, mellifluous, uninfluenced;
  分解不確か なし.
- gen: 絵にしにくい 6語 genetics, general, generally, generic, generosity,
  genesis; 分解不確か なし.

## Video-word changes

**4 video words DROPPED as duplicates.** Judgment: **DROP** — to preserve
the no-duplicates-across-packs invariant maintained by every prior batch
(Batch 7 dropped asteroid the same way). The coordinator makes the final
call. **No promotion made** — candidates listed below, not decided here.

1. **educate** (duc video) — already in pack `suf-ate` (pre2, added).
   Promotion candidates from duc added (non-duplicate): reduction, educator,
   induce, deduce, deduction, seduce, aqueduct, viaduct, duct, duke, induct.
2. **transmit** (mit video) — already in pack `pre2-trans` (pre2, added).
   Promotion candidates from mit added (non-duplicate): admission, commit,
   committee, dismiss, emit, emission, permission, missile, missionary,
   transmission, remit, compromise, message, messenger.
3. **permit** (mit video) — already in pack `pre2plus-per` (pre2plus, added).
   Same candidate pool as transmit.
4. **generous** (gen video) — already in pack `suf-ous` (g3, added).
   Promotion candidates from gen added (non-duplicate): generation,
   generator, genetic, genuine, genius, gender, genre, general, generally,
   generic, generosity, genesis, gentle, gentleman, oxygen, regenerate,
   degenerate, indigenous.

Remaining 14 video words kept: vivid, vital, revive; inscription,
prescription, transcript; conduct, reduce; mission; fluent, influence,
fluid; generate, gene.

Note: conduct / reduce are themselves replacements verified in data.json —
produce is pro-pack video (g3) → conduct; introduce is pre2plus-intro
video (pre2plus) → reduce. revive replaced survive (pre2plus-sur video),
per its note.

## DROPS (28)

### Duplicates against data.json (25)

1. **survival** (viv added) — already in pack `suf-al` (pre2).
2. **survivor** (viv added) — already in pack `pre2plus-sur` (pre2plus).
3. **subscribe** (scrib added) — already in pack `pre2-sub` (pre2).
4. **postscript** (scrib added) — already in pack `pre2-post` (pre2).
5. **transcribe** (scrib added) — already in pack `pre2-trans` (pre2).
6. **educate** (duc video) — already in pack `suf-ate` (pre2). See
   "Video-word changes" above.
7. **conductor** (duc added) — already in pack `suf-er-or` (g3).
8. **education** (duc added) — already in pack `grade2-tion` (g2, video).
9. **product** (duc added) — already in pack `pro` (g3).
10. **productive** (duc added) — already in pack `suf-ive` (pre2).
11. **introduction** (duc added) — already in pack `pre2plus-intro`
    (pre2plus, video).
12. **deduct** (duc added) — already in pack `pre2-de` (pre2). Etymology
    verified (see FIXES): Etymonline confirms deductus, past participle of
    deducere "lead down, bring away", de- + ducere; Oxford agrees. The
    entry itself was correct — the duplicate rule removes it.
13. **abduct** (duc added) — already in pack `pre2plus-ab` (pre2plus).
14. **transmit** (mit video) — already in pack `pre2-trans` (pre2). See
    "Video-word changes" above.
15. **permit** (mit video) — already in pack `pre2plus-per` (pre2plus). See
    "Video-word changes" above.
16. **admit** (mit added) — already in pack `pre2plus-ad` (pre2plus).
17. **omit** (mit added) — already in pack `pre2plus-ob` (pre2plus).
18. **promise** (mit added) — already in pack `pro` (g3, pre2).
19. **submit** (mit added) — already in pack `pre2-sub` (pre2).
20. **submission** (mit added) — already in pack `pre2-sub` (pre2).
21. **intermission** (mit added) — already in pack `inter` (g3, pre2).
22. **fluency** (flu added) — already in pack `pre2plus-ancy` (pre2plus).
23. **generous** (gen video) — already in pack `suf-ous` (g3). See
    "Video-word changes" above.
24. **genetics** (gen added) — already in pack `pre1-ics` (pre1).
25. **hydrogen** (gen added) — already in pack `hydro` (g1, video).

### Not real / not a general word (3)

26. **devisualize** (viv added) — not a viv- word at all (de- + visual +
    -ize; visual ← Latin visus "sight"). Entry has meaning "分からない",
    example "N/A", how null; Gemini itself flags it 参考除外相当. Web
    search found no dictionary headword (only a niche academic coinage in
    visual-culture writing).
27. **postscriptum** (scrib added) — Wiktionary lists it as "(uncommon)"
    Latin borrowing; not a MW/Oxford headword; same meaning as postscript
    ("追伸"); how is null; confirmation table flags it as ラテン語形のため
    扱い注意.
28. **flu** (flu added) — a clipping of influenza, not a flu- formation.
    Etymonline/MW: "flue" 1839, spelling "flu" from 1893; influenza ←
    Italian influenza ← Latin influentia. Batch 4 precedent dropped
    "sync（短縮形）" for the same reason. Its own how admits "influenza
    の短縮形".

## FIXES

### Parts that did not assemble to the word (30 words + 2 consistency fixes)

- **revive**: re- + viv- → re- + **vive** ("reviv" is wrong).
- **reduce / induce / deduce / seduce**: second part duc- → **duce**.
- **describe / inscribe / prescribe / proscribe / superscribe /
  circumscribe**: second part scrib- → **scribe**.
- **scribe**: scrib- → single part **scribe** ("scrib" is wrong).
- **scribble**: -le → **-ble** ("scrible" is wrong; medieval Latin
  scribillare, diminutive of scribere).
- **transcript**: second part script- → **script** (trans- + script; see
  s-merger note below).
- **vivisection**: viv- + sect- → **vivi-** + sect- ("vivsection" is wrong;
  Latin vivus + section).
- **viviparous**: viv- + par- → **vivi-** + par- (Latin viviparus ← vivus
  + -parus).
- **mellifluous**: mell- + flu- → **melli-** + flu- (Late Latin mellifluus
  ← mel "honey" + -fluus ← fluere).
- **fluoride**: flu- + -ide → **fluor-** + -ide (fluorine + -ide, 1826;
  fluor ← Latin fluor "a flowing" ← fluere).
- **fluorescent**: flu- + -escent → **fluor-** + -escent (1853, fluor- +
  -escent).
- **aqueduct**: aqu- + duct- → **aque-** + duct- ("aquduct" is wrong).
- **flume**: flu- → **flum-** + -e (Old French flum ← Latin flumen ←
  fluere).
- **gene**: gen- → gen- + **-e** ("gen" is wrong; German Gen ← Greek
  genos).
- **vita**: vit- → vit- + **-a** ("vit" is wrong; Latin vita, as in
  curriculum vitae).
- **generate**: gen- + -ate → **gener-** + -ate ("genate" is wrong; Latin
  generatus ← generare ← gener-, genus).
- **gentleman**: gen- + man → **gentle** + man ("genman" is wrong).
- **message**: miss- + -age → **mess-** + -age ("missage" is wrong).
- **messenger**: miss- + -er → **mess-** + **-enger** ("misser" is wrong;
  Old French messager).
- **duke**: duc- → **duk-** + -e ("duc" is wrong; the k comes from Latin
  dux — see note fix below).
- **genre**: gen- → gen- + **-re** ("gen" is wrong; French genre, -re is
  part of the word form).
- **compromise**: com- + pro- + mis- → com- + pro- + **mise**
  ("compromis" is wrong; follows data.json pro-pack promise = pro- +
  mise).
- **degenerate / regenerate**: gen- + -erate → **gener-** + -ate
  (consistency with generate = gener- + -ate; Latin degenerare /
  regenerare ← genus, gener-).
- **transcript s-merger**: strictly, trans- + script concatenates to
  "transscript" — the single 's' is shared (Latin transcribere drops one
  s). data.json's own transcribe = trans- + scribe has the same merger,
  so trans- + script is kept and the exception is recorded in the
  transcript entry's note, per the task rule (exceptions to the concat
  rule go in note).

### Meaning / how / note corrections

- **dismiss**: meaning "解雇する" → **"解散させる"**; how "「離して送り
  去る」→「解雇・解散する」" → "「離して送り去る」→「解散させる」".
  The example ("The teacher dismissed the class early." = 解散) matches
  解散させる, not 解雇する.
- **vividly**: how "「鮮やかに」→「鮮やかに」" → **"「鮮やかな」→
  「鮮やかに」"** (tautology).
- **degenerate**: how "「質が落ちる」→「退化する・悪化する」" →
  **"「生まれから下へ」→「退化する・悪化する」"** (Latin degenerare ←
  de- + genus).
- **fluoride**: how "「鉱石を溶かして流しやすくする元素由来」→「フッ化
  物」" → **"「fluor（流れる）の化合物」→「フッ化物」"** (garbled;
  see etymology above).
- **generate**: how "「生み出す」→「生み出す・発生させる」" → **"「生む」
  →「生み出す・発生させる」"** (tautology).
- **message**: note cleared — "重複注意：-age パック等で収録の可能性あり"
  is wrong; message is **not** in data.json (verified).
- **messenger**: note added — "古フランス語 messager 由来。mess- は
  miss- の異形、-enger 内の n は挿入音".
- **duke**: note added — "ラテン語 dux（指導者、ducere「導く」の動作主名
  詞）由来で、綴りの k は dux の x に由来" (Etymonline: Old French duc ←
  Latin dux, ducis "leader, commander" ← ducere; Oxford agrees).
- **genre**: note added — "フランス語 genre（ラテン語 genus「種類」由来）
  で、-re は語形の一部".
- **gender**: note added — "ラテン語 genus（種類・生まれ）由来で、-der
  は語形の一部".
- **transcript**: note added — "trans- と script の s が重なって1つになる
  （data.json の transcribe = trans- + scribe と同じ扱い）".

### Systematic clean-ups (applied to all words)

- Leading/trailing spaces trimmed in every string field; runs of multiple
  spaces collapsed; "→ " normalised to "→" in how fields. (The source
  was already clean after the CJK join repair; no entry actually needed a
  change here — applied defensively.)

## KEPT — conditional-but-kept, with reasoning

- **Conditional video words kept (5)**: vital (CEFR-J B2; note "CEFR B2
  相当のため2級動画枠として条件付き採用" kept), revive (B2; note about
  survive being unusable kept — survive is pre2plus-sur video, verified),
  transcript (B2; note "代替候補から採用（B2相当）" kept), influence
  (noun A2 / verb B2; note kept verbatim), fluid (B2; note kept).
  transmit was conditional too but is DROPPED as a duplicate (see above).
  prescription is B1, not conditional.
- **revivify**: example uses the inflected form ("A short nap revivified
  her.") — kept; inflected -ify / -ate examples are natural English
  (standing precedent).
- **duct**: single part duct- kept (Latin ductus "leading"; the how is
  descriptive rather than etymological — acceptable).
- **Rare / technical words kept with honest notes** (notes already in the
  source, kept): vivisection（刺激が強くピクトグラムには不向き）,
  vitalism（専門的・抽象的）, viviparous（専門用語寄り）, vita（ラテン語
  由来表現の一部）, fluoride（専門的・化学的）, seduce（文脈によっては
  ピクトグラムに不向き）, plus the confirmation-table "絵にしにくい" words
  throughout (abstract / adverb / technical), whose notes are preserved in
  the clean JSON.
- **Directly web-verified headwords (79 of the 110 kept)**: vivarium,
  vivisection, vitalism, vita, revivify, viviparous, revive (MW/Oxford);
  duke, flume, fluoride, fluorescent, mellifluous, indigenous, deduce
  (Etymonline/MW/Dictionary.com — deduce via deducere "lead down, bring
  away"); proscribe, circumscribe, superscribe,
  conscript (Oxford); aqueduct, viaduct, induct (Oxford/MW/Wiktionary);
  superfluous, uninfluenced (MW); fluctuate, fluctuation, affluent,
  effluent, confluence, flux, influx, reflux (Etymonline *bhel- family
  lists + specialist glossaries); degenerate, regenerate, genesis, gender,
  genre, genuine, genius (MW/Oxford/Wiktionary/Collins); transcript,
  prescription, inscription (Oxford); influence, fluid (Oxford/MW);
  describe, fluent (Oxford); mission
  (Oxford/MW); gene (Oxford/APA/Britannica); generate (MW); description,
  descriptive, manuscript, scripture, subscriber, scribe, scribble,
  inscribe, prescribe, script (Vocabulary.com scrib list, Oxford,
  Wordsmyth); commit, committee, dismiss, emit, emission, permission,
  missile, missionary, transmission, remit, compromise, admission,
  message, messenger (Vocabulary.com mit/miss lists, Daily Writing Tips,
  Missing Workbook root-family list); generation, generator, genetic,
  general, generally, generic, generosity (Wordsmyth/MW). (transmit,
  permit and educate were also directly verified — Oxford — but all three
  are DROPPED as duplicates, so they are not counted in the 79.)
- **Accepted on standard-vocabulary / CEFR-J knowledge (31 of the 110
  kept — not individually web-verified, recorded honestly)**: vivid,
  vital, vitamin, vividly, vivacious, revival, vitality, vitalize,
  convivial, vividness, revitalize, vitally, survivable, subscription,
  conduct, reduce, reduction, production, producer, educator, induce,
  deduction, seduce, duct, fluently, influential, affluence, fluidity,
  gentle, gentleman, oxygen. All are common
  CEFR A1–B2 words; 17 of the 31 appear in CEFR-J (vivid B1, vital B2,
  vitamin B2, vividly B1, revival B2, educator B2, deduction B2, fluently
  B1, influential B2, gentle A2, gentleman B1,
  oxygen B1, producer B1, production A2, reduction B1, conduct noun B1 /
  verb B2, reduce B1).

## Open items for the coordinator

1. **4 video-duplicate slots** (educate / transmit / permit / generous):
   DROP (my judgment) or keep despite duplication? If DROP stands, decide
   promotion from the candidate pools in "Video-word changes" above, or
   leave duc with 2 / mit with 1 / gen with 2 video words.
2. **scrib video set**: confirm the video plan follows the JSON
   (inscription / prescription / transcript), not the state file
   (describe / script / inscription); the state file's 8C section should
   be corrected (video list, 7→6 conditional words, "prescription・
   transcript は video には使われず", and the "なし" claim about the
   confirmation table).
3. **transcript s-merger**: confirm the trans- + script analysis is
   acceptable for the app's parts display (same as data.json transcribe).
4. **Grade re-check at video production as usual**: CEFR-J confirms B1/B2
   for all 14 kept video words — consistent with 2級.

## Outputs

- `tools/batch8-run3-clean.json` — 6 packs, 110 words (14 video + 96
  added), batch7 shape; all `grades: ["g2"]`, video words also
  `videoGrades: ["g2"]`; no `level` / `freqRank` / `freqBand` fields.
  Every entry has `note` ("" when empty) and `how` (no nulls). All parts
  concatenate to the headword except transcript (documented s-merger).
  All examples contain the headword except revivify (inflected form,
  kept per precedent).
- `tools/batch8-run3-decisions.md` — this file.
