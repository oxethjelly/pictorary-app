# Pictorary 拡張プログラム（アプリ先行・2026-12-22）

ユーザー決定 2026-12-22 22:58：「アプリの方の接頭辞をもっと増やしていって欲しい。このアプリの内容から動画を作る基礎にしたいので、まずはアプリで単語を網羅して」。
**流れが逆転した。** 従来は動画→アプリ（動画の3語をアプリに取り込む）だったが、今後は**アプリ→動画**（アプリの単語リストが将来の動画の元になる）。アプリに動画のないパックができてもよい。動画の3語は、アプリの単語の中から将来選ぶ（＝Gemini が選ぶ「video の3語」は将来の動画候補）。

出典：`MASTER-PREFIX-LIST.md`（全142項目＋差し替え5）。数え方：1項目＝アプリ1パック。✕＝級レベルの単語が存在しない（作らない）。

## 現状（v1.3.0、2026-12-22 時点）

- 実装済み：**27パック・561語**（3級 接頭辞7＝148語、準2級 接頭辞20＝413語）。★1／★2、CEFR＋NGSL 頻度つき。
- 残り：**作れるパック 113**（接頭辞 61＋接尾辞 52）。「約115パック」という以前の数えは誤り。115＝142−27 の引き算で、作れない✕5項目（a-/an-、ante-、circum-、amphi-、cis-）を含み、差し替え3本（photo-、fore-、bio-）を漏らしている。正しくは 113（内訳は下記）。
- 想定語数：1パックあたり追加語 ~20語＋動画語 0〜3語＝約23語 ×113 ≒ **約2,600語の新規追加**、完成時 **約3,150語**。級レベル語が足りないパックは数を水増ししない（語を捏造しない）。

## 残りパック一覧（級別）

### 3級 接尾辞 10（Batch 1）
| パック | 動画の語 | 備考 |
|---|---|---|
| -ful | helpful・careful・beautiful（3語、台本 v2 で確定） | |
| -less | careless・useless（2語のみ。helpless は2級のため不使用。3つ目はコロケーション a careless mistake） | |
| -er／-or | teacher・singer・visitor（3語、台本 v2 で確定。actor 不使用） | |
| -ly | quickly・slowly・friendly（3語、台本 v2 で確定。friendly は形容詞のまま） | |
| -y | rainy・sunny・cloudy（3語、台本 v2 で確定） | |
| -ish | 未定（Gemini が video 3語を選ぶ） | 台本なし |
| -en | 未定（Gemini が video 3語を選ぶ） | 台本なし。形容詞＋-en の動詞に限る |
| -ness | 未定（Gemini が video 3語を選ぶ） | 台本なし |
| -ment | 未定（Gemini が video 3語を選ぶ） | 台本なし |
| -ous | 未定（Gemini が video 3語を選ぶ） | 台本なし。-ful の語と重ねない |

### 準2級 接尾辞 12（Batch 2）
すべて動画なし・台本なし。Gemini が video 3語（準2級レベル・辞書確認つき）を選ぶ＋追加語 ~20語。
- v3a：-ive、-ity／-ty、-al、-ic／-ical、-ate、-ify／-fy
- v3b：-ize／-ise、-ance／-ence、-ant／-ent、-ery／-ry、-hood、-ship

### 準2級プラス 接頭辞 20（Batch 3）
- 動画あり（v3 台本 v2 で動画の語が確定済み。ビルド時に台本から確認すること）：ab-、ad-、bene-、contra-、photo-（差し替え）
- 動画なし（Gemini が video 3語を選ぶ）：counter-、endo-、eu-、hyper-、hypo-、infra-、intro-、iso-、mal-、ob-、per-、peri-、poly-、sur-、ultra-
- 作らない（✕）：a-/an-、ante-、circum-

### 2級 接頭辞 18（Batch 4）
すべて動画なし（設計書リスト基準。第1バッチの動画 un-・pre-・mis-・over- は設計書リスト外の別系統。**設計書リストとコースマップの食い違いは未決**だが、アプリは設計書リストを使う＝ユーザー決定 2026-12-20）。
- v2a：in-族（in-/im-/il-/ir- を1本に）、dia-、epi-、para-、meta-、ana-、apo-
- v2b：syn-/sym-、auto-、hemi-、demi-、vice-、hind-、step-
- v2c：cent-（3級と重複、級ごとに別パック）、deca-、penta-、quadri-

