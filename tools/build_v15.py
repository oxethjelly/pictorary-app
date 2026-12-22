#!/usr/bin/env python3
"""Build data.json v1.5.0 for Pictorary: add the 12 準2級 suffix packs.

Inputs:
  - Current data.json v1.4.0: 27 prefixes + 10 suffixes, 786 words
    (with corpus fields). They are copied VERBATIM — verify_data
    checks them byte-identical to tools/data-v1.4.0.json.
  - Gemini pre2 suffix run1 + run2 part files (already extracted,
    valid JSON): every suffix has video (3) + added (20).
  - tools/batch2-decisions.md — AUTHORITATIVE. Every DROP / FIX /
    REPLACEMENT below implements it exactly.

Batch 2 decisions (2026-12-22, dictionaries consulted + Gemini's own
notes + CEFR-J levels; every dropped/fixed word is reported):
  DROPS (9):
    - city (-ity video): not an -ity derivative (parts cit(y) + -y).
    - library (-ery video): strictly -ary. factory (-ery video):
      strictly -ory. (Same handling as Batch 1's English/Spanish.)
    - university (-ity added), translate (-ate added),
      concentrate (-ate added), unify (-ify added): already in
      data.json (pre2-uni / pre2-trans / pre2-co).
    - pollute (-ate added): ends in -ute, not -ate.
    - surmise (-ize added): parts sur- + -mise contain no -ize/-ise.
  REPLACEMENTS (promoted from added):
    - -ity video: city -> electricity (electric + -ity, transparent;
      electric is the -ic video word).
    - -ery video: library -> gallery, factory -> pottery (gallery =
      place, pottery = thing; the two -ery meanings, one each).
    - -ance video: distance -> importance (A2, base important A1,
      t->ce type most transparent); distance moves to added.
  FIXES:
    - magnet -> magnetic, giant -> gigantic (headword was wrong;
      example/note already use the -ic form; note cleared).
    - finalized -> finalize, meaning '確定した' -> '確定する'
      (past participle; example kept as an inflected-form example,
      same as 4 existing data.json entries).
    - offensive '攻撃的な' -> '不快な' (clashed with aggressive);
      security '安全' -> '安全（警備・保障）' (clashed with safety);
      native '出生地の' -> '生まれつきの' (example is about
      mother tongue).
    - parts: global normalization strips parenthesised segments
      like (e)/(ion) from every parts t (Batch 1's data.json has no
      parentheses); 25 further parts fixes listed in FIXES (sense +
      -itive, electric + -ity, hospital + -ity, curios- + -ity,
      possibil- + -ity, memor-/summar-/maxim-/minim-/sympath-/
      emphas-/apolog- + -ize, entr- + -ance, audi-/sci- + -ence,
      immigr-/particip-/applic-/merch-/oppon-/stud- + -ant/-ent,
      gall- + -ery, pott- + -ery, pan + -try, ent- + -ry).
    - science: -ence gloss '〜すること' -> '〜であること'.
    - gallery note -> French etymology; pantry note cleared.
  KEPT (conditional but kept, per the decisions doc): brotherhood,
  chance, balance, worship, client, agent, advertise, recognize,
  livelihood, patient, create, satisfy, musical, historic.
  B1/B2 / CEFR-unrecorded video words kept where the base is A1/A2
  with grade re-check owed at video production (same handling as
  v1.2.0 run2/run3 and v1.4.0 run1B).
  -ify/-ate inflected-form examples kept as natural English (same as
  4 existing data.json entries: misunderstand/mislead/withdraw/
  transmute).

Output: data.json v1.5.0 (video words first, then added, per suffix).
Corpus fields (level/freqRank/freqBand) are added afterwards by
tools/enrich_corpus_v15.py — this script does NOT set them.
"""
import json
import re
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(APP / 'tools'))
from load_suffix_parts import load_parts

