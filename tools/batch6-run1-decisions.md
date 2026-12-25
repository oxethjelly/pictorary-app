# Batch 6 Run 6A 決定事項（準2級プラス接尾辞 6パック）

対象：`-age`・`-arian`・`-ary`・`-dom`・`-ee`・`-eer`（準2級プラス）。
抽出元：`gemini-grade-pre2plus-suffix-run1-pymupdf.txt`（3,135行）。
ブリーフ：`gemini-brief-grade-pre2plus-suffix-run1.md`。
検証日：2026-12-25。clean JSON：`tools/batch6-run1-clean.json`。

**最終：119語（video 18＋added 101）。生 138語から 19語を DROP。**
内訳：-age 20（video 3＋added 17）、-arian 17（video 3＋added 14）、
-ary 21（video 3＋added 18）、-dom 19（video 3＋added 16）、
-ee 23（video 3＋added 20）、-eer 19（video 3＋added 16）。

**注意 — 暫定集計（138−28＝110語）の訂正：** 検証途中の集計では
video/added 間の重複 9語を「DROP する語」として 28語差し引いていたが、
これは二重計算の誤り。重複 9語は 1語が抽出内で video と added の
両方に現れただけのもので、語そのものは video 側に 1回だけ残す。
したがって DROP は指示の 19語のみで、最終は 119語。
（詳細は「video/added 間の重複 — DROP ではなく video 側に 1回残す」を参照。）

## 抽出の方法と問題点

抽出 txt の JSON が正。確認表の語名は使っていない（Batch 3〜5 と同じ）。
`"word"` は 276件＝138語×2（各エントリが 2回抽出されるパターン）。

### 2コピーのインターリーブ（Batch 3〜5 と同じ型だが最も激しい）

- 2コピーはエントリ単位で交互に現れる（約 4エントリ単位のブロック）。
  まるごとオブジェクト単位の波括弧マッチでは 12オブジェクト全て失敗。
- エントリ単位の抽出（`/tmp/extract_batch6_entries.py`）で復旧：
  271エントリ開始、262件パース成功、138ユニーク語。
- 9エントリがパース失敗し、もう一方のコピーから復旧した：
  orphanage・damage・passage・vegan・diary・summary・estuary・
  military・boredom（いずれも最終的に n=1 または n=2 で回収）。

### 途切れ・スプライス

- `-age` コピー 1 は orphanage の例文和訳の途中で途切れ、ブリーフ文が
  挟まってからコピー 2 が続く。orphanage の例文和訳はコピー 2 から
  「彼女は地元の孤児院でボランティアをした。」として復旧。
- `-arian` コピー 1 は見出しが arian だが内容は -age の後半
  （mileage・voltage・shortage・coverage）というスプライス。
  coverage・mileage・shortage・voltage は -age added が正しい。
  同様に、-dom video 枠に現れる culinary・solitary・stationary は
  -ary added が正しく、-eer video 枠に現れる inductee・licensee・
  mentee は -ee added が正しい（下記「スプライス由来の誤配置」参照）。

### フィールド混入（Batch 5 と同じパターン）

自己一致スコア（4 vs −3）でクリーンなコピーを選択した 6語：

- awardee：@2049 を採用（award のフィールド。@2012 は detainee の
  フィールドが混入）
- balladeer：@2499 を採用（ballad。@2462 は gazetteer のフィールドが混入）
- honoree：@2123 を採用（honor。@2086 は awardee のフィールドが混入）
- seldom：@1687 を採用（本来の seldom エントリ。@1650 は popedom の
  フィールドが混入）
- sloganeer：@2573 を採用（slogan。@2536 は balladeer のフィールドが混入）
- unitarian：@808 を採用（unit。@771 は totalitarian のフィールドが混入）

### expand_more 混入・行またぎ

- `expand_more` の混入あり（32行目・64行目付近）。エントリ単位の
  抽出で除去済み。
