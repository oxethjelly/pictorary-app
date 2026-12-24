# Batch 5 Run 5A 決定事項（準1級接頭辞 6パック）

検証・クリーンアップスクリプト：`/tmp/build_batch5_clean.py`
（抽出は `/tmp/extract_batch5.py`。成果物は
`tools/batch5-run1-clean.json`。data.json は変更していない。）
対象：ambi-・arch-・be-・cata-・di-・dys-。
ブリーフは `gemini-brief-grade-pre1-prefix-run1.md`、
抽出元は `gemini-grade-pre1-prefix-run1-pymupdf.txt`。
台本は `~/workspace/goals/youtube/gemini-roadmaps/grade-pre1-vocab/v3-prefix-7/`
の bonus-short-scbt-grade-pre1-{ambi,arch,be,cata,di}-script-v3/v4.md。

## 抽出の方法と問題点

PDF 抽出テキストには各 JSON エントリが2回繰り返し出現する
（`"word"` 100件＝50語×2）。また以下の汚染があった：

- UI 成分 `expand_more` の混入、行つなぎの空白落ち（英語は空白で、
  日本語は無空白で修復）、文字列内の改行。
- 途中で途切れたエントリ（ambivert・patriarch・bedazzle・dioxide・
  dyspnea・dystrophy の片コピー）。もう一方のコピーから復旧した
  （Batch 4 と同じ方法）。
- **フィールドが混ざった破損コピー**：archbishop の片コピーに
  patriarch の meaning・parts・how・example が混入
  （meaning が「家長」になっている）。自己整合性スコア
  （例文に見出し語を含む等）で破損コピーを棄却し、 clean なコピー
  （meaning「大司教」）を採用した。
- **Gemini の最終確認表の語名は抽出 JSON の語名と一致しない**
  （語数は一致）。確認表は arch- に archway・archenemy・archduke・
  archrival・archaeology・architect・archangel、di- に divide・
  diverse・dialogue・diameter・diagonal・diagram・dialog・divorce と
  記載するが、抽出 txt にはこれらの語は0回。確認表の語名は使わず、
  抽出 txt 内の JSON を正とした（任務文・state ファイルの通り）。
- ambivert の例文和訳に先頭空白が残っていた（`expand_more` 除去の
  残り）。strip して修復した。
- **dys- video 3語は任務文・state ファイルの記載と異なる。**
  任務文・state ファイルは dys- video 3語を
  dyslexia・dyspepsia・dysfunction とするが、実際の抽出 JSON の
  video は **dysfunction・dyslexia・dystopia** で、dyspepsia は
  added にある。最終確認表も video＝dysfunction, dyslexia, dystopia
  としており、JSON と一致する。clean JSON・本書は実際の PDF 内容を
  採用する。**state ファイルの 5A 記述は修正が必要**
  （下記「状態ファイルの訂正」参照）。
- **arch-・be-・di- の video はブリーフの2語ではなく台本 v4 の3語。**
  ブリーフは arch- architectural・archipelago、be- bewilder・
  belittle、di- dilemma・dichotomy の2語のみとするが、台本 v4
  （2026-12-23 作成、ユーザー決定 2026-12-23 21:34
  「接頭辞・語根ショートはすべて英単語3語。2語に減らさないこと」）
  では arch- に **architect**、be- に **befriend**、di- に
  **dioxide** が3語目として追加されている。befriend・dioxide は
  Gemini の added にあったため video へ移動した。architect は
  抽出にないため台本 v4 から新規にエントリを作成した（意味・分解・
  how は台本 v4、例文は台本になしのため新規作成し note に記録）。
  video の語は台本が固定するものなので、台本 v4 を正とした。
  Batch 3 の前例（固定 video 語を added から video へ移動）と同じ扱い。

抽出結果は生 50語：dys- video 3＋added 47
（ambi- 5・arch- 8・be- 10・cata- 8・di- 8・dys- added 8）。
台本の固定 video 13語（ambi- 3・arch- 3・be- 2・cata- 3・di- 2。
befriend・dioxide は added からの移動、architect は台本からの新規作成）
を加えると検証対象 63語、最終 60語（DROPS 3語を除く）。

## 検証結果（生データ 50語：video 3 + added 47、台本 video 13語を加えて 63語）

