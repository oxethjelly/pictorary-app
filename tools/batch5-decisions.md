# Batch 5 決定事項（準1級接頭辞 23パック・v1.10.0）

検証はランごとに4本のサブエージェントが実施し、成果物は
`tools/batch5-run1-clean.json`（5A）・`tools/batch5-run2-clean.json`（5B）・
`tools/batch5-run3-clean.json`（5C）・`tools/batch5-run4-clean.json`（5D）。
各ランの詳細（DROPS / FIXES / KEPT の全件）は
`tools/batch5-run1-decisions.md`・`tools/batch5-run2-decisions.md`・
`tools/batch5-run3-decisions.md`・`tools/batch5-run4-decisions.md` を参照。本書はビルド時の統合記録。
抽出元は `gemini-grade-pre1-prefix-run1/2/3/4-pymupdf.txt`。
ブリーフは `gemini-brief-grade-pre1-prefix-run1/2/3/4.md`。
data.json の既存 87パック（1,642語）は変更しない。

## 検証結果（生データ 386語：video 48 + added 338）

- 5A：生 50語（video 3 + added 47）→ 台本固定 video 13語を加えて 63語 → 最終 60語。
  抽出はエントリ単位・2コピー照合。途切れた片コピー 6件を復旧。
  archbishop の混入コピーをスコアで棄却。
- 5B：生 138エントリ（video 18 + added 120、ユニーク134語）→ 最終 130語。
  PDF は大きく汚染されていた：`expand_more` 混入、別接頭辞のエントリ群が
  挿入されるスプライス（hetero→hexa、hexa→homo、homo→intra、macro→mega）、
  コピー1の途中切断、hexatomic の破損コピー、hexagonal の行またぎ、
  確認表の割り込み＋mega added 9語の重複。すべてエントリ単位の
  2コピー照合で復旧。
- 5C：生 89語（video 18 + added 71）→ 最終 87語。2コピー照合で復旧。
- 5D：生 109語（video 9 + added 100）→ 台本固定 video 4語を加えて 113語
  → 最終 109語（video 15 + added 94。下記コーディネーター決定による
  forecast 昇格・biomimicry 追加を含む。clean JSON 時点では
  video 13 + added 95 = 108語）。
- 既存 data.json（1,642語）との重複：5A 2語（ambitious・monarch）、
  5B 0語、5C 0語、5D 0語（biodegradable added は video との重複）→ すべて DROP。
- パック間の重複：なし。ラン内の video/added 重複：5B 3語
  （homosexual・intravenous・macrobiotic、video を残し統合）、
  5D 1語（biodegradable、video を残し DROP）→ すべて解消。
- コーパス（最終 386語、biomimicry 追加後）：5A CEFR 12語・NGSL 1語・
  両方 1語・どちらもなし 48語。5B CEFR 1語・NGSL 0語・両方 0語・
  どちらもなし 129語。5C CEFR 2語・NGSL 0語・両方 0語・
  どちらもなし 85語。5D CEFR 8語・NGSL 1語・両方 1語・
  どちらもなし 100語。5D 最終 109語では CEFR 8語・NGSL 1語・
  両方 1語・どちらもなし 101語（biomimicry はどちらにもなし）。
  合計：CEFR 23語・NGSL 2語・両方 2語・どちらもなし 363語。
- ピクトグラム（最終 386語）：いずれも既存ピクトグラムなしのため
  全て新規（386語分＋接頭辞サムネイル 23個＝409個）。
  大文字の見出し語 5語（Mesolithic・Mesoamerica・Mesopotamia・
  Mesozoic・Neolithic）は data.json に前例なし。picto ファイル名は
  既存の慣習（picto = 見出し語、スペース→ハイフン、大文字小文字は
  そのまま。microSD.png が前例）に沿い大文字のまま
  （Mesolithic.png 等）とする。

## 動画の語（最終）

