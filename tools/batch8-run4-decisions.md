# Batch 8 Run 8D — Verification Decisions (準1級 roots: manu- / struct- / rupt- / sens- / nov- / vol-)

Verified 2026-12-27. Every word checked directly against dictionaries
(Etymonline, Merriam-Webster, Oxford Learner's, Dictionary.com, Collins,
Wiktionary, Free Dictionary); Gemini's claims were not trusted. Common
headwords were checked via grouped Oxford/MW lookup plus CEFR-J v1.5 and
NGSL 1.2; rare or doubtful words were checked individually.
Source: `gemini-grade-roots-run4-pymupdf.txt` (txt JSON authoritative over
the confirmation tables — the tables and JSON disagree on word names in
places, e.g. the novelty variant below).
Duplicates checked case-insensitively against `data.json` (2,925 words) and
within the run. `data.json` was NOT modified.

## Counts

| prefix | raw video | raw added | final video | final added | final total |
|--------|----------:|----------:|------------:|------------:|------------:|
| manu- | 3 | 20 | 3 | 16 | 19 |
| struct- | 3 | 20 | 3 | 16 | 19 |
| rupt- | 3 | 22 | 3 | 17 | 20 |
| sens- | 3 | 22 | 3 | 15 | 18 |
| nov- | 3 | 22 | 3 | 17 | 20 |
| vol- | 3 | 22 | 1 | 12 | 13 |
| **total** | **18** | **128** | **16** | **93** | **109** |

Raw 146 entries (18 video + 128 added) → 137 unique words after dedup of
9 video-word repeats inside the added lists → final **109 (16 video + 93
added)** after 28 drops. Total drops from raw: 37.

CEFR-J check (`tools/cefr-j-wordlist-v1.5.csv` + `tools/ngsl-rank.csv`):
video words confirmed B2 — manufacture, manipulate, instruct, erupt,
corrupt, disrupt, sensible, consensus, innovation, benevolence. Conditional
video words are 6, not 5: manuscript (unlisted in both), structure (A2),
**destruction (CEFR-J B1 / NGSL B2 — new finding; the state file listed
only 5)**, sense (noun A2 / verb B2 — POS-dependent), novel (A2),
renovate (unlisted in both). Each keeps a conditional note.

Parsing note: the txt interleaves two copies of the document at chunk
level; 15 parse fragments failed but were duplicate fragments only — no
word is missing (137 unique words recovered). Two content variants exist
for some words: **manufacture** (video verb "製造する" vs added noun
"製造業", note says 除外推奨 — added side dropped) and **novelty** (one
variant wrongly carries videoGrades + a note about innovation; the clean
added variant, no videoGrades, was used). **interrupt**'s note in one copy
is corrupted by interleaving ("inter- company went bankrupt") — the word
is dropped as a duplicate anyway.

## Video-word changes

**voluntary DROPPED** — duplicate of `pre2plus-ary` in data.json (grades
pre2plus, added). NGSL B2 confirmed, but the duplicate rule removes it.
**No promotion made.** Promotion candidates (coordinator decides):
volition (strongest — MW-confirmed vol- "wish" word), involuntary,
malevolence.

**malevolent DROPPED** — duplicate of `pre2plus-mal` in data.json (grades
pre2plus, added). Real word (Oxford/MW confirmed; Latin malevolent- <
male "ill" + volent- "wishing", from velle), but the duplicate rule
removes it. Same promotion candidates as above.

**benevolence KEPT as video, pending coordinator decision** — duplicates
`pre2plus-bene` added in data.json, but the task instructed NOT to drop
it. B2 confirmed (CEFR-J/NGSL); the note records the duplication and
that the final call is the coordinator's. Lean keep-as-video. If the
coordinator drops it, vol- video is empty — candidates volition /
involuntary / malevolence (listed above, not decided here).

All other 13 video words kept: manipulate, manufacture, manuscript;
instruct, structure, destruction; erupt, corrupt, disrupt; sense,
sensible, consensus; innovation, novel, renovate.

## DROPS (28 from the 137 unique words)

### Duplicates against data.json (17)