- 構造チェック：**例文 FAIL 0件**（最終60語の例文に見出し語または
  活用形を含むことを確認）。パック内の意味重複 0件（下記「意味が近い語の扱い」
  参照）。`how` が null のエントリは最終 2件（ambition・catacomb）。
- 既存 data.json（87パック・1642語）との重複：**2語**
  （ambitious→`suf-ous`、monarch→`pre2-mono`）→ 両方 DROP。
- ラン内の video/added 重複：befriend（be-）、dioxide（di-）が
  added にあり、台本 v4 の video 語でもあるため video へ移動し
  added 側は除去。video/added の重複は解消済み。
- コーパス（最終 60語）：CEFR 12語（A1 1・A2 1・B1 4・B2 6）、
  NGSL 1語、両方 1語、NGSLのみ 0語、どちらもなし 48語。
  （下記「コーパス照合結果（語ごと）」参照。）
- ピクトグラム（最終 60語）：いずれも既存ピクトグラムなしのため
  **全て新規**（60語分＋接頭辞サムネイル 6個＝66個）。
  `assets/pictos/`（1702ファイル）に最終60語のファイルは存在しない
  ことをスクリプトで照合済み。

## 動画の語（最終）

- ambi-: **ambiguous・ambivalent・ambiguity**（台本 v3 の3語。変更なし）
- arch-: **architectural・archipelago・architect**（台本 v4 の3語。
  architect はブリーフの2語にはなく、台本 v4 で追加された3語目）
- be-: **bewilder・belittle・befriend**（台本 v4 の3語。
  befriend は added から移動）
- cata-: **catastrophe・catalogue・catalyst**（台本 v3 の3語。変更なし）
- di-: **dilemma・dichotomy・dioxide**（台本 v4 の3語。
  dioxide は added から移動）
- dys-: **dysfunction・dyslexia・dystopia**（Gemini 選定の3語。
  3語すべて条件付き。下記参照）

## 条件付き video 語の扱い

Batch 1・2・3・4 と同じ扱い：実在し、分解が透明で、基部が基本語なら
アプリには採用し、note に条件付きの旨を残す。級の再確認は将来の
動画制作時に行う。準1級≒B2 とし、B2 は準1級レベル内、C1 は条件付き、
B1 は「1段易しい」旨の注記とした。

- dys- 条件付き video 3語（すべて）：dysfunction・dyslexia・dystopia。
  いずれも CEFR-J・NGSL 未収録の医学・専門用語。実在し分解は透明
  （dys-＋function／lexia／topia）で、Gemini の条件付き注記を維持して採用。
- 条件付き video 8語（dys- 以外）：ambivalent（C1・台本 FACTS）、
  architectural（C1・Oxford C1）、archipelago（C1・台本 FACTS）、
  belittle（C1・1出典のみで要再確認）、catalogue（C1・Oxford C1）、
  dichotomy（C1・1出典のみで C1/C2 の食い違いあり）。いずれも実在し
  分解は透明のため採用し、note に条件付きの旨を記録。
- B1 のため注記つきで採用する video 語 2語：architect（CEFR-J B1。
  台本 v4 FACTS と同じ注記）、dioxide（CEFR-J B1。台本 v4 FACTS と
  同じ注記）。いずれも台本の語のため採用。
- 条件付きでない video 語の級レベル確認：ambiguous B2・ambiguity B2・
  bewilder B2・catastrophe B2・catalyst B2・dilemma B2（いずれも
  CEFR-J）。bewilder・catastrophe・catalyst・dilemma は台本 FACTS
  が C1 とし CEFR-J と食い違いがあるため、note にその旨を記録し
  級を断定していない。befriend は B2（台本 v4 FACTS。CEFR-J・NGSL
  未収録）のため条件付き注記つきで採用。

## DROPS（除外する語・3件）

- ambitious（ambi- added）：data.json の pack `suf-ous` に既存
  （CEFR-J B1「野心的な」）。Batch 4 の apologize・sympathize と
  同じ扱い。ambi- の added は4語になる。
- monarch（arch- added）：data.json の pack `pre2-mono` に既存
  （「君主、国王」）。arch- の added は7語になる。なお Gemini の
  monarch エントリの例文は data.json の monarch の例文と同一文
  （"The monarch addressed the nation on television."）だった。
