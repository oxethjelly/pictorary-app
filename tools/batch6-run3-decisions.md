# Batch 6 Run 6C 決定事項（2級接尾辞 6パック）

検証・クリーンアップスクリプト：`/tmp/build_batch6_clean.py`
（抽出は `/tmp/extract_batch6b.py`、マージは `/tmp/merge_batch6b.py`、
最終検証は `/tmp/b6r3_final_check.py`。
成果物は `tools/batch6-run3-clean.json`。data.json は変更していない。）
対象：-ism・-ist・-ology/-logy・-ess・-th・-ile。
ブリーフは `gemini-brief-grade2-suffix-run1.md`、
抽出元は `gemini-grade2-suffix-run1-pymupdf.txt`。

## 抽出の方法と問題点

PDF 抽出テキストには各 JSON エントリが2回繰り返し出現する
（`"word"` 276件＝138語×2）。また以下の汚染があった：

- UI 成分 `expand_more` の混入（2件）、行つなぎの空白落ち（英語は空白で、
  日本語は無空白で修復）、文字列内の改行、エントリ内の空行挿入。
- **コピー1（各接尾辞の前半）が途中で途切れている**：ism は patriotism
  の途中で、ist・ology・ess・th・ile も video の後・added の途中で
  切れている。コピー2（後半）が完全版で、こちらを正とした。
  コピー1の途切れたエントリはすべてコピー2から復旧した。
- **破損エントリ 7件（いずれも第2出現から復旧）**：
  - patriotism（ism・コピー1）：例文の途中で途切れ。コピー2は完全。
  - veganism（ism・コピー2の第1出現）：例文の和訳が
    「完全菜食主義は乳製品や卵を」で途切れ、次のエントリが始まる。
    第2出現では和訳が「完全菜食主義は乳製品や卵を除く。」と完全
    （「除く。」が行またぎで分離していた）。
  - artist（ist・コピー1）：例文の和訳の直後に「除く。」の断片が混入
    （veganism と同じ行またぎ汚染）。コピー2は完全。
  - botany（ology・コピー2の第1出現）：`how` の後に example・note が
    なく次のエントリが始まる。第2出現は完全
    （例文 "She loves botany and gardening."、note
    「語尾が -y であり -ology ではない」）。
  - huntress（ess・コピー2の第1出現）：`note` の後に `},` がなく
    次のエントリが始まる。第2出現は完全。
  - warmth（th・コピー1）：`how` の後で途切れ。コピー2は完全。
  - ductile（ile・コピー2の第1出現）：`parts` の後に how・example・
    note がなく次のエントリが始まる。第2出現は完全
    （how「細く引き伸ばせる → 延性のある」、
    例文 "Copper is a ductile metal."）。
- **コピー2内でのブロック単位の重複**：各エントリがコピー2の中でも
  6〜7語のブロック単位で2回出現する（例：ism の capitalism〜
  journalism、racism〜vegetarianism がそれぞれ2回）。
  内容が同一の重複として除去した。
- **フィールドが食い違う重複 7組**：futile・journalist・realist・
  receptionist・ecology・ontology・breadth は、2つの出現で内容が
  異なる（片方が他語の example・how を取り込んだキメラ）。
  例：futile の片方は ductile の例文 "Copper is a ductile metal." を、
  realist の片方は receptionist の例文を、ontology の片方は
  botany の例文を、ecology の片方は realist の内容を、
  breadth の片方は warmth の例文を取り込んでいた。
  いずれも「全フィールドあり・例文に見出し語を含む」完全な方を採用した。
- **確認表領域への JSON 断片の混入による誤帰属**：Batch 5 と同じ方法で、
  見出し語自身の語尾で帰属を決め直した。
  - terrorism・vandalism・organism・mechanism・prism（-ism の語）が
    ist の video セクションに混入 → ism の added へ統合
    （ism の added には同一内容で既に存在）。
  - idealists（-ist の語）が ology の video セクションに混入
    → ist の added へ統合。
  - terminology（-ology の語）が ess の added セクションに混入
    → ology の added へ統合。
  - path・cloth・earth（-th の語）が ile の video セクションに混入
    → th の added へ統合。
- **video/added の重複 4語**：scientist・tourist（ist）、psychology
  （ology）、fertile（ile）が video と added の両方に出現。
  Batch 5 と同じ扱いで video を残し、added 側を除去した。

抽出結果は状態ファイルの記述と一致した（生 138語：video 18＋added 120。
各接尾辞 video 3＋added 20。上記4語の video/added 重複スロットを
含めると 142スロット）。

## 検証結果（生データ 138語：video 18 + added 120）

- 構造チェック：**例文 FAIL 0件**（全138語の例文に見出し語を含むことを
  確認）。`how` が文字列 "null" のエントリは 0件。
  parts 連結 FAIL は **42件**：うち 34件は結合形への修正で対応し、
  8件は DROP 対象（prism・smile・breath・cloth・earth・path・
  truthfulness・idealists — 分解自体が誤りか、複数形の見出し語のため）。
