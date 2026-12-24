# Batch 5 Run 5B 決定事項（準1級接頭辞 6パック）

検証・クリーンアップスクリプト：`/tmp/extract_batch5run2.py`（抽出・2コピー照合）、
`/tmp/verify_batch5run2_corpus.py`（コーパス・既存重複）、
`/tmp/verify_batch5run2_struct.py`（構造チェック）、
`/tmp/build_batch5run2_clean.py`＋`/tmp/patch_batch5run2_clean.py`（クリーンビルド）。
成果物は `tools/batch5-run2-clean.json`。data.json は変更していない。
対象：hetero-・hexa-・homo-・intra-・macro-・mega-。
ブリーフは `gemini-brief-grade-pre1-prefix-run2.md`、
抽出元は `gemini-grade-pre1-prefix-run2-pymupdf.txt`。

## 抽出の方法と問題点

PDF 抽出テキストには各 JSON エントリが2回繰り返し出現する
（`"word"` 276件。内訳は下記）。また以下の汚染があった：

- UI 成分 `expand_more` の混入（2件。1件はブリーフ本文の再挿入を伴い、
  hetero コピー1を heterodoxy の途中で切断。もう1件は裸の `expand_more`＋空行で
  hetero コピー2の同じ箇所を切断）。いずれも除去して復旧した。
- **別コピーの断片の挿入（スプライス）**：Batch 4 の「2エントリのフィールド混入」
  より大規模で、連続したエントリ群が別接頭辞の領域に挿入されていた。
  hetero added の13語が hexa video 領域に、hexa added の7語が homo added 領域に、
  homo added の2語が intra added 領域に、macro added の8語が mega video 領域に挿入され、
  挿入先の本来のエントリが置き換えられていた。さらに各接頭辞のコピー1が途中で途切れ、
  コピー2だけが完全なものがあった（hetero コピー1は10語で途切れ、homo コピー1は13語、
  hexa コピー1は15語、macro コピー1は12語、mega コピー1は13語で途切れ）。
  対策：エントリ単位で抽出し、parts の先頭要素で接頭辞帰属を決め直し、
  セクション（video/added）は帰属先接頭辞の home 領域での出現で判定した。
  挿入された断片は home 領域にも同一エントリが存在する重複のため、除去しても語は失われない。
- **見出し語と内容が混ざった破損コピー**：hexa コピー2の added 内に、見出し語は
  hexatomic だが内容（meaning・parts・how・example・note）は hexagonal のものが
  1件あった（重複キー `"meaning"` を検出）。自己整合性スコア
  （例文にその語を含むか＋parts の連結）で棄却し、正しい hexatomic
  （"Sulfur can be hexatomic."）を採用した。
- **行またぎの見出し語**：hexagonal の `{"word":` が行末で途切れ、翌行が
  `"hexagonal", ...` となる箇所があった（任務文の指摘どおり）。正規表現を
  空白・改行許容にして復旧した。
- **確認表の割り込み**：mega コピー2の added 末尾（megawatt-hour の直後）に
  確認表が挿入され、その後に mega added 9語（megatsunami・megadose・megastar・
  megatrend・megaton・megalopolis・megabuck・megadiverse・megawatt-hour）が
  繰り返し出現する。いずれも既出エントリの重複で、新規の語はない。
- 抽出できなかったエントリ開始は7件（heterodoxy・homogenize・homogamy・
  intradermal・megalomania・megastructure・および混入断片の `"note"`）。
  6語はいずれももう一方のコピーから復旧済み。`"note"` は混入断片の残骸で無視してよい。
- 2コピー間で内容が異なるものは5件（下記「コピー間の差異」参照）。
  うち hexatomic は上記の破損コピー、macrophage・macrobiotic・homosexual・
  intravenous は video/added の重複エントリ（意味違い）によるもの。

抽出結果は状態ファイルの記述とほぼ一致した（生 138エントリ：video 18＋added 120。
ただし後述のとおり重複4件を含むためユニーク語は134語）。

## 検証結果（生データ 138エントリ：video 18 + added 120、ユニーク134語）

- 構造チェック（最終 130語）：**例文 FAIL 0件**（全130語の例文に見出し語を含むことを
  確認。hexachlorophene・megawatt-hour の2件は修正して解消）。
  パック内の意味重複 0件（hexapody・homophone の2件は修正・DROP で解消）。
  `how` が null のエントリは最終 36件。
- 既存 data.json（87パック・1,642語）との重複：**0語**。
- video/added の重複：homosexual（homo-）、intravenous（intra-）、
  macrobiotic（macro-）が両方に出現。video を残し added 側は統合した
  （Batch 4 の diameter・epicenter・apostle と同じ扱い）。
  さらに macrophage は added 内で2エントリ重複していた
  （マクロファージ版と大食細胞版。Gemini 自身が後者に「追加語重複注意」と注記）。
  マクロファージ版を採用し、大食細胞版を DROP した。
- コーパス（最終 130語）：CEFR 1語（intravenous B2）、NGSL 0語、
  どちらもなし 129語。
- ピクトグラム（最終 130語）：いずれも既存ピクトグラムなしのため
  **全て新規**（130語分＋接頭辞サムネイル 6個＝136個）。
  `assets/pictos/` に最終130語のファイルは存在しない（ビルド時に要確認）。

## コピー間の差異（5件）

- hexatomic（hexa added）：破損コピー（見出し語 hexatomic＋hexagonal の内容、
  例文 "Bees build hexagonal cells."）を棄却し、正しいコピー
  （六原子の、"Sulfur can be hexatomic."）を採用。スコア -9 vs 4。
