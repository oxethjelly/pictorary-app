#!/usr/bin/env python3
"""Enrich pictogram-vocab-app data.json with per-word corpus data (v1.17.0).

Same rules as tools/enrich_corpus.py (v1.3.0):
  level     CEFR level from CEFR-J Wordlist v1.5, or null if absent.
  freqRank  NGSL rank (1-2809), or null if absent.
  freqBand  '高' if rank <= 1000, '中' if rank 1001-2809, else null.
  Join by exact case-insensitive match; lowest CEFR level per headword;
  no '低' band invented.

v1.17.0 changes: expects meta.version 1.17.0 (already built by
build_v21.py, which bumped the version), enriches the 2925 words in
place, and recomputes the coverage numbers for the note (now 2644 words
incl. the 30 new Batch 6 suffix packs) instead of hardcoding the
v1.9.0 counts.

Usage: python3 tools/enrich_corpus_v19.py [--check]
  Default: enrich data.json in place and print the coverage report.
  --check: read-only; recompute the join and print the report.
"""
import argparse
import csv
import json
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent
CEFR_CSV = APP / 'tools' / 'cefr-j-wordlist-v1.5.csv'
NGSL_CSV = APP / 'tools' / 'ngsl-rank.csv'
DATA = APP / 'data.json'

LEVEL_ORDER = {'A1': 1, 'A2': 2, 'B1': 3, 'B2': 4, 'C1': 5, 'C2': 6}
OLD_VERSION = '1.17.0'
NEW_VERSION = '1.17.0'


def load_cefr():
    levels = {}
    with open(CEFR_CSV, newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            hw = row['headword'].strip().lower()
            lvl = row['CEFR'].strip()
            if lvl not in LEVEL_ORDER:
                raise ValueError(f'unexpected CEFR level {lvl!r} for {hw!r}')
            if hw not in levels or LEVEL_ORDER[lvl] < LEVEL_ORDER[levels[hw]]:
                levels[hw] = lvl
    return levels


def load_ngsl():
    ranks = {}
    with open(NGSL_CSV, newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            ranks[row['word'].strip().lower()] = int(row['ngsl_rank'])
    return ranks


def band(rank):
    if rank is None:
        return None
    return '高' if rank <= 1000 else '中'


def coverage(words, cefr, ngsl):
    n_cefr = sum(1 for w in words if w.lower() in cefr)
    n_ngsl = sum(1 for w in words if w.lower() in ngsl)
    n_both = sum(1 for w in words if w.lower() in cefr and w.lower() in ngsl)
    n_neither = sum(1 for w in words
                    if w.lower() not in cefr and w.lower() not in ngsl)
    return n_cefr, n_ngsl, n_both, n_neither


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true',
                    help='read-only: print the coverage report, write nothing')
    args = ap.parse_args()

    cefr = load_cefr()
    ngsl = load_ngsl()
    data = json.loads(DATA.read_text(encoding='utf-8'))
    packs = list(data.get('prefixes', [])) + list(data.get('suffixes', []))
    words = [w for p in packs for w in p['words']]
    video = [w for w in words if w.get('video')]

    n_cefr, n_ngsl, n_both, n_neither = coverage(
        [w['word'] for w in words], cefr, ngsl)
    v_cefr, v_ngsl, v_both, v_neither = coverage(
        [w['word'] for w in video], cefr, ngsl)

    print(f'CEFR-J headwords: {len(cefr)} (lowest level per headword)')
    print(f'NGSL words: {len(ngsl)} (rank 1-{max(ngsl.values())})')
    print(f'entries: {len(words)} (unique '
          f'{len({w["word"].lower() for w in words})}), video: {len(video)}')
    print(f'coverage all: CEFR {n_cefr}, NGSL {n_ngsl}, '
          f'both {n_both}, neither {n_neither}')
    print(f'coverage video: CEFR {v_cefr}, NGSL {v_ngsl}, '
          f'both {v_both}, neither {v_neither} (of {len(video)})')

    if args.check:
        return 0

    if data.get('meta', {}).get('version') != OLD_VERSION:
        print(f"REFUSING: expected meta.version {OLD_VERSION}, got "
              f"{data.get('meta', {}).get('version')!r}", file=sys.stderr)
        return 1

    for w in words:
        key = w['word'].lower()
        rank = ngsl.get(key)
        w['level'] = cefr.get(key)
        w['freqRank'] = rank
        w['freqBand'] = band(rank)

    note = ('頻度・レベル：CEFR-J Wordlist v1.5 '
            '(https://raw.githubusercontent.com/openlanguageprofiles/olp-en-cefrj/master/cefrj-vocabulary-profile-1.5.csv；'
            'Tono CEFR-J の Open Language Profiles による再公開、引用つき自由利用）と '
            'NGSL 1.2（https://www.wordecks.app/ngsl/wordecks-ngsl-levels.csv；'
            'Wordecks による再公開、順位は NGSL 統計のまま、CC BY-SA 4.0）から取得。'
            '単語と完全一致（大文字小文字を区別しない）でのみ結合。'
            'CEFRレベルは品詞ごとに複数ある場合は最も低いもの（最初に学ぶもの）。'
            '頻度：NGSL順位1000位以内＝高、1001〜2809位＝中、リスト外は「低」を作らず空欄。'
            f'カバー率（{len(words)}語）：CEFR {n_cefr}語、NGSL {n_ngsl}語、両方 {n_both}語、'
            f'どちらもなし {n_neither}語。動画語（{len(video)}語）：CEFR {v_cefr}語、'
            f'NGSL {v_ngsl}語、両方 {v_both}語、どちらもなし {v_neither}語。')
    data['meta']['version'] = NEW_VERSION
    data['meta']['corpusNote'] = note

    DATA.write_text(json.dumps(data, ensure_ascii=False,
                               separators=(',', ':')), encoding='utf-8')
    print(f'wrote {DATA} (meta.version {NEW_VERSION})')
    return 0


if __name__ == '__main__':
    sys.exit(main())