- ambi-: **ambiguous・ambivalent・ambiguity**（台本 v3 の3語）
- arch-: **architectural・archipelago・architect**（台本 v4 の3語。
  architect はブリーフの2語にはなく台本 v4 で追加された3語目。
  clean JSON に台本から新規作成したエントリ。例文は新規作成）
- be-: **bewilder・belittle・befriend**（台本 v4 の3語。
  befriend は added からの移動）
- cata-: **catastrophe・catalogue・catalyst**（台本 v3 の3語）
- di-: **dilemma・dichotomy・dioxide**（台本 v4 の3語。
  dioxide は added からの移動）
- dys-: **dysfunction・dyslexia・dystopia**（Gemini 選定の3語。
  【訂正】任務文・state ファイルの「dyslexia・dyspepsia・dysfunction」
  は誤りで、実際の抽出 JSON の video は dysfunction・dyslexia・
  dystopia。dyspepsia は added。最終確認表も JSON と一致）
- hetero-: **heterodox・heterogeneous・heterosexual**
- hexa-: **hexagon・hexagonal・hexameter**
- homo-: **homogeneous・homonym・homosexual**
- intra-: **intramural・intranet・intravenous**
- macro-: **macrobiotic・macrocosm・macroeconomics**
- mega-: **megabyte・megalomania・megaphone**
- meso-: **mesosphere・Mesolithic・mesoscale**
- neo-: **neon・neologism・neonatal**
- octo-: **octopus・octagon・octave**
- omni-: **omnivore・omnipotent・omniscient**
- pan-: **pandemic・panorama・panacea**
- proto-: **prototype・protocol・protagonist**（proton は added。
  ブラウザ報告の proton は誤り）
- pseudo-: **pseudonym・pseudoscience・pseudocode**
- retro-: **retrospective・retrograde・retrofit**
- supra-: **supersonic・supranational・supramolecular**
- fore-: **foresee・foreshadow・forecast**（下記コーディネーター決定）
- bio-: **biodiversity・biodegradable・biomimicry**（下記コーディネーター決定）

## コーディネーター決定：fore-/bio- の video 3語化（Batch 4 の cent- 昇格と同じ型）

- 任務文は fore-・bio- の video を2語のみ・変更不可としていたが、
  これはブリーフ（2026-12-22 作成）の記述で、台本 v4（2026-12-23 作成）
  がすでに3語版になっている。ユーザー決定 2026-12-23 21:34
  「接頭辞・語根ショートはすべて英単語3語。2語に減らさないこと」＋
  「fore- を forecast 入りで作り直す」＋ bio- の3語目はユーザー指定
  biomimicry が直接の根拠。5A でも同じ判断で arch-/be-/di- を
  ブリーフの2語から台本 v4 の3語にしている（5A 検証で採用済み）。
  動画の語は台本が固定するものなので、台本 v4 を正とした。
- fore-: forecast を added から video へ昇格（Batch 2・Batch 4 の
  video 差し替え前例と同じ）。forecast の note に昇格の旨を追加する。
  forecast は CEFR-J B1・NGSL rank 2369 で準1級レベル内。
- bio-: biomimicry を台本 v4 から新規作成して video に追加
  （5A の architect と同じ型：台本から新規エントリ作成、例文は新規作成し
  note に記録）。biomimicry は OED 確認済み（bio- comb. form ＋ mimicry、
  初出 1982年）、Dictionary.com の定義に沿い意味「生体模倣」、
  parts bio-＋mimicry、how 「自然の仕組みをまねる」→「生体模倣」。
  条件付き：級レベル未確認（CEFR-J・NGSL・Octanove C1/C2 未収録、
  Oxford Learner's に見出し語なし、Cambridge にはあり）。台本・
  メタデータと同様、アプリでも biomimicry を「準1級」とは断定せず
  note に条件付きを残す。例文は新規作成（台本に例文なし）：
  en "Scientists study biomimicry to design new materials." /
  ja 「科学者は新素材を設計するために生体模倣を研究している。」
  （動画制作時に台本側と突き合わせること）。
