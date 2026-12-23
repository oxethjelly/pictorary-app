# Batch 4 Run 4A 決定事項（2級接頭辞 7パック）

検証・クリーンアップスクリプト：`/tmp/build_batch4_clean.py`
（抽出は `/tmp/extract_batch4.py`。成果物は
`tools/batch4-run1-clean.json`。data.json は変更していない。）
対象：in-族・dia-・epi-・para-・meta-・ana-・apo-。
ブリーフは `gemini-brief-grade2-prefix-run1.md`、
抽出元は `gemini-grade2-prefix-run1-pymupdf.txt`。

## 抽出の方法と問題点

PDF 抽出テキストには各 JSON エントリが2回繰り返し出現する
（`"word"` 206件＝103語×2）。また以下の汚染があった：

- UI 成分 `expand_more` の混入、行つなぎの空白落ち（英語は空白で、
  日本語は無空白で修復）、文字列内の改行、JSON 不正エスケープ
  （`\'`、apostrophe 例文の `"it's"` の内側ダブルクォート）。
- 途中で途切れたエントリ（inactive・irrelevant・inaccurate・apology の
  片コピー）。もう一方のコピーから復旧した。
- **2エントリのフィールドが混ざった破損コピー**（重複キーを持つ JSON
  オブジェクト）：epiphany の片コピーに epitome の meaning・parts・
  how・example が混入、paralegal の片コピーに parallel の parts が混入、
  parallel の片コピーに epiphany の example が混入。重複キーを検出して
  破損コピーを棄却し、自己整合性の高いコピー（例文にその語を含む等）を
  選ぶ方式に切り替えて復旧した。単純な「長い方を採用」マージでは
  混ざったフィールドが残るため使わなかった。
- **見出し語の誤帰属**：dia- の video セクションに in- の語
  （inadequate・inefficient）が混入するなど、セクション見出しと
  エントリ内容がずれた箇所があった。見出し語自身の parts の接頭辞で
  帰属を決め直し、in- added に正した（Batch 3 と同じ方法）。

抽出結果は状態ファイルの記述と一致した（生 103語：video 21＋added 82。
in- 20・dia- 20・epi- 9・para- 10・meta- 9・ana- 8・apo- 6）。
最終確認表（in-：video impossible／invisible／irregular、条件付きなし、
追加20語）とも一致する。

## 検証結果（生データ 103語：video 21 + added 82）

- 構造チェック：**例文 FAIL 0件**（全103語の例文に見出し語を含むことを
  確認）。パック内の意味重複 0件。`how` が null のエントリは最終 4件
  （diapason・diatribe・diocesan・episode）。
- 既存 data.json（69パック・1367語）との重複：**1語**
  （apologize、pack `suf-ize` に既存「謝る」→ DROP）。
- video/added の重複：diameter（dia-）、epicenter（epi-）、
  apologize・apostle（apo-）が両方に出現。video を残し added 側は
  1エントリに統合した（apologize は上記の既存重複により全体で DROP）。
  epic は epi- の video 側の断片コピーにも出現したが、epi- の語では
  ないため全体で DROP。
- コーパス（最終 96語）：CEFR 27語（A1 1・A2 4・B1 10・B2 12）、
  NGSL 8語、両方 6語、NGSLのみ 2語、どちらもなし 67語。
- ピクトグラム（最終 96語）：いずれも既存ピクトグラムなしのため
  **全て新規**（96語分＋接頭辞サムネイル 7個＝103個）。
  `assets/pictos/`（1409ファイル）に最終96語のファイルは存在しない。

## 動画の語（最終）

- in-: **impossible・invisible・irregular**（変更なし。invisible は
  下記の条件付き）
- dia-: **diagram・dialogue・diameter**（変更なし）
- epi-: **epicenter・epidemic・episode**（変更なし。epicenter・
  epidemic は下記の条件付き）
- para-: **parachute・paragraph・parallel**（変更なし。parallel は
  下記の条件付き）
- meta-: **metabolism・metamorphosis・metaphor**（変更なし。
  3語すべて条件付き）
- ana-: **analysis・analyze・anatomy**（変更なし。anatomy は
  下記の条件付き）
- apo-: **apology・apostle**（2語のみ。apologize は data.json との
  重複で DROP したため video は2語になった。apostle は条件付き）

