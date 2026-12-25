# Batch 7 Run 7A — Verification Decisions (1級 prefixes: astro- / back- / belli- / crypto- / demo-)

Verified 2026-12-26. Every word checked directly against dictionaries
(Etymonline, Merriam-Webster, Oxford Learner's, Wiktionary, Cambridge,
Dictionary.com, Collins, Britannica, Wikipedia); Gemini's claims were not trusted.
Source: `gemini-grade1-prefix-run1-pymupdf.txt` (txt JSON authoritative).
Duplicates checked case-insensitively against `data.json` (2,616 words, 85 prefix
packs + 52 suffix packs) and within the run.

## Counts

| prefix | raw video | raw added | final video | final added | final total |
|--------|----------:|----------:|------------:|------------:|------------:|
| astro- | 3 | 20 | 2 | 20 | 22 |
| back- | 3 | 20 | 3 | 19 | 22 |
| belli- | 3 | 20 | 3 | 17 | 20 |
| crypto- | 3 | 20 | 3 | 20 | 23 |
| demo- | 3 | 20 | 3 | 15 | 18 |
| **total** | **15** | **100** | **14** | **91** | **105** |

Raw 115 (15 video + 100 added) → final **105 (14 video + 91 added)**. 10 drops.

CEFR-J check (`tools/cefr-j-wordlist-v1.5.csv`): NONE of the 15 video words
appears in CEFR-J v1.5 — all are above its range, so it cannot confirm 1級
level either way. No video word is conditional except asteroid (see below).

Parsing note: the txt contains each prefix JSON twice; 8 entries were
truncated/corrupted in the first copy (astrobotany, backpedal, bellicose,
bellona, cryptography, cryptically, democratization, syndemic) — all recovered
complete from the second copy. `rebeldom` was recovered from the interleaved
tail of the txt (its full entry is present there) and then checked against
data.json (see DROPS).

## Video-word changes

**asteroid DROPPED** — duplicate of `pre1-oid` in data.json (already a pre1
video word there, grades pre1, videoGrades pre1). This also supports the
"closer to pre1" conditional note from the brief: asteroid is real and its
decomposition is transparent (aster- + -oid), but the duplicate rule removes
it. **No promotion made.** No obvious same-pack added word is the natural
video replacement (candidates astrophotography / astrometry are neither an
obvious video pick). Coordinator decides.

All other 14 video words kept as-is: astrophysics, astrobiology; backlash,
backfire, backtrack; belligerent, bellicose, belligerence; cryptography,
cryptic, cryptocurrency; demography, demagogue, democratization.

## DROPS (10)

### Duplicates against data.json (6)

1. **asteroid** (video) — already in pack `pre1-oid` (grades pre1, video,
   videoGrades pre1). See "Video-word changes" above.
2. **backward** (back added) — already in pack `grade2-ward` (g2, video,
   videoGrades g2).
3. **democracy** (demo added) — already in pack `pre2plus-acy` (pre2plus,
   video, videoGrades pre2plus, level B1).
4. **epidemic** (demo added) — already in pack `grade2-epi` (g2, video,
   videoGrades g2).
5. **pandemic** (demo added) — already in pack `pre1-pan` (pre1, video,
   videoGrades pre1, level B2).
6. **rebeldom** (belli added) — already in pack `pre2plus-dom` (grades
   pre2plus, meaning 反乱状態、反乱軍). Dictionary.com confirms the word is
   real (rebel + -dom, first recorded 1855–60), but the duplicate rule
   removes it.

### Not real / not a general word (2)

7. **prebellicose** (belli added) — **fabrication; no dictionary headword
   found anywhere.** Wiktionary's bellicose derived-terms list gives
   antibellicose, bellicosely, bellicoseness, nonbellicose, unbellicose;
   Dictionary.com lists bellicosity, bellicosely, unbellicose — no
   prebellicose.
8. **bellona** (belli added) — **proper noun only.** Wikipedia: Bellona is the
   ancient Roman goddess of war; the name comes from Duellona < duellum
   (war). No common-noun sense. The given part "-ona（女神名接尾辞）" is not
   a suffix.

### Decomposition / form (2)

9. **demos** (demo added) — real Wiktionary headword (the ordinary citizens
   of an ancient Greek city-state; the common populace), BUT dropped: it is
   not a demo- + -s formation — it IS the Greek noun dēmos itself, so the
   given parts are fake — and it is homographic with the plural of "demo"
   (demonstration), which would confuse the app's quiz. (Its example also
   carried a line-join spacing loss: "Athens,the demos".)
10. **demographics** (demo added) — plural whose singular (demographic) is in
    the pack, per the task rule. **Borderline — flag for coordinator:** as a
    noun it has a distinct sense (population statistics / customer-segment
    data) from adjective/noun "demographic", so reinstatement is defensible.

