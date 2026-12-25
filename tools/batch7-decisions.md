# Batch 7 決定事項（1級接頭辞 15パック・v1.17.0）

検証はランごとに3本のサブエージェントが実施し、成果物は
`tools/batch7-run1-clean.json`（7A）・`tools/batch7-run2-clean.json`（7B）・
`tools/batch7-run3-clean.json`（7C）。
各ランの詳細（DROPS / FIXES / KEPT の全件）は
`tools/batch7-run1-decisions.md`・`tools/batch7-run2-decisions.md`・
`tools/batch7-run3-decisions.md` を参照。本書はビルド時の統合記録。
抽出元は `gemini-grade1-prefix-run1/2/3-pymupdf.txt`。
ブリーフは `gemini-brief-grade1-prefix-run1/2/3.md`。
data.json の既存 137パック（2,616語）は変更しない
（pre1-bio.next は null のまま。新チェーンは独立）。

## 検証結果（生データ 343語：video 45 + added 298）

- 7A：生 115語（video 15 + added 100）→ 最終 105語。
  抽出はエントリ単位・2コピー照合。8件の片コピー途切れをもう一方の
  コピーから復旧。rebeldom は txt の交錯した末尾から復旧した新規発見
  （Dictionary.com で実在確認、ただし data.json の pre2plus-dom と
  重複のため DROP）。
- 7B：生 113エントリ（video 15 + added 98、hydrology が video/added
  に重複）→ ユニーク 112語 → 最終 100語。geocentric・idealism・
  ideologue は video のみに存在し、added 側の見かけ上のコピーは
  パーサーの誤帰属（誤って数えた3エントリを除去、ドロップには数えない）。
- 7C：生 115エントリ（video 15 + added 100、sociopath が video/added
  に重複）→ ユニーク 114語 → 最終 104語。
- 既存 data.json（2,616語）との重複：7A 6語（asteroid・backward・
  democracy・epidemic・pandemic・rebeldom）、7B 6語（ecology・
  hydrology・idealism・electronics・geology・dehydrate）、7C 2語
  （pathology・sociology）→ すべて DROP。
- パック間の重複：なし（15接頭辞はすべて新規）。
- ラン内の video/added 重複：7A 0語、7B 1語（hydrology）、7C 1語
  （sociopath）→ すべて video を残し統合。
- ピクトグラム（最終 309語）：いずれも既存ピクトグラムなしのため
  全て新規（309語分＋接頭辞サムネイル 15個＝324個）。
  大文字の見出し語はなし（Mesolithic 等の前例は該当なし）。
  ハイフン付き見出し語 4語（eco-friendly・eco-labelling・
  eco-warrior・eco-anxiety）：picto ファイル名はハイフンのまま
  （vice-president.png が前例）。

## 動画の語（最終・昇格後）

- astro: **astrophysics・astrobiology・astronomy**（下記コーディネーター決定）
- back: **backlash・backfire・backtrack**
- belli: **belligerent・bellicose・belligerence**
- crypto: **cryptography・cryptic・cryptocurrency**
- demo: **demography・demagogue・democratization**
- eco: **ecosystem・ecotourism・eco-friendly**（下記コーディネーター決定）
- electro: **electromagnetic・electrocute・electrolysis**
- geo: **geopolitics・geothermal・geocentric**
- hydro: **hydroelectric・hydraulic・hydrogen**（下記コーディネーター決定）
- ideo: **ideology・ideal・ideologue**（下記コーディネーター決定）
- ortho: **orthodox・orthography・orthodontics**
- paleo: **paleontology・paleolithic・paleozoic**
- patho: **pathogen・pathological・pathologist**（下記コーディネーター決定）
- pyro: **pyrotechnic・pyromaniac・pyrolysis**
- socio: **sociopath・socioeconomic・sociologist**（下記コーディネーター決定）

## コーディネーター決定：video 2語パックへの昇格（6件）

data.json 重複で video 語が落ち、video が2語になった6パックについて、
Batch 6 の前例（historian・geology の added→video 昇格）と同じ型で
added から1語ずつ昇格し、全パック video 3語に揃える。昇格語の note に
昇格の旨を記録する。

- astro: **astronomy** を added から昇格（asteroid が pre1-oid と重複で
  DROP されたため）。CEFR-J B2。astrophysics・astrobiology と同じ学問分野
  パターン。astronaut も候補だったが、分野語の並びを優先した。
