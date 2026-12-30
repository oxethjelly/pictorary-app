'use strict';
/* Pictorary MVP — ピクトグラムで覚える英検3級・準2級の単語帳（静的サイト）。
 * 画面は4つ（ホーム／接頭辞／単語／クイズ）＋設定。
 * 学習が第一。ガチャなし。二つ名なし（MVP）。
 * 進捗は localStorage のみ。クイズの正解も「覚えた」に反映する。
 * 音声はブラウザの読み上げ（任意機能）。v1.1 で単語音声クリップに差し替え予定。
 * v1.13.0: ホームに検索＋CEFR／英検タブ。関連語は接頭辞タグのハイパーリンクで見る（類義語なし）。
 * 検索結果の各単語に接頭辞タグを表示。単語画面では語根のパーツも検索タグにする。
 * v1.14.0: 「語根」一覧（2語以上の語根、単語数の多い順）。語根をタップすると
 * その語根を含む単語の一覧（パーツ完全一致）が出る。
 * v1.15.0: 語根を接頭辞・接尾辞と同格に。ホームは接頭辞→語根→接尾辞の
 * 3セクション（語根は上位12語根のカード＋一覧への入口）。語根の専用ページ
 * （route `root`）を新設し、語根タグ・語根一覧のタップはそのページへ。
 * 順番は単語の並び（接頭辞＋語根＋接尾辞）と同じ（ユーザー指示 2026-12-25）。
 * v1.16.0: 学年別パックを総合パックに統合（inter/pro/cent の3件）。
 * 各単語に学年タグ `grades`（g3/pre2/pre2plus/g2/pre1/g1）を付け、
 * 英検タブの絞り込みをパック単位から単語レベルのタグに変えた。
 * 動画語には `videoGrades`（その学年の動画で紹介した級）も付く。
 * 旧パックID（pre2-inter/pre2-pro/grade2-cent）は新IDへ読み替える。
 * v1.19.0: 単語ページに YouTube 動画の埋め込み（word-videos.json が
 * 単語→公開済み動画の対応表。data.json は触らない。動画がない単語は
 * 何も表示しない。Shorts と縦長編（まとめ長編 4本は 1080×1920）は
 * 9:16、横長の prefix 長編は 16:9 の枠で埋め込む）。
 * v1.20.0: P2語彙監査の修正20語を反映（data.json のみ。引用符の不整合
 * 12語、how の文字列 "null"→null 4語、episode の parts→[]、
 * overcome・homonym・hydrogen の修正）。word-videos.json は変更なし。
 * v1.22.0: フラッシュカードモード（めくる式）。ホーム（まだの単語から
 * 30語）とパックページ（全単語／まだの単語だけ）から入る。表面は
 * ピクトグラム＋英単語、裏面は意味＋分解＋例文1つ。「覚えた」は既存の
 * learned 記録をそのまま使い、「まだ」はもう一度の山に入れる。星なし。
 */

const DATA_URL = 'data.json';
const WORD_VIDEOS_URL = 'word-videos.json';
const LS_LEARNED = 'pictorary.learned.v1';
const LS_QUIZ = 'pictorary.quiz.v1';
const HAS_SPEECH = 'speechSynthesis' in window;

let DATA = null;
let WORD_VIDEOS = {}; // 単語 → 公開済み YouTube 動画（word-videos.json）。読めなくてもアプリは動く。
let learned = loadJSON(LS_LEARNED, {});
let quizBest = loadJSON(LS_QUIZ, {});
let route = { name: 'home' };
let quiz = null; // { prefixId, questions, index, score, answered }
let flash = null; // フラッシュカード（v1.22.0）: { deck, index, flipped, learned, again, origin, round }

const screen = document.getElementById('screen');

/* ---------- helpers ---------- */
function loadJSON(key, fallback) {
  try {
    const raw = localStorage.getItem(key);
    return raw ? JSON.parse(raw) : fallback;
  } catch (e) { return fallback; }
}
function saveJSON(key, value) {
  try { localStorage.setItem(key, JSON.stringify(value)); } catch (e) { /* 保存できない端末では無視 */ }
}
function esc(s) {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;')
    .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}
function shuffle(arr) {
  const a = arr.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}
/* 旧パックID → 新パックID（v1.16.0 の総合パック化で統合された3件）。
 * 旧IDで開かれた画面・リンク・保存済み履歴は、新IDのパックへ読み替える。
 * URL 構造は変わらない（パックページは ID で開く形のまま）。 */
const LEGACY_PACK_IDS = {
  'pre2-inter': 'inter',
  'pre2-pro': 'pro',
  'grade2-cent': 'cent',
};
function packById(id) {
  const resolved = LEGACY_PACK_IDS[id] || id;
  return DATA.prefixes.find(p => p.id === resolved)
    || (DATA.suffixes || []).find(p => p.id === resolved);
}
function prefixById(id) { return packById(id); }
/* ---------- 分解パーツのタグ化（v1.11.0） ----------
 * 単語画面の「分解」で、パーツのテキストがアプリ内のパックに一致したら
 * そのパックへのタグ（ボタン）にする。タップでそのパックの単語一覧へ。
 * 照合は正規化して行う：前後の "-" を除去し、pack.id / pack.label
 * （"/"・"／" 区切りの各部分も）と比較する。
 * 同じ名前のパックが複数ある場合（v1.16.0 以前は inter / pro / cent / en）、
 * いま見ている単語のパックを優先し、なければデータ順で先のものを選ぶ。
 * v1.16.0 の総合パック化で inter / pro / cent は1パックになったため、
 * この曖昧さは解消された（en は pre2-en の1パックのみ）。
 * 一致しないパーツ（語根など）は plain text のまま。
 * data.json は変えない。表示層だけの変更。 */
function normAffix(s) {
  return String(s).trim().replace(/^-+|-+$/g, '').toLowerCase();
}
let partPackMap = null;
function buildPartPackMap() {
  const map = new Map();
  const add = (key, id) => {
    if (!key) return;
    if (!map.has(key)) map.set(key, []);
    if (!map.get(key).includes(id)) map.get(key).push(id);
  };
  for (const p of allPacks()) {
    add(normAffix(p.id), p.id);
    add(normAffix(p.label), p.id);
    for (const seg of String(p.label).split(/[/／]/)) add(normAffix(seg), p.id);
  }
  return map;
}
function packForPart(text, currentPackId) {
  if (!partPackMap) partPackMap = buildPartPackMap();
  const ids = partPackMap.get(normAffix(text));
  if (!ids || ids.length === 0) return null;
  if (currentPackId && ids.includes(currentPackId)) return packById(currentPackId);
  return packById(ids[0]);
}
/* 頻度・レベル表示（v1.3.0）：ある部分だけを出す。
 * 頻度 高 · A2 / 頻度 中 / A2 / （どちらもなし → 何も出さない）。 */
function corpusMark(w) {
  const parts = [];
  if (w.freqBand) parts.push(`頻度 ${w.freqBand}`);
  if (w.level) parts.push(w.level);
  return parts.join(' · ');
}
function learnedCount(prefix) {
  return prefix.words.filter(w => learned[w.word]).length;
}
function allPacks() {
  return DATA.prefixes.concat(DATA.suffixes || []);
}
function totalWords() {
  return allPacks().reduce((n, p) => n + p.words.length, 0);
}
function totalLearned() {
  return allPacks().reduce((n, p) => n + learnedCount(p), 0);
}