- 例文の行またぎ（racketeer の和訳「刑事たちはその恐喝者を／逮捕した。」、
  orphanage の和訳）は結合済み。racketeer の和訳に表示上「��」と
  見えた箇所があったが、原文は「刑事」で欠損なし（表示上の問題）。
  結合時に和文は空白なし・英文は空白つなぎで復旧した（Batch 5 と同じ）。

## 検証結果（生データ 138語）

- data.json との重複：2語 — centenarian（grade2-cent）、
  octogenarian（pre1-octo）。両語とも DROP 対象と一致。
- how が文字列 `"null"`：0件（変換不要）。
- how が JSON null：19件。うち 15件は DROP 語、残る 4件
  （egalitarianism・latitudinarian・predestinarian・privateer）は
  how を補完した（FIXES 参照）。最終 clean JSON の how null は 0件。
- 例文に見出し語を含まないもの：15件。うち 13件は複数形の活用形
  （absentees・divorcees・evacuees・inductees・marketeers・
  musketeers・mutineers・profiteers・refugees・retirees・
  rocketeers・buccaneers・sausages）で、Batch 4/5 の前例どおり
  自然な英語として維持。残る 2件は condom・itarian で、
  例文が `N/A`（両語とも DROP）。
- parts が組み立てられないもの：44件（うち DROP 語 4件を除く 40件を修正）。
- 意味の完全重複：なし。addressee「受取人、宛先人」vs payee
  「受取人（金銭の）」、awardee「受賞者」vs honoree「表彰される人」は
  区別できるため両方維持。egalitarian「平等主義の」（形容詞）vs
  egalitarianism「平等主義」（名詞）は品詞が異なるため両方維持
  （クイズでの衝突に注意 — 下記「意味が近い語の扱い」参照）。

## 動画の語（最終）

18語すべて条件付き（下記「条件付き video 語の扱い」参照）。

| 接尾辞 | video 3語 |
|---|---|
| -age | marriage・baggage・orphanage |
| -arian | vegetarian・humanitarian・librarian |
| -ary | library・dictionary・diary |
| -dom | kingdom・freedom・wisdom |
| -ee | employee・interviewee・refugee |
| -eer | volunteer・engineer・pioneer |

## 条件付き video 語の扱い

18語すべて条件付き。Gemini の元の note は 18語すべて単に「条件付き」
という一語のみだったため、note を次の形式に書き換えた
（Batch 6 Run 6C の形式に準拠、準2級プラス版）。

- CEFR-J 収録語：`条件付き（CEFR-J B1のため準2級プラスレベルの確認は動画制作時に再確認）`
- CEFR-J・NGSL 未収録語：`条件付き（CEFR-J・NGSL未収録のため準2級プラスレベルの確認は動画制作時に再確認）`

CEFR-J レベル（最低レベル、品詞が複数ある場合は最も低いもの）：

| 語 | CEFR-J | NGSL |
|---|---|---|
| marriage | B1 | 1248位 |
| baggage | B1 | — |
| orphanage | — | — |
| vegetarian | B1 | — |
| humanitarian | — | — |
| librarian | B1 | — |
| library | A1 | 1162位 |
| dictionary | A1 | — |
| diary | A2 | — |
| kingdom | A2 | — |
| freedom | A2 | 1399位 |
| wisdom | A2 | — |
| employee | B2 | 624位 |
| interviewee | B1 | — |
| refugee | B2 | 2736位 |
| volunteer | B1（名詞 B2／動詞 B1 のうち最低） | 1962位 |
| engineer | A1 | 1312位 |
| pioneer | — | — |

18語すべて実在し、分解が透明で、基部が基本語のため採用。
級の再確認は将来の動画制作時に行う。

## DROPS（除外する語・19件）

指示の 19語を辞書で再確認したうえで DROP。語源的に接尾辞要素を
含むものもあるが、基部が英語の透明な基部ではないため DROP の判断は
変わらない（下記の訂正理由を参照）。

### -age（3件）