- catapulting（cata- added）：catapult の現在分詞・動名詞であり、
  独立した見出し語ではない。Dictionary.com・Merriam-Webster・
  Wiktionary・Oxford いずれも "present participle of catapult" と
  するのみで、"catapulting" 自体の見出し語はない。例文も
  "The viral video catapulted her to fame." で見出し語を含まない
  （catapulted は過去形）。同一パックに catapult（名詞「投石機」）
  があり、動詞用法は catapult のエントリで学べるため DROP。

## FIXES（修正する語 — すべて clean JSON に適用済み）

### 意味の修正

- cataclasm（cata-）：意味を「地殻変動」→ **「破砕・崩壊」** に変更。
  地質学では cataclasm／cataclasis は断層帯での岩石の破砕変形を
  指し、「地殻変動」は広すぎて不正確。Sesquiotic・Wordpandit 確認：
  cataclasm はギリシャ語 kataklasis「破壊」由来で「break or disruption」。
  how も「打ち砕くような変動」→「破砕・崩壊」にあわせて修正。
  例文和訳も「古代の地殻変動の痕跡」→「古代の破砕の痕跡」に修正。

### parts の修正（分解が語を組み立てられる形に）

Gemini の parts は接尾辞部分が欠けており、連結しても見出し語に
ならないものが多かった。Batch 4 と同じく、欠けた接尾辞の part を
追加して組み立てられる形にした。ただし「分からない」part があった
3語は辞書で確認して分解そのものを修正した。

- ambidextrous（ambi-）：ambi- + dexter → **ambi- + dextr + ous**
  （dexter の e 脱落。Batch 4 の autopsy と同じ扱い）。
- ambivert（ambi-）：ambi- + vertere → **ambi- + vert**
  （Merriam-Webster・Wiktionary：ambi- + -vert。data.json の
  introvert・extrovert も intro-/extro- + vert）。
- hierarchy（arch-）：hier- + arch- → **hier- + arch + y**（〜のこと）。
- anarchy（arch-）：an- + arch- → **an- + arch + y**（〜のこと）。
- beloved（be-）：be- + love → **be- + lov + ed**（〜された）。
- catatonic（cata-）：cata- + tonos → **cata- + ton + ic**（〜の）。
- dysentery（dys-）：dys- + enteron → **dys- + enter + y**（〜のこと）。

### 「分からない」part の修正（3語。data.json・既存 clean JSON に
「分からない」part は0件のため、すべて辞書確認して修正した）

- archive（arch-）：arch- + 「分からない」→ **arch- + eion**（場所）。
  Etymonline 確認：archive はギリシャ語 arkheion（公文書館）＜
  arkhē「統治」＋ -eion（場所）由来で、arch- の語であることは確か。
  表層では archive とは読めないが語源表示として維持
  （Batch 4 の episode・diocesan と同じ扱い）。how は null から
  「統治の記録を置く場所」→「公文書保管所」に設定。note を更新。
- betray（be-）：be- + 「分からない」→ **be- + tray**（渡す）。
  Etymonline 確認：betray は be-＋中英語 tray（古仏 trair＜ラテン
  tradere「渡す」）由来。how は null から「渡して裏切る」→「裏切る」
  に設定。note を更新。
- catacomb（cata-）：cata- + 「分からない」→ **cata- + tumb**（墓）。
  Etymonline 確認：語源は諸説あるが、cata tumbas「墓のあいだに」説
  （kata-「下へ」＋tumbas「墓」）が有力で、cata- を含むことは
  確からしい。後半部は不確実のため note にその旨を記録し、分解は
  表示のみとした。how は null のまま。

### その他の parts 修正（語源表示への修正）

- cataract（cata-）：cata- + rhat → **cata- + ract**（打ち下ろす）。
  Etymonline 確認：katarraktēs＜kata-「下へ」＋arassein／rhattein
  「打ち下ろす」。how を「打ち下ろすように流れ落ちるもの」→「大滝」
  に修正。note に語源確認済みの旨を追加。
- cataclysm（cata-）：cata- + klyzein → **cata- + clysm**（洗い流すこと）。
  Etymonline 確認：kataklysmos＜kata-＋klyzein「洗う」。how を
  「洗い流すような激変」→「大変動」に修正。note に語源確認済みの
  旨を追加。
- cataclasm（cata-）：cata- + klan → **cata- + clasm**（砕くこと）。
  Sesquiotic 確認：kata「下へ」＋klasma「破壊」（klan「砕く」）。
