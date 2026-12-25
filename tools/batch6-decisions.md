# Batch 6 決定事項（上級接尾辞 30パック・v1.12.0）

検証はランごとに5本のサブエージェントが実施し、成果物は
`tools/batch6-run1-clean.json`（6A）・`tools/batch6-run2-clean.json`（6B）・
`tools/batch6-run3-clean.json`（6C）・`tools/batch6-run4-clean.json`（6D）・
`tools/batch6-run5-clean.json`（6E）。
各ランの詳細（DROPS / FIXES / KEPT の全件）は
`tools/batch6-run1-decisions.md`・`tools/batch6-run2-decisions.md`・
`tools/batch6-run3-decisions.md`・`tools/batch6-run4-decisions.md`・
`tools/batch6-run5-decisions.md` を参照。本書はビルド時の統合記録。
抽出元は `gemini-grade-pre2plus-suffix-run1/2-pymupdf.txt`、
`gemini-grade2-suffix-run1/2-pymupdf.txt`、
`gemini-grade-pre1-suffix-run1-pymupdf.txt`。
ブリーフは `gemini-brief-grade-pre2plus-suffix-run1/2.md`、
`gemini-brief-grade2-suffix-run1/2.md`、
`gemini-brief-grade-pre1-suffix-run1.md`。
data.json の既存 110パック（2,028語）は変更しない
（suf-ship.next のみ null → pre2plus-age に連結。後述）。

## 検証結果（生データ 670語：video 88 + added 582）

- 6A：生 138語（video 18 + added 120）→ 最終 119語。
  抽出はエントリ単位・2コピー照合。9エントリのパース失敗を
  もう一方のコピーから復旧。-arian スプライス（coverage・
  mileage・shortage・voltage は -age、culinary・solitary・
  stationary は -ary、inductee・licensee・mentee は -ee が正しい
  パック）を振り分け直し。フィールド混入 6語のクリーンコピー選択。
  video/added 間の重複 9語（vegetarian・humanitarian・librarian／
  kingdom・freedom・wisdom／volunteer・engineer・pioneer）は
  video 側に1回残す（DROP ではない）。
- 6B：修正版 101語（video 13 + added 88）→ 最終 98語。
  第1回はプレースホルダー 15語（ature・obstetrics・legacy_note・
  pregnancy_alt・caricaturesque・-esque 造語8語・Dickensian・
  cinematographic・operatic）が混ざっていたため修正版のみ採用。
  プレースホルダーは第1回のみに出現し修正版に含まれないことを
  全件確認。video 13語が修正版 JSON に存在することを確認済み。
  ブラウザ報告の video 語（-acy literacy、-ancy efficiency・
  urgency）は誤りで、修正後 JSON の video は -acy privacy・
  accuracy・democracy、-ancy emergency・pregnancy・frequency
  （literacy・efficiency・urgency は added）。
- 6C：生 138語（video 18 + added 120）→ 最終 121語。
  コピー1は各接尾辞とも途中で途切れ、コピー2を正とした。
  破損7件（patriotism・veganism・artist・botany・huntress・
  warmth・ductile）を第2出現から復旧。フィールド食い違いの
  重複7組（futile・journalist・realist・receptionist・ecology・
  ontology・breadth）は完全な方を採用。誤帰属（terrorism 等5語が
  ist video へ、idealists が ology video へ、terminology が ess
  added へ、path・cloth・earth が ile video へ）は語尾で帰属を
  決め直した。video/added 重複4語（scientist・tourist・
  psychology・fertile）は video を残した。
- 6D：生 132語（video 12 + added 120）→ 最終 127語。
  2ストリームが1接尾辞分ずれて交錯していたため、接尾辞帰属は
  エントリ自身の parts で、video/added はその接尾辞のマーカー
  だけで決め直した。collection は両コピーとも `expand_more`
  汚染で切れていたが txt 内の全文から復旧。-tion・-able の video
  6語はブリーフ指定の第1バッチ台本の語で固定（education・action・
  decision／comfortable・acceptable・valuable）し、clean JSON に
  新規作成（decision・valuable の例文はブリーフでカットされて
  いたため新規作成）。
