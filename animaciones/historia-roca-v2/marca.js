// Logo y banner del canal. uso: node marca.js <three.module.js> <carpeta>
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const [, , three, out] = process.argv, TY = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => { const f = q.url === '/three.module.js' ? three : path.join(__dirname, q.url === '/' ? 'index.html' : path.basename(q.url)); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TY[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
const logo = () => { NOSUB = 1; const { D, W, HH, out, S, def, person } = HX; still({ flat: 1, cam: () => [.13, 1.52, 2.12], draw: () => {
  out.setTransform(1, 0, 0, 1, 0, 0); let g = out.createRadialGradient(W / 2, HH / 2, 60, W / 2, HH / 2, W * .72); g.addColorStop(0, '#ffe27a'); g.addColorStop(.6, '#ffb92e'); g.addColorStop(1, '#f08a1c'); out.fillStyle = g; out.fillRect(0, 0, W, HH);
  out.translate(W / 2, HH / 2); for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283 + .1; out.fillStyle = 'rgba(255,246,200,.42)'; out.beginPath(); out.moveTo(0, 0); out.lineTo(Math.cos(a) * W, S(a) * W); out.lineTo(Math.cos(a + .22) * W, S(a + .22) * W); out.fill(); } out.setTransform(1, 0, 0, 1, 0, 0);
  const h = [322, 600]; person('farmer', def({ front: 1, look: [1, 1], smile: 1.3, brow: 7, tilt: -5, wink: 1 }), { x: 0, armF: h, bendF: 1, hold: () => D.spoon({ hand: h, ang: -82, stretch: 1.12, fill: 1 }), noshadow: 1 }); } }); };
const banner = () => { NOSUB = 1; const { D, W, HH, out, S, def, laugh, person, waterer, spray, layer, mat } = HX, cx = W / 2; still({ flat: 1, cam: () => ({ p: [-1.3, 1.12, 7.9], l: [-1.3, 1.3, 0], r: 0 }), env: { dawn: .7, wet: 2, open: 1.25, water: 1, bigcr: 1 }, draw: () => {
  spray(1.3); const s3 = [262, 560];
  person('woman', laugh(0, 3, { front: 1 }), { x: -4.75, z: -.3, armF: [262, 470], bendF: 1, armB: [18, 470], bendB: -1 });
  person('baker', laugh(0, 1), { x: -5.4, z: -.5, armF: [200, 730] });
  person('neighbor', laugh(0, 0), { x: 1.45, z: -.2, flip: -1, armF: [230, 560], bendF: 1, hold: () => D.point(230, 560, -8) });
  person('kid', laugh(0, 2, { front: 1 }), { x: 2.1, z: .2, sc: .7, armF: [262, 470], bendF: 1, armB: [18, 470], bendB: -1 });
  person('farmer', def({ look: [2, 1], smile: 1.2, brow: 6, tilt: 3 }), { x: -3.55, armF: s3, bendF: 1, hold: () => D.spoon({ hand: s3, ang: -58, stretch: 1, fill: 1 }), armB: [150, 800] });
  person('mayor', def({ front: 1, eye: 'lid', mouth: 'line', smile: -.95, brow: -3, tilt: 3, look: [-3, 0] }), { x: .72, armF: [226, 740], bendF: -1, armB: [54, 740], bendB: 1 });
} });
  out.setTransform(1, 0, 0, 1, 0, 0); out.textAlign = 'center'; out.textBaseline = 'middle'; out.lineJoin = 'round';
  const T = (t, y, sz, col, lw, r) => { out.save(); out.translate(cx, y); out.rotate(r); out.font = `700 ${sz}px Fredoka`; out.shadowColor = 'rgba(0,0,0,.45)'; out.shadowBlur = 24; out.shadowOffsetY = 12; out.strokeStyle = '#fbeed6'; out.lineWidth = lw + 16; out.strokeText(t, 0, 0); out.shadowColor = 'transparent'; out.strokeStyle = '#2e1a10'; out.lineWidth = lw; out.strokeText(t, 0, 0); out.fillStyle = col; out.fillText(t, 0, 0); out.restore(); };
  T('SPOONFUL', 602, 178, '#ffcf3f', 26, -.02); T('TALES', 762, 178, '#ffffff', 26, -.02);
  out.font = '700 46px Fredoka'; const t = 'They laughed. Then it happened.', w = out.measureText(t).width / 2 + 34; out.fillStyle = '#c8281e'; out.strokeStyle = '#2e1a10'; out.lineWidth = 8; out.beginPath(); out.roundRect(cx - w, 850, 2 * w, 72, 20); out.stroke(); out.fill(); out.fillStyle = '#fff'; out.fillText(t, cx, 888); };
srv.listen(0, async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  await Promise.all([['logo', [1024, 1024], logo, 'png'], ['banner', [2560, 1440], banner, 'jpeg']].map(async ([n, sz, f, ty]) => { const p = await b.newPage(); p.setDefaultTimeout(120000); p.on('console', m => m.type() === 'error' && console.log(m.text().slice(0, 500))); p.on('pageerror', e => console.log('ERR', e.message)); await p.addInitScript(`window.SIZE=${JSON.stringify(sz)}`); await p.goto(`http://localhost:${srv.address().port}/`); await p.waitForFunction('window.ready', null); await p.evaluate(f); const d = await p.evaluate(ty => document.getElementById('c').toDataURL('image/' + ty, .94), ty); fs.writeFileSync(path.join(out, n + (ty === 'png' ? '.png' : '.jpg')), Buffer.from(d.split(',')[1], 'base64')); }));
  await b.close(); srv.close(); });
