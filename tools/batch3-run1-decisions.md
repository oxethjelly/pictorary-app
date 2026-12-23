# Batch 3 Run 3A 決定事項（準2級プラス接頭辞 7パック）

検証・クリーンアップスクリプト：`/tmp/build_batch3_clean.py`
（抽出は `/tmp/extract_batch3_entries.py`＋`/tmp/merge_batch3.py`。
成果物は `tools/batch3-run1-clean.json`。data.json は変更していない。）
対象：ab-・ad-・bene-・contra-・counter-・endo-・eu-。
ブリーフは `gemini-brief-grade-pre2plus-prefix-run1.md`、
抽出元は `gemini-grade-pre2plus-prefix-run1-pymupdf.txt`。

## 抽出の方法と問題点

PDF 抽出テキストには JSON 文字列の途中に改行が混入し、同一 JSON が
複数回繰り返し出現する（`{"prefix":` 始まり 30個）。
`{"word":` 始まりのエントリを1件ずつパースしてマージした結果、
198件のパース成功・12件の失敗。失敗の大半は PDF ページ断片
（"expand_more"、"Classical Liberal Arts Aca…"、ユーザーの
「続きを出してください」プロンプト等）が JSON の途中に混ざったもので、
見出し語の帰属がずれたコピーもあった（例：ad- のリストに ab- の語、
counter- のリストに bene- の語が混入）。最終マージでは見出し語自身の
接頭辞で帰属を決め直し、誤帰属を修正した。

途中で途切れたオブジェクト 2件は、以下の 3語を原文から再構成した
（他のコピーにも完全な形が存在しなかったため）：

- aberrant（ab-）：UI 成分 "expand_more" が意味・parts の途中に混入。
  意味「常軌を逸した」、parts ab- + err、how「道から外れる」→
  「常軌を逸した」、例文 "Such behavior is aberrant." /
  「そのような行動は常軌を逸している。」、note「やや難解；絵にしにくい」。
- counterweight（counter-）：レイアウト抽出テキストから復元。
  意味「おもり」、parts counter- + weight、how「反対側の重さ」→
  「おもり」、例文 "A counterweight keeps the door balanced." /
  「おもりがドアの釣り合いを保つ。」、note なし。
- contradistinction（contra-）：意味「対比」、parts contra- +
  distinction、how「反対に置いて区別すること」→「対比」、
  例文 "He used the term in contradistinction to art." /
  「彼はその語を芸術と対比させて使った。」、note は
  「やや硬い語；動画の」で途切れており残りは復元不能。
  なおこの語は下記のとおり DROP したため、途切れた note の
  復元は不要になった。

## 検証結果（生データ 91語：video 9 + added 82、固定 video 11語を加えて 102語）

- 構造チェック（クリーンアップスクリプトで実施）：**例文 FAIL 0件**、
  パック内の意味重複 2件（beneficent＝benevolent → FIXES で意味を変更、
  contradistinction＝contrast → DROP）。
  DECOMP? は **7件**（すべて下記の KEPT で対応。いずれもブリーフ指定の
  分解か、母音の重なり・語源的分解によるもの）。
- 既存 data.json（1053語）との重複：**2語**
  （ablaze・aboard、いずれも pack 'a' に既存 → すべて DROP）。
- パック間の重複：なし。ラン内の重複：abstain が別義で2回出現
  （「控える」と「断つ」。「控える」を残し「断つ」を DROP）。
- video/added の重複：なし（固定 video 11語はいずれも data.json にも
  added にも存在しない）。
- コーパス（最終 95語）：CEFR 33語（A1 2・A2 5・B1 13・B2 13）、
  NGSL 18語、両方 18語、どちらもなし 62語。
- ピクトグラム（最終 95語）：いずれも既存ピクトグラムなしのため
  **全て新規**（95語分＋接頭辞サムネイル 7個＝102個）。

## 動画の語（最終）

- ab-: **abnormal・absorb・abstract**（固定、変更なし）
- ad-: **adopt・adjust・adapt**（固定、変更なし）
- bene-: **benefit・beneficial**（固定、2語のみ）
- contra-: **contrast・contrary・controversial**（固定、変更なし）
- counter-: **counterattack・counterpart・counterbalance**
  （Gemini 選定、条件付きで維持。下記参照）
- endo-: **endoskeleton・endoscope・endorphin**
  （Gemini 選定、条件付きで維持。下記参照）