## FIXES (25 words)

### Parts that did not assemble to the word

- **astroid**: astro- + -oid → astr- + -oid ("astrooid" is wrong; astr- +
  -oid = astroid). Math curve (hypocycloid, four cusps).
- **antebellum**: ante- + bell- → ante- + **bellum** (ante- + bell- gives
  "antebell", not "antebellum").
- **postbellum**: post- + bell- → post- + **bellum** (same reason). Note
  gained US Civil War context for symmetry with antebellum.
- **rebel**: re- + bell- → re- + **bel-** (re- + bell- gives "rebell", not
  "rebel"). Latin rebellis < re- + bellum.
- **unrebellious**: un- + re- + bell- → un- + **rebellious** (the given
  parts assemble only to "unrebell").
- **cryptanalysis**: crypto- + analysis → **crypt-** + analysis
  (o-drop before a vowel; crypto- + analysis gives "cryptoanalysis").
- **cryptonym**: crypto- + -onym → **crypt-** + -onym (crypto- + -onym
  gives "cryptoonym"). Etymonline: "private, secret, or hidden name," 1868,
  from crypto- + -onym; American Heritage: "a code name or secret name".

### Meaning / note corrections (dictionary evidence)

- **astrosphere**: meaning "アストロ sphere（恒星風圏）" → **"恒星風圏"**.
  Astrophysics term: the vast tailed bubble-like volume around a star; the
  heliosphere is our Sun's astrosphere.
