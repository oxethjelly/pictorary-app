# Batch 6 Run 6B 決定事項（準2級プラス接尾辞 5パック）

検証・クリーンアップスクリプト：`/tmp/extract6b.py`・`/tmp/extract6b2.py`・`/tmp/extract6b3.py`・`/tmp/extract6b4.py`（抽出・2コピー照合）、
`/tmp/build_batch6_run2_clean.py`（クリーンビルド）。
成果物は `tools/batch6-run2-clean.json`。data.json は変更していない。
対象：-ian/-an・-ure・-acy・-ancy/-ency・-esque。
ブリーフは `gemini-brief-grade-pre2plus-suffix-run2.md`、
抽出元は `gemini-grade-pre2plus-suffix-run2-pymupdf.txt`。

## 抽出の方法と問題点

PDF 抽出テキストには `"word"` が 434件ある。内訳は第1回 232件＋修正版 202件。
第1回は 116語×2コピー（プレースホルダー 15語を含む）、修正版は 101語×2コピーで、
件数が一致する。修正版のみを採用した。

- UI 成分 `expand_more` の混入（修正版 ian の American エントリ内に割り込み、
  エントリを切断）。除去して復旧した。
- **別コピーの断片の挿入（スプライス）**：Batch 5 の 5B と同じ現象。修正版では
  コピー1の -ure オブジェクト頭部に -ian added の10語（physician〜guardian）が挿入され、
  コピー1の -ure video（adventure）・added が置き換えられていた。さらにコピー1の
  rembrandtesque・emergency・elegancy・piracy・American の各エントリが途中で途切れ、
  コピー2だけが完全だった。対策：エントリ単位で抽出し、語ごとに2コピーを照合して
  完全な方を採用した。単一コピーしか復旧できなかったのは American・adventure・
  balladesque・cartoon-esque・chaplinesque・elegancy・emergency・piracy・
  rembrandtesque・statuesque の10語で、いずれもその1コピーは全フィールド揃いだった。
  挿入された断片は home 領域にも同一エントリが存在する重複のため、除去しても語は失われない。
- **ユーザー修正指示文の割り込み**：修正版の ian 領域に、ユーザーからの修正依頼文
  （「出力ありがとうございます。ただし、追加語の中に実在語ではないプレースホルダーの
  項目が混ざっています（例：-ure の video の「ature」…」）が2回割り込んでいた。
  American エントリの途中に挟まっていたため、除去して復旧した。
- **行またぎの見出し語**：video 3語は `{` と `"word":` が別行のため、正規表現を
  空白・改行許容にして復旧した（Batch 5 の hexagonal と同じパターン）。
- **確認表の割り込み**：修正版末尾に修正後確認表が2回繰り返される。確認表の語名・語数は
  JSON と一致した（video 13語・added 88語＝101語。ただし German の DROP と
  cartoon-esque の綴り修正により最終は 100語）。
- 抽出できなかったエントリ開始はなし。101語すべてをエントリ単位で回収し、
  2コピー照合で破損を復旧した。

## 検証結果（修正版 101語：video 13 + added 88）

- 構造チェック（最終 100語）：**例文 FAIL 0件**（全100語の例文に見出し語を含むことを
  確認。redundancy の和訳のみ修正して解消）。
  パック内の意味重複 0件。`how` が null のエントリは最終 12件。
  `how` が文字列 "null" のエントリは 0件（すべて JSON null か文字列）。
- 既存 data.json（110パック・2,028語、meta.version 1.11.0）との重複：**0語**。
  （任務文の「v1.10.0」は古い記述。現行 data.json の meta.version は 1.11.0。
  パック数・語数は一致した。）
- video/added の重複：0件。
- コーパス（最終 100語）：CEFR-J 46語、NGSL 26語、両方 24語、どちらもなし 52語。
- ピクトグラム（最終 100語）：いずれも既存ピクトグラムなしのため
  **全て新規**（100語分＋接尾辞サムネイル 5個＝105個）。
  `assets/pictos/` に最終100語のファイルは存在しない（ビルド時に要確認）。

## 動画の語（最終）

- -ian：**musician・politician・librarian**（変更なし）
- -ure：**adventure**（1語のみ。変更なし。2語にしないこと）
- -acy：**privacy・accuracy・democracy**（変更なし）
- -ancy：**emergency・pregnancy・frequency**（変更なし）
- -esque：**picturesque・grotesque・statuesque**（変更なし）

ブラウザ報告の video 語（-acy literacy、-ancy efficiency・urgency）は誤りで、
修正後確認表と JSON の video 3語は -acy privacy・accuracy・democracy、
-ancy emergency・pregnancy・frequency であることを確認した
（literacy・efficiency・urgency はいずれも added。抽出 txt の JSON を正とした）。

