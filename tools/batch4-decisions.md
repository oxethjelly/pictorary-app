# Batch 4 決定事項（2級接頭辞 18パック・v1.8.0）

検証はランごとに3本のサブエージェントが実施し、成果物は
`tools/batch4-run1-clean.json`（4A）・`tools/batch4-run2-clean.json`（4B）・
`tools/batch4-run3-clean.json`（4C）。
各ランの詳細（DROPS / FIXES / KEPT の全件）は
`tools/batch4-run1-decisions.md`・`tools/batch4-run2-decisions.md`・
`tools/batch4-run3-decisions.md` を参照。本書はビルド時の統合記録。
抽出元は `gemini-grade2-prefix-run1/2/3-pymupdf.txt`。
ブリーフは `gemini-brief-grade2-prefix-run1/2/3.md`。
data.json の既存 69パック（1367語）は変更しない。

## 検証結果（生データ 285語：video 51 + added 234）

- 4A：生 103語（video 21 + added 82）→ 最終 96語。
  PDF 抽出テキストが大きく乱れており、エントリ単位で抽出・2コピー照合。
  途切れたエントリ 4件をもう一方のコピーから復旧。2エントリの
  フィールド混入コピー（epiphany／epitome、paralegal／parallel）
  は重複キー検出＋自己整合性スコアで棄却・復旧。dia- video への
  in- 語の誤帰属（inadequate・inefficient）を parts 由来の接頭辞で
  正した。
- 4B：生 90語（video 18 + added 72、autonomy-free は確認表で除外済み
  のため検証対象外）→ 最終 87語。17語で 2コピー照合による復旧
  （汚染コピー 5件、片コピー不完全 2件、片コピー途切れ 7件、system は
  両コピーとも閉じ括弧欠落のため手動復旧）。
- 4C：生 92語（video 12 + added 80）→ 最終 69語。
  `expand_more` による切断、位置情報による接頭辞・section 判定の
  信用不能（15語で判定が割れた）のため、エントリ単位パース→単語で
  重複マージ→接頭辞は parts から判定→video/added は確認表の video
  リストで判定。centurion は両コピーとも例文の後で切断され note が
  欠落したが、両コピー同一内容のため逐語で復元（Batch 3 の persuade
  と同じ型）。
- 既存 data.json（1367語）との重複：4A 1語（apologize）、4B 1語
  （sympathize）、4C 8語（cent- のみ）→ すべて DROP。
- パック間の重複：なし。ラン内の video/added 重複：4A 4語
  （diameter・epicenter・apologize・apostle、video を残し統合。
  apologize は既存重複で全体 DROP）→ すべて解消。
- コーパス（最終 252語）：4A CEFR 27語・NGSL 8語・両方 6語・
  どちらもなし 67語。4B CEFR 11語・NGSL 3語・両方 3語・
  どちらもなし 76語。4C CEFR 2語・NGSL 1語・両方 1語・
  どちらもなし 67語。
- ピクトグラム（最終 252語）：いずれも既存ピクトグラムなしのため
  全て新規（252語分＋接頭辞サムネイル 18個＝270個）。

## 動画の語（最終）

- in-: **impossible・invisible・irregular**
- dia-: **diagram・dialogue・diameter**
- epi-: **epicenter・epidemic・episode**
- para-: **parachute・paragraph・parallel**
- meta-: **metabolism・metamorphosis・metaphor**
- ana-: **analysis・analyze・anatomy**
- apo-: **apology・apostle**（2語のみ。apologize は既存重複で DROP）
- syn: **symbol・sympathy・system**
- auto: **automatic・automobile・autograph**
- hemi: **hemisphere・hemicircle**（2語のみ）
- demi: **demigod・demitasse**（2語のみ）
- vice: **vice president・vice chairman・vice versa**
- hind: **hindsight・hindleg**（2語のみ）
- step: **stepmother・stepfather・stepbrother**
- cent-: **centenarian**（1語のみ。下記「cent- video 1語への昇格」参照）
- deca-: **decade・decathlon・decagon**
- penta-: **pentagon・pentathlon・pentagram**
- quadri-: **quadrilateral・quadruped・quadruple**