/* ---------- 英検の級タグ（v1.16.0） ----------
 * 学年は単語レベルのタグ `word.grades` で持つ（g3 / pre2 / pre2plus /
 * g2 / pre1 / g1）。1つの単語が複数の学年に属する場合はタグをすべて持つ
 * （例：interact は ['g3', 'pre2']）。動画語はさらに `videoGrades`
 *（その学年の動画で紹介した級）を持つ。
 * パック単位の級判定は v1.16.0 で廃止した（総合パックは複数学年にまたがる
 * ため、パックに1つの級は割り振れない）。旧 data.json（v1.12.0 以前）の
 * ように grades を持たない単語は 'unknown'（級未確認）として扱い、
 * 「すべて」タブと「級未確認」タブで表示する（表示から漏らさない）。
 * packGrade() は旧呼び出しとの互換のためだけに残す：パックの単語が持つ
 * タグのうち最も易しい級を返す（単語がなければ 'unknown'）。 */
const GRADE_ORDER = ['g3', 'pre2', 'pre2plus', 'g2', 'pre1', 'g1'];
function wordGrades(w) {
  const g = w.grades;
  if (Array.isArray(g) && g.length > 0) return g.filter(x => GRADE_ORDER.includes(x));
  return ['unknown'];
}
function packGrades(p) {
  const out = [];
  for (const w of p.words) {
    for (const g of wordGrades(w)) if (!out.includes(g)) out.push(g);
  }
  return out.sort((a, b) => GRADE_ORDER.index(a) - GRADE_ORDER.index(b));
}
function packGrade(p) {
  const gs = packGrades(p);
  return gs.length > 0 ? gs[0] : 'unknown';
}
const GRADE_LABELS = {
  g3: '3級', pre2: '準2級', pre2plus: '準2級プラス', g2: '2級',
  pre1: '準1級', g1: '1級', unknown: '級未確認',
};

/* ---------- ホームの検索・絞り込み（v1.12.0） ----------
 * 状態はモジュール変数に持つ（画面を離れて戻っても絞り込みが残る）。
 * CEFRタブ・英検タブ・検索語は AND 条件で絞り込む。
 * 検索語：英単語は前方一致・部分一致（大文字小文字を区別しない）、
 * 日本語の意味は部分一致。 */
const CEFR_TABS = ['all', 'A1', 'A2', 'B1', 'B2', 'C1', 'C2', 'none'];
const CEFR_TAB_LABELS = { all: 'すべて', A1: 'A1', A2: 'A2', B1: 'B1', B2: 'B2', C1: 'C1', C2: 'C2', none: 'レベルなし' };
const EIKEN_TABS = ['all', 'g3', 'pre2', 'pre2plus', 'g2', 'pre1', 'g1', 'unknown'];
const EIKEN_TAB_LABELS = { all: 'すべて', g3: '3級', pre2: '準2級', pre2plus: '準2級プラス', g2: '2級', pre1: '準1級', g1: '1級', unknown: '級未確認' };
const SEARCH_RESULT_LIMIT = 100;
let homeFilter = { q: '', cefr: 'all', eiken: 'all' };
function homeFilterActive() {
  return homeRootFilter !== null || homeFilter.q.trim() !== '' || homeFilter.cefr !== 'all' || homeFilter.eiken !== 'all';
}
function wordMatchesQuery(w, q) {
  if (!q) return true;
  const ql = q.toLowerCase().replace(/^-+|-+$/g, '');
  if (!ql) return true;
  if (w.word.toLowerCase().includes(ql) || String(w.meaning).includes(q)) return true;
  // パーツのテキストは完全一致で探す（タグ検索）。
  // 従来は部分一致（t.includes(ql) || ql.includes(t)）だったが、
  // 「net」で「unit」（パーツ "t"）や「neon」（パーツ "ne-"）まで
  // 拾ってしまい、uni- パックのタグが出てしまった（2026-12-25 ユーザー報告）。
  // タグは完全一致にする（ユーザー指示 2026-12-25）。
  return (w.parts || []).some(pt => {
    const t = String(pt.t || '').toLowerCase().replace(/^-+|-+$/g, '');
    return t !== '' && t === ql;
  });
}
/* パーツのテキストを含む単語を全パックから探す（語根タグの表示判定用）。
 * パーツが空・記号だけなら [] を返す（リンクにしない）。 */
function wordsContainingPart(partText) {
  const q = String(partText || '').toLowerCase().replace(/^-+|-+$/g, '');
  if (!q || !/[a-z]/.test(q)) return [];
  const out = [];
  for (const p of allPacks()) {
    for (const w of p.words) {
      if (wordMatchesQuery(w, q)) out.push({ w, p });
    }
  }
  return out;
}
function filteredWords() {
  const q = homeFilter.q.trim();
  const out = [];
  for (const p of allPacks()) {
    for (const w of p.words) {
      // 英検タブは単語レベルのタグで絞り込む（v1.16.0）。
      // パック単位では絞らない：総合パックは複数学年にまたがるため。
      // タグを持たない単語は 'unknown'（級未確認）として扱い、
      // 「すべて」と「級未確認」のタブで表示する。
      if (homeFilter.eiken !== 'all' && !wordGrades(w).includes(homeFilter.eiken)) continue;
      if (homeFilter.cefr !== 'all') {
        if (homeFilter.cefr === 'none' ? w.level != null : w.level !== homeFilter.cefr) continue;
      }
      if (homeRootFilter && !wordHasRoot(w, homeRootFilter.key)) continue;
      if (!wordMatchesQuery(w, q)) continue;
      out.push({ w, p });
    }
  }
  return out;
}
/* ---------- 語根リスト（v1.14.0） ----------
 * パックに一致しない分解パーツ（＝語根）を集計する。
 * キーは正規化したパーツ（前後の "-" を除去・小文字化）。
 * 表示テキストは最も多い元の表記、意味は最も多い gloss、
 * 単語数はその語根を含む単語の数。代表イラストは最初の単語の picto。
 * 2語以上の語根だけを一覧に載せる（1語だけの語根は、飛んでも
 * その1語しか出ないので一覧として意味がない）。
 * 並び順は単語数の多い順、同じ数ならキーのアルファベット順。 */
let rootIndexCache = null;
function buildRootIndex() {
  if (rootIndexCache) return rootIndexCache;
  const map = new Map();
  for (const p of allPacks()) {
    for (const w of p.words) {
      const seen = new Set();
      for (const pt of (w.parts || [])) {
        if (packForPart(pt.t, p.id)) continue;
        const key = normAffix(pt.t);
        if (!key || !/[a-z]/.test(key)) continue;
        if (seen.has(key)) continue;
        seen.add(key);
        if (!map.has(key)) map.set(key, { key, raws: new Map(), glosses: new Map(), words: [] });
        const e = map.get(key);
        e.raws.set(pt.t, (e.raws.get(pt.t) || 0) + 1);
        e.glosses.set(pt.g, (e.glosses.get(pt.g) || 0) + 1);
        e.words.push(w);
      }
    }
  }
  // 最も多いもの。同数なら先に現れたもの（データ順）。
  const top = (m) => [...m.entries()].reduce((a, b) => (b[1] > a[1] ? b : a))[0];
  const list = [...map.values()]
    .filter(e => e.words.length >= 2)
    .map(e => ({
      key: e.key,
      text: top(e.raws),
      gloss: top(e.glosses),
      count: e.words.length,
      picto: e.words[0].picto,
      // 語根の専用ページ（v1.15.0）で単語一覧を出すために単語も持つ。
      words: e.words,
    }))
    .sort((a, b) => b.count - a.count || (a.key < b.key ? -1 : a.key > b.key ? 1 : 0));
  rootIndexCache = list;
  return list;
}
/* 語根の絞り込み（v1.14.0）：ホームの検索とは別に、語根（正規化した
 * パーツ）に完全一致する単語だけを出す。検索語（q）・CEFR・英検とは
 * AND 条件。検索語の部分一致では「ent」のような短い語根が無関係な
 * 単語まで拾ってしまうため、語根の絞り込みはパーツの完全一致で行う。 */