## 条件付き video 語の確認

Batch 3・4・5 と同じ扱い：実在し、分解が透明で、基部が基本語ならアプリには
採用し、note に条件付きの旨を残す。級の再確認は将来の動画制作時に行う。
**video 13語はすべて条件付き**（任務文の指定どおり）。

- musician（CEFR-J A1、NGSL 2350位）、politician（B1、1812位）、librarian（B1）：
  いずれも辞書で実在と分解の透明性を直接確認済み。music は基本語、politician は
  politic + -ian（Wiktionary・Etymonline 確認済み）、librarian は library の結合形
  librari- + -an。CEFR-J の収録はあるが、CEFR レベルだけでは英検準2級プラスの
  配当は確認できないため、条件付きは解消しない。
- adventure（A2、NGSL 2667位）：advent + -ure で組み立てられる。追加候補の
  準2級プラス配当が未確認のため 1語のまま（Gemini 確認表どおり）。
- privacy（B1）、accuracy（B1）、democracy（B1、NGSL 1864位）：
  privacy は priv- + -acy、accuracy は accurac- + -y（-acy 系、基部境界に注意の旨は
  note に残した）、democracy は demo- + -cracy（ギリシャ語 dēmokratía、dēmos「民衆」+
  kratos「支配」— Etymonline 確認済み）。いずれも条件付きは解消しない。
- emergency（A2、NGSL 1891位）、pregnancy（NGSL 2743位）、frequency（B1、NGSL 2295位）：
  emergenc- + -y、pregnanc- + -y、frequenc- + -y で組み立てられる。frequency の
  -ent/-cy 派生境界は parts の修正で解消した（下記 FIXES 参照）。いずれも条件付きは解消しない。
- picturesque（B2）、grotesque、statuesque：pictur- + -esque、grot- + -esque、
  statu- + -esque で組み立てられる。grotesque・statuesque は CEFR-J・NGSL の
  いずれにも未収録のため、級の再確認は動画制作時に行う。

## DROPS（除外する語・1件）

- German（-ian added）：-an の語ではない。Etymonline・Merriam-Webster・Wiktionary 確認：
  "German"（ドイツ人）はラテン語 Germanus（カエサルが用いた部族名、語源不詳）に由来し、
  基部 "Germ" + -an という分解は存在しない。Gemini 自身も「分解が不確か（現代英語では
  基部と接尾辞の境界が曖昧）」と注記していた。Batch 5 の homoiothermal（homoio- 由来）と
  同じ扱い。国籍語は他に 11語あるため、パックの語数は十分。

なお、cartoon-esque は DROP ではなく標準綴り cartoonesque への修正（下記 FIXES 参照）。

## FIXES（修正する語）

### 綴りの修正

- cartoon-esque → **cartoonesque**：Wiktionary は "cartoonesque" を見出し語とする
  （cartoonish の類語）。ハイフンつき "cartoon-esque" は辞書の見出し語ではないため、
  標準綴りに修正した（Batch 5 の fulness → fullness と同じ扱い）。
  例文も "The bounce felt cartoonesque." に修正。parts は cartoon + -esque で
  組み立てられる。

### 意味の修正

- exposure（-ure）：意味を「さらすこと」→ **「さらされること」** に変更。
  exposure は「さらされる状態」が辞書の第一義（Oxford Learner's）。
  how も「さらすこと」→「さらすこと」→ **「さらすこと」→「さらされること」** に変更。

### parts の修正（分解が語を組み立てられる形に）

Gemini の parts は語末母音の脱落を反映しておらず、連結しても見出し語に
ならないものが多かった。Batch 5 と同じく、母音脱落語は結合形にし、
欠けた接尾辞の part を補って組み立てられる形にした（58語）。
接尾辞の gloss は data.json の前例に準拠（-y「〜の状態」ほか）。

国籍語（-ian/-an）：

- American：America + -an → **Americ- + -an**（語末 e 脱落）
- Canadian：Canada + -an → **Canad- + -ian**（語末 a 脱落。-ian がつく）
- Italian：Italy + -an → **Itali- + -an**（y → i）
- Asian：Asia + -an → **Asi- + -an**（語末 a 脱落）
- European：Europe + -an → **Europ- + -ean**（語末 e 脱落、-ean）
- Australian：Australia + -an → **Australi- + -an**（語末 a 脱落）
- African：Africa + -an → **Afric- + -an**（語末 a 脱落）
- Indian：India + -an → **Indi- + -an**（語末 a 脱落）
- Korean：Korea + -an → **Kore- + -an**（語末 a 脱落）
- Russian：Russia + -an → **Russi- + -an**（語末 a 脱落）
- Brazilian：Brazil + -ian のまま（改行混入のみ修復）

