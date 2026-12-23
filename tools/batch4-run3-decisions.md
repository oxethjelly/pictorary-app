# Batch 4 決定事項（2級接頭辞 4パック・Run 4C）

対象：cent-・deca-・penta-・quadri-。
抽出元：`gemini-grade2-prefix-run3-pymupdf.txt`（PDF 13pp、44,238字）
（ブリーフ：`gemini-brief-grade2-prefix-run3.md`、
state ファイル `expansion-driver-state.md` の 4C 完了記述も参照）。
抽出はエントリ単位のパース＋複数コピーのマージで行った
（下記「抽出について」を参照）。
data.json は変更していない。

## 抽出について（PDF 抽出のアーティファクト）

- 抽出元テキストには `"word"` が 184件（92語×2コピー）、
  8個の `{"prefix": ...}` オブジェクト（4接頭辞×2コピー）が
  含まれる。
- PyMuPDF 抽出では video/added 配列がコピー間で入り組むため、
  **位置情報による接頭辞・section 判定は信用できない**。
  15語で位置による (prefix, section) 判定が2通りに割れた
  （例：cent- added 後半9語が deca- video とも判定される）。
  対策：**エントリ単位でパース→単語で重複マージ（完全な方を
  優先）→接頭辞は parts フィールドから判定
  （bicentennial・tercentenary→cent、quadricentennial→
  quadri）→video/added は確認表の video リストで判定**。
- `expand_more` による切断：centurion は両コピーとも例文の後で
  切断され note が欠落したが、両コピー同一内容のため逐語で
  復元した（Batch 3 の persuade と同じ型）。
  復元内容：意味「百人隊長」、parts cent(100)＋-urion(役職)、
  how「100人の長」→「百人隊長」、
  例文 "The Roman centurion gave the order."／
  「ローマの百人隊長が命令を出した。」、
  note「条件付き：2級レベル確認は要再照合」。
- 片コピーのみパース失敗し、もう片方で復元できた語：
  centiliter、decapod、pentagonal、quadriphonic、decade。
  decagonal の第1コピーは `"gonal",\n足` と破損していたが
  第2コピーで復元。
- 正規化：空白類を単一スペースに圧縮、漢字・かな同士の間の
  空白を除去。全92語のエントリに欠損フィールドなし
  （completeness 監査済み）。
- 抽出結果：各接頭辞 video 3語＋added 20語＝92語。
  確認表の added 20語／接頭辞とも一致。

## video 語の食い違い（任務文・state ファイル vs 抽出元）

- 任務文と state ファイルの 4C 完了記述は video 12語を
  「decade・**decimal**・decathlon」「quadrilateral・
  quadruple・**quadrant**」としているが、**抽出元 txt には
  `decimal` と `quadrant` は0回出現しない**。
- 実際の Gemini 出力（JSON 本体と確認表の両方で一致）：
  deca- video は **decade・decathlon・decagon**、
  quadri- video は **quadrilateral・quadruped・quadruple**。
  cent- は centipede・centennial・centurion、penta- は
  pentagon・pentathlon・pentagram（任務文どおり）。
- 本決定文書と clean JSON は実際の PDF 内容
  （decagon・quadruped）を採用。**state ファイルの 4C 記述は
  修正が必要**（decimal・quadrant はこのランには存在しない）。

## 検証結果（生データ 92語：video 12 + added 80）

- 構造チェック：parts の組み立て不一致（下記 FIXES で解消）、
  例文の綴り誤り1件（quadriliteral）、意味の修正2件
  （pentacle・pentaglot）。
- 既存 data.json（69パック・1367語）との重複：**8語**
  （cent- のみ、3級 cent パックと重複）。
- ラン内の video/added 重複：なし。内部重複：なし。
- コーパス（最終 69語）：CEFR 2語、NGSL 1語、両方 1語、
  どちらもなし 67語。
- ピクトグラム：最終 69語はいずれも既存ピクトグラムなし
  （data.json の picto フィールドと assets/pictos/ で確認）
  のため全て新規。既存ピクトグラムとヒットした8語は
  重複8語と完全一致（ドロップ済み）。

## 動画の語（最終）