- この決定により 5D は video 15語・added 94語・計109語、
  Batch 5 全体は video 69語・added 317語・計386語になる。

## コーディネーター決定：supersonic の維持

- supersonic の形態素は super- + sonic（Etymonline 等で確認）。
  super- は supra- と同根異形のため supra- の video として維持する。
  厳密に supra- の語だけにしたい場合は DROP して video 2語になるが、
  super-/supra- の異形関係は辞書で確認済みのため維持が妥当。
  note に super- 異形の旨を記録する。

## コーディネーター決定：retrograde-amnesia の例文

- 例文はスペース表記 "retrograde amnesia" が標準形のため、
  verify_data.py の WORD_FORM_EXCEPTIONS に
  'retrograde-amnesia': ['retrograde amnesia'] を追加する
  （Batch 4 の vice versa と同じ扱い）。

## 条件付き video 語の扱い

Batch 1〜4 と同じ扱い：実在し、分解が透明で、基部が基本語なら
アプリには採用し、note に条件付きの旨を残す。級の再確認は将来の
動画制作時に行う。

- 5A 条件付き video 11語：dys- 3語全語（dysfunction・dyslexia・
  dystopia、医学・専門用語のため準1級レベルの辞書確認が取れず）
  ＋ ambivalent（C1）・architectural（C1）・archipelago（C1）・
  belittle・catalogue（C1）・dichotomy（C1）・bewilder・
  catastrophe（各ランの decisions 文書に根拠を記録）。
  条件付きでない video 語の級確認済み：ambiguous B2・architect B1・
  dioxide B1・ambiguity B2（CEFR-J）。
- 5B 条件付き video 15語（intravenous を除く全語）：
  intravenous は CEFR-J B2 で確認できたため条件付きを外し
  note を更新。heterosexual・homosexual は条件付きなしだが
  CEFR-J・NGSL・Oxford 3000・Oxford 5000 のいずれにも未収録で、
  Gemini の級確認の根拠は PDF から読み取れない（decisions 文書に記録）。
  残る15語は辞書で実在・分解の透明性を確認済みだがコーパス未収録。
- 5C 条件付き video 17語：pandemic は CEFR-J B2 を確認できたため
  条件付きを外し「準1級レベル確認済み」に更新。残り17語は条件付きのまま。
  Oxford 3000／5000 での級確認は未実施（pandemic のみ CEFR-J 確認済み）。
- 5D 条件付き video 9語（pseudo-・retro-・supra- 各3語）＋
  biomimicry（級レベル未確認）。retrospective の C1 は
  wordlevel.net（Oxford 5000 ミラー）による表示で、Oxford 本体ページの
  バッジは未確認のため動画制作時の再確認を推奨。foreshadow の C1 は
  出典により級が異なる（examenglishforfree C1／talktoeng C2／
  Cambridge バッジ未確認）ことを note に記録済み。retrofit・
  retrograde・pseudoscience・pseudocode・supramolecular の Oxford
  レベルは個別未確認のため条件付きのまま。
- fore-・bio- の video 語（foresee・foreshadow・forecast・
  biodiversity・biodegradable）は台本 v4 の FACTS で級確認済みのため
  条件付きなし（forecast は CEFR-J B1・NGSL B2）。

## DROPS（除外する語・14語）

### 5A（3語）

- ambitious（ambi- added）：data.json の pack `suf-ous` に既存。
- monarch（arch- added）：data.json の pack `pre2-mono` に既存
  （Gemini の例文は data.json のものと同一文だった）。
- catapulting（cata- added）：catapult の現在分詞で独立した
  見出し語ではない（Dictionary.com 等で確認）。例文も見出し語を含まない。

### 5B（4語）

