// node avatar.js salida.png  -> foto de perfil 1080x1080
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => { const b = await chromium.launch(), p = await b.newPage(); await p.goto('file://' + path.resolve(__dirname, 'pagina.html'));
  const u = await p.evaluate(() => { const c = g.canvas; c.height = 1080; g.fillStyle = '#37b6e9'; g.fillRect(0, 0, 1080, 1080); espiral(540, 540, 900, .3, '#4fc6f4', 8);
    calcetin(505, 1130, 1.75, { sinSombra: 1, boca: .8, look: [.15, 0], cejas: [-.15, 14], pupila: .52, manoAtras: [-205, -390], manoDelante: [215, -330] }); return c.toDataURL('image/png'); });
  fs.writeFileSync(process.argv[2], Buffer.from(u.split(',')[1], 'base64')); await b.close(); })();
