#!/usr/bin/env python3
"""Build data.json v1.10.0 for Pictorary: add the 23 準1級 prefix packs.

Inputs:
  - Current data.json v1.9.0: 65 prefixes + 22 suffixes, 1642 words
    (with corpus fields). They are copied VERBATIM — verify_data
    checks them byte-identical to tools/data-v1.9.0.json.
  - tools/batch5-run1/2/3/4-clean.json (already extracted + verified):
    every prefix has video + added (video counts vary: fore/bio 2 in
    the clean JSONs — see the forecast promotion / biomimicry addition
    below).
  - tools/batch5-decisions.md — AUTHORITATIVE. DROPS (14) / FIXES /
    KEPT were already applied in the clean JSONs by the verification
    subagents; this script only converts the clean JSON shape to the
    data.json shape and asserts the decisions doc's counts + video lists.

Batch 5 decisions (2026-12-24, dictionaries consulted + Gemini's own
notes + CEFR-J levels + v3/v4 scripts; every dropped/fixed word is
reported in tools/batch5-decisions.md and the per-run decisions docs):
  DROPS (14, already removed from the clean JSONs):
    - 5A (3): ambitious (already in data.json suf-ous); monarch
      (already in data.json pre2-mono); catapulting (present participle,
      not a headword).
    - 5B (4): heterogenous, homogenous (variant spellings);
      homoiothermal (homoio-, not homo-); hexapody (duplicates
      hexameter in meaning).
    - 5C (2): panhandle (frying-pan origin, not pan-); panglossian
      (eponym from a personal name).
    - 5D (5): biodegradable added (duplicates the video word);
      pseudopregnancy (duplicates pseudocyesis); retrospective-study
      (a phrase, not a headword); retrozone, retrospeaker (no
      dictionary headword).
  FIXES: already applied in the clean JSONs (meaning fixes, parts
    fixes that make the word assemblable, example repairs, note
    corrections). See tools/batch5-decisions.md.
  KEPT (conditional but kept, per the decisions doc): all conditional
    video words (5A 11, 5B 15, 5C 17, 5D 9 + biomimicry) where the word
    is real, the decomposition is transparent and the base is a basic
    word; grade re-check is owed at video production (same handling
    as v1.2.0 run2/run3 and v1.4.0 run1B / v1.5.0).
  FORECAST PROMOTION (coordinator decision, Batch 2/4 precedent):
    The brief fixed fore- video at 2 words, but script v4 (2026-12-23,
    user decision 2026-12-23 21:34 "3語に減らさない" + "fore- を
    forecast 入りで作り直す") has 3 words: foresee / foreshadow /
    forecast. Promote 'forecast' from added to video and add the
    promotion note; forecast is CEFR-J B1 / NGSL rank 2369.
  BIOMIMICRY ADDITION (coordinator decision, 5A architect precedent):
    The brief fixed bio- video at 2 words, but script v4 (2026-12-23,
    user decision 2026-12-23 21:34, 3rd word user-specified) has 3
    words: biodiversity / biodegradable / biomimicry. biomimicry is
    not in the Gemini run, so the entry is built from script v4 FACTS
    (OED: bio- comb. form + mimicry, first use 1982; Dictionary.com
    definition; meaning 生体模倣; parts bio- + mimicry). Conditional:
    grade unconfirmed (not in CEFR-J / NGSL / Octanove C1/C2, no
    Oxford Learner's headword, in Cambridge without a CEFR label).
    The example sentence is newly created (the script has none) and
    the note records that. Never call biomimicry 準1級 in the note.
  SUPERSONIC KEPT: super- + sonic; super- is a variant form of
    supra-, confirmed in dictionaries, so it stays a supra- video word.
  CAPITALIZED HEADWORDS: Mesolithic, Mesoamerica, Mesopotamia,
    Mesozoic, Neolithic (proper nouns / era names) stay capitalized.
    Picto filenames keep the capital (microSD.png precedent).
  NO stars field on the new packs (v1.6.0 removed the star system).

Output: data.json v1.10.0 (video words first, then added, per prefix).
Corpus fields (level/freqRank/freqBand) are added afterwards by
tools/enrich_corpus_v19.py — this script does NOT set them.

Naming note: the pictogram modules for this batch are
tools/picto_v19_*.py; the build / enrich / verify scripts for this
batch are v19.
"""
import json
import re
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent

