# Batch 5 Run 5D 決定事項（準1級接頭辞 5パック）

検証・クリーンアップスクリプト：`/tmp/build_batch5_run4_clean.py`
（抽出は `/tmp/extract_batch5_run4.py` v3。成果物は
`tools/batch5-run4-clean.json`。data.json は変更していない。）
対象：fore-・bio-・pseudo-・retro-・supra-。
ブリーフは `gemini-brief-grade-pre1-prefix-run4.md`、
抽出元は `gemini-grade-pre1-prefix-run4-pymupdf.txt`。
fore-/bio- の video 語は台本 v4
（`~/workspace/goals/youtube/gemini-roadmaps/grade-pre1-vocab/v3-prefix-7/bonus-short-scbt-grade-pre1-fore-script-v4.md`、
`...-bio-script-v4.md`）から逐語で採用（Batch 3 の前例）。

## 抽出の方法と問題点

PDF 抽出テキストには各 JSON エントリが2回繰り返し出現する
（`"word"` 222件＝109語×2＋最終確認表での重複4件）。また以下の
汚染があった：

- UI 成分 `expand_more` の混入、行つなぎの空白落ち、文字列内の改行
  （英語は空白で、日本語は無空白で修復）、途中で途切れたエントリ
  （foreman・foreleg・retrospective・retroflection・suprasellar・
  supramolecular・pseudo-event）。もう一方のコピーから復旧した。
- **2エントリのフィールドが混ざった破損コピー**（重複キーを持つ JSON
  オブジェクト）：forequarter・suprapubic・supramundane・supradural・
  supraglottic の片コピー。重複キーを検出して破損コピーを棄却し、
  自己整合性の高いコピー（例文にその語を含む等）を選ぶ方式で復旧した。
- **見出し語の誤帰属**：retro- の video セクションに pseudo- の語
  （pseudocroup・pseudoparenchyma・pseudosymmetry）が混入するなど、
  セクション見出しとエントリ内容がずれた箇所があった。見出し語自身の
  parts の接頭辞で帰属を決め直し、pseudo- added に正した
  （Batch 4 と同じ方法）。
- **ストリームの交錯**：PDF 抽出テキストは2つのストリームが交互に
  現れ、エントリが途中で切れて別ストリームの続きが挿入される。
  2コピー照合で復旧した。

抽出結果は状態ファイルの記述と一致した（生 109語：video 9＋added 100。
セクション別の内訳：fore- added 20・bio- added 20・pseudo- video 3＋
added 20・retro- video 3＋added 22（うち retrograde・retrofit は
video との重複）・supra- video 3＋added 20。retro- added の
「20語」は video 重複を除いた added-only の数）。
最終確認表（txt 末尾、lines ~2143–2380）の語数とも一致する。

## 検証結果（生データ 109語：video 9 + added 100）

- 構造チェック：**例文 FAIL 0件**（全109語の例文に見出し語を含むことを
  確認。retrograde-amnesia はスペース表記 "retrograde amnesia" で
  含むため例外として扱う — 下記「例文について」参照）。
  パック内の意味重複 0件。`how` が null のエントリは最終 12件
  （下記「how: null について」参照）。
- 既存 data.json（87パック・1,642語）との重複：**0語**。
  fore-/bio- パックは既存 data.json に存在しない（新規パック）。
- video/added の重複：retrograde・retrofit（retro-）が両方に出現。
  video を残し added 側は統合した（ドロップには数えない）。
- コーパス（最終 108語）：CEFR-J 8語（B1 6・B2 2）、NGSL 1語
  （forecast、B2・rank 2369）。両方 1語（forecast）、
  CEFR-Jのみ 7語、どちらもなし 100語。詳細は下記「コーパス照合結果」参照。
- ピクトグラム（最終 108語）：いずれも既存ピクトグラムなしのため
  **全て新規**（108語分＋接頭辞サムネイル 5個＝113個）。
  `assets/pictos/` に最終108語のファイルは存在しない（Batch 4 と同じ
  確認方法）。

## 動画の語（最終）

- fore-: **foresee・foreshadow**（2語のみ。台本 v4 固定、変更不可）
- bio-: **biodiversity・biodegradable**（2語のみ。台本 v4 固定、変更不可）
- pseudo-: **pseudonym・pseudoscience・pseudocode**（変更なし。3語すべて条件付き）
- retro-: **retrospective・retrograde・retrofit**（変更なし。
  retrospective は下記のとおり条件付きを解消、retrograde・retrofit は条件付きのまま）