- cent-: **なし（0語）**。video 3語（centipede・centennial・
  centurion）はすべて既存 3級 cent パックと重複のためドロップ
  （下記 DROPS 参照）。**2級 cent- パックは video 0語になる**。
  added からの昇格候補は centenarian（下記
  「cent- video 0語の問題」参照）。最終判断は
  ビルドコーディネーターへ。
- deca-: **decade・decathlon・decagon**（変更なし。
  任務文の decimal は抽出元に存在しない）
- penta-: **pentagon・pentathlon・pentagram**（変更なし）
- quadri-: **quadrilateral・quadruped・quadruple**（変更なし。
  任務文の quadrant は抽出元に存在しない）

## cent- video 0語の問題（要判断）

- 原因：ブリーフは Gemini に「3級の動画の3語（century・
  centimeter・percent）と重複しない語を選んでください」と
  だけ指示したため、Gemini は 3級 cent パックの他の12語
  （centipede・centennial・centigrade・centigram・
  centiliter・centurion・percentage・percentile・
  bicentennial・tricentennial・centuple）を知らず、8語が
  重複した。
- 昇格候補：**centenarian「100歳以上の人」**（分解透明：
  centenari- + -an、具体的な人物で絵にしやすい、例文も自然）。
  ただし video 語は本来「2級レベルの基本語」が望ましく、
  centenarian は CEFR-J・NGSL 未収録の専門寄りの語。
  昇格させるか、0語のままにするかはビルドコーディネーターの
  判断に委ねる。
- ビルド時の注意：video 配列が空のパックがビルドを壊さないか
  確認すること（Batch 3 では peri- が video 2語だったが、
  0語は前例なし）。

## video 9語の条件付きについて（再確認済み）

Gemini 選定の video 9語（cent- 0語を除く）はすべて
「条件付き」（辞書での2級レベル確認が取れていない旨の注記）。
CEFR-J で確認できたのは 2語（decade B2・pentagon B2。
2級≒B1より上のレベル）。decade は NGSL B1
（rank 1130）にも収録。残り7語（decathlon・decagon・
pentathlon・pentagram・quadrilateral・quadruped・
quadruple）は CEFR-J・NGSL ともに未収録。
Batch 3 と同じ扱い：実在し分解が透明で基部が基本語
（または透明な語根）のものはアプリに採用し、note の
条件付きを残す。級の再確認は将来の動画制作時に行う。
辞書での確認結果（1語ずつ）：
- decade：Dictionary.com の語源 deca- + -ade、Wiktionary の
  表層分析 dec- + -ade。CEFR-J B2／NGSL B1（rank 1130）。
- decathlon：Merriam-Webster／Oxford「10種競技」。
  deca- + athlon（ギリシャ語 athlon「競技」）。
- decagon：Merriam-Webster／Oxford「十角形」。
  deca- + gon（角）。
- pentagon：Merriam-Webster／Oxford「五角形」。
  CEFR-J B2。
- pentathlon：Merriam-Webster／Oxford「五種競技」。
- pentagram：Merriam-Webster／Oxford「五芒星」。
- quadrilateral：Merriam-Webster／Oxford「四角形」。
- quadruped：Merriam-Webster／Oxford「四足動物」。
- quadruple：ラテン語 quadruplus 由来（quadru- + -ple）。
- （cent- video 3語はドロップ済みだが、実在と分解は確認済み：
  centipede＝centi- + ped、centennial＝cent- + enni + -al、
  centurion＝cent- + -urion）

## DROPS（除外する語・23語）

### 既存 3級 cent パックとの重複（8語）

- centipede（cent- video）：既存「ムカデ」と同一。
- centennial（cent- video）：既存「100周年」vs 新「100年記念」。
  日本語が区別できるように見えるが、同じ100周年を指す同一の語。
- centurion（cent- video）：既存「百人隊長」と同一。
- centigrade（cent- added）：既存「摂氏の」vs 新「摂氏」。
  同一語の品詞違いにすぎない。
- centuple（cent- added）：既存「100倍の」（形容詞）vs 新
  「100倍にする」（動詞）。同一見出し語の別義重複。動詞用法は
  Collins／Webster で確認できるが、見出し語の重複として落とす。