# prefix -> (label, meaning, statement).
PRE1_META = {
    'ambi': ('ambi-', '両方', 'ambi- は「両方」という意味です。'),
    'arch': ('arch-', '長・最高の', 'arch- は「長・最高の」という意味です。'),
    'be': ('be-', 'まわりに', 'be- は「まわりに」という意味です。'),
    'cata': ('cata-', '下へ', 'cata- は「下へ」という意味です。'),
    'di': ('di-', '2つ', 'di- は「2つ」という意味です。'),
    'dys': ('dys-', '悪い／困難な', 'dys- は「悪い／困難な」という意味です。'),
    'hetero': ('hetero-', '他の／異なる', 'hetero- は「他の／異なる」という意味です。'),
    'hexa': ('hexa-', '6', 'hexa- は「6」という意味です。'),
    'homo': ('homo-', '同じ', 'homo- は「同じ」という意味です。'),
    'intra': ('intra-', '内部の', 'intra- は「内部の」という意味です。'),
    'macro': ('macro-', '大きい／長い', 'macro- は「大きい／長い」という意味です。'),
    'mega': ('mega-', '大きい', 'mega- は「大きい」という意味です。'),
    'meso': ('meso-', '中間の', 'meso- は「中間の」という意味です。'),
    'neo': ('neo-', '新しい', 'neo- は「新しい」という意味です。'),
    'octo': ('octo-', '8', 'octo- は「8」という意味です。'),
    'omni': ('omni-', 'すべて', 'omni- は「すべて」という意味です。'),
    'pan': ('pan-', '全体／汎-', 'pan- は「全体／汎-」という意味です。'),
    'proto': ('proto-', '最初の', 'proto- は「最初の」という意味です。'),
    'pseudo': ('pseudo-', '偽の', 'pseudo- は「偽の」という意味です。'),
    'retro': ('retro-', '後ろに／逆に', 'retro- は「後ろに／逆に」という意味です。'),
    'supra': ('supra-', '上に／超えて', 'supra- は「上に／超えて」という意味です。'),
    'fore': ('fore-', '前に', 'fore- は「前に」という意味です。'),
    'bio': ('bio-', '命・生物', 'bio- は「命・生物」という意味です。'),
}

# Order of the 23 new prefix packs (run order 5A -> 5B -> 5C -> 5D;
# within 5D the brief order pseudo -> retro -> supra -> fore -> bio).
ORDER = ['ambi', 'arch', 'be', 'cata', 'di', 'dys',
         'hetero', 'hexa', 'homo', 'intra', 'macro', 'mega',
         'meso', 'neo', 'octo', 'omni', 'pan', 'proto',
         'pseudo', 'retro', 'supra', 'fore', 'bio']

# Expected final counts per prefix (video + added), per the decisions doc.
EXPECTED_COUNTS = {'ambi': 7, 'arch': 10, 'be': 12, 'cata': 10,
                   'di': 10, 'dys': 11, 'hetero': 22, 'hexa': 22,
                   'homo': 20, 'intra': 22, 'macro': 21, 'mega': 23,
                   'meso': 13, 'neo': 18, 'octo': 15, 'omni': 14,
                   'pan': 13, 'proto': 14, 'pseudo': 22, 'retro': 20,
                   'supra': 23, 'fore': 22, 'bio': 22}
# Expected final video words per prefix, per the decisions doc.
EXPECTED_VIDEO = {
    'ambi': ['ambiguous', 'ambivalent', 'ambiguity'],
    'arch': ['architectural', 'archipelago', 'architect'],
    'be': ['bewilder', 'belittle', 'befriend'],
    'cata': ['catastrophe', 'catalogue', 'catalyst'],
    'di': ['dilemma', 'dichotomy', 'dioxide'],
    'dys': ['dysfunction', 'dyslexia', 'dystopia'],
    'hetero': ['heterodox', 'heterogeneous', 'heterosexual'],
    'hexa': ['hexagon', 'hexagonal', 'hexameter'],
    'homo': ['homogeneous', 'homonym', 'homosexual'],
    'intra': ['intramural', 'intranet', 'intravenous'],
    'macro': ['macrobiotic', 'macrocosm', 'macroeconomics'],
    'mega': ['megabyte', 'megalomania', 'megaphone'],
    'meso': ['mesosphere', 'Mesolithic', 'mesoscale'],
    'neo': ['neon', 'neologism', 'neonatal'],
    'octo': ['octopus', 'octagon', 'octave'],
    'omni': ['omnivore', 'omnipotent', 'omniscient'],
    'pan': ['pandemic', 'panorama', 'panacea'],
    'proto': ['prototype', 'protocol', 'protagonist'],
    'pseudo': ['pseudonym', 'pseudoscience', 'pseudocode'],
    'retro': ['retrospective', 'retrograde', 'retrofit'],
    'supra': ['supersonic', 'supranational', 'supramolecular'],
    'fore': ['foresee', 'foreshadow', 'forecast'],
    'bio': ['biodiversity', 'biodegradable', 'biomimicry'],
}

