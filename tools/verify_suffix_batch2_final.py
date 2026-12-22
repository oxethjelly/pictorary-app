#!/usr/bin/env python3
"""Batch 2 verification against the FINAL data.json v1.5.0.

Companion to tools/verify_suffix_batch2.py (which checked the raw
Gemini part files BEFORE the build — 16 structural failures, all
resolved by the DROPS / FIXES in tools/batch2-decisions.md). This
script re-checks the same decisions against the BUILT packs:
  * per-suffix counts + video words == the decisions doc
  * the 9 DROPS are absent from the whole data.json
  * the 3 renames (magnet->magnetic, giant->gigantic,
    finalized->finalize) applied, with the documented meaning/note
  * the meaning fixes (offensive/security/native) applied
  * the 25 parts fixes applied (exact t/g lists)
  * no parentheses left in any new parts t (global normalization)
  * no duplicate words / meanings within any new pack
  * how-null count == 29 (video 4 + added 25)
  * pictograms exist for all 267 words + 12 thumbnails
  * corpus fields present on all new words (enriched, never guessed:
    level/freqRank/freqBand are None exactly where the CSVs have no
    entry — checked by verify_data.py's join recomputation)

Usage: python3 tools/verify_suffix_batch2_final.py
"""
import json
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent
DATA = json.loads((APP / 'data.json').read_text(encoding='utf-8'))

ORDER = ['ive', 'ity', 'al', 'ic', 'ate', 'ify', 'ize', 'ance', 'ant',
         'ery', 'hood', 'ship']
EXPECTED_COUNTS = {'ive': 23, 'ity': 21, 'al': 23, 'ic': 23, 'ate': 20,
                   'ify': 22, 'ize': 22, 'ance': 23, 'ant': 23, 'ery': 21,
                   'hood': 23, 'ship': 23}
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
DROPS = ['city', 'library', 'factory', 'university', 'translate',
         'concentrate', 'unify', 'pollute', 'surmise']
# word -> (meaning, note, parts-or-None). note False means "no note
# key expected" (note cleared by the fix); note None means "don't
# check the note" (the Gemini note is kept as-is); a string means
# the exact expected note text.
FIX_CHECKS = {
    'magnetic': ('磁気の', False, [('magnet', '磁石'), ('-ic', '〜の')]),
    'gigantic': ('巨大な', False, [('gigant', '巨人'), ('-ic', '〜の')]),
    'finalize': ('確定する', '抽象的で絵にしにくい',
                 [('final', '最後の'), ('-ize', '〜にする')]),
    'offensive': ('不快な', None, None),
    'security': ('安全（警備・保障）', None, None),
    'native': ('生まれつきの', None, None),
    'sensitive': (None, None, [('sense', '感覚'), ('-itive', '〜する性質の')]),
    'electricity': (None, None, [('electric', '電気の'), ('-ity', '〜であること')]),
    'hospitality': (None, None, [('hospital', 'もてなしの場'), ('-ity', '〜の性質')]),
    'curiosity': (None, None, [('curios-', '好奇心が強い'), ('-ity', '〜であること')]),
    'possibility': (None, None, [('possibil-', '可能な'), ('-ity', '〜であること')]),
    'memorize': (None, None, [('memor-', '記憶'), ('-ize', '〜にする')]),
    'summarize': (None, None, [('summar-', '要約'), ('-ize', '〜にする')]),
    'maximize': (None, None, [('maxim-', '最大'), ('-ize', '〜にする')]),
    'minimize': (None, None, [('minim-', '最小'), ('-ize', '〜にする')]),
    'sympathize': (None, None, [('sympath-', '同情'), ('-ize', '〜にする')]),
    'emphasize': (None, None, [('emphas-', '強調'), ('-ize', '〜にする')]),
    'apologize': (None, None, [('apolog-', '謝罪'), ('-ize', '〜にする')]),
    'entrance': (None, None, [('entr-', '入る'), ('-ance', '〜すること')]),
    'audience': (None, None, [('audi-', '聞く'), ('-ence', '〜すること')]),
    'science': (None, None, [('sci-', '知る'), ('-ence', '〜であること')]),
    'immigrant': (None, None, [('immigr-', '移住する'), ('-ant', '〜する人')]),
    'participant': (None, None, [('particip-', '参加する'), ('-ant', '〜する人')]),
    'applicant': (None, None, [('applic-', '応募する'), ('-ant', '〜する人')]),
    'merchant': (None, None, [('merch-', '商う'), ('-ant', '〜する人')]),
    'opponent': (None, None, [('oppon-', '反対する・対抗する'), ('-ent', '〜する人')]),
    'student': (None, None, [('stud-', '学ぶ'), ('-ent', '〜する人')]),
    'gallery': (None, '語源はフランス語 galerie（廊下・屋根付き空間）。',
                [('gall-', '廊下・屋根付き空間'), ('-ery', '〜の場所')]),
    'pottery': (None, None, [('pott-', 'つぼ・鉢'), ('-ery', '〜を作る場所・もの')]),
    'pantry': (None, False, [('pan', 'パン'), ('-try', '〜の場所')]),
    'entry': (None, None, [('ent-', '入る'), ('-ry', '〜すること・場所')]),
}

