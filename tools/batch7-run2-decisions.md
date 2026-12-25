# Batch 7 Run 7B 検証決定記録（1級・接頭辞 eco- / electro- / geo- / hydro- / ideo-）

- 検証日：2026-12-26
- ソース：`gemini-grade1-prefix-run2-pymupdf.txt`（Gemini 抽出済みテキスト、再実行なし）
- 簡潔版：`tools/batch7-run2-clean.json`（全語に `"grades": ["g1"]`、video 語に `"videoGrades": ["g1"]` を付与）
- 検証方法：各語を Etymonline / Merriam-Webster / Oxford Learner's / Wiktionary / Cambridge 等で直接確認。Gemini の主張は信用せず辞書で裏取りした。CEFR-J は `tools/cefr-j-wordlist-v1.5.csv`（v1.5）で確認。

## ソースの在庫確認（先に訂正）

- txt の `"word"` 出現回数は 226。内訳は distinct 112 語で、hydrology のみ 4 回（video＋added に各 2 回＝コピー 2 回分）。それ以外はすべて 2 回（コピー 2 回分）。
- したがって正しい在庫は **entries 113（video 15＋added 98）**、distinct 112 語。state file の「113 words」は entries 数として正しい。
- **geocentric / idealism / ideologue は video のみに存在**（各 2 回）。added 側にあるように見えたのはパーサー誤認（下記「パーサー由来の偽エントリ」参照）。added 側に実在するのは hydrology のみ。
- パーサーはスクラッチで再作成した（`/tmp/parse7b.py`、セッション間の /tmp 消去のため）。両コピーから抽出し、完全な方を採用。汚染コピーがあった 7 語（ecohouse / electronics・electroshock / geotourism / hydrology(video) / ideogram / idealistic / ecotype）はクリーンコピーの内容で置き換えた。

## パーサー由来の偽エントリ（DROPS には数えない）

txt に実在しない、パーサーが第 2 コピーを誤って added 側に割り当てたもの。削除し、video 側を残した。

- geo- added **geocentric** — txt では video セクションにのみ 2 回出現。video 側は KEEP。
- ideo- added **idealism** — txt では video セクションにのみ 2 回出現。video 側も data.json 重複のため DROP（下記）。
- ideo- added **ideologue** — txt では video セクションにのみ 2 回出現。video 側は KEEP。

## DROPS（13 entries）

### video 語（3）

| 語 | 理由・証拠 |
|---|---|
| eco- **ecology** | data.json 重複：`grade2-ology` に video 語として既存。 |
| hydro- **hydrology** | data.json 重複：`grade2-ology` に既存。added 側も同じ理由で DROP。 |
| ideo- **idealism** | data.json 重複：`grade2-ism` に既存。added 側はそもそも偽エントリ（上記）。 |

→ video 語は 15 → 12。欠けた 3 枠の補充（added からの昇格）はコーディネーター判断。こちらで勝手に昇格はしない。

### added 語（10）

| 語 | 理由・証拠 |
|---|---|
| eco- **ecopark** | 一般辞書の見出し語なし。MW / Oxford / Cambridge / Wiktionary にエントリなし。用法は固有名詞中心（Eco Park Kolkata、EcoPark Hong Kong、Ecopark Vietnam、バングラデシュの林業用語）。 |
| electro- **electronics** | data.json 重複：`pre1-ics` に既存。 |
| geo- **geology** | brief の除外指定＋ data.json 重複：`grade2-ology` に既存。 |
| geo- **geoduck** | geo- ではない。Lushootseed 語 gʷidəq 由来で、geo- の綴りは geo- の影響による編集上の hypercorrection（Wiktionary；MW；Dictionary.com）。 |
| hydro- **dehydrate** | data.json 重複：`pre2-de` に既存（de- + hydrate）。 |
| hydro- **hydrology** | video 語と重複＋ data.json 重複（`grade2-ology`）。 |
| ideo- **idea** | 派生語ではなく語根そのもの。parts が [ideo-] のみで「接頭辞＋実在する基体」の条件を満たさない。 |
| ideo- **ideology-free** | 辞書の見出し語なし。学術文中の臨時的な複合形容詞としての用法のみ（例：Ligeti の "ideology-free style"、"ideology-free research era"）。語彙化された ideo- 派生語ではない。 |
| ideo- **ideolect** | idio- 派生。Gemini 自身の parts も idio- + -lect としている。Wiktionary：idio- + -lect。ideo- ではない。 |
| ideo- **ideate-like** | 非実在語。エントリ自身が「非実在語・要削除」、example 空欄。 |

## FIXES

### 語形の修正（辞書の見出し語形に合わせる）