- `how` が null のエントリは生データで 7件（上記7語と一致）。
  すべて DROP したため、**最終の how null は 0件**。
- 既存 data.json（110パック・2,028語、meta.version は 1.11.0）
  との重複：**2語**（biology・warmth。下記 DROPS 参照）。
- ラン内の video/added 重複：上記4語。すべて video を残し統合済み。
- コーパス（生 138語）：CEFR のみ 33語、NGSL のみ 1語、両方 23語、
  どちらもなし 81語。
- コーパス（最終 121語）：CEFR のみ 26語、NGSL のみ 1語、両方 19語、
  どちらもなし 75語。

## 動画の語（最終）

- ism: **tourism・realism・optimism**（変更なし）
- ist: **artist・scientist・tourist**（変更なし）
- ology: **geology・ecology・psychology**（biology を geology に差し替え。
  biology は既存 pre1-bio パックと重複するため DROP。
  geology は added から昇格。CEFR-J B1 で 2級レベル確認済み）
- ess: **actress・waitress・princess**（変更なし）
- th: **strength・growth・length**（変更なし）
- ile: **fragile・mobile・fertile**（変更なし）

## 条件付き video 18語の確認

2級≒CEFR B1 を基準とした。CEFR-J で A1・A2・B1 が確認できた語は
2級レベル確認済みとし、note の条件付きを外した。
B2 は準1級レベル（2級の1つ上）のため、2級レベルの確認とはせず
条件付きを残した（2級接頭辞ランと同じ扱い。級の再確認は動画制作時に
行う）。18語すべて辞書で直接確認した（実在・分解の透明性は全語 OK）。

- tourism（ism）：実在。**CEFR-J B1・NGSL 2628位を確認**。
  tour＋-ism で透明。条件付きを外した。
- realism（ism）：実在。real＋-ism で透明。CEFR-J・NGSL 未収録のため
  条件付きを維持。
- optimism（ism）：実在。optim-＋-ism で透明。**CEFR-J B2** のため
  条件付きを維持（B2 は 2級の1つ上のため）。
- artist（ist）：実在。**CEFR-J B1・NGSL 1183位を確認**。
  art＋-ist で透明。条件付きを外した。
- scientist（ist）：実在。**CEFR-J A1・NGSL 1409位を確認**。
  science→scient-＋-ist で透明。条件付きを外した。
- tourist（ist）：実在。**CEFR-J A2・NGSL 1486位を確認**。
  tour＋-ist で透明。条件付きを外した。
- geology（ology・biology の差し替え）：実在。**CEFR-J B1 を確認**。
  geo-＋-logy で透明。条件付きなし
  （「CEFR-J B1（2級レベル確認済み）」を note に記録）。
- ecology（ology）：実在。**CEFR-J B1 を確認**。eco-＋-logy で透明。
  条件付きを外した。
- psychology（ology）：実在。psych-→psycho-＋-logy で透明。
  **CEFR-J B2** のため条件付きを維持。
- actress（ess）：実在。**CEFR-J B1 を確認**。actor→actr-＋-ess で
  透明。条件付きを外した。
- waitress（ess）：実在。**CEFR-J A1 を確認**。waiter→waitr-＋-ess
  で透明。条件付きを外した。
- princess（ess）：実在。**CEFR-J A1 を確認**。prince→princ-＋-ess
  で透明。条件付きを外した。
- strength（th）：実在。**CEFR-J A2・NGSL 1263位を確認**。
  strong→streng-＋-th で透明。条件付きを外した。
- growth（th）：実在。**CEFR-J B1・NGSL 678位を確認**。
  grow＋-th で透明。条件付きを外した。
- length（th）：実在。**CEFR-J B1・NGSL 1317位を確認**。
  long→leng-＋-th で透明。条件付きを外した。
- fragile（ile）：実在。frag-＋-ile で透明。CEFR-J・NGSL 未収録の
  ため条件付きを維持。
- mobile（ile）：実在。**CEFR-J A1・NGSL 1738位を確認**。
  mob-＋-ile で透明。条件付きを外した。
- fertile（ile）：実在。fert-＋-ile で透明。CEFR-J・NGSL 未収録の
  ため条件付きを維持。

条件付きを外した video 語は 13語（tourism・artist・scientist・
tourist・geology・ecology・actress・waitress・princess・strength・
growth・length・mobile）。条件付きのままは 5語（realism・optimism・
psychology・fragile・fertile）。

## DROPS（除外する語・17件）

### 接尾辞の語ではないもの（10件）

- prism（ism added）：-ism の語ではない。Etymonline・Oxford・
  Merriam-Webster 確認：ギリシャ語 prisma「切り取られたもの」
  （prizein「のこぎりで切る」＋ -ma）由来で、-ism とは無関係。
  Gemini 自身が how を null とし「分解が不確か」と注記している。
