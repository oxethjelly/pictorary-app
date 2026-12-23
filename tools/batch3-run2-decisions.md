# Batch 3 Run 2 決定事項（準2級プラス接頭辞 7パック・v1.6.0）

抽出・検証：`gemini-grade-pre2plus-prefix-run2-pymupdf.txt` から
エントリ単位で抽出（下記「抽出について」参照）。検証は
`tools/verify_suffix_batch2.py` の decomp_ok・構造チェックを流用した
スクリプトで実施（構造・分解・例文・意味重複・data.json 重複・
CEFR-J／NGSL 照合）。
Batch 2 との違い：video 3語は全7接頭辞とも Gemini 選定のため
固定リストはなし。video/added の重複チェックはビルド前にここで
実施済み。Batch 2 の教訓：pre-check で video-vs-added の重複を
見逃さないこと。

## 抽出について（PDF 抽出テキストの乱れ）

- 抽出元テキストには `{"prefix": ...}` オブジェクトが 14個
  （7接頭辞×2コピー）あるが、全文を json.loads できたのは
  hypo・intro のコピー2のみ。残りは PyMuPDF のテキストブロックの
  乱れ（`expand_more` の混入、断片の重複・転置）で全文パースに
  失敗するため、エントリ（`{"word": ...}`）単位で抽出し、
  2コピーを照合して確定した。
- 途中で途切れたオブジェクト：hyper コピー1（hypertension の
  例文の途中で `expand_more` に切断され、以降が2コピー目と
  繋がってしまった）、mal コピー2（malpractice の how の後で
  断片が混入し brace が合わない）。いずれももう一方のコピーから
  復旧済み。ファイル末尾の最終確認表（2コピー目）自体も途中で
  途切れている（ob の行の途中で終わっている）が、7接頭辞すべての
  video・added 語数は2回分の確認表から確定できた。
- 抽出時の汚染（別エントリの断片が混入したコピー）：6件
  （hyperinflation・hypoxia・introspect・introit・malice・
  obsession）。すべて正しいコピーで置き換え済み（下記 FIXES
  「抽出時の修復」参照）。hyperextend・malformed は note キーの
  重複（隣接エントリの note 断片の混入）で、正しいコピーの
  note "" を採用。
- セクション／接頭辞をまたぐ重複断片：intro の video 欄に
  infrahuman・infraspecific、mal の video 欄に isochromatic・
  isotonic が混入（PDF のブロック転置）。infra の added 欄に
  infrared、intro の added 欄に introvert、mal の added 欄に
  malnutrition・malware が重複して出現。すべて除去し、確認表の
  語数（hyper 20・hypo 8・infra 5・intro 8・iso 7・mal 20・
  ob 20）と一致することを確認。

## 検証結果（生データ 108語：video 20 + added 88）

- 構造チェック：最終ファイルで **ALL PASSED**（生データ段階では
  DECOMP? 4件、EXISTS 1件。すべて下記の DROPS / FIXES で解消）。
- DECOMP? ノート：**4件**（hypoxia・malefactor・malevolent・
  malediction）→ すべて parts の修正で解消。最終ファイルでは
  DECOMP? 0件。
- 既存 data.json（1025ユニーク語／1053エントリ）との重複：
  **1語**（opponent → DROP）。
- パック間の重複：なし。added 内の重複：なし（抽出時の重複断片を
  除去後）。video/added の重複：なし（同上）。
- コーパス（生データ 108語）：CEFR 19語、NGSL 14語、両方 11語、
  どちらもなし 84語。
- ピクトグラム（生データ）：have 1語（opponent＝重複で落とす語）、
  need 107語。

## 動画の語（最終）

- hyper: **hyperactive・hyperlink・hypertension**（変更なし）
- hypo: **hypothermia・hypoglycemia・hypotension**（変更なし）
- infra: **infrastructure・infrared**（2語のみ。変更なし）
- intro: **introduce・introduction・introvert**（変更なし）
- iso: **isosceles・isotope**（isolate を除外し2語に）
- mal: **malfunction・malnutrition・malware**（変更なし）
- ob: **object・observe・oppose**（変更なし。object の意味を
  「物体」に修正）

