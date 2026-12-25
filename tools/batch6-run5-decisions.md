# Batch 6 Run 6E 決定事項（準1級接尾辞 7パック）

検証・クリーンアップスクリプト：`/tmp/build_batch6_run5_clean.py`
（抽出は `/tmp/extract_batch6_run5.py`→`extract_batch6_run5b.py`→
`extract_batch6_run5c.py` v3。成果物は
`tools/batch6-run5-clean.json`。data.json は変更していない。）
対象：-ette・-ics・-let・-like・-ling・-oid・-wise。
ブリーフは `gemini-brief-grade-pre1-suffix-run1.md`、
抽出元は `gemini-grade-pre1-suffix-run1-pymupdf.txt`。

## 抽出の方法と問題点

PDF 抽出テキストには各 JSON エントリが2回繰り返し出現する
（`"word"` 322件＝161語×2）。また以下の汚染があった：

- UI 成分 `expand_more` の混入（2行）と、繰り返し現れる7行の
  ブリーフヘッダー（2コピー分）を除去して
  `/tmp/batch6_run5_cleaned.txt` を作成（3007→2991行）。
- **片コピーのみの破損**（9語）：acrobatics・linguistics・apelike・
  godlike・suckling・humanoid・cycloid・businesswise・statuette。
  もう一方のコピーから復旧した。statuette の片コピーは
  `expand_more` で途切れていた。
- **コピー間の内容差**（9語）：leatherette・baguette・vignette・
  physics・starlet・underling・hireling・spheroid・petaloid。
  片コピーが直前のエントリのフィールドを流用する off-by-one の
  ストリーム混入。自己整合性スコア（例文にその語を含む・parts が
  組み立てられる・meaning が存在する）で判定し、9語すべて第2コピー
  が正しかった。physics の片コピーは `{word, note}` のみで途切れていた。
- **見出し語の誤帰属**（11語）：phonetics・aesthetics・booklet・
  droplet・gauntlet・starlike・cloudlike・homelike・youngling・
  stripling・android。チャンク境界のアーティファクト。parts の
  接尾辞と任務文の video リストで帰属を決め直した。
- **ストリームの交錯**：PDF 抽出テキストは2つのストリームが交互に
  現れ、トップレベルの JSON パースは失敗した。`{"word":...}` の
  バランス括弧パース＋改行修復（英語は空白で、日本語は無空白で
  つなぐ）によるエントリ単位の抽出に切り替えて全161語を復旧した。
- 最終確認表（txt 末尾、lines ~2941+）は交錯・途切れのため語名には
  使わず、JSON を正とした（任務文どおり）。
- petaloid の how に表示上「��」と見えた箇所があったが、バイト列を
  確認したところ「→」（U+2192）が正しく入っており、文字化けではない。
  修正なし。

抽出結果は状態ファイルの記述と一致した（生 161語：video 21＋added 140。
セクション別の内訳：各接尾辞 video 3＋added 20）。

## 検証結果（生データ 161語：video 21 + added 140）

- 構造チェック：**例文 FAIL 2件**（staroid＝rhomboid の例文、
  helixoid＝helicoid の例文。両語とも DROP）。
  parts 連結 FAIL 56件（大半は母音脱落・結合形の事例。うち10件は
  DROP 対象で、残りは結合形への修正で解消）。
  パック内の意味重複 1件（asteroid vs planetoid「小惑星」→
  planetoid を DROP）。`how` が `"null"` 文字列のエントリは 0件。
- 既存 data.json（110パック・2,028語）との重複：**1語**
  （counterclockwise。pre2plus-counter パックに収録済み→DROP）。
- video/added の重複：なし。
- コーパス（生 161語）：CEFR-J 20語、NGSL 4語、両方 4語
  （詳細は下記「コーパス照合結果」参照）。
- ピクトグラム：最終 151語はいずれも既存ピクトグラムなしのため
  **全て新規**と推定（Batch 5 と同じ確認方法でビルド時に確認すること）。

## 動画の語（最終）

- -ette：**cigarette・cassette・statuette**
  （cassette・statuette は条件付きのまま）
- -ics：**economics・politics・ethics**（条件付きなし）
- -let：**leaflet・booklet・droplet**（droplet は条件付きのまま）
- -like：**lifelike・childlike・businesslike**（条件付きなし）
- -ling：**seedling・sibling・duckling**（duckling は条件付きのまま）
- -oid：**asteroid・humanoid・android**（android は条件付きのまま）
- -wise：**clockwise・otherwise・likewise**（条件付きなし）