- eu-: **euphoria・euphemism・eulogy**
  （Gemini 選定、条件付きで維持。下記参照）

固定 video 11語の parts・how はブリーフの分解（ブリーフの注意点）に
沿い、例文は v3 台本
（`~/workspace/goals/youtube/gemini-roadmaps/grade-pre2plus/v3-prefix-5/`
の `bonus-short-scbt-grade-pre2plus-{ab,ad,bene,contra}-script-v2.md`）
から逐語で採用した。ただし abstract・adapt・controversial の3語は
台本の S5/S6 に例文がなく、長編テール用の例文
（"The idea is abstract." / "Students can adapt to a new school." /
"It is a controversial topic."）は台本に「このショートの S5/S6 には
使わない（重複回避）」と明記されているため、アプリ用に新規の自然な
英文を1文ずつ作った（下記「例文について」参照）。

## abstract の要再確認の解消

ブリーフの要再確認（1出典）だった abstract は、Etymonline と Oxford
で ab- + trahere「引く」（abstractus は abstrahere の過去分詞）と
確認できたため、要再確認は解消。parts はブリーフどおり ab- + tract
のまま維持する（表層では abtract にならず abstract の s は
過去分詞 abstractus 由来。下記 KEPT 参照）。
note に確認済みの旨を記録した。

## beneficial の要再確認について

v3 台本の FACTS 表で beneficial は「要再確認（1出典）」
（tryenglish 準2級プラス #568。Oxford 5000 は B2 表記。
P2+ リストに有るため採用）となっている。CEFR-J では B2 を
確認済み。ブリーフ指定の固定 video 語のため維持するが、
級の再確認は将来の動画制作時に行うこと。

## 条件付き video 9語の確認（counter-・endo-・eu-）

Batch 1・2 と同じ扱い：実在し、分解が透明で、基部が基本語なら
アプリには採用し、note に条件付きの旨を残す。級の再確認は将来の
動画制作時に行う。9語すべて辞書で直接確認した。

- counterattack：実在。Cambridge C1、名詞＋動詞「反撃」。
  counter- + attack で透明。維持。
- counterpart：実在。Oxford B2、「同じ立場・機能を持つ相手側の
  人・もの」。counter- + part で透明。維持。
- counterbalance：実在。Cambridge 動詞「同等の反対の効果を持つ」。
  Oxford では formal。counter- + balance で透明。維持。
  （formal / C2 相当の語感のため、条件付きの注記を維持する。）
- endoskeleton：実在。Oxford C2、「動物の体内の骨格」。
  ギリシャ語 endon + skeletos。維持。
- endoscope：実在。Cambridge「専門用語」。Dictionary.com：
  "First recorded in 1860–65; endo- + -scope"。維持。
- endorphin：実在するが**混成語**。Etymonline：
  フランス語 endorphine、endogène「内因性の」+ morphine。
  Merriam-Webster・Wikipedia も "end(ogenous) (m)orphine" の
  縮約と説明。endo- + morphine の単純な分解ではないため、parts を
  endo- + **orphin**（モルヒネ様の）に修正し、how を null にして
  note に混成語である旨を記録したうえで維持。
- euphoria：実在。Etymonline：eu「よく」+ pherein「運ぶ」
  （euphoros「よく運ぶ」経由）。eu- + phoria で透明。維持。
- euphemism：実在。Etymonline：eu-「よい」+ phēmē「話すこと」。
  eu- + phemism で透明。維持。
- eulogy：実在。Etymonline：eu「よく」+ -logia「話すこと」。
  eu- + logy で透明。維持。

## DROPS（除外する語・8件：7語＋重複エントリ1件）

- ablaze（ab- added）：data.json の pack 'a' に既存（「燃え上がって」）。
- aboard（ab- added）：data.json の pack 'a' に既存
  （「乗って（船・飛行機に）」、B1）。
- abbreviate（ab- added）：ab- の語ではない。Etymonline 確認：
  abbreviate < ラテン語 abbreviare < **ad-**「〜へ」+ breviare
  「短くする」（brevis 由来）。"ab-" は ad- の同化形で、ブリーフで
  ad- から除外された advance（ab- + ante 由来）と同じ扱い。
- abide（ab- added）：ラテン語 ab- の語ではない。Etymonline 確認：
  古英語 abidan < **ge-**（完了の接頭辞、a-(1) 参照）+ bidan
  「とどまる」。"ab-" は古英語 a-/ge- 由来。
