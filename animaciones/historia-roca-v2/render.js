// uso: node render.js <three.module.js> <carpeta> [t1,t2,...|full] [fps] [parte] [partes]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const [, , three, out, which = 'full', fps = 24, part = 0, parts = 1] = process.argv; fs.mkdirSync(out, { recursive: true });
const TY = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => { const f = q.url === '/three.module.js' ? three : path.join(__dirname, q.url === '/' ? 'index.html' : path.basename(q.url)); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TY[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
srv.listen(0, async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage(); p.setDefaultTimeout(120000);
  p.on('console', m => m.type() === 'error' && console.log(m.text().slice(0, 1500))); p.on('pageerror', e => console.log('ERR', e.message));
  if (process.env.NOSUB) await p.addInitScript('window.NOSUB=1'); await p.goto(`http://localhost:${srv.address().port}/`); await p.waitForFunction('window.ready', null, { timeout: 90000 });
  const dur = await p.evaluate('dur'), ts = which === 'full' ? Array.from({ length: Math.round(dur * fps) }, (_, i) => i / fps) : which.split(',').map(Number);
  for (let i = 0; i < ts.length; i++) { const f = path.join(out, String(i).padStart(4, '0') + (process.env.SUBS ? '.png' : '.jpg')); if (i % parts != part || fs.existsSync(f)) continue; const d = await p.evaluate(([t, sub]) => { const c = document.getElementById('c'); if (sub) { subframe(t); return c.toDataURL('image/png').slice(22); } frame(t); return c.toDataURL('image/jpeg', .96).slice(23); }, [ts[i], !!process.env.SUBS]); fs.writeFileSync(f, Buffer.from(d, 'base64')); }
  await b.close(); srv.close();
});
