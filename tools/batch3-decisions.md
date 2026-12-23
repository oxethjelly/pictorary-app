# Batch 3 決定事項（準2級プラス接頭辞 20パック・v1.7.0）

検証はランごとに3本のサブエージェントが実施し、成果物は
`tools/batch3-run1-clean.json`（3A）・`tools/batch3-run2-clean.json`（3B）・
`tools/batch3-run3-clean.json`（3C）。
各ランの詳細（DROPS / FIXES / KEPT の全件）は
`tools/batch3-run1-decisions.md`・`tools/batch3-run2-decisions.md`・
`tools/batch3-run3-decisions.md` を参照。本書はビルド時の統合記録。
抽出元は `gemini-grade-pre2plus-prefix-run1/2/3-pymupdf.txt`。
ブリーフは `gemini-brief-grade-pre2plus-prefix-run1/2/3.md`。
data.json の既存 49パック（1053語）は変更しない。

## 検証結果（生データ 317語：video 45 + added 272、固定 video 13語を加えて 330語）

- 3A：生 91語（video 9 + added 82）＋固定 video 11語＝102語 → 最終 95語。
  Gemini の確認表の数値は一部誤りで、JSON を優先した（contra- は表の
  19語ではなく 13語、counter- added は 10語ではなく 9語）。
  abnormal・absorb は PDF 内に出現しない（固定 video 語であり、added
  には含まれていない）。状態ファイルの 3A 完了記述の数値はこの通り訂正する。
- 3B：生 108語（video 20 + added 88）→ 最終 105語。
  PDF 抽出テキストが大きく乱れており、エントリ単位で抽出・2コピー照合。
  途切れたオブジェクト 2件はいずれももう一方のコピーから復旧。
  6エントリで別エントリの how/example が混入した汚染コピーがあり、
  正しいコピーで置き換え済み。
- 3C：生 118語（video 16 + added 102）→ 最終 114語。
  `expand_more` による第1コピーの切り詰め、`SUKYOJUKU` ウォーターマーク行に
  よる閉じ `}` の欠落、隣エントリとのフィールド混線があり、エントリ単位
  パース＋2コピー分のマージで復元。persuade は両コピーとも閉じ `}` が欠落
  していたが内容が完全一致していたため原文から逐語で復元。
- 既存 data.json（1053語）との重複：3A 2語（ablaze・aboard）、
  3B 1語（opponent）、3C 0語 → すべて DROP。
- パック間の重複：なし。ラン内の重複：abstain 別義2件、ultrasonic
  video/added 重複 → すべて DROP。
- コーパス（最終 314語）：3A CEFR 33語・NGSL 18語・両方 18語・
  どちらもなし 62語。3B CEFR 18語・NGSL 12語・両方 10語・
  どちらもなし 85語。3C CEFR 19語・NGSL 12語・両方 12語・
  どちらもなし 95語。
- ピクトグラム（最終 314語）：いずれも既存ピクトグラムなしのため
  全て新規（314語分＋接頭辞サムネイル 20個＝334個）。

## 動画の語（最終）

- ab-: **abnormal・absorb・abstract**（固定）
- ad-: **adopt・adjust・adapt**（固定）
- bene-: **benefit・beneficial**（固定、2語のみ）
- contra-: **contrast・contrary・controversial**（固定）
- counter-: **counterattack・counterpart・counterbalance**（条件付き）
- endo-: **endoskeleton・endoscope・endorphin**（条件付き）
- eu-: **euphoria・euphemism・eulogy**（条件付き）
- hyper: **hyperactive・hyperlink・hypertension**
- hypo: **hypothermia・hypoglycemia・hypotension**
- infra: **infrastructure・infrared**（2語のみ）
- intro: **introduce・introduction・introvert**
- iso: **isosceles・isotope**（isolate 除外で2語）
- mal: **malfunction・malnutrition・malware**
- ob: **object・observe・oppose**
- per-: **perfect・perform・persuade**
- peri-: **period・perimeter**（2語のみ）
- poly-: **polygon・polyester・polytechnic**
- sur-: **surface・survive・surpass**
- ultra-: **ultraviolet・ultrasonic・ultramodern**
- photo-: **photography・photocopy**（固定2語）

固定 video 語の例文は v3 台本から逐語採用。ただし 3A の abstract・
adapt・controversial は台本に S5/S6 例文がなく新規作成（動画制作時に
台本側と突き合わせること）。photo- の台本は
`goals/youtube/gemini-roadmaps/grade-pre2plus/v3-prefix-5/bonus-short-scbt-grade-pre2plus-photo-script-v2.md`
の S5/S6 を逐語採用。

## 条件付き video 語の扱い

Batch 1・2 と同じ扱い：実在し、分解が透明で、基部が基本語ならアプリには
採用し、note に条件付きの旨を残す。級の再確認は将来の動画制作時に行う。

- counter-・endo-・eu- の video 9語：すべて辞書で直接確認済み。
  endorphin は混成語（endogenous＋morphine）のため parts を
  endo- + orphin に修正し、how を null にして note を強化。