- cataphoresis（cata-）：cata- + pherein → **cata- + phoresis**
  （運ぶこと）。Wikipedia・Dictionary.com 確認：electrophoresis
  （電気泳動）の別名。how は null から「電場で粒子を運ぶこと」→
  「電気泳動」に設定。note に別名の旨を追加。
- beware（be-）：be- + aware → **be- + ware**（気づいている）。
  beware は be-＋ware（用心する）が正しい分解で、aware では
  "beaware" になって組み立てられない。
- architectural（arch- video）：台本の archi- + tect に **ural**（〜の）
  を補完して組み立てられる形にした（Batch 4 の接尾辞補完と同じ）。

### 表示分解のまま残した語（note に記録済み。Batch 4 の episode・
### diocesan・parallel と同じ扱い）

- ambiguous（ambi- video）：ambi- + agere。台本 v3 の分解に沿う。
  ラテン語 ambigere＜ambi-＋agere「動かす」由来。
- ambiguity（ambi- video）：ambi- + ag- + ity。台本 v3 の分解に沿う。
- ambient（ambi-）：ambi- + ire。語源はラテン語 ambire「まわりを行く」
  の現在分詞 ambiens。表層では ambient とは読めないが語源表示として維持。
- ambition（ambi-）：ambi- + ire。語源はラテン語 ambire「まわりを行く」
  → ambitio。表層では ambition とは読めないが語源表示として維持。
- archive（arch-）：上記「分からない」part の修正参照。
- catalogue（cata- video）：cata- + log。台本 v3 の分解に沿う。
  末尾の ue はフランス語綴りで、分解の部品ではない。
- catacomb（cata-）：上記「分からない」part の修正参照。

### 例文の修正

- 新規作成した例文 3件（ambiguity・architect・catalyst）：台本に
  例文がないため、台本 FACTS のコロケーションから作成した
  （ambiguity in the law／architect は台本の例文なし／a catalyst for
  change）。辞書の用例からの引用ではなく、動画制作時に台本側と
  突き合わせること（Batch 4 の metaphor・autopsy・pentaglot と同じ扱い）。
  いずれも note にその旨を記録済み。
- ambivert の例文和訳の先頭空白を除去（抽出時の `expand_more`
  除去の残り）。
- その他の例文は Gemini のものをそのまま維持（活用形・複数形の
  例文も Batch 4 と同じく自然な英語の例文として維持。
  例：befriend の "She quickly befriended the new student."、
  behead の "monarchs were once beheaded"、catapulting を除く）。

### note の修正・追加

- anarchy（arch-）：note に Etymonline での確認結果を追加
  （an-「ない」＋arkhos「支配者」）。
- archive・betray・catacomb：上記「分からない」part の修正参照。
- cataract・cataclysm・catatonic・cataphoresis：語源確認済みの旨を追加。
- befriend・dioxide：added から video への移動と級注記を記録。
- ambiguous・ambivalent・ambiguity・architectural・archipelago・
  architect・bewilder・belittle・catastrophe・catalogue・catalyst・
  dilemma・dichotomy：台本 v3/v4 の FACTS に基づく級注記を追加
  （上記「条件付き video 語の扱い」参照）。

## KEPT（条件付きだが維持する語）

- 条件付き video 11語（dys- 3語＋ambivalent・architectural・
  archipelago・belittle・catalogue・dichotomy・befriend・
  ＋B1 注記の architect・dioxide）：上記「条件付き video 語の扱い」
  参照。いずれも実在し分解が透明。級の再確認は動画制作時。
- anarchy（arch-）：Batch 4 では ana- パックで DROP されたが、あれは
  ana-（否定）由来という理由だった。arch- パックでは an-「ない」＋
  arkhos「支配者」で arch- を含む語として正しい。Etymonline 確認：
  ギリシャ語 anarkhia「指導者の不在」＜ an-「ない」＋arkhos「支配者」。
  維持。
- monarch・patriarch・matriarch・hierarchy（arch-）：いずれも
  arch-「支配者／第一の」の語であることを辞書で確認済み
  （monarch＜mono-＋arkhos、patriarch＜patri-＋arkhos、
  matriarch＜matri-＋arkhos、hierarchy＜hieros「神聖な」＋arkhos）。
  monarch のみ data.json との重複で DROP。残り3語は維持。
- catacomb（cata-）：語源は諸説あるが cata- を含むことは確からしい
  ため維持（上記 FIXES 参照）。