FORECAST_NOTE = ('台本 v4 では fore- の video 3語目（foresee・foreshadow・'
                 'forecast）。ユーザー決定 2026-12-23 21:34「3語に減らさない」'
                 'により added から昇格。CEFR-J B1・NGSL rank 2369。')

BIOMIMICRY = {
    'word': 'biomimicry',
    'meaning': '生体模倣',
    'parts': [{'t': 'bio-', 'g': '命・生物'}, {'t': 'mimicry', 'g': '模倣'}],
    'how': '「自然の仕組みをまねる」→「生体模倣」',
    'example': {'en': 'Scientists study biomimicry to design new materials.',
                'ja': '科学者は新素材を設計するために生体模倣を研究している。'},
    'note': ('台本 v4 の video 3語目（ユーザー指定 2026-12-23 21:34）で、'
             'Gemini のランには含まれていないため台本 v4 の FACTS から新規作成。'
             'OED 確認済み（bio- ＋ mimicry、初出 1982年）。条件付き：級レベル'
             '未確認（CEFR-J・NGSL・Octanove C1/C2 未収録、Oxford Learner\'s に'
             '見出し語なし、Cambridge にはあり）。「準1級」とは断定しない。'
             '例文は新規作成（台本に例文なし）。動画制作時に台本側と突き合わせること。'),
}


def strip_paren(t):
    """Remove parenthesised segments: 'decorat(e)' -> 'decorat'.
    (Batch 5 clean JSONs should have none; defensive normalization.)"""
    return re.sub(r'\([^)]*\)', '', t)


