#!/usr/bin/env python3
"""Build data.json v1.12.0 for Pictorary: add the 30 Batch 6 suffix packs.

Inputs:
  - Current data.json v1.11.0: 88 prefixes + 22 suffixes, 2028 words
    (prefixes/suffixes byte-identical to tools/data-v1.10.0.json; only
    meta.version was bumped to 1.11.0 by the app-side v1.11.0 work).
    They are copied VERBATIM — verify_data checks them byte-identical
    to tools/data-v1.11.0.json.
  - tools/batch6-run1/2/3/4/5-clean.json (already extracted + verified):
    every suffix has video + added (video counts vary: -ure 1 word).
  - tools/batch6-decisions.md — AUTHORITATIVE. DROPS / FIXES / KEPT
    were already applied in the clean JSONs by the verification
    subagents; this script only converts the clean JSON shape to the
    data.json shape and asserts the decisions doc's counts + video lists.

Batch 6 decisions (2026-12-25, dictionaries consulted + Gemini's own
notes + CEFR-J levels; every dropped/fixed word is reported in
tools/batch6-decisions.md and the per-run decisions docs):
  DROPS (59, already removed from the clean JSONs):
    - 6A (19): cabbage, sausage, vegan, damage, octogenarian,
      nonagenarian, valetudinarian, itarian, salary, estuary,
      bumbledom, random, seldom, condom, buccaneer, career, deer,
      gazetteer, centenarian (grade2-cent duplicate). octogenarian
      also duplicates pre1-octo.
    - 6B (1 + coordinator 2): German (Latin Germanus, not -an).
      Coordinator: librarian dropped from -ian video and vegetarian
      dropped from -ian added (both are -arian pack video words);
      historian promoted from -ian added to video.
    - 6C (17): prism, astronomy, botany, path, cloth, earth, breath,
      truthfulness, smile, idealists, duchesses, textile, missile,
      reptile, projectile, biology (pre1-bio duplicate), warmth
      (suf-ness duplicate). geology promoted from -ology added to
      video (biology dropped).
    - 6D (12): oryx, atory, category, history, victory, sanctuary,
      Seychellois, sideways, available (phantom entry), frightsome,
      downward (down- duplicate), upward (up- duplicate).
    - 6E (10): pamphlet, outlet, inlet, omelette, baguette, staroid,
      helixoid (fabricated), planetoid (duplicates asteroid),
      sanderling, counterclockwise (pre2plus-counter duplicate).
  FIXES: already applied in the clean JSONs (meaning fixes, parts
    fixes that make the word assemblable, example repairs, note
    corrections). See tools/batch6-decisions.md.
  KEPT (conditional but kept, per the decisions doc): all conditional
    video words where the word is real, the decomposition is
    transparent and the base is a basic word; grade re-check is owed
    at video production (same handling as v1.2.0 run2/run3 and
    v1.4.0 run1B / v1.5.0).
  -tion / -able VIDEO (coordinator / brief-fixed): education, action,
    decision / comfortable, acceptable, valuable — fixed by the Batch 1
    script, created in the clean JSON from the brief (decision and
    valuable examples newly created; the brief cut them). suf-tion and
    suf-able do NOT exist in data.json, so there is no overlap.
  CAPITALIZED HEADWORDS: nationalities (-ian: American, Canadian,
    Italian, Asian, European, Australian, African, Brazilian, Indian,
    Korean, Russian; -ese: Chinese, Japanese, Portuguese, Vietnamese,
    Sudanese, Nepalese, Burmese, Taiwanese, Lebanese, Maltese,
    Congolese, Senegalese, Gabonese, Togolese, Bhutanese, Guyanese,
    Surinamese, Cantonese) and -esque proper-noun derivatives
    (Kafkaesque, Romanesque, Disneyesque) stay capitalized. Picto
    filenames keep the capital (microSD.png / Mesolithic.png precedent).
  NO stars field on the new packs (v1.6.0 removed the star system).
  gradeStars() does not exist any more (removed with the star system
  in v1.6.0); there is nothing to extend.

Output: data.json v1.12.0 (video words first, then added, per suffix).
Corpus fields (level/freqRank/freqBand) are added afterwards by
tools/enrich_corpus_v20.py — this script does NOT set them.

Naming note: the pictogram modules for this batch are
tools/picto_v20_run1/2/3/4/5.py; the build / enrich / verify scripts
for this batch are v20.
"""
import json
import re
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent

# suffix -> (label, meaning, statement). Meanings from the briefs.
SUF_META = {
    'age': ('-age', '〜すること／〜の集合・場所', '-age は「〜すること／〜の集合・場所」という意味です。'),
    'arian': ('-arian', '〜主義の人／〜の人', '-arian は「〜主義の人／〜の人」という意味です。'),
    'ary': ('-ary', '〜に関する／〜の場所・もの', '-ary は「〜に関する／〜の場所・もの」という意味です。'),
    'dom': ('-dom', '〜の状態・領域・身分', '-dom は「〜の状態・領域・身分」という意味です。'),
    'ee': ('-ee', '〜される人', '-ee は「〜される人」という意味です。'),
    'eer': ('-eer', '〜する人・〜に関わる人', '-eer は「〜する人・〜に関わる人」という意味です。'),
    'ian': ('-ian/-an', '〜の人／〜に関する', '-ian/-an は「〜の人／〜に関する」という意味です。'),
    'ure': ('-ure', '〜すること・〜の結果', '-ure は「〜すること・〜の結果」という意味です。'),
    'acy': ('-acy', '〜であること・状態', '-acy は「〜であること・状態」という意味です。'),
    'ancy': ('-ancy/-ency', '〜であること・状態', '-ancy/-ency は「〜であること・状態」という意味です。'),
    'esque': ('-esque', '〜風の・〜のような', '-esque は「〜風の・〜のような」という意味です。'),
    'ism': ('-ism', '〜主義・〜の性質', '-ism は「〜主義・〜の性質」という意味です。'),
    'ist': ('-ist', '〜主義者・〜の人', '-ist は「〜主義者・〜の人」という意味です。'),
    'ology': ('-ology/-logy', '〜学・〜の研究', '-ology/-logy は「〜学・〜の研究」という意味です。'),
    'ess': ('-ess', '女性の〜', '-ess は「女性の〜」という意味です。'),
    'th': ('-th', '〜であること', '-th は「〜であること」という意味です。'),
    'ile': ('-ile', '〜できる・〜の性質の', '-ile は「〜できる・〜の性質の」という意味です。'),
    'some': ('-some', '〜が多い・〜しがち', '-some は「〜が多い・〜しがち」という意味です。'),
    'ory': ('-ory', '〜に関する／〜の場所', '-ory は「〜に関する／〜の場所」という意味です。'),
    'ese': ('-ese', '〜の人・〜語・〜風', '-ese は「〜の人・〜語・〜風」という意味です。'),
    'ward': ('-ward(s)', '〜の方へ・〜の方向に', '-ward(s) は「〜の方へ・〜の方向に」という意味です。'),
    'tion': ('-tion', '〜すること', '-tion は「〜すること」という意味です。'),
    'able': ('-able', '〜できる', '-able は「〜できる」という意味です。'),
    'ette': ('-ette', '小さい〜・女性の〜', '-ette は「小さい〜・女性の〜」という意味です。'),
    'ics': ('-ics', '〜学・〜の技術', '-ics は「〜学・〜の技術」という意味です。'),
    'let': ('-let', '小さい〜', '-let は「小さい〜」という意味です。'),
    'like': ('-like', '〜のような', '-like は「〜のような」という意味です。'),
    'ling': ('-ling', '小さい〜・〜の子', '-ling は「小さい〜・〜の子」という意味です。'),
    'oid': ('-oid', '〜のような・〜に似た', '-oid は「〜のような・〜に似た」という意味です。'),
    'wise': ('-wise', '〜の点で・〜の方向に', '-wise は「〜の点で・〜の方向に」という意味です。'),
}

