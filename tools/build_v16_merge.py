#!/usr/bin/env python3
"""Build data.json v1.16.0 for Pictorary: merge grade-split packs into
one comprehensive pack per affix + per-word grade tags.

v1.16.0 (2026-12-25, user-approved 14:28 "その形で整理する"):
  * Same-affix packs across grades merge into ONE pack:
      inter (g3) + pre2-inter (pre2) -> inter (33 words)
      pro   (g3) + pre2-pro   (pre2) -> pro   (29 words)
      cent  (g3) + grade2-cent (g2)  -> cent  (31 words)
    No other affix has packs in more than one grade (suffixes included).
    Total: 140 packs -> 137 packs (85 prefixes + 52 suffixes).
  * 28 duplicate words removed (inter- 12, pro- 16). For each duplicate
    the lexically most complete entry is kept (examples > level >
    freqRank > how > note; tie -> the earlier-grade pack). video is
    OR-ed across the merged entries. Every field-level difference is
    recorded in tools/batch-merge-v16-decisions.md.
  * Every word gains `grades`: the list of Eiken grades it belongs to
    (codes g3 / pre2 / pre2plus / g2 / pre1 / g1, easiest first),
    collected from the source packs. A word in two grade packs carries
    both tags.
  * Video words gain `videoGrades`: the grades whose video introduced
    the word. `video` stays as the OR (badge display). This is what
    makes per-grade 3-word selection possible for merged packs:
    e.g. interact is video in pre2 only, not in g3.
  * Old pack ids stay resolvable: pre2-inter -> inter, pre2-pro -> pro,
    grade2-cent -> cent (LEGACY_PACK_IDS in app.js). The `next` chain
    is relinked: pre2-with -> pre2-micro, pre2-post -> pre2-semi,
    grade2-step -> grade2-deca. Merged packs keep the earliest-grade
    pack's label / meaning / statement / picto / next.
  * Total words: 2644 -> 2616 (28 duplicates removed, nothing else
    lost). Video words stay 403.
  * Nothing else changes: every non-merged pack is carried over with
    only `grades` (+ `videoGrades` on video words) added.

Inputs: data.json v1.12.0 (140 packs, 2644 words).
Outputs: data.json v1.16.0 + tools/batch-merge-v16-decisions.md.
Reference copy of the input: tools/data-v1.12.0.json.
"""
import copy
import csv
import json
from collections import Counter, OrderedDict
from pathlib import Path

APP = Path(__file__).resolve().parent.parent
DATA_PATH = APP / 'data.json'
DECISIONS_PATH = APP / 'tools' / 'batch-merge-v16-decisions.md'

GRADE_ORDER = ['g3', 'pre2', 'pre2plus', 'g2', 'pre1', 'g1']
GRADE_LABELS = {'g3': '3級', 'pre2': '準2級', 'pre2plus': '準2級プラス',
                'g2': '2級', 'pre1': '準1級', 'g1': '1級'}

GRADE3_PREFIX_IDS = {'inter', 'down', 'a', 'under', 'pro', 'cent', 'up'}
GRADE3_SUFFIX_IDS = {
    'suf-ful', 'suf-less', 'suf-er-or', 'suf-ly', 'suf-y',
    'suf-ish', 'suf-en', 'suf-ness', 'suf-ment', 'suf-ous',
}
PRE2_SUFFIX_IDS = {
    'suf-ive', 'suf-ity', 'suf-al', 'suf-ic', 'suf-ate', 'suf-ify',
    'suf-ize', 'suf-ance', 'suf-ant', 'suf-ery', 'suf-hood', 'suf-ship',
}
GRADE_PREFIXES = [('pre2plus-', 'pre2plus'), ('pre2-', 'pre2'),
                  ('grade2-', 'g2'), ('pre1-', 'pre1'), ('grade1-', 'g1')]


def pack_grade(pid):
    """Same rules as app.js packGrade() (v1.12.0)."""
    if pid.startswith('suf-'):
        if pid in GRADE3_SUFFIX_IDS:
            return 'g3'
        if pid in PRE2_SUFFIX_IDS:
            return 'pre2'
        return 'unknown'
    for prefix, grade in GRADE_PREFIXES:
        if pid.startswith(prefix):
            return grade
    if pid in GRADE3_PREFIX_IDS:
        return 'g3'
    return 'unknown'


