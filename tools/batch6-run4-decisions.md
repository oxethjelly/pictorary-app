# Batch 6 Run 6D 決定事項（2級接尾辞 6パック）

検証・クリーンアップスクリプト：`/tmp/build_batch6_run4_clean.py`
（抽出は `/tmp/extract_batch6_run4b.py`。成果物は
`tools/batch6-run4-clean.json`。data.json は変更していない。）
対象：-some・-ory・-ese・-ward(s)・-tion・-able。
ブリーフは `gemini-brief-grade2-suffix-run2.md`、
抽出元は `gemini-grade2-suffix-run2-pymupdf.txt`。
-tion・-able の video 語はブリーフ指定の第1バッチ台本の語で固定
（education・action・decision／comfortable・acceptable・valuable）。
data.json は現在 **v1.11.0**、110パック、2,028語
（任務文の「v1.10.0」は古い記述。下記「状態ファイルの訂正」参照）。

## 抽出の方法と問題点

PDF 抽出テキストには各 JSON エントリが2回繰り返し出現する
（`"word"` 264件＝132語×2）。ただし Batch 5 とは異なり、2つの
ストリームが**1接尾辞分ずれて交錯**している（例：-some の video
セクション内に -able の added の語 countable・fashionable が現れる）。
そのため「直前の見出しで帰属を決める」方式では帰属が崩れる。
本ランでは次の方式で復旧した：

- **接尾辞の帰属はエントリ自身の parts 内の接尾辞 part で決める**
  （-ation／-ion→tion、-atory→ory、-ible→able 等の異形も対応）。
  parts に接尾辞 part がない語（sanctuary の -uary、sideways の
  -ways）は見出し語の語尾＋注記で帰属を決めた。
- **video／added の区別は、その接尾辞に属するマーカーだけを見る**
  （接尾辞ごとのマーカーで直前のものを採用）。これで交錯の影響を除いた。
- 2コピー照合（内容の完全性＋例文に見出し語を含むかでスコア化し、
  良い方のコピーを採用）。破損した片コピー 13件はすべて他方のコピー
  から復旧した（collection・invention・suggestion・decoration・
  sensory・preparatory・Portuguese・Burmese・Senegalese・
  conservatory・seaward・onward）。
- **`expand_more` の混入**：エントリの途中に `expand_more`＋ブリーフ冒頭
  が挿入され、閉じ括弧がずれる箇所があった。collection は両コピーとも
  この汚染で例文途中で切れていたが、全文が txt 内に残っていたため
  フィールドをすべて復旧した（下記「抽出の復旧記録」参照）。
- **見出し語の取り違え（幻影エントリ）**：-tion added に
  `"word": "available"` というエントリがあるが、意味・分解・例文は
  すべて decoration のもの（"Put up the holiday decorations."）。
  available の正しいエントリは -able added に別に存在する。
  decoration は別コピーから正しく復旧済みのため、幻影の
  -tion／available エントリは破棄した（DROPS 参照）。
- 最終確認表（txt 末尾）の語数と一致する（各接尾辞 added 20語は
  added-only の数。抽出の added には video との重複を含むため
  -some 21・-ory 23・-ward 22 になる）。確認表の video 語名は
  JSON と一致する（ブラウザ報告の -some wholesome・handsome、
  -ward upward・homeward は確認表由来の誤りで、JSON が正）。

## 検証結果（生データ 138エントリ：video 12 + added 120 + 重複分）

生の distinct 語名は 132語（video 12＋added 120）。エントリ単位では
138件（video／added 間の重複 6語が両方に出現するため）。
内訳：-tion added 20・-able added 20・-some video 3＋added 21・
-ory video 3＋added 23・-ese video 3＋added 20・-ward video 3＋
added 22（added には video との重複を含む）。

- 構造チェック：**例文 FAIL は最終 0件**（全127語の例文に見出し語を
  含むことを確認。修正した3件は下記 FIXES 参照）。
  パック内の意味重複は frightsome／fearsome の1件のみ（DROP）。
  `how` が文字列 `"null"` のエントリは 0件（Gemini の `how: null` は
  すべて JSON null として正しく抽出された）。
- 既存 data.json（110パック・2,028語）との重複：**2語**
  （downward→down- パック、upward→up- パック。両方 DROP）。
  なお **suf-tion・suf-able パックは data.json に存在しない**
  （3級接尾辞パックは suf-ful〜suf-ship の22パックで -tion・-able
  なし）。-tion／-able の動画語6語も data.json には存在しない。
  したがって新 grade2-tion・grade2-able パックとの重複は 0語。
  任務文の「suf-tion・suf-able が既存」は誤り（下記「状態ファイルの
  訂正」参照）。
