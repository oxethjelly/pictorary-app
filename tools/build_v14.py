#!/usr/bin/env python3
"""Build data.json v1.4.0 for Pictorary: add the 10 3級 suffix packs.

Inputs:
  - Current data.json v1.3.0: the 27 prefixes + 561 words (with corpus
    fields). They are copied VERBATIM — verify_data checks them
    byte-identical to tools/data-v1.3.0.json (ignoring nothing: the
    corpus fields are already in v1.3.0, so the check is exact).
  - Gemini suffix run1A/run1B part files (already extracted, valid JSON):
    run1A = added-only for the 5 suffixes WITH videos; run1B =
    video (3) + added for the 5 suffixes WITHOUT videos yet.
  - Run1A video words (FIXED, from the v3a suffix scripts + brief):
    meanings/parts from the brief + script S3/S4/S5 introductions;
    example sentences are app-written standard examples (the suffix
    videos contain NO example sentences — unlike the prefix scripts'
    S5/S6 example cards). Noted in meta.verifyNote.

Suffix pack model (new):
  data['suffixes'] is a separate array (prefixes untouched). Each pack:
  id 'suf-<suffix>', label '-ful' etc., meaning, next (suffix chain),
  statement, words, picto 'prefix-suf-<suffix>', kind 'suffix', stars 1.
  The app derives the star display from pack.stars (gradeStars()).

Verification decisions (2026-12-22, dictionaries consulted + Gemini's
own notes + CEFR-J levels; every dropped/fixed word is reported):
  DROPS:
    - grateful (ful-): meaning overlaps thankful (same pack, quiz clash);
      decomposition uncertain (Gemini's own note: grate is not a
      standalone modern word).
    - fabulous (ous-): meaning overlaps marvelous (same pack); parts
      'fabul-' is an unnatural cut.
    - English, Spanish (ish- video): nationality/language words; they do
      not illustrate -ish '〜っぽい'. Dropped from the pack entirely.
  REPLACEMENTS (ish- video words, promoted from added):
    - English -> childish, Spanish -> foolish. childish/foolish/selfish
      are the best -ish teaching words (they show '〜っぽい'; bases
      child/fool/self are basic words). Note: no A1/A2 -ish word exists
      in the data (CEFR-J: childish B2, foolish B1, selfish B1);
      grade re-check is owed at future video production (same handling
      as v1.2.0 run2/run3 video words).
  KEPT (run1B video words, despite B1/B2 CEFR levels):
    - -en widen/shorten/darken, -ness kindness/happiness/darkness,
      -ment enjoyment/payment/movement: bases are all A1/A2 basic words
      (wide/short/dark/kind/happy/enjoy/pay/move), so a 3級 student can
      learn them from the base + suffix. Grade re-check owed at video
      production.
    - -ous famous (A1) / dangerous (A2) / nervous (A2): 3級-level as-is.
  FIXES:
    - fulness -> fullness (ness-): standard spelling is fullness
      (double l); Gemini's own example already uses 'fullness'.
    - helpless (less-): meaning '無力な' -> '助けがなく困っている'
      (distinguish from powerless '無力な').
    - strengthen (en-): parts strong+-en -> strength+-en (correct
      decomposition is strength + -en).
    - lengthen (en-): parts long+-en -> length+-en (correct
      decomposition is length + -en).

Output: data.json v1.4.0 (video words first, then added, per suffix).
Corpus fields (level/freqRank/freqBand) are added afterwards by
tools/enrich_corpus_v14.py — this script does NOT set them.
"""
import json
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(APP / 'tools'))
from load_suffix_parts import load_parts

# word -> reason (drops apply to every occurrence except where noted).
DROPS = {
    'grateful': 'meaning overlaps thankful (same pack); decomposition uncertain',
    'fabulous': "meaning overlaps marvelous (same pack); parts 'fabul-' unnatural",
    'English': 'nationality word; does not illustrate -ish',
    'Spanish': 'nationality word; does not illustrate -ish',
}
# word -> {field: new value}. 'word' renames the entry. 'example' is a
# full {en, ja} replacement.
FIXES = {
    'fulness': {'word': 'fullness',
                'how': '「満ちた状態であること」→「満ちていること」'},
    'helpless': {'meaning': '助けがなく困っている',
                 'how': '「助けがない」→「助けがなく困っている」'},
    'strengthen': {'parts': [{'t': 'strength', 'g': '強さ'},
                             {'t': '-en', 'g': '〜にする'}],
                   'how': '「強さにする」→「強くする」',
                   'note': 'strength（強さ）＋ -en の形で覚える。'},
    'lengthen': {'parts': [{'t': 'length', 'g': '長さ'},
                           {'t': '-en', 'g': '〜にする'}],
                 'how': '「長さにする」→「長くする」',
                 'note': 'length（長さ）＋ -en の形で覚える。'},
    # verify_data.py found these after the first build (duplicate meanings
    # inside the pack — same class as thankful/grateful, marvelous/fabulous).
    'broaden': {'meaning': '幅広くする',
                'how': '「幅広い」→「幅広くする」'},
    'hazardous': {'meaning': '危険を伴う',
                  'how': '「危険に満ちた」→「危険を伴う」',
                  'example': {'en': 'This chemical is hazardous.',
                              'ja': 'この化学薬品は危険を伴う。'}},
}

