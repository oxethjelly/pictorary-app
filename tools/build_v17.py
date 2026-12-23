#!/usr/bin/env python3
"""Build data.json v1.7.0 for Pictorary: add the 20 準2級プラス prefix packs.

Inputs:
  - Current data.json v1.6.0: 27 prefixes + 22 suffixes, 1053 words
    (with corpus fields). They are copied VERBATIM — verify_data
    checks them byte-identical to tools/data-v1.6.0.json.
  - tools/batch3-run1/2/3-clean.json (already extracted + verified):
    every prefix has video + added (video counts vary: bene/photo 2,
    infra/iso/peri 2, the rest 3).
  - tools/batch3-decisions.md — AUTHORITATIVE. DROPS (15) / FIXES /
    KEPT were already applied in the clean JSONs by the verification
    subagents; this script only converts the clean JSON shape to the
    data.json shape and asserts the decisions doc's counts + video lists.

Batch 3 decisions (2026-12-23, dictionaries consulted + Gemini's own
notes + CEFR-J levels; every dropped/fixed word is reported in
tools/batch3-decisions.md and the per-run decisions docs):
  DROPS (15, already removed from the clean JSONs):
    - 3A (8): ablaze, aboard (already in data.json pack 'a');
      abbreviate (ad- + breviare, not ab-); abide (Old English
      abidan < ge- + bidan, not Latin ab-); contraption (etymology
      unknown, not contra-); countdown (count + down); contradistinction
      (meaning '対比' duplicates video word contrast); abstain '断つ'
      (duplicate headword, '控える' kept).
    - 3B (3): isolate (iso- is not a prefix of it: Italian isolato <
      Latin insulatus 'made into an island'); ostracize (Greek
      ostrakizein < ostrakon 'potsherd', not ob-); opponent (already
      in data.json suf-ant).
    - 3C (4): ultrasonic (added; duplicates video); photo (meaning
      duplicates photograph); polychrome (synonym of polychromatic);
      ultrarunning (substantially duplicates ultramarathon).
  FIXES: already applied in the clean JSONs (meaning fixes, parts
    fixes that make the word assemblable, example whitespace repairs,
    note corrections). See tools/batch3-decisions.md.
  KEPT (conditional but kept, per the decisions doc): all conditional
    video words (counter-/endo-/eu- 9, hyper-~ob- 19, per-~ultra- 14)
    where the word is real, the decomposition is transparent and the
    base is a basic word; grade re-check is owed at video production
    (same handling as v1.2.0 run2/run3 and v1.4.0 run1B / v1.5.0).
  NO stars field on the new packs (v1.6.0 removed the star system).

Output: data.json v1.7.0 (video words first, then added, per prefix).
Corpus fields (level/freqRank/freqBand) are added afterwards by
tools/enrich_corpus_v17.py — this script does NOT set them.

Naming note: the pictogram modules for this batch are
tools/picto_v16_*.py (named v16 when the batch started, before the
v1.6.0 star-removal version was assigned to the build scripts); the
build / enrich / verify scripts for this batch are v17.
"""
import json
import re
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent

# prefix -> (label, meaning, statement).
PRE2PLUS_META = {
    'ab': ('ab-', '離れて', 'ab- は「離れて」という意味です。'),
    'ad': ('ad-', '〜へ', 'ad- は「〜へ」という意味です。'),
    'bene': ('bene-', 'よい', 'bene- は「よい」という意味です。'),
    'contra': ('contra-', '反対に', 'contra- は「反対に」という意味です。'),
    'counter': ('counter-', '反対に', 'counter- は「反対に」という意味です。'),
    'endo': ('endo-', '内部の', 'endo- は「内部の」という意味です。'),
    'eu': ('eu-', 'よい', 'eu- は「よい」という意味です。'),
    'hyper': ('hyper-', '超えて／過度に', 'hyper- は「超えて／過度に」という意味です。'),
    'hypo': ('hypo-', '下に／不足して', 'hypo- は「下に／不足して」という意味です。'),
    'infra': ('infra-', '下に／下位の', 'infra- は「下に／下位の」という意味です。'),
    'intro': ('intro-', '内部へ／中に', 'intro- は「内部へ／中に」という意味です。'),
    'iso': ('iso-', '等しい／同じ', 'iso- は「等しい／同じ」という意味です。'),
    'mal': ('mal-', '悪い／悪く', 'mal- は「悪い／悪く」という意味です。'),
    'ob': ('ob-', '向かって／反対に', 'ob- は「向かって／反対に」という意味です。'),
    'per': ('per-', '通して／完全に', 'per- は「通して／完全に」という意味です。'),
    'peri': ('peri-', '周りに／周囲の', 'peri- は「周りに／周囲の」という意味です。'),
    'poly': ('poly-', '多くの', 'poly- は「多くの」という意味です。'),
    'sur': ('sur-', '上に／越えて', 'sur- は「上に／越えて」という意味です。'),
    'ultra': ('ultra-', '超えて／極端に', 'ultra- は「超えて／極端に」という意味です。'),
    'photo': ('photo-', '光', 'photo- は「光」という意味です。'),
}

