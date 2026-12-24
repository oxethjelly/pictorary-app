#!/usr/bin/env node
/* Pictorary v1.5.0 — headless-Chromium E2E check via CDP (pure Node, no deps).
 *
 * v1.8.0: 18 new 2級 prefix packs (Batch 4) — home now has
 * 87 cards (65 prefix + 22 suffix), 1619 words total, plus the
 * grade2-in -> ... -> grade2-quadri chain and the quadri chain end.
 * v1.10.0: 23 new 準1級 prefix packs (Batch 5) — home now has
 * 110 cards (88 prefix + 22 suffix), 2028 words total, plus the
 * pre1-ambi -> ... -> pre1-bio chain and the bio chain end.
 * v1.7.0: 20 new 準2級プラス prefix packs (Batch 3) — home now has
 * 69 cards (47 prefix + 22 suffix), 1367 words total, plus the
 * pre2plus-ab -> ... -> pre2plus-photo chain and the photo chain end.
 *
 * v1.6.0: star difficulty system removed entirely (user decision
 * 2026-12-23 「星はなくそう」). No pack carries a 'stars' field;
 * no ★/☆ appears in the UI on any screen; the star legend is gone.
 * Home groups by kind only (接頭辞 / 接尾辞) in chain order.
 * Per-word corpus marks (CEFR-J + NGSL) are unchanged.
 * No grade-label text (英検 / 3級 / 準2級) may appear in the
 * rendered UI on any screen.
 *
 * v1.5.0 additions: 12 new 準2級 suffix packs — home now has a
 * 「接頭辞」 section (27 packs) and a 「接尾辞」 section (22 packs),
 * 1053 words total, plus the suf-ous -> suf-ive chain link and
 * the suf-ship chain end.
 *
 * Usage:  python3 -m http.server 8000  (in the app dir, separate shell)
 *         node tools/e2e_check.mjs [http://localhost:8000/]
 * Screenshots -> tools/e2e-shots/*.png ; exits non-zero on any failure.
 *
 * Flow: home (110 cards: 88 prefix + 22 suffix, 2028 words) ->
 * prefix page pre2-co (23 rows, 3 video badges, vocab-only video card)
 * + pre2-en (22 rows, 2 video badges) + inter (3級 video card has both
 * playlists) -> suffix page suf-ful (22 rows, 3 video badges) -> word page
 * (video word + added word, word.examples) -> new suffix page suf-ive
 * (23 rows, 3 video badges, next suf-ity) -> word page electricity
 * (video word, promoted from added) -> suffix page suf-ship (chain end,
 * no next button) -> new prefix page pre2plus-ab (19 rows, 3 video
 * badges, next pre2plus-ad) -> word page abnormal (video word, B1) ->
 * prefix page pre2plus-photo (21 rows, 2 video badges, chain end,
 * no next button) -> new prefix page grade2-in (23 rows, 3 video
 * badges, next grade2-dia) -> word page impossible (video word) ->
 * prefix page grade2-cent (11 rows, 1 video badge: centenarian,
 * promoted from added) -> word page vice president (hyphenated picto
 * vice-president.png) -> prefix page grade2-quadri (22 rows, 3 video
 * badges, chain end, no next button) -> new prefix page pre1-ambi
 * (7 rows, 3 video badges, next pre1-arch) -> word page ambiguous
 * (video word, B2) -> word page Mesolithic (capitalized picto
 * Mesolithic.png) -> prefix page pre1-bio (22 rows, 3 video badges,
 * chain end, no next button) -> quiz on pre2-co (6 questions,
 * 4 choices each, sampled from all words) -> progress save/restore ->
 * settings export/import -> mobile 390px overflow check.
 * Console errors fail the run.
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
    // Never serve a stale app.js/data.json from the previous run
    // (python http.server sends no Cache-Control; Chrome's heuristic
    // cache kept the pre-fix app.js across runs in v1.5.0).
    await send('Network.enable');
    await send('Network.setCacheDisabled', { cacheDisabled: true });
    await send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 900, deviceScaleFactor: 1, mobile: false });
    await send('Page.navigate', { url: BASE });
    await sleep(1500);
    // Fresh state for a repeatable run (profile dir persists between runs).
    await evalJs(`localStorage.clear()`);
    await send('Page.navigate', { url: BASE });
    await sleep(1200);

    // ---- home ----
    check(await evalJs(`document.querySelectorAll('.prefix-card').length === 110`), 'home: 110 pack cards (88 prefix + 22 suffix)');
    check(await evalJs(`document.querySelectorAll('.p-thumb').length === 110`), 'home: 110 thumbnails');
    check(await evalJs(`[...document.querySelectorAll('.p-thumb')].every(i => i.complete && i.naturalWidth > 0)`), 'home: all thumbnails loaded');
    check(await evalJs(`[...document.querySelectorAll('h2')].map(h => h.textContent).filter(t => t === '接頭辞' || t === '接尾辞').join(',') === '接頭辞,接尾辞'`), 'home: 接頭辞 + 接尾辞 sections');
    check(await evalJs(`document.querySelectorAll('.grade-heading').length === 0`), 'home: no grade headings (star removal)');
    check(await evalJs(`document.querySelectorAll('.p-stars').length === 0`), 'home: no card stars');
    check(await evalJs(`document.querySelectorAll('.grade-stars').length === 0`), 'home: no grade-stars elements');
    check(await evalJs(`!/[★☆]/.test(document.body.innerText)`), 'home: no star characters in text');
    check(await evalJs(`!document.body.innerText.includes('★は難易度です')`), 'home: star legend gone');
    check(await evalJs(`document.querySelectorAll('h2').length === 2`), 'home: exactly 2 section headings (接頭辞 / 接尾辞)');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'home: no grade-label text in UI');
    check(await evalJs(`document.title === 'Pictorary — ピクトグラムで覚える単語帳'`), 'home: title has no grade label');
    check(await evalJs(`document.getElementById('footer-count')?.textContent.includes('接頭辞88つ・接尾辞22つ／2028語')`), 'home: footer count, no grade label');
    check(await evalJs(`document.body.innerText.includes('今日の3分をはじめる')`), 'home: start button present');
    check(await evalJs(`document.body.innerText.includes('覚えた単語 0/2028')`), 'home: progress 0/2028 initially');
    check(await evalJs(`document.body.innerText.includes('覚えた 0/23')`), 'home: inter card count 0/23');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre2-co')?.textContent.includes('覚えた 0/23')`), 'home: pre2-co card count 0/23');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre2-with')?.textContent.includes('覚えた 0/12')`), 'home: pre2-with card count 0/12 (v1.9.0 top-up: 5 -> 12)');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre2plus-ab')?.textContent.includes('覚えた 0/19')`), 'home: pre2plus-ab card count 0/19');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre2plus-photo')?.textContent.includes('覚えた 0/21')`), 'home: pre2plus-photo card count 0/21');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'grade2-in')?.textContent.includes('覚えた 0/23')`), 'home: grade2-in card count 0/23');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'grade2-cent')?.textContent.includes('覚えた 0/11')`), 'home: grade2-cent card count 0/11');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'grade2-quadri')?.textContent.includes('覚えた 0/22')`), 'home: grade2-quadri card count 0/22');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre1-ambi')?.textContent.includes('覚えた 0/7')`), 'home: pre1-ambi card count 0/7');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre1-mega')?.textContent.includes('覚えた 0/23')`), 'home: pre1-mega card count 0/23');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre1-bio')?.textContent.includes('覚えた 0/22')`), 'home: pre1-bio card count 0/22');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'suf-ful')?.textContent.includes('覚えた 0/22')`), 'home: suf-ful card count 0/22');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'suf-ive')?.textContent.includes('覚えた 0/23')`), 'home: suf-ive card count 0/23');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'suf-ship')?.textContent.includes('覚えた 0/23')`), 'home: suf-ship card count 0/23');
    check(await evalJs(`document.getElementById('footer-count')?.textContent.includes('2028語')`), 'home: footer count 2028');
    await shot('01-home-desktop.png');

    // ---- prefix page (pre2-co, 23 words, 3 video badges) ----
    check((await click(`[data-act="prefix"][data-arg="pre2-co"]`)) === 'clicked', 'click pre2-co card');
    await sleep(300);
    check(await evalJs(`document.querySelector('.tree-chip')?.textContent.includes('co-')`), 'prefix pre2-co: tree chip co-');
    check(await evalJs(`document.querySelectorAll('.word-row').length === 23`), 'prefix pre2-co: 23 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'prefix pre2-co: exactly 3 video badges');
    check(await evalJs(`document.body.innerText.includes('1つの語源で、23つの単語が覚えられます。')`), 'prefix pre2-co: closing line present');
    check(await evalJs(`document.body.innerText.includes('英単語リスト（語源と接頭辞で覚える）')`), 'prefix pre2-co: vocab playlist link present');
    check(await evalJs(`!document.body.innerText.includes('3級編プレイリスト')`), 'prefix pre2-co: no 3級 playlist link (grade-aware video card)');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'prefix pre2-co: no stars element');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'prefix pre2-co: no grade-label text in UI');
    await shot('02-prefix-pre2-co.png');

    // ---- prefix page (pre2-en, 22 words, 2 video badges) ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="pre2-en"]`)) === 'clicked', 'click pre2-en card');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 22`), 'prefix pre2-en: 22 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 2`), 'prefix pre2-en: exactly 2 video badges (2-video prefix)');
    check(await evalJs(`!document.body.innerText.includes('3級編プレイリスト')`), 'prefix pre2-en: no 3級 playlist link');

    // ---- prefix page (inter, 3級 video card has both playlists) ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="inter"]`)) === 'clicked', 'click inter card');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 23`), 'prefix inter: 23 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'prefix inter: exactly 3 video badges');
    check(await evalJs(`document.body.innerText.includes('まとめ長編プレイリスト')`), 'prefix inter: まとめ長編 playlist link present');
    check(await evalJs(`!document.body.innerText.includes('3級編プレイリスト')`), 'prefix inter: no old grade playlist label');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'prefix inter: no grade-label text in UI');
    check(await evalJs(`document.body.innerText.includes('英単語リスト（語源と接頭辞で覚える）')`), 'prefix inter: vocab playlist link present');
    check(await evalJs(`!document.body.innerText.includes('金枠')`), 'prefix: no prefix-picto card mention');

    // ---- suffix page (suf-ful, 22 words, 3 video badges) ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="suf-ful"]`)) === 'clicked', 'click suf-ful card');
    await sleep(300);
    check(await evalJs(`document.querySelector('.tree-chip')?.textContent.includes('-ful')`), 'suffix suf-ful: tree chip -ful');
    check(await evalJs(`document.querySelectorAll('.word-row').length === 22`), 'suffix suf-ful: 22 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'suffix suf-ful: exactly 3 video badges');
    check(await evalJs(`document.body.innerText.includes('1つの語源で、22つの単語が覚えられます。')`), 'suffix suf-ful: closing line present');
    check(await evalJs(`document.body.innerText.includes('まとめ長編プレイリスト')`), 'suffix suf-ful: まとめ長編 playlist link present (3級 video card)');
    check(await evalJs(`document.body.innerText.includes('英単語リスト（語源と接頭辞で覚える）')`), 'suffix suf-ful: vocab playlist link present');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'suffix suf-ful: no stars element');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'suffix suf-ful: no grade-label text in UI');
    check(await evalJs(`document.querySelector('[data-act="prefix"][data-arg="suf-less"]')?.textContent.includes('つぎ：-less')`), 'suffix suf-ful: next button goes to suf-less (suffix chain)');
    await shot('02b-suffix-suf-ful.png');

    // ---- suffix word page (helpful: video word, 頻度 中 · A2, 1 example) ----
    check((await click(`[data-act="word"][data-arg="suf-ful:helpful"]`)) === 'clicked', 'click helpful row (suffix video word)');
    await sleep(300);
    check(await evalJs(`document.querySelector('.word-hero .w-en')?.textContent === 'helpful'`), 'suffix word: hero word');
    check(await evalJs(`document.querySelector('.word-hero .w-ja')?.textContent === '役立つ'`), 'suffix word: hero meaning');
    check(await evalJs(`document.querySelector('.word-hero .video-badge')?.textContent === '動画で紹介'`), 'suffix word: video badge on hero (video word)');
    check(await evalJs(`document.querySelector('.word-hero .corpus-mark')?.textContent === '頻度 中 · A2'`), 'suffix word helpful: mark 頻度 中 · A2');
    check(await evalJs(`!document.querySelector('.word-hero .grade-stars')`), 'suffix word helpful: no stars element');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'suffix word helpful: no grade-label text in UI');
    check(await evalJs(`document.querySelectorAll('.example').length === 1`), 'suffix word: 1 example shown (word.examples)');
    check(await evalJs(`document.body.innerText.includes('She is always helpful.')`), 'suffix word: own example text present');
    check(await evalJs(`document.body.innerText.includes('help')`), 'suffix word: decomposition names the base help');
    await shot('03d-word-helpful.png');
    // The word page's back button goes to its pack page (not home).
    check((await click(`[data-act="prefix"][data-arg="suf-ful"]`)) === 'clicked', 'suffix word: back to suf-ful pack page');
    await sleep(300);

    // ---- new suffix page (suf-ive, 23 words, 3 video badges) ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before suf-ive');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="suf-ive"]`)) === 'clicked', 'click suf-ive card');
    await sleep(300);
    check(await evalJs(`document.querySelector('.tree-chip')?.textContent.includes('-ive')`), 'suffix suf-ive: tree chip -ive');
    check(await evalJs(`document.querySelectorAll('.word-row').length === 23`), 'suffix suf-ive: 23 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'suffix suf-ive: exactly 3 video badges');
    check(await evalJs(`document.body.innerText.includes('1つの語源で、23つの単語が覚えられます。')`), 'suffix suf-ive: closing line present');
    check(await evalJs(`!document.body.innerText.includes('まとめ長編プレイリスト')`), 'suffix suf-ive: no 3級 compilation playlist link (non-3級 pack shows vocab-only card)');
    check(await evalJs(`document.body.innerText.includes('英単語リスト（語源と接頭辞で覚える）')`), 'suffix suf-ive: vocab playlist link present');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'suffix suf-ive: no stars element');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'suffix suf-ive: no grade-label text in UI');
    check(await evalJs(`document.querySelector('[data-act="prefix"][data-arg="suf-ity"]')?.textContent.includes('つぎ：-ity')`), 'suffix suf-ive: next button goes to suf-ity (suffix chain)');
    await shot('02c-suffix-suf-ive.png');

    // ---- new suffix page (suf-ity): electricity is a video word ----
    check((await click(`[data-act="prefix"][data-arg="suf-ity"]`)) === 'clicked', 'suf-ive next button goes to suf-ity');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 21`), 'suffix suf-ity: 21 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'suffix suf-ity: exactly 3 video badges');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'suffix suf-ity: no stars element');
    check(await evalJs(`!document.querySelector('[data-act="word"][data-arg="suf-ity:city"]')`), 'suffix suf-ity: dropped city row is gone');
    check((await click(`[data-act="word"][data-arg="suf-ity:electricity"]`)) === 'clicked', 'click electricity row (promoted video word)');
    await sleep(300);
    check(await evalJs(`document.querySelector('.word-hero .w-en')?.textContent === 'electricity'`), 'suffix word: hero word electricity');
    check(await evalJs(`document.querySelector('.word-hero .w-ja')?.textContent === '電気'`), 'suffix word: hero meaning 電気');
    check(await evalJs(`document.querySelector('.word-hero .video-badge')?.textContent === '動画で紹介'`), 'suffix word: video badge on hero (video word)');
    check(await evalJs(`document.querySelector('.word-hero .corpus-mark')?.textContent === '頻度 中 · B1'`), 'suffix word electricity: mark 頻度 中 · B1');
    check(await evalJs(`!document.querySelector('.word-hero .grade-stars')`), 'suffix word electricity: no stars element');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'suffix word electricity: no grade-label text in UI');
    check(await evalJs(`document.querySelectorAll('.example').length === 1`), 'suffix word: 1 example shown (word.examples)');
    check(await evalJs(`document.body.innerText.includes('Electricity powers the lights.')`), 'suffix word: own example text present');
    check(await evalJs(`document.body.innerText.includes('electric')`), 'suffix word: decomposition names the base electric');
    await shot('03e-word-electricity.png');
    check((await click(`[data-act="prefix"][data-arg="suf-ity"]`)) === 'clicked', 'suffix word: back to suf-ity pack page');
    await sleep(300);

    // ---- suffix chain end (suf-ship): no next button ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before suf-ship');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="suf-ship"]`)) === 'clicked', 'click suf-ship card');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 23`), 'suffix suf-ship: 23 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'suffix suf-ship: exactly 3 video badges');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'suffix suf-ship: no stars element');
    check(await evalJs(`![...document.querySelectorAll('.btn')].some(b => b.textContent.startsWith('つぎ：'))`), 'suffix suf-ship: no next button (chain end)');

    // ---- chain link suf-ous -> suf-ive ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before suf-ous');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="suf-ous"]`)) === 'clicked', 'click suf-ous card');
    await sleep(300);
    check(await evalJs(`document.querySelector('[data-act="prefix"][data-arg="suf-ive"]')?.textContent.includes('つぎ：-ive')`), 'suffix suf-ous: next button goes to suf-ive (new chain link)');

    // ---- new prefix page (pre2plus-ab, 19 words, 3 video badges) ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before pre2plus-ab');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="pre2plus-ab"]`)) === 'clicked', 'click pre2plus-ab card');
    await sleep(300);
    check(await evalJs(`document.querySelector('.tree-chip')?.textContent.includes('ab-')`), 'prefix pre2plus-ab: tree chip ab-');
    check(await evalJs(`document.querySelectorAll('.word-row').length === 19`), 'prefix pre2plus-ab: 19 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'prefix pre2plus-ab: exactly 3 video badges');
    check(await evalJs(`document.body.innerText.includes('1つの語源で、19つの単語が覚えられます。')`), 'prefix pre2plus-ab: closing line present');
    check(await evalJs(`!document.body.innerText.includes('まとめ長編プレイリスト')`), 'prefix pre2plus-ab: no 3級 compilation playlist link (non-3級 pack shows vocab-only card)');
    check(await evalJs(`document.body.innerText.includes('英単語リスト（語源と接頭辞で覚える）')`), 'prefix pre2plus-ab: vocab playlist link present');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'prefix pre2plus-ab: no stars element');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'prefix pre2plus-ab: no grade-label text in UI');
    check(await evalJs(`document.querySelector('[data-act="prefix"][data-arg="pre2plus-ad"]')?.textContent.includes('つぎ：ad-')`), 'prefix pre2plus-ab: next button goes to pre2plus-ad (pre2plus chain)');
    await shot('02d-prefix-pre2plus-ab.png');

    // ---- new prefix word page (abnormal: video word, B1, 1 example) ----
    check((await click(`[data-act="word"][data-arg="pre2plus-ab:abnormal"]`)) === 'clicked', 'click abnormal row (pre2plus video word)');
    await sleep(300);
    check(await evalJs(`document.querySelector('.word-hero .w-en')?.textContent === 'abnormal'`), 'pre2plus word: hero word abnormal');
    check(await evalJs(`document.querySelector('.word-hero .w-ja')?.textContent === '異常な'`), 'pre2plus word: hero meaning 異常な');
    check(await evalJs(`document.querySelector('.word-hero .video-badge')?.textContent === '動画で紹介'`), 'pre2plus word: video badge on hero (video word)');
    check(await evalJs(`document.querySelector('.word-hero .corpus-mark')?.textContent === 'B1'`), 'pre2plus word abnormal: mark level-only (B1)');
    check(await evalJs(`!document.querySelector('.word-hero .grade-stars')`), 'pre2plus word abnormal: no stars element');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'pre2plus word abnormal: no grade-label text in UI');
    check(await evalJs(`document.querySelectorAll('.example').length === 1`), 'pre2plus word: 1 example shown (word.examples)');
    check(await evalJs(`document.body.innerText.includes('We had abnormal weather this winter.')`), 'pre2plus word: own example text present');
    check(await evalJs(`document.body.innerText.includes('normal')`), 'pre2plus word: decomposition names the base normal');
    await shot('03f-word-abnormal.png');
    check((await click(`[data-act="prefix"][data-arg="pre2plus-ab"]`)) === 'clicked', 'pre2plus word: back to pre2plus-ab pack page');
    await sleep(300);

    // ---- pre2plus chain end (pre2plus-photo): no next button ----
    check((await click(`[data-act="prefix"][data-arg="pre2plus-ad"]`)) === 'clicked', 'pre2plus-ab next button goes to pre2plus-ad');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 23`), 'prefix pre2plus-ad: 23 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'prefix pre2plus-ad: exactly 3 video badges');
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before pre2plus-photo');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="pre2plus-photo"]`)) === 'clicked', 'click pre2plus-photo card');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 21`), 'prefix pre2plus-photo: 21 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 2`), 'prefix pre2plus-photo: exactly 2 video badges (2-video prefix)');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'prefix pre2plus-photo: no stars element');
    check(await evalJs(`![...document.querySelectorAll('.btn')].some(b => b.textContent.startsWith('つぎ：'))`), 'prefix pre2plus-photo: no next button (chain end)');

    // ---- new prefix page (grade2-in, 23 words, 3 video badges) ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before grade2-in');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="grade2-in"]`)) === 'clicked', 'click grade2-in card');
    await sleep(300);
    check(await evalJs(`document.querySelector('.tree-chip')?.textContent.includes('in-')`), 'prefix grade2-in: tree chip in-');
    check(await evalJs(`document.querySelectorAll('.word-row').length === 23`), 'prefix grade2-in: 23 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'prefix grade2-in: exactly 3 video badges');
    check(await evalJs(`document.body.innerText.includes('1つの語源で、23つの単語が覚えられます。')`), 'prefix grade2-in: closing line present');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'prefix grade2-in: no stars element');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'prefix grade2-in: no grade-label text in UI');
    check(await evalJs(`document.querySelector('[data-act="prefix"][data-arg="grade2-dia"]')?.textContent.includes('つぎ：dia-')`), 'prefix grade2-in: next button goes to grade2-dia (grade2 chain)');
    await shot('02e-prefix-grade2-in.png');

    // ---- word page (impossible: grade2 video word) ----
    check((await click(`[data-act="word"][data-arg="grade2-in:impossible"]`)) === 'clicked', 'click impossible row (grade2 video word)');
    await sleep(300);
    check(await evalJs(`document.querySelector('.word-hero .w-en')?.textContent === 'impossible'`), 'word impossible: hero word');
    check(await evalJs(`document.querySelector('.word-hero .w-ja')?.textContent === '不可能な'`), 'word impossible: hero meaning');
    check(await evalJs(`document.querySelector('.word-hero .video-badge')?.textContent === '動画で紹介'`), 'word impossible: video badge on hero (video word)');
    check(await evalJs(`document.querySelector('.word-hero img')?.complete && document.querySelector('.word-hero img')?.naturalWidth > 0`), 'word impossible: picto image loads');
    check(await evalJs(`!document.querySelector('.word-hero .grade-stars')`), 'word impossible: no stars element');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'word impossible: no grade-label text in UI');
    await shot('02f-word-impossible.png');

    // ---- grade2-cent (11 words, 1 video badge: centenarian promoted) ----
    check((await click(`[data-act="prefix"][data-arg="grade2-in"]`)) === 'clicked', 'word impossible: back to grade2-in prefix page');
    await sleep(300);
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before grade2-cent');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="grade2-cent"]`)) === 'clicked', 'click grade2-cent card');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 11`), 'prefix grade2-cent: 11 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 1`), 'prefix grade2-cent: exactly 1 video badge (centenarian promoted)');
    check(await evalJs(`document.querySelector('.word-row .w-en')?.textContent === 'centenarian'`), 'prefix grade2-cent: first row is centenarian (video first)');

    // ---- word page (vice president: hyphenated picto name) ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before grade2-vice');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="grade2-vice"]`)) === 'clicked', 'click grade2-vice card');
    await sleep(300);
    check((await click(`[data-act="word"][data-arg="grade2-vice:vice president"]`)) === 'clicked', 'click vice president row (space headword)');
    await sleep(300);
    check(await evalJs(`document.querySelector('.word-hero .w-en')?.textContent === 'vice president'`), 'word vice president: hero word');
    check(await evalJs(`document.querySelector('.word-hero img')?.src.includes('vice-president.png')`), 'word vice president: picto src is hyphenated vice-president.png');
    check(await evalJs(`document.querySelector('.word-hero img')?.complete && document.querySelector('.word-hero img')?.naturalWidth > 0`), 'word vice president: picto image loads');

    // ---- grade2 chain end (grade2-quadri): no next button ----
    check((await click(`[data-act="prefix"][data-arg="grade2-vice"]`)) === 'clicked', 'word vice president: back to grade2-vice prefix page');
    await sleep(300);
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before grade2-quadri');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="grade2-quadri"]`)) === 'clicked', 'click grade2-quadri card');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 22`), 'prefix grade2-quadri: 22 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'prefix grade2-quadri: exactly 3 video badges');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'prefix grade2-quadri: no stars element');
    check(await evalJs(`![...document.querySelectorAll('.btn')].some(b => b.textContent.startsWith('つぎ：'))`), 'prefix grade2-quadri: no next button (chain end)');

    // ---- new prefix page (pre1-ambi, 7 words, 3 video badges) ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before pre1-ambi');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="pre1-ambi"]`)) === 'clicked', 'click pre1-ambi card');
    await sleep(300);
    check(await evalJs(`document.querySelector('.tree-chip')?.textContent.includes('ambi-')`), 'prefix pre1-ambi: tree chip ambi-');
    check(await evalJs(`document.querySelectorAll('.word-row').length === 7`), 'prefix pre1-ambi: 7 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'prefix pre1-ambi: exactly 3 video badges');
    check(await evalJs(`document.body.innerText.includes('1つの語源で、7つの単語が覚えられます。')`), 'prefix pre1-ambi: closing line present');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'prefix pre1-ambi: no stars element');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'prefix pre1-ambi: no grade-label text in UI');
    check(await evalJs(`document.querySelector('[data-act="prefix"][data-arg="pre1-arch"]')?.textContent.includes('つぎ：arch-')`), 'prefix pre1-ambi: next button goes to pre1-arch (pre1 chain)');
    await shot('02g-prefix-pre1-ambi.png');

    // ---- word page (ambiguous: pre1 video word, B2) ----
    check((await click(`[data-act="word"][data-arg="pre1-ambi:ambiguous"]`)) === 'clicked', 'click ambiguous row (pre1 video word)');
    await sleep(300);
    check(await evalJs(`document.querySelector('.word-hero .w-en')?.textContent === 'ambiguous'`), 'word ambiguous: hero word');
    check(await evalJs(`document.querySelector('.word-hero .w-ja')?.textContent === '曖昧な'`), 'word ambiguous: hero meaning');
    check(await evalJs(`document.querySelector('.word-hero .video-badge')?.textContent === '動画で紹介'`), 'word ambiguous: video badge on hero (video word)');
    check(await evalJs(`document.querySelector('.word-hero .corpus-mark')?.textContent === 'B2'`), 'word ambiguous: mark level-only (B2)');
    check(await evalJs(`document.querySelector('.word-hero img')?.complete && document.querySelector('.word-hero img')?.naturalWidth > 0`), 'word ambiguous: picto image loads');
    check(await evalJs(`!document.querySelector('.word-hero .grade-stars')`), 'word ambiguous: no stars element');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'word ambiguous: no grade-label text in UI');
    check(await evalJs(`document.querySelectorAll('.example').length === 1`), 'word ambiguous: 1 example shown (word.examples)');
    check(await evalJs(`document.body.innerText.includes('He gave an ambiguous answer.')`), 'word ambiguous: own example text present');
    await shot('02h-word-ambiguous.png');
    check((await click(`[data-act="prefix"][data-arg="pre1-ambi"]`)) === 'clicked', 'word ambiguous: back to pre1-ambi pack page');
    await sleep(300);

    // ---- word page (Mesolithic: capitalized headword picto) ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before pre1-meso');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="pre1-meso"]`)) === 'clicked', 'click pre1-meso card');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 13`), 'prefix pre1-meso: 13 word rows');
    check((await click(`[data-act="word"][data-arg="pre1-meso:Mesolithic"]`)) === 'clicked', 'click Mesolithic row (capitalized headword)');
    await sleep(300);
    check(await evalJs(`document.querySelector('.word-hero .w-en')?.textContent === 'Mesolithic'`), 'word Mesolithic: hero word');
    check(await evalJs(`document.querySelector('.word-hero img')?.src.includes('Mesolithic.png')`), 'word Mesolithic: picto src keeps the capital (Mesolithic.png)');
    check(await evalJs(`document.querySelector('.word-hero img')?.complete && document.querySelector('.word-hero img')?.naturalWidth > 0`), 'word Mesolithic: picto image loads');
    check(await evalJs(`document.body.innerText.includes('Archaeologists discovered Mesolithic tools near the river.')`), 'word Mesolithic: own example text present');
    check((await click(`[data-act="prefix"][data-arg="pre1-meso"]`)) === 'clicked', 'word Mesolithic: back to pre1-meso pack page');
    await sleep(300);

    // ---- pre1 chain end (pre1-bio): no next button ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before pre1-bio');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="pre1-bio"]`)) === 'clicked', 'click pre1-bio card');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 22`), 'prefix pre1-bio: 22 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'prefix pre1-bio: exactly 3 video badges');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'prefix pre1-bio: no stars element');
    check(await evalJs(`![...document.querySelectorAll('.btn')].some(b => b.textContent.startsWith('つぎ：'))`), 'prefix pre1-bio: no next button (chain end)');

    // ---- word page (coworker: pre2 video word, 1 example) ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="pre2-co"]`)) === 'clicked', 'click pre2-co card');
    await sleep(300);
    check((await click(`[data-act="word"][data-arg="pre2-co:coworker"]`)) === 'clicked', 'click coworker row');
    await sleep(300);
    check(await evalJs(`document.querySelector('.word-hero .w-en')?.textContent === 'coworker'`), 'word: hero word');
    check(await evalJs(`document.querySelector('.word-hero .w-ja')?.textContent === '同僚'`), 'word: hero meaning');
    check(await evalJs(`document.querySelector('.word-hero .video-badge')?.textContent === '動画で紹介'`), 'word: video badge on hero (video word)');
    check(await evalJs(`!document.querySelector('.word-hero .corpus-mark')`), 'word coworker: no corpus mark (in neither list)');
    check(await evalJs(`!document.querySelector('.word-hero .grade-stars')`), 'word coworker: no stars element');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'word coworker: no grade-label text in UI');
    check(await evalJs(`document.querySelectorAll('.example').length === 1`), 'word: 1 example shown (word.examples)');
    check(await evalJs(`document.body.innerText.includes('A friendly coworker covered my shift.')`), 'word: own example text present');
    check(await evalJs(`!document.body.innerText.includes('この単語の例文です')`), 'word: old own-example tag gone');
    // speak button must not throw (headless has no voices; call must be safe)
    check((await click(`[data-act="speak"]`)) === 'clicked', 'word: speak button clickable');
    await sleep(300);
    check(await evalJs(`!document.body.innerText.includes('ドパガキ')`), 'word: no banned word');
    await shot('03-word-coworker.png');

    // ---- toggle learned ----
    check((await click(`[data-act="toggle-learned"]`)) === 'clicked', 'click learned toggle');
    await sleep(200);
    check(await evalJs(`JSON.parse(localStorage.getItem('pictorary.learned.v1') || '{}').coworker === true`), 'learned saved to localStorage');
    check(await evalJs(`document.body.innerText.includes('覚えた ✓')`), 'learned button shows ✓');

    // ---- added word page (cooperate: no badge, 1 example) ----
    check((await click(`[data-act="prefix"][data-arg="pre2-co"]`)) === 'clicked', 'back to prefix page');
    await sleep(300);
    check((await click(`[data-act="word"][data-arg="pre2-co:cooperate"]`)) === 'clicked', 'click cooperate row (added word)');
    await sleep(300);
    check(await evalJs(`document.querySelector('.word-hero .w-en')?.textContent === 'cooperate'`), 'added word: hero word');
    check(await evalJs(`!document.querySelector('.word-hero .video-badge')`), 'added word: no video badge');
    check(await evalJs(`document.querySelector('.word-hero .corpus-mark')?.textContent === 'B2'`), 'added word cooperate: corpus mark level-only (B2)');
    check(await evalJs(`document.querySelectorAll('.example').length === 1`), 'added word: 1 example shown');
    check(await evalJs(`document.body.innerText.includes('We need to cooperate to finish the project.')`), 'added word: own example text present');
    await shot('03b-word-cooperate.png');

    // ---- word page (international: freq + level both) ----
    check((await click(`[data-act="prefix"][data-arg="pre2-co"]`)) === 'clicked', 'back to pre2-co prefix page');
    await sleep(300);
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before inter');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="inter"]`)) === 'clicked', 'open inter prefix page');
    await sleep(300);
    check((await click(`[data-act="word"][data-arg="inter:international"]`)) === 'clicked', 'click international row (freq + level)');
    await sleep(300);
    check(await evalJs(`document.querySelector('.word-hero .w-en')?.textContent === 'international'`), 'both-mark word: hero word');
    check(await evalJs(`document.querySelector('.word-hero .corpus-mark')?.textContent === '頻度 高 · A2'`), 'both-mark word international: mark 頻度 高 · A2');
    check(await evalJs(`!document.querySelector('.word-hero .grade-stars')`), 'both-mark word international: no stars element');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'word international: no grade-label text in UI');
    await shot('03c-word-international.png');
    check((await click(`[data-act="prefix"][data-arg="inter"]`)) === 'clicked', 'back to inter prefix page');
    await sleep(300);
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home from inter prefix page');
    await sleep(300);

    // ---- back to prefix, start quiz ----
    check((await click(`[data-act="prefix"][data-arg="pre2-co"]`)) === 'clicked', 'back to prefix page');
    await sleep(300);
    check((await click(`[data-act="quiz"][data-arg="pre2-co"]`)) === 'clicked', 'start quiz');
    await sleep(300);
    check(await evalJs(`document.body.innerText.includes('のクイズ 1/6')`), 'quiz: question 1/6 shown');
    check(await evalJs(`document.querySelector('.progress-line')?.textContent.includes('のクイズ 1/6') && !/[★☆]/.test(document.querySelector('.progress-line')?.textContent || '')`), 'quiz: progress line has no stars');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'quiz: no grade-label text in UI');
    check(await evalJs(`document.querySelectorAll('.choice').length === 4`), 'quiz: 4 choices');
    await shot('04-quiz-q1.png');

    // ---- answer 6 questions: 1 wrong, 5 right ----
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
    check(await evalJs(`document.querySelector('h2')?.textContent === 'co-/con-のクイズ結果'`), 'quiz result: heading has no stars');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'quiz result: no grade-label text in UI');
    check(await evalJs(`JSON.parse(localStorage.getItem('pictorary.quiz.v1') || '{}')['pre2-co'] === 5`), 'quiz best 5 saved');
    check(await evalJs(`document.body.innerText.includes('最高記録を更新しました')`), 'quiz result: new-best message');
    check(await evalJs(`document.body.innerText.includes('新しく「覚えた」になった単語')`), 'quiz result: newly-learned words listed');
    await shot('05-quiz-result.png');

    // ---- persistence across reload ----
    // learned = coworker (toggle) + 5 correct answers, minus coworker if
    // it was sampled and answered correctly (already learned) = 5 or 6.
    await send('Page.navigate', { url: BASE });
    await sleep(1200);
    const learnedN = await evalJs(`Object.keys(JSON.parse(localStorage.getItem('pictorary.learned.v1') || '{}')).length`);
    check(learnedN === 5 || learnedN === 6, `reload: learned count persisted (${learnedN}, expected 5 or 6)`);
    check(await evalJs(`document.body.innerText.includes('覚えた単語 ${learnedN}/2028')`), 'reload: home shows persisted count');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre2-co')?.textContent.includes('クイズ最高 5/6')`), 'reload: quiz best persisted on card');

    // ---- settings: export/import ----
    check((await click(`[data-act="settings"]`)) === 'clicked', 'open settings');
    await sleep(300);
    check(await evalJs(`!!document.querySelector('#import-file')`), 'settings: import input present');
    check(await evalJs(`document.body.innerText.includes('2028語')`), 'settings: dynamic word count');
    check(await evalJs(`document.body.innerText.includes('CEFR-J Wordlist v1.5')`), 'settings: corpus sources shown');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'settings: no grade-label text in UI');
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
    check((await click(`[data-act="prefix"][data-arg="pre2-uni"]`)) === 'clicked', 'mobile: open pre2-uni prefix');
    await sleep(300);
    check(await evalJs(`document.documentElement.scrollWidth <= 391`), 'mobile prefix page (23 rows): no horizontal overflow');
    await shot('08-prefix-mobile.png');
    check((await click(`[data-act="word"][data-arg="pre2-uni:uniform"]`)) === 'clicked', 'mobile: open a word page');
    await sleep(300);
    check(await evalJs(`document.documentElement.scrollWidth <= 391`), 'mobile word page: no horizontal overflow');
    check(await evalJs(`document.querySelector('.word-hero .corpus-mark')?.textContent === '頻度 中 · A2'`), 'mobile word uniform: mark 頻度 中 · A2');
    check(await evalJs(`!document.querySelector('.word-hero .grade-stars')`), 'mobile word uniform: no stars element');
    check(await evalJs(`!/(英検|3級|準2級)/.test(document.body.innerText)`), 'mobile word page: no grade-label text in UI');
    await shot('09-word-mobile.png');
    check((await click(`[data-act="prefix"][data-arg="pre2-uni"]`)) === 'clicked', 'mobile: back to pre2-uni prefix page');
    await sleep(300);
    check((await click(`[data-act="home"]`)) === 'clicked', 'mobile: back home');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="suf-ful"]`)) === 'clicked', 'mobile: open suf-ful suffix page');
    await sleep(300);
    check(await evalJs(`document.documentElement.scrollWidth <= 391`), 'mobile suffix page (22 rows): no horizontal overflow');
    check(await evalJs(`document.querySelectorAll('.word-row').length === 22`), 'mobile suffix page: 22 word rows');
    await shot('10-suffix-mobile.png');
    check((await click(`[data-act="home"]`)) === 'clicked', 'mobile: back home from suf-ful');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="suf-ive"]`)) === 'clicked', 'mobile: open suf-ive suffix page');
    await sleep(300);
    check(await evalJs(`document.documentElement.scrollWidth <= 391`), 'mobile new suffix page (23 rows): no horizontal overflow');
    check(await evalJs(`document.querySelectorAll('.word-row').length === 23`), 'mobile new suffix page: 23 word rows');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'mobile new suffix page: no stars element');
    await shot('10b-suffix-ive-mobile.png');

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