- eco: **eco-friendly** を added から昇格（ecology が grade2-ology と
  重複で DROP されたため）。日常語で絵にしやすく、eco-「生態」の意味が
  透明。CEFR-J 未収録のため条件付き注記つき。
- hydro: **hydrogen** を added から昇格（hydrology が grade2-ology と
  重複で DROP されたため）。hydro-＋-gen で分解透明、基本語。
  CEFR-J 未収録のため条件付き注記つき。
- ideo: **ideal** を added から昇格（idealism が grade2-ism と重複で
  DROP されたため）。ideo- の中核語。CEFR-J A1・NGSL rank 1223 の基本語
  だが、1級レベルとしては条件付き（Batch 6 の cassette A2 前例と同じ扱い）。
  idealist も候補だったが、家族の中心語である ideal を優先した。
- patho: **pathologist** を added から昇格（pathology が grade2-ology
  と重複で DROP されたため）。patho-＋logist で分解透明。
  CEFR-J 未収録のため条件付き注記つき。
- socio: **sociologist** を added から昇格（sociology が grade2-ology
  と重複で DROP されたため）。socio-＋logist で分解透明。
  CEFR-J 未収録のため条件付き注記つき。

## 条件付き video 語の扱い

Batch 1〜6 と同じ扱い：実在し、分解が透明で、基部が基本語なら
アプリには採用し、note に条件付きの旨を残す。級の再確認は将来の
動画制作時に行う。

- 条件付き video 語は 45語中 30語：7A は 0語（7A の video 語はブリーフ候補
  として辞書確認済みのもの。asteroid のみ条件付きだったが DROP 済み）、
  7B は 12語すべて、7C は 13語すべて。7B・7C は Gemini が辞書での
  1級レベル照合を行っていないため、video 語は原則すべて条件付き。
  昇格した6語のうち条件付きは5語（下記参照）。
- 7A の video 語は条件付きなし（ブリーフ候補として辞書確認済み。
  CEFR-J に video 15語すべて未収録だが、7A セッションでは Gemini が
  辞書確認を行っており、7A 完了記録でも asteroid のみ条件付きと
  されていた。未収録＝条件付きとはしない）。
- 昇格した6語（astronomy・eco-friendly・hydrogen・ideal・
  pathologist・sociologist）のうち astronomy は CEFR-J B2 のため
  条件付きなし、ideal は CEFR-J A1 のため条件付き、その他4語は
  CEFR-J 未収録のため条件付き。昇格の旨と条件付きの旨を両方 note に
  記録する。

## DROPS（除外する語・34語）

### 7A（10語）

- asteroid（astro video）：data.json の pre1-oid に既存。
- backward（back added）：data.json の grade2-ward に既存。
- democracy（demo added）：data.json の pre2plus-acy に既存。
- epidemic（demo added）：data.json の grade2-epi に既存。
- pandemic（demo added）：data.json の pre1-pan に既存。
- rebeldom（belli added）：data.json の pre2plus-dom に既存。
- prebellicose（belli added）：辞書に見出し語なし（Gemini の捏造）。
- bellona（belli added）：ローマの戦争の女神の固有名詞のみ。
- demos（demo added）：demo-＋-s の形成ではない（demo の複数形との
  同形異義語）。
- demographics（demo added）：複数形（単数形 demographic はパック内に
  あり）。名詞用法の区別はあるが、Batch 6 の idealists・duchesses
  前例と同じく DROP。

### 7B（13語）

- ecology（eco video）：data.json の grade2-ology に既存。
- hydrology（hydro video＋added）：data.json の grade2-ology に既存
  （video/added 両方から DROP）。
- idealism（ideo video）：data.json の grade2-ism に既存。
- ecopark（eco added）：辞書に見出し語なし（固有名詞のみ）。
- electronics（electro added）：data.json の pre1-ics に既存。
- geology（geo added）：ブリーフで追加語にも入れないと指定＋
  data.json の grade2-ology に既存。
- geoduck（geo added）：Lushootseed の gʷidəq 由来で geo- ではない。
- dehydrate（hydro added）：data.json の pre2-de に既存。
- idea（ideo added）：語根そのもので派生語ではない。
- ideology-free（ideo added）：辞書に見出し語なし（学術的な臨時用法のみ）。
- ideolect（ideo added）：idio- 由来で ideo- ではない。
- ideate-like（ideo added）：辞書に見出し語なし（語ではない）。

