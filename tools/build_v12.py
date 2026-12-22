#!/usr/bin/env python3
"""Build data.json v1.2.0 for Pictorary: add the 20 準2級 prefixes.

Inputs:
  - Current data.json v1.1.0: the 3級 7 prefixes + 148 words. They are
    copied VERBATIM (no grade field added, no next change) — verify_data
    checks them byte-identical to tools/data-v1.1.0.json (git HEAD).
  - Gemini pre2 run1/2/3 part files (already extracted, valid JSON):
    run1 = added-only for the 7 prefixes WITH videos; run2/run3 =
    video (3) + added for the 13 prefixes WITHOUT videos yet.
  - Run1 video words (FIXED, from the v3 scripts): meanings/parts/how
    from gemini-roadmaps/grade-pre2/v3-prefix-7/*-script-v2.md;
    example sentences from the v3 scripts (S5/S6), the v1 videos' ASR
    (work/v2a_pre2_*_qa_asr.json, incl. Japanese subtitles) and the
    compilation v2 tails' ASR (work/grade_pre2_prefix_comp_v2_tail_*).
    Japanese translations without a video source are app translations
    of a video sentence (noted in meta.verifyNote).

ID namespacing (required — 3級 already has 'inter' and 'pro'):
  準2級 prefix ids are 'pre2-<suffix>' (label stays 'co-' etc.).
  Grade is derived in app.js from the id prefix ('pre2-' -> 準2級),
  so the 3級 prefixes need no grade field. Picto files are
  'prefix-pre2-<suffix>.png' (no clash with 3級 'prefix-inter' /
  'prefix-pro'). Word pictos reuse the existing PNG when the same word
  already has one (29 words: 3級 inter-/pro- overlaps).

Verification decisions (2026-12-22, dictionaries consulted + Gemini's
own notes; every dropped/fixed word is reported in the build log):
  DROPS:
    - extravert (extra-): spelling variant of extrovert (same word).
    - extradite (extra-): decomposition is ex- + tradere, not extra-.
    - interlink (inter-): meaning overlaps interconnect (same prefix).
    - microbe (micro-): meaning overlaps microorganism (same prefix).
    - monorailway (mono-): duplicate of video word monorail.
    - multilayered (multi-): meaning 多層の overlaps multistory.
    - nonfiction 2nd copy (non-): duplicate in the Gemini file.
    - postpaid (post-, both copies): 'post' is postal (mail), not
      post- 'after' — the given decomposition is wrong.
    - postpaid-alt (post-): placeholder, not a word.
    - postoffice (post-): two-word form is standard; postal post.
    - produce (pro-): the 3級 pro- video word (Gemini exclusion flag).
    - semifluid (semi-): meaning overlaps semiliquid (same prefix).
    - telephoto-lens (tele-): duplicate of telephoto.
    - telecommute (tele-): meaning overlaps telework (same prefix).
    - trio-sonata (tri-): two-word music term, not a standard 1 word.
    - triathlon-suit (tri-): not a standard one-word dictionary entry.
    - tricolor-flag (tri-): phrase, not a word; tricolor covers it.
    - tripartite (tri-): meaning overlaps trilateral (same prefix).
  REPLACEMENTS (video words, no video scripts exist yet for run2/3):
    - post-: 'poster' is NOT a post- word (post + -er; Gemini's own
      note agrees) -> replaced by 'postgame' (promoted from added).
    - trans-: 'train' is NOT a trans- word (Gemini flags 要再選定)
      -> replaced by 'transfer' (promoted from added).
  FIXES: see FIXES below (meanings narrowed to remove quiz clashes,
  examples fixed to match the meaning, mojibake repaired).

Output: data.json v1.2.0 (video words first, then added, per prefix).
"""
import json
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(APP / 'tools'))
from load_pre2_parts import load_parts

