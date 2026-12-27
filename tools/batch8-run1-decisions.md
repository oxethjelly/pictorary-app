# Batch 8 Run 8A — Verification Decisions (準2級 roots: vis-/vid- / phon- / aqua- / audi- / sci- / techn-)

Verified 2026-12-27. Every word checked directly against dictionaries
(Merriam-Webster, Oxford Learner's, Cambridge, Dictionary.com, Etymonline,
Wiktionary, Collins, PubMed, Wikipedia); Gemini's claims were not trusted.
Source: `gemini-grade-roots-run1-pymupdf.txt` (txt JSON authoritative over
any confirmation table). Duplicates checked programmatically against
`data.json` (2,925 words, 100 prefix packs + 52 suffix packs) and within
the run. CEFR-J (`tools/cefr-j-wordlist-v1.5.csv`) and NGSL
(`tools/ngsl-rank.csv`) looked up for all 138 words as reference only —
no `level`/`freqRank`/`freqBand` fields in the clean JSON (enrich script
adds them later). All grades normalised to `["pre2"]` (video words also
`videoGrades: ["pre2"]`); Gemini's `["g1"]`/`["g2"]` tags on added words
were corrected.

## Counts

| prefix | raw video | raw added | final video | final added | final total |
|--------|----------:|----------:|------------:|------------:|------------:|
| vis-   | 3 | 20 | 2 | 14 | 16 |
| phon-  | 3 | 20 | 1 | 15 | 16 |
| aqua-  | 3 | 20 | 3 | 14 | 17 |
| audi-  | 3 | 20 | 2 | 15 | 17 |
| sci-   | 3 | 20 | 1 | 15 | 16 |
| techn- | 3 | 20 | 2 | 15 | 17 |
| **total** | **18** | **120** | **11** | **88** | **99** |

Raw 138 (18 video + 120 added) → final **99 (11 video + 88 added)**. 39 drops.

CEFR-J / NGSL lookup for the 18 video words: visit A1/NGSL 333, visible
B1/2419, view A2/293; microphone B2, symphony A2, headphones — none;
aquarium/aquatic/aqueduct — none (conditional, kept per task instruction);
audio A2, audit B2, audible — none; scientist A1/1409, scientific
A2/1756, conscience B2; technician — none, technological B1, technically
B2. Note: visit (A1) and audit/conscience (B2) sit outside the pre2 band
— grade re-check is owed at video production (see Open items).

