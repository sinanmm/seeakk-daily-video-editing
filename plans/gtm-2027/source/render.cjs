// node render.cjs plan.html ../out.pdf  -> runs the in-page layout (pagination, page numbers, contents), reports overflow, prints A4 PDF
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
  await p.goto('file://' + path.resolve(process.argv[2])); const r = await p.evaluate(() => window.LAYOUT());
  console.log('pages', r.pages, 'overflow on pages', JSON.stringify(r.over));
  await p.pdf({ path: process.argv[3], format: 'A4', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await b.close(); console.log('pdf ok'); })();