| 変更前 → 変更後 | 根拠 |
|---|---|
| ecofriendly → **eco-friendly** | MW / Oxford / Cambridge の見出し語はハイフン形。example は元から "eco-friendly" を使用。 |
| ecoanxiety → **eco-anxiety** | Oxford Learner's の見出し語はハイフン形（Wiktionary も eco-anxiety を別形として掲載）。example は元から "Eco-anxiety" を使用。 |
| ecolabelling → **eco-labelling** | OED の UK 見出し語は "eco-labelling"（Cambridge は "eco-labeling"／UK "eco-labelling"）。example は元から "Eco-labelling" を使用。 |
| ecowarrior → **eco-warrior** | Oxford / Cambridge の見出し語はハイフン形。example は元から "Eco-warriors" を使用。 |

### 一語形を維持し、example 側を修正

- **ecovillage**：Wikipedia の lemma は一語形 "Ecovillage"。example "The eco-village generates its own solar power." → "The ecovillage generates its own solar power."
- **ecohouse**：Wikipedia の見出しは一語形 "Ecohouse"（"An ecohouse is an environmentally low-impact home"）。example "They insulated the eco-house with natural wool." → "They insulated the ecohouse with natural wool."
- **ecofascism**：example "…the risks of eco-fascism." → "…the risks of ecofascism."（Wikipedia の lemma は一語形 "Ecofascism"。`verify_data.py` の word_in_example 判定＝語が example.en の部分文字列であること、を満たすため。）

### meaning / example の修正（辞書の主義に合わせる）

- **electroshock**：meaning「電気ショック」→「電気ショック療法（電気けいれん療法）」。MW / Wiktionary の主義は electroconvulsive therapy（ECT）。Gemini のフェンスの例文（"The fence delivers a mild electroshock to deter deer."）は辞書の用法ではないため、example を "Electroshock remains a treatment option for severe depression." / 「電気ショック療法は重度のうつ病の治療選択肢として残っている。」に書き換え。how も「電気＋衝撃→電流で脳に刺激を与える治療」に修正。note に「辞書の主義は電気けいれん療法（ECT）。」を追加。

### parts の修正（語に組み立てられる形に）

- **electron**：electro- + -on → **electr- + -on**（electro+on では electron にならない。母音の前では electr-）。
- **electrode**：electro- + -ode → **electr- + -ode**（同上）。
- **hydrant**：hydro- + -ant → **hydr- + -ant**（Etymonline：Greek hydr- + -ant）。
- **hydrate**：hydro- + -ate → **hydr- + -ate**。
- **hydraulic**：hydro- + aulic → **hydr- + -aulic**（Etymonline：Greek hydraulikos、hydr-「水」＋aulos「管」）。
- **geode**：geo- + -ode → **ge- + -ode**（Etymonline：Greek gē「大地」＋-oidēs「〜のような」）。
- **ecotopia**：eco- + utopia → **eco- + -topia**（OED / Wordsmith：eco- + utopia の blend、-topia は Greek topos「場所」由来）。
- **idealist / idealize / idealistic / idealization**：-al- を補完（ideo- + **-al** + -ist/-ize/-istic/-ization）。従来の parts（ideo- + -ist 等）では組み立てられない（ideoist になる）。結合母音 o の脱落あり（下記「結合母音 o の脱落」参照）。
- **hydrogen**：parts の hydro- の gloss「水」→「水（水素）」（ここでの hydro- は水素の意。hydrocarbon と同様）。
- **hydroplane**：plane の gloss「滑る・平面」→「飛行機」（MW：hydro- + -plane は aeroplane の意）。how を「水＋飛行機→水面を滑るように走る（動詞はタイヤの水膜滑走）」に修正。note に「名詞は水面を滑走するモーターボート（MW）；動詞はタイヤの水膜滑走。」を追加。

### how の補完（null だったもの）

- **electrocute**：「電気＋execute（実行）の語尾→感電死させる」（MW：electr- + -cute、Etymonline：electro- + execute の後半の混成語）。
- **ecotone**：「生態＋緊張→二つの生態系が接する境界の帯」（Wikipedia：ecology + -tone、Greek tonos「緊張」）。
- **ecofascism**：「生態＋全体主義→環境保護を掲げる全体主義」。
- **ecofeminism**：「生態＋フェミニズム→女性と自然の抑圧の関連を問う思想」。
- **geode**：「大地＋〜のような→土のような丸い石」。

### note の修正

