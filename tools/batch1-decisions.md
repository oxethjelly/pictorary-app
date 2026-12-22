# Batch 1 決定事項（3級接尾辞 10パック・v1.4.0）

## 動画の語（最終）

### Run 1A（台本 v2 で確定・変更なし）
- -ful: helpful・careful・beautiful（3語）
- -less: careless・useless（2語。3つ目はコロケーション a careless mistake）
- -er／-or: teacher・singer・visitor（3語）
- -ly: quickly・slowly・friendly（3語。friendly は形容詞のまま）
- -y: rainy・sunny・cloudy（3語）

### Run 1B（Gemini 選定 → 検証後）
- -ish: **childish・foolish・selfish**（差し替え。English・Spanish は不採用）
- -en: widen・shorten・darken（変更なし）
- -ness: kindness・happiness・darkness（変更なし）
- -ment: enjoyment・payment・movement（変更なし）
- -ous: famous・dangerous・nervous（変更なし。A1/A2 確認済み）

## -ish 差し替えの理由
English・Spanish は国籍・言語の語で、-ish の意味「〜っぽい」を示さない。
動画で -ish＝「〜っぽい」を教える際の例として不適切なため不採用（アプリからも除外）。
代わりに added から childish（子どもっぽい）・foolish（愚かな）を video に昇格。
selfish はそのまま video。
注：-ish に CEFR A1/A2 の語は存在しない（added 全体で B1 以上か未収録）。
childish（B2）・foolish（B1）・selfish（B1）は基部（child・fool・self）が基本語で、
「〜っぽい」を最もよく示すため採用。級の再確認は将来の動画制作時に行う
（v1.2.0 の run2/run3 video と同じ扱い）。

## -en / -ness / -ment の video 維持の理由
CEFR では B1/B2 だが、基部はすべて A1/A2 の基本語（wide・short・dark・kind・
happy・enjoy・pay・move）で、「基部＋接尾辞→語」の型が透明に学べる。
3級の生徒が基部から学べるため、動画の語として適切。級の再確認は将来の
動画制作時に行う。

## DROPS（除外する語）
- grateful（-ful）：意味が thankful と完全重複（クイズの選択肢で衝突）。
  分解も不確か（Gemini 自身の注記：grate は現代英語で単独では使われない語幹）。
- fabulous（-ous）：意味が marvelous と完全重複（「素晴らしい」）。
  さらに parts の 'fabul-' は不自然な切り方。
- English（-ish video）：国籍・言語の語。-ish「〜っぽい」を示さない。
- Spanish（-ish video）：同上。

## FIXES（修正する語）
- fulness → **fullness**（-ness）：標準的な綴りは fullness（l が2つ）。
  Gemini の例文自体が "The fullness of the moon" を使っている。
  how も修正：「満ちていること」→「満ちていること」（同語反復）→
  「満ちた状態であること」→「満ちていること」。
- helpless（-less）：意味を「無力な」→「助けがなく困っている」に変更。
  powerless（「無力な」のまま）と区別する。how も
  「助けがない」→「助けがなく困っている」に変更。
- strengthen（-en）：parts を strong＋-en → **strength＋-en** に修正。
  正しい分解は strength（強さ）＋ -en。how は「強さにする」→「強くする」。
  note に「strength（強さ）＋ -en の形で覚える。」を追加。
- lengthen（-en）：parts を long＋-en → **length＋-en** に修正。
  正しい分解は length（長さ）＋ -en。how は「長さにする」→「長くする」。
  note に「length（長さ）＋ -en の形で覚える。」を追加。
- broaden（-en）：意味を「広げる」→「幅広くする」に変更。
  widen（「広げる」のまま）と区別する。broaden の parts（broad「幅広い」）
  と例文（Travel broadens your mind.＝視野を広げる）に合う。
  how も「幅広い」→「幅広くする」に変更。verify_data.py が初回ビルド後に検出。
- hazardous（-ous）：意味を「危険な」→「危険を伴う」に変更。
  dangerous（「危険な」のまま）と区別する。how も
  「危険に満ちた」→「危険を伴う」に変更。例文も修正：
  Gemini の "Handle chemicals as hazardous." は不自然な英語のため、
  "This chemical is hazardous."（この化学薬品は危険を伴う。）に差し替え。
  verify_data.py が初回ビルド後に検出。

## Run 1A video 14語の例文について
v3a 接尾辞の台本・ASR に例文カードが存在しない（接頭辞の台本と異なり、
単語の紹介のみ）。そのため 14語の例文はアプリ用の標準的な例文を書く
（辞書的な典型例。新しい単語・意味は作っていない）。
meta.verifyNote にその旨を明記する。

## パック数・語数（最終）
- -ful: video 3 + added 19 = 22（grateful 除外）
- -less: video 2 + added 20 = 22
- -er/-or: video 3 + added 20 = 23
- -ly: video 3 + added 20 = 23
- -y: video 3 + added 20 = 23
- -ish: video 3 + added 18 = 21（English・Spanish 除外、childish・foolish 昇格）
- -en: video 3 + added 20 = 23
- -ness: video 3 + added 20 = 23（fulness→fullness）
- -ment: video 3 + added 20 = 23
- -ous: video 3 + added 19 = 22（fabulous 除外）
- 合計：**225語**（video 29 + added 196）。既存 561語と合わせて **786語**。
- ピクトグラム：225語分＋接尾辞サムネイル 10個＝235個。

## パックのメタ情報
- id: suf-ful, suf-less, suf-er-or, suf-ly, suf-y, suf-ish, suf-en,
  suf-ness, suf-ment, suf-ous
- label: -ful, -less, -er／-or, -ly, -y, -ish, -en, -ness, -ment, -ous
- meaning: 〜に満ちた / 〜がない / 〜する人・もの / 〜のように / 〜の多い /
  〜っぽい / 〜にする / 〜であること / 〜すること・もの / 〜に満ちた
- statement: 「-ful は「〜に満ちた」という意味です。」等（上記 meaning と同じ形）
- picto: prefix-suf-ful 等（接頭辞パックと同じ prefix- 接頭辞の命名）
- kind: 'suffix'（新規フィールド。既存の接頭辞パックには付けない）
- stars: 1（3級。gradeStars() は kind/stars から判定する）
- next チェーン：suf-ful → suf-less → suf-er-or → suf-ly → suf-y →
  suf-ish → suf-en → suf-ness → suf-ment → suf-ous → null
  （接頭辞チェーンとは別。3級接頭辞チェーンの末尾 up の next は変更しない）