- supra-: **supersonic・supranational・supramolecular**（変更なし。3語すべて条件付き）

## 未解決の衝突：fore-/bio- は2語か3語か（ビルドコーディネーターへの要請）

**本ランは任務文・ブリーフに従い、fore-/bio- の video を2語とした。**
しかし公開済みの台本 v4 は3語版である（ユーザー決定 2026-12-23 21:34：
すべての prefix/root ショートは3語、2語に減らさないこと）。

- fore- v4：foresee・foreshadow・**forecast**（S4 が forecast の分解図）。
  forecast は本ランの fore- added に含まれており、clean JSON の
  forecast の note に「台本 v4 では fore- の動画3語目。ビルド時の
  昇格判断はコーディネーターへ」と記録した。昇格する場合は added
  から video へ移動するだけで済む（CEFR-J B1・NGSL B2・rank 2369）。
- bio- v4：biodiversity・biodegradable・**biomimicry**（S4 は biomimicry）。
  biomimicry は本ランには**含まれていない**。v4 台本の FACTS 表によれば
  条件付き（Oxford Learner's Dictionaries に見出し語なし、Cambridge
  Dictionary に見出し語あり・CEFR レベル表示なし。級レベル未確認のため
  台本・メタデータでは「準1級」とは言わない）。bio- を3語にする場合は
  台本から biomimicry を追加する必要がある。
- ビルドコーディネーターは、2語のままビルドするか、3語に揃えるか
  （fore- は forecast を昇格、bio- は biomimicry を追加）を判断すること。
  2語のままなら、ショート側の v4 台本（3語版）との齟齬が残る。

## 条件付き video 9語の確認

Batch 4 と同じ扱い：実在し、分解が透明で、基部が基本語ならアプリには
採用し、note に条件付きの旨を残す。級の再確認は将来の動画制作時に行う。
9語すべて辞書で直接確認した。準1級≒C1。

- pseudonym（pseudo-）：実在。Wiktionary：ギリシャ語 pseudṓnumos
  「偽の名前」由来。pseudo- + nym「名前」で透明。維持（条件付き注記を維持し、
  Wiktionary での実在確認を note に追加）。
- pseudoscience（pseudo-）：実在。pseudo- + science で透明。
  維持（Gemini の条件付き注記を維持）。
- pseudocode（pseudo-）：実在。pseudo- + code で透明。
  維持（Gemini の条件付き注記を維持。IT系語彙のため条件付き）。
- retrograde（retro-）：実在。retro- + grade「歩み」で透明。
  維持（Gemini の条件付き注記を維持）。
- retrofit（retro-）：実在。retro- + fit で透明。
  維持（Gemini の条件付き注記を維持）。
- supersonic（supra-）：実在するが、**形態素は super- + sonic**
  （supra- ではない）。Etymonline・Merriam-Webster・Dictionary.com
  で確認（1919年、super- + sonic）。super- は supra- と同じラテン語
  super「上に・超えて」由来の同根異形のため、このパックに収録する
  判断をした（Batch 4 の vice versa の前例：表層の不一致があっても
  語源的に同じ語根なら維持）。parts を super- + sonic に修正し、
  note に条件付きの旨と同根異形の説明を記録。**判断コール**：
  厳密に supra- の語だけにしたい場合は DROP し、supra- の video は
  supranational・supramolecular の2語になる（ブリーフ上も可）。
  維持（条件付き。parts 修正あり）。
- supranational（supra-）：実在。**Oxford 5000 B2**
  （Oxford Learner's Dictionaries で確認）。supra- + national で透明。
  B2 は準1級≒C1より下のレベルだが、基部は基本語のため採用。
  維持（条件付き注記を B2 の記録に更新）。
- supramolecular（supra-）：実在。supra- + molecular で透明。
  維持（Gemini の条件付き注記を維持。学術語彙のため条件付き）。
- retrospective（retro-）：実在。**C1**（wordlevel.net による
  Oxford 5000 C1 表示。Oxford 本体ページではレベルバッジを確認できず）。
  retro- + spect + -ive で透明。C1＝準1級レベルが確認できたため、
  **条件付きを解消**し、note に C1 の記録（出典の留保つき）を残した。
  parts に -ive を補完。