職業・人の語（-ian/-an）：

- politician（video）：politics + -ian → **politic + -ian**。
  Wiktionary「politic + -ian」、Etymonline「politics + -ian」。
  politic + ian で組み立てられる。
- librarian（video）：library + -arian → **librari- + -an**（y → i）
- comedian：comedy + -ian → **comedi- + -an**（y → i）
- historian：history + -ian → **histori- + -an**（y → i）
- mathematician：mathematics + -ian → **mathematic- + -ian**
- veterinarian：veterinary + -arian → **veterinari- + -an**（y → i）
- vegetarian：vegetable + -arian → **vegetari- + -an**（vegetable の結合形）
- magician：magic + -ian のまま（改行混入のみ修復）

-ure：

- closure：close + -ure → **clos- + -ure**
- exposure：expose + -ure → **expos- + -ure**
- fixture：fix + -ure → **fix + -ture**
- furniture：furnish + -ure → **furnit- + -ure**（furnish の語幹 furnit-）
- mixture：mix + -ure → **mix + -ture**
- treasure：接尾辞の gloss「〜」→ **「〜のもの」**（treas- + -ure）

-acy（-ate 系形容詞は語幹 + -y、-acy が残るものは語幹 + -acy）：

- accuracy（video）：accurat- + -y → **accurac- + -y**
- adequacy：adequate + -acy → **adequac- + -y**
- delicacy：delicate + -acy → **delicac- + -y**
- intimacy：intimate + -acy → **intimac- + -y**
- obstinacy：obstinate + -acy → **obstinac- + -y**
- literacy：literate + -acy → **literac- + -y**
- celibacy：celibate + -acy → **celibac- + -y**
- piracy：pirate + -acy → **pirac- + -y**
- supremacy：supreme + -acy → **suprem- + -acy**
- conspiracy：conspire + -acy → **conspir- + -acy**
- efficacy：efficacious + -acy → **efficac- + -y**
- diplomacy：diplomat + -acy → **diplomac- + -y**
- lunacy：lunar + -acy → **lun- + -acy**（ラテン語 luna「月」）

-ancy/-ency（-ant/-ent 系形容詞は語幹 + -y。tendency のみ tend + -ency のまま）：

- emergency（video）：emergent + -cy → **emergenc- + -y**
- pregnancy（video）：pregnant + -cy → **pregnanc- + -y**
- frequency（video）：frequent + -cy → **frequenc- + -y**
- latency：latent + -cy → **latenc- + -y**
- fluency：fluent + -cy → **fluenc- + -y**
- efficiency：efficient + -cy → **efficienc- + -y**
- consistency：consistent + -cy → **consistenc- + -y**
- urgency：urgent + -cy → **urgenc- + -y**
- decency：decent + -cy → **decenc- + -y**
- constancy：constant + -cy → **constanc- + -y**
- brilliancy：brilliant + -cy → **brillianc- + -y**
- elegancy：elegant + -cy → **eleganc- + -y**
- redundancy：redundant + -cy → **redundanc- + -y**
- dependency：dependent + -cy → **dependenc- + -y**
- occupancy：occupant + -cy → **occupanc- + -y**
- buoyancy：buoyant + -cy → **buoyanc- + -y**
- currency：current + -cy → **currenc- + -y**
- hesitancy：hesitant + -cy → **hesitanc- + -y**
- infancy：infant + -cy → **infanc- + -y**
- vacancy：vacant + -cy → **vacanc- + -y**
- agency：agent + -cy → **agenc- + -y**

-esque（語末 e 脱落語は結合形に）：

- picturesque（video）：picture + -esque → **pictur- + -esque**（語末 e 脱落）
- grotesque（video）：grotto + -esque → **grot- + -esque**
  （grotto「洞窟」の語幹 grot-。イタリア語 grotta 由来の借用語）
- statuesque（video）：statue + -esque → **statu- + -esque**（語末 e 脱落）
- burlesque：burle + -esque → **burl- + -esque**
  （イタリア語 burlesco、burla「冗談」由来の借用語）

### how の修正・設定

- exposure（-ure）：意味の修正にあわせて「さらすこと」→「さらすこと」を
  **「さらすこと」→「さらされること」** に変更（上記「意味の修正」参照）。
- diplomacy（-acy）：parts の修正にあわせて「外交官の職務」→「外交」を
  **「外交の状態」→「外交」** に変更。
- agency（-ancy）：parts の修正にあわせて「代理人の組織」→「代理店」を
  **「代理する立場」→「代理店」** に変更。
