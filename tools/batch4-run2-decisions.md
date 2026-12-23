# Batch 4 Run 2 決定事項（2級接頭辞 7パック・v1.7.0）

抽出・検証：`gemini-grade2-prefix-run2-pymupdf.txt` から
エントリ単位で抽出（下記「抽出について」参照）。検証は
`verify_suffix_batch2.py` の decomp_ok・構造チェックを流用した
スクリプトで実施（構造・分解・例文・意味重複・data.json 重複・
CEFR-J／NGSL 照合）。辞書確認は browser.search で Etymonline・
Oxford・Cambridge・Merriam-Webster・Dictionary.com・Collins・
Wordsmyth を直接引いた（下記「辞書で確認した語」参照）。
Batch 3 Run 2 との違い：video 3語は全7接頭辞とも Gemini 選定の
ため固定リストはなし。video/added の重複チェックはビルド前に
ここで実施済み。

## 抽出について（PDF 抽出テキストの乱れ）

- 抽出元テキストには `{"prefix": ...}` オブジェクトが 14個
  （7接頭辞×2コピー）あるが、全文を json.loads できたのは
  一部のみ。PyMuPDF のテキストブロックの乱れ（`expand_more`
  の混入、断片の重複・転置、行つなぎの改行）で全文パースに
  失敗するため、エントリ（`{"word": ...}`）単位で抽出し、
  2コピーを照合して確定した。
- `"word"` 出現 182件（91ユニーク語×2）のうち、エントリ開始
  として認識できたのは 179件。残り 3件はブロック転置で開き
  波括弧が欠落したもの（hindbrain コピー内の hindsight、
  stepfather の片コピー等）。パース失敗は 8件。
  問題のあった語は計 17語（下記）。いずれももう一方のコピー
  から復旧済み。
- 両コピーともパース失敗：**system**（`expand_more` 混入で
  閉じ波括弧が欠落）。両コピーとも全フィールド（word・
  meaning・parts・how・example・note）は揃っていたため、
  手動で復旧した。復旧内容：meaning「組織、制度、体系」、
  parts sys- + tem、how「一緒に組み立てる」→「組織・体系」、
  例文 "We need a better filing system."／「もっと良い整理
  システムが必要だ。」、note ""。
- 抽出時の汚染（別エントリの断片が混入したコピー）：5件
  （symbiosis・autorickshaw・autowash・demisemiquaver・
  vice chancellor）。すべて正しいコピーで置き換え済み
  （下記 FIXES「抽出時の修復」参照）。autowash は汚染コピー
  の置き換え後に辞書確認で不採用とした（下記 DROPS 参照）。
- 片コピー不完全（word + note のみ）：2件（autocorrect・
  syndrome）。完全なコピーを採用。
- 片コピー途切れ（もう一方のコピーで復旧）：7件
  （symphony・automatic・demilune・hemitrope・hindbrain・
  stepfather・stepgrandmother・vice versa のうち、パース失敗
  したもの）。automatic は syndrome の断片、vice versa は
  確認表の断片が混入していた。
- 行つなぎの空白落ち：PyMuPDF の改行で切れた日本語文字列は
  結合して復旧した（例：system の例文和訳「もっと良い整理
  システムが必要だ。」、demimonde の how、demitasse の
  例文等）。「よ���」「世界���」のように見えた箇所は
  表示上の問題で、実データは「自分で動くようにする」
  「社交界の裏の世界」と正しく抽出できていることを確認済み。
- 確認表の語数（syn video 3・added 20／auto video 3・added 19
  （autonomy-free を除く）／hemi video 2・added 7／demi
  video 2・added 5／vice video 3・added 7／hind video 2・
  added 5／step video 3・added 9）と、抽出後の語数が一致
  することを確認。

## 検証結果（生データ 90語：video 18 + added 72）