## isolate 除外の理由（iso video → 2語に）

isolate は iso- の語ではない。Etymonline・Merriam-Webster 確認：
isolate はイタリア語 isolato ← ラテン語 insulatus「島にした」
← insula「島」由来で、ギリシャ語 iso-「等しい」とは語源が
異なる。Gemini 自身も note でその旨を明記し how を null と
している。iso-＝「等しい」を教える動画の例として不適切なため
不採用（アプリからも除外。Batch 2 の city・library・factory と
同じ扱い）。
added からの昇格は行わない：added の iso- 語はすべて科学用語
（isobar・isotherm・isometric・isomer・isomorphism・isotonic・
isochromatic）で、isosceles・isotope より級・透明性が良いものは
ない。isosceles（等しい脚）・isotope（同じ場所）が iso-＝
「等しい」の最も透明な例のため、video は2語のままにする。
brief の「3語そろわない場合は、無理に3語にせず、見つかった分だけ
出す」に従う。

## 条件付き video 語の維持の理由

Batch 1・2 と同じ扱い：video 19語すべてに Gemini の「条件付き」
注記がある（辞書での準2級プラスレベル確認が取れていない）。
CEFR-J での確認：introduce（A1）・introduction（B1）・
object（B1）・observe（B1）・oppose（A2）は CEFR レベルを確認
済みだが、英検準2級プラス相当かどうかは CEFR-J では確認できない。
その他の 14語は CEFR-J・NGSL ともに未収録。いずれも実在し、
分解が透明で基部が基本語（またはギリシャ語・ラテン語の標準的な
語根）のためアプリには採用し、note の条件付きを維持する。
級の再確認は将来の動画制作時に行う。

## DROPS（除外する語・3語）

- isolate（iso video）：iso- の語ではない（上記）。
- ostracize（ob added）：ob- の語ではない。Etymonline・
  Merriam-Webster 確認：ギリシャ語 ostrakizein「陶片投票で追放
  する」← ostrakon「陶片」由来で、ob- を含まない。Gemini の
  parts（os- + tracize）も語源として誤り。Batch 2 の surmise と
  同じ扱い。
- opponent（ob added）：data.json の suf-ant に既存。

## FIXES（修正する語）

### 意味の修正（クイズの衝突回避）

- object（ob video）：意味を「物体、反対する」→ **「物体」** に変更。
  動詞の「反対する」は oppose（「反対する」）と重なる。
  例文も名詞用法（"There is a strange object on the table."）のため。
- malevolent（mal added）：意味を「悪意のある、意地悪な」→
  **「悪意に満ちた」** に変更。malicious（「悪意のある」）と
  重なっていた。Cambridge「causing or wanting to cause harm or
  evil」、Oxford「having or showing a desire to harm other people,
  synonym malicious」確認。性質としての悪意を表す「悪意に満ちた」
  とすることで区別する。
- malign（mal added）：意味を「中傷する、悪意のある」→
  **「中傷する」** に変更。Cambridge の動詞の第1義は
  "to say unpleasant things about (someone or something),
  especially without reason"（中傷する）。形容詞義の「悪意のある」
  は malicious・malevolent と重なるため削る。例文も動詞用法
  （"He tried to malign his opponent during the debate."）。
- malady（mal added）：意味を「病気、病弊」→ **「病気、弊害」** に変更。
  「病弊」は標準的な日本語ではない。malady＝病気、（比喩的に）
  弊害・病根。例文は病気の用法のため。

### parts の修正（分解が語を組み立てられる形に）

- hypoxia（hypo added）：parts を `hypo-` + `oxia` →
  **hyp-（下に、hypo-の短縮形）+ `oxia`（酸素）** に修正。
  hypo- + oxia では hypooxia になってしまう（o の脱落）。
- malefactor（mal added）：parts を `mal-` + `factor` →
  **male-（悪く）+ `factor`（行う人）** に修正。ラテン語
  malefactor ← malefacere ← male + facere（MW・Etymonline 確認）。
- malevolent（mal added）：parts を `mal-` + `volent` →
  **male-（悪く）+ `volent`（望む）** に修正。ラテン語
  malevolens ← male + volens（MW 確認）。
