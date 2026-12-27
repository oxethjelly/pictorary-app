#!/usr/bin/env python3
"""Build ~/workspace/pictogram-vocab-app/word-videos.json (v1.0.0).

Sources (file cross-check only, no browser/Gemini):
- Pictorary data.json v1.18.0 (read-only; never modified)
- ~/workspace/goals/youtube/files/ metadata (*-metadata-v*.md)
- ~/memory/topics/wife-channel-*.md (publication status / URLs)
- ~/workspace/goals/youtube/work/prefix-long-system/words/*.json + produce_*.py
Order per word: short -> prefix long -> compilation long.
"""
import json

DATA = '/home/hatch/workspace/pictogram-vocab-app/data.json'
OUT = '/home/hatch/workspace/pictogram-vocab-app/word-videos.json'

d = json.load(open(DATA))
all_words = {}
pack_video = {}   # (pack_id, grade) -> [video words]
for sec in ('prefixes', 'suffixes'):
    for p in d[sec]:
        for w in p['words']:
            all_words[w['word']] = (p['id'], w.get('video'), w.get('videoGrades'))
            if w.get('video'):
                for g in (w.get('videoGrades') or []):
                    pack_video.setdefault((p['id'], g), []).append(w['word'])

# (videoId, type, title, [words], pack, grade) for cross-check of shorts
VIDEOS = [
    # ---- prefix Shorts (public) ----
    ("_lRhsTEcefA", "short", "adopt／adapt｜英検2級単語3語まとめて",
     ["adopt", "adapt", "option"], "pre2plus-ad", "pre2plus"),
    ("DfV8ozdwHdg", "short", "re-＝もう一度｜英検2級単語3語まとめて",
     ["return", "repeat", "review"], "re", "pre2"),
    ("txbTAXZZJy4", "short", "un-＝〜でない｜英検2級単語3語まとめて",
     ["unhappy", "unlucky", "uncommon"], "un", "pre2"),
    ("X2kW120Qq98", "short", "pre-＝前に｜英検2級単語3語まとめて",
     ["preview", "prepare", "previous"], "pre", "pre2"),
    ("iYzmZDJGgso", "short", "mis-＝誤って・間違って｜英検2級単語3語まとめて",
     ["misunderstand", "mistake", "mislead"], "pre2-mis", "pre2"),
    ("3mdaTN7BVoM", "short", "spect＝見る｜英検2級単語3語まとめて",
     ["inspect", "expect", "respect"], "spect", "pre2"),
    ("-jAuHCHXams", "short", "dict＝言う｜英検2級・準1級単語3語まとめて",
     ["predict", "dictionary", "dictate"], "dict", "pre2"),
    ("wsOtYadZ_jA", "short", "port＝運ぶ｜英検2級単語3語まとめて",
     ["transport", "import", "export"], "port", "pre2"),
    ("XY_FGOaFJkY", "short", "ject＝投げる｜英検2級単語3語まとめて",
     ["project", "reject", "inject"], "ject", "pre2"),
    ("upnjoor1GPA", "short", "接頭辞 photo-｜分解して覚える準2級プラスの単語",
     ["photography", "photocopy", "photographer"], "pre2plus-photo", "pre2plus"),
    ("xzKhn1JaItA", "short", "接頭辞 fore-｜分解して覚える準1級の単語",
     ["foresee", "foreshadow", "forecast"], "pre1-fore", "pre1"),
    ("2ZNYsq17cBI", "short", "接頭辞 bio-｜分解して覚える準1級の単語",
     ["biodiversity", "biodegradable", "biomimicry"], "pre1-bio", "pre1"),
    ("COr_Gi8NyUI", "short", "接頭辞 be-｜分解して覚える準1級の単語",
     ["bewilder", "belittle", "befriend"], "pre1-be", "pre1"),
    ("pRl2B_L5lRU", "short", "epi-＝上に｜英検2級単語3語まとめて",
     ["epicenter", "epidemic", "episode"], "grade2-epi", "g2"),
    ("rKI3b4YBMng", "short", "接頭辞 bene-｜分解して覚える準2級プラスの単語",
     ["benefit", "beneficial", "benevolent"], "pre2plus-bene", "pre2plus"),
    ("DfxuB-NRhBM", "short", "接尾辞 -less｜分解して覚える3級の単語",
     ["careless", "useless", "endless"], "suf-less", "g3"),
    # 12/27 five: para- v2 confirmed public; ambi/ab/non/-ful scheduled in
    # Studio 2026-12-25, slots passed, no cancellation recorded (public
    # status NOT directly confirmed on the public page — verify in Studio).
    ("zwAUjPpZ1Ac", "short", "ambi-＝両方｜英検準1級単語3語まとめて",
     ["ambiguous", "ambivalent", "ambiguity"], "pre1-ambi", "pre1"),
    ("lzPYPufbqcg", "short", "para-＝そばに／防ぐ｜英検2級単語3語まとめて",
     ["parachute", "paragraph", "parallel"], "grade2-para", "g2"),
    ("dSTNXe-EnJs", "short", "ab-＝離れて｜英検準2級プラス単語3語まとめて",
     ["abnormal", "absorb", "abstract"], "pre2plus-ab", "pre2plus"),
    ("VJd2XioqtL0", "short", "non-＝〜でない｜英検準2級単語3語まとめて",
     ["nonsense", "nonprofit", "nonstop"], "pre2-non", "pre2"),
    ("ALC3K-EuHMI", "short", "-ful＝〜に満ちた｜英検3級単語3語まとめて",
     ["helpful", "careful", "beautiful"], "suf-ful", "g3"),
    # ---- bonus Short (scheduled, URL confirmed) ----
    ("gKvyagQgyTM", "short", "緊張は心を絞めるもの｜共通テスト前夜の3語",
     ["encourage", "confidence", "anxiety"], None, None),
    # ---- prefix longs (current URLs only; old v1s deleted) ----
    ("9dPQjCBb9aA", "long", "接頭辞マスター｜spect 24語聞き流し（再投稿）",
     ['inspect', 'suspect', 'prospect', 'respect', 'perspective', 'aspect',
      'spectator', 'spectacle', 'spectacular', 'spectrum', 'speculate',
      'expect', 'expectation', 'inspector', 'inspection', 'suspicious',
      'prospective', 'retrospective', 'respectful', 'respectable',
      'disrespect', 'unexpected', 'introspection', 'circumspect'], None, None),
    ("4S-SXjTcLfA", "long", "with-・contra-・counter-｜37語聞き流し（再投稿）",
     ['within', 'withhold', 'withdraw', 'withstand', 'withdrawable',
      'withdrawal', 'withholding', 'without', 'withdrawn', 'withholder',
      'withstander', 'withdrawer',
      'contrast', 'contrary', 'controversial', 'contraband', 'contrabass',
      'contraception', 'contraceptive', 'contradict', 'contradiction',
      'contradictory', 'contraindicate', 'contralto', 'contravene',
      'contravention',
      'counterattack', 'counterpart', 'counterbalance', 'counterclaim',
      'counterclockwise', 'counterculture', 'counterfeit', 'countermeasure',
      'counteroffer', 'counterproductive', 'counterweight'], None, None),
    ("jXcqtYZIr68", "long", "100年も100分の1もcent-｜20語聞き流し（再投稿）",
     ['century', 'centimeter', 'percent', 'cent', 'centipede', 'centennial',
      'centigrade', 'centigram', 'centiliter', 'centurion', 'percentage',
      'percentile', 'bicentennial', 'tricentennial', 'centuple', 'centenary',
      'centisecond', 'sesquicentennial', 'centipedal', 'cental'], None, None),
    ("--vCIYaXnkM", "long", "低血圧も偽善もhypo-｜22語聞き流し（再投稿）",
     ['hypothermia', 'hypoglycemia', 'hypotension', 'hypodermic',
      'hypoallergenic', 'hypothesis', 'hypothetical', 'hypoxia',
      'hypothyroid', 'hypocenter', 'hypoactive', 'hypocrisy', 'hypocrite',
      'hypotenuse', 'hypochondria', 'hypothalamus', 'hypoglycemic',
      'hypotensive', 'hypothermic', 'hypomania', 'hypochondriac',
      'hypothyroidism'], None, None),
    ("V_90QcQqza0", "long", "写真も光合成もphoto-｜21語聞き流し",
     ['photography', 'photocopy', 'photocathode', 'photochemical',
      'photodiode', 'photoelectric', 'photogenic', 'photograph',
      'photographer', 'photographic', 'photolithography',
      'photoluminescence', 'photometer', 'photomicrograph', 'photomontage',
      'photoperiod', 'photoreceptor', 'photosphere', 'photosynthesis',
      'phototropism', 'photovoltaic'], None, None),
    # ---- compilation longs (vertical 1080x1920 long-form; type "long".
    # Chapter word lists = the source Short version used in the build:
    # 3級 v2 <- v3 Shorts (all 3-word); 準2級 v2 <- v2 Shorts;
    # 準2級プラス v2 <- v2 Shorts; 準1級 v2 <- v3 Shorts (arch/be/bio/di/fore 2-word). ----
    ("1OzZaUSh09A", "long", "英検3級 接頭辞まとめ｜7つの接頭辞を1本で覚える",
     ['international', 'internet', 'interview',
      'downtown', 'downstairs', 'download',
      'asleep', 'awake', 'alive',
      'understand', 'underground', 'underline',
      'program', 'project', 'produce',
      'century', 'centimeter', 'percent',
      'upstairs', 'upload', 'upset'], None, None),
    ("-yDu9_84U9M", "long", "英検準2級 接頭辞まとめ｜7つの接頭辞を1本で覚える",
     ['within', 'withhold',
      'misunderstand', 'mistake', 'mislead',
      'confirm', 'compare', 'coworker',
      'decrease', 'destroy', 'depart',
      'encourage', 'envelope',
      'express', 'export', 'exchange',
      'extra', 'extra-large'], None, None),
    ("EdM46J_TtU8", "long", "英検準2級プラス 接頭辞まとめ｜5つの接頭辞を1本で覚える",
     ['photography', 'photocopy',
      'abnormal', 'absorb', 'abstract',
      'adopt', 'adjust', 'adapt',
      'benefit', 'beneficial',
      'contrast', 'contrary', 'controversial'], None, None),
    ("QfMUEtvngtw", "long", "英検準1級 接頭辞まとめ｜7つの接頭辞を1本で覚える",
     ['ambiguous', 'ambivalent', 'ambiguity',
      'architectural', 'archipelago',
      'bewilder', 'belittle',
      'biodiversity', 'biodegradable',
      'catastrophe', 'catalogue', 'catalyst',
      'dilemma', 'dichotomy',
      'foresee', 'foreshadow'], None, None),
]

