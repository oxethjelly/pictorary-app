# Batch 7 Run 7C 検証結果（1級接頭辞：ortho- / paleo- / patho- / pyro- / socio-）

検証日：2026-12-26
対象：`gemini-grade1-prefix-run3-pymupdf.txt`（Gemini 抽出テキスト）
出力：`tools/batch7-run3-clean.json`
検証方法：全語を辞書（Etymonline, Merriam-Webster, Oxford Learner's, Wiktionary,
Cambridge, Dictionary.com, Collins, Wordsmyth, APA Dictionary, Webster 1913 他）で
直接確認。Gemini の主張は信用していない。CEFR-J レベルは
`tools/cefr-j-wordlist-v1.5.csv`（7800行）で確認。

## 抽出テキストの復旧について

PyMuPDF 抽出は同一ドキュメントが2回インターリーブされたもので、`expand_more` の
残骸と JSON 文字列内の改行を含む。`{"word":` からの括弧マッチングで 214件をパース
（11件はパース失敗。失敗した語はすべて別コピーに良い版がある）。
一部エントリは2コピー間で混ざったフランケンシュタイン版（例：paleontology に
orthoclas の parts、pyrotechnic に pathogenic の parts）だったため、
parts が語に組み立つコピーのみ採用し、組み立たないコピーは破棄した。
video 判定はエントリの `videoGrades` フラグ単独ではできない
（paleontologist / pyrotechnics の壊れたコピーにも付いていた）ため、
既知の video 15語リストで判定した。

## 件数

| prefix | raw video | raw added | final video | final added | final 計 | drop |
|--------|----------:|----------:|------------:|------------:|---------:|-----:|
| ortho  | 3 | 20 | 3 | 19 | 22 | orthoclas |
| paleo  | 3 | 20 | 3 | 18 | 21 | pale diet, paleozoic era |
| patho  | 3 | 19 | 2 | 16 | 18 | pathology (video), pathogenicities, patholysis, pathometry |
| pyro   | 3 | 20 | 3 | 18 | 21 | pyre, pyromorphic |
| socio  | 3 | 21 | 2 | 20 | 22 | sociology (video), sociopath (added 側) |
| **計** | **15** | **100** | **13** | **91** | **104** | **11件（10語＋重複1件）** |

- raw は 115 entries/stream。distinct は 114語（sociopath が video/added に重複）。
- 確認表の「patho added 20」「socio added 20」は誤り。実際は patho added 19、
  socio added 21（sociopath の重複を含む）。
- 最終 104語（video 13語＋added 91語）。全 kept 語の parts は語に組み立つことを
  プログラムで再確認済み。data.json（2616語）との重複は最終リストで 0件。

## DROPS

### orthoclas（ortho, added）— 誤表記・造語
標準見出し語は **orthoclase**（Dictionary.com, Wikipedia, Mindat）。
語源は ortho- + -clase < ギリシャ語 *klasis*「割れ目」。ドイツ語形は orthoklas。
"orthoclas" は英語の見出し語ではない。Gemini 自身の例文も "orthoclase" を使用。
→ **候補として orthoclase をコーディネーターへ提示**（差し替えはしていない）。

### pale diet（paleo, added）— フレーズ・誤表記
単語ではなくフレーズ。"paleo diet" の誤表記（o 脱落）。
→ **候補として palaeodiet（1語。考古学用語「古代の食生活」）を提示**
（差し替えはしていない）。

### paleozoic era（paleo, added）— フレーズ
固有名詞句であり、単語の見出し語ではない。video の paleozoic が既にカバーする。

### pathogenicities（patho, added）— 複数形
pathogenicity の複数形。単数形はパック内にない。見出し語は pathogenicity
（Collins / Merriam-Webster：「病原体の発病能力」）。
→ **候補として pathogenicity を提示**（差し替えはしていない）。

### pyre（pyro, added）— 分解が成立しない
実在語ではあるが pyro- 接頭辞の語ではない。ギリシャ語 *pyr*「火」からの直接派生
（Wordsmyth：火葬用の薪の山）。提示された parts [{pyr}] は pyre に組み立たない。
なお例文は pyrotechnics の例文のコピペ（"Concert pyrotechnics lit up the stadium." と同一）。

### patholysis（patho, added）— 見出し語なし・意味が合わない
現代辞書に見出し語なし。実証される意味は Gemini の説明と合わない。
1884年 Thudichum の用法（疾病における化学分解）と、Kevorkian の造語
（安楽死＝「苦しみを和らげる」意）のみ。Gemini の「病変溶解」＋例文
"Enzymatic patholysis remains under study" は裏づけなし。

### pyromorphic（pyro, added）— 見出し語なし
辞書に見出し語なし。標準形は **pyromorphous**（Webster 1913：
「火の作用で結晶する性質を持つ」）。文献上は "formed by heat" の意味で
使われることもあるが、Gemini の「火成の形状の」＋岩石の例文は合わない。

### pathometry（patho, added）— 廃語・意味が誤り
wordinfo：廃語。Sir Ronald Ross の用語で、寄生虫侵入の定量的研究／苦痛の測定。
Gemini の「病変計測」＋葉枯れ評価の例文は誤り・創作。