- **astrometeorology**: note now clarifies it is the old astrological
  weather-forecasting discipline (study of theoretical effects of
  astronomical bodies on earth's atmosphere; also meteorological astrology),
  not modern meteorology. Meaning 天体気象学 kept (dictionary sense).
- **cryptochannel**: meaning "暗号化通信路" → **"暗号通信システム"**;
  example ja updated to match. Wikipedia + ATIS glossary: a complete system
  of crypto-communications between two or more holders — a system, not just
  a channel. Note added.
- **cryptomnesia**: meaning "潜在記憶（思い込みの記憶）" → **"潜在記憶の再
  出現"**; note added: forgotten memory returning as if original creation
  (unconscious plagiarism). MW Medical / Dictionary.com / Wiktionary.
- **cryptoviral**: note strengthened — technical/rare adjective from
  "cryptoviral extortion" (Young & Yung, cryptovirology literature).
- **cobelligerent**: meaning "共同交戦国の" → **"共同交戦国"** (the example
  uses it as a noun plural: "operated as cobelligerents"); note added that
  it is also an adjective. Wikipedia: co-belligerents are states engaged in
  a conflict with a common enemy.
- **backbench**: meaning "平議員席" → **"後列議席（平議員）"**; how and note
  updated (noun = the back benches; attributive "平議員の" also common, as
  in the example "Backbench lawmakers").
- **bellicosely**: gloss "-cosely（〜に満ちて）" → **"〜のように"**; how
  reworded accordingly.
- **demometry**: note → "専門用語寄り" (real technical term in demography
  literature: Loriaux 2005, demometry = measurement of phenomena/frequency
  vs demology).
- **demotic**: note gained o-drop clarification (demo- + -tic). Vocabulary.com:
  "of or for the common people."
- **crypt**: how aligned to its single part ("隠された場所" → "地下納骨堂");
  note added: it is the crypt- root itself. (CoMo Science: "a subterranean
  chamber or vault".)

### Honest-note additions (decomposition-uncertain or rare words)

- **backbreaker**: note — back here is "背中" (body part), not back-
  "後ろへ". MW: "extremely arduous, exhausting".
- **backhand**: note — back here is "手の甲（手の裏側）", not back- "後ろへ".
- **bellicist**: note gained "まれな語" (Wiktionary/MW: "one who advocates
  war"; from Latin bellicus + -ist).
- **imbellic**: note → "古語・まれな語" (Latin imbellis "unwarlike"; "not
  warlike, peaceful", archaic).
- **encrypt**: note — the forming prefix is en-, crypt- is the root
  ("隠す"); kept as a crypto-family word (Collins: "from en- + crypt").
  Same treatment as the batch-5 "archive" precedent.
- **endemic**: note — dem- is the root inside (en- + dem- + -ic), not the
  prefix demo-.
- **syndemic**: note — dem- is the root inside (syn- + dem- + -ic);
  synergy + epidemic coinage (Merrill Singer, 1990s; Lancet 2017).
- **astrometeorology / astrosphere / cryptochannel / cryptomnesia /
  cryptoviral / demometry**: see meaning/note corrections above.

### Systematic clean-ups (applied to all words)

- Leading/trailing spaces trimmed in every string field; runs of multiple
  spaces collapsed (incl. double space in cryptically's example ja).
- "→ " normalised to "→" in how fields.
- Parts `t` values with stray spaces fixed (e.g. "- bleme" → "-bleme",
  "- oid" → "-oid", "- tic" → "-tic", "- cratically" → "-cratically").

## KEPT — conditional-but-kept, with reasoning

- **back- video trio (backlash / backfire / backtrack)**: idiomatic, not
  part-sum; how=null with the note about 土着の接頭辞 (already in the
  source). All three confirmed as MW headwords (backlash 1815, backfire
  1801, backtrack 1870).
- **backbreaker / backhand**: back is the body-part/reversed-side sense,
  not back- "後ろへ" — noted, kept.
- **backlog**: bridge uncertain — the note "分解の橋渡しが不確か" stays.
- **encrypt**: forming prefix is en-, crypt- is the root — noted, kept as a
  crypto-family word.
- **endemic / syndemic** (epidemic/pandemic dropped as dups): dem- is the
  root inside, not the prefix demo- — noted, kept.
- **demotic**: demo- + -tic with o-drop — noted, kept.
- **demagogue / demagogic / demagogism / demagoguery**: dem- (o-drop before
  a vowel) + -agogue etc.; parts as given are correct. MW: dēmagōgós from
  dêmos + -agōgos "leading". demagogism confirmed (Dictionary.com: variant
  of demagoguism, first recorded 1835–45).
- **antebellum / postbellum**: parts fixed to ante-/post- + bellum; kept.
  Both are standard (US Civil War period terms).
- **rebel / rebellion / rebellious / unrebellious**: parts fixed where
  needed; kept. Etymology confirmed (Latin rebellis < re- + bellum).
- **Rare/technical words kept with honest notes**: astromancy (Wiktionary:
  divination by the stars), astroparticle (subatomic particle of cosmic
  origin), astrobleme (Dictionary.com: erosional scar from cosmic-body
  impact; Etymonline 1961, coined by Dietz), astrobotany (Wikipedia: study
  of plants in space; term coined 1945 by Tikhov), astrodome (MW:
  transparent dome for celestial observations, 1941), astrograph
  (Dictionary.com: telescope for astrophotography), astrocompass (Wikipedia:
  navigational tool for true north), cryptobiosis ("hidden life", suspended
  animation; Keilin 1959; tardigrades), cryptophyte (Encyclopedia.com /
  Dictionary of Ecology: Raunkiaer life-form, perennating bud below
  ground/water), cryptoporticus (Wiktionary/TERMIUM: vaulted arcade in
  Roman architecture, semi-subterranean), cryptogenic (MW Medical headword:
  of unknown origin), crypticness (Wiktionary: "the quality of being
  cryptic"), cryptonym (Etymonline 1868; see FIXES), bellicist (MW:
  "one who advocates war"), bellipotent (Webster 1913: "Mighty in war" [R.],
  rare), debellate (Wiktionary: first attested 1611, Latin dēbellō "to
  subdue", obsolete "to conquer in war"), imbellic (see FIXES), subrebellion
  (Dictionary.com: derived form of rebellion), demophile (Wiktionary:
  friend of the people), demophobia (fear of crowds; another name for
  agoraphobia), demometry (see FIXES), cryptoviral (see FIXES),
  cryptochannel (see FIXES), astrometeorology (see FIXES).
- **cryptogenic**: effectively confirmed (MW Medical headword listing;
  standard medical term "of unknown origin"). No separate direct page
  fetch was needed.
- **Standard headwords verified in grouped dictionary checks**: astrolabe,
  astrology, astrologer, astrometry, astrophotography, astrodynamics,
  astrochemistry, astrogeology, astronomy, astronaut, astrophysics,
  astrobiology, cryptogram, cryptograph, cryptographer, cryptographic,
  cryptanalysis, cryptid, crypt, cryptosystem, cryptozoology, democratize,
  demographer, demographic, democratically, democrat, democratic,
  demagogic, demagoguery, cobelligerent, nonbelligerent, belligerency,
  belligerence, bellicosity, bellicosely, belligerently, backbite, backdate,
  backdoor, backdrop, backend, backflip, background, backhand, backlog,
  backpedal, backroom, backseat, backup, backwash, backwater, backwoods.

## Open items for the coordinator

1. **asteroid video slot**: 2 video words left in astro- (astrophysics,
   astrobiology). Decide whether to promote an added word
   (astrophotography / astrometry are the closest candidates, neither an
   obvious video pick) or leave 2.
2. **demographics**: dropped as a plural, but its noun sense (population
   statistics / customer-segment data) is distinct from "demographic" —
   reinstatement is defensible if wanted.
3. **Grade re-check at video production**: asteroid was the only conditional
   video word and it is dropped; the remaining 14 video words are all above
   CEFR-J range, so no CEFR-J confirmation exists for any of them. Grade
   re-check is owed at video production as usual.
