#!/usr/bin/env python3
"""Batch 2 verification: structural + overlap + decomposition + corpus
checks for the 12 new 準2級 suffix packs (Gemini pre2 run1 + run2).

All 12 suffixes have video 3 + added 20 from Gemini (no fixed
RUN1A_VIDEO list — Batch 1's lesson: video-vs-added overlap is
checked here BEFORE any build).
"""
import csv
import json
import re
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(APP / 'tools'))
from load_suffix_parts import load_parts

ORDER = ['ive', 'ity', 'al', 'ic', 'ate', 'ify', 'ize', 'ance', 'ant', 'ery', 'hood', 'ship']

failures = []
notes = []

def check(cond, msg):
    if not cond:
        failures.append(msg)
    return cond

def strip_paren(t):
    """Remove parenthesised segments: 'decorat(e)' -> 'decorat',
    'explos(ion)' -> 'explos'. Gemini batch-2 marks the letters dropped
    at the join in parentheses."""
    return re.sub(r'\([^)]*\)', '', t)

def concat_parts(parts):
    """Join part texts (strip hyphens and parenthesised segments)."""
    return ''.join(strip_paren(p['t']).replace('-', '') for p in parts)

def decomp_ok(word, parts):
    """Lenient decomposition check: the parts must build the word,
    allowing standard spelling changes at the join:
    e-drop (drive+er -> driver), y->i (beauty+ful -> beautiful),
    consonant doubling (sun+y -> sunny), t->ce before -ance/-ence
    (important+ance -> importance, silent+ence -> silence), and
    combinations."""
    import itertools
    w = word.lower()
    texts = [strip_paren(p['t']).replace('-', '').lower() for p in parts]
    # variants for each non-final part: as-is, e-dropped, y->i
    variants = []
    for i, t in enumerate(texts):
        vs = {t}
        if i < len(texts) - 1:
            if t.endswith('e'):
                vs.add(t[:-1])
            if t.endswith('y'):
                vs.add(t[:-1] + 'i')
            if t.endswith('t') and texts[-1] in ('ance', 'ence'):
                vs.add(t[:-1])  # t->ce: base drops 't', suffix surfaces as 'ce'
            if t.endswith('e'):
                vs.add(t[:-1] + 'i')  # e-drop then y->i is not real; keep simple
        elif texts[-1] in ('ance', 'ence') and len(texts) > 1 and texts[-2].endswith('t'):
            vs.add('ce')  # suffix surfaces as 'ce' after a t-final base
        variants.append(sorted(vs))
    for combo in itertools.product(*variants):
        joined = ''.join(combo)
        if joined == w:
            return True
        # consonant doubling at the join: last char of a part doubled
        for j in range(len(combo) - 1):
            a, b = combo[j], combo[j + 1]
            if a and a[-1] == b[0] and a[-1].isalpha():
                if ''.join(combo[:j]) + a + a[-1] + ''.join(combo[j + 1:]) == w:
                    return True
            # doubling of the final consonant of the base before suffix
            if a and a[-1] not in 'aeiou' and b and b[0] not in 'aeiou':
                pass
        # doubling: base ends in single consonant, word has it doubled
        # (sun + y -> sunny: 'sun'+'y' vs 'sunny')
        if len(w) == len(joined) + 1:
            for i in range(len(joined) - 1):
                if joined[:i + 1] + joined[i] + joined[i + 1:] == w:
                    return True
    return False

