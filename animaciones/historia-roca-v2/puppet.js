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

export function legs(P, K = {}) {
  const c1 = K.leg || ['#cdb18d', '#ecd3ab'], sit = P.sit || 0;
  for (const [dx, k, sh] of [[-15 - (P.wide || 0), .6, c1[0]], [13 + (P.wide || 0), 1, c1[1]]]) {
    const st = (P.walk ? Math.sin(P.walk + (k < 1 ? Math.PI : 0)) : 0), up = P.walk ? Math.max(0, Math.cos(P.walk + (k < 1 ? Math.PI : 0))) * 26 : 0, F = 140 + dx + st * (P.stride || 42) + sit * 58, Y = 1046 - up;
    const hx = 132 + dx + P.lean * .4, kx = 137 + dx * 1.05 + P.squash * 110 * k + 9 * k + 1 + st * 24 + up * .7 + sit * 66, ky = 925 + P.squash * 40 - up * .4 + sit * 6;
    hose([[hx, 800 + P.dy], [kx, ky], [F, Y]], 10, sh);
    path(c => c.arc(kx, ky, 7.5, 0, 7)); fs(sh, 4);                                    // rodilla articulada
    for (const y of K.leg ? [] : [985, 1003, 1021]) { const x = kx + (F - kx) * (y - ky) / (Y - ky); path(c => { c.moveTo(x - 6, y - 2); c.lineTo(x + 6, y + 3); }); ctx.strokeStyle = '#7a4a28'; ctx.lineWidth = 5; ctx.stroke(); }
    path(c => { const x = F, y = Y - 1046; c.moveTo(x - 11, 1044 + y); c.quadraticCurveTo(x + 6, 1036 + y, x + 32, 1052 + y); c.quadraticCurveTo(x + 38, 1063 + y, x + 28, 1064 + y); c.lineTo(x - 10, 1064 + y); c.closePath(); }); fs(k < 1 ? '#6e4527' : '#93602f', 6);
  }
}
export function backArm(P) { const [bx, by] = P.bowl; hose([[150, 640 + P.dy], [165, 740], [bx - 95, by + 40], [bx - 52, by + 18]], 13, CREAM, [9, 10]); }