let homeRootFilter = null; // { key, text } or null
function wordHasRoot(w, key) {
  return (w.parts || []).some(pt => normAffix(pt.t) === key);
}
/* 検索結果・絞り込み結果の表示だけを更新する。
 * 検索ボックスの入力中はここだけ呼ぶ（画面全体を描き直すと
 * 入力欄のフォーカスが失われるため）。 */
function applyHomeFilter() {
  const resultsEl = document.getElementById('home-results');
  const packListEl = document.getElementById('pack-list');
  if (!resultsEl || !packListEl) return;
  if (!homeFilterActive()) {
    resultsEl.innerHTML = '';
    packListEl.style.display = '';
    return;
  }
  packListEl.style.display = 'none';
  const matches = filteredWords();
  const shown = matches.slice(0, SEARCH_RESULT_LIMIT);
  const rows = shown.map(({ w, p }) => `
    <div class="search-row">
      <button type="button" class="word-row search-row-main" data-act="word" data-arg="${p.id}:${esc(w.word)}">
        ${pictoImg(w)}
        <span><span class="w-en" lang="en">${esc(w.word)}</span><br><span class="w-ja">${esc(w.meaning)}</span></span>
        ${learned[w.word] ? '<span class="w-learned">覚えた ✓</span>' : ''}
      </button>
      <button type="button" class="part-tag" data-act="prefix" data-arg="${p.id}" title="${esc(p.label)}の単語一覧を見る">${esc(p.label)}</button>
    </div>`).join('');
  let head;
  if (matches.length === 0) {
    head = homeFilter.eiken === 'g1'
      ? '<p>1級のパックはまだありません。</p>'
      : '<p>条件に合う単語が見つかりませんでした。</p>';
  } else if (homeRootFilter) {
    head = `<p class="progress-line">語根「${esc(homeRootFilter.text)}」を含む単語 ${matches.length}語${matches.length > SEARCH_RESULT_LIMIT ? `（最初の${SEARCH_RESULT_LIMIT}語まで表示）` : ''}</p>`;
  } else {
    head = `<p class="progress-line">${matches.length}語見つかりました${matches.length > SEARCH_RESULT_LIMIT ? `（最初の${SEARCH_RESULT_LIMIT}語まで表示）` : ''}</p>`;
  }
  resultsEl.innerHTML = head + rows;
}
function speak(text) {
  if (!HAS_SPEECH) return;
  speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(text);
  u.lang = 'en-US';
  u.rate = 0.9;
  speechSynthesis.speak(u);
}
function pictoImg(word, cls, alt) {
  // クイズでは alt に答えの単語を入れない（スクリーンリーダーに答えが漏れるため）。
  const altText = alt !== undefined ? alt : `${word.word}のピクトグラム`;
  return `<img src="assets/pictos/${esc(word.picto)}.png" alt="${esc(altText)}"${cls ? ` class="${cls}"` : ''}>`;
}

/* 単語の YouTube 動画（word-videos.json）。対応表にない単語は []。
 * videoId は YouTube の 11文字 ID のみ受け付ける（不正な値は埋め込まない）。
 * type は 'short'（縦動画 9:16）か 'long'（横長 16:9）。
 * まとめ長編 4本は長尺だが縦 1080×1920 のため vertical:true を持ち、
 * Shorts と同じ 9:16 の枠で表示する。 */
function wordVideos(word) {
  const list = (WORD_VIDEOS && WORD_VIDEOS[word]) || [];
  if (!Array.isArray(list)) return [];
  return list.filter(v => v && /^[A-Za-z0-9_-]{11}$/.test(v.id || ''));
}

/* ---------- routing ---------- */
/* 戻ったときに元の位置を復元するためのスクロール記憶。
 * キーは画面ごと（ホーム／接頭辞ID／単語／クイズ／設定）。
 * 87パックあるホームで、戻るたびに一番上へ飛ぶと居場所が分からなくなるため、
 * 離れる前のスクロール位置を画面ごとに覚えて、戻ったときに復元する。
 * ブラウザの「戻る」（iPhoneのスワイプも）でアプリ内を戻れるよう、
 * History API にも画面を積む。 */
const scrollMemory = {};
function routeKey(r) {
  if (r.name === 'prefix') return 'prefix:' + r.prefixId;
  if (r.name === 'word') return 'word:' + r.prefixId + ':' + r.word;
  if (r.name === 'root') return 'root:' + r.rootKey;
  return r.name;
}
function go(next, opts) {
  scrollMemory[routeKey(route)] = window.scrollY;
  route = next;
  render();
  const saved = scrollMemory[routeKey(route)];
  window.scrollTo(0, saved !== undefined ? saved : 0);
  if (!opts || !opts.fromPopState) history.pushState(route, '');
}
window.addEventListener('popstate', (ev) => {
  go(ev.state || { name: 'home' }, { fromPopState: true });
});
/* 初期状態を履歴に記録（ブラウザの「戻る」でホームに戻れるように）。 */
history.replaceState({ name: 'home' }, '');
function backBtn(label, act, arg) {
  return `<p><button type="button" class="link-btn" data-act="${act}"${arg ? ` data-arg="${esc(arg)}"` : ''}>← ${esc(label)}</button></p>`;
}

/* ---------- home ---------- */
/* 語根カード（v1.15.0）：接頭辞・接尾辞のパックカードと同じ形。
 * ホームの語根セクションと語根一覧で共用する。 */
