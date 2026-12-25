#!/usr/bin/env python3
"""Build data.json v1.17.0 for Pictorary: add the 15 1級 prefix packs.

Inputs:
  - Current data.json v1.16.0: 85 prefixes + 52 suffixes, 2616 words
    (with corpus fields + per-word grade tags). They are copied
    VERBATIM — verify_data checks them byte-identical to
    tools/data-v1.16.0.json (snapshot taken before this build).
  - tools/batch7-run1/2/3-clean.json (already extracted + verified):
    every prefix has video + added (video counts vary: 7A astro 2,
    7B eco/hydro/ideo 2, 7C patho/socio 2 — see promotions below).
  - tools/batch7-decisions.md — AUTHORITATIVE. DROPS (34) / FIXES /
    KEPT were already applied in the clean JSONs by the verification
    subagents; this script only converts the clean JSON shape to the
    data.json shape, applies the coordinator promotions + the paleo
    parts fix, and asserts the decisions doc's counts + video lists.

Batch 7 decisions (2026-12-26, dictionaries consulted + Gemini's own
notes + CEFR-J levels; every dropped/fixed word is reported in
tools/batch7-decisions.md and the per-run decisions docs):
  DROPS (34, already removed from the clean JSONs):
    - 7A (10): asteroid (pre1-oid dup), backward (grade2-ward dup),
      democracy (pre2plus-acy dup), epidemic (grade2-epi dup),
      pandemic (pre1-pan dup), rebeldom (pre2plus-dom dup),
      prebellicose (fabricated), bellona (proper noun),
      demos (not a demo- formation), demographics (plural).
    - 7B (13): ecology (grade2-ology dup), hydrology (grade2-ology
      dup, video + added), idealism (grade2-ism dup),
      ecopark (no headword), electronics (pre1-ics dup),
      geology (brief exclusion + grade2-ology dup),
      geoduck (Lushootseed, not geo-), dehydrate (pre2-de dup),
      idea (the root itself), ideology-free (no headword),
      ideolect (idio-, not ideo-), ideate-like (not a word).
    - 7C (11): pathology (grade2-ology dup), sociology
      (grade2-ology dup), sociopath added side (video dup),
      orthoclas (no headword; orthoclase is correct),
      pale diet (phrase), paleozoic era (proper-noun phrase),
      pathogenicities (plural), pyre (Greek pyr, not pyro-),
      patholysis (no modern headword), pyromorphic (no headword;
      pyromorphous is correct), pathometry (obsolete).
  FIXES: already applied in the clean JSONs (meaning fixes, parts
    fixes that make the word assemblable, example repairs, note
    corrections). See tools/batch7-decisions.md.
  KEPT (conditional but kept, per the decisions doc): all conditional
    video words where the word is real, the decomposition is
    transparent and the base is a basic word; grade re-check is owed
    at video production (same handling as v1.2.0 run2/run3 and
    v1.4.0 run1B / v1.5.0 / Batch 6).
  PROMOTIONS (coordinator decision, Batch 6 historian/geology
    precedent): six packs lost a video word to a data.json duplicate
    and were left with 2 video words; one added word each is promoted
    so every pack has 3 video words: astro astronomy (CEFR-J B2),
    eco eco-friendly, hydro hydrogen, ideo ideal (CEFR-J A1),
    patho pathologist, socio sociologist. Promotion + conditional
    status recorded in each promoted word's note.
  PALEO PARTS FIX (coordinator decision): paleontology /
    paleontologist / paleoceanography carry parts paleo- + onto- /
    oceanography, which would assemble to paleoontology /
    paleoontologist / paleooceanography. The combining form before a
    vowel-initial base is pale- (Etymonline / Merriam-Webster), so the
    first part is corrected to 'pale-' (gloss unchanged). Applies here
    because the clean JSONs were not corrected.
  CAPITALIZED HEADWORDS: none in this batch.
  NO stars field on the new packs (v1.6.0 removed the star system).

Output: data.json v1.17.0 (video words first, then added, per prefix).
Corpus fields (level/freqRank/freqBand) are added afterwards by
tools/enrich_corpus_v21.py — this script does NOT set them (nulls).

Naming note: the pictogram modules for this batch are
tools/picto_v21_run1/2/3.py; the build / enrich / verify scripts for
this batch are v21.
"""
import json
import re
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent

# prefix -> (label, meaning, statement). Meanings from the briefs.
G1_META = {
    'astro': ('astro-', '星', 'astro- は「星」という意味です。'),
    'back': ('back-', '後ろへ／逆に', 'back- は「後ろへ／逆に」という意味です。'),
    'belli': ('belli-', '戦争', 'belli- は「戦争」という意味です。'),
    'crypto': ('crypto-', '隠れた／秘密の', 'crypto- は「隠れた／秘密の」という意味です。'),
    'demo': ('demo-', '民衆', 'demo- は「民衆」という意味です。'),
    'eco': ('eco-', '生態', 'eco- は「生態」という意味です。'),
    'electro': ('electro-', '電気', 'electro- は「電気」という意味です。'),
    'geo': ('geo-', '地球／土地', 'geo- は「地球／土地」という意味です。'),
    'hydro': ('hydro-', '水', 'hydro- は「水」という意味です。'),
    'ideo': ('ideo-', '考え／理念', 'ideo- は「考え／理念」という意味です。'),
    'ortho': ('ortho-', '正しい／まっすぐな', 'ortho- は「正しい／まっすぐな」という意味です。'),
    'paleo': ('paleo-', '古い', 'paleo- は「古い」という意味です。'),
    'patho': ('patho-', '病気／苦しみ', 'patho- は「病気／苦しみ」という意味です。'),
    'pyro': ('pyro-', '火', 'pyro- は「火」という意味です。'),
    'socio': ('socio-', '社会', 'socio- は「社会」という意味です。'),
}

# Order of the 15 new prefix packs (run order 7A -> 7B -> 7C).
ORDER = ['astro', 'back', 'belli', 'crypto', 'demo',
         'eco', 'electro', 'geo', 'hydro', 'ideo',
         'ortho', 'paleo', 'patho', 'pyro', 'socio']

# Expected final counts per prefix (video + added), per the decisions doc.
EXPECTED_COUNTS = {'astro': 22, 'back': 22, 'belli': 20, 'crypto': 23,
                   'demo': 18, 'eco': 21, 'electro': 22, 'geo': 21,
                   'hydro': 20, 'ideo': 16, 'ortho': 22, 'paleo': 21,
                   'patho': 18, 'pyro': 21, 'socio': 22}
# Expected final video words per prefix (promoted word last).
EXPECTED_VIDEO = {
    'astro': ['astrophysics', 'astrobiology', 'astronomy'],
    'back': ['backlash', 'backfire', 'backtrack'],
    'belli': ['belligerent', 'bellicose', 'belligerence'],
    'crypto': ['cryptography', 'cryptic', 'cryptocurrency'],
    'demo': ['demography', 'demagogue', 'democratization'],
    'eco': ['ecosystem', 'ecotourism', 'eco-friendly'],
    'electro': ['electromagnetic', 'electrocute', 'electrolysis'],
    'geo': ['geopolitics', 'geothermal', 'geocentric'],
    'hydro': ['hydroelectric', 'hydraulic', 'hydrogen'],
    'ideo': ['ideology', 'ideologue', 'ideal'],
    'ortho': ['orthodox', 'orthography', 'orthodontics'],
    'paleo': ['paleontology', 'paleolithic', 'paleozoic'],
    'patho': ['pathogen', 'pathological', 'pathologist'],
    'pyro': ['pyrotechnic', 'pyromaniac', 'pyrolysis'],
    'socio': ['sociopath', 'socioeconomic', 'sociologist'],
}