export function body(P, K = {}) {
  const w = K.w || 1, X = x => 139 + (x - 139) * w;
  ctx.save(); ctx.translate(135, 812 + P.dy); ctx.rotate(P.lean * .12 * deg); ctx.scale(1 + P.squash * .5, 1 - P.squash * .5); ctx.translate(-135, -812);
  // cuello de palo
  path(c => c.rect(131, 535, 20, 62)); fs(lin(0, 540, 0, 595, [0, '#c98a62'], [1, '#f0b58c']), 7);
  const sw_ = w > 1 ? 1.12 : 1, Y = x => 139 + (x - 139) * sw_, shape = c => { c.moveTo(Y(97), 592); c.quadraticCurveTo(139, 580, Y(182), 592); c.bezierCurveTo(X(192), 635, X(212), 730, X(214), 778); c.quadraticCurveTo(X(215), 812, X(188), 815); c.lineTo(X(84), 815); c.quadraticCurveTo(X(56), 811, X(58), 778); c.bezierCurveTo(X(62), 720, X(84), 635, Y(97), 592); c.closePath(); };
  path(shape); fs(K.cloth || '#fff0d6', 0); ctx.save(); ctx.clip();
  if (K.pattern) K.pattern(P, X); else { ctx.fillStyle = '#5b351d'; for (let i = 0; i < 9; i++) { const y = 612 + i * 23.5; ctx.beginPath(); ctx.moveTo(40, y + R(i) * 3); ctx.quadraticCurveTo(140, y + 9, 230, y - 1 + R(i + 5) * 3); ctx.lineTo(230, y + 10 + R(i + 9) * 2); ctx.quadraticCurveTo(140, y + 20, 40, y + 11); ctx.fill(); } }
  ctx.fillStyle = lin(X(60), 0, X(215), 0, [0, 'rgba(60,40,50,.42)'], [.35, 'rgba(60,40,50,0)'], [.8, 'rgba(255,240,200,.0)'], [1, 'rgba(255,250,225,.28)']); ctx.fillRect(-60, 560, 400, 270);
  ctx.fillStyle = lin(0, 690, 0, 815, [0, 'rgba(50,45,65,0)'], [1, 'rgba(50,45,65,.38)']); ctx.fillRect(-60, 560, 400, 270);
  ctx.restore(); path(shape); fs(null, 10);
  // cuello de la tunica
  path(c => c.ellipse(140, 592, 40, 10, 0, 0, 7)); fs('#a98566', 6.5); path(c => c.rect(133, 570, 16, 21)); fs('#e6aa80', 0); path(c => { c.moveTo(131, 570); c.lineTo(131, 592); c.moveTo(151, 570); c.lineTo(151, 592); }); ctx.lineWidth = 7; ctx.strokeStyle = INK; ctx.lineCap = 'butt'; ctx.stroke(); ctx.lineCap = 'round';
  if (K.over) { K.over(P, X); ctx.restore(); return; }
  // cinturon de cuerda
  const rope = (f, a) => { path(f); ctx.strokeStyle = INK; ctx.lineWidth = 17; ctx.stroke(); path(f); ctx.strokeStyle = '#cf9440'; ctx.lineWidth = 10; ctx.stroke(); path(f); ctx.setLineDash([3, 8]); ctx.strokeStyle = '#8a5a20'; ctx.lineCap = 'butt'; ctx.stroke(); ctx.setLineDash([]); ctx.lineCap = 'round'; };
  rope(c => { c.moveTo(63, 763); c.quadraticCurveTo(140, 778, 209, 762); });
  const sw = P.swing; rope(c => { c.moveTo(182, 770); c.quadraticCurveTo(176 + sw * .4, 788, 171 + sw, 806); }); rope(c => { c.moveTo(184, 770); c.quadraticCurveTo(192 + sw * .4, 788, 194 + sw, 803); }); path(c => c.arc(183, 768, 9, 0, 7)); fs('#dba24c', 6);
  ctx.restore();
}
export function head(P, K = {}) {
  ctx.save(); ctx.translate(142 + P.lean * 1.0, 560 + P.dy * 1.25 + P.squash * 60); ctx.rotate(P.tilt * deg); ctx.scale(1 + P.squash * .55, 1 - P.squash * .55); ctx.translate(-142, -560);
  const shape = c => { c.moveTo(78, 330); c.bezierCurveTo(52, 370, 34, 425, 36, 480); c.bezierCurveTo(37, 535, 72, 553, 150, 554); c.bezierCurveTo(230, 555, 262, 535, 264, 478); c.bezierCurveTo(265, 420, 252, 365, 226, 325); c.closePath(); };
  const SK = lin(40, 340, 265, 545, ...(K.skin || [[0, '#f2bd92'], [.55, '#f8c69d'], [1, '#f0a684']])); if (P.nohat) { path(c => { c.moveTo(77, 345); c.bezierCurveTo(92, 262, 208, 258, 228, 345); c.closePath(); }); fs(SK, 11); for (const [x, a] of [[138, -16], [152, 4], [166, 20]]) { path(c => { c.moveTo(x, 284); c.quadraticCurveTo(x + a * .2, 262, x + a, 250); }); ctx.strokeStyle = INK; ctx.lineWidth = 4.5; ctx.stroke(); } }
  path(shape); fs(lin(40, 340, 265, 545, ...(K.skin || [[0, '#f2bd92'], [.55, '#f8c69d'], [1, '#f0a684']])), 0); ctx.save(); ctx.clip();
  ctx.fillStyle = lin(36, 0, 120, 0, [0, 'rgba(150,80,60,.42)'], [1, 'rgba(150,80,60,0)']); ctx.fillRect(20, 300, 260, 270);
  ctx.fillStyle = lin(0, 490, 0, 556, [0, 'rgba(190,90,70,0)'], [1, 'rgba(180,85,70,.42)']); ctx.fillRect(20, 300, 260, 270);
  if (!P.nohat) { ctx.fillStyle = lin(0, 330, 0, 385, [0, 'rgba(110,55,40,.5)'], [1, 'rgba(110,55,40,0)']); ctx.fillRect(20, 300, 260, 270); }
  if (!P.front) ctx.fillStyle = rad(182, 482, 34, [0, 'rgba(236,105,85,.42)'], [1, 'rgba(236,105,85,0)']); ctx.fillRect(130, 430, 110, 110);
  ctx.fillStyle = rad(230, 370, 70, [0, 'rgba(230,255,240,.35)'], [1, 'rgba(230,255,240,0)']); ctx.fillRect(150, 300, 130, 150);
  // barba de pocos dias
  if (P.front) for (const x of [88, 212]) { ctx.fillStyle = rad(x, 486, 30, [0, 'rgba(236,105,85,.42)'], [1, 'rgba(236,105,85,0)']); ctx.fillRect(x - 40, 440, 80, 90); }
  if (!K.smooth) for (let i = 0; i < 74; i++) { const x = (P.front ? 78 : 128) + R(i) * (P.front ? 148 : 128), y = 494 + R(i + 80) * 50; if (Math.hypot((x - (P.front ? 150 : 209)) / 25, (y - 487) / 13) < 1) continue; ctx.save(); ctx.translate(x, y); ctx.rotate(1.1 + R(i + 9)); ctx.fillStyle = 'rgba(88,50,34,.62)'; ctx.fillRect(-2.4, -1, 4.8, 2.1); ctx.restore(); }
  ctx.restore(); if (P.nohat) { ctx.fillStyle = SK; ctx.fillRect(86, 316, 134, 34); path(c => { c.moveTo(77, 345); c.bezierCurveTo(52, 385, 34, 425, 36, 480); c.bezierCurveTo(37, 535, 72, 553, 150, 554); c.bezierCurveTo(230, 555, 262, 535, 264, 478); c.bezierCurveTo(265, 420, 252, 375, 228, 345); }); fs(null, 11); } else { path(shape); fs(null, 11); }
  face(P, K); if (!P.nohat) (K.hat || hat)(P); ctx.restore();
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
  if (P.level > 0) { path(c => c.ellipse(0, lv, w - 11, 11, 0, 0, 7)); fs(lin(-50, 0, 50, 0, [0, '#4fb3cf'], [1, '#a5ecf2']), 0); for (let k = 0; k < 2; k++) { const q = (t * 2.2 + k * .5) % 1; path(c => c.ellipse(12, lv, 46 * q, 9 * q, 0, 0, 7)); ctx.strokeStyle = `rgba(240,255,255,${.85 * (1 - q)})`; ctx.lineWidth = 3; ctx.stroke(); } } ctx.restore(); path(inn); fs(null, 4);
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

/* ---------- CARAS: perfil y frente, varios gestos ---------- */
function eye(ex, ey, P) {
  const m = P.eye || 'lid', b = P.blink || 0; ctx.lineCap = 'round';
  const line = (f, w = 6.5) => { path(f); ctx.strokeStyle = INK; ctx.lineWidth = w; ctx.stroke(); };
  if (m === 'laugh') return line(c => { c.moveTo(ex - 22, ey + 12); c.quadraticCurveTo(ex, ey - 16, ex + 21, ey + 12); }, 7.5);
  if (m === 'closed' || b > .75) return line(c => { c.moveTo(ex - 23, ey + 4); c.quadraticCurveTo(ex, ey + 17, ex + 21, ey + 3); });
  if (m === 'squeeze') return line(c => { c.moveTo(ex - 18, ey - 9); c.lineTo(ex + 12, ey + 4); c.lineTo(ex - 18, ey + 16); }, 7);
  if (m === 'wide' || m === 'sad') { const r = m === 'wide' ? 25 : 23; path(c => c.arc(ex, ey + 3, r, 0, 7)); fs('#fffaf0', 6); path(c => c.arc(ex + P.look[0], ey + 4 + P.look[1], m === 'wide' ? 7.5 : 14, 0, 7)); fs('#24140d', 0); path(c => c.arc(ex + 4 + P.look[0], ey - 1 + P.look[1], m === 'wide' ? 2.4 : 5, 0, 7)); fs('#fff', 0); if (m === 'sad') { path(c => c.arc(ex - 5 + P.look[0], ey + 9 + P.look[1], 2.6, 0, 7)); fs('#fff', 0); } return; }
  const lid = ey - 1 + b * 16, e = c => { c.moveTo(ex - 22, lid); c.lineTo(ex + 20, lid); c.bezierCurveTo(ex + 21, ey + 33, ex - 21, ey + 33, ex - 22, lid); c.closePath(); };
  path(e); fs('#fffaf0', 0); ctx.save(); ctx.clip(); const o = P.front ? -1 : 5; path(c => c.arc(ex + o + P.look[0], ey + 5 + P.look[1], 10.5, 0, 7)); fs('#24140d', 0); path(c => c.arc(ex + o + 4 + P.look[0], ey + 5 + P.look[1], 2.8, 0, 7)); fs('#fff', 0); ctx.restore(); path(e); fs(null, 5);
  line(c => { c.moveTo(ex - 27, lid - 1); c.lineTo(ex + 23, lid); }, 7.5);
  path(c => { c.moveTo(ex - 22, ey + 31); c.quadraticCurveTo(ex - 8, ey + 38, ex + 4, ey + 34); }); ctx.strokeStyle = 'rgba(190,95,75,.65)'; ctx.lineWidth = 3; ctx.stroke();
}
function face(P, K) {
  const F = P.front, ey = 432, eyes = F ? [[118, 1], [182, 0]] : [[203, 0]], nx = F ? 150 : 240, mx = F ? 150 : 209, my = 486 + (F ? 6 : 0), bw = P.brow || 0;
  for (const [ex, l] of eyes) {
    eye(ex, ey, l === 0 && P.wink ? { ...P, eye: 'closed' } : P);
    const g = l ? -1 : 1, an = P.anger || 0; path(c => { c.moveTo(ex - 19 * g, ey - 33 - bw + an * 9); c.quadraticCurveTo(ex, ey - 50 - bw * 1.3 + an * 6, ex + 22 * g, ey - 39 - bw - an * 5); }); ctx.strokeStyle = K.brow || INK; ctx.lineWidth = K.bw || 8.5; ctx.lineCap = 'round'; ctx.stroke();
  }
  const m = P.smile || 0, md = P.mouth || 'line', o = P.open || 0;
  if (md === 'open' && o > .08) { const w = 17 + 12 * o * (P.big || .6), h = 34 * o * (P.big ? 1.5 : 1), sh = c => { c.moveTo(mx - w, my - 4); c.quadraticCurveTo(mx, my + 1, mx + w, my - 5); c.bezierCurveTo(mx + w, my + h * 1.15, mx - w, my + h * 1.15, mx - w, my - 4); c.closePath(); };
    path(sh); fs('#5a1d1a', 0); ctx.save(); ctx.clip(); path(c => c.ellipse(mx, my + h * .85, w * .75, h * .42, 0, 0, 7)); fs('#e8736c', 0); ctx.fillStyle = '#fffaf0'; ctx.fillRect(mx - w, my - 8, w * 2, 5 + h * .16); ctx.restore(); path(sh); fs(null, 7); }
  else if (md === 'kiss') { path(c => c.ellipse(mx + 12, my + 2, 9, 11, 0, 0, 7)); fs('#e0706a', 6); path(c => { c.moveTo(mx + 6, my + 2); c.lineTo(mx + 17, my + 2); }); ctx.lineWidth = 3; ctx.strokeStyle = INK; ctx.stroke(); }
  else {
    path(c => { c.moveTo(mx - 15, my - m * 5); c.quadraticCurveTo(mx, my + m * 17, mx + 15, my - 2 * !F - m * (F ? 5 : 7)); }); ctx.strokeStyle = INK; ctx.lineWidth = 8; ctx.stroke();
    if (md === 'lick') { const x = mx - 11 + 24 * o; path(c => { c.moveTo(x - 10, my + 2); c.bezierCurveTo(x - 12, my + 24, x + 12, my + 24, x + 10, my + 1); c.closePath(); }); fs('#ee7d78', 5.5); path(c => { c.moveTo(x, my + 4); c.lineTo(x, my + 13); }); ctx.lineWidth = 2.5; ctx.stroke(); path(c => { c.moveTo(mx - 16, my); c.lineTo(mx + 16, my - 1); }); ctx.lineWidth = 7; ctx.stroke(); }
    if (md === 'tongue') { const s = Math.sin((P.t || 0) * 14) * 3; path(c => { c.moveTo(mx - 10, my + 2); c.bezierCurveTo(mx - 13, my + 40, mx + 13 + s, my + 42, mx + 11, my + 2); c.closePath(); }); fs('#ee7d78', 6); path(c => { c.moveTo(mx, my + 5); c.lineTo(mx + s * .4, my + 22); }); ctx.lineWidth = 2.6; ctx.stroke(); }
  }
  if (P.dry) { ctx.strokeStyle = 'rgba(120,60,45,.75)'; ctx.lineWidth = 2.6; for (const d of [-9, 0, 9]) { path(c => { c.moveTo(mx + d, my - 9); c.lineTo(mx + d + 2, my - 4); }); ctx.stroke(); } }
  if (K.beard) K.beard(P, mx, my, nx);
  path(c => c.ellipse(nx, F ? 460 : 456, K.nose || 11.5, (K.nose || 11.5) * .87, 0, 0, 7)); fs(K.noseC || '#f58d8a', 5); path(c => c.arc(nx + 3, F ? 456 : 452, 2.6, 0, 7)); fs('#ffd9d2', 0);
}
/* ---------- REPARTO ---------- */
const line = (f, w, c = INK) => { path(f); ctx.strokeStyle = c; ctx.lineWidth = w; ctx.lineCap = ctx.lineJoin = 'round'; ctx.stroke(); };
const buttons = (P, xs, ys) => { for (const y of ys) { path(c => c.arc(xs, y, 6.5, 0, 7)); fs('#f0b340', 4.5); } };
const beltF = (X, c, bk) => { path(p => { p.moveTo(X(59), 752); p.quadraticCurveTo(139, 768, X(212), 751); p.lineTo(X(215), 772); p.quadraticCurveTo(139, 790, X(57), 773); p.closePath(); }); fs(c, 6); path(p => p.rect(X(172) - 12, 750, 25, 27)); fs(bk, 5.5); };
export const CAST = {
  farmer: {},
  neighbor: { smooth: 1, cloth: '#5f8f4c', sleeve: '#5f8f4c', leg: ['#4a4038', '#6b5c4c'], nose: 16, noseC: '#f0726c', w: 1.22, bw: 10, brow: '#4a2413',
    pattern(P, X) { ctx.fillStyle = '#4c7a3d'; for (let i = -8; i < 12; i++) { ctx.save(); ctx.translate(139 + i * 34, 700); ctx.rotate(.45); ctx.fillRect(-5, -190, 10, 380); ctx.restore(); } }, over(P, X) { beltF(X, '#4b2c18', '#e7a93c'); },
    beard(P, mx, my, nx) { const s = P.front ? 1 : .9, x = mx + (P.front ? 0 : 8), y = my - 15; path(c => { c.moveTo(x, y - 7); c.bezierCurveTo(x + 22 * s, y - 15, x + 42 * s, y - 2, x + 47 * s, y + 13); c.bezierCurveTo(x + 30 * s, y + 14, x + 12, y + 10, x, y + 4); c.bezierCurveTo(x - 12, y + 10, x - 34 * s, y + 16, x - 52 * s, y + 13); c.bezierCurveTo(x - 46 * s, y - 2, x - 22 * s, y - 15, x, y - 7); c.closePath(); }); fs('#6d3a1c', 6); },
    hat(P) { ctx.save(); ctx.translate(148, 340); ctx.rotate((3 + P.hat * 1.4) * deg); path(c => { c.moveTo(-88, 0); c.bezierCurveTo(-92, -78, -48, -104, 0, -104); c.bezierCurveTo(50, -104, 90, -78, 88, 0); c.closePath(); }); fs(lin(-88, 0, 88, 0, [0, '#8a3522'], [1, '#d3613c']), 9); for (let i = -3; i < 4; i++) line(c => { c.moveTo(i * 24, -6); c.quadraticCurveTo(i * 20, -60, i * 8, -98); }, 3, 'rgba(70,20,12,.5)'); path(c => { c.moveTo(-97, -20); c.quadraticCurveTo(0, 8, 97, -20); c.lineTo(99, 12); c.quadraticCurveTo(0, 42, -99, 12); c.closePath(); }); fs('#e9d3a8', 8); for (let i = -7; i < 8; i++) line(c => { c.moveTo(i * 13, -8 + 12 * (1 - (i / 7) ** 2)); c.lineTo(i * 13, 10 + 14 * (1 - (i / 7) ** 2)); }, 3, 'rgba(120,85,45,.55)'); path(c => c.arc(0, -112, 21, 0, 7)); fs('#e9d3a8', 8); ctx.restore(); } },
  mayor: { smooth: 1, cloth: '#8c1730', sleeve: '#8c1730', leg: ['#d9cdb6', '#f6ecd6'], w: 1.78, bw: 11, brow: '#a89c94', skin: [[0, '#f3b592'], [.5, '#fac3a3'], [1, '#ef9580']], noseC: '#ee6f6f', nose: 14,
    pattern(P, X) { ctx.fillStyle = '#741026'; ctx.beginPath(); ctx.moveTo(X(118), 580); ctx.lineTo(X(96), 830); ctx.lineTo(X(20), 830); ctx.lineTo(X(40), 580); ctx.fill(); }, over(P, X) { beltF(X, '#2c1a1c', '#f0b340'); buttons(P, 150, [628, 662, 696, 730]);
      line(c => { c.moveTo(X(101), 604); c.bezierCurveTo(X(110), 690, X(168), 690, X(178), 604); }, 13); line(c => { c.moveTo(X(101), 604); c.bezierCurveTo(X(110), 690, X(168), 690, X(178), 604); }, 6.5, '#f3bd49'); path(c => c.arc(139, 676, 17, 0, 7)); fs('#f6c552', 6); path(c => c.arc(139, 676, 8, 0, 7)); fs('#dd9a2b', 3);
      for (const x of [Y2(97), Y2(182)]) { path(c => c.ellipse(x, 600, 22, 11, 0, 0, 7)); fs('#f0b340', 6); } },
    beard(P, mx, my) { const F = P.front; for (const g of F ? [-1, 1] : [-1]) { const x = F ? 150 + g * 98 : 112, y = 482; path(c => { for (let i = 0; i <= 8; i++) { const a = i / 8 * 6.283, r = i % 2 ? 31 : 38; c[i ? 'quadraticCurveTo' : 'moveTo'](...(i ? [x + Math.cos(a - .39) * (r + 11) * .8, y + Math.sin(a - .39) * (r + 11) * 1.1] : []), x + Math.cos(a) * r * .8, y + Math.sin(a) * r * 1.1); } c.closePath(); }); fs('#efeae2', 7); line(c => { c.moveTo(x - 8, y - 14); c.quadraticCurveTo(x + 6, y, x - 6, y + 16); }, 3.5, 'rgba(120,110,110,.6)'); }
      const x = mx + (F ? 0 : 6), y = my - 13; path(c => { c.moveTo(x, y - 4); c.bezierCurveTo(x + 20, y - 10, x + 34, y + 2, x + 45, y - 12); c.bezierCurveTo(x + 46, y + 10, x + 18, y + 14, x, y + 4); c.bezierCurveTo(x - 18, y + 14, x - 46, y + 10, x - 45, y - 12); c.bezierCurveTo(x - 34, y + 2, x - 20, y - 10, x, y - 4); c.closePath(); }); fs('#efeae2', 6);
      if (P.eye !== 'laugh' || F) { const e = F ? 182 : 203; if (P.eye !== 'laugh') { line(c => c.arc(e, 438, 31, 0, 7), 9); line(c => c.arc(e, 438, 31, 0, 7), 4, '#f3bd49'); line(c => { c.moveTo(e - 22, 460); c.quadraticCurveTo(e - 52, 520, e - 62, 552); }, 4, '#f3bd49'); } } },
    hat(P) { ctx.save(); ctx.translate(149, 338); ctx.rotate((4 + P.hat * 1.6) * deg); path(c => { c.moveTo(-70, 0); c.lineTo(-80, -138); c.quadraticCurveTo(0, -160, 80, -138); c.lineTo(70, 0); c.closePath(); }); fs(lin(-80, 0, 80, 0, [0, '#1d1722'], [.6, '#3a2d44'], [1, '#54425f']), 9); path(c => c.ellipse(0, -139, 78, 15, 0, 0, 7)); fs('#5d4a69', 7); path(c => { c.moveTo(-73, -44); c.quadraticCurveTo(0, -22, 73, -44); c.lineTo(71, -12); c.quadraticCurveTo(0, 12, -71, -12); c.closePath(); }); fs('#d9a035', 6); path(c => c.ellipse(0, 2, 122, 21, 0, 0, 7)); fs('#33283c', 9); path(c => { c.moveTo(-72, -6); c.quadraticCurveTo(0, 14, 72, -6); }); ctx.lineWidth = 5; ctx.strokeStyle = '#150f18'; ctx.stroke(); ctx.restore(); } },
  woman: { smooth: 1, cloth: '#71407c', sleeve: '#71407c', leg: ['#d8a27c', '#f0bd96'], w: 1.12, bw: 6.5,
    pattern(P, X) { for (let i = 0; i < 40; i++) { path(c => c.arc(30 + R(i) * 220, 600 + R(i + 60) * 215, 4.5, 0, 7)); fs('#e7b3d6', 0); } path(c => { c.moveTo(X(120), 680); c.lineTo(X(192), 680); c.lineTo(X(208), 800); c.lineTo(X(112), 800); c.closePath(); }); fs('#f4e6c8', 6); }, over(P, X) { line(c => { c.moveTo(X(74), 684); c.quadraticCurveTo(139, 694, X(199), 682); }, 15); line(c => { c.moveTo(X(74), 684); c.quadraticCurveTo(139, 694, X(199), 682); }, 8, '#f4e6c8'); },
    hat(P) { path(c => { c.moveTo(150, 296); c.bezierCurveTo(238, 296, 262, 340, 250, 392); c.bezierCurveTo(215, 350, 165, 356, 120, 382); c.bezierCurveTo(90, 420, 82, 500, 96, 562); c.bezierCurveTo(40, 560, 18, 500, 26, 430); c.bezierCurveTo(34, 340, 80, 296, 150, 296); c.closePath(); }); fs(lin(30, 300, 250, 420, [0, '#b9701c'], [1, '#f1b13b']), 9); line(c => { c.moveTo(60, 380); c.quadraticCurveTo(100, 320, 180, 318); }, 4, 'rgba(120,60,10,.5)'); line(c => { c.moveTo(48, 450); c.quadraticCurveTo(58, 390, 90, 366); }, 4, 'rgba(120,60,10,.5)'); path(c => { c.moveTo(92, 556); c.lineTo(74, 596); c.lineTo(104, 584); c.lineTo(122, 602); c.lineTo(116, 558); c.closePath(); }); fs('#e09d2c', 7); } },
  old: { smooth: 1, cloth: '#3f6f8a', sleeve: '#3f6f8a', leg: ['#4a4038', '#6b5c4c'], w: 1.05, bw: 11, brow: '#e8e2d8', skin: [[0, '#c98d64'], [.55, '#dba277'], [1, '#c58260']], noseC: '#d9726a',
    pattern(P, X) { ctx.fillStyle = 'rgba(20,45,65,.45)'; for (let i = 0; i < 6; i++) ctx.fillRect(20 + i * 42, 560, 8, 270); for (let i = 0; i < 6; i++) ctx.fillRect(0, 610 + i * 38, 300, 7); }, over(P, X) { beltF(X, '#4b2c18', '#b9b3a4'); },
    beard(P, mx, my) { const o = (P.mouth === 'open' ? P.open : 0) * 34; path(c => { c.moveTo(mx - 62, my - 12); c.quadraticCurveTo(mx - 20, my - 26, mx - 2, my - 18); c.quadraticCurveTo(mx + 20, my - 26, mx + 47, my - 14); c.quadraticCurveTo(mx + 52, my + 40, mx + 14, my + 88 + o); c.quadraticCurveTo(mx - 50, my + 60, mx - 62, my - 12); c.closePath(); }); fs('#f0ebe2', 8); if (P.mouth === 'open') { path(c => c.ellipse(mx, my + 8, 17, 5 + 15 * P.open, 0, 0, 7)); fs('#5a1d1a', 6); } for (const d of [-26, -4, 18]) line(c => { c.moveTo(mx + d, my + 34); c.quadraticCurveTo(mx + d + 5, my + 48, mx + d * .6, my + 62); }, 3.5, 'rgba(130,120,115,.6)'); },
    hat(P) { ctx.save(); ctx.translate(148, 338); ctx.rotate(P.hat * deg); path(c => { c.moveTo(-92, 6); c.bezierCurveTo(-96, -62, -30, -74, 20, -68); c.bezierCurveTo(80, -60, 104, -30, 100, 2); c.quadraticCurveTo(0, 30, -92, 6); c.closePath(); }); fs(lin(-90, 0, 100, 0, [0, '#4d4a3f'], [1, '#8b8570']), 9); path(c => { c.moveTo(20, 4); c.quadraticCurveTo(90, -14, 142, 14); c.quadraticCurveTo(80, 26, 20, 18); c.closePath(); }); fs('#6b6655', 8); ctx.restore(); } },
};
const Y2 = x => 139 + (x - 139) * 1.12;
/* ---------- BRAZOS LIBRES Y ACCESORIOS ---------- */
export function freeArm(s, h, K, bend = 1, L = 215, w = 0) { const d = Math.hypot(h[0] - s[0], h[1] - s[1]), g = (Math.sqrt(Math.max(0, L * L - d * d)) * .52 + 12) * bend, nx = -(h[1] - s[1]) / (d || 1), ny = (h[0] - s[0]) / (d || 1);
  hose([s, [s[0] + (h[0] - s[0]) * .25 + nx * g, s[1] + (h[1] - s[1]) * .25 + ny * g + w], [s[0] + (h[0] - s[0]) * .75 + nx * g, s[1] + (h[1] - s[1]) * .75 + ny * g - w], h], K.w > 1.5 ? 24 : 15, K.sleeve || CREAM, K.sleeve ? null : [9, 10]); }
export function fist(x, y, r = 13) { hand(x, y, r); }
export function point(x, y, a) { ctx.save(); ctx.translate(x, y); ctx.rotate(a * deg); path(c => { c.moveTo(0, -7); c.lineTo(36, -6); c.arc(36, 0, 6, -1.57, 1.57); c.lineTo(0, 7); }); fs('#f7c9a4', 5.5); hand(0, 0, 14); line(c => { c.moveTo(3, 3); c.lineTo(12, 3); }, 3); ctx.restore(); }
export function jug(x, y, a, sc = 1, ice = 0) { ctx.save(); ctx.translate(x, y); ctx.rotate(a * deg); ctx.scale(sc, sc); line(c => c.arc(44, -8, 26, -1.6, 1.7), 21); line(c => c.arc(44, -8, 26, -1.6, 1.7), 11, '#c07a45');
  const b = 1 + ice * .16, sh = c => { c.moveTo(-19, -78); c.lineTo(19, -78); c.lineTo(17, -52); c.bezierCurveTo(62 * b, -34, 62 * b, 52, 34, 66); c.lineTo(-34, 66); c.bezierCurveTo(-62 * b, 52, -62 * b, -34, -17, -52); c.closePath(); };
  if (ice) { path(c => { c.moveTo(-17, -78); c.lineTo(-10, -78 - 40 * ice); c.lineTo(3, -78 - 30 * ice); c.lineTo(11, -78 - 48 * ice); c.lineTo(18, -78); c.closePath(); }); fs('#c9f3fa', 6); }
  path(sh); fs(lin(-50, 0, 50, 0, [0, '#8d4a25'], [.6, '#cf8449'], [1, '#e8a669']), 0); ctx.save(); ctx.clip(); ctx.fillStyle = '#f4e3c0'; ctx.fillRect(-70, -8, 140, 9); ctx.fillRect(-70, 10, 140, 5); ctx.restore(); path(sh); fs(null, 8); path(c => c.ellipse(0, -78, 22, 7.5, 0, 0, 7)); fs('#5b2d14', 6);
  if (ice > .3) for (const p of [[[-30, -30], [-12, -6], [-24, 14], [-6, 40]], [[34, -20], [16, 4], [28, 26]], [[-2, -44], [8, -20], [-4, -2]]]) { line(c => p.forEach(q => c.lineTo(...q)), 5); line(c => p.forEach(q => c.lineTo(q[0] + 2, q[1])), 1.8, '#d9fbff'); } ctx.restore(); }
export function shard(x, y, r, a, c0, seed) { ctx.save(); ctx.translate(x, y); ctx.rotate(a); path(c => { for (let i = 0; i < 5; i++) { const q = i / 5 * 6.283, d = r * (.6 + .6 * R(seed + i)); c.lineTo(Math.cos(q) * d, Math.sin(q) * d); } c.closePath(); }); fs(c0, Math.max(3, r * .22)); ctx.restore(); }
export function heart(x, y, s) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); path(c => { c.moveTo(0, 22); c.bezierCurveTo(-40, -6, -24, -34, 0, -14); c.bezierCurveTo(24, -34, 40, -6, 0, 22); c.closePath(); }); fs('#ee4f5a', 6); path(c => c.ellipse(-10, -11, 4.5, 6, .6, 0, 7)); fs('#ffd0d0', 0); ctx.restore(); }
export function quilt(x, y, w, h, t) { ctx.save(); ctx.translate(x, y); const wob = i => Math.sin(i * 1.9 + t * 3) * 3, sh = c => { c.moveTo(-w, -h); for (let i = 0; i <= 6; i++) c.lineTo(-w + i * w / 3, -h + 9 * Math.sin(i / 6 * Math.PI) + wob(i) * .4); c.lineTo(w + 8, h); for (let i = 6; i >= 0; i--) c.quadraticCurveTo(-w + (i + .5) * w / 3, h + 20 + wob(i), -w - 6 + i * (w + 6) / 3, h + wob(i + 3)); c.closePath(); };
  path(sh); fs('#d9553f', 0); ctx.save(); ctx.clip(); const col = ['#d9553f', '#f0b44a', '#4f8f8b', '#f6e5c3', '#8a4a7a']; const n = 5, m = 6; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { const X = -w - 6 + i * (2 * w + 14) / n, Y = -h + 24 + j * (2 * h) / m; ctx.fillStyle = col[(i * 2 + j * 3) % 5]; ctx.fillRect(X, Y, (2 * w + 14) / n + 1, 2 * h / m + 1); ctx.setLineDash([5, 5]); ctx.strokeStyle = 'rgba(50,25,20,.6)'; ctx.lineWidth = 2.5; ctx.strokeRect(X + 4, Y + 4, (2 * w + 14) / n - 8, 2 * h / m - 8); ctx.setLineDash([]); }
  ctx.fillStyle = '#fbf1da'; ctx.fillRect(-w - 10, -h - 10, 2 * w + 30, 36); ctx.fillStyle = lin(0, -h, 0, h + 20, [0, 'rgba(30,20,50,0)'], [1, 'rgba(30,20,50,.35)']); ctx.fillRect(-w - 20, -h - 10, 2 * w + 40, 2 * h + 60); ctx.restore(); path(sh); fs(null, 9); line(c => { c.moveTo(-w, -h + 27); c.quadraticCurveTo(0, -h + 38, w, -h + 27); }, 5); ctx.restore(); }