- macrophage（macro added）：マクロファージ版（"Macrophages engulf bacteria."）
  と大食細胞版（"Tissue macrophages clean debris."、note「追加語重複注意」）。
  標準的な訳語のマクロファージ版を採用。
- macrobiotic（macro）：video 版（マクロビオティックの）と added 版
  （長寿食の、note「videoと重複注意」）。video を残し added は統合。
- homosexual（homo）：video 版（同性愛の・形容詞）と added 版
  （同性愛者・名詞、note「videoと品詞違い」）。video を残し added は統合。
- intravenous（intra）：video 版（静脈内の）と added 版
  （静脈注射の、note「videoと重複注意」）。video を残し added は統合。

## 動画の語（最終）

- hetero-: **heterogeneous・heterosexual・heterodox**（変更なし）
- hexa-: **hexagon・hexagonal・hexameter**（変更なし。hexagonal は行またぎのため
  抽出時に要留意だったが、コピー2から復旧済み）
- homo-: **homogeneous・homosexual・homonym**（変更なし）
- intra-: **intravenous・intramural・intranet**（変更なし）
- macro-: **macroeconomics・macrobiotic・macrocosm**（変更なし）
- mega-: **megabyte・megalomania・megaphone**（変更なし）

## 条件付き video 語の確認

Batch 3・4 と同じ扱い：実在し、分解が透明で、基部が基本語ならアプリには
採用し、note に条件付きの旨を残す。級の再確認は将来の動画制作時に行う。

- 条件付きは当初16語（heterosexual・homosexual を除く全語）だったが、
  CEFR-J 照合で **intravenous が B2** と確認できたため、条件付きは **15語** になる。
  intravenous の note は「CEFR-J B2（準1級レベル）で確認済み。」に更新した
  （準1級≒B2 のため、条件は解消）。
- 残る条件付き15語（heterogeneous・heterodox・hexagon・hexagonal・hexameter・
  homogeneous・homonym・intramural・intranet・macroeconomics・macrobiotic・
  macrocosm・megabyte・megalomania・megaphone）：いずれも辞書で実在と分解の透明性を
  直接確認済み。CEFR-J・NGSL・Oxford 3000・Oxford 5000（B2–C1 リスト）の
  いずれにも収録されていないため、級レベルの確認は動画制作時に行う。
  - heterodox：Etymonline・heterodoxos ＜ hetero- + doxa「意見」。
  - hexameter：Dictionary.com・Cambridge「a verse line consisting of six metrical feet」、
    hexa- + metron「尺度」。
  - homonym：homo- + nym「名前」。bank（銀行／土手）の例で確認。
  - macrocosm：macro- + cosm「宇宙」。megalomania：mega- の結合形 megalo- + mania「狂気」。
  - hexagon・hexagonal・megabyte・megaphone・intranet・intramural・macroeconomics・
    macrobiotic：いずれも標準的な辞書語で、分解は表層で透明。
- 条件付きでない video 2語（heterosexual・homosexual）：Gemini の判断どおり
  条件付きなしで維持。ただし CEFR-J・NGSL・Oxford 3000・Oxford 5000 の
  いずれにも収録されておらず、Gemini の級確認の根拠は PDF からは読み取れない。
  級の再確認は動画制作時に行うこと。

## DROPS（除外する語・4件）

- heterogenous（hetero- added）：heterogeneous の異形綴り。Wikipedia
  「Homogeneity and heterogeneity」・Dictionary.com 確認：heterogenous は
  本来「体外に起源をもつもの」（生物・病理の狭義）で、一般義の「不均一な」は
  heterogeneous の綴り違い。video の heterogeneous と同一語の綴り違いのため DROP。
  Batch 4 の centigramme・decametre（綴り重複）と同じ扱い。
- homogenous（homo- added）：homogeneous の異形綴り。Merriam-Webster
  「The similar word homogenous is a synonym of the same origin」、
  Wikipedia「established variant」。video の homogeneous と同一語の
  綴り違いのため DROP（同上）。
- homoiothermal（homo- added）：homoio-（ギリシャ語 homoios「似た」+
  thermē「熱」）由来で homo- の語ではない（Wikipedia Homeothermy 確認）。
  意味も homothermic（恒温の）と重なるため DROP。Batch 4 の epic・anemia
  （別系統の語）と同じ扱い。
- hexapody（hexa- added）：意味「六歩格」が video hexameter と完全重複。
  hexameter＝a verse line consisting of six metrical feet（Dictionary.com・
  Cambridge 確認）。Batch 4 の pentapody（pentameter と意味完全重複）と同じ扱い。

なお、video/added 重複の3語（homosexual・intravenous・macrobiotic）は
video を残して統合したため語としては残っており、上記の DROPS には数えていない。
macrophage の大食細胞版も同様に added 内の重複統合である。

## FIXES（修正する語）

### 意味の修正

- intrapersonal（intra-）：意味を「対話的な（自己内の）」→ **「自己内の」** に変更。
  intrapersonal は「自己内の・自分自身に関する」で、「対話的な」は
  interpersonal（対人関係の）の意味。Gemini の誤り。例文
  "Intrapersonal skills help reflection."（自己内省力は振り返りに役立つ）とも整合する。
- homophone（homo-）：意味を「同音異義語」→ **「同音異字語」** に変更。
  厳密な意味での homonym（同じ綴り・同じ音で意味が違う語：bat・bank）と
  homophone（同じ音で綴りが違う語：sea/see・write/right）は区別される
  （5minuteenglish・AdeptWrite・webgrammar ほか複数ソースで確認）。
  how も「同じ音」→「同音異字語」に変更し、note に区別を記録。
  homonym（video）の note にも「homophone（同音異字語）と区別。」を追加。