### 7C（11語）

- pathology（patho video）：data.json の grade2-ology に既存。
- sociology（socio video）：data.json の grade2-ology に既存。
- sociopath（socio added 側）：video との重複のため added 側を DROP。
- orthoclas（ortho added）：辞書に見出し語なし（正しくは orthoclase）。
- pale diet（paleo added）：句（paleo diet の誤記）。候補 palaeodiet は
  採用せず（コーディネーター判断：検証で未確認のため）。
- paleozoic era（paleo added）：固有名詞の句（video の paleozoic が
  すでにカバー）。
- pathogenicities（patho added）：複数形（単数形 pathogenicity は
  パック内になし。候補 pathogenicity は採用せず、検証で未確認のため）。
- pyre（pyro added）：ギリシャ語 pyr 直接由来で pyro- の語ではない。
  例文は pyrotechnics からの流用。
- patholysis（patho added）：現代辞書に見出し語なし（Thudichum 1884・
  Kevorkian の造語の意味は Gemini の gloss と一致しない）。
- pyromorphic（pyro added）：辞書に見出し語なし（正しくは pyromorphous）。
- pathometry（patho added）：廃語（Sir Ronald Ross の用語）。
  Gemini の gloss・例文は捏造。

## FIXES（修正する語 — すべて clean JSON に適用済み。ビルド時の追加修正のみ記載）

詳細は各ランの decisions 文書を参照。要点のみ：

- 7A：parts の組み立て修正 25語（astroid→astr-＋-oid、
  antebellum/postbellum→＋bellum、rebel→re-＋bel-、
  unrebellious→un-＋rebellious、cryptanalysis/cryptonym→crypt-＋-onym
  の o 脱落）。意味修正 5語（astrosphere→恒星風圏、
  cryptochannel→暗号通信システム、cryptomnesia→潜在記憶の再出現、
  cobelligerent→共同交戦国、backbench→後列議席（平議員））。
  back- video 3語は部品の和ではない慣用的意味のため how=null。
- 7B：ハイフン付き見出し語の表記統一 4語（eco-friendly・
  eco-anxiety・eco-labelling・eco-warrior）。electroshock の意味を
  辞書の ECT の意味に書き換え。parts 修正（electron/electrode→
  electr-、hydrant/hydrate/hydraulic→hydr-、geode→ge-、
  ecotopia→-topia、ideal* 家族の -al- 中置補完）。
  ideal* 家族 7語（ideal・idealist・idealize・idealistic・
  idealization・ideate・ideation）は結合母音 o 脱落のため parts が
  そのままでは組み立てられないが、言語学的に正しいため表示分解の
  まま残す（Batch 6 の owlet・cutlet 等と同じ扱い。既存データにも
  同型の語が 141語ある）。
- 7C：parts 補完 6語（orthodoxy＋y、orthopedic＋ic、orthographic＋ic、
  orthogonal＋al、orthognathous＋ous、orthopteran＋an）。pathological
  の parts を patho-＋log＋ical に組み直し。pathomimicry の意味・例文を
  APA Dictionary に合わせて書き換え（症状の模倣・仮病、昆虫の擬態
  ではない）。pyrochemical の例文和訳の高音→高温。
  例文和訳の空白アーティファクトを全件除去。
- **ビルド時の追加修正（clean JSON には未反映、build_v21.py で適用）：**
  paleontology・paleontologist・paleoceanography の第1部品を
  "paleo-" → "pale-" に修正（母音の前では pale- が結合形。
  paleo-＋onto では paleoontology になってしまうため。
  Etymonline・Merriam-Webster 確認済み。gloss「古い」はそのまま）。
- **検証ゲートで発覚した追加修正（2026-12-26、verify_data.py）：**
  psychopath の例文に "psychopath" が含まれていなかったため、
  例文を "A psychopath often lacks empathy for others."
  （「サイコパスは他者への共感に欠けることが多い。」）に書き換え。
  clean JSON・data.json の両方に適用済み。

## KEPT（条件付きだが維持する語）

詳細は各ランの decisions 文書を参照。要点のみ：