- video/added の重複 6語：awesome・laboratory・factory・memory・
  backward・toward。video を残し added 側は統合した
  （ドロップには数えない）。
- コーパス（最終 127語）：CEFR-J 53語（A1 10・A2 9・B1 15・B2 19）、
  NGSL 29語、両方 27語、CEFR-Jのみ 26語、NGSLのみ 2語、
  どちらもなし 72語。詳細は下記「コーパス照合結果」参照。
- ピクトグラム（最終 127語）：いずれも既存ピクトグラムなしのため
  **全て新規**（127語分＋接尾辞サムネイル 6個＝133個）。
  `assets/pictos/` に最終127語のファイルは存在しない（Batch 5 と同じ
  確認方法）。

## 動画の語（最終）

- -some: **lonesome・troublesome・awesome**（変更なし）
- -ory: **laboratory・factory・memory**（変更なし）
- -ese: **Chinese・Japanese・Portuguese**（変更なし）
- -ward: **forward・backward・toward**（変更なし）
- -tion: **education・action・decision**（ブリーフ指定の第1バッチ台本で固定）
- -able: **comfortable・acceptable・valuable**（ブリーフ指定の第1バッチ台本で固定）

-tion・-able の video の出典：ブリーフ
`gemini-brief-grade2-suffix-run2.md` の「動画の語（変更不可）」。
抽出 JSON には -tion・-able の video は含まれていない（ブリーフの
指定どおり "added" のみ出力された）ため、ブリーフの語・意味・例文を
そのまま採用し、clean JSON に新規作成した。decision・valuable の
例文はブリーフではカットされていたため新規作成（下記 FIXES 参照）。
education・action・comfortable・acceptable の例文はブリーフの記載を
逐語で採用し、和訳は新規作成した。

## 条件付き video 語の確認

任務文・確認表の条件付き video 7語（-some 3語すべて、-ory 3語すべて、
-ese Portuguese のみ。-ward は条件付きなし）について辞書で直接確認した。
級の判定基準：**2級＝CEFR A1–B1 の範囲**（2級は下位級の語彙を含む
累積範囲。B2 は2級より1つ上で範囲外）。

- lonesome（-some）：実在。lone＋-some で透明。CEFR-J・NGSL ともに
  未収録のため**条件付きのまま**。
- troublesome（-some）：実在。trouble＋-some で透明。**CEFR-J B2** を
  確認したが、B2 は2級の範囲外のため**条件付きのまま**
  （note に B2 を記録）。
- awesome（-some）：実在。awe＋-some で透明。**CEFR-J B1** を確認し
  **条件付きを解消**。
- laboratory（-ory）：実在。**CEFR-J B1・NGSL B1** を確認し
  **条件付きを解消**。parts を labor＋-atory に修正。
- factory（-ory）：実在。**CEFR-J A1・NGSL A2** を確認し
  **条件付きを解消**。Merriam-Webster は fact(or)＋-ory と分析
  （Etymonline は後期ラテン語 factorium「代理人の事務所」由来）。
- memory（-ory）：実在。**CEFR-J A1・NGSL A2** を確認し
  **条件付きを解消**。ただしラテン語 memoria（memor＋-ia）由来で、
  語尾の -ory は -ia によるもの（接尾辞 -ory そのものではない）。
  表示分解のまま維持（Batch 5 の biome と同じ扱い）。
- Portuguese（-ese）：実在。Portugal＋-ese で透明。CEFR-J・NGSL
  ともに未収録のため**条件付きのまま**。

条件付きでない video 語の級レベル確認（CEFR-J・NGSL）：

- Chinese・Japanese：CEFR-J・NGSL ともに未収録（国籍語のため）。
  Gemini は条件付きとしていないためそのまま。
- forward：CEFR-J **A2**・NGSL A2。backward：未収録。toward：
  NGSL A2。いずれも条件付きなし。
- education：CEFR-J **A2**・NGSL A2。action：CEFR-J **A1**・NGSL A1。
  decision：CEFR-J **B1**・NGSL A2。comfortable：CEFR-J **A2**・
  NGSL A2。acceptable：CEFR-J **A2**・NGSL B2。valuable：
  CEFR-J **B1**・NGSL B1。（ブリーフ固定のため条件付きの対象外。）

## DROPS（除外する語・12件）

