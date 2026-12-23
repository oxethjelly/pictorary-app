# Batch 3 決定事項（準2級プラス接頭辞 6パック・Run 3C）

対象：per-・peri-・poly-・sur-・ultra-・photo-。
抽出元：`gemini-grade-pre2plus-prefix-run3-pymupdf.txt`
（ブリーフ：`gemini-brief-grade-pre2plus-prefix-run3.md`）。
抽出はエントリ単位のパース＋複数コピーのマージで行った
（下記「抽出について」を参照）。
data.json は変更していない。

## 抽出について（PDF 抽出のアーティファクト）

- 抽出元テキストには 12個の `{"prefix": ...}` オブジェクト
  （6接頭辞×2コピー）が含まれるが、**第1コピーは
  切り詰め・混線している**。原因は PyMuPDF 抽出時の
  `expand_more` による折りたたみ表示と `SUKYOJUKU`
  ウォーターマーク行の混入で、閉じ `}` や `,` が欠落した
  エントリがある。オブジェクト単位のパースでは隣の
  オブジェクトを飲み込むため、**エントリ単位でパースし、
  2コピー分を単語ごとにマージ**して復元した。
- persuade（per- video）は両コピーとも閉じ `}` が欠落
  （`SUKYOJUKU` 行に置き換わっている）が、内容は両コピーで
  完全一致しており、原文から逐語で復元した。
  復元内容：意味「説得する」、parts per-（通して）+
  suade（勧める）、how「奥まで勧めて動かす」→「説得する」、
  例文 "She persuaded him to join the club."／
  「彼女は彼を説得して部活に入らせた。」、
  note「条件付き（準2級プラスの語彙枠確認は要再照合）」。
- 各エントリは PDF テキスト内に2回ずつ出現する。2回分の
  内容が食い違う6件は、隣のエントリのフィールドが混線した
  もの（下記）で、正しい方を採用した。
  - permeation：A案は pervasive の内容（意味「広まっている」、
    例文 "Smartphones have a pervasive influence."）。
    B案「浸透」（per- + meat + -ion）を採用。
  - periphrasis：A案は periodical の内容（意味「定期刊行物」）。
    B案「遠回しな表現」（peri- + phrasis）を採用。
  - photomicrograph：A案は photometer の内容（意味「光度計」）。
    B案「顕微鏡写真」（photo- + micro + graph）を採用。
  - polygamy：A案は polyphony の内容（意味「多声音楽」）。
    B案「一夫多妻・一妻多夫」（poly- + gamy）を採用。
  - polyvinyl：A案の how・例文・note が polygamy のもの。
    B案（how「多くのビニルが連なった樹脂」→「ポリビニル」、
    例文 "The pipes are made of polyvinyl chloride."）を採用。
  - ultrasonic（ultra added）：A案は video エントリ、B案は
    added エントリ（note「※video と重複のため削除推奨
    （差し替え用：ultrashort）」）。video 側を残し、
    added 側は削除した（下記 DROPS 参照）。
- 抽出アーティファクトとして除外したもの（Gemini の出力では
  ないため DROPS には数えない）：
  - sur- の added 領域に現れた survive・surpass：video 語の
    混入。Gemini の確認表の added 12語に含まれない。
  - ultra- の added 領域に現れた ultramodern：video 語の混入。
    確認表の added 20語（実質19語）に含まれない。
  - poly- の video に現れた peristalsis、ultra- の video に
    現れた surtax：他接頭辞の語の混線。peristalsis は
    peri- の added、surtax は sur- の added として正しく収録済み。
- 日本語の例文・和訳に PDF の改行由来の不要な空白が混入
  していた（例：「ピクニックにぴったりの 天気だった」）。
  全文字列を正規化済み（前後空白除去、連続空白の圧縮、
  漢字・かな同士の間の空白を除去）。

## 検証結果（生データ 118語：video 16 + added 102）

- 構造チェック：decomp 1件（pervading、下記 FIXES で解消）、
  例文1件（permit は活用形 permitted の例文で維持。
  Batch 2 の -ify・-ate と同じ扱い）、意味重複 3件
  （下記 DROPS で解消）。