- astronomy（ology added）：-ology の語ではない。Wikipedia・
  Merriam-Webster 確認：ギリシャ語 astronomia ＜ astron「星」＋
  -nomia（nomos「法則」）由来。語尾は -nomy であって -logy ではない。
  Gemini の note（「語尾が -nomy であり厳密な -ology ではない」）どおり。
- botany（ology added）：-ology の語ではない。Etymonline・
  Dictionary.com 確認：1690年代、botanic＋-y（-y は astronomy 等に
  ならったもの）。語尾は -y であって -ology ではない。
  Gemini の note（「語尾が -y であり -ology ではない」）どおり。
- path（th added）：-th の語ではない。Wiktionary 確認：古英語 pæþ
  （ゲルマン語 *paþaz）からの語根そのもので、-th は語根の一部。
  Gemini 自身が how を null とし「分解不可」と注記している。
- cloth（th added）：-th の語ではない。古英語 clāþ からの語根そのもの
  で、-th は語根の一部。Gemini 自身が how を null とし「分解不可」と
  注記している。
- earth（th added）：-th の語ではない。古英語 eorþe からの語根そのもの
  で、-th は語根の一部。Gemini 自身が how を null とし「分解不可」と
  注記している。
- breath（th added）：-th の語ではない。Etymonline・OUP blog 確認：
  古英語 brǣþ「におい・蒸気」からの語根そのもの（breathe の方が
  breath からの後発の派生）。-th は語根の一部。Gemini 自身が how を
  null とし「分解が不確か（独立した語根に近い）」と注記している。
- truthfulness（th added）：-th の語として教えるのは不適切。
  Dictionary.com 確認：truthful は truth＋-ful、truthfulness は
  truthful＋-ness。語の形成は truth＋-ful＋-ness で、-th は基部
  truth（古英語 trēowþ）の内部のもので、この語の接尾辞ではない。
  truth 自体が同じパックにあり、truthfulness を -th の語として載せると
  誤った導出を教えることになる。Gemini 自身が how を null とし
  「語尾が -ness で複合的」と注記している。
- smile（ile added）：-ile の語ではない。Etymonline・Merriam-Webster
  確認：中英語 smilen、ゲルマン語 *smil-（印欧語 *smei-「笑う」）由来
  の語根そのもの。-ile は偶然の綴りの一致。Gemini 自身が how を null
  とし「接尾辞 -ile ではなく語根そのもの（分解不可）」と注記している。
- idealists（ist added）：見出し語として不適切な複数形。原形 idealist
  が正しい見出し語の形で、複数形を added に置くと将来の idealist と
  実質重複する。Gemini 自身が note で「複数形表記のため原形 idealist
  への統一推奨」としている。なお idealist 自体は data.json にもこのラン
  にも存在しないため、複数形ではなく原形を置くべきところ、今回は
  DROP とした（差し替えはしない。数を水増ししないため）。

### 複数形の見出し語（1件）

- duchesses（ess added）：見出し語として不適切な複数形。単数形
  duchess が同じパックに既に存在し、実質重複する。Gemini 自身が
  note で「複数形表記のため単数形 duchess への差し替え推奨」としている。

### 名詞用法が一般的で -ile 形容詞として教えるのが不適切なもの（4件）

いずれもラテン語 -ilis 由来の正しい -ile 形成ではあるが、現代英語での
用法は名詞が圧倒的で、このパック（-ile＝形容詞「〜できる・〜の性質の」）
の意味「織物」「ミサイル」「爬虫類」「発射体」では形容詞の型を教える
ことにならない。Gemini 自身も textile・missile・reptile について
「名詞としての用法が一般的」と注記している。
projectile も同じ理由で DROP とした（任務文の指定 3語に加え、
同じ基準で判断したもので、復活させる場合はこの判断を覆すこと）。

- textile（ile added）：ラテン語 textilis「織られたもの」
  （texere「織る」＋-ilis）由来だが、現代の主用法は名詞「織物」。
- missile（ile added）：ラテン語 missilis「送ることができるもの」
  （mittere・missus＋-ilis）由来だが、現代の主用法は名詞「ミサイル」。
- reptile（ile added）：ラテン語 reptilis「這うもの」由来だが、現代の
  主用法は名詞「爬虫類」。
- projectile（ile added）：ラテン語 pro-ject-＋-ilis「前に投げ出される
  もの」由来だが、現代の主用法は名詞「発射体」。

### 既存 data.json との重複（2件）

- biology（ology video）：既存パック pre1-bio に同一語あり
  （「生物学」、bio-＋logy）。video から外し、added の geology を
  video へ昇格させた（上記「動画の語」参照）。
- warmth（th added）：既存パック suf-ness に同一語あり
  （「暖かさ」、warm＋-th）。th の added は 20語→19語
  （warmth の分は補充しない）。

## FIXES（修正する語）