### parts の修正（分解が語を組み立てられる形に）

Gemini の parts は接尾辞部分が欠けており、連結しても見出し語に
ならないものが多かった。Batch 3・4 と同じく、欠けた接尾辞の part を
追加して組み立てられる形にした（59語）。接尾辞の gloss は data.json の
前例に準拠（-ous「〜の性質の」、-ic/-al/-ar「〜の」、-y「〜すること」、
-ize「〜化する」、-fic「なす・作る」）。

- heterogeneous（hetero- video）：hetero- + gene → **hetero- + gen + eous**（〜の）。
  語根は gene ではなく gen（ギリシャ語 genos「種類」）。gene + eous では
  "heterogeneeous" になってしまうため。
- homogeneous（homo- video）：homo- + gene → **homo- + gen + eous**（〜の）。同上。
- heterogeneity（hetero-）：hetero- + gene → **hetero- + gen + eity**（〜性）。
- homogeneity（homo-）：homo- + gene → **homo- + gen + eity**（〜性）。
- homogenize（homo-）：homo- + gene → **homo- + gen + ize**（〜化する）。
- heterosexual（hetero- video）：hetero- + sex → **hetero- + sex + ual**（〜の）。
- homosexual（homo- video）：homo- + sex → **homo- + sex + ual**（〜の）。
- heterosexuality（hetero-）：hetero- + sex → **hetero- + sex + uality**（〜であること）。
- homosexuality（homo-）：homo- + sex → **homo- + sex + uality**（〜であること）。
- heterochromia（hetero-）：hetero- + chrom → **hetero- + chrom + ia**（〜症）。
- heteroclite（hetero-）：hetero- + clit → **hetero- + clit + e**（語尾）。
  Etymonline：hetero- + -klitos（klinein「傾く・屈折させる」）由来。
- heterocyclic（hetero-）：hetero- + cycl → **hetero- + cycl + ic**（〜の）。
- heterodoxy（hetero-）：hetero- + dox → **hetero- + dox + y**（〜すること）。
- heteroecious（hetero-）：hetero- + oec → **hetero- + oec + ious**（〜の性質の）。
  note に「hetero- の末尾 -o と oec の頭 -o が1つにまとまる」を追加。
- heterogamous（hetero-）：hetero- + gam → **hetero- + gam + ous**（〜の性質の）。
- heterogamy（hetero-）：hetero- + gam → **hetero- + gam + y**（〜すること）。
- heteromorphic（hetero-）：hetero- + morph → **hetero- + morph + ic**（〜の）。
- heteroplasty（hetero-）：hetero- + plast → **hetero- + plast + y**（〜すること）。
- heterotopic（hetero-）：hetero- + top → **hetero- + top + ic**（〜の）。
- heterotrophic（hetero-）：hetero- + troph → **hetero- + troph + ic**（〜の）。
- heterozygous（hetero-）：hetero- + zyg → **hetero- + zyg + ous**（〜の性質の）。
- hexagonal（hexa- video）：hexa- + gon → **hexa- + gon + al**（〜の）。
- hexadecimal（hexa-）：hexa- + deci → **hexa- + deci + mal**（〜の）。
- hexachlorophene（hexa-）：hexa- + chlor → **hexa- + chloro + phene**
  （塩素／フェノール）。hexa + chloro + phene で組み立てられる。
- hexaplaric（hexa-）：hexa- + plar → **hexa- + plar + ic**（〜の）。
- homocentric（homo-）：homo- + centr → **homo- + centr + ic**（〜の）。
- homochromatic（homo-）：homo- + chrom → **homo- + chrom + atic**（〜の）。
- homodromous（homo-）：homo- + drom → **homo- + drom + ous**（〜の性質の）。
- homogamy（homo-）：homo- + gam → **homo- + gam + y**（〜すること）。
- homologous（homo-）：homo- + log → **homo- + log + ous**（〜の性質の）。
- homomorphic（homo-）：homo- + morph → **homo- + morph + ic**（〜の）。
- homonymy（homo-）：homo- + nym → **homo- + nym + y**（〜すること）。
- homorganic（homo-）：homo- + organ → **homo- + organ + ic**（〜の）。
  note に「homo- の末尾 -o と organ の頭 -o が1つにまとまる」を追加。
- homophobic（homo-）：homo- + phobia → **homo- + phob + ic**（〜の）。
- homothermic（homo-）：homo- + therm → **homo- + therm + ic**（〜の）。
- intramural（intra- video）：intra- + mur → **intra- + mur + al**（〜の）。
- intravenous（intra- video）：intra- + ven → **intra- + ven + ous**（〜の性質の）。
- intracardiac（intra-）：intra- + cardi → **intra- + cardi + ac**（〜の）。
- intracellular（intra-）：intra- + cell → **intra- + cell + ular**（〜の）。
- intracranial（intra-）：intra- + crani → **intra- + crani + al**（〜の）。
- intradepartmental（intra-）：intra- + department → **intra- + department + al**（〜の）。
- intradermal（intra-）：intra- + derm → **intra- + derm + al**（〜の）。
- intragenerational（intra-）：intra- + generation → **intra- + generation + al**（〜の）。
- intramolecular（intra-）：intra- + molecul → **intra- + molecul + ar**（〜の）。
- intramuscular（intra-）：intra- + muscul → **intra- + muscul + ar**（〜の）。
- intranational（intra-）：intra- + nation → **intra- + nation + al**（〜の）。
- intraocular（intra-）：intra- + ocul → **intra- + ocul + ar**（〜の）。
- intrapersonal（intra-）：intra- + person → **intra- + person + al**（〜の）。
- intraspecific（intra-）：intra- + speci → **intra- + speci + fic**（なす・作る）。
- intrauterine（intra-）：intra- + uter → **intra- + uter + ine**（〜の）。
- intravascular（intra-）：intra- + vascul → **intra- + vascul + ar**（〜の）。
- macrobiotic（macro- video）：macro- + bio → **macro- + bio + tic**（〜の）。
- macrocephaly（macro-）：macro- + cephal → **macro- + cephal + y**（〜すること）。
- macrophage（macro-）：macro- + phag → **macro- + phage**（食べるもの）。
  how も「大きく食べる」→「大きく食べるもの」に変更。