- 既存 data.json（1053語）との重複：**0語**。
- パック間の重複：なし。ラン内の video/added 重複：
  ultrasonic のみ（Gemini 自身も削除推奨）。
- コーパス（最終 114語）：CEFR 19語、NGSL 12語、両方 12語、
  どちらもなし 95語。
- ピクトグラム：最終 114語はいずれも既存ピクトグラムなし
  （data.json に重複なし）のため全て新規。

## 動画の語（最終）

- per-: **perfect・perform・persuade**（変更なし）
- peri-: **period・perimeter**（2語のみ。Gemini の通り、
  非専門語で3語目が安定して見当たらないため）
- poly-: **polygon・polyester・polytechnic**（変更なし）
- sur-: **surface・survive・surpass**（変更なし）
- ultra-: **ultraviolet・ultrasonic・ultramodern**（変更なし）
- photo-: **photography・photocopy**（固定2語。変更不可）

## video 14語の条件付きについて（再確認済み）

Gemini 選定の video 14語はすべて「条件付き」
（辞書での準2級プラスレベル確認が取れていない旨の注記）。
CEFR-J で確認できたのは 6語のみ
（perfect A2・perform A2・persuade B1・period A1・
surface B1・survive A2）。残り8語
（perimeter・polygon・polyester・polytechnic・surpass・
ultraviolet・ultrasonic・ultramodern）は CEFR-J 未収録。
Batch 1・2 と同じ扱い：実在し分解が透明で基部が基本語
（または透明な語根）のものはアプリに採用し、note の
条件付きを残す。級の再確認は将来の動画制作時に行う。
辞書での確認結果：
- perfect・perform・persuade・period・perimeter・polygon・
  polyester・polytechnic・surface・survive・surpass・
  ultraviolet・ultrasonic・ultramodern はすべて辞書に載る
  一般的な語。分解も確認済み
  （persuade＝per- + suadere「勧める」、
  perimeter＝peri- + metron「測る」、
  polygon＝poly- + gonos「角」、
  polytechnic＝poly- + tekhne「技術」、
  Etymonline / Oxford / Cambridge / Merriam-Webster）。
- peri- の period は「期間」（基本語彙寄り）のため、
  動画の3語目がそろわず2語のまま。added から昇格させる
  透明で級の低い語もない（added は専門用語中心）ため、
  そのまま2語とする。

## photo- の固定 video 語について

- photography（写真を撮ること）・photocopy（コピーする）は
  ブリーフ指定の固定語。Gemini 出力は "added" のみのため、
  video エントリは台本から作った。
- 例文は台本の S5/S6 を逐語で採用
  （`goals/youtube/gemini-roadmaps/grade-pre2plus/v3-prefix-5/
  bonus-short-scbt-grade-pre2plus-photo-script-v2.md`）。
  なお、v3 台本ファイルは `goals/youtube/work/` 内にはなく、
  現行の台本は上記の script-v2（v3 フォーマットの台本 v2）。
  - photography: "She joined the photography class this term."／
    「彼女は今学期、写真の授業に参加しました。」
  - photocopy: "Please photocopy a document before the meeting."／
    「会議の前に書類をコピーしてください。」
- 分解は台本通り：photography＝photo-（光）+ graphy（書く）、
  photocopy＝photo-（光）+ copy（複写する）。
  how は台本の言明から補った
  （「光で書くこと」→「写真を撮ること」、
  「光で複写すること」→「コピーする」）。
- photography は CEFR-J A2、photocopy は B1。
  台本の FACTS テーブルでも検証済み
  （photography は Oxford 3000 B1、photocopy は Cambridge B1）。

## DROPS（除外する語・4語）

- ultrasonic（ultra- added）：video と重複（既知）。
  Gemini 自身も note で削除推奨（差し替え用：ultrashort。
  ultrashort は added に収録済み）。video 側を残す。
