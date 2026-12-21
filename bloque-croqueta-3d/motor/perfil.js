// node perfil.js carpeta_trabajo salida.png
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => { const T = JSON.parse(fs.readFileSync(process.argv[2] + '/tiempos.json')), b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage(); await p.goto('file://' + path.resolve(__dirname, 'pagina.html'));
  const u = await p.evaluate(async T => { await inicia(T, 1080); cuadro3(T.frases.at(-1).fin - .1); cam.position.set(.02, 1.12, 4.4); cam.lookAt(.02, .98, 0); E3.render(esc, cam); const c = document.createElement('canvas'); c.width = c.height = 1000; c.getContext('2d').drawImage(E3.domElement, 40, 420, 1000, 1000, 0, 0, 1000, 1000); return c.toDataURL('image/png'); }, T);
  fs.writeFileSync(process.argv[3], Buffer.from(u.split(',')[1], 'base64')); await b.close(); })();
