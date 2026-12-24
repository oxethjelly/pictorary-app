# Batch 5 Run 5C 決定事項（準1級接頭辞 6パック）

検証・クリーンアップスクリプト：`/tmp/build_batch5c_clean.py`
（抽出は `/tmp/extract_batch5c.py`、検証は
`/tmp/verify_batch5c_step1.py`・`/tmp/verify_batch5c_step1b.py`。
成果物は `tools/batch5-run3-clean.json`。data.json は変更していない。）
対象：meso-・neo-・octo-・omni-・pan-・proto-。
ブリーフは `gemini-brief-grade-pre1-prefix-run3.md`、
抽出元は `gemini-grade-pre1-prefix-run3-pymupdf.txt`。

## 抽出の方法と問題点

PDF 抽出テキストには各 JSON エントリが2回繰り返し出現する
（`"word"` 178件＝89語×2）。また以下の汚染があった：

- UI 成分 `expand_more` の混入（2件）、行つなぎの空白落ち（英語は空白で、
  日本語は無空白で修復）、文字列内の改行。
- 途中で途切れたエントリの片コピー 11件（Mesolithic・mesophyll・
  mesomorph・neon・octave・omniscient・omnidirectional・pandemic・
  panoramic・proton・protostar）。もう一方のコピーから復旧した
  （Batch 4 と同じ方法）。11件すべて、採用したコピーは全フィールド
  あり・例文に見出し語を含む完全なもの。
- **確認表領域への JSON 断片の混入による誤帰属**：meso- の
  Mesoamerica・mesentery・mesopause が neo- の video セクションに、
  pan- の panoptic・pantheism が proto- の video セクションに
  混入していた。見出し語自身の parts の接頭辞で帰属を決め直し
  （Batch 4 と同じ方法）、正しい接頭辞のエントリに統合した。
  誤帰属した5コピーは重複として除去。
- **video/added の重複 7語**：mesoscale・neologism・neonatal・
  panacea・panorama・protagonist・protocol が video と added の
  両方に同一内容（意味・parts・how・例文・note が一致）で出現。
  Batch 4 の diameter・epicenter・apostle と同じ扱いで、video を残し
  added 側は1エントリに統合した。
- **proto- video の確認**：任務文・state ファイルの通り、video 3語は
  **prototype・protocol・protagonist**。proton は added。
  ブラウザ報告の proton は誤りで、抽出 txt の JSON を正とした
  （Batch 5 の 5A と同じく確認表の語名と JSON が食い違う前例）。

抽出結果は状態ファイルの記述と一致した（生 89語：video 18＋added 71。
meso- 13・neo- 18・octo- 15・omni- 14・pan- 15・proto- 14。
上記7語の video/added 重複スロットを含めると 96スロット）。

## 検証結果（生データ 89語：video 18 + added 71）

- 構造チェック：**例文 FAIL 0件**（全89語の例文に見出し語を含むことを
  確認）。パック内の意味重複 0件（下記「意味が近い語の扱い」参照）。
  `how` が null のエントリは最終 3件（neoprene・octothorpe・
  omnifarious）。
- 既存 data.json（87パック・1,642語）との重複：**0語**。
- ラン内の video/added 重複：上記7語。すべて video を残し統合済み。
- コーパス（最終 87語）：CEFR 2語（October A1・pandemic B2）、
  NGSL 0語、両方 0語、どちらもなし 85語。
  （生 89語では CEFR 2語・NGSL 0語・両方 0語・どちらもなし 87語。）
- ピクトグラム（最終 87語）：いずれも既存ピクトグラムなしのため
  **全て新規**（87語分＋接頭辞サムネイル 6個＝93個）。
  `assets/pictos/`（1,702ファイル）に最終87語のファイルは存在しない。

## 動画の語（最終）

- meso-: **mesosphere・Mesolithic・mesoscale**（変更なし）
- neo-: **neon・neologism・neonatal**（変更なし）
- octo-: **octopus・octagon・octave**（変更なし）
- omni-: **omnivore・omnipotent・omniscient**（変更なし）
- pan-: **pandemic・panorama・panacea**（変更なし）
- proto-: **prototype・protocol・protagonist**（変更なし。proton は
  added。ブラウザ報告の proton は誤り）

## 条件付き video 18語の確認