## 条件付き video 9語の確認

Batch 3 と同じ扱い：実在し、分解が透明で、基部が基本語ならアプリには
採用し、note に条件付きの旨を残す。級の再確認は将来の動画制作時に行う。
9語すべて辞書で直接確認した。2級≒B1。

- invisible（in-）：実在。CEFR-J **B2**、Oxford 5000 B2。
  in- + vis「見る」+ -ible で透明。維持（条件付きを追加）。
- epidemic（epi-）：実在。Oxford 5000 **B2**（CEFR-J・NGSL 未収録）。
  epi- + dem「人々」+ -ic で透明。維持（条件付きを追加）。
- parallel（para-）：実在。Oxford 5000 **B2**、NGSL B2。
  para- + allel「互いに」で語源的には透明（a の重なりが1つに
  まとまる）。維持（条件付きを追加）。
- metaphor（meta-）：実在。CEFR-J **B2**、Oxford 5000 B2。
  meta- + phor「運ぶ」で透明。維持（条件付きを追加）。
- epicenter（epi-）：実在。epi- + center で透明。維持（Gemini の
  条件付き注記を維持）。
- metabolism（meta-）：実在。Etymonline：ギリシャ語 metabolē
  ＜ metaballein「変える」＜ meta- + ballein「投げる」。
  meta- + bol + -ism で透明。維持（条件付き注記を維持）。
- metamorphosis（meta-）：実在。Etymonline：ギリシャ語
  metamorphōsis ＜ metamorphoun「変形させる」＜ meta- + morphē「形」。
  meta- + morph + -osis で透明。維持（条件付き注記を維持）。
- anatomy（ana-）：実在。ana- + tomy「切ること」で透明。
  維持（条件付き注記を維持）。
- apostle（apo-）：実在。ギリシャ語 apostolos「使者」＜ apo- +
  stellein「送る」。apo- + stle で透明。維持（条件付き注記を維持）。

条件付きでない video 語の級レベル確認：

- impossible A2・irregular B1・diagram B1・diameter B1・episode A2・
  parachute B1・paragraph A1・analysis B1・apology B1（いずれも CEFR-J）。
- dialogue：Oxford 3000 **A1**（CEFR-J・NGSL は米綴り dialog で A1
  収録のため、CEFR-J・NGSL では未収録に見える。note に記録）。
- analyze：Oxford 3000 **B1**・NGSL B1（CEFR-J 未収録）。

## DROPS（除外する語・7件）

- apologize（apo- video）：data.json の pack `suf-ize` に既存
  （「謝る」）。Batch 3 の ablaze・aboard と同じ扱い。apo- の video
  は apology・apostle の2語になる。
- epic（epi- added）：epi- の語ではない。Etymonline・Oxford・
  Merriam-Webster 確認：ギリシャ語 epikos ＜ epos「言葉」＋ -ikos。
  Batch 3 の abbreviate・abide・contraption と同じ扱い。
- diurnal（dia- added）：dia- の語ではない。Etymonline 確認：
  ラテン語 diurnalis ＜ dies「日」。Gemini 自身の note
  （「dia- ではなく日を表す語根由来」）どおり。
- anemia（ana- added）：ana- ではなく否定の an- 由来。Etymonline・
  Wikipedia 確認：ギリシャ語 anaimia「血がないこと」＜ an-「ない」＋
  haima「血」。Batch 3 の abbreviate と同じ扱い。
- anesthesia（ana- added）：否定の an- 由来。Etymonline 確認：
  ギリシャ語 anaisthēsia ＜ an-「ない」＋ aisthēsis「感覚」。
- anarchy（ana- added）：否定の an- 由来。Etymonline 確認：
  ギリシャ語 anarkhia「指導者の不在」＜ an-「ない」＋ arkhos「支配者」。
- apathy（apo- added）：apo- ではなく否定の a- 由来。Wikipedia・
  Etymonline 確認：ギリシャ語 apatheia ＜ a-「ない」＋ pathos「感情」。
  Gemini 自身の note（「apo- ではなく否定の a- 由来のため別系統」）
  どおり。

## FIXES（修正する語）

### 意味の修正

