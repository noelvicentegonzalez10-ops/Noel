// node avatar.js salida.png
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => { const b = await chromium.launch(), p = await b.newPage(); await p.goto('file://' + path.resolve(__dirname, 'pagina.html')); await p.addScriptTag({ path: path.resolve(__dirname, 'ep01.js') });
  const u = await p.evaluate(() => { g.canvas.height = 1080; fondo(AZUL); rayos(540, 560, 18, '#5fb4ff', 0, .1); trama(0, 500, 1080, 600, '#14307f', (x, y) => (y - 560) / 700); en(500, 590, 3.3, -.06, () => cara({ boca: .5, baba: 2 })); return g.canvas.toDataURL('image/png'); });
  fs.writeFileSync(process.argv[2], Buffer.from(u.split(',')[1], 'base64')); await b.close(); })();