- macropsia（macro-）：macro- + ops → **macro- + ops + ia**（〜症）。
  note に「macro- の末尾 -o と ops の頭 -o が1つにまとまる」を追加。
- macroscopic（macro-）：macro- + scop → **macro- + scop + ic**（〜の）。
- macrosomia（macro-）：macro- + soma → **macro- + som + ia**（〜症）。
  soma + ia では "macrosomaia" になるため、語幹 som を用いた。
- megalomania（mega- video）：mega- + mania → **megalo- + mania**（狂気）。
  mega- の結合形 megalo-（megas「大きい」+ mania）。
- megalomaniac（mega-）：mega- + mania → **megalo- + mania + c**（〜の人）。
- megalodon（mega-）：mega- + odon → **megal- + odon**（歯）。
  Merriam-Webster：Greek megal- + -odōn "having teeth"。
- megalopolis（mega-）：mega- + polis → **megalo- + polis**（都市）。
  megalo- + polis で組み立てられる。
- megawatt-hour（mega-）：mega- + watt → **mega- + watt + hour**（時間）。

### 結合形・母音の重なりの注記（parts は pack の接頭辞形を残し、note で説明。Batch 4 の dioptic・parallel 前例）

- hexane（hexa-）：hexa- + ane のまま、note に「hexa- はここでは hex- の形
  （hex- + -ane、Wiktionary・Dictionary.com 確認済み）」を追加。
- hexose（hexa-）：hexa- + ose のまま、note に「hexa- はここでは hex- の形
  （hex- + -ose）」を追加。
- hexarch（hexa-）：hexa- + arch のまま、note に「hexa- はここでは hex- の形
  （hex- + -arch）。hexarchy の一員・六人組の首長（dictai・Academia の数詞表で確認済み）」を追加。
- hexangular（hexa-）：hexa- + angular のまま、note に「hexa- の末尾 -a と
  angular の頭 -a が1つにまとまる」を追加。
- hexathlete（hexa-）：hexa- + athlete のまま、note に「hexa- の末尾 -a と
  athlete の頭 -a が1つにまとまる」を追加。
- hexathlon（hexa-）：hexa- + athlon のまま、note に「hexa- の末尾 -a と
  athlon の頭 -a が1つにまとまる」を追加。
- hexarchy（hexa-）：hexa- + archy のまま、note に「hexa- の末尾 -a と
  archy の頭 -a が1つにまとまる」を追加。
- hexatomic（hexa-）：hexa- + atom + ic のまま、note に「hexa- の末尾 -a と
  atom の頭 -a が1つにまとまる」を追加。
- heteroecious・homorganic・macropsia：上記「parts の修正」参照
  （-o の重なりを note に記録）。

### how の修正

- intrapersonal（intra-）：意味の修正にあわせて変更なし（how は
  「自己の内」→「自己内の」のままで正しい）。
- intramural（intra- video）：how が null だったため **「壁の内」→「学内の」** を設定。
  intramural ＜ ラテン語 intra + murus「壁」。「壁の内」→「学内の」は
  標準的な意味拡張で、例文 "Intramural sports are popular." とも整合する。
- homophobia（homo-）：how を「同じ性への恐怖」→「同性愛嫌悪」→
  **「同性愛への恐怖」→「同性愛嫌悪」** に変更。
  homophobia は homosexual + phobia の合成語（George Weinberg による造語、
  Wikipedia 確認済み）で、homo- は「同じ」ではなく homosexual の略。
  note にもその旨を追加。
- homophobic（homo-）：how を「同じ性への恐怖」→「同性愛嫌悪の」→
  **「同性愛への恐怖」→「同性愛嫌悪の」** に変更。note も同上。
- hexathlete（hexa-）：how を「6つの競技者」→「六種競技選手」→
  **「6種目の競技者」→「六種競技選手」** に変更（athlete は「競技者」であって
  「6つの競技者」では橋渡しにならないため）。
- macrophotography（macro-）：how を「拡大写真」→「マクロ撮影」→
  **「大きい写真」→「マクロ撮影」** に変更（parts に合わせた）。
- megalomania（mega- video）：how の二重空白を修正
  （「大きな狂気」→  「誇大妄想」→「大きな狂気」→「誇大妄想」）。

### 例文の修正

- hexachlorophene（hexa-）：例文に見出し語が含まれていなかったため、
  "It was used as an antiseptic." → **"Hexachlorophene was used as an antiseptic."**
  （和訳は変更なし。Batch 4 の metaphor 修復と同じく原文の修復。）
- megawatt-hour（mega-）："Usage hit 10 megawatt- hours." →
  **"Usage hit 10 megawatt-hours."**（ハイフン＋空白の誤記を修復。）
- megabyte（mega- video）：和訳の空白を修正
  （"そのファイルは 5メガバイトだ。"→"そのファイルは5メガバイトだ。"）。
- homogenize（homo-）：和訳の二重空白を修正
  （"牛乳は  均質化されている。"→"牛乳は均質化されている。"）。

