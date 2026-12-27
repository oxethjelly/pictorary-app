# Batch 8 決定事項（語根シリーズ・バッチ1・語根ショート 39パック・v1.18.0）

検証はランごとに7本のサブエージェントが実施し、成果物は
`tools/batch8-run1-clean.json`（8A）〜`tools/batch8-run7-clean.json`（8G）。
各ランの詳細（DROPS / FIXES / KEPT の全件）は
`tools/batch8-run1-decisions.md`〜`tools/batch8-run7-decisions.md` を参照。
本書はビルド時の統合記録。
抽出元は `gemini-grade-roots-run1〜5-pymupdf.txt`、
`gemini-grade-batch1-prefix-run1-recovered-20261227.md`（8F、PDF なし）、
`gemini-grade-roots-shorts-run1-pymupdf.txt`（8G）。
ブリーフは `gemini-brief-grade-roots-run1〜5.md`、
`gemini-brief-grade-batch1-prefix-run1.md`、
`gemini-brief-grade-roots-shorts-run1.md`。
data.json の既存 152パック（2,925語）は変更しない
（ただし作業ツリーには P1 監査の13語修正が未コミットで含まれており、
本ビルドのベースはその作業ツリー版とする。スナップショット
`tools/data-v1.17.0-p1.json`。socio.next は null のまま。新チェーンは独立）。

## 検証結果（生データ 954語：video 117 + added 837）

- 8A：生 138語 → 最終 97語（video 11 + added 86）。ドロップ 39語＋
  パック間重複整理 2語（review・preview を vis added から除去）。
- 8B：生 138語 → 最終 118語（video 15 + added 103）。ドロップ 20語。
- 8C：生 138語 → 最終 107語（video 14 + added 93）。ドロップ 28語＋
  パック間重複整理 3語（manuscript・aqueduct・dismiss を added から除去）。
  scrib- video は抽出 JSON によれば inscription・prescription・
  transcript（状態ファイルの describe・script・inscription は誤り。
  JSON を正とした。状態ファイルの 8C 節は訂正要）。
- 8D：生 137語（重複除去後）→ 最終 109語（video 16 + added 93）。
  ドロップ 28語。
- 8E：生 138語 → 最終 116語（video 16 + added 100）。ドロップ 21語＋
  パック間重複整理 1語（unequal を equi added から除去）。
  translucent は 2つ目を luminaire へスワップ（Gemini 自身のパッチ）。
- 8F：生 115語 → 最終 112語（video 15 + added 97）。ドロップ 0語＋
  パック間重複整理 3語（prescribe・predict・report を added から除去）。
- 8G：生 67語 → 誤配置是正でユニーク 64語 → 最終 60語
  （video 12 + added 48）。ドロップ 16語。
- 合計：**719語**（video 99 + added 620）。昇格 18語により最終
  **video 117 + added 602 = 719語**。既存 2,925語と合わせて
  **3,644語**。video 合計 448 + 117 = **565語**。
- ピクトグラム：719語分＋接頭辞サムネイル 39個＝758個。

## パック間重複の整理（コーディネーター決定・9語）

video を残し added 側を除去。added/added は語根の自然な所属を残す。

- review：re- VIDEO を残し vis added から除去。
- preview：pre- VIDEO を残し vis added から除去。
- aqueduct：aqua- VIDEO を残し duc added から除去。
- prescribe：scrib added を残し pre added から除去。
- manuscript：manu- VIDEO を残し scrib added から除去。
- dismiss：dis added を残し mit added から除去。
- unequal：un added を残し equi added から除去。
- predict：dict- VIDEO を残し pre added から除去。
- report：port added を残し re added から除去。

## 既存 data.json と重なる video 語（5語・残す）

ブリーフ指定・タスク指示により video として残す。verify の重複
チェックではこの5語を明示的に許可する。

- transport（port- video）：pre2-trans に既存。
- export（port- video）：pre2-ex に既存。
- project（ject- video）：pro に既存。
- dictionary（dict- video）：pre2plus-ary の video 語に既存
  （8G 検証で判明。ブリーフの変更不可12語のため残す）。