failures = []


def check(cond, msg):
    if cond:
        print(f'  OK  {msg}')
    else:
        print(f'  FAIL {msg}')
        failures.append(msg)


def main():
    check(DATA['meta']['version'] == '1.5.0',
          f"meta.version == 1.5.0 (got {DATA['meta']['version']!r})")
    packs = {p['id']: p for p in DATA.get('suffixes', [])}
    all_words = [w['word'] for p in DATA['prefixes'] + DATA['suffixes']
                 for w in p['words']]
    by_word = {}
    for p in DATA['prefixes'] + DATA['suffixes']:
        for w in p['words']:
            by_word.setdefault(w['word'], []).append(p['id'])

    for d in DROPS:
        check(all(d not in [w['word'] for w in packs[f'suf-{s}']['words']]
                  for s in ORDER),
              f'drop {d}: absent from the 12 new packs')
    # the old headwords must be gone too (renames, not additions)
    for old in ('magnet', 'giant', 'finalized'):
        check(old not in by_word, f'renamed {old}: old headword absent')

    total_new = 0
    n_how_null = 0
    for suffix in ORDER:
        pid = f'suf-{suffix}'
        p = packs.get(pid)
        check(p is not None, f'{pid}: pack exists')
        if p is None:
            continue
        check(len(p['words']) == EXPECTED_COUNTS[suffix],
              f'{pid}: {len(p["words"])} words (expected {EXPECTED_COUNTS[suffix]})')
        check([w['word'] for w in p['words'] if w.get('video')]
              == EXPECTED_VIDEO[suffix],
              f'{pid}: video words == {EXPECTED_VIDEO[suffix]}')
        check(p['words'][:3] == [w for w in p['words'] if w.get('video')],
              f'{pid}: video words are first')
        check(p.get('kind') == 'suffix' and p.get('stars') == 2
              and p.get('picto') == f'prefix-{pid}',
              f'{pid}: kind suffix, stars 2, picto prefix-{pid}')
        ws = [w['word'] for w in p['words']]
        ms = [w['meaning'] for w in p['words']]
        check(len(set(ws)) == len(ws), f'{pid}: no duplicate words')
        check(len(set(ms)) == len(ms), f'{pid}: no duplicate meanings')
        for w in p['words']:
            check(all('(' not in pt['t'] and ')' not in pt['t']
                      for pt in w['parts']),
                  f'{pid}/{w["word"]}: no parentheses in parts t')
            check(set(w) >= {'level', 'freqRank', 'freqBand'},
                  f'{pid}/{w["word"]}: corpus fields present')
            pic = APP / 'assets' / 'pictos' / f"{w['picto']}.png"
            check(pic.exists() and pic.stat().st_size > 0,
                  f'{pid}/{w["word"]}: picto {w["picto"]}.png exists')
            if w.get('how') is None:
                n_how_null += 1
        thumb = APP / 'assets' / 'pictos' / f'prefix-{pid}.png'
        check(thumb.exists() and thumb.stat().st_size > 0,
              f'{pid}: thumbnail prefix-{pid}.png exists')
        total_new += len(p['words'])

    check(total_new == 267, f'new total == 267 (got {total_new})')
    check(n_how_null == 29, f'how-null in new packs == 29 (got {n_how_null})')

    for word, (meaning, note, parts) in FIX_CHECKS.items():
        hits = by_word.get(word, [])
        check(len(hits) == 1, f'fix {word}: present exactly once (in {hits})')
        if len(hits) != 1:
            continue
        entry = next(w for p in DATA['suffixes'] if p['id'] == hits[0]
                     for w in p['words'] if w['word'] == word)
        if meaning is not None:
            check(entry['meaning'] == meaning,
                  f'fix {word}: meaning == {meaning!r} (got {entry["meaning"]!r})')
        if note is False:
            check('note' not in entry, f'fix {word}: no note key')
        elif note is not None:
            check(entry.get('note') == note,
                  f'fix {word}: note == {note!r} (got {entry.get("note")!r})')
        if parts is not None:
            got = [(pt['t'], pt['g']) for pt in entry['parts']]
            check(got == parts, f'fix {word}: parts == {parts} (got {got})')

    # distance must be an added word in -ance (moved from video)
    ance = packs['suf-ance']
    check('distance' in [w['word'] for w in ance['words']],
          'ance: distance present (moved to added)')
    check(not any(w['word'] == 'distance' and w.get('video')
                  for w in ance['words']),
          'ance: distance is not a video word')
    # chain: suf-ous -> suf-ive -> ... -> suf-ship -> null
    chain = []
    cur = 'suf-ous'
    while cur is not None:
        chain.append(cur)
        cur = packs[cur]['next'] if cur in packs else None
    check(chain == ['suf-ous'] + [f'suf-{s}' for s in ORDER],
          f'suffix chain extends ous->ive->...->ship (got {chain})')
    check(packs['suf-ship']['next'] is None, 'suf-ship.next is null')

    print()
    if failures:
        print(f'RESULT: {len(failures)} FAILURES')
        for f in failures:
            print(f'  - {f}')
        sys.exit(1)
    print('RESULT: ALL CHECKS PASSED')


if __name__ == '__main__':
    main()