- 構造チェック：最終ファイルで **ALL PASSED**（生データ段階では
  DECOMP? 21件、DUP-DATA 1件。すべて下記の DROPS / FIXES で解消）。
- DECOMP? ノート：**21件**（syn 15件・auto 6件。いずれも
  語尾のサフィックス部分の欠落か、結合部の短縮形の未反映。
  下記 FIXES「parts の修正」で全件解消。最終ファイルでは
  DECOMP? 0件）。
- 既存 data.json（69パック・1367語）との重複：**1語**
  （sympathize → DROP）。
- パック間の重複：なし。added 内の重複：なし（抽出時の重複断片を
  除去後）。video/added の重複：なし。
- 意味の完全重複：なし（stepchild・stepdaughter・stepson は
  「継子」を共有するが括弧内で区別できるため維持。下記参照）。
- コーパス（生データ 90語）：CEFR のみ 9語、NGSL のみ 0語、
  両方 3語、どちらもなし 78語。
- ピクトグラム（生データ）：have 1語（sympathize＝重複で落とす語）、
  need 89語。

## 動画の語（最終・条件付きの有無つき）

- syn: **symbol（条件付き）・sympathy（条件付き）・system（条件付き）**
- auto: **automatic（条件付き）・automobile（条件付き）・autograph（条件付き）**
- hemi: **hemisphere（条件付きなし）・hemicircle（条件付き）**
- demi: **demigod（条件付き）・demitasse（条件付き）**
- vice: **vice president（条件付き）・vice chairman（条件付き）・vice versa（条件付き）**
- hind: **hindsight（条件付き）・hindleg（条件付き）**
- step: **stepmother（条件付き）・stepfather（条件付き）・stepbrother（条件付き）**

条件付きは 18語中 17語（hemisphere を除く全語）。syn・auto の
6語は Gemini のエントリに条件付き note がなかったため、
確認表の文言で note を追加した（下記 FIXES 参照）。

## 条件付き video 語の維持の理由

Batch 3 と同じ扱い：video 18語のうち 17語に「条件付き」
注記がある（辞書での2級レベル確認が取れていない）。
CEFR-J での確認：symbol（A2）・sympathy（B1）・system（A2）・
automatic（A2）・vice president（B1）・stepmother（B2）・
stepfather（B2）は CEFR レベルを確認済みだが、英検2級相当か
どうかは CEFR-J では確認できない（2級≒B1）。その他の 11語は
CEFR-J・NGSL ともに未収録。いずれも実在し、分解が透明で
基部が基本語（またはギリシャ語・ラテン語の標準的な語根）の
ためアプリには採用し、note の条件付きを維持する。
級の再確認は将来の動画制作時に行う。
hemisphere は確認表でも条件付きとされておらず、2級の標準語
として扱うため note は空のまま。

## 辞書で確認した語（判断に影響したもの）

- **demijohn**：Etymonline・Merriam-Webster・Oxford 確認。
  フランス語 dame-jeanne「Lady Jane」の民間語源による変形で、
  demi-「半分」とは無関係。→ DROP。
- **vice versa**：Etymonline 確認。vice はラテン語 vicis
  「変化・交代」の奪格で、vice-「代理の・副-」と同じ語源
  （Etymonline の *weik- 項に vice- "deputy, assistant,
  substitute" と vice versa が同根として並ぶ）。意味は
  「交代して」で「副-」とはズレるが、語源的に vice- の語で
  あることは確か。2級頻出の成句でもあるため video に維持し、
  条件付き note を残す。Batch 3 の isolate（iso- と無関係）
  とは異なり、語源的に vice- を含む。
- **hemicircle**：Wiktionary に "hemicircle (Noun) Synonym of
  semicircle" として収録。semicircle が主流だが実在する語で
  分解も透明。条件付き note を維持。
- **hemitrope**：Collins・Dictionary.com・IUCr 結晶学辞典確認。
  「半分回転した（双晶の）」の形容詞・名詞。意味「半面の、
  双晶の」は正しい。