### note の修正・追加

- intravenous（intra- video）：「条件付き」→
  **「CEFR-J B2（準1級レベル）で確認済み。」**（上記「条件付き video 語の確認」参照）。
- homonym（homo- video）：「条件付き」に「homophone（同音異字語）と区別。」を追加。
- homophone（homo-）：note を追加。「homonym（同音異義語：同じ綴り・同じ音で
  意味が違う語）と区別。同音で綴りが違う語。」
- heteroclite（hetero-）：「専門的」→「専門的。Etymonline 確認済み：
  hetero- + -klitos（klinein「傾く・屈折させる」）由来。」
- hexane・hexose・hexarch：上記「結合形・母音の重なりの注記」参照。
- hexangular・hexathlete・hexathlon・hexarchy・hexatomic・heteroecious・
  homorganic・macropsia：上記「結合形・母音の重なりの注記」参照。
- megalodon・megalopolis：上記「parts の修正」参照（結合形の注記を追加）。
- megawatt-hour（mega-）：「専門的」に「複合単位のため分解が特殊
  （Gemini 確認表どおり）。」を追加。

## KEPT（条件付きだが維持する語）

- 条件付き video 15語（heterogeneous・heterodox・hexagon・hexagonal・hexameter・
  homogeneous・homonym・intramural・intranet・macroeconomics・macrobiotic・
  macrocosm・megabyte・megalomania・megaphone）：上記「条件付き video 語の確認」参照。
  いずれも実在し分解が透明。級の再確認は動画制作時。
- heterosexual・homosexual（条件付きなし）：Gemini の判断どおり維持。
  ただし CEFR-J・NGSL・Oxford 3000・Oxford 5000 のいずれにも未収録のため、
  級の再確認は動画制作時に行うこと。
- 分解が不確かとされた語の決着（Gemini 確認表より）：
  - hetero-：heterogamous・heterosphere・heterocyclic・heteroplasty・heterosis・
    heteroecious・heteroclite はいずれも hetero- + 標準的なギリシャ語根の
    透明な専門語として維持。heteroclite は Etymonline で直接確認済み
    （hetero- + -klitos）。残り6語は個別の辞書ページを開いての確認は
    していない（下記「検証できなかった点」参照）。
  - hexa-：hexane・hexachlorophene・hexapla・hexarch・hexatomic・hexavalent・
    hexose・hexacord・hexaplaric・hexamer はいずれも hexa-/hex- + 標準的な
    語根の透明な語として維持。hexaplaric は Wiktionary・Collins、hexarch は
    dictai・Academia の数詞表、hexane は Wiktionary・Dictionary.com で
    直接確認済み。残り7語は個別の辞書ページを開いての確認はしていない
    （下記「検証できなかった点」参照）。
    hexapla（Origen の六カ国語対照聖書）・hexaplaric（その形容詞）も維持。
    ただし hexapody は意味重複で DROP（上記 DROPS 参照）。
  - homo-：homologous・homorganic・homodromous・homoiothermal・homomorphic は
    homo- + 標準的なギリシャ語根の透明な語として維持。ただし homoiothermal は
    homoio- 由来のため DROP（上記 DROPS 参照）。残り4語は維持。
    homoiothermal のみ Wikipedia で直接確認済み。
  - intra-：intramolecular・intraspecific・intrauterine・intravascular は
    いずれも intra- + 基本語の透明な複合語。維持。
  - macro-：macrosomia・macropsia は macro- + ギリシャ語根の透明な医学語。維持。
  - mega-：megawatt-hour は標準的な複合単位。維持（分解の特殊性を note に記録）。
- 抽象・専門語だが辞書確認済み：heterochromia（虹彩異色症）・heterodyne
  （ヘテロダイン）・heterozygous（ヘテロ接合）・hexastyle（六柱式）・
  hexathlete・hexathlon・homodromous・homorganic・intradermal・
  intracardiac・macrophage・macrosomia・macropsia・megalodon・megalopolis ほか。
- intraschool（intra-）：Wiktionary に見出し語あり（"From intra- + school"、
  "Within a single school"、NYT 用例つき）。維持。
- homograph（homo- added）と heteronym（hetero- added）：いずれも
  「同綴異義語」だが、パックが異なるためクイズの衝突はない
  （Batch 4 の「パック間の同一意味は対応不要」と同じ扱い）。維持。
- heterogamy（異形配偶）vs heterogamous（異形配偶の）：名詞と形容詞で
  区別できるため維持。homogamy（同類婚）vs homogeneity（均質性）も同様。
- heterosexuality（異性愛）vs heterosexual（異性愛の）：名詞と形容詞で
  区別できるため維持。homosexuality・homosexual も同様。
- macrophage（マクロファージ）の大食細胞版との重複は解消済み
  （上記「コピー間の差異」参照）。

## 意味が近い語の扱い（クイズの衝突）

Batch 3・4 と同じく、意味が完全重複する語は落とし、日本語の意味が
区別できる語は維持する。

- hexameter（video「六歩格」）vs hexapody（added「六歩格」）：
  完全重複のため hexapody を DROP（上記 DROPS 参照）。
- homonym（video「同音異義語」）vs homophone（added「同音異字語」に修正）：
  意味の修正により重なりを解消した。
- heterogenous（「不均一な」）vs heterogeneous（video「異質な」）：
  同一語の綴り違いのため heterogenous を DROP。
- homogenous（「同種の」）vs homogeneous（video「均質な」）：
  同一語の綴り違いのため homogenous を DROP。
- homoiothermal（「恒温動物の」）vs homothermic（「恒温の」）：
  homoiothermal は homoio- 由来のため DROP。homothermic を維持。