def load_corpus():
    order = {'A1': 1, 'A2': 2, 'B1': 3, 'B2': 4, 'C1': 5, 'C2': 6}
    levels = {}
    with open(APP / 'tools' / 'cefr-j-wordlist-v1.5.csv', newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            hw = row['headword'].strip().lower()
            lvl = row['CEFR'].strip()
            if hw not in levels or order[lvl] < order[levels[hw]]:
                levels[hw] = lvl
    ranks = {}
    with open(APP / 'tools' / 'ngsl-rank.csv', newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            ranks[row['word'].strip().lower()] = int(row['ngsl_rank'])
    return levels, ranks

def main():
    by_suffix = {}
    for pat in ('gemini-output-grade-pre2-suffix-run1-part*.md',
                'gemini-output-grade-pre2-suffix-run2-part*.md'):
        for obj in load_parts(str(APP / pat)):
            assert obj['suffix'] not in by_suffix, obj['suffix']
            by_suffix[obj['suffix']] = obj
    assert set(by_suffix) == set(ORDER), set(by_suffix) ^ set(ORDER)

    data = json.loads((APP / 'data.json').read_text(encoding='utf-8'))
    existing_words = {w['word'].lower() for p in data['prefixes'] + data.get('suffixes', []) for w in p['words']}
    existing_pictos = {p.stem for p in (APP / 'assets' / 'pictos').glob('*.png')}
    levels, ranks = load_corpus()

    all_new = []  # (suffix, section, word-entry)
    for suffix in ORDER:
        obj = by_suffix[suffix]
        video = obj.get('video', [])
        added = obj['added']
        check(len(video) == 3, f'{suffix}: video == 3 (got {len(video)})')
        vwords = [w['word'] for w in video]
        awords = [w['word'] for w in added]
        check(len(awords) == 20, f'{suffix}: added == 20 (got {len(awords)})')
        check(len(set(awords)) == len(awords), f'{suffix}: no dup in added')
        check(not (set(vwords) & set(awords)), f'{suffix}: no video/added overlap')
        meanings = [w['meaning'] for w in added]
        check(len(set(meanings)) == len(meanings),
              f'{suffix}: no duplicate meanings in added')
        for w in added:
            all_new.append((suffix, 'added', w))
            # structure
            for k in ('word', 'meaning', 'parts', 'how', 'example', 'note'):
                check(k in w, f'{suffix}/{w.get("word")}: has key {k}')
            check(isinstance(w.get('parts'), list) and len(w['parts']) >= 2,
                  f"{suffix}/{w['word']}: parts is a list of >= 2")
            for pt in w.get('parts', []):
                check(set(pt) == {'t', 'g'} and pt['t'] and pt['g'],
                      f"{suffix}/{w['word']}: part {pt} has t+g")
            ex = w.get('example', {})
            check(set(ex) == {'en', 'ja'} and ex.get('en') and ex.get('ja'),
                  f"{suffix}/{w['word']}: example has en+ja")
            if ex.get('en'):
                check(w['word'].lower() in ex['en'].lower(),
                      f"{suffix}/{w['word']}: example contains the word")
            # decomposition
            if not decomp_ok(w['word'], w.get('parts', [])):
                notes.append(f"DECOMP? {suffix}/{w['word']}: parts "
                             f"{[p['t'] for p in w.get('parts', [])]} -> "
                             f"'{concat_parts(w.get('parts', []))}' != '{w['word']}'")
            # existing word / picto
            if w['word'].lower() in existing_words:
                notes.append(f"EXISTS {suffix}/{w['word']}: already in data.json")
            if w['word'] not in existing_pictos:
                pass  # needs a new pictogram (counted below)
        for w in video:
            all_new.append((suffix, 'video', w))
            for k in ('word', 'meaning', 'parts', 'how', 'example', 'note'):
                check(k in w, f'{suffix}/{w.get("word")}: has key {k}')
            check(isinstance(w.get('parts'), list) and len(w.get('parts', [])) >= 2,
                  f"{suffix}/{w['word']} (video): parts is a list of >= 2")
            for pt in w.get('parts', []):
                check(set(pt) == {'t', 'g'} and pt['t'] and pt['g'],
                      f"{suffix}/{w['word']} (video): part {pt} has t+g")
            ex = w.get('example', {})
            if ex.get('en'):
                check(w['word'].lower() in ex['en'].lower(),
                      f"{suffix}/{w['word']}: example contains the word")
            if not decomp_ok(w['word'], w.get('parts', [])):
                notes.append(f"DECOMP? {suffix}/{w['word']} (video): parts "
                             f"{[p['t'] for p in w.get('parts', [])]} -> "
                             f"'{concat_parts(w.get('parts', []))}' != '{w['word']}'")
            if w['word'].lower() in existing_words:
                notes.append(f"EXISTS {suffix}/{w['word']} (video): already in data.json")

    # cross-pack duplicates
    seen = {}
    for suffix, sec, w in all_new:
        key = w['word'].lower()
        if key in seen:
            notes.append(f"X-PACK DUP {w['word']}: {seen[key]} and {suffix}/{sec}")
        seen[key] = f'{suffix}/{sec}'

    # corpus membership + pictogram inventory
    n_cefr = n_ngsl = n_both = n_neither = 0
    need_picto = []
    have_picto = []
    neither_list = []
    for suffix, sec, w in all_new:
        key = w['word'].lower()
        has_c = key in levels
        has_n = key in ranks
        n_cefr += has_c; n_ngsl += has_n
        n_both += has_c and has_n; n_neither += (not has_c and not has_n)
        if not has_c and not has_n:
            neither_list.append(f"{w['word']} ({suffix}/{sec})")
        if w['word'] in existing_pictos:
            have_picto.append(w['word'])
        else:
            need_picto.append(w['word'])
    print(f'new words: {len(all_new)} (video '
          f'{sum(1 for _, s, _ in all_new if s == "video")} + added '
          f'{sum(1 for _, s, _ in all_new if s == "added")})')
    print(f'corpus: CEFR {n_cefr}, NGSL {n_ngsl}, both {n_both}, neither {n_neither}')
    print(f'pictograms: have {len(have_picto)}, need {len(need_picto)}')
    print(f'need-picto words: {" ".join(need_picto)}')
    print()
    print('NOT IN EITHER LIST (dictionary check needed):')
    for x in neither_list:
        print(f'  - {x}')
    print()
    print('NOTES:')
    for n in notes:
        print(f'  - {n}')
    print()
    if failures:
        print(f'RESULT: {len(failures)} FAILURES')
        for f in failures:
            print(f'  - {f}')
        sys.exit(1)
    print('RESULT: ALL STRUCTURAL CHECKS PASSED')

if __name__ == '__main__':
    main()