Batch 3・4 と同じ扱い：実在し、分解が透明で、基部が基本語なら
アプリには採用し、note に条件付きの旨を残す。級の再確認は将来の
動画制作時に行う。18語すべて辞書で直接確認した。準1級≒B2。

- mesosphere（meso-）：実在。Merriam-Webster・Wiktionary：
  meso- + -sphere。維持（条件付き注記を維持）。
- Mesolithic（meso-）：実在。meso- + lithos「石」、中石器時代。
  維持（条件付き注記を維持）。
- mesoscale（meso-）：実在。meso- + scale、気象用語。
  維持（条件付き注記を維持）。
- neon（neo-）：実在。Dictionary.com：ギリシャ語 néon「新しい」
  （néos の中性形）＋ -on。維持（条件付き注記を維持）。
- neologism（neo-）：実在。Etymonline：1772年初出、neo- + -logism。
  維持（条件付き注記を維持）。
- neonatal（neo-）：実在。neos「新しい」＋ラテン語 natalis
  「生まれた」。維持（条件付き注記を維持）。
- octopus（octo-）：実在。Etymonline：ギリシャ語 oktōpous
  「8本足のもの」＜ oktō「8」＋ pous「足」。維持（条件付き注記を維持）。
- octagon（octo-）：実在。Etymonline：ギリシャ語 oktagōnos
  「8つの角」＜ okta-「8」＋ gōnia「角」。維持（条件付き注記を維持）。
- octave（octo-）：実在。ラテン語 octava「8番目の」。維持
  （条件付き注記を維持）。
- omnivore（omni-）：実在。Etymonline：ラテン語 omnivorus
  「すべてを食べる」＜ omni-＋ vorare「むさぼる」。carnivore を
  モデルに omnivorous から形成。維持（条件付き注記を維持）。
- omnipotent（omni-）：実在。Etymonline：ラテン語 omnipotens
  ＜ omnis「すべて」＋ potens「力のある」。維持（条件付き注記を維持）。
- omniscient（omni-）：実在。Etymonline：近代ラテン語
  omniscientem ＜ omni-＋ sciens「知っている」。維持
  （条件付き注記を維持）。
- pandemic（pan-）：実在。**CEFR-J B2 を確認**。pan- + dem「人々」
  + -ic で透明。準1級≒B2 のため級レベルは確認済みとし、note の
  条件付きを外して「CEFR-J B2（準1級レベル確認済み）」に更新した
  （下記 FIXES 参照）。
- panorama（pan-）：実在。pan- + horama「見ること」。維持
  （条件付き注記を維持）。
- panacea（pan-）：実在。Etymonline・Merriam-Webster：ギリシャ語
  panakeia ＜ panakēs「すべてを癒やす」＜ pan-＋ akos「治療」。
  維持（条件付き注記を維持）。
- prototype（proto-）：実在。Wiktionary：ギリシャ語 prōtótupos
  ＜ prōto-「最初の」＋ týpos「型」。「proto- + -type と分析できる」
  と明記。維持（条件付き注記を維持）。
- protocol（proto-）：実在。Merriam-Webster：ギリシャ語
  prōtokollon「巻物の最初のページ」＜ prōt-「最初の」＋ kollan
  「のりで貼る」（kolla「のり」）。維持（条件付き注記を維持）。
- protagonist（proto-）：実在。Etymonline・Merriam-Webster：
  ギリシャ語 prōtagōnistēs「主役」＜ prōtos「最初の」＋ agōnistēs
  「役者・競技者」。Merriam-Webster は「prōt- prot- + agōnistēs」
  と明記。維持（条件付き注記を維持）。

条件付きでない video 語はない（pandemic を除く17語は CEFR-J・
NGSL 未収録のため条件付きを残す。Oxford 3000／5000 での級確認は
今回は行っていない。pandemic のみ CEFR-J B2 で確認済み）。

## DROPS（除外する語・2件）

- panhandle（pan- added）：pan- の語ではない。Etymonline・
  Dictionary.com 確認：pan（フライパン）＋ handle（取っ手）。
  「細長く突き出た地域」「物乞いをする」の意はいずれもフライパンの
  取っ手の形に由来する。Gemini 自身の note（「このpan-は接頭辞
  「すべて」ではなく「フライパン」由来。今回は除外推奨」）どおり。
  Batch 4 の epic・diurnal と同じ扱い。pan- の added は 12語→11語。