- heterogamy（「異形配偶」）vs heterogamous（「異形配偶の」）：
  名詞と形容詞で区別できるため維持。
- heterosexual（video「異性愛の」）vs heterosexuality（added「異性愛」）：
  形容詞と名詞で区別できるため維持。homosexual・homosexuality も同様。
- homogeneity（「均質性」）vs homogenize（「均質化する」）：
  名詞と動詞で区別できるため維持。
- macroeconomics（video「マクロ経済学」）vs macroeconomic（added「マクロ経済の」）：
  名詞と形容詞で区別できるため維持。
- megalomania（video「誇大妄想」）vs megalomaniac（added「誇大妄想狂」）：
  名詞と「〜の人」で区別できるため維持。
- megawatt（「メガワット」）vs megawatt-hour（「メガワット時」）：
  単位と複合単位で区別できるため維持。
- hexagram（「六芒星」）vs hexagram の類語なし。hexahedron（「六面体」）vs
  hexagon（video「六角形」）：図形の次元が異なるため維持。

## 例文について

- PDF 抽出の行つなぎによる空白欠落は、抽出時の修復で解消済み
  （英語は空白で、日本語は無空白でつないだ）。clean JSON に
  空白欠落の残存はないことを全134語で確認した。
  （表示上の「��」は出力時の表示上のもので、JSON 本体に文字化けはないことを
  コードポイントで確認済み。）
- hexachlorophene・megawatt-hour の例文のみ修正した
  （上記 FIXES 参照）。いずれも原文の修復であり、辞書の用例からの引用ではない。
  動画制作時に台本側と突き合わせること。
- 活用形・複数形の例文は、Batch 3・4 と同じく自然な英語の例文として
  維持し、修正しない（例：megabuck の "The deal cost megabucks."、
  megawatt の "The plant outputs 500 megawatts."）。

## how: null について

36件のエントリで how が null（key は存在、値は null）：
heteroclite・heterocyclic・heterodyne・heteroecious・heterogamous・
heterogamy・heteronym・heteroplasty・heterosis・heterosphere・
heterotrophic・heterozygous（hetero-）、hexachlorophene・hexacord・
hexamer・hexane・hexapla・hexaplaric・hexarch・hexarchy・hexavalent・
hexose（hexa-）、homodromous・homogamy・homologous・homomorphic・
homonymy・homorganic（homo-）、intramolecular・intraspecific・
intrauterine・intravascular（intra-）、macropsia・macrosomia（macro-）、
megawatt-hour（mega-）。
Batch 3・4 と同じく、データモデル上は how=None を null として許容し、
ビルド時の対応は不要。intramural（video）の how は設定済み。

## コーパス照合結果（CEFR-J・NGSL の有無を語ごとに記録）

最終 130語：CEFR-J 1語（intravenous B2）、NGSL 0語、どちらもなし 129語。
Oxford 3000・Oxford 5000（B2–C1 リスト）にも video 18語はいずれも未収録
（PDF リストを直接照合）。CEFR-J・NGSL の未収録は「その級でない」ことの
証明にはならない。