- benevolence（vol- video）：pre2plus-bene の added に既存
  （8D 検証の判断は keep-as-video。コーディネーター決定：残す）。

## 動画の語（最終・昇格後）

- vis: **visit・view・vision**（vision を added から昇格）
- phon: **headphones・telephone・earphone**（telephone・earphone を昇格）
- aqua: **aquarium・aquatic・aqueduct**
- audi: **audio・audit・audition**（audition を昇格）
- sci: **conscience・conscious・consciousness**（conscious・consciousness を昇格）
- techn: **technological・technically・technique**（technique を昇格）
- chron: **chronic・chronology・synchronous**（synchronous を昇格）
- psych: **psychic・psychiatrist・psychiatry**（psychiatry を昇格）
- mort: **mortal・mortgage・immortality**（immortality を昇格）
- cred: **credible・credulous・credential**
- spir: **respiratory・conspire・perspire**
- tract: **tractor・contract・distract**
- viv: **vivid・vital・revive**
- scrib: **inscription・prescription・transcript**
- duc: **conduct・reduce・reduction**（reduction を昇格）
- mit: **mission・admission・permission**（admission・permission を昇格）
- flu: **fluent・influence・fluid**
- gen: **generate・gene・generation**（generation を昇格）
- manu: **manipulate・manufacture・manuscript**
- struct: **destruction・instruct・structure**
- rupt: **corrupt・disrupt・erupt**
- sens: **consensus・sense・sensible**
- nov: **innovation・novel・renovate**
- vol: **benevolence・volition・involuntary**（volition・involuntary を昇格）
- liber: **liberal・liberation・liberate**（liberate を昇格）
- migr: **migrate・migration・emigrate**
- equi: **equal・equivalent・equation**
- lev: **elevate・elevator・relevant**
- vor: **carnivore・herbivore・devour**（devour を昇格）
- luc: **lucid・illuminate・luminous**
- pre: **preview・prepare・previous**
- un: **unhappy・unlucky・uncommon**
- re: **return・repeat・review**
- dis: **disagree・disappear・dishonest**
- over: **overcome・overlook・overnight**
- spect: **inspect・expect・respect**
- dict: **predict・dictionary・dictate**
- ject: **project・reject・inject**
- port: **transport・import・export**

## コーディネーター決定：video 2語以下パックへの昇格（18件）

data.json 重複・誤語源で video 語が落ち、video が2語以下になった
12パックについて、Batch 6・7 の前例（historian・geology・astronomy
らの added→video 昇格）と同じ型で added から昇格し、全パック
video 3語に揃える。昇格語の note に昇格の旨を記録する。

- vis: **vision**（visible が suf-ive と重複で DROP されたため。
  CEFR-J B1）
- phon: **telephone**（microphone が data.json 重複で DROP）・
  **earphone**（symphony が data.json 重複で DROP）
- audi: **audition**（audible が data.json 重複で DROP。CEFR-J B2）
- sci: **conscious**（scientist が data.json 重複で DROP。CEFR-J B1）・
  **consciousness**（scientific が data.json 重複で DROP。CEFR-J B2）
- techn: **technique**（technician が data.json 重複で DROP。CEFR-J B1）
- chron: **synchronous**（synchronize が grade2-syn と重複で DROP）
- psych: **psychiatry**（psychology が grade2-ology と重複で DROP）
- mort: **immortality**（immortal が grade2-in と重複で DROP）
- duc: **reduction**（educate が suf-ate と重複で DROP）
- mit: **admission**（transmit が pre2-trans と重複で DROP）・
  **permission**（permit が pre2plus-per と重複で DROP）
- gen: **generation**（generous が suf-ous と重複で DROP）
- vol: **volition**（voluntary が pre2plus-ary と重複で DROP）・
  **involuntary**（malevolent が pre2plus-mal と重複で DROP）
- liber: **liberate**（deliberate は lībra「天秤」由来で liber- ではなく DROP）
- vor: **devour**（omnivore が data.json 重複で DROP）

## 条件付き video 語の扱い