- cataphoresis（cata-）：専門用語寄りだが辞書確認済み
  （electrophoresis の別名）で維持。Batch 4 の hemicellulose・
  hemiplegia と同じ扱い。
- cataclasm（cata-）：専門用語寄りだが辞書確認済みで維持。
  意味を「破砕・崩壊」に修正済み。
- dys- added 8語（dyspepsia・dyspnea・dysphagia・dysphasia・dysuria・
  dystrophy・dysentery・dyspraxia）：いずれも医学用語だが、医学用語集
  （Maricopa・Nicolet College・MedicalVocabulary.org）で定義を確認済み
  で維持。Batch 4 の hemiplegia・demimonde と同じ扱い。
  dysphagia「嚥下障害」と dysphasia「言語障害」は綴りが似るが、
  日本語の意味が明確に区別できるため維持。
- di- の8語（dioxide・digraph・diphthong・dimetric・diatomic・
  disyllable・diptych・digamy）：いずれも di-＝2 の語であることを
  辞書で確認済み（dioxide＝酸素2つ、digraph＝2文字で1音、
  diphthong＝2つの母音、dimetric＝2つの尺度、diatomic＝原子2つ、
  disyllable＝音節2つ、diptych＜di-＋ptykhē「折る」、
  digamy＜di-＋gamos「結婚」で2度目の結婚）。維持。
- ambivert（ambi-）：Merriam-Webster・Wiktionary に収録あり
  （ambi-＋-vert）。data.json の introvert・extrovert と同じ
  分解形で維持。

## 意味が近い語の扱い（クイズの衝突）

Batch 3・4 と同じく、意味が完全重複する語は落とし、日本語の意味が
区別できる語は維持する。

- cataclysm（added「大変動」）vs catastrophe（video「大災害」）：
  日本語の意味が区別できるため維持する。ただし Gemini 自身の note
  （「災害描写になるため catastrophe と紛らわしい点に注意」）を維持し、
  クイズ出題時に注意すること。
- cataclasm（added「破砕・崩壊」）vs cataclysm（added「大変動」）：
  意味の修正により重なりを解消した（「地殻変動」のままでは
  cataclysm と紛らわしかった）。
- patriarch（added「家長」）vs matriarch（added「女家長」）：
  父系／母系で区別できるため維持する。
- hierarchy（added「階層制度」）vs anarchy（added「無政府状態」）：
  意味が異なるため維持する。
- ambition（added「野心」）vs ambitious（DROP）：ambitious は
  data.json との重複で DROP したため、ambi- パック内の衝突はない。
- dysphagia（added「嚥下障害」）vs dysphasia（added「言語障害」）：
  日本語の意味が区別できるため維持する。

## 例文について

- PDF 抽出の行つなぎによる空白欠落は、抽出時の修復で解消済み
  （英語は空白で、日本語は無空白でつないだ）。clean JSON に
  空白欠落の残存はないことを全50語で確認した（ambivert の先頭空白
  1件のみ残存し、修正済み）。
- 新規作成した例文 3件（ambiguity・architect・catalyst）は辞書の
  用例からの引用ではなく、台本 FACTS のコロケーションからの作成
  である。動画制作時に台本側と突き合わせること。
- 活用形・複数形の例文は、Batch 4 と同じく自然な英語の例文として
  維持し、修正しない（例：befriend の "befriended"、
  behead の "were once beheaded"、dioxide の "carbon dioxide"）。

## how: null について

2件のエントリで how が null（key は存在、値は null）：
ambition（ambi-）、catacomb（cata-）。Batch 4 と同じく、
データモデル上は how=None を null として許容し、ビルド時の対応は不要。

## パック数・語数（最終）

- ambi-: video 3 + added 4 = 7
- arch-: video 3 + added 7 = 10
- be-: video 3 + added 9 = 12
- cata-: video 3 + added 7 = 10
- di-: video 3 + added 7 = 10
- dys-: video 3 + added 8 = 11
- 合計：**60語**（video 18 + added 42）。既存 1642語と合わせて
  **1702語**。
- ピクトグラム：60語分＋接頭辞サムネイル 6個＝66個
  （最終 60語はいずれも既存ピクトグラムなしのため全て新規）。

## コーパス照合結果（語ごと）

