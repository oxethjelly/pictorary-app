#!/usr/bin/env python3
"""Build data.json v1.8.0 for Pictorary: add the 18 2級 prefix packs.

Inputs:
  - Current data.json v1.7.0: 47 prefixes + 22 suffixes, 1367 words
    (with corpus fields). They are copied VERBATIM — verify_data
    checks them byte-identical to tools/data-v1.7.0.json.
  - tools/batch4-run1/2/3-clean.json (already extracted + verified):
    every prefix has video + added (video counts vary: apo/hemi/demi/
    hind 2, cent 0 in the clean JSON — see the centenarian promotion
    below).
  - tools/batch4-decisions.md — AUTHORITATIVE. DROPS (34) / FIXES /
    KEPT were already applied in the clean JSONs by the verification
    subagents; this script only converts the clean JSON shape to the
    data.json shape and asserts the decisions doc's counts + video lists.

Batch 4 decisions (2026-12-24, dictionaries consulted + Gemini's own
notes + CEFR-J levels; every dropped/fixed word is reported in
tools/batch4-decisions.md and the per-run decisions docs):
  DROPS (34, already removed from the clean JSONs):
    - 4A (7): apologize (already in data.json suf-ize); epic (not
      epi-, < epos); diurnal (not dia-, < dies); anemia, anesthesia,
      anarchy (negating an-, not ana-); apathy (negating a-, not apo-).
    - 4B (4): autonomy-free (not a dictionary word, excluded in the
      confirmation table); demijohn (not demi-, < dame-jeanne);
      sympathize (already in data.json suf-ize); autowash (no
      dictionary headword).
    - 4C (23): 8 duplicates of the existing grade-3 cent pack
      (centipede, centennial, centurion, centigrade, centuple,
      bicentennial, centigram, centiliter); centum (linguistics
      adjective, not '100'); centifold, decatyl, pentasphere,
      quadrienniality (no dictionary support); centuple-fold,
      decarchy-rule, pentagonal-prism (not headwords); centigramme,
      decametre, decalitre, decagramme (British-spelling duplicates);
      decad (archaic form of decade); pentapody (duplicates
      pentameter); pentacost (misspelling of Pentecost, not penta-).
  FIXES: already applied in the clean JSONs (meaning fixes, parts
    fixes that make the word assemblable, example repairs, note
    corrections). See tools/batch4-decisions.md.
  KEPT (conditional but kept, per the decisions doc): all conditional
    video words (4A 9, 4B 17, 4C 9 + centenarian) where the word is
    real, the decomposition is transparent and the base is a basic
    word; grade re-check is owed at video production (same handling
    as v1.2.0 run2/run3 and v1.4.0 run1B / v1.5.0).
  CENTENARIAN PROMOTION (coordinator decision, Batch 2 precedent):
    Gemini's 3 cent- video words all duplicate the grade-3 cent pack,
    so the clean JSON has cent- video 0. Promote 'centenarian' from
    added to video (transparent decomposition, concrete person,
    natural example) and add the conditional note; the remaining 2
    video words are decided at video production time.
  SPACE WORDS: 8 vice- headwords contain spaces (vice president
    etc.). The word itself keeps its spaces; the picto filename uses
    hyphens (vice-president.png) — data.json has no precedent for
    space headwords.
  NO stars field on the new packs (v1.6.0 removed the star system).

Output: data.json v1.8.0 (video words first, then added, per prefix).
Corpus fields (level/freqRank/freqBand) are added afterwards by
tools/enrich_corpus_v18.py — this script does NOT set them.

Naming note: the pictogram modules for this batch are
tools/picto_v18_*.py; the build / enrich / verify scripts for this
batch are v18.
"""
import json
import re
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent

# prefix -> (label, meaning, statement).
GRADE2_META = {
    'in': ('in-', '〜でない', 'in- は「〜でない」という意味です。'),
    'dia': ('dia-', '横切って／通して', 'dia- は「横切って／通して」という意味です。'),
    'epi': ('epi-', '上に／〜の上に', 'epi- は「上に／〜の上に」という意味です。'),
    'para': ('para-', 'そばに／並んで', 'para- は「そばに／並んで」という意味です。'),
    'meta': ('meta-', '超えて／後に／変化', 'meta- は「超えて／後に／変化」という意味です。'),
    'ana': ('ana-', '上に／再び／逆に', 'ana- は「上に／再び／逆に」という意味です。'),
    'apo': ('apo-', '離れて／〜から', 'apo- は「離れて／〜から」という意味です。'),
    'syn': ('syn-/sym-', '共に／一緒に', 'syn- は「共に／一緒に」という意味です。'),
    'auto': ('auto-', '自分で／自動的に', 'auto- は「自分で／自動的に」という意味です。'),
    'hemi': ('hemi-', '半分', 'hemi- は「半分」という意味です。'),
    'demi': ('demi-', '半分', 'demi- は「半分」という意味です。'),
    'vice': ('vice-', '代理の／副-', 'vice- は「代理の／副-」という意味です。'),
    'hind': ('hind-', '後ろの／後に', 'hind- は「後ろの／後に」という意味です。'),
    'step': ('step-', '継-', 'step- は「継-」という意味です。'),
    'cent': ('cent-', '100', 'cent- は「100」という意味です。'),
    'deca': ('deca-', '10', 'deca- は「10」という意味です。'),
    'penta': ('penta-', '5', 'penta- は「5」という意味です。'),
    'quadri': ('quadri-', '4', 'quadri- は「4」という意味です。'),
}