任務文どおり、video の条件付きは上記5語のみ。

## 条件付き video 5語の確認

Batch 5 と同じ扱い：実在し、分解が透明で、基部が基本語ならアプリには
採用し、note に条件付きの旨を残す。級の再確認は将来の動画制作時に行う。
5語すべて辞書で直接確認した。準1級≒C1。

- cassette（-ette）：実在。Etymonline・Dictionary.com：フランス語
  casse「箱」＋-ette。**CEFR-J A2**（準1級レベルより下のため
  条件付きは解消しない）。parts を casse→cass に修正。
  維持（条件付き注記を CEFR-J A2 の記録に更新）。
- statuette（-ette）：実在。Wiktionary・Etymonline：statue＋-ette
  （1843年）。CEFR-J・NGSL 未収録のため条件付きのまま。
  parts を statue→statu に修正。維持（条件付き注記を維持し、
  Wiktionary・Etymonline での実在確認を note に追加）。
- droplet（-let）：実在。Dictionary.com・Wiktionary：drop＋-let
  （1600–10年初出）。CEFR-J・NGSL 未収録のため条件付きのまま。
  parts は既に組み立て可能。維持（条件付き注記を維持し、
  Dictionary.com・Wiktionary での実在確認を note に追加）。
- duckling（-ling）：実在。Etymonline・Wiktionary：duck＋-ling
  （15世紀初頭）。CEFR-J・NGSL 未収録のため条件付きのまま。
  parts は既に組み立て可能。維持（条件付き注記を維持し、
  Etymonline・Wiktionary での実在確認を note に追加）。
- android（-oid）：実在。Etymonline・Merriam-Webster・Wiktionary：
  ギリシャ語 andr-「人間・男性」＋-oid。CEFR-J・NGSL 未収録のため
  条件付きのまま。parts を andr-→andr に修正（末尾ハイフン除去）。
  維持（条件付き注記を維持し、Etymonline・MW での実在確認を
  note に追加）。

条件付きでない video 語の CEFR-J レベル（参考。status は変更しない）：

- cigarette：**A2**、economics：**B1**、politics：**B1**、
  leaflet：**B2**、booklet：**B2**、otherwise：**B1**、
  likewise：**B2**。いずれも B2 以下だが、任務文どおり条件付きは
  上記5語のみとし、他の16語の status は変更しない。

## DROPS（除外する語・10件）

- omelette（-ette added）：接尾辞 -ette による形成ではない。
  Oxford・Merriam-Webster・Wiktionary：ラテン語 lamella（「小さな板」）
  からの誤分割（`la lemelle` → `l'alemelle`）で生じた語。Gemini の
  parts「alemette＋-ette」は基部が存在しない。DROP。
- baguette（-ette added）：Gemini の parts「bague＋-ette」は誤り。
  Etymonline：フランス語 baguette ← イタリア語 bacchetta
  （bacchio「棒」の指小形 -etta）。bague は「指輪」の意で無関係。DROP。
- pamphlet（-let added）：12世紀のラテン語詩 Pamphilus（固有名詞）の
  題名＋-et に由来（Wiktionary・Etymonline・Oxford）。英語の指小
  接尾辞 -let による形成ではない。DROP。
- outlet（-let added）：Oxford・Merriam-Webster・Wiktionary：
  out-＋動詞 let「許す・流す」であり、-let は指小接尾辞ではない。
  DROP。CEFR-J B2 収録だが無関係。
- inlet（-let added）：in-＋動詞 let（outlet と同じ型）。Gemini 自身の
  note も「-let が指小接尾辞でない」と認めている。DROP。
- staroid（-oid added）：辞書に見出し語なし。検索では steroid のみ。
  Gemini のエントリは rhomboid の内容を流用したもの（「※wordを
  rhomboidに訂正済み」と自記）。例文も rhomboid のもの。DROP。
  rhomboid への置換はしない（Batch 5 の前例：DROP のみ、置換なし）。
- helixoid（-oid added）：辞書に見出し語なし。正しい語は helicoid
  （Dictionary.com：ギリシャ語 helikoeidēs）。エントリ内容は
  helicoid のもの。DROP。置換なし。