CEFR-J Wordlist v1.5（`tools/cefr-j-wordlist-v1.5.csv`）と
NGSL 1.2（`tools/ngsl-rank.csv`）での照合。最終 60語：
CEFR 12語（A1 1・A2 1・B1 4・B2 6）、NGSL 1語、両方 1語、
NGSLのみ 0語、どちらもなし 48語。

| 語 | CEFR-J | NGSL |
|---|---|---|
| ambiguous（video） | B2（形容詞） | — |
| ambivalent（video） | — | — |
| ambiguity（video） | B2（名詞） | — |
| ambidextrous | — | — |
| ambient | — | — |
| ambivert | — | — |
| ambition | A2（名詞） | — |
| architectural（video） | — | — |
| archipelago（video） | — | — |
| architect（video） | B1（名詞） | — |
| patriarch | — | — |
| matriarch | — | — |
| hierarchy | — | — |
| anarchy | — | — |
| archbishop | — | — |
| archetype | — | — |
| archive | — | — |
| bewilder（video） | B2（動詞） | — |
| belittle（video） | — | — |
| befriend（video） | — | — |
| beloved | B1（形容詞） | — |
| besiege | — | — |
| beside | A1（前置詞） | B2（rank 2115） |
| betray | B2（動詞） | — |
| beware | — | — |
| bedazzle | — | — |
| behead | — | — |
| bejewel | — | — |
| bemuse | — | — |
| catastrophe（video） | B2（名詞） | — |
| catalogue（video） | — | — |
| catalyst（video） | B2（名詞） | — |
| catacomb | — | — |
| catapult | — | — |
| cataract | — | — |
| cataclysm | — | — |
| catatonic | — | — |
| cataclasm | — | — |
| cataphoresis | — | — |
| dilemma（video） | B2（名詞） | — |
| dichotomy（video） | — | — |
| dioxide（video） | B1（名詞） | — |
| digraph | — | — |
| diphthong | — | — |
| dimetric | — | — |
| diatomic | — | — |
| disyllable | — | — |
| diptych | — | — |
| digamy | — | — |
| dysfunction（video） | — | — |
| dyslexia（video） | — | — |
| dystopia（video） | — | — |
| dyspepsia | — | — |
| dyspnea | — | — |
| dysphagia | — | — |
| dysphasia | — | — |
| dysuria | — | — |
| dystrophy | — | — |
| dysentery | — | — |
| dyspraxia | — | — |

## パックのメタ情報

6パックの id / label / meaning / statement / picto / kind /
stars / next チェーンはビルド時に決定すること（本ドキュメントでは
定めない）。Batch 4 の run1 文書と同じ扱い。命名の前例：
準2級は `pre2-`、準2級プラスは `pre2plus-`、2級は `grade2-`。
準1級は `pre1-` が前例に沿う候補だが、ビルド時の決定に委ねる。
意味（statement）は各接頭辞の意味：ambi-「両方」、arch-「長・最高の」、
be-「まわりに・〜にする」、cata-「下へ」、di-「2つ・二重の」、
dys-「悪い・困難な」（いずれもブリーフ・台本の通り）。

## 状態ファイルの訂正（expansion-driver-state.md 5A 完了の記述）

状態ファイルの 5A 完了の記述（2026-12-24 09:41）は概ね正しいが、
本検証で以下のとおり補足・訂正する。ビルド担当は訂正後の数値を使うこと。

- 「video 3語（dys-：dyslexia・dyspepsia・dysfunction、3語とも条件付き）」
  → **誤り。実際の抽出 JSON の dys- video は dysfunction・dyslexia・
  dystopia で、dyspepsia は added**。最終確認表も video＝dysfunction,
  dyslexia, dystopia としており JSON と一致する。条件付き3語という点は正しい。
- 「追加47語（ambi- 5／arch- 8／be- 10／cata- 8／di- 8／dys- 8）」
  → 正しい。抽出結果と一致する。
- 「cata- の catapulting は catapult の派生形で重複気味、cataphoresis は
  専門用語寄り」→ 検証結果：**catapulting は DROP**
  （現在分詞で独立した見出し語ではない）。cataphoresis は辞書確認済みで維持。
- 「arch- の monarch・patriarch・matriarch・hierarchy・anarchy は
  「支配者」系の arch-」→ 検証結果：**monarch は data.json の
  pre2-mono と重複で DROP**。残り4語は arch- の語として確認済みで維持。
  anarchy は Etymonline で an-＋arkhos と確認済み。