export function zzz(x, y, t) { for (let i = 0; i < 3; i++) { const q = (t * .8 + i / 3) % 1, s = 14 + 26 * q; ctx.save(); ctx.globalAlpha = Math.min(1, 4 * q, 3 * (1 - q)); ctx.translate(x + q * 80 + Math.sin(q * 7) * 8, y - q * 130); ctx.rotate(-.15); const z = c => { c.moveTo(-s, -s); c.lineTo(s, -s); c.lineTo(-s, s); c.lineTo(s, s); }; line(z, 18); line(z, 9, '#4fc0bd'); ctx.restore(); } }
export function stool(x, y) { for (const d of [-28, 28]) { line(c => { c.moveTo(x + d * .7, y); c.lineTo(x + d * 1.3, 1062); }, 15); line(c => { c.moveTo(x + d * .7, y); c.lineTo(x + d * 1.3, 1062); }, 7, '#8a5630'); } path(c => c.ellipse(x, y, 58, 13, 0, 0, 7)); fs('#b57a45', 7); }
export function tear(x, y, k, dir) { for (let i = 0; i < 4; i++) { const q = (k + i / 4) % 1; drop(x + dir * (12 + 80 * q), y - 30 * q + 130 * q * q, 9 * (1 - q * .6), -dir * (.9 - q)); } }
export function puff(x, y, k) { ctx.save(); ctx.globalAlpha = (1 - k) * .5; for (const [a, b, r] of [[0, 0, 14], [20, -9, 18], [42, 0, 13]]) { path(c => c.arc(x + a * (1 + k) + k * 30, y + b - k * 20, r * (.6 + k * .7), 0, 7)); fs('#e9fbff', 0); } ctx.restore(); }