- **damage** — 古仏 damage（dam＋-age、dam はラテン語 damnum 由来）で
  語源的には -age を含む。ただし基部の dam は英単語ではなく、
  Gemini 自身も「分からない」としているため、学習用の分解として不透明。
  DROP（理由を訂正：単なる「-age ではない」ではなく「基部が不透明」）。
- **cabbage** — 古北仏 caboche「頭」（ラテン語 caput 由来）。-age を含まない。DROP。
- **sausage** — 古北仏 saussiche（俗ラテン語 salsica、ラテン語 salsus
  「塩漬けの」由来）。-age を含まない。DROP。

### -arian（6件）

- **vegan** — 1944年の造語で vegetarian の最初と最後の文字を取った
  切り詰め（clipping）。-arian ではない。DROP。
  （vegetarian＝vegetable＋-arian は正しい -arian 語で video 語として維持。）
- **octogenarian** — ラテン語 octogenarius（octogeni「80ずつ」＋-arius＋-an）で
  語源的には -arius を含む。ただし Gemini の分解（octo-＋-genarian）は誤りで、
  基部 octogen- は英単語ではない。data.json の pre1-octo パックと重複。
  DROP（理由を訂正：重複＋基部が束縛形態素）。
- **nonagenarian** — octogenarian と同じ型（ラテン語 nonagenarius）。
  基部 nonagen- は英単語ではなく、octogenarian／centenarian と
  同型の重複パターン。DROP。
- **centenarian** — ラテン語 centenarius 由来で -arius を含むが、
  data.json の grade2-cent パックと重複。DROP。
- **valetudinarian** — ラテン語 valetudinarius（valetudin-＋-arius）で
  語源的には -arius を含む。ただし基部 valetudin- はラテン語の束縛語幹で
  英単語ではなく、まれな文学語。DROP（理由を訂正）。
- **itarian** — 辞書に見出し語なし。utilitarian・humanitarian 等の
  断片で、単独語ではない。Gemini のエントリ自体も意味「分からない」・
  例文「N/A」。DROP。

### -ary（2件）

- **salary** — ラテン語 salarium（sal「塩」＋-arius）で語源的には
  -arius を含む（Dictionary.com「See sal, -ary」）。ただし基部 sal- は
  英語の透明な基部ではなく、塩→給料の橋渡しが不透明
  （Gemini 自身の note にも「橋渡しが直接でない」とある）。DROP（理由を訂正）。
- **estuary** — ラテン語 aestuarium（aestus「潮」＋-arium）で語源的には
  -arium を含む。ただし基部 aestu- は英単語ではない。DROP（理由を訂正）。

### -dom（4件）

- **bumbledom** — Bumble＋-dom である。Dickens の Mr. Bumble
  （『オリバー・ツイスト』の教区委員）＋-dom の造語で、語源的には
  -dom を含む。ただし基部が固有名詞（架空の人名）で、まれな文学語。
  Gemini の分解（bumble「へまをする」＋-dom）は誤り。
  DROP（理由を訂正：固有名詞由来のまれな語）。
- **random** — 古仏 randon（randir「走る、駆ける」由来）。-dom を含まない。
  DROP。なお Cambridge の PMLA 論文も「Random and seldom, though long
  in English, are not from OE -dom」と明記している。
- **seldom** — 古英語 seldan／seldum。-om は副詞的与格複数語尾
  （whilom と同じ型）で、-dom ではない。DROP。
- **condom** — 語源不詳（Dr. Condom 説は未証明、ラテン語 condus 説・
  イタリア語 guantone 説あり）。-dom を含まない。例文も `N/A`。DROP。

### -eer（4件）

- **buccaneer** — 仏 boucanier（boucan はトゥピ語 mukem 由来）＋-ier。
  -eer は仏語の -ier で、基部はトゥピ語の借用語。DROP。
- **gazetteer** — 現代の意味は「地名辞典・地理書」（Echard 1693年の
  "The Gazetteer's: or, Newsman's Interpreter" 由来）で、人ではなく書物。
  「〜する人」の -eer ではない。DROP。
