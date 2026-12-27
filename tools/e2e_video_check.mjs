#!/usr/bin/env node
/* Pictorary v1.19.0 — word-page YouTube embed check (headless Chromium via CDP, pure Node).
 * Usage:  python3 -m http.server 8000  (in the app dir)
 *         node tools/e2e_video_check.mjs [http://localhost:8000/]
 * Test words are picked from the real word-videos.json + data.json:
 *  a word with 1 short, a word with short + vertical long, a word with
 *  1 horizontal long, and a video word with NO mapping (no card, no iframe).
 * Checks: 動画で見る card presence/absence, iframe count + embed src,
 *  9:16 vs 16:9 frame ratios, YouTubeで開く link, no JS errors.
 */
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const BASE = process.argv[2] || 'http://localhost:8000/';
const CHROME = process.env.CHROME_BIN || '/home/hatch/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome';
const PORT = 9334;
const HERE = path.dirname(fileURLToPath(import.meta.url));
const mapping = JSON.parse(fs.readFileSync(path.join(HERE, '..', 'word-videos.json'), 'utf8')).words;
const data = JSON.parse(fs.readFileSync(path.join(HERE, '..', 'data.json'), 'utf8'));
const packOf = {};
const videoFlag = new Set();
for (const sec of ['prefixes', 'suffixes']) {
  for (const p of data[sec]) {
    for (const w of p.words) {
      packOf[w.word] = p.id;
      if (w.video) videoFlag.add(w.word);
    }
  }
}
const pick = (pred) => Object.entries(mapping).find(([w, vs]) => pred(w, vs));
const shortOnly = pick((w, vs) => vs.length === 1 && vs[0].type === 'short');
const mixed = pick((w, vs) => vs.length === 2 && vs.some(v => v.type === 'short') && vs.some(v => v.type === 'long' && v.vertical));
const longOnly = pick((w, vs) => vs.length === 1 && vs[0].type === 'long' && !vs[0].vertical);
const unmappedVideo = [...videoFlag].find(w => !mapping[w]);
console.log(`test words: short=${shortOnly[0]} mixed=${mixed[0]} long=${longOnly[0]} unmappedVideo=${unmappedVideo}`);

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
    '--user-data-dir=/tmp/pictorary-video-chrome-profile',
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
    const goWord = async (word) => {
      await evalJs(`go({name:'word', prefixId:${JSON.stringify(packOf[word])}, word:${JSON.stringify(word)}})`);
      await sleep(900);
    };
    const hasVideoCard = `[...document.querySelectorAll('.card h3')].some(h => h.textContent === '動画で見る')`;
    const iframeSrcs = `[...document.querySelectorAll('iframe')].map(f => f.src)`;
    const frameRatio = `(sel) => { const f = document.querySelector(sel); if (!f) return -1; const r = f.getBoundingClientRect(); return r.width > 0 ? r.height / r.width : -1; }`;

    await send('Runtime.enable');
    await send('Page.enable');
    await send('Network.enable');
    await send('Network.setCacheDisabled', { cacheDisabled: true });
    await send('Emulation.setDeviceMetricsOverride', { width: 390, height: 844, deviceScaleFactor: 2, mobile: true });
    await send('Page.navigate', { url: BASE });
    // Wait for the app to boot (data.json ~3MB can take a few seconds on
    // production) instead of a fixed sleep: poll until pack cards appear.
    let booted = false;
    for (let i = 0; i < 30; i++) {
      await sleep(500);
      try {
        if (await evalJs(`document.querySelectorAll('.prefix-card').length > 100`)) { booted = true; break; }
      } catch { /* app.js not executed yet */ }
    }
    check(booted, 'home renders (100+ pack cards)');

    // 1 short
    await goWord(shortOnly[0]);
    check(await evalJs(hasVideoCard), `${shortOnly[0]}: 動画で見る card present`);
    check(await evalJs(`${iframeSrcs}.length === 1`), `${shortOnly[0]}: exactly 1 embed iframe`);
    check(await evalJs(`${iframeSrcs}[0] === 'https://www.youtube-nocookie.com/embed/${shortOnly[1][0].id}'`), `${shortOnly[0]}: iframe src is the short embed URL`);
    check(await evalJs(`(() => { const r = (${frameRatio})('.video-embed-short iframe'); return Math.abs(r - 16/9) < 0.15; })()`), `${shortOnly[0]}: short iframe is ~9:16`);
    check(await evalJs(`document.querySelector('a[href*="youtube.com/watch?v=${shortOnly[1][0].id}"]') !== null`), `${shortOnly[0]}: YouTubeで開く link present`);

    // short + vertical long: 2 iframes, both 9:16
    await goWord(mixed[0]);
    check(await evalJs(`${iframeSrcs}.length === 2`), `${mixed[0]}: 2 embed iframes`);
    check(await evalJs(`[...document.querySelectorAll('.video-embed')].every(e => e.classList.contains('video-embed-short'))`), `${mixed[0]}: both frames are 9:16 (short + vertical long)`);
    check(await evalJs(`JSON.stringify(${iframeSrcs}.slice().sort()) === JSON.stringify(['https://www.youtube-nocookie.com/embed/${mixed[1][0].id}','https://www.youtube-nocookie.com/embed/${mixed[1][1].id}'].sort())`), `${mixed[0]}: iframe srcs are the two mapped videos`);

    // 1 horizontal long
    await goWord(longOnly[0]);
    check(await evalJs(`${iframeSrcs}.length === 1`), `${longOnly[0]}: exactly 1 embed iframe`);
    check(await evalJs(`(() => { const r = (${frameRatio})('.video-embed:not(.video-embed-short) iframe'); return Math.abs(r - 9/16) < 0.15; })()`), `${longOnly[0]}: long iframe is ~16:9`);

    // unmapped video word: no card, no iframe, page still fine
    await goWord(unmappedVideo);
    check(await evalJs(`!(${hasVideoCard})`), `${unmappedVideo} (unmapped video word): no 動画で見る card`);
    check(await evalJs(`document.querySelectorAll('iframe').length === 0`), `${unmappedVideo}: no iframe at all`);
    check(await evalJs(`document.body.textContent.includes('例文')`), `${unmappedVideo}: examples still render (no regression)`);
    check(await evalJs(`document.body.textContent.includes('動画で紹介')`), `${unmappedVideo}: video badge still present`);

    check(errors.length === 0, 'no JS exceptions / console errors' + (errors.length ? ': ' + errors.slice(0, 3).join(' | ') : ''));
    console.log(failures.length === 0 ? 'ALL VIDEO CHECKS PASSED' : `FAILURES: ${failures.length}\n- ${failures.join('\n- ')}`);
    process.exitCode = failures.length === 0 ? 0 : 1;
  } finally {
    chrome.kill();
  }
}
main().catch((e) => { console.error('E2E ERROR', e); process.exitCode = 2; });
