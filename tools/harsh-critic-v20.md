# Harsh critic — v1.12.0 Batch 6 (2026-12-25)

Critic's job: attack the Batch 6 build (30 接尾辞 packs,
616 words). Verdicts below; anything marked ACCEPT is a considered
trade-off, not an oversight.

## 1. 48 of 88 video words carry a "条件付き" note (grade unconfirmed)

48 of the 88 video words carry a 条件付き note because no dictionary
confirms them at the target grade level (6A 18/18, 6B 13/13, 6C 5/18,
6D 3/18, 6E 5/21). The -tion/-able 6 are fixed by the Batch 1 script
and carry no conditional note. The worst packs are the two 準2級プラス
runs, where not one video word could be grade-confirmed — musician is
CEFR-J A1, politician/librarian/privacy/accuracy/democracy/frequency
are B1, adventure/emergency are A2, picturesque is B2, yet all stay
conditional because CEFR level alone does not prove the Eiken
準2級プラス配当. If the grade check later fails, the videos built
from these words need rework — the app is lending credibility to
words whose grade is unverified.
- Verdict: ACCEPT, per the established handling (Batch 1 v1.2.0
  run2/run3, Batch 2 v1.5.0, Batch 3 v1.7.0, Batch 4 v1.8.0,
  Batch 5 v1.10.0). The app verifies only that the word is real,
  the decomposition is transparent and the base is a basic word;
  every conditional word carries the note, and grade re-check is
  owed at video production. Nothing here claims a grade the data
  does not support. The alternative — dropping 48 words — would gut
  the packs. The thinnest cases are the 6A/6B video words whose
  CEFR levels are already known (A1/B1): their grade should be the
  first thing checked at video production.

## 2. -esque proper-noun derivatives as video-adjacent vocabulary

Disneyesque, rembrandtesque, chaplinesque, Kafkaesque, Romanesque
are kept as -esque words. They are dictionary headwords (OED /
Wiktionary / WordNet), but they are eponyms: the learner must know
Disney, Rembrandt, Chaplin, Kafka, Rome to use them. Teaching them
alongside picturesque/grotesque/statuesque mixes two kinds of
knowledge — suffix pattern vs proper-noun knowledge — and the quiz
cannot tell which one it is testing. rembrandtesque is marked
"rare" in its note; Disneyesque is a trademark-adjacent coinage.
- Verdict: ACCEPT. All five are dictionary-verified headwords with
  transparent -esque formation, and the notes record the eponym
  status (rembrandtesque: rare). The -esque pack has only 12 words;
  dropping the eponyms would leave it at 7. If a future audit wants
  a cleaner -esque pack, these five are the first candidates to cut.

## 3. -ese is a nationality list, not a suffix lesson

19 of the 22 -ese words are demonyms (Chinese, Japanese,
Portuguese, Vietnamese, Sudanese, ...). The quiz for this pack
mostly tests "which country is this person from", not the -ese
pattern, and the four -ese coinages (computerese, journalese,
legalese, officialese) are jargon that most learners will never
meet. The pack also mixes demonyms with language names (Chinese =
中国語・中国人), so one headword carries two meanings the quiz
cannot separate.
- Verdict: ACCEPT. Demonyms ARE the productive core of -ese in
  English; there is no other honest way to fill an -ese pack, and
  every word is dictionary-verified. The jargon four are all
  Merriam-Webster headwords with notes recording their status.
  The meaning field records both senses where they apply
  (e.g. Chinese「中国語・中国人」), so the quiz at least shows the
  full meaning.

## 4. -ible words inside the -able pack

audible, flexible, visible are kept in -able although they end in
-ible, not -able. The decisions doc records the judgment call
(Merriam-Webster treats -ible as a variant of -able) and notes
that dropping them would leave -able added at 17 words. A learner
who generalises "-able = 〜できる" from these three will misspell
the next -ible word they meet.
- Verdict: ACCEPT, with the note left in place. The -ible/-able
  alternation is a real spelling fact about this suffix family,
  and the three words are among the most useful -able/-ible
  adjectives in English. A stricter build would split -ible into
  its own pack; that is a future expansion, not a defect in this
  one.

## 5. -ure video is 1 word only (adventure)

The -ure pack has a single video word because no other
準2級プラス-level -ure word could be dictionary-confirmed. A
1-video pack is thin for a video that needs 3 words, and the
pack's added words (picture, nature, future, culture, failure,
pleasure, pressure, measure, treasure, furniture, ...) are mostly
high-frequency words whose -ure is barely visible to a learner
(future = fut- + -ure is not a transparent decomposition for a
準2級プラス student).
- Verdict: ACCEPT. The 1-video pattern has a precedent (Batch 4
  cent-, also 1 video word after the same kind of collision), and
  the app does not break on a 1-video pack. The remaining 2 video
  words are decided at video production, as with cent-.

## 6. Weak pictograms for abstract / technical words

