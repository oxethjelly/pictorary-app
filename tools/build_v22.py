#!/usr/bin/env python3
"""Build data.json v1.18.0 for Pictorary: add the 39 Batch 8 packs
(roots series + Batch 1 prefixes + root Shorts).

Inputs:
  - Current data.json v1.17.0 + P1 audit fixes (13 words, uncommitted
    in the working tree): 100 prefixes + 52 suffixes, 2925 words.
    They are copied VERBATIM — verify_data checks them byte-identical
    to tools/data-v1.17.0-p1.json (snapshot taken before this build).
  - tools/batch8-run1..7-clean.json (already extracted + verified):
    719 words (video 99 + added 620) after coordinator cross-pack
    dedup (9 words) and meaning fixes (see tools/batch8-decisions.md).
  - tools/batch8-decisions.md — AUTHORITATIVE. DROPS / FIXES / KEPT
    were already applied in the clean JSONs by the verification
    subagents + the coordinator dedup/meaning fixes; this script only
    converts the clean JSON shape to the data.json shape, applies the
    coordinator promotions, and asserts the decisions doc's counts +
    video lists.

Batch 8 decisions (2026-12-27, dictionaries consulted + CEFR-J levels;
every dropped/fixed word is reported in tools/batch8-decisions.md and
the per-run decisions docs):
  DROPS: 137 words across the 7 runs (see decisions doc) + 9 cross-pack
    added-side removals (review, preview, aqueduct, prescribe,
    manuscript, dismiss, unequal, predict, report).
  KEPT AS VIDEO DESPITE data.json DUPLICATION (brief/task instruction):
    transport (pre2-trans), export (pre2-ex), project (pro),
    dictionary (pre2plus-ary video), benevolence (pre2plus-bene added).
  PROMOTIONS (coordinator decision, Batch 6/7 precedent): 18 packs had
    fewer than 3 video words after drops; one or two added words each
    are promoted so every pack has 3 video words (see PROMOTIONS).
  8F grades: ["g3", "pre2"] on every word (brief: pack grade is
    3級・準2級). 8A/8G ["pre2"], 8B/8D/8E ["pre1"], 8C ["g2"].
  8C scrib video follows the extraction JSON (inscription /
    prescription / transcript), NOT the state file's
    describe / script / inscription (state file is wrong; correct it).
  NO stars field on the new packs (v1.6.0 removed the star system).

Output: data.json v1.18.0 (video words first, then added, per pack).
Corpus fields (level/freqRank/freqBand) are added afterwards by
tools/enrich_corpus_v22.py — this script does NOT set them (nulls).

Naming note: the pictogram modules for this batch are
tools/picto_v22_run1..7.py; the build / enrich / verify scripts for
this batch are v22.
"""
import json
import re
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent

# pack -> (label, meaning, statement, grade). Meanings from the briefs.
META = {
    'vis': ('vis-', '見る', 'vis- は「見る」という意味です。', 'pre2'),
    'phon': ('phon-', '音・声', 'phon- は「音・声」という意味です。', 'pre2'),
    'aqua': ('aqua-', '水', 'aqua- は「水」という意味です。', 'pre2'),
    'audi': ('audi-', '聞く', 'audi- は「聞く」という意味です。', 'pre2'),
    'sci': ('sci-', '知る', 'sci- は「知る」という意味です。', 'pre2'),
    'techn': ('techn-', '技術・技芸', 'techn- は「技術・技芸」という意味です。', 'pre2'),
    'chron': ('chron-', '時間', 'chron- は「時間」という意味です。', 'pre1'),
    'psych': ('psych-', '心・魂', 'psych- は「心・魂」という意味です。', 'pre1'),
    'mort': ('mort-', '死', 'mort- は「死」という意味です。', 'pre1'),
    'cred': ('cred-', '信じる', 'cred- は「信じる」という意味です。', 'pre1'),
    'spir': ('spir-', '息をする・呼吸する', 'spir- は「息をする・呼吸する」という意味です。', 'pre1'),
    'tract': ('tract-', '引く・引っ張る', 'tract- は「引く・引っ張る」という意味です。', 'pre1'),
    'viv': ('viv-', '生きる', 'viv- は「生きる」という意味です。', 'g2'),
    'scrib': ('scrib-', '書く', 'scrib- は「書く」という意味です。', 'g2'),
    'duc': ('duc-', '導く', 'duc- は「導く」という意味です。', 'g2'),
    'mit': ('mit-', '送る', 'mit- は「送る」という意味です。', 'g2'),
    'flu': ('flu-', '流れる', 'flu- は「流れる」という意味です。', 'g2'),
    'gen': ('gen-', '生む', 'gen- は「生む」という意味です。', 'g2'),
    'manu': ('manu-', '手', 'manu- は「手」という意味です。', 'pre1'),
    'struct': ('struct-', '建てる', 'struct- は「建てる」という意味です。', 'pre1'),
    'rupt': ('rupt-', '壊す', 'rupt- は「壊す」という意味です。', 'pre1'),
    'sens': ('sens-', '感じる', 'sens- は「感じる」という意味です。', 'pre1'),
    'nov': ('nov-', '新しい', 'nov- は「新しい」という意味です。', 'pre1'),
    'vol': ('vol-', '望む', 'vol- は「望む」という意味です。', 'pre1'),
    'liber': ('liber-', '自由', 'liber- は「自由」という意味です。', 'pre1'),
    'migr': ('migr-', '移る', 'migr- は「移る」という意味です。', 'pre1'),
    'equi': ('equi-', '等しい', 'equi- は「等しい」という意味です。', 'pre1'),
    'lev': ('lev-', '持ち上げる', 'lev- は「持ち上げる」という意味です。', 'pre1'),
    'vor': ('vor-', '食べる', 'vor- は「食べる」という意味です。', 'pre1'),
    'luc': ('luc-', '光', 'luc- は「光」という意味です。', 'pre1'),
    'pre': ('pre-', '前に', 'pre- は「前に」という意味です。', None),
    'un': ('un-', '〜でない', 'un- は「〜でない」という意味です。', None),
    're': ('re-', '再び／後ろへ', 're- は「再び／後ろへ」という意味です。', None),
    'dis': ('dis-', '反対・否定', 'dis- は「反対・否定」という意味です。', None),
    'over': ('over-', '越えて／上に', 'over- は「越えて／上に」という意味です。', None),
    'spect': ('spect-', '見る', 'spect- は「見る」という意味です。', 'pre2'),
    'dict': ('dict-', '言う', 'dict- は「言う」という意味です。', 'pre2'),
    'ject': ('ject-', '投げる', 'ject- は「投げる」という意味です。', 'pre2'),
    'port': ('port-', '運ぶ', 'port- は「運ぶ」という意味です。', 'pre2'),
}

# Order of the 39 new prefix packs (run order 8A -> 8B -> 8C -> 8D ->
# 8E -> 8F -> 8G). One Batch 8 chain; socio.next stays null.
ORDER = ['vis', 'phon', 'aqua', 'audi', 'sci', 'techn',
         'chron', 'psych', 'mort', 'cred', 'spir', 'tract',
         'viv', 'scrib', 'duc', 'mit', 'flu', 'gen',
         'manu', 'struct', 'rupt', 'sens', 'nov', 'vol',
         'liber', 'migr', 'equi', 'lev', 'vor', 'luc',
         'pre', 'un', 're', 'dis', 'over',
         'spect', 'dict', 'ject', 'port']

# Grades per pack (8F packs carry both g3 and pre2).
GRADES = {p: [META[p][3]] for p in ORDER}
for p in ('pre', 'un', 're', 'dis', 'over'):
    GRADES[p] = ['g3', 'pre2']

# Expected final counts per pack (video + added), per the decisions doc.
EXPECTED_COUNTS = {
    'vis': 14, 'phon': 16, 'aqua': 17, 'audi': 17, 'sci': 16,
    'techn': 17, 'chron': 17, 'psych': 20, 'mort': 19, 'cred': 21,
    'spir': 21, 'tract': 20, 'viv': 20, 'scrib': 18, 'duc': 14,
    'mit': 14, 'flu': 21, 'gen': 20, 'manu': 19, 'struct': 19,
    'rupt': 20, 'sens': 18, 'nov': 20, 'vol': 13, 'liber': 16,
    'migr': 20, 'equi': 17, 'lev': 22, 'vor': 18, 'luc': 23,
    'pre': 21, 'un': 23, 're': 22, 'dis': 23, 'over': 23,
    'spect': 17, 'dict': 11, 'ject': 13, 'port': 19}