- bicentennial（cent- added）：既存「200周年」vs 新「200年祭」。
  同一の語。
- centigram（cent- added）：既存「センチグラム」と同一。
- centiliter（cent- added）：既存「センチリットル」と同一。

### その他のドロップ（15語）

- centum（cent- added）：英語の代表的意味は言語学の形容詞
  「ケントゥム語群の」（Collins／Dictionary.com／Wiktionary
  確認）。「100」はラテン語の意味で、英語の単語帳の意味と
  しては誤解を招く。
- centifold（cent- added）：辞書に裏付けなし。Wiktionary に
  項目なし（404）、Merriam-Webster／Collins／Oxford でも確認
  できず。centuple（既存重複）と意味も重なる。
- centuple-fold（cent- added）：辞書の見出し語ではない。
  「centuple fold」は詩の中で二語として現れるのみ。
  centifold・centuple と実質重複。
- centigramme（cent- added）：centigram のイギリス綴り
  （gramme＝gram の英綴り）。同じパック内の centigram と
  同一語の綴り違い。centigram 自体も既存重複でドロップ済み。
- decametre（deca- added）：decameter のイギリス綴り。
  同じパック内で意味も同一。
- decalitre（deca- added）：decaliter のイギリス綴り。同上。
- decagramme（deca- added）：decagram のイギリス綴り。同上。
- decarchy-rule（deca- added）：辞書の見出し語ではない二語句。
  decarchy とも重複。Gemini 自身も note で「まれな専門語で
  分解が不確か」。
- decatyl（deca- added）：辞書に一切の裏付けなし。検索結果は
  dactyl（指・音節）のみ。Gemini 自身も note で「まれな専門語で
  分解が不確か」。捏造の疑いが強い。
- decad（deca- added）：Wiktionary で decade の古語形
  （archaic form）と確認。同じパックの video 語 decade と
  同一語の異形。
- pentapody（penta- added）：「五歩格」が pentameter「五歩格」と
  日本語の意味が完全重複。pentameter を残す。
- pentacost（penta- added）：綴り誤り。正しくは Pentecost。
  さらに Pentecost はギリシャ語 pentekoste「50番目」
  （pentekonta「50」）由来で、penta-「5」の語ではない
  （Etymonline）。綴りも語源も penta- パックに合わない。
- pentasphere（penta- added）：辞書にない。5次元球面の標準用語は
  hypersphere／glome。「pentasphere」はニューエイジ系
  クリスタル商品名のみ。
- pentagonal-prism（penta- added）：二語の術語
  （pentagonal prism）で単独見出し語にならない。ハイフンつなぎの
  見出し語はパックのモデルに合わない。
- quadrienniality（quadri- added）：辞書にない。標準語は
  quadrennial（形容詞）／quadrennium（4年間の名詞）。
  確認表でも「分解が不確かな語」として挙げられている。

## FIXES（修正する語）

### 見出し語の修正

- centurion-ship → **centurionship**（cent- added）：
  Lewis & Short で "the office of a centurion, centurionship"
  と確認。例文も "centurionship" を使用。parts を centurion
  （百人隊長）+ -ship（地位・職）に、how を「百人隊長であること」
  →「百人隊長の地位」に修正。

### parts の修正（分解が語を組み立てられる形に）

Batch 3 の pervading と同じ原則：parts の t を連結すると
見出し語になる形に修正。母音の脱落がある語は、母音前で
使われる結合形（dec-／pent-／quadru-）に修正。

- centenarianism：[cent] → centenarian（100歳の人）+
  -ism（状態）。how は null → 「100歳の人の状態」→
  「100歳長寿」（Wiktionary 由来の定義「the state of being
  100 years old」に基づく）。
- centime：[cent] → cent-（100）+ -ime（100分の1の単位）。
- centavo：[cent] → cent-（100）+ -avo（100分の1の単位）。
  意味は修正しない（日本語 Wikipedia の記事名は「センターボ」で
  Gemini の表記が標準）。
