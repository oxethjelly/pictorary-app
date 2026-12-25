# 総合パック化（v1.16.0）— 重複除去の決定記録

統合前 data.json v1.12.0（140パック／2644語）→ 統合後 v1.16.0（137パック／2616語）。
除去した重複は 28語（inter- 12語・pro- 16語）。cent- は重複語なし。
 kept の決め方：語彙・意味・例文・CEFR レベルなどの情報が最も完全なエントリを残す
（examples 数×2＋level＋freqRank＋how＋note で採点。同点の場合は3級パック側を採用）。
video は両方の OR（videoGrades に両方の級が入る）。意味・分解・橋渡しの文言が
両エントリで違う場合は、kept 側を採用し、dropped 側の値をここに記録する。

## 旧パックID → 新パックID

| 旧ID | 新ID | 備考 |
|---|---|---|
| pre2-inter | inter | 3級 inter パックに統合 |
| pre2-pro | pro | 3級 pro パックに統合 |
| grade2-cent | cent | 3級 cent パックに統合 |

## 除去した重複28語

### interact（inter-、grades ['g3', 'pre2']、videoGrades ['pre2']）

- 残したエントリ：interact (pre2-inter)
- 除去したエントリ：inter
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - how："「相互に＋行動する」→「交流する」" ← "相互に行動する→交流する"
  - examples：[{"en": "Students interact with each other in class.", "ja": "生徒たちは授業中にお互いに交流します。"}] ← [{"en": "Students interact with each other.", "ja": "生徒たちは互いに交流する。"}]
  - note："3級の3語（international, internet, interview）と非重複" ← null

### interrupt（inter-、grades ['g3', 'pre2']、videoGrades ['pre2']）

- 残したエントリ：interrupt (pre2-inter)
- 除去したエントリ：inter
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："中断する、さえぎる" ← "遮る"
  - how："「間に割り込んで＋壊す」→「中断する」" ← "間に入って壊す→遮る"
  - examples：[{"en": "Please do not interrupt me while I am speaking.", "ja": "私が話している間はさえぎらないでください。"}] ← [{"en": "Please do not interrupt the speaker.", "ja": "話す人の邪魔をしないでください。"}]
  - note："3級の3語と非重複" ← null

### interchange（inter-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：interchange (inter)
- 除去したエントリ：pre2-inter
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："立体交差" ← "交換する、インターチェンジ"
  - how："道路が互いにつながる場所→立体交差" ← "「相互に＋変える」→「交換する」"
  - examples：[{"en": "Exit at the next interchange.", "ja": "次のインターチェンジで降りてください。"}] ← [{"en": "People interchange ideas in a discussion.", "ja": "人々は議論で意見を交換する。"}]

### interconnect（inter-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：interconnect (inter)
- 除去したエントリ：pre2-inter
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："相互接続する" ← "相互に接続する"
  - parts：[{"t": "inter-", "g": "互いに"}, {"t": "connect", "g": "つなぐ"}] ← [{"t": "inter-", "g": "相互に"}, {"t": "connect", "g": "つなぐ"}]
  - how："互いにつなぐ→相互接続する" ← "「相互に＋つなぐ」→「相互に接続する」"
  - examples：[{"en": "Sensors interconnect across the room.", "ja": "センサーが部屋中で相互接続する。"}] ← [{"en": "The two buildings are interconnected by a bridge.", "ja": "その2つの建物は橋で相互につながっています。"}]

### intersection（inter-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：intersection (inter)
- 除去したエントリ：pre2-inter
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - parts：[{"t": "inter-", "g": "互いに"}, {"t": "sect", "g": "切る"}] ← [{"t": "inter-", "g": "間に"}, {"t": "sect", "g": "切る"}]
  - how："互いに切り合う場所→交差点" ← "「間を＋切る（交差する）」→「交差点」"
  - examples：[{"en": "Turn left at the next intersection.", "ja": "次の交差点で左折してください。"}] ← [{"en": "Turn left at the next intersection.", "ja": "次の交差点を左に曲がってください。"}]