- diapason（dia-）：意味を「音階」→ **「基準音」** に変更。
  Etymonline・OED・Wordnik 確認：ギリシャ語 dia pasōn (khordōn)
  「すべての音を通して」由来で、現代の意味は「楽器・声の全音域」
  「基準音（標準ピッチ）」「オルガンの主音栓」。例文
  "The choir tuned to the diapason."（合唱団は基準音に合わせた）
  に合うのは「基準音」。note に語源の確認済みの旨を記録。

### parts の修正（分解が語を組み立てられる形に）

Gemini の parts は接尾辞部分が欠けており、連結しても見出し語に
ならないものが多かった。Batch 3 と同じく、欠けた接尾辞の part を
追加して組み立てられる形にした（33語）。

- impossible（in- video）：im- + poss → **im- + poss + ible**（〜できる）。
- invisible（in- video）：in- + vis → **in- + vis + ible**（〜できる）。
- irregular（in- video）：ir- + regul → **ir- + regul + ar**（〜の）。
- illiterate（in-）：il- + liter → **il- + liter + ate**（〜する）。
- illogical（in-）：il- + logic → **il- + logic + al**（〜の）。
- immortal（in-）：im- + mort → **im- + mort + al**（〜の）。
- inaccurate（in-）：in- + accur → **in- + accur + ate**（〜する）。
- inadequate（in-）：in- + adequ → **in- + adequ + ate**（〜する）。
- independent（in-）：in- + depend → **in- + depend + ent**（〜の）。
- inefficient（in-）：in- + effic → **in- + effic + ient**（〜の）。
- irrelevant（in-）：ir- + relev → **ir- + relev + ant**（〜の）。
- irresponsible（in-）：ir- + respons → **ir- + respons + ible**（〜できる）。
- diachronic（dia-）：dia- + chron → **dia- + chron + ic**（〜の）。
- diagonal（dia-）：dia- + gon → **dia- + gon + al**（〜の）。
- diagonally（dia-）：dia- + gon → **dia- + gon + al + ly**（〜に）。
- diaphanous（dia-）：dia- + phan → **dia- + phan + ous**（〜の性質の）。
- diathermy（dia-）：dia- + therm → **dia- + therm + y**（〜すること）。
- dioptic（dia-）：dia- + opt → **dia- + opt + ic**（〜の）。
- diuretic（dia-）：dia- + uret → **dia- + uret + ic**（〜の）。
- epidemic（epi- video）：epi- + dem → **epi- + dem + ic**（〜の）。
- epidermis（epi-）：epi- + derm → **epi- + derm + is**（〜のこと）。
- epiphany（epi-）：epi- + phan → **epi- + phan + y**（〜すること）。
- metabolic（meta-）：meta- + bol → **meta- + bol + ic**（〜の）。
- metamorphose（meta-）：meta- + morph → **meta- + morph + ose**（〜する）。
- metaphorical（meta-）：meta- + phor → **meta- + phor + ical**（〜の）。
- metabolism（meta- video）：meta- + bol → **meta- + bol + ism**（〜すること）。
- metamorphosis（meta- video）：meta- + morph → **meta- + morph + osis**（〜すること）。
- anachronism（ana-）：ana- + chron → **ana- + chron + ism**（〜すること）。
- analogy（ana-）：ana- + log → **ana- + log + y**（〜すること）。
- apology（apo- video）：apo- + log → **apo- + log + y**（〜すること）。
- apocryphal（apo-）：apo- + cryph → **apo- + cryph + al**（〜の）。
- apotheosis（apo-）：apo- + theo → **apo- + theo + sis**（〜すること）。

### 例文の修正

- metaphor（meta- video）： "Life is a journey is a common metaphor." →
  **"\"Life is a journey\" is a common metaphor."**
  （is の重複は文法誤り。引用符を付けて修復。和訳は変更なし。）

### note の修正・追加

- invisible（in- video）：条件付き注記を追加（上記「条件付き video 9語」参照）。
- epidemic（epi- video）：条件付き注記を追加。
- parallel（para- video）：条件付き注記を追加（B2＋a の重なりの説明）。
- metaphor（meta- video）：既存 note に条件付き注記を追加。
- dialogue（dia- video）：note を追加。「Oxford 3000 A1（CEFR-J・NGSL は
  米綴り dialog で A1 収録）。」
- analyze（ana- video）：note を追加。「Oxford 3000 B1・NGSL B1。」
- diatribe（dia-）：「抽象的で絵にしにくい・分解が不確か」→
  「抽象的で絵にしにくい。dia-＋tribein「こする」は Etymonline で
  確認済み（dia- はここでは「離れて／徹底的に」の意）」。