1. **abrupt** (rupt added) — already in pack `pre2plus-ab` (pre2plus, added).
2. **benevolent** (vol added) — already in pack `pre2plus-bene` (pre2plus, added).
3. **construct** (struct added) — already in pack `pre2-co` (pre2, added).
4. **destructive** (struct added) — already in pack `suf-ive` (pre2, added).
5. **extrasensory** (sens added) — already in pack `pre2-extra` (pre2, added).
6. **hypersensitive** (sens added) — already in pack `pre2plus-hyper` (pre2plus, added).
7. **infrastructure** (struct added) — already in pack `pre2plus-infra` (pre2plus, VIDEO).
8. **interrupt** (rupt added) — already in pack `inter` (g3+pre2, VIDEO).
9. **manual** (manu added) — already in pack `suf-al` (pre2, added).
10. **nonsense** (sens added) — already in pack `pre2-non` (pre2, VIDEO).
11. **novelist** (nov added) — already in pack `grade2-ist` (g2, added).
12. **obstruct** (struct added) — already in pack `pre2plus-ob` (pre2plus, added).
13. **sensitive** (sens added) — already in pack `suf-ive` (pre2, added).
14. **sensory** (sens added) — already in pack `grade2-ory` (g2, added).
15. **volunteer** (vol added) — already in pack `pre2plus-eer` (pre2plus, VIDEO).
16. **voluntary** (vol VIDEO) — already in pack `pre2plus-ary` (pre2plus, added). See "Video-word changes".
17. **malevolent** (vol VIDEO) — already in pack `pre2plus-mal` (pre2plus, added). See "Video-word changes".

### Video/added internal duplicates (9, removed at dedup)

The added lists repeat the video words (manufacture as a noun; corrupt,
disrupt, consensus, sensible, novel, renovate, benevolence, malevolent).
The video side was kept in every case; the added side was dropped.
**manufacture** (added noun "製造業") is the one the brief named —
video verb "製造する" kept. Note: malevolent's video side was then
dropped as a data.json duplicate (above), so malevolent is gone entirely.

### Wrong root (9)

18. **mandarin** (manu added) — NOT manu-: Portuguese mandarim ← Malay
    menteri ← Sanskrit mantrin "counsellor" (PIE *men- "think").
    Etymonline/Oxford.
19. **mansion** (manu added) — NOT manu-: Latin mansio < manere "to
    remain, stay" (PIE *men- "remain"). Etymonline.
20. **novena** (nov added) — NOT nov-: Latin novem "nine" (a nine-day
    devotion); the nov- here is novem, not novus "new".
21. **regenerate** (nov added) — NOT nov-: re- + generare (gen-
    "produce, beget"); no nov-.
22. **volution** (vol added) — NOT vol- ("wish"): Latin volvere "to
    roll".
23. **revolt** (vol added) — NOT vol-: Latin revolvere = re- + volvere
    "to roll back" (Etymonline/MW/Oxford).
24. **volume** (vol added) — NOT vol-: Latin volumen "a roll, a scroll"
    < volvere.
25. **voluminous** (vol added) — same volvere family as volume.
26. **voluble** (vol added) — NOT vol-: Latin volubilis "rolling,
    turning" < volvere.

### Not a dictionary headword (1)

27. **nonbankrupt** (rupt added) — no headword in MW/Oxford/
    Dictionary.com; only academic-paper usage as a technical label
    ("nonbankrupt firms/households").

### Phrase, not a headword (1)

28. **voluntarily-funded** (vol added) — adverb + participle phrase
    ("100% voluntarily funded", WFP/UN usage); no dictionary headword.
    Reverso: "We couldn't find this entry."

## FIXES (67 words parts + 14 words fields)

### Parts that did not assemble to the word

manu- (8): **manufacture** manu-+fact → manu-+fact+-ure;
**manipulate** mani-+pul → mani-+pul+-ate; **amanuensis** a-+manu- →
a-+manu-+-ensis; **emancipate** e-+mancip → e-+mancip+-ate;
**emancipation** e-+mancip → e-+mancip+-ation; **manciple** man-+cap →
mancip-+-le; **mandate** man-+dare → mand-+-ate; **manipulation**
mani-+pul → mani-+pul+-ation.