- malediction（mal added）：parts を `mal-` + `diction` →
  **male-（悪く）+ `diction`（言葉・言うこと）** に修正。
  ラテン語 maledictio ← maledicere ← male + dicere（MW・
  Etymonline 確認）。
- malign（mal added）：parts の gloss を `ign`「性質
  （ラテン語由来）」→ **「生まれる（ラテン語 gigni）」** に修正。
  ラテン語 malignus ← male + gigni（Longman 確認）。
- malignant（mal added）：parts の gloss を `ignant`
  「生まれる・性質」→ **「生まれる（ラテン語 gigni）」** に修正
  （同上）。
- obscure（ob added）：parts を `obs-` + `cure`（覆って／覆う、隠す）
  → **ob-（覆って（上に））+ `scure`（覆われた・暗い）** に修正。
  Etymonline：ラテン語 obscurus ＝ ob- "over" + -scurus
  "covered"。cure は「気遣い」で「覆う」ではないため誤りだった。
  how「すっかり覆い隠す」→「あいまいな」はそのまま。
- oblivious（ob added）：how を **null** に変更し、note に語源の
  不確かさを追加。Etymonline：ラテン語 oblivisci「忘れる」由来で
  語源は不確か。ob-＋levis「滑らかな」説は de Vaan らが疑問視
  している。parts（ob- + livious）は組み立て表示として残す。
  note は「内面状態で絵にしにくい。語源はラテン語 oblivisci
  （忘れる）由来で、ob-＋livious の切り分けは不確か」とする。

### 例文の和訳の修正

- hyperthermia（hyper added）：例文の和訳を「水分補給は夏の
  温熱障害の予防に役立つ。」→ **「水分補給は夏の高体温症の予防に
  役立つ。」** に変更。見出し語の意味「高体温症」と一致させるため。

### 抽出時の修復（PDF のブロック転置による汚染コピーの置き換え）

- hyperinflation：例文が hyperventilate のものになっていたコピーを
  破棄し、正しい例文（"The country suffered from hyperinflation."）
  のコピーを採用。note は「グラフ等の抽象表現が必要」。
- hypoxia：parts・例文が hypodermic のものになっていたコピーを
  破棄し、正しいコピー（hyp- + oxia、登山者の例文）を採用。
- introspect：how・例文が introduction のものになっていたコピーを
  破棄し、正しいコピー（「自分の心の中を見る」→「内省する」、
  会議の後の例文）を採用。
- introit：how・例文が introspect のものになっていたコピーを
  破棄し、正しいコピー（「祭壇へ入って行くときの歌」→「入祭唱」、
  聖歌隊の例文）を採用。
- malice：例文が malpractice のものになっていたコピーを破棄し、
  正しい例文（"She spoke without malice."）のコピーを採用。
- obsession：parts・how・例文が opportunity のものになっていた
  コピーを破棄し、正しいコピー（ob- + session、希少コインの例文）
  を採用。
- hyperextend・malformed：note キーの重複（隣接エントリの note
  断片の混入。hyperextend には hyperinflation の note「グラフ等の
  抽象表現が必要」、malformed には maladjustment の note
  「抽象的で絵にしにくい」が混入）。正しいコピーの note "" を採用。

## KEPT（条件付きだが維持する語）

- 動画の 19語すべて：上記「条件付き video 語の維持」参照。
- isolate 以外の iso- 語：isosceles（iso- + sceles「脚」）・
  isotope（iso- + tope「場所」）はギリシャ語の透明な分解。
  isobar・isotherm・isometric・isomer・isomorphism・isotonic・
  isochromatic は科学用語だが実在し分解も透明（辞書確認済み）。
  専門用語である旨の note を維持。
- hyperdrive：SF 用語だが MW・Etymonline に収録（1946年〜、
  hyper- + drive）。note「SF寄りの語」を維持。
- hypervitaminosis：MW 確認（hyper- + vitamin + -osis、
  ビタミンの過剰摂取による異常状態）。note「専門用語・
  絵にしにくい」を維持。
- infrahuman：Dictionary.com・APA 確認（"less than human;
  subhuman"、心理学の旧用語）。note「やや専門的・絵にしにくい」
  を維持。
