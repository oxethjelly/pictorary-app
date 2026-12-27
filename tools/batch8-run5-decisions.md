# Batch 8 Run 8E — Verification Decisions (準1級 roots: liber- / migr- / equi- / lev- / vor- / luc-)

Verified 2026-12-27. Every word checked directly against dictionaries
(Etymonline, Merriam-Webster, Oxford Learner's, Cambridge, Dictionary.com,
Collins, Wiktionary, Wikipedia, Webster's 1913 / WordNet, wordinfo.info,
Government of Canada TERMIUM / Language Portal, ScienceDirect); Gemini's
claims were not trusted — several were proven wrong (deliberate, migraine,
equip, savory, divorce, flavor). Source: `gemini-grade-roots-run5-pymupdf.txt`
(txt JSON authoritative; the confirmation table interleaved in the txt was
not used where it disagreed with the JSON). Duplicates checked
case-insensitively against `data.json` (2,925 words) and within the run.
`data.json` was not modified.

## Counts

| prefix | raw video | raw added | final video | final added | final total |
|--------|----------:|----------:|------------:|------------:|------------:|
| liber- | 3 | 20 | 2 | 14 | 16 |
| migr- | 3 | 20 | 3 | 17 | 20 |
| equi- | 3 | 20 | 3 | 15 | 18 |
| lev- | 3 | 20 | 3 | 19 | 22 |
| vor- | 3 | 20 | 2 | 16 | 18 |
| luc- | 3 | 20 | 3 | 20 | 23 |
| **total** | **18** | **120** | **16** | **101** | **117** |

Raw 138 (18 video + 120 added) → final **117 (16 video + 101 added)**.
21 drops + 1 swap (2nd translucent → luminaire; not counted as a drop).

CEFR-J check (`tools/cefr-j-wordlist-v1.5.csv`) + NGSL
(`tools/ngsl-rank.csv`), video words only — reference only, not written into
the clean JSON (the enrich script adds level/freqRank/freqBand later):
liberal B2 (CEFR-J adj) / NGSL C1 rank 1821; liberation B1 (CEFR-J noun);
migration B2; equal B1 adj / B2 noun-verb, NGSL B1 rank 1254; equivalent
NGSL B2 rank 2049 (not in CEFR-J); equation B2 / NGSL C1 rank 2489;
elevator A2 (CEFR-J noun); relevant B2 / NGSL B2 rank 1504; illuminate B1
(CEFR-J verb). Not in CEFR-J: deliberate (dropped), migrate, emigrate,
carnivore, herbivore, omnivore (dropped), lucid, luminous. The conditional
notes on the 11 remaining conditional video words were kept as-is.

Parsing note: the pymupdf txt interleaves the confirmation-table text into
the JSON and contains each pack JSON twice; naive parsing fails. Clean
recovery used fitz `page.get_text("text", sort=True)` — 6 packs, each video 3
+ added 20 = 138 words. Pack id `luc` covers luc-/lum- as ONE pack, per the
txt `"prefix"` value (the brief's pack list agrees). **translucent /
luminaire:** the JSON body has translucent twice in luc added (1st:
"Frosted glass is translucent."; 2nd with note "重複注意：同語根内の先出語と
重複（整理時に1語に統合）"). Later in the PDF Gemini itself issued a patch
replacing the 2nd translucent with luminaire (full entry given). Per the
task rule the JSON body is authoritative, and both words are real with
transparent decomposition — but keeping both translucents would duplicate
one meaning in one pack, so the patch was applied: 2nd translucent →
luminaire, 1st translucent kept. See DROPS (swap) and KEPT.

## Video-word changes

**deliberate DROPPED** (liber video) — not liber-: Latin dēlīberāre comes
from dē- + lībrāre "to weigh, balance" (lībra "scales"); the -liber- form
came only from later influence of līberāre "to free" (MW, Etymonline,
Oxford). **No promotion made.** Candidates from liber added (coordinator
decides): liberate (B1, clean decomposition, pictogram-friendly), liberalize,
deliver (already in added; B1).

**omnivore DROPPED** (vor video) — duplicate of `pre1-omni` in data.json
(already a video word there, grades pre1, videoGrades pre1). Its
decomposition is transparent (omni- + vor- + -e) and it is real, but the
duplicate rule removes it. **No promotion made.** Candidates from vor added
(coordinator decides): devour (verb, vivid, pictogram-friendly), voracious,
insectivore.

All other 16 video words kept: liberal, liberation; migrate, migration,
emigrate; equal, equivalent, equation; elevate, elevator, relevant;
carnivore, herbivore; lucid, illuminate, luminous. 11 of them are
conditional (see KEPT).

## DROPS (21)

### Duplicates against data.json (11)

1. **liberty** (liber added) — already in pack `suf-ity`.
2. **delivery** (liber added) — already in pack `suf-ery`.
3. **libertarian** (liber added) — already in pack `pre2plus-arian`.
4. **immigrant** (migr added) — already in pack `suf-ant`.
5. **equality** (equi added) — already in pack `suf-ity`.
6. **equipment** (equi added) — already in pack `suf-ment`. Also wrong
   etymology (see below).
7. **adequate** (equi added) — already in pack `pre2plus-ad`.
8. **inadequate** (equi added) — already in pack `grade2-in`.
9. **irrelevant** (lev added) — already in pack `grade2-in`.
10. **omnivore** (vor video) — already in pack `pre1-omni` (video word
    there). See "Video-word changes" above.
11. **omnivorous** (vor added) — already in pack `pre1-omni`.

### Wrong etymology — not the pack root (9)

12. **deliberate** (liber video) — see "Video-word changes" above. Latin
    dēlīberāre ← dē- + lībrāre "to weigh" (lībra "scales"), not liber
    "free".
13. **deliberately** (liber added) — from deliberate (lībrāre, not liber-).
14. **deliberation** (liber added) — from deliberate (lībrāre, not liber-).
15. **deliberative** (liber added) — from deliberate (lībrāre, not liber-).
16. **migraine** (migr added) — Greek hēmikrania (hēmi- "half" + kranion
    "skull"), not migr-. Etymonline / MW.
17. **equip** (equi added) — Old French esquiper, probably Old Norse skipa
    "to arrange, man (a ship)", not equi-. Etymonline / Dictionary.com /
    Oxford.
18. **savory** (vor added) — Latin sapor "taste" (sapere), not vor- "eat".
    Etymonline / Oxford.
19. **divorce** (vor added) — Latin divortium from divertere "to turn
    aside", not vor-. Etymonline. (Gemini's own note already flagged this
    as uncertain.)
20. **flavor** (vor added) — Old French flaor, probably Latin flare "to
    blow", not vor-. Etymonline. (Gemini's own note already flagged this
    as uncertain.)

