#!/usr/bin/env python3
"""Build data.json v1.1.0 for Pictorary from the verified inputs.

Inputs:
  - Gemini v2 expansion (4 part files): added words per prefix.
  - Gemini v1 output (2 part files): missingExamples for 7 video words.
  - Current data.json v1.0.0: the 21 video words (NEVER changed) +
    prefix.examples (migrated to word.examples, then dropped).

Verification decisions (2026-12-22, online dictionaries consulted):
  DROPS (6 words + 1 duplicate):
    - downpayment (down-): one-word form is nonstandard; MW lists
      "down payment" (two words). Linguix: "Write it as two words".
    - downscale (down-): meaning "規模を縮小する" confusable with
      downsize "縮小する" as 4-choice quiz options.
    - downslope (down-): meaning "下り斜面" confusable with
      downhill "下り坂" as quiz options.
    - afire (a-): meaning "火がついて" confusable with ablaze
      "燃え上がって" as quiz options (Gemini flagged it too).
    - underclothes (under-): meaning "肌着・下着類" overlaps
      underwear "下着" (Gemini flagged it too).
    - centenary (cent-): meaning "100年祭" overlaps centennial
      "100周年" (Gemini flagged it too).
    - centurion (cent-): listed twice in the v2 file; keep the first.
  FIXES: see FIXES below (meanings normalised to the single meaning
  matching the example; decompositions corrected where wrong).
  KEPT with caveats (how=null, note in data):
    - afraid (a-): past participle of obsolete ME afray, from
      Anglo-French afrayer (etymonline). NOT the state prefix a-.
    - alone (a-): ME al-one, from all + one (MW). NOT the state
      prefix a-. Parts shown as a- + lone (surface split), how=null.
    - interval (inter-): inter- + vallum "rampart" (Oxford). Parts
      "val = 囲い・壁" are correct; how=null already.
    - intermission (inter-): Latin intermissio(n-), from intermittere
      (inter- + mittere "let go") (Oxford). Parts "mission = 送り出す
      こと" are a root gloss, same style as "gram = 書く"; how=null.
    - interlude (inter-): Medieval Latin interludium, inter- + ludus
      "a play" (etymonline). Parts "lude = 遊ぶ" are a root gloss;
      how=null.
    - centuple (cent-): real word (adj./verb), "a hundred times as
      great / to multiply by a hundred" (Collins/Dictionary.com).
      From Latin centum + -plex "-fold".
    - upside (up-): "a positive aspect" is the common modern sense
      (Oxford/MW). Meaning set to "良い面".
    - upstage (up-): "at or towards the back of the stage" (Oxford).
    - interchange (inter-): "a place where a road joins a major
      road" (Oxford). Japanese "立体交差" is correct.
    - centurion (cent-): Latin centurio, "head of a centuria (a group
      of one hundred)" (etymonline). Parts fixed to cent- + uria.

Output: data.json v1.1.0 (video 3 first, then added words, per prefix).
Also prints the pictogram list (added words + prefix-a) for the
pictogram build step.
"""
import json
import re
from pathlib import Path

APP = Path(__file__).resolve().parent.parent

DROPS = {'downpayment', 'downscale', 'downslope', 'afire',
         'underclothes', 'centenary'}