- veterinarian（-ian）：parts の修正にあわせて「獣医の人」→「獣医」を
  **「獣医学の人」→「獣医」** に変更。
- democracy（video）：how が null だったため **「民衆の支配」→「民主主義」** を設定。
  Etymonline：ギリシャ語 dēmokratía、dēmos「民衆」+ kratos「支配」。
- aristocracy：how が null だったため **「最良の者の支配」→「貴族政治」** を設定。
- autocracy：how が null だったため **「自己の支配」→「専制政治」** を設定。
- bureaucracy：how が null だったため **「役所の支配」→「官僚制」** を設定。

### 例文の修正

- redundancy（-ancy）：和訳が英文とずれていたため、
  "バックアップは冗長性の欠如を防ぐ。" →
  **"バックアップサーバーは冗長性の欠如による障害を防ぐ。"**
  （"Backup servers prevent redundancy failure." にあわせた原文の修復。
  動画制作時に台本側と突き合わせること。）
- cartoonesque（-esque）：綴り修正にあわせて例文も修正
  （"The bounce felt cartoon-esque." → "The bounce felt cartoonesque."）。

### 空白・改行の修復（PDF 抽出の行つなぎ）

- 94エントリで文字列内の改行・空白欠落を修復した
  （英語は空白で、日本語は無空白でつないだ。Batch 5 と同じ規則）。
  対象：example.en/ja、how、note、parts の t/g。
  例："He is\nan American citizen." → "He is an American citizen."、
  "-\nian" → "-ian"、"抽象的で\n\nピクトグラム化しにくい" →
  "抽象的でピクトグラム化しにくい"。
  clean JSON に改行・二重空白の残存はないことを全100語で確認した。
  （表示上の文字化けは出力時の表示上のもので、JSON 本体に U+FFFD はないことを
  コードポイントで確認済み。）

### note の修正・追加

- librarian（video）・picturesque（video）・grotesque（video）・statuesque（video）：
  条件付きの note に結合形の説明を追加（y → i、語末 e 脱落、grot- の語幹）。
- 国籍語 10語（American・Canadian・Italian・Asian・European・Australian・African・
  Indian・Korean・Russian）：結合形の説明を note に追加（語末母音の脱落、y → i、-ean）。
- comedian・historian・veterinarian・vegetarian：結合形の説明を note に追加。
- furniture：note に「furnish の語幹 furnit-（フランス語 fournir 由来）。」を追加。
- diplomacy：note に「フランス語 diplomatie 由来。」を追加。
- lunacy：note に「ラテン語 luna「月」由来（月の影響で気が狂うという古い考え）。」を追加。
- burlesque：note に「イタリア語 burlesco（burla「冗談」）由来の借用語。」を追加。
- elegancy：note に「まれな語（elegance の古い異形）。」を追加。
- rembrandtesque：note を「まれな語（Reverso: Rare。WordNet に見出し語あり）。」に設定。

## KEPT（条件付きだが維持する語）

- 条件付き video 13語（musician・politician・librarian・adventure・privacy・accuracy・
  democracy・emergency・pregnancy・frequency・picturesque・grotesque・statuesque）：
  上記「条件付き video 語の確認」参照。いずれも実在し分解が透明。級の再確認は動画制作時。
- 分解が不確かとされた語の決着（Gemini 確認表より）：
  - -ian German：DROP（上記 DROPS 参照）。ラテン語 Germanus 由来で -an の語ではない。
  - -acy accuracy：accurac- + -y に修正して維持。note の「基部境界に注意」は残した。
  - -acy democracy／aristocracy／autocracy／bureaucracy：-cracy 合成語として維持。
    demo- + -cracy、aristo- + -cracy、auto- + -cracy、bureau + -cracy で組み立てられ、
    how も設定済み。democracy は Etymonline で直接確認済み。
  - -ancy frequency：frequenc- + -y に修正して維持。-ent/-cy 派生境界は解消した。
    emergency（emergenc- + -y）も同様に維持。
- 固有名詞派生の -esque added 5語：いずれも辞書で直接確認済みで維持。
  - Disneyesque：OED に認められた語（Grammarphobia・hilotutor 確認）。
  - rembrandtesque：WordNet 3.0 に見出し語あり（"in the manner of Rembrandt"）、
    Merriam-Webster の語彙リストにも収録。Reverso では Rare とされるため、
    note に「まれな語」と記録した。Springer・Georgetown 大学・Crystal Bridges 美術館の
    刊行物での実用例も確認済み。
  - chaplinesque：OED の -esque 用例リストに掲載（Grammarphobia 確認）。
  - balladesque：Wiktionary に見出し語あり（"Resembling or characteristic of a ballad"）。
  - cartoonesque：Wiktionary に見出し語あり（cartoonish の類語）。標準綴りに修正して維持。
  なお Kafkaesque は Oxford Learner's の -esque 項の用例、Romanesque・arabesque・
  burlesque は確立した借用語として維持。