# Order of the 18 new prefix packs (run order 4A -> 4B -> 4C).
ORDER = ['in', 'dia', 'epi', 'para', 'meta', 'ana', 'apo',
         'syn', 'auto', 'hemi', 'demi', 'vice', 'hind', 'step',
         'cent', 'deca', 'penta', 'quadri']

# Expected final counts per prefix (video + added), per the decisions doc.
EXPECTED_COUNTS = {'in': 23, 'dia': 22, 'epi': 11, 'para': 13,
                   'meta': 12, 'ana': 8, 'apo': 7, 'syn': 22,
                   'auto': 21, 'hemi': 9, 'demi': 6, 'vice': 10,
                   'hind': 7, 'step': 12, 'cent': 11, 'deca': 17,
                   'penta': 19, 'quadri': 22}
# Expected final video words per prefix, per the decisions doc.
EXPECTED_VIDEO = {
    'in': ['impossible', 'invisible', 'irregular'],
    'dia': ['diagram', 'dialogue', 'diameter'],
    'epi': ['epicenter', 'epidemic', 'episode'],
    'para': ['parachute', 'paragraph', 'parallel'],
    'meta': ['metabolism', 'metamorphosis', 'metaphor'],
    'ana': ['analysis', 'analyze', 'anatomy'],
    'apo': ['apology', 'apostle'],
    'syn': ['symbol', 'sympathy', 'system'],
    'auto': ['automatic', 'automobile', 'autograph'],
    'hemi': ['hemisphere', 'hemicircle'],
    'demi': ['demigod', 'demitasse'],
    'vice': ['vice president', 'vice chairman', 'vice versa'],
    'hind': ['hindsight', 'hindleg'],
    'step': ['stepmother', 'stepfather', 'stepbrother'],
    'cent': ['centenarian'],
    'deca': ['decade', 'decathlon', 'decagon'],
    'penta': ['pentagon', 'pentathlon', 'pentagram'],
    'quadri': ['quadrilateral', 'quadruped', 'quadruple'],
}

CENTENARIAN_NOTE = ('2級 cent- の video 語は Gemini 選定の3語がすべて'
                    '既存3級 cent パックと重複したため、added から昇格。'
                    '条件付き：2級レベル確認は要再照合（CEFR-J・NGSL 未収録）。'
                    '残り2語は動画制作時に決定。')


def strip_paren(t):
    """Remove parenthesised segments: 'decorat(e)' -> 'decorat'.
    (Batch 4 clean JSONs should have none; defensive normalization.)"""
    return re.sub(r'\([^)]*\)', '', t)


def picto_name(word):
    """Picto filename base: spaces become hyphens (vice president ->
    vice-president). The headword itself keeps its spaces."""
    return word.replace(' ', '-')


def clean_entry_to_word(w, video=False):
    entry = {'word': w['word'], 'meaning': w['meaning'],
             'parts': [{'t': strip_paren(p['t']), 'g': p['g']}
                       for p in w['parts']],
             'how': w.get('how'),
             'picto': picto_name(w['word']),
             'examples': [w['example']]}
    if video:
        entry['video'] = True
    if w.get('note'):
        entry['note'] = w['note']
    return entry