# Expected final video words per pack (promoted word(s) last).
EXPECTED_VIDEO = {
    'vis': ['visit', 'view', 'vision'],
    'phon': ['headphones', 'telephone', 'earphone'],
    'aqua': ['aquarium', 'aquatic', 'aqueduct'],
    'audi': ['audio', 'audit', 'audition'],
    'sci': ['conscience', 'conscious', 'consciousness'],
    'techn': ['technological', 'technically', 'technique'],
    'chron': ['chronic', 'chronology', 'synchronous'],
    'psych': ['psychic', 'psychiatrist', 'psychiatry'],
    'mort': ['mortal', 'mortgage', 'immortality'],
    'cred': ['credible', 'credulous', 'credential'],
    'spir': ['respiratory', 'conspire', 'perspire'],
    'tract': ['tractor', 'contract', 'distract'],
    'viv': ['vivid', 'vital', 'revive'],
    'scrib': ['inscription', 'prescription', 'transcript'],
    'duc': ['conduct', 'reduce', 'reduction'],
    'mit': ['mission', 'admission', 'permission'],
    'flu': ['fluent', 'influence', 'fluid'],
    'gen': ['generate', 'gene', 'generation'],
    'manu': ['manipulate', 'manufacture', 'manuscript'],
    'struct': ['destruction', 'instruct', 'structure'],
    'rupt': ['corrupt', 'disrupt', 'erupt'],
    'sens': ['consensus', 'sense', 'sensible'],
    'nov': ['innovation', 'novel', 'renovate'],
    'vol': ['benevolence', 'volition', 'involuntary'],
    'liber': ['liberal', 'liberation', 'liberate'],
    'migr': ['migrate', 'migration', 'emigrate'],
    'equi': ['equal', 'equivalent', 'equation'],
    'lev': ['elevate', 'elevator', 'relevant'],
    'vor': ['carnivore', 'herbivore', 'devour'],
    'luc': ['lucid', 'illuminate', 'luminous'],
    'pre': ['preview', 'prepare', 'previous'],
    'un': ['unhappy', 'unlucky', 'uncommon'],
    're': ['return', 'repeat', 'review'],
    'dis': ['disagree', 'disappear', 'dishonest'],
    'over': ['overcome', 'overlook', 'overnight'],
    'spect': ['inspect', 'expect', 'respect'],
    'dict': ['predict', 'dictionary', 'dictate'],
    'ject': ['project', 'reject', 'inject'],
    'port': ['transport', 'import', 'export'],
}

# (prefix, word, reason, conditional-note or None)
# Reason names the dropped video word (or the drop cause) the promotion
# replaces, following the Batch 6/7 promotion precedent.
PROMOTIONS = [
    ('vis', 'vision', 'visible が data.json の suf-ive と重複のため',
     'CEFR-J B1。'),
    ('phon', 'telephone', 'microphone が data.json と重複のため',
     'CEFR-J A1。'),
    ('phon', 'earphone', 'symphony が data.json と重複のため',
     '条件付き（CEFR-J 未収録のため級レベルとしては条件付き。辞書確認済み。級の再確認は動画制作時に行う）。'),
    ('audi', 'audition', 'audible が data.json と重複のため',
     'CEFR-J B2。'),
    ('sci', 'conscious', 'scientist が data.json と重複のため',
     'CEFR-J B1。'),
    ('sci', 'consciousness', 'scientific が data.json と重複のため',
     'CEFR-J B2。'),
    ('techn', 'technique', 'technician が data.json と重複のため',
     'CEFR-J B1。'),
    ('chron', 'synchronous', 'synchronize が data.json の grade2-syn と重複のため',
     '条件付き（CEFR-J 未収録のため級レベルとしては条件付き。辞書確認済み。級の再確認は動画制作時に行う）。'),
    ('psych', 'psychiatry', 'psychology が data.json の grade2-ology と重複のため',
     '条件付き（CEFR-J 未収録のため級レベルとしては条件付き。辞書確認済み。級の再確認は動画制作時に行う）。'),
    ('mort', 'immortality', 'immortal が data.json の grade2-in と重複のため',
     'CEFR-J B2。'),
    ('duc', 'reduction', 'educate が data.json の suf-ate と重複のため',
     'CEFR-J B1。'),
    ('mit', 'admission', 'transmit が data.json の pre2-trans と重複のため',
     'CEFR-J B1。'),
    ('mit', 'permission', 'permit が data.json の pre2plus-per と重複のため',
     '条件付き（CEFR-J A2 のため準1級レベルとしては条件付き。級の再確認は動画制作時に行う）。'),
    ('gen', 'generation', 'generous が data.json の suf-ous と重複のため',
     'CEFR-J A2。'),
    ('vol', 'volition', 'voluntary が data.json の pre2plus-ary と重複のため',
     '条件付き（CEFR-J 未収録のため級レベルとしては条件付き。辞書確認済み。級の再確認は動画制作時に行う）。'),
    ('vol', 'involuntary', 'malevolent が data.json の pre2plus-mal と重複のため',
     '条件付き（CEFR-J 未収録のため級レベルとしては条件付き。辞書確認済み。級の再確認は動画制作時に行う）。'),
    ('liber', 'liberate', 'deliberate は lībra「天秤」由来で liber- ではないため',
     'CEFR-J B1。'),
    ('vor', 'devour', 'omnivore が data.json と重複のため',
     '条件付き（CEFR-J 未収録のため級レベルとしては条件付き。辞書確認済み。級の再確認は動画制作時に行う）。'),
]