- panglossian（pan- added）：人名由来のエポニムで、pan- の語として
  教えると誤解を招く。Etymonline 確認：1831年初出、Voltaire の
  『Candide』（1758）の登場人物 Pangloss（フランス語 Panglosse）
  に由来。Pangloss という名前自体は pan-「すべて」＋ギリシャ語
  glōssa「舌」からの造語だが、panglossian という語はその固有名詞
  に -ian を付けたもので、「極度に楽観的な」という意味は
  pan- + gloss からは導けない。Gemini 自身が how を null とし
  「人名由来で分解が不確か」と注記している。parts として与えられた
  pan- + gloss + -ian は名前の語源であって語自体の形成ではないため、
  このまま載せると「すべて＋舌→楽観的」という誤った導出を教える
  ことになる。Batch 3 の isolate・demijohn と同じく不採用。
  pan- の added は 11語→10語。
  （判断の留保：名前の語源に pan- が含まれることは確かなので、
  「Pangloss 由来のエピソード語」として別枠で扱う判断もあり得る。
  その場合は parts・how を作り直す必要がある。）

## FIXES（修正する語）

### parts の修正（分解が語を組み立てられる形に）

Gemini の parts は母音脱落・語尾欠落のため連結しても見出し語に
ならないものがあった。Batch 4 の dec-／pent-／quadru- の結合形への
修正と同じく、母音脱落語は結合形に、欠けた語尾は補完した（9語）。

- mesentery（meso-）：meso- + enter + -y → **mes- + enter + -y**。
  Etymonline：医学ギリシャ語 mesenterion「腸の真ん中」＜ mesos＋
  enteron。母音の前で meso- の -o- が落ちる。
- meson（meso-）：meso- + -on → **mes- + -on**。Etymonline：
  ギリシャ語 mesos「中間の」＋素粒子接尾辞 -on（1939年）。
- neon（neo- video）：[neo-] のみ → **ne- + -on**。
  Dictionary.com：ギリシャ語 néon「新しい」＋ -on。単一 parts
  では組み立てられなかったため補完した。
- neonate（neo-）：neo- + nat → **neo- + nat + e**（〜の者…ではなく
  名詞の語尾）。-e は名詞化の語尾で、欠落していたため補完した。
- omnivore（omni- video）：omni- + vor → **omni- + vor + e**。
  Etymonline：omnivorous から carnivore をモデルに形成。
  -e は carnivore・herbivore と同じ名詞化の語尾。
- proton（proto- added）：proto- + -on → **prot- + -on**。
  Wiktionary：「proto- + -on と分析できる」。表層では -o- が落ちる。
  Etymonline の proto- 項にも "before vowels, prot-" と明記。
- protagonist（proto- video）：proto- + agon + -ist →
  **prot- + agon + -ist**。Merriam-Webster：「prōt- prot- +
  agōnistēs」と明記。母音の前で proto- の -o- が落ちる。
- panoramic（pan-）：pan- + orama + -ic → **pan- + oram + -ic**。
  panorama + -ic で語末の -a が落ちる（panoramic）。
- octogenarian（octo-）：octo- + gen + -arian →
  **octo- + genarian**（「〜十歳の人」）。"gen" の gloss
  「10の集まり・生む」は誤り。-gen- はラテン語 octogenarius
  （80歳の）の分配を表す語尾由来で、「生む」の意味ではない。
  Wiktionary の表層分析（octo- + -genarian、septuagenarian・
  nonagenarian と同じ形）に合わせた。how も
  「「80歳の」＋「人」→「80代の人」」から
  「「8」＋「〜十歳の人」→「80代の人」」に修正した。

### 意味・gloss の修正

- neoteny（neo-）：part "ten" の gloss「保つ」→ **「伸ばす」**。
  Dictionary.com・Collins 確認：ギリシャ語 neo-＋ teinein
  「伸ばす」＋ -ia。造語者 Kollmann がラテン語 tenere「保つ」と
  混同したものと言われる（Wikipedia「Neoteny」）。
  how も「「若い状態を」＋「保つこと」→「幼形成熟」」から
  「「若い」＋「伸ばす（成長を引き延ばす）」→「幼形成熟」」に修正し、
  note に混同の旨を追加した。

### note の修正・追加

- omnipresence（omni-）：「360度広がる矢印とマイクの絵で表現しやすい」
  → **「どこにでもあるものの絵で表現可能」**。マイクは
  omnidirectional からのコピー＆ペースト誤り。