# (prefix, word, dropped-video-word, its pack, conditional-note or None)
PROMOTIONS = [
    ('astro', 'astronomy', 'asteroid', 'pre1-oid',
     None),  # CEFR-J B2: not conditional
    ('eco', 'eco-friendly', 'ecology', 'grade2-ology',
     '条件付き（CEFR-J 未収録のため1級レベルとしては条件付き。辞書確認済み。級の再確認は動画制作時に行う）。'),
    ('hydro', 'hydrogen', 'hydrology', 'grade2-ology',
     '条件付き（CEFR-J 未収録のため1級レベルとしては条件付き。辞書確認済み。級の再確認は動画制作時に行う）。'),
    ('ideo', 'ideal', 'idealism', 'grade2-ism',
     '条件付き：CEFR-J A1 の基本語のため1級レベルとしては条件付き。級の再確認は動画制作時に行う。'),
    ('patho', 'pathologist', 'pathology', 'grade2-ology',
     '条件付き（CEFR-J 未収録のため1級レベルとしては条件付き。辞書確認済み。級の再確認は動画制作時に行う）。'),
    ('socio', 'sociologist', 'sociology', 'grade2-ology',
     '条件付き（CEFR-J 未収録のため1級レベルとしては条件付き。辞書確認済み。級の再確認は動画制作時に行う）。'),
]

# Words whose first part is corrected paleo- -> pale- (vowel-initial base).
PALEO_FIX = {'paleontology', 'paleontologist', 'paleoceanography'}


def strip_paren(t):
    """Remove parenthesised segments: 'decorat(e)' -> 'decorat'.
    (Batch 7 clean JSONs should have none; defensive normalization.)"""
    return re.sub(r'\([^)]*\)', '', t)


def picto_name(word):
    """Picto filename base: spaces become hyphens (vice president ->
    vice-president). Case is preserved (microSD.png precedent)."""
    return word.replace(' ', '-')


def clean_entry_to_word(w, video=False):
    entry = {'word': w['word'], 'meaning': w['meaning'],
             'parts': [{'t': strip_paren(p['t']), 'g': p['g']}
                       for p in w['parts']],
             'how': (None if w.get('how') in (None, 'null') else w.get('how')),
             'picto': picto_name(w['word']),
             'examples': [w['example']],
             'level': None, 'freqRank': None, 'freqBand': None,
             'grades': list(w['grades'])}
    if video:
        entry['video'] = True
        entry['videoGrades'] = list(w['videoGrades'])
    if w.get('note'):
        entry['note'] = w['note']
    return entry