const HOME_ROOT_CARDS = 12; // ホームに並べる語根の数（上位12語根）
function rootCard(r) {
  return `<button type="button" class="prefix-card" data-act="root" data-arg="${esc(r.key)}">
      <img class="p-thumb" src="assets/pictos/${esc(r.picto)}.png" alt="">
      <span class="p-text">
        <span class="p-label" lang="en">${esc(r.text)}</span>
        <span class="p-meaning">${esc(r.gloss)}</span>
        <span class="p-progress">${r.count}語</span>
      </span>
    </button>`;
}
function renderHome() {
  const total = totalLearned();
  // 今日の3分：覚えた数が一番少ないパック（同数ならチェーン順で先）。
  // 全部覚えたらクイズ最高点が一番低いパック。
  const packs = allPacks();
  let rec = packs[0];
  let recKey = [learnedCount(rec), quizBest[rec.id] ?? 0];
  for (const p of packs) {
    const key = [learnedCount(p), quizBest[p.id] ?? 0];
    if (key[0] < recKey[0] || (key[0] === recKey[0] && key[1] < recKey[1])) {
      rec = p; recKey = key;
    }
  }
  // ホームのカードは種別（接頭辞／接尾辞）で分けるだけ。
  // 難易度の表示はなし（ユーザー決定 2026-12-23：星をなくす）。
  // カードの並びはデータ順＝つぎへのチェーン順（学習の順番）。
  const cardFor = (p) => {
    const n = learnedCount(p);
    const best = quizBest[p.id];
    // サムネイルは装飾（alt=""）。画像がない場合はテキストのみの表示。
    const thumb = p.picto
      ? `<img class="p-thumb" src="assets/pictos/${esc(p.picto)}.png" alt="">` : '';
    return `<button type="button" class="prefix-card" data-act="prefix" data-arg="${p.id}">
      ${thumb}
      <span class="p-text">
        <span class="p-label" lang="en">${esc(p.label)}</span>
        <span class="p-meaning">${esc(p.meaning)}</span>
        <span class="p-progress">覚えた ${n}/${p.words.length}${best !== undefined ? `<br>クイズ最高 ${best}/6` : ''}</span>
      </span>
    </button>`;
  };
  const prefixSection = DATA.prefixes.length > 0
    ? `<h2>接頭辞</h2>${DATA.prefixes.map(cardFor).join('')}` : '';
  const suffixSection = (DATA.suffixes || []).length > 0
    ? `<h2>接尾辞</h2>${DATA.suffixes.map(cardFor).join('')}` : '';
  // 語根セクション（v1.15.0）：接頭辞・接尾辞と同格の並び。
  // 順番は単語の並びと同じく接頭辞→語根→接尾辞。
  // 396語根すべてを並べると長すぎるため、ホームには上位12語根のカードを
  // 並べ、残りは一覧への入口ボタンから見る形にする。
  const roots = buildRootIndex();
  const rootSection = roots.length > 0
    ? `<h2>語根</h2>${roots.slice(0, HOME_ROOT_CARDS).map(rootCard).join('')}
      <button type="button" class="link-btn" data-act="roots">語根一覧を見る（${roots.length}の語根）</button>` : '';
  const tabRow = (group, tabs, labels, current) => tabs.map(v =>
    `<button type="button" class="tab${v === current ? ' active' : ''}" data-act="filter-${group}" data-arg="${v}">${esc(labels[v])}</button>`).join('');
  screen.innerHTML = `
    <div class="card">
      <p class="progress-line">覚えた単語 ${total}/${totalWords()}</p>
      <p>絵を見れば意味が分かり、接頭辞・語根・接尾辞の意味が分かればまとめて覚えられます。</p>
      <button type="button" class="btn btn-blue" data-act="quiz" data-arg="${rec.id}">今日の3分をはじめる：${esc(rec.label)}</button>
      <button type="button" class="btn" data-act="flash-home" style="margin-top:10px">フラッシュカード：まだの単語から30語</button>
    </div>
    <div class="card search-card">
      <label for="home-search">単語を調べる</label>
      <input type="search" id="home-search" placeholder="英単語・日本語の意味で検索" value="${esc(homeFilter.q)}" autocomplete="off">
      <p class="filter-label">CEFRレベル</p>
      <div class="tab-row" role="group" aria-label="CEFRレベルで絞り込む">${tabRow('cefr', CEFR_TABS, CEFR_TAB_LABELS, homeFilter.cefr)}</div>
      <p class="filter-label">英検の級</p>
      <div class="tab-row" role="group" aria-label="英検の級で絞り込む">${tabRow('eiken', EIKEN_TABS, EIKEN_TAB_LABELS, homeFilter.eiken)}</div>
      ${homeFilterActive() ? '<button type="button" class="link-btn" data-act="filter-reset">絞り込みをリセットしてパック一覧に戻る</button>' : ''}
    </div>
    <div id="home-results"></div>
    <div id="pack-list">
      ${prefixSection}
      ${rootSection}
      ${suffixSection}
    </div>
    <p class="muted">出典：公開ソースで検証済み。新しい単語・意味は作っていません。</p>`;
  applyHomeFilter();
}

/* ---------- roots page（語根一覧、v1.14.0） ---------- */
/* 語根一覧の検索語。画面を離れて戻っても残る（ホームの絞り込みと同じ流儀）。 */
let rootsFilter = { q: '' };
function renderRoots() {
  screen.innerHTML = `
    ${backBtn('ホームへ戻る', 'home')}
    <div class="card search-card">
      <h2>語根</h2>
      <p>2語以上の単語に使われている語根です。タップすると、その語根を含む単語の一覧が出ます。</p>
      <label for="roots-search">語根を調べる</label>
      <input type="search" id="roots-search" placeholder="語根・意味で検索" value="${esc(rootsFilter.q)}" autocomplete="off">
    </div>
    <div id="roots-results"></div>
    <p class="muted">語根は、単語の分解パーツのうち接頭辞・接尾辞のパックに当てはまらないものです。</p>`;
  applyRootsFilter();
}
/* 語根一覧の表示だけを更新する。検索ボックスの入力中はここだけ呼ぶ
 * （画面全体を描き直すと入力欄のフォーカスが失われるため）。
 * ホームの applyHomeFilter() と同じ流儀。 */
function applyRootsFilter() {
  const el = document.getElementById('roots-results');
  if (!el) return;
  const q = rootsFilter.q.trim().toLowerCase();
  const roots = buildRootIndex().filter(r => {
    if (!q) return true;
    // 語根キーは完全一致で探す（タグ検索）。部分一致だと「loud」で
    // 「cloud」まで拾ってしまうため（2026-12-25 ユーザー報告）。
    // 前方一致もやめ、タグは完全一致にする（ユーザー指示 2026-12-25）。
    // 意味（gloss）は日本語なので部分一致のまま。
    return r.key === q || String(r.gloss).includes(rootsFilter.q.trim());
  });
  el.innerHTML = `<p class="progress-line">${roots.length}の語根</p>` + roots.map(rootCard).join('');
}

/* ---------- root page（語根の専用ページ、v1.15.0） ---------- */
/* 接頭辞パックのページと同じ形：語根の見出し、意味、単語一覧とピクトグラム。
 * 語根一覧・ホームの語根カード・単語ページの語根タグのタップはすべて
 * このページへ。戻るボタンは履歴を1つ戻る（どこから来ても正しく戻れる）。
 * 語根一覧には載らない1語だけの語根でも開ける（その場で単語を集める）。 */
function renderRoot() {
  const key = route.rootKey;
  let r = buildRootIndex().find(x => x.key === key);
  let words;
  if (r) {
    words = r.words;
  } else {
    // 1語だけの語根：語根一覧にはないが、単語ページのタグからは飛べる。
    words = [];
    for (const p of allPacks()) {
      for (const w of p.words) {
        if (wordHasRoot(w, key) && !words.includes(w)) words.push(w);
      }
    }
    if (words.length === 0) { go({ name: 'home' }); return; }
    const pt = (words[0].parts || []).find(x => normAffix(x.t) === key);
    r = { key, text: pt ? pt.t : key, gloss: pt ? pt.g : '', count: words.length, picto: words[0].picto };
  }
  // 単語ごとの所属パック（単語ページへのリンク用）。同一単語が複数パックに
  // ある場合はデータ順で先のパックを使う。
  const packOf = (w) => {
    const p = allPacks().find(x => x.words.includes(w));
    return p ? p.id : '';
  };
  const rows = words.map(w => `
    <button type="button" class="word-row" data-act="word" data-arg="${packOf(w)}:${w.word}">
      ${pictoImg(w)}
      <span><span class="w-en" lang="en">${esc(w.word)}</span><br><span class="w-ja">${esc(w.meaning)}</span></span>
      ${learned[w.word] ? '<span class="w-learned">覚えた ✓</span>' : ''}
    </button>`).join('');
  screen.innerHTML = `
    ${backBtn('戻る', 'back')}
    <div class="card">
      <span class="tree-chip" lang="en">${esc(r.text)}</span> <span style="font-size:20px;font-weight:700">＝ ${esc(r.gloss)}</span>
      <p>この語根を含む単語です。タップすると、その単語のページへ行きます。</p>
      ${rows}
      <p>1つの語根で、${r.count}つの単語が覚えられます。</p>
    </div>
    <p class="muted">語根は、単語の分解パーツのうち接頭辞・接尾辞のパックに当てはまらないものです。</p>`;
}

