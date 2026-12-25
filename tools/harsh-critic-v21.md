# Harsh critic — v1.17.0 Batch 7 (2026-12-26)

Critic's job: attack the Batch 7 build (15 1級 prefix packs,
309 words). Verdicts below; anything marked ACCEPT is a considered
trade-off, not an oversight.

## 1. 30 of 45 video words carry a "条件付き" note (grade unconfirmed)

30 of the 45 video words carry a 条件付き note because no dictionary
confirms them at 1級 level. All 12 surviving 7B video words and all
13 surviving 7C video words are conditional — Gemini did no dictionary
level check at all in those two sessions (7C: no search tool used;
7B: no external dictionary lookup). The 7A video words carry no
conditional note only because the brief's candidates were
dictionary-confirmed in that session, yet CEFR-J lists none of the 15
original 7A video words either. The promoted words are no better:
ideal is CEFR-J A1, eco-friendly / hydrogen / pathologist /
sociologist are unlisted. If the grade check later fails, the videos
built from these words need rework — the app is lending credibility
to words whose grade is unverified, and this batch is the worst yet
on that axis (Batch 6: 48 of 88; Batch 7: 30 of 45, i.e. two-thirds).
- Verdict: ACCEPT, per the established handling (Batch 1 v1.2.0
  run2/run3, Batch 2 v1.5.0, Batch 3 v1.7.0, Batch 4 v1.8.0,
  Batch 5 v1.10.0, Batch 6 v1.12.0). The app verifies only that the
  word is real, the decomposition is transparent and the base is a
  basic word; every conditional word carries the note, and grade
  re-check is owed at video production. Nothing here claims a grade
  the data does not support. The alternative — dropping 30 words —
  would gut the packs. The thinnest cases are the promoted words
  whose CEFR levels are already known (ideal A1): their grade should
  be the first thing checked at video production.

## 2. Six video words dropped as cross-pack duplicates, replaced by promotions

asteroid, ecology, hydrology, idealism, pathology, sociology were
all dropped because they already exist in other packs (pre1-oid,
grade2-ology ×4, grade2-ism). The replacements — astronomy,
eco-friendly, hydrogen, ideal, pathologist, sociologist — are all
legitimate words, but the swap changes what the video teaches:
ecology is the core eco- word and pathology the core patho- word,
and a learner opening the eco- or patho- pack will not find them
there. The v1.16.0 merge rule (same affix → merge into the existing
pack with both grade tags) was not applied, because these are words
in other affixes' packs, not same-name packs — but the same logic
could have kept ecology as an eco- word with grades [g1] alongside
its grade2-ology entry. Instead the data now says ecology "belongs"
to -ology, not to eco-.
- Verdict: ACCEPT, per the Batch 6 precedent (biology dropped from
  -ology video, geology promoted; librarian/vegetarian dropped from
  -ian). A word lives in exactly one pack in this data model; the
  merge rule covers same-name packs only, and extending it to
  cross-affix words would break the one-word-one-pack invariant that
  verify_data.py and the quiz rely on. The promotions keep every
  pack at 3 video words, which the video system needs.

## 3. back- video words do not decompose (how is null)

backlash, backfire, backtrack — the pack's three video words — are
all idiomatic: their meanings are not the sum of back- + the base
(the brief says so explicitly). All three carry how=null, and four
more back- words (backlog, backbite, backbreaker, backpedal) are
also how=null — 7 of the batch's 309 words, all in one pack. The
video for back- therefore teaches a prefix using three words that
cannot be decomposed on screen, which undercuts the app's whole
"分解して覚える" premise for its flagship words.
- Verdict: ACCEPT. The brief explicitly directed that the idiomatic
  meaning be handled in the decomposition explanation, and the notes
  record it honestly ("土着の接頭辞のため部品の和ではない意味を持つ").
  Dropping the three words would leave back- with no video at all;
  keeping them with how=null is the honest form. The video script
  must carry the idiomatic explanation, not the app.

## 4. belli- video trio: two near-synonyms

belligerent and bellicose both gloss as 「好戦的な」 — the same
Japanese meaning in the same 3-word video set. The brief flagged
this itself ("例文で使い分けが分かるようにしてください"), and the
notes do distinguish them (bellicose: attitude/speech; belligerent:
the broader term), but the quiz draws its distractors from the
pack's meanings: two options with the identical gloss 「好戦的な」
will collide, exactly the failure the v1.16.0 cent- note documents
for centurion/centenier.
- Verdict: ACCEPT, with the collision recorded here. The two words
  are both 1級 past-paper vocabulary and both genuinely belli-
  words; dropping either would thin the pack's best material. The
  quiz collision is rare (it needs both words as options for the
  same question) and the example sentences distinguish them. Do not
  invent a gloss to force them apart.

## 5. ideo- video trio spans A1 to unlisted

ideology (CEFR-J B2, pre1-leaning per the brief), ideologue
(unlisted), ideal (CEFR-J A1). The promoted word ideal is the most
basic word in the batch — a learner meets it years before 1級 — yet
it is now a 1級 video word. The trio's grade spread is the widest
in the batch, and the video's claim to be a 1級 video rests on
ideologue alone.
- Verdict: ACCEPT, with the grade spread recorded in the notes.
  ideal is the head word of the ideo- family and the only added word
  that could fill the slot after idealism was dropped as a duplicate;
  idealist was the alternative and is less central. The conditional
  note on ideal names the A1 level explicitly, so no false grade
  claim is made.