struct- (16): **destruction** de-+struct → de-+struct+-ion;
**constructive** con-+struct → construct+-ive; **deconstruct**
de-+struct → de-+construct; **indestructible** in-+destruct →
in-+destruct+-ible; **industrial** indu-+stru → industri-+-al;
**industry** indu-+stru → indu-+stry; **instruction** in-+struct →
in-+struct+-ion; **instructor** in-+struct → in-+struct+-or;
**instrument** in-+stru → in-+stru-+-ment; **misconstrue** mis-+constru
→ mis-+construe; **obstruction** ob-+struct → obstruct+-ion;
**reconstruct** re-+struct → re-+construct; **restructure** re-+struct
→ re-+struct+-ure; **substructure** sub-+struct → sub-+struct+-ure;
**superstructure** super-+struct → super-+struct+-ure;
**unstructured** un-+struct → un-+structured.

rupt- (14): **abruptly** ab-+rupt → abrupt+-ly; **bankruptcy**
bank+rupt → bank+rupt+-cy; **corruptible** cor-+rupt → corrupt+-ible;
**corruption** cor-+rupt → cor-+rupt+-ion; **disrupter** dis-+rupt →
disrupt+-er; **disruption** dis-+rupt → dis-+rupt+-ion; **disruptive**
dis-+rupt → dis-+rupt+-ive; **eruption** e-+rupt → e-+rupt+-ion;
**eruptive** e-+rupt → e-+rupt+-ive; **incorruptible** in-+corrupt →
in-+corruptible; **interruption** inter-+rupt → interrupt+-ion;
**irruption** ir-+rupt → ir-+rupt+-ion; **ruptured** rupt →
rupture+-d; **uninterrupted** un-+inter-+rupt → un-+interrupted.

sens- (8): **consensus** con-+sens → con-+sens-+-us; **sense** sens →
sens-+-e; **desensitize** de-+sens → de-+sensitize; **presentiment**
pre-+senti → pre-+senti-+-ment; **sensitivity** sens+-ivity →
sensitiv-+-ity; **sensitize** sens+-ize → sensit-+-ize; **sentient**
senti → senti-+-ent; **resentment** re-+sent → resent+-ment.

nov- (10): **innovate** in-+nov → in-+nov+-ate; **innovatively**
in-+nov → innovative+-ly; **innovator** in-+nov+-or → in-+nov+-ator;
**nouveau** nouv → single part "nouveau" (French loan);
**nova** nov → nov-+-a; **novelle** nov → single part "novelle"
(Italian novella); **novelty** nov+-ty → novel+-ty (assembles as-is;
no e-drop — the earlier "e脱落" note was wrong and was removed);
**novitiate** nov+-iate → noviti-+-ate; **renewal** re-+new →
re-+new+-al; **unrenovated** un-+renovate → un-+renovated.

vol- (11): **benevolently** bene-+vol → benevolent+-ly;
**involuntary** in-+vol → in-+voluntary; **malevolence** male-+vol →
male-+vol+-ence; **malevolently** male-+vol → malevolent+-ly;
**nonvoluntary** non-+vol → non-+voluntary; **volitional** vol+-ional
→ volition+-al; **volitive** vol+-ive → volit-+-ive; **voluntarily**
vol+-arily → voluntary+-ly (y→i, see below); **voluntarism** vol+-ism
→ voluntar-+-ism; **voluntarist** vol+-ist → voluntar-+-ist;
**voluntaryism** vol+-ism → voluntary+-ism.

All other kept words' parts already assemble. Two documented exceptions
(parts do not concatenate, note records why): **maneuver** (manu- +
opera → manuopera, spelling change via Old French manuopera) and
**voluntarily** (voluntary + -ly with y→i).

### Meaning / example / how / note corrections (14 words)

- **manipulate**: example en "He tried to manipulate the public
  opinion." → "He tried to manipulate public opinion."; example ja
  fixed a line-join loss ("彼世論を" → "彼は世論を").