条件付きでない video 語の級レベル確認（台本 v4 の FACTS 表より）：

- foresee：Cambridge **C1**・CEFR-J **B2**（出典により級が異なる。
  note に両方を記録）。
- foreshadow：**C1**（examenglishforfree の C1 リスト。Cambridge バッジ
  未確認、talktoeng は C2 掲載。note に記録）。
- biodiversity：**C1**（Oxford Learner's Topics: The environment c1＋2出典）。
- biodegradable：**C1**（Oxford Learner's＋3出典）。

## DROPS（除外する語・5件）

- biodegradable（bio- added）：video の語と同一。Gemini 自身の note
  （「動画の語と同一意味系のため重複回避の観点で要確認」）どおり。
  added 側を DROP し video を残す。
- pseudopregnancy（pseudo- added）：意味が pseudocyesis「想像妊娠」と
  実質重複する。両方とも偽妊娠（false pregnancy）の状態で、クイズの
  選択肢として衝突する。標準的な臨床用語である pseudocyesis を残し、
  pseudopregnancy を DROP する。**判断コール**：日本語の訳語は
  「偽妊娠」と「想像妊娠」で区別できるため、区別できる意味として
  両方残す判断もありうる。本検証では同一概念として DROP とした。
- retrospective-study（retro- added）：2語の句であり、単独の見出し語
  ではない（Batch 4 の pentagonal-prism・decarchy-rule と同じ扱い）。
  video の retrospective とも重なるため DROP。
- retrozone（retro- added）：辞書に見出し語なし。検索では RetroZone
  の製品名・会社名のみ。例文も捏造疑いがあるため DROP。
- retrospeaker（retro- added）：1語としての辞書の見出し語なし。
  正しい用語は "rear speaker"。Wiktionary の speaker の関連語一覧にも
  ないため DROP。

（注：retrograde・retrofit の added 側コピーは video との重複による
統合であり、DROPS には数えない。最終の video 語は retro- 3語のまま。）

## FIXES（修正する語）

### 見出し語の修正

- "retro Rocket"（retro- added）→ **retrorocket**。Dictionary.com・
  Collins で retrorocket（retro- + rocket、1945–50）として確認済み。
  例文 "Retro rockets slowed the lander." →
  **"Retrorockets slowed the lander."**（見出し語が例文に含まれる形に）。
  note に確認済みの旨を記録。

### parts の修正（分解が語を組み立てられる形に）

Batch 4 と同じく、欠けた接尾辞・語根の part を追加して組み立てられる
形にした（5語）。

- retrospective（retro- video）：retro- + spect →
  **retro- + spect + ive**（〜の）。
- retrospectively（retro-）：retro- + spect →
  **retro- + spect + ive + ly**（〜の・〜に）。
- retrograde-amnesia（retro-）：retro- + grade →
  **retro- + grade + amnesia**（健忘）。
- pseudonymity（pseudo-）：pseudo- + nymity →
  **pseudo- + nym + ity**（名前・〜であること）。nymity は形態素ではない。
- supersonic（supra- video）：supra- + sonic →
  **super- + sonic**（上に・超えて・音の）。上記「条件付き video 9語」参照。

parts 連結チェックの例外（Batch 4 の apostle と同じく、語源表示の
parts として維持し、note に記録）：

- biome：bio + ome → "bioome" にならない（o が1つにまとまる）。
  Etymonline・Oxford（B2）で bio- + -ome（ギリシャ語 -(o)ma「集合体」
  の接尾辞）を確認済み。
- biopsy：bio + opsy → "bioopsy" にならない（o が共有される）。
  bio- + -opsy「見ること」は標準的な分解。
- bionics：bio + onics → "bioonics" にならない。bio- + (electr)onics
  の混成語。
- pseudepigrapha：pseudo + epigrapha → "pseudoepigrapha" にならない
  （ギリシャ語 pseudēs の語幹母音 o→e）。Etymonline で
  pseudepigraphos ＜ pseudos「偽り」+ epigraphē「書き物」を確認済み。

### note の修正・追加

- biome（bio-）：「分解が不確かな部分がある」→
  「bio-＋-ome（ギリシャ語 -(o)ma「集合体」の接尾辞）は
  Etymonline・Oxford（B2）で確認済み。」（分解の不確かさを解消）