- 6E：生 161語（video 21 + added 140）→ 最終 151語。
  片コピー破損 9語、コピー間内容差（off-by-one 混入）9語を
  自己整合性スコアで解決、帰属衝突 11語を parts の接尾辞で解決。
  petaloid の how の「��」表示はバイト列確認の結果、文字化けでは
  なく正しい「→」だった。
- 既存 data.json（2,028語）との重複：6A 2語（centenarian・
  octogenarian）、6B 0語、6C 2語（biology・warmth）、6D 2語
  （downward・upward）、6E 1語（counterclockwise）→ すべて DROP。
- パック間の重複：librarian・vegetarian（6A -arian video と 6B
  -ian）の2語 → 下記コーディネーター決定で解消。
  ラン内の video/added 重複：6A 9語、6B 0語、6C 4語、6D 6語
  （awesome・laboratory・factory・memory・backward・toward）、
  6E 0語 → すべて video を残し統合。
- コーパス（最終 616語）：6A CEFR 39語・NGSL 21語・両方 18語・
  どちらもなし 77語。6B CEFR 44語・NGSL 26語・両方 24語・
  どちらもなし 52語。6C CEFR 45語・NGSL 20語・両方 19語・
  どちらもなし 75語。6D CEFR 53語・NGSL 29語・両方 27語・
  どちらもなし 72語。6E CEFR 19語・NGSL 4語・両方 4語・
  どちらもなし 132語。合計：CEFR 200語・NGSL 100語・両方 92語・
  どちらもなし 408語。
- ピクトグラム（最終 616語）：いずれも既存ピクトグラムなしのため
  全て新規（616語分＋接尾辞サムネイル 30個＝646個）。
  大文字の見出し語 32語（-ian 国籍名 11語、-ese 国籍名 17語、
  Kafkaesque・Romanesque・Disneyesque、Chinese・Japanese・
  Portuguese）は data.json に前例あり（Mesolithic 等）。picto
  ファイル名は既存の慣習（picto = 見出し語、スペース→ハイフン、
  大文字小文字はそのまま。microSD.png が前例）に沿い大文字のまま
  とする。

## 動画の語（最終）

- -age: **marriage・baggage・orphanage**
- -arian: **vegetarian・humanitarian・librarian**
- -ary: **library・dictionary・diary**
- -dom: **kingdom・freedom・wisdom**
- -ee: **employee・interviewee・refugee**
- -eer: **volunteer・engineer・pioneer**
- -ian: **musician・politician・historian**（下記コーディネーター決定）
- -ure: **adventure**（1語のみ）
- -acy: **privacy・accuracy・democracy**
- -ancy: **emergency・pregnancy・frequency**
- -esque: **picturesque・grotesque・statuesque**
- -ism: **tourism・realism・optimism**
- -ist: **artist・scientist・tourist**
- -ology: **geology・ecology・psychology**（下記コーディネーター決定）
- -ess: **actress・waitress・princess**
- -th: **strength・growth・length**
- -ile: **fragile・mobile・fertile**
- -some: **lonesome・troublesome・awesome**
- -ory: **laboratory・factory・memory**
- -ese: **Chinese・Japanese・Portuguese**
- -ward: **forward・backward・toward**
- -tion: **education・action・decision**（第1バッチ台本で固定）
- -able: **comfortable・acceptable・valuable**（第1バッチ台本で固定）
- -ette: **cigarette・cassette・statuette**
- -ics: **economics・politics・ethics**
- -let: **leaflet・booklet・droplet**
- -like: **lifelike・childlike・businesslike**
- -ling: **seedling・sibling・duckling**
- -oid: **asteroid・humanoid・android**
- -wise: **clockwise・otherwise・likewise**