- **rupture**: example used the verb ("A pipe ruptured in the
  basement.") against the noun meaning 破裂 → noun example: "A sudden
  rupture in the pipe caused a leak." / "パイプの突然の破裂が水漏れを
  引き起こした。"
- **recommend**: how "「託す」→「勧める」" → "「良いものとして託す」→
  「勧める」".
- **destruction**: how "「建てたものを崩す」→「破壊」" → "「建てたものを
  崩すこと」→「破壊」"; note gained the CEFR-J B1 conditional.
- **benevolence**: note rewritten — duplication with pre2plus-bene,
  B2 confirmed, final call to the coordinator.
- **nonnovel**: meaning "小説ではない" → "小説でない作品"; note gained
  "Collins に見出しあり" (Collins headword: "a literary work that is
  not a novel").
- **novelle**: note gained Italian etymology (novella ← Latin novellus).
- **nouveau**: note gained Latin novus "新しい".
- **maneuver**: note gained the Old French manuopera spelling change.
- **emancipation**: how set (was null): "「手から解き放たれたこと」→
  「解放」".
- **industry**: note gained Latin etymology (industria ← indu "中に" +
  struere "建てる", Etymonline).
- **industrial**: note gained the same indu + struere origin
  (industrius).
- **mandate**: note gained manu- + dare → mandare "委ねる".
- **voluntarily**: note gained "y→i（voluntary＋-ly）".

### Systematic clean-ups (applied to all words)

- Leading/trailing spaces trimmed in every string field; runs of
  multiple spaces collapsed (incl. double spaces in bankrupt's,
  novelty's and volition's example en).
- Single spaces between CJK characters removed (PDF line-join
  artifacts; 21 instances, e.g. manufacture's, benevolence's and novel's
  example ja). Batch 7 clean JSON has none.
- Parts `t`/`g` values with stray spaces fixed (e.g. " 委ねる" →
  "委ねる", " 握る" → "握る", " 新しい" → "新しい").
- "→ " normalised to "→" in how fields.
- instrument's meaning looked like "器��" in the terminal table view —
  checked: the canonical data holds "器具" (U+5668 U+5177); no mojibake
  in the source. No change made.

## KEPT — conditional-but-kept, with reasoning

- **benevolence** (vol video): see "Video-word changes". B2 confirmed;
  kept per task instruction; coordinator decides finally.
- **Conditional video words (6)**: manuscript, structure, destruction,
  sense, novel, renovate — notes record the condition (see Counts).
- **handicraft** (manu added): native English hand + craft, NOT Latin
  manu- — parts assemble, meaning correct; the brief's rule 4 is semantic
  consistency ("手"に関係する語). Note already says "manu- ではなく英語
  固有語根". Same treatment as batch 7's encrypt/endemic precedent.
- **renew / renewal** (nov added): native English "new", not Latin nov-
  — same reasoning; notes already say "英語固有語根 new".
- **maneuver / voluntarily**: spelling-change exceptions, noted (see
  FIXES).
- **Rare/technical words kept with honest notes** (all individually
  dictionary-verified): amanuensis (MW/Oxford; āmanuensis = ā- + manu-
  + -ensis, "one employed to write from dictation"); manciple
  (MW/Dictionary.com/Collins/Etymonline; manceps = man(us) + -cep-
  (capere)); manumit (MW; manumittere = manus + mittere); irrupt
  (Oxford/MW, formal, in- + rumpere); irruption (Free Dictionary/
  Etymonline, 1570s); disrupter (Dictionary.com derived form of
  disrupt); novelle (Wiktionary; short novel/novella < Italian novella);
  novitiate (Oxford; period of being a novice / a novice); nonnovel
  (Collins headword); volitive (Collins/Dictionary.com; "expressing a
  wish"); volitional (MW/Dictionary.com; volition + -al); voluntarism
  (Dictionary.com/Collins/Wiktionary); voluntarist (derived form);
  voluntaryism (Dictionary.com/Wiktionary; political-philosophy term);
  unrenovated (Dictionary.com derived form under renovate); presentiment
  (MW/Oxford; Latin praesentire = prae- + sentire); sentient (MW/Oxford;
  Latin sentient-, participle of sentire); sensitize (Oxford; parts
  sensit- + -ize).

## Open items for the coordinator

1. **vol- video slot**: only benevolence remains, pending its final
   decision. If dropped, promote one of volition / involuntary /
   malevolence (verified real vol- "wish" words; volition strongest).
2. **destruction conditional** (CEFR-J B1) — the 6th conditional video
   word, beyond the 5 in the state file.
3. **novelty variant discrepancy**: one txt copy carries videoGrades +
   a note about innovation on novelty; the clean added variant (no
   videoGrades) was used. Worth a glance at the merge step.
4. **No word left unverified.** Every kept word was checked against a
   dictionary (individual lookup for rare/doubtful words; grouped
   Oxford/MW lookup + CEFR-J/NGSL for common headwords). No
   fabrication was found among the kept words.