- pandemic（pan- video）：条件付き注記を外し、
  「CEFR-J B2（準1級レベル確認済み）。地球全体とマスクやウイルスの絵で
  非常に表現しやすい」に更新（上記「条件付き video 18語の確認」参照）。
- octothorpe（octo-）：「分解のthorpeの語源が不確か（8つの点や村などの
  説あり）。#の絵そのもので表現可能」→
  「OED 1974年初出。Bell Labs の造語。octo-（8つの点）は確かだが
  -thorpe の由来には諸説あり（Jim Thorpe 説・Oglethorpe 説・
  古ノルド語 thorp「村」説）。#の絵そのもので表現可能」
  （下記 KEPT 参照）。
- omnifarious（omni-）：「やや文語的。fari部分の分解は一般的でなく不確か」
  → 「後期ラテン語 omnifarius「あらゆる種類の」由来は
  Etymonline・OED で確認済み。fari の分解は一般的でないため
  how は null のまま」。
- omnificent（omni-）：「まれな文語。抽象的で絵にしにくい」→
  「MW 確認：1677年初出、ラテン語 omni-＋-ficent（magnificent と
  同じ -ficent）。まれな文語。抽象的で絵にしにくい」。
- neomort（neo-）：「まれな倫理・医学用語で絵にしにくい」→
  「1974年 Willard Gaylin の造語（Harper's）。脳死状態の人体を指す
  生命倫理用語でまれ。絵にしにくい」。
- neon（neo- video）：how を「「新しい（元素）」→「ネオン」」から
  「「新しい」＋「元素」→「ネオン」」に修正（parts の修正に合わせた）。

## KEPT（条件付きだが維持する語）

- 条件付き video 17語（pandemic を除く全語）：上記「条件付き video
  18語の確認」参照。いずれも実在し分解が透明。級の再確認は動画制作時。
- octothorpe（octo- added）：維持。OED 1974年初出の実在語で、
  octo-（# の8つの点）は諸説なく確か。-thorpe の由来に諸説ある
  （Jim Thorpe への献名説、Oglethorpe 説、古ノルド語 thorp「村」説、
  ジョーク説）が、octo- の語であることは確か。how は null のまま
  （Batch 4 の centenier・pentacle と同じく、分解が不確かな部分を
  含む語は注記つきで許容する）。
- omnifarious（omni- added）：維持。Etymonline・OED 確認：
  1650年代、後期ラテン語 omnifarius「あらゆる種類の」＜
  omnifariam「あらゆる側に」由来。omni- の語であることは確か。
  how は null のまま。
- neoprene（neo- added）：維持。実在語（合成ゴムの商標名）。
  -prene はクロロプレン由来の化学名で一般的な語根ではないため
  how は null のまま。確認表の指摘どおり。
- neomort（neo- added）：維持。実在語。1974年 Willard Gaylin の
  造語（Harper's 誌「Harvesting the Dead」）。Sage『Encyclopedia of
  Death and the Human Experience』に項目あり。neo- + mort「死」で
  分解は透明。まれな専門語だが Batch 4 の専門語・古語の前例
  （hemicellulose・demimonde・tercentenary ほか）と同じく維持。
- omnicompetent（omni- added）：維持。The Free Dictionary・
  Wiktionary 確認：「あらゆる事柄に対処できる」。omni- + competent
  で透明。
- omnificent（omni- added）：維持。Merriam-Webster 確認：
  「創造力に限りがない」、1677年初出、ラテン語 omni-＋-ficent。
- neology（neo- added）：維持。Etymonline 確認：1793年初出、
  neo- + -logie「言語における革新」。neologism（新語）とは
  過程・行為で区別できる。
- neoteny（neo- added）：維持。Dictionary.com・Merriam-Webster・
  Collins 確認。gloss の誤りは上記 FIXES で修正済み。
- mesomorph（meso- added）：維持。Britannica・APA Dictionary
  確認：Sheldon の体型分類（中胚葉型・筋肉質）。meso- + morph で透明。
  （性格との関連づけは現在では疑似科学とされるが、語の意味
  「筋肉質の体型」に影響はない。note は体型のみを扱っており修正不要。）
