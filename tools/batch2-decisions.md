# Batch 2 決定事項（準2級接尾辞 12パック・v1.5.0）

検証スクリプト：`tools/verify_suffix_batch2.py`
（`tools/verify_suffix_batch1.py` を複製し、ORDER 12語・
`gemini-output-grade-pre2-suffix-run1/run2-part*.md` に対応。
Batch 1 との違い：video 3語は全12接尾辞とも Gemini 選定のため
RUN1A_VIDEO のような固定リストはなし。video/added の重複チェックは
ビルド前にここで実施済み。Batch 1 の教訓：pre-check で
video-vs-added の重複を見逃さないこと。）

## 検証結果（生データ 276語：video 36 + added 240）

- 構造チェック：**16 FAILURES**（すべて下記の DROPS / FIXES で解消。
  内訳：-ive・-ity の added 内の意味重複 各1、-ify 例文12件＋
  activity・giant の例文3件が見出し語を字面で含まない）
- DECOMP? ノート：**40件** → t→ce 規則の追加で **32件** に減少。
  残り32件はすべて下記の FIXES / DROPS / KEPT（語源例外）で対応済み。
- 既存 data.json（786語）との重複：**4語**
  （university・translate・concentrate・unify → すべて DROP）
- パック間の重複：なし。added 内の重複：なし。
  video/added の重複：なし（ビルド前チェック済み）。
- コーパス（生データ 276語）：CEFR 190語、NGSL 132語、両方 121語、
  どちらもなし 75語。
- ピクトグラム（生データ）：have 4語（＝重複で落とす4語）、need 272語。

## 動画の語（最終）

- -ive: **active・creative・expensive**（変更なし）
- -ity: **electricity・ability・activity**（差し替え。city は不採用）
- -al: **natural・national・musical**（変更なし）
- -ic: **historic・electric・scientific**（変更なし）
- -ate: **create・celebrate・decorate**（変更なし）
- -ify: **identify・satisfy・simplify**（変更なし）
- -ize: **realize・organize・apologize**（変更なし）
- -ance: **chance・importance・difference**（入れ替え。distance は added へ）
- -ant: **student・assistant・patient**（変更なし）
- -ery: **bakery・gallery・pottery**（差し替え。library・factory は不採用）
- -hood: **childhood・neighborhood・brotherhood**（変更なし）
- -ship: **friendship・relationship・membership**（変更なし）

## -ity 差し替えの理由（city → electricity）

city は -ity の派生語ではない。parts も `cit(y)` + `-y`
（gloss「不明」）で分解になっていない。Gemini 自身も
「条件付き（接尾辞 -ity の実例としては語源分解が不確か）」と注記。
-ity＝「〜であること」を教える動画の例として不適切なため不採用
（アプリからも除外。Batch 1 の English・Spanish と同じ扱い）。
代わりに added から **electricity**（B1）を video に昇格。
electric + -ity で透明に分解でき、electric は -ic パックの video 語
（A2）でもあり、接尾辞のつながりが学べる。
他の候補：security（B1、secure は B1）、community（B2）、
hospitality（B2）、beauty（A2 だが基部 beau- が英語の基本語でない）。
electricity が最も透明なため採用。級の再確認は将来の動画制作時に行う。

## -ery 差し替えの理由（library / factory → gallery / pottery）

library は厳密には -ary、factory は厳密には -ory。
Gemini 自身も両方を条件付きと注記。-ery＝「〜する場所・こと」を
教える動画の例として不適切なため不採用（アプリからも除外。
Batch 1 の English・Spanish と同じ扱い）。
代わりに added から **gallery**（A2）・**pottery**（B1）を video に昇格。
gallery は「場所」、pottery は「もの・こと」で、-ery の2つの意味を
1つずつ示せる。他の候補：jewelry（CEFR 未収録）、grocery
（CEFR 未収録）、nursery（B2）、scenery（A2 だが -ery の「場所」
より「光景の集まり」で教えにくい）。gallery（A2）・pottery（B1）
が級・透明性ともに最もよいため採用。
bakery はそのまま video（B1、bake は A1/A2 の基本語）。