/* ---------- VERSION 2: mas reparto, efectos y gags ---------- */
export const hatAt = (K, x, y, rot, sc = 1) => { ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc); ctx.translate(-148, -300); (K.hat || hat)({ hat: 0 }); ctx.restore(); };
CAST.baker = { smooth: 1, cloth: '#d98a3d', sleeve: '#f3ead6', leg: ['#4a4038', '#6b5c4c'], w: 1.45, bw: 9, pattern: CAST.woman.pattern, over: CAST.woman.over, skin: [[0, '#a86f49'], [.55, '#bd8358'], [1, '#a4643f']], noseC: '#b85c50',
  hat(P) { ctx.save(); ctx.translate(148, 340); ctx.rotate((3 + P.hat * 1.5) * deg); path(c => { c.moveTo(-74, -30); c.bezierCurveTo(-140, -60, -110, -140, -52, -122); c.bezierCurveTo(-30, -168, 40, -168, 56, -122); c.bezierCurveTo(116, -140, 138, -58, 74, -30); c.closePath(); }); fs('#fdf6e6', 9); for (const x of [-34, 2, 36]) line(c => { c.moveTo(x, -36); c.quadraticCurveTo(x + 6, -70, x - 2, -92); }, 4, 'rgba(140,120,100,.5)'); path(c => { c.moveTo(-82, -40); c.quadraticCurveTo(0, -18, 82, -40); c.lineTo(80, 6); c.quadraticCurveTo(0, 32, -80, 6); c.closePath(); }); fs('#f3e6cb', 8); ctx.restore(); } };