- contraption（contra- added）：contra- の語ではない。
  Etymonline「語源は不明、おそらく con(trive) + trap」、
  Oxford「おそらく contrive 由来で trap との連想」。
  Batch 2 の city / library / factory と同じ扱い。
- countdown（counter- added）：counter- の語ではない。
  Etymonline「count (v.) + down (adv.)」、
  Wiktionary「From count + down」。
- contradistinction（contra- added）：意味「対比」が video 語
  contrast「対比」と完全重複。note も原文で途切れており復元不能。
  Batch 2 の grateful・fabulous と同じ扱い。
- abstain（断つ）（ab- added）：abstain が別義で2回出現。
  「控える」を残し、「断つ」を落とす（同一見出し語の重複）。

## FIXES（修正する語）

### 意味の修正（クイズの衝突回避）

- beneficent（bene-）：意味を「慈悲深い」→ **「善行をする」** に変更。
  benevolent（「慈悲深い」のまま）と完全重複していた。
  Dictionary.com「doing good or causing good to be done;
  conferring benefits」、Merriam-Webster「doing or producing good;
  especially: performing acts of kindness and charity」に基づき、
  benevolent＝善意を願う（意図）、beneficent＝善行をする（行為）と
  区別できる意味にした。how も「よいことをなす」→「慈悲深い」から
  「よいことをなす」→「善行をする」に変更。例文
  "The beneficent donor funded the school." の和訳も
  「その善行をする寄付者が学校に資金を提供した。」に変更。
  note の「benevolentと意味が近い点に注意」は解消したため削除し、
  「文語的；絵にしにくい」のみにする。

### parts の修正（分解が語を組み立てられる形に）

Gemini の parts は接尾辞部分が欠けており、連結しても見出し語に
ならないものが多かった。Batch 2 と同じく、欠けた接尾辞の part を
追加して組み立てられる形にした。なお Gemini の parts に括弧記法
（`(e)` 等）はなかったため、括弧除去の正規化は不要だった
（Batch 2 と異なる点）。

- abductee（ab-）：ab- + duct → **ab- + duct + ee**（〜される人）。
- aberrant（ab-）：ab- + err → **ab- + err + ant**（〜するもの）。
  Etymonline・Oxford・Merriam-Webster 確認：ab- + errare「さまよう」。
- abnegate（ab-）：ab- + neg → **ab- + neg + ate**（〜する）。
  Etymonline・Merriam-Webster 確認：ab- + negare「否定する」。
- abominable（ab-）：ab- + omin → **ab- + omin + able**（〜に値する）。
  Etymonline・Oxford 確認：ab- + omin-（omen の語幹）。
- adequate（ad-）：ad- + equ → **ad- + equate**（等しくする）。
  Etymonline・Merriam-Webster・Oxford 確認：ad- + aequare
  「等しくする」（adaequatus）。
- adaptable（ad-）：ad- + apt → **ad- + apt + able**（〜できる）。
- beneficiary（bene-）：bene- + fic → **bene- + fic + iary**
  （〜を受ける人）。
- benevolence（bene-）：bene- + vol → **bene- + vol + ence**
  （〜すること）。
- beneficent（bene-）：bene- + fic → **bene- + fic + ent**（〜する）。
  （意味の修正とあわせて実施。）
- contraception（contra-）：contra- + cept → **contra- + cept + ion**
  （〜すること）。
- contraceptive（contra-）：contra- + cept → **contra- + cept + ive**
  （〜するもの）。
- contradiction（contra-）：contra- + dict → **contra- + dict + ion**
  （〜すること）。
- contradictory（contra-）：contra- + dict → **contra- + dict + ory**
  （〜の性質の）。
- contravention（contra-）：contra- + vent → **contra- + vent + ion**
  （〜すること）。
- endogenous（endo-）：endo- + gen → **endo- + gen + ous**
  （〜の性質の）。
- endothermic（endo-）：endo- + therm → **endo- + therm + ic**（〜の）。
- eugenics（eu-）：eu- + gen → **eu- + gen + ics**（〜学）。
- euphonious（eu-）：eu- + phon → **eu- + phon + ious**（〜の性質の）。
- endorphin（endo- video）：endo- + morphine →
  **endo- + orphin**（モルヒネ様の）。混成語のため how を null にし、
  note に「endogenous＋morphine の混成語で、endo-＋morphine の
  単純な分解ではない」と記録（上記「条件付き video 9語」参照）。