- heterogenous（hetero- added）：heterogeneous の異形綴り
  （本来は生物・病理の狭義）。
- homogenous（homo- added）：homogeneous の異形綴り
  （Merriam-Webster「established variant」）。
- homoiothermal（homo- added）：homoio-（homoios「似た」）由来で
  homo- の語ではない（Wikipedia Homeothermy 確認）。
- hexapody（hexa- added）：意味「六歩格」が video hexameter と完全重複。

### 5C（2語）

- panhandle（pan- added）：pan- の語ではない。フライパン＋取っ手由来
  （Etymonline 確認）。Gemini 自身も除外推奨。
- panglossian（pan- added）：人名由来のエポニム。Pangloss という
  名前自体に pan- は含まれるが、語はその固有名詞＋-ian で、
  「極度に楽観的な」という意味は pan-＋gloss から導けないため、
  pan- の語として教えると誤解を招く。判断の留保あり：
  名前の語源に pan- が含まれることは確かなので、別枠扱いの判断も
  あり得る（その場合は parts・how の作り直しが必要）。

### 5D（5語）

- biodegradable（bio- added）：video の語と同一。video を残した。
- pseudopregnancy（pseudo- added）：pseudocyesis「想像妊娠」と
  同一概念でクイズが衝突するため。判断コールとして記録
  （「偽妊娠」vs「想像妊娠」で区別できるとして残す判断もありうる）。
- retrospective-study（retro- added）：2語の句で見出し語ではない。
- retrozone（retro- added）：辞書に見出し語なし（ブランド名のみ）。
- retrospeaker（retro- added）：辞書に見出し語なし
  （正しくは rear speaker）。

## FIXES（修正する語 — すべて clean JSON に適用済み。forecast 昇格・biomimicry 追加のみビルド時に適用）

詳細は各ランの decisions 文書を参照。要点のみ：

- 意味：intrapersonal「対話的な（自己内の）」→「自己内の」
  （対話的は interpersonal の意味）、homophone「同音異義語」→
  「同音異字語」（homonym との厳密な区別）、cataclasm「地殻変動」→
  「破砕・崩壊」（地質学では岩石の破砕変形）、
  homophobia/homophobic を「同じ性への恐怖」→「同性愛への恐怖」→
  「同性愛嫌悪」に訂正（homo- は homosexual の略、Wikipedia 確認）。
- 見出し語：「retro Rocket」→ retrorocket（Dictionary.com・Collins 確認）。
- parts：接尾辞 part の欠落を補い組み立てられる形にした語多数
  （5B 59語：heterogeneous/homogeneous の語根を gene→gen に訂正し
  +eous ほか。5C 9語：母音脱落の結合形へ meso-→mes-・neo-→ne-・
  proto-→prot- ほか。5D：retrospective（+ive）、pseudonymity
  （nymity→nym+ity）、supersonic（supra-→super-）ほか）。
  母音脱落語は結合形に修正（Batch 4 の dec-/pent-/quadru- と同じ型）。
  neoteny の part "ten" の gloss「保つ」→「伸ばす」
  （ギリシャ語 teinein。Kollmann の tenere との混同を note に追加）。
  octogenarian は「gen＝生む」の誤った分解を octo-＋-genarian に修正。
- 例文：hexachlorophene・megawatt-hour を修復（例文に見出し語を含める）、
  retrograde-amnesia の例文をスペース表記に（WORD_FORM_EXCEPTIONS へ追加）。
  PDF 抽出の行つなぎ空白落ちを修復（5D は全文字列の改行修復）。
- note：条件付き video 語への注記追加・更新（intravenous・pandemic は
  CEFR-J B2 確認で条件付きを解除）、catacomb の語源は諸説ありと注記、
  supersonic の super- 異形を注記、octothorpe・omnifarious・
  omnificent・neomort の note に辞書確認の根拠を追加。