# Order of the 30 new suffix packs (run order 6A -> 6B -> 6C -> 6D -> 6E).
ORDER = ['age', 'arian', 'ary', 'dom', 'ee', 'eer',
         'ian', 'ure', 'acy', 'ancy', 'esque',
         'ism', 'ist', 'ology', 'ess', 'th', 'ile',
         'some', 'ory', 'ese', 'ward', 'tion', 'able',
         'ette', 'ics', 'let', 'like', 'ling', 'oid', 'wise']

# Pack id prefix per suffix (grade of the run that produced it).
ID_PREFIX = {}
for s in ('age', 'arian', 'ary', 'dom', 'ee', 'eer',
          'ian', 'ure', 'acy', 'ancy', 'esque'):
    ID_PREFIX[s] = 'pre2plus'
for s in ('ism', 'ist', 'ology', 'ess', 'th', 'ile',
          'some', 'ory', 'ese', 'ward', 'tion', 'able'):
    ID_PREFIX[s] = 'grade2'
for s in ('ette', 'ics', 'let', 'like', 'ling', 'oid', 'wise'):
    ID_PREFIX[s] = 'pre1'

# Expected final counts per suffix (video + added), per the decisions doc.
EXPECTED_COUNTS = {'age': 20, 'arian': 17, 'ary': 21, 'dom': 19,
                   'ee': 23, 'eer': 19, 'ian': 22, 'ure': 21,
                   'acy': 21, 'ancy': 22, 'esque': 12, 'ism': 22,
                   'ist': 22, 'ology': 20, 'ess': 22, 'th': 17,
                   'ile': 18, 'some': 22, 'ory': 17, 'ese': 22,
                   'ward': 20, 'tion': 23, 'able': 23, 'ette': 21,
                   'ics': 23, 'let': 20, 'like': 23, 'ling': 22,
                   'oid': 20, 'wise': 22}
# Expected final video words per suffix, per the decisions doc.
EXPECTED_VIDEO = {
    'age': ['marriage', 'baggage', 'orphanage'],
    'arian': ['vegetarian', 'humanitarian', 'librarian'],
    'ary': ['library', 'dictionary', 'diary'],
    'dom': ['kingdom', 'freedom', 'wisdom'],
    'ee': ['employee', 'interviewee', 'refugee'],
    'eer': ['volunteer', 'engineer', 'pioneer'],
    'ian': ['musician', 'politician', 'historian'],
    'ure': ['adventure'],
    'acy': ['privacy', 'accuracy', 'democracy'],
    'ancy': ['emergency', 'pregnancy', 'frequency'],
    'esque': ['picturesque', 'grotesque', 'statuesque'],
    'ism': ['tourism', 'realism', 'optimism'],
    'ist': ['artist', 'scientist', 'tourist'],
    'ology': ['geology', 'ecology', 'psychology'],
    'ess': ['actress', 'waitress', 'princess'],
    'th': ['strength', 'growth', 'length'],
    'ile': ['fragile', 'mobile', 'fertile'],
    'some': ['lonesome', 'troublesome', 'awesome'],
    'ory': ['laboratory', 'factory', 'memory'],
    'ese': ['Chinese', 'Japanese', 'Portuguese'],
    'ward': ['forward', 'backward', 'toward'],
    'tion': ['education', 'action', 'decision'],
    'able': ['comfortable', 'acceptable', 'valuable'],
    'ette': ['cigarette', 'cassette', 'statuette'],
    'ics': ['economics', 'politics', 'ethics'],
    'let': ['leaflet', 'booklet', 'droplet'],
    'like': ['lifelike', 'childlike', 'businesslike'],
    'ling': ['seedling', 'sibling', 'duckling'],
    'oid': ['asteroid', 'humanoid', 'android'],
    'wise': ['clockwise', 'otherwise', 'likewise'],
}