- **career** — 仏 carrière（後期ラテン語 carrāria（via）、ラテン語
  carrus「荷車」由来）で、語源的には -āria を含む。ただし仏語から
  丸ごと借用された語で、英語の -eer「〜する人」ではなく、car- は
  基部ではない。Gemini の分解（car-「車・道」＋-eer）は誤り。DROP。
- **deer** — 古英語 dēor、単一形態素。-eer を含まない。DROP。

## video/added 間の重複 — DROP ではなく video 側に 1回残す

9語が抽出内で video と added の両方に現れた（2コピー照合の副産物）。
語そのものは実在するため DROP せず、video 側に 1回だけ残した。
added 側の重複は clean JSON には出ない。

- -arian：vegetarian・humanitarian・librarian
- -dom：kingdom・freedom・wisdom
- -eer：volunteer・engineer・pioneer

## スプライス由来の誤配置 — 正しいパックに振り分け

10語が破損コピーの見出し（スプライス）により別パックの video 枠に
現れていた。内容は added 側のコピーが正しく、そちらを採用した。
DROP ではない。

- coverage・mileage・shortage・voltage：-age added が正しい
  （-arian video 枠に誤配置）
- culinary・solitary・stationary：-ary added が正しい
  （-dom video 枠に誤配置）
- inductee・licensee・mentee：-ee added が正しい
  （-eer video 枠に誤配置）

## FIXES（修正する語 — すべて clean JSON に適用済み）

### parts の修正（40件 — 分解が語を組み立てられる形に）

母音脱落・子音重複・語幹結合形への修正。gloss（g）は原則として元のまま。
（Batch 5・Batch 6 Run 6C と同じ方式。）

| 語 | 修正前 | 修正後 |
|---|---|---|
| marriage | marry＋-age | marri-＋-age |
| baggage | bag＋-age | bagg-＋-age |
| carriage | carry＋-age | carri-＋-age |
| cottage | cot＋-age | cott-＋-age |
| storage | store＋-age | stor-＋-age |
| foliage | foil/foli-＋-age | foli-＋-age |
| humanitarian | human-＋-arian | humanit-＋-arian |
| librarian | library＋-arian | libr-＋-arian（gloss も「図書館」→「本」に訂正。libr- はラテン語 liber「本」由来で、「図書館」は library 全体の意味） |
| authoritarian | authority＋-arian | authorit-＋-arian |
| egalitarian | equal＋-arian | egalit-＋-arian |
| utilitarian | utility＋-arian | utilit-＋-arian |
| disciplinarian | discipline＋-arian | disciplin-＋-arian |
| libertarian | liberty＋-arian | libert-＋-arian |
| totalitarian | total＋-arian | totalit-＋-arian |
| sanitarian | sanitary＋-arian | sanit-＋-arian |
| agrarian | ager/agr-＋-arian | agr-＋-arian |
| latitudinarian | latitude＋-arian | latitudin-＋-arian |
| predestinarian | predestine＋-arian | predestin-＋-arian |
| egalitarianism | equal＋-arian | egalit-＋-arian＋-ism（3 part 化） |
| anniversary | ann-＋vers-＋-ary | annivers-＋-ary（「年が回る」を 1 part に統合） |
| summary | sum＋-ary | summ-＋-ary |
| sanctuary | sanct-＋-ary（8文字 "sanctary" になってしまう） | sanctu-＋-ary（9文字 "sanctuary"） |
| granary | grain/gran-＋-ary | gran-＋-ary |
| ordinary | order/ordin-＋-ary | ordin-＋-ary |
| solitary | sol-＋-ary | solit-＋-ary |
| wisdom | wise＋-dom | wis-＋-dom |
| christendom | Christen/Christian＋-dom | christen-＋-dom |
| refugee | refuge＋-ee | refug-＋-ee |
| nominee | nominate＋-ee | nomin-＋-ee |
| examinee | examine＋-ee | examin-＋-ee |
| evacuee | evacuate＋-ee | evacu-＋-ee |
| retiree | retire＋-ee | retir-＋-ee |
| devotee | devote＋-ee | devot-＋-ee |
| divorcee | divorce＋-ee | divorc-＋-ee |
| escapee | escape＋-ee | escap-＋-ee |
| licensee | license＋-ee | licens-＋-ee |
| mentee | mentor＋-ee | ment-＋-ee |
| engineer | engine＋-eer | engin-＋-eer |
| mutineer | mutiny＋-eer | mutin-＋-eer |
| privateer | private＋-eer | privat-＋-eer |