Batch 1〜7 と同じ扱い：実在し、分解が透明で、基部が基本語なら
アプリには採用し、note に条件付きの旨を残す。級の再確認は将来の
動画制作時に行う。条件付き video 語は 117語中 40語超
（8A aqua- 3語＋conscience、8B 10語、8C 5語、8D 6語、8E 11語、
8F 0語、8G 12語中大半が CEFR-J 未確認）。
詳細は各ランの decisions 文書参照。

## DROPS（除外する語・計 137語＋パック間整理 9語）

### 8A（39語）

- data.json 重複 22語：visible・visitor・interview・invisible・
  provide・survey／microphone・symphony・megaphone・homophone・
  monophonic・euphony・hydrophone／audible・audience／scientist・
  scientific・science・omniscient・pseudoscience／technician・
  technology。
- 語源誤り 1語：divide（dis-＋-videre「分ける」で videre「見る」とは
  別系統。8F dis- には残る）。
- 見出し語なし・造語 6語：aquaticism・aquaticist・aquariumist・
  audiofile・technophile-friendly・technologicality・
  technologicalism。
- 複数形・屈折形 6語：aquatics・aquatints・audiences・
  technicalities・auditioned・auditing。
- 句 2語：social science・computer science。
- ラン内重複 1語：aquatic（added 側。video を残す）。
- パック間整理 2語：review・preview（vis added。re-／pre- の video
  として残す）。

### 8B（20語）

- data.json 重複 12語：synchronize・psychology・immortal／
  anachronism・monochrome・diachronic・psychopath・psychologist・
  postmortem・conspiracy・subtract・abstract。
- 誤語源 3語：morgue・spiraled・entracte。
- ハイフン複合語 2語：chronicle-like・credulity-based。
- 見出し語なし 1語：chronometered。
- 廃語＋同パック語と意味重複 2語：mortalness・credent。
- video/added 重複 5語は added 側のみ DROP（psychic・psychiatrist・
  perspire・contract・distract）。

### 8C（28語）

- data.json 重複 25語：survival・survivor／subscribe・postscript・
  transcribe／educate（video）・conductor・education・product・
  productive・introduction・deduct・abduct／transmit（video）・
  permit（video）・admit・omit・promise・submit・submission・
  intermission／fluency／generous（video）・genetics・hydrogen。
- 実在しない 3語：devisualize・postscriptum・flu。
- パック間整理 3語：manuscript・aqueduct・dismiss（added 側）。

### 8D（28語）

- data.json 重複 17語：abrupt・benevolent・construct・destructive・
  extrasensory・hypersensitive・infrastructure・interrupt・manual・
  nonsense・novelist・obstruct・sensitive・sensory・volunteer・
  voluntary（video）・malevolent（video）。
- video/added 内重複 9語は added 側のみ DROP：manufacture（名詞側）・
  corrupt・disrupt・consensus・sensible・novel・renovate・
  benevolence・malevolent。
- 誤語根 9語：mandarin・mansion・novena・regenerate・volution・
  revolt・volume・voluminous・voluble。
- 見出し語なし 1語：nonbankrupt。句 1語：voluntarily-funded。

### 8E（21語）

- data.json 重複 11語：liberty・delivery・libertarian・immigrant・
  equality・equipment・adequate・inadequate・irrelevant・
  omnivore（video）・omnivorous。
- 語源が誤り 9語：deliberate（video。dē-＋lībrāre「量る」由来で
  liber「自由」ではない）・deliberately・deliberation・
  deliberative・migraine・equip・savory・divorce・flavor。
- 廃語・意味不一致 1語：demigrate。
- スワップ：luc added の 2つ目 translucent → luminaire
  （Gemini 自身のパッチを適用。1つ目は残す）。
- パック間整理 1語：unequal（equi added。un added として残す）。

### 8F（0語＋パック間整理 3語）

- ドロップなし。全115語を辞書で直接確認済み。
- パック間整理 3語：prescribe・predict（pre added。scrib added・
  dict- video として残す）、report（re added。port added として残す）。

### 8G（16語）

- data.json 重複 15語：introspect・perspicacious・prospect・
  respectful・retrospect・retrospective／addict・benediction・
  contradict・dictatorship・malediction・prediction／object・
  subject／portable。