- pseudepigrapha（pseudo-）：「専門的で絵にしにくい；分解も要確認」→
  「専門的で絵にしにくい。Etymonline で確認済み：ギリシャ語
  pseudepigraphos「偽の題名の」＜ pseudos「偽り」＋ epigraphē
  「書き物」。複数形（単数 pseudepigraphon）。」
- pseudoparenchyma（pseudo-）：「植物・菌類学用語；分解も要確認」→
  「植物・菌類学用語。Merriam-Webster・Wiktionary で確認済み
  （菌類の偽柔組織）。」
- retromingent（retro-）：「まれな専門語で分解も要確認」→
  「まれな専門語。Wiktionary・OED で確認済み（retro-＋ラテン語
  mingere「排尿する」）。」
- retroinfection（retro-）：「医学用語で絵にしにくい」に CDC DPDx
  での確認を追加（ギョウチュウの幼虫が肛門周囲から直腸へ戻る再感染）。
- retrocognition（retro-）：「超常・抽象概念で絵にしにくい」に
  APA 心理学辞典・Wikipedia での確認を追加（retro＋cognition、過去透視）。
- retrofire（retro-）：「Dictionary.com で確認済み（retro-＋fire、
  1960–65）。」を追加。
- retroflection（retro-）：「音声学用語で絵にしにくい」に Cambridge
  Advanced Learner's での確認を追加（舌をそり返すこと）。
- supralegal（supra-）：「法学・抽象概念で絵にしにくい」に
  Wiktionary（legal の派生語）・LSD.Law での確認を追加。
- supraterrestrial（supra-）：「文学・SF寄りで要確認」→
  「Wiktionary で確認済み（superterrestrial と同義）。」
- supramundane（supra-）：「抽象的で絵にしにくい」に Wiktionary
  での確認を追加（supra-＋mundane）。
- suprapersonal（supra-）：「心理学・社会学用語で絵にしにくい」に
  Wiktionary での確認を追加（個人を超えた）。
- supraliminal（supra-）：「心理学用語で絵にしにくい」に Collins・
  Dictionary.com での確認を追加（supra-＋liminal、1890–95）。
- supramaximal（supra-）：「生理学・トレーニング用語で絵にしにくい」
  に Wiktionary での確認を追加（supra-＋maximal）。
- suprathermal（supra-）：「物理学用語で絵にしにくい」にプラズマ
  物理学の標準用語（suprathermal ions）としての確認を追加。
- pseudoclass（pseudo-）：「Web開発用語で絵にしにくい」に
  Wiktionary での確認を追加（CSS では通常 pseudo-class と綴る）。
- pseudoclassic（pseudo-）：「建築様式でやや専門的」に
  Dictionary.com・Cambridge での確認を追加（pseudo-＋classic、
  1895–1900）。
- pseudonymity（pseudo-）：「抽象的で絵にしにくい」に Cambridge
  Advanced Learner's での確認を追加（偽名の使用）。parts 修正も記録。
- pseudocarp（pseudo-）：「植物学用語」に Wiktionary での確認を追加
  （accessory fruit、偽果）。
- bionics（bio-）：「bio-＋(electr)onics の混成語。」を追加。
- pseudopodia（pseudo-）：「生物学用語」に「pseudopodium（単数）の
  複数形。」を追加。
- supramarginal（supra-）：PDF 抽出の文字化け「脳科学用語で絵にし���くい」
  を「脳科学用語で絵にしにくい」に修復。
- forecast（fore-）：「台本 v4 では fore- の動画3語目
  （foresee・foreshadow・forecast）。本ランではブリーフに従い added
  のまま。ビルド時の昇格判断はコーディネーターへ。」を追加。
- retrospective・supranational・supersonic・pseudonym：
  上記「条件付き video 9語の確認」参照。

### 文字化け・改行の修復

- 全エントリの meaning・how・example・note・parts の文字列内の改行を
  修復した（英語は空白で、日本語は無空白でつなぐ。Batch 4 と同じ規則）。
  改行修復後に残った漢字間の不要な空白も除去した（4件：
  pseudoscorpion・retrospective・retroflection・suprasellar の例文和訳）。