### parts の修正（分解が語を組み立てられる形に）

Gemini の parts は母音脱落・語尾欠落のため連結しても見出し語に
ならないものがあった。Batch 5 と同じく、母音脱落語は結合形に、
欠けた語尾は補完した（34語）。gloss は元のまま（結合形に合わせて
読めるもの）。

**-th（12語）**：

- strength（th video）：strong + -th → **streng- + -th**
- length（th video）：long + -th → **leng- + -th**
- depth：deep + -th → **dep- + -th**
- breadth：broad + -th → **bread- + -th**
- birth：bear + -th → **bir- + -th**
- death：die + -th → **dea- + -th**
- filth：foul + -th → **fil- + -th**
- mirth：merry + -th → **mir- + -th**
- sloth：slow + -th → **slo- + -th**
- truth：true + -th → **tru- + -th**
- width：wide + -th → **wid- + -th**
- youth：young + -th → **you- + -th**
  （dearth は dear + -th、stealth は steal + -th、wealth は weal + -th、
  health は heal + -th、growth は grow + -th で連結できるため修正なし。
  dearth・sloth・stealth・filth の -th 形成は Etymonline で確認済み。）

**-ess（10語）**：

- actress（ess video）：actor + -ess → **actr- + -ess**
- princess（ess video）：prince + -ess → **princ- + -ess**
- waitress（ess video）：waiter + -ess → **waitr- + -ess**
- duchess：duke + -ess → **duch- + -ess**
- empress：emperor + -ess → **empr- + -ess**
- goddess：god + -ess → **godd- + -ess**
- huntress：hunter + -ess → **huntr- + -ess**
- tigress：tiger + -ess → **tigr- + -ess**
- seamstress：seamster + -ess → **seamstr- + -ess**
- abbess：abbot + -ess → **abb- + -ess**

**-ist（8語）**：

- scientist（ist video）：science + -ist → **scient- + -ist**
- biologist：biology + -ist → **biolog- + -ist**
- cyclist：cycle + -ist → **cycl- + -ist**
- economist：economy + -ist → **econom- + -ist**
- physicist：physics + -ist → **physic- + -ist**
- pianist：piano + -ist → **pian- + -ist**
- psychologist：psychology + -ist → **psycholog- + -ist**
- typist：type + -ist → **typ- + -ist**

**-ism（1語）**：

- racism：race + -ism → **rac- + -ism**

**-ology（3語）**：

- psychology（ology video）：psych- + -logy → **psycho- + -logy**
- meteorology：meteor- + -logy → **meteoro- + -logy**
- mineralogy：mineral + -logy → **mineral- + -ogy**

### video の差し替え（1語）

- geology（ology）：added から video へ昇格（biology の DROP に伴う
  差し替え。CEFR-J B1 で 2級レベル確認済み。note に
  「CEFR-J B1（2級レベル確認済み）」を記録）。

### note の修正・追加

- video 13語：条件付きを外し「CEFR-J {A1/A2/B1}（2級レベル確認済み）」
  に更新（上記「条件付き video 18語の確認」参照）。
- video 5語（realism・optimism・psychology・fragile・fertile）：
  「条件付き」から理由つきの条件付き注記に更新
  （CEFR-J B2 のものは「CEFR-J B2 のため2級レベルの確認は動画制作時に
  再確認」、未収録のものは「CEFR-J・NGSL未収録のため2級レベルの確認は
  動画制作時に再確認」）。
- seamstress（ess）：「分解が不確か（seam + -stress の慣用的形）」→
  「seamster＋-ess（辞書確認済み。17世紀の造語）」。
  Etymonline・Dictionary.com・Oxford 確認：1640年代、seamster＋-ess。
  Gemini の note の「分解が不確か」は誤りで、parts（seamster＋-ess）
  自体は正しかった。維持する（下記 KEPT 参照）。

## KEPT（条件付きだが維持する語）

- 条件付き video 5語（realism・optimism・psychology・fragile・
  fertile）：上記「条件付き video 18語の確認」参照。いずれも実在し
  分解が透明。級の再確認は動画制作時。
- seamstress（ess added）：維持。Etymonline 確認：1640年代、
  -ess＋seamster（中英語 semester「縫う人」、古英語 seamestre）。
  Dictionary.com「seamst(e)r＋-ess」、Oxford「archaic seamster＋
  -ess」。-ess の語であることは確か。parts は結合形
  seamstr-＋-ess に修正済み。note の誤りは上記 FIXES で修正済み。
- width（th added）vs breadth（th added）：維持。どちらも名詞で
  日本語の意味が「幅」で重なるが、完全重複ではない。
  width は物理的な幅、breadth は知識・視野などの広がりにも使う
  （例文 "The breadth of his knowledge amazed us."）。
  Gemini の note（「width と意味が重なりやすいためクイズでは注意」）
  のとおり、クイズ出題時の注意で対応する。
