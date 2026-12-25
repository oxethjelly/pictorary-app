# 英検1級 接頭辞リスト（Pictorary・1級）

- 作成日：2026-12-23
- 目的：Pictorary 拡張プログラム Batch 7（1級）の接頭辞リスト。S-CBT コースは 3級〜準1級までで 1級の設計書・接辞リストが存在しないため、本リストは新規に調査して作成した。語を捏造しない。
- 星：なし（ユーザー決定 2026-12-23「星はなくそう」。級は内部の制作順のみで、アプリに星も級も表示しない）。
- 数え方：1項目＝アプリ1パック。複合形（in-族など）は1本にまとめる。結合形（bio-・photo- の前例）も接頭辞パックとして扱う。

## 出典・検証方法

- **接頭辞の意味**：Wikipedia「English prefix」一覧（Native／Neo-classical）＋ Etymonline（語源・分解）。
- **例語の実在・意味**：Cambridge Dictionary の見出し語として確認（辞書に載っている語のみ）。
- **1級レベルであることの確認**：次の3点を組み合わせて判断した。
  1. ユーザー本人の1級試作バッチ60（`~/workspace/goals/1-1/files/prototype-batch-60.md`、過去問25回の頻度分析）に含まれる語は1級語として直接確認済み（ecosystem・pathogen・belligerent）。
  2. 公開ソースの CEFR-J Wordlist v1.5（7,799語・B2まで）に載っていない、かつ頻度資料 NGSL 1.2（2,809語・高頻度語）に載っていない語は、B2以上の上級語である（参考：ecosystem は CEFR-J では B1だが1級の過去問に出るため、CEFR-J の級は1級判定の決め手にはしない）。
  3. 下の級（3級〜準1級）のリストに含まれていないこと（`MASTER-PREFIX-LIST.md`・`affix-master-list.md` と突き合わせ済み）。
- **分解の確認**：belli-・demo-・patho- は Etymonline で直接確認（belligerent＝bellum「戦争」＋gerere、demagogue＝dēmos「民衆」＋agōgos「導く者」、pathogen＝pathos「病気」＋-gen「生む」）。それ以外は Wikipedia の接頭辞意味＋標準的な形態素分解（astro-＋physics など）で透明なもののみ。
- **動画の語**：1級の動画は存在しないため、すべての接頭辞で Gemini が video 3語を選ぶ（Brief 参照）。下記の例語は事前に辞書確認済みの候補で、Gemini は改めて辞書で1級レベルを確認して使うこと。確認できない語があれば別の1級語に置き換えること。

## 最終リスト（15本）

### 7A

| # | 接頭辞 | 意味 | 例語（1級レベル・辞書確認済み） | 備考 |
|---|---|---|---|---|
| 1 | astro- | 星 | astrophysics（天体物理学）、astrobiology（宇宙生物学）、asteroid（小惑星） | 結合形。asteroid は3語の中で最も平易（準1級寄り） |
| 2 | back- | 後ろへ／逆に | backlash（強い反発）、backfire（裏目に出る）、backtrack（方針を撤回する） | 土着の接頭辞。step-・self- と同じ複合型。3語とも意味が部品の和ではない点が指導の要点 |
| 3 | belli- | 戦争 | belligerent（好戦的な）、bellicose（好戦的な）、belligerence（好戦性） | 結合形。belligerent は1級試作バッチ60（w018）に含まれる1級語。bellicose は Etymonline で bellum「戦争」からの派生を確認 |
| 4 | crypto- | 隠れた／秘密の | cryptography（暗号学）、cryptic（謎めいた）、cryptocurrency（暗号通貨） | 結合形。cryptic は定番の1級語 |
| 5 | demo- | 民衆 | demography（人口統計学）、demagogue（扇動政治家）、democratization（民主化） | 結合形。demagogue は Etymonline で dēmos「民衆」＋agōgos「導く者」を確認 |

### 7B

| # | 接頭辞 | 意味 | 例語（1級レベル・辞書確認済み） | 備考 |
|---|---|---|---|---|
| 6 | eco- | 生態 | ecosystem（生態系）、ecotourism（エコツーリズム）、ecology（生態学） | 結合形。ecosystem は1級試作バッチ60（w036）に含まれる1級語。economy／economics（家計の意）は2級レベルのため、このパックでは生態の意味に絞ること |
| 7 | electro- | 電気 | electromagnetic（電磁気の）、electrocute（感電死させる）、electrolysis（電気分解） | 結合形。electrolysis は専門寄り |
| 8 | geo- | 地球／土地 | geopolitics（地政学）、geothermal（地熱の）、geocentric（地球中心の） | 結合形。geopolitics は定番の1級語（時事）。geography／geology／geometry は平易なためこのパックの中心にはしない |
| 9 | hydro- | 水 | hydroelectric（水力発電の）、hydraulic（水圧の／油圧の）、hydrology（水文学） | 結合形。hydrology は専門寄り |
| 10 | ideo- | 考え／理念 | ideology（イデオロギー）、idealism（理想主義）、ideologue（イデオローグ） | 結合形。ideology は CEFR-J では B2（準1級寄り）だが学術語の中核のため採用。idealism・ideologue が1級の軸 |

### 7C