## -ance video 入れ替えの理由（distance → importance）

video は chance / distance / difference だったが、importance を
2番目の video 語とする。importance（A2、基部 important は A1）は
distance（B1、基部 distant は B1）より級が低く、基部が基本語で
「important → importance（t→ce）」の型が最も透明に学べる。
video 3語は chance（A2）・importance（A2）・difference（A1）と
なり、すべて A1/A2。distance は added に移す（added は 20語のまま、
合計 23語で変わらない）。
注：run2 brief の本文に importance の指定は見当たらない
（brief は「video 3語は辞書で確認できる準2級レベルの語」とだけ
定めている）。この入れ替えは上記の級・透明性による判断である。
chance は video に残す（A2。分解は語源的なもので下記 KEPT を参照）。

## B1/B2・CEFR 未収録の video 語の維持の理由

Batch 1 と同じ扱い：B1/B2 の video 語は、基部が A1/A2 の基本語で
「基部＋接尾辞→語」の型が透明なものは採用し、級の再確認は将来の
動画制作時に行う。

- active（B1）：基部 act（A2）＋ -ive。transparent。
- historic（B1）：基部 history（A1）＋ -ic（y→i）。
- decorate（B2）：CEFR は B2 だが、英検準2級の単語リストに収録
  （「飾る」、準2級よく出る単語一覧・準2級単語帳に確認）。
  辞書で準2級レベルを確認済みのため維持。
- identify（B2）：CEFR は B2 だが、英検準2級の単語リストに収録
  （「特定する／識別する」、準2級よく出る単語一覧に確認）。
  辞書で準2級レベルを確認済みのため維持。基部 identity は B1。
- simplify（B1）：基部 simple（A2）＋ -ify。transparent。
- bakery（B1）：基部 bake（A1/A2）＋ -ery。transparent。
- brotherhood（B1）：基部 brother（A1）＋ -hood。transparent。
  Oxford でも brother + -hood の派生を確認（「兄弟であること／
  兄弟愛」）。Gemini の条件付きは「準2級語彙としての収録確認が
  やや不確か」によるもので、CEFR-J B1 を確認済み。
- relationship（B1）・membership（B1）：基部は relation（B1）・
  member（A2）で、-ship の型は透明。B1 自体が準2級レベル。
- realize・organize・apologize（CEFR-J 未収録）：NGSL 順位は
  554位・824位・2301位で頻度は十分。いずれも準2級の基本語彙で、
  CEFR-J v1.5 の収録漏れと判断し維持。級の再確認は動画制作時。
- neighborhood（CEFR-J 未収録）：NGSL 1694位。neighbor + -hood
  で透明。維持。

## DROPS（除外する語・9語）

- city（-ity video）：-ity の派生語ではない（上記）。
- library（-ery video）：厳密には -ary（上記）。
- factory（-ery video）：厳密には -ory（上記）。
- university（-ity added）：data.json の pre2-uni に既存。
- translate（-ate added）：data.json の pre2-trans に既存。
  parts（trans-lat + -ate）も誤りだが、重複のため除外が先。
- concentrate（-ate added）：data.json の pre2-co に既存。
- unify（-ify added）：data.json の pre2-uni に既存。
- pollute（-ate added）：語尾が -ate ではなく -ute。
  parts も `pollut` + `-e` で -ate を示さない。-ate の例にならない。
- surmise（-ize added）：parts が `sur-` + `-mise` で -ize/-ise を
  含まない。Gemini の注記も「接尾辞 -ise とは別系統の語源で不確か」。
  -ize の例にならない。

## FIXES（修正する語）

### 見出し語の修正