### 準1級 接頭辞 23（Batch 5）
- 動画あり（v3 台本あり。ビルド時に台本から動画の語を確認すること）：ambi-、arch-、be-、cata-、di-、fore-（差し替え）、bio-（差し替え）
- 動画なし（Gemini が video 3語を選ぶ）：dys-、hetero-、hexa-、homo-、intra-、macro-、mega-、meso-、neo-、octo-、omni-、pan-、proto-、pseudo-、retro-、supra-
- 作らない（✕）：amphi-、cis-

### 上級 接尾辞 30（Batch 6）
- 準2級プラス 11：-age、-arian、-ary、-dom、-ee、-eer、-ian／-an、-ure、-acy、-ancy／-ency、-esque（すべて動画なし。Gemini が video 3語を選ぶ）
- 2級 12：-tion、-able（第1バッチで動画制作済み。ビルド時に台本から動画の語を確認すること）、-ism、-ist、-ology／-logy、-ess、-th、-ile、-some、-ory、-ese、-ward(s)（後者10は動画なし）
- 準1級 7：-ette、-ics、-let、-like、-ling、-oid、-wise（すべて動画なし）

### 1級（Batch 7・未定）
MASTER リスト（142項目）は1級を含まない。1級の接頭辞・接尾辞リストは未定義。`grade-1/` には orientation しかなく、語彙パッケージは存在しない。**Batch 7 に入る前に、1級リストの出典（1級コース設計・英検1級の接辞リスト）を決めること。** 親・ユーザーへの確認事項。

## 拡張プログラム（順序＋バッチ）

1 Gemini ランは 5〜7 パック（準2級の run1〜3 と同じ規模）。各ラン：Gemini 生成（ブラウザで親が実行）→ PDF ダンプ → 抽出スクリプト → 検証 → ビルド（data.json＋ピクトグラム）→ verify_data＋E2E＋目視 → コミット → push・デプロイ。

| Batch | 内容 | ラン | パック数 | 想定新規語数 |
|---|---|---|---|---|
| 1 | 3級 接尾辞 | 1A：-ful・-less・-er/-or・-ly・-y（動画の語あり）／ 1B：-ish・-en・-ness・-ment・-ous（Gemini が video 3語を選ぶ） | 10 | ~230 |
| 2 | 準2級 接尾辞 | 2A：-ive・-ity・-al・-ic・-ate・-ify ／ 2B：-ize・-ance・-ant・-ery・-hood・-ship | 12 | ~275 |
| 3 | 準2級プラス 接頭辞 | 3A：ab-・ad-・bene-・contra-・counter-・endo-・eu- ／ 3B：hyper-・hypo-・infra-・intro-・iso-・mal-・ob- ／ 3C：per-・peri-・poly-・sur-・ultra-・photo- | 20 | ~460 |
| 4 | 2級 接頭辞 | 4A：in-族・dia-・epi-・para-・meta-・ana-・apo- ／ 4B：syn-・auto-・hemi-・demi-・vice-・hind-・step- ／ 4C：cent-・deca-・penta-・quadri- | 18 | ~415 |
| 5 | 準1級 接頭辞 | 5A：ambi-・arch-・be-・cata-・di-・dys- ／ 5B：hetero-・hexa-・homo-・intra-・macro-・mega- ／ 5C：meso-・neo-・octo-・omni-・pan-・proto- ／ 5D：pseudo-・retro-・supra-・fore-・bio- | 23 | ~530 |
| 6 | 上級 接尾辞 | 6A：準2級プラス v3a 6 ／ 6B：準2級プラス v3b 5 ／ 6C：2級 v3a 6 ／ 6D：2級 v3b 4＋-tion・-able ／ 6E：準1級 7 | 30 | ~690 |
| 7 | 1級 | リスト未定（上記参照）。リスト確定後にバッチ化 | — | — |