CAST.kid = { smooth: 1, cloth: '#e2b23c', sleeve: '#e2b23c', leg: ['#31506b', '#456f93'], w: 1.0, bw: 6.5, pattern(P, X) { ctx.fillStyle = '#c4552f'; for (const y of [640, 700]) ctx.fillRect(0, y, 300, 18); }, over(P, X) { beltF(X, '#7a3b22', '#f4e3c0'); },
  hat(P) { ctx.save(); ctx.translate(148, 340); ctx.rotate((3 + P.hat * 1.6) * deg); path(c => { c.moveTo(-90, 14); c.bezierCurveTo(-96, -80, -40, -96, 0, -96); c.bezierCurveTo(54, -96, 92, -74, 90, 14); c.quadraticCurveTo(0, 40, -90, 14); c.closePath(); }); fs(lin(-90, 0, 90, 0, [0, '#1f6e78'], [1, '#3fb0b2']), 9); for (const s of [-1, 1]) { path(c => { c.moveTo(s * 88, 4); c.quadraticCurveTo(s * 112, 60, s * 84, 104); c.quadraticCurveTo(s * 66, 60, s * 66, 14); c.closePath(); }); fs('#2a8890', 8); } path(c => { c.moveTo(-92, -14); c.quadraticCurveTo(0, 12, 92, -14); c.lineTo(92, 12); c.quadraticCurveTo(0, 38, -92, 12); c.closePath(); }); fs('#f4e3c0', 7); path(c => c.arc(0, -104, 18, 0, 7)); fs('#e0573f', 7); ctx.restore(); } };
