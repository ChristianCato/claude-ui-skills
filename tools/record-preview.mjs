// Record an animated gallery preview for a demo: drives it in Chrome, then encodes assets/<shelf>/<name>.webp.
//   node tools/record-preview.mjs heroes/media-switch [--headful]
// Needs Chrome and ffmpeg on PATH. Demos without a script below get a slow scroll from top to bottom;
// add one to SCRIPTS when a demo needs hovering, dragging or clicking to show what it does.
// ponytail: raw CDP over Node's built-in WebSocket, no puppeteer
import { spawn, spawnSync } from 'node:child_process';
import { mkdirSync, writeFileSync, rmSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const target = process.argv[2];
if (!target || !target.includes('/')) { console.error('usage: node tools/record-preview.mjs <shelf>/<name> [--headful]'); process.exit(1); }
const [shelf, name] = target.split('/');
const html = join(ROOT, 'skills/web-design', shelf, name + '.html');
if (!existsSync(html)) { console.error('No demo at ' + html); process.exit(1); }
const url = pathToFileURL(html).href, outDir = join(tmpdir(), 'preview-' + name), out = join(ROOT, 'assets', shelf, name + '.webp');
const headful = process.argv.includes('--headful');
const CHROME = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const W = 1440, H = 900, PORT = 9300 + Math.floor(Math.random() * 500);
const sleep = ms => new Promise(r => setTimeout(r, ms));

rmSync(outDir, { recursive: true, force: true }); mkdirSync(outDir, { recursive: true });
const profile = join(tmpdir(), 'rec-profile-' + PORT);
const chrome = spawn(CHROME, [
  ...(headful ? [] : ['--headless=new']), `--remote-debugging-port=${PORT}`, `--user-data-dir=${profile}`,
  '--no-first-run', '--no-default-browser-check', '--disable-background-timer-throttling',
  '--disable-renderer-backgrounding', '--disable-backgrounding-occluded-windows', '--hide-scrollbars',
  `--window-size=${W},${H + 120}`, 'about:blank'], { stdio: 'ignore' });

let targets;
for (let i = 0; i < 50; i++) { try { targets = await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json(); if (targets.length) break; } catch {} await sleep(200); }
const page = targets.find(t => t.type === 'page');
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); const handlers = {};
ws.addEventListener('message', e => {
  const m = JSON.parse(e.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result ?? m.error); pending.delete(m.id); }
  else if (m.method && handlers[m.method]) handlers[m.method](m.params);
});
const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async expr => (await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true })).result?.value;

await send('Page.enable'); await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
await send('Page.navigate', { url });
await sleep(2500); // images from picsum

// frames
const frames = [];
handlers['Page.screencastFrame'] = async p => {
  frames.push({ t: p.metadata.timestamp, data: p.data });
  send('Page.screencastFrameAck', { sessionId: p.sessionId });
};

// helpers
const center = async (sel, i = 0) => ev(`(() => { const el = document.querySelectorAll(${JSON.stringify(sel)})[${i}]; const r = el.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2, r.x, r.width]; })()`);
const move = async (x, y) => send('Input.dispatchMouseEvent', { type: 'mouseMoved', x, y });
const glide = async (x0, y0, x1, y1, ms) => { const n = Math.max(2, Math.round(ms / 16)); for (let k = 1; k <= n; k++) { const e = k / n, s = e * e * (3 - 2 * e); await move(x0 + (x1 - x0) * s, y0 + (y1 - y0) * s); await sleep(16); } };
const click = async (x, y) => { await move(x, y); await send('Input.dispatchMouseEvent', { type: 'mousePressed', x, y, button: 'left', clickCount: 1 }); await sleep(60); await send('Input.dispatchMouseEvent', { type: 'mouseReleased', x, y, button: 'left', clickCount: 1 }); };
const scrollTo = async (y, ms) => ev(`new Promise(r => { const y0 = scrollY, y1 = ${y}, t0 = performance.now(); (function f(t) { const p = Math.min(1, (t - t0) / ${ms}), e = p < .5 ? 2*p*p : 1 - Math.pow(-2*p + 2, 2) / 2; scrollTo(0, y0 + (y1 - y0) * e); p < 1 ? requestAnimationFrame(f) : r(); })(t0); })`);
const wheel = async (dy, ms) => { const n = Math.round(ms / 16); for (let k = 0; k < n; k++) { await send('Input.dispatchMouseEvent', { type: 'mouseWheel', x: W / 2, y: H / 2, deltaX: 0, deltaY: dy / n }); await sleep(16); } };