- diocesan（dia-）：「抽象的で絵にしにくい・分解が不確か」→
  「抽象的で絵にしにくい。語源は dia-＋oikein「家を管理する」によるもので、
  表層では dia-＋oik と読めない（Etymonline 確認済み）」。
- diapason（dia-）：「まれな語・分解が不確か」→
  「まれな語。dia pasōn「すべての音を通して」由来は Etymonline・OED で
  確認済み。」（意味の修正とあわせて実施。）

## KEPT（条件付きだが維持する語）

- 条件付き video 9語（invisible・epidemic・parallel・metaphor・
  epicenter・metabolism・metamorphosis・anatomy・apostle）：
  上記「条件付き video 9語の確認」参照。いずれも実在し分解が透明。
  級の再確認は動画制作時。
- dialogue（dia- video）：CEFR-J・NGSL には未収録だが、Oxford 3000 A1
  であり、NGSL には米綴り dialog が A1 で収録されている。綴りの違い
  による未収録のため、条件付きなしで維持。
- analyze（ana- video）：CEFR-J 未収録だが、Oxford 3000 B1・NGSL B1
  のため条件付きなしで維持。
- parallel（para- video）：parts は para- + allel で、表層では
  paraallel にならない（a の重なりが1つにまとまる）。Batch 3 の
  contralto と同じく語源表示の parts として維持し、note にその旨を記録。
- diocesan（dia- added）：parts は dia- + oik で、表層では diocesan
  にならない（dioikēsis 由来）。Etymonline で dia-＋oikos「家」を
  確認済みのため維持し、note にその旨を記録。Batch 3 の benign・
  abstract と同じ扱い。
- episode（epi- video）：parts は epi- + sode で、真の形は
  epi- + eis- + hodos「入り込む道」。Gemini の note
  （「分解は語源的（epi- + eis- + hodos）で直感的でないため null」）
  どおり、表層分割として維持。
- diatribe（dia- added）：parts は dia- + tribe「こする」。
  Etymonline で dia「離れて」＋ tribein「こする」を確認済みのため、
  note の不確かの部分を削除して維持。
- diapason（dia- added）：parts は dia- + pason「すべて」。
  Etymonline・OED で dia pasōn「すべての音を通して」を確認済みの
  ため、意味を「基準音」に修正したうえで維持。
- dioptic・diuretic（dia- added）：表層では dia- + opt／uret と
  ならない（dia- は母音の前で di- になる。Etymonline の dia- 項に
  "before vowels, di-" と明記）。語源表示の parts として維持。
- apostle（apo- video）：parts は apo- + stle で、表層では apostle
  にならない（連結の -o- を省略した表示）。ギリシャ語 apostolos
  ＜ apo- + stellein「送る」で確認済みのため維持。
- metabolism・metamorphosis・metaphor（meta-）：同一語根の関連語
  （metabolic・metamorphose・metaphorical）と意味が重なるが、品詞
  （名詞・形容詞・動詞）で区別できるため維持。
- analysis・analyze（ana- video）：名詞「分析」と動詞「分析する」で
  区別できるため維持。Batch 3 の contradict 系と同じ扱い。
- paradigm・paradox・paralegal・paralyze・paramedic・paranormal・
  parapet・paraphrase・parasite・parasol（para-）：いずれも para- の
  語であることを辞書で確認済み（parachute「落下を防ぐ」、
  paradigm「そばに示す」、paradox「意見の外」、paralegal「法律のそば」、
  paralyze「そばで緩める」、paramedic「医師のそば」、
  paranormal「普通からはずれた」、parapet「胸を守る」、
  paraphrase「そばに並べて言う」、parasite「食べ物のそば」、
  parasol「太陽を防ぐ」）。para- の意味が「そばに」「防ぐ」
  「はずれて」と分かれるが、各エントリの note にどの意味かを記録済み。

## 意味が近い語の扱い（クイズの衝突）

Batch 3 は意味が完全重複する語を落とした。以下は日本語の意味が
区別できるため維持する。

- incorrect（added「間違った」）vs inaccurate（added「不正確な」）：
  日本語の意味が区別できるため維持する。