# word -> reason (drops apply to every occurrence except where noted).
DROPS = {
    'university': 'already in data.json (pre2-uni)',
    'translate': 'already in data.json (pre2-trans)',
    'concentrate': 'already in data.json (pre2-co)',
    'unify': 'already in data.json (pre2-uni)',
    'pollute': 'ends in -ute, not -ate; parts pollut + -e show no -ate',
    'surmise': 'parts sur- + -mise contain no -ize/-ise',
}
# word -> {field: new value}. 'word' renames the entry. 'note': ''
# removes the note key. 'parts' is a full replacement list.
FIXES = {
    'magnet': {'word': 'magnetic', 'note': ''},
    'giant': {'word': 'gigantic', 'note': ''},
    'finalized': {'word': 'finalize', 'meaning': '確定する',
                  'note': '抽象的で絵にしにくい'},
    'offensive': {'meaning': '不快な'},
    'security': {'meaning': '安全（警備・保障）',
                 'how': '「安全であること」→「安全（警備・保障）」'},
    'native': {'meaning': '生まれつきの',
               'how': '「生まれたときからの」→「生まれつきの」'},
    'sensitive': {'parts': [{'t': 'sense', 'g': '感覚'},
                            {'t': '-itive', 'g': '〜する性質の'}]},
    'electricity': {'parts': [{'t': 'electric', 'g': '電気の'},
                              {'t': '-ity', 'g': '〜であること'}]},
    'hospitality': {'parts': [{'t': 'hospital', 'g': 'もてなしの場'},
                                {'t': '-ity', 'g': '〜の性質'}]},
    'curiosity': {'parts': [{'t': 'curios-', 'g': '好奇心が強い'},
                              {'t': '-ity', 'g': '〜であること'}]},
    'possibility': {'parts': [{'t': 'possibil-', 'g': '可能な'},
                              {'t': '-ity', 'g': '〜であること'}]},
    'memorize': {'parts': [{'t': 'memor-', 'g': '記憶'},
                           {'t': '-ize', 'g': '〜にする'}]},
    'summarize': {'parts': [{'t': 'summar-', 'g': '要約'},
                            {'t': '-ize', 'g': '〜にする'}]},
    'maximize': {'parts': [{'t': 'maxim-', 'g': '最大'},
                           {'t': '-ize', 'g': '〜にする'}]},
    'minimize': {'parts': [{'t': 'minim-', 'g': '最小'},
                           {'t': '-ize', 'g': '〜にする'}]},
    'sympathize': {'parts': [{'t': 'sympath-', 'g': '同情'},
                             {'t': '-ize', 'g': '〜にする'}]},
    'emphasize': {'parts': [{'t': 'emphas-', 'g': '強調'},
                            {'t': '-ize', 'g': '〜にする'}]},
    'apologize': {'parts': [{'t': 'apolog-', 'g': '謝罪'},
                            {'t': '-ize', 'g': '〜にする'}]},
    'entrance': {'parts': [{'t': 'entr-', 'g': '入る'},
                           {'t': '-ance', 'g': '〜すること'}]},
    'audience': {'parts': [{'t': 'audi-', 'g': '聞く'},
                           {'t': '-ence', 'g': '〜すること'}]},
    'science': {'parts': [{'t': 'sci-', 'g': '知る'},
                          {'t': '-ence', 'g': '〜であること'}]},
    'immigrant': {'parts': [{'t': 'immigr-', 'g': '移住する'},
                            {'t': '-ant', 'g': '〜する人'}]},
    'participant': {'parts': [{'t': 'particip-', 'g': '参加する'},
                                {'t': '-ant', 'g': '〜する人'}]},
    'applicant': {'parts': [{'t': 'applic-', 'g': '応募する'},
                              {'t': '-ant', 'g': '〜する人'}]},
    'merchant': {'parts': [{'t': 'merch-', 'g': '商う'},
                           {'t': '-ant', 'g': '〜する人'}]},
    'opponent': {'parts': [{'t': 'oppon-', 'g': '反対する・対抗する'},
                             {'t': '-ent', 'g': '〜する人'}]},
    'student': {'parts': [{'t': 'stud-', 'g': '学ぶ'},
                          {'t': '-ent', 'g': '〜する人'}]},
    'gallery': {'parts': [{'t': 'gall-', 'g': '廊下・屋根付き空間'},
                          {'t': '-ery', 'g': '〜の場所'}],
                'note': '語源はフランス語 galerie（廊下・屋根付き空間）。'},
    'pottery': {'parts': [{'t': 'pott-', 'g': 'つぼ・鉢'},
                          {'t': '-ery', 'g': '〜を作る場所・もの'}]},
    'pantry': {'parts': [{'t': 'pan', 'g': 'パン'},
                         {'t': '-try', 'g': '〜の場所'}],
               'note': ''},
    'entry': {'parts': [{'t': 'ent-', 'g': '入る'},
                        {'t': '-ry', 'g': '〜すること・場所'}]},
}