# word -> {field: new value} (applied on top of the v2 entry).
# 'example' is a full {en, ja} replacement.
FIXES = {
    'alone': {'parts': [{'t': 'a-', 'g': '〜の状態で'},
                        {'t': 'lone', 'g': 'ひとり'}],
              'how': None,
              'note': '語源は all＋one（すべて1つ）。厳密には状態の接頭辞 a- ではないが、a- で始まる状態の語として覚える。'},
    'centurion': {'parts': [{'t': 'cent-', 'g': '100'},
                            {'t': 'uria', 'g': '100人の部隊'}],
                  'how': '100人の部隊の長→百人隊長'},
    'centuple': {'how': '100の倍→100倍の',
                 'example': {'en': 'The seeds gave a centuple harvest.',
                             'ja': 'その種は100倍の収穫をもたらした。'}},
    'interface': {'meaning': 'インターフェース',
                  'example': {'en': 'The app has a simple interface.',
                              'ja': 'そのアプリのインターフェースはシンプルだ。'}},
    'interchange': {'how': '道路が互いにつながる場所→立体交差'},
    'underarm': {'example': {'en': 'Use underarm deodorant every morning.',
                             'ja': '毎朝わきの下用のデオドラントを使いなさい。'}},
    'upside': {'meaning': '良い面', 'how': '上の面→良い面'},
    'uplift': {'meaning': '持ち上げる', 'how': '上へ持ち上げる→持ち上げる',
               'example': {'en': 'A crane uplifted the heavy box.',
                           'ja': 'クレーンが重い箱を持ち上げた。'}},
    'percentage': {'meaning': '割合', 'how': '100あたりの割合→割合'},
    'undergo': {'meaning': '受ける'},
    'underdog': {'meaning': '弱者'},
    'progress': {'meaning': '進歩', 'how': '前に進む→進歩'},
    'promote': {'meaning': '昇進させる', 'how': '前へ動かす→昇進させる'},
    'protect': {'meaning': '守る', 'how': '前で覆う→守る'},
    'proceed': {'meaning': '進む', 'how': '前に行く→進む'},
    'profile': {'meaning': '横顔', 'how': '前に引く輪郭線→横顔'},
    'process': {'meaning': '過程', 'how': '前に進んでいくこと→過程'},
    'prospect': {'meaning': '眺め', 'how': '前を見る→眺め'},
    'upgrade': {'meaning': '格上げする'},
    'upbeat': {'meaning': '前向きな', 'how': '拍子が上向きの→前向きな'},
    'uprising': {'meaning': '反乱', 'how': '上へ立ち上がること→反乱'},
    'upkeep': {'meaning': '手入れ', 'how': '良い状態に保ち上げる→手入れ'},
    'upbringing': {'meaning': 'しつけ', 'how': '上へと育て上げること→しつけ'},
    'upstroke': {'meaning': '上向きの一筆'},
    'uptown': {'meaning': '山の手', 'how': '町の上（高台・中心部以外）→山の手'},
}


def load_v2_part(path):
    text = Path(path).read_text(encoding='utf-8')
    objs = []
    i = 0
    while True:
        m = re.search(r'\{\s*\n?"prefix":', text[i:])
        if not m:
            break
        start = i + m.start()
        depth = 0
        in_str = False
        esc = False
        j = start
        while j < len(text):
            c = text[j]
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
                        break
            j += 1
        objs.append(json.loads(text[start:j + 1]))
        i = j + 1
    return objs