- infantile（ile added）vs juvenile（ile added）：維持。
  infantile は「幼児の・幼稚な」、juvenile は「青少年の・
  子どもっぽい」で、対象年齢が区別できる。
- optimist（ist added）vs pessimist（ist added）vs realist
  （ist added）：維持。楽観・悲観・現実主義で対照的に区別できる。
- optimist（ist）vs optimism（ism video）：維持。パックが異なり、
  人と主義で区別できる。
- realist（ist）vs realism（ism video）：維持。同上。
- psychologist（ist）vs psychology（ology video）：維持。同上。
- biologist（ist）vs biology（ology video・DROP）：維持。biology は
  data.json 重複で DROP したが、biologist 自体は -ist の語として
  正しく、data.json にも存在しない。
- authoress・poetess・stewardess（ess added）：維持。いずれも実在語で
  -ess の形成は正しい。現代では author・poet・flight attendant に
  統一されることが多い旨は Gemini の note のとおり。
  （authoress・poetess は「やや古風」、stewardess は
  「現代では flight attendant が一般的」と注記済み。）
- sloth（th added）：維持。意味は「怠惰、ナマケモノ」の2つだが、
  動物名は「動きの遅さ」からの転用で、slow＋-th の派生自体は
  Etymonline 確認済み。note（「動物の『ナマケモノ』なら絵にしやすい」）
  のとおり。
- senile（ile added）：維持。実在語。例文 "The word describes senile
  decline." は辞書的な言い回しだが見出し語を含み、誤りではないため
  修正しない。note（「絵にする際の表現に配慮が必要」）のとおり。
- dearth・stealth・filth・mirth（th added）：維持。いずれも
  -th (2)（抽象名詞形成接尾辞）の語であることを Etymonline で確認済み
  （dearth＝dear＋-th、stealth＝steal＋-th、filth＝foul＋-th、
  mirth＝merry＋-th 相当の古英語 myrgþ）。
- mythology（ology added）：維持。意味「神話、神話学」は、神話そのもの
  と神話学の両方を含むが、mytho-＋-logy の形成は正しく、他の -ology
  語と区別できる。
- technology（ology added）：維持。techno-＋-logy の形成は正しい。
  CEFR-J A1・NGSL 563位を確認（added の語のため note の変更なし）。

## 意味が近い語の扱い（クイズの衝突）

Batch 5 と同じく、意味が完全重複する語は落とし、日本語の意味が
区別できる語は維持する。パック間の同一意味はクイズがパック内出題の
ため対応不要。

- width（th「幅」）vs breadth（th「幅、広さ」）：上記 KEPT 参照。
  完全重複ではないため維持する。
- capitalism（ism「資本主義」）vs socialism（ism「社会主義」）vs
  communism（ism「共産主義」）：体制の違いで区別できるため維持する。
- egoism（ism「利己主義」）vs altruism（ism「利他主義」）：
  対義語で区別できるため維持する。
- vegetarianism（ism「菜食主義」）vs veganism（ism「完全菜食主義」）：
  動物性食品の範囲で区別できるため維持する。
- terrorism（ism「テロリズム」）vs vandalism（ism「器物損壊」）：
  目的・規模で区別できるため維持する。
- organism（ism「生物」）vs mechanism（ism「仕組み」）：
  生物と仕組みで区別できるため維持する。
- dentist（ist「歯医者」）vs optometrist（ist「検眼士」）：
  対象（歯・目）で区別できるため維持する。
- chemist（ist「化学者、薬剤師」）vs physicist（ist「物理学者」）vs
  biologist（ist「生物学者」）vs psychologist（ist「心理学者」）vs
  economist（ist「経済学者」）：分野で区別できるため維持する。
- geology（ology video「地質学」）vs geography（存在しない）：
  対象外。geology と他の -ology 語は分野で区別できる。
- goddess（ess「女神」）vs priestess（ess「巫女、女性司祭」）vs
  prophetess（ess「女預言者」）：役割で区別できるため維持する。
- duchess（ess「公爵夫人」）vs countess（ess「伯爵夫人」）vs
  baroness（ess「男爵夫人」）：爵位で区別できるため維持する。
- lioness（ess「雌ライオン」）vs tigress（ess「雌トラ」）：
  動物種で区別できるため維持する。
- fertile（ile video「肥沃な」）vs sterile（ile「不妊の、無菌の、
  不毛な」）：対義語で区別できるため維持する。
- infantile（ile「幼児の、幼稚な」）vs juvenile（ile「青少年の、
  子どもっぽい」）：上記 KEPT 参照。
- docile（ile「従順な」）vs servile（ile「奴隷的な、卑屈な」）：
  docile は「教えやすい・素直」、servile は「卑屈な服従」で
  区別できるため維持する。

## 例文について

- PDF 抽出の行つなぎによる空白欠落は、抽出時の修復で解消済み
  （英語は空白で、日本語は無空白でつないだ）。clean JSON に
  空白欠落の残存はないことを全138語で確認した。
