#!/usr/bin/env node
/* Pictorary v1.5.0 — targeted suffix-quiz check: quiz on suf-ive
 * (new 準2級 suffix pack, 23 words). Answers all 6 questions
 * correctly, expects 6/6, stars ★★☆☆☆, best saved, 0 errors.
 *
 * Usage:  python3 -m http.server 8000  (in the app dir, separate shell)
 *         node tools/e2e_quiz_suf_ive.mjs [http://localhost:8000/]
 * Screenshots -> tools/e2e-shots/*.png ; exits non-zero on any failure.
 */
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const BASE = process.argv[2] || 'http://localhost:8000/';
const CHROME = process.env.CHROME_BIN || '/home/hatch/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome';
const PORT = 9334;
const SHOT_DIR = path.join(path.dirname(fileURLToPath(import.meta.url)), 'e2e-shots');
fs.mkdirSync(SHOT_DIR, { recursive: true });

const failures = [];
function check(cond, msg) {
  console.log(`  ${cond ? 'OK  ' : 'FAIL'} ${msg}`);
  if (!cond) failures.push(msg);
}
const sleep = (ms) => new Promise(r => setTimeout(r, ms));

async function main() {
  const chrome = spawn(CHROME, [
    '--headless=new', '--disable-gpu', '--no-sandbox',
    `--remote-debugging-port=${PORT}`,
    '--user-data-dir=/tmp/pictorary-chrome-profile-quiz',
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
    await send('Network.enable');
    await send('Network.setCacheDisabled', { cacheDisabled: true });
    await send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 900, deviceScaleFactor: 1, mobile: false });
    await send('Page.navigate', { url: BASE });
    await sleep(1500);
    await evalJs(`localStorage.clear()`);
    await send('Page.navigate', { url: BASE });
    await sleep(1200);

    check((await click(`[data-act="prefix"][data-arg="suf-ive"]`)) === 'clicked', 'open suf-ive pack page');
    await sleep(300);
    check((await click(`[data-act="quiz"][data-arg="suf-ive"]`)) === 'clicked', 'start suf-ive quiz');
    await sleep(300);
    check(await evalJs(`document.body.innerText.includes('のクイズ 1/6')`), 'quiz: question 1/6 shown');
    check(await evalJs(`document.querySelector('.progress-line')?.textContent.startsWith('★★☆☆☆')`), 'quiz: stars ★★☆☆☆ in progress line');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'quiz: no grade-label text in UI');
    check(await evalJs(`document.querySelectorAll('.choice').length === 4`), 'quiz: 4 choices');

    const data = await evalJs(`fetch('data.json').then(r => r.json())`);
    const byWord = {};
    for (const p of [...data.prefixes, ...(data.suffixes || [])]) for (const w of p.words) byWord[w.word] = w;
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
      const clicked = await evalJs(`(() => {
        const btns = [...document.querySelectorAll('.choice')];
        const b = btns.find(x => x.textContent.trim() === ${JSON.stringify(correct)});
        if (!b) return 'missing choice';
        b.click(); return 'clicked';
      })()`);
      check(clicked === 'clicked', `quiz Q${i + 1}: answered correctly`);
      await sleep(200);
      check(await evalJs(`document.body.innerText.includes('○ 正解！')`), `quiz Q${i + 1}: correct feedback shown`);
      check((await click(`[data-act="quiz-next"]`)) === 'clicked', `quiz Q${i + 1}: next button`);
      await sleep(300);
    }
    check(await evalJs(`document.querySelector('.score-big')?.textContent.trim() === '6 / 6'`), 'quiz result: score 6/6');
    check(await evalJs(`document.querySelector('h2')?.textContent.startsWith('★★☆☆☆')`), 'quiz result: stars ★★☆☆☆ in heading');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'quiz result: no grade-label text in UI');
    check(await evalJs(`JSON.parse(localStorage.getItem('pictorary.quiz.v1') || '{}')['suf-ive'] === 6`), 'quiz best 6 saved');
    check(await evalJs(`document.body.innerText.includes('最高記録を更新しました')`), 'quiz result: new-best message');
    await shot('11-quiz-suf-ive-result.png');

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
