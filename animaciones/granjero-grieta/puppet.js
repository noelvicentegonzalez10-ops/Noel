// Granjero de papel: todo se dibuja plano, en coordenadas de "hoja" (pies en 140,1065; 400 px = 1 unidad de mundo)
const INK = '#2e1a10', CREAM = '#fff0d6', BORDER = '#fbeedb';
let ctx; const O = 8; // grosor de contorno
const path = f => { ctx.beginPath(); f(ctx); };
const fs = (fill, w = O) => { if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (w) { ctx.strokeStyle = INK; ctx.lineWidth = w; ctx.stroke(); } };
const lin = (x0, y0, x1, y1, ...s) => { const g = ctx.createLinearGradient(x0, y0, x1, y1); s.forEach(([o, c]) => g.addColorStop(o, c)); return g; };
const rad = (x, y, r, ...s) => { const g = ctx.createRadialGradient(x, y, 0, x, y, r); s.forEach(([o, c]) => g.addColorStop(o, c)); return g; };
const R = i => { const s = Math.sin(i * 127.1 + 3.3) * 43758.5; return s - Math.floor(s); };
const deg = Math.PI / 180;

function hose(pts, w, fill, dash) { // extremidad de goma con rayas
  const p = () => { ctx.beginPath(); ctx.moveTo(...pts[0]); pts.length === 4 ? ctx.bezierCurveTo(...pts[1], ...pts[2], ...pts[3]) : pts.slice(1).forEach(q => ctx.lineTo(...q)); };
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  p(); ctx.strokeStyle = INK; ctx.lineWidth = w + 9; ctx.stroke(); p(); ctx.strokeStyle = fill; ctx.lineWidth = w; ctx.stroke();
  if (dash) { ctx.lineCap = 'butt'; ctx.setLineDash(dash); p(); ctx.strokeStyle = '#5b351d'; ctx.lineWidth = w; ctx.stroke(); ctx.setLineDash([]); ctx.lineCap = 'round'; }
}
function hand(x, y, r = 11) { path(c => c.arc(x, y, r, 0, 7)); fs('#f7c9a4', 5.5); }

export function legs(P) {
  for (const [dx, k, sh] of [[-15, .6, '#cdb18d'], [13, 1, '#ecd3ab']]) {
    const hx = 132 + dx + P.lean * .4, kx = 137 + dx * 1.05 + P.squash * 110 * k + 9 * k + 1, ky = 925 + P.squash * 40;
    hose([[hx, 800 + P.dy], [kx, ky], [140 + dx, 1046]], 10, sh);
    path(c => c.arc(kx, ky, 7.5, 0, 7)); fs(sh, 4);                                    // rodilla articulada
    for (const y of [985, 1003, 1021]) { const x = kx + (140 + dx - kx) * (y - ky) / (1046 - ky); path(c => { c.moveTo(x - 6, y - 2); c.lineTo(x + 6, y + 3); }); ctx.strokeStyle = '#7a4a28'; ctx.lineWidth = 5; ctx.stroke(); }
    path(c => { const x = 140 + dx; c.moveTo(x - 11, 1044); c.quadraticCurveTo(x + 6, 1036, x + 32, 1052); c.quadraticCurveTo(x + 38, 1063, x + 28, 1064); c.lineTo(x - 10, 1064); c.closePath(); }); fs(k < 1 ? '#6e4527' : '#93602f', 6);
  }
}
export function backArm(P) { const [bx, by] = P.bowl; hose([[150, 640 + P.dy], [165, 740], [bx - 95, by + 40], [bx - 52, by + 18]], 13, CREAM, [9, 10]); }