- 活用形・複数形の例文は、Batch 5 と同じく自然な英語の例文として
  維持し、修正しない（例：tourist の "Tourists take photos by the
  lake."、cyclist の "Cyclists use the bike lane."、
  economist の "Economists forecast inflation."）。
- 例文の誤りはなかったため、新規作成・大幅修正した例文はない。
  senile の例文（"The word describes senile decline."）は辞書的な
  言い回しだが見出し語を含み誤りではないため、そのままとした。

## how: null について

生データでは 7件のエントリで how が null（prism・smile・breath・
cloth・earth・path・truthfulness）。いずれも DROP したため、
**最終の how null は 0件**（key は存在、値は null のエントリなし）。
文字列 "null" の how は 0件だったため、変換は不要だった。

## コーパス照合結果（語ごと）

CEFR-J Wordlist v1.5・NGSL 1.2 との照合（単語と完全一致、
大文字小文字を区別しない）。最終 121語のうち CEFR 収録は 45語、
NGSL 収録は 20語、両方 19語、どちらもなし 75語。
（NGSL の順位は `tools/ngsl-rank.csv` の収録有無と順位で確認。
CEFR-J のレベルは品詞ごとに複数ある場合は最も低いもの。）

| 接尾辞 | 語 | CEFR-J | NGSL |
|---|---|---|---|
| ism | tourism | **B1** | 2628 |
| ism | realism | — | — |
| ism | optimism | **B2** | — |
| ism | heroism | — | — |
| ism | patriotism | **B2** | — |
| ism | capitalism | — | — |
| ism | socialism | — | — |
| ism | communism | — | — |
| ism | idealism | — | — |
| ism | pessimism | — | — |
| ism | journalism | **B2** | — |
| ism | criticism | **B2** | 1956 |
| ism | racism | **B2** | — |
| ism | sexism | **B2** | — |
| ism | egoism | — | — |
| ism | altruism | — | — |
| ism | vegetarianism | — | — |
| ism | veganism | — | — |
| ism | terrorism | **B1** | — |
| ism | vandalism | — | — |
| ism | organism | **B1** | — |
| ism | mechanism | — | 1862 |
| ist | artist | **B1** | 1183 |
| ist | scientist | **A1** | 1409 |
| ist | tourist | **A2** | 1486 |
| ist | dentist | **A2** | — |
| ist | pianist | — | — |
| ist | guitarist | **B1** | — |
| ist | cyclist | **B2** | — |
| ist | journalist | **B1** | 1939 |
| ist | novelist | **B1** | — |
| ist | chemist | **B1** | — |
| ist | physicist | — | — |
| ist | biologist | — | — |
| ist | psychologist | **A2** | — |
| ist | economist | **B2** | — |
| ist | receptionist | **A2** | — |
| ist | typist | — | — |
| ist | florist | — | — |
| ist | optometrist | — | — |
| ist | specialist | **B1** | 2063 |
| ist | optimist | **B2** | — |
| ist | pessimist | **B2** | — |
| ist | realist | — | — |
| ology | geology | **B1** | — |
| ology | ecology | **B1** | — |
| ology | psychology | **B2** | — |
| ology | zoology | — | — |
| ology | archaeology | — | — |
| ology | meteorology | — | — |
| ology | sociology | — | — |
| ology | anthropology | — | — |
| ology | technology | **A1** | 563 |
| ology | mythology | — | — |
| ology | pathology | — | — |
| ology | hydrology | — | — |
| ology | physiology | — | — |
| ology | pharmacology | — | — |
| ology | criminology | — | — |
| ology | mineralogy | — | — |
| ology | immunology | — | — |
| ology | entomology | — | — |
| ology | ontology | — | — |
| ology | terminology | — | — |
| ess | actress | **B1** | — |
| ess | waitress | **A1** | — |
| ess | princess | **A1** | — |
| ess | lioness | — | — |
| ess | tigress | — | — |
| ess | duchess | — | — |
| ess | empress | — | — |
| ess | goddess | **B1** | — |
| ess | hostess | — | — |
| ess | poetess | — | — |
| ess | heiress | — | — |
| ess | stewardess | — | — |
| ess | countess | — | — |
| ess | baroness | — | — |
| ess | abbess | — | — |
| ess | governess | — | — |
| ess | seamstress | — | — |
| ess | huntress | — | — |
| ess | authoress | — | — |
| ess | patroness | — | — |
| ess | prophetess | — | — |
| ess | priestess | — | — |
| th | strength | **A2** | 1263 |
| th | growth | **B1** | 678 |
| th | length | **B1** | 1317 |
| th | width | **B2** | — |
| th | depth | **B1** | 2224 |
| th | health | **A1** | 475 |
| th | wealth | **A2** | 2187 |
| th | truth | **A2** | 1102 |
| th | youth | **A2** | 1603 |
| th | death | **A2** | 505 |
| th | birth | **A1** | 1526 |
| th | breadth | — | — |
| th | stealth | — | — |
| th | filth | — | — |
| th | mirth | — | — |
| th | sloth | — | — |
| th | dearth | — | — |
| ile | fragile | — | — |
| ile | mobile | **A1** | 1738 |
| ile | fertile | — | — |
| ile | agile | — | — |
| ile | hostile | — | — |
| ile | docile | — | — |
| ile | juvenile | — | — |
| ile | senile | — | — |
| ile | ductile | — | — |
| ile | tactile | **B2** | — |
| ile | versatile | — | — |
| ile | volatile | — | — |
| ile | futile | — | — |
| ile | sterile | — | — |
| ile | infantile | — | — |
| ile | febrile | — | — |
| ile | virile | — | — |
| ile | servile | — | — |