/* ---------- prefix page (tree card; NO prefix picto card) ---------- */
/* まとめ長編（3級コンピレーション）に含まれるパックの固定集合。
 * 3級の7接頭辞＋10接尾辞。3級は完成済みで増えない。 */
const GRADE3_COMPILATION = new Set([
  'inter', 'down', 'a', 'under', 'pro', 'cent', 'up',
  'suf-ful', 'suf-less', 'suf-er-or', 'suf-ly', 'suf-y',
  'suf-ish', 'suf-en', 'suf-ness', 'suf-ment', 'suf-ous',
]);
function renderPrefix() {
  const p = packById(route.prefixId);
  if (!p) { go({ name: 'home' }); return; }
  const rows = p.words.map(w => `
    <button type="button" class="word-row" data-act="word" data-arg="${p.id}:${w.word}">
      ${pictoImg(w)}
      <span><span class="w-en" lang="en">${esc(w.word)}</span>${w.video ? ' <span class="video-badge">動画で紹介</span>' : ''}<br><span class="w-ja">${esc(w.meaning)}</span></span>
      ${learned[w.word] ? '<span class="w-learned">覚えた ✓</span>' : ''}
    </button>`).join('');
  const next = p.next ? packById(p.next) : null;
  screen.innerHTML = `
    ${backBtn('ホームへ戻る', 'home')}
    <div class="card">
      <span class="tree-chip" lang="en">${esc(p.label)}</span> <span style="font-size:20px;font-weight:700">＝ ${esc(p.meaning)}</span>
      <p>${esc(p.statement)}</p>
      ${rows}
      <p>1つの語源で、${p.words.length}つの単語が覚えられます。</p>
    </div>
    <div class="btn-row">
      <button type="button" class="btn" data-act="quiz" data-arg="${p.id}">クイズに挑戦</button>
      ${next ? `<button type="button" class="btn btn-secondary" data-act="prefix" data-arg="${next.id}">つぎ：${esc(next.label)}</button>` : ''}
    </div>
    <div class="btn-row">
      <button type="button" class="btn" data-act="flash-pack" data-arg="${p.id}">フラッシュカード</button>
      <button type="button" class="btn btn-secondary" data-act="flash-pack-unlearned" data-arg="${p.id}">まだの単語だけ</button>
    </div>
    <div class="card">
      <h3>動画で見る</h3>
      ${/* まとめ長編リンクは 3級コンピレーションのプレイリスト
         * （DATA.playlists.grade3）。対象は 3級の7接頭辞＋10接尾辞の
         * 固定集合で判定する。星・級の表示をなくしたため（ユーザー決定
         * 2026-12-23）、級ではなくパック id で判定している。3級は
         * 完成済みで増えないため、新しいパックはすべて語源リストのみ
         * （まとめ長編リンクなし）になる。 */
        GRADE3_COMPILATION.has(p.id) ? `
      <p><a href="${esc(DATA.playlists.grade3)}" target="_blank" rel="noopener">まとめ長編プレイリスト</a></p>
      <p><a href="${esc(DATA.playlists.vocab)}" target="_blank" rel="noopener">英単語リスト（語源と接頭辞で覚える）</a></p>
      <p class="muted">各ショートの公開後に、ここから直接その動画へ行けるようにします。</p>` : `
      <p><a href="${esc(DATA.playlists.vocab)}" target="_blank" rel="noopener">英単語リスト（語源と接頭辞で覚える）</a></p>
      <p class="muted">ショート動画はこちらのリストにまとめています。</p>`}
    </div>`;
}

/* ---------- word page ---------- */
function renderWord() {
  const p = packById(route.prefixId);
  const w = p && p.words.find(x => x.word === route.word);
  if (!w) { go({ name: 'home' }); return; }
  // 分解パーツのうち、アプリ内のパックに一致するものはタグ化する。
  // タップでそのパックの単語一覧へ（既存の data-act="prefix" 経由）。
  // パックに一致しないパーツ（語根など）も、そのパーツを含む単語があれば
  // 検索タグにする（タップでそのパーツを含む単語の一覧へ。data-act="search-part"）。
  // 0件・空・記号だけなら plain text のまま。
  const decompParts = w.parts.map(pt => {
    const target = packForPart(pt.t, p.id);
    const inner = `<b lang="en">${esc(pt.t)}</b> ${esc(pt.g)}`;
    if (target) {
      return `<button type="button" class="part part-tag" data-act="prefix" data-arg="${target.id}" title="${esc(target.label)}の単語一覧を見る">${inner}</button>`;
    }
    if (wordsContainingPart(pt.t).length > 0) {
      return `<button type="button" class="part part-tag part-tag-root" data-act="search-part" data-arg="${esc(pt.t)}" title="「${esc(pt.t)}」を含む単語をさがす">${inner}</button>`;
    }
    return `<span class="part">${inner}</span>`;
  }).join(' ＋ ');
  const decomp = w.how
    ? `${decompParts}<span class="how">${esc(w.how)}</span>`
    : `${decompParts}<span class="how">分解と意味を並べています。橋渡しの文言はありません。</span>`;
  // 例文は単語ごと（word.examples）。表示する例文はすべてこの単語のもの。
  // 新しい例文は作らない。
  const exHtml = w.examples.map(e => `
    <div class="example">
      <p class="ex-en" lang="en">${esc(e.en)}</p>
      <p class="ex-ja">${esc(e.ja)}</p>
      ${HAS_SPEECH ? `<button type="button" class="speak-btn" data-act="speak" data-arg="${esc(e.en)}">🔊 例文を聞く</button>` : ''}
    </div>`).join('');
  const isLearned = !!learned[w.word];
  const mark = corpusMark(w);
  // この単語が出てくる公開済み YouTube 動画（word-videos.json）。
  // 対応表にない単語はこのカード自体を出さない（空の枠を出さない）。
  // 動画タイトルは表示しない：タイトルには「英検3級」などの級表示が
  // 入っており、アプリの UI に級表示を出さない決まり（2026-12-23）に
  // 反するため。タイトルは YouTube のプレイヤー側で見える。
  // 埋め込みは youtube-nocookie.com（再生前のトラッキング Cookie を出さない）。
  const vids = wordVideos(w.word);
  const videoHtml = vids.length ? `
    <div class="card">
      <h3>動画で見る</h3>
      ${vids.map(v => `
      <div class="video-embed${(v.type === 'short' || v.vertical) ? ' video-embed-short' : ''}">
        <iframe src="https://www.youtube-nocookie.com/embed/${esc(v.id)}" title="${esc(w.word)}の動画" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
      </div>
      <p class="muted"><a href="https://www.youtube.com/watch?v=${esc(v.id)}" target="_blank" rel="noopener">YouTubeで開く</a></p>`).join('')}
    </div>` : '';
  screen.innerHTML = `
    ${backBtn(`${p.label}へ戻る`, 'prefix', p.id)}
    <div class="card word-hero">
      ${pictoImg(w)}
      <p class="w-en" lang="en">${esc(w.word)}</p>
      <p class="w-ja">${esc(w.meaning)}</p>
      ${mark ? `<p class="corpus-mark">${esc(mark)}</p>` : ''}
      ${w.video ? '<p><span class="video-badge">動画で紹介</span></p>' : ''}
      ${HAS_SPEECH ? `<button type="button" class="speak-btn" data-act="speak" data-arg="${esc(w.word)}">🔊 単語を聞く</button>` : ''}
    </div>
    <div class="card">
      <h3>分解</h3>
      <p class="decomp">${decomp}</p>
    </div>
    <div class="card">
      <h3>例文</h3>
      ${exHtml}
      <p class="muted">音声はブラウザの読み上げです（任意機能）。</p>
    </div>
    ${videoHtml}
    <button type="button" class="btn ${isLearned ? 'btn-secondary' : ''}" data-act="toggle-learned" data-arg="${p.id}:${w.word}">${isLearned ? '覚えた ✓（タップで取り消し）' : '覚えたにする'}</button>
    <p class="muted">クイズで正解した単語も、自動で「覚えた」になります。</p>`;
}

