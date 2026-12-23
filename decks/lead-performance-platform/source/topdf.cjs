const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1440, height: 810 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: process.argv[3], width: '15in', height: '8.4375in', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await b.close(); console.log('pdf ok'); })();