missing = []       # video words not in data.json
mismatch = []      # short words != data.json (pack, grade) videoWords
video_flag_off = []  # mapped word whose data.json video flag is not true
words_map = {}
order = {"short": 0, "long": 1}
for vid, typ, title, words, pack, grade in VIDEOS:
    if pack and typ == "short":
        dvw = pack_video.get((pack, grade), [])
        if sorted(dvw) != sorted(words):
            mismatch.append((vid, pack, grade, words, dvw))
    for w in words:
        if w not in all_words:
            missing.append((vid, w))
            continue
        pid, vflag, vgrades = all_words[w]
        if not vflag:
            video_flag_off.append((w, vid, pid))
        entry = {"id": vid, "type": typ, "title": title}
        # Compilation longs are vertical 1080x1920 videos (ffprobe-verified
        # 2026-12-27); the app shows them in a 9:16 frame like Shorts.
        if typ == "long" and "まとめ" in title:
            entry["vertical"] = True
        words_map.setdefault(w, []).append(entry)

# order: short -> prefix long -> compilation long. Within same type keep
# insertion order (shorts listed first, then prefix longs, then compilations).
# Distinguish prefix longs from compilation longs by title containing 'まとめ'.
def sort_key(e):
    t = e["type"]
    is_comp = "まとめ" in (e["title"] or "")
    return (0 if t == "short" else (1 if not is_comp else 2))