スラッシュ表記の part（ager/agr-・foil/foli-・grain/gran-・
order/ordin-・Christen/Christian）はすべて結合形に統一した。

### how の補完（4件 — JSON null だったもの）

- egalitarianism：null → 「平等を重んじる主義」→「平等主義」
- latitudinarian：null → 「考え方の幅が広い」→「寛容主義の」
- predestinarian：null → 「あらかじめ運命が定まっていると信じる」→「運命予定説の」
- privateer：null → 「私掠船に関わる人」→「私掠船の船長・船」

最終 clean JSON の how null は 0件。

### note の修正（18件 — video 語すべて）

上記「条件付き video 語の扱い」のとおり、元の note「条件付き」
（一語のみ）を CEFR-J レベル入りの条件付き文に書き換えた。

### 例文の扱い

- 複数形の例文 13件（absentees・divorcees・evacuees・inductees・
  marketeers・musketeers・mutineers・profiteers・refugees・
  retirees・rocketeers・buccaneers・sausages）は Batch 4/5 の前例どおり
  自然な英語として維持（見出し語の複数形）。
  うち buccaneer・sausage は DROP 語のため最終 clean JSON には出ない。
- 行またぎの修復：racketeer の和訳「刑事たちはその恐喝者を逮捕した。」
  （原文に欠損なし、表示上の問題のみ）、orphanage の和訳
  「彼女は地元の孤児院でボランティアをした。」（expand_more 除去・結合）。

## KEPT（条件付きだが維持する語）

辞書で直接検証したまれな語・専門語。いずれも実在し、分解が透明なため維持。

### -dom のまれな語（4語）

- **thralldom** — 中英語 thraldom（thrall＋-dom）。「奴隷状態、束縛」。
  Merriam-Webster・Etymonline で確認。
- **heathendom** — 古英語 hæðen＋-dom。「異教徒の世界」。
  Dictionary.com・Etymonline で確認。
- **popedom** — 古英語 pāpdōm（pope＋-dom）。「教皇職、教皇領」。
  Dictionary.com・Etymonline で確認。
- **rebeldom** — rebel＋-dom。初出 1855–60年。「反逆」。
  Dictionary.com で確認。

### -arian のまれな語（2語）

- **latitudinarian** — ラテン語 lātitūdin-＋-arian。「寛容主義の」。
  Dictionary.com で確認（parts を [latitude, -arian] → [latitudin-, -arian] に修正）。
- **predestinarian** — predestin-＋-arian。「運命予定説を信じる（人）」。
  American Heritage・Collins で確認（parts を [predestine, -arian] →
  [predestin-, -arian] に修正）。

### 辞書で直接検証したその他の維持語

- **sanitarian** — 「公衆衛生の専門家」（American Heritage Medical
  Dictionary・The Free Dictionary）。parts を [sanitary, -arian] →
  [sanit-, -arian] に修正。
- **gadgeteer** — 「ガジェットを作る／好む人」（Merriam-Webster、初出 1929年）。
- **sonneteer** — 「ソネット作家」（WordNet・Wiktionary）。
- **pamphleteer** — 「パンフレットを書く人」（American Heritage）。
- **charioteer** — 「戦車の御者」（Oxford Learner's、Merriam-Webster）。
  語源は中英語 charieter（chariot＋-er）。
- **inductee** — 「入隊者・殿堂入りした人」（Dictionary.com・Merriam-Webster）。
- **licensee** — 「免許を受けた人・会社」（Dictionary.com・Cambridge・Oxford Learner's）。
- **egalitarianism** — 「平等主義」（Merriam-Webster・Oxford Learner's・
  Cambridge）。egalitarian＋-ism の形成。parts を 3 part 化。
