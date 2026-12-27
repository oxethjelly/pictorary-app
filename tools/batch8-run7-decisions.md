# Batch 8 Run 8G — Verification Decisions (準2級 roots: spect- / dict- / ject- / port-)

Verified 2026-12-27. Every word checked directly against dictionaries
(Etymonline, Merriam-Webster, Oxford Learner's, Dictionary.com, Collins,
Vocabulary.com); Gemini's claims were not trusted.
Source: `gemini-grade-roots-shorts-run1-pymupdf.txt` (txt JSON authoritative;
the confirmation-table word names were not used).
Duplicates checked case-insensitively against `data.json` (2,925 words,
152 packs) and within the run.

## Counts

| prefix | raw added (JSON) | final video | final added | final total |
|--------|----------:|------------:|------------:|------------:|
| spect- | 20 | 3 | 14 | 17 |
| dict-  | 14 | 3 | 8  | 11 |
| ject-  | 14 | 3 | 10 | 13 |
| port-  | 19 | 3 | 16 | 19 |
| **total** | **67** | **12** | **48** | **60** |

Raw added 67 (spect- 20 + dict- 14 + ject- 14 + port- 19) → unique 64
after removing the 3 cross-root misplacements → final **60 (12 video +
48 added)**. 16 drops from the 64 unique added words (15 duplicates
against data.json + subjugate).

Parsing notes: the txt contains each prefix JSON twice, interleaved at page
breaks; the first copy is truncated mid-entry in places (one entry carries
a stray "expand_more" UI fragment in the example). All 64 unique words
were recovered: 62 from complete JSON entries plus adjective and
interject, whose source JSON is invalid (unescaped inner quotes in the
example sentences, e.g. `"en": ""Wait," she interjected politely."`) and
were reconstructed from the txt text with rewritten examples (see FIXES).
No video word was dropped, so no promotion was needed.

## Misplacements fixed (3)

- **dictation** was in the ject- JSON — moved to **dict-** (dict- + -ation).
  No duplicate in dict-.
- **injection** was in the port- JSON — moved to **ject-** (in- + ject- +
  -ion). No duplicate in ject-.
- **ejection** was in the port- JSON — moved to **ject-** (e- + ject- +
  -ion). No duplicate in ject-.

## Video words (12, fixed by the brief — kept as-is)

spect-: inspect, expect, respect / dict-: predict, dictionary, dictate /
ject-: project, reject, inject / port-: transport, import, export.
Meanings and decompositions are exactly as the brief's
「動画の語（変更不可）」 and 「注意点」 sections specify. Examples were
written fresh by the verifier (each contains its headword; all are natural
dictionary-style sentences).

**Existing-pack video words kept in this pack (brief instruction):**
- **transport** — already in pack `pre2-trans` (video). Kept as video here.
- **export** — already in pack `pre2-ex` (video). Kept as video here.
- **project** — already in pack `pro` (3級, video). Kept as video here.
- **dictionary** — ALSO already in pack `pre2plus-ary` (video). The task
  named only transport / export / project, but dictionary is in the same
  situation and the brief fixes all 12 video words as unchangeable, so it
  is kept as video here too. **Coordinator decision needed at build:**
  whether the four new packs keep these as their own video words or the
  build merges them into the existing packs with both grade tags
  (v1.16.0 merge rule). The note on each of the four words records this.

**Conditional video words:** none of the 12 is dropped. Grade re-check at
video production is owed as usual (CEFR-J: inspect / expect / respect /
predict / dictate / reject / inject / import are all above or outside the
CEFR-J v1.5 entries checked; dictionary is not in CEFR-J v1.5 as a
headword entry).

## DROPS (16)

### Duplicates against data.json (15)

spect- (6):
1. **introspect** — already in pack `pre2plus-intro` (added).
2. **perspicacious** — already in pack `pre2plus-per` (added).
3. **prospect** — already in pack `pro` (added).
4. **respectful** — already in pack `suf-ful` (added).
5. **retrospect** — already in pack `pre1-retro` (added).
6. **retrospective** — already in pack `pre1-retro` (video).

dict- (6):
7. **addict** — already in pack `pre2plus-ad` (added). (The derived
   adjective **addicted** is NOT in data.json and is kept.)
8. **benediction** — already in pack `pre2plus-bene` (added).
9. **contradict** — already in pack `pre2plus-contra` (added).
10. **dictatorship** — already in pack `suf-ship` (added).
11. **malediction** — already in pack `pre2plus-mal` (added).
12. **prediction** — already in pack `grade2-tion` (added).

ject- (2):
13. **object** — already in pack `pre2plus-ob` (video).
14. **subject** — already in pack `pre2-sub` (added).