# word -> reason (drops apply to every occurrence except where noted).
DROPS = {
    'extravert': 'spelling variant of extrovert (same word)',
    'extradite': 'decomposition is ex- + tradere, not extra-',
    'interlink': 'meaning overlaps interconnect (same prefix)',
    'microbe': 'meaning overlaps microorganism (same prefix)',
    'monorailway': 'duplicate of video word monorail',
    'multilayered': 'meaning overlaps multistory (same prefix)',
    'postpaid': "'post' is postal (mail), not post- 'after'",
    'postpaid-alt': 'placeholder, not a word',
    'postoffice': 'two-word form is standard; postal post',
    'produce': 'the 3級 pro- video word',
    'semifluid': 'meaning overlaps semiliquid (same prefix)',
    'telephoto-lens': 'duplicate of telephoto',
    'telecommute': 'meaning overlaps telework (same prefix)',
    'trio-sonata': 'two-word music term, not a standard single word',
    'triathlon-suit': 'not a standard one-word dictionary entry',
    'tricolor-flag': 'phrase, not a word; tricolor covers it',
    'tripartite': 'meaning overlaps trilateral (same prefix)',
}
# (prefix, word) duplicates inside one file: keep the first, drop later
# (handled by the `seen` check in add_from_gemini).
# nonfiction (non-) occurs twice in run2; the 2nd copy is dropped.

# word -> {field: new value}. 'example' is a full {en, ja} replacement.
FIXES = {
    'decline': {'meaning': '断る',
                'example': {'en': 'She declined the invitation politely.',
                            'ja': '彼女は招待を丁重に断った。'}},
    'enclose': {'meaning': '同封する'},
    'exile': {'parts': [{'t': 'ex-', 'g': '外へ'},
                        {'t': 'ile', 'g': '追放'}],
              'how': None,
              'note': '語源はラテン語 exilium（追放）。ex-＋ile の形で覚える。'},
    'interact': {'meaning': '交流する'},
    'interchange': {'example': {'en': 'People interchange ideas in a discussion.',
                                'ja': '人々は議論で意見を交換する。'}},
    'interval': {'meaning': '間隔', 'how': None},
    'intermission': {'how': None},
    'interface': {'meaning': 'インターフェース'},
    'microeconomy': {'example': {'en': 'The island has a tiny microeconomy based on fishing.',
                                 'ja': 'その島は漁業を基盤とする小さな経済を持っている。'}},
    'monopoly': {'parts': [{'t': 'mono-', 'g': '単一の'},
                           {'t': 'polein', 'g': '売ること'}]},
    'monogram': {'how': '「1つにまとめた＋文字」→「組み合わせ文字」'},
    'nonnative': {'how': '「母語話者では＋ない」→「非母語話者の」'},
    'noncommercial': {'meaning': '商業目的でない',
                      'example': {'en': 'The radio station is noncommercial.',
                                  'ja': 'そのラジオ局は商業目的ではありません。'}},
    'postdoctoral': {'example': {'en': 'She completed two postdoctoral fellowships.',
                                 'ja': '彼女は博士号取得後のフェローシップを2つ終えました。'}},
    'proliferate': {'parts': [{'t': 'pro-', 'g': '前に'},
                              {'t': 'liferate', 'g': '子孫を増やす'}],
                    'how': None,
                    'note': '語源はラテン語 proles（子孫）＋ ferre（生む）。pro-＋liferate の形で覚える。'},
    'misinterpret': {'meaning': '誤って解釈する',
                     'example': {'en': 'His silence was misinterpreted as agreement.',
                                 'ja': '彼の沈黙は同意だと誤って解釈された。'}},
    'unify': {'meaning': '統一する'},
    'unite': {'meaning': '団結する、統合する'},
    'union': {'meaning': '組合'},
}