## コーディネーター決定：-ian パックの重複解消

- librarian は -arian パックの video 語でもあるため、-ian video
  から外した（-arian 側に残す）。
- vegetarian は -arian パックの video 語でもあるため、-ian added
  から外した（vegetarian は -arian の語）。
- 代わりに historian（CEFR-J B1、history→histori-＋-an、分解透明）
  を -ian added から video へ昇格。video は musician・politician・
  historian の3語。
- これにより 6B は video 13＋added 85＝98語、Batch 6 全体は 616語
  になる。clean JSON にはこの決定を適用済み（historian の note に
  昇格の旨を記録）。Batch 2・Batch 4 の video 差し替え前例と同じ型。

## コーディネーター決定：-ology video の geology 昇格

- biology は data.json の pre1-bio パックと重複するため DROP。
  代わりに geology（CEFR-J B1）を -ology added から video へ昇格。
  video は geology・ecology・psychology の3語。
  Batch 2・Batch 4 の video 差し替え前例と同じ型。

## コーディネーター決定：-tion・-able video のブリーフ固定

- -tion・-able の video 6語（education・action・decision／
  comfortable・acceptable・valuable）は第1バッチ台本で固定のため、
  Gemini のランには "added" のみが出ている。clean JSON には
  ブリーフの指定から video エントリを新規作成した（分解・例文は
  ブリーフの記載に準拠。decision・valuable の例文はブリーフで
  カットされていたため新規作成し note に記録）。
- suf-tion・suf-able は data.json に存在しないため、新パック
  grade2-tion・grade2-able との重複は0語。

## 条件付き video 語の扱い

Batch 1〜5 と同じ扱い：実在し、分解が透明で、基部が基本語なら
アプリには採用し、note に条件付きの旨を残す。級の再確認は将来の
動画制作時に行う。

- 条件付き video 語は 88語中 48語：6A 18語すべて、6B 13語すべて、
  6C 5語（realism・optimism・psychology・fragile・fertile）、
  6D 3語（lonesome・troublesome・Portuguese）、6E 5語（cassette・
  statuette・droplet・duckling・android）。
- 6C は 18語中 13語が CEFR-J A1/A2/B1 で条件付き解除（tourism・
  artist・scientist・tourist・geology・ecology・actress・waitress・
  princess・strength・growth・length・mobile）。B2 は準1級レベル
  のため 2級確認とはしなかった（optimism・psychology は B2 の
  ため条件付きのまま）。
- 6D は 7語中 4語が解消（awesome B1、laboratory B1、factory A1、
  memory A1）。memory はラテン語 memoria 由来で語尾 -ory は -ia
  による旨を note に記録。troublesome は CEFR-J B2 を確認したが
  2級＝A1–B1 の範囲外のため条件付きを維持。
- 6E の条件付き 5語はすべて維持（cassette は CEFR-J A2 で準1級
  より下のため条件付きは解消せず）。
- -tion・-able の video 6語は台本固定のため条件付きなし。

## DROPS（除外する語・59語＋コーディネーター決定 2語）

### 6A（19語）

- cabbage・sausage（-age）：-age の語ではない。
- vegan（-arian）：vegetarian の切り詰め。
- damage（-age）：dam は英単語でない。
- octogenarian・nonagenarian・valetudinarian（-arian）：束縛
  ラテン語幹。octogenarian は pre1-octo とも重複。
- itarian（-arian）：辞書に見出し語なし。
- salary（-ary）：sal-「塩」→給料の橋渡しが不透明。
- estuary（-ary）：aestu- は英単語でない。
- bumbledom（-dom）：基部が Dickens の人名 Bumble。
- random・seldom（-dom）：-om は副詞語尾。
- condom（-dom）：語源不詳。
- buccaneer（-eer）：仏 -ier 由来。
- gazetteer（-eer）：地名辞典＝書物で「〜する人」ではない。
- career（-eer）：仏 carrière からの借用。
- deer（-eer）：単一形態素。
- centenarian（-arian added）：data.json の grade2-cent に既存。