| 接頭辞 | section | word | CEFR-J | NGSL |
|---|---|---|---|---|
| hetero | video | heterodox | — | — |
| hetero | video | heterogeneous | — | — |
| hetero | video | heterosexual | — | — |
| hetero | added | heterochromia | — | — |
| hetero | added | heteroclite | — | — |
| hetero | added | heterocyclic | — | — |
| hetero | added | heterodont | — | — |
| hetero | added | heterodoxy | — | — |
| hetero | added | heterodyne | — | — |
| hetero | added | heteroecious | — | — |
| hetero | added | heterogamous | — | — |
| hetero | added | heterogamy | — | — |
| hetero | added | heterogeneity | — | — |
| hetero | added | heteromorphic | — | — |
| hetero | added | heteronym | — | — |
| hetero | added | heteroplasty | — | — |
| hetero | added | heterosexuality | — | — |
| hetero | added | heterosis | — | — |
| hetero | added | heterosphere | — | — |
| hetero | added | heterotopic | — | — |
| hetero | added | heterotrophic | — | — |
| hetero | added | heterozygous | — | — |
| hexa | video | hexagon | — | — |
| hexa | video | hexagonal | — | — |
| hexa | video | hexameter | — | — |
| hexa | added | hexachlorophene | — | — |
| hexa | added | hexacord | — | — |
| hexa | added | hexadecimal | — | — |
| hexa | added | hexagram | — | — |
| hexa | added | hexahedron | — | — |
| hexa | added | hexamer | — | — |
| hexa | added | hexane | — | — |
| hexa | added | hexangular | — | — |
| hexa | added | hexapla | — | — |
| hexa | added | hexaplaric | — | — |
| hexa | added | hexapod | — | — |
| hexa | added | hexarch | — | — |
| hexa | added | hexarchy | — | — |
| hexa | added | hexastyle | — | — |
| hexa | added | hexathlete | — | — |
| hexa | added | hexathlon | — | — |
| hexa | added | hexatomic | — | — |
| hexa | added | hexavalent | — | — |
| hexa | added | hexose | — | — |
| homo | video | homogeneous | — | — |
| homo | video | homonym | — | — |
| homo | video | homosexual | — | — |
| homo | added | homocentric | — | — |
| homo | added | homochromatic | — | — |
| homo | added | homodromous | — | — |
| homo | added | homogamy | — | — |
| homo | added | homogeneity | — | — |
| homo | added | homogenize | — | — |
| homo | added | homograph | — | — |
| homo | added | homologous | — | — |
| homo | added | homomorphic | — | — |
| homo | added | homonymy | — | — |
| homo | added | homophobia | — | — |
| homo | added | homophobic | — | — |
| homo | added | homophone | — | — |
| homo | added | homopolar | — | — |
| homo | added | homorganic | — | — |
| homo | added | homosexuality | — | — |
| homo | added | homothermic | — | — |
| intra | video | intramural | — | — |
| intra | video | intranet | — | — |
| intra | video | intravenous | B2 | — |
| intra | added | intracardiac | — | — |
| intra | added | intracellular | — | — |
| intra | added | intracranial | — | — |
| intra | added | intraday | — | — |
| intra | added | intradepartmental | — | — |
| intra | added | intradermal | — | — |
| intra | added | intragenerational | — | — |
| intra | added | intragroup | — | — |
| intra | added | intramolecular | — | — |
| intra | added | intramuscular | — | — |
| intra | added | intranational | — | — |
| intra | added | intraocular | — | — |
| intra | added | intraparty | — | — |
| intra | added | intrapersonal | — | — |
| intra | added | intraschool | — | — |
| intra | added | intraspecific | — | — |
| intra | added | intrastate | — | — |
| intra | added | intrauterine | — | — |
| intra | added | intravascular | — | — |
| macro | video | macrobiotic | — | — |
| macro | video | macrocosm | — | — |
| macro | video | macroeconomics | — | — |
| macro | added | macrocephaly | — | — |
| macro | added | macroclimate | — | — |
| macro | added | macroeconomic | — | — |
| macro | added | macroevolution | — | — |
| macro | added | macrofauna | — | — |
| macro | added | macroflora | — | — |
| macro | added | macrolevel | — | — |
| macro | added | macromolecule | — | — |
| macro | added | macronutrient | — | — |
| macro | added | macrophage | — | — |
| macro | added | macrophotography | — | — |
| macro | added | macropsia | — | — |
| macro | added | macroregion | — | — |
| macro | added | macroscale | — | — |
| macro | added | macroscopic | — | — |
| macro | added | macrosomia | — | — |
| macro | added | macrostructure | — | — |
| macro | added | macrotrend | — | — |
| mega | video | megabyte | — | — |
| mega | video | megalomania | — | — |
| mega | video | megaphone | — | — |
| mega | added | megabuck | — | — |
| mega | added | megacity | — | — |
| mega | added | megadiverse | — | — |
| mega | added | megadose | — | — |
| mega | added | megafauna | — | — |
| mega | added | megahertz | — | — |
| mega | added | megahit | — | — |
| mega | added | megalith | — | — |
| mega | added | megalodon | — | — |
| mega | added | megalomaniac | — | — |
| mega | added | megalopolis | — | — |
| mega | added | megaproject | — | — |
| mega | added | megastar | — | — |
| mega | added | megastore | — | — |
| mega | added | megastructure | — | — |
| mega | added | megaton | — | — |
| mega | added | megatrend | — | — |
| mega | added | megatsunami | — | — |
| mega | added | megawatt | — | — |
| mega | added | megawatt-hour | — | — |

## パック数・語数（最終）

- hetero-: video 3 + added 19 = 22
- hexa-: video 3 + added 19 = 22
- homo-: video 3 + added 17 = 20
- intra-: video 3 + added 19 = 22
- macro-: video 3 + added 18 = 21
- mega-: video 3 + added 20 = 23
- 合計：**130語**（video 18 + added 112）。既存 1,642語と合わせて
  **1,772語**。
- ピクトグラム：130語分＋接頭辞サムネイル 6個＝136個
  （最終 130語はいずれも既存ピクトグラムなしのため全て新規）。

## パックのメタ情報

既存の準1級パックは `grade-pre1-` + 接頭辞の id 形式（5A のビルド時に
確認すること。準1級の既存パックがなければ新規の命名規則に従う）。
6パックの id / label / meaning / statement / picto / kind /
stars / next チェーンはビルド時に決定すること（本ドキュメントでは
定めない）。意味（statement）は各接頭辞の意味：
hetero-「他の・異なる」、hexa-「6つの」、homo-「同じ」、
intra-「内に」、macro-「大きい・長い」、mega-「大きい」。
macro- と mega- の違い（macro- は「大きい・長い」、mega- は「大きい」）は
ブリーフの指定どおり。homo- と hetero- は対になる接頭辞であるため、
パックの並び順は hetero- → homo- ではなく、ブリーフの順序
（hetero-・hexa-・homo-・intra-・macro-・mega-）のまま
next チェーンにすることを推奨する（ビルド時に決定）。

## 状態ファイルの訂正（expansion-driver-state.md 5B 完了の記述）

状態ファイルの 5B 完了の記述（2026-12-24 13:41）は概ね正しいが、
本検証で以下のとおり補足・訂正する。ビルド担当は訂正後の数値を使うこと。

- 「video 18語＋追加120語＝計138語」→ エントリ数としては正しいが、
  video/added の重複3件（homosexual・intravenous・macrobiotic）と
  added 内の重複1件（macrophage の2エントリ）を含むため、
  **ユニーク語は134語**。DROPS 4語を除いて最終は **130語**
  （video 18＋added 112）。
- 「video 条件付きは18語中16語」→ 検証の結果、intravenous が CEFR-J B2
  （準1級レベル）で確認できたため、**条件付きは15語**。
  heterosexual・homosexual は条件付きなし（ただし CEFR-J・NGSL・
  Oxford 3000・Oxford 5000 のいずれにも未収録のため、級の再確認は
  動画制作時に行う）。
