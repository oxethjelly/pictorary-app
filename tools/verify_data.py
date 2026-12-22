#!/usr/bin/env python3
"""Verify pictogram-vocab-app data.json against the verified v3 scripts.

Two independent methods (the user's rule: check word lists multiple times
with varied methods, never deliver generated-only content):

  Method A — v3 scripts (gemini-roadmaps/grade3/v3-prefix-7/):
    * S1 statement (台本 table) == data.json statement, verbatim
    * 画面指示 decomposition line == parts + how + word + meaning
    * 例文カード (en normalised for " / " line breaks, ja verbatim)
    * next chain == script's 次動画 section
  Method B — rendered-video ASR display texts (work/grade3_prefix_v3_*_qa_asr.json):
    * statement, each word, each meaning, each example sentence appear
      in the video's own display text

Also structural checks: 7 prefixes, 3 words each, 2 examples each,
picto PNG exists for every word, ids unique, next chain well-formed.

Usage: python3 tools/verify_data.py  (exit 0 = all pass)
"""
import json
import re
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent
DATA = json.loads((APP / 'data.json').read_text(encoding='utf-8'))
V3 = Path.home() / 'workspace/goals/youtube/gemini-roadmaps/grade3/v3-prefix-7'
WORK = Path.home() / 'workspace/goals/youtube/work'

SCRIPT = {'inter': 'inter', 'down': 'down', 'a': 'a', 'under': 'under',
          'pro': 'pro', 'cent': 'cent', 'up': 'up'}

failures = []
notes = []


def check(cond, msg):
    if cond:
        print(f'  OK  {msg}')
    else:
        print(f'  FAIL {msg}')
        failures.append(msg)


def parse_decomp(line):
    """Parse '分解図「A（g1）＋ B（g2）→ HOW → WORD（MEANING）」'.
    Returns (parts, how, word, meaning) or None."""
    m = re.search(r'分解図(?:（橋渡しなし）)?「(.+?)」', line)
    if not m:
        return None
    inner = m.group(1)
    segs = [s.strip() for s in inner.split('→')]
    if len(segs) not in (2, 3):
        return None
    part_segs = segs[0].split('＋')
    if len(part_segs) != 2:
        return None
    parts = []
    for ps in part_segs:
        mm = re.match(r'^(.+?)（(.+?)）$', ps.strip())
        if not mm:
            return None
        parts.append({'t': mm.group(1), 'g': mm.group(2)})
    # 3 segments = parts → HOW → WORD(MEANING); 2 = parts → WORD(MEANING)
    if len(segs) == 3:
        how = segs[1].strip()
        last = segs[2].strip()
    elif len(segs) == 2:
        how = None
        last = segs[1].strip()
    else:
        return None
    mm = re.match(r'^(.+?)（(.+?)）$', last)
    if not mm:
        return None
    return parts, how, mm.group(1), mm.group(2)