- **geodesic**：「分解の語源注記は要確認。」→「測地学（geodesy）由来。Greek geōdaisia「地球の分割」。」（Etymonline：geodesy + -ic）。how も「地球＋分ける→地球の分割・測量に関する（測地学 geodesy 由来）」に修正。
- **geode**：「分解の語源注記は要確認。」→（検証済みのため空欄）。
- **ecotone**：「専門寄りで分解の語源注記は要確認。」→「専門寄り。語源は ecology＋-tone（Greek tonos「緊張」）。」
- **idealist**：「idealism と図柄が似やすく描き分けが必要。」→（idealism は本パックに無く、-ism パックに既存のため空欄）。
- **video 語 12 語すべての note**：Gemini の「辞書再確認未了」文言を、検証済みの条件付き note に置き換え（CEFR-J レベルを明記。下記 KEPT 参照）。

### スペースの修復（PDF 抽出時の行連結アーティファクト）

- 日本語文字列（meaning / how / note / example.ja / parts g）の行頭・行末の空白と、CJK 文字間の不要なスペースをすべて除去（例：「生態系を 乱す」→「生態系を乱す」、「 エコツーリズムは」→「エコツーリズムは」、「環境不安は  若者の間で」→「環境不安は若者の間で」）。
- 英語 example に二重スペースなしを確認済み。

### 結合母音 o の脱落（parts は組み立て式にしないが言語学的に正しいもの）

`ideo-` は Greek idea 由来で、母音で始まる接尾辞の前では結合母音 o が脱落する（ideo + al → ideal、ideo + ate → ideate）。以下 7 語は parts を連結すると o が余るが、これは正しい語形成であり、parts はそのまま維持する（verify_data.py の素朴な連結判定では不一致になるが、Batch 1–6 にも同様の既存例あり）。

- ideal、idealist、idealize、idealistic、idealization、ideate、ideation

## KEPT（条件付きだが採用した video 語 12 語）

Batch 1–6 の先例通り、実在語で分解が透明かつ基体が基本語のものは採用し、条件付きである旨を note に記録した。級の再確認は動画制作時に行う。

| 語 | CEFR-J | 採用理由 |
|---|---|---|
| ecosystem | B1（2級相当） | MW / Oxford の見出し語。基体 system は基本語。 |
| ecotourism | 未収録 | 辞書確認済み。基体 tourism は基本語。 |
| electromagnetic | 未収録 | 辞書確認済み。基体 magnetic は基本語。 |
| electrocute | 未収録 | MW / Etymonline で混成語として確認。基体は execute の語尾。 |
| electrolysis | 未収録（専門寄り） | 辞書確認済み。基体 -lysis は透明。 |
| geopolitics | 未収録 | 辞書確認済み。基体 politics は基本語。 |
| geothermal | 未収録 | 辞書確認済み。基体 thermal は基本語。 |
| geocentric | 未収録 | 辞書確認済み。基体 centric は透明。 |
| hydroelectric | 未収録 | 辞書確認済み。基体 electric は基本語。 |
| hydraulic | 未収録 | Etymonline で語源確認（hydr- + aulos）。 |
| ideology | B2（準1級相当） | MW / Oxford の見出し語。基体 -logy は透明。 |
| ideologue | 未収録 | 辞書確認済み。基体 -logue は透明。 |

## 検証済み KEEP（added 語の辞書根拠・要約）

