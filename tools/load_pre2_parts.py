#!/usr/bin/env python3
"""Load the extracted Gemini pre2 part files into Python objects."""
import glob, json, re

def _brace_end(s, start):
    depth = 0; in_str = False; esc = False; i = start
    while i < len(s):
        c = s[i]
        if in_str:
            if esc: esc = False
            elif c == '\\': esc = True
            elif c == '"': in_str = False
        else:
            if c == '"': in_str = True
            elif c == '{': depth += 1
            elif c == '}':
                depth -= 1
                if depth == 0: return i + 1
        i += 1
    raise ValueError('unbalanced braces')

def load_parts(pattern):
    objs = []
    for f in sorted(glob.glob(pattern)):
        txt = open(f, encoding='utf-8').read()
        i = 0
        while True:
            j = txt.find('{', i)
            if j == -1: break
            # must be followed (after ws) by "prefix"
            k = j + 1
            while k < len(txt) and txt[k] in ' \t\n': k += 1
            if txt[k:k+8] != '"prefix"':
                i = j + 1; continue
            end = _brace_end(txt, j)
            objs.append(json.loads(txt[j:end]))
            i = end
    return objs

if __name__ == '__main__':
    for run, pat in [('run1', 'gemini-output-grade-pre2-expansion-run1-part*.md'),
                     ('run2', 'gemini-output-grade-pre2-expansion-run2-part*.md'),
                     ('run3', 'gemini-output-grade-pre2-expansion-run3-part*.md')]:
        objs = load_parts(pat)
        print(f'=== {run}: {len(objs)} prefixes')
        for o in objs:
            v = o.get('video') or []
            a = o.get('added', [])
            print(f"  {o['prefix']}: video {len(v)} {[w['word'] for w in v]} | added {len(a)}")
            vw = [w['word'] for w in v]; aw = [w['word'] for w in a]
            d1 = [w for w in set(aw) if aw.count(w) > 1]
            d2 = sorted(set(vw) & set(aw))
            if d1: print(f"    DUP-IN-ADDED: {d1}")
            if d2: print(f"    DUP-VIDEO-ADDED: {d2}")
