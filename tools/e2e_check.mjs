#!/usr/bin/env node
/* Pictorary v1.5.0 — headless-Chromium E2E check via CDP (pure Node, no deps).
 *
 * v1.8.0: 18 new 2級 prefix packs (Batch 4) — home now has
 * 87 cards (65 prefix + 22 suffix), 1619 words total, plus the
 * grade2-in -> ... -> grade2-quadri chain and the quadri chain end.
 * v1.18.0: 39 new Batch 8 packs (roots series + Batch 1 prefixes +
 * root Shorts: vis -> ... -> port, port is the new chain end) — home
 * now has 203 cards (191 packs: 139 prefix + 52 suffix, + 12 root
 * cards), 3644 words total. The Eiken tab now filters by word-level
 * `grades` tags (3級 490 / 準2級 956 / 準2級プラス 542 / 2級 607 /
 * 準1級 880 / 1級 309 / 級未確認 0 words; multi-grade words count in
 * each tag). socio stays a chain end (its own chain).
 * v1.17.0: 15 new 1級 prefix packs (Batch 7) — home now has
 * 164 cards (152 packs: 100 prefix + 52 suffix, + 12 root cards),
 * 2925 words total. inter/pro/cent are merged packs (33/29/31 words,
 * 6/6/4 video badges); old ids pre2-inter/pre2-pro/grade2-cent
 * resolve to them (LEGACY_PACK_IDS). The Eiken tab now filters by
 * word-level `grades` tags (3級 378 / 準2級 687 / 準2級プラス 542 /
 * 2級 500 / 準1級 537 / 1級 309 / 級未確認 0 words). Chain relinks:
 * pre2-with -> pre2-micro, pre2-post -> pre2-semi,
 * grade2-step -> grade2-deca. New g1 chain: astro -> ... -> socio,
 * with the socio chain end.
 * v1.12.0: 30 new Batch 6 suffix packs — home now has
 * 140 cards (88 prefix + 52 suffix) + 12 root cards = 152
 * .prefix-card, 2644 words total, plus the suf-ship ->
 * pre2plus-age chain link and the pre1-wise chain end.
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
 * Flow: home (203 cards: 191 packs: 139 prefix + 52 suffix, + 12 root
 * cards, 3644 words) -> Eiken tabs (word-level grades: 3級 490,
 * 準2級 956, 準2級プラス 542, 2級 607, 準1級 880, 1級 309, 級未確認 0)
 * -> prefix page pre2-co (23 rows, 3 video badges, vocab-only video card)
 * + pre2-en (22 rows, 2 video badges) + inter (33 rows, 6 video badges,
 * merged pack, 3級 video card has both playlists) + cent (31 rows,
 * 4 video badges, merged pack, centenarian is the g2 video word)
 * -> suffix page suf-ful (22 rows, 3 video badges) -> word page
 * (video word + added word, word.examples) -> new suffix page suf-ive
 * (23 rows, 3 video badges, next suf-ity) -> word page electricity
 * (video word, promoted from added) -> suffix page suf-ship (chain link
 * to pre2plus-age, no longer the chain end) -> new suffix page
 * pre2plus-ian (22 rows, 3 video badges, next pre2plus-ure) -> word page
 * historian (video word, promoted from added) -> suffix page grade2-tion
 * (23 rows, 3 video badges, next grade2-able) -> suffix page pre1-wise
 * (22 rows, 3 video badges, chain end, no next button) -> new prefix
 * page pre2plus-ab (19 rows, 3 video badges, next pre2plus-ad) -> word
 * page abnormal (video word, B1) -> prefix page pre2plus-photo (21 rows,
 * prefix page pre2plus-photo (21 rows, 2 video badges, chain end,
 * no next button) -> new prefix page grade2-in (23 rows, 3 video
 * badges, next grade2-dia) -> word page impossible (video word) ->
 * merged prefix page cent (31 rows, 4 video badges: century/
 * centimeter/percent + centenarian, the g2 video word) -> word page
 * vice president (hyphenated picto vice-president.png) -> prefix
 * page grade2-quadri (22 rows, 3 video badges, chain end, no next
 * button) -> new prefix page pre1-ambi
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
    check(await evalJs(`document.querySelectorAll('.prefix-card').length === 203`), 'home: 203 cards (191 packs: 139 prefix + 52 suffix, + 12 root cards)');
    check(await evalJs(`document.querySelectorAll('.p-thumb').length === 203`), 'home: 203 thumbnails');
    check(await evalJs(`[...document.querySelectorAll('.p-thumb')].every(i => i.complete && i.naturalWidth > 0)`), 'home: all thumbnails loaded');
    check(await evalJs(`[...document.querySelectorAll('h2')].map(h => h.textContent).filter(t => t === '接頭辞' || t === '語根' || t === '接尾辞').join(',') === '接頭辞,語根,接尾辞'`), 'home: 接頭辞 + 語根 + 接尾辞 sections');
    check(await evalJs(`document.querySelectorAll('.grade-heading').length === 0`), 'home: no grade headings (star removal)');
    check(await evalJs(`document.querySelectorAll('.p-stars').length === 0`), 'home: no card stars');
    check(await evalJs(`document.querySelectorAll('.grade-stars').length === 0`), 'home: no grade-stars elements');
    check(await evalJs(`!/[★☆]/.test(document.body.innerText)`), 'home: no star characters in text');
    check(await evalJs(`!document.body.innerText.includes('★は難易度です')`), 'home: star legend gone');
    check(await evalJs(`document.querySelectorAll('h2').length === 3`), 'home: exactly 3 section headings (接頭辞 / 語根 / 接尾辞)');
    check(await evalJs(`document.querySelectorAll('[data-act="filter-eiken"]').length === 8`), 'home: 英検 filter tabs present (v1.13.0: all + 3級/準2級/準2級プラス/2級/準1級/1級/級未確認)');
    check(await evalJs(`document.title === 'Pictorary — ピクトグラムで覚える単語帳'`), 'home: title has no grade label');
    check(await evalJs(`document.getElementById('footer-count')?.textContent.includes('接頭辞139つ・接尾辞52つ／3644語')`), 'home: footer count, no grade label');
    check(await evalJs(`document.body.innerText.includes('今日の3分をはじめる')`), 'home: start button present');
    check(await evalJs(`document.body.innerText.includes('覚えた単語 0/3644')`), 'home: progress 0/3644 initially');
    check(await evalJs(`document.body.innerText.includes('覚えた 0/33')`), 'home: inter card count 0/33 (merged pack)');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pro')?.textContent.includes('覚えた 0/29')`), 'home: pro card count 0/29 (merged pack)');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'cent')?.textContent.includes('覚えた 0/31')`), 'home: cent card count 0/31 (merged pack)');
    check(await evalJs(`![...document.querySelectorAll('.prefix-card')].some(c => ['pre2-inter', 'pre2-pro', 'grade2-cent'].includes(c.dataset.arg))`), 'home: old pack ids have no cards (merged away)');
    check(await evalJs(`packById('pre2-inter')?.id === 'inter' && packById('pre2-pro')?.id === 'pro' && packById('grade2-cent')?.id === 'cent'`), 'compat: old pack ids resolve to the merged packs');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre2-co')?.textContent.includes('覚えた 0/23')`), 'home: pre2-co card count 0/23');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre2-with')?.textContent.includes('覚えた 0/12')`), 'home: pre2-with card count 0/12 (v1.9.0 top-up: 5 -> 12)');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre2plus-ab')?.textContent.includes('覚えた 0/19')`), 'home: pre2plus-ab card count 0/19');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre2plus-photo')?.textContent.includes('覚えた 0/21')`), 'home: pre2plus-photo card count 0/21');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'grade2-in')?.textContent.includes('覚えた 0/23')`), 'home: grade2-in card count 0/23');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'grade2-quadri')?.textContent.includes('覚えた 0/22')`), 'home: grade2-quadri card count 0/22');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre1-ambi')?.textContent.includes('覚えた 0/7')`), 'home: pre1-ambi card count 0/7');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre1-mega')?.textContent.includes('覚えた 0/23')`), 'home: pre1-mega card count 0/23');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre1-bio')?.textContent.includes('覚えた 0/22')`), 'home: pre1-bio card count 0/22');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'astro')?.textContent.includes('覚えた 0/22')`), 'home: astro card count 0/22 (Batch 7)');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'socio')?.textContent.includes('覚えた 0/22')`), 'home: socio card count 0/22 (Batch 7)');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'vis')?.textContent.includes('覚えた 0/14')`), 'home: vis card count 0/14 (Batch 8 chain start)');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'spect')?.textContent.includes('覚えた 0/17')`), 'home: spect card count 0/17 (Batch 8)');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'port')?.textContent.includes('覚えた 0/19')`), 'home: port card count 0/19 (Batch 8 chain end)');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'suf-ful')?.textContent.includes('覚えた 0/22')`), 'home: suf-ful card count 0/22');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'suf-ive')?.textContent.includes('覚えた 0/23')`), 'home: suf-ive card count 0/23');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'suf-ship')?.textContent.includes('覚えた 0/23')`), 'home: suf-ship card count 0/23');
    check((await evalJs(`document.getElementById('footer-count')?.textContent.includes('2925語')`)) === false, 'home: footer count no longer 2925');
    check(await evalJs(`document.getElementById('footer-count')?.textContent.includes('3644語')`), 'home: footer count 3644');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre2plus-age')?.textContent.includes('覚えた 0/20')`), 'home: pre2plus-age card count 0/20');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre2plus-ian')?.textContent.includes('覚えた 0/22')`), 'home: pre2plus-ian card count 0/22');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'grade2-tion')?.textContent.includes('覚えた 0/23')`), 'home: grade2-tion card count 0/23');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre1-wise')?.textContent.includes('覚えた 0/22')`), 'home: pre1-wise card count 0/22');
    // ---- Eiken tabs: word-level grades (v1.16.0) ----
    // Clicking a grade tab lists only words carrying that grade tag.
    // Counts are per-tag totals (multi-grade words count in each tag).
    const eikenCount = async (tab, expected) => {
      const clicked = await click(`[data-act="filter-eiken"][data-arg="${tab}"]`);
      await sleep(300);
      return clicked === 'clicked'
        && (await evalJs(`document.body.innerText.includes('${expected}語見つかりました')`));
    };
    check(await eikenCount('g3', 490), 'eiken tab 3級: 490 words');
    check(await eikenCount('pre2', 956), 'eiken tab 準2級: 956 words');
    check(await eikenCount('pre2plus', 542), 'eiken tab 準2級プラス: 542 words');
    check(await eikenCount('g2', 607), 'eiken tab 2級: 607 words');
    check(await eikenCount('pre1', 880), 'eiken tab 準1級: 880 words');
    check(await eikenCount('g1', 309), 'eiken tab 1級: 309 words');
    check(await evalJs(`!!document.querySelector('[data-act="word"][data-arg="astro:astronomy"]')`), 'eiken tab 1級: astronomy listed (promoted video word)');
    check((await click(`[data-act="filter-eiken"][data-arg="unknown"]`)) === 'clicked', 'eiken tab 級未確認: click');
    await sleep(300);
    check(await evalJs(`document.body.innerText.includes('条件に合う単語が見つかりませんでした。')`), 'eiken tab 級未確認: no untagged words (0)');
    // A multi-grade word appears under each of its tags: interact
    // (grades g3 + pre2) shows in both the 3級 and 準2級 results.
    check((await click(`[data-act="filter-eiken"][data-arg="g3"]`)) === 'clicked', 'eiken tab 3級 again: click');
    await sleep(300);
    check(await evalJs(`!!document.querySelector('[data-act="word"][data-arg="inter:interact"]')`), 'eiken tab 3級: interact listed (multi-grade word)');
    check((await click(`[data-act="filter-eiken"][data-arg="pre2"]`)) === 'clicked', 'eiken tab 準2級 again: click');
    await sleep(300);
    check(await evalJs(`!!document.querySelector('[data-act="word"][data-arg="inter:interact"]')`), 'eiken tab 準2級: interact listed (multi-grade word)');
    check((await click(`[data-act="filter-reset"]`)) === 'clicked', 'filter reset: back to pack list');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.prefix-card').length === 203`), 'filter reset: 203 cards again');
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
    check(await evalJs(`document.querySelectorAll('.word-row').length === 33`), 'prefix inter: 33 word rows (merged)');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 6`), 'prefix inter: exactly 6 video badges (merged)');
    check(await evalJs(`[...document.querySelectorAll('.word-row')].find(r => r.dataset.arg === 'inter:interpret')?.querySelector('.video-badge') != null`), 'prefix inter: interpret row has a video badge (pre2 video word)');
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

    // ---- suffix chain link (suf-ship -> pre2plus-age, v1.12.0) ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before suf-ship');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="suf-ship"]`)) === 'clicked', 'click suf-ship card');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 23`), 'suffix suf-ship: 23 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'suffix suf-ship: exactly 3 video badges');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'suffix suf-ship: no stars element');
    check(await evalJs(`document.querySelector('[data-act="prefix"][data-arg="pre2plus-age"]')?.textContent.includes('つぎ：-age')`), 'suffix suf-ship: next button goes to pre2plus-age (Batch 6 chain link)');

    // ---- new Batch 6 suffix page (pre2plus-ian, 22 words, 3 video badges) ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before pre2plus-ian');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="pre2plus-ian"]`)) === 'clicked', 'click pre2plus-ian card');
    await sleep(300);
    check(await evalJs(`document.querySelector('.tree-chip')?.textContent.includes('-ian')`), 'suffix pre2plus-ian: tree chip -ian');
    check(await evalJs(`document.querySelectorAll('.word-row').length === 22`), 'suffix pre2plus-ian: 22 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'suffix pre2plus-ian: exactly 3 video badges');
    check(await evalJs(`!document.querySelector('[data-act="word"][data-arg="pre2plus-ian:librarian"]')`), 'suffix pre2plus-ian: dropped librarian row is gone');
    check(await evalJs(`!document.querySelector('[data-act="word"][data-arg="pre2plus-ian:vegetarian"]')`), 'suffix pre2plus-ian: dropped vegetarian row is gone');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'suffix pre2plus-ian: no stars element');
    check(await evalJs(`document.querySelector('[data-act="prefix"][data-arg="pre2plus-ure"]')?.textContent.includes('つぎ：-ure')`), 'suffix pre2plus-ian: next button goes to pre2plus-ure (Batch 6 chain)');
    check((await click(`[data-act="word"][data-arg="pre2plus-ian:historian"]`)) === 'clicked', 'click historian row (promoted video word)');
    await sleep(300);
    check(await evalJs(`document.querySelector('.word-hero .w-en')?.textContent === 'historian'`), 'suffix word: hero word historian');
    await shot('03f-word-historian.png');
    check((await click(`[data-act="prefix"][data-arg="pre2plus-ian"]`)) === 'clicked', 'suffix word: back to pre2plus-ian pack page');
    await sleep(300);

    // ---- new Batch 6 suffix page (grade2-tion, 23 words, 3 video badges) ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before grade2-tion');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="grade2-tion"]`)) === 'clicked', 'click grade2-tion card');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 23`), 'suffix grade2-tion: 23 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'suffix grade2-tion: exactly 3 video badges');
    check(await evalJs(`document.querySelector('.word-row .w-en')?.textContent === 'education'`), 'suffix grade2-tion: first row is education (fixed video word)');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'suffix grade2-tion: no stars element');
    check(await evalJs(`document.querySelector('[data-act="prefix"][data-arg="grade2-able"]')?.textContent.includes('つぎ：-able')`), 'suffix grade2-tion: next button goes to grade2-able (Batch 6 chain)');

    // ---- suffix chain end (pre1-wise): no next button ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before pre1-wise');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="pre1-wise"]`)) === 'clicked', 'click pre1-wise card');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 22`), 'suffix pre1-wise: 22 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'suffix pre1-wise: exactly 3 video badges');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'suffix pre1-wise: no stars element');
    check(await evalJs(`![...document.querySelectorAll('.btn')].some(b => b.textContent.startsWith('つぎ：'))`), 'suffix pre1-wise: no next button (chain end)');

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

    // ---- cent (merged pack: 31 words, 4 video badges) ----
    // The old grade2-cent card is gone; its words live in cent.
    // century/centimeter/percent are the 3級 video words, centenarian
    // the 2級 video word. Old URL grade2-cent must still open it.
    check((await click(`[data-act="prefix"][data-arg="grade2-in"]`)) === 'clicked', 'word impossible: back to grade2-in prefix page');
    await sleep(300);
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before cent');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="cent"]`)) === 'clicked', 'click cent card');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 31`), 'prefix cent: 31 word rows (merged)');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 4`), 'prefix cent: exactly 4 video badges');
    check(await evalJs(`document.querySelector('.word-row .w-en')?.textContent === 'century'`), 'prefix cent: first row is century (video first)');
    check(await evalJs(`[...document.querySelectorAll('.word-row')].find(r => r.dataset.arg === 'cent:centenarian')?.querySelector('.video-badge') != null`), 'prefix cent: centenarian row has a video badge (g2 video word)');
    // The app has no URL-based pack routing (History API + in-memory
    // route state), so an old id reaches the pack through go()/packById:
    // simulate a saved deep link calling go() with the old id.
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before old-id cent');
    await sleep(300);
    await evalJs(`go({name:'prefix', prefixId:'grade2-cent'})`);
    await sleep(500);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 31`), 'compat: old id grade2-cent opens the merged cent pack (31 rows)');
    await evalJs(`go({name:'prefix', prefixId:'pre2-inter'})`);
    await sleep(500);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 33`), 'compat: old id pre2-inter opens the merged inter pack (33 rows)');
    await evalJs(`go({name:'prefix', prefixId:'pre2-pro'})`);
    await sleep(500);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 29`), 'compat: old id pre2-pro opens the merged pro pack (29 rows)');
    // ---- chain relinks (v1.16.0): pre2-with -> pre2-micro,
    // pre2-post -> pre2-semi, grade2-step -> grade2-deca ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before relink checks');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="pre2-with"]`)) === 'clicked', 'click pre2-with card');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="pre2-micro"]`)) === 'clicked', 'pre2-with next goes to pre2-micro');
    await sleep(300);
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before pre2-post');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="pre2-post"]`)) === 'clicked', 'click pre2-post card');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="pre2-semi"]`)) === 'clicked', 'pre2-post next goes to pre2-semi');
    await sleep(300);
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before grade2-step');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="grade2-step"]`)) === 'clicked', 'click grade2-step card');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="grade2-deca"]`)) === 'clicked', 'grade2-step next goes to grade2-deca');
    await sleep(300);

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

    // ---- g1 chain end (socio): no next button ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before socio');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="socio"]`)) === 'clicked', 'click socio card');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 22`), 'prefix socio: 22 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'prefix socio: exactly 3 video badges');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'prefix socio: no stars element');
    check(await evalJs(`![...document.querySelectorAll('.btn')].some(b => b.textContent.startsWith('つぎ：'))`), 'prefix socio: no next button (chain end)');
    // ---- Batch 8 chain end (port): no next button ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before port');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="port"]`)) === 'clicked', 'click port card');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 19`), 'prefix port: 19 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'prefix port: exactly 3 video badges');
    check(await evalJs(`!document.querySelector('.grade-stars')`), 'prefix port: no stars element');
    check(await evalJs(`![...document.querySelectorAll('.btn')].some(b => b.textContent.startsWith('つぎ：'))`), 'prefix port: no next button (Batch 8 chain end)');
    // ---- Batch 8 chain start (vis): next phon ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before vis');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="vis"]`)) === 'clicked', 'click vis card');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 14`), 'prefix vis: 14 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'prefix vis: exactly 3 video badges');
    check(await evalJs(`[...document.querySelectorAll('.btn')].some(b => b.textContent.startsWith('つぎ：phon-'))`), 'prefix vis: next button to phon-');
    // ---- g1 chain start (astro): next back ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'back home before astro');
    await sleep(300);
    check((await click(`[data-act="prefix"][data-arg="astro"]`)) === 'clicked', 'click astro card');
    await sleep(300);
    check(await evalJs(`document.querySelectorAll('.word-row').length === 22`), 'prefix astro: 22 word rows');
    check(await evalJs(`document.querySelectorAll('.video-badge').length === 3`), 'prefix astro: exactly 3 video badges');
    check(await evalJs(`[...document.querySelectorAll('.btn')].some(b => b.textContent.startsWith('つぎ：back-'))`), 'prefix astro: next button to back-');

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
    check(await evalJs(`document.body.innerText.includes('覚えた単語 ${learnedN}/3644')`), 'reload: home shows persisted count');
    check(await evalJs(`[...document.querySelectorAll('.prefix-card')].find(c => c.dataset.arg === 'pre2-co')?.textContent.includes('クイズ最高 5/6')`), 'reload: quiz best persisted on card');

    // ---- settings: export/import ----
    check((await click(`[data-act="settings"]`)) === 'clicked', 'open settings');
    await sleep(300);
    check(await evalJs(`!!document.querySelector('#import-file')`), 'settings: import input present');
    check(await evalJs(`document.body.innerText.includes('3644語')`), 'settings: dynamic word count');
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
