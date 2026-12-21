// node avatar.js salida.png
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => { const b = await chromium.launch(), p = await b.newPage(); await p.goto('file://' + path.resolve(__dirname, 'pagina.html'));
  const u = await p.evaluate(() => { g.canvas.height = 1080; fondo(AMA); rayos(540, 600, 18, '#ff9a1f', 0, .1); mila(720, 1490, 1.6, .05, { t: .5, boca: 1.5, furia: 1, look: [-1, 0] }); salami(330, 1560, 1.6, -.04, { t: .5, boca: .4, susto: 1, sudor: 1, look: [1, 0] }); return g.canvas.toDataURL('image/png'); });
  fs.writeFileSync(process.argv[2], Buffer.from(u.split(',')[1], 'base64')); await b.close(); })();