# Order of the 20 new prefix packs (run order 3A -> 3B -> 3C).
ORDER = ['ab', 'ad', 'bene', 'contra', 'counter', 'endo', 'eu',
         'hyper', 'hypo', 'infra', 'intro', 'iso', 'mal', 'ob',
         'per', 'peri', 'poly', 'sur', 'ultra', 'photo']

# Expected final counts per prefix (video + added), per the decisions doc.
EXPECTED_COUNTS = {'ab': 19, 'ad': 23, 'bene': 10, 'contra': 14,
                   'counter': 11, 'endo': 8, 'eu': 10, 'hyper': 23,
                   'hypo': 11, 'infra': 7, 'intro': 11, 'iso': 9,
                   'mal': 23, 'ob': 21, 'per': 23, 'peri': 12,
                   'poly': 22, 'sur': 15, 'ultra': 21, 'photo': 21}
# Expected final video words per prefix, per the decisions doc.
EXPECTED_VIDEO = {
    'ab': ['abnormal', 'absorb', 'abstract'],
    'ad': ['adopt', 'adjust', 'adapt'],
    'bene': ['benefit', 'beneficial'],
    'contra': ['contrast', 'contrary', 'controversial'],
    'counter': ['counterattack', 'counterpart', 'counterbalance'],
    'endo': ['endoskeleton', 'endoscope', 'endorphin'],
    'eu': ['euphoria', 'euphemism', 'eulogy'],
    'hyper': ['hyperactive', 'hyperlink', 'hypertension'],
    'hypo': ['hypothermia', 'hypoglycemia', 'hypotension'],
    'infra': ['infrastructure', 'infrared'],
    'intro': ['introduce', 'introduction', 'introvert'],
    'iso': ['isosceles', 'isotope'],
    'mal': ['malfunction', 'malnutrition', 'malware'],
    'ob': ['object', 'observe', 'oppose'],
    'per': ['perfect', 'perform', 'persuade'],
    'peri': ['period', 'perimeter'],
    'poly': ['polygon', 'polyester', 'polytechnic'],
    'sur': ['surface', 'survive', 'surpass'],
    'ultra': ['ultraviolet', 'ultrasonic', 'ultramodern'],
    'photo': ['photography', 'photocopy'],
}


def strip_paren(t):
    """Remove parenthesised segments: 'decorat(e)' -> 'decorat'.
    (Batch 3 clean JSONs should have none; defensive normalization.)"""
    return re.sub(r'\([^)]*\)', '', t)


def clean_entry_to_word(w, video=False):
    entry = {'word': w['word'], 'meaning': w['meaning'],
             'parts': [{'t': strip_paren(p['t']), 'g': p['g']}
                       for p in w['parts']],
             'how': w.get('how'),
             'picto': w['word'],
             'examples': [w['example']]}
    if video:
        entry['video'] = True
    if w.get('note'):
        entry['note'] = w['note']
    return entry