def picto_name(word):
    """Picto filename base: spaces become hyphens (vice president ->
    vice-president). Case is preserved (microSD.png precedent;
    Mesolithic.png etc.). The headword itself keeps its spaces/case."""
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
    assert data['meta']['version'] == '1.9.0', data['meta']['version']
    ref = json.loads((APP / 'tools' / 'data-v1.9.0.json').read_text(encoding='utf-8'))
    assert data['prefixes'] == ref['prefixes'], '65 prefixes must be untouched in v1.9.0'
    assert data['suffixes'] == ref['suffixes'], '22 suffixes must be untouched in v1.9.0'
    assert data['prefixes'][-1]['id'] == 'grade2-quadri'
    assert data['prefixes'][-1]['next'] is None, 'grade2-quadri.next must be null in v1.9.0'

    # --- Batch 5 clean JSONs ---
    by_prefix = {}
    for fn in ('batch5-run1-clean.json', 'batch5-run2-clean.json',
               'batch5-run3-clean.json', 'batch5-run4-clean.json'):
        for obj in json.loads((APP / 'tools' / fn).read_text(encoding='utf-8')):
            assert obj['prefix'] not in by_prefix, obj['prefix']
            by_prefix[obj['prefix']] = obj
    assert set(by_prefix) == set(ORDER), set(by_prefix) ^ set(ORDER)

    # --- forecast promotion: added -> video (coordinator decision) ---
    fore = by_prefix['fore']
    assert [w['word'] for w in fore['video']] == ['foresee', 'foreshadow'], \
        'fore video must be foresee/foreshadow in clean JSON'
    promoted = [w for w in fore['added'] if w['word'] == 'forecast']
    assert len(promoted) == 1, 'forecast must be in fore added'
    fore['added'] = [w for w in fore['added'] if w['word'] != 'forecast']
    promoted[0] = dict(promoted[0])
    promoted[0]['note'] = (promoted[0].get('note') + ' ' if promoted[0].get('note') else '') + FORECAST_NOTE
    fore['video'] = fore['video'] + promoted

    # --- biomimicry addition: built from script v4 (coordinator decision) ---
    bio = by_prefix['bio']
    assert [w['word'] for w in bio['video']] == ['biodiversity', 'biodegradable'], \
        'bio video must be biodiversity/biodegradable in clean JSON'
    assert not any(w['word'] == 'biomimicry' for w in bio['video'] + bio['added']), \
        'biomimicry must not be in the clean JSON'
    bio['video'] = bio['video'] + [dict(BIOMIMICRY)]

    # No overlap with existing data.json words (verification already
    # checked this; re-assert here so the build cannot reintroduce one).
    existing = {w['word'] for p in data['prefixes'] + data['suffixes']
                for w in p['words']}
    new_prefixes = []
    pictos_needed = []
    for idx, prefix in enumerate(ORDER):
        obj = by_prefix[prefix]
        pid = f'pre1-{prefix}'
        nxt = f"pre1-{ORDER[idx + 1]}" if idx + 1 < len(ORDER) else None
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

        label, meaning, statement = PRE1_META[prefix]
        new_prefixes.append({
            'id': pid, 'label': label, 'meaning': meaning,
            'next': nxt, 'statement': statement,
            'words': words, 'picto': f'prefix-{pid}',
            'kind': 'prefix',
        })

    # Append the new chain after the existing grade2-quadri (whose next
    # stays null: the pre1 chain is separate, like the grade2 chain).
    data['prefixes'].extend(new_prefixes)
    data['meta']['version'] = '1.10.0'
    data['meta']['gradeLabel'] = '英検3級・準2級・準2級プラス・2級・準1級'
    data['meta']['source'] = (
        data['meta']['source']
        + '＋準1級接頭辞拡張（Gemini run1〜4 生成、オンライン辞書＋'
        'CEFR-J で検証済み。動画語は台本 v3/v4 で固定の7接頭辞（ambi-・'
        'arch-・be-・cata-・di-・fore-・bio-）と Gemini 選定の16接頭辞。'
        'ambitious・monarch は既存語と重なるため不採用。catapulting は'
        '見出し語ではないため、heterogenous・homogenous は異形綴りのため、'
        'homoiothermal は homoio- 由来のため、hexapody は hexameter と'
        '意味が重なるため、panhandle はフライパン由来のため、'
        'panglossian は人名由来のため、pseudopregnancy は pseudocyesis '
        'と意味が重なるため、retrospective-study は句のため、'
        'retrozone・retrospeaker は辞書に見出し語がないため不採用。'
        'dys- の video は Gemini 選定の dysfunction・dyslexia・'
        'dystopia（dyspepsia は added）。proto- の video は prototype・'
        'protocol・protagonist（proton は added）。fore- の video は'
        '台本 v4 により foresee・foreshadow・forecast（forecast を added '
        'から昇格）。bio- の video は台本 v4 により biodiversity・'
        'biodegradable・biomimicry（biomimicry を台本 v4 から新規追加、'
        '級レベルは条件付き）。supersonic は super-＋sonic で supra- と'
        '同根異形のため維持。B1/B2・CEFR 未収録の動画語は、基部が A1/A2 '
        'の基本語で型が透明なものは採用し、級の再確認は将来の動画制作時に'
        '行う＝v1.2.0 の run2/run3 と同じ扱い）。')
    data['meta']['verifyNote'] = (
        data['meta']['verifyNote']
        + '準1級接頭辞：ambitious（suf-ous と重複）・monarch（pre2-mono と'
        '重複）は既存語と重なるため不採用。catapulting・retrospective-study '
        'は見出し語ではないため、heterogenous・homogenous は異形綴りのため、'
        'homoiothermal は homoio- 由来のため、hexapody は hexameter と意味が'
        '重なるため、panhandle はフライパン由来のため、panglossian は人名由来'
        'のため、pseudopregnancy は pseudocyesis と意味が重なるため、'
        'retrozone・retrospeaker は辞書に見出し語がないため不採用。'
        'fore- の video は台本 v4 により forecast を added から昇格。'
        'bio- の video は台本 v4 により biomimicry を新規追加（OED 確認済み、'
        '級レベルは条件付き、「準1級」とは断定しない）。supersonic は '
        'super-＋sonic で supra- と同根異形のため維持。retrograde-amnesia '
        'の例文はスペース表記が標準形のため WORD_FORM_EXCEPTIONS へ追加。'
        '大文字の見出し語（Mesolithic・Mesoamerica・Mesopotamia・Mesozoic・'
        'Neolithic）は固有名詞・時代名のため大文字のまま（picto ファイル名も'
        '大文字のまま、microSD.png が前例）。parts の接尾辞欠落を補い、PDF '
        '抽出の空白欠落を修復した。条件付き video 語は note に残し、級の再確認'
        'は動画制作時に行う。how が null のエントリは 53件。')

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
    print(f'PICTOGRAMS NEEDED ({len(pictos_needed)} word pictos + 23 thumbnails):')
    print('  ' + ' '.join(pictos_needed))


if __name__ == '__main__':
    main()