- supramarginal の note の文字化け（上記）を修復した。
- clean JSON に改行・文字化けの残存がないことを全108語で確認した。

## KEPT（条件付きだが維持する語）

- 条件付き video 9語（pseudonym・pseudoscience・pseudocode・
  retrograde・retrofit・supersonic・supranational・supramolecular・
  retrospective）：上記「条件付き video 9語の確認」参照。いずれも実在し
  分解が透明（supersonic は同根異形の判断つき）。級の再確認は動画制作時。
  retrospective は C1 確認により条件付きを解消した。
- 辞書で個別に確認した added 語（上記 FIXES「note の修正・追加」参照）：
  biome・pseudepigrapha・pseudoparenchyma・retromingent・retroinfection・
  retrocognition・retrofire・retroflection・supralegal・supraterrestrial・
  supramundane・suprapersonal・supraliminal・supramaximal・suprathermal・
  pseudoclass・pseudoclassic・pseudonymity・pseudocarp。
- 透明な標準形成として維持する added 語（Batch 4 の前例。個別の辞書
  ページは開いていないが、標準的な辞書語で分解が透明）：
  pseudovector・pseudoword・pseudotumor・pseudomorph・pseudogene・
  pseudomembrane・pseudo-event・pseudo-intellectual・pseudoscorpion・
  pseudopodia・pseudocyesis・retroviral・retrovirus・retroperitoneal・
  retrosigmoid・retroversion・suprasegmental・suprarenal・supraorbital・
  supraglottic・supraspinal・suprascapular・suprasellar・supradural・
  suprahyoid・supramarginal・suprapubic・suprastructural・pseudocroup、
  および fore-・bio- の added 全語。
- pseudopodia：pseudopodium の複数形を見出し語として維持（例文
  "Amoebas move using pseudopodia." が複数形で自然なため。note に
  単数形を記録）。
- retrograde-amnesia：ハイフン付き複合語として維持（確立した医学用語）。
  例文はスペース表記 "retrograde amnesia" が標準形。
- pseudo-event・pseudo-intellectual：ハイフン付き語として維持。
- retrospective・retrospect・retrospectively：名詞・形容詞・副詞で
  区別できるため維持。

## 意味が近い語の扱い（クイズの衝突）

Batch 4 は意味が完全重複する語を落とした。以下は日本語の意味が
区別できるため維持する。

- retrospect（added「回顧」）vs retrospective（video「回顧的な」）
  vs retrospectively（added「回顧的に」）：名詞・形容詞・副詞で区別できるため維持する。
- retrograde（video「逆行する」）vs retrograde-amnesia（added「逆行性健忘」）：
  一般語と医学複合語で区別できるため維持する。
- retrofire（added「逆噴射する」）vs retrorocket（added「逆噴射ロケット」）：
  動詞と名詞で区別できるため維持する。
- biography（added「伝記」）vs biopic（added「伝記映画」）：
  日本語の意味が区別できるため維持する。
- pseudonym（video「偽名」）vs pseudonymity（added「匿名性（偽名使用）」）：
  日本語の意味が区別できるため維持する。
- foretell（added「予言する」）vs forebode（added「前兆となる」）：
  日本語の意味が区別できるため維持する。
- pseudocyesis（added「想像妊娠」）vs pseudopregnancy（DROP「偽妊娠」）：
  上記 DROPS 参照。同一概念のため pseudopregnancy を落とした。

## 例文について

- PDF 抽出の行つなぎによる空白欠落・改行は、抽出時および
  クリーンアップ時の修復で解消済み（英語は空白で、日本語は無空白で
  つないだ）。clean JSON に改行・文字化けの残存はないことを全108語で
  確認した。
- retrograde-amnesia の例文 "Concussion can cause retrograde amnesia."
  はスペース表記が標準形のためそのまま維持する。ビルド時の例文
  チェック（`verify_data.py` の `word_in_example`）は見出し語の部分
  文字列で判定するため、ハイフン付き見出し語 "retrograde-amnesia" は
  例文に含まれないと判定される。**ビルド時に WORD_FORM_EXCEPTIONS へ
  の登録が必要**（Batch 4 の vice versa と同じ扱い）。
- 活用形・複数形の例文は、Batch 4 と同じく自然な英語の例文として
  維持し、修正しない（例：forewarn の例文 "Forewarned is forearmed."、
  retrorocket の例文 "Retrorockets slowed the lander." は複数形の
  自然な用法）。