- magnet → **magnetic**（-ic）：見出し語は magnet だが、例文・
  note が magnetic を使っている（Gemini の note 自体が
  「見出し語のつづりは magnetic」と明記）。Oxford 確認：
  magnetic＝「磁石の性質を持つ／磁気の」、語源 magnet + -ic。
  parts（magnet + -ic）・意味「磁気の」・例文はそのまま。
  note は修正後に不要になるため空にする。
- giant → **gigantic**（-ic）：giant は -ic で終わらない。
  例文も "It was a gigantic wave." と gigantic を使っている。
  Oxford 確認：gigantic＝「非常に大きい」、語源
  Latin gigas, gigant- + -ic。parts（gigant + -ic）・意味
  「巨大な」・例文はそのまま。note は修正後に不要になるため空にする。
  注：-ive の massive も「巨大な」だが別パックのため衝突しない
  （クイズはパック内から出題。Batch 1 と同じ within-pack 判定）。
- finalized → **finalize**（-ize）：過去分詞形。Cambridge 確認：
  finalized は finalize の過去形・過去分詞形。finalize＝
  「最終的に決める」、語源 final + -ize（Vocabulary.com も同旨）。
  parts（final + -ize）はそのまま。意味は「確定した」→
  **「確定する」**。例文 "The plan is not finalized yet." は
  活用形の例文として維持（下記「例文について」参照）。
  note は「過去分詞形で追加。」を削り「抽象的で絵にしにくい」のみにする。

### 意味の修正（クイズの衝突回避）

- offensive（-ive）：意味を「攻撃的な」→ **「不快な」** に変更。
  aggressive（「攻撃的な」のまま）と完全重複していた。
  例文 "That remark was offensive." の和訳も「その発言は不快だった」
  であり、意味と一致する。how は None のまま。
- security（-ity）：意味を「安全」→ **「安全（警備・保障）」** に変更。
  safety（「安全」のまま）と完全重複していた。
  例文 "Airport security is strict."（空港の保安検査は厳しい）にも合う。
  how も「安全であること」→「安全」から
  「安全であること」→「安全（警備・保障）」に変更。
- native（-ive）：意味を「出生地の」→ **「生まれつきの」** に変更。
  例文 "English is her native language."（彼女の母語だ）と
  「出生地の」は合わない。how も「生まれた場所の」→「出生地の」から
  「生まれたときからの」→「生まれつきの」に変更。

### parts の修正（分解が語を組み立てられる形に）

Gemini の parts は `(e)`・`(ion)` のような括弧記法
（括弧内は接合時に落ちる文字）を使っているものが多い。
ビルド時は全 parts の `t` から括弧部分を除去して正規化すること
（例：`decorat(e)` → `decorat`）。Batch 1 の data.json に括弧は
存在しない。以下は括弧除去だけでは組み立てられないものの修正。

- sensitive（-ive）：parts を `sens(e)` + `-ive` →
  **sense（感覚）+ `-itive`（〜する性質の）** に修正。
  sense + -itive（e-drop）で sensitive が組み立てられる。
  how「感じやすい性質の」→「敏感な」はそのまま。
- electricity（-ity、video 昇格）：parts を `electr(ic)` + `-ity` →
  **electric（電気の）+ `-ity`（〜であること）** に修正。
  how「電気の性質」→「電気」はそのまま。
- hospitality（-ity）：parts を `hospit(al)` + `-ity` →
  **hospital（もてなしの場）+ `-ity`（〜の性質）** に修正。
  hospital + -ity で hospitality が組み立てられる。
  注：ここでの hospital は古い意味の「客をもてなす場所」
  （hospitality の語源）であり、現代の「病院」ではない。
  how「客をもてなす性質」→「もてなし」はそのまま。
- curiosity（-ity）：parts を `curious` + `-ity` →
  **curios-（好奇心が強い）+ `-ity`（〜であること）** に修正。
  curious → curios-（u 脱落）+ -ity で curiosity が組み立てられる。
- possibility（-ity）：parts を `possibl(e)` + `-ity` →
  **possibil-（可能な）+ `-ity`（〜であること）** に修正。
  possibil- + -ity で possibility が組み立てられる。