- inadequate（added「不十分な」）vs incomplete（added「不完全な」）：
  日本語の意味が区別できるため維持する。
- metabolism（video「新陳代謝」）vs metabolic（added「代謝の」）：
  名詞と形容詞で区別できるため維持する。
- metamorphosis（video「変態／大変身」）vs metamorphose（added「変形する」）：
  名詞と動詞で区別できるため維持する。
- metaphor（video「隠喩」）vs metaphorical（added「比喩的な」）：
  名詞と形容詞で区別できるため維持する。
- analysis（video「分析」）vs analyze（video「分析する」）：
  名詞と動詞で区別できるため維持する。
- analogy（added「類推／たとえ」）vs analog（added「アナログの」）：
  名詞と形容詞で区別できるため維持する。
- apology（video「謝罪」）vs apostle（video「使徒」）：
  意味が異なるため維持する。
- diapason（added「基準音」）vs diatonic（added「全音階の」）：
  意味の修正により重なりを解消した。

## 例文について

- PDF 抽出の行つなぎによる空白欠落は、抽出時の修復で解消済み
  （英語は空白で、日本語は無空白でつないだ）。clean JSON に
  空白欠落の残存はないことを全103語で確認した。
- metaphor の例文のみ文法誤り（is の重複）があったため修正した
  （上記 FIXES 参照）。
- 活用形・複数形の例文は、Batch 3 と同じく自然な英語の例文として
  維持し、修正しない（例：metamorphose の例文 "Tadpoles metamorphose
  into frogs." は三人称複数形の自然な用法）。

## how: null について

4件のエントリで how が null（key は存在、値は null）：
diapason・diatribe・diocesan（dia-）、episode（epi- video）。
Batch 3 と同じく、データモデル上は how=None を null として許容し、
ビルド時の対応は不要。

## パック数・語数（最終）

- in-: video 3 + added 20 = 23
- dia-: video 3 + added 19 = 22
- epi-: video 3 + added 8 = 11
- para-: video 3 + added 10 = 13
- meta-: video 3 + added 9 = 12
- ana-: video 3 + added 5 = 8
- apo-: video 2 + added 5 = 7
- 合計：**96語**（video 20 + added 76）。既存 1367語と合わせて
  **1463語**。
- ピクトグラム：96語分＋接頭辞サムネイル 7個＝103個
  （最終 96語はいずれも既存ピクトグラムなしのため全て新規）。
- コーパス（最終 96語）：CEFR 27語（A1 1・A2 4・B1 10・B2 12）、
  NGSL 8語、両方 6語、NGSLのみ 2語、どちらもなし 67語。

## パックのメタ情報

既存の2級パックは `grade2-` + 接頭辞の id 形式（4B・4C のビルド時に
確認すること。2級の既存パックがなければ新規の命名規則に従う）。
7パックの id / label / meaning / statement / picto / kind /
stars / next チェーンはビルド時に決定すること（本ドキュメントでは
定めない）。意味（statement）は各接頭辞の意味：
in-族「〜でない」、dia-「横切って／通して」、epi-「上に」、
para-「そばに／並んで」、meta-「超えて／後に／変化」、
ana-「上に／再び／逆に」、apo-「離れて／〜から」。

## 状態ファイルの訂正（expansion-driver-state.md 4A 完了の記述）

状態ファイルの 4A 完了の記述（2026-12-23 21:43）は概ね正しいが、
本検証で以下のとおり補足・訂正する。ビルド担当は訂正後の数値を使うこと。

- 「video 条件付き：epi- epicenter、meta- metabolism・metamorphosis、
  ana- anatomy、apo- apostle」→ 不完全。CEFR-J・Oxford 5000 での
  照合により、**invisible（CEFR-J B2）・epidemic（Oxford 5000 B2）・
  parallel（Oxford 5000 B2・NGSL B2）・metaphor（CEFR-J B2）** も
  条件付きであることが判明した。条件付き video 語は計 **9語**
  （上記「条件付き video 9語の確認」参照）。Gemini の確認表は
  「in-・dia-・para- は条件付きなし」としていたが、invisible・
  parallel が B2 であるため訂正する。
- 「重複注意：diameter（dia- video＋added）、epicenter（epi- video＋
  added）、apologize・apostle（apo- video＋added）」→ 確認済み。
  diameter・epicenter・apostle は video を残し added 側を統合済み。
  apologize は data.json の `suf-ize` との重複により全体で DROP
  したため、apo- の video は2語になる。