- how の正規化：文字列 "null" → JSON null。
- how: null は最終 53件（5A 2・5B 36・5C 3・5D 12。データモデル上は
  how=None を null として許容し、ビルド時の対応は不要。Batch 4 と同じ扱い）。

## KEPT（条件付きだが維持する語）

詳細は各ランの decisions 文書を参照。要点のみ：

- 条件付き video 語（5A 11語、5B 15語、5C 17語、5D 9語＋biomimicry）：
  上記「条件付き video 語の扱い」参照。
- 分解が不確かとされた語の決着：anarchy は arch- パックで維持
  （Etymonline で an-「ない」＋arkhos「支配者」と確認。Batch 4 の
  ana- パックでの DROP とは別系統）。cataphoresis は維持
  （electrophoresis の別名として辞書確認済み）。biome・
  pseudepigrapha・pseudoparenchyma・retromingent は辞書確認済みで維持
  （decisions 文書に根拠を記録）。octothorpe は維持
  （-thorpe の語源に諸説あるが note に記録）。
- 表示分解のまま残した語（note に記録。Batch 4 の episode・diocesan・
  parallel と同じ扱い）：ambient・archive・catacomb・ambiguous・
  ambiguity・catalogue・heteroecious・hexane・hexangular・hexarch・
  hexarchy・hexathlete・hexathlon・hexatomic・hexose・homorganic・
  macropsia・biome（bio-＋-ome、母音の重なり）・biopsy・bionics・
  pseudepigrapha（pseudo-＋epigrapha、o の脱落）ほか。
- 意味が近いが区別できる語：macrophage の added 内重複
  （マクロファージ版 vs 大食細胞版）を統合、homophone／homonym の
  厳密な区別、pentagram／pentacle 型の区別はなし（Batch 5 には該当なし）。
- 専門語・古語だが辞書確認済み：dys- added 8語（医学用語集で定義確認済み）、
  pseudo-/retro- の専門用語群（医学・植物学・結晶学など。辞書確認済みの
  もののみ維持）。

## 意味が近い語の扱い（クイズの衝突）

Batch 3・4 と同じく、意味が完全重複する語は落とし、日本語の意味が区別
できる語は維持する。パック間の同一意味はクイズがパック内出題のため
対応不要。

## 例文について

- 活用形・複数形の例文は、Batch 3・4 と同じく自然な英語の例文として
  維持し、修正しない。
- 新規作成・大幅修正した例文：5A は ambiguity・architect・catalyst の
  3件（台本 FACTS のコロケーションから作成）、5D の biomimicry 1件
  （台本に例文なしのため新規作成）。いずれも辞書の用例からの引用ではなく
  原文の作成・修復である。動画制作時に台本側と突き合わせること。

## パック数・語数（最終）

- ambi-: video 3 + added 4 = 7
- arch-: video 3 + added 7 = 10
- be-: video 3 + added 9 = 12
- cata-: video 3 + added 7 = 10
- di-: video 3 + added 7 = 10
- dys-: video 3 + added 8 = 11
- hetero-: video 3 + added 19 = 22
- hexa-: video 3 + added 19 = 22
- homo-: video 3 + added 17 = 20
- intra-: video 3 + added 19 = 22
- macro-: video 3 + added 18 = 21
- mega-: video 3 + added 20 = 23
- meso-: video 3 + added 10 = 13
- neo-: video 3 + added 15 = 18
- octo-: video 3 + added 12 = 15
- omni-: video 3 + added 11 = 14
- pan-: video 3 + added 10 = 13
- proto-: video 3 + added 11 = 14
- pseudo-: video 3 + added 19 = 22
- retro-: video 3 + added 17 = 20
- supra-: video 3 + added 20 = 23
- fore-: video 3 + added 19 = 22（forecast を added から昇格）
- bio-: video 3 + added 19 = 22（biomimicry を台本 v4 から新規追加）
- 合計：**386語**（video 69 + added 317）。既存 1,642語と合わせて
  **2,028語**。video 合計 246 + 69 = **315語**。