- centimo：[cent] → cent-（100）+ -imo（100分の1の単位）。
- centenarian：[cent, enni] → centenari-（100年）+ -an（人）。
  cent + enni では centenarian が組み立てられない。
- tercentenary：[ter-, cent] → ter-（3）+ centenary（100年）。
  ter + cent では tercentenary が組み立てられない。
- centifolious：[centi-, foli] → centi-（100）+ foli（葉）+
  -ous（〜の）。
- decade（deca- video）：[deca-] → dec-（10）+ -ade（組）。
  Dictionary.com の語源 "deca- + -ade"、Wiktionary の表層分析
  dec- + -ade に基づく。how は変更なし。
- decennial：[dec-, enni] → dec-（10）+ enni（年）+ -al（〜の）。
- decapetalous：[deca-, petal] → deca-（10）+ petal（花弁）+
  -ous（〜の）。
- decathlon（deca- video）：[deca-, athlon] → dec-（10）+
  athlon（競技）。deca + athlon では "decaathlon" になってしまう
  （母音の脱落）。
- decarchy：[deca-, archy] → dec-（10）+ archy（支配）。同上。
- pentad：[penta-, -ad] → pent-（5）+ -ad（組）。penta + ad では
  "pentaad" になってしまう。
- pentaphyllous：[penta-, phyll] → penta-（5）+ phyll（葉）+
  -ous（〜の）。
- pentamerous：[penta-, mer] → penta-（5）+ mer（部分）+
  -ous（〜の）。
- pentathlon（penta- video）：[penta-, athlon] → pent-（5）+
  athlon（競技）。
- pentathlete：[penta-, athlete] → pent-（5）+ athlete（競技者）。
- pentoxide：[penta-, oxide] → pent-（5）+ oxide（酸化物）。
- pentarchy：[penta-, archy] → pent-（5）+ archy（支配）。
- quadruple（quadri- video）：[quadri-] → quadru-（4）+
  -ple（倍）。ラテン語 quadruplus 由来。
- quadruped（quadri- video）：[quadri-, ped] → quadru-（4）+
  ped（足）。quadri + ped では "quadriped" になってしまう。
- quadriplegic：[quadri-] → quadri-（4）+ pleg（まひ）+
  -ic（〜の）。Etymonline：quadriplegia＝quadri- + -plegia、
  ギリシャ語 plege「打撃」由来。how は null → 「四肢のまひ」
  →「四肢麻痺の人」。note「分解・語根の扱いが要確認」は解消済み
  のため空に。
- quadrille：[quadri-] → quadr-（4・四角）+ -ille（小さい）。
  Etymonline：フランス語 quadrille ← スペイン語 cuadrilla ←
  ラテン語 quadrum「四角」← quattuor「4」。how は null →
  「小さな四角（4人の組）」→「カドリーユ」。note を語源連鎖の
  記録に更新。
- quadripartite：[quadri-, part] → quadri-（4）+ part（部分）+
  -ite（〜の）。
- quadrivium：[quadri-, via] → quadri-（4）+ vium（道）。
  quadri + via では "quadrivia" になってしまう。
- quadrumanous：[quadru-, manus] → quadru-（4）+ man（手）+
  -ous（〜の）。quadru + manus + ous では "quadrumanusous"
  になってしまう。
- quadruplet：[quadru-] → quadru-（4）+ -plet（組の1人）。
- quadrillion：[quadri-] → quadr-（4）+ -illion（大きな数）。
  quadri + illion では "quadriillion" になってしまう。
  how は null → 「4番目の-illion」→「10の15乗」。
- quadriennial：[quadri-, enni] → quadri-（4）+ enni（年）+
  -al（〜の）。

### 意味・how・例文・note の修正

- pentacle：意味「五芒星形」→「五芒星の護符」。pentagram
  「五芒星」（図形そのもの）と区別するため。現代用法では
  pentacle は円に囲まれた星または護符・物体、pentagram は
  図形そのもの。例文のペンダントとも整合。how「5つの頂点」
  →「五芒星形」を「5つの頂点をもつ」→「五芒星の護符」に修正。
  例文の和訳も「そのペンダントは五芒星の護符だった。」に修正。
  note に語源の不確かさ（古フランス語 pentacol 由来説、
  penta- との結びつきは不透明）を追記。