### 6B（1語＋コーディネーター決定 2語）

- German（-ian added）：ラテン語 Germanus 由来で -an の語ではない
  （Etymonline・Merriam-Webster・Wiktionary で確認）。
- librarian（-ian video）：-arian パックの video 語と重複のため
  -ian から外す（コーディネーター決定）。
- vegetarian（-ian added）：-arian パックの video 語と重複のため
  -ian から外す（コーディネーター決定）。

### 6C（17語）

- prism（-ism）：ギリシャ語 prisma「切り取られたもの」。
- astronomy（-ology）：astro-＋-nomy。
- botany（-ology）：botanic＋-y。
- path・cloth・earth・breath（-th）：いずれも古英語語根そのもの。
- truthfulness（-th）：truth＋-ful＋-ness で -th は基部内部のもの。
- smile（-ile）：ゲルマン語根。
- idealists（-ist）：複数形（単数形 idealist はパック内にあり）。
- duchesses（-ess）：複数形（単数形 duchess はパック内にあり）。
- textile・missile・reptile・projectile（-ile）：ラテン -ilis
  由来は正しいが現代用法は名詞で -ile 形容詞として不適切。
- biology（-ology video）：data.json の pre1-bio に既存。
- warmth（-th added）：data.json の suf-ness に既存。

### 6D（12語）

- oryx・atory・category・history・victory（-ory）：いずれも -ia
  由来で -ory ではない。
- sanctuary（-ory）：-uary の語。
- Seychellois（-ese）：フランス語 -ois 由来。
- sideways（-ward）：-ways の語。
- available（-tion added）：幻影エントリ（見出し語だけ取り違え
  られ、意味・分解・例文はすべて decoration のもの）。
- frightsome（-some）：fearsome「恐ろしい」と意味が完全重複。
- downward（-ward added）：data.json の down- パックに既存。
- upward（-ward added）：data.json の up- パックに既存。

### 6E（10語）

- pamphlet（-ette）：Pamphilus 固有名詞由来。
- outlet・inlet（-let）：動詞 let の語。
- omelette（-ette）：lamella からの誤分割。
- baguette（-ette）：bague＋-ette は誤り、イタリア語 bacchetta 由来。
- staroid・helixoid（-oid）：辞書に見出し語なし（Gemini が別語の
  内容を流用した捏造。正しい語は helicoid）。
- planetoid（-oid）：video の asteroid「小惑星」と意味が完全重複。
- sanderling（-ling）：古英語 sand-yrðling 由来。
- counterclockwise（-wise added）：data.json の pre2plus-counter
  に既存。

## FIXES（修正する語 — すべて clean JSON に適用済み）

詳細は各ランの decisions 文書を参照。要点のみ：

- 意味：6B exposure「さらすこと」→「さらされること」、
  redundancy の和訳を英文にあわせて修正。6D winsome は win
  「勝ち取る」ではなく古英語 wynn「喜び」＋-some、noisome は
  noise ではなく中英語 noy「悩ます」＋-some、gruesome は grue
  「身震いする」＋-some。6D homeward「帰途につく」→「家の方へ」。
  6A librarian の gloss「図書館」→「本」。
- 見出し語：6B cartoon-esque → cartoonesque（Wiktionary の
  見出し語は cartoonesque、ハイフン形は見出し語なし）。
- parts：接尾辞 part の欠落を補い組み立てられる形にした語多数
  （6A 40語、6B 58語、6C 34語、6D 37語、6E は decisions 文書参照。
  母音脱落語は結合形に修正。6C streng-・leng-・actr-・scient-・
  psycho- 等、6D celebrat-・competit-・conserv-・dormi＋-tory・
  Burm-・Congol-・Portugu-・recycl-・reus- 等）。
  6D -ory の contradictory 等は decisions 文書参照。