- available（-tion added）：**幻影エントリ**。見出し語が available
  だが意味・分解・例文はすべて decoration のもの（2ストリーム交錯に
  よる見出し語の取り違え）。decoration は別コピーから正しく復旧済み。
  available の正しいエントリは -able added に存在する。
- frightsome（-some added）：意味が fearsome「恐ろしい」と完全重複。
  fearsome（CEFR-J B2）を残し、まれな frightsome を DROP。
- atory（-ory added）：独立した見出し語ではない。Gemini 自身も
  「独立語ではないため除外対象」と注記。例文は "N/A"。
- category（-ory added）：-ory の語ではない。ギリシャ語 katēgoria
  由来で、語尾の -ory は -ia によるもの（6A の damage・cabbage・
  sausage、6C の prism・astronomy と同じ扱い）。
- history（-ory added）：-ory の語ではない。ギリシャ語 historia
  由来で、語尾の -ory は -ia によるもの。
- oryx（-ory added）：-ory の語ではない。ギリシャ語 oryx
  「つるはし・レイヨウ」由来の動物名。Gemini 自身も「接尾辞 -ory
  ではない」と注記。Etymonline・Oxford で確認。
- sanctuary（-ory added）：-ory の語ではない。ラテン語
  sanctuarium（sanctus＋-arium）由来で、語尾は -uary。
- victory（-ory added）：-ory の語ではない。ラテン語 victoria
  （victor＋-ia）由来で、語尾の -ory は -ia によるもの。
- Seychellois（-ese added）：-ese の語ではない。フランス語 -ois
  （古フランス語 -ois＜ラテン語 -ensis）由来。Oxford・
  Etymology Explorer で確認。Gemini 自身も「接尾辞が -ese ではない」
  と注記。
- sideways（-ward added）：-ward(s) の語ではない。side＋-ways。
  Gemini 自身も「接尾辞が -ward(s) ではないため除外候補」と注記。
- downward（-ward added）：data.json の down- パックに既存
  （Batch 5 の ambitious・monarch と同じ扱い）。
- upward（-ward added）：data.json の up- パックに既存
  （Batch 5 の ambitious・monarch と同じ扱い）。

（注：awesome・laboratory・factory・memory・backward・toward の
added 側コピーは video との重複による統合であり、DROPS には数えない。
最終の video 語は 6接尾辞とも3語のまま。）

## FIXES（修正する語・59件）

### 新規作成エントリ（ブリーフから）

- education・action・decision（-tion video）、comfortable・
  acceptable・valuable（-able video）の6語をブリーフから新規作成。
  decision の例文は "It was a difficult decision."／
  「それは難しい決定だった。」、valuable の例文は "This book is
  very valuable."／「この本はとても価値がある。」を新規作成
  （ブリーフでは3語目の例文はカットされていた）。
  education・action・comfortable・acceptable の例文はブリーフの記載を
  逐語で採用し、和訳は新規作成。
- collection（-tion added）：両コピーとも `expand_more` 汚染で
  例文途中で切れていたため、txt 内の全文から復旧
  （collect＋-ion、"He has a stamp collection."／
  「彼は切手のコレクションを持っている。」）。

### parts の修正（分解が語を組み立てられる形に）

母音脱落語は結合形に修正した（Batch 4・5 と同じ型）。

- -tion（8語）：celebration（celebrate→celebrat）、competition
  （compete＋-ition→competit＋-ion）、decoration
  （decorate→decorat）、donation（donate→donat）、graduation
  （graduate→graduat）、invitation（invite＋-ation→invitat＋-ion）、
  preparation（prepare＋-ation→preparat＋-ion）、translation
  （translate→translat）。
- -tion（2語）：question（question＋-ion→quest＋-ion。quest は
  question の語幹、ラテン語 quaerere「尋ねる」＋-tio）、station
  （分からない＋-ion→stat「立つ」＋-ion。ラテン語 statio、
  stare「立つ」＋-tio）。
- -able（4語）：recyclable（recycle→recycl）、removable
  （remove→remov）、reusable（reuse→reus）、usable（use→us）。
- -some（4語）：fulsome（full→ful）、loathsome（loathe→loath）、
  wearisome（weary→weari）、gruesome・noisome・winsome は下記参照。
- -ory（10語）：advisory（advise→advis）、conservatory
  （conserve＋-ory→conserv＋-atory）、dormitory（dorm＋-ory→
  dormi＋-tory）、explanatory（explain→explan、-atory はそのまま）、
  lavatory（lav＋-ory→lav＋-atory）、mandatory（mandate→mandat）、
  observatory（observe＋-ory→observ＋-atory）、preparatory
  （prepare→prepar、-atory はそのまま）、promissory（promise→
  promiss）、sensory（sense→sens）。laboratory（video）は
  labor＋-ory→labor＋-atory。