# --- run1A video words (FIXED, from the v3a suffix scripts + brief) ---
# key: suffix -> (label, meaning, statement, [video words])
# Each video word: (word, meaning, parts, how, example en, example ja).
# how=None is kept as null in data.json.
RUN1A_VIDEO = {
    'ful': ('-ful', '〜に満ちた', '-ful は「〜に満ちた」という意味です。', [
        ('helpful', '役立つ',
         [{'t': 'help', 'g': '助け'}, {'t': '-ful', 'g': '〜に満ちた'}],
         '「助けに満ちた」→「役立つ」',
         'She is always helpful.', '彼女はいつも助けてくれる。'),
        ('careful', '注意深い',
         [{'t': 'care', 'g': '注意'}, {'t': '-ful', 'g': '〜に満ちた'}],
         '「注意に満ちた」→「注意深い」',
         'Be careful on the stairs.', '階段では気をつけて。'),
        ('beautiful', '美しい',
         [{'t': 'beauty', 'g': '美しさ'}, {'t': '-ful', 'g': '〜に満ちた'}],
         '「美しさに満ちた」→「美しい」',
         'She wore a beautiful dress.', '彼女は美しいドレスを着ていた。'),
    ]),
    'less': ('-less', '〜がない', '-less は「〜がない」という意味です。', [
        ('careless', '不注意な',
         [{'t': 'care', 'g': '注意'}, {'t': '-less', 'g': '〜がない'}],
         '「注意がない」→「不注意な」',
         "Don't make a careless mistake.", '不注意な間違いをしないで。'),
        ('useless', '役に立たない',
         [{'t': 'use', 'g': '使う'}, {'t': '-less', 'g': '〜がない'}],
         '「使うことがない」→「役に立たない」',
         'This old phone is useless now.', 'この古い電話はもう役に立たない。'),
    ]),
    'er-or': ('-er／-or', '〜する人・もの', '-er／-or は「〜する人・もの」という意味です。', [
        ('teacher', '教える人',
         [{'t': 'teach', 'g': '教える'}, {'t': '-er', 'g': '〜する人'}],
         None,
         'Our teacher is very kind.', '私たちの先生はとても優しい。'),
        ('singer', '歌う人',
         [{'t': 'sing', 'g': '歌う'}, {'t': '-er', 'g': '〜する人'}],
         None,
         'She is a famous singer.', '彼女は有名な歌手だ。'),
        ('visitor', '訪れる人',
         [{'t': 'visit', 'g': '訪れる'}, {'t': '-or', 'g': '〜する人'}],
         None,
         'We have a visitor today.', '今日はお客さんが来ている。'),
    ]),
    'ly': ('-ly', '〜のように', '-ly は「〜のように」という意味です。', [
        ('quickly', '速く',
         [{'t': 'quick', 'g': '速い'}, {'t': '-ly', 'g': '〜のように'}],
         '「速いように」→「速く」',
         'He ran quickly to the station.', '彼は駅まで速く走った。'),
        ('slowly', 'ゆっくりと',
         [{'t': 'slow', 'g': 'ゆっくりした'}, {'t': '-ly', 'g': '〜のように'}],
         '「ゆっくりしたように」→「ゆっくりと」',
         'Please speak slowly.', 'ゆっくり話してください。'),
        ('friendly', '親しみやすい',
         [{'t': 'friend', 'g': '友だち'}, {'t': '-ly', 'g': '〜のように'}],
         '「友だちのように」→「親しみやすい」',
         'She is a friendly girl.', '彼女は親しみやすい女の子だ。'),
    ]),
    'y': ('-y', '〜の多い', '-y は「〜の多い」という意味です。', [
        ('rainy', '雨の',
         [{'t': 'rain', 'g': '雨'}, {'t': '-y', 'g': '〜の多い'}],
         '「雨の多い」→「雨の」',
         'It is a rainy day today.', '今日は雨の日だ。'),
        ('sunny', '晴れた',
         [{'t': 'sun', 'g': '太陽'}, {'t': '-y', 'g': '〜の多い'}],
         '「太陽の多い」→「晴れた」',
         'It is sunny today.', '今日は晴れている。'),
        ('cloudy', 'くもった',
         [{'t': 'cloud', 'g': '雲'}, {'t': '-y', 'g': '〜の多い'}],
         '「雲の多い」→「くもった」',
         'It is cloudy this morning.', '今朝はくもっている。'),
    ]),
}
# per-word notes for run1A video words whose decomposition needs a note.
RUN1A_VIDEO_NOTES = {
    'beautiful': 'beauty の y が i に変わる（y → i の綴り変化）。',
    'friendly': '-ly が付いても形容詞のまま（副詞にならない例外）。',
    'sunny': 'sun の n を重ねる（子音を重ねる綴り変化）。',
}