- octopod（octo- added）：維持。Wiktionary 確認：octo- + -pod、
  Octopoda（八腕類）の仲間。octopus「タコ」とは分類群／動物で
  区別できる（下記「意味が近い語の扱い」参照）。
- October（octo- added）：維持。ラテン語 October ＜ octo「8」＋
  -ber（月の接尾辞）。古代ローマ暦で8番目の月だったことに由来する
  octo- の語。CEFR-J A1 を確認（added の語のため note の変更なし）。
- Mesolithic・Mesoamerica・Mesopotamia・Mesozoic・Neolithic（固有名詞・
  時代名）：維持。大文字のまま（下記「大文字の見出し語について」参照）。
- omni-channel・pan-African・pan-Asian・pan-European・proto-human・
  proto-industrial・proto-oncogene（ハイフンつき見出し語）：維持。
  いずれも実在語で parts はハイフンを除けば組み立てられる。
  data.json にハイフンつき見出し語の前例あり（co-founder・
  extra-large・semi-〜 9語）。picto ファイル名はビルド時に決定する
  こと（vice- の前例ではスペース→ハイフン）。
- octogenarian（octo- added）：維持。parts の誤りは上記 FIXES で
  修正済み。octo- + -genarian で透明。
- protocol（proto- video）：parts は proto- + col で、表層では
  protocol にならない（連結の -o- を省略した表示。Merriam-Webster：
  prōt- + kollan）。Batch 4 の apostle と同じく語源表示の parts
  として維持。parts 自体の修正は不要（proto- + col で組み立てられる）。
- octave（octo- video）：parts は oct- + -ave。ラテン語 octava
  「8番目」由来で、-ave は「〜番目」の学習用の表示。Batch 4 の
  decade（dec- + -ade）と同じ扱いで維持。
- octant（octo- added）：parts は oct- + -ant。ラテン語 octans
  「8分の1」由来。維持。
- panacea（pan- video）：parts は pan- + acea。ギリシャ語 panakeia
  ＜ panakēs「すべてを癒やす」由来で、acea は akos「治療」の
  結合形。維持。

## 意味が近い語の扱い（クイズの衝突）

Batch 3・4 と同じく、意味が完全重複する語は落とし、日本語の意味が
区別できる語は維持する。パック間の同一意味はクイズがパック内出題の
ため対応不要。Gemini の最終確認表にある
「動画語と品詞・意味が重複する語（octagonal, omnivorous, panoramic,
prototypical など）は、クイズ選択肢やピクトグラム選定時に除外・調整」
という注意は、以下の区別により対応済みのため追加の除外はしない。

- octagon（video「八角形」）vs octagonal（added「八角形の」）：
  名詞と形容詞で区別できるため維持する。
- octopus（video「タコ」）vs octopod（added「八腕類（タコ類）」）：
  動物と分類群で区別できるため維持する。
- omnivore（video「雑食動物」）vs omnivorous（added「雑食性の」）：
  名詞と形容詞で区別できるため維持する。
- omnipotent（video「全能の」）vs omnipotence（added「全能（名詞）」）：
  形容詞と名詞で区別できるため維持する。
- omniscient（video「全知の」）vs omniscience（added「全知（名詞）」）：
  形容詞と名詞で区別できるため維持する。
- omnipresent（added「遍在する」）vs omnipresence（added「遍在」）：
  形容詞・動詞的用法と名詞で区別できるため維持する。
- panorama（video「パノラマ（全景）」）vs panoramic（added
  「パノラマの（全景の）」）：名詞と形容詞で区別できるため維持する。
- prototype（video「試作品・原型」）vs prototypical（added
  「典型的な・原型の」）：名詞と形容詞で区別できるため維持する。
- neologism（video「新語」）vs neology（added「新語使用・新語作成」）：
  語そのものと過程・行為で区別できるため維持する。
- neonatal（video「新生児の」）vs neonate（added「新生児」）：
  形容詞と名詞で区別できるため維持する。
- Mesolithic（video「中石器時代の」）vs Neolithic（added
  「新石器時代の」）：異なる時代で区別できるため維持する。

## 例文について

- PDF 抽出の行つなぎによる空白欠落は、抽出時の修復で解消済み
  （英語は空白で、日本語は無空白でつないだ）。clean JSON に
  空白欠落の残存はないことを全89語で確認した。