def main():
    data = json.loads((APP / 'data.json').read_text(encoding='utf-8'))
    assert data['meta']['version'] == '1.16.0', data['meta']['version']
    ref = json.loads((APP / 'tools' / 'data-v1.16.0.json').read_text(encoding='utf-8'))
    assert data['prefixes'] == ref['prefixes'], '85 prefixes must be untouched in v1.16.0'
    assert data['suffixes'] == ref['suffixes'], '52 suffixes must be untouched in v1.16.0'
    assert data['prefixes'][-1]['id'] == 'pre1-bio'
    assert data['prefixes'][-1]['next'] is None, 'pre1-bio.next must be null in v1.16.0'

    # --- Batch 7 clean JSONs ---
    by_prefix = {}
    for fn in ('batch7-run1-clean.json', 'batch7-run2-clean.json',
               'batch7-run3-clean.json'):
        for obj in json.loads((APP / 'tools' / fn).read_text(encoding='utf-8')):
            assert obj['prefix'] not in by_prefix, obj['prefix']
            by_prefix[obj['prefix']] = obj
    assert set(by_prefix) == set(ORDER), set(by_prefix) ^ set(ORDER)

    # --- coordinator promotions: added -> video (Batch 6 precedent) ---
    for prefix, word, dropped, dup_pack, cond_note in PROMOTIONS:
        obj = by_prefix[prefix]
        assert word not in [w['word'] for w in obj['video']], \
            f'{prefix}/{word}: already a video word'
        assert dropped not in [w['word'] for w in obj['video'] + obj['added']], \
            f'{prefix}/{dropped}: dropped word still present'
        promoted = [w for w in obj['added'] if w['word'] == word]
        assert len(promoted) == 1, f'{prefix}/{word}: must be in added'
        obj['added'] = [w for w in obj['added'] if w['word'] != word]
        promoted = dict(promoted[0])
        promo_note = (f'コーディネーター決定：{dropped} が data.json の {dup_pack} と'
                      f'重複のため added から昇格（Batch 6 の historian・geology 昇格と'
                      f'同じ型）。')
        note = (promoted.get('note') or '')
        if cond_note:
            note = (note + ' ' if note else '') + promo_note + ' ' + cond_note
        else:
            note = (note + ' ' if note else '') + promo_note + ' CEFR-J B2。'
        promoted['note'] = note
        promoted['videoGrades'] = ['g1']
        obj['video'] = obj['video'] + [promoted]

    # --- psychopath example fix (verify gate, 2026-12-26): the
    # Gemini example did not contain the word 'psychopath'; replaced
    # with a natural sentence containing it. ---
    patho = by_prefix['patho']
    for w in patho['video'] + patho['added']:
        if w['word'] == 'psychopath':
            assert 'psychopath' not in w['example']['en'].lower(), w['word']
            w['example'] = {
                'en': 'A psychopath often lacks empathy for others.',
                'ja': 'サイコパスは他者への共感に欠けることが多い。'}

    # --- paleo parts fix: paleo- -> pale- before vowel-initial bases ---
    paleo = by_prefix['paleo']
    for w in paleo['video'] + paleo['added']:
        if w['word'] in PALEO_FIX:
            assert w['parts'][0]['t'] == 'paleo-', w['word']
            w['parts'][0] = {'t': 'pale-', 'g': w['parts'][0]['g']}

    # No overlap with existing data.json words (verification already
    # checked this; re-assert here so the build cannot reintroduce one).
    existing = {w['word'] for p in data['prefixes'] + data['suffixes']
                for w in p['words']}
    new_prefixes = []
    pictos_needed = []
    for idx, prefix in enumerate(ORDER):
        obj = by_prefix[prefix]
        pid = prefix
        nxt = ORDER[idx + 1] if idx + 1 < len(ORDER) else None
        words = []
        seen = set()
        for w in list(obj['video']) + list(obj['added']):
            video = w in obj['video']
            assert w['word'] not in existing, \
                f"{prefix}/{w['word']}: already in data.json"
            assert w['word'] not in seen, \
                f"{prefix}/{w['word']}: duplicate in clean JSON"
            assert w.get('grades') == ['g1'], \
                f"{prefix}/{w['word']}: grades != ['g1']"
            if video:
                assert w.get('videoGrades') == ['g1'], \
                    f"{prefix}/{w['word']}: videoGrades != ['g1']"
            else:
                assert 'videoGrades' not in w, \
                    f"{prefix}/{w['word']}: added word carries videoGrades"
            seen.add(w['word'])
            entry = clean_entry_to_word(w, video)
            words.append(entry)
            pictos_needed.append(entry['picto'])

        # --- per-pack assertions (decisions doc) ---
        assert len(words) == EXPECTED_COUNTS[prefix], \
            f'{prefix}: {len(words)} words, expected {EXPECTED_COUNTS[prefix]}'
        assert [w['word'] for w in words if w.get('video')] == EXPECTED_VIDEO[prefix], \
            f'{prefix}: video words mismatch'
        assert len({w['word'] for w in words}) == len(words), f'{prefix}: duplicate words'
        assert len({w['meaning'] for w in words}) == len(words), \
            f'{prefix}: duplicate meanings: ' \
            f'{[m for m in [w["meaning"] for w in words] if [x["meaning"] for x in words].count(m) > 1]}'
        for w in words:
            assert all('(' not in p['t'] and ')' not in p['t'] for p in w['parts']), \
                f'{prefix}/{w["word"]}: parentheses left in parts'
            assert w['picto'] == picto_name(w['word']), f'{prefix}/{w["word"]}: picto mismatch'

        label, meaning, statement = G1_META[prefix]
        new_prefixes.append({
            'id': pid, 'label': label, 'meaning': meaning,
            'next': nxt, 'statement': statement,
            'words': words, 'picto': f'prefix-{pid}',
            'kind': 'prefix',
        })

    # Append the new 1級 chain after the existing pre1-bio (whose next
    # stays null: the g1 chain is separate, like the pre1 chain).
    data['prefixes'].extend(new_prefixes)
    data['meta']['version'] = '1.17.0'
    data['meta']['gradeLabel'] = '英検3級・準2級・準2級プラス・2級・準1級・1級'
    data['meta']['source'] = (
        data['meta']['source']
        + '＋1級接頭辞拡張（Gemini run1〜3 生成、オンライン辞書＋'
        'CEFR-J で検証済み。動画語は Gemini 選定の15接頭辞。'
        'asteroid・ecology・hydrology・idealism・pathology・sociology は'
        '既存語と重なるため不採用（代わりに astronomy・eco-friendly・'
        'hydrogen・ideal・pathologist・sociologist を added から昇格）。'
        'prebellicose・ideate-like・patholysis・pyromorphic・pathometry・'
        'orthoclas・ecopark・ideology-free は辞書に見出し語がないため、'
        'bellona は固有名詞のため、geoduck は Lushootseed 由来のため、'
        'demos は demo- の形成ではないため、demographics・'
        'pathogenicities は複数形のため、pale diet・paleozoic era は句のため、'
        'pyre はギリシャ語 pyr 直接由来のため不採用。'
        'paleontology・paleontologist・paleoceanography の第1部品は '
        'paleo- から pale- に修正（母音の前では pale- が結合形）。'
        '条件付き video 語は note に残し、級の再確認は動画制作時に行う）。')
    data['meta']['verifyNote'] = (
        data['meta']['verifyNote']
        + '1級接頭辞：asteroid（pre1-oid と重複）・backward（grade2-ward と'
        '重複）・democracy（pre2plus-acy と重複）・epidemic（grade2-epi と'
        '重複）・pandemic（pre1-pan と重複）・rebeldom（pre2plus-dom と重複）・'
        'electronics（pre1-ics と重複）・geology（grade2-ology と重複）・'
        'dehydrate（pre2-de と重複）・ecology・hydrology・idealism・'
        'pathology・sociology（いずれも grade2-ology / grade2-ism と重複）は'
        '既存語と重なるため不採用。prebellicose・ideate-like・patholysis・'
        'pyromorphic・pathometry・orthoclas・ecopark・ideology-free は辞書に'
        '見出し語がないため、bellona は固有名詞のため、geoduck は '
        'Lushootseed 由来のため、demos は demo- の形成ではないため、'
        'demographics・pathogenicities は複数形のため、pale diet・'
        'paleozoic era は句のため、pyre はギリシャ語 pyr 直接由来のため不採用。'
        'video が2語になった6パックは added から昇格（astro astronomy・'
        'eco eco-friendly・hydro hydrogen・ideo ideal・patho pathologist・'
        'socio sociologist）。paleontology・paleontologist・'
        'paleoceanography の第1部品は paleo- から pale- に修正。'
        'ideal* 家族 7語は結合母音 o 脱落のため parts がそのままでは組み'
        '立てられないが、言語学的に正しいため表示分解のまま残す（既存データ'
        'にも同型の語が 141語ある）。条件付き video 語は note に残し、級の再確認'
        'は動画制作時に行う。')

    (APP / 'data.json').write_text(
        json.dumps(data, ensure_ascii=False, separators=(',', ':')),
        encoding='utf-8')

    print('== per-prefix word counts (new) ==')
    total_new = total_video = 0
    for p in new_prefixes:
        n_video = sum(1 for w in p['words'] if w.get('video'))
        print(f"  {p['id']}: {len(p['words'])} words "
              f"(video {n_video} + added {len(p['words']) - n_video})")
        total_new += len(p['words'])
        total_video += n_video
    total_all = (sum(len(p['words']) for p in data['prefixes'])
                 + sum(len(p['words']) for p in data['suffixes']))
    total_video_all = sum(1 for p in data['prefixes'] + data['suffixes']
                          for w in p['words'] if w.get('video'))
    n_how_null = sum(1 for p in new_prefixes for w in p['words']
                     if w.get('how') is None)
    print(f'TOTAL: {total_all} words in {len(data["prefixes"])} prefixes + '
          f'{len(data["suffixes"])} suffixes '
          f'(new {total_new}: video {total_video} + added {total_new - total_video}); '
          f'video total {total_video_all}; how-null in new packs: {n_how_null}')
    print(f'PICTOGRAMS NEEDED ({len(pictos_needed)} word pictos + 15 thumbnails):')
    print('  ' + ' '.join(pictos_needed))


if __name__ == '__main__':
    main()