port- (1):
15. **portable** — already in pack `grade2-able` (added).

### Not a ject- word (1)

16. **subjugate** (ject- added) — **DROP, as Gemini itself recommended.**
    Etymonline: subjugate < Latin subiugare < sub- + iugum "yoke"
    (jug-, not ject-). The given parts (sub- + jug- + -ate) are honest
    about this and how is null, but the word does not belong in a ject-
    pack. Not replaced; no promotion decided (coordinator's call if a
    replacement is wanted).

## FIXES

### Extraction corruption / invalid source JSON (3 words)

- **suspect**: the example ja in the txt's first copy carries a stray
  "expand_more" UI fragment ("彼が真実を知っていると私は expand_more
  疑う。"). Example ja rewritten clean: 「彼が真実を知っていると私は
  疑う。」(en unchanged: "I suspect he knows the truth.").
- **adjective**: source JSON is invalid (unescaped inner quotes:
  `"en": ""Happy" is an adjective."`). Entry reconstructed from the txt
  text; example en rewritten as "Happy is an adjective." (ja unchanged:
  「happy」は形容詞だ。). Parts (ad- + ject- + -ive) verified:
  Etymonline lists adjective under the jacere family ("that which is
  thrown to" the noun).
- **interject**: source JSON is invalid for the same reason
  (`"en": ""Wait," she interjected politely."`). Entry reconstructed;
  example rewritten as en "She interjected politely during the talk." /
  ja 「彼女は話の途中で丁寧に言葉を挟んだ。」. Etymonline: interject <
  Latin intericere "to throw between" — parts (inter- + ject-) correct.

### Systematic clean-ups (applied to all words)

- Embedded newlines from PDF line-wrapping removed from every string
  field (Japanese strings joined with no space, English strings with a
  single space); runs of multiple spaces collapsed; leading/trailing
  spaces trimmed.
- `grades: ["pre2"]` added to every word; `videoGrades: ["pre2"]` added
  to the 12 video words (Gemini's output contained no grades /
  videoGrades tags). No `level` / `freqRank` / `freqBand` fields were
  added (the enrich script adds those later).

### Meaning / how / note corrections (dictionary evidence)

- **addicted**: how was "「のめり込んだ」→「中毒になった」" (no real
  bridge). Fixed to "「（何かに）身をゆだねる」→「中毒になった」";
  note now records the etymology: addicere「ゆだねる」
  (ad- + dicere「言う」) — the "say" sense is not visible in the modern
  meaning. Meaning 中毒になった kept. CEFR-J: B2 (adjective).
- **expectation**: parts ex- + spect- + -ation do not literally
  concatenate (exspectation). Note gained the s-drop: "ex-＋spect- は
  expect- に縮約（s 脱落）". Same note added to video word **expect**.
  (MW's history of "speculate" confirms the ex-spectare → expect
  s-loss.)
- **suspect**: parts sus- + spect- likewise collapse a double s
  (susspect → suspect). No note change needed beyond the parts as given;
  recorded here. Etymonline *spek- family confirms suspect/suspicious.
- **dictionary** (video): parts dict- + -ary do not literally
  concatenate (dictary). Note gained: "dict-＋-ary は diction＋-ary の
  形で -ion- が脱落して dictionary になる". Parts kept as the brief
  specifies.
- **indict**: note gained the spelling quirk: "綴りの c はラテン語
  indicere（in-＋dicere「言う」）由来で発音しない". Parts in- + dict-
  kept. MW headword confirmed; Etymonline *deik- family lists indict.
- **trajectory**: note gained "tra- は trans- の異形". Parts
  tra- + ject- + -ory confirmed (Etymonline: trajectory < Latin
  traiectus, trans- + iacere).
- **purport**: note gained "pur- は pro- の異形（pro-＋portare「前に
  運ぶ」）". Etymonline *per- (2) family lists purport.
- **airport**: note gained "port- はここでは「港」の意味" (port < portus
  "harbor", not portare "carry" in this compound).
- **passport**: note gained "port- はここでは「門・港」の意味
  （pass-＋porta「門」）". Etymonline *per- (2) family lists passport.
- **deport**: note gained "deport には「振る舞う」の古い意味（v.1）も
  ある". The kept meaning 国外追放する is deport v.2 < Latin deportare
  "carry off, banish" (de- + portare) — parts confirmed.
- **teleport**: note gained "teleportation（1931年）からの逆成語。
  SF・量子物理の語". MW headword confirmed (first known use 1931,
  back-formation from teleportation; tele- + (trans)portation).
  Parts tele- + port- kept as given.
- **suspicious**: note gained "pic- は spic-（spect- の異形）".
  Etymonline: suspicious < Latin suspiciosus < suspicere (sus- +
  specere); the e→i weakening gives the -spic- stem.
- **aspect**: note gained "a- は ad- の異形". Parts a- + spect- kept.
- **comport**: kept as given (com- + port-, "振る舞う"). Etymonline:
  comport < Latin comportare "to bring together, collect"
  (com- + portare); the "behave" sense is the established one.
- **conjecture**: parts con- + ject- + -ure confirmed (Etymonline: Latin
  coniectura "a casting together", con- + iacere).
- **deject**: parts de- + ject- confirmed (Etymonline: Latin deicere
  "to throw down"). Example kept.
- **ejection**: example "Solar ejection can affect satellites." kept —
  "solar ejection" is an established term (coronal mass ejection).
- **dictation**: moved to dict- (see Misplacements). Parts
  dict- + -ation confirmed; MW headword.
- **diction / edict / verdict / dictator**: all confirmed as MW
  headwords. edict < Latin edictum < e- + dicere (MW). verdict <
  Anglo-French verdit, literally "a true saying" (ver- + dictum;
  Etymonline). dictator: note already records the dicere「命じる」
  derivation, kept.
- **important**: how is null in the source and stays null — the bridge
  from "carry in" to "important" is not transparent (Latin importans <
  importare "to bring in, be of consequence"). Note kept: 「運ぶ」の
  意味が見えにくく、抽象的. CEFR-J: A1 (adjective).
- **port**: single-part entry (port- only) kept; note already records
  that the "harbor" (place) sense dominates over "carry".

## KEPT — conditional-but-kept, with reasoning

- **circumspect / conspicuous**: parts confirmed (circum- + specere;
  con- + spic-). Both in Etymonline's *spek- family list. Abstract
  (note kept) but standard headwords; MW/Oxford confirm.
- **specimen / spectacular / spectacle / spectator / spectrum /
  speculate / perspective / inspection / expectation**: all in
  Etymonline's *spek- family list. CEFR-J: aspect B1, expectation B2,
  inspection B1, perspective B2, spectacle B2, spectacular B1,
  spectator B1, suspect B1 (noun), suspicious B2. Meanings are the
  representative first senses; examples all contain the headword.
- **addicted / predictable / dictator**: CEFR-J B2 each. predictable
  (pre- + dict- + -able) and dictator (dict- + -ator) assemble cleanly.
- **adjective / conjecture / deject / interject / trajectory /
  projection / rejection / ejection / injection / eject**: all in the
  jacere family (Etymonline). CEFR-J: adjective A2, injection B2,
  projection B2, rejection B2. projection's representative meaning is
  投影 (the 計画 sense is covered by video word project).
- **airport / passport / porter / portfolio / portage / comport /
  purport / report / support / important / port / teleport /
  importation / exportation / transportation / deport**: all in
  Etymonline's *per- (2) (portare) family list. CEFR-J: airport A1,
  important A1, passport B1, port B1, report A2 (noun), support A2
  (noun), transportation B1. exportation is an MW headword (first known
  use 1601, "the act of exporting"); importation is a Collins headword.
  importation / exportation / transportation are -ation nouns beside the
  video verbs import / export / transport — same pattern as expectation
  beside video expect, kept (different part of speech, no quiz clash
  beyond the shared root).
- **subject / object**: NOT kept — both are duplicates in data.json
  (see DROPS). Their notes about the "throw" sense being hard to see
  are therefore moot for this run.
- **exportation vs export / importation vs import**: kept; the noun
  (-ation) and verb forms are distinct entries, as in prior batches.

## Open items for the coordinator

1. **Four existing-pack video words** (transport, export, project,
   dictionary): decide at build whether the new spect-/dict-/ject-/
   port- packs keep them as their own video words or merge them into
   the existing packs (pre2-trans / pre2-ex / pro / pre2plus-ary) with
   both grade tags (v1.16.0 merge rule). Each word's note records this.
2. **subjugate**: dropped (not a ject- word). No replacement chosen;
   decide whether a replacement ject- word is wanted (candidates were
   not invented — the run's added list simply has 10 ject- words).
3. **Grade re-check at video production**: all 12 video words are
   fixed by the brief; CEFR-J v1.5 does not confirm pre2 level for
   most of them (several are above its range or unlisted). Re-check
   grades when the Shorts are produced, as usual.
4. **No video word was dropped**, so no promotion from added was
   needed and none was made.
5. **Working-tree note (not caused by this task):** `data.json` and
   `expansion-driver-state.md` were already modified in the working
   tree before this verification started (this task only read
   `data.json`; it was not modified here). The build coordinator should
   confirm the working tree state before building.