def strip_paren(t):
    """Remove parenthesised segments: 'decorat(e)' -> 'decorat'.
    (Batch 6 clean JSONs should have none; defensive normalization.)"""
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
    assert data['meta']['version'] == '1.11.0', data['meta']['version']
    ref = json.loads((APP / 'tools' / 'data-v1.11.0.json').read_text(encoding='utf-8'))
    assert data['prefixes'] == ref['prefixes'], '88 prefixes must be untouched in v1.11.0'
    assert data['suffixes'] == ref['suffixes'], '22 suffixes must be untouched in v1.11.0'
    assert data['suffixes'][-1]['id'] == 'suf-ship'
    assert data['suffixes'][-1]['next'] is None, 'suf-ship.next must be null in v1.11.0'

    # --- Batch 6 clean JSONs ---
    by_suffix = {}
    for fn in ('batch6-run1-clean.json', 'batch6-run2-clean.json',
               'batch6-run3-clean.json', 'batch6-run4-clean.json',
               'batch6-run5-clean.json'):
        for obj in json.loads((APP / 'tools' / fn).read_text(encoding='utf-8')):
            assert obj['suffix'] not in by_suffix, obj['suffix']
            by_suffix[obj['suffix']] = obj
    assert set(by_suffix) == set(ORDER), set(by_suffix) ^ set(ORDER)

    # No overlap with existing data.json words (verification already
    # checked this; re-assert here so the build cannot reintroduce one).
    existing = {w['word'] for p in data['prefixes'] + data['suffixes']
                for w in p['words']}
    new_suffixes = []
    pictos_needed = []
    for idx, suffix in enumerate(ORDER):
        obj = by_suffix[suffix]
        pid = f'{ID_PREFIX[suffix]}-{suffix}'
        nxt = f"{ID_PREFIX[ORDER[idx + 1]]}-{ORDER[idx + 1]}" if idx + 1 < len(ORDER) else None
        words = []
        seen = set()
        for w in list(obj['video']) + list(obj['added']):
            video = w in obj['video']
            assert w['word'] not in existing, \
                f"{suffix}/{w['word']}: already in data.json"
            assert w['word'] not in seen, \
                f"{suffix}/{w['word']}: duplicate in clean JSON"
            seen.add(w['word'])
            entry = clean_entry_to_word(w, video)
            words.append(entry)
            pictos_needed.append(entry['picto'])

        # --- per-pack assertions (decisions doc) ---
        assert len(words) == EXPECTED_COUNTS[suffix], \
            f'{suffix}: {len(words)} words, expected {EXPECTED_COUNTS[suffix]}'
        assert [w['word'] for w in words if w.get('video')] == EXPECTED_VIDEO[suffix], \
            f'{suffix}: video words mismatch'
        assert len({w['word'] for w in words}) == len(words), f'{suffix}: duplicate words'
        assert len({w['meaning'] for w in words}) == len(words), \
            f'{suffix}: duplicate meanings: ' \
            f'{[m for m in [w["meaning"] for w in words] if [x["meaning"] for x in words].count(m) > 1]}'
        for w in words:
            assert all('(' not in p['t'] and ')' not in p['t'] for p in w['parts']), \
                f'{suffix}/{w["word"]}: parentheses left in parts'
            assert w['picto'] == picto_name(w['word']), f'{suffix}/{w["word"]}: picto mismatch'

        label, meaning, statement = SUF_META[suffix]
        new_suffixes.append({
            'id': pid, 'label': label, 'meaning': meaning,
            'next': nxt, 'statement': statement,
            'words': words, 'picto': f'prefix-{pid}',
            'kind': 'suffix',
        })

    # Append the new chain after the existing suf-ship (whose next
    # becomes pre2plus-age; the suffix chain stays a single chain).
    data['suffixes'][-1]['next'] = new_suffixes[0]['id']
    data['suffixes'].extend(new_suffixes)
    data['meta']['version'] = '1.12.0'
    data['meta']['source'] = (
        data['meta']['source']
        + '＋Batch 6 接尾辞拡張（Gemini run1〜5 生成、オンライン辞書＋'
        'CEFR-J で検証済み。動画語は Gemini 選定（-tion・-able は第1バッチ'
        '台本で固定の education・action・decision／comfortable・'
        'acceptable・valuable）。-age の damage・cabbage・sausage、-arian '
        'の vegan・octogenarian・nonagenarian・valetudinarian・itarian、'
        '-ary の salary・estuary、-dom の random・seldom・condom、-eer '
        'の buccaneer・gazetteer・career・deer、-ian の German、-ism の '
        'prism、-ology の astronomy・botany、-th の path・cloth・earth・'
        'breath・truthfulness、-ile の smile・textile・missile・reptile・'
        'projectile、-ory の oryx・atory・category・history・victory・'
        'sanctuary、-ese の Seychellois、-ward の sideways、-ette の '
        'pamphlet・omelette・baguette、-let の outlet・inlet、-ics の '
        'staroid・helixoid、-oid の planetoid、-ling の sanderling は'
        '接尾辞の語ではないため不採用。idealists・duchesses は複数形の'
        'ため、biology は pre1-bio と、warmth は suf-ness と、'
        'centenarian は grade2-cent と、octogenarian は pre1-octo と、'
        'downward は down- と、upward は up- と、counterclockwise は '
        'pre2plus-counter と重なるため不採用。available は幻影エントリ、'
        'frightsome は fearsome と意味が重なるため不採用。-ian の '
        'librarian・vegetarian は -arian パックの video 語と重なるため'
        '-ian から外し、historian を added から video へ昇格。-ology '
        'の video は biology の DROP に伴い geology を added から昇格。'
        'B1/B2・CEFR 未収録の動画語は、基部が A1/A2 の基本語で型が透明な'
        'ものは採用し、級の再確認は将来の動画制作時に行う＝v1.2.0 の '
        'run2/run3 と同じ扱い）。')
    data['meta']['verifyNote'] = (
        data['meta']['verifyNote']
        + 'Batch 6 接尾辞：接尾辞でない語（上記 source 参照）・複数形・'
        '既存語との重複・幻影エントリ・意味重複は不採用。-ian の '
        'librarian・vegetarian は -arian パックと重なるため -ian から'
        '外し historian を video へ昇格。-ology の video は geology を'
        'added から昇格。-tion・-able の video は第1バッチ台本で固定'
        '（decision・valuable の例文は新規作成）。大文字の見出し語'
        '（国籍名・-esque の固有名詞派生語）は大文字のまま（picto '
        'ファイル名も大文字のまま、microSD.png が前例）。parts の接尾辞'
        '欠落を補い、PDF 抽出の空白欠落を修復した。条件付き video 語は '
        'note に残し、級の再確認は動画制作時に行う。')

    (APP / 'data.json').write_text(
        json.dumps(data, ensure_ascii=False, separators=(',', ':')),
        encoding='utf-8')

    print('== per-suffix word counts (new) ==')
    total_new = total_video = 0
    for p in new_suffixes:
        n_video = sum(1 for w in p['words'] if w.get('video'))
        print(f"  {p['id']}: {len(p['words'])} words "
              f"(video {n_video} + added {len(p['words']) - n_video})")
        total_new += len(p['words'])
        total_video += n_video
    total_all = (sum(len(p['words']) for p in data['prefixes'])
                 + sum(len(p['words']) for p in data['suffixes']))
    total_video_all = sum(1 for p in data['prefixes'] + data['suffixes']
                          for w in p['words'] if w.get('video'))
    n_how_null = sum(1 for p in new_suffixes for w in p['words']
                     if w.get('how') is None)
    print(f'TOTAL: {total_all} words in {len(data["prefixes"])} prefixes + '
          f'{len(data["suffixes"])} suffixes '
          f'(new {total_new}: video {total_video} + added {total_new - total_video}); '
          f'video total {total_video_all}; how-null in new packs: {n_how_null}')
    print(f'PICTOGRAMS NEEDED ({len(pictos_needed)} word pictos + 30 thumbnails):')
    print('  ' + ' '.join(pictos_needed))


if __name__ == '__main__':
    main()