- 例文：6B exposure ほか、6D readable・outward・Surinamese、
  6A・6C・6E は decisions 文書参照。PDF 抽出の行つなぎ空白落ちを
  修復（6B は 94エントリ）。
- note：条件付き video 語への注記追加・更新（6C は 13語の解除、
  6D は 4語の解除）、6A video 18語の note を CEFR-J レベル入りの
  条件付き文に書き換え、6B rembrandtesque に「まれな語」を記録、
  6D memory に memoria 由来を記録、6E owlet・cutlet・gauntlet・
  darling・starling の parts 連結の例外を note に記録。
- how の正規化：文字列 "null" → JSON null。
- how: null は最終 29件（6B 12・6D 17。データモデル上は
  how=None を null として許容し、ビルド時の対応は不要。Batch 3〜5
  と同じ扱い）。

## KEPT（条件付きだが維持する語）

詳細は各ランの decisions 文書を参照。要点のみ：

- 条件付き video 語（上記「条件付き video 語の扱い」参照）。
- -esque の固有名詞派生語（Disneyesque・rembrandtesque・
  chaplinesque・balladesque・cartoonesque）：辞書確認済みで維持。
  Disneyesque（OED）、chaplinesque（OED 用例）、balladesque・
  cartoonesque（Wiktionary）、rembrandtesque（WordNet 見出し語
  あり・Reverso Rare のため note に「まれな語」と記録）。
- -ese の造語4語（computerese・journalese・legalese・
  officialese）：Merriam-Webster に見出し語ありのため維持。
- -ible の3語（audible・flexible・visible）：維持（MW は -ible
  を -able の異形として扱う。判断コールを note に記録。厳密に
  -able 綴りだけにしたい場合は DROP で -able added 17語になる旨
  も decisions 文書に記載）。
- seamstress（-ess）：seamster＋-ess は Etymonline・Oxford 確認済み
  で維持（Gemini 確認表の「分解が不確か」は誤りで修正）。
- 6A のまれな語（thralldom・heathendom・popedom・rebeldom、
  latitudinarian・predestinarian、sanitarian・gadgeteer・
  sonneteer・pamphleteer・charioteer・inductee・licensee・
  egalitarianism・foliage・plumage）：辞書確認済みで維持。
- 6E の ethics・aesthetics・kitchenette・palette・cutlet・
  gauntlet・starling・trapezoid・tabloid・celluloid・polaroid：
  辞書確認済みで維持。
- 表示分解のまま残した語（note に記録。Batch 4 の episode・
  diocesan・parallel と同じ扱い）：6E owlet・cutlet・gauntlet・
  darling・starling（l 共有・借用語の綴り・母音変化・æ→a）ほか、
  各ランの decisions 文書参照。
- 専門語・古語だが辞書確認済み：6B -acy・-ancy の専門語群、
  6C -ism・-ology の専門語群、6D -ory の専門語群、6E -ics・-oid
  の専門語群（辞書確認済みのもののみ維持）。

## 意味が近い語の扱い（クイズの衝突）

Batch 3〜5 と同じく、意味が完全重複する語は落とし、日本語の意味が区別
できる語は維持する。パック間の同一意味はクイズがパック内出題のため
対応不要。

## 例文について

- 活用形・複数形の例文は、Batch 3〜5 と同じく自然な英語の例文として
  維持し、修正しない。
- 新規作成・大幅修正した例文：6D decision・valuable の2件（ブリーフに
  例文なしのため新規作成）。いずれも辞書の用例からの引用ではなく
  原文の作成・修復である。動画制作時に台本側と突き合わせること。

## パック数・語数（最終）

