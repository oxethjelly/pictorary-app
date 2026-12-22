'use strict';
/* Pictorary MVP — ピクトグラムで覚える英検3級・準2級の単語帳（静的サイト）。
 * 画面は4つ（ホーム／接頭辞／単語／クイズ）＋設定。
 * 学習が第一。ガチャなし。二つ名なし（MVP）。
 * 進捗は localStorage のみ。クイズの正解も「覚えた」に反映する。
 * 音声はブラウザの読み上げ（任意機能）。v1.1 で単語音声クリップに差し替え予定。
 */

const DATA_URL = 'data.json';
const LS_LEARNED = 'pictorary.learned.v1';
const LS_QUIZ = 'pictorary.quiz.v1';
const HAS_SPEECH = 'speechSynthesis' in window;

let DATA = null;
let learned = loadJSON(LS_LEARNED, {});
let quizBest = loadJSON(LS_QUIZ, {});
let route = { name: 'home' };
let quiz = null; // { prefixId, questions, index, score, answered }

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
function packById(id) {
  return DATA.prefixes.find(p => p.id === id)
    || (DATA.suffixes || []).find(p => p.id === id);
}
function prefixById(id) { return packById(id); }
function isPre2(prefix) { return prefix.id.startsWith('pre2-'); }
function isSuffix(pack) { return pack.kind === 'suffix'; }
/* 難易度（星5つ形式）：3級パック ★1、準2級パック ★2。
 * マッピング（将来の級も同じ形）：準2級プラス ★2、2級 ★3、準1級 ★4、1級 ★5。
 * 英検の級名は UI に出さない（ユーザー決定 2026-12-22 22:30）。
 * stars フィールドがあるパックはそれを使い、ない接頭辞パックは
 * 従来どおり id から判定する（v1.3.0 までのデータと互換）。 */
function stars(n) { return '★'.repeat(n) + '☆'.repeat(5 - n); }
function packStars(pack) {
  return pack.stars ?? (isPre2(pack) ? 2 : 1);
}
function gradeStars(pack) { return stars(packStars(pack)); }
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

/* ---------- routing ---------- */
function go(next) { route = next; render(); window.scrollTo(0, 0); }
function backBtn(label, act, arg) {
  return `<p><button type="button" class="link-btn" data-act="${act}"${arg ? ` data-arg="${esc(arg)}"` : ''}>← ${esc(label)}</button></p>`;
}

/* ---------- home ---------- */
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
  // ホームのカードは種別（接頭辞／接尾辞）と星ごとに分ける。
  // 見出しは星表示（★☆☆☆☆ / ★★☆☆☆）。級名は UI に出さない。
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
        <span class="p-stars" aria-label="難易度${packStars(p)}">${gradeStars(p)}</span>
        <span class="p-progress">覚えた ${n}/${p.words.length}${best !== undefined ? `<br>クイズ最高 ${best}/6` : ''}</span>
      </span>
    </button>`;
  };
  // 星の値ごとにカードをまとめる（昇順）。
  const grouped = (list) => {
    const byStars = new Map();
    for (const p of list) {
      const s = packStars(p);
      if (!byStars.has(s)) byStars.set(s, []);
      byStars.get(s).push(p);
    }
    return [...byStars.entries()].sort((a, b) => a[0] - b[0])
      .map(([s, ps]) =>
        `<h2 class="grade-heading">${stars(s)}</h2>${ps.map(cardFor).join('')}`).join('');
  };
  const prefixSection = DATA.prefixes.length > 0
    ? `<h2>接頭辞</h2>${grouped(DATA.prefixes)}` : '';
  const suffixSection = (DATA.suffixes || []).length > 0
    ? `<h2>接尾辞</h2>${grouped(DATA.suffixes)}` : '';
  screen.innerHTML = `
    <div class="card">
      <p class="progress-line">覚えた単語 ${total}/${totalWords()}</p>
      <p class="legend">★は難易度です。★1が一番やさしく、★5が一番むずかしいです。</p>
      <p>絵を見れば意味が分かり、接頭辞・接尾辞の意味が分かればまとめて覚えられます。</p>
      <button type="button" class="btn btn-blue" data-act="quiz" data-arg="${rec.id}">今日の3分をはじめる：${esc(rec.label)}</button>
    </div>
    ${prefixSection}
    ${suffixSection}
    <p class="muted">出典：公開ソースで検証済み。新しい単語・意味は作っていません。</p>`;
}

/* ---------- prefix page (tree card; NO prefix picto card) ---------- */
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
      <p class="grade-stars" aria-label="難易度${packStars(p)}">${gradeStars(p)}</p>
      <p>${esc(p.statement)}</p>
      ${rows}
      <p>1つの語源で、${p.words.length}つの単語が覚えられます。</p>
    </div>
    <div class="btn-row">
      <button type="button" class="btn" data-act="quiz" data-arg="${p.id}">クイズに挑戦</button>
      ${next ? `<button type="button" class="btn btn-secondary" data-act="prefix" data-arg="${next.id}">つぎ：${esc(next.label)}</button>` : ''}
    </div>
    <div class="card">
      <h3>動画で見る</h3>
      ${/* 準2級パック（pre2- 接頭辞と ★2 接尾辞）は動画のみのカード。
         * まとめ長編リンクは 3級コンピレーションのプレイリスト
         * （DATA.playlists.grade3）のため、準2級パックには出さない。
         * 準2級コンピレーション用のプレイリストができたら差し替える。 */
        (isPre2(p) || packStars(p) === 2) ? `
      <p><a href="${esc(DATA.playlists.vocab)}" target="_blank" rel="noopener">英単語リスト（語源と接頭辞で覚える）</a></p>
      <p class="muted">ショート動画はこちらのリストにまとめています。</p>` : `
      <p><a href="${esc(DATA.playlists.grade3)}" target="_blank" rel="noopener">まとめ長編プレイリスト</a></p>
      <p><a href="${esc(DATA.playlists.vocab)}" target="_blank" rel="noopener">英単語リスト（語源と接頭辞で覚える）</a></p>
      <p class="muted">各ショートの公開後に、ここから直接その動画へ行けるようにします。</p>`}
    </div>`;
}