- -ese（9語）：Burmese（Burma→Burm）、Congolese（Congo→Congol）、
  Guyanese（Guyana→Guyan）、Lebanese（Lebanon→Leban）、Maltese
  （Malta→Malt）、Surinamese（Suriname→Surinam）、Togolese
  （Togo→Togol）、Chinese（China→Chin）、Portuguese
  （Portugal→Portugu）。

### 分解の誤りの修正（辞書で確認）

- gruesome（-some）：分からない＋-some → **grue「身震いする」＋
  -some**。Etymonline・Oxford で確認（スコットランド語 grue
  「恐怖で身震いする」＋-some）。
- noisome（-some）：分からない＋-some → **noy「悩ます」＋-some**。
  Merriam-Webster・Oxford で確認（中英語 noy「悩ます・害」＋
  -some。**noise とは無関係**）。
- winsome（-some）：win「勝ち取る」＋-some → **wynn「喜び」＋
  -some**。Merriam-Webster・Oxford で確認（古英語 wynn「喜び」＋
  -some。動詞 win「勝つ」とは無関係。Gemini の分解は誤り）。

### 意味の修正

- homeward（-ward）：「帰途につく」→ **「家の方へ」**。Gemini の
  意味は句の訳のため修正。how を null にした。

### 例文の修正

- readable（-able）："The font is easy to read."（見出し語を含まない）
  → **"The font is small but readable."**／「そのフォントは小さいが
  読みやすい。」
- outward（-ward）："She looked calm on the outward."（不自然）→
  **"The window opens outward."**／「その窓は外側に開く。」
- Surinamese（-ese）："He speaks Dutch and Surinamese."
  （言語名としての用法が不確か）→ **"She is Surinamese."**／
  「彼女はスリナム人だ。」

### note の修正・追加

- 条件付きの解消・維持：awesome（CEFR-J B1 で解消）、troublesome
  （CEFR-J B2 を記録し条件付きを維持）、lonesome（CEFR-J・NGSL
  未収録で条件付きを維持）、laboratory（CEFR-J B1・NGSL B1 で解消）、
  factory（CEFR-J A1・NGSL A2 で解消。Merriam-Webster は
  fact(or)＋-ory と分析）、memory（CEFR-J A1・NGSL A2 で解消。
  ただし memoria 由来の注記を追加）、Portuguese（CEFR-J・NGSL
  未収録で条件付きを維持）。
- audible・flexible・visible（-able）：「語尾は -ible（ラテン語
  -ibilis 由来）。Merriam-Webster は -able を「〜できる」の接尾辞と
  し -ible をその異形として扱うため、-able パックに収録」との
  判断コールを追加（下記「KEPT」参照）。
- computerese・journalese・legalese・officialese（-ese）：
  「Merriam-Webster に見出し語あり（informal。「〜風」の俗語）。」
  を追加。
- lissome（-some）：「lithe＋-some（lithesome の異形。th→ss の綴り
  変化。表示分解のまま）。」を追加。
- loathsome（-some）：「loathe の e 脱落形 loath＋-some。」を追加。
- fulsome（-some）：「full＋-some（l が1つに）。」を追加。
- wearisome（-some）：「weary の y→i 変化形 weari＋-some。」に更新。
- question（-tion）：「quest は question の語幹（ラテン語
  quaerere「尋ねる」＋-tio）。」に更新。
- station（-tion）：「ラテン語 statio（stare「立つ」＋-tio）由来。
  基部の分解を補完。」に更新。
- forward（-ward video）：「fore＋-ward（e 脱落。表示分解のまま）。」
  を追加。

### parts 連結チェックの例外（表示分解のまま残し、note に記録）

Batch 5 の biome・bionics・pseudepigrapha と同じ扱い。

- memory（-ory video）：memor＋-ory → "memorory" にならない。
  ラテン語 memoria（memor＋-ia）由来。
- lissome（-some）：lithe＋-some → "lithesome" にならない
  （lithesome の異形で th→ss）。
- noisome（-some）：noy＋-some → 中英語の綴りは "noysome"。
- winsome（-some）：wynn＋-some → 古英語 wynsum の綴り変化。
- forward（-ward video）：fore＋-ward → "foreward" にならない
  （e 脱落）。
- education・action・decision（-tion video）：ブリーフ指定の分解
  （educate＋-tion、act＋-tion、decide＋-tion）のまま。結合形は
  educat＋-ion、act＋-ion、decis＋-ion。