Parsing note: the txt contains each prefix JSON **twice, interleaved in
chunks of ~3–4 entries** (276 `"word"` lines = 138×2), with `expand_more`
lines and a repeated brief preamble. `pdftotext -layout` is worse;
`pdftotext -raw` has the same duplication. A brace-matching JSON parser
(`strict=False`) recovered all 138; 3 spurious merged chunks were dropped
(phonetic-as-video, scientist-as-added, visitor-as-video — each a merge
of two entries' fields). 7 entries had fields truncated/interleaved in
copy A and were recovered field-by-field from copy B (all verified against
the raw txt): review (how + example), invisible (all fields — dropped as
a duplicate anyway), gramophone (how + example), aquiform (example +
note), aqueductal (all fields), conscientiously (all fields), technocracy
(all fields). Copy A of those 7 entries was cross-contaminated: it held
other words' fields (invisible held review's how/example; aqueductal held
aquiform's example; conscientiously held conscience-stricken's how/example;
technocracy held biotechnology's how/example) — the recovered copy-B
values are used in the clean JSON. One real copy difference:
gramophone's note is "条件付き" in copy A and empty in copy B — kept
conditional. Two-copy differences are otherwise ABSENT-vs-present only.

## Video-word changes

**7 video words DROPPED as data.json duplicates** — visible (grade2-able
added), microphone (pre2-micro video), symphony (grade2-syn), audible
(grade2-able added), scientist (grade2-ist video), scientific (suf-ic
video), technician (pre2plus-ian). **No promotion made.** Promotion
candidates per pack are listed under Open items; the coordinator decides
at build time.

Remaining 11 video words: visit, view; headphones; aquarium, aquatic,
aqueduct; audio, audit; conscience; technological, technically.

## DROPS (39)

### Duplicates against data.json (22)

1. **visible** (vis video) — already in pack `grade2-able` (g2, added).
2. **visitor** (vis added) — already in pack `suf-er-or` (g3, video,
   videoGrades g3). Caught by the post-build re-check gate (the first
   build had missed it).
3. **interview** (vis added) — already in pack `inter` (g3, video,
   videoGrades g3).
4. **invisible** (vis added) — already in pack `grade2-in` (g2, video,
   videoGrades g2).
5. **provide** (vis added) — already in pack `pro` (g3, added; also
   carries pre2).
6. **survey** (vis added) — already in pack `pre2plus-sur` (pre2plus,
   added).
7. **microphone** (phon video) — already in pack `pre2-micro` (pre2,
   video, videoGrades pre2).
8. **symphony** (phon video) — already in pack `grade2-syn` (g2, added).
9. **megaphone** (phon added) — already in pack `pre1-mega` (pre1, video,
   videoGrades pre1).
10. **homophone** (phon added) — already in pack `pre1-homo` (pre1,
    added).
11. **monophonic** (phon added) — already in pack `pre2-mono` (pre2,
    added).
12. **euphony** (phon added) — already in pack `pre2plus-eu` (pre2plus,
    added).
13. **hydrophone** (phon added) — already in pack `hydro` (g1, added).
14. **audible** (audi video) — already in pack `grade2-able` (g2, added).
15. **audience** (audi added) — already in pack `suf-ance` (added).
16. **scientist** (sci video) — already in pack `grade2-ist` (g2, video,
    videoGrades g2).
17. **scientific** (sci video) — already in pack `suf-ic` (video,
    videoGrades suf-ic).
18. **science** (sci added) — already in pack `suf-ance` (added).
19. **omniscient** (sci added) — already in pack `pre1-omni` (pre1,
    video, videoGrades pre1).
20. **pseudoscience** (sci added) — already in pack `pre1-pseudo`
    (pre1, added).
21. **technician** (techn video) — already in pack `pre2plus-ian`
    (pre2plus, added).
22. **technology** (techn added) — already in pack `grade2-ology` (g2,
    added).

### Video/added duplicate inside the run (1)

23. **aquatic** (aqua added) — same word as the aqua- video word; video
    kept, added dropped per the task rule.

### Wrong etymology (1)

24. **divide** (vis added) — Etymonline: Latin *dividere* = dis- +
    *-videre* "to separate" (PIE *(d)uid-*), **not** *videre* "to see".
    Not a vis- word. Note: divide also appears in the 8F dis- run — the
    coordinator should check whether it is kept there (it belongs to
    dis-, not vis-).

### Not a dictionary headword / fabrication (6)

25. **aquaticism** (aqua added) — **no dictionary headword; Gemini's
    meaning is wrong.** The only attested sense is the "Aquatic Ape
    Theory" (water-ape hypothesis) context, not Gemini's "水生生活".
26. **aquaticist** (aqua added) — **no dictionary headword.** The only
    attested use is ATU Aquaticist™ (a proprietary credential). Gemini's
    "水生生物学者" is wrong.
27. **aquariumist** (aqua added) — **no dictionary headword.** The standard
    form is **aquarist** (水族館飼育係) — a coordinator candidate for a
    future aqua- word.
28. **audiofile** (audi added) — **no one-word headword.** The standard
    form is "audio file" (two words).
29. **technophile-friendly** (techn added) — **no attestation; Gemini
    itself notes "複合語としてやや不自然".**
30. **technologicality** (techn added) — **no dictionary headword;
    fabrication.**
31. **technologicalism** (techn added) — **no dictionary headword;
    fabrication.**

### Plural / inflected form (6)

32. **aquatics** (aqua added) — plural-only noun (water sports); singular
    "aquatic" is the video word in the same pack (Batch 7 demographics
    precedent). **Borderline — flag for coordinator:** Merriam-Webster /
    Dictionary.com do list "aquatics" as a headword, so reinstatement is
    defensible.
33. **aquatints** (aqua added) — plural; singular aquatint is in the pack.
34. **audiences** (audi added) — plural; singular audience is also a
    data.json duplicate.
35. **technicalities** (techn added) — plural; singular technicality is in
    the pack.
36. **auditioned** (audi added) — past tense; base form audition is in
    the pack.
37. **auditing** (audi added) — gerund; base form audit is the video word
    in the pack (Batch 5 catapulting precedent).

### Phrases (2)

38. **social science** (sci added) — a two-word phrase, not a single word.
39. **computer science** (sci added) — a two-word phrase, not a single
    word.

## FIXES

### Parts that did not assemble to the word

- **visitor**: vis- + -or → **vis- + -it- + -or** (vis- + -or gives
  "visor"). (Dropped as a duplicate anyway; fix recorded for the record.)
- **revise**: re- + vis- → **re- + vise** (the Latin stem keeps its final
  -e, as in data.json's pro/provide = pro- + vide).
- **-phone words** (microphone dropped; telephone, saxophone, xylophone,
  gramophone, earphone, smartphone, dictaphone, radiotelephone): second
  part "phon-" → **"phone"** ("telephon" is wrong; "telephone" is
  correct). Matches data.json's pre2-micro/microphone and
  pre1-homo/homophone = micro-/homo- + phone.
- **saxophone**: sax- + phone → **saxo- + phone** (linking -o- kept on
  the stem, as in data.json's megalo-/photo- stems).
- **gramophone**: gram- + phone → **gram- + -o- + phone** (Greek linking
  vowel; "gramophone" has a single m, so grammo- would give
  "grammophone"). The **-o- part is new** — no precedent in data.json;
  see Open items.
- **phonograph**: phon- + -graph → **phono- + -graph** (photo- precedent:
  photo- + graph).
- **polyphonic**: poly- + phon- + -ic → **poly- + phonic** (data.json's
  pre2-mono/monophonic = mono- + phonic).
- **symphonic**: sym- + phon- + -ic → **sym- + phonic** (same precedent).
- **cacophony**: caco- + phon- + -y → **caco- + phony** (data.json's
  grade2-syn/symphony = sym- + phony).
- **aquarium**: aqua- + -arium → **aqu- + -arium** (Dictionary.com: blend
  of Latin *aquarius* + *vivarium*).
- **aquatic**: aqua- + -atic → **aqu- + -atic** (Dictionary.com: *aqu(a)*
  + *-aticus*).
- **aqueduct**: aqua- + duct- → **aqu- + -e- + duct-** (Latin
  *aquaeductus* = *aquae* + *ductus*). The **-e- part is new** — a linking
  vowel, as in gramophone's -o-; see Open items.
- **aqueductal**: aqua- + duct- → **aqueduct + -al**.
- **aquaticity**: aqua- + -ity → **aquatic + -ity**.
- **aquarobics**: aqua- + aerobics kept (aqua- + -robics is not a
  morpheme); note records the blend. Assembly gap documented, not forced.
- **audiology**: audio + -ology → **audi- + -ology** (audio + -ology
  gives "audioology").
- **conscientious**: conscience + -tious → **con- + sci- + -ent- +
  -ious** (conscience + -tious gives "consciencetious").
- **scientifically**: scientific + -ly → **scientific + -ally**
  ("scientificly" is wrong).
- **sciolism**: sci- + -ism → **sci- + -ol- + -ism** (Merriam-Webster:
  sciolus + -ism).
- **technological**: technology + -ical → **techno- + -log- + -ical**
  (technology + -ical gives "technologyical").
- **technetium**: techn- + -ium → **technet- + -ium** (Greek *technetos*
  "artificial" + -ium).
- **headphones**: head + phone → **head + phone + -s** ("headphone" is
  the singular; the video word is the plural form). The **-s part is
  new** — no precedent in data.json; see Open items.

### Meaning / how / example corrections (dictionary evidence)

- **aquanaut**: meaning "潜水士" → **"海中居住者"** (Etymonline:
  "underwater explorer"; Wordsmyth: one who lives in an undersea
  dwelling). How reworded to match.
- **aquaticity**: meaning "水性" → **"水中での活動能力"** (PubMed
  systematic review defines it as a terrestrial mammal's capacity to
  function in water). Note records the source.
- **aquaplane**: plane gloss "面・滑走" → **"滑走板"** (Dictionary.com:
  aqua- + (air)plane; the word is the board/vehicle, noun and verb).
- **conscience-stricken**: meaning "良心のとがめる" → **"良心の呵責に
  さいなまれた"**; example ja fixed to match (Dictionary.com / Collins /
  Oxford Learner's C2 / Cambridge).
- **review / gramophone / aquiform / aqueductal / conscientiously /
  technocracy**: how + example (+ meaning/parts where missing) recovered
  from copy B of the txt — see Parsing note above. Their canonical
  copy-A fields were truncated or cross-contaminated.

### Systematic clean-ups (applied to all words)

- Leading/trailing spaces trimmed in every string field; runs of multiple
  spaces collapsed.
- Literal `\n` line-wrap breaks inside strings removed (join Japanese
  without a space — e.g. audibility, bioscience, technocracy example ja
  strings contained `\n` / `\n\n`).
- "→ " normalised to "→" in how fields.
- Grades normalised: every kept word `["pre2"]`; every video word also
  `videoGrades: ["pre2"]`. The `["g1"]`/`["g2"]` tags Gemini put on some
  added words (phon- and aqua- packs especially, plus
  technophile-friendly / techno / technophobia / technologicalism) were
  all corrected.

## KEPT — conditional-but-kept, with reasoning

- **aqua- video trio (aquarium / aquatic / aqueduct)**: all conditional
  (no CEFR-J / NGSL entry), kept per the task instruction. All three are
  real dictionary headwords (aquarium, aquatic, aqueduct).
- **conscience** (video): CEFR-J B2 (準1級相当) — conditional, kept. Parts
  con- + sci- + -ence assemble ("共に知ること" → "良心").
- **headphones** (video): the only remaining phon- video word after
  microphone/symphony dropped. Parts now head + phone + -s (see FIXES —
  the -s part is a deliberate new convention, flagged for the
  coordinator).
- **aquaticity**: real technical term (PubMed systematic review); meaning
  fixed, kept.
- **aquiform**: real (Webster 1913: "Having the form of water", aqua +
  -form); rare, note kept.
- **aquacade**: real (Dictionary.com / Etymonline 1937, aqua- + -cade
  from cavalcade).
- **aqueductal**: real adjective form (used in anatomy, e.g. aqueductal
  stenosis); **source is weak** (langwiki) — flag for coordinator.
- **aquaponic**: real (Dictionary.com, derived from aquaponics).
- **aquarobics**: real (Cambridge / Oxford, blend of aqua- + aerobics).
- **aquaplane**: real (Dictionary.com / Oxford, aqua- + (air)plane).
- **audiocassette**: real (Merriam-Webster headword, first known use
  1967).
- **audial**: real (Merriam-Webster headword, audio + -al, 1829); rare,
  note kept.
- **auditive**: real (American Heritage / Webster 1913).
- **nescience / nescient**: real (Dictionary.com / Merriam-Webster /
  Collins; ne- + scientia); rare, notes kept.
- **sciolism**: real (Merriam-Webster: "a superficial show of learning",
  sciolus + -ism); rare, note kept.
- **techno-optimist**: kept — Wiktionary lists it as a related term of
  "optimist"; used in academic literature (Danaher paper, Springer, TED)
  and popular writing. Note records that it is a transparent compound,
  not a learner's-dictionary headword.
- **technopark**: kept — Wikipedia / IASP treat "technopark" as a synonym
  of technology/science park. **No Merriam-Webster / Dictionary.com
  one-word headword found** — flag for coordinator.
- **technobabble**: real (Merriam-Webster / Oxford, techno- + babble,
  1981).
- **techno**: real noun (Merriam-Webster / Oxford, electronic dance music
  genre, 1987); note records the music sense, not "technology".
- **technetium**: real element (periodic table); parts fixed, kept.
- **Single-root words kept with honest notes** (the part does not assemble
  to the word; the root itself is the word): view (vid- only; -ew
  unexplained, via Old French *veue*), video (Latin *video* "I see"),
  audio (Latin *audio* "I hear"), audit (Latin *auditus*), aqua (Latin
  *aqua* itself), aquarelle (French borrowing < Italian *acquerella*,
  diminutive of *acqua*), techno (see above).
- **Etymology-confirmed keeps**: evident (Latin *evidens*, ex- + videre;
  parts e- + vid- + -ent assemble), envy (Latin *invidere*, in- +
  videre; parts in- + vid- kept with a note that in- → en- and -y ← -ia
  are spelling changes), survey (Old French *surveer*, sur- + *veeir*
  "to see") — survey is dropped as a data.json duplicate anyway; provide
  (Latin *providere*, pro- + videre) — also dropped as a duplicate.
- **Standard headwords verified in grouped dictionary checks** (all other
  kept words are standard Merriam-Webster / Oxford Learner's headwords;
  the doubtful ones above were checked individually): visit, vision,
  advisor, supervisor, television, review, preview, overview, visual,
  viewpoint, visor, revise, telephone, phonetic, saxophone, xylophone,
  earphone, smartphone, phonics, phonology, dictaphone, phonograph,
  radiotelephone, symphonic, aquamarine, aquaculture, aquifer, aquatint,
  audition, auditorium, inaudible, audiobook, audiovisual, auditory,
  auditor, audiometer, audiometry, audibility, audiology, audiophile,
  conscious, subconscious, unconscious, prescient, conscientious,
  bioscience, geoscience, neuroscience, consciousness, scientifically,
  conscientiously, technique, technical, biotechnology, nanotechnology,
  technophile, technophobe, technocracy, technocrat, technicality,
  technophobia.

## Open items for the coordinator

1. **Video-slot promotions (7 slots open; no decision made).** Candidates
   are kept added words in the same pack:
   - vis- (1 slot; kept: visit, view): television (A1), vision (B1),
     review (A1), preview, visual (B1).
   - phon- (2 slots; kept: headphones): telephone (A1), earphone,
     smartphone, phonetic (conditional, no CEFR-J/NGSL).
   - audi- (1 slot; kept: audio, audit): auditorium, audiobook,
     audiovisual, audition (B2).
   - sci- (2 slots; kept: conscience): conscious (B1), conscientious,
     consciousness (B2).
   - techn- (1 slot; kept: technological, technically): technique (B1),
     technical (B2), biotechnology (B2), nanotechnology.
   - aqua- (0 slots open).
2. **aquatics**: dropped as a plural, but Merriam-Webster /
   Dictionary.com list it as a headword (water sports) — reinstatement is
   defensible if wanted.
3. **aquariumist**: not a headword; the standard form **aquarist** is a
   candidate for a future aqua- word.
4. **divide**: dropped here as a wrong-root vis- word; it also appears in
   the 8F dis- run — confirm it is kept there (it belongs to dis-, not
   vis-).
5. **aqueductal**: kept on a weak source (langwiki); the anatomical use
   (aqueductal stenosis) is real, but a stronger dictionary citation
   would be better.
6. **technopark / techno-optimist**: kept, but neither has a
   learner's-dictionary headword (see KEPT for the evidence). Confirm
   they are acceptable for the app.
7. **New part types introduced (no data.json precedent — confirm the
   convention):** `-s` (headphones, plural), `-o-` (gramophone, linking
   vowel), `-e-` (aqueduct, linking vowel). If the coordinator rejects
   them, fall back to the pre-fix parts with the assembly gap documented
   in the note (as done for view / video / audio / audit / aquarelle /
   aquarobics / envy).
8. **Grade re-check at video production**: visit is CEFR-J A1 (easier
   than pre2); audit and conscience are B2 (harder than pre2);
   headphones has no CEFR-J entry. The remaining video words
   (technological B1, technically B2, view A2, audio A2) are also
   scattered across the band — re-check grades when the videos are made,
   as usual.
9. **State-file warnings all addressed**: aquatic video+added dup (added
   dropped); grades `["g1"]`/`["g2"]` errors (all normalised to pre2);
   decomposition-uncertain words (evident / provide / divide / envy /
   conscience / technophile-friendly) all dictionary-verified — divide
   dropped as wrong-root, technophile-friendly dropped as fabrication,
   the rest kept with honest notes; hard-to-picturise added words were
   verified individually (see KEPT — the rare/technical ones carry their
   notes; "絵にしにくい" notes from Gemini were kept where still true).