### Obsolete / meaning mismatch (1)

21. **demigrate** (migr added) — Wiktionary sense 1 is marked obsolete
    ("to emigrate", Cockeram) and sense 2 is IT-specific ("cancel
    migration"); Gemini's meaning "流出する" matches neither well.

### Swap — not a drop

- **2nd translucent → luminaire** (luc added): the 2nd translucent entry
  (note "重複注意：同語根内の先出語と重複") was replaced in place by
  Gemini's own patch entry for luminaire (meaning 照明器具; parts lum- +
  -inaire; example "The architect chose minimalist luminaires for the
  lobby."). Luminaire verified real: Etymonline (1921 trade term, French
  luminaire ← Old French luminarie ← Latin lumen "light"); Wikipedia
  "Light fixture" (luminaire = a complete electric lighting unit). The
  1st translucent ("Frosted glass is translucent.") is kept.

## FIXES

### Parts that did not assemble to the word (39 words)

Rule: parts' `t` concatenated must equal the headword; bound stems are used
where a vowel drops (education precedent: `educat- + -ion`).

- **liber (2):** liberated: liberate + -ed → **liberat- + -ed**;
  liberator: liberate + -or → **liberat- + -or**.
- **equi (8):** equal: equi- + -al → **equ- + -al**; equation: equi- +
  -ation → **equ- + -ation**; equator: equi- + -ator → **equ- + -ator**;
  equilibrium: equi- + libra + -ium → **equi- + libr- + -ium**;
  equanimity: equi- + anim- + -ity → **equ- + anim- + -ity**; equitable:
  equity + -able → **equit- + -able**; equivalence: equivalent + -ce →
  **equi- + val- + -ence**; equate: equi- + -ate → **equ- + -ate**.
- **lev (7):** elevator: elevate + -or → **e- + lev- + -ator**; levitation:
  levitate + -ion → **lev- + -itation**; alleviation: alleviate + -ion →
  **allevi- + -ation**; elevation: elevate + -ion → **elevat- + -ion**;
  elevated: elevate + -ed → **elevat- + -ed**; relevance: relevant + -ce
  → **relevan- + -ce**; relievable: relieve + -able → **reliev- +
  -able**.
- **vor (11):** -vore family now uses combining-form first parts so the
  parts assemble: carnivore **carni- + vor- + -e**; herbivore **herbi- +
  vor- + -e**; carnivorous **carni- + vor- + -ous**; herbivorous **herbi-
  + vor- + -ous**; insectivore **insecti- + vor- + -e**; insectivorous
  **insecti- + vor- + -ous**; frugivore **frugi- + vor- + -e**; piscivore
  **pisci- + vor- + -e**; detritivore **detriti- + vor- + -e**; granivore
  **grani- + vor- + -e**; nectarivore **nectari- + vor- + -e**. (folivore
  foli- and locavore loca- already assembled.)