### interval（inter-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：interval (inter)
- 除去したエントリ：pre2-inter
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - parts：[{"t": "inter-", "g": "間に"}, {"t": "val", "g": "囲い・壁"}] ← [{"t": "inter-", "g": "間に"}, {"t": "val", "g": "防壁（ラテン語由来）"}]
  - examples：[{"en": "Trains run at ten-minute intervals.", "ja": "電車は10分間隔で運行している。"}] ← [{"en": "Trains run at ten-minute intervals.", "ja": "電車は10分間隔で運行しています。"}]
  - note："橋渡しなし" ← "抽象的でやや絵にしにくい（時計や区切り線の図で表現する必要あり）"

### interface（inter-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：interface (inter)
- 除去したエントリ：pre2-inter
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - how："向かい合う面→接点" ← "「間の＋面」→「接点、接続画面」"
  - examples：[{"en": "The app has a simple interface.", "ja": "そのアプリのインターフェースはシンプルだ。"}] ← [{"en": "This app has a very simple user interface.", "ja": "このアプリはとてもシンプルなユーザーインターフェースです。"}]
  - note："やや抽象的でピクトグラム化しにくい" ← null

### interlock（inter-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：interlock (inter)
- 除去したエントリ：pre2-inter
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："かみ合う" ← "連動させる、かみ合わせる"
  - parts：[{"t": "inter-", "g": "互いに"}, {"t": "lock", "g": "錠・かむ"}] ← [{"t": "inter-", "g": "相互に"}, {"t": "lock", "g": "錠をかける、固定する"}]
  - how："互いにかみ合わせる→かみ合う" ← "「相互に＋固定する」→「かみ合わせる」"
  - examples：[{"en": "The puzzle pieces interlock tightly.", "ja": "パズルのピースがしっかりかみ合う。"}] ← [{"en": "The puzzle pieces interlock tightly.", "ja": "パズルのピースはしっかりとかみ合います。"}]

### interstate（inter-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：interstate (inter)
- 除去したエントリ：pre2-inter
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："州間の" ← "州際（の）、州間高速道路"
  - how："州と州の間の→州間の" ← "「州と州の＋間の」→「州間の」"
  - examples：[{"en": "Trucks drive on the interstate highway.", "ja": "トラックは州間高速道路を走る。"}] ← [{"en": "We drove along the interstate highway.", "ja": "私たちは州間高速道路を走りました。"}]

### intermission（inter-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：intermission (inter)
- 除去したエントリ：pre2-inter
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："幕間" ← "幕間、休憩時間"
  - parts：[{"t": "inter-", "g": "間に"}, {"t": "mission", "g": "送り出すこと"}] ← [{"t": "inter-", "g": "間に"}, {"t": "miss", "g": "送る、置く"}]
  - examples：[{"en": "We bought drinks during the intermission.", "ja": "幕間に飲み物を買った。"}] ← [{"en": "There is a fifteen-minute intermission between acts.", "ja": "幕と幕の間に15分の休憩時間があります。"}]
  - note："橋渡しなし" ← null

### intertwine（inter-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：intertwine (inter)
- 除去したエントリ：pre2-inter
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："絡み合う" ← "からみ合わせる、織り交ぜる"
  - parts：[{"t": "inter-", "g": "互いに"}, {"t": "twine", "g": "よる・巻く"}] ← [{"t": "inter-", "g": "相互に"}, {"t": "twine", "g": "より合わせる"}]
  - how："互いに絡みつく→絡み合う" ← "「相互に＋より合わせる」→「からみ合わせる」"
  - examples：[{"en": "Vines intertwine around the fence.", "ja": "つるがフェンスに絡み合う。"}] ← [{"en": "The vines intertwine around the fence.", "ja": "つるがフェンスの周りにからみ合っています。"}]