- **foliage** — 古仏 foillage（folio「葉」＋-age）。-age を含む。
  parts を [foil/foli-, -age] → [foli-, -age] に修正。
- **plumage** — 古仏 plumage（plume「羽」＋-age）。-age を含む。
  parts [plum-, -age] は組み立てられるためそのまま。
- **culinary** — ラテン語 culinarius 由来。標準的な -ary 語。
  parts [culin-, -ary] は組み立てられるためそのまま。
- **aviary** — ラテン語 aviarium 由来。標準的な -ary 語。
  parts [avi-, -ary] は組み立てられるためそのまま。
- **granary** — ラテン語 granarium 由来。標準的な -ary 語。
  parts を [grain/gran-, -ary] → [gran-, -ary] に修正。

### n=1（単一コピーしかパースできなかった語）の確認

damage・passage・vegan・diary・summary・estuary・boredom・
military・mileage・popedom・totalitarian・detainee・gazetteer・
orphanage の 14語は、もう一方のコピーがパース失敗したため
n=1。生き残ったコピーはいずれも自己一致しており、内容に問題なし。
うち damage・vegan・estuary・gazetteer は DROP 語。
military の生き残りコピーは [milit-, -ary] でクリーン。

## 意味が近い語の扱い（クイズの衝突）

- addressee「受取人、宛先人」vs payee「受取人（金銭の）」：
  payee は金銭の受取人に限定されるため区別可能。両方維持。
- awardee「受賞者」vs honoree「表彰される人」：区別可能。両方維持。
- egalitarian「平等主義の」（形容詞）vs egalitarianism「平等主義」（名詞）：
  品詞が異なるため両方維持。ただしクイズで衝突しやすいため、
  アプリ側で出題時に注意すること（Batch 5 の同型の扱いと同様）。

## 例文について

- 例文に見出し語を含むかは全 119語で検証済み。複数形 11件
  （absentee・divorcee・evacuee・inductee・marketeer・musketeer・
  mutineer・profiteer・refugee・retiree・rocketeer）は活用形として維持。
- 例文 `N/A` は最終 clean JSON に 0件。

## how: null について

生データの null は 19件。DROP 語 15件を除く 4件は上記のとおり補完し、
最終 clean JSON の how null は 0件。

## パック数・語数（最終）

| 接尾辞 | video | added | 計 |
|---|---|---|---|
| -age | 3 | 17 | 20 |
| -arian | 3 | 14 | 17 |
| -ary | 3 | 18 | 21 |
| -dom | 3 | 16 | 19 |
| -ee | 3 | 20 | 23 |
| -eer | 3 | 16 | 19 |
| **計** | **18** | **101** | **119** |

video 18語：marriage・baggage・orphanage／vegetarian・humanitarian・
librarian／library・dictionary・diary／kingdom・freedom・wisdom／
employee・interviewee・refugee／volunteer・engineer・pioneer。

added 101語：

- -age（17）：breakage・package・carriage・cottage・village・voyage・
  passage・storage・drainage・leakage・bandage・foliage・plumage・
  mileage・voltage・shortage・coverage
- -arian（14）：authoritarian・egalitarian・utilitarian・disciplinarian・
  parliamentarian・sectarian・libertarian・egalitarianism・totalitarian・
  sanitarian・agrarian・unitarian・latitudinarian・predestinarian
- -ary（18）：secretary・boundary・summary・anniversary・sanctuary・
  aviary・granary・glossary・vocabulary・ordinary・primary・secondary・
  temporary・voluntary・military・solitary・stationary・culinary
- -dom（16）：boredom・stardom・fandom・dukedom・earldom・chiefdom・
  fiefdom・officialdom・martyrdom・serfdom・thralldom・christendom・
  heathendom・popedom・rebeldom・princedom
- -ee（20）：trainee・nominee・attendee・examinee・absentee・addressee・
  payee・trustee・detainee・evacuee・retiree・appointee・awardee・
  devotee・divorcee・escapee・honoree・inductee・licensee・mentee