- 補足：**arch-・be-・di- の video はブリーフの2語ではなく台本 v4 の
  3語**（architect・befriend・dioxide が3語目）。befriend・dioxide は
  added から video へ移動、architect は台本 v4 から新規作成。
  最終 video は 18語（6接頭辞×3語）。
- 「最終 50語」ではない。生 50語＋台本 video 13語＝63語から
  DROPS 3語を除き、**最終 60語（video 18＋added 42）**。

## 検証に使った辞書ソース

- Etymonline（Online Etymology Dictionary）：
  anarchy・archive・betray・catacomb・cataract・cataclysm・
  catatonic・ambivert・diptych。
- Wiktionary：ambivert・diptych・catapult・cataclasm（関連語
  cataclasis）・dys- 医学語群（定義確認は医学用語集で実施）。
- Merriam-Webster：ambivert・catapult・cataclysm。
- Dictionary.com：cataphoresis（electrophoresis 項）・catacomb・
  cataclysm・catapulting（"present participle of catapult"）。
- Oxford Advanced Learner's Dictionary：cataclysm・catatonia・
  betray・cataract。
- Wikipedia：Electrophoresis（cataphoresis 項）・Anarchy・
  Cataclastic rock。
- 医学用語集：Maricopa Open Medical Terminology・Nicolet College
  Medical Terminology Student Companion・MedicalVocabulary.org
  （dyspepsia・dyspnea・dysphagia・dysphasia・dysuria・dystrophy・
  dysentery・dyspraxia・dysfunction・dyslexia の定義確認）。
- 台本 FACTS 表（級レベルの出典つき）：
  `bonus-short-scbt-grade-pre1-{ambi,arch,be,cata,di}-script-v3/v4.md`
  （ambiguous・ambivalent・ambiguity・architectural・archipelago・
  architect・bewilder・belittle・befriend・catastrophe・catalogue・
  catalyst・dilemma・dichotomy・dioxide の級と分解・例文）。
- コーパス：CEFR-J Wordlist v1.5（`tools/cefr-j-wordlist-v1.5.csv`）、
  NGSL 1.2（`tools/ngsl-rank.csv`）。

## 検証できなかった点

- 辞書で個別に確認したのは以下の語（条件付き video 11語＋B1 注記
  video 2語＋DROPS 候補 3語＋分解が不確かとされた 8語
  ＋di-・dys- の added 語の語源・定義。arch-・be- の added 語のうち
  patriarch・matriarch・hierarchy・archbishop・archetype・besiege・
  beside・bedazzle・behead・bejewel・bemuse は標準的な arch-／be- の
  語形成で、CEFR-J・NGSL の収録状況とあわせて確認した。個別の辞書
  ページを開いての確認はしていない）：
  ambiguous・ambivalent・ambiguity・architectural・archipelago・
  architect・bewilder・belittle・befriend・catastrophe・catalogue・
  catalyst・dilemma・dichotomy・dioxide・dysfunction・dyslexia・
  dystopia・ambitious・monarch・catapulting・anarchy・archive・
  betray・catacomb・cataract・cataclysm・catatonic・cataclasm・
  cataphoresis・ambidextrous・ambient・ambivert・ambition・
  hierarchy・digraph・diphthong・dimetric・diatomic・disyllable・
  diptych・digamy・dyspepsia・dyspnea・dysphagia・dysphasia・
  dysuria・dystrophy・dysentery・dyspraxia。
  残りの arch-・be- の語は、表層の分解が語を組み立てられること
  （parts 連結チェック）と標準的なギリシャ語・古英語の語形成に
  基づいて採用した。
- 新規作成した例文 3件（ambiguity・architect・catalyst）は、辞書の
  用例からの引用ではなく台本 FACTS のコロケーションからの作成で
  ある。動画制作時に台本側と突き合わせること。
- NGSL の順位は `tools/ngsl-rank.csv`（2809語）の収録有無のみで
  確認し、個別の順位は beside（rank 2115）のみ記録した。
- CEFR-J・NGSL の未収録は「その級でない」ことの証明にはならない
  （Batch 4 の dialogue と同じ注意）。台本 FACTS 表の級情報と
  併用した。
- catacomb の語源は諸説あり、cata- を含むことの確実性は
  Etymonline の有力説によるもので断定ではない。note にその旨を記録済み。