- valuable（-able video）：ブリーフ指定の分解（value＋-able）のまま。
  結合形は valu＋-able。

### 文字化け・改行の修復

- 全エントリの meaning・how・example・note・parts の文字列内の改行を
  修復した（英語は空白で、日本語は無空白でつなぐ。Batch 5 と同じ規則）。
- clean JSON に改行・文字化けの残存がないことを全127語で確認した
  （`expand_more` の混入もなし）。

## KEPT（条件付きだが維持する語）

- 条件付き video 3語（lonesome・troublesome・Portuguese）：上記
  「条件付き video 語の確認」参照。いずれも実在し分解が透明。
  級の再確認は動画制作時。
- 条件付きを解消した video 4語（awesome・laboratory・factory・
  memory）：上記参照。memory は -ia 由来の注記つき。
- **-ible の3語（audible・flexible・visible）は維持する**
  （判断コール）：語尾はラテン語 -ibilis 由来の -ible で、厳密には
  -able 綴りではない。しかし Merriam-Webster は -able を「〜できる」
  の接尾辞とし -ible をその異形として扱っており、意味・機能は -able
  と同一（LibreTexts のラテン語 -bilis の解説でも audible・visible・
  flexible は -bilis 派生として -able と同列に扱われる）。
  2級の基本語でもあるため -able パックに収録し、note に判断コールを
  記録した。厳密に -able 綴りの語だけにしたい場合は DROP し、
  -able added は17語・-able 合計は20語になる。
- **-ese の造語・専門語 4語（computerese・journalese・legalese・
  officialese）は維持する**：いずれも Merriam-Webster に見出し語あり
  （officialese は Learner's Dictionary の見出し語、journalese は
  MW の見出し語「a style of writing held to be characteristic of
  newspapers」、legalese・computerese は MW シソーラスの見出し語）。
  -ese の「〜風」の用法を示す標準的な語で、分解も透明
  （computer／journal／legal／official＋-ese）。informal の俗語で
  ある旨を note に記録した。
- 透明な標準形成として維持する added 語（個別の辞書ページは開いて
  いないが、標準的な辞書語で分解が透明）：-some の全語（fearsome・
  bothersome・cumbersome・handsome・irksome・meddlesome・
  quarrelsome・tiresome・wholesome・blithesome・foursome・twosome・
  fulsome・loathsome ほか）、-ory の全語（advisory・conservatory・
  directory・dormitory・explanatory・inventory・lavatory・
  mandatory・observatory・preparatory・promissory・refectory・
  sensory・territory）、-ward の全語（afterward・earthward・
  eastward・heavenward・homeward・inward・landward・leeward・
  northward・onward・outward・rearward・seaward・skyward・
  southward・westward・windward）、-ese の国籍語全語、-tion・-able
  の全語。
- foursome・twosome：名詞用法（「〜人組」）のまま維持（note に記録）。
- handsome：hand＋-some の橋渡しが慣用的だが、標準的な -some 語と
  して維持（note に記録）。

## 意味が近い語の扱い（クイズの衝突）

Batch 4・5 と同じく、意味が完全重複する語は落とし、日本語の意味が
区別できる語は維持する。

- fearsome（added「恐ろしい」）vs frightsome（DROP「恐ろしい」）：
  完全重複のため frightsome を落とした。
- troublesome（video「厄介な」）vs bothersome（added「面倒な」）：
  日本語の意味が区別できるため維持する。
- tiresome（added「退屈させる」）vs wearisome（added
  「うんざりさせる」）：日本語の意味が区別できるため維持する。
- fulsome（added「見え透いた」）vs troublesome（video「厄介な」）：
  区別できるため維持する。
- factory（video「工場」）vs laboratory（video「実験室」）vs
  memory（video「記憶」）：区別できるため維持する。
- Chinese（video「中国語」）vs Japanese（video「日本語」）vs
  Portuguese（video「ポルトガル語」）：区別できるため維持する。

## 例文について

- PDF 抽出の行つなぎによる空白欠落・改行は、抽出時および
  クリーンアップ時の修復で解消済み（英語は空白で、日本語は無空白で
  つないだ）。clean JSON に改行・文字化けの残存はないことを全127語で
  確認した。
- 活用形・複数形の例文は、Batch 5 と同じく自然な英語の例文として
  維持し、修正しない（例：breakable の例文 "Handle with care:
  breakable."、decoration の例文 "Put up the holiday decorations."
  は複数形の自然な用法）。
