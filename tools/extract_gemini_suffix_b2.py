#!/usr/bin/env python3
"""Extract Gemini's grade-3 suffix outputs (Batch 1: run1A + run1B)
from PyMuPDF dumps.

- Finds JSON objects by their {"suffix": "..."} opening, cleans PDF
  line-wrap newlines inside string values, validates each with json.loads.
- Run 1A objects have "added" only (video words fixed from the v3 scripts).
- Run 1B objects have "video" (3 words) + "added" (target 20+).
- Splits into part files (2 suffixes per part, last part 1 suffix);
  appends the per-run / final confirmation table found after the last object.
- Flags duplicates (video vs added) and video/added count shortfalls.
"""
import json
import re

RUNS = {
    'run2a': {
        'src': '/home/hatch/workspace/pictogram-vocab-app/gemini-grade-pre2-suffix-run1-pymupdf-sort.txt',
        'suffixes': ['ive', 'ity', 'al', 'ic', 'ate', 'ify'],
        'parts': [
            ('gemini-output-grade-pre2-suffix-run1-part1.md', [0, 1]),
            ('gemini-output-grade-pre2-suffix-run1-part2.md', [2, 3]),
            ('gemini-output-grade-pre2-suffix-run1-part3.md', [4, 5]),
        ],
        'continue_markers': ('続きを作成してください', '続きをお願いします'),
        'final_table_heading': '確認表',
        'has_video': True,
    },
    'run2b': {
        'src': '/home/hatch/workspace/pictogram-vocab-app/gemini-grade-pre2-suffix-run2-pymupdf-sort.txt',
        'suffixes': ['ize', 'ance', 'ant', 'ery', 'hood', 'ship'],
        'parts': [
            ('gemini-output-grade-pre2-suffix-run2-part1.md', [0, 1]),
            ('gemini-output-grade-pre2-suffix-run2-part2.md', [2, 3]),
            ('gemini-output-grade-pre2-suffix-run2-part3.md', [4, 5]),
        ],
        'continue_markers': ('続きを作成してください', '続きをお願いします'),
        'final_table_heading': '確認表',
        'has_video': True,
    },
}
OUTDIR = '/home/hatch/workspace/pictogram-vocab-app'


def brace_match(s, start):
    depth = 0
    in_str = False
    esc = False
    i = start
    while i < len(s):
        c = s[i]
        if in_str:
            if esc:
                esc = False
            elif c == '\\':
                esc = True
            elif c == '"':
                in_str = False
        else:
            if c == '"':
                in_str = True
            elif c == '{':
                depth += 1
            elif c == '}':
                depth -= 1
                if depth == 0:
                    return i + 1
        i += 1
    raise ValueError('unbalanced braces')


def clean_in_string_newlines(s):
    out = []
    in_str = False
    esc = False
    for c in s:
        if in_str:
            if esc:
                esc = False
                out.append(c)
            elif c == '\\':
                esc = True
                out.append(c)
            elif c == '"':
                in_str = False
                out.append(c)
            elif c == '\n':
                continue
            else:
                out.append(c)
        else:
            if c == '"':
                in_str = True
            out.append(c)
    return ''.join(out)


def clean_table_segment(seg):
    lines = [ln.rstrip() for ln in seg.splitlines()]
    out = []
    blanks = 0
    for ln in lines:
        if ln.strip() == '':
            blanks += 1
            if blanks <= 1 and out:
                out.append('')
        else:
            blanks = 0
            out.append(ln)
    while out and out[0] == '':
        out.pop(0)
    while out and out[-1] == '':
        out.pop()
    return '\n'.join(out)