- hyper-〜ob- の video 19語、per-〜ultra- の video 14語：実在・分解の
  透明性は辞書で確認済み。CEFR-J で確認できたのは 3C の 6語のみ
  （perfect A2・perform A2・persuade B1・period A1・surface B1・
  survive A2）。残りは CEFR-J 未収録のため note の条件付きを残す。
- beneficial（bene- video）：v3 台本の FACTS 表でも要再確認（1出典）。
  CEFR-J B2 を確認済み。ブリーフ指定の固定 video 語のため維持するが、
  級の再確認は動画制作時に行うこと。
- abstract（ab- video）：ブリーフの要再確認は Etymonline・Oxford で
  ab- + trahere を確認し解消。parts はブリーフどおり ab- + tract のまま。

## DROPS（除外する語・15語）

- ablaze（ab- added）：data.json の pack 'a' に既存。
- aboard（ab- added）：data.json の pack 'a' に既存。
- abbreviate（ab- added）：ab- の語ではない。Etymonline 確認：
  ad- + breviare 由来（"ab-" は ad- の同化形）。advance と同じ扱い。
- abide（ab- added）：ラテン語 ab- の語ではない。古英語 abidan <
  ge- + bidan 由来。
- contraption（contra- added）：contra- の語ではない。語源不明
  （contrive + trap か）。Batch 2 の city と同じ扱い。
- countdown（counter- added）：count + down の複合語。
- contradistinction（contra- added）：意味「対比」が video 語
  contrast と完全重複。Batch 2 の grateful・fabulous と同じ扱い。
- abstain（断つ）（ab- added）：同一見出し語の別義重複。
  「控える」を残す。
- isolate（iso video）：iso- の語ではない。イタリア語 isolato ←
  ラテン語 insulatus「島にした」← insula「島」由来。Batch 2 の
  city・library・factory と同じ扱い。video は2語のまま（added からの
  昇格なし。added の iso- 語はすべて科学用語で、isosceles・isotope
  より良いものがないため）。
- ostracize（ob added）：ob- の語ではない。ギリシャ語 ostrakizein ←
  ostrakon「陶片」由来。Batch 2 の surmise と同じ扱い。
- opponent（ob added）：data.json の suf-ant に既存。
- ultrasonic（ultra- added）：video と重複。video 側を残す。
- photo（photo- added）：意味が photograph「写真」と完全重複。
  短縮形で parts も `photo` のみ。Batch 2 の grateful・fabulous と
  同じ扱い。
- polychrome（poly- added）：意味が polychromatic「多色の」と完全重複
  （辞書でも同義語）。polychromatic を残す。
- ultrarunning（ultra- added）：意味が ultramarathon「ウルトラマラソン」
  と実質重複。ultramarathon を残す。

## FIXES（修正する語 — すべて clean JSON に適用済み）

詳細は各ランの decisions 文書を参照。要点のみ：

- 意味：beneficent「慈悲深い」→「善行をする」（benevolent と区別）、
  object「物体、反対する」→「物体」（oppose との衝突回避）、
  malevolent「悪意のある、意地悪な」→「悪意に満ちた」（malicious と区別）、
  malign「中傷する、悪意のある」→「中傷する」、malady「病気、病弊」→
  「病気、弊害」。
- parts：接尾辞 part の欠落を補い組み立てられる形にした語多数
  （3A：abductee・aberrant・abnegate・abominable・adequate・adaptable・
  beneficiary・benevolence・beneficent・contraception・contraceptive・
  contradiction・contradictory・contravention・endogenous・endothermic・
  eugenics・euphonious・endorphin。3B：hypoxia・malefactor・malevolent・
  malediction・malign・malignant・obscure・oblivious。3C：pervading）。
- 例文：PDF 抽出で行つなぎの空白が落ちた例文を修復（3A 19件ほか）。
  abominable の例文から Gemini の UI ゴミ "expand_more" を除去。
- note：eucalyptus・benign・aberrant・abominable・endorphin・abstract・
  benefit ほか、辞書確認の結果に合わせて修正。oblivious は how を null
  にし語源の不確かさを note に追加。
- 例文和訳：hyperthermia を「高体温症」に統一。

## KEPT（条件付きだが維持する語）

詳細は各ランの decisions 文書を参照。要点のみ：

- 条件付き video 語（counter-・endo-・eu- 9語、hyper-〜ob- 19語、
  per-〜ultra- 14語）：上記「条件付き video 語の扱い」参照。
- 抽象・語源的分解の語：abstract（ab- + tract、過去分詞 abstractus
  由来の s）、advice（ad- + vis、名詞形）、benign（bene- + gn、
  gignere「生む」由来）、contrary（contra- + ary、a の重なり）、
  controversial（contra- + vers、連結の -o- と -ial を省略した表示）、
  contralto（contra- + alto、a の重なり）、abolish（分解が不確かの
  ため note を維持）、surround（sur- + round ではなく古仏 suronder
  由来、note 維持）。