- **eco-**：ecocide（Wiktionary: eco- + -cide；MW；Oxford Learner's「the destruction of the natural environment」）、ecotone（Wikipedia：ecology + -tone）、ecotype、ecofeminism（MW）、ecofascism（Wikipedia）、ecocriticism（学術分野、Glotfelty）、ecoterrorism（Oxford Learner's、C2 トピック）、ecophysiology / ecotoxicology / ecozone（生態学用語集）、ecosphere（ABSP 用語集：the biosphere）、ecohydrology（UNESCO シソーラス；Wikipedia）、ecotopia（OED；Wordsmith：eco- + utopia の blend）、ecovillage、ecohouse（Wikipedia "Ecohouse"）、eco-warrior（Oxford / Cambridge の見出し語はハイフン形）、eco-friendly（MW / Oxford / Cambridge の見出し語はハイフン形）、eco-anxiety（Oxford Learner's の見出し語はハイフン形）、eco-labelling（OED の見出し語は "eco-labelling" / "eco-labeling"）。
- **electro-**：electrocute（MW：electr- + -cute；Etymonline）、electronegativity（Wiktionary：electro- + negativity）、electroluminescence（Wiktionary）、electromotive（Wordsmyth；Webster 1865）、electrodynamics（Wordsmyth；Webster 1865）、electrovibration（Wiktionary）、electroporation（Wordsmyth）、electrocardiogram / electroencephalogram / electroplate / electroshock / electrostatic / electrochemical / electrosurgery / electrotherapy / electrophoresis（Wordsmyth；Oxford Learner's）、electrolyte / electromagnet / electron / electrode（Wordsmyth；MW）。
- **geo-**：geodesic（Etymonline：geodesy + -ic、Greek geōdaisia「地球の分割」）、geode（Etymonline：Greek geodes「earthy」、gē + -oidēs）、geotag（Dictionary.com：geo- + tag；MW）、geofence（Wiktionary：geo- + fence；Cambridge）、geoblocking（Wiktionary：geo- + blocking）、georeference（SAGE Encyclopedia of GIS）、geohazard（SAGE Encyclopedia of Environmental Change：geological hazard の短縮形）、geotextile（土木工学用語集）、geosynchronous（Dictionary.com；Wiktionary）、geostationary（Cambridge；Oxford；Dictionary.com：geo- + stationary）、geomagnetic（Wiktionary）、geomorphology（Dictionary.com）、geosphere（IHO 用語集）、geophysics（Wordsmyth）、geochemistry（MW；Oxford）、geolocation（Wiktionary）、geopark / geotourism（Springer "Dictionary of Geotourism"）。
- **hydro-**：hydraulic（Etymonline：Greek hydraulikos、hydr- + aulos「管」）、hydrant（Etymonline：Greek hydr- + -ant）、hydrometer（Dictionary.com：hydro- + -meter）、hydroplane（MW：名詞は水面滑走モーターボート、動詞は水膜滑走）、hydroponics / hydrofoil / hydrosphere / hydrophobia / hydrophilic / hydrophobic / hydrolysis / hydropower（MW；Wordsmyth）、hydrocarbon（FreeDict：炭素と水素のみからなる化合物）、hydroelectric（FreeDict）、hydrothermal（Etymonline hydr- 系）、hydrodynamic / hydrotherapy（MW 見出し語）、hydrophone（MW：水中音を聴く器具、初出 1860；Collins：hydro- + -phone）、hydrate（MW：動詞「水分を与える」）。
- **ideo-**：ideocratic（OED：ideocracy に関する）、ideophone（Wiktionary）、ideomotor（OED：ideokinetic と同義；Wordsmyth：観念による無意識の運動）、ideography（OED：概念を表す図形記号の使用）、ideogram（OED：ideograph と同義）、ideograph（OED）、ideate（Wiktionary；Wordsmyth）、ideation（MW；Wiktionary：ideate + -ion）、ideological（OED；Wordsmyth）。
- **hydrogen**：元素名として標準的な見出し語。本セッションでは個別検索はしていない（注記のみ）。
- **注**：ecophobia / ecocentrism / ecolabel / ecotour は確認表にのみ現れ、txt の JSON エントリとしては存在しないため対象外（対応不要）。

## カウント（raw → final）

| prefix | raw video | raw added | raw 計 | final video | final added | final 計 | DROP 数 |
|---|---|---|---|---|---|---|---|
| eco- | 3 | 20 | 23 | 2 | 19 | 21 | 2（ecology, ecopark） |
| electro- | 3 | 20 | 23 | 3 | 19 | 22 | 1（electronics） |
| geo- | 3 | 20 | 23 | 3 | 18 | 21 | 2（geology, geoduck） |
| hydro- | 3 | 20 | 23 | 2 | 18 | 20 | 3（hydrology video＋added, dehydrate） |
| ideo- | 3 | 18 | 21 | 2 | 14 | 16 | 5（idealism video, idea, ideology-free, ideolect, ideate-like） |
| **計** | **15** | **98** | **113** | **12** | **88** | **100** | **13** |

- パーサー由来の偽エントリ 3 件（geo- added geocentric、ideo- added idealism、ideo- added ideologue）は上記の DROP 数に含めない。
- data.json（2616 語）との重複チェック（大文字小文字を区別せず）：最終 100 語に重複なし。重複で落とした 6 語の既存パックは ecology→grade2-ology、hydrology→grade2-ology、idealism→grade2-ism、electronics→pre1-ics、geology→grade2-ology、dehydrate→pre2-de。
- 検証チェック（最終ファイル）：word_in_example 全語 OK、parts 組み立ては結合母音 o 脱落の 7 語を除き OK、null フィールドなし、日本語の CJK 間スペースなし、英語の二重スペースなし、run 内重複なし、grades / videoGrades 付与済み。

## video 語の変更（コーディネーターへの申し送り）

- DROP した video 語：**ecology**（eco-）、**hydrology**（hydro-）、**idealism**（ideo-）。いずれも data.json の既存パックとの重複によるもの。
- 残った video 語 12 語はすべて条件付き KEEP（上記 KEPT 参照）。
- 欠けた 3 枠の補充はコーディネーター判断。added 側からの昇格は本検証では行っていない。