/* ---------- quiz ---------- */
function startQuiz(prefixId) {
  const p = packById(prefixId);
  if (!p) return;
  // 6問を全単語からサンプリング（絵→単語 3問＋単語→意味 3問、1語につき最大1問）。
  // 各問は4択（正解＋同じ接頭辞の他の単語からランダムに3つ）。
  const sampled = shuffle(p.words).slice(0, 6);
  const others = (word) => shuffle(p.words.filter(x => x.word !== word.word));
  const qs = [];
  sampled.slice(0, 3).forEach(w => {
    const ch = others(w).slice(0, 3).map(x => x.word);
    qs.push({ type: 'picto', word: w, choices: shuffle([w.word, ...ch]), answer: w.word });
  });
  sampled.slice(3).forEach(w => {
    const ch = others(w).slice(0, 3).map(x => x.meaning);
    qs.push({ type: 'meaning', word: w, choices: shuffle([w.meaning, ...ch]), answer: w.meaning });
  });
  quiz = { prefixId, questions: shuffle(qs), index: 0, score: 0, answered: null, newlyLearned: [] };
  go({ name: 'quiz' });
}
function renderQuiz() {
  const p = packById(quiz.prefixId);
  if (!quiz || !p) { go({ name: 'home' }); return; }
  if (quiz.index >= quiz.questions.length) { renderQuizResult(p); return; }
  const q = quiz.questions[quiz.index];
  const n = quiz.index + 1;
  let prompt;
  if (q.type === 'picto') {
    prompt = `<div class="quiz-picto">${pictoImg(q.word, null, '問題の絵')}</div>
      <p class="quiz-q">この絵の単語はどれ？</p>`;
  } else {
    prompt = `<p class="quiz-q"><span lang="en">${esc(q.word.word)}</span> の意味はどれ？</p>`;
  }
  const choices = q.choices.map(c => {
    let cls = 'choice';
    if (quiz.answered !== null) {
      if (c === q.answer) cls += ' correct';
      else if (c === quiz.answered) cls += ' wrong';
    }
    const disabled = quiz.answered !== null ? ' disabled' : '';
    return `<button type="button" class="${cls}" data-act="answer" data-arg="${esc(c)}"${disabled}>${esc(c)}</button>`;
  }).join('');
  const feedback = quiz.answered === null ? '' :
    (quiz.answered === q.answer
      ? `<p class="feedback ok">○ 正解！</p>`
      : `<p class="feedback ng">× 正解は「${esc(q.answer)}」です。</p>`);
  const nextBtn = quiz.answered !== null
    ? `<button type="button" class="btn" data-act="quiz-next">${quiz.index + 1 >= quiz.questions.length ? '結果を見る' : 'つぎへ'}</button>` : '';
  screen.innerHTML = `
    ${backBtn(`${p.label}へ戻る`, 'prefix', p.id)}
    <div class="card">
      <p class="progress-line">${esc(p.label)}のクイズ ${n}/6・正解 ${quiz.score}問</p>
      ${prompt}
      ${choices}
      ${feedback}
      ${nextBtn}
    </div>
    <p class="muted">クイズは学習とは別のモードです。絵と意味を先に学んでから挑戦しましょう。</p>`;
}
function renderQuizResult(p) {
  const best = quizBest[p.id] ?? 0;
  const isNewBest = quiz.score > best;
  if (isNewBest) { quizBest[p.id] = quiz.score; saveJSON(LS_QUIZ, quizBest); }
  const newly = quiz.newlyLearned.length
    ? `<p>新しく「覚えた」になった単語：${quiz.newlyLearned.map(esc).join('、')}</p>` : '';
  screen.innerHTML = `
    <div class="card">
      <h2>${esc(p.label)}のクイズ結果</h2>
      <p class="score-big">${quiz.score} / 6</p>
      <p>${isNewBest ? '最高記録を更新しました！' : `最高記録：${Math.max(best, quiz.score)} / 6`}</p>
      ${newly}
    </div>
    <div class="btn-row">
      <button type="button" class="btn" data-act="quiz" data-arg="${p.id}">もう一度</button>
      <button type="button" class="btn btn-secondary" data-act="prefix" data-arg="${p.id}">接頭辞ページへ</button>
    </div>
    <button type="button" class="btn btn-secondary" data-act="home">ホームへ戻る</button>`;
}

/* ---------- flashcard (v1.22.0) ----------
 * めくる式の単語カード。入口は2か所：ホーム（まだの単語から30語）と
 * パックページ（そのパックの全単語／まだの単語だけ）。
 * 表面はピクトグラム＋英単語、裏面は意味＋分解＋例文1つ（教材データに
 * あるものだけ。新しい単語・意味・例文は作らない。動画タイトルは出さない）。
 * 裏面を見たあとだけ「覚えた」「まだ」が出る。「覚えた」は既存の
 * learned 記録（localStorage 'pictorary.learned.v1'）をそのまま使い、
 * 「まだ」は記録から外して「もう一度」の山に入れる。星なし。
 * めくりは穏やかな反転（CSS の rotateY 0.35s）のみ。派手な演出なし。
 * 表裏のメイン文字（英単語／日本語の意味）は同じ大きさにする。 */
