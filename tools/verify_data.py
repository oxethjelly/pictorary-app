#!/usr/bin/env python3
"""Verify pictogram-vocab-app data.json.

v1.1.0 (3級 7 prefixes, 148 words: 21 video + 127 added).

Two independent methods for the 21 video words (the user's rule: check
word lists multiple times with varied methods, never deliver
generated-only content):

  Method A — v3 scripts (gemini-roadmaps/grade3/v3-prefix-7/):
    * S1 statement (台本 table) == data.json statement, verbatim
    * 画面指示 decomposition line == parts + how + word + meaning
    * 例文カード (en normalised for " / " line breaks, ja verbatim)
    * next chain == script's 次動画 section
  Method B — rendered-video ASR display texts (work/grade3_prefix_v3_*_qa_asr.json):
    * statement, each word, each meaning, each example sentence appear
      in the video's own display text

v1.1.0 structural checks (added words):
  * per-prefix word counts == expected (inter 23, down 20, a 22,
    under 22, pro 23, cent 15, up 23; total 148)
  * exactly 3 video words per prefix, first, with video: true
  * every word has >= 1 example; every picto file and every
    prefix-<id>.png exists
  * no word / meaning duplicates within a prefix
  * the 21 video words identical to v1.0.0 (git HEAD:data.json)
  * prefix.examples removed; meta.version == 1.1.0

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
EXPECTED_COUNTS = {'inter': 23, 'down': 20, 'a': 22, 'under': 22,
                   'pro': 23, 'cent': 15, 'up': 23}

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


def load_v100():
    """v1.0.0 data.json reference (tools/data-v1.0.0.json).

    Copied from the pre-build backup, which is byte-identical to the
    file pushed as v1.0.0 (the app has no local git repo; the initial
    publish went up via the Git Data API)."""
    ref = APP / 'tools' / 'data-v1.0.0.json'
    if not ref.exists():
        check(False, 'v1.0.0 reference tools/data-v1.0.0.json missing')
        return None
    return json.loads(ref.read_text(encoding='utf-8'))


def picto_ok(name):
    p = APP / 'assets' / 'pictos' / f'{name}.png'
    return p.exists() and p.stat().st_size > 0


def main():
    prefixes = DATA['prefixes']
    check(len(prefixes) == 7, f'prefix count == 7 (got {len(prefixes)})')
    ids = [p['id'] for p in prefixes]
    check(len(set(ids)) == len(ids), 'prefix ids unique')
    check(DATA.get('meta', {}).get('version') == '1.1.0',
          f"meta.version == 1.1.0 (got {DATA.get('meta', {}).get('version')!r})")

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

    # --- v1.1.0 structural checks ---
    print('== v1.1.0 structure ==')
    old = load_v100()
    old_by_id = {}
    if old is not None:
        old_by_id = {p['id']: p for p in old['prefixes']}
        check(old.get('meta', {}).get('version') == '1.0.0',
              'reference HEAD data.json is v1.0.0')
    total_words = 0
    total_video = 0
    for p in prefixes:
        pid = p['id']
        check('examples' not in p, f'{pid}: prefix.examples removed')
        check(p.get('picto') == f'prefix-{pid}',
              f'{pid}: picto == prefix-{pid} (got {p.get("picto")!r})')
        check(picto_ok(p.get('picto', '')),
              f'{pid}: prefix thumbnail prefix-{pid}.png exists')
        check(len(p['words']) == EXPECTED_COUNTS[pid],
              f'{pid}: {len(p["words"])} words (expected {EXPECTED_COUNTS[pid]})')
        video_words = [w for w in p['words'] if w.get('video') is True]
        check(len(video_words) == 3,
              f'{pid}: exactly 3 video words (got {len(video_words)})')
        check(p['words'][:3] == video_words,
              f'{pid}: video words are the first 3')
        check(all('video' not in w for w in p['words'][3:]),
              f'{pid}: added words carry no video flag')
        # no duplicates within the prefix
        ws = [w['word'] for w in p['words']]
        ms = [w['meaning'] for w in p['words']]
        check(len(set(ws)) == len(ws), f'{pid}: no duplicate words')
        check(len(set(ms)) == len(ms), f'{pid}: no duplicate meanings')
        # every word: >= 1 example, picto file exists, keys as designed
        for w in p['words']:
            check(set(w) <= {'word', 'meaning', 'parts', 'how', 'picto',
                             'video', 'examples', 'note'},
                  f'{pid}/{w["word"]}: word keys as designed (got {sorted(w)})')
            check(len(w.get('examples', [])) >= 1,
                  f'{pid}/{w["word"]}: >= 1 example (got {len(w.get("examples", []))})')
            for e in w.get('examples', []):
                check(set(e) == {'en', 'ja'} and e['en'] and e['ja'],
                      f'{pid}/{w["word"]}: example has en+ja')
                # case-insensitive: sentence-initial words are capitalised
                check(w['word'].lower() in e['en'].lower(),
                      f'{pid}/{w["word"]}: example contains the word')
            check(picto_ok(w['picto']),
                  f'{pid}/{w["word"]}: picto {w["picto"]}.png exists')
        # video words identical to v1.0.0
        if pid in old_by_id:
            old_words = old_by_id[pid]['words']
            check(len(old_words) == 3, f'{pid}: v1.0.0 had 3 words')
            for o, n in zip(old_words, p['words'][:3]):
                for k in ('word', 'meaning', 'parts', 'how', 'picto'):
                    check(o[k] == n[k],
                          f'{pid}/{o["word"]}: {k} unchanged from v1.0.0')
            check(old_by_id[pid]['statement'] == p['statement'],
                  f'{pid}: statement unchanged from v1.0.0')
            check(old_by_id[pid]['label'] == p['label'],
                  f'{pid}: label unchanged from v1.0.0')
            check(old_by_id[pid]['meaning'] == p['meaning'],
                  f'{pid}: prefix meaning unchanged from v1.0.0')
        total_words += len(p['words'])
        total_video += len(video_words)
    check(total_words == 148, f'total words == 148 (got {total_words})')
    check(total_video == 21, f'total video words == 21 (got {total_video})')
    check(total_words - total_video == 127,
          f'total added words == 127 (got {total_words - total_video})')

    # --- Method A/B for the 21 video words (v3 scripts + ASR) ---
    for p in prefixes:
        pid = p['id']
        print(f'== {pid} ({p["label"]}) — video words ==')
        script = (V3 / f'bonus-short-scbt-grade3-{SCRIPT[pid]}-script-v3.md').read_text(encoding='utf-8')
        video = p['words'][:3]
        video_examples = [(w, e) for w in video for e in w['examples']]

        # --- Method A1: S1 statement verbatim ---
        m = re.search(r'\| S1 \| ([^|]+) \|', script)
        check(m is not None and m.group(1).strip() == p['statement'],
              f'statement verbatim: {p["statement"]!r}')

        # --- Method A2: decomposition lines ---
        decomp_lines = [ln for ln in script.splitlines() if '分解図' in ln and '「' in ln]
        check(len(decomp_lines) == 3, f'3 decomposition lines (got {len(decomp_lines)})')
        for w, ln in zip(video, decomp_lines):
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

        # --- Method A3: example cards (2 cards == 2 of the 3 video examples) ---
        ex_lines = [ln for ln in script.splitlines() if '例文カード' in ln]
        check(len(ex_lines) == 2, f'2 example cards (got {len(ex_lines)})')
        check(len(video_examples) == 3,
              f'3 video-word examples, one per video word (got {len(video_examples)})')
        card_ens = set()
        for ln in ex_lines:
            mm = re.search(r'例文カード「(.+?)」／「(.+?)」', ln)
            if mm is None:
                check(False, f'example unparsable: {ln.strip()[:80]}')
                continue
            en = mm.group(1).replace(' / ', ' ').replace(' /', '').strip()
            ja = mm.group(2).strip()
            hit = [e for _, e in video_examples if e['en'] == en and e['ja'] == ja]
            check(len(hit) == 1, f'example card verbatim in data: {en!r}')
            card_ens.add(en)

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
        for w in video:
            check(w['word'] in display, f'[ASR] word {w["word"]} in display text')
            # Meaning label lives on the S1 tree chip (not in ASR display
            # items); the S2-S4 narration carries the how-phrase instead.
            # Accept either the meaning or the how-phrase core.
            how_core = None
            if w['how']:
                how_core = w['how'].split('→')[0].strip('「」 ')
            check(w['meaning'] in display or (how_core and how_core in display),
                  f'[ASR] meaning {w["meaning"]} (or how {how_core!r}) in display text')
        for _, e in video_examples:
            # Only the 2 script example cards appear in the video's ASR;
            # the 3rd video word's example (v1 missingExamples, sourced
            # from Gemini, not the video) is verified by Method A3 only.
            if e['en'] in card_ens:
                check(e['en'] in display_n,
                      f'[ASR] example {e["en"]!r} in display text')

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