- 「hexagonal は行またぎのため grep パターン要留意」→ 確認済み。
  `{"word":` が行末で途切れるパターンで、抽出スクリプトを修正して
  コピー2から復旧した。clean JSON には hexagonal が video として含まれている。
- 「絵にしにくい語・分解が不確かな語は確認表に列挙あり」→ 確認表の
  語名は JSON と一致した（5A・5C のような食い違いはなし。ただし確認表は
  抽出テキスト内で2回繰り返される）。分解が不確かとされた語の決着は
  上記「KEPT」参照。なお確認表の「分解が不確かな語」に挙げられた
  hexaplaric・hexarch・homoiothermal・heteroclite のうち、hexaplaric・
  hexarch・heteroclite は辞書確認済みで維持、homoiothermal は DROP。
- 「各接頭辞20語」の追加語数について：hetero-・hexa-・homo-・intra-・
  mega- は added 20エントリを確認。macro- も added 20エントリだが、
  macrophage が2エントリ重複しているためユニーク added は19語。

## 検証に使った辞書ソース

- Etymonline（Online Etymology Dictionary）：
  heteroclite・heterodox（heterodoxos 項）・hexameter・homophobia の関連語・
  hetero-（接頭辞項）。
- Merriam-Webster：heteroclite・heterogeneous・homogeneous・hexane・
  megalodon（megal- + -odōn）・heterogenous の関連語。
- Wiktionary：hexaplaric・hexapla・hexane（hex- + -ane）・intraschool
  （intra- + school）・heteroclite（heteroclitus 項）・homoiothermy 関連語。
- Dictionary.com：hexaplaric・hexane（hex- + -ane）・hexameter・
  heterogeneous（heterogenous の用法注記）。
- Collins English Dictionary：hexaplaric（hexapla 項）・hexane（hexa- + -ane）。
- Oxford Learner's Dictionaries（Oxford 3000／Oxford 5000 by CEFR level）：
  video 18語のレベル照合（PDF リストを直接照合。18語すべて未収録）。
- Cambridge Dictionary：hexameter・intraschool の関連語（interschool 項）。
- Wikipedia：Homeothermy（homoiothermy ＜ homoios「似た」+ thermē「熱」）・
  Homophobia（homosexual + phobia の合成語、Weinberg による造語）・
  Hexapla（Origen の六カ国語対照聖書）・Homogeneity and heterogeneity
  （homogenous・heterogenous の異形綴りの注記）・Megalodon 関連語。
- その他：dictai（hexarch・hexarchy）・Academia「Numerical Prefixes」
  （hexarch を6の ruler の語として掲載）・5minuteenglish・AdeptWrite・
  webgrammar（homonym vs homophone の区別）。
- コーパス：CEFR-J Wordlist v1.5（`tools/cefr-j-wordlist-v1.5.csv`）、
  NGSL 1.2（`tools/ngsl-rank.csv`）。

## 検証できなかった点

- 辞書で個別に確認したのは以下の語（条件付き video 15語＋heterosexual・
  homosexual＋DROPS 候補 4語＋分解が不確かとされた語＋意味・parts を修正した語）。
  残りの added 語は、表層の分解が語を組み立てられること
  （parts 連結チェック）と標準的なギリシャ語・ラテン語の語形成、
  および CEFR-J・NGSL の収録状況とあわせて確認した。
  個別の辞書ページを開いての確認はしていない語：
  heterochromia・heterodont・heterodyne・heteroecious・heterogamous・
  heterogamy・heteromorphic・heteronym・heteroplasty・heterosexuality・
  heterosis・heterosphere・heterotopic・heterotrophic・heterozygous・
  hexacord・hexagram・hexahedron・hexamer・hexangular・hexastyle・
  hexathlete・hexathlon・hexavalent・hexose・homocentric・homochromatic・
  homodromous・homogamy・homologous・homomorphic・homonymy・homopolar・
  homorganic・homothermic・intracardiac・intracellular・intracranial・
  intraday・intradepartmental・intradermal・intragenerational・
  intragroup・intramolecular・intramuscular・intranational・
  intraocular・intraparty・intrapersonal・intraspecific・intrastate・
  intrauterine・intravascular・macroclimate・macroeconomic・
  macroevolution・macrofauna・macroflora・macrolevel・macromolecule・
  macronutrient・macrophotography・macroregion・macroscale・
  macroscopic・macrostructure・macrotrend・megabuck・megacity・
  megadiverse・megadose・megafauna・megahertz・megahit・megalith・
  megaproject・megastar・megastore・megastructure・megaton・megatrend・
  megatsunami・megawatt。
  ただし hexaplaric・hexarch・heteroclite・intraschool・homoiothermal・
  hexane・hexapody・homonym・homophone・megalodon・megalopolis・
  homophobia は上記のとおり辞書で直接確認済み。
- hexachlorophene・megawatt-hour の修正例文（および megabyte・
  homogenize の空白修正）は、辞書の用例からの引用ではなく
  原文の修復である。動画制作時に台本側と突き合わせること。
- NGSL の順位は `tools/ngsl-rank.csv`（2809語）の収録有無のみで
  確認し、個別の順位は記録していない（収録語は0語）。
- CEFR-J・NGSL・Oxford 3000・Oxford 5000 の未収録は「その級でない」
  ことの証明にはならない。条件付き video 15語の級レベルは
  動画制作時に再確認すること。
- heterosexual・homosexual の条件付きなしの根拠（Gemini の級確認）は
  PDF からは読み取れない。級の再確認は動画制作時に行うこと。
- Gemini 確認表の「絵にしにくい語」は note に反映済みだが、
  ピクトグラムの作りやすさ自体の目視確認はビルド時のコンタクトシートで行うこと。