const FLASH_HOME_LIMIT = 30; // ホーム入口で出す「まだの単語」の数（設計書どおり30）
function unlearnedWords() {
  // 全パックの「まだ覚えていない」単語。同一単語が複数パックにある
  // 場合は1回だけ出す（learned は単語文字列がキー）。
  const seen = new Set();
  const out = [];
  for (const p of allPacks()) {
    for (const w of p.words) {
      if (!learned[w.word] && !seen.has(w.word)) { seen.add(w.word); out.push({ w, p }); }
    }
  }
  return out;
}
function startFlash(words, origin) {
  flash = { deck: shuffle(words), index: 0, flipped: false, learned: 0, again: [], origin, round: 1 };
  go({ name: 'flash' });
}
function flashBackBtn() {
  if (!flash) return backBtn('ホームへ戻る', 'home');
  return flash.origin.type === 'pack'
    ? backBtn('パックへ戻る', 'flash-exit')
    : backBtn('ホームへ戻る', 'flash-exit');
}
function renderFlash() {
  if (!flash) { go({ name: 'home' }); return; }
  if (flash.deck.length === 0) {
    // 「まだの単語だけ」で未習得語が0件、など。空の山では始められない。
    screen.innerHTML = `
    ${flashBackBtn()}
    <div class="card">
      <h2>フラッシュカード</h2>
      <p>まだの単語はありません。全部「覚えた」になっています。</p>
    </div>`;
    return;
  }
  if (flash.index >= flash.deck.length) { renderFlashResult(); return; }
  const entry = flash.deck[flash.index];
  const w = entry.w;
  const n = flash.index + 1;
  // 裏面の分解：パーツのテキスト＋意味の並び（plain text。タグ化しない）。
  // parts が空の単語（分解不能）は分解の行自体を出さない。
  const parts = (w.parts || []).map(pt => `<b lang="en">${esc(pt.t)}</b> ${esc(pt.g)}`).join(' ＋ ');
  // 例文はこの単語のものだけ、1つだけ（word.examples の先頭）。
  const ex = (w.examples || [])[0];
  screen.innerHTML = `
    ${flashBackBtn()}
    <div class="card">
      <p class="progress-line">${flash.round > 1 ? `${flash.round}周目・` : ''}${n}枚目／${flash.deck.length}枚・覚えた ${flash.learned}</p>
      <button type="button" class="flash-flip${flash.flipped ? ' is-flipped' : ''}" data-act="flash-flip" aria-label="カードをめくる">
        <span class="flash-face flash-front">
          ${pictoImg(w)}
          <span class="flash-word" lang="en">${esc(w.word)}</span>
        </span>
        <span class="flash-face flash-back">
          <span class="flash-meaning">${esc(w.meaning)}</span>
          ${parts ? `<span class="flash-parts">${parts}</span>` : ''}
          ${ex ? `<span class="flash-example"><span lang="en">${esc(ex.en)}</span><br><span class="flash-ex-ja">${esc(ex.ja)}</span></span>` : ''}
        </span>
      </button>
      <p class="muted flash-hint">タップでめくる</p>
      <div class="btn-row flash-actions${flash.flipped ? '' : ' flash-hidden'}">
        <button type="button" class="btn" data-act="flash-learned">覚えた</button>
        <button type="button" class="btn btn-secondary" data-act="flash-again">まだ</button>
      </div>
    </div>
    <p class="muted">裏面を見てから「覚えた」「まだ」を選んでください。「まだ」の単語は、終わったあとにもう一度出てきます。</p>`;
}
function renderFlashResult() {
  const learnedN = flash.learned;
  const againN = flash.again.length;
  const allLearned = againN === 0;
  const originBtns = flash.origin.type === 'pack'
    ? `<button type="button" class="btn btn-secondary" data-act="flash-exit">パックへ戻る</button>
       <button type="button" class="btn btn-secondary" data-act="home">ホームへ戻る</button>`
    : `<button type="button" class="btn btn-secondary" data-act="home">ホームへ戻る</button>`;
  screen.innerHTML = `
    <div class="card">
      <h2>フラッシュカードの結果</h2>
      <p class="score-big">覚えた ${learnedN} / まだ ${againN}</p>
      <p>${allLearned ? '全部「覚えた」になりました！' : '「まだ」の単語をもう一度やってみましょう。'}</p>
    </div>
    ${againN > 0 ? `<button type="button" class="btn" data-act="flash-retry">「まだ」の単語だけもう一度</button>` : ''}
    <div class="btn-row">
      ${originBtns}
    </div>`;
}