- memorize（-ize）：parts を `memory` + `-ize` →
  **memor-（記憶）+ `-ize`（〜にする）** に修正（y 脱落）。
- summarize（-ize）：parts を `summary` + `-ize` →
  **summar-（要約）+ `-ize`（〜にする）** に修正（y 脱落）。
- maximize（-ize）：parts を `maximum` + `-ize` →
  **maxim-（最大）+ `-ize`（〜にする）** に修正（um 脱落）。
- minimize（-ize）：parts を `minimum` + `-ize` →
  **minim-（最小）+ `-ize`（〜にする）** に修正（um 脱落）。
- sympathize（-ize）：parts を `sympathy` + `-ize` →
  **sympath-（同情）+ `-ize`（〜にする）** に修正（y 脱落）。
- emphasize（-ize）：parts を `emphasis` + `-ize` →
  **emphas-（強調）+ `-ize`（〜にする）** に修正（is 脱落）。
- apologize（-ize video）：parts を `apology` + `-ize` →
  **apolog-（謝罪）+ `-ize`（〜にする）** に修正（y 脱落）。
- entrance（-ance）：parts を `enter` + `-ance` →
  **entr-（入る）+ `-ance`（〜すること）** に修正。
  entr- + -ance で entrance が組み立てられる。
- audience（-ance）：parts を `audire` + `-ence` →
  **audi-（聞く）+ `-ence`（〜すること）** に修正。
  audi- + -ence で audience が組み立てられる。
- science（-ance）：parts を `scire` + `-ence` →
  **sci-（知る）+ `-ence`（〜であること）** に修正。
  sci- + -ence で science が組み立てられる。
  -ence の gloss は「〜すること」→「〜であること」に変更
  （science は「知ること」ではなく「知識・科学」であるため。
  パックの意味「〜であること」とも一致）。
- immigrant（-ant）：parts を `immigrate` + `-ant` →
  **immigr-（移住する）+ `-ant`（〜する人）** に修正（ate→ant）。
- participant（-ant）：parts を `participate` + `-ant` →
  **particip-（参加する）+ `-ant`（〜する人）** に修正（ate→ant）。
- applicant（-ant）：parts を `apply` + `-ant` →
  **applic-（応募する）+ `-ant`（〜する人）** に修正（y→i）。
- merchant（-ant）：parts を `merc-` + `-ant` →
  **merch-（商う）+ `-ant`（〜する人）** に修正。
- opponent（-ant）：parts を `oppose` + `-ent` →
  **oppon-（反対する・対抗する）+ `-ent`（〜する人）** に修正。
- student（-ant video）：parts を `study` + `-ent` →
  **stud-（学ぶ）+ `-ent`（〜する人）** に修正（y 脱落）。
- gallery（-ery、video 昇格）：parts を `galer-` + `-ery` →
  **gall-（廊下・屋根付き空間）+ `-ery`（〜の場所）** に修正。
  gall- + -ery で gallery が組み立てられる。
  note は「語源はフランス語 galerie（廊下・屋根付き空間）。」に変更。
- pottery（-ery、video 昇格）：parts を `pot` + `-ery` →
  **pott-（つぼ・鉢）+ `-ery`（〜を作る場所・もの）** に修正
  （t の重ね。potter の語幹 pott-）。
- pantry（-ery）：parts を `pan-` + `-ry` →
  **pan（パン）+ `-try`（〜の場所）** に修正。
  pan + try で pantry が組み立てられる（-try は -ery の異形）。
  note の「語源分解がやや不確か」は修正後に不要になるため空にする。
- entry（-ery）：parts を `enter` + `-ry` →
  **ent-（入る）+ `-ry`（〜すること・場所）** に修正。
  ent- + -ry で entry が組み立てられる。

### 分解チェックの t→ce 規則（スクリプトへの追加）