- infraspecific：MW 確認（"occurring within a species"）。
  note「専門用語・絵にしにくい」を維持。
- malapropos：フランス語 mal à propos「目的に合わない」由来
  （Dictionary.com・MW 確認）。mal- + apropos の分解は正しい。
  note「抽象的で絵にしにくい」を維持。
- introjection：心理学用語（他者の思考・特性を無意識に取り入れる
  こと）。語源は intro- + jacere「投げる」。how null のまま維持。
- introit：キリスト教の入祭唱。ラテン語 introitus ＝ intro- +
  ire「行く」+ -tus（Dictionary.com 確認）。note「やや専門的・
  宗教用語」を維持。
- malefactor・malevolent・malediction：male- + 語根の分解に修正
  済み。いずれも文語的だが実在し、mal- パックの代表的な派生語の
  ため維持。
- malice：parts は mal- + ice（ラテン語 malitia 由来の語源表示）。
  mal + ice で組み立てられる。維持。
- malady：parts は mal- + ady（古フランス語 maladie 由来の語源表示）。
  維持。
- occupy：parts は oc- + cupy（つかむ、取る）。Etymonline・MW
  確認：ラテン語 occupare ＝ oc-（ob- の同化形）+ -cupāre
  （capere「つかむ」の強意形）。cupy は capere の結合形として維持。
- oblivious：parts は ob- + livious のまま（組み立て表示）。
  how を null にし、語源の不確かさを note に追加（上記 FIXES 参照）。
- omit：parts は o- + mit。ラテン語 omittere ＝ ob- + mittere
  （b が m の前で脱落）で、ob- の同化として正しい。note「分解の
  短縮形がやや見えにくい」を維持。
- opportunity：parts は op- + portunity（港・風向き）。ラテン語
  opportunus ← ob + portus「港」由来。維持。
- obstacle：parts は ob- + stacle（立つもの）。ラテン語
  obstaculum ← obstare ＝ ob- + stare「立つ」由来の語源表示。維持。
- obvious：parts は ob- + vious（道）。ラテン語 obvius ← ob- +
  via「道」由来。維持。
- hyperbole：parts は hyper- + bole（投げること）。ギリシャ語
  hyperbole ← hyper- + ballein「投げる」由来。維持。
- hypothetical：parts は hypo- + thetical。how null（確認表の
  指定通り）。維持。
- hyperbolic：parts は hyper- + bolic。how null（確認表の指定通り）。
  維持。

## 意味が近い語の扱い（クイズの衝突）

以下は日本語の意味が区別できるため維持する（Batch 2 と同じ基準）。

- malicious（悪意のある）vs malevolent（悪意に満ちた）vs
  malign（中傷する）：上記 FIXES で区別できる形にした。
  malice（悪意）は名詞形として区別できる。
- malpractice（医療過誤、不正行為）vs malfeasance（不正行為
  （特に公職の））：「不正行為」を共有するが、前者は医療過誤、
  後者は公職の不正と文脈が違い、文字列も異なるため維持。
- object（物体）vs oppose（反対する）：上記 FIXES で区別した。
- hyperbole（誇張法）vs hyperbolic（誇張的な）：名詞 vs 形容詞で
  区別できる。
- hypothesis（仮説）vs hypothetical（仮説上の）：名詞 vs 形容詞で
  区別できる。
- infrasonic（超低周波の）vs infrasound（超低周波音）：形容詞 vs
  名詞で区別できる。
- infrastructure（社会基盤（インフラ））vs infrastructural
  （社会基盤の）：名詞 vs 形容詞で区別できる。
- introduce（紹介する）vs introduction（紹介、序論）：動詞 vs
  名詞で区別できる。
- introvert（内向的な人）vs introverted（内向的な）：名詞 vs
  形容詞で区別できる。
- introspect（内省する）vs introspection（内省）：動詞 vs 名詞で
  区別できる。
- malformed（奇形の、形のゆがんだ）vs malformation（奇形、
  形成不全）：形容詞 vs 名詞で区別できる。
- maltreat（虐待する、酷使する）vs maltreatment（虐待）：動詞 vs
  名詞で区別できる。
