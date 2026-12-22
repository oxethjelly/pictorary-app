#!/usr/bin/env python3
"""Build data.json v1.6.0: remove the star difficulty system entirely.

User decision 2026-12-23 00:31 (「星はなくそう」): prefixes get no
grade/star, words get no star. The app becomes: pick a prefix, learn
its words. No difficulty claims anywhere.

This script (run once):
  * saves the current data.json (v1.5.0) as tools/data-v1.5.0.json
  * removes the 'stars' field from every pack (27 prefixes + 22 suffixes)
  * bumps meta.version to 1.6.0 and records the change in verifyNote
  * asserts word/pack totals are unchanged and no 'stars' remains

Per-word corpus marks (CEFR-J + NGSL: level / freqRank / freqBand)
are NOT touched — the user removed stars, not the corpus data.
Grades stay as internal production order in the expansion program
(briefs / driver / state file) — untouched by this script.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.dirname(HERE)
DATA_PATH = os.path.join(APP, 'data.json')
BACKUP_PATH = os.path.join(HERE, 'data-v1.5.0.json')

NOTE = ('v1.6.0（2026-12-23）：星システムを全面廃止（ユーザー決定）。'
        '全49パックから stars フィールドを削除。gradeStars()・星表示・'
        '星の凡例も app.js / styles.css から除去。ホームは接頭辞／接尾辞の'
        '2区分＋チェーン順のまま。単語ごとの頻度・レベル表示（CEFR-J＋NGSL）'
        'は変更なし。')


def main():
    data = json.load(open(DATA_PATH, encoding='utf-8'))
    assert data['meta']['version'] == '1.5.0', data['meta']['version']
    packs = data['prefixes'] + data['suffixes']
    assert len(packs) == 49, len(packs)
    total_words = sum(len(p['words']) for p in packs)
    assert total_words == 1053, total_words
    n_starred = sum(1 for p in packs if 'stars' in p)
    print(f'v1.5.0: {len(packs)} packs, {total_words} words, '
          f'{n_starred} packs carry a stars field')

    # Record copy of v1.5.0 before changing anything.
    with open(BACKUP_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f'saved v1.5.0 record copy -> {BACKUP_PATH}')

    for p in packs:
        p.pop('stars', None)
    data['meta']['version'] = '1.6.0'
    data['meta']['verifyNote'] = data['meta'].get('verifyNote', '') + NOTE

    with open(DATA_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    # Verify the result.
    check = json.load(open(DATA_PATH, encoding='utf-8'))
    assert check['meta']['version'] == '1.6.0'
    packs2 = check['prefixes'] + check['suffixes']
    assert len(packs2) == 49
    assert sum(len(p['words']) for p in packs2) == 1053
    assert not any('stars' in p for p in packs2), 'stars field remains!'
    # Note: the string 'stars' still appears in meta.verifyNote, where
    # the removal is recorded as history — that is intentional. Only the
    # per-pack 'stars' FIELD must be gone.
    print('v1.6.0 written: 49 packs, 1053 words, no stars field anywhere')


if __name__ == '__main__':
    main()