- -age: video 3 + added 17 = 20
- -arian: video 3 + added 14 = 17
- -ary: video 3 + added 18 = 21
- -dom: video 3 + added 16 = 19
- -ee: video 3 + added 20 = 23
- -eer: video 3 + added 16 = 19
- -ian: video 3 + added 19 = 22（historian を added から昇格）
- -ure: video 1 + added 20 = 21
- -acy: video 3 + added 18 = 21
- -ancy: video 3 + added 19 = 22
- -esque: video 3 + added 9 = 12
- -ism: video 3 + added 19 = 22
- -ist: video 3 + added 19 = 22
- -ology: video 3 + added 17 = 20（geology を added から昇格）
- -ess: video 3 + added 19 = 22
- -th: video 3 + added 14 = 17
- -ile: video 3 + added 15 = 18
- -some: video 3 + added 19 = 22
- -ory: video 3 + added 14 = 17
- -ese: video 3 + added 19 = 22
- -ward: video 3 + added 17 = 20
- -tion: video 3 + added 20 = 23
- -able: video 3 + added 20 = 23
- -ette: video 3 + added 18 = 21
- -ics: video 3 + added 20 = 23
- -let: video 3 + added 17 = 20
- -like: video 3 + added 20 = 23
- -ling: video 3 + added 19 = 22
- -oid: video 3 + added 17 = 20
- -wise: video 3 + added 19 = 22
- 合計：**616語**（video 88 + added 528）。既存 2,028語と合わせて
  **2,644語**。video 合計 315 + 88 = **403語**。
- ピクトグラム：616語分＋接尾辞サムネイル 30個＝646個
  （最終 616語はいずれも既存ピクトグラムなしのため全て新規）。
  目視で christendom の描画バグ1件を修正（0.3*s の buildings が
  サムネイル大で "E E F" の文字断片に見えたため buildings を除去し
  再レンダリング・再確認済み）。

## パックのメタ情報

- id: pre2plus-age, pre2plus-arian, pre2plus-ary, pre2plus-dom,
  pre2plus-ee, pre2plus-eer, pre2plus-ian, pre2plus-ure, pre2plus-acy,
  pre2plus-ancy, pre2plus-esque, grade2-ism, grade2-ist, grade2-ology,
  grade2-ess, grade2-th, grade2-ile, grade2-some, grade2-ory,
  grade2-ese, grade2-ward, grade2-tion, grade2-able, pre1-ette,
  pre1-ics, pre1-let, pre1-like, pre1-ling, pre1-oid, pre1-wise
  （pre2-／pre2plus-／grade2-／pre1- の命名に準拠）
- label: -age, -arian, -ary, -dom, -ee, -eer, -ian/-an, -ure, -acy,
  -ancy/-ency, -esque, -ism, -ist, -ology/-logy, -ess, -th, -ile,
  -some, -ory, -ese, -ward(s), -tion, -able, -ette, -ics, -let,
  -like, -ling, -oid, -wise
  （-ian/-an、-ancy/-ency、-ology/-logy は代表形＋異形を併記。
  Batch 4 の syn-/sym- と同じ型）
- meaning: 〜すること／〜の集合・場所 / 〜主義の人／〜の人 /
  〜に関する／〜の場所・もの / 〜の状態・領域・身分 / 〜される人 /
  〜する人・〜に関わる人 / 〜の人／〜に関する / 〜すること・〜の結果 /
  〜であること・状態 / 〜であること・状態 / 〜風の・〜のような /
  〜主義・〜の性質 / 〜主義者・〜の人 / 〜学・〜の研究 / 女性の〜 /
  〜であること / 〜できる・〜の性質の / 〜が多い・〜しがち /
  〜に関する／〜の場所 / 〜の人・〜語・〜風 / 〜の方へ・〜の方向に /
  〜すること / 〜できる / 小さい〜・女性の〜 / 〜学・〜の技術 /
  小さい〜 / 〜のような / 小さい〜・〜の子 / 〜のような・〜に似た /
  〜の点で・〜の方向に
  （すべてブリーフの意味指定に準拠。-acy と -ancy は同じ意味文言だが
  対応する形容詞が -ate/-ant・-ent と異なるため別パック）