- 活用形・複数形の例文は、Batch 3・4 と同じく自然な英語の例文として
  維持し、修正しない（例：neonate の "The hospital treats critically
  ill neonates."、omnivore の "Bears and humans are examples of
  omnivores."、octuplet の "The birth of octuplets made international
  news."）。
- 例文の誤りはなかったため、新規作成・大幅修正した例文はない。

## how: null について

3件のエントリで how が null（key は存在、値は null）：
neoprene（neo-）、octothorpe（octo-）、omnifarious（omni-）。
Batch 3・4 と同じく、データモデル上は how=None を null として許容し、
ビルド時の対応は不要。いずれも分解の不確かな部分を注記つきで
残したもので、panglossian・panhandle は DROP したため含まれない。

## 大文字の見出し語について

Mesolithic（video）・Mesoamerica・Mesopotamia・Mesozoic・Neolithic
の5語は、標準英語のつづりどおり頭文字を大文字のままとする。
いずれも固有名詞的な時代名・地域名で、小文字化すると誤りになる
（Mesolithic＝中石器時代、Mesoamerica＝メソアメリカ文化圏、
Mesopotamia＝メソポタミア地域、Mesozoic＝中生代、Neolithic＝
新石器時代）。**既存 data.json（1,642語）に大文字の見出し語の
前例はない**（全語小文字）。picto ファイル名はビルド時に決定する
こと（小文字化するのが既存の命名規則に沿うと見込まれるが、
本ドキュメントでは定めない）。pan-African・pan-Asian・
pan-European のハイフン後の大文字（固有名詞由来の形容詞）も
同様にそのままとする。

## コーパス照合結果（語ごと）

CEFR-J Wordlist v1.5・NGSL 1.2 との照合（単語と完全一致、
大文字小文字を区別しない）。最終 87語のうち CEFR 収録は 2語のみ、
NGSL 収録は 0語。

| 接頭辞 | 語 | CEFR-J | NGSL |
|---|---|---|---|
| meso- | mesosphere | — | — |
| meso- | Mesolithic | — | — |
| meso- | mesoscale | — | — |
| meso- | Mesopotamia | — | — |
| meso- | mesoderm | — | — |
| meso- | mesophyll | — | — |
| meso- | meson | — | — |
| meso- | Mesozoic | — | — |
| meso- | mesocarp | — | — |
| meso- | mesomorph | — | — |
| meso- | Mesoamerica | — | — |
| meso- | mesopause | — | — |
| meso- | mesentery | — | — |
| neo- | neon | — | — |
| neo- | neologism | — | — |
| neo- | neonatal | — | — |
| neo- | Neolithic | — | — |
| neo- | neophyte | — | — |
| neo- | neoclassical | — | — |
| neo- | neoliberal | — | — |
| neo- | neoconservative | — | — |
| neo- | neophobia | — | — |
| neo- | neoteny | — | — |
| neo- | neoplasm | — | — |
| neo- | neoprene | — | — |
| neo- | neocolonialism | — | — |
| neo- | neomort | — | — |
| neo- | neotropical | — | — |
| neo- | neology | — | — |
| neo- | neonate | — | — |
| neo- | neomycin | — | — |
| octo- | octopus | — | — |
| octo- | octagon | — | — |
| octo- | octave | — | — |
| octo- | October | **A1** | — |
| octo- | octogenarian | — | — |
| octo- | octagonal | — | — |
| octo- | octopod | — | — |
| octo- | octuple | — | — |
| octo- | octuplet | — | — |
| octo- | octet | — | — |
| octo- | octant | — | — |
| octo- | octahedron | — | — |
| octo- | octosyllabic | — | — |
| octo- | octane | — | — |
| octo- | octothorpe | — | — |
| omni- | omnivore | — | — |
| omni- | omnipotent | — | — |
| omni- | omniscient | — | — |
| omni- | omnipresent | — | — |
| omni- | omnibus | — | — |
| omni- | omnivorous | — | — |
| omni- | omnidirectional | — | — |
| omni- | omnifarious | — | — |
| omni- | omnipotence | — | — |
| omni- | omniscience | — | — |
| omni- | omnipresence | — | — |
| omni- | omni-channel | — | — |
| omni- | omnificent | — | — |
| omni- | omnicompetent | — | — |
| pan- | pandemic | **B2** | — |
| pan- | panorama | — | — |
| pan- | panacea | — | — |
| pan- | pantheon | — | — |
| pan- | panoramic | — | — |
| pan- | pancreas | — | — |
| pan- | pandemonium | — | — |
| pan- | pantomime | — | — |
| pan- | pan-Asian | — | — |
| pan- | pan-African | — | — |
| pan- | pan-European | — | — |
| pan- | pantheism | — | — |
| pan- | panoptic | — | — |
| proto- | prototype | — | — |
| proto- | protocol | — | — |
| proto- | protagonist | — | — |
| proto- | protozoa | — | — |
| proto- | proton | — | — |
| proto- | protolanguage | — | — |
| proto- | protoplasm | — | — |
| proto- | protohistory | — | — |
| proto- | protostar | — | — |
| proto- | protoplanet | — | — |
| proto- | prototypical | — | — |
| proto- | proto-human | — | — |
| proto- | proto-industrial | — | — |
| proto- | proto-oncogene | — | — |