- ピクトグラム：386語分＋接頭辞サムネイル 23個＝409個
  （最終 386語はいずれも既存ピクトグラムなしのため全て新規）。

## パックのメタ情報

- id: pre1-ambi, pre1-arch, pre1-be, pre1-cata, pre1-di, pre1-dys,
  pre1-hetero, pre1-hexa, pre1-homo, pre1-intra, pre1-macro, pre1-mega,
  pre1-meso, pre1-neo, pre1-octo, pre1-omni, pre1-pan, pre1-proto,
  pre1-pseudo, pre1-retro, pre1-supra, pre1-fore, pre1-bio
  （pre2-／pre2plus-／grade2- の命名に準拠。準1級は pre1-）
- label: ambi-, arch-, be-, cata-, di-, dys-, hetero-, hexa-, homo-,
  intra-, macro-, mega-, meso-, neo-, octo-, omni-, pan-, proto-,
  pseudo-, retro-, supra-, fore-, bio-
- meaning: 両方 / 長・最高の / まわりに / 下へ / 2つ / 悪い／困難な /
  他の／異なる / 6 / 同じ / 内部の / 大きい／長い / 大きい / 中間の /
  新しい / 8 / すべて / 全体／汎- / 最初の / 偽の / 後ろに／逆に /
  上に／超えて / 前に / 命・生物
  （ambi-/arch-/be-/cata-/di-/fore-/bio- は台本 v3/v4 の S1 文言を
  そのまま採用。hetero-/homo-/macro-/mega-/meso-/neo-/omni-/pan-/
  proto-/pseudo-/retro-/supra-/dys- はブリーフの意味指定に準拠。
  omni- は「個々のもの全部」、pan- は「全体・汎〜」のニュアンスで
  区別。macro- は「大きい・長い」、mega- は「大きい」で区別）
- statement: 「ambi- は「両方」という意味です。」等
  （上記 meaning と同じ形。台本固定の7接頭辞は台本 S1 と逐語一致）
- picto: prefix-pre1-ambi 等（接頭辞パックと同じ命名）
- kind: 'prefix'
- stars: なし（v1.6.0 で星システム全面廃止のため、付けない）
- next チェーン：pre1-ambi → pre1-arch → pre1-be → pre1-cata →
  pre1-di → pre1-dys → pre1-hetero → pre1-hexa → pre1-homo →
  pre1-intra → pre1-macro → pre1-mega → pre1-meso → pre1-neo →
  pre1-octo → pre1-omni → pre1-pan → pre1-proto → pre1-pseudo →
  pre1-retro → pre1-supra → pre1-fore → pre1-bio → null
  （grade2-quadri の next（現在 null）は変更しない。pre1 チェーンは
  grade2 チェーンとは別の独立チェーン。3級・pre2・pre2plus の
  チェーンも変更しない）

## 状態ファイルの訂正（expansion-driver-state.md）

- 5A の dys- video は「dyslexia・dyspepsia・dysfunction」ではなく
  dysfunction・dyslexia・dystopia（dyspepsia は added）。
- 5B の生語数は 138エントリだがユニーク134語（重複4件を含む
  エントリ数）。最終 130語。
- 5C の pan- added は panhandle＋panglossian の2語 DROP により
  実質 10語（state ファイルの「実質11語」から訂正）。
- 5D は state ファイルに完了記録なし（PDF/txt は 2026-12-24 12:42 UTC
  に存在）。生 109語、最終 109語（video 15 + added 94）。
  fore-・bio- は台本 v4 により video 3語（forecast 昇格・
  biomimicry 新規追加）。任務文の「2語のみ・変更不可」は
  ブリーフの記述で、台本 v4・ユーザー決定 2026-12-23 21:34 が
  3語化を定めているため、コーディネーター判断で 3語とした。