### 例文の修正（PDF 抽出アーティファクト）

PDF 抽出で行つなぎの空白が落ちた例文を修復した（意味・語順の変更なし）。

- abduct： "The child wasabducted near the park." →
  "The child was abducted near the park."
- abductee： "The abductee wasfound safely." →
  "The abductee was found safely."
- abolish： "The law was abolished lastyear." →
  "The law was abolished last year."
- abominable： "The weather wasexpand_moreabominable." →
  "The weather was abominable."（Gemini の UI 成分 "expand_more" を除去。）
- adjacent： "Ourroom is adjacent to theirs." →
  "Our room is adjacent to theirs."
- adjoin： "Her garden adjoins thepark." →
  "Her garden adjoins the park."
- admit： "He admittedhis mistake." → "He admitted his mistake."
- benefice： "The priestheld a benefice in the town." →
  "The priest held a benefice in the town."
- beneficent： "The beneficent donorfunded the school." →
  "The beneficent donor funded the school."
  （和訳は意味の修正にあわせて変更済み。）
- contradictory： "Theygave contradictory reports." →
  "They gave contradictory reports."
- contralto： "Shesang the part as a contralto." →
  "She sang the part as a contralto."
- counterpart： "The minister met hiscounterpart." →
  "The minister met his counterpart."
- counteroffer： "They rejected ourcounteroffer." →
  "They rejected our counteroffer."
- endocarp： "A peach pit is thehard endocarp." →
  "A peach pit is the hard endocarp."
- endogenous： "Researchersstudied endogenous hormones." →
  "Researchers studied endogenous hormones."
- eucalyptus： "Koalas eateucalyptus leaves." →
  "Koalas eat eucalyptus leaves."
- eupeptic： "He has a eupepticconstitution." →
  "He has a eupeptic constitution."
- euphony： "The poem is known for itseuphony." →
  "The poem is known for its euphony."
- eutopia： "Writers have long imagined aeutopia." →
  "Writers have long imagined a eutopia."

### note の修正

- abominable（ab-）：「抽象的で絵にしにくい；語根分解は不確か」→
  「抽象的で絵にしにくい」。Etymonline・Oxford で ab- + omin- を
  確認済みのため、不確かの部分を削除。
- eucalyptus（eu-）：「分解は不確か」→「eu-＋kalyptos（覆われた）は
  Etymonline・Oxford で確認済み」。Etymonline・Oxford・
  Merriam-Webster 確認：eu「よく」+ kalyptos「覆われた」
  （つぼみのふた由来）。Gemini の note は過剰に慎重だった。
- benign（bene-）：「抽象的で絵にしにくい」に
  「語源は bene-＋gignere（生む）によるもので、表層では bene-＋gn
  と読めない」を追加。
- aberrant（ab-）：「やや難解；絵にしにくい」に
  「動画の abnormal（異常な）と意味が近い点に注意」を追加。
- endorphin（endo- video）：「条件付き；分解は不確か」→
  「条件付き（準2級プラス語彙枠の厳密確認は要再確認）。
  endogenous＋morphine の混成語で、endo-＋morphine の単純な分解ではない」。
- abstract（ab- video）：note を追加。
  「ab-＋tract（trahere「引く」）は Etymonline・Oxford で確認済み
  （ブリーフの要再確認は解消）。例文は台本になかったため新規作成。」
- benefit（bene- video）：note を追加。
  「bene-＋fit は表層分割（真の形は bene＋facere「する」）。」
  （ブリーフの注意点どおり。）
- contraceptive（contra-）：note の置換文字を修復。
  「医学用語；絵にし���くい」→「医学用語；絵にしにくい」。

## KEPT（条件付きだが維持する語）

- 条件付き video 9語（counterattack・counterpart・counterbalance・
  endoskeleton・endoscope・endorphin・euphoria・euphemism・eulogy）：
  上記「条件付き video 9語の確認」参照。いずれも実在し分解が透明
  （endorphin は混成語として修正済み）。級の再確認は動画制作時。
- abstract（ab- video）：parts は ab- + tract で、表層では abtract
  にならない（s は過去分詞 abstractus 由来）。ブリーフ指定の分解で
  Etymonline・Oxford 確認済みのため維持。Batch 2 の chance・balance
  と同じく語源表示の parts として残す。