# suffix -> (label, meaning, statement).
SUF_META = {
    'ive': ('-ive', '〜する性質の', '-ive は「〜する性質の」という意味です。'),
    'ity': ('-ity', '〜であること', '-ity は「〜であること」という意味です。'),
    'al': ('-al', '〜の', '-al は「〜の」という意味です。'),
    'ic': ('-ic', '〜の', '-ic は「〜の」という意味です。'),
    'ate': ('-ate', '〜にする', '-ate は「〜にする」という意味です。'),
    'ify': ('-ify', '〜にする', '-ify は「〜にする」という意味です。'),
    'ize': ('-ize', '〜にする', '-ize は「〜にする」という意味です。'),
    'ance': ('-ance', '〜であること', '-ance は「〜であること」という意味です。'),
    'ant': ('-ant', '〜する人・もの', '-ant は「〜する人・もの」という意味です。'),
    'ery': ('-ery', '〜する場所・こと', '-ery は「〜する場所・こと」という意味です。'),
    'hood': ('-hood', '〜であること', '-hood は「〜であること」という意味です。'),
    'ship': ('-ship', '〜であること', '-ship は「〜であること」という意味です。'),
}

# Order of the 12 new suffix packs.
ORDER = ['ive', 'ity', 'al', 'ic', 'ate', 'ify', 'ize', 'ance', 'ant',
         'ery', 'hood', 'ship']

# Expected final counts per suffix (video 3 + added), per the decisions doc.
EXPECTED_COUNTS = {'ive': 23, 'ity': 21, 'al': 23, 'ic': 23, 'ate': 20,
                   'ify': 22, 'ize': 22, 'ance': 23, 'ant': 23, 'ery': 21,
                   'hood': 23, 'ship': 23}
# Expected final video words per suffix, per the decisions doc.
EXPECTED_VIDEO = {
    'ive': ['active', 'creative', 'expensive'],
    'ity': ['electricity', 'ability', 'activity'],
    'al': ['natural', 'national', 'musical'],
    'ic': ['historic', 'electric', 'scientific'],
    'ate': ['create', 'celebrate', 'decorate'],
    'ify': ['identify', 'satisfy', 'simplify'],
    'ize': ['realize', 'organize', 'apologize'],
    'ance': ['chance', 'importance', 'difference'],
    'ant': ['student', 'assistant', 'patient'],
    'ery': ['bakery', 'gallery', 'pottery'],
    'hood': ['childhood', 'neighborhood', 'brotherhood'],
    'ship': ['friendship', 'relationship', 'membership'],
}

# Video-word replacements: old video word -> replacement promoted from
# the suffix's added list. The old word is dropped (does not
# illustrate the suffix).
REPLACE_VIDEO = {
    'ity': [('city', 'electricity')],
    'ery': [('library', 'gallery'), ('factory', 'pottery')],
    'ance': [('distance', 'importance')],
}
# Of the replaced video words, these move to added instead of dropping.
MOVE_TO_ADDED = {'ance': {'distance'}}


def strip_paren(t):
    """Remove parenthesised segments: 'decorat(e)' -> 'decorat',
    'explos(ion)' -> 'explos'. Gemini batch-2 marks the letters dropped
    at the join in parentheses; Batch 1's data.json has no parentheses."""
    return re.sub(r'\([^)]*\)', '', t)


def gemini_entry_to_word(w, video=False):
    entry = {'word': w['word'], 'meaning': w['meaning'],
             'parts': [{'t': strip_paren(p['t']), 'g': p['g']}
                       for p in w['parts']],
             'how': w.get('how'),
             'picto': w['word'],
             'examples': [w['example']]}
    if video:
        entry['video'] = True
    if w.get('note'):
        entry['note'] = w['note']
    name = w['word']
    if name in FIXES:
        for k, v in FIXES[name].items():
            if k == 'word':
                entry['word'] = v
                entry['picto'] = v
            elif k == 'note' and v == '':
                entry.pop('note', None)
            else:
                entry[k] = v
    return entry