（DROP した2語：panhandle・panglossian は CEFR-J・NGSL とも未収録。）

## パック数・語数（最終）

- meso-: video 3 + added 10 = 13
- neo-: video 3 + added 15 = 18
- octo-: video 3 + added 12 = 15
- omni-: video 3 + added 11 = 14
- pan-: video 3 + added 10 = 13
- proto-: video 3 + added 11 = 14
- 合計：**87語**（video 18 + added 69）。既存 1,642語と合わせて
  **1,729語**。
- ピクトグラム：87語分＋接頭辞サムネイル 6個＝93個
  （最終 87語はいずれも既存ピクトグラムなしのため全て新規）。
- コーパス（最終 87語）：CEFR 2語（A1 1・B2 1）、NGSL 0語、
  両方 0語、どちらもなし 85語。

## パックのメタ情報

6パックの id / label / meaning / statement / picto / kind /
stars / next チェーンはビルド時に決定すること（本ドキュメントでは
定めない）。Batch 5 の run1 文書と同じ扱い。命名の前例：
準2級は `pre2-`、準2級プラスは `pre2plus-`、2級は `grade2-`。
準1級は `pre1-` が前例に沿う候補だが、ビルド時の決定に委ねる。
意味（statement）は各接頭辞の意味：meso-「中間の」、neo-「新しい」、
octo-「8つの」、omni-「すべての」、pan-「すべての・全体の」、
proto-「最初の」（いずれもブリーフの通り）。omni- と pan- は
ともに「すべての」だが、omni- は「個々のもの全部」、pan- は
「全体・汎〜」というニュアンスの違いがブリーフに明記されている
ため、statement で区別すること（例：omni-「すべての（1つ1つ全部）」、
pan-「すべての（全体として）」）。

## 状態ファイルの訂正（expansion-driver-state.md 5C 完了の記述）

状態ファイルの 5C 完了の記述（2026-12-24 17:42）は概ね正しいが、
本検証で以下のとおり補足・訂正する。ビルド担当は訂正後の数値を使うこと。

- 「video 18語（meso- 3：mesosphere・Mesolithic・mesoscale／neo- 3：
  neon・neologism・neonatal／octo- 3：octopus・octagon・octave／
  omni- 3：omnivore・omnipotent・omniscient／pan- 3：pandemic・
  panorama・panacea／proto- 3：prototype・protocol・protagonist）」
  → 正しい。抽出 JSON と一致する。proton は added（ブラウザ報告の
  proton は誤り）である点も確認済み。
- 「追加71語（meso- 10・neo- 15・octo- 12・omni- 11・pan- 12・
  proto- 11）＝計89語」→ 抽出結果と一致する。ただし video/added
  の重複 7語（mesoscale・neologism・neonatal・panacea・panorama・
  protagonist・protocol）が video と added の両方に同一内容で
  出現していたため、ユニーク語は 89語のまま、スロット数は 96。
  最終は DROPS 2語を除いて **87語**（video 18＋added 69）。
- 「pan- の panhandle は別語源（フライパン由来）で除外推奨・実質11語」
  → panhandle の DROP は確認済み。さらに **panglossian も DROP**
  （人名由来のエポニムで pan- の語として教えると誤解を招くため）
  したので、**pan- の added は実質 10語**（12語−2語）になる。