- advice（ad- added）：parts は ad- + vis で、表層では advis にならない
  （advice は名詞形）。ブリーフの注意点で「ad- + vis が正しい」と
  明記されているため維持。
- benign（bene- added）：parts は bene- + gn で、表層では benegn
  にならない（bene- + gignere「生む」由来）。語源表示の parts として
  維持し、note にその旨を記録。
- contrary（contra- video）：parts は contra- + ary で、表層では
  contraary にならない（a の重なりが1つにまとまる）。v3 台本の
  FACTS 表で「contra- + ary」に修正されたブリーフ指定の分解のため維持。
- controversial（contra- video）：parts は contra- + vers で、表層では
  contravers にならない（連結の -o- と接尾辞 -ial を省略した表示）。
  ブリーフ指定の分解で、v3 台本の S4 ナレーションも同じ形のため維持。
- contralto（contra- added）：parts は contra- + alto で、表層では
  contraalto にならない（a の重なりが1つにまとまる）。
  contra-「反対に」+ alto「高い声」で意味は透明なため維持。
- endorphin（endo- video）：上記参照。混成語として parts を修正し、
  note を強化したうえで維持。
- abolish（ab- added）：Etymonline はラテン語 abolere について
  "perhaps from ab + the second element of adolere" とし、分解が
  不確か。Gemini の parts ab- + olish「育つ・滅ぼす」はもっともらしいが
  不確かのため、note「語根分解は不確か」を維持したうえで維持。
- contradict / contradiction / contradictory（contra- added）：
  同一語根の動詞・名詞・形容詞で、意味は「矛盾する」「矛盾」
  「矛盾した」と品詞で区別できるため維持。Gemini の note
  「contradict・contradiction と意味が近いためクイズの選択肢には注意」
  を維持する。
- contravene / contravention（contra- added）：動詞「違反する」と
  名詞「違反」で品詞で区別できるため維持。Gemini の note
  「contravene と意味が近いためクイズの選択肢には注意」を維持する。

## 意味が近い語の扱い（クイズの衝突）

Batch 2 は意味が完全重複する語を落とした（grateful・fabulous）。
以下は日本語の意味が区別できるため維持する。

- adjoin（added「接する」）vs adjacent（added「隣接した」）：
  動詞と形容詞で区別できるため維持する。
- adaptable（added「順応性のある」）vs adapt（video「適応する」）：
  形容詞と動詞で区別できるため維持する。Gemini の note
  「adapt と意味が近いためクイズの選択肢には注意」を維持する。
- euphonious（added「語調のよい」）vs euphony（added「美音」）：
  形容詞と名詞で区別できるため維持する。Gemini の note
  「euphony と意味が近いためクイズの選択肢には注意」を維持する。
- aberrant（added「常軌を逸した」）vs abnormal（video「異常な」）：
  日本語の意味が区別できるため維持する。note に
  「動画の abnormal（異常な）と意味が近い点に注意」を追加した。
- contradict 系・contravene 系：上記 KEPT 参照。
- パック間の同一意味（クイズはパック内出題のため対応不要）：
  今回の 7パック間では特筆すべき同一意味の衝突はなかった。

## 例文について

- 活用形・複数形の例文は、Batch 2 と同じく自然な英語の例文として
  維持し、修正しない（例：abbreviated・abducted・abnegated・
  abolished・admitted・admonished・appointed・approved・arrived・
  counterbalanced・countermeasures・endorphins・eukaryotes）。
  data.json 既存の4件も同じ型である
  （misunderstand→misunderstood、mislead→misled、
  withdraw→withdrew、transmute→transmuting）。
- 新規作成した例文 3件（いずれも台本に S5/S6 例文がなく、長編テール用
  例文はショートで使わない旨の台本の注記があるため、アプリ用に作成。
  動画制作時に台本側と突き合わせること）：
  - abstract： "This is an abstract painting." / 「これは抽象画です。」
  - adapt： "Animals adapt to their environment." / 「動物は環境に適応する。」
  - controversial： "This is a controversial plan." / 「これは議論を呼ぶ計画です。」
- その他の固定 video 語の例文は v3 台本から逐語で採用した：
  abnormal "We had abnormal weather this winter."、absorb
  "The sponge absorbs water very quickly."、adopt
  "Our school adopted a new plan."、adjust
  "We need to adjust the schedule for the trip."、benefit
  "Reading every day brings a big benefit to students."、beneficial
  "Morning exercise is beneficial for our health."、contrast
  "In contrast, we won the next game."、contrary
  "On the contrary, I think it is a good idea."