（DROP した17語：prism・biology（CEFR-J B1）・warmth（CEFR-J B1）・
astronomy（CEFR-J B2）・botany（CEFR-J B2）・path（CEFR-J A2・
NGSL 1295位）・cloth（CEFR-J A1）・earth（CEFR-J A2・NGSL 1288位）・
breath（CEFR-J B1・NGSL 1611位）・truthfulness（CEFR-J B2）・
smile（CEFR-J A1・NGSL 990位）・textile・missile（CEFR-J B2）・
reptile・projectile・idealists・duchesses。）

## パック数・語数（最終）

- ism: video 3 + added 19 = 22
- ist: video 3 + added 19 = 22
- ology: video 3 + added 17 = 20
- ess: video 3 + added 19 = 22
- th: video 3 + added 14 = 17
- ile: video 3 + added 15 = 18
- 合計：**121語**（video 18 + added 103）。既存 2,028語と合わせて
  **2,149語**。
- ピクトグラム：121語分＋接尾辞サムネイル 6個＝127個
  （最終 121語はいずれも既存ピクトグラムなしのため全て新規。
  `assets/pictos/`（2,111ファイル）に最終121語のファイルは存在しない
  ことを確認済み。）
- コーパス（最終 121語）：CEFR 45語（A1 7・A2 9・B1 16・B2 13）、
  NGSL 20語、両方 19語、どちらもなし 75語。
  （CEFR の内訳：A1 — birth・health・mobile・princess・scientist・
  technology・waitress／A2 — death・dentist・psychologist・
  receptionist・strength・tourist・truth・wealth・youth／B1 — actress・
  artist・chemist・depth・ecology・geology・goddess・growth・guitarist・
  journalist・length・novelist・organism・specialist・terrorism・
  tourism／B2 — criticism・cyclist・economist・journalism・optimism・
  optimist・patriotism・pessimist・psychology・racism・sexism・tactile・
  width。詳細は上記の語ごと表を参照。）

## パックのメタ情報

6パックの id / label / meaning / statement / picto / kind /
stars / next チェーンはビルド時に決定すること（本ドキュメントでは
定めない）。Batch 5 の run1 文書と同じ扱い。命名の前例：
準2級は `pre2-`、準2級プラスは `pre2plus-`、2級は `grade2-`。
意味（statement）は各接尾辞の意味：-ism「〜主義・〜の性質」、
-ist「〜主義者・〜の人」、-ology「〜学・〜の研究」、-ess「女性の〜」、
-th「〜であること」、-ile「〜できる・〜の性質の」
（いずれもブリーフの通り）。

## 状態ファイルの訂正（expansion-driver-state.md 6C 完了の記述）

状態ファイルの 6C 完了の記述（2026-12-25 09:42）は概ね正しいが、
本検証で以下のとおり補足・訂正する。ビルド担当は訂正後の数値を使うこと。

- 「video 18語（-ism 3：tourism・realism・optimism／-ist 3：artist・
  scientist・tourist／-ology 3：biology・ecology・psychology／-ess 3：
  actress・waitress・princess／-th 3：strength・growth・length／
  -ile 3：fragile・mobile・fertile）」→ 1語だけ異なる。
  **-ology の video は biology ではなく geology**
  （biology は既存 pre1-bio パックと重複するため DROP し、added の
  geology を video へ昇格）。他の 5パックの video 3語は正しい。
- 「追加120語（各接尾辞20語）＝計138語」→ 抽出結果と一致する。
  ただし video/added の重複 4語（scientist・tourist・psychology・
  fertile）が video と added の両方に出現していたため、ユニーク語は
  138語のまま、スロット数は 142。最終は DROPS 17語を除いて
  **121語**（video 18＋added 103）。
- 「video 条件付きは18語すべて」→ 正しくない。**13語は CEFR-J で
  2級レベル確認済み**（tourism B1・artist B1・scientist A1・tourist A2・
  geology B1・ecology B1・actress B1・waitress A1・princess A1・
  strength A2・growth B1・length B1・mobile A1）で、note の条件付きを
  外した。**条件付きのままは 5語**（realism・optimism・psychology・
  fragile・fertile）。optimism・psychology は CEFR-J B2
  （2級の1つ上のため条件付きを維持）。