- **hemimetabolous・hemiptera・hemistich・hemisection・
  hemiplegia・hemicellulose**：Wordsmyth・Encyclopedia.com・
  NCBI MeSH・Merriam-Webster・Dictionary.com 確認。いずれも
  実在する専門語で、意味・分解は正しい。
- **demirep**：Dictionary.com・Collins 確認。demi- +
  rep(utation) の短縮形で「評判の良くない女性」。古語。
- **demimonde**：Merriam-Webster・Etymonline・Cambridge 確認。
  フランス語 demi-monde、demi- + monde「世界」。
- **demilune**：Dictionary.com 確認。フランス語「半月」、
  demi- + lune。
- **demitasse**：Dictionary.com・Collins 確認。フランス語
  「半分のカップ」、demi- + tasse。
- **demisemiquaver**：Dictionary.com・Cambridge・Oxford・
  Etymonline 確認。demi- + semiquaver で三十二分音符。
  Gemini の parts（demi- + semi- + quaver）は Etymonline と一致。
- **demigod**：Wordsmyth 確認。「半神半人」。
- **sync**：Dictionary.com・Merriam-Webster 確認。
  synchronize の短縮形（名詞・動詞）。parts を短縮形が分かる
  形に修正して維持。
- **synchro**：Cambridge 確認。名詞で synchronized swimming
  の短縮形。parts は syn- + chro のまま維持し、note に短縮形
  である旨を追加。
- **syndicate・symposium・synapse・syndrome**：Etymonline 確認。
  syndicate は syndic + -ate、symposium は syn- + posis
  「飲むこと」、synapse は syn- + haptein「結ぶ」、syndrome は
  syn- + dromos「走る」。parts 修正の根拠とした。
- **autovaccine**：Merriam-Webster の語彙リストに収録。
  **autodial**：Dictionary.com・Merriam-Webster・Cambridge 確認
  （auto- + dial）。**autostart・autostop**：Wiktionary
  （kaikki）確認。**autosave**：Merriam-Webster・Oxford・
  Dictionary.com 確認。**autoimmune**：Merriam-Webster 確認
  （auto- + immune）。**autoreply**：Cambridge（auto-reply）・
  Collins（autoreply）確認。**autotroph**：Dictionary.com・
  Oxford 確認（auto- + trophē）。**autopsy**：Merriam-Webster
  確認（ギリシャ語 autopsía ← aut- + -opsia）。
- **autowash**：Merriam-Webster・Cambridge・Oxford・
  Dictionary.com・Wiktionary の検索で見出し語を確認できず。
  「auto wash」は2語の施設名としてのみ確認。→ DROP。
- **viceregal・viceroy**：Merriam-Webster・Wordsmyth・Wikipedia
  確認。viceroy はフランス語 vice-roi ← vice- + roi「王」。
  Gemini の parts（vice- + roy）は正しい。
- **vice chancellor・vice consul・vice admiral・vice chairman・
  vice president**：Webster's・Wordsmyth 確認。いずれも実在する
  役職名。
- **hindbrain・hindgut・hindmost・hindquarters・hindwing・
  hindleg**：Merriam-Webster・Wordsmyth・Wiktionary 確認。
  hindleg は通常 hind leg と2語表記することが多い旨の note を維持。
- **hemisphere・demigod・demitasse・autograph・automobile・
  autograph 等の一般語**：CEFR-J・NGSL 照合と構造チェック
  （分解の組み立て・例文の含有・意味重複）および既知の語形で
  確認。個々の辞書ページを全語について開いてはいない
  （Batch 3 と同じ扱い）。

## DROPS（除外する語・4語）

- autonomy-free（auto added・検証対象外）：確認表で除外済み。
  Gemini 自身が「一般的な辞書語として不採用（除外対象）」と
  明記。生のユニーク 91語から除き、検証対象は 90語とした。
