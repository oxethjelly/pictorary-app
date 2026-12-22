#!/usr/bin/env python3
"""Extract Gemini's pre2 expansion outputs (run2 + run3) from PyMuPDF dumps.

- Finds JSON objects by their {"prefix": "..."} opening, cleans PDF
  line-wrap newlines inside string values, validates each with json.loads.
- Each object has "video" (3 words) + "added" (target 20+).
- Splits into part files matching Gemini's message splits; appends the
  per-batch / final confirmation table found after the last object.
- Flags duplicates (video vs added) and video/added count shortfalls.
"""
import json
import re
import sys

RUNS = {
    'run2': {
        'src': '/home/hatch/workspace/pictogram-vocab-app/gemini-run2-pymupdf.txt',
        'prefixes': ['inter', 'micro', 'mono', 'multi', 'non', 'post', 'pro'],
        'parts': [
            ('gemini-output-grade-pre2-expansion-run2-part1.md', [0, 1]),
            ('gemini-output-grade-pre2-expansion-run2-part2.md', [2, 3]),
            ('gemini-output-grade-pre2-expansion-run2-part3.md', [4, 5]),
            ('gemini-output-grade-pre2-expansion-run2-part4.md', [6]),
        ],
        'continue_markers': ('続きを作成してください',),
        'final_table_heading': '最終確認表（全7接頭辞）',
    },
    'run3': {
        'src': '/home/hatch/workspace/pictogram-vocab-app/gemini-run3-pymupdf.txt',
        'prefixes': ['semi', 'sub', 'tele', 'trans', 'tri', 'uni'],
        'parts': [
            ('gemini-output-grade-pre2-expansion-run3-part1.md', [0, 1]),
            ('gemini-output-grade-pre2-expansion-run3-part2.md', [2, 3]),
            ('gemini-output-grade-pre2-expansion-run3-part3.md', [4, 5]),
        ],
        'continue_markers': ('続きをお願いします',),
        'final_table_heading': '全6接頭辞 最終確認表',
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


for run, cfg in RUNS.items():
    with open(cfg['src'], encoding='utf-8') as f:
        text = f.read()
    starts = [m.start() for m in re.finditer(r'\{\s*\n?"prefix":', text)]
    assert len(starts) == len(cfg['prefixes']), \
        f"{run}: expected {len(cfg['prefixes'])} objects, found {len(starts)}"
    objects = []
    for idx, start in enumerate(starts):
        end = brace_match(text, start)
        obj = json.loads(clean_in_string_newlines(text[start:end]))
        assert obj['prefix'] == cfg['prefixes'][idx], (obj['prefix'], cfg['prefixes'][idx])
        for section in ('video', 'added'):
            assert section in obj, (obj['prefix'], section)
            for w in obj[section]:
                for k in ('word', 'meaning', 'parts', 'how', 'example', 'note'):
                    assert k in w, (obj['prefix'], w.get('word'), k)
        vwords = [w['word'] for w in obj['video']]
        awords = [w['word'] for w in obj['added']]
        dup_within_added = [w for w in set(awords) if awords.count(w) > 1]
        dup_video_added = sorted(set(vwords) & set(awords))
        print(f"{run} {obj['prefix']}: video {len(vwords)} {vwords} | added {len(awords)}"
              f"{' | DUP-IN-ADDED ' + str(dup_within_added) if dup_within_added else ''}"
              f"{' | DUP-VIDEO-ADDED ' + str(dup_video_added) if dup_video_added else ''}")
        objects.append((obj, end))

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

    total_v = sum(len(objects[i][0]['video']) for i in range(len(objects)))
    total_a = sum(len(objects[i][0]['added']) for i in range(len(objects)))
    print(f'{run} TOTAL: video {total_v}, added {total_a}, all {total_v + total_a}\n')
