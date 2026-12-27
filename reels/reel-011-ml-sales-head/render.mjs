// PAGE=reel.html node render.mjs frames <t1,t2,...> <outdir>     -> still PNGs for review
// node render.mjs video <out.mp4> [fps] [scale]    -> silent H.264 video (render scale; OUT_SCALE=0.5 downsamples for smooth-edged drafts)
import { createRequire } from 'module'; import { spawn } from 'child_process'; import http from 'http'; import fs from 'fs'; import path from 'path';
const require = createRequire(import.meta.url); let chromium; try { ({ chromium } = require('playwright')); } catch { ({ chromium } = await import('playwright')); }
const HERE = path.dirname(new URL(import.meta.url).pathname), ROOT = HERE;   // self-contained: serves this project folder only
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.woff2': 'font/woff2', '.otf': 'font/otf', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); if (q.method === 'HEAD') return r.end(); fs.createReadStream(f).pipe(r); });
await new Promise((ok) => srv.listen(0, '127.0.0.1', ok));
const [mode, arg, a3, a4] = process.argv.slice(2);
const scale = Number(mode === 'video' ? (a4 || 0.5) : (process.env.SCALE || 0.5)), outScale = Number(process.env.OUT_SCALE || scale), fps = Number(a3 || 30);
const browser = await chromium.launch({ args: ['--disable-web-security'], ...(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {}) });
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: scale });
page.on('console', (m) => m.type() === 'error' && console.log('console:', m.text())); page.on('pageerror', (e) => { console.log('pageerror:', e.message); process.exitCode = 1; });
await page.goto(`http://127.0.0.1:${srv.address().port}/${process.env.PAGE || 'reel.html'}?capture=1`);
await page.waitForFunction('window.READY === true', null, { timeout: 30000 });
const dur = await page.evaluate('TL.duration');
if (mode === 'frames') {
  fs.mkdirSync(a3, { recursive: true });
  for (const t of arg.split(',').map(Number)) { await page.evaluate(`renderAt(${t})`); await page.screenshot({ path: path.join(a3, `t${t.toFixed(2)}.png`) }); }
} else {
  const N = Math.round(dur * fps); const W = Math.round(1080 * outScale), H = Math.round(1920 * outScale);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-', '-vf', `scale=${W}:${H}:flags=lanczos,format=yuv420p`, '-c:v', 'libx264', '-preset', outScale < 1 ? 'veryfast' : 'slow', '-crf', outScale < 1 ? '26' : '17', '-r', String(fps), arg], { stdio: ['pipe', 'inherit', 'inherit'] });
  const t0 = Date.now();
  for (let i = 0; i < N; i++) {
    await page.evaluate(`renderAt(${(i / fps).toFixed(5)})`);
    const buf = await page.screenshot({ type: 'jpeg', quality: scale < 1 ? 85 : 95 });
    if (!ff.stdin.write(buf)) await new Promise((ok) => ff.stdin.once('drain', ok));
    if (i % 150 === 0) console.log(`${i}/${N} frames ${((Date.now() - t0) / 1000).toFixed(0)}s`);
  }
  ff.stdin.end(); await new Promise((ok) => ff.on('close', ok)); console.log(`video ${arg} ${N} frames @${fps}fps ${W}x${H}`);
}
await browser.close(); srv.close();