計：19 Gemini ラン（Batch 1〜6）＋ 1級は別途。

## Gemini ブリーフ（作成済み）

- Batch 1：`gemini-brief-grade3-suffix-run1.md`（動画の語あり5パック。run1 パターン）／`gemini-brief-grade3-suffix-run2.md`（Gemini が video 3語を選ぶ5パック。run2/run3 パターン）
- Batch 2：`gemini-brief-grade-pre2-suffix-run1.md`（6パック）／`gemini-brief-grade-pre2-suffix-run2.md`（6パック）
- 形式は確立済みの v2 パターン（プレーンテキスト JSON、コードブロックなし、接尾辞ごとに1オブジェクト、`"suffix"` キー、word／meaning／parts／how／example／note、最後に確認表）。接尾辞の parts は基部＋接尾辞の順。
- 3級接尾辞の動画の語は台本 v2 から確認済み（-ful helpful・careful・beautiful、-less careless・useless（2語）、-er/-or teacher・singer・visitor、-ly quickly・slowly・friendly、-y rainy・sunny・cloudy）。v3b 5本（-ish・-en・-ness・-ment・-ous）は台本が存在しないため、Gemini が video 3語を選ぶ。

## ビルド時の技術的前提

1. **星：なし**（ユーザー決定 2026-12-23「星はなくそう」。旧・星マッピング 準2級プラス★2、2級★3、準1級★4、1級★5 は廃止。`gradeStars()` は v1.6.0 で削除）。新しいパックにも `stars` フィールドを付けない。級は内部の制作順のみ。
2. **データ構造**：`data.json` は現在 `prefixes` 配列のみ。接尾辞パックは新しい種別として入れる（`suffixes` 配列の追加、または pack に種別フィールド。ビルド担当が決める）。pack の `id` は接尾辞の識別子（例：`suf-ful`）にすること。`video: true` は「動画の語」＝将来の動画候補を含む。
3. **抽出スクリプト**：`tools/extract_gemini_pre2*.py` は `"prefix"` キー前提。接尾辞ブリーフは `"suffix"` キーで出すため、抽出スクリプトの接尾辞対応版（例：`tools/extract_gemini_suffix.py`）が必要。ビルド担当が作る。
4. **コーパス再実行**：新しい単語が入るたびに `tools/enrich_corpus.py`（CEFR-J Wordlist v1.5＋NGSL 1.2）を再実行し、level／freqRank／freqBand を付与すること。カバーされない語は空欄（捏造しない）。
5. **カード**：`~/workspace/goals/youtube/work/community_cards_stars.py` は新しいパックのカードも生成できる。カード化はアプリ実装の後（別途）。
6. **検証ゲート**：`tools/verify_data.py`＋E2E＋目視＋ harsh-critic → コミット（oxethjelly）→ push（HEAD 突き合わせ）→ デプロイ → 本番確認。Gemini 出力は必ず辞書で直接検証すること（過去の実績：NotebookLM／Gemini の出力は捏造を含む。run2/run3 の video 3語も「条件付き」のまま）。

## 親がブラウザ Gemini で次に実行すること

1. **Batch 1 Run 1A**：`gemini-brief-grade3-suffix-run1.md` をブラウザ Gemini（oxethjelly Plus、Auto モード）に貼り、-ful・-less・-er/-or・-ly・-y の5パック分を生成させる。出力が長い場合は1〜2接尾辞ずつに分けて出させる。結果を PDF で保存し、`gemini-output-grade3-suffix-run1-part*.md` として置く（準2級 run1〜3 と同じ手順）。
2. **Batch 1 Run 1B**：`gemini-brief-grade3-suffix-run2.md` で -ish・-en・-ness・-ment・-ous の5パック分を同様に生成させる。
3. その後、Batch 1 のビルド担当（コーディネーター）を起こす：抽出→検証→ビルド→デプロイ。Batch 2（準2級接尾辞）のブリーフ2本は同じ手順で Run 2A／2B として実行できる。
4. 未決事項（ユーザーへの確認）：1級リストの出典。2級の設計書リスト vs コースマップの食い違い（アプリは設計書リストで進める＝決定済みだが、動画側との整合は未決）。