## cent- video 1語への昇格（ビルドコーディネーター判断）

- Gemini 選定の cent- video 3語（centipede・centennial・centurion）は
  すべて既存 3級 cent パックと重複したため DROP。原因はブリーフが
  Gemini に 3級の動画3語（century・centimeter・percent）との重複回避
  しか指示せず、他の12語を知らなかったため。
- 4C 検証の昇格候補 **centenarian「100歳以上の人」**（分解透明：
  centenari- + -an、具体的な人物で絵にしやすい、例文も自然）を
  added から video へ昇格する。Batch 2 の前例（-ance distance→
  importance、-ity city→electricity、-ery library/factory→
  gallery/pottery の video 差し替え）と同じく、コーディネーターが
  video/added の入れ替えを決める。
- centenarian は CEFR-J・NGSL 未収録の専門寄りの語のため、video 語
  として条件付き note を追加する（「2級 cent- の video 語は Gemini
  選定の3語がすべて既存3級 cent パックと重複したため、added から昇格。
  条件付き：2級レベル確認は要再照合。残り2語は動画制作時に決定。」）。
  残り2語は動画制作時に決定する。
- centime（フランスの通貨単位）は video 昇格を見送った。外国通貨の
  固有名詞的単位で 2級の動画語としては弱いため added のままとする。
- video 0語のパックは作らない（前例なし）。アプリ側は video 0語でも
  壊れない（クイズは全単語から出題、video はバッジ表示のみ）が、
  動画制作の起点として video 1語を残す。

## video 語の食い違い（4C・任務文／state ファイル vs 抽出元）

- 任務文と state ファイルの 4C 完了記述は video 12語を「decade・
  **decimal**・decathlon」「quadrilateral・quadruple・**quadrant**」と
  しているが、**抽出元 txt には decimal と quadrant は0回出現しない**。
- 実際の Gemini 出力（JSON 本体と確認表の両方で一致）：deca- video は
  **decade・decathlon・decagon**、quadri- video は
  **quadrilateral・quadruped・quadruple**。clean JSON・本書は実際の
  PDF 内容を採用する。**state ファイルの 4C 記述は修正が必要**
  （decimal・quadrant はこのランには存在しない）。

## 条件付き video 語の扱い

Batch 1・2・3 と同じ扱い：実在し、分解が透明で、基部が基本語なら
アプリには採用し、note に条件付きの旨を残す。級の再確認は将来の
動画制作時に行う。

- 4A 条件付き video 9語：invisible（CEFR-J B2）・epidemic（Oxford 5000
  B2）・parallel（Oxford 5000 B2・NGSL B2）・metaphor（CEFR-J B2）は
  CEFR-J／Oxford 5000 照合で新たに判明（Gemini の確認表は「in-・dia-・
  para- は条件付きなし」としていたが訂正）。epicenter・metabolism・
  metamorphosis・anatomy・apostle は Gemini の条件付き注記を維持。
  いずれも辞書で直接確認済み。
- 4A 条件付きでない video 語の級確認済み：impossible A2、irregular・
  diagram・diameter・parachute・analysis・apology B1、episode A2、
  paragraph A1、dialogue Oxford 3000 A1（CEFR-J・NGSL は米綴り dialog
  で A1）、analyze Oxford 3000 B1・NGSL B1。
- 4B 条件付き video 17語（hemisphere を除く全語）：syn・auto 各3語は
  Gemini のエントリに条件付き note がなかったため、確認表の文言で
  note を追加。CEFR-J で確認できたのは symbol A2・sympathy B1・
  system A2・automatic A2・vice president B1・stepmother B2・
  stepfather B2 の7語のみ。残りは CEFR-J 未収録のため note の条件付き
  を残す。