- sanderling（-ling added）：Merriam-Webster・Wikipedia：
  古英語 sand-yrðling「砂を耕すもの」由来。sand＋-ling ではない
  （-erling／-yrðling の形成）。DROP。
- planetoid（-oid added）：意味が video の asteroid と完全重複
  （ともに「小惑星」）。verify_data.py のパック内意味重複チェックに
  抵触する。Gemini 自身の note もクイズ選択肢での併用回避を指示
  している。DROP。
- counterclockwise（-wise added）：既存 data.json の
  pre2plus-counter パックに収録済み（意味「反時計回りの」、
  parts counter-＋clockwise）。DROP。anticlockwise は同義語として
  残し、note に記録した。

（注：DROPS はすべて added 側。video 語の DROP は 0件。）

## FIXES（修正する語）

### parts の修正（分解が語を組み立てられる形に）

Batch 5 と同じく、母音脱落語は結合形にし、欠けた接尾辞 part を補った。

-ette（8語）：

- cassette：casse→**cass**（箱（フランス語 casse））
- statuette：statue→**statu**
- dinette：dine→**din**
- suffragette：suffrage→**suffrag**
- rosette：rose→**ros**
- palette：pale→**pal**（へら（フランス語 pale「シャベル」））
- pipette：pipe→**pip**
- vignette：vigne→**vign**

-ics（16語。stem＋-ics）：

- economics：economy→**econom**、politics：politic→**polit**、
  ethics：ethic→**eth**、physics：physic→**phys**、
  athletics：athlete→**athlet**、genetics：genetic→**genet**、
  acoustics：acoustic→**acoust**、optics：optic→**opt**、
  statistics：statistic→**statist**、mechanics：mechanic→**mechan**、
  aerodynamics：aero-→**aero**、thermodynamics：thermo-→**thermo**、
  ceramics：ceramic→**ceram**、graphics：graphic→**graph**、
  logistics：logistic→**logist**、phonetics：phonetic→**phonet**、
  aesthetics：aesthetic→**aesthet**
- 変更なし（既に組み立て可能）：mathematics（mathemat）、
  gymnastics（gymnast）、acrobatics（acrobat）、electronics
  （electron）、robotics（robot）、linguistics（linguist）

-let（3語＋gloss 修正 1語）：

- anklet：ankle→**ank**（足首（ankle の le を落とした結合形）。
  l は -let と共有）
- islet：isle→**is**（島（isle の le を落とした結合形）。同上）
- bracelet：brace の gloss を「腕（古フランス語 bras「腕」）」に明確化

-ling（3語）：

- gosling：goose→**gos**、fledgling：fledge→**fledg**、
  starling：stare→**stær**（ムクドリ（古英語））

-oid（14語）：

- android：andr-→**andr**（人間・男性（ギリシャ語））
- celluloid：cellul(ose)→**cellul**（括弧は parts の `t` に使えないため）
- cuboid：cube→**cub**、spheroid：sphere→**spher**、
  trapezoid：trapeze→**trapez**（テーブル（ギリシャ語 trapeza））、
  ovoid：ovum→**ov**、cycloid：cycle→**cycl**、
  conoid：cone→**con**、metalloid：metal→**metall**、
  alkaloid：alkali→**alkal**、steroid：sterol→**ster**、
  thyroid：thyreos→**thyr**、tabloid：table→**tabl**
  （錠剤（tablet））、paranoid：paranoia→**paran**

-wise（2語）：

- anticlockwise：anti-→**anti**、contrariwise：contrary→**contrari**

parts 連結チェックの例外（Batch 5 の biome と同じく、語源表示の
parts として維持し、note に記録）：

- owlet：owl＋-let。綴りでは l が1つにまとまって owlet
  （owllet にならない）。
- cutlet：côte＋-let。フランス語 côtelette（côte「あばら骨」の
  指小形）由来で、綴りは英語の cut の影響を受けた（Oxford・
  Wiktionary で確認済み）。英語の cut とは無関係。
- gauntlet：gant＋-let。綴りは gauntlet（異形 gantlet）。
  古フランス語 gantelet（gant「手袋」の指小形）由来（Oxford・
  Etymonline で確認済み）。
- darling：dear＋-ling。古英語 deorling で母音が変化（dear→dar）。
- starling：stær＋-ling。古英語 stærling＜stær「ムクドリ」＋-ling
  （Etymonline・Oxford で確認済み）。stær は「星」ではない。
  æ→a の綴り変化。