- demijohn（demi added）：demi- の語ではない（上記「辞書で
  確認した語」参照）。Gemini の parts（demi- + john）も
  民間語源による誤り。Batch 3 の isolate・ostracize と同じ扱い。
- sympathize（syn added）：data.json の suf-ize に既存。
  既存ピクトグラム（sympathize.png）もあった。
- autowash（auto added）：主要辞書に見出し語なし（上記参照）。
  辞書語として確認できないため不採用。ビジネス名・施設名と
  しては "auto wash"（2語）が一般的。もし後日辞書収録が
  確認されれば復活を検討してよい。

## FIXES（修正する語）

### parts の修正（分解が語を組み立てられる形に・20語）

Batch 3 の前例に従い、語尾のサフィックス部分を第2部品に
含めるか、第3部品として追加した（endogenous の endo- +
gen + ous、malice の mal- + ice、hypodermic の hypo- +
dermic と同じ型）。

- synchronize（syn added）：parts を `syn-` + `chron` →
  **syn- + `chron` + `ize`（〜化する）** に修正。
  syn + chron だけでは synchronize にならない。
- synthetic（syn added）：parts を `syn-` + `thet` →
  **syn- + `thet` + `ic`（〜の）** に修正。
- syndicate（syn added）：parts を `syn-` + `dic` →
  **syn- + `dic` + `ate`（〜にする）** に修正。
  Etymonline：syndic + -ate。
- synergy（syn added）：parts を `syn-` + `erg` →
  **syn- + `ergy`（働く・力）** に修正。
- synagogue（syn added）：parts を `syn-` + `agog` →
  **syn- + `agogue`（集める・導く）** に修正。
- symphony（syn added）：parts を `sym-` + `phon` →
  **sym- + `phony`（音）** に修正。
- symmetry（syn added）：parts を `sym-` + `metr` →
  **sym- + `metry`（測ること）** に修正。
- symposium（syn added）：parts を `sym-` + `pos`（飲む・置く）
  → **sym- + `posium`（酒宴・飲むこと）** に修正。
  Etymonline：ギリシャ語 symposion ← syn- + posis「飲むこと」。
  「置く」は誤りのため gloss から削る。
- symbiosis（syn added）：parts を `sym-` + `bio` →
  **sym- + `biosis`（生命・生きること）** に修正。
- symmetrical（syn added）：parts を `sym-` + `metr` →
  **sym- + `metrical`（測る・釣り合いのとれた）** に修正。
- synapse（syn added）：parts を `syn-` + `aps` →
  **syn- + `apse`（結ぶ・つなぐ）** に修正。
  Etymonline：ギリシャ語 synapsis ← syn- + haptein「結ぶ」。
  OpenEtymology の syn + apse の分析とも一致。
- sync（syn added）：parts を `syn-` のみ →
  **syn- + `c`（時間（synchronize の短縮））** に修正。
  Dictionary.com：sync は synchronize の短縮形。
  note も「synchronize の短縮形で語根分解が薄い」に修正。
- syndrome（syn added）：parts を `syn-` + `drom` →
  **syn- + `drome`（走る・集まる）** に修正。
  Etymonline：ギリシャ語 syndrome ← syn- + dromos「走る」。
- synonymous（syn added）：parts を `syn-` + `onym` →
  **syn- + `onymous`（名前）** に修正。
- automatic（auto video）：parts を `auto-` + `mat` →
  **auto- + `mat` + `ic`（〜の）** に修正。
- automobile（auto video）：parts を `auto-` + `mobil` →
  **auto- + `mobile`（動く）** に修正。
- automation（auto added）：parts を `auto-` + `tion` →
  **auto- + `mat`（動く・考える）+ `ion`（こと）** に修正。
  auto- + tion では automation にならない（auto + mat + ion）。