def try_parse_object(text, start):
    """Try to parse a JSON object starting at `start`. Returns the
    (obj, end) pair, or None if the text is a truncated/partial copy
    (the PDF dump repeats each object: a partial copy cut at
    'expand_more', then the full copy)."""
    try:
        end = brace_match(text, start)
    except ValueError:
        return None
    try:
        obj = json.loads(clean_in_string_newlines(text[start:end]))
    except (json.JSONDecodeError, ValueError):
        return None
    if not isinstance(obj, dict) or 'suffix' not in obj:
        return None
    return obj, end


for run, cfg in RUNS.items():
    with open(cfg['src'], encoding='utf-8') as f:
        text = f.read()
    starts = [m.start() for m in re.finditer(r'\{\s*\n?"suffix":', text)]
    objects = []
    obj_starts = []
    seen_suffix = set()
    for start in starts:
        parsed = try_parse_object(text, start)
        if parsed is None:
            continue
        obj, end = parsed
        if obj['suffix'] in seen_suffix:
            # A second successful parse of the same suffix: it must be
            # identical to the first (a clean duplicate), else flag it.
            prev = next(o for o, _ in objects if o['suffix'] == obj['suffix'])
            assert prev == obj, f"{run}: conflicting parses for {obj['suffix']}"
            continue
        seen_suffix.add(obj['suffix'])
        objects.append((obj, end))
        obj_starts.append(start)
    assert [o['suffix'] for o, _ in objects] == cfg['suffixes'], \
        f"{run}: expected {cfg['suffixes']}, got {[o['suffix'] for o, _ in objects]}"
    for idx, (obj, end) in enumerate(objects):
        assert obj['suffix'] == cfg['suffixes'][idx], (obj['suffix'], cfg['suffixes'][idx])
        if cfg['has_video']:
            assert 'video' in obj and 'added' in obj, obj['suffix']
        else:
            assert 'added' in obj, obj['suffix']
            assert 'video' not in obj, obj['suffix']
        for section in (('video', 'added') if cfg['has_video'] else ('added',)):
            for w in obj[section]:
                for k in ('word', 'meaning', 'parts', 'how', 'example', 'note'):
                    assert k in w, (obj['suffix'], w.get('word'), k)
        vwords = [w['word'] for w in obj.get('video', [])]
        awords = [w['word'] for w in obj['added']]
        dup_within_added = [w for w in set(awords) if awords.count(w) > 1]
        dup_video_added = sorted(set(vwords) & set(awords))
        print(f"{run} {obj['suffix']}: video {len(vwords)} {vwords} | added {len(awords)}"
              f"{' | DUP-IN-ADDED ' + str(dup_within_added) if dup_within_added else ''}"
              f"{' | DUP-VIDEO-ADDED ' + str(dup_video_added) if dup_video_added else ''}")
    starts = obj_starts  # successful objects' start positions (part splitting)

    for fname, idxs in cfg['parts']:
        chunks = []
        for i in idxs:
            chunks.append(json.dumps(objects[i][0], ensure_ascii=False, indent=2))
        last_end = objects[idxs[-1]][1]
        if idxs == cfg['parts'][-1][1]:
            j = text.find(cfg['final_table_heading'], last_end)
            seg = text[j:] if j != -1 else ''
            tbl = clean_table_segment(seg)
        else:
            next_start = starts[idxs[-1] + 1]
            seg = text[last_end:next_start]
            cut = len(seg)
            for m in cfg['continue_markers']:
                k = seg.find(m)
                if k != -1:
                    cut = min(cut, k)
            tbl = clean_table_segment(seg[:cut])
        body = '\n\n'.join(chunks)
        if tbl:
            body += '\n\n' + tbl + '\n'
        with open(f'{OUTDIR}/{fname}', 'w', encoding='utf-8') as f:
            f.write(body)
        print(f'wrote {fname} ({len(body)} chars)')

    total_v = sum(len(objects[i][0].get('video', [])) for i in range(len(objects)))
    total_a = sum(len(objects[i][0]['added']) for i in range(len(objects)))
    print(f'{run} TOTAL: video {total_v}, added {total_a}, all {total_v + total_a}\n')