- 4C 条件付き video 9語（centenarian を含む）：CEFR-J で確認できた
  のは decade B2（NGSL B1・rank 1130）と pentagon B2 の2語のみで、
  2級≒B1より上のレベルだが採用し、級の再確認は将来の動画制作時に
  行う。残り7語は CEFR-J・NGSL 未収録。
- vice versa は維持：Etymonline 確認で、vice はラテン語 vicis
  「変化・交代」の奪格で、vice-「代理の・副-」と同根。「副-」とは
  意味がズレるが語源的に vice- の語であることは確かで、2級頻出の
  成句でもあるため video に残す。Batch 3 の isolate（iso- と無関係）
  とは異なり、語源的に vice- を含む。
- hemicircle は維持：Wiktionary に semicircle の同義語として収録。
  semicircle が主流だが実在し分解も透明。条件付き note を維持。

## DROPS（除外する語・34語）

### 4A（7語）

- apologize（apo- video）：data.json の pack `suf-ize` に既存
  （「謝る」）。apo- の video は apology・apostle の2語になる。
- epic（epi- added）：epi- の語ではない。ギリシャ語 epikos ＜
  epos「言葉」＋ -ikos。
- diurnal（dia- added）：dia- の語ではない。ラテン語 diurnalis ＜
  dies「日」。
- anemia（ana- added）：ana- ではなく否定の an- 由来。ギリシャ語
  anaimia「血がないこと」＜ an-「ない」＋ haima「血」。
- anesthesia（ana- added）：否定の an- 由来。ギリシャ語
  anaisthēsia ＜ an-「ない」＋ aisthēsis「感覚」。
- anarchy（ana- added）：否定の an- 由来。ギリシャ語 anarkhia
  「指導者の不在」＜ an-「ない」＋ arkhos「支配者」。
- apathy（apo- added）：apo- ではなく否定の a- 由来。ギリシャ語
  apatheia ＜ a-「ない」＋ pathos「感情」。

### 4B（4語）

- autonomy-free（auto added・検証対象外）：確認表で除外済み。
  Gemini 自身が「一般的な辞書語として不採用（除外対象）」と明記。
- demijohn（demi added）：demi- の語ではない。フランス語
  dame-jeanne「Lady Jane」の民間語源による変形。
- sympathize（syn added）：data.json の suf-ize に既存。
- autowash（auto added）：主要辞書に見出し語なし。「auto wash」は
  2語の施設名としてのみ存在。

### 4C（23語）

- 既存 3級 cent パックとの重複 8語：centipede・centennial・
  centurion（video 3語すべて）・centigrade・centuple・bicentennial・
  centigram・centiliter。
- centum：英語の代表的意味は言語学の形容詞「ケントゥム語群の」。
  「100」はラテン語の意味で、英語の単語帳の意味としては誤解を招く。
- centifold：辞書に裏付けなし。Wiktionary 404。
- centuple-fold：辞書の見出し語ではない造語的複合語。
- centigramme：centigram の英綴り重複。
- decametre・decalitre・decagramme：いずれも英綴り重複。
- decarchy-rule：辞書の見出し語ではない二語句。
- decatyl：辞書に一切なし、捏造疑い。
- decad：decade の古語形。
- pentapody：pentameter と意味完全重複。
- pentacost：Pentecost の綴り誤り、かつ penta- の語ではない
  （pentekoste「50番目」由来）。
- pentasphere：辞書になし。
- pentagonal-prism：二語の術語。
- quadrienniality：辞書になし。

## FIXES（修正する語 — すべて clean JSON に適用済み。centenarian の昇格のみビルド時に適用）

詳細は各ランの decisions 文書を参照。要点のみ：

- 意味：diapason「音階」→「基準音」（Etymonline・OED）、
  pentacle「五芒星形」→「五芒星の護符」（pentagram と区別）、
  pentaglot「五か国語辞典」→「五か国語の本」。