/* ---------- word page ---------- */
function renderWord() {
  const p = packById(route.prefixId);
  const w = p && p.words.find(x => x.word === route.word);
  if (!w) { go({ name: 'home' }); return; }
  const decompParts = w.parts.map(pt =>
    `<span class="part"><b lang="en">${esc(pt.t)}</b> ${esc(pt.g)}</span>`).join(' ＋ ');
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
  screen.innerHTML = `
    ${backBtn(`${p.label}へ戻る`, 'prefix', p.id)}
    <div class="card word-hero">
      ${pictoImg(w)}
      <p class="w-en" lang="en">${esc(w.word)}</p>
      <p class="w-ja">${esc(w.meaning)}</p>
      ${mark ? `<p class="corpus-mark">${esc(mark)}</p>` : ''}
      <p class="grade-stars" aria-label="難易度${packStars(p)}">${gradeStars(p)}</p>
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
      <p class="progress-line">${gradeStars(p)} ${esc(p.label)}のクイズ ${n}/6・正解 ${quiz.score}問</p>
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
      <h2>${gradeStars(p)} ${esc(p.label)}のクイズ結果</h2>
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
      <p>Pictorary — ピクトグラムで覚える単語帳。接頭辞${DATA.prefixes.length}つ・接尾辞${(DATA.suffixes || []).length}つ／${totalWords()}語。</p>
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
  else if (route.name === 'prefix') renderPrefix();
  else if (route.name === 'word') renderWord();
  else if (route.name === 'quiz') renderQuiz();
  else if (route.name === 'settings') renderSettings();
  else renderHome();
}

/* ヘッダーの設定ボタンは #screen の外にあるため、委譲は document で受ける */
document.addEventListener('click', (ev) => {
  const el = ev.target.closest('[data-act]');
  if (!el) return;
  const act = el.dataset.act;
  const arg = el.dataset.arg || '';
  if (act === 'home') go({ name: 'home' });
  else if (act === 'settings') go({ name: 'settings' });
  else if (act === 'prefix') go({ name: 'prefix', prefixId: arg });
  else if (act === 'word') {
    const [pid, word] = arg.split(':');
    go({ name: 'word', prefixId: pid, word });
  } else if (act === 'quiz') startQuiz(arg);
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

/* ---------- boot ---------- */
fetch(DATA_URL)
  .then(r => { if (!r.ok) throw new Error('data.json を読めませんでした'); return r.json(); })
  .then(json => {
    DATA = json;
    const f = document.getElementById('footer-count');
    if (f) f.textContent = `接頭辞${DATA.prefixes.length}つ・接尾辞${(DATA.suffixes || []).length}つ／${totalWords()}語。絵と接頭辞・接尾辞の意味で、まとめて覚えます。`;
    render();
  })
  .catch(() => {
    screen.innerHTML = `<div class="card"><h2>データを読み込めませんでした</h2>
      <p>ローカルで開くときは、ターミナルでこのフォルダで次のコマンドを実行してから、ブラウザで開いてください。</p>
      <p><code>python3 -m http.server 8000</code></p>
      <p><a href="http://localhost:8000/">http://localhost:8000/</a></p></div>`;
  });
