#!/usr/bin/env node
/* Theme 1.33.3 (LOCAL RC1) - READ-ONLY post-apply browser QA (Playwright, GET page loads only; no clicks that submit, no logins).
 *   OMX_ORIGIN=... NODE_PATH=<playwright> node postapply-browser-qa-1333.js OUT_DIR VERSION        (VERSION 1.33.2 or 1.33.3)
 *   local tests only: OMX_HTTP_QA=local-only OMX_ORIGIN=http://127.0.0.1:PORT (results are marked QA-LOCAL)
 * The origin is accepted only by its recorded SHA-256 (the same pin as http-check-1333.py) and is never written to the output.
 * Checks, for Chromium and WebKit, PC 1280 and SP 375: the public pages answer 200 and reference style.css?ver=VERSION in the rendered
 * HTML (the web PHP may serve cached code after a file change); no page error; no horizontal scroll; no gtag.js / gtag("config");
 * the Design Library pages answer 404 (publish gate closed before G14a). Screenshots are viewport-only. Page error messages are written
 * with the origin replaced by ORIGIN (review F-6).
 */
const crypto = require('crypto'); const fs = require('fs'); const path = require('path');
const { chromium, webkit } = require('playwright');
const ORIGIN_SHA = '8079952bb0b5ff6ada825d0f0ed03d878019daeb2207fc19345c12352d44fa5f';
const o = (process.env.OMX_ORIGIN || '').replace(/\/+$/, '');
const qa = process.env.OMX_HTTP_QA === 'local-only' && /^http:\/\/127\.0\.0\.1:[0-9]{2,5}$/.test(o);
if (crypto.createHash('sha256').update(o).digest('hex') !== ORIGIN_SHA && !qa) { console.log('STOP: OMX_ORIGIN is not the recorded production origin'); process.exit(2); }
const out = process.argv[2]; const want = process.argv[3];
if (!['1.33.2', '1.33.3'].includes(want)) { console.log('STOP: VERSION must be 1.33.2 or 1.33.3'); process.exit(2); }
if (!out || fs.existsSync(out)) { console.log('STOP: OUT_DIR missing or exists'); process.exit(2); }
fs.mkdirSync(out, { recursive: true, mode: 0o700 });
const pages = ['/', '/learn/', '/learn/motion/', '/ai-tools/', '/ai-tools/chatgpt/', '/about/', '/privacy-policy/'];
const closed = ['/design/', '/design/web/', '/design/video/', '/design/web/liquid-glass/'];
(async () => {
  const rows = []; let fails = 0;
  const rec = (ok, id, d) => { if (!ok) fails++; rows.push(`${ok ? 'PASS' : 'FAIL'}\t${id}\t${d}${qa ? '  [QA-LOCAL]' : ''}`); };
  for (const [bn, bt] of [['chromium', chromium], ['webkit', webkit]]) {
    const b = await bt.launch();
    for (const v of [{ n: 'pc', w: 1280, h: 900 }, { n: 'sp', w: 375, h: 812 }]) {
      const ctx = await b.newContext({ viewport: { width: v.w, height: v.h }, extraHTTPHeaders: { 'Cache-Control': 'no-cache' } });
      const pg = await ctx.newPage(); const errs = []; pg.on('pageerror', e => errs.push(String(e).split(o).join('ORIGIN').slice(0, 120)));
      for (const p of pages) {
        const r = await pg.goto(o + p, { waitUntil: 'load' });
        const html = await pg.content();
        const ver = (html.match(/omochix-theme\/style\.css\?ver=([0-9.]+)/) || [])[1] || '-';
        const sw = await pg.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
        const ga = (html.match(/googletagmanager\.com\/gtag\/js/g) || []).length + (html.match(/gtag\(\s*["']config["']/g) || []).length;
        rec(r.status() === 200 && ver === want, `${bn} ${v.n} ${p}`, `status ${r.status()} style.css?ver=${ver}`);
        rec(sw <= 1, `${bn} ${v.n} ${p} scroll`, `horizontal overflow ${sw}px`);
        rec(ga === 0, `${bn} ${v.n} ${p} ga4`, `gtag.js + config: ${ga}`);
        if (p === '/') await pg.screenshot({ path: path.join(out, `${bn}-${v.n}-top.png`) });
      }
      for (const p of closed) { const r = await pg.goto(o + p, { waitUntil: 'load' }); rec(r.status() === 404, `${bn} ${v.n} ${p} closed`, `status ${r.status()}`); }
      rec(errs.length === 0, `${bn} ${v.n} page errors`, errs.join(' | ') || '0');
      await ctx.close();
    }
    await b.close();
  }
  fs.writeFileSync(path.join(out, 'result.tsv'), rows.join('\n') + '\n', { mode: 0o600 });
  console.log(`${qa ? 'QA-LOCAL ' : ''}browser QA want ${want}: ${fails ? 'FAIL' : 'PASS'} (${rows.length} checks, ${fails} FAIL)`);
  process.exit(fails ? 1 : 0);
})();