- 見出し語：centurion-ship → centurionship（Lewis & Short 確認）。
- parts：接尾辞 part の欠落を補い組み立てられる形にした語多数
  （4A 33語：impossible・invisible・irregular・metabolism・
  metamorphosis・apology ほか。4B 20語：synchronize・automation・
  autopsy（aut- + opsy、o の脱落）ほか。4C 26件：decade→dec- + -ade、
  quadruple→quadru- + -ple、quadriplegic→quadri- + pleg + -ic ほか。
  母音脱落語は dec-／pent-／quadru- の結合形に修正）。
- 例文：metaphor の is 重複を修復（"\"Life is a journey\" is a common
  metaphor."）、autopsy の目的語欠落を修復、quadriliteral の綴り誤り
  を修正、pentaglot の例文を pentaglot Bible に修正。PDF 抽出の
  行つなぎ空白落ちを修復。
- note：条件付き video 語への注記追加（4A 4語・4B syn/auto video 6語）、
  synchro に「synchronized swimming の短縮形」を追加、diapason・
  diatribe・diocesan の不確か注記を辞書確認済みに更新。
- how の正規化：文字列 "null" → JSON null（4B 5件）。

## KEPT（条件付きだが維持する語）

詳細は各ランの decisions 文書を参照。要点のみ：

- 条件付き video 語（4A 9語、4B 17語、4C 9語＋centenarian）：
  上記「条件付き video 語の扱い」参照。
- 分解が不確かとされた語の決着（4A）：diapason・diatribe・diocesan は
  dia- の語であることを辞書で確認済み（維持）。残り6語は DROP（上記）。
- 抽象・語源的分解の語：parallel（para- + allel、a の重なり）、
  diocesan（dia- + oik、dioikēsis 由来）、episode（epi- + sode、
  真の形は epi- + eis- + hodos）、apostle（apo- + stle、連結の -o-
  を省略した表示）、dioptic・diuretic（dia- は母音の前で di- になる）。
- 意味が近いが区別できる語：metabolism／metabolic、analysis／
  analyze、autonomy／autonomous、symmetry／symmetrical、vice- の
  役職群（vice president／vice chairman／vice chancellor ほか役職で
  区別）、centenarian／centenarianism、pentagram／pentacle
  （図形／物体）。
- 短縮形だが辞書収録：sync（synchronize の短縮形）、synchro
  （synchronized swimming の短縮形）。
- 専門語・古語だが辞書確認済み：hemicellulose・hemiplegia・
  demimonde・demitasse・centumvir・centifolious・tercentenary ほか。
- 単一 parts のまま残した語（4C 2語）：centenier（[cent] のみ）、
  pentacle（[penta-] のみ）。分解は不確かで note に記録。既存
  data.json にも cent・extra の2件が単一 parts で存在するため、
  注記つきで許容する。

## 意味が近い語の扱い（クイズの衝突）

Batch 3 と同じく、意味が完全重複する語は落とし、日本語の意味が区別
できる語は維持する。パック間の同一意味はクイズがパック内出題のため
対応不要（tercentenary と既存 cent パックの tricentennial など）。

## 例文について

- 活用形・複数形の例文は、Batch 3 と同じく自然な英語の例文として
  維持し、修正しない（例：quadruple の "Sales quadrupled this year."、
  metamorphose の "Tadpoles metamorphose into frogs."）。
- 新規作成・大幅修正した例文 3件（metaphor・autopsy・pentaglot）は
  辞書の用例からの引用ではなく原文の修復である。動画制作時に台本側と
  突き合わせること。

## how: null について

4A 4件（diapason・diatribe・diocesan・episode）、4B 5件
（syndicate・symposium・hemitrope・hemicellulose・vice versa）、
4C 1件（centillion）の計 10件。Batch 3 と同じく、データモデル上は
how=None を null として許容し、ビルド時の対応は不要。