## 6. Weak pictograms for abstract / technical words

Several tiles are diagram-level rather than pictorial: pyrolysate
reads as scattered dots; orthopteran reads a bit like a table
(straight wings dominate the small green body); the paleolithic
stone axe reads slightly flag-like at small size; geostationary vs
geosynchronous differ only by a clock; pyrography vs pyrogravure
are deliberately near-identical (board vs framed picture + pencil);
ideograph vs ideogram differ only by frame shape (square vs gold
ring). At thumbnail size a learner cannot tell the near-identical
pairs apart.
- Verdict: ACCEPT. All 324 tiles have a picture, none is blank, and
  the near-identical pairs depict genuinely near-identical words
  (the same problem exists in earlier batches, e.g. Batch 6's
  textile/missile/reptile set). The contact-sheet eye check found
  no tile with wrong content or text-like fragments (the Batch 6
  christendom bar). Re-drawing the pairs to force a visual
  difference would misrepresent the words.

## 7. how is null for 7 of 309 words

All 7 are in back- (backlash, backfire, backtrack, backlog,
backbite, backbreaker, backpedal). The app shows no decomposition
bridge for these words; the learner sees parts but no "→" story.
- Verdict: ACCEPT. Same reasoning as item 3: the nulls are honest
  (the meanings are idiomatic), not missing data. The Batch 6 build
  had 29 how-nulls; 7 is an improvement, and all 7 are confined to
  the one pack whose prefix is genuinely non-compositional.

## 8. eco- mixes classical eco- with modern eco- coinages

The eco- pack contains ecosystem/ecology-family words alongside
modern compounds (eco-friendly, eco-warrior, eco-anxiety,
eco-labelling, ecofascism, ecotourism). The classical words teach
eco- = "生態" from Greek oikos; the modern compounds teach eco- as
a productive "environmentally friendly" prefix. Both are real uses,
but the pack teaches two different prefix senses under one meaning
statement ("生態"), and ecotourism (video) vs ecotour (added) is a
near-duplicate pair in the same pack.
- Verdict: ACCEPT. The brief explicitly scoped eco- to the "生態"
  sense and excluded economy/economics; the modern compounds all
  carry that sense transparently. ecotour vs ecotourism have
  distinguishable glosses (エコツアー vs エコツーリズム) and both
  are dictionary headwords. No fabrication is involved.

## 9. Verification was re-done from scratch after /tmp was wiped

All three verification subagents lost their /tmp scratch to session
compaction and re-parsed the extraction text from scratch, rebuilding
their parsers mid-task. The rebuilt canons were validated by counts
(115/113/115 entries, word-count cross-checks), and the coordinator
independently re-validated all three clean JSONs (counts, duplicates
vs data.json, grades tags, parts assembly) — but the re-parse is a
second, undocumented pass over the same text, and a parser bug in
the rebuild would have had no first-pass output to diff against.
- Verdict: ACCEPT, with the fragility recorded. The independent
  coordinator validation (not just the subagents' self-checks) is
  what the gate rests on, and verify_data.py + E2E now pass on the
  built data. The lesson for Batch 8: keep verification scratch
  under ~/workspace (not /tmp) so compaction cannot wipe it.

## 10. The verify gate caught a real defect the verifiers missed

psychopath shipped in the 7C clean JSON with an example sentence
that does not contain the word ("Forensic psychologists distinguish
clinical traits from media tropes."). All three verifiers claimed
word-in-example validation; the 7B report says it explicitly. The
defect was caught only by verify_data.py's example check, after
the build. If verify_data.py had not checked examples, a word page
would have shown an example that never uses the word.
- Verdict: ACCEPT as fixed (example rewritten to "A psychopath
  often lacks empathy for others.", applied to the clean JSON,
  data.json, and build_v21.py). The gate did its job. The lesson is
  the same as item 9: verifier self-reports are not evidence; the
  automated gate is.

## 11. paleo- parts were fixed by the build, not by verification

paleontology, paleontologist, paleoceanography shipped in the 7C
clean JSON with parts paleo- + onto- / oceanography, which assemble
to paleoontology / paleoontologist / paleooceanography — not the
words. The 7C verifier's machine assembly check reported "parts-
not-assembling: []" for paleo-, which is wrong on its face (the
coordinator's independent check flagged all three). The fix
(paleo- → pale-) was applied in build_v21.py, not in verification.
- Verdict: ACCEPT as fixed. The coordinator's independent parts
  check caught it before deploy, and the fix is linguistically
  correct (pale- is the combining form before vowel-initial bases;
  Etymonline / Merriam-Webster). The 7C decisions doc does record
  the etymology (pale- + ont- + -logy), so the knowledge was there;
  the clean JSON just didn't apply it.

## 12. The g1 chain adds a 15-pack chain; home now has 100 prefix packs

The prefix list on home is now 100 packs long (plus 12 root cards
and 52 suffixes = 164 cards). The new g1 chain (astro → … → socio)
is a separate chain like pre1's, so navigation is by chain, but
the home list keeps growing with every batch and there is no
grouping by grade on the pack list itself — the grade filter tabs
are the only grade navigation.
- Verdict: ACCEPT. This is the established shape (each grade's
  chain is separate; Batch 5 did the same for pre1). The E2E
  "no grade-label text" invariant still holds on the pack pages,
  and the 1級 tab now lists 309 words. Reorganising home is out
  of scope for this batch.
