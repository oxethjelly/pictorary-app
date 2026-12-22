#!/usr/bin/env python3
"""Extract Gemini's pre2 run1 output (added-only) from the PyMuPDF dump.

Run1 objects have "added" only (no "video" key) — the 7 prefixes already
have videos, so their video 3 words are fixed elsewhere.
Message split: part1 co+de, part2 en+ex, part3 extra+mis, part4 with + final.
"""
import json
import re
import sys

SRC = '/home/hatch/workspace/pictogram-vocab-app/gemini-run1-pymupdf.txt'
OUTDIR = '/home/hatch/workspace/pictogram-vocab-app'
PREFIXES = ['co', 'de', 'en', 'ex', 'extra', 'mis', 'with']
PARTS = [
    ('gemini-output-grade-pre2-expansion-run1-part1.md', [0, 1]),
    ('gemini-output-grade-pre2-expansion-run1-part2.md', [2, 3]),
    ('gemini-output-grade-pre2-expansion-run1-part3.md', [4, 5]),
    ('gemini-output-grade-pre2-expansion-run1-part4.md', [6]),
]
CONTINUE_MARKERS = ('続きをお願いします', '続きを作成してください')
FINAL_TABLE_HEADING = '最終確認表（全7接頭辞）'

with open(SRC, encoding='utf-8') as f:
    text = f.read()

starts = [m.start() for m in re.finditer(r'\{\s*\n?"prefix":', text)]
assert len(starts) == 7, f'expected 7 objects, found {len(starts)}'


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


objects = []
for idx, start in enumerate(starts):
    end = brace_match(text, start)
    obj = json.loads(clean_in_string_newlines(text[start:end]))
    assert obj['prefix'] == PREFIXES[idx], (obj['prefix'], PREFIXES[idx])
    assert 'added' in obj, obj['prefix']
    for w in obj['added']:
        for k in ('word', 'meaning', 'parts', 'how', 'example', 'note'):
            assert k in w, (obj['prefix'], w.get('word'), k)
    awords = [w['word'] for w in obj['added']]
    dup = [w for w in set(awords) if awords.count(w) > 1]
    print(f"{obj['prefix']}: added {len(awords)}"
          f"{' | DUP-IN-ADDED ' + str(dup) if dup else ''}")
    objects.append((obj, end))

for fname, idxs in PARTS:
    chunks = [json.dumps(objects[i][0], ensure_ascii=False, indent=2) for i in idxs]
    last_end = objects[idxs[-1]][1]
    if idxs == PARTS[-1][1]:
        j = text.find(FINAL_TABLE_HEADING, last_end)
        seg = text[j:] if j != -1 else ''
        tbl = clean_table_segment(seg)
    else:
        next_start = starts[idxs[-1] + 1]
        seg = text[last_end:next_start]
        cut = len(seg)
        for m in CONTINUE_MARKERS:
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

total = sum(len(objects[i][0]['added']) for i in range(7))
print('TOTAL added words:', total)