# --- run1 video words (FIXED, from the v3 scripts + video ASR) ---
# key: prefix suffix -> (label, meaning, statement, [video words])
# Each video word: (word, meaning, parts, how, example en, example ja).
# how=None is kept as null in data.json.
RUN1_VIDEO = {
    'co': ('co-/con-', '共に', 'co-、con- は「共に」という意味です。', [
        ('confirm', '確認する',
         [{'t': 'con-', 'g': '共に'}, {'t': 'firm', 'g': '固い・確かな'}],
         '「共に固く決める」→「確認する」',
         'I confirmed the date yesterday.', '私は昨日、日付を確認しました。'),
        ('compare', '比べる',
         [{'t': 'com-', 'g': '共に'}, {'t': 'par', 'g': '等しい'}],
         '「等しいか比べる」→「比べる」',
         'We compared two pictures.', '私たちは2枚の絵を比べました。'),
        ('coworker', '同僚',
         [{'t': 'co-', 'g': '共に'}, {'t': 'worker', 'g': '働く人'}],
         '「共に働く人」→「同僚」',
         'A friendly coworker covered my shift.',
         '親切な同僚が私の代わりにシフトに入ってくれた。'),
    ]),
    'de': ('de-', '取り除く', 'de- は「取り除く」という意味です。', [
        ('decrease', '減らす・減る',
         [{'t': 'de-', 'g': '下へ向かう'}, {'t': 'crease', 'g': '育つ'}],
         '「育ちを下向きにする」→「減らす・減る」',
         'The number will decrease.', 'その数は減るでしょう。'),
        ('destroy', '破壊する',
         [{'t': 'de-', 'g': '取り除く'}, {'t': 'stroy', 'g': '建てる'}],
         '「建てたものを取り除く」→「破壊する」',
         'The storm destroyed many buildings.', '嵐は多くの建物を破壊しました。'),
        ('depart', '出発する',
         [{'t': 'de-', 'g': '離れる'}, {'t': 'part', 'g': '別れる'}],
         '「離れて別れる」→「出発する」',
         'This train will depart in three minutes.', 'この列車は3分後に出発します。'),
    ]),
    'en': ('en-/em-', '〜にする', 'en-、em- は「〜にする」という意味です。', [
        ('encourage', '励ます',
         [{'t': 'en-', 'g': '〜にする'}, {'t': 'courage', 'g': '勇気'}],
         '「勇気を持たせる」→「励ます」',
         'Our coach encourages us.', '私たちのコーチは私たちを励まします。'),
        ('envelope', '封筒',
         [{'t': 'en-', 'g': '中に'}, {'t': 'velope', 'g': '包む'}],
         '「中に包むもの」→「封筒」',
         'I put the letter in an envelope.', '私は手紙を封筒に入れました。'),
    ]),
    'ex': ('ex-', '外へ', 'ex- は「外へ」という意味です。', [
        ('express', '表現する',
         [{'t': 'ex-', 'g': '外への'}, {'t': 'press', 'g': '押す'}],
         '「外へ押し出す」→「表現する」',
         'It is hard to express my feelings.', '気持ちを表現するのは難しいです。'),
        ('export', '輸出する',
         [{'t': 'ex-', 'g': '外への'}, {'t': 'port', 'g': '運ぶ'}],
         '「外へ運ぶ」→「輸出する」',
         'Japan exports many cars.', '日本は多くの車を輸出します。'),
        ('exchange', '交換する',
         [{'t': 'ex-', 'g': '外への'}, {'t': 'change', 'g': '変える'}],
         '「変えて取り替える」→「交換する」',
         'I need to exchange this for a larger size.',
         'これをもっと大きいサイズと交換する必要がある。'),
    ]),
    'extra': ('extra-', '外に・余分に', 'extra- は「外に、余分に」という意味です。', [
        ('extra', '余分な',
         [{'t': 'extra-', 'g': '余分な'}], None,
         'I need extra time.', '私は余分な時間が必要です。'),
        ('extra-large', '特大の',
         [{'t': 'extra-', 'g': '余分に'}, {'t': 'large', 'g': '大きい'}],
         '「余分に大きい」→「特大の」',
         'I bought an extra-large shirt.', '私は特大のシャツを買いました。'),
    ]),
    'mis': ('mis-', '誤って・間違って', 'mis- は「誤って・間違って」という意味です。', [
        ('misunderstand', '誤解する',
         [{'t': 'mis-', 'g': '誤って'}, {'t': 'understand', 'g': '理解する'}],
         '「誤って理解する」→「誤解する」',
         'I misunderstood your words.', 'あなたの言葉を誤解してしまった。'),
        ('mistake', '間違い',
         [{'t': 'mis-', 'g': '誤って'}, {'t': 'take', 'g': '取る'}],
         '「誤って取る」→「間違い」',
         'I made a big mistake yesterday.', '昨日、大きな間違いをした。'),
        ('mislead', '誤解させる',
         [{'t': 'mis-', 'g': '誤って'}, {'t': 'lead', 'g': '導く'}],
         '「誤って導く」→「誤解させる」',
         "Don't be misled by appearances.", '見た目に惑わされてはいけない。'),
    ]),
    'with': ('with-', '離れて・逆らって', 'with- は「離れて／逆らって」という意味です。', [
        ('within', '中に',
         [{'t': 'with-', 'g': '離れて'}, {'t': 'in', 'g': '中に'}], None,
         'I will submit my club report within a week.',
         '1週間以内に部活の報告書を提出するつもりです。'),
        ('withhold', '差し控える',
         [{'t': 'with-', 'g': '離れて'}, {'t': 'hold', 'g': '押さえる・持つ'}],
         '「離れて押さえる」→「差し控える」',
         'He tried to withhold the truth from his teammates.',
         '彼はチームメイトに真実を隠そうとした。'),
    ]),
}
# per-word notes for run1 video words whose decomposition needs a note.
RUN1_VIDEO_NOTES = {
    'mistake': '語源は古ノルド語 mistaka（mis-＋taka「取る」）。',
    'extra': 'extra- そのものが「余分な」という意味の単語（動画の特例）。',
    'within': 'with- の意味が見えにくいので、無理に分解せず「中に」として押さえる（動画の扱いと同じ）。',
}