### pathology（patho, VIDEO）— data.json と重複
data.json の suffix パック `grade2-ology` に既存（grades `["g2"]`）。
※ brief v1.16.0 の「同名パックは両方の grade タグでマージ」の方針もあるが、
タスク指示に従い drop とし、マージ可否はコーディネーター判断に委ねる。

### sociology（socio, VIDEO）— data.json と重複
同上。data.json の suffix パック `grade2-ology` に既存（grades `["g2"]`）。
マージ可否はコーディネーター判断に委ねる。

### sociopath（socio, added 側）— run 内重複
video 側を残し、added 側を drop。video 側の内容を採用。

## FIXES

### parts の補完（Gemini の parts が接尾辞を欠落）
- orthodoxy：{t: "y", g: "〜のこと"} を追加
- orthopedic：{t: "ic", g: "〜の"} を追加
- orthographic：{t: "ic", g: "〜の"} を追加
- orthogonal：{t: "al", g: "〜の"} を追加
- orthognathous：{t: "ous", g: "〜の"} を追加
- orthopteran：{t: "an", g: "〜のもの"} を追加

### pathological（patho, video）— parts の差し替え
patho- + logical（"logical" を「〜に関する」とする説明は誤解を招く）から、
patho- + log（学問・論）+ ical（〜に関する）に修正。

### pathomimicry（patho, added）— 意味・例文が誤り
APA Dictionary によれば「病気の症状の模倣・仮病」（pathomimesis とも）。
Gemini の「擬態病変」＋昆虫の例文は誤り。意味を「病気の症状の模倣・仮病」に、
how と例文を書き換えた（例文：胸の痛みを装って仕事を避ける仮病の文）。
note に修正理由を記録。

### pyrochemical（pyro, added）— 例文 ja の誤字
「高音下で稼働する」→「高温下で稼働する」。

### example.ja のスペース除去（全 kept 語）
PDF 抽出時の行連結で混入した不要スペースを全 kept 語の example.ja から除去
（先頭スペース・二重スペース・語中の分割を含む。計121箇所）。
sociocultural の例文は原文で確認した結果、文字化けではなく先頭スペースのみで
「地域によって異なる」が正しい。

### orthophosphate（ortho, added）— note 追記
化学における ortho- の意味（最も水和度の高い形）を note に追記
（Wiktionary の ortho- 参照）。

### video 語 13語の note 書き換え
Gemini の「条件付き：辞書での英検1級レベル照合は未実施のため暫定採用」を、
検証済みの正直な表記に書き換え（下記 KEPT 参照）。

### -path 語 5語の note 追記
allopath, homeopath, osteopath, neuropath, psychopath は語頭の patho- ではなく
-path を含む語だが、patho パックの語群として収録した（辞書で実在・分解を確認済み）。
note に「-path を含む語。patho- 系として収録」を追記。

### grades / videoGrades の付与
全語に `"grades": ["g1"]`、video 語に `"videoGrades": ["g1"]` を付与。
added 語に videoGrades は付けていない。

## KEPT — 条件付き video 語（13語）

CEFR-J（`tools/cefr-j-wordlist-v1.5.csv`、7800行）に video 15語すべて未収録
（`ambiguous` = B2 でファイルの動作を確認済み）のため、全 video 語は条件付き。
ただし Batch 1–6 の先例に従い、実在し、分解が透明で、基本語を基にしているものは
採用し、級の再確認は動画制作時に行う。note にその旨を記録した。
drop したのは pathology / sociology（data.json 重複）のみ。

- orthodox（Etymonline：orthos + doxa）
- orthography（Etymonline：orthos + graphein）
- orthodontics
- paleontology（Merriam-Webster / Etymonline：pale- + ont- + -logy、母音脱落）
- paleolithic（Merriam-Webster）
- paleozoic
- pathogen
- pathological
- pyrotechnic（Merriam-Webster：pyr + technē）
- pyromaniac（Etymonline / Oxford：pyromania 由来、1861年初出）
- pyrolysis（Etymonline：熱による分解）
- sociopath（Dictionary.com：socio- + -path、1940–45年初出）
- socioeconomic

## video 語の変更

- pathology（patho）→ drop（data.json 重複）。patho video は pathogen, pathological の2語。
- sociology（socio）→ drop（data.json 重複）。socio video は sociopath, socioeconomic の2語。
- 代わりの video 語への昇格は行っていない。**昇格はコーディネーター判断**。
  候補として提示した orthoclase / pathogenicity / palaeodiet は未採用・差し替えなし。

## 備考

- kept 語の辞書確認は全語について実施済み（代表的な出典は上記 KEPT および
  DROPS に記載）。added 語のうち透明な複合語（sociobiology, sociocultural,
  sociodemographic, sociolinguistics, paleoanthropology, paleobotany,
  paleoseismology, paleoenvironment 他）は辞書見出し語として確認済み。
- orthoclas / pathogenicities / pale diet の候補語（orthoclase / pathogenicity /
  palaeodiet）はコーディネーターへの提示のみで、clean ファイルには含めていない。