def main():
    data = json.loads((APP / 'data.json').read_text(encoding='utf-8'))
    assert data['meta']['version'] == '1.7.0', data['meta']['version']
    ref = json.loads((APP / 'tools' / 'data-v1.7.0.json').read_text(encoding='utf-8'))
    assert data['prefixes'] == ref['prefixes'], '47 prefixes must be untouched in v1.7.0'
    assert data['suffixes'] == ref['suffixes'], '22 suffixes must be untouched in v1.7.0'
    assert data['prefixes'][-1]['id'] == 'pre2plus-photo'
    assert data['prefixes'][-1]['next'] is None, 'pre2plus-photo.next must be null in v1.7.0'

    # --- Batch 4 clean JSONs ---
    by_prefix = {}
    for fn in ('batch4-run1-clean.json', 'batch4-run2-clean.json',
               'batch4-run3-clean.json'):
        for obj in json.loads((APP / 'tools' / fn).read_text(encoding='utf-8')):
            assert obj['prefix'] not in by_prefix, obj['prefix']
            by_prefix[obj['prefix']] = obj
    assert set(by_prefix) == set(ORDER), set(by_prefix) ^ set(ORDER)

    # --- centenarian promotion: added -> video (coordinator decision) ---
    cent = by_prefix['cent']
    assert [w['word'] for w in cent['video']] == [], 'cent video must be empty in clean JSON'
    promoted = [w for w in cent['added'] if w['word'] == 'centenarian']
    assert len(promoted) == 1, 'centenarian must be in cent added'
    cent['added'] = [w for w in cent['added'] if w['word'] != 'centenarian']
    promoted[0] = dict(promoted[0])
    promoted[0]['note'] = (promoted[0].get('note') + ' ' if promoted[0].get('note') else '') + CENTENARIAN_NOTE
    cent['video'] = promoted

    # No overlap with existing data.json words (verification already
    # checked this; re-assert here so the build cannot reintroduce one).
    existing = {w['word'] for p in data['prefixes'] + data['suffixes']
                for w in p['words']}
    new_prefixes = []
    pictos_needed = []
    for idx, prefix in enumerate(ORDER):
        obj = by_prefix[prefix]
        pid = f'grade2-{prefix}'
        nxt = f"grade2-{ORDER[idx + 1]}" if idx + 1 < len(ORDER) else None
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
            pictos_needed.append(entry['picto'])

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
            assert w['picto'] == picto_name(w['word']), f'{prefix}/{w["word"]}: picto mismatch'

        label, meaning, statement = GRADE2_META[prefix]
        new_prefixes.append({
            'id': pid, 'label': label, 'meaning': meaning,
            'next': nxt, 'statement': statement,
            'words': words, 'picto': f'prefix-{pid}',
            'kind': 'prefix',
        })

    # Append the new chain after the existing pre2plus-photo (whose next
    # stays null: the grade2 chain is separate, like the 3級 chain vs
    # the pre2 chain and the pre2plus chain).
    data['prefixes'].extend(new_prefixes)
    data['meta']['version'] = '1.8.0'
    data['meta']['gradeLabel'] = '英検3級・準2級・準2級プラス・2級'
    data['meta']['source'] = (
        data['meta']['source']
        + '＋2級接頭辞拡張（Gemini run1〜3 生成、オンライン辞書＋'
        'CEFR-J で検証済み。動画語は Gemini 選定で条件付き（辞書での'
        '2級レベル確認が取れていない語を含む）。epic・diurnal・'
        'anemia・anesthesia・anarchy・apathy・demijohn・autowash は'
        '接頭辞の語ではないため不採用。centum・centifold・decatyl・'
        'pentasphere・quadrienniality は辞書に裏付けがないため不採用。'
        'apologize・sympathize は既存語と重なるため不採用。cent- の'
        'video 3語は既存3級 cent パックと重なるため不採用とし、'
        'centenarian を added から video へ昇格。decimal・quadrant は'
        'このランには存在しない（Gemini 出力は decagon・quadruped）。'
        'B1/B2・CEFR 未収録の動画語は、基部が A1/A2 の基本語で型が透明な'
        'ものは採用し、級の再確認は将来の動画制作時に行う＝v1.2.0 の '
        'run2/run3 と同じ扱い）。')
    data['meta']['verifyNote'] = (
        data['meta']['verifyNote']
        + '2級接頭辞：epic（epos 由来）・diurnal（dies 由来）・anemia・'
        'anesthesia・anarchy（否定の an- 由来）・apathy（否定の a- 由来）・'
        'demijohn（dame-jeanne 由来）は接頭辞の語ではないため不採用。'
        'autowash は主要辞書に見出し語なし。cent- の video 3語は既存3級 '
        'cent パックと重なるため不採用とし、centenarian を added から '
        'video へ昇格（条件付き note を追加、残り2語は動画制作時に決定）。'
        'diapason は「基準音」（Etymonline・OED）、pentacle は「五芒星の'
        '護符」（pentagram と区別）、pentaglot は「五か国語の本」とした。'
        'vice- のスペースを含む8語は picto ファイル名をハイフンつなぎに'
        'した（例：vice-president.png）。parts の接尾辞欠落を補い、PDF 抽出'
        'の空白欠落を修復した。条件付き video 語は note に残し、級の再確認'
        'は動画制作時に行う。how が null のエントリは 10件。')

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
    print(f'PICTOGRAMS NEEDED ({len(pictos_needed)} word pictos + 18 thumbnails):')
    print('  ' + ' '.join(pictos_needed))


if __name__ == '__main__':
    main()
