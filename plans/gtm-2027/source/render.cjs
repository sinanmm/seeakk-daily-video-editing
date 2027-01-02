// node render.cjs  -> founder.html (16:9 slides) and daily.html (A5 pages) to PDF, reporting any page whose content overflows
const { chromium } = require('playwright'); const path = require('path');
const jobs = [['founder.html', '../SEEAKK-Sales-Plan-2027-for-Founder.pdf', '.s', { width: '1280px', height: '720px' }],
              ['daily.html', '../SEEAKK-January-Daily-Plan.pdf', '.p', { width: '148mm', height: '210mm' }]];
(async () => { const b = await chromium.launch();
  for (const [src, out, sel, size] of jobs) {
    const p = await b.newPage(); await p.goto('file://' + path.resolve(src)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    const over = await p.evaluate((sel) => [...document.querySelectorAll(sel)].map((e, i) => {
      const r = e.getBoundingClientRect(); let worst = 0;
      e.querySelectorAll('*').forEach((c) => { const q = c.getBoundingClientRect(); if (q.height) worst = Math.max(worst, q.bottom - r.bottom, q.right - r.right); });
      return worst > 0.5 ? `${i + 1}:${Math.round(worst)}` : 0; }).filter(Boolean), sel);
    await p.pdf({ path: out, ...size, printBackground: true, outline: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
    console.log(src, '->', path.basename(out), 'overflow', JSON.stringify(over)); await p.close(); }
  await b.close(); })();