- autonomous（auto added）：parts を `auto-` + `nom` →
  **auto- + `nom` + `ous`（〜の性質の）** に修正。
- autonomy（auto added）：parts を `auto-` + `nom` →
  **auto- + `nomy`（法・支配）** に修正。
- autopsy（auto added）：parts を `auto-` + `opsy` →
  **aut-（自分で（auto- の短縮形））+ `opsy`（見る）** に修正。
  auto- + opsy では autoopsy になってしまう（o の脱落）。
  Merriam-Webster：ギリシャ語 autopsía ← aut- + -opsia。
  Batch 3 の hypoxia（hyp- + oxia）と同じ型。

### note の修正（条件付きの追加・短縮形の明記）

- symbol・sympathy・system（syn video）：note "" →
  **「条件付き：2級レベル想定（辞書照合は条件付き）」** を追加。
  確認表では3語とも条件付きだが、Gemini のエントリに note が
  なかったため。
- automatic・automobile・autograph（auto video）：note "" →
  **「条件付き：2級レベル想定（辞書照合は条件付き）」** を追加
  （同上）。
- synchro（syn added）：note "" →
  **「synchronized swimming の短縮形」** を追加。
  Cambridge：synchro は synchronized swimming の短縮形。

### 例文の修正

- autopsy（auto added）：例文を "An autopsy determines the
  cause."／「解剖で原因を調べる。」→ **"An autopsy can
  determine the cause of death."／「解剖で死因を特定できる。」**
  に変更。cause の目的語がなく不自然だったため。

### how の正規化

- 5件のエントリで how が文字列 "null" だったため、Batch 3 と
  同じく JSON の null に正規化した（syndicate・symposium・
  hemitrope・hemicellulose・vice versa）。

### 抽出時の修復（PDF のブロック転置による汚染コピーの置き換え）

- symbiosis：parts・how・例文が symphony のものになっていた
  コピーを破棄し、正しいコピー（sym- + bio、クマノミと
  イソギンチャクの例文）を採用。
- autorickshaw：how・例文が autofocus のものになっていた
  コピーを破棄し、正しいコピー（「自走式の人力車」→
  「オートリクシャー」、街で乗った例文）を採用。
- demisemiquaver：parts・how・例文が demilune のものになって
  いたコピーを破棄し、正しいコピー（demi- + semi- + quaver、
  楽譜の例文）を採用。
- vice chancellor：parts・how・例文が vice versa のものに
  なっていたコピーを破棄し、正しいコピー（vice- +
  chancellor、副学長のスピーチの例文）を採用。
- autowash：意味・parts・how・例文が autocorrect のものに
  なっていたコピーを破棄し、正しいコピー（auto- + wash、
  自動洗車機を通った例文）を採用したが、辞書確認で不採用
  としたため最終ファイルには含まれない（上記 DROPS 参照）。
- autocorrect・syndrome：word + note のみの不完全なコピーを
  破棄し、完全なコピーを採用。
- system：両コピーとも閉じ括弧欠落のため、上記「抽出について」
  の通り手動で復旧。

## KEPT（条件付きだが維持する語）

- 動画の 18語すべて：上記「条件付き video 語の維持の理由」参照。
- vice versa（vice video）：上記「辞書で確認した語」参照。
  語源的に vice- の語であることが確認できたため維持。
- hemicircle（hemi video）：Wiktionary に synonym of
  semicircle として収録。条件付き note を維持。
- sync・synchro：短縮形だが辞書収録（上記参照）。parts・note を
  修正して維持。
- demirep：Collins 確認（demi- + rep(utation)、古語）。
  note「古語・文語的で絵にしにくい」を維持。
- demimonde・demilune・demitasse・demisemiquaver・demigod：
  辞書確認済み（上記参照）。専門語・古語である旨の note を維持。
- hemistich・hemitrope・hemiplegia・hemiptera・
  hemimetabolous・hemisection・hemicellulose：辞書確認済み
  （上記参照）。専門語である旨の note を維持。