-ance/-ence では基部末尾の t が ce になるのが規則的変化
（important → importance、distant → distance、
different → difference、silent → silence、patient → patience、
confident → confidence、independent → independence、
evident → evidence）。verify スクリプトの decomp_ok に
t→ce 規則を追加済み（基部が t を落とし、接尾辞が ce として現れる）。
この8語は parts の修正なしで採用。

## KEPT（条件付きだが維持する語）

- brotherhood（-hood video）：上記「B1/B2 の video 語の維持」参照。
  CEFR-J B1、基部 brother は A1。
- chance（-ance video）：parts は `cadere`（落ちる）+ `-ance` で、
  表面的には chance を組み立てられない（ラテン語 cadentia 由来の
  歴史的分解）。A2 の基本語で -ance パックの代表語のため維持。
  parts は語源表示として残し、note の条件付きを維持する。
- balance（-ance added）：parts は `bilanx`（はかり）+ `-ance` で、
  表面的には balance を組み立てられない（ラテン語 bilanx 由来）。
  同パックの chance・audience・science と同じく語源表示の
  parts として維持。note の「語源分解がやや不確か」を維持する。
- worship（-ship added）：parts は `worth` + `-ship` で、
  worthship にはならない（古英語 weorþscipe の th→sh の音変化）。
  歴史的変化として注記したうえで維持。note の
  「語源分解が歴史的でやや不確か」を維持する。
- client（-ant added）：`cli-`（傾く・従う）+ `-ent` で client が
  組み立てられる。Oxford 確認：語源はラテン語 cliens, client-
  （cluens「気を配る者」）。-ent はラテン語の現在分詞語尾で、
  同パックの agent（ag- + -ent）・patient（pati- + -ent、video）と
  同じ型。B2 の有用語（依頼人・顧客）のため維持。
  note の「語源分解がやや不確か」を維持する。
- agent（-ant added）：`ag-`（行う）+ `-ent` で agent が
  組み立てられる。-ent＝「〜する人」の代表例で A2 のため維持。
- advertise（-ize added）：parts は `advert-` + `-ise`。
  -ise は -ize のイギリス式つづりで、表面上は -ize 語として扱える。
  B1 の有用語（宣伝する）のため維持。note の
  「語源分解がやや不確か」を維持する。
- recognize（-ize added）：parts は `recogn-` + `-ize` で
  recognize が組み立てられる。表面上 -ize を含むため維持。
  note の「基部と接尾辞の切り分けがやや不確か」を維持する。
- livelihood（-hood added）：parts は `lively` + `-hood` で、
  y→i 規則により livelihood が組み立てられる（liveli- + -hood）。
  語源は古英語 līflād だが、学習用の分解として維持。
  note の「語源分解がやや不確か」を維持する。
- patient（-ant video）：parts は `pati`（耐える）+ `-ent`。
  ラテン語の語幹を用いる型で、アプリ既存の transport
  （trans- + port）などと同じ扱い。A2 のため維持。
- create（-ate video）・satisfy（-ify video）：parts は
  `cre`（生み出す）+ `-ate`、`satis`（十分に）+ `-fy`。
  ラテン語の語幹を用いる型で、アプリ既存の Latin 語幹
  （port・spect・mit・ject・rupt）と consistent。維持。
- musical（-al video）：music + -al で組み立てられる。分解に問題なし。
- historic（-ic video）：history → histor- + -ic（y→i）で
  組み立てられる。分解に問題なし。

## 意味が近い語の扱い（クイズの衝突）

Batch 1 は意味が完全重複する語を落とした（grateful・fabulous）。
以下は日本語の意味が区別できるため維持する。

- historic（video「歴史的な」）vs historical（added「歴史上の」）：
  historic＝歴史上重要な、historical＝歴史に関する、で意味が違う。
  Gemini の note「historic と意味が近いためクイズの選択肢には注意」
  を維持する。
- resident（added「住民」）vs inhabitant（added「居住者」）：
  日本語の意味が区別できるため維持する。