def main():
    data = json.loads((APP / 'data.json').read_text(encoding='utf-8'))
    assert data['meta']['version'] == '1.4.0', data['meta']['version']
    ref = json.loads((APP / 'tools' / 'data-v1.4.0.json').read_text(encoding='utf-8'))
    assert data['prefixes'] == ref['prefixes'], '27 prefixes must be untouched in v1.4.0'
    assert data['suffixes'] == ref['suffixes'], '10 suffixes must be untouched in v1.4.0'
    assert data['suffixes'][-1]['id'] == 'suf-ous'
    assert data['suffixes'][-1]['next'] is None, 'suf-ous.next must be null in v1.4.0'

    # --- Gemini part files ---
    by_suffix = {}
    for pat in ('gemini-output-grade-pre2-suffix-run1-part*.md',
                'gemini-output-grade-pre2-suffix-run2-part*.md'):
        for obj in load_parts(str(APP / pat)):
            assert obj['suffix'] not in by_suffix, obj['suffix']
            by_suffix[obj['suffix']] = obj
    assert set(by_suffix) == set(ORDER), set(by_suffix) ^ set(ORDER)

    dropped, fixed, promoted, moved = [], [], [], []
    new_suffixes = []
    pictos_needed = []
    for idx, suffix in enumerate(ORDER):
        obj = by_suffix[suffix]
        pid = f'suf-{suffix}'
        nxt = f"suf-{ORDER[idx + 1]}" if idx + 1 < len(ORDER) else None
        words = []
        seen = set()

        def add_from_gemini(w, video):
            name = w['word']
            if name in DROPS:
                dropped.append(f'{name} ({suffix}): {DROPS[name]}')
                return False
            if name in seen:
                dropped.append(f'{name} ({suffix}): duplicate in Gemini file')
                return False
            seen.add(name)
            entry = gemini_entry_to_word(w, video)
            if name in FIXES:
                fixed.append(f"{name} ({suffix})"
                             + (f" -> {FIXES[name]['word']}" if 'word' in FIXES[name] else ''))
            seen.add(entry['word'])
            words.append(entry)
            return True

        label, meaning, statement = SUF_META[suffix]
        video = list(obj['video'])
        promoted_words = set()
        moved_entries = []
        if suffix in REPLACE_VIDEO:
            for old, new in REPLACE_VIDEO[suffix]:
                assert [w['word'] for w in video].count(old) == 1, (suffix, old)
                assert new not in [w['word'] for w in video], (suffix, new)
                assert any(w['word'] == new for w in obj['added']), (suffix, new)
                video = [w if w['word'] != old else
                         next(x for x in obj['added'] if x['word'] == new)
                         for w in video]
                if old in MOVE_TO_ADDED.get(suffix, set()):
                    moved_entries.append(
                        next(x for x in obj['video'] if x['word'] == old))
                    moved.append(f'{old} ({suffix}): video -> added, '
                                 f'replaced in video by {new} from added')
                else:
                    dropped.append(f'{old} ({suffix}): does not illustrate '
                                   f'-{suffix} (replaced by {new} from added)')
                promoted.append(f'{new} ({suffix}): promoted added -> video')
                promoted_words.add(new)
        for w in video:
            if add_from_gemini(w, True):
                pictos_needed.append(gemini_entry_to_word(w)['word'])
        for w in obj['added']:
            if w['word'] in promoted_words:
                continue
            if add_from_gemini(w, False):
                pictos_needed.append(gemini_entry_to_word(w)['word'])
        for w in moved_entries:
            if add_from_gemini(w, False):
                pictos_needed.append(gemini_entry_to_word(w)['word'])

        # --- per-pack assertions (decisions doc) ---
        assert len(words) == EXPECTED_COUNTS[suffix], \
            f'{suffix}: {len(words)} words, expected {EXPECTED_COUNTS[suffix]}'
        assert [w['word'] for w in words if w.get('video')] == EXPECTED_VIDEO[suffix], \
            f'{suffix}: video words mismatch'
        assert len({w['word'] for w in words}) == len(words), f'{suffix}: duplicate words'
        assert len({w['meaning'] for w in words}) == len(words), \
            f'{suffix}: duplicate meanings: ' \
            f'{[m for m in [w["meaning"] for w in words] if [x["meaning"] for x in words].count(m) > 1]}'
        for w in words:
            assert all('(' not in p['t'] and ')' not in p['t'] for p in w['parts']), \
                f'{suffix}/{w["word"]}: parentheses left in parts'
            assert w['picto'] == w['word'], f'{suffix}/{w["word"]}: picto mismatch'

        new_suffixes.append({
            'id': pid, 'label': label, 'meaning': meaning,
            'next': nxt, 'statement': statement,
            'words': words, 'picto': f'prefix-{pid}',
            'kind': 'suffix', 'stars': 2,
        })

    # Append the new chain after the existing suf-ous (whose next is null).
    data['suffixes'][-1]['next'] = 'suf-ive'
    data['suffixes'].extend(new_suffixes)
    data['meta']['version'] = '1.5.0'
    data['meta']['source'] = (
        data['meta']['source']
        + '＋準2級接尾辞拡張（Gemini run1・run2 生成、オンライン辞書＋'
        'CEFR-J で検証済み。動画語は全12接尾辞とも Gemini 選定。'
        '-ity の動画語は city（-ity の派生語ではない）を外し、added から '
        'electricity に差し替えた。-ery の動画語は library（厳密には '
        '-ary）・factory（厳密には -ory）を外し、added から gallery・'
        'pottery に差し替えた。-ance の動画語は distance を added へ移し、'
        'importance を video とした。B1/B2・CEFR 未収録の動画語は、基部が '
        'A1/A2 の基本語で型が透明なものは採用し、級の再確認は将来の動画'
        '制作時に行う＝v1.2.0 の run2/run3 と同じ扱い）。')
    data['meta']['verifyNote'] = (
        data['meta']['verifyNote']
        + '準2級接尾辞：-ity は city を不採用とし electricity を video '
        'に昇格、-ery は library・factory を不採用とし gallery・pottery '
        'を video に昇格、-ance は importance を video とし distance を '
        'added へ移した。university・translate・concentrate・unify は'
        '既存語と重なるため不採用。pollute は語尾が -ute、surmise は '
        'parts に -ize/-ise を含まないため不採用。magnet→magnetic、'
        'giant→gigantic、finalized→finalize（「確定する」）に修正。'
        'offensive は「不快な」（aggressive と区別）、security は'
        '「安全（警備・保障）」（safety と区別）、native は'
        '「生まれつきの」とした。parts の括弧記法（(e)・(ion) 等）は'
        'すべて除去し、25語の分解を組み立てられる形に修正した。'
        '-ify・-ate の活用形の例文は自然な英語として維持（既存の '
        'misunderstand・mislead・withdraw・transmute と同じ型）。'
        'how が null のエントリは 29件（video 4件＋added 25件）。')

    (APP / 'data.json').write_text(
        json.dumps(data, ensure_ascii=False, separators=(',', ':')),
        encoding='utf-8')

    print('== per-suffix word counts (new) ==')
    total_new = total_video = 0
    for p in new_suffixes:
        n_video = sum(1 for w in p['words'] if w.get('video'))
        print(f"  {p['id']}: {len(p['words'])} words "
              f"(video {n_video} + added {len(p['words']) - n_video})")
        total_new += len(p['words'])
        total_video += n_video
    total_all = (sum(len(p['words']) for p in data['prefixes'])
                 + sum(len(p['words']) for p in data['suffixes']))
    total_video_all = sum(1 for p in data['prefixes'] + data['suffixes']
                          for w in p['words'] if w.get('video'))
    n_how_null = sum(1 for p in new_suffixes for w in p['words']
                     if w.get('how') is None)
    print(f'TOTAL: {total_all} words in {len(data["prefixes"])} prefixes + '
          f'{len(data["suffixes"])} suffixes '
          f'(new {total_new}: video {total_video} + added {total_new - total_video}); '
          f'video total {total_video_all}; how-null in new packs: {n_how_null}')
    print(f'DROPPED ({len(dropped)}):')
    for d in dropped:
        print(f'  - {d}')
    print(f'FIXED ({len(fixed)}):')
    for f in fixed:
        print(f'  - {f}')
    print(f'PROMOTED: {promoted}')
    print(f'MOVED video->added: {moved}')
    print(f'PICTOGRAMS NEEDED ({len(pictos_needed)} word pictos + 12 thumbnails):')
    print('  ' + ' '.join(pictos_needed))


if __name__ == '__main__':
    main()