- photo（photo- added）：意味が photograph「写真」と完全重複。
  短縮形で parts も `photo`（光）のみと分解にならない。
  ブリーフは両方の追加を許容しているが、Batch 2 の
  grateful・fabulous と同じく完全重複は落とす。
  photograph を残す。
- polychrome（poly- added）：意味が polychromatic「多色の」と
  完全重複。辞書でも polychrome は polychromatic の同義語
  （Dictionary.com / Collins）。polychromatic を残す。
  polychrome は名詞・動詞としても使われる語で、
  パックの形容詞中心の構成とも合わない。
- ultrarunning（ultra- added）：意味が ultramarathon
  「ウルトラマラソン」と実質重複。Cambridge では
  ultra-running は「ultramarathon を含む長距離走の競技・
  活動」、ultramarathon は「そのレース」と区別されるが、
  日本語の意味がほぼ同じでクイズの選択肢として衝突する。
  ultramarathon（より具体的・標準的な語）を残す。

## FIXES（修正する語）

### parts の修正（分解が語を組み立てられる形に）

- pervading（per-）：parts を `per-` + `vade` + `-ing` →
  **per- + `vad-`（行く）+ `-ing`** に修正。
  per + vade + ing では "pervadeing" になってしまう
  （e脱落）。vad- + ing で pervading が組み立てられる。
  Batch 2 の memorize→memor- と同じ型。
  根拠：pervade＝per- + vadere「行く」
  （Merriam-Webster / Etymonline）。

## KEPT（条件付きだが維持する語）

- video 14語：上記「video 14語の条件付きについて」参照。
  すべて実在し分解が透明。note の条件付きを維持する。
- surround（sur- added）：parts は `sur-` + `round` だが、
  語源は古フランス語 suronder（Late Latin superundare
  「あふれる」）で、round は17世紀以降の綴りへの影響に
  すぎない（Etymonline 確認）。Gemini の note
  「語源はフランス語 suronder（あふれさせる）が round と
  結びついた形で、分解は不確か」を維持する。
  B1 の基本語のため維持。
- photovoltaic（photo- added）：parts は `photo-` +
  `voltaic`（電圧の）。voltaic は人名 Volta 由来で分解が
  不確か。Gemini の note「voltaic の分解は不確か」を維持する。
  確認表でも同じ指摘がある。
- pervasive（per- added）：parts は `per-` + `vas` + `-ive`。
  Etymonline 確認：pervasive は -ive + Latin pervas-
  （pervadere の過去分詞語幹）で、vas は vad の異形。
  分解は正しいため維持。pervade（vade）・pervading（vad-）
  と語幹の表記が違うのは原語の語幹変化によるもの。
- perseverant（per- added）：Cambridge 確認：formal・
  old-fashioned の形容詞「粘り強く努力し続ける」。
  persevere（per- + severus「厳しい」）+ -ant で透明。
  persevering と Cambridge では同義語扱いだが、
  日本語の意味は「不屈の」と「粘り強い」で区別できるため
  両方維持する（下記「意味が近い語の扱い」参照）。
- periphrasis・peristalsis・pericardium・perigee・
  perihelion（peri- added）：専門用語だがすべて実在する
  一般的な術語（Merriam-Webster / MeSH で確認）。
  ブリーフの通り、peri- は非専門語が少なく、見つかった
  分だけ出す方針のため維持する。note の専門用語の指摘は
  維持する。

## 意味が近い語の扱い（クイズの衝突）

Batch 1 は意味が完全重複する語を落とした
（grateful・fabulous）。以下は日本語の意味が区別できるため
維持する（クイズの選択肢には注意）。

- pervade（「行き渡る」）vs pervading（「普及している」）
  vs pervasive（「広まっている」）：動詞・現在分詞・
  形容詞の家族語。日本語が区別できるため維持するが、
  pervading と pervasive は特に近いため選択肢には注意。
- perseverant（「不屈の」）vs persevering（「粘り強い」）：
  Cambridge では同義語だが、日本語が区別できるため維持する。
- permeate（「浸透する」）vs permeation（「浸透」）：
  動詞・名詞のペア。日本語が区別できるため維持する。