# run1B suffix metadata: suffix -> (label, meaning, statement).
SUF_META = {
    'ish': ('-ish', '〜っぽい', '-ish は「〜っぽい」という意味です。'),
    'en': ('-en', '〜にする', '-en は「〜にする」という意味です。'),
    'ness': ('-ness', '〜であること', '-ness は「〜であること」という意味です。'),
    'ment': ('-ment', '〜すること・もの', '-ment は「〜すること・もの」という意味です。'),
    'ous': ('-ous', '〜に満ちた', '-ous は「〜に満ちた」という意味です。'),
}

# Order of the 10 new suffix packs (run1A, run1B order).
ORDER = ['ful', 'less', 'er-or', 'ly', 'y',
         'ish', 'en', 'ness', 'ment', 'ous']

# Video-word replacements (run1B ish-): old video word -> replacement,
# which is promoted from the suffix's added list.
REPLACE_VIDEO = {'ish': [('English', 'childish'), ('Spanish', 'foolish')]}


def gemini_entry_to_word(w, video=False):
    entry = {'word': w['word'], 'meaning': w['meaning'],
             'parts': w['parts'], 'how': w.get('how'),
             'picto': w['word'],
             'examples': [w['example']]}
    if video:
        entry['video'] = True
    if w.get('note'):
        entry['note'] = w['note']
    name = w['word']
    if name in FIXES:
        for k, v in FIXES[name].items():
            if k == 'example':
                entry['examples'] = [v]
            elif k == 'word':
                entry['word'] = v
                entry['picto'] = v
            else:
                entry[k] = v
    return entry