## how: null について

12件のエントリで how が null（key は存在、値は null）：
pseudepigrapha・pseudoclass・pseudoclassic・pseudocroup・
pseudocyesis・pseudonymity・pseudoparenchyma・pseudovector
（pseudo- 8件）、retrograde-amnesia・retroinfection・
retromingent・retrosigmoid（retro- 4件）。
Batch 4 と同じく、データモデル上は how=None を null として許容し、
ビルド時の対応は不要。

## コーパス照合結果（語ごと）

CEFR-J Wordlist v1.5（`tools/cefr-j-wordlist-v1.5.csv`）と
NGSL 1.2（`tools/ngsl-rank.csv`）で最終108語＋ドロップ5語を照合した。

- CEFR-J 収録 8語：
  - biochemistry **B1**、biography **B1**、biology **B1**、
    forecast **B1**、forehead **B1**、foreman **B2**、
    foresee **B2**（台本 v4 の video 語）、retrospect **B1**
- NGSL 収録 1語：
  - forecast **B2**・rank 2369（CEFR-J B1 との両方収録はこの1語のみ）
- ドロップ5語（biodegradable・pseudopregnancy・
  retrospective-study・retrozone・retrospeaker）はいずれも
  CEFR-J・NGSL ともに未収録。
- それ以外の最終100語は CEFR-J・NGSL ともに未収録。
  （未収録は「その級でない」ことの証明にはならない。
  Oxford 3000／5000 での確認を併用した — 上記「条件付き video 9語」
  および台本 v4 の FACTS 表参照。）

## パック数・語数（最終）

- fore-: video 2 + added 20 = 22
- bio-: video 2 + added 19 = 21
- pseudo-: video 3 + added 19 = 22
- retro-: video 3 + added 17 = 20
- supra-: video 3 + added 20 = 23
- 合計：**108語**（video 13 + added 95）。既存 1,642語と合わせて
  **1,750語**。
- ピクトグラム：108語分＋接頭辞サムネイル 5個＝113個
  （最終 108語はいずれも既存ピクトグラムなしのため全て新規）。
- コーパス（最終 108語）：CEFR-J 8語（B1 6・B2 2）、NGSL 1語、
  両方 1語、どちらもなし 100語。

## パックのメタ情報

既存の準1級パックは `grade-pre1-` + 接頭辞の id 形式（Batch 5 の
ビルド時に確認すること。準1級の既存パックがなければ新規の命名規則に
従う）。5パックの id / label / meaning / statement / picto / kind /
stars / next チェーンはビルド時に決定すること（本ドキュメントでは
定めない）。意味（statement）は各接頭辞の意味：
fore-「前に」、bio-「命・生物」、pseudo-「偽の」、retro-「後ろに」、
supra-「上に・超えて」。

## 状態ファイルの訂正（expansion-driver-state.md 5D 完了の記述）

状態ファイルの 5D 完了の記述（2026-12-24 21:44）は概ね正しいが、
本検証で以下のとおり補足・訂正する。ビルド担当は訂正後の数値を使うこと。

- 「video 9語＋追加100語＝計109語」→ 抽出結果と一致する。
  ただし retro- added は22語（video との重複 retrograde・retrofit
  を含む）で、added-only は20語。最終は DROPS 5語を除いて
  **108語**（video 13＋added 95。video 13 は抽出の9語＋台本の
  fore-/bio- 4語）。
- 「video 条件付きは9語すべて」→ 検証結果：**retrospective は C1
  （wordlevel.net による Oxford 5000 C1 表示）を確認し条件付きを解消**。
  条件付き video 語は計 **8語**（pseudonym・pseudoscience・
  pseudocode・retrograde・retrofit・supersonic・supranational・
  supramolecular）。supranational は Oxford 5000 **B2** を確認。
- 「bio- の added に biodegradable（動画の語と重複）— ビルド時は
  ドロップすること」→ 確認済み。added 側を DROP した。
- 「retro- の「retro Rocket」は表記揺れ（retrorocket）要確認」→
  確認済み。Dictionary.com・Collins で retrorocket として確認し、
  見出し語・例文を修正した。
