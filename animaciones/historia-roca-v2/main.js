import * as THREE from 'three';
import { build, C, G, parts, setChunks } from './world.js';
import SHOTS from './shots.js';
import * as D from './puppet.js';
const TM = await (await fetch('timing.json')).json();
const [W, H] = window.SIZE || [1080, 1920],  SS = 1, TAN = Math.tan(35 / 2 * Math.PI / 180) * (window.LENTE || 1), FOV = Math.atan(TAN) * 360 / Math.PI, RAD = Math.PI / 180, K = D.CAST;
const cv = document.getElementById('c'), out = cv.getContext('2d'); cv.width = W; cv.height = H;
const gl = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); gl.setSize(W * SS, H * SS, false); gl.outputColorSpace = THREE.LinearSRGBColorSpace;
const cam = new THREE.PerspectiveCamera(FOV, W / H, .05, 80), scene = build();
const mk = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return c; }; const L = mk(), lx = L.getContext('2d'), B = mk(), bx = B.getContext('2d');
const grain = (() => { const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d'), d = x.createImageData(512, 512); for (let i = 0; i < 262144; i++) { const v = 128 + (D.R(i * .37) - .5) * 60; d.data.set([v, v, v, 255], i * 4); } x.putImageData(d, 0, 0); return lx.createPattern(c, 'repeat'); })();
await Promise.all([document.fonts.load('700 80px Fredoka'), document.fonts.load('800 80px Montserrat')]); 
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ss = x => { x = cl(x); return x * x * (3 - 2 * x); }, ramp = (t, a, b) => ss((t - a) / (b - a)), io = x => { x = cl(x); return x < .5 ? 8 * x ** 4 : 1 - (-2 * x + 2) ** 4 / 2; };
const back = (x, k = 1.5) => { x = cl(x); return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2; }, mix = (a, b, t) => a + (b - a) * t, S = Math.sin, bump = (d, w) => Math.exp(-(d * d) / w);
const words = TM.lines.flatMap(l => l.w), talk = t => { const w = words.find(w => t >= w[1] - .02 && t <= w[2] + .03); return w ? .35 + .65 * Math.abs(S((t - w[1]) * 17 + 1)) : 0; };
let V = [0, 1.2, 4], tint = 0, warm = 0, T = 0;

/* ---- composicion ---- */
let CR = 0; const _v = new THREE.Vector3(), _l = new THREE.Vector3();
function setCam(c) { if (Array.isArray(c)) c = { p: c, l: [c[0], c[1], c[2] - 1], r: 0 }; V = c.p; CR = c.r || 0; cam.position.set(...c.p); cam.up.set(0, 1, 0); cam.lookAt(_l.set(...c.l)); cam.rotateZ(CR); cam.updateMatrixWorld(); cam.matrixWorldInverse.copy(cam.matrixWorld).invert(); }
const proj = (x, y, z) => { _v.set(x, y, z).applyMatrix4(cam.matrixWorldInverse); const d = Math.max(.05, -_v.z), px = H / (2 * TAN * d); return { x: W / 2 + _v.x * px, y: H / 2 - _v.y * px, px, d }; };
const toC = M => { M.s = Math.hypot(M[2], M[3]); return M; };
const mat = (x, z, flip = 1, sc = 1, y = 0, rot = 0, sx = 1, sy = 1) => { const P = proj(x, y, z), s = P.px / 400 * sc, a = CR + rot * RAD, c = Math.cos(a) * s, n = Math.sin(a) * s, M = [c * flip * sx, n * flip * sx, -n * sy, c * sy, 0, 0]; M[4] = P.x - (140 * M[0] + 1065 * M[2]); M[5] = P.y - (140 * M[1] + 1065 * M[3]); M.s = s; return M; };
const [B2, L2] = [0, 1].map(() => Object.assign(document.createElement('canvas'), { width: W / 2, height: H / 2 }).getContext('2d')), SHC = Object.assign(document.createElement('canvas'), { width: W / 4, height: H / 4 }).getContext('2d');
function layer(draw, M, o = {}) {
  const s = M.s, bw = (o.bw || 4.2) * s; lx.setTransform(1, 0, 0, 1, 0, 0); lx.globalCompositeOperation = 'source-over'; lx.globalAlpha = 1; lx.clearRect(0, 0, W, H);
  let X0 = 0, Y0 = 0, X1 = W, Y1 = H; if (o.box) { const [p, q, u, v] = o.box, xs = [], ys = []; for (const [i, j] of [[p, q], [u, q], [p, v], [u, v]]) { xs.push(M[0] * i + M[2] * j + M[4]); ys.push(M[1] * i + M[3] * j + M[5]); } X0 = cl(Math.floor(Math.min(...xs)), 0, W); X1 = cl(Math.ceil(Math.max(...xs)), 0, W); Y0 = cl(Math.floor(Math.min(...ys)), 0, H); Y1 = cl(Math.ceil(Math.max(...ys)), 0, H); } const w = X1 - X0, h = Y1 - Y0; if (w < 2 || h < 2) return;
  D.use(lx); lx.save(); lx.setTransform(...M); draw(); lx.restore(); lx.setTransform(1, 0, 0, 1, 0, 0);
  /* borde a media resolucion: 4 veces mas rapido y no se nota */ const bx = B2, B = B2.canvas, x0 = X0 >> 1, y0 = Y0 >> 1, w2 = Math.min(W / 2 - x0, (w >> 1) + 2), h2 = Math.min(H / 2 - y0, (h >> 1) + 2); L2.globalCompositeOperation = 'copy'; L2.drawImage(L, 0, 0, W / 2, H / 2); bx.globalCompositeOperation = 'source-over'; bx.globalAlpha = 1; bx.clearRect(0, 0, W, H); const n = bw > 9 ? 24 : 14; for (let i = 0; i < n; i++) bx.drawImage(L2.canvas, x0, y0, w2, h2, x0 + Math.cos(i / n * 6.2832) * bw / 2, y0 + S(i / n * 6.2832) * bw / 2, w2, h2);
  bx.globalCompositeOperation = 'source-in'; bx.fillStyle = D.BORDER; bx.fillRect(0, 0, W, H);
  if (o.sh) { SHC.globalCompositeOperation = 'copy'; SHC.filter = `blur(${bw * .6}px) brightness(0)`; SHC.drawImage(B, 0, 0, W / 4, H / 4); SHC.filter = 'none'; out.save(); out.globalAlpha = .32; out.drawImage(SHC.canvas, bw * o.sh, bw * o.sh * .9, W, H); out.restore(); }
  lx.globalCompositeOperation = 'source-atop'; lx.globalAlpha = .13; lx.fillStyle = grain; lx.fillRect(X0, Y0, w, h); lx.globalAlpha = 1;
  for (const [x, k] of [[lx, 1], [bx, .85]]) { x.globalCompositeOperation = 'source-atop'; if (tint > 0) { x.fillStyle = `rgba(30,52,120,${.33 * tint * k})`; x.fillRect(X0 - 40, Y0 - 40, w + 80, h + 80); } if (warm > 0) { x.fillStyle = `rgba(255,150,80,${.13 * warm})`; x.fillRect(X0 - 40, Y0 - 40, w + 80, h + 80); } }
  if (window.LUZP && o.box) { const q = window.LUZP, X = i => M[0] * i + M[2] * 600 + M[4], f = q.d || 1, g = lx.createLinearGradient(X(140 - 150 * f * Math.sign(M[0])), 0, X(140 + 150 * f * Math.sign(M[0])), 0); g.addColorStop(0, `rgba(${q.fria || '34,24,74'},${q.a ?? .5})`); g.addColorStop(.62, `rgba(${q.fria || '34,24,74'},0)`); g.addColorStop(.7, `rgba(${q.cal || '255,190,110'},0)`); g.addColorStop(1, `rgba(${q.cal || '255,190,110'},${q.b ?? .3})`); lx.globalCompositeOperation = 'source-atop'; lx.fillStyle = g; lx.fillRect(X0, Y0, w, h); if (q.tono) { lx.globalCompositeOperation = 'multiply'; lx.globalCompositeOperation = 'source-atop'; lx.fillStyle = q.tono; lx.fillRect(X0, Y0, w, h); } }
  if (!o.clear) out.drawImage(B, 0, 0, W, H); out.drawImage(L, X0, Y0, w, h, X0, Y0, w, h);
}
const shadow = (x, z, w = 1) => { const M = mat(x, z), s = M.s; out.save(); out.setTransform(...M); out.filter = `blur(${5 * s}px)`; out.fillStyle = 'rgba(5,20,30,.45)'; out.beginPath(); out.ellipse(152, 1066, 78 * w, 12, 0, 0, 7); out.fill(); out.restore(); };
const def = (o = {}) => ({ lean: 0, tilt: S(T * 3) * .6, dy: S(T * 5.2) * 1, squash: 0, hat: 0, swing: S(T * 4) * 2, blink: 0, look: [2, 2], brow: 0, smile: .1, ...o });
/* personaje generico. o: {x,z,flip,sc, armB:[x,y], armF:[x,y], bendB, bendF, behind(), front(), hold()} */
const BOX = [-220, 40, 520, 1100];
function person(k, P, o) {
  const c = typeof k === 'string' ? K[k] : k, M = mat(o.x, o.z || 0, o.flip || 1, o.sc || 1, o.y || 0, o.rot || 0, o.sx || 1), sit = P.sit || 0, dy = 105 * sit, w = c.w || 1, wd = w > 1.5 ? 32 : w > 1.15 ? 10 : 4; P.wide = P.front ? wd + 6 : wd * .5;
  if (!o.noshadow && Math.abs(o.rot || 0) < 40) shadow(o.x, o.z || 0, Math.sqrt(w) * (o.sc || 1) / (1 + 1.5 * (o.y || 0))); const sx = P.front ? 44 * (w > 1.5 ? 1.45 : 1) : 0, sB = P.front ? [139 - sx, 634 + P.dy + dy] : [150, 636 + P.dy + dy], sF = P.front ? [139 + sx, 634 + P.dy + dy] : [137 + P.lean * .75 + (w > 1.5 ? -14 : 0), 636 + P.dy + dy], LL = w > 1.5 ? 250 : 215;
  if (o.stool) layer(() => D.stool(o.stool[0], o.stool[1]), M, { box: BOX });
  layer(() => D.legs({ ...P, dy: P.dy + dy }, c), M, { box: BOX });
  if (o.armB && !P.front) layer(() => { D.freeArm(sB, o.armB, c, o.bendB ?? 1, LL); o.holdB ? D.fist(...o.armB) : D.mano(...o.armB); if (o.holdB) o.holdB(); }, M, { box: BOX });
  layer(() => { const L_ = lx; L_.save(); L_.translate(0, dy); D.body(P, c); D.head(P, c); L_.restore(); }, M, { box: BOX });
  if (o.mid) layer(o.mid, M, { sh: 4, box: BOX });
  if (o.armB && P.front) layer(() => { D.freeArm(sB, o.armB, c, o.bendB ?? 1, LL); o.holdB ? D.fist(...o.armB) : D.mano(...o.armB); if (o.holdB) o.holdB(); }, M, { box: BOX });
  if (o.armF) layer(() => { if (o.under) o.under(); D.freeArm(sF, o.armF, c, o.bendF ?? -1, LL); if (o.hold) o.hold(); else D.mano(...o.armF); }, M, { sh: 4, box: BOX });
  if (o.fx) layer(o.fx, M, { bw: 3, box: BOX });
}
/* ---- granjero que riega la grieta ---- */
const crackAt = (x, z = 0) => { const M = mat(x, z), P = proj(C.x, C.y, C.z), dx = P.x - M[4], dy = P.y - M[5], D_ = M[0] * M[3] - M[1] * M[2]; return [(dx * M[3] - dy * M[2]) / D_, (dy * M[0] - dx * M[1]) / D_]; };
function keys(g, PO) {
  const k = [[-9, 212, 648, 24]], at = (a, dx, dy) => [g[0] + dx - D.SL * Math.cos(a * RAD), g[1] + dy - D.SL * S(a * RAD), a];
  PO.forEach((p, i) => { const gap = (PO[i + 1] ?? p + 9) - p, f = Math.min(1, ((p - (PO[i - 1] ?? p - 9))) / .92), h = Math.min(.27, gap * .30); k.push([p - .40 * f, 208, 668, 34], [p - .27 * f, 268, 590, 20], [p - .05, ...at(-14, -34, -40)], [p + .09, ...at(27, -30, -34)], [p + h, ...at(24, -32, -36)]); if (gap > .85) k.push([p + .44, 214, 640, 26]); });
  k.push([1e3, 218, 640, 22]); return k;
}
function pose(t, k) { let i = 0; while (k[i + 1][0] < t) i++; const a = k[i], b = k[i + 1], d = Math.min(b[0] - a[0], .24), q = cl((t - a[0]) / d), e = back(q, 1.25); return [mix(a[1], b[1], e), mix(a[2], b[2], e) - S(Math.PI * q) * 10, mix(a[3], b[3], back(q, 1.9))]; }
function waterer(t, PO, o = {}) {
  const x = o.x || 0, z = o.z || 0, M = mat(x, z, 1, 1, 0, 0, o.sx || 1), g = crackAt(x, z), k = keys(g, PO), [hx, hy, ang] = pose(t, k), [h2, h3] = pose(t - 1 / 60, k), sp = Math.hypot(hx - h2, hy - h3), hit = PO.map(p => t - p);
  const act = Math.max(0, ...hit.map(d => bump(d - .06, .028))), sc = Math.max(0, ...hit.map(d => bump(d + .37, .006))), ring = hit.reduce((a, d) => d > 0 && d < 2 ? a + Math.exp(-d * 9) * S(d * 30) : a, 0);
  let fill = 0, slide = 0; hit.forEach(d => { if (d > -.40 && d < .26) { fill = Math.max(fill, cl((d + .40) / .08) * (1 - ss((d - .05) / .19))); slide = cl(d / .12); } }); fill *= o.fill || 1;
  const P = def({ lean: 13 * act - 4 * sc + ring * 2, tilt: 4.5 * act - 2.5 * sc + ring * 1.6 + S(t * 3) * .5, dy: S(t * 5.2) + 7 * sc - 4 * act + ring * 3, squash: .05 * sc - .028 * act + ring * .016, hat: ring * 2.2 - 2 * act + 1.5 * sc, swing: -ring * 7 - act * 5, look: [2 + 2 * act, 4 * sc + (1 - act) * 2 - act * 1.5], brow: 5 * act, smile: .1 + .25 * act,
    bowl: [300 + 3 * act, 688 + S(t * 5.2) * 1.5 + 6 * sc + ring * 2], bowlTilt: 3 * sc - 2 * act + ring * 1.5, level: o.level ?? .8, hand: [hx, hy], ang, stretch: 1 + cl(sp / 260, 0, .1), wob: ring * 9 + S(t * 9) * 1.5, fill, slide, jig: S(t * 38) * 2.2, ...(o.P || {}) });
  shadow(x, z);
  layer(() => D.legs(P), M, { box: BOX }); layer(() => { D.backArm(P); D.body(P); D.head(P); }, M, { box: BOX }); layer(() => D.bowl(P, t), M, { sh: 4 });
  const tip = [hx + Math.cos(ang * RAD) * (D.SL + 27), hy + S(ang * RAD) * (D.SL + 27)];
  if (!o.single) layer(() => PO.forEach((p, n) => { const d = t - p, e = d * Math.max(1, .34 / (((PO[n + 1] ?? p + 9) - p) * .30)); if (e > .05 && e < .34) D.pour(tip, [g[0] + 6, g[1] + 40], ss((e - .19) / .15), ss((e - .05) / .08), 15);
    if (d > .11 && d < .95) for (let i = 0; i < 9; i++) { const q = d - .11 - i * .014, r = D.R(n * 20 + i), r2 = D.R(n * 31 + i + 50); if (q < 0) continue; const vx = -190 + r * 330, vy = -190 - r2 * 230, z_ = (4.5 + r2 * 6.5) * cl((.62 - q) / .2); if (z_ > .6) D.drop(g[0] - 2 + vx * q, g[1] + 24 + vy * q + 1150 * q * q, z_, Math.atan2(vy + 2300 * q, vx) - Math.PI / 2); } }), M, { bw: 2.9 });
  layer(() => { D.arm(P); D.spoon(P); }, M, { sh: 5 });
  if (!o.single) layer(() => PO.forEach(p => { const d = (t - p - .11) / .2; if (d > 0 && d < 1) D.splash(g[0], g[1] + 26, d); }), M, { bw: 2.6 });
}
/* ---- ayudas de escena ---- */
const laugh = (t, ph = 0, o = {}) => { const a = S(t * 24 + ph), b = S(t * 3.1 + ph); return def({ eye: 'laugh', mouth: 'open', open: .72 + .28 * a, big: 1, tilt: -5 + 4 * b + a * 1.3, dy: 4 * a, squash: .018 * a, hat: 2.5 * a, brow: 6, lean: 6 * b, ...o }); };
const sack = (x, y, a) => () => D.jug(x, y, a);
const farmerBowl = (t, P, o) => person('farmer', { bowl: [300, 690 + S(t * 5) * 1.5], bowlTilt: 0, level: .8, ...P }, { ...o, armB: [243, 708], bendB: 1, mid: () => D.bowl({ bowl: [300, 690 + S(t * 5) * 1.5], bowlTilt: o.bt || 0, level: o.level ?? .5 }, t) });
const talkF = t => talk(t);
const quake = (t, a) => [S(t * 71) * a + S(t * 113) * a * .6, S(t * 83 + 1) * a];
const w0 = PO => t => PO.reduce((s, p) => s + ss((t - p - .12) / .35), 0);
const turn = (t, t0, d = .18) => { const k = cl((t - t0) / d); return { sx: Math.max(.05, Math.abs(Math.cos(k * Math.PI))), on: k > .5 }; }; // giro de papel
const sd = t => { const d = t - 39.68; return d <= 0 ? 0 : d < .10 ? d * 1.6 : .16 + (d - .10) * .30 + Math.max(0, d - .72) * .9; }; // camara lenta
/* ---- efectos ---- */
const pt = (M, p) => [M[0] * p[0] + M[2] * p[1] + M[4], M[1] * p[0] + M[3] * p[1] + M[5]];
function rays(t, a) { if (a <= 0) return; const P = proj(C.x, C.y, C.z); out.save(); out.setTransform(1, 0, 0, 1, P.x, P.y); out.globalCompositeOperation = 'screen'; for (let i = 0; i < 16; i++) { const g = i / 16 * 6.283 + .25 * S(t * 1.3 + i), w = .05 + .07 * D.R(i), q = out.createRadialGradient(0, 0, 0, 0, 0, 1500); q.addColorStop(0, `rgba(200,250,255,${a * (.5 + .5 * D.R(i + 4))})`); q.addColorStop(1, 'rgba(120,220,255,0)'); out.fillStyle = q; out.beginPath(); out.moveTo(0, 0); out.lineTo(Math.cos(g - w) * 1700, S(g - w) * 1700); out.lineTo(Math.cos(g + w) * 1700, S(g + w) * 1700); out.fill(); } out.restore(); }
function speed(x, y, k) { if (k <= 0 || k >= 1) return; out.save(); out.setTransform(1, 0, 0, 1, x, y); out.globalAlpha = 1 - k; for (let i = 0; i < 40; i++) { const a = i / 40 * 6.283 + D.R(i) * .1, r = 380 + 500 * k + 200 * D.R(i + 3), w = .008 + .014 * D.R(i + 7); out.fillStyle = i % 2 ? '#fffbe6' : '#2e1a10'; out.beginPath(); out.moveTo(Math.cos(a) * r, S(a) * r); out.lineTo(Math.cos(a - w) * 2200, S(a - w) * 2200); out.lineTo(Math.cos(a + w) * 2200, S(a + w) * 2200); out.fill(); } out.restore(); }
function sign(txt, y, q, r) { out.save(); out.translate(W / 2, y); out.rotate(r); out.scale(q, q); out.font = '700 82px Fredoka'; const w = out.measureText(txt).width / 2 + 46; out.shadowColor = 'rgba(0,0,0,.45)'; out.shadowBlur = 22; out.shadowOffsetY = 12; out.fillStyle = '#fdf1d8'; out.strokeStyle = '#2e1a10'; out.lineWidth = 9; out.beginPath(); out.moveTo(-w, -68); out.lineTo(w + 6, -74); out.lineTo(w, 66); out.lineTo(-w - 7, 72); out.closePath(); out.fill(); out.shadowColor = 'transparent'; out.stroke(); out.textAlign = 'center'; out.textBaseline = 'middle'; out.lineJoin = 'round'; out.lineWidth = 12; out.strokeText(txt, 0, 4); out.fillStyle = '#e8503a'; out.fillText(txt, 0, 4); out.restore(); }
function boom(x, y, k) { if (k >= 1) return; out.save(); out.translate(x, y); out.globalAlpha = 1 - k * k; for (const [r, c] of [[1, '#2e1a10'], [.92, '#fff3c9'], [.6, '#ffffff']]) { out.fillStyle = c; out.beginPath(); for (let i = 0; i < 24; i++) { const a = i / 24 * 6.283, d = (i % 2 ? 150 : 330 + 70 * D.R(i)) * r * back(k * 1.6); out.lineTo(Math.cos(a) * d, S(a) * d); } out.fill(); } out.restore(); }
function creak(t, t0) { const k = (t - t0) / .35; if (k < 0 || k > 1) return; const M = mat(0, 0), g = crackAt(0); layer(() => { for (let s of [-1, 1]) for (let i = 0; i < 3; i++) D.shard(g[0] + s * (40 + 90 * k), g[1] - 90 + i * 70 + 200 * k * k, 7 * (1 - k * .5), i + k * 8, '#8fc3bd', i * 5); }, M, { bw: 2.5 }); }
function glints(t) { out.save(); for (let i = 0; i < 9; i++) { const q = (t * 1.1 + D.R(i)) % 1, s = S(q * Math.PI), x = W * (.36 + .3 * D.R(i + 5)), y = H * (.08 + .8 * D.R(i + 12)); out.setTransform(s, 0, 0, s, x, y); out.fillStyle = '#fff'; out.beginPath(); for (let j = 0; j < 8; j++) { const r = j % 2 ? 9 : 46; out.lineTo(Math.cos(j * .785) * r, S(j * .785) * r); } out.fill(); } out.restore(); }
function dust(t, u) { const M = mat(0, 0), g = crackAt(0); layer(() => { for (let i = 0; i < 16; i++) { const q = (t * 1.3 + D.R(i)) % 1; D.shard(g[0] - 170 + 330 * D.R(i + 3) + 14 * q, g[1] - 330 + 420 * D.R(i + 8) + 420 * q * q, (4 + 8 * D.R(i + 1)) * u, i + q * 7, '#7fb3ae', i * 3); } }, M, { bw: 2.4 }); }
function burst(d) { const M = mat(0, 0), g = crackAt(0); layer(() => { for (let i = 0; i < 46; i++) { const a = -3.0 + 2.9 * D.R(i), v = 420 + 900 * D.R(i + 30), q = Math.max(0, d - .02), x = g[0] + Math.cos(a) * v * q, y = g[1] + 200 * (D.R(i + 9) - .7) + S(a) * v * q + 900 * q * q, big = 1 + d * 1.2; if (y > 1120) continue; i % 3 ? D.drop(x, y, (7 + 13 * D.R(i + 5)) * big, Math.atan2(S(a) * v + 1800 * q, Math.cos(a) * v) - 1.57) : D.shard(x, y, (12 + 26 * D.R(i + 5)) * big, i + d * 9 * (D.R(i) - .5), i % 2 ? '#7cb0ab' : '#c9f2f8', i * 7); } }, M, { bw: 4 }); if (d > .35) spray(T); }
function spray(t) { const M = mat(0, 0), g = crackAt(0); layer(() => { for (let i = 0; i < 20; i++) { const k = (t * 1.25 + D.R(i)) % 1, s = D.R(i + 7) - .5, vx = s * 460, vy = -330 - 250 * D.R(i + 3); D.drop(g[0] + 10 + s * 90 + vx * k, 1015 + vy * k + 640 * k * k, (6 + 7 * D.R(i + 2)) * (1 - k * .45), Math.atan2(vy + 1280 * k, vx) - 1.57); } }, M, { bw: 3 }); }
function flakes(t, n, sp) { const px = H / (2 * TAN * V[2]); out.fillStyle = '#f4fffc'; for (let i = 0; i < n; i++) { const z = .5 + D.R(i) * 1.6, m = (D.R(i + 7) * 1.3 + t * .045 * z * sp + S(t * 1.7 + i) * .012 - (V[0] - .4) * .5 * z) % 1.2, x = (m + 1.2) % 1.2 * W - 60, y = (((D.R(i + 90) + t * .13 * z * sp + (V[1] - 1.2) * z) % 1.05) + 1.05) % 1.05 * H; out.globalAlpha = .7; out.beginPath(); out.arc(x, y, (1.6 + 2.4 * D.R(i + 40)) * z * px / 700 * (sp > 1.2 ? 1.5 : 1), 0, 7); out.fill(); } out.globalAlpha = 1; }
/* ---- subtitulos ---- */
const SUB = []; for (const l of TM.lines) { let c = []; const push = (end) => { let k = []; if (!end && c.length > 1 && /^(a|the|his|to|he|in|for|it|and|when|of|by|just)$/i.test(c[c.length - 1][0])) k = [c.pop()]; if (c.length) SUB.push({ x: c.map(w => w[0]).join(' ').replace(/[.,]+$/, ''), a: c[0][1], b: c[c.length - 1][2] }); c = k; }; for (const w of l.w) { if (c.length && [...c, w].map(q => q[0]).join(' ').length > 17) push(); c.push(w); if (/[.,?!]$/.test(w[0])) push(1); } push(1); }
SUB.forEach((s, i) => { s.a -= .03; const n = SUB[i + 1]; s.b = n ? Math.min(n.a - .03, s.b + .35) : s.b + .8; });
function subs(t) { const s = SUB.find(s => t >= s.a && t < s.b); if (!s) return; const k = back((t - s.a) / .13, 2.2), z = .86 + .14 * k; out.save(); out.translate(W / 2, H * .715); out.scale(z, z); out.font = '700 92px Fredoka'; const w = out.measureText(s.x).width; if (w > 940) out.scale(940 / w, 940 / w); out.textAlign = 'center'; out.textBaseline = 'middle'; out.lineJoin = 'round'; out.shadowColor = 'rgba(0,0,0,.55)'; out.shadowBlur = 14; out.shadowOffsetY = 7; out.strokeStyle = '#2a2320'; out.lineWidth = 17; out.strokeText(s.x, 0, 0); out.shadowColor = 'transparent'; out.fillStyle = '#fff'; out.fillText(s.x, 0, 0); out.restore(); }

const HX = { D, K, G, C, W, HH: H, mix, back, ramp, ss, io, bump, cl, S, def, laugh, person, waterer, farmerBowl, layer, mat, pt, crackAt, talk, quake, sign, boom, creak, glints, dust, burst, spray, w0, turn, proj, rays, setChunks, speed, out, lx, toC, sd, setCam, setT: t => { T = t; }, cam3: cam }, SH = SHOTS(HX);
window.HX = HX; window.still = shot => { SH.splice(0, SH.length, { b: 99, env: {}, ...shot }); frame(0); };
window.shots = SH.map(s => s.b); window.dur = TM.dur;
window.frame = t => {
  T = t; const i = SH.findIndex(s => t < s.b), s = SH[i], a = i ? SH[i - 1].b : 0, b = Math.min(s.b, TM.dur), u = cl((t - a) / (b - a)); setCam(s.cam(t, u)); setChunks(0); const e = typeof s.env === 'function' ? s.env(t) : s.env;
  for (const k of ['night', 'dawn', 'ice', 'wcr', 'bigcr', 'water', 'wet']) G[k].value = e[k] || 0; G.time.value = t; G.cen.value.set(...(e.cen || [.3, .3])); tint = e.tint ?? (e.night || 0); warm = e.dawn || 0;
  const op = e.open || 0; parts.whole.visible = !op; parts.L.visible = parts.R.visible = parts.fall.visible = !!op; for (const [p, sg] of [[parts.L, -1], [parts.R, 1]]) { p.position.copy(parts.CEN).addScaledVector(parts.T, sg * .30 * op); p.rotation.z = -sg * .10 * op; p.position.y -= .06 * op; }
  setChunks(e.chunk || 0); gl.render(scene, cam);
  out.setTransform(1, 0, 0, 1, 0, 0); out.globalCompositeOperation = 'source-over'; out.globalAlpha = 1; out.drawImage(gl.domElement, 0, 0, W, H);
  s.draw(t, u); out.setTransform(1, 0, 0, 1, 0, 0); if (s.flat) return;
  const sn = typeof s.snow === 'function' ? s.snow(t) : s.snow || 0; if (warm < .5) flakes(t, sn ? 40 + 150 * sn : V[2] > 1.4 ? 26 : 0, sn ? 1.2 + 2.2 * sn : 1);
  const n = tint, GP = proj(C.x, C.y, C.z), [gx, gy] = V[0] > -4 && V[0] < 4 ? [cl(GP.x, -200, W + 200), cl(GP.y, 0, H)] : [W * .5, H * .4]; out.globalCompositeOperation = 'soft-light'; let q = out.createRadialGradient(gx - 60, gy - 120, 60, gx - 60, gy - 120, 1300); q.addColorStop(0, warm ? 'rgba(255,240,200,.5)' : `rgba(225,255,240,${.45 - .15 * n})`); q.addColorStop(.5, warm ? 'rgba(255,200,150,.12)' : 'rgba(120,200,195,.12)'); q.addColorStop(1, warm ? 'rgba(60,20,50,.45)' : 'rgba(5,30,45,.6)'); out.fillStyle = q; out.fillRect(0, 0, W, H);
  out.globalCompositeOperation = 'multiply'; q = out.createRadialGradient(W / 2, H * .47, H * .33, W / 2, H * .47, H * .64); q.addColorStop(0, '#fff'); q.addColorStop(1, warm ? 'rgb(160,125,130)' : 'rgb(95,130,142)'); out.fillStyle = q; out.fillRect(0, 0, W, H); out.globalCompositeOperation = 'source-over';
  const z = s.zip ? 1 - (t - a) / (.13 * (s.zip || 1)) : 0; if (z > 0 && a > 0) { bx.globalCompositeOperation = 'source-over'; bx.clearRect(0, 0, W, H); bx.drawImage(cv, 0, 0); for (let i = 1; i <= 7; i++) { const k = 1 + .045 * i * z; out.globalAlpha = .30 * (1 - i / 9); out.drawImage(B, W / 2 - W / 2 * k, H / 2 - H / 2 * k, W * k, H * k); } out.globalAlpha = 1; }
  if (!window.NOSUB) subs(t);
};
window.ready = true;
window.subframe = t => { out.setTransform(1, 0, 0, 1, 0, 0); out.globalAlpha = 1; out.globalCompositeOperation = 'source-over'; out.clearRect(0, 0, W, H); subs(t); };