export function body(P) {
  ctx.save(); ctx.translate(135, 812 + P.dy); ctx.rotate(P.lean * .12 * deg); ctx.scale(1 + P.squash * .5, 1 - P.squash * .5); ctx.translate(-135, -812);
  // cuello de palo
  path(c => c.rect(131, 535, 20, 62)); fs(lin(0, 540, 0, 595, [0, '#c98a62'], [1, '#f0b58c']), 7);
  const shape = c => { c.moveTo(97, 592); c.quadraticCurveTo(139, 580, 182, 592); c.bezierCurveTo(196, 640, 212, 730, 214, 778); c.quadraticCurveTo(215, 812, 188, 815); c.lineTo(84, 815); c.quadraticCurveTo(56, 811, 58, 778); c.bezierCurveTo(62, 720, 80, 640, 97, 592); c.closePath(); };
  path(shape); fs('#fff0d6', 0); ctx.save(); ctx.clip();
  ctx.fillStyle = '#5b351d'; for (let i = 0; i < 9; i++) { const y = 612 + i * 23.5; ctx.beginPath(); ctx.moveTo(40, y + R(i) * 3); ctx.quadraticCurveTo(140, y + 9, 230, y - 1 + R(i + 5) * 3); ctx.lineTo(230, y + 10 + R(i + 9) * 2); ctx.quadraticCurveTo(140, y + 20, 40, y + 11); ctx.fill(); }
  ctx.fillStyle = lin(60, 0, 215, 0, [0, 'rgba(60,40,50,.42)'], [.35, 'rgba(60,40,50,0)'], [.8, 'rgba(255,240,200,.0)'], [1, 'rgba(255,250,225,.28)']); ctx.fillRect(40, 560, 200, 270);
  ctx.fillStyle = lin(0, 690, 0, 815, [0, 'rgba(50,45,65,0)'], [1, 'rgba(50,45,65,.38)']); ctx.fillRect(40, 560, 200, 270);
  ctx.restore(); path(shape); fs(null, 10);
  // cuello de la tunica
  path(c => c.ellipse(140, 592, 40, 10, 0, 0, 7)); fs('#a98566', 6.5); path(c => c.rect(133, 570, 16, 21)); fs('#e6aa80', 0); path(c => { c.moveTo(131, 570); c.lineTo(131, 592); c.moveTo(151, 570); c.lineTo(151, 592); }); ctx.lineWidth = 7; ctx.strokeStyle = INK; ctx.lineCap = 'butt'; ctx.stroke(); ctx.lineCap = 'round';
  // cinturon de cuerda
  const rope = (f, a) => { path(f); ctx.strokeStyle = INK; ctx.lineWidth = 17; ctx.stroke(); path(f); ctx.strokeStyle = '#cf9440'; ctx.lineWidth = 10; ctx.stroke(); path(f); ctx.setLineDash([3, 8]); ctx.strokeStyle = '#8a5a20'; ctx.lineCap = 'butt'; ctx.stroke(); ctx.setLineDash([]); ctx.lineCap = 'round'; };
  rope(c => { c.moveTo(63, 763); c.quadraticCurveTo(140, 778, 209, 762); });
  const sw = P.swing; rope(c => { c.moveTo(182, 770); c.quadraticCurveTo(176 + sw * .4, 788, 171 + sw, 806); }); rope(c => { c.moveTo(184, 770); c.quadraticCurveTo(192 + sw * .4, 788, 194 + sw, 803); }); path(c => c.arc(183, 768, 9, 0, 7)); fs('#dba24c', 6);
  ctx.restore();
}
export function head(P) {
  ctx.save(); ctx.translate(142 + P.lean * 1.0, 560 + P.dy * 1.25 + P.squash * 60); ctx.rotate(P.tilt * deg); ctx.scale(1 + P.squash * .55, 1 - P.squash * .55); ctx.translate(-142, -560);
  const shape = c => { c.moveTo(78, 330); c.bezierCurveTo(52, 370, 34, 425, 36, 480); c.bezierCurveTo(37, 535, 72, 553, 150, 554); c.bezierCurveTo(230, 555, 262, 535, 264, 478); c.bezierCurveTo(265, 420, 252, 365, 226, 325); c.closePath(); };
  path(shape); fs(lin(40, 340, 265, 545, [0, '#f2bd92'], [.55, '#f8c69d'], [1, '#f0a684']), 0); ctx.save(); ctx.clip();
  ctx.fillStyle = lin(36, 0, 120, 0, [0, 'rgba(150,80,60,.42)'], [1, 'rgba(150,80,60,0)']); ctx.fillRect(20, 300, 260, 270);
  ctx.fillStyle = lin(0, 490, 0, 556, [0, 'rgba(190,90,70,0)'], [1, 'rgba(180,85,70,.42)']); ctx.fillRect(20, 300, 260, 270);
  ctx.fillStyle = lin(0, 330, 0, 385, [0, 'rgba(110,55,40,.5)'], [1, 'rgba(110,55,40,0)']); ctx.fillRect(20, 300, 260, 270);
  ctx.fillStyle = rad(182, 482, 34, [0, 'rgba(236,105,85,.42)'], [1, 'rgba(236,105,85,0)']); ctx.fillRect(130, 430, 110, 110);
  ctx.fillStyle = rad(230, 370, 70, [0, 'rgba(230,255,240,.35)'], [1, 'rgba(230,255,240,0)']); ctx.fillRect(150, 300, 130, 150);
  // barba de pocos dias
  for (let i = 0; i < 74; i++) { const x = 128 + R(i) * 128, y = 494 + R(i + 80) * 50; if (Math.hypot((x - 209) / 25, (y - 487) / 13) < 1) continue; ctx.save(); ctx.translate(x, y); ctx.rotate(1.1 + R(i + 9)); ctx.fillStyle = 'rgba(88,50,34,.62)'; ctx.fillRect(-2.4, -1, 4.8, 2.1); ctx.restore(); }
  ctx.restore(); path(shape); fs(null, 11);
  // ojo pequeno de parpado pesado
  const ex = 203, ey = 432, b = P.blink; ctx.lineCap = 'round';
  if (b > .75) { path(c => { c.moveTo(ex - 23, ey + 4); c.quadraticCurveTo(ex, ey + 17, ex + 21, ey + 3); }); ctx.strokeStyle = INK; ctx.lineWidth = 6.5; ctx.stroke(); }
  else { const lid = ey - 1 + b * 16; const eye = c => { c.moveTo(ex - 22, lid); c.lineTo(ex + 20, lid); c.bezierCurveTo(ex + 21, ey + 33, ex - 21, ey + 33, ex - 22, lid); c.closePath(); };
    path(eye); fs('#fffaf0', 0); ctx.save(); ctx.clip(); path(c => c.arc(ex + 5 + P.look[0], ey + 5 + P.look[1], 10.5, 0, 7)); fs('#24140d', 0); path(c => c.arc(ex + 9 + P.look[0], ey + 5 + P.look[1], 2.8, 0, 7)); fs('#fff', 0); ctx.restore(); path(eye); fs(null, 5);
    path(c => { c.moveTo(ex - 27, lid - 1); c.lineTo(ex + 23, lid); }); ctx.strokeStyle = INK; ctx.lineWidth = 7.5; ctx.stroke(); }
  path(c => { c.moveTo(ex - 22, ey + 31); c.quadraticCurveTo(ex - 8, ey + 38, ex + 4, ey + 34); }); ctx.strokeStyle = 'rgba(190,95,75,.65)'; ctx.lineWidth = 3; ctx.stroke(); // ojera
  // ceja
  const bw = P.brow; path(c => { c.moveTo(ex - 18, ey - 33 - bw); c.quadraticCurveTo(ex, ey - 50 - bw * 1.3, ex + 23, ey - 39 - bw); }); ctx.strokeStyle = INK; ctx.lineWidth = 8.5; ctx.stroke();
  // nariz de boton
  path(c => c.ellipse(240, 456, 11.5, 10, 0, 0, 7)); fs('#f58d8a', 5); path(c => c.arc(243, 452, 2.6, 0, 7)); fs('#ffd9d2', 0);
  // boca
  const m = P.smile; path(c => { c.moveTo(194, 486 - m * 5); c.quadraticCurveTo(209, 486 + m * 17, 224, 484 - m * 7); }); ctx.strokeStyle = INK; ctx.lineWidth = 8; ctx.stroke();
  hat(P); ctx.restore();
}
function hat(P) {
  ctx.save(); ctx.translate(148, 338); ctx.rotate((6 + P.hat) * deg); const w = 99, h = 84;
  const side = c => { c.moveTo(-w + 5, -h); c.lineTo(-w, 0); c.bezierCurveTo(-w * .6, 24, w * .6, 24, w, 0); c.lineTo(w - 5, -h); c.closePath(); };
  path(side); fs(lin(-w, 0, w, 0, [0, '#b98436'], [.3, '#e2b25a'], [.75, '#f3cf7c'], [1, '#e9c26b']), 0); ctx.save(); ctx.clip();
  for (let r = 0; r < 7; r++) for (let i = -10; i < 11; i++) { const x = i * 10 + (r % 2) * 5, y = -h + 6 + r * 13 + 17 * (1 - (x / w) ** 2); ctx.strokeStyle = (i + r) % 2 ? 'rgba(125,78,25,.62)' : 'rgba(255,238,170,.7)'; ctx.lineWidth = 2.6; ctx.beginPath(); ctx.moveTo(x - 5, y + 4); ctx.lineTo(x + 5, y - 4); ctx.stroke(); }
  for (let r = 1; r < 7; r++) { ctx.strokeStyle = 'rgba(110,65,22,.5)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-w, -h + r * 13); ctx.quadraticCurveTo(0, -h + r * 13 + 34, w, -h + r * 13); ctx.stroke(); }
  path(c => { c.moveTo(-w - 5, -33); c.quadraticCurveTo(0, 2, w + 5, -33); c.lineTo(w + 5, -7); c.quadraticCurveTo(0, 28, -w - 5, -7); c.closePath(); }); fs(lin(-w, 0, w, 0, [0, '#4a2814'], [.7, '#7b4a28'], [1, '#6a3d20']), 5);
  ctx.restore(); path(side); fs(null, 10);
  const e = c => c.ellipse(0, -h, w - 5, 19, 0, 0, 7); path(e); fs('#f7dc94', 0); ctx.save(); ctx.clip(); for (let k = 1; k < 6; k++) { path(c => c.ellipse(0, -h, (w - 5) * k / 6, 19 * k / 6, 0, 0, 7)); ctx.strokeStyle = 'rgba(150,98,36,.55)'; ctx.lineWidth = 2.4; ctx.stroke(); } ctx.restore(); path(e); fs(null, 8);
  ctx.lineCap = 'round'; for (const [x, y, a, b] of [[-w, -2, -13, 7], [-w + 4, 4, -9, 13], [w, -3, 12, 8], [w - 6, 5, 8, 12], [-w + 5, -h - 2, -10, -9]]) for (const [cx, l] of [[INK, 8], ['#efca78', 3.4]]) { path(c => { c.moveTo(x, y); c.lineTo(x + a, y + b); }); ctx.strokeStyle = cx; ctx.lineWidth = l; ctx.stroke(); }
  ctx.restore();
}
export function bowl(P, t) {
  const [x, y] = P.bowl; ctx.save(); ctx.translate(x, y); ctx.rotate(P.bowlTilt * deg); const w = 66;
  const b = c => { c.moveTo(-w, 0); c.bezierCurveTo(-w + 6, 40, -32, 50, 0, 50); c.bezierCurveTo(32, 50, w - 6, 40, w, 0); c.closePath(); };
  path(b); fs(lin(-w, 0, w, 40, [0, '#8a4f26'], [.6, '#c47d42'], [1, '#dd9b58']), 0); ctx.save(); ctx.clip(); ctx.strokeStyle = 'rgba(80,40,16,.55)'; ctx.lineWidth = 2.6; for (const k of [22, 32, 42]) { path(c => { c.moveTo(-w, k - 14); c.bezierCurveTo(-20, k + 11, 20, k + 5, w, k - 14); }); ctx.stroke(); } ctx.fillStyle = 'rgba(60,25,20,.28)'; ctx.fillRect(-w, 36, 140, 20); ctx.restore(); path(b); fs(null, O);
  const rim = c => c.ellipse(0, 0, w, 17, 0, 0, 7); path(rim); fs('#e5a964', 0); path(rim); fs(null, 7);
  const inn = c => c.ellipse(0, 1.5, w - 9, 11.5, 0, 0, 7); path(inn); fs('#6b3a1b', 0); ctx.save(); ctx.clip(); const lv = 2 + P.level * 6;
  path(c => c.ellipse(0, lv, w - 11, 11, 0, 0, 7)); fs(lin(-50, 0, 50, 0, [0, '#4fb3cf'], [1, '#a5ecf2']), 0); for (let k = 0; k < 2; k++) { const q = (t * 2.2 + k * .5) % 1; path(c => c.ellipse(12, lv, 46 * q, 9 * q, 0, 0, 7)); ctx.strokeStyle = `rgba(240,255,255,${.85 * (1 - q)})`; ctx.lineWidth = 3; ctx.stroke(); } ctx.restore(); path(inn); fs(null, 4);
  ctx.restore(); hand(x - 57, y + 17, 12);
}
export function arm(P) {
  const s = [137 + P.lean * .75, 622 + P.dy], h = P.hand, d = Math.hypot(h[0] - s[0], h[1] - s[1]), sag = Math.sqrt(Math.max(0, 215 ** 2 - d * d)) * .52 + 14, w = P.wob;
  hose([s, [s[0] + (h[0] - s[0]) * .22 + 4, s[1] + (h[1] - s[1]) * .1 + sag + w], [s[0] + (h[0] - s[0]) * .74, s[1] + (h[1] - s[1]) * .72 + sag * .85 - w], h], 14, CREAM, [9, 10]);
}
export const SL = 118; // largo mano -> centro de la cuchara
export function spoon(P) {
  ctx.save(); ctx.translate(...P.hand); ctx.rotate(P.ang * deg); const st = P.stretch; ctx.scale(st, 1 / Math.sqrt(st));
  const hd = c => { c.moveTo(-27, -4.5); c.lineTo(SL - 26, -5); c.lineTo(SL - 26, 6); c.lineTo(-27, 5.5); c.closePath(); }; path(hd); fs('#c0713a', 7); path(hd); fs('#d98d50', 0);
  path(c => { c.moveTo(-20, 3); c.lineTo(SL - 30, 3.5); }); ctx.strokeStyle = 'rgba(110,55,22,.6)'; ctx.lineWidth = 2.5; ctx.stroke();
  const bw = c => c.ellipse(SL, 0, 31, 20, 0, 0, 7); path(bw); fs(lin(SL, -20, SL, 20, [0, '#e59c5c'], [1, '#a95f2d']), 7); path(c => c.ellipse(SL + 1, -1.5, 23, 13, 0, 0, 7)); fs('#7d431f', 3);
  if (P.fill > .02) { const f = P.fill; ctx.save(); ctx.translate(SL + 1 + P.slide * 18, -3); path(c => { c.moveTo(-22 * f, 2); c.bezierCurveTo(-22 * f, -17 * f - P.jig, 20 * f, -20 * f + P.jig, 22 * f, 2); c.bezierCurveTo(16 * f, 13 * f, -16 * f, 13 * f, -22 * f, 2); }); fs(lin(0, -14, 0, 12, [0, '#c9f7f6'], [1, '#56bdd8']), 4.5); path(c => { c.moveTo(-10 * f, -6 * f); c.quadraticCurveTo(-2, -12 * f, 6 * f, -10 * f); }); ctx.strokeStyle = '#fff'; ctx.lineWidth = 3.4 * f; ctx.stroke(); ctx.restore(); }
  ctx.restore();
  hand(P.hand[0], P.hand[1], 13); ctx.save(); ctx.translate(...P.hand); ctx.rotate(P.ang * deg); path(c => c.ellipse(5, -11, 8.5, 5.5, -.5, 0, 7)); fs('#fbd3b1', 4.5); ctx.restore();
}
export function drop(x, y, r, a) { ctx.save(); ctx.translate(x, y); ctx.rotate(a); path(c => { c.moveTo(0, -r * 1.9); c.bezierCurveTo(r * .5, -r * .8, r, -r * .3, r, r * .15); c.arc(0, r * .15, r, 0, Math.PI); c.bezierCurveTo(-r, -r * .3, -r * .5, -r * .8, 0, -r * 1.9); c.closePath(); }); fs(lin(0, -r, 0, r, [0, '#d4faf8'], [1, '#4db6d6']), Math.max(2.6, r * .42)); path(c => c.ellipse(-r * .35, r * .1, r * .2, r * .38, .3, 0, 7)); fs('#fff', 0); ctx.restore(); }
export function pour(a, b, k0, k1, w) { // chorro entre cuchara y grieta (tramo k0..k1)
  const c1 = [a[0] + (b[0] - a[0]) * .75, a[1] - 7], pt = t => { const u = 1 - t; return [u * u * a[0] + 2 * u * t * c1[0] + t * t * b[0], u * u * a[1] + 2 * u * t * c1[1] + t * t * b[1]]; };
  const go = (c, l) => { ctx.beginPath(); for (let i = 0; i <= 12; i++) ctx.lineTo(...pt(k0 + (k1 - k0) * i / 12)); ctx.strokeStyle = c; ctx.lineWidth = l; ctx.lineCap = ctx.lineJoin = 'round'; ctx.stroke(); };
  go(INK, w + 8); go('#62c4dc', w); go('#d2f8f8', w * .4);
}
export function splash(x, y, k) { for (let i = 0; i < 6; i++) { const a = (-165 + i * 30) * deg, r0 = 24 + 22 * k, r1 = r0 + 17 * (1 - k); path(c => { c.moveTo(x + Math.cos(a) * r0, y + Math.sin(a) * r0); c.lineTo(x + Math.cos(a) * r1, y + Math.sin(a) * r1); }); ctx.lineCap = 'round'; ctx.strokeStyle = INK; ctx.lineWidth = 9 * (1 - k * .6); ctx.stroke(); ctx.strokeStyle = '#d9fbfa'; ctx.lineWidth = 4 * (1 - k * .6); ctx.stroke(); } }
export const use = c => { ctx = c; }; export { BORDER, R };