- 「分解が不確か：octo- octothorpe（-thorpe の語源に諸説）、pan-
  panglossian（人名由来）、meso-/neo- の一部（確認表参照）」→
  検証結果：**octothorpe は維持**（octo- は確か。-thorpe のみ諸説あり、
  how は null のまま）。**panglossian は DROP**（上記参照）。
  meso- は確認表の通り分解が不確かな語はなし。neo- は neoprene
  （-prene が化学名由来）のみで、how null のまま維持。
- 「video 条件付きは18語すべて」→ 正しい。ただし **pandemic は
  CEFR-J B2 を確認**できたため、note の条件付きを外し
  「CEFR-J B2（準1級レベル確認済み）」に更新した。残り17語は
  条件付きのまま。

## 検証に使った辞書ソース

- Etymonline（Online Etymology Dictionary）：
  meso-（接頭辞項）・meson・mesentery・neon（Dictionary.com 経由も
  併用）・neologism・neology・octopus・octagon・octo-（接頭辞項）・
  octa-（同項内）・omni-（接頭辞項）・omnipotent・omniscient・
  omnivore・omnivorous・omnifarious・panacea・panglossian・
  panhandler（panhandle 項）・protagonist・protocol（Merriam-Webster・
  Oxford 経由も併用）・proto-（接頭辞項）・octopod（octopus 項内）。
- Merriam-Webster：mesosphere・omnificent・omnipresence（語義）・
  neoteny・panacea・protocol。
- Oxford Advanced Learner's Dictionary：octopus・protocol・
  protagonist。
- Dictionary.com：neon・neoteny・panacea・panhandle。
- Wiktionary：mesosphere・proton・prototype・octopus・octopod・
  octogenarian（表層分析 octo- + -genarian）。
- Collins：neoteny・mesosphere・protocol。
- OED：octothorpe（1974年初出）・omnifarious（1653年初出）。
- Wikipedia：neoteny（Kollmann の混同）・mesosphere・protagonist・
  somatotype（mesomorph）・neologism。
- Britannica・APA Dictionary of Psychology：mesomorph。
- The Free Dictionary：omnicompetent・panglossian。
- Sage『Encyclopedia of Death and the Human Experience』・
  The American Scholar：neomort（Willard Gaylin 1974年の造語）。
- コーパス：CEFR-J Wordlist v1.5（`tools/cefr-j-wordlist-v1.5.csv`）、
  NGSL 1.2（`tools/ngsl-rank.csv`）。

## 検証できなかった点

- 辞書で個別に確認したのは以下の語（条件付き video 18語＋DROPS 候補
  2語＋分解が不確かとされた 5語（octothorpe・panglossian・neoprene・
  omnifarious・neomort）＋parts 修正対象 9語＋意味・gloss 修正対象
  1語（neoteny）＋意味の近い語の区別確認 11組＋その他の added 語の
  語源・実在の抽出時確認。残りの added 語（mesocarp・mesoderm・
  mesophyll・mesopause・Neolithic・neoclassical・neocolonialism・
  neoconservative・neoliberal・neophobia・neophyte・neoplasm・
  neomycin・neotropical・octagonal・octahedron・octane・octant・
  octet・octosyllabic・octuple・octuplet・omnibus・omnidirectional・
  omnipresence・omnipresent・omniscience・omnipotence・omnivorous・
  omni-channel・pancreas・pandemonium・pantheon・pantheism・
  panoptic・pantomime・pan-African・pan-Asian・pan-European・
  protozoa・protolanguage・protoplasm・protohistory・protostar・
  protoplanet・prototypical・proto-human・proto-industrial・
  proto-oncogene）は、表層の分解が語を組み立てられること
  （parts 連結チェック）と標準的なギリシャ語・ラテン語の語形成に
  基づいて採用した。個別の辞書ページを開いての確認はしていない。
- Oxford 3000／5000 での video 語の級確認は今回は行っていない。
  pandemic のみ CEFR-J B2 で確認済み。残り17語の video 語は
  CEFR-J・NGSL 未収録のため条件付きのままとした。
- NGSL の順位は `tools/ngsl-rank.csv`（2809語）の収録有無のみで
  確認し、個別の順位は記録していない（収録語は 0語）。
- CEFR-J・NGSL の未収録は「その級でない」ことの証明にはならない
  （Batch 4 の dialogue と同じ注意）。
- 修正した例文はない（例文の誤りはなかった）。how・note の修正文は
  辞書の用例からの引用ではなく原文の修復・追加である。動画制作時に
  台本側と突き合わせること。