- hindbrain・hindgut・hindwing：辞書確認済み（上記参照）。
  専門語である旨の note を維持。
- hindleg：通常 hind leg と2語表記することが多い旨の note を維持。
- autorickshaw・autovaccine・autodial・autostart・autostop・
  autosave・autoimmune・autoreply・autotroph：辞書確認済み
  （上記参照）。維持。
- autopsy：aut- + opsy の分解に修正済み。維持。
- step- 全12語：古英語 steop- 由来で意味は一貫して「継-」。
  stepchild・stepdaughter・stepson は意味の先頭が「継子」で
  重なるが、括弧内（義理の子ども／娘／息子）で区別できるため維持。
- demijohn 以外の demi- 語：demigod（demi- + god）・
  demitasse（demi- + tasse）・demilune（demi- + lune）・
  demimonde（demi- + monde）・demirep（demi- + rep）・
  demisemiquaver（demi- + semi- + quaver）はいずれも辞書で
  demi- の語であることが確認できた。

## 意味が近い語の扱い（クイズの衝突）

以下は日本語の意味が区別できるため維持する（Batch 3 と同じ基準）。

- automate（自動化する）vs automation（自動化）：動詞 vs 名詞で
  区別できる。
- autonomy（自治、自律）vs autonomous（自治の、自律的な）：
  名詞 vs 形容詞で区別できる。
- synonym（類義語、同義語）vs synonymous（同義の、密接に
  関連した）：名詞 vs 形容詞で区別できる。
- symmetry（対称、左右対称）vs symmetrical（対称の、釣り合い
  のとれた）：名詞 vs 形容詞で区別できる。
- syndrome（症候群）vs symptom（症状、兆候）：症候群（症状の
  集合）vs 個々の症状で区別できる。
- vice president（副大統領、副社長）vs vice chairman（副議長、
  副会長）vs vice chancellor（副学長、副首相）vs vice admiral
  （海軍中将）vs vice consul（副領事）vs vice principal
  （副校長、教頭）vs vice captain（副キャプテン）：役職が
  異なるため維持（絵の紛らわしさは note に記載）。
- hemisphere（半球）vs hemicircle（半円）：球 vs 円で区別できる。
- demigod（半神半人）vs demitasse（デミタスカップ）：意味が
  全く異なる。
- hindsight（後知恵）vs hindleg（後ろ脚）：意味が全く異なる。
- stepmother・stepfather・stepbrother・stepchild・
  stepdaughter・stepson・stepparent・stepfamily・
  stepgrandmother・stepgrandfather・stepgrandchild：家族関係が
  異なるため維持（絵での識別しにくさは note に記載）。

## 例文について

全 87語の例文が見出し語（または活用形）を含むことをスクリプトで
確認済み。autopsy の例文のみ上記 FIXES で修正。活用形の例文
（hindlegs など）は Batch 3 と同じく自然な英語として維持。
問題なし。

## how: null について

5件のエントリで how が null（syndicate・symposium・
hemitrope・hemicellulose は added、vice versa は video）。
Batch 3 と同じく、データモデル上は how=None を null として
許容し、ビルド時の対応は不要。video の how null は vice versa
の 1件（ラテン語成句のため、日本語の橋渡しが付けにくい）。

## パック数・語数（最終）

- syn: video 3 + added 19 = 22（sympathize 除外）
- auto: video 3 + added 18 = 21（autowash 除外）
- hemi: video 2 + added 7 = 9
- demi: video 2 + added 4 = 6（demijohn 除外）
- vice: video 3 + added 7 = 10
- hind: video 2 + added 5 = 7
- step: video 3 + added 9 = 12
- 合計：**87語**（video 18 + added 69）。既存 1367語と
  合わせて **1454語**（重複なしの場合。ビルド時に総エントリ数
  を確認すること）。