- PDF 抽出の行つなぎによる空白欠落は上記 FIXES で修復済み。

## how: null について

6件のエントリで how が null（key は存在、値は null）：
abductee・abolish・abominable・abscess（ab-）、endorphin（endo- video）、
eucalyptus（eu-）。Batch 2 と同じく、データモデル上は how=None を
null として許容し、ビルド時の対応は不要。

## パック数・語数（最終）

- ab-: video 3 + added 16 = 19
- ad-: video 3 + added 20 = 23
- bene-: video 2 + added 8 = 10
- contra-: video 3 + added 11 = 14
- counter-: video 3 + added 8 = 11
- endo-: video 3 + added 5 = 8
- eu-: video 3 + added 7 = 10
- 合計：**95語**（video 20 + added 75）。既存 1053語と合わせて
  **1148語**。
- ピクトグラム：95語分＋接頭辞サムネイル 7個＝102個
  （最終 95語はいずれも既存ピクトグラムなしのため全て新規）。
- コーパス（最終 95語）：CEFR 33語、NGSL 18語、両方 18語、
  どちらもなし 62語。

## パックのメタ情報

既存の接頭辞パックは `pre2-` + 接頭辞の id 形式
（pre2-uni、pre2-trans、pre2-co）で、準2級プラスはその続き。
7パックの id / label / meaning / statement / picto / kind /
stars / next チェーンはビルド時に決定すること（本ドキュメントでは
定めない）。意味（statement）は各接頭辞の意味：
ab-「離れて」、ad-「〜へ」、bene-「よい」、contra-「反対に」、
counter-「反対に」、endo-「内部の」、eu-「よい」。

## 状態ファイルの訂正（expansion-driver-state.md 3A 完了の記述）

状態ファイルの 3A 完了の記述（2026-12-23 07:31）には誤りがあり、
本検証で以下のとおり訂正する。ビルド担当は訂正後の数値を使うこと。

- 「ab- 21（実質20、abnormal・absorb 重複あり）」→ 誤り。
  abnormal・absorb は PDF テキスト内に出現しない（全文 grep で 0件）。
  ab- の重複は abstain の別義2件（21エントリ／実質20語）。
  固定 video 語の abnormal・absorb はブリーフ指定の video 語で、
  Gemini 出力（added）には含まれていない。
- 「contra- 19（実質18、contradictory 重複あり）」→ 誤り。
  JSON には contra- は 13語しか存在しない（全文 grep で追加の
  見出し語はなし。Gemini の確認表の数え間違い）。
  contradictory は data.json に存在せず、JSON 内にも1回のみで
  重複していない。
- 「counter- 10」→ 誤り。JSON には added 9語（video 3語とあわせて
  12語）。Gemini の確認表は counterfeit を品詞重複で2語と数えた
  ものと思われる（JSON には形容詞「偽造の」として1回のみ）。
- 「計90語（実質87語）」→ 誤り。実際は **91語**（video 9 + added 82）。
  固定 video 11語を加えると検証対象は 102語、最終は **95語**。

## 検証できなかった点

- 辞書で個別に確認したのは以下の 22語＋固定 video 11語
  （固定 video 11語は v3 台本の FACTS 表で確認済み。ただし
  abstract・beneficial は台本上も要再確認（1出典）で、abstract は
  本検証で Etymonline・Oxford により解消済み、beneficial は級の
  再確認を動画制作時に行うこと）：
  counterattack・counterpart・counterbalance・endoskeleton・
  endoscope・endorphin・euphoria・euphemism・eulogy・abstract・
  abolish・contraption・abbreviate・abide・eucalyptus・abnegate・
  countdown・abominable・aberrant・adequate・beneficent／benevolent
  （意味の比較）。残りの語は、表層の分解が語を組み立てられること
  （parts 連結チェック）と標準的なラテン語・ギリシャ語の語形成に
  基づいて採用した。個別の辞書ページを開いての確認はしていない。
- 新規作成した例文 3件（abstract・adapt・controversial）は、
  自然な英文として作成したもので、辞書の用例からの引用ではない。
  動画制作時に台本側と突き合わせること。
- NGSL の順位は `tools/ngsl-rank.csv`（2809語）の収録有無のみで
  確認し、個別の順位は記録していない。