- 条件付き video 語（上記「条件付き video 語の扱い」参照）。
- 分解が不確かだが辞書確認済みで維持した語：7A の back- video 3語
  （慣用的意味だが back- の語として定着。how=null で記録）、
  antebellum・postbellum（bellum の語として確認済み）、
  cryptorchidism・demotic・epidemic（後者は DROP 済み）ほか。
  7B の eco- ecocide・ecotone・ecophobia・ecotype・ecocentrism・
  ecofeminism・ecolabel・ecotour・ecovillage・ecowarrior・ecofriendly
  （いずれも辞書確認済み。ecofriendly は eco-friendly に表記統一）。
  7C の orthotropism（植物学用語として確認済み）、-path 語群
  （allopath・homeopath・osteopath・neuropath・psychopath は -path
  複合語として patho- 系に収録する旨を note に記録）。
- 専門語・古語だが辞書確認済み：7B の electro-・geo-・hydro- の専門語群、
  7C の ortho-・paleo-・patho-・pyro- の専門語群（辞書確認済みのもののみ維持）。

## 意味が近い語の扱い（クイズの衝突）

Batch 3〜6 と同じく、意味が完全重複する語は落とし、日本語の意味が区別
できる語は維持する。パック間の同一意味はクイズがパック内出題のため
対応不要。belligerent・bellicose（ともに「好戦的な」）はブリーフ指定
により例文で使い分ける。ideograph・ideogram は意味が近いため note に
クイズ選択肢での注意を記録。

## 例文について

- 活用形・複数形の例文は、Batch 3〜6 と同じく自然な英語の例文として
  維持し、修正しない。
- 新規作成・大幅修正した例文：7A・7B・7C は各ランの decisions 文書参照。
  いずれも辞書の用例からの引用ではなく原文の作成・修復である。
  動画制作時に台本側と突き合わせること。

## パック数・語数（最終）

- astro: video 3 + added 19 = 22（astronomy を added から昇格）
- back: video 3 + added 19 = 22
- belli: video 3 + added 17 = 20
- crypto: video 3 + added 20 = 23
- demo: video 3 + added 15 = 18
- eco: video 3 + added 18 = 21（eco-friendly を added から昇格）
- electro: video 3 + added 19 = 22
- geo: video 3 + added 18 = 21
- hydro: video 3 + added 17 = 20（hydrogen を added から昇格）
- ideo: video 3 + added 13 = 16（ideal を added から昇格）
- ortho: video 3 + added 19 = 22
- paleo: video 3 + added 18 = 21
- patho: video 3 + added 15 = 18（pathologist を added から昇格）
- pyro: video 3 + added 18 = 21
- socio: video 3 + added 19 = 22（sociologist を added から昇格）
- 合計：**309語**（video 45 + added 264）。既存 2,616語と合わせて
  **2,925語**。video 合計 403 + 45 = **448語**。
- ピクトグラム：309語分＋接頭辞サムネイル 15個＝324個
  （最終 309語はいずれも既存ピクトグラムなしのため全て新規）。

## パックのメタ情報

- id: astro, back, belli, crypto, demo, eco, electro, geo, hydro, ideo,
  ortho, paleo, patho, pyro, socio
  （v1.16.0 総合パック形式：学年プレフィックスなしの素の接辞 id）
- label: astro-, back-, belli-, crypto-, demo-, eco-, electro-, geo-,
  hydro-, ideo-, ortho-, paleo-, patho-, pyro-, socio-
- meaning: 星／後ろへ／逆に／戦争／隠れた／秘密の／民衆／生態／電気／
  地球／土地／水／考え／理念／正しい／まっすぐな／古い／病気／苦しみ／
  火／社会（すべてブリーフの意味指定に準拠）
- statement: 「astro- は「星」という意味です。」等
  （上記 meaning と同じ形）
- picto: prefix-astro 等（既存の prefix-pre1-bio 等と同じ型）
- kind: 'prefix'
- stars: なし（v1.6.0 で星システム全面廃止のため、付けない）
- next チェーン：astro → back → belli → crypto → demo → eco →
  electro → geo → hydro → ideo → ortho → paleo → patho → pyro →
  socio → null（1級チェーンは独立。pre1-bio.next は null のまま。
  Batch 5 の pre1 チェーン追加と同じ型）