def main():
    data = json.loads((APP / 'data.json').read_text(encoding='utf-8'))
    assert data['meta']['version'] == '1.3.0', data['meta']['version']
    ref = json.loads((APP / 'tools' / 'data-v1.3.0.json').read_text(encoding='utf-8'))
    assert data['prefixes'] == ref['prefixes'], '27 prefixes must be untouched in v1.3.0'
    assert 'suffixes' not in data, 'suffixes array must not exist yet'

    # --- Gemini part files ---
    by_suffix = {}
    for pat in ('gemini-output-grade3-suffix-run1-part*.md',
                'gemini-output-grade3-suffix-run2-part*.md'):
        for obj in load_parts(str(APP / pat)):
            assert obj['suffix'] not in by_suffix, obj['suffix']
            by_suffix[obj['suffix']] = obj
    assert set(by_suffix) == set(ORDER), set(by_suffix) ^ set(ORDER)

    dropped, fixed, promoted = [], [], []
    new_suffixes = []
    pictos_needed = []
    for idx, suffix in enumerate(ORDER):
        obj = by_suffix[suffix]
        pid = f'suf-{suffix}'
        nxt = f"suf-{ORDER[idx + 1]}" if idx + 1 < len(ORDER) else None
        words = []
        seen = set()

        def add_from_gemini(w, video):
            name = w['word']
            if name in DROPS:
                dropped.append(f'{name} ({suffix}): {DROPS[name]}')
                return False
            if name in seen:
                dropped.append(f'{name} ({suffix}): duplicate in Gemini file')
                return False
            seen.add(name)
            entry = gemini_entry_to_word(w, video)
            if name in FIXES:
                fixed.append(f"{name} ({suffix})"
                             + (f" -> {FIXES[name]['word']}" if 'word' in FIXES[name] else ''))
            # the renamed entry's word is tracked under its new name
            seen.add(entry['word'])
            words.append(entry)
            return True

        if suffix in RUN1A_VIDEO:
            label, meaning, statement, vwords = RUN1A_VIDEO[suffix]
            for (word, m, parts, how, en, ja) in vwords:
                assert word not in seen
                seen.add(word)
                entry = {'word': word, 'meaning': m, 'parts': parts,
                         'how': how, 'picto': word, 'video': True,
                         'examples': [{'en': en, 'ja': ja}]}
                if word in RUN1A_VIDEO_NOTES:
                    entry['note'] = RUN1A_VIDEO_NOTES[word]
                words.append(entry)
                pictos_needed.append(word)
            for w in obj['added']:
                if add_from_gemini(w, False):
                    pictos_needed.append(gemini_entry_to_word(w)['word'])
        else:
            label, meaning, statement = SUF_META[suffix]
            # video words first (with replacement if flagged)
            video = list(obj['video'])
            promoted_words = set()
            if suffix in REPLACE_VIDEO:
                for old, new in REPLACE_VIDEO[suffix]:
                    assert [w['word'] for w in video].count(old) == 1, (suffix, old)
                    assert new not in [w['word'] for w in video], (suffix, new)
                    video = [w if w['word'] != old else
                             next(x for x in obj['added'] if x['word'] == new)
                             for w in video]
                    dropped.append(f'{old} ({suffix}): does not illustrate '
                                   f'-{suffix} (replaced by {new} from added)')
                    promoted.append(f'{new} ({suffix}): promoted added -> video')
                    promoted_words.add(new)
            for w in video:
                if add_from_gemini(w, True):
                    pictos_needed.append(w['word'])
            for w in obj['added']:
                if w['word'] in promoted_words:
                    continue
                if add_from_gemini(w, False):
                    pictos_needed.append(gemini_entry_to_word(w)['word'])

        new_suffixes.append({
            'id': pid, 'label': label, 'meaning': meaning,
            'next': nxt, 'statement': statement,
            'words': words, 'picto': f'prefix-{pid}',
            'kind': 'suffix', 'stars': 1,
        })

    data['suffixes'] = new_suffixes
    data['meta']['version'] = '1.4.0'
    data['meta']['source'] = (
        '3級 v3 台本（2026-12-22 作成、Cambridge A2 Key リスト UCLES 2021＋'
        'CEFR-J Wordlist v1.5 で検証済み）＋3級拡張（Gemini v2 生成、'
        'オンライン辞書で検証済み。級レベルの検証は不要＝ユーザー決定 '
        '2026-12-22 18:17）＋準2級拡張（Gemini run1〜3 生成、オンライン'
        '辞書で検証済み。級レベルの検証は不要＝同じユーザー決定）。'
        '新しい単語・意味は作っていない。＋3級接尾辞拡張（Gemini run1A・'
        'run1B 生成、オンライン辞書＋CEFR-J で検証済み。run1A の動画語は'
        'v3a 接尾辞台本で確定。run1B の動画語は級の再確認が将来の動画制作'
        '時に必要＝v1.2.0 の run2/run3 と同じ扱い）。')
    data['meta']['verifyNote'] = (
        '3級の条件付きの語は v1.1.0 の注記を参照。準2級 run1 の動画語の'
        '例文は v3 台本・v1 動画の ASR・長編 v2 テールの ASR から取り、'
        '和訳のないものは動画の英文をアプリ用に訳した。run2/run3 の'
        '動画語は Gemini が級を確認できず「条件付き」としたもの（動画'
        '未制作のため台本・ASR がない）。アプリでは動画語は「実在する'
        '一般的な語」であることだけを辞書で検証しており、級の再確認は'
        '将来の動画制作時に行う。poster（post- ではない）・train'
        '（trans- ではない）は動画語から外し、postgame・transfer に'
        '差し替えた。postpaid・postoffice は post が郵便の意味のため不'
        '採用。extradite は ex-＋tradere のため不採用。extravert は '
        'extrovert の別表記。3級接尾辞：run1A の動画語14語の例文はアプリ'
        '用の標準的な例文（v3a 接尾辞台本・ASR に例文カードがないため）'
        '。-ish の動画語は English・Spanish（国籍語で -ish「〜っぽい」'
        'を示さない）を外し、childish・foolish に差し替えた。grateful は'
        'thankful と意味が重なるため不採用。fabulous は marvelous と意味'
        'が重なるため不採用。fulness は標準綴り fullness に修正。'
        'strengthen は strength＋-en、lengthen は length＋-en の形で'
        '覚える。helpless は「助けがなく困っている」とし、powerless'
        '「無力な」と区別する。')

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
    print(f'TOTAL: {total_all} words in {len(data["prefixes"])} prefixes + '
          f'{len(data["suffixes"])} suffixes '
          f'(new {total_new}: video {total_video} + added {total_new - total_video})')
    print(f'DROPPED ({len(dropped)}):')
    for d in dropped:
        print(f'  - {d}')
    print(f'FIXED ({len(fixed)}):')
    for f in fixed:
        print(f'  - {f}')
    print(f'PROMOTED: {promoted}')
    print(f'PICTOGRAMS NEEDED ({len(pictos_needed)} word pictos + 10 thumbnails):')
    print('  ' + ' '.join(pictos_needed))


if __name__ == '__main__':
    main()