- 新規作成・大幅修正した例文：decision・valuable の2件（ブリーフで
  カットされていたため新規作成）、readable・outward・Surinamese
  の3件（上記 FIXES 参照）、education・action・comfortable・
  acceptable の和訳4件（ブリーフの英文は逐語、和訳は新規作成）。
  いずれも辞書の用例からの引用ではなく原文の作成・修復である。
  動画制作時に台本側と突き合わせること。

## how: null について

17件のエントリで how が null（key は存在、値は null）：
comfortable・valuable（-able video 2件）、factory・laboratory・
memory（-ory video 3件）、available・fashionable（-able added 2件）、
handsome・cumbersome・gruesome・noisome・fulsome・winsome・
lissome（-some added 7件）、inventory（-ory added 1件）、
homeward（-ward added 1件）、station（-tion added 1件）。
内訳：video 5件（-able 2・-ory 3）、added 12件（-some 7・-able 2・
-ory 1・-ward 1・-tion 1）。-ese は video・added とも 0件。
Batch 5 と同じく、データモデル上は how=None を null として許容し、
ビルド時の対応は不要。文字列 `"null"` の how は 0件だった。

## コーパス照合結果（語ごと）

CEFR-J Wordlist v1.5（`tools/cefr-j-wordlist-v1.5.csv`）と
NGSL 1.2（`tools/ngsl-rank.csv`）で最終127語＋ドロップ12語を照合した。

- CEFR-J 収録 53語（A1 10・A2 9・B1 15・B2 19）：
  - A1：action・celebration・collection・factory・handsome・
    information・memory・question・station・suggestion
  - A2：acceptable・comfortable・competition・decision・direction・
    discussion・education・forward・invention・prediction
  - B1：afterward・available・awesome・construction・fashionable・
    graduation・invitation・laboratory・outward・preparation・
    protection・valuable・visible・westward
    （question は A1・B2 の両方に収録。最も低い A1 で数えた）
  - B2：bothersome・breakable・decoration・donation・dormitory・
    drinkable・eastward・fearsome・flexible・homeward・northward・
    quarrelsome・skyward・southward・territory・tiresome・
    translation・troublesome・wearisome
- NGSL 収録 29語：
  - acceptable B2・rank 2428、action A1・474、available A2・459、
    celebration B1・2477、collection B1・1084、comfortable A2・1384、
    competition A2・875、connection B1・1066、construction B2・1400、
    decision A2・449、direction A2・952、discussion A2・764、
    education A2・531、factory A2・1530、flexible B2・2720、
    forward A2・452、information A1・213、invitation A2・2194、
    laboratory B1・2442、memory A2・939、preparation B2・2028、
    protection B2・1563、question A1・181、station A1・709、
    suggestion A2・1284、territory B2・2147、toward A2・406、
    valuable B1・1898、visible B2・2419
- 両方 27語、CEFR-Jのみ 26語、NGSLのみ 2語（connection・toward）、
  どちらもなし 72語。
- ドロップ12語のうち CEFR-J・NGSL に収録があるのは category
  （CEFR-J B1・NGSL rank 1192）、history（CEFR-J A1・NGSL rank 385）、
  victory（CEFR-J B1・NGSL rank 1776）、downward（CEFR-J B1）、
  upward（CEFR-J B1）の5語。いずれも級レベルではなく接尾辞の不一致・
  既存語との重複が DROP の理由であり、コーパス収録は維持の根拠に
  ならない（頻出語でも接尾辞の語でなければ落とす、という 6A・6C と
  同じ判断）。

## パック数・語数（最終）

- -some: video 3 + added 19 = 22
- -ory: video 3 + added 14 = 17
- -ese: video 3 + added 19 = 22
- -ward: video 3 + added 17 = 20
- -tion: video 3 + added 20 = 23
- -able: video 3 + added 20 = 23
- 合計：**127語**（video 18 + added 109）。既存 2,028語と合わせて
  **2,155語**。
- ピクトグラム：127語分＋接尾辞サムネイル 6個＝133個
  （最終 127語はいずれも既存ピクトグラムなしのため全て新規）。
- コーパス（最終 127語）：CEFR-J 53語（A1 10・A2 9・B1 15・B2 19）、
  NGSL 29語、両方 27語、CEFR-Jのみ 26語、NGSLのみ 2語、
  どちらもなし 72語。

## パックのメタ情報