- elegancy：まれな語だが維持。Dictionary.com・Collins に見出し語あり（elegance の異形）。
  Etymonline：elegance の古い形は elegancy（15世紀初め）。note に「まれな語」と記録した。
- 借用語の -acy 語（legacy・fallacy・pharmacy）：-acy の綴りパターンとして維持。
  legacy は leg- + -acy、fallacy は fall- + -acy、pharmacy は pharm- + -acy で
  組み立てられる。いずれも標準的な辞書語。
- 抽象・専門語だが標準的な辞書語として維持：aristocracy・autocracy・bureaucracy・supremacy・
  conspiracy・efficacy・celibacy・lunacy・obstinacy・brilliancy・buoyancy・latency ほか。
  絵にしにくい旨の note は 36語に残っている（ビルド時のコンタクトシートで目視確認すること）。
- **Batch 6 内の重複（ビルドコーディネーターへの連絡事項）**：librarian と vegetarian は
  6A の -arian パックの video 語でもある（state ファイル 6A 完了記述および
  `/tmp/batch6_entries.json` で確認）。本ランでは任務文の DROP 条件（data.json との重複）に
  該当しないため両語とも維持し、clean JSON に含めた。data.json には intersection が
  inter- と pre2-inter- の2パックに重複して収録されている前例がある。
  ビルド時に -arian パックとの扱い（両方に置くか、片方に寄せるか）を決めること。

## 意味が近い語の扱い（クイズの衝突）

Batch 3・4・5 と同じく、意味が完全重複する語は落とし、日本語の意味が
区別できる語は維持する。パック内の意味重複は 0件だった。

- constancy（「不変性」）vs consistency（「一貫性」）：日本語の意味が区別できるため維持。
- elegancy（「優雅さ」）vs elegance：elegance は本パックにないため衝突なし。維持。
  （elegance が将来のパックに入る場合は重複に注意すること。）
- legacy（「遺産」）vs treasure（-ure「宝物」）：パックが異なるためクイズの衝突はない
  （Batch 5 の「パック間の同一意味は対応不要」と同じ扱い）。維持。
- failure（-ure「失敗」）vs fallacy（-acy「誤謬」）：意味が異なるため維持。
- emergency（video「緊急事態」）vs urgency（added「緊急性」）：
  「緊急事態」と「緊急性」で区別できるため維持。
- accuracy（video「正確さ」）vs consistency（added「一貫性」）：意味が異なるため維持。

## 例文について

- PDF 抽出の行つなぎによる空白欠落は、抽出時の修復で解消済み
  （英語は空白で、日本語は無空白でつないだ）。clean JSON に
  空白欠落の残存はないことを全100語で確認した。
- redundancy の和訳と cartoonesque の例文のみ修正した
  （上記 FIXES 参照）。いずれも原文の修復であり、辞書の用例からの引用ではない。
  動画制作時に台本側と突き合わせること。
- 活用形・複数形の例文は、Batch 3・4・5 と同じく自然な英語の例文として
  維持し、修正しない（例：capture の "The photo captured the sunset."、
  fixture の "Light fixtures hang from the ceiling."）。

## how: null について

12件のエントリで how が null（key は存在、値は null）：
adventure・nature・future・treasure・lecture・architecture（-ure）、
legacy・fallacy・pharmacy・lunacy（-acy）、grotesque・burlesque（-esque）。
Batch 3・4・5 と同じく、データモデル上は how=None を null として許容し、
ビルド時の対応は不要。democracy・aristocracy・autocracy・bureaucracy の
how は設定済み。

## コーパス照合結果（CEFR-J・NGSL の有無を語ごとに記録）

最終 100語：CEFR-J 46語、NGSL 26語、両方 24語、どちらもなし 52語。
CEFR-J は品詞ごとに複数ある場合は最も低いレベルを採用。
CEFR-J・NGSL の未収録は「その級でない」ことの証明にはならない。