def main():
    # --- v2 added words ---
    added = {}
    for part in ('gemini-output-grade3-expansion-v2-part1.md',
                 'gemini-output-grade3-expansion-v2-part2.md',
                 'gemini-output-grade3-expansion-v2-part3.md',
                 'gemini-output-grade3-expansion-v2-part4.md'):
        for obj in load_v2_part(APP / part):
            added.setdefault(obj['prefix'], []).extend(obj['added'])

    # --- v1 missingExamples (7 video words without an example) ---
    missing = {}
    for part in ('gemini-output-grade3-expansion-part1.md',
                 'gemini-output-grade3-expansion-part2.md'):
        text = (APP / part).read_text(encoding='utf-8')
        for m in re.finditer(
                r'"missingExamples":\s*\[(.*?)\]\s*,\s*"shortage"',
                text, re.S):
            for w in json.loads('[' + m.group(1) + ']'):
                missing[w['word']] = w['example']
    assert len(missing) == 7, f'expected 7 missing examples, got {len(missing)}: {sorted(missing)}'

    # --- current data ---
    data = json.loads((APP / 'data.json').read_text(encoding='utf-8'))
    assert data['meta']['version'] == '1.0.0'

    dropped = []
    fixed = []
    pictos_needed = []
    total_added = 0
    for p in data['prefixes']:
        pid = p['id']
        # migrate prefix.examples -> the matching video word
        ex_by_word = {e['word']: {'en': e['en'], 'ja': e['ja']}
                      for e in p.pop('examples')}
        words = []
        for w in p['words']:
            # video words: unchanged word/meaning/parts/how/picto
            ex = []
            if w['word'] in ex_by_word:
                ex.append(ex_by_word[w['word']])
            if w['word'] in missing:
                ex.append(missing[w['word']])
            assert len(ex) == 1, f"{w['word']}: expected 1 example, got {len(ex)}"
            words.append({'word': w['word'], 'meaning': w['meaning'],
                          'parts': w['parts'], 'how': w['how'],
                          'picto': w['picto'], 'video': True,
                          'examples': ex})
        # added words
        seen = set()
        for w in added[pid]:
            name = w['word']
            if name in seen:
                dropped.append(f'{name} ({pid}): duplicate in v2 file')
                continue
            seen.add(name)
            if name in DROPS:
                dropped.append(f'{name} ({pid}): dropped (see header)')
                continue
            entry = {'word': name, 'meaning': w['meaning'],
                     'parts': w['parts'], 'how': w['how'],
                     'picto': name,
                     'examples': [w['example']]}
            if w.get('note'):
                entry['note'] = w['note']
            if name in FIXES:
                for k, v in FIXES[name].items():
                    # FIXES uses the singular 'example' key; the entry
                    # stores examples as a list under 'examples'.
                    if k == 'example':
                        entry['examples'] = [v]
                    else:
                        entry[k] = v
                fixed.append(name)
            words.append(entry)
            pictos_needed.append(name)
            total_added += 1
        p['words'] = words
        p['picto'] = f'prefix-{pid}'
        total_added += 0

    data['meta']['version'] = '1.1.0'
    data['meta']['source'] = (
        '3級 v3 台本（2026-12-22 作成、Cambridge A2 Key リスト UCLES 2021＋'
        'CEFR-J Wordlist v1.5 で検証済み）＋3級拡張（Gemini v2 生成、'
        'オンライン辞書で検証済み。級レベルの検証は不要＝ユーザー決定 '
        '2026-12-22 18:17）。新しい単語・意味は作っていない。')
    data['meta']['verifyNote'] = (
        '条件付きの語がある：download・upload は Cambridge のみ、underline は'
        '字義のみ・出典1件、upset は弱い例。internet は CEFR-J 未収載、'
        'interview は CEFR-J 名詞 A1・A2 Key 未収載で食い違いあり。これらの語'
        'の級はアプリ内で断定しない。understand は分解と意味の橋渡しが直接で'
        'はないため、橋渡しの文言を置かない（動画の decomp_still_nobridge と'
        '同じ扱い）。追加語のうち afraid・alone は語源的には状態の接頭辞 a- '
        'ではない（afraid は古フランス語由来の過去分詞、alone は all＋one）が、'
        'a- で始まる状態の語として収録し、how は付けていない。downpayment'
        '（2語が標準）、downscale・downslope・afire・underclothes・'
        'centenary（クイズの選択肢と意味が紛らわしい）は不採用。centurion は'
        '重複を除去。')

    (APP / 'data.json').write_text(
        json.dumps(data, ensure_ascii=False, separators=(',', ':')),
        encoding='utf-8')

    print('== per-prefix word counts ==')
    total = 0
    for p in data['prefixes']:
        n_video = sum(1 for w in p['words'] if w.get('video'))
        print(f"  {p['id']}: {len(p['words'])} words "
              f"(video {n_video} + added {len(p['words']) - n_video})")
        total += len(p['words'])
    print(f'TOTAL words: {total} (video 21 + added {total_added})')
    print(f'DROPPED ({len(dropped)}):')
    for d in dropped:
        print(f'  - {d}')
    print(f'FIXED ({len(fixed)}): {", ".join(sorted(fixed))}')
    print(f'PICTOGRAMS NEEDED ({len(pictos_needed)} added words + prefix-a):')
    print('  ' + ' '.join(pictos_needed))


if __name__ == '__main__':
    main()