# run2/run3 prefix metadata: suffix -> (label, meaning, statement).
PRE2_META = {
    'inter': ('inter-', '〜の間に・相互に', 'inter- は「〜の間に・相互に」という意味です。'),
    'micro': ('micro-', '小さい', 'micro- は「小さい」という意味です。'),
    'mono': ('mono-', '単一の', 'mono- は「単一の」という意味です。'),
    'multi': ('multi-', '多くの', 'multi- は「多くの」という意味です。'),
    'non': ('non-', '〜でない', 'non- は「〜でない」という意味です。'),
    'post': ('post-', '後に', 'post- は「後に」という意味です。'),
    'pro': ('pro-', '前に', 'pro- は「前に」という意味です。'),
    'semi': ('semi-', '半分', 'semi- は「半分」という意味です。'),
    'sub': ('sub-', '下に・下位の', 'sub- は「下に・下位の」という意味です。'),
    'tele': ('tele-', '遠く', 'tele- は「遠く」という意味です。'),
    'trans': ('trans-', '横切って・越えて', 'trans- は「横切って・越えて」という意味です。'),
    'tri': ('tri-', '3つの', 'tri- は「3つの」という意味です。'),
    'uni': ('uni-', '1つの', 'uni- は「1つの」という意味です。'),
}

# Order of the 20 new prefixes (run1, run2, run3 order).
ORDER = ['co', 'de', 'en', 'ex', 'extra', 'mis', 'with',
         'inter', 'micro', 'mono', 'multi', 'non', 'post', 'pro',
         'semi', 'sub', 'tele', 'trans', 'tri', 'uni']

# Video-word replacements (run2/run3): old video word -> replacement,
# which is promoted from the prefix's added list.
REPLACE_VIDEO = {'post': ('poster', 'postgame'),
                 'trans': ('train', 'transfer')}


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
            else:
                entry[k] = v
    return entry


