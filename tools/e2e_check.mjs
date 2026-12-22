#!/usr/bin/env node
/* Pictorary v1.1.0 — headless-Chromium E2E check via CDP (pure Node, no deps).
 *
 * Usage:  python3 -m http.server 8000  (in the app dir, separate shell)
 *         node tools/e2e_check.mjs [http://localhost:8000/]
 * Screenshots -> tools/e2e-shots/*.png ; exits non-zero on any failure.
 *
 * Flow: home (7 cards + thumbnails, 148 words) -> prefix page inter
 * (23 rows, 3 video badges) -> word page (video word + added word,
 * word.examples) -> quiz (6 questions, 4 choices each, sampled from
 * all words) -> progress save/restore -> settings export/import ->
 * mobile 390px overflow check. Console errors fail the run.
 */
import { spawn, execSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const BASE = process.argv[2] || 'http://localhost:8000/';
const CHROME = process.env.CHROME_BIN || '/home/hatch/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome';
const PORT = 9333;
const SHOT_DIR = path.join(path.dirname(fileURLToPath(import.meta.url)), 'e2e-shots');
fs.mkdirSync(SHOT_DIR, { recursive: true });

const failures = [];
const notes = [];
function check(cond, msg) {
  console.log(`  ${cond ? 'OK  ' : 'FAIL'} ${msg}`);
  if (!cond) failures.push(msg);
}
const sleep = (ms) => new Promise(r => setTimeout(r, ms));

async function main() {
  const chrome = spawn(CHROME, [
    '--headless=new', '--disable-gpu', '--no-sandbox',
    `--remote-debugging-port=${PORT}`,
    '--user-data-dir=/tmp/pictorary-chrome-profile',
    '--window-size=1280,900', 'about:blank',
  ], { stdio: 'ignore' });
  try {
    let targets;
    for (let i = 0; i < 30; i++) {
      await sleep(500);
      try {
        targets = await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json();
        break;
      } catch { /* not up yet */ }
    }
    if (!targets) throw new Error('chrome devtools did not come up');
    const page = targets.find(t => t.type === 'page');
    const ws = new WebSocket(page.webSocketDebuggerUrl);
    await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
    let id = 0;
    const pending = new Map();
    const errors = [];
    ws.onmessage = (ev) => {
      const msg = JSON.parse(ev.data);
      if (msg.id && pending.has(msg.id)) {
        pending.get(msg.id)(msg); pending.delete(msg.id);
      } else if (msg.method === 'Runtime.exceptionThrown') {
        errors.push('EXCEPTION: ' + JSON.stringify(msg.params.exceptionDetails).slice(0, 500));
      } else if (msg.method === 'Runtime.consoleAPICalled' && msg.params.type === 'error') {
        errors.push('CONSOLE.ERROR: ' + msg.params.args.map(a => a.value ?? a.description ?? '').join(' '));
      } else if (msg.method === 'Log.entryAdded' && msg.params.entry.level === 'error') {
        errors.push('LOG.ERROR: ' + msg.params.entry.text);
      }
    };
    const send = (method, params = {}) => new Promise((res) => {
      const mid = ++id;
      pending.set(mid, res);
      ws.send(JSON.stringify({ id: mid, method, params }));
    });
    const evalJs = async (expr) => {
      const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true });
      if (r.result?.exceptionDetails) throw new Error('evaluate failed: ' + JSON.stringify(r.result.exceptionDetails).slice(0, 400));
      return r.result?.result?.value;
    };
    const shot = async (name) => {
      const r = await send('Page.captureScreenshot', { format: 'png' });
      fs.writeFileSync(path.join(SHOT_DIR, name), Buffer.from(r.result.data, 'base64'));
    };
    const click = async (selector) => evalJs(`(() => {
      const el = document.querySelector(${JSON.stringify(selector)});
      if (!el) return 'missing: ' + ${JSON.stringify(selector)};
      el.scrollIntoView({ block: 'center' }); el.click(); return 'clicked';
    })()`);

    await send('Runtime.enable');
    await send('Page.enable');
    await send('Log.enable');
    await send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 900, deviceScaleFactor: 1, mobile: false });
    await send('Page.navigate', { url: BASE });
    await sleep(1500);
    // Fresh state for a repeatable run (profile dir persists between runs).
    await evalJs(`localStorage.clear()`);
    await send('Page.navigate', { url: BASE });
    await sleep(1200);

    // ---- home ----
    check(await evalJs(`document.querySelectorAll('.prefix-card').length === 7`), 'home: 7 prefix cards');
    check(await evalJs(`document.querySelectorAll('.p-thumb').length === 7`), 'home: 7 thumbnails');
    check(await evalJs(`[...document.querySelectorAll('.p-thumb')].every(i => i.complete && i.naturalWidth > 0)`), 'home: all thumbnails loaded');
    check(await evalJs(`document.body.innerText.includes('今日の3分をはじめる')`), 'home: start button present');
    check(await evalJs(`document.body.innerText.includes('覚えた単語 0/148')`), 'home: progress 0/148 initially');
    check(await evalJs(`document.body.innerText.includes('覚えた 0/23')`), 'home: inter card count 0/23');
    check(await evalJs(`document.body.innerText.includes('覚えた 0/15')`), 'home: cent card count 0/15');
    check(await evalJs(`document.getElementById('footer-count')?.textContent.includes('148語')`), 'home: footer count 148');
    await shot('01-home-desktop.png');

    // ---- prefix page (inter, 23 words) ----
    check((await click(`[data-act="prefix"][data-arg="inter"]`)) === 'clicked', 'click inter card');
    await sleep(300);
    check(await evalJs(`document.querySelector('.tree-chip')?.textContent.includes('inter-')`), 'prefix: tree chip inter-');
    check(await evalJs(`document.querySelectorAll('.word-row').length === 23`), 'prefix: 23 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'prefix: exactly 3 video badges');
    check(await evalJs(`!document.body.innerText.includes('金枠')`), 'prefix: no prefix-picto card mention');
    check(await evalJs(`document.body.innerText.includes('1つの語源で、23つの単語が覚えられます。')`), 'prefix: closing line present');
    await shot('02-prefix-inter.png');

    // ---- word page (internet: video word, 1 example) ----
    check((await click(`[data-act="word"][data-arg="inter:internet"]`)) === 'clicked', 'click internet row');
    await sleep(300);
    check(await evalJs(`document.querySelector('.word-hero .w-en')?.textContent === 'internet'`), 'word: hero word');
    check(await evalJs(`document.querySelector('.word-hero .w-ja')?.textContent === 'インターネット'`), 'word: hero meaning');
    check(await evalJs(`document.querySelector('.word-hero .video-badge')?.textContent === '動画で紹介'`), 'word: video badge on hero (video word)');
    check(await evalJs(`document.querySelectorAll('.example').length === 1`), 'word: 1 example shown (word.examples)');
    check(await evalJs(`document.body.innerText.includes('People use the internet every day.')`), 'word: own example text present');
    check(await evalJs(`!document.body.innerText.includes('この単語の例文です')`), 'word: old own-example tag gone');
    // speak button must not throw (headless has no voices; call must be safe)
    check((await click(`[data-act="speak"]`)) === 'clicked', 'word: speak button clickable');
    await sleep(300);
    check(await evalJs(`!document.body.innerText.includes('ドパガキ')`), 'word: no banned word');
    await shot('03-word-internet.png');

    // ---- toggle learned ----
    check((await click(`[data-act="toggle-learned"]`)) === 'clicked', 'click learned toggle');
    await sleep(200);
    check(await evalJs(`JSON.parse(localStorage.getItem('pictorary.learned.v1') || '{}').internet === true`), 'learned saved to localStorage');
    check(await evalJs(`document.body.innerText.includes('覚えた ✓')`), 'learned button shows ✓');

    // ---- added word page (interact: no badge, 1 example) ----
    check((await click(`[data-act="prefix"][data-arg="inter"]`)) === 'clicked', 'back to prefix page');
    await sleep(300);
    check((await click(`[data-act="word"][data-arg="inter:interact"]`)) === 'clicked', 'click interact row (added word)');
    await sleep(300);
    check(await evalJs(`document.querySelector('.word-hero .w-en')?.textContent === 'interact'`), 'added word: hero word');
    check(await evalJs(`!document.querySelector('.word-hero .video-badge')`), 'added word: no video badge');
    check(await evalJs(`document.querySelectorAll('.example').length === 1`), 'added word: 1 example shown');
    check(await evalJs(`document.body.innerText.includes('Students interact with each other.')`), 'added word: own example text present');
    await shot('03b-word-interact.png');

    // ---- back to prefix, start quiz ----
    check((await click(`[data-act="prefix"][data-arg="inter"]`)) === 'clicked', 'back to prefix page');
    await sleep(300);
    check((await click(`[data-act="quiz"][data-arg="inter"]`)) === 'clicked', 'start quiz');
    await sleep(300);
    check(await evalJs(`document.body.innerText.includes('のクイズ 1/6')`), 'quiz: question 1/6 shown');
    check(await evalJs(`document.querySelectorAll('.choice').length === 4`), 'quiz: 4 choices');
    await shot('04-quiz-q1.png');

    // ---- answer 6 questions: 1 wrong, 5 right ----
    const data = await evalJs(`fetch('data.json').then(r => r.json())`);
    const byWord = {};
    for (const p of data.prefixes) for (const w of p.words) byWord[w.word] = w;
    for (let i = 0; i < 6; i++) {
      const state = await evalJs(`(() => {
        const img = document.querySelector('.quiz-picto img');
        const promptWord = document.querySelector('.quiz-q [lang="en"]')?.textContent;
        const choices = [...document.querySelectorAll('.choice')].map(b => b.textContent.trim());
        return { picto: img ? img.getAttribute('src') : null, promptWord, choices };
      })()`);
      check(state.choices.length === 4, `quiz Q${i + 1}: 4 choices`);
      let correct;
      if (state.picto) {
        correct = state.picto.split('/').pop().replace('.png', '');
        check(await evalJs(`document.querySelector('.quiz-picto img')?.getAttribute('alt') === '問題の絵'`), `quiz Q${i + 1}: picto alt does not leak the answer`);
      } else {
        correct = byWord[state.promptWord]?.meaning;
      }
      if (!correct || !state.choices.includes(correct)) {
        check(false, `quiz Q${i + 1}: could not determine correct answer (state=${JSON.stringify(state)})`);
        break;
      }
      const pick = i === 0 ? state.choices.find(c => c !== correct) : correct;
      const clicked = await evalJs(`(() => {
        const btns = [...document.querySelectorAll('.choice')];
        const b = btns.find(x => x.textContent.trim() === ${JSON.stringify(pick)});
        if (!b) return 'missing choice';
        b.click(); return 'clicked';
      })()`);
      check(clicked === 'clicked', `quiz Q${i + 1}: answered (${i === 0 ? 'wrong on purpose' : 'correct'})`);
      await sleep(200);
      if (i === 0) {
        check(await evalJs(`document.body.innerText.includes('× 正解は')`), 'quiz: wrong-answer feedback shown');
      } else {
        check(await evalJs(`document.body.innerText.includes('○ 正解！')`), `quiz Q${i + 1}: correct feedback shown`);
      }
      check((await click(`[data-act="quiz-next"]`)) === 'clicked', `quiz Q${i + 1}: next button`);
      await sleep(300);
    }
    check(await evalJs(`document.querySelector('.score-big')?.textContent.trim() === '5 / 6'`), 'quiz result: score 5/6');
    check(await evalJs(`JSON.parse(localStorage.getItem('pictorary.quiz.v1') || '{}').inter === 5`), 'quiz best 5 saved');
    check(await evalJs(`document.body.innerText.includes('最高記録を更新しました')`), 'quiz result: new-best message');
    check(await evalJs(`document.body.innerText.includes('新しく「覚えた」になった単語')`), 'quiz result: newly-learned words listed');
    await shot('05-quiz-result.png');

    // ---- persistence across reload ----
    // learned = internet (toggle) + 5 correct answers, minus internet if
    // it was sampled and answered correctly (already learned) = 5 or 6.
    await send('Page.navigate', { url: BASE });
    await sleep(1200);
    const learnedN = await evalJs(`Object.keys(JSON.parse(localStorage.getItem('pictorary.learned.v1') || '{}')).length`);
    check(learnedN === 5 || learnedN === 6, `reload: learned count persisted (${learnedN}, expected 5 or 6)`);
    check(await evalJs(`document.body.innerText.includes('覚えた単語 ${learnedN}/148')`), 'reload: home shows persisted count');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.textContent.includes('inter-'))?.textContent.includes('クイズ最高 5/6')`), 'reload: quiz best persisted on card');

    // ---- settings: export/import ----
    check((await click(`[data-act="settings"]`)) === 'clicked', 'open settings');
    await sleep(300);
    check(await evalJs(`!!document.querySelector('#import-file')`), 'settings: import input present');
    check(await evalJs(`document.body.innerText.includes('148語')`), 'settings: dynamic word count');
    const imported = await evalJs(`(async () => {
      const file = new File([JSON.stringify({ version: 1, learned: { downtown: true, asleep: true }, quizBest: { down: 4 } })], 'pictorary-backup.json', { type: 'application/json' });
      const dt = new DataTransfer(); dt.items.add(file);
      const input = document.querySelector('#import-file');
      input.files = dt.files;
      input.dispatchEvent(new Event('change', { bubbles: true }));
      await new Promise(r => setTimeout(r, 300));
      return document.getElementById('import-msg')?.textContent || '';
    })()`);
    check(imported.includes('読み込みました'), `settings: import ok (${imported})`);
    check(await evalJs(`JSON.parse(localStorage.getItem('pictorary.learned.v1') || '{}').downtown === true`), 'settings: imported learned applied');
    check(await evalJs(`JSON.parse(localStorage.getItem('pictorary.learned.v1') || '{}').international === undefined`), 'settings: import replaces (old data gone)');
    const badImport = await evalJs(`(async () => {
      const file = new File(['not json'], 'bad.json', { type: 'application/json' });
      const dt = new DataTransfer(); dt.items.add(file);
      const input = document.querySelector('#import-file');
      input.files = dt.files;
      input.dispatchEvent(new Event('change', { bubbles: true }));
      await new Promise(r => setTimeout(r, 300));
      return document.getElementById('import-msg')?.textContent || '';
    })()`);
    check(badImport.includes('読み込めませんでした'), 'settings: bad file rejected gracefully');
    // export must not throw
    check(await evalJs(`(() => { try { document.querySelector('[data-act="export"]').click(); return 'ok'; } catch (e) { return 'throw: ' + e.message; } })()`) === 'ok', 'settings: export click does not throw');
    await shot('06-settings.png');

    // ---- mobile viewport: no horizontal overflow ----
    await send('Emulation.setDeviceMetricsOverride', { width: 390, height: 844, deviceScaleFactor: 2, mobile: true });
    await send('Page.navigate', { url: BASE });
    await sleep(1200);
    check(await evalJs(`document.documentElement.scrollWidth <= 391`), 'mobile 390px: no horizontal overflow');
    await shot('07-home-mobile.png');
    check((await click(`[data-act="prefix"][data-arg="up"]`)) === 'clicked', 'mobile: open up prefix');
    await sleep(300);
    check(await evalJs(`document.documentElement.scrollWidth <= 391`), 'mobile prefix page (23 rows): no horizontal overflow');
    await shot('08-prefix-mobile.png');
    check((await click(`[data-act="word"][data-arg="up:upstairs"]`)) === 'clicked', 'mobile: open a word page');
    await sleep(300);
    check(await evalJs(`document.documentElement.scrollWidth <= 391`), 'mobile word page: no horizontal overflow');
    await shot('09-word-mobile.png');

    // ---- console errors ----
    check(errors.length === 0, `no console/page errors (${errors.length})`);
    for (const e of errors) console.log('    ' + e);

    ws.close();
  } finally {
    chrome.kill('SIGKILL');
  }
  console.log(`\nRESULT: ${failures.length === 0 ? 'ALL PASSED' : failures.length + ' FAILURES'}`);
  if (failures.length) { for (const f of failures) console.log('  - ' + f); process.exit(1); }
}

main().catch((e) => { console.error('E2E ERROR:', e.message); process.exit(2); });