export function iceBlock(k) { ctx.save(); ctx.translate(145, 1070); ctx.scale(k, k); ctx.translate(-145, -1070); const sh = c => { c.moveTo(-22, 1068); c.lineTo(-34, 420); c.lineTo(4, 225); c.lineTo(286, 215); c.lineTo(326, 440); c.lineTo(312, 1068); c.closePath(); }; path(sh); ctx.globalAlpha = .46; fs(lin(-30, 200, 320, 1060, [0, '#d8fbff'], [.5, '#7fd0ea'], [1, '#bff0fa']), 0); ctx.globalAlpha = 1; path(sh); fs(null, 9); line(c => { c.moveTo(-34, 420); c.lineTo(326, 440); }, 4, 'rgba(255,255,255,.65)'); line(c => { c.moveTo(4, 225); c.lineTo(40, 425); c.lineTo(34, 1060); }, 4, 'rgba(255,255,255,.65)'); for (const [x, y, l] of [[260, 480, 190], [285, 520, 90], [70, 300, 70], [92, 292, 40]]) line(c => { c.moveTo(x, y); c.lineTo(x - l * .22, y + l); }, 12, 'rgba(255,255,255,.8)'); ctx.restore(); }
export function poof(x, y, d, n, r, sd = 1, c = '#dfeeea') { for (let i = 0; i < n; i++) { const a = R(i + sd) * 6.283, v = (.3 + .7 * R(i + sd + 40)) * r * 2.4 * (1 - Math.exp(-d * 3)), s = r * (.35 + .5 * R(i + sd + 9)) * Math.min(1, d * 7) * Math.max(0, 1 - Math.max(0, d - .25 - .5 * R(i + sd + 3)) * 2.2); if (s > 1) { path(q => q.arc(x + Math.cos(a) * v, y + Math.sin(a) * v * .75 - d * 60, s, 0, 7)); fs(c, Math.max(4, s * .13)); path(q => q.arc(x + Math.cos(a) * v - s * .25, y + Math.sin(a) * v * .75 - d * 60 - s * .25, s * .55, 0, 7)); fs('rgba(255,255,255,.55)', 0); } } }
export function wave(x0, h, t, seed_, a = '#2f9cb8', b = '#7fe0ea') { // ola que avanza hacia la izquierda
  const Y = 1120, top = x => Y - h * (1 - .20 * Math.min(1, (x - x0 - 80) / 900)) + Math.sin(x * .016 + t * 7 + seed_) * h * .055; const sh = c => { c.moveTo(x0 + 60, Y + 260); c.quadraticCurveTo(x0 + 130, Y - h * .35, x0 + 20, Y - h * .62); c.bezierCurveTo(x0 - 60, Y - h * .55, x0 - 90, Y - h * .75, x0 - 30, Y - h * .92); c.bezierCurveTo(x0 + 10, Y - h * 1.08, x0 + 90, Y - h * 1.05, x0 + 150, top(x0 + 150)); for (let x = x0 + 200; x < x0 + 2600; x += 50) c.lineTo(x, top(x)); c.lineTo(x0 + 2600, Y + 260); c.closePath(); };
  path(sh); fs(lin(0, Y - h, 0, Y + 60, [0, b], [.5, a], [1, '#1d6d8b']), 0); ctx.save(); ctx.clip(); for (let i = 0; i < 9; i++) { const k = (i + .5) / 9; line(c => { for (let x = x0 - 60; x < x0 + 2600; x += 60) c.lineTo(x, Y - h * .9 * (1 - k) + Math.sin(x * .012 + t * 9 + i * 1.7 + seed_) * 14 + 16); }, i % 3 ? 6 : 13, i % 2 ? 'rgba(235,255,255,.6)' : 'rgba(18,80,110,.5)'); } ctx.restore(); path(sh); fs(null, 11);
  for (let i = 0; i < 26; i++) { const x = x0 - 40 + i * 62 + Math.sin(t * 8 + i) * 8, y = i < 3 ? Y - h * (.72 + i * .12) : top(x), q = (i < 3 ? 34 : 24) * (.7 + .5 * R(i + seed_)); path(c => c.arc(x, y, q, 0, 7)); fs('#f2ffff', 7); } for (let i = 0; i < 26; i++) { const x = x0 - 40 + i * 62 + Math.sin(t * 8 + i) * 8, y = i < 3 ? Y - h * (.72 + i * .12) : top(x), q = (i < 3 ? 34 : 24) * (.7 + .5 * R(i + seed_)); path(c => c.arc(x + 2, y + 5, q * .84, 0, 7)); fs('#f2ffff', 0); }
  for (let i = 0; i < 16; i++) { const q = (t * 1.7 + R(i + seed_)) % 1; drop(x0 - 30 - 230 * q * R(i + 5) + 60 * R(i), Y - h * .8 - 230 * q * R(i + 9) + 420 * q * q, (8 + 11 * R(i + 2)) * (1 - q * .5), 1.2 + q); } }