- pentaglot：意味「五か国語辞典」→「五か国語の本」
  （Encyclopedia.com／faqs.org：名詞は "a book or other work
  written in five languages"）。how「5つの言語」→
  「五か国語辞典」を「5つの言語」→「五か国語の本」に修正。
  例文も "She consulted a pentaglot dictionary."／
  「彼女は五か国語辞典を引いた。」→ "They published a
  pentaglot Bible."／「彼らは五か国語の聖書を出版した。」に修正
  （pentaglot Bible は定番の用法）。
- quadriliteral：例文の綴り誤り "quadrililteral" →
  "quadriliteral" に修正（見出し語は正しい綴り）。
- centenier：note を「分解はやや不確か（地域・歴史語源）。
  現代ではジャージー島の教区警察官の称号」に更新
  （下記 KEPT 参照）。
- centime：例文の和訳の空白を修正（「それは 50サンチーム
  だった。」→「それは50サンチームだった。」）。

## KEPT（条件付きだが維持する語）

- video 9語：上記「video 9語の条件付きについて」参照。
  すべて実在し分解が透明。note の条件付きを維持する。
- centenier（cent- added）：実在。ジャージー島 Honorary Police
  の Centenier（教区警察官）が現代の用法で、歴史的には
  100人隊の指揮官。意味「百人隊長」は歴史的用法として正しい。
  Gemini の note「分解はやや不確か（地域・歴史語源）」を維持し、
  ジャージー島の用法を追記。
- centumvir（cent- added）：Wiktionary で実在確認（古代ローマの
  約100人の裁判官団の一員）。parts centum（100）+ vir（男）は
  正しい。
- centenarianism（cent- added）：実在（Wiktionary 由来
  「the state of being 100 years old」）。parts 修正のうえ維持。
- centifolious（cent- added）：Chambers 1908 で
  "hundred-leaved"、Webster's 1865 で "Having a hundred leaves"
  と確認。
- centillion（cent- added）：Merriam-Webster／Wikipedia で確認
  （short scale 10^303、long scale 10^600）。
- tercentenary（cent- added）：Oxford／Collins／Merriam-Webster で
  「300th anniversary」と確認。既存 cent パックの tricentennial
  と意味が重なるが、パック間の重複は対応不要（Batch 3 の方針）。
- decarchy（deca- added）：ギリシャ語 deka + arche、古典古代の
  用語として実在（Perseus／Harpers Dictionary of Classical
  Antiquities）。
- decachord（deca- added）：Strong's／Brown-Driver-Briggs で
  「(instrument of) ten strings」と確認。
- decasyllable（deca- added）：Dictionary.com／Collins／Oxford で
  「a word or line of verse of ten syllables」と確認。
- pentachord（penta- added）：Webster's 1865 で「An instrument of
  music with five strings」と確認（音楽理論では5音の集合の意味も
  ある）。
- pentacle・quadrille・quadriplegic・pentaglot：上記 FIXES の
  うえ維持。
- 単一 parts のまま残した語（2語）：centenier（[cent] のみ。
  分解は不確かで note に記録）と pentacle（[penta-] のみ。
  語源は不確かで note に記録）。Batch 3 の clean JSON は単一
  parts 0件だが、既存 data.json にも cent・extra の2件が単一
  parts で存在するため、注記つきで許容する。
- その他の added 語（辞書を1語ずつ引いていない語は下記
  「検証できなかった点」参照）：decameter・decaliter・decagram・
  decahedron・decapod・decalogue・decastyle・decennial・
  decahedral・decagonal・decapetalous、pentameter・pentahedron・
  pentatonic・pentarchy・pentaptych・pentad・pentagonal・
  pentamerous・pentathlete・pentoxide・pentastyle・
  pentaphyllous・pentadactyl、quadriceps・quadrillion・
  quadripartite・quadriennial・quadrivalent・quadriliteral・
  quadrisyllable・quadrangular・quadricycle・quadrivium・
  quadriphonic・quadruplet・quadripolar・quadrisect・
  quadriform・quadricentennial・quadrumanous、centime・centavo・
  centimo・centenarian・centillion・tercentenary・centumvir・
  centenarianism・centifolious・centenier・centurionship。
  標準的な専門用語として実在が広く知られている語だが、
  1語ずつの辞書照合は行っていない（構造チェック＋CEFR-J・
  NGSL 照合のみ）。