- 「Gemini 確認表で修正・差し替え推奨10語（prism・astronomy・botany・
  path・cloth・earth・smile・idealists・duchesses・truthfulness ほか）」
  → 10語すべて DROP を確認済み。さらに **7語を追加で DROP**
  （biology・warmth＝既存 data.json との重複、breath＝語根、seamstress
  は維持、textile・missile・reptile・projectile＝名詞用法が一般的）。
  seamstress は DROP せず維持（seamster＋-ess は辞書確認済み）。
  projectile は任務文の指定 3語にはないが、同じ基準で DROP した。
- 「Batch 6 全ラン完了（6A 138語＋6B 101語＋6C 138語＋6D 132語＋
  6E 161語＝計670語、30接尾辞）」→ 6C の最終は 138語ではなく
  **121語**。Batch 6 全体の最終語数は各ランの検証後に確定する。
- 任務文の「data.json は現在 v1.10.0」について：data.json の
  meta.version は **1.11.0**（110パック、2,028語は一致）。
  既存語のユニーク数（小文字化）は 2,000語。

## 検証に使った辞書ソース

- Etymonline（Online Etymology Dictionary）：
  prism・botany・smile・seamstress・breath・breathe・dearth・sloth・
  stealth・-th (2)（接尾辞項）・astronomy（Wikipedia 経由の同項も参照）。
- Merriam-Webster：prism・astronomy・smile・breath。
- Oxford Advanced Learner's Dictionary：prism・seamstress・filth。
- Dictionary.com：botany・seamstress・truthful（truthfulness 項）・
  breath。
- Wiktionary：prism・path・cloth（語根確認）・dearth・stealth・
  mirth・seamstress・-ilis（接尾辞項）・-þ（接尾辞項）。
- Collins：seamstress・-ile（接尾辞項）。
- Wikipedia：astronomy（語源節：astro-＋-nomia）。
- OUP blog「"Breath" and "breathe"」：breath（古英語 brǣþ「におい・
  蒸気」、breathe は後発の派生）。
- Greek and Latin Roots（eCampusOntario / BCcampus Pressbooks）§87：
  -ilis（-ile）の形成と missile・projectile・reptile・textile の語源
  （missile＝mittere・missus＋-ilis「送ることができるもの」、
  projectile＝pro-ject-＋-ilis「前に投げ出されるもの」）。
- WordReference：missile（名詞用法・形容詞用法）、path。
- コーパス：CEFR-J Wordlist v1.5（`tools/cefr-j-wordlist-v1.5.csv`）、
  NGSL 1.2（`tools/ngsl-rank.csv`）。

## 検証できなかった点

- 辞書で個別に確認したのは以下の語：条件付き video 18語（biology を
  含む。geology は CEFR-J B1 で確認）＋DROPS 候補 17語のうち
  辞書確認を要する 15語（prism・astronomy・botany・path・cloth・
  earth・breath・truthfulness・smile・seamstress・textile・missile・
  reptile・projectile・idealists／duchesses は複数形のため辞書確認は
  不要と判断）＋parts 修正対象 34語のうち語源確認を要するもの
  （dearth・sloth・stealth・filth・mirth の -th 形成、seamstress の
  -ess 形成）＋意味の近い語の区別確認。残りの added 語は、表層の
  分解が語を組み立てられること（parts 連結チェック）と標準的な
  ギリシャ語・ラテン語・古英語の語形成に基づいて採用した。
  個別の辞書ページを開いての確認はしていない。
- Oxford 3000／5000 での video 語の級確認は今回は行っていない。
  13語は CEFR-J（A1・A2・B1）で確認済み。残り5語の video 語は
  CEFR-J B2（optimism・psychology）または CEFR-J・NGSL 未収録
  （realism・fragile・fertile）のため条件付きのままとした。
- NGSL の順位は `tools/ngsl-rank.csv`（2809語）の収録有無と順位で
  確認し、個別の順位は最終 121語についてのみ記録した。
- CEFR-J・NGSL の未収録は「その級でない」ことの証明にはならない
  （Batch 4 の dialogue と同じ注意）。
- 修正した例文はない（例文の誤りはなかった）。how・note の修正文は
  辞書の用例からの引用ではなく原文の修復・追加である。動画制作時に
  台本側と突き合わせること。
- projectile の DROP は任務文の指定 3語（textile・missile・reptile）
  にはない判断で、同じ「名詞用法が一般的」という基準を適用したもの。
  復活させる場合はこの判断を覆すこと。
- cloth の語源は古英語 clāþ（語根）として扱った。個別の辞書ページは
  開いていないが、Gemini 自身の「分解不可」の注記と -th 接尾辞の
  形成パターン（形容詞・動詞＋-th）に当てはまらないことから DROP
  と判断した。