# Video words kept although they already exist in data.json
# (brief/task instruction — see tools/batch8-decisions.md).
ALLOWED_EXISTING = {'transport', 'export', 'project', 'dictionary',
                    'benevolence'}


def strip_paren(t):
    """Remove parenthesised segments: 'decorat(e)' -> 'decorat'."""
    return re.sub(r'\([^)]*\)', '', t)


def picto_name(word):
    """Picto filename base: spaces become hyphens. Case is preserved."""
    return word.replace(' ', '-')


def clean_entry_to_word(w, video=False):
    entry = {'word': w['word'], 'meaning': w['meaning'],
             'parts': [{'t': strip_paren(p['t']), 'g': p['g']}
                       for p in w['parts']],
             'how': (None if w.get('how') in (None, 'null') else w.get('how')),
             'picto': picto_name(w['word']),
             'examples': [w['example']],
             'level': None, 'freqRank': None, 'freqBand': None,
             'grades': list(w['grades'])}
    if video:
        entry['video'] = True
        entry['videoGrades'] = list(w['videoGrades'])
    if w.get('note'):
        entry['note'] = w['note']
    return entry


def main():
    data = json.loads((APP / 'data.json').read_text(encoding='utf-8'))
    assert data['meta']['version'] == '1.17.0', data['meta']['version']
    ref = json.loads((APP / 'tools' / 'data-v1.17.0-p1.json').read_text(encoding='utf-8'))
    assert data['prefixes'] == ref['prefixes'], '100 prefixes must be untouched in v1.17.0-p1'
    assert data['suffixes'] == ref['suffixes'], '52 suffixes must be untouched in v1.17.0-p1'
    assert data['prefixes'][-1]['id'] == 'socio'
    assert data['prefixes'][-1]['next'] is None, 'socio.next must be null in v1.17.0-p1'

    # --- Batch 8 clean JSONs ---
    by_prefix = {}
    for fn in ('batch8-run1-clean.json', 'batch8-run2-clean.json',
               'batch8-run3-clean.json', 'batch8-run4-clean.json',
               'batch8-run5-clean.json', 'batch8-run6-clean.json',
               'batch8-run7-clean.json'):
        for obj in json.loads((APP / 'tools' / fn).read_text(encoding='utf-8')):
            assert obj['prefix'] not in by_prefix, obj['prefix']
            by_prefix[obj['prefix']] = obj
    assert set(by_prefix) == set(ORDER), set(by_prefix) ^ set(ORDER)

    # --- coordinator promotions: added -> video (Batch 6/7 precedent) ---
    for prefix, word, reason, cond_note in PROMOTIONS:
        obj = by_prefix[prefix]
        assert word not in [w['word'] for w in obj['video']], \
            f'{prefix}/{word}: already a video word'
        promoted = [w for w in obj['added'] if w['word'] == word]
        assert len(promoted) == 1, f'{prefix}/{word}: must be in added'
        obj['added'] = [w for w in obj['added'] if w['word'] != word]
        promoted = dict(promoted[0])
        promo_note = (f'コーディネーター決定：{reason}、added から昇格'
                      f'（Batch 6・7 の historian・astronomy 昇格と同じ型）。')
        note = (promoted.get('note') or '')
        note = (note + ' ' if note else '') + promo_note + ' ' + cond_note
        promoted['note'] = note
        promoted['videoGrades'] = list(GRADES[prefix])
        obj['video'] = obj['video'] + [promoted]

    # No overlap with existing data.json words, except the 5 whitelisted
    # video words (verification already checked this; re-assert here so
    # the build cannot reintroduce one).
    existing = {w['word'] for p in data['prefixes'] + data['suffixes']
                for w in p['words']}
    new_prefixes = []
    pictos_needed = []
    for idx, prefix in enumerate(ORDER):
        obj = by_prefix[prefix]
        pid = prefix
        nxt = ORDER[idx + 1] if idx + 1 < len(ORDER) else None
        words = []
        seen = set()
        for w in list(obj['video']) + list(obj['added']):
            video = w in obj['video']
            assert w['word'] not in seen, \
                f"{prefix}/{w['word']}: duplicate in clean JSON"
            if w['word'] in existing:
                assert w['word'] in ALLOWED_EXISTING and video, \
                    f"{prefix}/{w['word']}: already in data.json"
            assert w.get('grades') == GRADES[prefix], \
                f"{prefix}/{w['word']}: grades != {GRADES[prefix]}"
            if video:
                assert w.get('videoGrades') == GRADES[prefix], \
                    f"{prefix}/{w['word']}: videoGrades != {GRADES[prefix]}"
            else:
                assert 'videoGrades' not in w, \
                    f"{prefix}/{w['word']}: added word carries videoGrades"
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

        label, meaning, statement, _grade = META[prefix]
        new_prefixes.append({
            'id': pid, 'label': label, 'meaning': meaning,
            'next': nxt, 'statement': statement,
            'words': words, 'picto': f'prefix-{pid}',
            'kind': 'prefix',
        })

    # Append the new Batch 8 chain after the existing socio (whose next
    # stays null: the Batch 8 chain is separate, like the g1 chain).
    data['prefixes'].extend(new_prefixes)
    data['meta']['version'] = '1.18.0'
    data['meta']['source'] = (
        data['meta']['source']
        + '＋語根シリーズ・バッチ1・語根ショート拡張（Gemini run1〜7 生成、'
        'オンライン辞書＋CEFR-J で検証済み。動画語は Gemini 選定・台本固定の'
        '39語根・接頭辞。transport・export・project・dictionary・'
        'benevolence は既存語と重なるがブリーフ指定により video として残す。'
        'deliberate は lībra「天秤」由来で liber- ではないため、'
        'subjugate は jug- 由来で ject- ではないため、divide は vis- の語'
        'ではないため、morgue・spiraled・entracte・migraine・equip・'
        'savory・divorce・flavor・mandarin・mansion・novena・regenerate・'
        'volution・revolt・volume・voluminous・voluble は語根が違うため、'
        'monochrome・geoduck 型の誤語源・造語・固有名詞・複数形・句は不採用。'
        '条件付き video 語は note に残し、級の再確認は動画制作時に行う）。')
    data['meta']['verifyNote'] = (
        data['meta']['verifyNote']
        + '語根シリーズ・バッチ1・語根ショート：video が2語以下になった'
        '12パックは added から昇格（vis vision・phon telephone・'
        'earphone・audi audition・sci conscious・consciousness・techn '
        'technique・chron synchronous・psych psychiatry・mort '
        'immortality・duc reduction・mit admission・permission・gen '
        'generation・vol volition・involuntary・liber liberate・vor '
        'devour）。transport・export・project・dictionary・benevolence '
        'は既存語と重なるがブリーフ指定により video として残す。'
        'scrib- video は抽出 JSON（inscription・prescription・'
        'transcript）を正とした（状態ファイルの describe・script・'
        'inscription は誤り）。パック間重複 9語は added 側を除去'
        '（review・preview・aqueduct・prescribe・manuscript・dismiss・'
        'unequal・predict・report）。条件付き video 語は note に残し、'
        '級の再確認は動画制作時に行う。')

    (APP / 'data.json').write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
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
    print(f'PICTOGRAMS NEEDED ({len(pictos_needed)} word pictos + 39 thumbnails):')
    print('  ' + ' '.join(pictos_needed))


if __name__ == '__main__':
    main()