- 意味が近いが区別できる語：adjoin/adjacent（動詞/形容詞）、
  adaptable/adapt（形容詞/動詞）、euphony/euphonious（名詞/形容詞）、
  aberrant/abnormal（「常軌を逸した」/「異常な」）、contradict 系・
  contravene 系（品詞で区別）、perseverant/persevering（同義語だが
  日本語は区別できるため両方維持）。
- 3B・3C の DECOMP? 0件（3B 最終検証）、3A の DECOMP? 7件はすべて
  KEPT として文書化済み（ブリーフ指定の分解、母音の重なり、語源的分解）。

## 意味が近い語の扱い（クイズの衝突）

Batch 2 と同じく、意味が完全重複する語は落とし、日本語の意味が区別
できる語は維持する。パック間の同一意味はクイズがパック内出題のため
対応不要。

## 例文について

- 活用形・複数形の例文は、Batch 2 と同じく自然な英語の例文として
  維持し、修正しない。data.json 既存の4件も同じ型である
  （misunderstand→misunderstood、mislead→misled、
  withdraw→withdrew、transmute→transmuting）。
- occupy の例文 "Boxes occupied most of the garage." は活用形
  （occupied）のため、verify_data.py の WORD_FORM_EXCEPTIONS に
  'occupy': ['occupied'] を追加した（Batch 2 の -ify 動詞群と同じ扱い）。
- 新規作成した例文 3件（3A：abstract・adapt・controversial）は
  自然な英文として作成したもので、辞書の用例からの引用ではない。
  動画制作時に台本側と突き合わせること。

## how: null について

3A 6件（abductee・abolish・abominable・abscess・endorphin・
eucalyptus）、3B 5件（すべて added）、3C 4件（surround・
photocathode・photolithography・photovoltaic）。Batch 2 と同じく、
データモデル上は how=None を null として許容し、ビルド時の対応は不要。

## パック数・語数（最終）

- ab-: video 3 + added 16 = 19
- ad-: video 3 + added 20 = 23
- bene-: video 2 + added 8 = 10
- contra-: video 3 + added 11 = 14
- counter-: video 3 + added 8 = 11
- endo-: video 3 + added 5 = 8
- eu-: video 3 + added 7 = 10
- hyper-: video 3 + added 20 = 23
- hypo-: video 3 + added 8 = 11
- infra-: video 2 + added 5 = 7
- intro-: video 3 + added 8 = 11
- iso-: video 2 + added 7 = 9
- mal-: video 3 + added 20 = 23
- ob-: video 3 + added 18 = 21
- per-: video 3 + added 20 = 23
- peri-: video 2 + added 10 = 12
- poly-: video 3 + added 19 = 22
- sur-: video 3 + added 12 = 15
- ultra-: video 3 + added 18 = 21
- photo-: video 2 + added 19 = 21
- 合計：**314語**（video 55 + added 259）。既存 1053語と合わせて
  **1367語**。
- ピクトグラム：314語分＋接頭辞サムネイル 20個＝334個
  （最終 314語はいずれも既存ピクトグラムなしのため全て新規）。

## パックのメタ情報

- id: pre2plus-ab, pre2plus-ad, pre2plus-bene, pre2plus-contra,
  pre2plus-counter, pre2plus-endo, pre2plus-eu, pre2plus-hyper,
  pre2plus-hypo, pre2plus-infra, pre2plus-intro, pre2plus-iso,
  pre2plus-mal, pre2plus-ob, pre2plus-per, pre2plus-peri,
  pre2plus-poly, pre2plus-sur, pre2plus-ultra, pre2plus-photo
- label: ab-, ad-, bene-, contra-, counter-, endo-, eu-, hyper-,
  hypo-, infra-, intro-, iso-, mal-, ob-, per-, peri-, poly-,
  sur-, ultra-, photo-
- meaning: 離れて / 〜へ / よい / 反対に / 反対に / 内部の / よい /
  超えて／過度に / 下に／不足して / 下に／下位の / 内部へ／中に /
  等しい／同じ / 悪い／悪く / 向かって／反対に / 通して／完全に /
  周りに／周囲の / 多くの / 上に／越えて / 超えて／極端に / 光
- statement: 「ab- は「離れて」という意味です。」等
  （上記 meaning と同じ形）
- picto: prefix-pre2plus-ab 等（接頭辞パックと同じ命名）
- kind: 'prefix'
- stars: なし（v1.6.0 で星システム全面廃止のため、付けない）
- next チェーン：pre2plus-ab → pre2plus-ad → pre2plus-bene →
  pre2plus-contra → pre2plus-counter → pre2plus-endo → pre2plus-eu →
  pre2plus-hyper → pre2plus-hypo → pre2plus-infra → pre2plus-intro →
  pre2plus-iso → pre2plus-mal → pre2plus-ob → pre2plus-per →
  pre2plus-peri → pre2plus-poly → pre2plus-sur → pre2plus-ultra →
  pre2plus-photo → null（pre2-uni の next（現在 null）は変更しない。
  3級チェーンの末尾 up の next も変更しない）