| # | 接頭辞 | 意味 | 例語（1級レベル・辞書確認済み） | 備考 |
|---|---|---|---|---|
| 11 | ortho- | 正しい／まっすぐな | orthodox（正統派の）、orthography（正書法）、orthodontics（歯科矯正学） | 結合形。orthodox は定番の1級語。orthodontics は専門寄りだが一般に知られた語 |
| 12 | paleo- | 古い | paleontology（古生物学）、paleolithic（旧石器時代の）、paleozoic（古生代の） | 結合形。paleozoic は専門寄り |
| 13 | patho- | 病気／苦しみ | pathogen（病原体）、pathology（病理学）、pathological（病的な） | 結合形。pathogen は1級試作バッチ60（w034）に含まれる1級語。pathogenic は Etymonline で pathos「病気」＋-gen「生む」を確認 |
| 14 | pyro- | 火 | pyrotechnic（花火の）、pyromaniac（放火癖のある人）、pyrolysis（熱分解） | 結合形。pyrolysis は専門寄り |
| 15 | socio- | 社会 | sociopath（社会病質者）、socioeconomic（社会経済的な）、sociology（社会学） | 結合形。sociopath は定番の1級語。sociology は準1級寄りだが社会学の基本語のため採用 |

## 除外した候補（作らない）と理由

Wikipedia「English prefix」一覧と1級試作バッチ60を突き合わせて検討し、次は除外した。1級レベルの例語が2語以上そろわないものは作らない（amphi-・cis- と同じルール）。

| 候補 | 意味 | 除外理由 |
|---|---|---|
| Afro- | アフリカの | Afro-American・Afro-Caribbean など民族・固有名詞の複合のみ。1級レベルの派生語がない |
| Anglo- | イングランドの | Anglo-Saxon・Anglo-American など固有名詞の複合のみ |
| Euro- | ヨーロッパの | Eurocentric・Eurozone など固有名詞の複合のみ |
| Franco- | フランスの | Francophile・Franco-German など固有名詞の複合のみ |
| Indo- | インドの | Indo-European のみ。固有名詞の複合 |
| cryo- | 氷 | cryogenics・cryotherapy・cryosurgery などすべて医療・科学の専門語。一般の1級語がない |
| gyro- | 回転 | gyroscope・gyrocopter のみ。専門語・まれな語しかない |
| deuter- | 2番目の | deuteragonist・deuterogamy のみ。文学・まれな語しかない |
| du-/duo- | 2つの | dual・duet・duplicate は平易。1級レベルは duplicity（欺瞞）のみで1語しかない |
| idio- | 個々の | idiosyncrasy（1級語）はあるが、他は idiolect（言語学）・idiopathic（医学）など専門語のみ。一般の1級語が1語しかない |
| macr- | 長い | macro-（準1級で採用済み）の異形態。別パックにしない |
| maxi- | 非常に大きい | maxi-skirt などファッション用語のみ |
| midi- | 中くらいの | midi-length など数語のみ。1級レベルの語がない |
| ped- | 足 | pedal・pedestrian は平易。1級レベルの語がない |
| pleo- | 多い | pleonasm・pleroma のみ。まれな語しかない |
| pod- | 足 | podiatrist（医学）・podium（平易）のみ |
| preter- | 越えて | preternatural のみ。1語しかない |
| pros- | 〜へ向かって | prostrate（1級語）はあるが、他は prosthesis（医学）・prose（平易）のみ。一般の1級語が1語しかない |
| quasi- | ほぼ／準〜 | quasi-official・quasi-legal など quasi-＋平易な形容詞の透明な複合のみ。独自の1級語彙がなく、絵にしにくい |
| sol- | 1人で | solitude・solitary・solo は solus からの派生で、生産的な接頭辞ではない。接頭辞パックにしない |
| twi- | 2つの | twilight・twibill のみ。twilight は平易で1級レベルの語がない |
| super- | 上に／超えて | 3級の16本に採用済み（重複のため除外） |
| sub-/sup- | 下に | sub- は準2級で採用済み（sup- はその異形態） |
| gain-・umbe-・y- | 古語 | 設計書の決定どおり対象外・注記のみ |

## Batch 7 の構成

- 7A：astro-・back-・belli-・crypto-・demo-（5本）→ `gemini-brief-grade1-prefix-run1.md`
- 7B：eco-・electro-・geo-・hydro-・ideo-（5本）→ `gemini-brief-grade1-prefix-run2.md`
- 7C：ortho-・paleo-・patho-・pyro-・socio-（5本）→ `gemini-brief-grade1-prefix-run3.md`
- すべて動画なし（Gemini が video 3語を選ぶ）。video 3語は1級レベル・辞書確認つき。追加語は級を問わず20語以上を目標とする（Batch 3〜6 と同じ）。
- 想定語数：15パック × 約23語 ＝ 約345語。アプリ全体は約3,500語になる見込み。

## 検証できなかったこと・親への確認事項

- **例語の1級レベルは、過去問の直接確認ではない**（ecosystem・pathogen・belligerent の3語を除く）。残りの例語は「辞書の見出し語＋CEFR-J／NGSL に不在（B2以上・高頻度語でない）＋学術語」という間接的な根拠で1級レベルと判断した。Batch 7 のビルド時に、Gemini が改めて辞書で1級レベルを確認し、確認できない語は「条件付き」と注記するか置き換えること（Brief のルールに明記済み）。
- **back- は最も境界線上**の採用。土着の複合型接頭辞で、step-・self- と同じ扱い。backlash／backfire／backtrack はいずれも部品の和ではない意味を持つため指導上の価値があると判断したが、ビルド時に再検討してもよい。
- **eco- は意味を生態に絞る**（economy／economics は2級レベル）。Brief に明記済み。
- **1級の接尾辞は本リストの対象外**。1級の接尾辞（例：-ize の上級用法など）は、コース設計がないため本リストでは扱わない。必要になれば別途リストを作ること。