## 意味が近い語の扱い（クイズの衝突）

Batch 3 と同じく、日本語の意味が区別できる語は維持する
（クイズの選択肢には注意）。

- centenarian（「100歳以上の人」）vs centenarianism
  （「100歳長寿」）：人・概念のペア。日本語が区別できるため維持。
- centime（「サンチーム」）vs centavo（「センターボ」）vs
  centimo（「センティモ」）：いずれも「100分の1の通貨単位」だが、
  国・通貨が異なる別語。日本語が区別できるため維持。
- centenier（「百人隊長」）vs centurionship（「百人隊長の地位」）：
  人・地位のペア。日本語が区別できるため維持。
- decagon（「十角形」）vs decagonal（「十角形の」）：
  名詞・形容詞のペア。日本語が区別できるため維持。
- decahedron（「十面体」）vs decahedral（「十面体の」）：同上。
- decade（「10年間」）vs decennial（「10年ごとの」）：
  期間・頻度のペア。日本語が区別できるため維持。
- pentagon（「五角形」）vs pentagonal（「五角形の」）：
  名詞・形容詞のペア。日本語が区別できるため維持。
- pentathlon（「五種競技」）vs pentathlete（「五種競技選手」）：
  競技・選手のペア。日本語が区別できるため維持。
- pentagram（「五芒星」）vs pentacle（「五芒星の護符」）：
  図形・物体のペア。意味修正で区別を明確化した。
- quadrilateral（「四角形」）vs quadrangular（「四角形の」）：
  名詞・形容詞のペア。日本語が区別できるため維持。
- quadruple（「4倍にする」）vs quadruplet（「四つ子のひとり」）：
  動詞・名詞のペア。日本語が区別できるため維持。
- quadriennial（「4年ごとの」）vs quadricentennial
  （「400年祭」）：頻度・記念のペア。日本語が区別できるため維持。
- パック間の同一意味（クイズはパック内出題のため対応不要）：
  tercentenary（300年祭）と既存 cent パックの tricentennial
  （300周年）。意味は重なるがパック間のため対応不要。

## 例文について

- centuple の活用形の例文は該当なし：centuple が既存重複で
  ドロップ済みのため。
- quadriliteral：例文の綴り誤りを修正済み（上記 FIXES 参照）。
- centime：例文の和訳の空白を修正済み（上記 FIXES 参照）。
- quadruple の例文 "Sales quadrupled this year." は活用形
  quadrupled を使っている。Batch 3 の permit と同じく、自然な
  英語の例文として維持し、修正しない。
- その他の例文はすべて見出し語を含み、自然な英語であることを
  確認済み。

## how: null について

- 最終 69語で how が null は **1件のみ**：centillion
  （cent- added）。
- 生データでは 12件が null だったが、FIXES で 5件に how を補った
  （centenarianism・centurionship・quadrillion・quadrille・
  quadriplegic）。残りの 6件はドロップ済み
  （centuple-fold・decarchy-rule・decatyl・pentasphere・
  pentacost・quadrienniality）。
- Batch 3 と同じく、データモデル上は how=None を null として
  許容し、ビルド時の対応は不要。

## パック数・語数（最終）

- cent-: video 0 + added 11 = 11（video 3語・added 9語を除外）
- deca-: video 3 + added 14 = 17（added 6語を除外）
- penta-: video 3 + added 16 = 19（added 4語を除外）
- quadri-: video 3 + added 19 = 22（added 1語を除外）
- 合計：**69語**（video 9 + added 60）。既存 1367語と合わせて
  **1436語**。
- ピクトグラム：69語分＋接頭辞サムネイル 4個＝73個
  （最終 69語はいずれも既存ピクトグラムなしのため全て新規）。
- コーパス（最終 69語）：CEFR 2語、NGSL 1語、両方 1語、
  どちらもなし 67語。