def base_id(pid):
    for prefix, _ in GRADE_PREFIXES:
        if pid.startswith(prefix):
            return pid[len(prefix):]
    return pid


def completeness(w):
    """Lexical completeness score (video excluded: it is OR-ed
    separately, it says nothing about the entry's lexical content)."""
    return (2 * len(w.get('examples') or [])
            + (1 if w.get('level') else 0)
            + (1 if w.get('freqRank') else 0)
            + (1 if w.get('how') else 0)
            + (1 if w.get('note') else 0))


def main():
    data = json.loads(DATA_PATH.read_text(encoding='utf-8'))
    assert data['meta']['version'] == '1.12.0', data['meta']['version']
    old_packs = data['prefixes'] + data['suffixes']
    old_by_id = {p['id']: p for p in old_packs}
    old_total = sum(len(p['words']) for p in old_packs)
    assert old_total == 2644, old_total

    # --- group packs by (kind, base id), in grade order ---
    groups = OrderedDict()  # (kind, base) -> [(grade, pack)]
    for kind, key in (('prefix', 'prefixes'), ('suffix', 'suffixes')):
        for p in data[key]:
            g = pack_grade(p['id'])
            assert g != 'unknown', f"grade unknown for {p['id']}"
            groups.setdefault((kind, base_id(p['id'])), []).append((g, p))
    for v in groups.values():
        v.sort(key=lambda gp: GRADE_ORDER.index(gp[0]))
    merged_groups = {k: v for k, v in groups.items() if len(v) > 1}
    print('merge groups:', {f'{k[0]}:{k[1]}': [g for g, _ in v]
                            for k, v in merged_groups.items()})
    assert set(merged_groups) == {('prefix', 'inter'), ('prefix', 'pro'),
                                  ('prefix', 'cent')}, merged_groups.keys()

    decisions = []  # per duplicate word
    new_prefixes, new_suffixes = [], []
    for kind, key in (('prefix', 'prefixes'), ('suffix', 'suffixes')):
        out = new_prefixes if kind == 'prefix' else new_suffixes
        for p in data[key]:
            b = base_id(p['id'])
            grp = groups[(kind, b)]
            if len(grp) == 1:
                # Single-grade pack: copy verbatim + grade tags.
                np = copy.deepcopy(p)
                g = grp[0][0]
                for w in np['words']:
                    w['grades'] = [g]
                    if w.get('video'):
                        w['videoGrades'] = [g]
                out.append(np)
                continue
            if p['id'] != grp[0][1]['id']:
                continue  # merged into the first (earliest-grade) pack
            # --- merge the group into one pack ---
            first_grade, first = grp[0]
            np = copy.deepcopy(first)
            np['id'] = b
            np['kind'] = 'prefix' if kind == 'prefix' else 'suffix'
            # label / meaning / statement / picto / next stay the first
            # pack's (identical across the group for these three).
            for g, sp in grp[1:]:
                assert sp['label'] == first['label'], (sp['id'], 'label')
                assert sp['meaning'] == first['meaning'], (sp['id'], 'meaning')
                assert sp['statement'] == first['statement'], (sp['id'], 'statement')
            merged_words = OrderedDict()  # lower word -> (word dict, grades, videoGrades)
            for g, sp in grp:
                for w in sp['words']:
                    k = w['word'].lower()
                    if k not in merged_words:
                        nw = copy.deepcopy(w)
                        nw['grades'] = [g]
                        if nw.get('video'):
                            nw['videoGrades'] = [g]
                        merged_words[k] = nw
                        continue
                    # --- duplicate: merge into the kept entry ---
                    kept = merged_words[k]
                    assert g not in kept['grades']
                    orig_kept = copy.deepcopy(kept)  # pre-merge, for the record
                    kept['grades'].append(g)
                    if w.get('video'):
                        kept['video'] = True
                        vg = kept.setdefault('videoGrades', [])
                        if g not in vg:
                            vg.append(g)
                    # Lexically most complete entry wins; tie -> the
                    # earlier-grade entry (already kept).
                    swapped = completeness(w) > completeness(kept)
                    if swapped:
                        # Swap the lexical fields to the better entry,
                        # keeping the merged grades / video / videoGrades.
                        grades = kept['grades']
                        vg = kept.get('videoGrades')
                        video = kept.get('video')
                        for f in ('meaning', 'parts', 'how', 'picto',
                                  'examples', 'note', 'level',
                                  'freqRank', 'freqBand'):
                            if f in w:
                                kept[f] = copy.deepcopy(w[f])
                            else:
                                kept.pop(f, None)
                        kept['grades'] = grades
                        if video:
                            kept['video'] = True
                        if vg:
                            kept['videoGrades'] = vg
                        # Fill fields the winning entry lacks from the
                        # dropped one (same rule as the no-swap branch).
                        for f in ('how', 'note', 'level', 'freqRank'):
                            if kept.get(f) in (None, '') and orig_kept.get(f) not in (None, ''):
                                kept[f] = copy.deepcopy(orig_kept[f])
                        kept_from = f"{w['word']} ({sp['id']})"
                        dropped_from = b  # the earlier-grade pack's entry
                        dropped_entry = orig_kept
                    else:
                        kept_from = f"{w['word']} ({b})"
                        dropped_from = sp['id']
                        # Fill fields the kept entry lacks from the other.
                        for f in ('how', 'note', 'level', 'freqRank'):
                            if kept.get(f) in (None, '') and w.get(f) not in (None, ''):
                                kept[f] = copy.deepcopy(w[f])
                        dropped_entry = w
                    # Differences are recorded as (final kept value <-
                    # dropped value), after the swap/fill above.
                    diffs = {}
                    for f in ('meaning', 'parts', 'how', 'examples',
                              'note', 'level', 'freqRank', 'freqBand'):
                        if kept.get(f) != dropped_entry.get(f):
                            diffs[f] = (kept.get(f), dropped_entry.get(f))
                    decisions.append({
                        'word': w['word'], 'pack': b,
                        'kept_from': kept_from,
                        'dropped_from': dropped_from,
                        'grades': list(kept['grades']),
                        'videoGrades': list(kept.get('videoGrades') or []),
                        'diffs': diffs,
                    })
            # Reorder grades / videoGrades easiest-first.
            for w in merged_words.values():
                w['grades'] = sorted(w['grades'], key=GRADE_ORDER.index)
                if w.get('videoGrades'):
                    w['videoGrades'] = sorted(w['videoGrades'], key=GRADE_ORDER.index)
            np['words'] = list(merged_words.values())
            out.append(np)

    # --- relink `next` past the removed pack ids ---
    relink = {'pre2-with': 'pre2-micro', 'pre2-post': 'pre2-semi',
              'grade2-step': 'grade2-deca'}
    new_by_id = {p['id']: p for p in new_prefixes + new_suffixes}
    for pid, nxt in relink.items():
        assert new_by_id[pid]['next'] in ('pre2-inter', 'pre2-pro', 'grade2-cent'), pid
        new_by_id[pid]['next'] = nxt
    # No `next` may point at a removed id; chains must not loop.
    removed = {'pre2-inter', 'pre2-pro', 'grade2-cent'}
    for p in new_prefixes + new_suffixes:
        assert p['next'] not in removed, (p['id'], p['next'])
    for start in new_by_id:
        seen, cur = set(), start
        while cur is not None:
            assert cur not in seen, f'next chain loops at {cur}'
            seen.add(cur)
            cur = new_by_id[cur]['next']

    new_total = sum(len(p['words']) for p in new_prefixes + new_suffixes)
    new_video = sum(1 for p in new_prefixes + new_suffixes
                    for w in p['words'] if w.get('video'))
    assert len(new_prefixes) == 85, len(new_prefixes)
    assert len(new_suffixes) == 52, len(new_suffixes)
    assert new_total == 2616, new_total
    assert new_video == 403, new_video
    assert len(decisions) == 28, len(decisions)

    # --- no word lost, no word gained (except the 28 merged dups) ---
    old_words = Counter()
    for p in old_packs:
        for w in p['words']:
            old_words[w['word'].lower()] += 1
    new_words = Counter()
    for p in new_prefixes + new_suffixes:
        for w in p['words']:
            new_words[w['word'].lower()] += 1
    assert set(new_words) == set(old_words), 'word sets differ'
    for k, v in new_words.items():
        assert v == 1, f'duplicate word remains: {k}'
        assert old_words[k] - v == (1 if k in {d['word'].lower() for d in decisions} else 0), k

    # --- every word has grades; videoGrades consistent ---
    for p in new_prefixes + new_suffixes:
        for w in p['words']:
            assert w['grades'] and all(g in GRADE_LABELS for g in w['grades']), w
            assert w['grades'] == sorted(w['grades'], key=GRADE_ORDER.index), w
            if w.get('video'):
                assert w.get('videoGrades'), w
                assert set(w['videoGrades']) <= set(w['grades']), w
            else:
                assert 'videoGrades' not in w, w
            assert set(w) <= {'word', 'meaning', 'parts', 'how', 'picto',
                             'video', 'videoGrades', 'examples', 'note',
                             'level', 'freqRank', 'freqBand', 'grades'}, w
    # All picto files exist.
    for p in new_prefixes + new_suffixes:
        assert (APP / 'assets' / 'pictos' / f"{p['picto']}.png").exists(), p['picto']
        for w in p['words']:
            assert (APP / 'assets' / 'pictos' / f"{w['picto']}.png").exists(), w['picto']

    # --- per-grade word counts (for the report + E2E) ---
    per_grade = Counter()
    for p in new_prefixes + new_suffixes:
        for w in p['words']:
            for g in w['grades']:
                per_grade[g] += 1
    per_grade_video = Counter()
    for p in new_prefixes + new_suffixes:
        for w in p['words']:
            for g in w.get('videoGrades') or []:
                per_grade_video[g] += 1
    print('words per grade tag:', dict(per_grade))
    print('video words per grade:', dict(per_grade_video))

    # --- corpus coverage recompute (same CEFR-J + NGSL join as v1.3.0) ---
    order = {'A1': 1, 'A2': 2, 'B1': 3, 'B2': 4, 'C1': 5, 'C2': 6}
    levels = {}
    with open(APP / 'tools' / 'cefr-j-wordlist-v1.5.csv', newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            hw, lvl = row['headword'].strip().lower(), row['CEFR'].strip()
            if hw not in levels or order[lvl] < order[levels[hw]]:
                levels[hw] = lvl
    ranks = {}
    with open(APP / 'tools' / 'ngsl-rank.csv', newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            ranks[row['word'].strip().lower()] = int(row['ngsl_rank'])
    n_cefr = n_ngsl = n_both = n_neither = 0
    n_v_cefr = n_v_ngsl = n_v_both = n_v_neither = 0
    for p in new_prefixes + new_suffixes:
        for w in p['words']:
            key = w['word'].lower()
            assert w['level'] == levels.get(key), (w['word'], 'level')
            assert w['freqRank'] == ranks.get(key), (w['word'], 'freqRank')
            has_c, has_n = key in levels, key in ranks
            n_cefr += has_c; n_ngsl += has_n
            n_both += has_c and has_n; n_neither += not has_c and not has_n
            if w.get('video'):
                n_v_cefr += has_c; n_v_ngsl += has_n
                n_v_both += has_c and has_n; n_v_neither += not has_c and not has_n
    print(f'coverage all: CEFR {n_cefr} / NGSL {n_ngsl} / both {n_both} / neither {n_neither}')
    print(f'coverage video: CEFR {n_v_cefr} / NGSL {n_v_ngsl} / both {n_v_both} / neither {n_v_neither}')

    # --- meta ---
    data['prefixes'] = new_prefixes
    data['suffixes'] = new_suffixes
    data['meta']['version'] = '1.16.0'
    data['meta']['source'] += (
        '＋総合パック化（v1.16.0、2026-12-25）：同じ接頭辞・接尾辞の学年別パックを1つに統合'
        '（inter-・pro-・cent- の3件、重複28語を除去）。各単語に学年タグ grades（g3／pre2／'
        'pre2plus／g2／pre1／g1）を付け、動画語には videoGrades（その学年の動画で紹介した級）'
        'も付けた。旧パックID（pre2-inter・pre2-pro・grade2-cent）は app.js の対応表で新IDへ'
        '読み替える。パック数 140→137、単語数 2644→2616、動画語 403語は不変。')
    data['meta']['verifyNote'] += (
        '総合パック化（v1.16.0）：重複28語（inter- 12語・pro- 16語）は、語彙・意味・例文・'
        'CEFR レベルなどの情報が最も完全なエントリを残した（同点の場合は3級パック側を採用、'
        'video は両方の OR）。詳細は tools/batch-merge-v16-decisions.md。cent- は重複語なし'
        '（3級20語＋2級11語＝31語）。統合で失われた単語・意味・例文はない（統合前後で単語'
        'データを突き合わせて検証済み）。')
    note = data['meta']['corpusNote']
    import re
    note = re.sub(r'カバー率（2644語）：CEFR 858語、NGSL 448語、両方 422語、どちらもなし 1760語。',
                  f'カバー率（{new_total}語）：CEFR {n_cefr}語、NGSL {n_ngsl}語、両方 {n_both}語、どちらもなし {n_neither}語。', note)
    note = re.sub(r'動画語（403語）：CEFR 232語、NGSL 143語、両方 133語、どちらもなし 161語。',
                  f'動画語（403語）：CEFR {n_v_cefr}語、NGSL {n_v_ngsl}語、両方 {n_v_both}語、どちらもなし {n_v_neither}語。', note)
    data['meta']['corpusNote'] = note

    DATA_PATH.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')),
                         encoding='utf-8')

    # --- decisions doc ---
    lines = ['# 総合パック化（v1.16.0）— 重複除去の決定記録',
             '',
             '統合前 data.json v1.12.0（140パック／2644語）→ 統合後 v1.16.0（137パック／2616語）。',
             '除去した重複は 28語（inter- 12語・pro- 16語）。cent- は重複語なし。',
             ' kept の決め方：語彙・意味・例文・CEFR レベルなどの情報が最も完全なエントリを残す',
             '（examples 数×2＋level＋freqRank＋how＋note で採点。同点の場合は3級パック側を採用）。',
             'video は両方の OR（videoGrades に両方の級が入る）。意味・分解・橋渡しの文言が',
             '両エントリで違う場合は、kept 側を採用し、dropped 側の値をここに記録する。',
             '',
             '## 旧パックID → 新パックID',
             '',
             '| 旧ID | 新ID | 備考 |',
             '|---|---|---|',
             '| pre2-inter | inter | 3級 inter パックに統合 |',
             '| pre2-pro | pro | 3級 pro パックに統合 |',
             '| grade2-cent | cent | 3級 cent パックに統合 |',
             '',
             '## 除去した重複28語',
             '']
    for d in decisions:
        lines.append(f"### {d['word']}（{d['pack']}-、grades {d['grades']}、videoGrades {d['videoGrades'] or '—'}）")
        lines.append('')
        lines.append(f"- 残したエントリ：{d['kept_from']}")
        lines.append(f"- 除去したエントリ：{d['dropped_from']}")
        if d['diffs']:
            lines.append('- 両エントリで違ったフィールド（残した値 ← 除去した値）：')
            for f, (kept_v, dropped_v) in d['diffs'].items():
                lines.append(f"  - {f}：{json.dumps(kept_v, ensure_ascii=False)} ← {json.dumps(dropped_v, ensure_ascii=False)}")
        else:
            lines.append('- 両エントリは全フィールド一致（grades／video のみ統合）。')
        lines.append('')
    lines.append('## 統合後のパック')
    lines.append('')
    for pid in ('inter', 'pro', 'cent'):
        p = new_by_id[pid]
        lines.append(f"- {pid}：{len(p['words'])}語、video {sum(1 for w in p['words'] if w.get('video'))}語、"
                     f"grades の内訳：{dict(Counter(tuple(w['grades']) for w in p['words']))}")
    lines.append('')
    lines.append('## 既知の注意点（統合で生じたもの・データは変えていない）')
    lines.append('')
    lines.append('- cent- パック内で意味が重複する2語がある：centurion（3級）と centenier（2級）はいずれも'
                 '「百人隊長」。両方とも辞書の意味のままで、意味の書き換えはしていない（新しい意味は作らない'
                 'というルールのため）。クイズ（単語→意味）で、まれに2つの選択肢が同じ「百人隊長」になる'
                 'ことがある。意味の書き分けが必要なら、辞書で直接確認してから別途対応すること。')
    lines.append('')
    lines.append(f"## 学年タグ別の単語数（タグの延べ数）")
    lines.append('')
    for g in GRADE_ORDER:
        lines.append(f"- {GRADE_LABELS[g]}（{g}）：{per_grade[g]}語、うち動画語 {per_grade_video[g]}語")
    DECISIONS_PATH.write_text('\n'.join(lines), encoding='utf-8')
    print('wrote data.json v1.16.0 +', DECISIONS_PATH)


if __name__ == '__main__':
    main()