- occur（起こる、生じる）vs occurrence（発生、出来事）：動詞 vs
  名詞で区別できる。
- oblige（義務づける、喜ばせる）vs obligatory（義務的な）：動詞 vs
  形容詞で区別できる。
- offend（怒らせる、感情を害する）vs offense（違反、犯罪、不快感）：
  動詞 vs 名詞で区別できる。

## 例文について

全 105語の例文が見出し語（または活用形）を含むことをスクリプトで
確認済み。活用形の例文（hyperlinked など）は Batch 2 と同じく
自然な英語として維持。問題なし。
hyperthermia の和訳のみ上記 FIXES で修正。

## how: null について

5件のエントリで how が null（すべて added：hyperbolic・
hypothetical・introjection・malign・oblivious）。Batch 2 と同じく、
データモデル上は how=None を null として許容し、ビルド時の対応は
不要。video の how null は 0件。

## パック数・語数（最終）

- hyper: video 3 + added 20 = 23
- hypo: video 3 + added 8 = 11
- infra: video 2 + added 5 = 7
- intro: video 3 + added 8 = 11
- iso: video 2 + added 7 = 9（isolate 除外）
- mal: video 3 + added 20 = 23
- ob: video 3 + added 18 = 21（opponent・ostracize 除外）
- 合計：**105語**（video 19 + added 86）。既存 1053エントリと
  合わせて **1158エントリ**（ユニーク 1130語）。
- ピクトグラム：105語分すべて新規（既存ピクトグラムなし）。
- コーパス（最終 105語）：CEFR 18語、NGSL 12語、両方 10語、
  どちらもなし 85語。

## パックのメタ情報（案・ビルド時に確認）

- id: pre2plus-hyper, pre2plus-hypo, pre2plus-infra,
  pre2plus-intro, pre2plus-iso, pre2plus-mal, pre2plus-ob
  （既存の pre2- 命名に準じた案。Batch 3 Run 1 の命名と合わせること）
- label: hyper-, hypo-, infra-, intro-, iso-, mal-, ob-
- meaning: 超えて／過度に / 下に／不足して / 下に／下位の /
  内部へ／中に / 等しい／同じ / 悪い／悪く / 向かって／反対に
- statement: 「hyper- は「超えて／過度に」という意味です。」等
  （上記 meaning と同じ形）
- picto: prefix-pre2plus-hyper 等（接頭辞パックと同じ命名）
- kind: 'prefix'
- stars: なし（v1.6.0 で星システム全面廃止のため）
- next チェーン：Batch 3 Run 1（ab・ad・bene・contra・counter・
  endo・eu）の末尾に接続し、hyper → hypo → infra → intro →
  iso → mal → ob → null とする（ビルド時に Run 1 のチェーンを
  確認すること）

## 検証できなかった点

- video 19語の英検準2級プラスレベル：CEFR-J・NGSL では確認できない
  （CEFR-J は英検の級と対応しない）。Batch 1・2 と同じく、実在・
  分解の透明性・基部の基本語性だけを辞書で確認し、級の再確認は
  将来の動画制作時に行う。note の「条件付き」を全 video 語に残した。
- 追加語のうち CEFR-J・NGSL ともに未収録の 85語：辞書
  （Cambridge・Oxford・Merriam-Webster・Etymonline・Dictionary.com）
  で実在・意味・分解を確認したのは、判断に影響する語
  （isolate・ostracize・obscure・occupy・oblivious・malevolent・
  malign・hyperdrive・malapropos・introjection・introit・
  malefactor・malediction・infrahuman・infraspecific・
  hypervitaminosis・malfeasance・hypocenter・hypodermic）と
  分解チェックで引っかかった語で、残りの一般語・透明な複合語は
  構造チェック（分解の組み立て・例文の含有・意味重複）と
  既知の語形で確認した。個々の辞書ページを全語について開いて
  はいない。
- data.json のメタ情報にある総語数 1053エントリと、スクリプトで
  数えたユニーク語 1025語の差（28語）は、data.json 内のパック間
  重複によるものと判断した（重複チェックはユニーク語で行った）。
  ビルド時に総エントリ数を確認すること。