def main():
    data = json.loads((APP / 'data.json').read_text(encoding='utf-8'))
    assert data['meta']['version'] == '1.1.0'
    ref = json.loads((APP / 'tools' / 'data-v1.1.0.json').read_text(encoding='utf-8'))
    assert data['prefixes'] == ref['prefixes'], '3級 prefixes must be untouched in v1.1.0'

    # --- Gemini part files ---
    by_prefix = {}
    for pat in ('gemini-output-grade-pre2-expansion-run1-part*.md',
                'gemini-output-grade-pre2-expansion-run2-part*.md',
                'gemini-output-grade-pre2-expansion-run3-part*.md'):
        for obj in load_parts(str(APP / pat)):
            assert obj['prefix'] not in by_prefix, obj['prefix']
            by_prefix[obj['prefix']] = obj
    assert set(by_prefix) == set(ORDER), set(by_prefix) ^ set(ORDER)

    dropped, fixed, promoted = [], [], []
    new_prefixes = []
    pictos_needed = []
    for idx, suffix in enumerate(ORDER):
        obj = by_prefix[suffix]
        pid = f'pre2-{suffix}'
        nxt = f"pre2-{ORDER[idx + 1]}" if idx + 1 < len(ORDER) else None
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
                fixed.append(name)
            words.append(entry)
            return True

        if suffix in RUN1_VIDEO:
            label, meaning, statement, vwords = RUN1_VIDEO[suffix]
            for (word, m, parts, how, en, ja) in vwords:
                assert word not in seen
                seen.add(word)
                entry = {'word': word, 'meaning': m, 'parts': parts,
                         'how': how, 'picto': word, 'video': True,
                         'examples': [{'en': en, 'ja': ja}]}
                if word in RUN1_VIDEO_NOTES:
                    entry['note'] = RUN1_VIDEO_NOTES[word]
                words.append(entry)
            for w in obj['added']:
                if add_from_gemini(w, False):
                    pictos_needed.append(w['word'])
        else:
            label, meaning, statement = PRE2_META[suffix]
            # video words first (with replacement if flagged)
            video = list(obj['video'])
            if suffix in REPLACE_VIDEO:
                old, new = REPLACE_VIDEO[suffix]
                assert [w['word'] for w in video].count(old) == 1
                assert new not in [w['word'] for w in video]
                video = [w if w['word'] != old else
                         next(x for x in obj['added'] if x['word'] == new)
                         for w in video]
                dropped.append(f'{old} ({suffix}): NOT a {suffix}- word '
                               f'(replaced by {new} from added)')
                promoted.append(f'{new} ({suffix}): promoted added -> video')
            for w in video:
                if add_from_gemini(w, True):
                    pictos_needed.append(w['word'])
            # added words (the promoted video word is skipped here —
            # it was already added above; genuine duplicates go through
            # add_from_gemini so they are logged as dropped)
            promoted_words = {REPLACE_VIDEO[suffix][1]} \
                if suffix in REPLACE_VIDEO else set()
            for w in obj['added']:
                if w['word'] in promoted_words:
                    continue
                if add_from_gemini(w, False):
                    pictos_needed.append(w['word'])

        new_prefixes.append({
            'id': pid, 'label': label, 'meaning': meaning,
            'next': nxt, 'statement': statement,
            'words': words, 'picto': f'prefix-{pid}',
        })

    data['prefixes'].extend(new_prefixes)
    data['meta']['version'] = '1.2.0'
    data['meta']['gradeLabel'] = '英検3級・準2級'
    data['meta']['source'] = (
        '3級 v3 台本（2026-12-22 作成、Cambridge A2 Key リスト UCLES 2021＋'
        'CEFR-J Wordlist v1.5 で検証済み）＋3級拡張（Gemini v2 生成、'
        'オンライン辞書で検証済み。級レベルの検証は不要＝ユーザー決定 '
        '2026-12-22 18:17）＋準2級拡張（Gemini run1〜3 生成、オンライン'
        '辞書で検証済み。級レベルの検証は不要＝同じユーザー決定）。'
        '新しい単語・意味は作っていない。')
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
        'extrovert の別表記。')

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
    total_all = sum(len(p['words']) for p in data['prefixes'])
    print(f'TOTAL: {total_all} words in {len(data["prefixes"])} prefixes '
          f'(new {total_new}: video {total_video} + added {total_new - total_video})')
    print(f'DROPPED ({len(dropped)}):')
    for d in dropped:
        print(f'  - {d}')
    print(f'FIXED ({len(fixed)}): {", ".join(sorted(set(fixed)))}')
    print(f'PROMOTED: {promoted}')
    print(f'PICTOGRAMS NEEDED ({len(pictos_needed)} incl. run1 video words):')
    print('  ' + ' '.join(pictos_needed))


if __name__ == '__main__':
    main()