### note の修正・追加

- 条件付き video 5語：上記「条件付き video 5語の確認」参照
  （各 note に辞書確認の根拠を記録）。
- ethics：Etymonline で確認済み：ギリシャ語 ēthika「倫理」＋-ics。
  絵にしにくい旨を維持。
- aesthetics：Etymonline・Wiktionary で確認済み：aesthetic＋-ics
  （1803年）。
- kitchenette：Etymonline で確認済み：kitchen＋-ette（1905年、
  アメリカ英語）。
- flatlet：Oxford Learner's・Wiktionary で確認済み（英：とても小さな
  アパート、flat＋-let）。
- palette：Etymonline で確認済み：フランス語 palette は pale
  「シャベル・へら」の指小形。
- trapezoid：Etymonline で確認済み：ギリシャ語 trapeza「テーブル」
  ＋-oeides「〜のような」。gloss を「テーブル（ギリシャ語 trapeza）」
  に修正。
- tabloid：元は1884年の圧縮錠剤の商標名（tablet＋-oid）。
  Etymonline で確認済み。how を「「錠剤に似たもの」→「タブロイド紙」」
  に修正。
- celluloid：元は商標名（1871年）だが現在は一般名詞。Etymonline で
  確認済み：cellulose＋-oid。
- polaroid：元は商標名（1936年、polarize＋-oid）。Etymonline で
  確認済み。現在は一般名詞（インスタント写真）として使われる。
- starling：古英語 stærling＜stær「ムクドリ」＋-ling。how を
  「「古英語 stær（ムクドリ）＋-ling」→「ムクドリ」」に修正。
- anklet／islet：結合形の説明を note に記録（上記）。
- anticlockwise：counterclockwise と同義（既存 data.json の
  counter- パックに収録済みのため本パックでは不採用）と note に記録。
- owlet：owl＋-let。綴りでは l が1つにまとまって owlet
  （Batch 5 の biome と同じ例外扱い）と note に記録。
- darling：古英語 deorling＜deor「いとしい」＋-ling。母音が変化して
  darling（Batch 5 の biome と同じ例外扱い）と note に記録。

### 文字化け・改行の修復

- 全エントリの meaning・how・example・note・parts の文字列内の改行を
  修復した（英語は空白で、日本語は無空白でつなぐ。Batch 5 と同じ規則）。
- clean JSON に改行・文字化けの残存がないことを全151語で確認した
  （U+FFFD 0件）。

## KEPT（条件付きだが維持する語）

- 条件付き video 5語（cassette・statuette・droplet・duckling・
  android）：上記「条件付き video 5語の確認」参照。いずれも実在し
  分解が透明で基部が基本語。級の再確認は動画制作時。いずれも
  CEFR-J・NGSL で準1級レベルの確認はできなかったため条件付きは
  解消しない。
- 辞書で個別に確認した added 語（上記 FIXES「note の修正・追加」参照）：
  aesthetics・kitchenette・flatlet・palette・trapezoid・tabloid・
  celluloid・polaroid・starling・cutlet・gauntlet。
- 透明な標準形成として維持する added 語（Batch 5 の前例。個別の辞書
  ページは開いていないが、標準的な辞書語で分解が透明）：
  -ette の残り全語、-ics の残り全語、-let の残り全語、-like の全語、
  -ling の残り全語、-oid の残り全語、-wise の残り全語。
- -like の added 語：lifelike・childlike・businesslike（video）以外は
  すべて標準的な X＋-like 形成（catlike・doglike・starlike・godlike・
  homelike・dreamlike など）。godlike・apelike は片コピーの破損を
  他コピーから復旧した語で、復旧後の内容は自己整合性で確認済み。
- darling・owlet・cutlet・gauntlet：上記の例外として維持
  （note に根拠を記録）。

## 意味が近い語の扱い（クイズの衝突）

Batch 5 は意味が完全重複する語を落とした。以下は日本語の意味が
区別できるため維持する。

- asteroid（video「小惑星」）vs planetoid（DROP「小惑星」）：
  上記 DROPS 参照。同一概念のため planetoid を落とした。
- clockwise（video「時計回りの」）vs anticlockwise（added
  「反時計回りの」）：対義語で区別できるため維持する。
- lengthwise・crosswise・sidewise・edgewise：方向の意味が区別
  できるため維持する。
