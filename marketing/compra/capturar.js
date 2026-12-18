// Captura una compra real en lesilverstudios.com (iPhone, visitante desde España).
// No paga ni crea pedidos: se queda en el carrito.
const { chromium, devices } = require('playwright');
const fs = require('fs');
(async () => {
  const OUT = 'capturas';
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch();
  const ctx = await b.newContext({ ...devices['iPhone 13'], locale: 'es-ES' });
  await ctx.addCookies([{ name: 'localization', value: 'ES', domain: 'lesilverstudios.com', path: '/' }]);
  const p = await ctx.newPage();
  const meta = [];
  let n = 0;
  const shot = async (tag, extra = {}) => {
    const f = `${OUT}/${String(n++).padStart(3, '0')}_${tag}.png`;
    await p.screenshot({ path: f });
    meta.push({ file: f, tag, ...extra });
  };
  const center = async (loc) => {
    const bb = await loc.boundingBox();
    return bb ? [(bb.x + bb.width / 2) * 3, (bb.y + bb.height / 2) * 3] : null;
  };
  const scrollTo = async (from, to, tag, step = 28) => {
    const dir = to > from ? 1 : -1;
    for (let y = from; dir * (to - y) > 0; y += dir * step) {
      await p.evaluate(yy => window.scrollTo(0, yy), y);
      await p.waitForTimeout(60);
      await shot(tag);
    }
    await p.evaluate(yy => window.scrollTo(0, yy), to);
    await p.waitForTimeout(400);
  };

  // 1. portada
  await p.goto('https://lesilverstudios.com/', { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {});
  await p.waitForTimeout(2500);
  await shot('home');
  const card = p.locator('a', { hasText: 'SILVERSTUDIOS PANTS' }).first();
  const cardTop = await card.evaluate(e => e.closest('li, product-card, .product-card, div').getBoundingClientRect().top + window.scrollY);
  const target = Math.max(0, cardTop - 330);
  await scrollTo(0, target, 'home_scroll');
  await shot('home_grid');
  // la foto de la tarjeta, para el "toque"
  const img = p.locator('img[alt*="SILVERSTUDIOS"], a[href*="silverstudios-pants"] img').first();
  const tapCard = (await center(img)) || (await center(card));
  await shot('home_tap', { tap: tapCard });

  // 2. ficha de producto
  await p.goto('https://lesilverstudios.com/products/silverstudios-pants', { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {});
  await p.waitForTimeout(2500);
  await shot('product');
  const sizeM = p.locator('variant-picker input[type=radio][value="M"]').first().locator('xpath=..');
  const sizeTop = await sizeM.evaluate(e => e.getBoundingClientRect().top + window.scrollY);
  const pTarget = Math.max(0, sizeTop - 520);
  await scrollTo(0, pTarget, 'product_scroll');
  await shot('product_sizes');
  await shot('size_tap', { tap: await center(sizeM) });
  await sizeM.click();
  await p.waitForTimeout(700);
  await shot('size_selected');
  const add = p.getByRole('button', { name: /agregar al carrito|añadir al carrito/i }).first();
  await shot('add_tap', { tap: await center(add) });
  await add.click();
  await p.waitForTimeout(3000);
  await shot('cart');
  const checkout = p.getByRole('button', { name: /pagar|finalizar|checkout/i }).first();
  let tapCheckout = null;
  try { tapCheckout = await center(checkout); } catch (e) {}
  await shot('checkout_tap', { tap: tapCheckout });
  fs.writeFileSync(`${OUT}/meta.json`, JSON.stringify(meta, null, 1));
  console.log('capturas:', meta.length, 'taps:', JSON.stringify(meta.filter(m => m.tap).map(m => [m.tag, m.tap])));
  await b.close();
})();
