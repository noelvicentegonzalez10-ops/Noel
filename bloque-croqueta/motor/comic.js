// Motor de cómic: tinta, tramas, viñetas, bocadillos y personajes. Lienzo 1080x1920.
const TAU = Math.PI * 2, INK = '#14101c', ROJO = '#e5262b', AMA = '#ffd21f', AZUL = '#2464d8', CREMA = '#fff4d9';
let g;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, k) => a + (b - a) * k;
const ease = k => { k = clamp(k); return k * k * (3 - 2 * k); }, out = k => 1 - (1 - clamp(k)) ** 3;
const back = k => { k = clamp(k); return 1 + 3.2 * (k - 1) ** 3 + 2.2 * (k - 1) ** 2; };
const rnd = i => { const x = Math.sin(i * 127.1 + 3.7) * 43758.5453; return x - Math.floor(x); };
const en = (x, y, s, r, f) => { g.save(); g.translate(x, y); g.rotate(r || 0); Array.isArray(s) ? g.scale(...s) : g.scale(s, s); f(); g.restore(); };
const pinta = (fill, lw = 10, st = INK) => { if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = st; g.lineJoin = g.lineCap = 'round'; g.stroke(); } };
const ruta = (p, cerrar = 1) => { g.beginPath(); p.forEach((q, i) => i ? q.length > 2 ? g.quadraticCurveTo(...q) : g.lineTo(...q) : g.moveTo(...q)); if (cerrar) g.closePath(); };
const forma = (p, fill, lw, st) => { ruta(p); pinta(fill, lw, st); }, linea = (p, lw, c = INK) => { ruta(p, 0); pinta(null, lw, c); };
const elip = (x, y, a, b, fill, lw, r = 0) => { g.beginPath(); g.ellipse(x, y, Math.max(.1, a), Math.max(.1, b), r, 0, TAU); pinta(fill, lw); };
const circ = (x, y, r, fill, lw) => elip(x, y, r, r, fill, lw);
const fondo = c => { g.fillStyle = c; g.fillRect(-600, -600, 2300, 3200); };
// trama de puntos: el radio varía con f(x,y) 0..1
function trama(x0, y0, w, h, col, f, p = 26) { g.fillStyle = col; g.beginPath(); for (let j = 0, y = y0; y < y0 + h; y += p * .5, j++) for (let x = x0 + (j & 1) * p / 2; x < x0 + w; x += p) { const r = clamp(f(x, y)) * p * .56; if (r > 1) { g.moveTo(x + r, y); g.arc(x, y, r, 0, TAU); } } g.fill(); }
function rayos(cx, cy, n, c, r0 = 0, giro = 0, R = 2200) { g.fillStyle = c; g.beginPath(); for (let i = 0; i < n; i++) { const a = i / n * TAU + giro, b = a + TAU / n / 2; g.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0); g.lineTo(cx + Math.cos(a) * R, cy + Math.sin(a) * R); g.lineTo(cx + Math.cos(b) * R, cy + Math.sin(b) * R); g.lineTo(cx + Math.cos(b) * r0, cy + Math.sin(b) * r0); } g.fill(); }
function foco(cx, cy, r, t, c = INK, n = 90) { const q = Math.floor(t * 15); g.fillStyle = c; g.beginPath(); for (let i = 0; i < n; i++) { const a = (i + rnd(i + q)) / n * TAU, w = .008 + rnd(i * 3 + q) * .022, k = r * (.9 + rnd(i * 7 + q) * .5); g.moveTo(cx + Math.cos(a) * k, cy + Math.sin(a) * k); g.lineTo(cx + Math.cos(a - w) * 2200, cy + Math.sin(a - w) * 2200); g.lineTo(cx + Math.cos(a + w) * 2200, cy + Math.sin(a + w) * 2200); } g.fill(); }
function veloz(t, ang, c = INK, n = 46) { const q = Math.floor(t * 15); en(540, 960, 1, ang, () => { g.fillStyle = c; for (let i = 0; i < n; i++) { const y = (rnd(i + q * 3) - .5) * 2400, x = (rnd(i * 5 + q) - .5) * 2200, l = 300 + rnd(i + 9) * 900, w = 3 + rnd(i * 2) * 9; g.beginPath(); g.moveTo(x - l / 2, y); g.lineTo(x, y - w); g.lineTo(x + l / 2, y); g.lineTo(x, y + w); g.fill(); } }); }
function vineta(p, k, dir, f) { if (k <= 0) return; const e = 1 - back(k); g.save(); g.translate(dir[0] * e * 1200, dir[1] * e * 2000); ruta(p); g.fillStyle = '#fff'; g.fill(); g.save(); g.clip(); f(); g.restore(); ruta(p); pinta(null, 16); g.restore(); }
function estrella(x, y, a, b, n, fill, lw = 14, s = 0, rot = 0) { g.beginPath(); for (let i = 0; i < n * 2; i++) { const r = (i & 1 ? .68 : .92 + rnd(i + s) * .3), th = i / n * Math.PI + rot; g.lineTo(x + Math.cos(th) * a * r, y + Math.sin(th) * b * r); } g.closePath(); pinta(fill, lw); }
function rotulo(txt, x, y, s, rot, c = AMA, k = 1, c2 = ROJO) { if (k <= 0) return; en(x, y, back(k), rot, () => { g.font = s + 'px Bangers'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; for (const [dx, w, col] of [[s * .07, s * .24, INK], [0, s * .24, INK], [0, s * .1, '#fff']]) { g.lineWidth = w; g.strokeStyle = col; g.strokeText(txt, dx, dx); } const l = g.createLinearGradient(0, -s / 2, 0, s / 2); l.addColorStop(.3, c); l.addColorStop(.75, c2); g.fillStyle = l; g.fillText(txt, 0, 0); }); }
// bocadillo: ls líneas, cola hacia (tx,ty). tipo normal | grito | susurro
function globo(ls, x, y, tx, ty, k = 1, o = {}) {
  if (k <= 0) return; const s = o.s || 66; g.save(); g.translate(x, y); const e = back(k); g.scale(e, e); g.font = s + 'px Bangers';
  const w = Math.max(...ls.map(l => g.measureText(l).width)) / 2 + s * .75, h = ls.length * s * .54 + s * .55, q0 = Math.min(1, (h * 1.15 + 130) / Math.hypot(tx - x, ty - y)), dx = (tx - x) * q0, dy = (ty - y) * q0, L = Math.hypot(dx, dy), nx = -dy / L * 30, ny = dx / L * 30;
  const cola = () => { ruta([[nx, ny], [dx, dy], [-nx, -ny]]); }, cuerpo = () => { if (o.tipo === 'grito') { g.beginPath(); const n = 18; for (let i = 0; i < n * 2; i++) { const th = i / n * Math.PI, c = Math.cos(th), q = Math.sin(th), m = i & 1 ? 1.02 : 1.24 + rnd(i) * .16; g.lineTo(Math.sign(c) * Math.abs(c) ** .7 * w * m, Math.sign(q) * Math.abs(q) ** .7 * h * m); } g.closePath(); } else { g.beginPath(); for (let i = 0; i < 60; i++) { const th = i / 60 * TAU, c = Math.cos(th), q = Math.sin(th); g.lineTo(Math.sign(c) * Math.abs(c) ** .65 * w, Math.sign(q) * Math.abs(q) ** .65 * h); } g.closePath(); } };
  if (o.tipo === 'susurro') g.setLineDash([24, 20]);
  cola(); pinta(null, 20); cuerpo(); pinta(null, 20); g.setLineDash([]); g.fillStyle = o.fill || '#fff'; cola(); g.fill(); cuerpo(); g.fill();
  g.fillStyle = o.col || INK; g.textAlign = 'center'; g.textBaseline = 'middle'; ls.forEach((l, i) => g.fillText(l, 0, (i - (ls.length - 1) / 2) * s * 1.05 + s * .04)); g.restore();
}
function cartela(txt, x, y, k = 1, s = 58) { if (k <= 0) return; g.save(); g.translate(x - (1 - out(k)) * 900, y); g.font = s + 'px Bangers'; const w = g.measureText(txt).width + 56; g.fillStyle = INK; g.fillRect(10, 10, w, s * 1.45); g.fillStyle = AMA; g.fillRect(0, 0, w, s * 1.45); g.strokeStyle = INK; g.lineWidth = 9; g.strokeRect(0, 0, w, s * 1.45); g.fillStyle = INK; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText(txt, 28, s * .77); g.restore(); }
function ciudad(y, col, ven, sem = 0, alto = 1) { for (let i = 0, x = -80; x < 1200; i++) { const w = 110 + rnd(i + sem) * 110, h = (220 + rnd(i * 3 + sem) * 420) * alto; forma([[x, y + 900], [x, y - h], [x + w, y - h - (rnd(i + sem + 5) > .6 ? 50 : 0)], [x + w, y + 900]], col, 10); g.fillStyle = ven; for (let a = x + 24; a < x + w - 30; a += 42) for (let b = y - h + 40; b < y + 300; b += 62) if (rnd(a * 3 + b) > .35) g.fillRect(a, b, 20, 32); x += w; } }
// miembro grueso con codo/rodilla
function miembro(a, b, c, w, col, sombra) { linea([a, b, c], w + 20); linea([a, b, c], w, col); if (sombra) { g.save(); g.lineCap = 'round'; linea([[a[0] - w * .28, a[1] + 8], [b[0] - w * .28, b[1] + 4], [c[0] - w * .28, c[1]]], w * .2, sombra); g.restore(); } }
const PIJ = '#3f7cf0', PIJ2 = '#2048b0', PIEL = '#ffc69a', PIEL2 = '#e58f63';
function cara(o) {       // cabeza de Capitán Siesta, centrada en 0,0, ~150 de ancho
  forma([[-70, -60], [-76, 20], [-58, 78], [-24, 104], [26, 104], [60, 78], [76, 20], [70, -60]], PIEL, 10);
  g.save(); ruta([[-70, -60], [-76, 20], [-58, 78], [-24, 104], [26, 104], [60, 78], [76, 20], [70, -60]]); g.clip(); g.fillStyle = PIEL2; ruta([[-80, -60], [-52, 10, -44, 60], [-10, 96, 60, 98], [0, 130], [-90, 110]]); g.fill(); g.restore();
  linea([[-14, 88], [0, 80, 14, 88]], 6); elip(-78, 6, 15, 24, PIEL, 9); elip(78, 6, 15, 24, PIEL, 9);
  if (o.furia) { for (const d of [-1, 1]) { forma([[d * 10, 8], [d * 58, -18], [d * 52, 18], [d * 22, 24]], o.brillo ? '#fff36b' : '#fff', 8); if (!o.brillo) circ(d * 34, 7, 8, ROJO, 5); linea([[d * 4, -4], [d * 64, -38]], 18); } }
  else for (const d of [-1, 1]) { linea([[d * 14, 4], [d * 34, 22, d * 56, 2]], 9); linea([[d * 14, -28], [d * 36, -38, d * 60, -26]], 14); for (const q of [24, 38, 50]) linea([[d * q, 12], [d * (q + 4), 23]], 5); }
  linea([[-2, 14], [-14, 40, 6, 42]], 8);
  const b = o.boca || 0;
  if (o.furia) forma([[-42, 58], [42, 52], [38, 80], [-36, 84]], '#fff', 8), [-20, 0, 20].forEach(q => linea([[q, 56], [q, 82]], 5));
  else { elip(4, 64, 15 + b * 20, 7 + b * 24, '#6b1024', 8); if (o.baba) { const l = 26 + Math.sin(o.baba * 2) * 12; linea([[24, 68], [28, 68 + l]], 14); linea([[24, 68], [28, 68 + l]], 6, '#9be6ff'); elip(28, 74 + l, 8, 12, '#9be6ff', 5); } }
  // gorro de dormir
  const v = o.gorro ?? .2; forma([[-84, -46], [-78, -130, 0, -150], [60, -160, 110 + v * 40, -120 + v * 60], [150 + v * 30, -60 + v * 90, 138 + v * 20, 10 + v * 60], [112, -30, 78, -62], [80, -46]], ROJO, 10);
  for (const [a, b, c, d] of [[-40, -112, -30, -60], [10, -146, 30, -66], [70, -134, 66, -66]]) linea([[a, b], [c, d]], 11, '#fff'); forma([[-92, -70], [0, -100, 92, -70], [92, -36], [0, -64, -92, -36]], '#fff', 10); circ(142 + v * 24, 26 + v * 60, 30, '#fff', 10);
}
// héroe. origen: cadera. o.bi/bd/pi/pd = [codo, mano] / [rodilla, pie]
function heroe(x, y, s, r, o = {}) { en(x, y, [s * (o.flip ? -1 : 1), s], r, () => {
  const t = o.t || 0, O = (n, d) => o[n] || d;
  if (o.capa !== 0) { const c = O('capa', [170, 220]); const m = Math.sin(t * 7) * 22; ruta([[-70, -218], [70, -218], [c[0] * .6 + 60, c[1] * .3, c[0] + 130, c[1] + m], [c[0] + 50, c[1] - 30 - m, c[0] - 20, c[1] + 40 + m], [c[0] - 90, c[1] + 6, c[0] - 170, c[1] + 50 - m], [-120, 0, -70, -218]]); pinta(ROJO, 11); g.save(); g.clip(); g.strokeStyle = '#9c1220'; g.lineWidth = 15; for (let i = -14; i < 16; i++) { g.beginPath(); g.moveTo(i * 62, -400); g.lineTo(i * 62 + 200, 700); g.moveTo(-900, i * 62); g.lineTo(900, i * 62 + 60); g.stroke(); } g.restore(); }
  const pie = (k, d) => { const [q, p] = O(k, d); miembro([k === 'pi' ? -36 : 36, 0], q, p, 62, PIJ, PIJ2); en(p[0], p[1], 1, Math.atan2(p[1] - q[1], p[0] - q[0]) - Math.PI / 2, () => { elip(14, 28, 56, 36, '#ff9ec4', 10); elip(-4, -12, 11, 28, '#ff9ec4', 8, -.4); elip(22, -14, 11, 28, '#ff9ec4', 8, .3); circ(34, 20, 5, INK, 0); circ(52, 24, 5, INK, 0); }); };
  pie('pi', [[-60, 110], [-70, 220]]); pie('pd', [[60, 110], [70, 220]]);
  const mano = (k, d) => { const [q, p] = O(k, d), z = k === 'bi' ? -84 : 84; miembro([z, -192], q, p, 58, PIJ, PIJ2); circ(p[0], p[1], 42, '#fff', 10); if (o.puno) for (const w of [-14, 4, 20]) linea([[p[0] + w, p[1] - 24], [p[0] + w + 2, p[1] - 4]], 6); };
  if (!o.biDelante) mano('bi', [[-150, -110], [-120, 0]]);
  const tor = [[-112, -226], [0, -250, 112, -226], [118, -150], [58, -10], [44, 24], [-44, 24], [-58, -10], [-118, -150]];
  forma(tor, PIJ, 11); g.save(); ruta(tor); g.clip(); g.fillStyle = '#fff'; for (let i = 0; i < 26; i++) circ(-110 + rnd(i + 2) * 220, -240 + rnd(i + 50) * 250, 6, '#a9c6ff', 0); g.fillStyle = PIJ2; ruta([[-130, -240], [-70, -140, -40, 40], [-140, 40]]); g.fill(); g.restore();
  circ(0, -140, 54, AMA, 10); g.save(); g.beginPath(); g.arc(0, -140, 49, 0, TAU); g.clip(); circ(0, -140, 38, INK, 0); circ(17, -152, 33, AMA, 0); g.restore();
  forma([[-60, -8], [60, -8], [56, 24], [-56, 24]], AMA, 9);
  if (o.biDelante) mano('bi'); mano('bd', [[150, -110], [120, 0]]);
  en(o.cx || 0, -312 + (o.cy || 0), .95, o.cr || 0, () => cara(o));
}); }
// villano: despertador gigante. origen: centro de la esfera (radio 260)
function robot(x, y, s, r, o = {}) { en(x, y, s, r, () => {
  const t = o.t || 0, z = o.ring ? Math.sin(t * 90) * 7 : 0; g.translate(z, 0);
  const pata = (a, b, c) => { miembro(a, b, c, 56, '#8a93a8', '#59627a'); forma([[c[0] - 80, c[1] + 50], [c[0] - 60, c[1] - 26], [c[0] + 60, c[1] - 26], [c[0] + 80, c[1] + 50]], '#59627a', 12); };
  if (!o.sinPatas) { pata([-130, 210], [-190, 340], [-170, 480]); pata([130, 210], [190, 340], [170, 480]); }
  const garra = (p, d) => { circ(p[0], p[1], 78, ROJO, 13); for (const q of [-34, 0, 34]) linea([[p[0] + q - 6, p[1] - 44], [p[0] + q, p[1] + 2]], 9); };
  const A = o.bi || [[-380, -60], [-430, -260]], B = o.bd || [[380, 0], [430, 180]];
  miembro([-240, 30], A[0], A[1], 60, '#8a93a8', '#59627a'); garra(A[1]); if (!o.bdDelante) { miembro([240, 30], B[0], B[1], 60, '#8a93a8', '#59627a'); garra(B[1]); }
  linea([[0, -270], [z * 6, -390]], 40); linea([[0, -270], [z * 6, -390]], 20, '#8a93a8'); circ(z * 6, -396, 38, INK, 0);
  for (const d of [-1, 1]) en(d * 165, -262, 1, d * .5 + z * .01, () => { ruta([[-125, 30], [-120, -110, 0, -118], [120, -110, 125, 30]]); pinta(AMA, 13); g.save(); g.clip(); trama(-130, -120, 130, 160, '#e08a00', (x) => clamp(-x / 130), 20); g.restore(); circ(0, -124, 20, '#8a93a8', 10); linea([[-60, -20], [-40, -74, 0, -84]], 13, '#fff'); });
  circ(0, 0, 278, ROJO, 15); circ(0, 0, 222, CREMA, 13); g.save(); g.beginPath(); g.arc(0, 0, 216, 0, TAU); g.clip(); trama(-220, -220, 440, 440, '#e9b26e', (x, y) => clamp((y - x) / 420), 22); g.restore();
  for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; linea([[Math.cos(a) * 208, Math.sin(a) * 208], [Math.cos(a) * 184, Math.sin(a) * 184]], i % 3 ? 9 : 16); }
  const m = o.miedo;
  for (const d of [-1, 1]) { if (o.ko) { linea([[d * 80 - 34, -74], [d * 80 + 34, -10]], 18); linea([[d * 80 + 34, -74], [d * 80 - 34, -10]], 18); } else { m ? circ(d * 78, -44, 52, '#fff', 11) : forma([[d * 26, -20], [d * 146, -92], [d * 140, -20], [d * 80, 6]], '#fff', 11); circ(d * 80 + (o.look || 0) * 18, m ? -40 : -34, m ? 11 : 17, m ? INK : ROJO, 6); if (!m) linea([[d * 14, -44], [d * 160, -128]], 26); else linea([[d * 40, -128], [d * 80, -150, d * 124, -116]], 16); } }
  const b = o.boca ?? .6; if (m || o.ko) { elip(0, 96, 74, 26 + b * 36, '#4a0a18', 12); } else { const h = 34 + b * 74; ruta([[-134, 44], [0, 84, 134, 44], [100, 60 + h, 0, 64 + h], [-100, 60 + h, -134, 44]]); pinta('#4a0a18', 12); g.save(); g.clip(); g.fillStyle = '#fff'; g.beginPath(); for (let i = -4; i < 5; i++) { g.moveTo(i * 34 - 17, 38); g.lineTo(i * 34, 98); g.lineTo(i * 34 + 17, 38); g.moveTo(i * 34 - 17, 80 + h); g.lineTo(i * 34, 34 + h); g.lineTo(i * 34 + 17, 80 + h); } g.fill(); g.restore(); }
  if (o.sudor) for (let i = 0; i < 5; i++) { const k = (t * 1.6 + i / 5) % 1; elip(-190 + i * 95, -170 + k * 130 + Math.abs(i - 2) * 30, 13, 22, '#7fdcff', 7); }
  if (o.grieta) linea([[-10, -216], [30, -140], [-24, -96], [40, -20], [0, 40], [60, 130], [20, 216]], 12);
  if (o.bdDelante) { miembro([200, 60], B[0], B[1], 70, '#8a93a8', '#59627a'); garra(B[1]); }
}); }
function abuela(x, y, s, o = {}) { en(x, y, s, o.r || 0, () => {
  forma([[-190, 420], [-170, 170], [-70, 110], [70, 110], [170, 170], [190, 420]], '#8d4bc2', 12); for (let i = 0; i < 9; i++) circ(-140 + (i * 67) % 290, 210 + (i % 3) * 70, 15, '#ffd0ea', 0);
  circ(0, -185, 74, '#e9e6f2', 12); circ(0, -10, 158, '#e9e6f2', 12); ruta([[-120, -40], [-128, 60, -60, 122], [0, 152, 60, 122], [128, 60, 120, -40], [0, -110, -120, -40]]); pinta(PIEL, 11);
  for (const d of [-1, 1]) { circ(d * 54, 4, 44, '#fff', 11); circ(d * 54 + (o.look?.[0] || 0) * 18, 4 + (o.look?.[1] || 0) * 18, o.susto ? 9 : 15, INK, 0); linea([[d * 28, -62], [d * 58, o.susto ? -84 : -58, d * 92, -54]], 12, '#b9b2cc'); elip(d * 82, 62, 20, 12, '#ff9d8c', 0); } linea([[-12, 0], [12, 0]], 10);
  linea([[-6, 34], [-16, 52, 6, 52]], 8); const b = o.boca || 0; b > .1 ? elip(0, 88, 34, 10 + b * 26, '#6b1024', 9) : linea([[-28, 84], [0, 92, 28, 84]], 9);
  if (o.dedo) { miembro([150, 230], [230, 130], [205, -10 + (o.bob || 0)], 52, '#8d4bc2'); linea([[205, -40 + (o.bob || 0)], [208, -120 + (o.bob || 0)]], 42); linea([[205, -40 + (o.bob || 0)], [208, -120 + (o.bob || 0)]], 24, PIEL); circ(205, -26 + (o.bob || 0), 36, PIEL, 10); }
  if (o.shh) { miembro([150, 250], [150, 210], [40, 160], 50, '#8d4bc2'); linea([[14, 150], [4, 70]], 42); linea([[14, 150], [4, 70]], 24, PIEL); circ(22, 158, 34, PIEL, 10); }
  if (o.manos) for (const d of [-1, 1]) { miembro([d * 150, 230], [d * 210, 150], [d * 140, 66], 50, '#8d4bc2'); circ(d * 134, 56, 36, PIEL, 10); }
}); }
function zetas(x, y, t, s = 1) { for (let i = 0; i < 4; i++) { const k = (t * .55 + i / 4) % 1; g.globalAlpha = Math.min(1, (1 - k) * 3); rotulo('Z', x + k * 170 * s + Math.sin(k * 7) * 24, y - k * 300 * s, (50 + k * 80) * s, .2 - k * .4, '#fff', 1, '#8fd4ff'); g.globalAlpha = 1; } }