- **luc (11):** illumination: illuminate + -ion → **illuminat- + -ion**;
  luminosity: luminous + -ity → **luminos- + -ity**; luminescence: lum- +
  -escence → **lumin- + -escence**; luminescent: lum- + -escent →
  **lumin- + -escent**; elucidation: elucidate + -ion → **elucidat- +
  -ion**; pellucid: per- + luc- + -id → **pel- + lucid** (per- assimilated
  before l); bioluminescence: bio- + lum- + -escence → **bio- + lumin- +
  -escence**; illuminant: illuminate + -ant → **illumin- + -ant** (not
  illuminat- + -ant, which gives "illuminatant"); illuminating: illuminate
  + -ing → **illuminat- + -ing**; luciferin: luc- + fer- + -in →
  **lucifer- + -in**; noctilucent: noct- + luc- + -ent → **nocti- + luc-
  + -ent**.

### Sound-change exceptions — parts kept, note added (5 words)

- **deliver**: parts de- + liber- kept (concatenates to "deliber", not
  "deliver"); note added: "b→v の音変化：ラテン語 dēlīberāre（de-＋
  liberare「自由にする」）→ deliver". Etymonline confirms deliver ← Late
  Latin dēlīberāre, de- + liberare "to free", from liber "free" — deliver
  IS liber-, unlike deliberate.
- **relieve**: parts re- + lev- kept; note added: "lev- は relieve では
  liev- の形（e→ie；ラテン語 relevare 由来）".
- **relief**: parts re- + lev- kept; note added: "lev- は relief では
  lief- の形（e→ie；ラテン語 relevare 由来）".
- **leaven**: parts lev- + -en kept; note added: "lev- は leaven では
  leav- の形（ラテン語 levamen 由来で a が残る）". Webster's 1913 lists
  leaven among the levare family (cf. alleviate, elevate, levy).
- **devour**: parts de- + vor- kept; note added: "vor- は devour では
  vour- の形（母音変化；ラテン語 devorare 由来）".

### Hyphenated headwords (3 words)

- **pre-migration / post-migration / out-migration**: parts pre-/post-/
  out- + migration kept; note gained "（見出し語はハイフン付き）" —
  hyphenated words have precedent in data.json.

### Systematic clean-ups (applied to all words)

- 83 PDF line-wrap newlines removed from `example.ja` fields (joined with
  no space; e.g. "自由な\n考え" → "自由な考え"); all string fields
  trimmed. No English example contained a newline.