### intercontinental（inter-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：intercontinental (inter)
- 除去したエントリ：pre2-inter
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - how："大陸と大陸の間の→大陸間の" ← "「大陸の＋間の」→「大陸間の」"
  - examples：[{"en": "They booked an intercontinental flight.", "ja": "彼らは大陸間フライトを予約した。"}] ← [{"en": "We booked an intercontinental flight to Europe.", "ja": "私たちはヨーロッパ行きの大陸間フライトを予約しました。"}]

### progress（pro-、grades ['g3', 'pre2']、videoGrades ['pre2']）

- 残したエントリ：progress (pre2-pro)
- 除去したエントリ：pro
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："進歩、前進" ← "進歩"
  - parts：[{"t": "pro-", "g": "前に"}, {"t": "gress", "g": "進む、歩く"}] ← [{"t": "pro-", "g": "前に"}, {"t": "gress", "g": "歩く・進む"}]
  - how："「前に＋進む」→「進歩、前進」" ← "前に進む→進歩"
  - examples：[{"en": "You have made great progress in English.", "ja": "あなたは英語で大きな進歩を遂げました。"}] ← [{"en": "She is making good progress in English.", "ja": "彼女は英語で順調に進歩している。"}]
  - note："3級の3語（program, project, produce）と非重複。準2級レベル" ← null

### promote（pro-、grades ['g3', 'pre2']、videoGrades ['pre2']）

- 残したエントリ：promote (pro)
- 除去したエントリ：pre2-pro
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："昇進させる" ← "促進する、昇進させる"
  - how："前へ動かす→昇進させる" ← "「前に＋動かす」→「促進する、昇進させる」"
  - examples：[{"en": "They promoted her to manager.", "ja": "彼らは彼女をマネージャーに昇進させた。"}] ← [{"en": "The campaign aims to promote recycling.", "ja": "そのキャンペーンはリサイクルを促進することを目的としています。"}]
  - note："やや抽象的" ← "3級の3語と非重複。準2級レベル"

### protect（pro-、grades ['g3', 'pre2']、videoGrades ['pre2']）

- 残したエントリ：protect (pre2-pro)
- 除去したエントリ：pro
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："保護する、守る" ← "守る"
  - how："「前を＋覆う」→「守る、保護する」" ← "前で覆う→守る"
  - examples：[{"en": "Wear a helmet to protect your head.", "ja": "頭を守るためにヘルメットをかぶってください。"}] ← [{"en": "Wear a helmet to protect your head.", "ja": "頭を守るためにヘルメットをかぶりなさい。"}]
  - note："3級の3語と非重複。準2級レベル" ← null

### proceed（pro-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：proceed (pro)
- 除去したエントリ：pre2-pro
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："進む" ← "進む、続行する"
  - parts：[{"t": "pro-", "g": "前に"}, {"t": "ceed", "g": "行く"}] ← [{"t": "pro-", "g": "前に"}, {"t": "ceed", "g": "行く、進む"}]
  - how："前に行く→進む" ← "「前に＋行く」→「進む、続行する」"
  - examples：[{"en": "Please proceed to the next gate.", "ja": "次のゲートへお進みください。"}] ← [{"en": "Please proceed to the next step.", "ja": "次のステップに進んでください。"}]

### provide（pro-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：provide (pro)
- 除去したエントリ：pre2-pro
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："提供する" ← "提供する、供給する"
  - examples：[{"en": "The hotel provides free breakfast.", "ja": "そのホテルは無料の朝食を提供している。"}] ← [{"en": "The hotel provides free breakfast.", "ja": "そのホテルは無料の朝食を提供します。"}]
  - note："橋渡しなし（語源は「前もって見る→準備する→提供する」）。やや抽象的" ← null