def main():
    data = json.loads((APP / 'data.json').read_text(encoding='utf-8'))
    assert data['meta']['version'] == '1.6.0', data['meta']['version']
    ref = json.loads((APP / 'tools' / 'data-v1.6.0.json').read_text(encoding='utf-8'))
    assert data['prefixes'] == ref['prefixes'], '27 prefixes must be untouched in v1.6.0'
    assert data['suffixes'] == ref['suffixes'], '22 suffixes must be untouched in v1.6.0'
    assert data['prefixes'][-1]['id'] == 'pre2-uni'
    assert data['prefixes'][-1]['next'] is None, 'pre2-uni.next must be null in v1.6.0'

    # --- Batch 3 clean JSONs ---
    by_prefix = {}
    for fn in ('batch3-run1-clean.json', 'batch3-run2-clean.json',
               'batch3-run3-clean.json'):
        for obj in json.loads((APP / 'tools' / fn).read_text(encoding='utf-8')):
            assert obj['prefix'] not in by_prefix, obj['prefix']
            by_prefix[obj['prefix']] = obj
    assert set(by_prefix) == set(ORDER), set(by_prefix) ^ set(ORDER)

    # No overlap with existing data.json words (verification already
    # checked this; re-assert here so the build cannot reintroduce one).
    existing = {w['word'] for p in data['prefixes'] + data['suffixes']
                for w in p['words']}
    new_prefixes = []
    pictos_needed = []
    for idx, prefix in enumerate(ORDER):
        obj = by_prefix[prefix]
        pid = f'pre2plus-{prefix}'
        nxt = f"pre2plus-{ORDER[idx + 1]}" if idx + 1 < len(ORDER) else None
        words = []
        seen = set()
        for w in list(obj['video']) + list(obj['added']):
            video = w in obj['video']
            assert w['word'] not in existing, \
                f"{prefix}/{w['word']}: already in data.json"
            assert w['word'] not in seen, \
                f"{prefix}/{w['word']}: duplicate in clean JSON"
            seen.add(w['word'])
            entry = clean_entry_to_word(w, video)
            words.append(entry)
            pictos_needed.append(entry['word'])

        # --- per-pack assertions (decisions doc) ---
        assert len(words) == EXPECTED_COUNTS[prefix], \
            f'{prefix}: {len(words)} words, expected {EXPECTED_COUNTS[prefix]}'
        assert [w['word'] for w in words if w.get('video')] == EXPECTED_VIDEO[prefix], \
            f'{prefix}: video words mismatch'
        assert len({w['word'] for w in words}) == len(words), f'{prefix}: duplicate words'
        assert len({w['meaning'] for w in words}) == len(words), \
            f'{prefix}: duplicate meanings: ' \
            f'{[m for m in [w["meaning"] for w in words] if [x["meaning"] for x in words].count(m) > 1]}'
        for w in words:
            assert all('(' not in p['t'] and ')' not in p['t'] for p in w['parts']), \
                f'{prefix}/{w["word"]}: parentheses left in parts'
            assert w['picto'] == w['word'], f'{prefix}/{w["word"]}: picto mismatch'

        label, meaning, statement = PRE2PLUS_META[prefix]
        new_prefixes.append({
            'id': pid, 'label': label, 'meaning': meaning,
            'next': nxt, 'statement': statement,
            'words': words, 'picto': f'prefix-{pid}',
            'kind': 'prefix',
        })

    # Append the new chain after the existing pre2-uni (whose next stays null:
    # the pre2plus chain is separate, like the 3級 chain vs the pre2 chain).
    data['prefixes'].extend(new_prefixes)
    data['meta']['version'] = '1.7.0'
    data['meta']['source'] = (
        data['meta']['source']
        + '＋準2級プラス接頭辞拡張（Gemini run1〜3 生成、オンライン辞書＋'
        'CEFR-J で検証済み。ab-・ad-・bene-・contra-・photo- の動画語は'
        'v3 台本で確定。counter-・endo-・eu-・hyper-〜ob-・per-〜ultra- の'
        '動画語は Gemini 選定で条件付き（辞書での準2級プラスレベル確認が'
        '取れていない語を含む）。isolate・ostracize・abbreviate・abide・'
        'contraption・countdown は接頭辞の語ではないため不採用。ablaze・'
        'aboard・opponent は既存語と重なるため不採用。contradistinction・'
        'photo・polychrome・ultrarunning は意味が重なるため不採用。'
        'B1/B2・CEFR 未収録の動画語は、基部が A1/A2 の基本語で型が透明な'
        'ものは採用し、級の再確認は将来の動画制作時に行う＝v1.2.0 の '
        'run2/run3 と同じ扱い）。')
    data['meta']['verifyNote'] = (
        data['meta']['verifyNote']
        + '準2級プラス接頭辞：ab-・ad-・bene-・contra-・photo- の動画語は'
        'v3 台本から逐語（abstract・adapt・controversial の例文のみ新規作成）。'
        'isolate（iso- ではない）・ostracize（ob- ではない）・abbreviate・'
        'abide・contraption・countdown は接頭辞の語ではないため不採用。'
        'ablaze・aboard・opponent は既存語と重なるため不採用。'
        'contradistinction・photo・polychrome・ultrarunning は意味が重なる'
        'ため不採用。endorphin は混成語のため parts を endo- + orphin に'
        '修正。beneficent は「善行をする」（benevolent と区別）、object は'
        '「物体」（oppose と区別）とした。parts の接尾辞欠落を補い、PDF 抽出'
        'の空白欠落を修復した。条件付き video 語は note に残し、級の再確認'
        'は動画制作時に行う。how が null のエントリは 15件。')

    (APP / 'data.json').write_text(
        json.dumps(data, ensure_ascii=False, separators=(',', ':')),
        encoding='utf-8')

    print('== per-prefix word counts (new) ==')
    total_new = total_video = 0
    for p in new_prefixes:
        n_video = sum(1 for w in p['words'] if w.get('video'))
        print(f"  {p['id']}: {len(p['words'])} words "
              f"(video {n_video} + added {len(p['words']) - n_video})")
        total_new += len(p['words'])
        total_video += n_video
    total_all = (sum(len(p['words']) for p in data['prefixes'])
                 + sum(len(p['words']) for p in data['suffixes']))
    total_video_all = sum(1 for p in data['prefixes'] + data['suffixes']
                          for w in p['words'] if w.get('video'))
    n_how_null = sum(1 for p in new_prefixes for w in p['words']
                     if w.get('how') is None)
    print(f'TOTAL: {total_all} words in {len(data["prefixes"])} prefixes + '
          f'{len(data["suffixes"])} suffixes '
          f'(new {total_new}: video {total_video} + added {total_new - total_video}); '
          f'video total {total_video_all}; how-null in new packs: {n_how_null}')
    print(f'PICTOGRAMS NEEDED ({len(pictos_needed)} word pictos + 20 thumbnails):')
    print('  ' + ' '.join(pictos_needed))


if __name__ == '__main__':
    main()