Several pictograms are symbolic at best: loathsome is a person
plus a red dot; eatable is a red circle, a green dot and a check;
dearth is an envelope with a red X; filth is an orange splat;
sloth is a round face. One real defect was caught by the eye
check: christendom's 0.3*s buildings rendered as letter-like
fragments ("E E F") at thumbnail size and were removed (globe +
gold cross + red dot now). The other weak ones are honest
symbolic pictures, not defects, but a learner seeing "red circle"
for loathsome learns nothing.
- Verdict: ACCEPT. Abstract words cannot be drawn literally, and
  the symbolic pictures are consistent with the Batch 3–5
  standard. The christendom fix is recorded in
  tools/batch6-decisions.md. If a pictogram ever has to carry the
  whole meaning (e.g. in a video thumbnail), loathsome, eatable,
  dearth and filth are the first four to redraw.

## 7. how is null for 29 of 616 words

29 new words have how: null (6B 12, 6D 17; the other three runs
have none). The app tolerates how: null (Batch 3–5 precedent),
but a word with no "how" sentence teaches the decomposition
without the bridge to the meaning — the exact step a learner
needs most for opaque words like winsome (古英語 wynn "喜び" +
-some) or noisome (中英語 noy "悩ます" + -some), whose parts
alone mislead.
- Verdict: ACCEPT, per the Batch 3–5 precedent (how: null is
  allowed by the data model and verified by verify_data.py).
  The two misleading-parts cases above both carry notes that
  correct the naive reading, which is the right mitigation.

## 8. 32 capitalized headwords

32 new headwords stay capitalized (11 -ian nationalities, 17 -ese
nationalities, Kafkaesque/Romanesque/Disneyesque, Chinese/
Japanese/Portuguese). Their picto filenames keep the capital
(American.png, Chinese.png — the Mesolithic.png precedent).
A case-insensitive filesystem or a future lowercase-normalising
step would collide American.png with a hypothetical american.png,
and the CEFR/NGSL join is case-insensitive while the app's
learned-state keys are case-sensitive.
- Verdict: ACCEPT. Capitalisation is correct English for these
  words, and the build asserts picto names match headwords exactly.
  No collision exists today (verify_data.py passed). The risk is
  noted, not fixed.

## 9. Cross-pack duplicates were resolved by dropping, not by merging

librarian and vegetarian appear as video words in both the -arian
pack (6A) and the -ian pack (6B). The coordinator dropped them
from -ian (librarian from video, vegetarian from added) and
promoted historian from -ian added to video. That keeps the
"no cross-pack duplicates" property (Batch 3–5), but it also means
the -ian pack lost its most natural third video word: librarian
is a textbook -ian word (library + -ian), and historian is a
weaker, less frequent replacement. The -arian pack keeps both
words, so a learner meeting librarian in -arian and then in -ian
would have seen it twice — now they see it once, in the pack
where its suffix is -arian, not -ian.
- Verdict: ACCEPT. One home per word is the right rule for a
  vocab app, and historian (CEFR-J B1, transparent decomposition)
  is a defensible video word. The trade-off is recorded in
  tools/batch6-run2-decisions.md.

## 10. The suffix chain now has 52 packs; suf-ship.next was mutated

Appending Batch 6 to the suffix chain required changing
suf-ship.next from null to pre2plus-age — the only pre-existing
pack mutated by this build. verify_data.py exempts suf-ship from
the byte-identity check (comparing everything except `next`,
plus an assertion that next == pre2plus-age), the same type of
exemption Batch 2 used for suf-ous. The exemption is narrow and
documented, but every future batch that extends the chain will
need another one, and the exemptions accumulate.
- Verdict: ACCEPT. The chain has to grow somewhere, and the
  exemption is explicit in the verifier, not silent. A future
  refactor could check "old packs identical except `next`" as a
  general rule instead of per-pack exemptions.

## 11. The E2E "no grade-label text" invariant is gone on home

The home screen now shows 英検 filter tabs (v1.13.0: 3級/準2級/
準2級プラス/2級/準1級/1級/級未確認), so the E2E's blanket
"no grade-label text in UI" check on home was replaced with an
assertion that the 8 tabs exist. The pack/word/settings screens
still assert no grade-label text. The tabs are a deliberate
feature, not a leak — but the original invariant ("the app never
shows Eiken grades") is now false on the most-visited screen,
and any future grade display will have no test to catch it.
- Verdict: ACCEPT. The tabs are the user's feature (v1.13.0),
  and the E2E now pins their presence instead. The narrower
  checks on pack/word/settings screens still guard the learning
  screens.

## 12. Verification rests on Gemini's extraction, twice removed

The pipeline trusts Gemini's JSON (via PDF extraction) and then
re-verifies each word against dictionaries — but the verification
agents could only check what Gemini produced. Words Gemini never
thought of are missing, not wrong: -ary has 21 words while -ee
has 23, -esque stopped at 12, -th at 17, and there is no
independent count of "how many -dom words exist" to catch
omissions. The 59 drops prove the filter works in one direction;
nothing proves completeness in the other.
- Verdict: ACCEPT. Completeness was never the goal — the user
  decision is "見つかった分だけ、捏造なし" (as many as found,
  never fabricated). The app-first rule means missing words can
  be added by a later top-up, as v1.9.0 did for hypo-/with-/cent-.