### propose（pro-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：propose (pro)
- 除去したエントリ：pre2-pro
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："提案する" ← "提案する、申し込む"
  - how："前に置く（差し出す）→提案する" ← "「前に＋置く」→「提案する」"
  - examples：[{"en": "He proposed a new plan.", "ja": "彼は新しい計画を提案した。"}] ← [{"en": "She proposed a new idea at the meeting.", "ja": "彼女は会議で新しいアイデアを提案しました。"}]
  - note："やや抽象的" ← null

### promise（pro-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：promise (pro)
- 除去したエントリ：pre2-pro
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - how："前に送り出す→約束する" ← "「（言葉を）前に＋送る」→「約束する」"
  - examples：[{"en": "I promise to call you tonight.", "ja": "今夜電話すると約束します。"}] ← [{"en": "He promised to arrive on time.", "ja": "彼は時間通りに着くと約束しました。"}]
  - note："やや抽象的" ← null

### protest（pro-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：protest (pro)
- 除去したエントリ：pre2-pro
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - how："前で公に証言する→抗議する" ← "「人前で＋主張する」→「抗議する」"
  - examples：[{"en": "People gathered to protest the decision.", "ja": "人々はその決定に抗議するために集まった。"}] ← [{"en": "Citizens gathered to protest the new law.", "ja": "市民たちは新しい法律に抗議するために集まりました。"}]

### process（pro-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：process (pro)
- 除去したエントリ：pre2-pro
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："過程" ← "過程、処理する"
  - parts：[{"t": "pro-", "g": "前に"}, {"t": "cess", "g": "行く"}] ← [{"t": "pro-", "g": "前に"}, {"t": "cess", "g": "行く、進む"}]
  - how："前に進んでいくこと→過程" ← "「前に＋進むこと」→「過程」"
  - examples：[{"en": "Learning a language is a slow process.", "ja": "言語を学ぶのは時間のかかる過程だ。"}] ← [{"en": "Learning a language is a slow process.", "ja": "言語を学ぶことは時間のかかる過程です。"}]
  - note："抽象的" ← "抽象的でやや絵にしにくい"

### prohibit（pro-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：prohibit (pro)
- 除去したエントリ：pre2-pro
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - parts：[{"t": "pro-", "g": "前に"}, {"t": "hibit", "g": "持つ・止める"}] ← [{"t": "pro-", "g": "前に"}, {"t": "hibit", "g": "持つ、保つ"}]
  - how："前で止める→禁止する" ← "「前に（手を出して）＋止める」→「禁止する」"
  - examples：[{"en": "Signs prohibit smoking here.", "ja": "標識がここでの喫煙を禁止している。"}] ← [{"en": "Smoking is strictly prohibited here.", "ja": "ここでは喫煙が固く禁じられています。"}]

### propel（pro-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：propel (pro)
- 除去したエントリ：pre2-pro
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："推進する" ← "推進する、前に押し進める"
  - parts：[{"t": "pro-", "g": "前に"}, {"t": "pel", "g": "押す"}] ← [{"t": "pro-", "g": "前に"}, {"t": "pel", "g": "押す、追う"}]
  - how："前に押す→推進する" ← "「前に＋押す」→「推進する」"
  - examples：[{"en": "Engines propel the boat forward.", "ja": "エンジンがボートを前に推進する。"}] ← [{"en": "Wind propels the sailboat across the lake.", "ja": "風がヨットを湖の向こうへ押し進めます。"}]

### proclaim（pro-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：proclaim (pro)
- 除去したエントリ：pre2-pro
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："宣言する" ← "宣言する、布告する"
  - how："公の前で叫ぶ→宣言する" ← "「人前で＋叫ぶ」→「宣言する」"
  - examples：[{"en": "The mayor proclaimed a holiday.", "ja": "市長は祝日を宣言した。"}] ← [{"en": "The mayor proclaimed a city holiday.", "ja": "市長は市の祝日を宣言しました。"}]

