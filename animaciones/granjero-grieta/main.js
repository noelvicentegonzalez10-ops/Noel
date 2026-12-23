import * as THREE from 'three';
import { build, C, wet, time } from './world.js';
import * as D from './puppet.js';
const W = 1080, H = 1920, SS = 1.25, FOV = 35, TAN = Math.tan(FOV / 2 * Math.PI / 180);
const cv = document.getElementById('c'), out = cv.getContext('2d'); cv.width = W; cv.height = H;
const gl = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); gl.setSize(W * SS, H * SS, false); gl.outputColorSpace = THREE.LinearSRGBColorSpace;
const cam = new THREE.PerspectiveCamera(FOV, W / H, .05, 80), scene = build();
const mk = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return c; }; const L = mk(), lx = L.getContext('2d'), B = mk(), bx = B.getContext('2d');
// grano de papel
const grain = (() => { const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d'), d = x.createImageData(512, 512); for (let i = 0; i < 512 * 512; i++) { const v = 128 + (D.R(i * .37) - .5) * 60; d.data.set([v, v, v, 255], i * 4); } x.putImageData(d, 0, 0); const o = document.createElement('canvas'); o.width = o.height = 512; const y = o.getContext('2d'); y.filter = 'blur(.7px)'; y.drawImage(c, 0, 0); return o; })();

const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ss = x => { x = cl(x); return x * x * (3 - 2 * x); }, io = x => { x = cl(x); return x < .5 ? 8 * x ** 4 : 1 - (-2 * x + 2) ** 4 / 2; };
const back = (x, k = 1.5) => { x = cl(x); return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2; }, mix = (a, b, t) => a + (b - a) * t;
const POUR = [.66, 1.66, 2.58];
// pose de cuchara: [t, x, y, ang, fuerza de rebote]; la posicion 'g' se calcula respecto a la grieta
function keys(g) {
  const S = [212, 648, 24], k = [[-.3, ...S], [.0, 214, 655, 26]], at = (a, dx, dy) => [g[0] + dx - D.SL * Math.cos(a * Math.PI / 180), g[1] + dy - D.SL * Math.sin(a * Math.PI / 180), a];
  POUR.forEach((p, i) => { k.push([p - .40, 208, 668, 34], [p - .27, 268, 590, 20], [p - .05, ...at(-14, -34, -40)], [p + .09, ...at(27, -30, -34)], [p + .27, ...at(24, -32, -36)]); if (i < 2) k.push([p + .44, 214, 640, 26]); });
  k.push([POUR[2] + .52, 218, 640, 22], [9, 218, 640, 22]); return k;
}
function pose(t, g) {
  const k = keys(g); let i = 0; while (k[i + 1][0] < t) i++; const a = k[i], b = k[i + 1], d = Math.min(b[0] - a[0], .24), e = back((t - a[0]) / d, 1.25);
  return [mix(a[1], b[1], e), mix(a[2], b[2], e) - Math.sin(Math.PI * cl((t - a[0]) / d)) * 10, mix(a[3], b[3], back((t - a[0]) / d, 1.9))];
}
const camAt = t => { const A = [.385, 1.22, 4.15], Z = [.70, 1.235, 2.12], E = [.27, 1.30, 5.25]; const p = io((t - .92) / .42), q = back((t - 2.86) / .5, .9) * (t > 2.86);
  const v = A.map((a, i) => mix(mix(a, Z[i], p), E[i], q)); v[2] -= .10 * ss(t / .9) * (1 - p) + .10 * cl((t - 1.34) / 1.5) * (1 - q) + .07 * cl((t - 3.3) / .7); return v; };

function layer(draw, M, bw, shade) { // grupo recortado con borde de pegatina
  lx.setTransform(1, 0, 0, 1, 0, 0); lx.globalCompositeOperation = 'source-over'; lx.clearRect(0, 0, W, H); D.use(lx); lx.setTransform(...M); draw(); lx.setTransform(1, 0, 0, 1, 0, 0);
  bx.globalCompositeOperation = 'source-over'; bx.clearRect(0, 0, W, H); for (let i = 0; i < 28; i++) bx.drawImage(L, Math.cos(i / 28 * 6.2832) * bw, Math.sin(i / 28 * 6.2832) * bw);
  bx.globalCompositeOperation = 'source-in'; bx.fillStyle = D.BORDER; bx.fillRect(0, 0, W, H);
  if (shade) { out.save(); out.globalAlpha = .34; out.filter = `blur(${bw * 2.6}px) brightness(0)`; out.drawImage(B, bw * shade, bw * shade * .9); out.restore(); }
  lx.globalCompositeOperation = 'source-atop'; lx.globalAlpha = .22; lx.fillStyle = lx.createPattern(grain, 'repeat'); lx.globalCompositeOperation = 'source-atop'; lx.globalAlpha = .07; lx.fillRect(0, 0, W, H); lx.globalAlpha = 1;
  out.drawImage(B, 0, 0); out.drawImage(L, 0, 0);
}
window.frame = t => {
  const [cx, cy, cz] = camAt(t); cam.position.set(cx, cy, cz); cam.rotation.set(0, 0, 0); cam.updateMatrixWorld();
  wet.value = POUR.reduce((s, p) => s + ss((t - p - .12) / .35), 0); time.value = t; gl.render(scene, cam);
  out.setTransform(1, 0, 0, 1, 0, 0); out.globalCompositeOperation = 'source-over'; out.imageSmoothingQuality = 'high'; out.drawImage(gl.domElement, 0, 0, W, H);
  // el personaje vive en el plano z=0, paralelo a la camara
  const px = H / (2 * TAN * cz), s = px / 400, M = [s, 0, 0, s, W / 2 + (0 - cx) * px - 140 * s, H / 2 + cy * px - 1065 * s];
  const k = cz / (cz - C.z), g = [140 + (cx + (C.x - cx) * k) * 400, 1065 - (cy + (C.y - cy) * k) * 400];
  const [hx, hy, ang] = pose(t, g), v = 1 / 60, [h2, h3] = pose(t - v, g), sp = Math.hypot(hx - h2, hy - h3);
  const hit = POUR.map(p => t - p), act = Math.max(...hit.map(d => Math.exp(-((d - .06) ** 2) / .028))), sc = Math.max(...hit.map(d => Math.exp(-((d + .37) ** 2) / .006)));
  const ring = hit.reduce((a, d) => d > 0 ? a + Math.exp(-d * 9) * Math.sin(d * 30) : a, 0);
  let fill = 0, slide = 0; POUR.forEach(p => { const d = t - p; if (d > -.42 && d < .26) { fill = cl((d + .42) / .08) * (1 - ss((d - .05) / .19)); slide = cl((d - .0) / .12); } });
  const br = Math.sin(t * 5.2) * 1.5, end = ss((t - 3.0) / .25), blink = Math.max(0, 1 - Math.abs(t - 3.5) / .085) * 1.35;
  const P = { lean: 13 * act - 4 * sc + ring * 2, tilt: 4.5 * act - 2.5 * sc + ring * 1.6 + end * -1.5 + Math.sin(t * 3) * .5, dy: br * .7 + 7 * sc - 4 * act + ring * 3, squash: .05 * sc - .028 * act + ring * .016, hat: ring * 2.2 - 2 * act + 1.5 * sc, swing: -ring * 7 - act * 5 + Math.sin(t * 4) * 2,
    blink: cl(blink), look: [2 + 2 * act, 4 * sc + (1 - act) * 2 - act * 1.5], brow: 5 * act + 3 * end, smile: mix(.1 + .25 * act, .95, end),
    bowl: [300 + 3 * act, 688 + br + 6 * sc + ring * 2], bowlTilt: 3 * sc - 2 * act + ring * 1.5, level: 1 - .28 * wet.value / 1, hand: [hx, hy], ang, stretch: 1 + cl(sp / 260, 0, .1), wob: ring * 9 + Math.sin(t * 9) * 1.5, fill, slide, jig: Math.sin(t * 38) * 2.2 };
  const bw = 5.2 * s;
  layer(() => { D.legs(P); }, M, bw); layer(() => { D.backArm(P); D.body(P); D.head(P); }, M, bw); layer(() => D.bowl(P, t), M, bw, 4);
  // agua: chorro, gotas y golpe
  const tip = [hx + Math.cos(ang * Math.PI / 180) * (D.SL + 27), hy + Math.sin(ang * Math.PI / 180) * (D.SL + 27)];
  layer(() => { POUR.forEach((p, n) => { const d = t - p; if (d > .05 && d < .34) D.pour(tip, [g[0] + 6, g[1] + 40], ss((d - .19) / .15), ss((d - .05) / .08), 15); 
    if (d > .11 && d < .95) for (let i = 0; i < 9; i++) { const q = d - .11 - i * .014, r = D.R(n * 20 + i), r2 = D.R(n * 31 + i + 50); if (q < 0) continue; const vx = -190 + r * 330, vy = -190 - r2 * 230, x = g[0] - 2 + vx * q, y = g[1] + 24 + vy * q + 1150 * q * q, sz = (4.5 + r2 * 6.5) * cl((.62 - q) / .2) ; if (sz > .6) D.drop(x, y, sz, Math.atan2(vy + 2300 * q, vx) - Math.PI / 2); }
    if (d > -.24 && d < .3) { const q = d + .24, x = 330 + q * 70; if (q < .4) D.drop(x, 640 + 700 * q * q, 5.5 * cl((.4 - q) / .1), 0); } }); }, M, bw * .55);
  layer(() => { D.arm(P); D.spoon(P); }, M, bw, 5);
  layer(() => POUR.forEach(p => { const d = (t - p - .11) / .2; if (d > 0 && d < 1) D.splash(g[0], g[1] + 26, d); }), M, bw * .5);
  // copos sueltos
  out.fillStyle = '#f4fffc'; for (let i = 0; i < 34; i++) { const z = .5 + D.R(i) * 1.6, sz = (1.6 + 2.2 * D.R(i + 40)) * z * px / 700, x = ((D.R(i + 7) * 1.3 + t * .045 * z + Math.sin(t * 1.7 + i) * .012 - (cx - .4) * .5 * z) % 1.2 + 1.2) % 1.2 * W - 60, y = ((D.R(i + 90) + t * .13 * z + (cy - 1.2) * z) % 1.05) * H; out.globalAlpha = .55; out.beginPath(); out.arc(x, y, sz, 0, 7); out.fill(); } out.globalAlpha = 1;
  // luz cinematografica
  const [gx, gy] = [g[0] * s + M[4], g[1] * s + M[5]]; out.globalCompositeOperation = 'soft-light'; let G = out.createRadialGradient(gx - 60, gy - 120, 60, gx - 60, gy - 120, 1250); G.addColorStop(0, 'rgba(225,255,240,.45)'); G.addColorStop(.5, 'rgba(120,200,195,.12)'); G.addColorStop(1, 'rgba(5,30,45,.65)'); out.fillStyle = G; out.fillRect(0, 0, W, H);
  out.globalCompositeOperation = 'multiply'; G = out.createRadialGradient(W / 2, H * .47, H * .33, W / 2, H * .47, H * .64); G.addColorStop(0, 'rgba(255,255,255,1)'); G.addColorStop(1, 'rgba(95,130,142,1)'); out.fillStyle = G; out.fillRect(0, 0, W, H);
  out.globalCompositeOperation = 'source-over';
};
window.ready = true;