for w in words_map:
    words_map[w] = sorted(words_map[w], key=sort_key)

out = {
    "version": "1.0.0",
    "generated": "2026-12-27",
    "note": "word -> public YouTube videos. data.json is untouched; this file is the only mapping source. Compilation longs (4) are vertical 1080x1920 videos, flagged vertical:true; prefix master longs are 1920x1080.",
    "words": dict(sorted(words_map.items())),
}
json.dump(out, open(OUT, "w"), ensure_ascii=False, indent=2)

n_short = sum(1 for v in VIDEOS if v[1] == "short")
n_long = sum(1 for v in VIDEOS if v[1] == "long")
n_comp = sum(1 for v in VIDEOS if "まとめ" in v[2])
n_prefix_long = n_long - n_comp
print(f"videos: total={len(VIDEOS)} short={n_short} (incl. 1 bonus) "
      f"prefix-long={n_prefix_long} compilation-long={n_comp}")
print(f"mapped words: {len(words_map)} of {len(all_words)}; "
      f"without video: {len(all_words) - len(words_map)}")
print(f"data.json video=true words: "
      f"{sum(1 for v in all_words.values() if v[1])}")
print("MISSING (video word not in data.json):", missing)
print("MISMATCH (short words vs data.json videoWords):")
for m in mismatch:
    print("  ", m)
print(f"mapped words with data.json video flag OFF: {len(video_flag_off)}")
for x in sorted(set(video_flag_off)):
    print("   ", x)
# words with >1 video
multi = {w: v for w, v in words_map.items() if len(v) > 1}
print(f"words with 2+ videos: {len(multi)}")