### prolong（pro-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：prolong (pro)
- 除去したエントリ：pre2-pro
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："延長する" ← "長引かせる、延長する"
  - how："前に長く伸ばす→延長する" ← "「前に＋長く伸ばす」→「長引かせる」"
  - examples：[{"en": "They decided to prolong their stay.", "ja": "彼らは滞在を延長することにした。"}] ← [{"en": "Good care can prolong the life of the battery.", "ja": "丁寧な扱いはバッテリーの寿命を延ばすことができます。"}]

### prospect（pro-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：prospect (pre2-pro)
- 除去したエントリ：pro
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："見通し、展望" ← "眺め"
  - how："「前（未来）を＋見ること」→「見通し、展望」" ← "前を見る→眺め"
  - examples：[{"en": "The job offers good prospects for growth.", "ja": "その仕事は成長の良い見通しを提供しています。"}] ← [{"en": "The hilltop offers a wide prospect.", "ja": "丘の上からは広い眺めが見える。"}]
  - note："抽象的でやや絵にしにくい" ← null

### protrude（pro-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：protrude (pro)
- 除去したエントリ：pre2-pro
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："突き出る" ← "突き出る、飛び出る"
  - parts：[{"t": "pro-", "g": "前に"}, {"t": "trude", "g": "押す・突き出す"}] ← [{"t": "pro-", "g": "前に"}, {"t": "trude", "g": "押す、突き出す"}]
  - how："前に突き出す→突き出る" ← "「前に＋突き出す」→「突き出る」"
  - examples：[{"en": "Rocks protrude from the cliff.", "ja": "岩が崖から突き出ている。"}] ← [{"en": "A sharp rock protruded from the wall.", "ja": "尖った岩が壁から突き出ていました。"}]

### profile（pro-、grades ['g3', 'pre2']、videoGrades —）

- 残したエントリ：profile (pre2-pro)
- 除去したエントリ：pro
- 両エントリで違ったフィールド（残した値 ← 除去した値）：
  - meaning："横顔、輪郭、経歴" ← "横顔"
  - parts：[{"t": "pro-", "g": "前に"}, {"t": "file", "g": "線（ラテン語 filum 由来）"}] ← [{"t": "pro-", "g": "前に"}, {"t": "file", "g": "線（糸）"}]
  - how："「前に描かれた＋線」→「横顔、輪郭」" ← "前に引く輪郭線→横顔"
  - examples：[{"en": "She updated her profile on the website.", "ja": "彼女はウェブサイトのプロフィールを更新しました。"}] ← [{"en": "Draw a profile of her face.", "ja": "彼女の横顔を描きなさい。"}]
  - note："語根 file（線）との結びつきがやや間接的" ← null

## 統合後のパック

- inter：33語、video 6語、grades の内訳：{('g3',): 11, ('g3', 'pre2'): 12, ('pre2',): 10}
- pro：29語、video 6語、grades の内訳：{('g3',): 7, ('g3', 'pre2'): 16, ('pre2',): 6}
- cent：31語、video 4語、grades の内訳：{('g3',): 20, ('g2',): 11}

## 既知の注意点（統合で生じたもの・データは変えていない）

- cent- パック内で意味が重複する2語がある：centurion（3級）と centenier（2級）はいずれも「百人隊長」。両方とも辞書の意味のままで、意味の書き換えはしていない（新しい意味は作らないというルールのため）。クイズ（単語→意味）で、まれに2つの選択肢が同じ「百人隊長」になることがある。意味の書き分けが必要なら、辞書で直接確認してから別途対応すること。

## 学年タグ別の単語数（タグの延べ数）

- 3級（g3）：378語、うち動画語 50語
- 準2級（pre2）：687語、うち動画語 93語
- 準2級プラス（pre2plus）：542語、うち動画語 86語
- 2級（g2）：500語、うち動画語 84語
- 準1級（pre1）：537語、うち動画語 90語
- 1級（g1）：0語、うち動画語 0語