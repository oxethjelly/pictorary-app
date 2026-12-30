#!/usr/bin/env node
/* Pictorary v1.22.0 — フラッシュカードモードの E2E チェック（CDP、依存なし）。
 *
 * Usage:  python3 -m http.server 8000  (in the app dir, separate shell)
 *         node tools/e2e_flashcard_v1.22.0.mjs [http://localhost:8000/]
 * Screenshots -> tools/e2e-shots/flash-*.png ; exits non-zero on any failure.
 *
 * Flow: home (flash-home button) -> flip -> 覚えた -> まだ -> deck 30枚
 * を回し切る -> 結果画面（覚えた 29 / まだ 1） -> 「まだ」だけもう一度
 * （2周目、1枚） -> 結果（覚えた 1 / まだ 0、全部覚えた） -> ホーム
 * （覚えた単語 30/3644） -> リロードしても 30/3644 のまま（永続化） ->
 * パックページ pre2-co（フラッシュカード／まだの単語だけ） -> パックの
 * フラッシュカード（23枚） -> パックへ戻る -> まだの単語だけ（未習得数
 * と一致） -> 設定（バージョン v1.22.0） -> モバイル 390px 幅ではみ出しなし。
 * Console errors fail the run.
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
    '--user-data-dir=/tmp/pictorary-flash-chrome-profile',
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
    const waitFor = async (expr, label, timeoutMs = 15000) => {
      const t0 = Date.now();
      while (Date.now() - t0 < timeoutMs) {
        if (await evalJs(expr)) return true;
        await sleep(300);
      }
      check(false, `timeout waiting for ${label}`);
      return false;
    };

    await send('Runtime.enable');
    await send('Page.enable');
    await send('Log.enable');
    await send('Network.enable');
    await send('Network.setCacheDisabled', { cacheDisabled: true });
    await send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 900, deviceScaleFactor: 1, mobile: false });
    await send('Page.navigate', { url: BASE });
    await waitFor(`document.querySelectorAll('.prefix-card').length === 203`, 'app boot (203 cards)');
    await evalJs(`localStorage.clear()`);
    await send('Page.navigate', { url: BASE });
    await waitFor(`document.querySelectorAll('.prefix-card').length === 203`, 'app boot after clear');

    // ---- home: entry button ----
    check(await evalJs(`!!document.querySelector('[data-act="flash-home"]')`), 'home: flash-home button present');
    check(await evalJs(`document.querySelector('[data-act="flash-home"]')?.textContent === 'フラッシュカード：まだの単語から30語'`), 'home: flash-home label exact');
    check((await click(`[data-act="flash-home"]`)) === 'clicked', 'home: click flash-home');
    await sleep(400);

    // ---- card 1: front, flip, back content ----
    check(await evalJs(`document.body.innerText.includes('1枚目／30枚・覚えた 0')`), 'flash: progress 1枚目／30枚・覚えた 0');
    check(await evalJs(`!!document.querySelector('.flash-flip')`), 'flash: card present');
    check(await evalJs(`document.querySelector('.flash-front img')?.complete && document.querySelector('.flash-front img')?.naturalWidth > 0`), 'flash: front picto loads');
    check(await evalJs(`document.querySelector('.flash-actions')?.classList.contains('flash-hidden')`), 'flash: learned/again buttons hidden before flip');
    check(await evalJs(`!/[★☆]/.test(document.body.innerText)`), 'flash: no star characters');
    check(await evalJs(`!document.body.innerText.includes('動画')`), 'flash: no video text on card screen');
    // Back content must match the data for the shown word (meaning + parts + 1 example).
    check(await evalJs(`(() => {
      const w = document.querySelector('.flash-word')?.textContent;
      if (!w) return false;
      const entry = DATA.prefixes.concat(DATA.suffixes || []).flatMap(p => p.words).find(x => x.word === w);
      if (!entry) return false;
      const m = document.querySelector('.flash-meaning')?.textContent;
      if (m !== entry.meaning) return false;
      const parts = document.querySelector('.flash-parts');
      if ((entry.parts || []).length > 0 && !parts) return false;
      if ((entry.parts || []).length > 0 && !parts.textContent.includes(entry.parts[0].t)) return false;
      const ex = document.querySelector('.flash-example');
      if ((entry.examples || []).length > 0 && !ex) return false;
      if ((entry.examples || []).length > 0 && !ex.textContent.includes(entry.examples[0].en)) return false;
      return true;
    })()`), 'flash: back (meaning + parts + 1 example) matches data for the shown word');
    check(await evalJs(`getComputedStyle(document.querySelector('.flash-word')).fontSize === getComputedStyle(document.querySelector('.flash-meaning')).fontSize`), 'flash: front word and back meaning same font size');
    check(await evalJs(`getComputedStyle(document.querySelector('.flash-face')).transitionDuration === '0.35s'`), 'flash: gentle flip transition 0.35s');
    await shot('flash-01-front.png');
    check((await click(`.flash-flip`)) === 'clicked', 'flash: tap card to flip');
    await sleep(450);
    check(await evalJs(`document.querySelector('.flash-flip')?.classList.contains('is-flipped')`), 'flash: card is flipped after tap');
    check(await evalJs(`!document.querySelector('.flash-actions')?.classList.contains('flash-hidden')`), 'flash: learned/again buttons visible after flip');
    await shot('flash-02-back.png');

    // ---- card 1: 覚えた ----
    check((await click(`[data-act="flash-learned"]`)) === 'clicked', 'flash: click 覚えた');
    await sleep(300);
    check(await evalJs(`document.body.innerText.includes('2枚目／30枚・覚えた 1')`), 'flash: progress 2枚目／30枚・覚えた 1');
    check(await evalJs(`Object.keys(JSON.parse(localStorage.getItem('pictorary.learned.v1') || '{}')).length === 1`), 'flash: 1 word saved as learned');

    // ---- card 2: まだ ----
    check((await click(`.flash-flip`)) === 'clicked', 'flash: flip card 2');
    await sleep(450);
    check((await click(`[data-act="flash-again"]`)) === 'clicked', 'flash: click まだ');
    await sleep(300);
    check(await evalJs(`document.body.innerText.includes('3枚目／30枚・覚えた 1')`), 'flash: progress 3枚目／30枚・覚えた 1 (まだ does not count as learned)');
    check(await evalJs(`Object.keys(JSON.parse(localStorage.getItem('pictorary.learned.v1') || '{}')).length === 1`), 'flash: learned still 1 after まだ');

    // ---- cards 3..30: 覚えた ----
    for (let i = 0; i < 28; i++) {
      await click(`.flash-flip`);
      await sleep(120);
      await click(`[data-act="flash-learned"]`);
      await sleep(120);
    }
    check(await evalJs(`document.body.innerText.includes('フラッシュカードの結果')`), 'flash: result screen after 30 cards');
    check(await evalJs(`document.body.innerText.includes('覚えた 29 / まだ 1')`), 'flash: result 覚えた 29 / まだ 1');
    check(await evalJs(`!!document.querySelector('[data-act="flash-retry"]')`), 'flash: retry button present (まだ remains)');
    check(await evalJs(`document.querySelector('[data-act="flash-retry"]')?.textContent === '「まだ」の単語だけもう一度'`), 'flash: retry label exact');
    await shot('flash-03-result.png');

    // ---- round 2: only the まだ word ----
    check((await click(`[data-act="flash-retry"]`)) === 'clicked', 'flash: click retry');
    await sleep(300);
    check(await evalJs(`document.body.innerText.includes('2周目・1枚目／1枚・覚えた 0')`), 'flash: round 2 progress 2周目・1枚目／1枚・覚えた 0');
    check((await click(`.flash-flip`)) === 'clicked', 'flash: flip round-2 card');
    await sleep(450);
    check((await click(`[data-act="flash-learned"]`)) === 'clicked', 'flash: 覚えた on round-2 card');
    await sleep(300);
    check(await evalJs(`document.body.innerText.includes('覚えた 1 / まだ 0')`), 'flash: round-2 result 覚えた 1 / まだ 0');
    check(await evalJs(`document.body.innerText.includes('全部「覚えた」になりました！')`), 'flash: all-learned message');
    check(await evalJs(`!document.querySelector('[data-act="flash-retry"]')`), 'flash: no retry button when nothing remains');
    check(await evalJs(`Object.keys(JSON.parse(localStorage.getItem('pictorary.learned.v1') || '{}')).length === 30`), 'flash: 30 words saved as learned');

    // ---- home: progress + persistence across reload ----
    check((await click(`[data-act="home"]`)) === 'clicked', 'flash: back home from result');
    await sleep(300);
    check(await evalJs(`document.body.innerText.includes('覚えた単語 30/3644')`), 'home: progress 30/3644 after flashcard session');
    await send('Page.navigate', { url: BASE });
    await waitFor(`document.querySelectorAll('.prefix-card').length === 203`, 'app boot after reload');
    check(await evalJs(`document.body.innerText.includes('覚えた単語 30/3644')`), 'home: progress still 30/3644 after reload (localStorage persists)');

    // ---- pack page: entries + all-words deck + exit ----
    check((await click(`[data-act="prefix"][data-arg="pre2-co"]`)) === 'clicked', 'pack: open pre2-co');
    await sleep(300);
    check(await evalJs(`!!document.querySelector('[data-act="flash-pack"]')`), 'pack: フラッシュカード button present');
    check(await evalJs(`!!document.querySelector('[data-act="flash-pack-unlearned"]')`), 'pack: まだの単語だけ button present');
    check((await click(`[data-act="flash-pack"]`)) === 'clicked', 'pack: click フラッシュカード');
    await sleep(300);
    check(await evalJs(`document.body.innerText.includes('1枚目／23枚・覚えた 0')`), 'pack flash: 23-card deck (all pre2-co words)');
    check((await click(`[data-act="flash-exit"]`)) === 'clicked', 'pack flash: パックへ戻る');
    await sleep(300);
    check(await evalJs(`document.querySelector('.tree-chip')?.textContent.includes('co-')`), 'pack flash: back on pre2-co page');
    // まだの単語だけ：deck size must equal the pack's unlearned count.
    check((await click(`[data-act="flash-pack-unlearned"]`)) === 'clicked', 'pack: click まだの単語だけ');
    await sleep(300);
    check(await evalJs(`(() => {
      const learned = JSON.parse(localStorage.getItem('pictorary.learned.v1') || '{}');
      const p = DATA.prefixes.find(x => x.id === 'pre2-co');
      const n = p.words.filter(w => !learned[w.word]).length;
      return document.body.innerText.includes('1枚目／' + n + '枚・覚えた 0');
    })()`), 'pack flash unlearned: deck size equals pre2-co unlearned count');
    check((await click(`[data-act="flash-exit"]`)) === 'clicked', 'pack flash unlearned: パックへ戻る');
    await sleep(300);

    // ---- settings: version ----
    check((await click(`[data-act="settings"]`)) === 'clicked', 'settings: open');
    await sleep(300);
    check(await evalJs(`document.body.innerText.includes('バージョン v1.22.0')`), 'settings: version v1.22.0');
    check((await click(`[data-act="home"]`)) === 'clicked', 'settings: back home');
    await sleep(300);

    // ---- mobile 390px: no horizontal overflow ----
    await send('Emulation.setDeviceMetricsOverride', { width: 390, height: 844, deviceScaleFactor: 2, mobile: true });
    await send('Page.navigate', { url: BASE });
    await waitFor(`document.querySelectorAll('.prefix-card').length === 203`, 'mobile boot');
    check(await evalJs(`document.documentElement.scrollWidth <= 390`), 'mobile: home no horizontal overflow');
    check((await click(`[data-act="flash-home"]`)) === 'clicked', 'mobile: open flashcard');
    await sleep(400);
    check(await evalJs(`document.documentElement.scrollWidth <= 390`), 'mobile: flashcard front no horizontal overflow');
    check((await click(`.flash-flip`)) === 'clicked', 'mobile: flip card');
    await sleep(450);
    check(await evalJs(`document.documentElement.scrollWidth <= 390`), 'mobile: flashcard back no horizontal overflow');
    await shot('flash-04-mobile-back.png');

    // ---- console errors ----
    check(errors.length === 0, `no console/page errors${errors.length ? ': ' + errors.slice(0, 3).join(' | ') : ''}`);
  } finally {
    chrome.kill();
  }
  console.log(failures.length === 0 ? '\nALL CHECKS PASSED' : `\n${failures.length} FAILURES:\n- ${failures.join('\n- ')}`);
  process.exit(failures.length === 0 ? 0 : 1);
}

main().catch((e) => { console.error('FATAL', e); process.exit(2); });