| 接尾辞 | section | word | CEFR-J | NGSL |
|---|---|---|---|---|
| ian | video | musician | A1 | 2350 |
| ian | video | politician | B1 | 1812 |
| ian | video | librarian | B1 | — |
| ian | added | American | — | — |
| ian | added | Canadian | — | — |
| ian | added | Italian | — | — |
| ian | added | Asian | — | — |
| ian | added | European | — | — |
| ian | added | Australian | — | — |
| ian | added | African | — | — |
| ian | added | Brazilian | — | — |
| ian | added | Indian | — | — |
| ian | added | Korean | — | — |
| ian | added | Russian | — | — |
| ian | added | physician | B2 | — |
| ian | added | magician | B1 | — |
| ian | added | comedian | B1 | — |
| ian | added | historian | B1 | 2360 |
| ian | added | mathematician | B1 | — |
| ian | added | electrician | B2 | — |
| ian | added | technician | — | — |
| ian | added | veterinarian | — | — |
| ian | added | vegetarian | B1 | — |
| ian | added | guardian | — | — |
| ure | video | adventure | A2 | 2667 |
| ure | added | picture | A1 | 509 |
| ure | added | nature | A2 | 666 |
| ure | added | future | A1 | 370 |
| ure | added | culture | A1 | 568 |
| ure | added | failure | B1 | 1239 |
| ure | added | pleasure | A1 | 1283 |
| ure | added | pressure | A2 | 809 |
| ure | added | measure | B1 | 532 |
| ure | added | treasure | A2 | — |
| ure | added | furniture | A2 | 2166 |
| ure | added | departure | B1 | — |
| ure | added | closure | B2 | — |
| ure | added | exposure | — | 2307 |
| ure | added | mixture | B2 | 2520 |
| ure | added | fixture | — | — |
| ure | added | capture | B1 | 1658 |
| ure | added | lecture | B1 | 2378 |
| ure | added | sculpture | B1 | — |
| ure | added | architecture | A2 | 2427 |
| ure | added | signature | B1 | — |
| acy | video | privacy | B1 | — |
| acy | video | accuracy | B1 | — |
| acy | video | democracy | B1 | 1864 |
| acy | added | piracy | B2 | — |
| acy | added | legacy | — | — |
| acy | added | diplomacy | — | — |
| acy | added | literacy | — | — |
| acy | added | obstinacy | — | — |
| acy | added | delicacy | B2 | — |
| acy | added | intimacy | — | — |
| acy | added | adequacy | — | — |
| acy | added | fallacy | — | — |
| acy | added | conspiracy | — | — |
| acy | added | supremacy | — | — |
| acy | added | aristocracy | B2 | — |
| acy | added | autocracy | — | — |
| acy | added | bureaucracy | B2 | — |
| acy | added | pharmacy | B1 | — |
| acy | added | lunacy | — | — |
| acy | added | celibacy | — | — |
| acy | added | efficacy | — | — |
| ancy | video | emergency | A2 | 1891 |
| ancy | video | pregnancy | — | 2743 |
| ancy | video | frequency | B1 | 2295 |
| ancy | added | vacancy | B1 | — |
| ancy | added | buoyancy | — | — |
| ancy | added | latency | — | — |
| ancy | added | fluency | B2 | — |
| ancy | added | efficiency | B1 | 2254 |
| ancy | added | consistency | — | — |
| ancy | added | currency | B1 | 2144 |
| ancy | added | agency | A2 | 970 |
| ancy | added | urgency | — | — |
| ancy | added | tendency | B1 | 2408 |
| ancy | added | decency | — | — |
| ancy | added | constancy | — | — |
| ancy | added | brilliancy | — | — |
| ancy | added | elegancy | — | — |
| ancy | added | infancy | — | — |
| ancy | added | redundancy | — | — |
| ancy | added | dependency | — | — |
| ancy | added | occupancy | — | — |
| ancy | added | hesitancy | — | — |
| esque | video | picturesque | B2 | — |
| esque | video | grotesque | — | — |
| esque | video | statuesque | — | — |
| esque | added | burlesque | — | — |
| esque | added | arabesque | — | — |
| esque | added | Kafkaesque | — | — |
| esque | added | Romanesque | — | — |
| esque | added | Disneyesque | — | — |
| esque | added | rembrandtesque | — | — |
| esque | added | chaplinesque | — | — |
| esque | added | balladesque | — | — |
| esque | added | cartoonesque | — | — |

## パック数・語数（最終）

- -ian：video 3 + added 21 = 24
- -ure：video 1 + added 20 = 21
- -acy：video 3 + added 18 = 21
- -ancy：video 3 + added 19 = 22
- -esque：video 3 + added 9 = 12
- 合計：**100語**（video 13 + added 87）。既存 2,028語と合わせて
  **2,128語**。
- ピクトグラム：100語分＋接尾辞サムネイル 5個＝105個
  （最終 100語はいずれも既存ピクトグラムなしのため全て新規）。

## パックのメタ情報