- booklet（video「小冊子」）vs leaflet（video「ちらし」）：
  日本語の意味が区別できるため維持する。
- lifelike（video「生き生きとした」）vs childlike（video
  「子供のような」）vs businesslike（video「ビジネスライクな」）：
  日本語の意味が区別できるため維持する。
- celluloid（added「セルロイド」）vs polaroid（added「ポラロイド」）：
  別概念のため維持する。

## 例文について

- 生データの例文 FAIL は2件のみ（staroid・helixoid）で、両語とも
  DROP したため、clean JSON の例文 FAIL は **0件**
  （全151語の例文に見出し語を含むことを確認）。
- 複数形・活用形の例文は、Batch 5 と同じく自然な英語の例文として
  維持し、修正しない（例：statistics の例文
  "Statistics are collected every year."、athletics の例文など）。

## how: null について

- 本ランでは how が `"null"` 文字列のエントリは **0件**。
  how が JSON null のエントリも **0件**。全151語に how 文字列がある。

## コーパス照合結果（語ごと）

CEFR-J Wordlist v1.5（`tools/cefr-j-wordlist-v1.5.csv`）と
NGSL 1.2（`tools/ngsl-rank.csv`）で最終151語＋ドロップ10語を照合した。

- CEFR-J 収録 19語：
  - video 8語：cigarette **A2**、cassette **A2**、economics **B1**、
    politics **B1**、leaflet **B2**、booklet **B2**、otherwise **B1**、
    likewise **B2**
  - added 11語：physics **B1**、mathematics **B1**、athletics **B2**、
    gymnastics **B1**、electronics **B2**、genetics **B1**、
    statistics **B2**、graphics **B1**、bracelet **B1**、darling **B2**、
    tabloid **B2**
- NGSL 収録 4語：
  - cigarette **A2**・rank 2356、politics **B1**・rank 1107、
    mathematics **A2**・rank 1927、otherwise **B2**・rank 1056
- 両方収録 4語（cigarette・politics・mathematics・otherwise）、
  CEFR-Jのみ 15語、NGSLのみ 0語、どちらもなし 132語。
- ドロップ10語のうち CEFR-J 収録は outlet（B2）のみ。NGSL 収録はなし。
- それ以外の最終132語は CEFR-J・NGSL ともに未収録。
  （未収録は「その級でない」ことの証明にはならない。
  Batch 5 と同じ留保。）

## パック数・語数（最終）

- -ette：video 3 + added 18 = 21
- -ics：video 3 + added 20 = 23
- -let：video 3 + added 17 = 20
- -like：video 3 + added 20 = 23
- -ling：video 3 + added 19 = 22
- -oid：video 3 + added 17 = 20
- -wise：video 3 + added 19 = 22
- 合計：**151語**（video 21 + added 130）。生 161語から DROPS 10語を
  除いたもの。既存 2,028語と合わせて **2,179語**
  （ビルド後に確認すること）。
- ピクトグラム：151語分＋接尾辞サムネイル 7個＝158個
  （最終 151語はいずれも既存ピクトグラムなしのため全て新規。
  ビルド時に確認すること）。
- コーパス（最終 151語）：CEFR-J 19語（A2 2・B1 9・B2 8）、NGSL 4語、
  両方 4語、どちらもなし 132語。

## パックのメタ情報

既存の準1級パックは `grade-pre1-` + 接尾辞の id 形式（Batch 5 の
ビルド時に確認すること。準1級の既存パックがなければ新規の命名規則に
従う）。7パックの id / label / meaning / statement / picto / kind /
stars / next チェーンはビルド時に決定すること（本ドキュメントでは
定めない）。意味（statement）は各接尾辞の意味：
-ette「小さい〜」、-ics「〜学」、-let「小さい〜」、-like「〜のような」、
-ling「〜の子・小さい〜」、-oid「〜のような」、-wise「〜の方向に・
〜の方法で」。

## 状態ファイルの訂正（expansion-driver-state.md 6E 完了の記述）

状態ファイルの 6E 完了の記述（2026-12-25 17:42）は概ね正しいが、
本検証で以下のとおり補足・訂正する。ビルド担当は訂正後の数値を使うこと。

- 「161語（video 21＋added 140）、条件付き video 5語」→ 抽出結果と
  一致する。最終は DROPS 10語を除いて **151語**（video 21＋added 130）。