export function plank(x, y, rows, tilt = 0, posts = 1) { ctx.save(); ctx.translate(x, y); for (const d of posts ? [-70, 70] : []) { line(c => { c.moveTo(d, -40); c.lineTo(d, 1062 - y); }, 24); line(c => { c.moveTo(d, -40); c.lineTo(d, 1062 - y); }, 13, '#8a5630'); } ctx.rotate(tilt); path(c => { c.moveTo(-152, -74); c.lineTo(148, -82); c.lineTo(156, 70); c.lineTo(-148, 78); c.closePath(); }); fs('#c98d52', 9); for (const yy of [-24, 26]) line(c => { c.moveTo(-148, yy); c.lineTo(152, yy - 4); }, 3.5, 'rgba(90,45,20,.55)'); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; for (const [s, yy, sz, col, st] of rows) { ctx.font = `700 ${sz}px Fredoka`; ctx.fillStyle = col; ctx.fillText(s, 0, yy); if (st) { const w = ctx.measureText(s).width / 2 + 8; line(c => { c.moveTo(-w, yy + 7); c.lineTo(w, yy - 9); }, 8, '#c8281e'); } } ctx.restore(); }
export function spoonPOV(x, y, sc, tilt, fill) { ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc); ctx.rotate(tilt); path(c => { c.moveTo(34, -44); c.lineTo(150, -190); c.lineTo(176, -170); c.lineTo(66, -16); c.closePath(); }); fs('#c57840', 9); path(c => c.ellipse(0, 0, 96, 70, 0, 0, 7)); fs(lin(0, -70, 0, 70, [0, '#e8a05f'], [1, '#a55a2a']), 10); path(c => c.ellipse(0, -5, 78, 52, 0, 0, 7)); fs('#74391a', 5); if (fill > .02) { path(c => c.ellipse(0, 2 + 18 * (1 - fill), 72 * fill, 44 * fill, 0, 0, 7)); fs(lin(0, -40, 0, 40, [0, '#c9f7f6'], [1, '#4db6d6']), 5); path(c => c.ellipse(-22 * fill, -10, 20 * fill, 8 * fill, -.3, 0, 7)); fs('#fff', 0); } hand(166, -186, 32); ctx.restore(); }
export function tearsBig(x, y, t, dir) { tear(x, y, t, dir); }