## パックのメタ情報（ビルド時の参考）

- id: g2-cent, g2-deca, g2-penta, g2-quadri（準2級の pre2- 命名に
  準拠した案。2級パックはまだ data.json に存在しないため、
  最終決定はビルド時）
- label: cent-・deca-・penta-・quadri-
- meaning: 100 / 10 / 5 / 4
- kind: 'prefix'
- stars: 2（2級。v1.6.0 で星システム廃止済みのため、ビルド時の
  扱いは既存パックに準拠）

## ピクトグラム要否

- 最終 69語はいずれも既存ピクトグラムなし（data.json の picto
  フィールドと assets/pictos/ で確認）のため全て新規作成が必要。
- 既存ピクトグラムとヒットした8語（centipede・centennial・
  centurion・centigrade・centuple・bicentennial・centigram・
  centiliter）は重複8語と完全一致し、すべてドロップ済み。
- 接頭辞サムネイル：cent- は既存の prefix-cent.png がある
  （3級 cent パック用）。2級 cent パックで流用するか新規作成
  するかはビルド時に決定。deca-・penta-・quadri- は新規作成。
- 絵にしにくい語（確認表より）：cent- は centillion・centifold
  （ドロップ）・centumvir・centenarianism・centuple-fold
  （ドロップ）・centurionship（修正済み）；deca- は decalogue・
  decasyllable・decarchy・decennial；penta- は pentameter・
  pentatonic・pentarchy・pentamerous・pentoxide・pentasphere
  （ドロップ）；quadri- は quadrillion・quadripartite・
  quadriennial・quadrivalent・quadriliteral・quadrisyllable・
  quadrivium・quadriphonic・quadripolar・quadrille・
  quadriplegic。
- 任務文で指定のあった penta- の pentagram・pentagon・
  pentathlon について：この3語は added 語ではなく **video 語**
  である（任務文の記述は誤り。確認表の絵にしにくい added 語は
  上記の6語）。ピクトグラム方針：pentagon（五角形）は幾何図形で
  絵にしやすい。pentagram（五芒星）も図形で絵にしやすい。
  pentathlon（五種競技）は5競技の複合で、単一の絵では表しに
  くい。メダル＋選手、または5種目を並べた複合ピクトグラムを
  検討する。3語とも既存ピクトグラムはなく新規作成。

## 検証できなかった点

- video 9語の英検2級レベルの確認は取れていない（上記の通り
  条件付きのまま。将来の動画制作時に再確認）。decade
  （CEFR-J B2／NGSL B1）と pentagon（CEFR-J B2）は2級≒B1より
  上のレベルが確認されたが、Batch 3 と同じ扱いで採用する。
- 辞書で直接確認したのは video 12語（ドロップ済みの cent- video
  3語を含む）と、分解・意味・実在に疑義のあった added 語
  （centum・centifold・centuple-fold・centigramme・decametre・
  decalitre・decagramme・decarchy-rule・decatyl・decad・
  pentapody・pentacost・pentasphere・pentagonal-prism・
  quadrienniality・centumvir・centenarianism・centenier・
  centifolious・centillion・tercentenary・decarchy・decachord・
  decasyllable・pentachord・pentacle・pentaglot・quadrille・
  quadriplegic・centavo・centime・centimo を含む）。残りの added
  語は、構造チェック（実在らしい綴り・parts の連結・例文の含有）と
  CEFR-J・NGSL 照合で確認したが、辞書を1語ずつ引いたわけではない。
- Gemini の確認表と突き合わせた語数（各接頭辞 video 3・added 20）
  はすべて一致した。ただし確認表の video リストと任務文・state
  ファイルの記述は食い違っている（上記「video 語の食い違い」参照）。
- 辞書ソース：Etymonline、Merriam-Webster、Oxford Learner's
  Dictionaries、Cambridge Dictionary、Collins、Dictionary.com、
  Wiktionary、Perseus（Lewis & Short、Harpers Dictionary of
  Classical Antiquities）、Strong's／Brown-Driver-Briggs、
  Chambers 1908、Webster's Dictionary 1865、Encyclopedia.com、
  日本語 Wikipedia（センターボ）。