- 「data.json は v1.10.0」→ **ファイル内の meta.version は v1.11.0**
  （2026-12-25 確認）。任務文の v1.10.0 は古い記述。ビルド時の
  バージョン表記は実ファイルに合わせること。
- 「分解が不確か：ethics・aesthetics、kitchenette の分解」→ 検証結果：
  **ethics・aesthetics・kitchenette はすべて辞書で確認済み（維持）**。
  ethics はギリシャ語 ēthika＋-ics、aesthetics は aesthetic＋-ics
  （1803年）、kitchenette は kitchen＋-ette（1905年、アメリカ英語）。
  parts は結合形に修正済み。
- 「フラグ付き：palette・cutlet・gauntlet・starling・trapezoid・
  tabloid・celluloid・polaroid」→ 検証結果：**すべて辞書で確認済み
  （維持）**。trapezoid は trapeza「テーブル」＋-oeides、tabloid は
  tablet＋-oid（1884年の商標）、starling は古英語 stær「ムクドリ」
  ＋-ling、cutlet はフランス語 côtelette 由来、gauntlet は古フランス語
  gantelet 由来、celluloid は cellulose＋-oid（1871年の商標）、
  polaroid は polarize＋-oid（1936年の商標）、palette は pale
  「シャベル・へら」の指小形。
- 「疑わしい語：pamphlet・outlet・inlet・omelette・baguette・staroid・
  helixoid・sanderling・planetoid・counterclockwise」→ 検証結果：
  **10語すべて DROP**（上記 DROPS 参照）。

## 検証に使った辞書ソース

- Etymonline（Online Etymology Dictionary）：
  cassette・statuette・duckling・android・aesthetics・kitchenette・
  palette・trapezoid・tabloid・celluloid・polaroid・gauntlet・
  starling・pamphlet・baguette・sanderling・ethics。
- Wiktionary：
  cassette・statuette・droplet・duckling・android・aesthetics・
  trapezoid・cutlet・gauntlet・pamphlet・omelette・outlet・sanderling・
  flatlet。
- Merriam-Webster：android・sanderling・gauntlet・omelette・outlet。
- Dictionary.com：
  cassette・droplet・cutlet・gauntlet・helicoid・omelette・outlet・
  celluloid。
- Oxford Advanced Learner's Dictionary：
  flatlet・cutlet・gauntlet・omelette・outlet・pamphlet・palette・
  starling。
- Collins：starling・cutlet・gauntlet・palette。
- Wikipedia：sanderling・celluloid。
- iNaturalist：sanderling。
- コーパス：CEFR-J Wordlist v1.5（`tools/cefr-j-wordlist-v1.5.csv`）、
  NGSL 1.2（`tools/ngsl-rank.csv`）。

## 検証できなかった点

- 辞書で個別に確認したのは以下の語（条件付き video 5語＋DROPS 候補
  10語＋分解が不確かとされた語＋note を更新した added 語）：
  cassette・statuette・droplet・duckling・android・pamphlet・
  outlet・inlet・omelette・baguette・staroid・helixoid・sanderling・
  planetoid・counterclockwise・ethics・aesthetics・kitchenette・
  flatlet・palette・trapezoid・tabloid・celluloid・polaroid・
  starling・cutlet・gauntlet。残りの語は、表層の分解が語を組み立て
  られること（parts 連結チェック）と標準的な語形成に基づいて採用した。
  個別の辞書ページを開いての確認はしていない。
- CEFR-J・NGSL の未収録は「その級でない」ことの証明にはならない
  （Batch 5 と同じく、綴りの違いで未収録に見える場合がある）。
  Oxford 3000／5000 での確認は本ランでは併用していない。
- 条件付き video 5語の級レベルは CEFR-J・NGSL では確認できなかった
  （cassette は A2 で準1級より下）。動画制作時の級の再確認で、
  Oxford 5000 などでの確認を推奨する。
- -like の added 語（catlike・doglike・starlike・godlike・homelike・
  dreamlike など）は標準的な X＋-like 形成として採用したが、個別の
  辞書ページは開いていない。godlike・apelike は片コピーの破損を
  他コピーから復旧した語で、復旧後の内容は自己整合性で確認済み。
- 9件のコピー間内容差・11件の帰属衝突は自己整合性スコアと parts の
  接尾辞で解決したが、PDF 原本との照合は行っていない。抽出 txt の
  JSON が正という前提に立つ。