- statement: 「-age は「〜すること／〜の集合・場所」という意味です。」等
  （上記 meaning と同じ形）
- picto: prefix-pre2plus-age 等（接頭辞パックと同じ命名。既存の
  prefix-suf-ive 等と同じ型）
- kind: 'suffix'
- stars: なし（v1.6.0 で星システム全面廃止のため、付けない）
- next チェーン：suf-ship → pre2plus-age → pre2plus-arian →
  pre2plus-ary → pre2plus-dom → pre2plus-ee → pre2plus-eer →
  pre2plus-ian → pre2plus-ure → pre2plus-acy → pre2plus-ancy →
  pre2plus-esque → grade2-ism → grade2-ist → grade2-ology →
  grade2-ess → grade2-th → grade2-ile → grade2-some → grade2-ory →
  grade2-ese → grade2-ward → grade2-tion → grade2-able → pre1-ette →
  pre1-ics → pre1-let → pre1-like → pre1-ling → pre1-oid →
  pre1-wise → null
  （接尾辞チェーンは単一チェーンのまま延長。suf-ship.next のみ
  null → pre2plus-age に変更。これ以外の既存パックは不変。
  verify_data.py は suf-ship をバイト同一性チェックから除外し
  next のみを別途検証する。Batch 2 の suf-ous → suf-ive 連結と
  同じ型）

## 検証ゲート（2026-12-25）

- verify_data.py ALL CHECKS PASSED（34,263件。v1.12.0 対応に更新。
  コーパス：CEFR 858語・NGSL 448語・両方 422語・どちらもなし
  1,760語。動画語：CEFR 232語・NGSL 143語・両方 133語・
  どちらもなし 161語）
- E2E ALL PASSED（346チェック。v1.12.0 対応に更新。
  152カード＝140パック＋12語根カード、2,644語。
  ホームの英検フィルタタブ（v1.13.0 の機能）により「級ラベルなし」
  の blanket チェックはタブ存在チェックに置き換え。
  pre2plus-ian／grade2-tion／pre1-wise の新規ページチェック、
  historian 昇格チェック、suf-ship → pre2plus-age 連結チェックを
  追加。E2E 実行中に2件の stale な assertion を修正：単語ページに
  ホームボタンはないため historian の後はパックページ経由で戻る
  形に修正、ホームの級ラベルチェックはタブ存在チェックに置き換え）
- コンタクトシート5枚目視（646タイル全てに絵あり、空白なし。
  christendom の描画バグ1件を修正・再確認）
- harsh-critic-v20.md 全12項目 ACCEPT

## 状態ファイルの訂正（expansion-driver-state.md）

- 6A の最終は 138語ではなく **119語**（ドロップ19語）。
- 6B の最終は 101語ではなく **98語**（ドロップ1語＋コーディネーター
  決定 2語）。プレースホルダーは任務文の4語ではなく **15語**。
- 6C の最終は 138語ではなく **121語**（ドロップ17語）。video 条件付き
  は18語ではなく **5語**。-ology video は biology ではなく **geology**。
- 6D の最終は 132語ではなく **127語**（ドロップ12語＋video/added
  重複の統合6語）。suf-tion・suf-able パックは data.json に存在しない。
  state ファイルの「-tion situation・condition」「-able suitable・
  reliable」「-ory contradictory」は抽出 txt 内に存在しない。
- 6E の最終は 161語ではなく **151語**（ドロップ10語）。
- Batch 6 全体の最終は 670語ではなく **616語**（video 88＋added 528）。
  ドロップ計 59語＋コーディネーター決定 2語。
- data.json の meta.version は **v1.11.0**（任務文の v1.10.0 は古い記述）。
  ビルド後は **v1.12.0**。
- gradeStars() は v1.6.0 の星廃止で既に除去済みのため、任務文の
  「gradeStars() の拡張」は不要。