## スペースを含む見出し語の picto 命名（ビルド時決定）

- vice- パックの 8語（vice president・vice chairman・vice versa・
  vice admiral・vice principal・vice chancellor・vice consul・
  vice captain）はスペースを含む見出し語。既存 data.json に前例なし。
- 決定：picto フィールドはスペースをハイフンに置換する
  （例：`vice-president.png`）。見出し語（word）自体はスペースつきの
  まま。verify_data.py は picto ファイルの存在だけを確認するため、
  この命名で通る。app.js は `w.picto` を使うため表示に影響なし。

## パック数・語数（最終）

- in-: video 3 + added 20 = 23
- dia-: video 3 + added 19 = 22
- epi-: video 3 + added 8 = 11
- para-: video 3 + added 10 = 13
- meta-: video 3 + added 9 = 12
- ana-: video 3 + added 5 = 8
- apo-: video 2 + added 5 = 7
- syn: video 3 + added 19 = 22
- auto: video 3 + added 18 = 21
- hemi: video 2 + added 7 = 9
- demi: video 2 + added 4 = 6
- vice: video 3 + added 7 = 10
- hind: video 2 + added 5 = 7
- step: video 3 + added 9 = 12
- cent-: video 1 + added 10 = 11（centenarian を added から昇格）
- deca-: video 3 + added 14 = 17
- penta-: video 3 + added 16 = 19
- quadri-: video 3 + added 19 = 22
- 合計：**252語**（video 48 + added 204）。既存 1367語と合わせて
  **1619語**。
- ピクトグラム：252語分＋接頭辞サムネイル 18個＝270個
  （最終 252語はいずれも既存ピクトグラムなしのため全て新規）。
  cent- のサムネイルは既存 prefix-cent.png（3級用）とは別に
  新規作成する（prefix-grade2-cent）。

## パックのメタ情報

- id: grade2-in, grade2-dia, grade2-epi, grade2-para, grade2-meta,
  grade2-ana, grade2-apo, grade2-syn, grade2-auto, grade2-hemi,
  grade2-demi, grade2-vice, grade2-hind, grade2-step, grade2-cent,
  grade2-deca, grade2-penta, grade2-quadri
  （4B・4C 両案のうち grade2- を採用。pre2-／pre2plus- の命名に準拠）
- label: in-, dia-, epi-, para-, meta-, ana-, apo-, syn-/sym-, auto-,
  hemi-, demi-, vice-, hind-, step-, cent-, deca-, penta-, quadri-
  （syn のみ syn-/sym- と2綴り併記。brief で1つの接頭辞と明記され、
  sym- も正規の綴りのため。in-族は in- を代表形とし、im-／il-／ir-
  は parts の表示で学ぶ）
- meaning: 〜でない / 横切って／通して / 上に／〜の上に / そばに／
  並んで / 超えて／後に／変化 / 上に／再び／逆に / 離れて／〜から /
  共に／一緒に / 自分で／自動的に / 半分 / 半分 / 代理の／副- /
  後ろの／後に / 継- / 100 / 10 / 5 / 4
- statement: 「in- は「〜でない」という意味です。」等
  （上記 meaning と同じ形）
- picto: prefix-grade2-in 等（接頭辞パックと同じ命名）
- kind: 'prefix'
- stars: なし（v1.6.0 で星システム全面廃止のため、付けない）
- next チェーン：grade2-in → grade2-dia → grade2-epi → grade2-para →
  grade2-meta → grade2-ana → grade2-apo → grade2-syn → grade2-auto →
  grade2-hemi → grade2-demi → grade2-vice → grade2-hind → grade2-step →
  grade2-cent → grade2-deca → grade2-penta → grade2-quadri → null
  （pre2plus-photo の next（現在 null）は変更しない。grade2 チェーンは
  pre2plus チェーンとは別の独立チェーン。3級チェーンの末尾 up の next
  も変更しない）