- subjugate：jug-（くびき）由来で ject- ではない。
  Gemini 自身も DROP 推奨。

## FIXES（コーディネーターが clean JSON に適用した修正）

- パック間重複整理 9語（上記）。
- 意味の重複（verify ゲートで失敗するため必須）：phon- gramophone
  「蓄音機（レコード式）」／phonograph「蓄音機（円筒式）」、
  audi- auditory「聴覚の」／audial「聴覚に関する」／auditive
  「聴覚的な」、viv- revive「生き返らせる」／revivify
  「よみがえらせる」、gen- general「一般的な」／generic「一般名の」、
  manu- emancipate「解放する」／manumit「奴隷を解放する」。
- revivify の例文を "A short nap will revivify her."
  （「短い昼寝で彼女は元気を取り戻すだろう。」）に書き換え
  （元の例文は revivified で verify の語包含チェックに失敗するため）。
- その他の FIXES は各ランの clean JSON・decisions 文書に適用済み。
  要点：8A の grades タグ誤り（["g1"]/["g2"] → ["pre2"] に付け直し）、
  8B chronic の how「「時間に関わるもの」→「長く続く・慢性の」」、
  8G の誤配置 3語（dictation→dict-、injection・ejection→ject-）、
  8C の scrib- video は JSON（inscription・prescription・
  transcript）を正としたこと、8D の benevolence は video として残すこと。

## KEPT（条件付きだが維持する語）

詳細は各ランの decisions 文書を参照。要点のみ：

- 条件付き video 語（上記「条件付き video 語の扱い」参照）。
- 分解が不確かだが辞書確認済みで維持した語：8A の view・video・
  envy・aquarelle・aquarobics・audio・audit（語根のみの語。parts が
  組み立たない旨を note に記録。既存 data.json にも同型の語多数）、
  8B の mortalize・miscredit・microchronometer・recredit・
  psychogeography（現代 MW に見出し語なし。Webster 1913／OED／
  Collins／専門辞書で確認）、8C の transcript（trans-＋script の
  s 共有。data.json の transcribe と同型）、8E の cantilever
  （第1要素は不確かと明記）、nonliberal・luciferin、8F の
  overreach・overrun・oversea・overbridge・overarch・overleap
  （まれ・地域限定だが辞書見出し語あり）、8G の addicted（addict は
  重複だが addicted は data.json になく維持）。
- 8A の新パーツ型：headphones の `-s`、gramophone の `-o-`、
  aqueduct の `-e-`（連結母音）。いずれも parts 連結で見出し語に
  組み立つため採用。

## 意味が近い語の扱い（クイズの衝突）

Batch 3〜7 と同じく、意味が完全重複する語は落とし、日本語の意味が
区別できる語は維持する。パック間の同一意味はクイズがパック内出題の
ため対応不要。8F の unfriendly／unkind、uncommon／unusual は意味を
書き分けて維持（unkind→「意地悪な」、unusual→「めったにない」）。

## 例文について

- 活用形・複数形の例文は、Batch 3〜7 と同じく自然な英語の例文として
  維持し、修正しない。ただし verify の「例文は見出し語を含む」
  チェックに失敗するものは修正する（8F の disqualify・overrun・
  overthrow、8C の mortify、revivify）。
- 8F の台本指定 video 分解 3語（prepare・repeat・overcome）は
  parts 連結が見出し語にならないが、ブリーフが台本通りと明記して
  いるためそのまま維持する（note に記録）。

## パック数・語数（最終）

- vis: video 3 + added 11 = 14（vision を昇格。review・preview を
  added から除去）
- phon: video 3 + added 13 = 16（telephone・earphone を昇格）
- aqua: video 3 + added 14 = 17
- audi: video 3 + added 14 = 17（audition を昇格）
- sci: video 3 + added 13 = 16（conscious・consciousness を昇格）
- techn: video 3 + added 14 = 17（technique を昇格）
- chron: video 3 + added 14 = 17（synchronous を昇格）
- psych: video 3 + added 17 = 20（psychiatry を昇格）
- mort: video 3 + added 16 = 19（immortality を昇格）
- cred: video 3 + added 18 = 21
- spir: video 3 + added 18 = 21
- tract: video 3 + added 17 = 20
- viv: video 3 + added 17 = 20
- scrib: video 3 + added 15 = 18
- duc: video 3 + added 11 = 14（reduction を昇格。aqueduct を除去）
- mit: video 3 + added 11 = 14（admission・permission を昇格。
  dismiss を除去）
