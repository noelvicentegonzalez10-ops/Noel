// uso: node render.js <ruta three.module.js> <carpeta frames> [t1,t2,... | full] [fps] [parte] [partes]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const [, , three, out, which = 'full', fps = 30, part = 0, parts = 1] = process.argv; fs.mkdirSync(out, { recursive: true });
const srv = http.createServer((q, r) => { const f = q.url === '/three.module.js' ? three : path.join(__dirname, q.url === '/' ? 'index.html' : path.basename(q.url)); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': f.endsWith('.js') ? 'text/javascript' : 'text/html' }); fs.createReadStream(f).pipe(r); });
srv.listen(0, async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage();
  p.on('console', m => m.type() === 'error' && console.log(m.text())); p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto(`http://localhost:${srv.address().port}/`); await p.waitForFunction('window.ready', null, { timeout: 60000 });
  const ts = which === 'full' ? Array.from({ length: 4 * fps }, (_, i) => i / fps) : which.split(',').map(Number);
  for (let i = 0; i < ts.length; i++) { if (i % parts != part) continue; const d = await p.evaluate(t => { frame(t); return document.getElementById('c').toDataURL('image/png').slice(22); }, ts[i]); fs.writeFileSync(path.join(out, String(i).padStart(4, '0') + '.png'), Buffer.from(d, 'base64')); }
  await b.close(); srv.close();
});