5パックの id / label / meaning / statement / picto / kind /
next チェーンはビルド時に決定すること（本ドキュメントでは定めない）。
既存の接尾辞パックは `suf-` + 接尾辞の id 形式（suf-ful・suf-less ほか 22パック）。
意味（statement）は各接尾辞の意味：-ian/-an「〜の人／〜に関する」、
-ure「〜すること・〜の結果」、-acy「〜であること・状態」、
-ancy/-ency「〜であること・状態」、-esque「〜風の・〜のような」。
-ian/-an は "ian"、-ancy/-ency は "ancy" とすること
（Batch 4 の syn-/sym- 前例：代表形1つ）。

## 第1回プレースホルダーの除外確認記録

第1回には 116語（×2コピー＝232件）があった。うち 15語は第1回のみに出現し、
修正版（101語×2コピー＝202件）には含まれないことを確認した。
15語はいずれも meaning「分からない」、parts 空、example 空で、
Gemini 自身が除外の note をつけていた。修正版のみ採用したため、
clean JSON には 15語とも含まれていない。

| 語 | Gemini の note（第1回） | 除外理由 |
|---|---|---|
| ature | 条件付き（実在語として不適切・除外対象のためvideoは2語に留める） | 実在語でないプレースホルダー（-ure video） |
| obstetrics | 接尾辞-acyに非該当のため除外（代替なし） | -acy の語ではない（産科学） |
| legacy_note | 重複回避のため除外 | メタ的な注記項目で単語ではない |
| pregnancy_alt | videoと重複のため除外 | video の pregnancy と重複 |
| caricaturesque | 一般的な辞書見出し語として不確かなため除外 | 辞書見出し語として不確か |
| fairytale-esque | 一般的な辞書見出し語として不確かなため除外 | 辞書見出し語として不確か |
| folklore-esque | 一般的な辞書見出し語として不確かなため除外 | 辞書見出し語として不確か |
| medievalesque | 一般的な辞書見出し語として不確かなため除外 | 辞書見出し語として不確か |
| monumentalesque | 一般的な辞書見出し語として不確かなため除外 | 辞書見出し語として不確か |
| novelletesque | 一般的な辞書見出し語として不確かなため除外 | 辞書見出し語として不確か |
| poster-esque | 一般的な辞書見出し語として不確かなため除外 | 辞書見出し語として不確か |
| storybook-esque | 一般的な辞書見出し語として不確かなため除外 | 辞書見出し語として不確か |
| Dickensian | 接尾辞が-esqueではなく-ian系のため除外 | -esque の語ではない |
| cinematographic | 接尾辞-esqueに非該当のため除外 | -esque の語ではない |
| operatic | 接尾辞-esqueに非該当のため除外 | -esque の語ではない |

なお、第1回と修正版で video 13語は同一（各 2回ずつ＝計 4回出現することを確認）。
修正版にのみ出現する語は 0語（修正版は第1回の部分集合）。
第1回の -esque 造語 8語（caricaturesque・fairytale-esque・folklore-esque・medievalesque・
monumentalesque・novelletesque・poster-esque・storybook-esque）は修正版ではすべて消え、
かわりに辞書確認の取れた balladesque・cartoonesque などが入っている。

## 状態ファイルの訂正（expansion-driver-state.md 6B 完了の記述）

状態ファイルの 6B 完了の記述（2026-12-25 05:41）は概ね正しいが、
本検証で以下のとおり補足・訂正する。ビルド担当は訂正後の数値を使うこと。
（本ドキュメントに明記するのみで、状態ファイル自体は編集していない。）

- 「video 13語＋追加88語＝計101語」→ 生語数としては正しいが、
  検証で German を DROP（-an の語ではない）し、cartoon-esque を標準綴り
  cartoonesque に修正したため、最終は **100語（video 13＋added 87）**。
- 「Batch 6 全ラン完了（6A 138語＋6B 101語＋6C 138語＋6D 132語＋6E 161語＝計670語）」→
  6B を 100語に訂正すると Batch 6 合計は **669語**。
- 「video 13語すべてが抽出 txt の JSON に4回ずつ存在」→ 確認済み。
  第1回・修正版とも各 2回ずつ、計 4回。
- 「プレースホルダー4語は2回のみ（第1回のみに出現）」→ 正確にはプレースホルダー類は
  **15語**（上記「第1回プレースホルダーの除外確認記録」参照）。任務文で挙げられた
  4語（ature・obstetrics・legacy_note・pregnancy_alt）のほか、-esque の造語 8語
  （caricaturesque・fairytale-esque・folklore-esque・medievalesque・
  monumentalesque・novelletesque・poster-esque・storybook-esque）と Dickensian・
  cinematographic・operatic が第1回のみに出現し、修正版には含まれない。
- 「data.json v1.10.0」→ 任務文の記述は古く、現行 data.json の meta.version は
  **1.11.0**（110パック・2,028語は一致）。