- ピクトグラム：87語分すべて新規（既存ピクトグラムなし）。
- コーパス（最終 87語）：CEFR のみ 8語、NGSL のみ 0語、
  両方 3語、どちらもなし 76語。video 18語：CEFR のみ 5語、
  両方 2語、どちらもなし 11語。
  - CEFR 収録の video 語：symbol（A2）・sympathy（B1）・
    system（A2）・automatic（A2）・vice president（B1）・
    stepmother（B2）・stepfather（B2）。うち symbol・system は
    NGSL にも収録（2167位・179位）。
  - CEFR 収録の added 語：synonym（B2）・symphony（A2）・
    syndrome（B1）。うち symptom（B1）は NGSL にも収録（2071位）。

## パックのメタ情報（案・ビルド時に確認）

- id: grade2-syn, grade2-auto, grade2-hemi, grade2-demi,
  grade2-vice, grade2-hind, grade2-step
  （既存の pre2plus- 命名に準じた案。Batch 4 Run 1 の命名と合わせること）
- label: syn-/sym-, auto-, hemi-, demi-, vice-, hind-, step-
- meaning: 共に／一緒に / 自分で／自動的に / 半分（ギリシャ語系）
  / 半分（ラテン語・フランス語系）/ 代理の／副- / 後ろの／後に / 継-
- statement: 「syn- は「共に／一緒に」という意味です。」等
  （上記 meaning と同じ形。hemi- と demi- はどちらも「半分」
  のため、statement ではギリシャ語系／ラテン語・フランス語系
  の区別を入れること）
- picto: prefix-grade2-syn 等（接頭辞パックと同じ命名）
- kind: 'prefix'
- stars: なし（v1.6.0 で星システム全面廃止のため）
- next チェーン：Batch 4 Run 1（in-・dia-・epi-・para-・meta-・
  ana-・apo-）の末尾（apo）に接続し、syn → auto → hemi →
  demi → vice → hind → step → null とする（ビルド時に Run 1 の
  チェーンを確認すること）
- picto 命名の注意：vice president・vice chairman・vice versa・
  vice admiral・vice principal・vice chancellor・vice consul・
  vice captain はスペースを含む見出し語。既存 data.json に
  スペースを含む見出し語はなく、picto ファイル名の規則
  （スペース除去かハイフンか）はビルド時に決めること。

## 検証できなかった点

- video 18語の英検2級レベル：CEFR-J・NGSL では確認できない
  （CEFR-J は英検の級と対応しない）。Batch 3 と同じく、実在・
  分解の透明性・基部の基本語性だけを辞書で確認し、級の再確認は
  将来の動画制作時に行う。note の「条件付き」を hemisphere
  以外の 17語に残した。
- 追加語のうち CEFR-J・NGSL ともに未収録の 76語：辞書
  （Cambridge・Oxford・Merriam-Webster・Etymonline・
  Dictionary.com・Collins・Wordsmyth）で実在・意味・分解を
  確認したのは、判断に影響する語（上記「辞書で確認した語」
  の一覧）と分解チェックで引っかかった語で、残りの一般語・
  透明な複合語は構造チェック（分解の組み立て・例文の含有・
  意味重複）と既知の語形で確認した。個々の辞書ページを全語に
  ついて開いてはいない。
- autowash の不採用判断：主要辞書 5種と Wiktionary の検索で
  見出し語を確認できなかった。ビジネス名・施設名としては
  "auto wash"（2語）が一般的。もし後日辞書収録が確認されれば
  復活を検討してよい。
- hemicircle の辞書収録：Merriam-Webster・Cambridge・Oxford・
  Dictionary.com の見出し語としては確認できず、Wiktionary の
  "Synonym of semicircle" と Wikipedia の曖昧さ回避ページでの
  言及のみ。実在はするが頻度は低いため、video の条件付き note
  を維持した。