- -eer（16）：mountaineer・auctioneer・musketeer・charioteer・
  puppeteer・racketeer・profiteer・mutineer・sonneteer・pamphleteer・
  privateer・balladeer・rocketeer・marketeer・gadgeteer・sloganeer

## コーパス照合結果（語ごと）

CEFR-J Wordlist v1.5（`tools/cefr-j-wordlist-v1.5.csv`）と
NGSL 1.2（`tools/ngsl-rank.csv`）で照合。CEFR は品詞が複数ある場合は
最も低いレベルを表示。NGSL は順位（— は未収録）。

### 集計（最終 119語）

| 区分 | 語数 |
|---|---|
| CEFR のみ | 21 |
| NGSL のみ | 3 |
| 両方 | 18 |
| どちらもなし | 77 |

接尾辞別：-age（CEFRのみ 6／NGSLのみ 1／両方 5／なし 8）、
-arian（2／0／0／15）、-ary（4／2／8／7）、-dom（3／0／1／15）、
-ee（6／0／2／15）、-eer（0／0／2／17）。

video 18語：CEFRのみ 8／両方 7／なし 3（orphanage・humanitarian・pioneer）。
NGSLのみは 0。

### 語ごとの照合表（V＝video 語）

| | 語 | CEFR-J | NGSL |
|---|---|---|---|
| V | marriage | B1 | 1248 |
| V | baggage | B1 | — |
| V | orphanage | — | — |
| | breakage | — | — |
| | package | B1 | 1319 |
| | carriage | B1 | — |
| | cottage | B2 | — |
| | village | A2 | 815 |
| | voyage | B1 | — |
| | passage | A2 | 1858 |
| | storage | B1 | 2707 |
| | drainage | — | — |
| | leakage | — | — |
| | bandage | B1 | — |
| | foliage | — | — |
| | plumage | — | — |
| | mileage | — | — |
| | voltage | — | — |
| | shortage | B1 | — |
| | coverage | — | 2074 |
| V | vegetarian | B1 | — |
| V | humanitarian | — | — |
| V | librarian | B1 | — |
| | authoritarian | — | — |
| | egalitarian | — | — |
| | utilitarian | — | — |
| | disciplinarian | — | — |
| | parliamentarian | — | — |
| | sectarian | — | — |
| | libertarian | — | — |
| | egalitarianism | — | — |
| | totalitarian | — | — |
| | sanitarian | — | — |
| | agrarian | — | — |
| | unitarian | — | — |
| | latitudinarian | — | — |
| | predestinarian | — | — |
| V | library | A1 | 1162 |
| V | dictionary | A1 | — |
| V | diary | A2 | — |
| | secretary | A2 | 1193 |
| | boundary | — | 2159 |
| | summary | A2 | 2318 |
| | anniversary | A2 | — |
| | sanctuary | — | — |
| | aviary | — | — |
| | granary | — | — |
| | glossary | — | — |
| | vocabulary | A2 | — |
| | ordinary | B1 | 1646 |
| | primary | B2 | 1067 |
| | secondary | B2 | 2085 |
| | temporary | B1 | 1820 |
| | voluntary | — | 2756 |
| | military | A2 | 758 |
| | solitary | — | — |
| | stationary | — | — |
| | culinary | — | — |
| V | kingdom | A2 | — |
| V | freedom | A2 | 1399 |
| V | wisdom | A2 | — |
| | boredom | B1 | — |
| | stardom | — | — |
| | fandom | — | — |
| | dukedom | — | — |
| | earldom | — | — |
| | chiefdom | — | — |
| | fiefdom | — | — |
| | officialdom | — | — |
| | martyrdom | — | — |
| | serfdom | — | — |
| | thralldom | — | — |
| | christendom | — | — |
| | heathendom | — | — |
| | popedom | — | — |
| | rebeldom | — | — |
| | princedom | — | — |
| V | employee | B2 | 624 |
| V | interviewee | B1 | — |
| V | refugee | B2 | 2736 |
| | trainee | B2 | — |
| | nominee | B2 | — |
| | attendee | — | — |
| | examinee | B2 | — |
| | absentee | B2 | — |
| | addressee | B1 | — |
| | payee | — | — |
| | trustee | — | — |
| | detainee | — | — |
| | evacuee | — | — |
| | retiree | — | — |
| | appointee | — | — |
| | awardee | — | — |
| | devotee | — | — |
| | divorcee | — | — |
| | escapee | — | — |
| | honoree | — | — |
| | inductee | — | — |
| | licensee | — | — |
| | mentee | — | — |
| V | volunteer | B1/B2 | 1962 |
| V | engineer | A1 | 1312 |
| V | pioneer | — | — |
| | mountaineer | — | — |
| | auctioneer | — | — |
| | musketeer | — | — |
| | charioteer | — | — |
| | puppeteer | — | — |
| | racketeer | — | — |
| | profiteer | — | — |
| | mutineer | — | — |
| | sonneteer | — | — |
| | pamphleteer | — | — |
| | privateer | — | — |
| | balladeer | — | — |
| | rocketeer | — | — |
| | marketeer | — | — |
| | gadgeteer | — | — |
| | sloganeer | — | — |