- 6A との重複：librarian・vegetarian は 6A の -arian パックの video 語でもある
  （上記 KEPT 参照）。ビルドコーディネーターが判断すること。

## 検証に使った辞書ソース

- Etymonline：politician（politics + -ian）・democracy（dēmokratía、dēmos + kratos）・
  German（Latin Germanus、語源不詳）・elegancy（elegance の古い形）・-esque 接尾辞項。
- Wiktionary：politician（politic + -ian）・balladesque・cartoonesque（cartoonish の類語）・
  German（Latin Germānus）。
- Merriam-Webster：German・rembrandtesque（語彙リストに収録）。
- Dictionary.com：elegancy（見出し語あり）。Collins English Dictionary：elegance or elegancy。
- Reverso English Dictionary：rembrandtesque（Rare、"resembling Rembrandt's use of light and shadow"）。
- WordNet 3.0：rembrandtesque（"in the manner of Rembrandt"）。
- Grammarphobia（OED 引用）：-esque の用例に Chaplinesque・Disneyesque。
- Oxford Learner's Dictionaries：-esque 項の用例に statuesque・Kafkaesque。
- AdeptWrite：確立した -esque 語の一覧（picturesque・statuesque・grotesque・burlesque・
  arabesque・Romanesque ほか）、綴り規則（語末 e 脱落、固有名詞は大文字を維持）。
- コーパス：CEFR-J Wordlist v1.5（`tools/cefr-j-wordlist-v1.5.csv`）、
  NGSL 1.2（`tools/ngsl-rank.csv`）。

## 検証できなかった点

- 辞書で個別に確認したのは以下の語（条件付き video 13語＋DROPS 候補 German＋
  固有名詞派生の -esque 5語＋elegancy＋意味・parts を修正した語）。
  残りの added 語は、表層の分解が語を組み立てられること
  （parts 連結チェック）と標準的なギリシャ語・ラテン語の語形成、
  および CEFR-J・NGSL の収録状況とあわせて確認した。
  個別の辞書ページを開いての確認はしていない語：
  American・Canadian・Italian・Asian・European・Australian・African・Brazilian・
  Indian・Korean・Russian・physician・magician・comedian・historian・mathematician・
  electrician・technician・guardian・librarian・picture・nature・future・culture・failure・
  pleasure・pressure・capture・closure・departure・fixture・furniture・lecture・
  measure・mixture・sculpture・treasure・architecture・signature・legacy・literacy・
  obstinacy・delicacy・intimacy・adequacy・fallacy・conspiracy・supremacy・
  aristocracy・autocracy・bureaucracy・celibacy・pharmacy・accuracy・lunacy・
  diplomacy・piracy・efficacy・latency・fluency・
  efficiency・consistency・urgency・tendency・decency・constancy・brilliancy・
  redundancy・dependency・occupancy・buoyancy・currency・hesitancy・infancy・
  vacancy・agency・arabesque・emergency・pregnancy・frequency。
  ただし politician・democracy・picturesque・grotesque・statuesque・burlesque は
  上記のとおり辞書で直接確認済み。
- exposure の意味修正（「さらすこと」→「さらされること」）と redundancy の和訳修正は、
  辞書の第一義・英文との整合による修復であり、辞書の用例からの引用ではない。
  動画制作時に台本側と突き合わせること。
- NGSL の順位は `tools/ngsl-rank.csv`（2809語）の収録有無のみで
  確認し、個別の順位は記録していない（収録語は26語）。
- CEFR-J・NGSL の未収録は「その級でない」ことの
  証明にはならない。条件付き video 13語の級レベルは
  動画制作時に再確認すること。
- Gemini 確認表の「絵にしにくい語」は note に反映済みだが、
  ピクトグラムの作りやすさ自体の目視確認はビルド時のコンタクトシートで行うこと。
- added の順序は、抽出テキスト内での初出順（修正版のコピー1の順序）とした。
  PDF 抽出の交錯のため、コピー間で順序がずれる箇所があるが、語の集合は一致している。

## コーディネーター決定：6A -arian パックとの重複解消（2026-12-25）

- librarian は -arian パックの video 語でもあるため、-ian video から外した（-arian 側に残す）。
- vegetarian は -arian パックの video 語でもあるため、-ian added から外した（vegetarian は -arian の語）。
- 代わりに historian（CEFR-J B1、history→histori-＋-an、分解透明）を -ian added から video へ昇格。video は musician・politician・historian の3語。
- これにより 6B は video 13＋added 85＝98語、Batch 6 全体は 616語になる。clean JSON にはこの決定を適用済み（historian の note に昇格の旨を記録）。