/* ---------- settings: export / import ---------- */
function renderSettings() {
  screen.innerHTML = `
    ${backBtn('ホームへ戻る', 'home')}
    <div class="card">
      <h2>設定</h2>
      <h3>進捗のバックアップ</h3>
      <p>覚えた単語とクイズの最高記録を JSON ファイルで保存・復元できます。アカウントはありません。データはこの端末の中だけにあります。</p>
      <div class="btn-row">
        <button type="button" class="btn" data-act="export">エクスポート</button>
      </div>
      <label for="import-file">インポート（JSON ファイルを選択）</label>
      <input type="file" id="import-file" accept="application/json,.json">
      <p class="muted" id="import-msg"></p>
    </div>
    <div class="card">
      <h3>このアプリについて</h3>
      <p>Pictorary — ピクトグラムで覚える単語帳。接頭辞${DATA.prefixes.length}つ・語根${buildRootIndex().length}つ・接尾辞${(DATA.suffixes || []).length}つ／${totalWords()}語。バージョン v1.22.0。</p>
      <p class="muted">出典：公開ソースで検証済み。新しい単語・意味は作っていません。</p>
      <p class="muted">頻度・レベル：${esc(DATA.meta.corpusNote)}</p>
      <button type="button" class="btn btn-secondary" data-act="reset-progress">進捗をすべて消す</button>
    </div>`;
}
function exportProgress() {
  const blob = new Blob([JSON.stringify({ version: 1, learned, quizBest }, null, 2)],
    { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'pictorary-backup.json';
  a.click();
  URL.revokeObjectURL(a.href);
}
function importProgress(file) {
  const msg = document.getElementById('import-msg');
  const reader = new FileReader();
  reader.onload = () => {
    try {
      const data = JSON.parse(reader.result);
      if (!data || typeof data !== 'object') throw new Error('bad file');
      const knownWords = new Set(allPacks().flatMap(p => p.words.map(w => w.word)));
      const knownIds = new Set(allPacks().map(p => p.id));
      const newLearned = {};
      if (data.learned && typeof data.learned === 'object') {
        for (const [k, v] of Object.entries(data.learned)) {
          if (knownWords.has(k) && v === true) newLearned[k] = true;
        }
      }
      const newBest = {};
      if (data.quizBest && typeof data.quizBest === 'object') {
        for (const [k, v] of Object.entries(data.quizBest)) {
          if (knownIds.has(k) && Number.isInteger(v) && v >= 0 && v <= 6) newBest[k] = v;
        }
      }
      learned = newLearned; quizBest = newBest;
      saveJSON(LS_LEARNED, learned); saveJSON(LS_QUIZ, quizBest);
      msg.textContent = `読み込みました。覚えた単語 ${Object.keys(learned).length}語、クイズ記録 ${Object.keys(quizBest).length}件。`;
    } catch (e) {
      msg.textContent = '読み込めませんでした。Pictorary のエクスポートファイルを選んでください。';
    }
  };
  reader.readAsText(file);
}

/* ---------- render + events ---------- */
function render() {
  if (!DATA) return;
  if (route.name === 'home') renderHome();
  else if (route.name === 'roots') renderRoots();
  else if (route.name === 'root') renderRoot();
  else if (route.name === 'prefix') renderPrefix();
  else if (route.name === 'word') renderWord();
  else if (route.name === 'quiz') renderQuiz();
  else if (route.name === 'flash') renderFlash();
  else if (route.name === 'settings') renderSettings();
  else renderHome();
}

/* ヘッダーの設定ボタンは #screen の外にあるため、委譲は document で受ける */
document.addEventListener('click', (ev) => {
  const el = ev.target.closest('[data-act]');
  if (!el) return;
  const act = el.dataset.act;
  const arg = el.dataset.arg || '';
  if (act === 'home') { homeRootFilter = null; go({ name: 'home' }); }
  else if (act === 'back') { history.back(); }
  else if (act === 'settings') go({ name: 'settings' });
  else if (act === 'roots') { homeRootFilter = null; go({ name: 'roots' }); }
  else if (act === 'root') {
    // 語根のタップ（語根一覧・ホームの語根カード）：語根の専用ページへ（v1.15.0）。
    go({ name: 'root', rootKey: arg });
  }
  else if (act === 'filter-cefr') { homeFilter.cefr = arg; render(); }
  else if (act === 'filter-eiken') { homeFilter.eiken = arg; render(); }
  else if (act === 'filter-reset') { homeRootFilter = null; homeFilter = { q: '', cefr: 'all', eiken: 'all' }; render(); }
  else if (act === 'search-part') {
    // 語根タグ：その語根の専用ページへ（v1.15.0）。
    // タグは完全一致で絞り込む（ユーザー指示 2026-12-25）。
    go({ name: 'root', rootKey: normAffix(arg) });
  }
  else if (act === 'prefix') go({ name: 'prefix', prefixId: arg });
  else if (act === 'word') {
    const [pid, word] = arg.split(':');
    go({ name: 'word', prefixId: pid, word });
  } else if (act === 'quiz') startQuiz(arg);
  else if (act === 'flash-home') {
    // 全パックの「まだ覚えていない」単語からシャッフルで30語まで。
    startFlash(shuffle(unlearnedWords()).slice(0, FLASH_HOME_LIMIT), { type: 'home' });
  }
  else if (act === 'flash-pack') {
    const p = packById(arg);
    if (p) startFlash(p.words.map(w => ({ w, p })), { type: 'pack', packId: p.id });
  }
  else if (act === 'flash-pack-unlearned') {
    const p = packById(arg);
    if (p) startFlash(p.words.filter(w => !learned[w.word]).map(w => ({ w, p })), { type: 'pack', packId: p.id });
  }
  else if (act === 'flash-flip') {
    // めくりは画面全体を描き直さない（描き直すと反転のアニメーションが
    // 最初からになってしまう）。クラスとボタンの表示だけを切り替える。
    if (!flash) return;
    flash.flipped = !flash.flipped;
    el.classList.toggle('is-flipped', flash.flipped);
    const actions = document.querySelector('.flash-actions');
    if (actions) actions.classList.toggle('flash-hidden', !flash.flipped);
  }
  else if (act === 'flash-learned') {
    if (!flash) return;
    const entry = flash.deck[flash.index];
    if (entry && !learned[entry.w.word]) {
      learned[entry.w.word] = true;
      saveJSON(LS_LEARNED, learned);
    }
    flash.learned += 1;
    flash.index += 1; flash.flipped = false;
    render();
  }
  else if (act === 'flash-again') {
    if (!flash) return;
    const entry = flash.deck[flash.index];
    if (entry) {
      if (learned[entry.w.word]) { delete learned[entry.w.word]; saveJSON(LS_LEARNED, learned); }
      flash.again.push(entry);
    }
    flash.index += 1; flash.flipped = false;
    render();
  }
  else if (act === 'flash-retry') {
    // 「まだ」の山だけをシャッフルして2周目へ。覚えた数はその周のもの。
    if (!flash) return;
    flash.deck = shuffle(flash.again);
    flash.again = []; flash.index = 0; flash.flipped = false; flash.learned = 0; flash.round += 1;
    render();
  }
  else if (act === 'flash-exit') {
    if (!flash) { go({ name: 'home' }); return; }
    if (flash.origin.type === 'pack') go({ name: 'prefix', prefixId: flash.origin.packId });
    else go({ name: 'home' });
  }
  else if (act === 'speak') speak(arg);
  else if (act === 'toggle-learned') {
    const [pid, word] = arg.split(':');
    if (learned[word]) delete learned[word]; else learned[word] = true;
    saveJSON(LS_LEARNED, learned);
    render();
  } else if (act === 'answer') {
    if (quiz.answered !== null) return;
    const q = quiz.questions[quiz.index];
    quiz.answered = arg;
    if (arg === q.answer) {
      quiz.score += 1;
      if (!learned[q.word.word]) {
        learned[q.word.word] = true;
        quiz.newlyLearned.push(q.word.word);
        saveJSON(LS_LEARNED, learned);
      }
    }
    render();
  } else if (act === 'quiz-next') {
    quiz.index += 1; quiz.answered = null;
    render();
  } else if (act === 'export') exportProgress();
  else if (act === 'reset-progress') {
    if (window.confirm('覚えた単語とクイズの記録をすべて消します。よろしいですか？')) {
      learned = {}; quizBest = {};
      saveJSON(LS_LEARNED, learned); saveJSON(LS_QUIZ, quizBest);
      render();
    }
  }
});
screen.addEventListener('change', (ev) => {
  if (ev.target.id === 'import-file' && ev.target.files.length > 0) {
    importProgress(ev.target.files[0]);
  }
});
/* ホームの検索ボックス：入力のたびに結果だけを更新する。
 * 画面全体を描き直すと入力欄のフォーカスが失われるため、ここでは
 * applyHomeFilter() だけを呼ぶ。 */
screen.addEventListener('input', (ev) => {
  if (ev.target.id === 'home-search') {
    // 自由検索の入力が始まったら語根フィルターを外す。
    // タグをタップした後に検索ボックスへ入力すると、語根フィルターと
    // 自由検索の両方が掛かって 0件になりやすいため（2026-12-25）。
    homeRootFilter = null;
    homeFilter.q = ev.target.value;
    applyHomeFilter();
  } else if (ev.target.id === 'roots-search') {
    rootsFilter.q = ev.target.value;
    applyRootsFilter();
  }
});

/* ---------- boot ---------- */
/* 動画対応表は data.json と並行で読む。読めなくてもアプリは動く
 *（単語ページに動画カードが出ないだけ）ので、失敗はここで吸収する。 */
const videosReady = fetch(WORD_VIDEOS_URL)
  .then(r => { if (!r.ok) throw new Error('word-videos.json を読めませんでした'); return r.json(); })
  .then(json => { WORD_VIDEOS = (json && json.words) || {}; })
  .catch(() => { WORD_VIDEOS = {}; });
fetch(DATA_URL)
  .then(r => { if (!r.ok) throw new Error('data.json を読めませんでした'); return r.json(); })
  .then(json => {
    DATA = json;
    const f = document.getElementById('footer-count');
    if (f) f.textContent = `接頭辞${DATA.prefixes.length}つ・接尾辞${(DATA.suffixes || []).length}つ／${totalWords()}語。絵と接頭辞・接尾辞の意味で、まとめて覚えます。`;
    return videosReady;
  })
  .then(() => render())
  .catch(() => {
    screen.innerHTML = `<div class="card"><h2>データを読み込めませんでした</h2>
      <p>ローカルで開くときは、ターミナルでこのフォルダで次のコマンドを実行してから、ブラウザで開いてください。</p>
      <p><code>python3 -m http.server 8000</code></p>
      <p><a href="http://localhost:8000/">http://localhost:8000/</a></p></div>`;
  });