## ピクトグラム

最終 119語のうち、既存の `assets/pictos/`（2,111ファイル）に
対応するファイルがある語は 0件。119語すべて新規作成が必要。
（Batch 5 と同じ確認方法。）

## 検証に使った辞書ソース

- Wiktionary（plumage・foliage の語源、-age の項）
- Etymonline（bumbledom・random・seldom・condom・damage・cabbage・
  sausage・vegan・octogenarian・salary・estuary・buccaneer・career・
  gazetteer・valetudinarian・thralldom・heathendom・popedom・
  rebeldom・charioteer）
- Dictionary.com（bumbledom・octogenarian・salary・estuary・
  valetudinarian・thralldom・heathendom・popedom・rebeldom・
  latitudinarian・inductee・licensee・egalitarianism）
- Merriam-Webster（gadgeteer・charioteer・inductee・egalitarianism・
  sanitarian）
- Cambridge English Dictionary（licensee・egalitarianism）
- Oxford Advanced Learner's Dictionary（charioteer・licensee・
  egalitarianism）
- American Heritage Dictionary（sanitarian・pamphleteer・
  predestinarian）
- Collins English Dictionary（predestinarian・egalitarianism・
  pamphleteer）
- The Free Dictionary／Medical Dictionary（sanitarian）
- WordNet／Wiktionary（sonneteer）

## 状態ファイルの訂正（expansion-driver-state.md 6A 完了の記述）

**訂正なし。** 6A 完了の記述（video 18語、added 120語、計 138語、
`"word"` 276件＝138語×2、PDF 40ページ）は抽出と一致する。
video 18語のリストも抽出 JSON と一致する。

ただし、任務文の「data.json は現在 v1.10.0」は古い情報。
現在の data.json の meta.version は **1.11.0**（110パック、
88接頭辞＋22接尾辞、2,028語）。v1.10.0 は Batch 5 ビルド時の
バージョンで、その後のアプリ側の変更で 1.11.0 になっている。
既存パックのデータは変更していない。

## 検証できなかった点

- culinary・aviary・granary は辞書検索を個別に行わず、標準的な
  ラテン語 -arium 形成＋parts の組み立て可否＋CEFR-J／NGSL 照合で
  維持を判断した（いずれも一般的な辞書語）。
- 一般的な維持語（breakage・package・village・voyage・passage 等）は
  標準的な語形成＋コーパス照合で判断し、個別の辞書検索は行っていない
  （Batch 5 と同じ基準）。
- ピクトグラム 119語分の新規作成はビルド側の作業（本検証の範囲外）。
- 抽出 txt の PDF ページ数はブラウザでは確認できなかったが、
  state ファイルに pdfinfo による 40ページの確認記録があるため、
  本検証では問題としない。