既存の2級パックは `grade2-` + 接頭辞の id 形式（例：grade2-quadri）。
6パックの id / label / meaning / statement / picto / kind /
stars / next チェーンはビルド時に決定すること（本ドキュメントでは
定めない。提案：id は grade2-some・grade2-ory・grade2-ese・
grade2-ward・grade2-tion・grade2-able）。
意味（statement）は各接尾辞の意味：-some「〜が多い・〜しがち」、
-ory「〜に関する／〜の場所」、-ese「〜の人・〜語・〜風」、
-ward(s)「〜の方へ・〜の方向に」、-tion「〜すること」、
-able「〜できる」。

## 抽出の復旧記録

- 抽出元 txt の `"word"` は 264件＝132語×2（state ファイルの記述と一致）。
  ただし 132語には幻影の -tion／available 1件を含み、collection 1語は
  両コピーとも破損していたため、抽出スクリプトの初回出力は 131語
  （138エントリ）だった。collection を手動で復旧し、幻影の
  available を破棄したことで、最終的に Gemini の意図した 132語と一致した。
- 破損した片コピー 13件（collection・invention・suggestion・
  decoration・sensory・preparatory・Portuguese・Burmese・
  Senegalese・conservatory・seaward・onward・collection の重複分）は
  すべて他方のコピーから復旧した。collection の両コピーは
  `expand_more` 汚染で例文 "He has a stamp collection." の途中で
  切れていたが、例文の全文（英・日とも）が txt 内の2か所に残って
  いたため、フィールドをすべて復旧した。
- 幻影エントリ -tion／available：2ストリームの交錯で見出し語だけが
  別ストリームの語（available）と取り違えられたもの。意味・分解・
  例文がすべて decoration のものであること、available の正しい
  エントリが -able added に別に存在することから、幻影と判定して破棄した。
- 2ストリームの交錯により、単純な「直前の見出し」では帰属が崩れる
  ため、接尾辞の帰属はエントリ自身の parts で、video／added の区別は
  その接尾辞に属するマーカーだけで決め直した（上記「抽出の方法と
  問題点」参照）。この方式で全138エントリの帰属が正しく決まった
  ことを、語数・video 語・確認表との照合で確認済み。
- 確認表の語数（各接尾辞 added 20語）は added-only の数で、抽出の
  added 件数（-some 21・-ory 23・-ward 22）とは video との重複分
  （awesome・laboratory・factory・memory・backward・toward）だけ
  差がある。video 語名は確認表と JSON で一致する。

## 状態ファイルの訂正（expansion-driver-state.md 6D 完了の記述）

状態ファイルの 6D 完了の記述（2026-12-25 13:40）は概ね正しいが、
本検証で以下のとおり補足・訂正する。ビルド担当は訂正後の数値を使うこと。

- 「video 12語＋追加120語＝計132語」→ 抽出結果と一致する。
  ただし -tion added の「available」は幻影エントリで、実在する
  -tion added は collection を含む20語（available は -able の語）。
  最終は DROPS 12語＋video／added 重複の統合 6語を除いて
  **127語**（video 18＋added 109。video 18 は抽出の12語＋ブリーフ
  固定の -tion・-able 6語）。
- 「video 条件付きは7語」→ 検証結果：**4語が解消**
  （awesome・laboratory・factory・memory）、**3語が維持**
  （lonesome・troublesome・Portuguese）。troublesome は CEFR-J B2
  を確認したが2級の範囲外のため条件付きを維持した。
- 「-ese の added には computerese・journalese・legalese・
  officialese あり — ビルド時に辞書で直接検証すること」→ 検証結果：
  **4語すべて Merriam-Webster に見出し語あり。維持する。**
- 「-ory の oryx・atory、-ese の Seychellois、-ward の sideways は
  各接尾辞の語ではない（ビルド時に DROP）」→ 確認済み。すべて DROP
  した。さらに category・history・victory・sanctuary（-ory）、
  frightsome（-some、fearsome と意味重複）、downward・upward
  （-ward、data.json と重複）も DROP した。
- **任務文・state ファイルの前提の訂正：data.json に suf-tion・
  suf-able パックは存在しない。** 3級接尾辞パックは suf-ful〜
  suf-ship の22パックで、-tion・-able は含まれていない。
  -tion／-able の動画語6語（education・action・decision／
  comfortable・acceptable・valuable）も data.json には存在しない。
  新 grade2-tion・grade2-able パックとの重複チェックは実施済みで
  重複 0語。data.json のバージョンは v1.10.0 ではなく **v1.11.0**
  （meta.version 1.11.0、2,028語）。
- 「絵にしにくい追加語：-tion situation・condition」→ situation・
  condition は抽出 txt 内に存在しない（0件）。確認表にもない。
  ブラウザ報告由来の記述と思われるが、本ランには含まれていない。