- terrify（added「恐怖させる」）vs horrify（added「ぞっとさせる」）：
  日本語の意味が区別できるため維持する。Gemini の note
  「terrify と意味が近いためクイズの選択肢には注意」を維持する。
- パック間の同一意味（クイズはパック内出題のため対応不要）：
  massive（-ive「巨大な」）vs gigantic（-ic「巨大な」）、
  likelihood（-hood「可能性」）vs possibility（-ity「可能性」）。

## 例文について

-ify の12件（purify・solidify・magnify・amplify・terrify・
horrify・modify・certify・glorify・electrify・unify・satisfy）と
activity（video、"Outdoor activities are fun."）は、例文が活用形
（purifies・solidified・magnifies・terrified など）または複数形を
使っているため、字面チェックでは見出し語を含まない。
data.json 既存の4件も同じ型の例文である
（misunderstand→misunderstood、mislead→misled、
withdraw→withdrew、transmute→transmuting）。
自然な英語の例文として維持し、修正しない。
unify は重複のため除外されるので対象外。satisfy（video）の例文
"The meal satisfied my hunger." も同様に維持する。
giant の例文は gigantic への置き換えで解消される。

## how: null について

35件のエントリで how が null（key は存在、値は null）。
内訳は video 6件（expensive・city・chance・patient・library・
factory）と added 29件。Batch 1 と同じく、データモデル上は
how=None を null として許容し、ビルド時の対応は不要。
city・library・factory は DROP されるため、最終的には video 3件
（expensive・chance・patient）の how が null のまま残る。

## パック数・語数（最終）

- -ive: video 3 + added 20 = 23
- -ity: video 3 + added 18 = 21（university 除外、electricity 昇格）
- -al: video 3 + added 20 = 23
- -ic: video 3 + added 20 = 23（magnet→magnetic、giant→gigantic）
- -ate: video 3 + added 17 = 20（translate・concentrate・pollute 除外）
- -ify: video 3 + added 19 = 22（unify 除外）
- -ize: video 3 + added 19 = 22（surmise 除外、finalized→finalize）
- -ance: video 3 + added 20 = 23（importance を video へ、distance を added へ）
- -ant: video 3 + added 20 = 23
- -ery: video 3 + added 18 = 21（library・factory 除外、
  gallery・pottery 昇格）
- -hood: video 3 + added 20 = 23
- -ship: video 3 + added 20 = 23
- 合計：**267語**（video 36 + added 231）。既存 786語と合わせて
  **1053語**。
- ピクトグラム：267語分＋接尾辞サムネイル 12個＝279個
  （最終 267語はいずれも既存ピクトグラムなしのため全て新規）。
- コーパス（最終 267語）：CEFR 181語、NGSL 125語、両方 114語、
  どちらもなし 75語。

## パックのメタ情報

- id: suf-ive, suf-ity, suf-al, suf-ic, suf-ate, suf-ify, suf-ize,
  suf-ance, suf-ant, suf-ery, suf-hood, suf-ship
- label: -ive, -ity, -al, -ic, -ate, -ify, -ize, -ance, -ant, -ery,
  -hood, -ship
- meaning: 〜する性質の / 〜であること / 〜の / 〜の / 〜にする /
  〜にする / 〜にする / 〜であること / 〜する人・もの /
  〜する場所・こと / 〜であること / 〜であること
- statement: 「-ive は「〜する性質の」という意味です。」等
  （上記 meaning と同じ形）
- picto: prefix-suf-ive 等（接頭辞パックと同じ prefix- 接頭辞の命名）
- kind: 'suffix'
- stars: 2（準2級）
- next チェーン：suf-ive → suf-ity → suf-al → suf-ic → suf-ate →
  suf-ify → suf-ize → suf-ance → suf-ant → suf-ery → suf-hood →
  suf-ship → null（既存の suf-ous の next（現在 null）の後に追加。
  3級接頭辞チェーンの末尾 up の next は変更しない）