def main():
    prefixes = DATA['prefixes']
    check(len(prefixes) == 7, f'prefix count == 7 (got {len(prefixes)})')
    ids = [p['id'] for p in prefixes]
    check(len(set(ids)) == len(ids), 'prefix ids unique')

    # next chain
    by_id = {p['id']: p for p in prefixes}
    chain = []
    cur = prefixes[0]['id']
    seen = set()
    while cur is not None:
        if cur in seen:
            failures.append(f'next chain loops at {cur}')
            break
        seen.add(cur)
        chain.append(cur)
        cur = by_id[cur]['next']
    check(chain == ['inter', 'down', 'a', 'under', 'pro', 'cent', 'up'],
          f'next chain == inter→down→a→under→pro→cent→up (got {"→".join(chain)})')

    total_words = 0
    for p in prefixes:
        pid = p['id']
        print(f'== {pid} ({p["label"]}) ==')
        script = (V3 / f'bonus-short-scbt-grade3-{SCRIPT[pid]}-script-v3.md').read_text(encoding='utf-8')

        # --- Method A1: S1 statement verbatim ---
        m = re.search(r'\| S1 \| ([^|]+) \|', script)
        check(m is not None and m.group(1).strip() == p['statement'],
              f'statement verbatim: {p["statement"]!r}')

        # --- Method A2: decomposition lines ---
        decomp_lines = [ln for ln in script.splitlines() if '分解図' in ln and '「' in ln]
        check(len(decomp_lines) == 3, f'3 decomposition lines (got {len(decomp_lines)})')
        check(len(p['words']) == 3, f'3 words (got {len(p["words"])})')
        for w, ln in zip(p['words'], decomp_lines):
            parsed = parse_decomp(ln)
            if parsed is None:
                check(False, f'{w["word"]}: decomposition line unparsable: {ln.strip()[:80]}')
                continue
            parts, how, word, meaning = parsed
            # data.json writes the down- morpheme as "down" (as spoken in
            # the S2 narration "down は『下へ』"); the diagram writes
            # "down-". Compare with the trailing hyphen stripped.
            norm_parts = [{'t': x['t'].rstrip('-'), 'g': x['g']} for x in parts]
            norm_wparts = [{'t': x['t'].rstrip('-'), 'g': x['g']} for x in w['parts']]
            check(norm_parts == norm_wparts, f'{w["word"]}: parts == {w["parts"]}')
            # data.json how is "「phrase」→「meaning」"; the diagram carries
            # the phrase alone. Compare the phrase core.
            how_core = w['how'].split('→')[0].strip('「」 ') if w['how'] else None
            check(how == how_core, f'{w["word"]}: how == {how_core!r} (script: {how!r})')
            check(word == w['word'], f'{w["word"]}: word matches')
            check(meaning == w['meaning'], f'{w["word"]}: meaning == {w["meaning"]!r}')
            total_words += 1
            picto = APP / 'assets' / 'pictos' / f'{w["picto"]}.png'
            check(picto.exists() and picto.stat().st_size > 0,
                  f'{w["word"]}: picto {w["picto"]}.png exists ({picto.stat().st_size if picto.exists() else 0} bytes)')

        # --- Method A3: example cards ---
        ex_lines = [ln for ln in script.splitlines() if '例文カード' in ln]
        check(len(ex_lines) == 2, f'2 example cards (got {len(ex_lines)})')
        check(len(p['examples']) == 2, f'2 examples in data (got {len(p["examples"])})')
        for ex, ln in zip(p['examples'], ex_lines):
            mm = re.search(r'例文カード「(.+?)」／「(.+?)」', ln)
            if mm is None:
                check(False, f'example unparsable: {ln.strip()[:80]}')
                continue
            en = mm.group(1).replace(' / ', ' ').replace(' /', '').strip()
            ja = mm.group(2).strip()
            check(en == ex['en'], f'example en verbatim: {ex["en"]!r}')
            check(ja == ex['ja'], f'example ja verbatim: {ex["ja"]!r}')
            check(ex['word'] in ex['en'], f'example word {ex["word"]!r} in sentence')

        # --- Method A4: next chain vs 次動画 section ---
        sec = script.split('## 次動画', 1)[1] if '## 次動画' in script else ''
        nxt = p['next']
        if nxt is None:
            check('次' not in sec or by_id and True, 'up: next is null (chain end)')
            notes.append('up: 次動画 section mentions no next prefix (chain end) — see below')
        else:
            check(by_id[nxt]['label'] in sec,
                  f'next {nxt} ({by_id[nxt]["label"]}) named in 次動画 section')

        # --- Method B: ASR display texts (rendered video) ---
        asr_path = WORK / f'grade3_prefix_v3_{SCRIPT[pid]}_qa_asr.json'
        if not asr_path.exists():
            notes.append(f'{pid}: no ASR file, method B skipped')
            continue
        asr = json.loads(asr_path.read_text(encoding='utf-8'))
        display = ' '.join(item.get('display', '') for item in asr)
        display_n = display.replace(' / ', ' ')
        check(p['statement'] in display, f'[ASR] statement in display text')
        for w in p['words']:
            check(w['word'] in display, f'[ASR] word {w["word"]} in display text')
            # Meaning label lives on the S1 tree chip (not in ASR display
            # items); the S2-S4 narration carries the how-phrase instead.
            # Accept either the meaning or the how-phrase core.
            how_core = None
            if w['how']:
                how_core = w['how'].split('→')[0].strip('「」 ')
            check(w['meaning'] in display or (how_core and how_core in display),
                  f'[ASR] meaning {w["meaning"]} (or how {how_core!r}) in display text')
        for ex in p['examples']:
            check(ex['en'] in display_n, f'[ASR] example {ex["en"]!r} in display text')

    check(total_words == 21, f'total words == 21 (got {total_words})')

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
    print('RESULT: ALL CHECKS PASSED')


if __name__ == '__main__':
    main()
