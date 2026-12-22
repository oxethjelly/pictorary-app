#!/usr/bin/env python3
"""Extract Gemini's v2 expansion output from the PyMuPDF text dump.

- Finds the 7 JSON objects (one per prefix), cleans PDF line-wrap newlines
  that fall inside string values, and validates each with json.loads.
- Splits into 4 part files (part1: inter+down, part2: a+under,
  part3: pro+cent, part4: up + final table), each containing the clean JSON
  (re-serialized, same values) followed by that part's confirmation table
  as extracted.
- The brief text and the 'continue' prompts are the parent's own messages,
  so they are NOT included in the output files.
"""
import json
import re
import sys

SRC = '/home/hatch/workspace/pictogram-vocab-app/gemini-v2-pymupdf.txt'
OUTDIR = '/home/hatch/workspace/pictogram-vocab-app'

with open(SRC, encoding='utf-8') as f:
    text = f.read()

# --- locate the 7 objects by their {"prefix": "..."} opening ---
starts = [m.start() for m in re.finditer(r'\{\s*\n?"prefix":', text)]
assert len(starts) == 7, f'expected 7 objects, found {len(starts)}'
prefixes = ['inter', 'down', 'a', 'under', 'pro', 'cent', 'up']


def brace_match(s, start):
    """Return end index (exclusive) of the JSON object starting at start."""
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
    """Drop newlines that occur inside a JSON string value (PDF wrap)."""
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
                continue  # join wrapped line inside a string
            else:
                out.append(c)
        else:
            if c == '"':
                in_str = True
            out.append(c)
    return ''.join(out)


objects = []
for idx, start in enumerate(starts):
    end = brace_match(text, start)
    raw = text[start:end]
    cleaned = clean_in_string_newlines(raw)
    obj = json.loads(cleaned)
    assert obj['prefix'] == prefixes[idx], (obj['prefix'], prefixes[idx])
    for w in obj['added']:
        for k in ('word', 'meaning', 'parts', 'how', 'example', 'note'):
            assert k in w, (obj['prefix'], w.get('word'), k)
    objects.append((obj, end))
    print(f"{obj['prefix']}: {len(obj['added'])} words OK")

# --- confirmation tables ---
# part tables sit between the last object of a part and the next '続きをお願いします'
def table_after(obj_end, stop_markers=('続きをお願いします',)):
    seg = text[obj_end:]
    cut = len(seg)
    for m in stop_markers:
        j = seg.find(m)
        if j != -1:
            cut = min(cut, j)
    seg = seg[:cut]
    # drop leading blank lines / the '確認表' heading is kept
    lines = [ln.rstrip() for ln in seg.splitlines()]
    # collapse 3+ blank lines to 2, strip leading/trailing blanks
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


parts = [
    ('gemini-output-grade3-expansion-v2-part1.md', [0, 1]),
    ('gemini-output-grade3-expansion-v2-part2.md', [2, 3]),
    ('gemini-output-grade3-expansion-v2-part3.md', [4, 5]),
    ('gemini-output-grade3-expansion-v2-part4.md', [6]),
]

for fname, idxs in parts:
    chunks = []
    for i in idxs:
        obj, _ = objects[i]
        chunks.append(json.dumps(obj, ensure_ascii=False, indent=2))
    # confirmation table: after the last object of this part
    last_end = objects[idxs[-1]][1]
    if fname.endswith('part4.md'):
        # final table: from '最終確認表' to EOF
        j = text.find('最終確認表', last_end)
        seg = text[j:] if j != -1 else ''
        tbl_lines = [ln.rstrip() for ln in seg.splitlines()]
        tbl = '\n'.join(tbl_lines).strip()
    else:
        tbl = table_after(last_end)
    body = '\n\n'.join(chunks)
    if tbl:
        body += '\n\n' + tbl + '\n'
    with open(f'{OUTDIR}/{fname}', 'w', encoding='utf-8') as f:
        f.write(body)
    print(f'wrote {fname} ({len(body)} chars)')

total = sum(len(objects[i][0]['added']) for i in range(7))
print('TOTAL added words:', total)