- perennial（「多年草」）vs perennially（「毎年のように」）：
  名詞・副詞のペア。日本語が区別できるため維持する。
  perennially の意味は Cambridge の用例
  （"perennially time-pressed diners" など）に照らして
  「繰り返し・長く続いて」の意で、桜の例文
  （"The cherry trees bloom perennially."）と合う。
- ultracold（「超低温の」）vs ultralow（「超低い」）：
  意味は区別できる。ただし ultralow の例文和訳が
  「超低温で食品を保つ」となっており、ultracold と重なる
  印象がある。意味フィールドは区別できているため維持する。
- パック間の同一意味（クイズはパック内出題のため対応不要）：
  なし（今回のパック間に同一意味の語はない）。

## 例文について

- permit（per-）：例文 "Photos are not permitted inside." は
  活用形 permitted を使っている。Batch 2 の -ify・-ate と
  同じく、自然な英語の例文として維持し、修正しない。
- perforate（per-）：例文 "Tear along the perforated line." は
  形容詞形 perforated を使うが、見出し語の活用形として維持する。
- perish（per-）：例文 "Fresh milk will perish without
  refrigeration." の和訳は「生乳は冷蔵しないと傷む。」。
  perish には「腐る・傷む」の意味があり、例文と一致する。

## how: null について

4件のエントリで how が null（key は存在、値は null）。
内訳は surround（sur- added）、photocathode・
photolithography・photovoltaic（photo- added）。
Batch 1・2 と同じく、データモデル上は how=None を null
として許容し、ビルド時の対応は不要。

## パック数・語数（最終）

- per-: video 3 + added 20 = 23
- peri-: video 2 + added 10 = 12
- poly-: video 3 + added 19 = 22（polychrome 除外）
- sur-: video 3 + added 12 = 15
- ultra-: video 3 + added 18 = 21
  （ultrasonic・ultramodern を added から除外、ultrarunning 除外）
- photo-: video 2 + added 19 = 21（photo 除外）
- 合計：**114語**（video 16 + added 98）。既存 1053語と合わせて
  **1167語**。
- ピクトグラム：114語分＋接頭辞サムネイル 6個＝120個
  （最終 114語はいずれも既存ピクトグラムなしのため全て新規）。
- コーパス（最終 114語）：CEFR 19語、NGSL 12語、両方 12語、
  どちらもなし 95語。

## パックのメタ情報（ビルド時の参考）

- id: pre2plus-per, pre2plus-peri, pre2plus-poly, pre2plus-sur,
  pre2plus-ultra, pre2plus-photo（既存の pre2- 命名に準拠。
  最終決定はビルド時）
- label: per-, peri-, poly-, sur-, ultra-, photo-
- meaning: 通して／完全に / 周りに／周囲の / 多くの /
  上に／越えて / 超えて／極端に / 光
- kind: 'prefix'
- stars: 3（準2級プラス。v1.6.0 で星システム廃止済みの
  ため、ビルド時の扱いは既存パックに準拠）

## 検証できなかった点

- video 14語の英検準2級プラスレベルの確認は取れていない
  （上記の通り条件付きのまま。将来の動画制作時に再確認）。
- 辞書で直接確認したのは video 16語と、分解・意味・実在に
  疑義のあった added 語（persuade・pervade 系・perennially・
  perseverant・surround・surfeit・surname・polychrome・
  polychromatic・ultrarunning・ultramarathon・photoperiod・
  phototropism・photoreceptor・peristalsis・surprint・
  photocathode を含む）。残りの added 語は、構造チェック
  （実在らしい綴り・parts の連結・例文の含有）と CEFR-J・
  NGSL 照合で確認したが、辞書を1語ずつ引いたわけではない。
  特に peri- の専門用語群と photo- の専門用語群は、実在は
  確認済みだが、代表的な意味（語義1つ目）かどうかの
  1語ずつの辞書照合は行っていない。
- Gemini の確認表と突き合わせた語数（photo- added 20、
  per- added 20、peri- added 10、poly- added 20、
  sur- added 12、ultra- added 実質19）はすべて一致した。