- 「分解が不確か：-tion situation・condition、-able suitable・
  reliable」→ situation・condition・suitable・reliable・
  contradictory は抽出 txt 内に存在しない（0件）。本ランには含まれていない。
  実際に分解が不確かだったのは -some lonesome、-ory laboratory・
  factory・memory、-ese Portuguese、-tion question・station、
  -able audible・flexible・fashionable で、いずれも本検証で修正・
  注記済み。

## 検証に使った辞書ソース

- Etymonline：gruesome（grue＋-some）・noisome（noy＋-some）・
  factory（Late Latin factorium）・oryx（Greek oryx）・winsome
  （wynn＋-some、別出典でも確認）。
- Merriam-Webster：noisome（noy＋-some、noise とは無関係）・
  winsome（wynn＋-some、win とは無関係）・factory（fact(or)＋
  -ory）・officialese（Learner's Dictionary 見出し語）・
  journalese（見出し語）・legalese・computerese（シソーラス見出し語）・
  -able（「〜できる」の接尾辞で -ible はその異形）。
- Oxford Learner's Dictionaries：gruesome（grue＋-some）・noisome
  （noy＋-some）・winsome（wyn＋-some）・Seychellois（(a person)
  from the Seychelles）・oryx（Greek orux）。
- Dictionary.com：gruesome・noisome・winsome（wyn(n)「喜び」＋
  -sum）・oryx。
- Collins：gruesome。
- Wiktionary：gruesome（grue＋-some）。
- Etymology Explorer：Seychellois（French -ois＜Latin -ensis）。
- LibreTexts（ラテン語 -bilis の解説）：audible（aud-ĭ-bilis）・
  visible（vis-ĭ-bilis）・flexible（flex-ĭ-bilis）・portable
  （port-ā-bilis）は同じ「〜できる」の接尾辞の異形。
- コーパス：CEFR-J Wordlist v1.5（`tools/cefr-j-wordlist-v1.5.csv`）、
  NGSL 1.2（`tools/ngsl-rank.csv`）。

## 検証できなかった点

- 辞書で個別に確認したのは以下の語（条件付き video 7語＋DROPS 候補
  12語＋分解が不確かとされた語＋note を更新した added 語）：
  lonesome・troublesome・awesome・laboratory・factory・memory・
  Portuguese・available（幻影）・frightsome・atory・category・
  history・oryx・sanctuary・victory・Seychellois・sideways・
  downward・upward・gruesome・noisome・winsome・computerese・
  journalese・legalese・officialese・audible・flexible・visible・
  station・question・homeward・outward・readable・Surinamese。
  残りの語は、表層の分解が語を組み立てられること（parts 連結チェック）
  と標準的な語形成に基づいて採用した。個別の辞書ページを開いての
  確認はしていない。
- troublesome の B2 は CEFR-J による表示で、2級の範囲外のため
  条件付きを維持した。動画制作時の級の再確認で、2級の動画に B2 語を
  使うかどうかの判断を推奨する。
- memory の -ia 由来（memoria）は Etymonline・Oxford の一般的な
  語源知識によるもので、本検証では辞書ページを直接開いての確認は
  していない（factory・category・history・victory の -ia／-orium
  由来も同じ）。動画制作時に辞書での再確認を推奨する。
- audible・flexible・visible の -ible 維持は判断コール（上記
  「KEPT」参照）。厳密に -able 綴りの語だけにしたい場合は DROP し、
  -able added は17語・-able 合計は20語になる。
- category・history・victory の DROP は判断コール（上記 DROPS
  参照）。綴り -ory の語として残す判断もあり得るが、本検証では
  6A・6C・Batch 2 の厳密な接尾辞基準に従い DROP とした。
  memory（video）はブリーフ・Gemini 固定の動画の語のため維持した
  （-ia 由来の注記つき）。video 語と added 語で基準が異なる点に留意。
- CEFR-J・NGSL の未収録は「その級でない」ことの証明にはならない
  （Batch 5 と同じく、綴りの違いで未収録に見える場合がある）。
  Oxford 3000／5000 での確認は未実施（awesome・laboratory・
  factory・memory の条件付き解消は CEFR-J・NGSL のみによる）。
- -ese の国籍語（Bhutanese・Congolese・Gabonese・Guyanese・
  Lebanese・Nepalese・Senegalese・Sudanese・Togolese ほか）は
  個別の辞書ページを開いての確認はしていない（標準的な -ese
  国籍語で分解が透明なため採用）。
- NGSL の順位は `tools/ngsl-rank.csv`（2809語）の収録有無のみで
  確認した。