const SCRIPTS = {
  async default() {
    const max = await ev('document.documentElement.scrollHeight - innerHeight');
    await sleep(1500); await scrollTo(Math.min(max, 2400), 6000); await sleep(800);
  },
  async 'type-behind-subject'() { await sleep(2200); await scrollTo(380, 1800); await sleep(500); await scrollTo(0, 1500); await sleep(800); },
  async 'particle-story'() { await sleep(1200); const max = await ev(`document.querySelector('.hero').offsetHeight - innerHeight`); await scrollTo(max * 0.45, 3200); await sleep(1300); await scrollTo(max, 2800); await sleep(1500); },
  async 'stacked-plates'() { const top = await ev(`document.querySelector('.layers').offsetTop`), h = await ev(`document.querySelector('.layers').offsetHeight - innerHeight`); await scrollTo(top, 900); await scrollTo(top + h, 4200); await sleep(1300); },
  async 'media-switch'() {
    await sleep(900); let [x, y] = await center('.routes button', 0); await move(x - 300, y);
    for (let i = 1; i < 5; i++) { const [nx, ny] = await center('.routes button', i); await glide(x, y, nx, ny, 350); x = nx; y = ny; await sleep(1100); }
    const [x0, y0] = await center('.routes button', 0); await glide(x, y, x0, y0, 500); await sleep(1200);
  },
  async 'before-after'() {
    await scrollTo(await ev(`document.querySelector('.frame').getBoundingClientRect().top + scrollY - 120`), 900); await sleep(1600);
    const [cx, cy, left, width] = await center('.frame'); await move(cx, cy);
    await send('Input.dispatchMouseEvent', { type: 'mousePressed', x: cx, y: cy, button: 'left', clickCount: 1 });
    await glide(cx, cy, left + width * 0.12, cy, 900); await sleep(200); await glide(left + width * 0.12, cy, left + width * 0.85, cy, 1300); await sleep(200); await glide(left + width * 0.85, cy, cx, cy, 700);
    await send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: cx, y: cy, button: 'left', clickCount: 1 });
    await sleep(400); const [bx, by] = await center('.jobs button', 1); await glide(cx, cy, bx, by, 500); await click(bx, by); await sleep(1500);
  },
  async 'line-draw'() {
    const top = await ev(`document.querySelector('.ride').offsetTop`), h = await ev(`document.querySelector('.ride').offsetHeight - innerHeight`);
    await scrollTo(top, 900); await sleep(300); await scrollTo(top + h, 5200); await sleep(1200);
  },
  async stamp() {
    await sleep(700); let [x, y] = await center('.pay'); await glide(x - 200, y - 120, x, y, 600); await sleep(200); await click(x, y); await sleep(1900);
    const [ux, uy] = await center('.undo'); await glide(x, y, ux, uy, 400); await click(ux, uy); await sleep(900);
    [x, y] = await center('.pay'); await glide(ux, uy, x, y, 400); await click(x, y); await sleep(1600);
  },
  async 'add-to-bag'() {
    await sleep(600); let [mx, my] = await center('.card .media', 0); await glide(mx - 400, my, mx, my, 600); await sleep(1300);
    let [ax, ay] = await center('.add', 0); await glide(mx, my, ax, ay, 400); await click(ax, ay); await sleep(2200);
    [mx, my] = await center('.card .media', 1); await glide(ax, ay, mx, my, 600); await sleep(1200);
    [ax, ay] = await center('.add', 1); await glide(mx, my, ax, ay, 400); await click(ax, ay); await sleep(2200);
  },
};

await send('Page.startScreencast', { format: 'jpeg', quality: 85, maxWidth: W, maxHeight: H, everyNthFrame: 1 });
await sleep(150);
await (SCRIPTS[name] || SCRIPTS.default)();
await send('Page.stopScreencast');
await sleep(200);

// write frames with durations, then encode like the other previews (720x450, 12 fps, looping)
let list = '';
frames.forEach((f, i) => {
  const file = `f${String(i).padStart(4, '0')}.jpg`;
  writeFileSync(join(outDir, file), Buffer.from(f.data, 'base64'));
  const d = i < frames.length - 1 ? frames[i + 1].t - f.t : 0.5;
  list += `file '${file}'\nduration ${Math.max(0.01, d).toFixed(3)}\n`;
});
list += `file 'f${String(frames.length - 1).padStart(4, '0')}.jpg'\n`;
writeFileSync(join(outDir, 'list.txt'), list);
ws.close(); chrome.kill();
const r = spawnSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-vf', 'fps=12,scale=720:450:flags=lanczos',
  '-loop', '0', '-c:v', 'libwebp', '-q:v', '50', '-compression_level', '6', out], { cwd: outDir, stdio: 'inherit' });
if (r.status) process.exit(r.status);
console.log(`${target}: ${frames.length} frames over ${(frames.at(-1).t - frames[0].t).toFixed(1)} s -> ${out}`);
console.log('Under ~3 MB is the target; if it is bigger, shorten the script or lower -q:v.');