- flu: video 3 + added 18 = 21
- gen: video 3 + added 17 = 20（generation を昇格）
- manu: video 3 + added 16 = 19
- struct: video 3 + added 16 = 19
- rupt: video 3 + added 17 = 20
- sens: video 3 + added 15 = 18
- nov: video 3 + added 17 = 20
- vol: video 3 + added 10 = 13（volition・involuntary を昇格）
- liber: video 3 + added 13 = 16（liberate を昇格）
- migr: video 3 + added 17 = 20
- equi: video 3 + added 14 = 17（unequal を除去）
- lev: video 3 + added 19 = 22
- vor: video 3 + added 15 = 18（devour を昇格）
- luc: video 3 + added 20 = 23
- pre: video 3 + added 18 = 21（prescribe・predict を除去）
- un: video 3 + added 20 = 23
- re: video 3 + added 19 = 22（report を除去）
- dis: video 3 + added 20 = 23
- over: video 3 + added 20 = 23
- spect: video 3 + added 14 = 17
- dict: video 3 + added 8 = 11
- ject: video 3 + added 10 = 13
- port: video 3 + added 16 = 19
- 合計：**719語**（video 117 + added 602）。既存 2,925語と合わせて
  **3,644語**。video 合計 448 + 117 = **565語**。
- ピクトグラム：719語分＋接頭辞サムネイル 39個＝758個。

## パックのメタ情報

- id（39）：vis, phon, aqua, audi, sci, techn, chron, psych, mort,
  cred, spir, tract, viv, scrib, duc, mit, flu, gen, manu, struct,
  rupt, sens, nov, vol, liber, migr, equi, lev, vor, luc,
  pre, un, re, dis, over, spect, dict, ject, port
  （v1.16.0 総合パック形式：学年プレフィックスなしの素の接辞 id）
- label：vis-, phon-, aqua-, audi-, sci-, techn-, chron-, psych-,
  mort-, cred-, spir-, tract-, viv-, scrib-, duc-, mit-, flu-, gen-,
  manu-, struct-, rupt-, sens-, nov-, vol-, liber-, migr-, equi-,
  lev-, vor-, luc-, pre-, un-, re-, dis-, over-, spect-, dict-,
  ject-, port-
- meaning：見る／音・声／水／聞く／知る／技術・技芸／時間／心・魂／
  死／信じる／息をする・呼吸する／引く・引っ張る／生きる／書く／
  導く／送る／流れる／生む／手／建てる／壊す／感じる／新しい／
  望む／自由／移る／等しい／持ち上げる／食べる／光／前に／
  〜でない／再び／後ろへ／反対・否定／越えて／上に／見る／言う／
  投げる／運ぶ（すべてブリーフの意味指定に準拠）
- statement：「vis- は「見る」という意味です。」等
  （上記 meaning と同じ形）
- picto：prefix-vis 等（既存の prefix-astro 等と同じ型）
- kind：'prefix'（語根もブリーフ指定により接頭辞と同じ扱い）
- grades：8A ["pre2"]、8B ["pre1"]、8C ["g2"]、8D ["pre1"]、
  8E ["pre1"]、8F ["g3", "pre2"]、8G ["pre2"]
- stars：なし（v1.6.0 で星システム全面廃止のため、付けない）
- next チェーン：vis → phon → aqua → audi → sci → techn →
  chron → psych → mort → cred → spir → tract → viv → scrib →
  duc → mit → flu → gen → manu → struct → rupt → sens → nov →
  vol → liber → migr → equi → lev → vor → luc → pre → un → re →
  dis → over → spect → dict → ject → port → null（Batch 8 チェーンは
  独立。socio.next は null のまま。Batch 7 の g1 チェーン追加と同じ型）