- 「分解が不確か：biome（-ome の扱いに揺れ）、pseudepigrapha・
  pseudoparenchyma、retromingent、supersonic」→ 検証結果：
  **biome・pseudepigrapha・pseudoparenchyma・retromingent は辞書で
  確認済み（維持）**。supersonic は **super- + sonic** であることを
  確認し、parts を修正したうえで維持（同根異形の判断コールつき。
  上記「条件付き video 9語の確認」参照）。
- 「追加語は目標20語に届かず」という記述はない（5D は全接頭辞が
  added 20語を満たした）。最終 added は bio- 19・pseudo- 19・
  retro- 17（added-only 20 から3語 DROP）。

## 検証に使った辞書ソース

- Etymonline（Online Etymology Dictionary）：
  biome（-ome 項）・pseudepigrapha・supersonic（super- 項）・
  retromingent・supralegal・biomimicry（台本 v4 の FACTS 表より）。
- Oxford Learner's Dictionaries（Oxford 3000／Oxford 5000 by CEFR level）：
  supranational（B2）・retrospective（C1、wordlevel.net による表示。
  Oxford 本体ページではレベルバッジを確認できず）・biome（B2）・
  biodiversity（C1、台本 v4 の FACTS 表より）・biodegradable（C1、
  台本 v4 の FACTS 表より）。
- Cambridge Dictionary：
  foresee（C1 バッジ、台本 v4 の FACTS 表より）・pseudoclassic・
  pseudonymity・retroflection。
- Merriam-Webster：pseudoparenchyma・supersonic。
- Dictionary.com：retrorocket・retrofire・supraliminal・pseudoclassic。
- Collins：retrorocket・supraliminal。
- Wiktionary：pseudonym・pseudoclass・pseudocarp・pseudoparenchyma・
  retromingent・supralegal・supraterrestrial・supramundane・
  suprapersonal・supramaximal・retroflex。
- APA Dictionary of Psychology：retrocognition。
- CDC DPDx：retroinfection。
- Wikipedia：retrocognition。
- LSD.Law：supralegal。
- コーパス：CEFR-J Wordlist v1.5（`tools/cefr-j-wordlist-v1.5.csv`）、
  NGSL 1.2（`tools/ngsl-rank.csv`）。

## 検証できなかった点

- 辞書で個別に確認したのは以下の語（条件付き video 9語＋DROPS 候補
  5語＋分解が不確かとされた 5語＋note を更新した added 語）：
  pseudonym・pseudoscience・pseudocode・retrograde・retrofit・
  supersonic・supranational・supramolecular・retrospective・
  biodegradable・pseudopregnancy・retrospective-study・retrozone・
  retrospeaker・biome・pseudepigrapha・pseudoparenchyma・
  retromingent・supersonic・retroinfection・retrocognition・
  retrofire・retroflection・supralegal・supraterrestrial・
  supramundane・suprapersonal・supraliminal・supramaximal・
  suprathermal・pseudoclass・pseudoclassic・pseudonymity・
  pseudocarp・bionics・pseudopodia。
  残りの語は、表層の分解が語を組み立てられること（parts 連結チェック）
  と標準的な語形成に基づいて採用した。個別の辞書ページを開いての
  確認はしていない。
- retrospective の C1 は wordlevel.net（Oxford 5000 のミラー）による
  表示で、Oxford 本体ページではレベルバッジを確認できていない。
  動画制作時の級の再確認で、Oxford 本体での確認を推奨する。
- foreshadow の C1 は examenglishforfree の C1 リストによるもので、
  Cambridge バッジは未確認、talktoeng は C2 掲載と出典により級が
  異なる（台本 v4 の FACTS 表どおり note に記録）。
- retrofit・retrograde・pseudoscience・pseudocode・supramolecular の
  Oxford 5000 レベルは個別に確認していない。条件付きのまま。
- NGSL の順位は `tools/ngsl-rank.csv`（2809語）の収録有無のみで
  確認し、forecast の rank 2369 以外の順位は記録していない。
- CEFR-J・NGSL の未収録は「その級でない」ことの証明にはならない
  （Batch 4 の dialogue と同じく、綴りの違いで未収録に見える場合が
  ある）。Oxford 3000／5000 での確認を併用した。
- fore-/bio- の video 2語か3語かの衝突（上記「未解決の衝突」参照）は
  本検証では解決していない。ビルドコーディネーターの判断を待つ。