- `grades: ["pre1"]` added to every word; `videoGrades: ["pre1"]` added
  to every video word (Gemini's JSON carried neither). `note: ""` kept
  (batch7 / batch8-run6 form).

## KEPT — conditional-but-kept, with reasoning

### Conditional video words (11 remaining; notes kept as-is)

- **liberation** — B1, easier than pre1 standard (CEFR-J noun B1).
- **migrate / emigrate** — not in CEFR-J or NGSL; dictionary-verified
  (MW headwords; migrate from Latin migrāre).
- **equal** — grade differs by part of speech (adj B1, noun/verb B2;
  CEFR-J confirms).
- **elevate** — not in CEFR-J or NGSL; dictionary-verified.
- **elevator** — A2 (CEFR-J noun A2), easier than pre1 standard.
- **carnivore / herbivore** — not in CEFR-J or NGSL; C1-level standard
  dictionary words (MW headwords).
- **lucid / luminous** — not in CEFR-J or NGSL; dictionary-verified
  (MW headwords).
- **illuminate** — B1 (CEFR-J verb B1), easier than pre1 standard.

### Rare / technical words verified and kept

- **commigrate** — wordinfo.info full entry (verb, "to move together in a
  body"; Latin commigrare, com- + migrāre); Wiktionary lists English
  "commigrate" under Latin commigrō. Note already says ややまれな語.
- **intermigrate** — Dictionary.com lists it as a derived form of
  migrate; RedKiwi definition confirms. Note already says まれな語.
- **remigrate / remigration** — MW Unabridged defines remigrate "to
  migrate again or back"; Cambridge has remigrate; MW has remigration
  (first known use 1608). Note: remigration sense 2 is politically
  charged (forced return); Gemini's example is neutral.
- **nonmigratory** — MW + Cambridge headwords ("not migratory").
- **migrationist** — Wiktionary derived term of migration; MW has a
  MIGRATIONIST entry ("a person who assigns primary importance to
  migration..."). Meaning 移住論者 matches.
- **pre-migration** — Cambridge headword (adjective).
- **post-migration** — Wiktionary has "postmigration" (adjective, "After
  migration"); the hyphenated form is standard in academic use
  (pre-migration / migration / post-migration phases, APA/PubMed).
- **out-migration** — Dictionary.com headword (noun); MeSH entry term.
- **nonliberal** — Wiktionary entry (adjective "Not liberal"; noun
  "Somebody who is not a liberal"); Dictionary.com lists it as a derived
  form of liberal. Transparent non- + liberal formation.
- **liberationist** — Dictionary.com headword (noun + adjective).
- **redeliver** — MW headword ("to deliver (something) again", first
  known use c. 1623).
- **undelivered** — Dictionary.com + Cambridge + MW headwords.
- **liberated** — MW adjective headword (first known use 1887); Oxford
  5000 B2. Gemini's meaning "解放された" is the plain past-participle
  sense; the example ("She leads a liberated life.") fits the MW
  adjective sense.
- **illiberal** — MW + Oxford Learner's + Dictionary.com headwords (Latin
  illiberalis, in- + liberalis).
- **devourer** — MW lists "devourer noun" under devour; Collins derived
  form; Wiktionary headword.
- **granivore / nectarivore / folivore / detritivore** — Wikipedia "List
  of feeding behaviours" + ScienceDirect confirm all four.
- **frugivore / piscivore / locavore** — MW locavore headword (2005,
  local + -vore); Government of Canada Language Portal lists all three.
- **relucent** — American Heritage / Collins headword ("Reflecting light;
  shining"); Collins marks it archaic — note already says やや文語的.
- **noctilucent** — Etymonline (Latin noct- + lucentem, present participle
  of lucere "to shine").
- **luciferin** — MW headword ("any of various organic substances in
  luminescent organisms..."); first known use 1888; from Latin lūcifer.
- **illuminant** — Dictionary.com headword (noun + adjective).
- **illuminating** — Oxford Learner's adjective headword; MW adjective
  ("providing insight, clarity", first known use 1644).
- **luminaire** — see swap above (Etymonline / Wikipedia).
- **levitate / levitation** — Etymonline: levitate from Latin levitas
  "lightness" (modeled on gravitate); levity from levitas, akin to levare.
- **levy / leaven** — levare family: Webster's 1913 derives lever/levee
  from Old French lever "to raise", Latin levare, and lists leaven /
  alleviate / elevate / levy as related.
- **cantilever** — MW headword; etymology "probably from cant + -i- +
  lever" (MW / Etymonline / Dictionary.com) — the first element is
  uncertain (earliest form c. 1610 was "cantlapper"; Spanish "can" is an
  alternative). Gemini's parts canti- + lever follow the standard
  probable analysis; kept.
- **relievable** — Webster's 1913 + Noah Webster 1828 headword ("Capable
  of being relieved"); regular -able formation.
- **unrelieved** — WordNet / Wordsmyth ("not lessened or diminished").
- **immigration** — meaning uses the 入国審査 sense ("Please go through
  immigration."), consistent with its example; the primary sense
  (移住・移民) is the same word's other sense. Kept as-is.

### Standard headwords verified in grouped dictionary checks

liberal, liberate, liberally, liberalism, liberalize, liberator,
libertine, deliverance, migration, immigration, emigration, migratory,
migrant, transmigrate, transmigration, immigrate, emigrant, equivalent,
equation, equator, equilibrium, equinox, equilateral, equity, equitable,
equidistant, equatorial, equivocal, equanimity, inequality, unequal,
equally, equivalence, equate, elevate, relevant, relieve, relief, lever,
leverage, alleviate, alleviation, elevation, elevated, relevance, levity,
relevantly, irrelevance, unrelieved, voracious, carnivorous, herbivorous,
insectivore, insectivorous, voracity, voraciously, lucid, illumination,
translucent, luminary, luminosity, luminescence, luminescent, elucidate,
elucidation, lucidity, lucidly, pellucid, bioluminescence, lumen, lucent.

## Open items for the coordinator

1. **liber- video slot**: 2 video words left (liberal, liberation).
   Candidates from added: liberate / liberalize / deliver. Coordinator
   decides whether to promote one or leave 2.
2. **vor- video slot**: 2 video words left (carnivore, herbivore).
   Candidates from added: devour / voracious / insectivore. Coordinator
   decides whether to promote one or leave 2.
3. **Grade re-check at video production**: 11 conditional video words
   remain (liberation, migrate, emigrate, equal, elevate, elevator,
   carnivore, herbivore, lucid, luminous, illuminate) — re-check grades
   when the videos are produced, as usual.
4. **No unresolved words**: every one of the 138 source words was either
   verified against a dictionary, fixed with a recorded reason, or dropped
   with a recorded reason. The three items left open at the last check
   (nonliberal, luciferin, cantilever) were all resolved by direct
   dictionary verification in the final round.