- 「分解が不確か：dia- diapason・diatribe・diocesan・diurnal、
  epi- epic、ana- anemia・anesthesia・anarchy、apo- apathy」→
  検証結果：**diapason・diatribe・diocesan は dia- の語であることを
  辞書で確認済み（維持）**。diurnal・epic・anemia・anesthesia・
  anarchy・apathy は別系統のため **DROP**（上記 DROPS 参照）。
- 「追加語は目標20語に届かず（in- 20・dia- 20・epi- 9・para- 10・
  meta- 9・ana- 8・apo- 6）」→ 正しい。抽出結果と一致する。
- 「video 21語（7接頭辞×3語、すべてそろった）＋追加82語＝計103語」
  → 抽出結果と一致する。最終は DROPS 7語を除いて **96語**
  （video 20＋added 76）。

## 検証に使った辞書ソース

- Etymonline（Online Etymology Dictionary）：
  epic・diurnal・anemia・anesthesia・anarchy・apathy・diatribe・
  diocesan（diocese／archdiocese 項）・diapason・diachronic・
  diuretic・diathermy・diastole・epidermis・epigram・epigraph・
  epilepsy・epilogue・epitaph・metabolism・metamorphosis・
  apocalypse・apotheosis・an-（接頭辞項）・dia-（接頭辞項）・
  epi-（接頭辞項）。
- Oxford Learner's Dictionaries（Oxford 3000／Oxford 5000 by CEFR level）：
  dialogue（A1）・analyze／analyse（B1）・apology（B2）・
  epidemic（B2）・parallel（B2）・metaphor（B2）・invisible（B2）。
- Merriam-Webster：epic・diapason（定義）・dioptic（定義）。
- Oxford English Dictionary（OED）：diapason。
- Wikipedia：Alpha privative／Privative・List of medical roots and
  affixes（a-／an-、ana-）・Epic poetry・Diocese。
- コーパス：CEFR-J Wordlist v1.5（`tools/cefr-j-wordlist-v1.5.csv`）、
  NGSL 1.2（`tools/ngsl-rank.csv`）。

## 検証できなかった点

- 辞書で個別に確認したのは以下の語（条件付き video 9語＋DROPS 候補
  7語＋分解が不確かとされた 8語＋epi-・para-・meta-・ana-・apo-・dia- の
  added 語の語源。in-族の 23語は、ラテン語否定接頭辞 in-／im-／il-／
  ir-＋基本英単語という透明な形で、CEFR-J・NGSL の収録状況とあわせて
  確認した。個別の辞書ページを開いての確認はしていない）：
  invisible・epidemic・parallel・metaphor・epicenter・metabolism・
  metamorphosis・anatomy・apostle・apologize・epic・diurnal・anemia・
  anesthesia・anarchy・apathy・diapason・diatribe・diocesan・
  diachronic・diadem・diaphanous・diathermy・diastole・dioptic・
  diuretic・epidermis・epigram・epigraph・epilepsy・epilogue・
  epiphany・epitaph・epitome・paradigm・paradox・paralegal・
  paralyze・paramedic・paranormal・parapet・paraphrase・parasite・
  parasol・metabolic・metacognition・metadata・metalanguage・
  metamorphose・metaphorical・metaphysics・metastasis・metaverse・
  anabasis・anachronism・anagram・analog・analogy・apocalypse・
  apocryphal・apogee・apostrophe・apotheosis・diacritic・diagnosis・
  diagonal・dialect・diaphragm・diarrhea・diatom・diatonic。
  残りの in-族の語は、表層の分解が語を組み立てられること
  （parts 連結チェック）と標準的なラテン語の語形成に基づいて採用した。
- metaphor の修正例文（引用符付き）は、辞書の用例からの引用ではなく
  原文の文法誤りを修復したものである。動画制作時に台本側と突き合わせること。
- NGSL の順位は `tools/ngsl-rank.csv`（2809語）の収録有無のみで
  確認し、個別の順位は記録していない。
- CEFR-J・NGSL の未収録は「その級でない」ことの証明にはならない
  （dialogue のように綴りの違いで未収録に見える場合がある）。
  Oxford 3000／5000 での確認を併用した。
