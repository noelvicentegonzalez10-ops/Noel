// La bola del rascacielos (tuned mass damper): UNA SOLA TOMA. La camara vuela entre dos torres, el mar y un parque sin cortar.
// Mapa: torre A x 0 (bola en 2.2,-1.7; soldador -.35) · ascensor -8.6 · torre B x 24 (fiesta) · faro 12,-92 · parque x -120
window.CINE = 1; window.PALO = 1; window.SUAVE = 0; window.LARGO = 12; window.SUBY = 1300; window.SUBT = 96; window.DOF = .4;
window.NECESITA = ['torres', 'cielo:dia']; window.SUELO = -58;
{
 const s01 = (t, a, b) => { const k = Math.max(0, Math.min(1, (t - a) / (b - a))); return k * k * (3 - 2 * k); };
 // balanceo de las torres (radianes, pivote 60 m abajo)
 window.WB = t => t < 30.3 || t > 61.5 ? 0 : (.006 + .012 * s01(t, 32, 34.4) + .032 * s01(t, 34.6, 36.8)) * (1 - .8 * s01(t, 37.4, 38)) * Math.sin((t - 30.3) * 2.6);
 window.WA = t => .09 * s01(t, 53.5, 54.3) * (1 - s01(t, 55.3, 56)) - .016 * Math.sin((t - 56.4) * 5) * s01(t, 56.4, 56.7) * (1 - s01(t, 57.2, 58.4));
 window.BOLA = t => { const st = .10 * s01(t, 22.9, 24) * (1 - s01(t, 58.4, 60)) * (1 - s01(t, 43.6, 44.6) * (1 - s01(t, 46.6, 47))) * Math.sin(t * 2.4); return t > 53.3 && t < 58.6 ? .30 * s01(t, 54.7, 55.4) * (1 - s01(t, 55.7, 56.3)) + .21 * Math.sin((t - 56.5) * 4.2) * s01(t, 56.5, 56.9) * Math.exp(-Math.max(0, t - 57.4) * .9) : st; };
 window.DESB = t => -60 * Math.sin(window.WB(t)); window.DESA = t => -60 * Math.sin(window.WA(t));
 const T = window.TOMA = [
  [0, .95, [24, 3, 3.9, .15, 1.45, -.8], [18, 4, 4.3, .4, 1.5, -.8]],
  [1.5, 2.4, [-14, -4, 6.4, .9, 1.95, -1.4], [-6, -6, 7.2, 1.0, 2.2, -1.4]],
  [3.15, 3.7, [16, 12, 15, 1, .5, -1], [12, 16, 16, 1, 0, -1]],
  [4.35, 5.1, [4, 58, 17, 1.5, -14, 9], [-8, 63, 15, 1.5, -19, 12]],
  [5.85, 7.3, [-28, 6, 6.2, -8.6, -13.5, 1.2], [-20, 2, 5.4, -8.6, -5.2, 1.2]],
  [8.0, 9.0, [-14, 3, 5.4, -1.8, 1.3, -.4], [-8, 3, 5.0, -1.4, 1.35, -.4]],
  [9.55, 10.75, [6, 0, 2.9, -1.75, 1.5, -.2], [2, 0, 2.5, -1.75, 1.52, -.2]],
  [11.2, 11.85, [-20, 0, 5.6, .6, 1.6, -.9], [-15, 0, 5.3, .7, 1.6, -.9]],
  [12.3, 13.4, [18, 3, 3.6, -.7, 1.4, -.6], [12, 3, 3.3, -.65, 1.42, -.6]],
  [13.95, 14.85, [-12, -6, 2.8, .2, 1.75, -.9], [-8, -6, 2.5, .25, 1.8, -.9]],
  [15.55, 17.0, [20, -7, 5.0, -.6, 2.1, -1], [14, -8, 5.6, -.9, 2.5, -1]],
  [17.55, 18.6, [-8, 1, 3.3, -1.55, 1.45, -.2], [-3, 1, 2.9, -1.6, 1.48, -.2]],
  [19.1, 20.3, [-18, 4, 6.8, .1, 1.6, -1], [-10, 4, 6.4, .2, 1.6, -1]],
  [20.75, 22.4, [10, 0, 2.9, -.3, 1.5, -.8], [4, 0, 2.35, -.3, 1.52, -.8]],
  [23.05, 23.75, [-10, 2, 7.6, .2, 2.6, -1], [-6, 2, 7.2, 0, 2.6, -1]],
  [24.2, 25.95, [-16, 5, 4.6, -4.0, 1.25, -.4], [-6, 4, 4.0, -4.0, 1.3, -.4]],
  [26.9, 28.5, [16, 4, 4.4, 23.6, 1.35, -.2], [8, 3, 3.7, 23.7, 1.4, -.2]],
  [29.0, 30.35, [-14, 6, 6.6, 23.6, 1.7, -.6], [-4, 6, 6.0, 23.8, 1.7, -.6]],
  [30.85, 32.2, [12, 20, 4.0, 26.9, 1.25, .8], [4, 18, 3.6, 27.2, 1.25, .8]],
  [32.75, 34.3, [-16, 6, 5.4, 21.6, 1.2, -.4], [-6, 6, 5.2, 24.4, 1.2, -.4]],
  [35.0, 37.2, [-24, 6, 30, 22, -5, 0], [-12, 9, 33, 22, -7, 0]],
  [38.2, 39.7, [-10, 4, 34, 11, -48, -92], [-4, 3, 31, 11, -47, -92]],
  [40.2, 41.2, [4, 9, 46, 11, -22, -72], [3, 7, 42, 8, -9, -48]],
  [42.0, 44.2, [-14, 2, 5.6, .9, 1.75, -.8], [-6, 1, 5.2, .9, 1.75, -.8]],
  [44.8, 46.3, [10, 1, 4.3, 2.2, 1.95, -.4], [3, 0, 3.5, 2.2, 1.9, -.4]],
  [47.15, 49.95, [-12, 4, 9.4, -120.2, 2.0, -.4], [2, 3, 8.6, -120.2, 2.0, -.4]],
  [50.4, 51.5, [10, 3, 7.8, -120.4, 2.35, -.4], [6, 3, 7.3, -120.4, 2.35, -.4]],
  [52.3, 53.2, [-14, 0, 6.6, .9, 1.9, -1.4], [-8, 0, 6.8, .8, 1.9, -1.4]],
  [53.9, 56.0, [-6, 3, 36, -2.2, -.6, -1], [4, 3, 34, -2.0, -.2, -1]],
  [56.6, 57.9, [12, -3, 7.8, 1.0, 2.1, -1.2], [2, -2, 7.2, 1.0, 2.1, -1.2]],
  [58.5, 59.4, [-16, -4, 20, .5, 0, -1], [-10, -2, 17, .6, 1, -1]],
  [59.95, 61.2, [12, -3, 6.4, -.5, 2.2, -.6], [6, -4, 6.4, -.5, 2.3, -.6]],
  [61.55, 62.0, [4, 0, 5.0, -.9, 1.75, -.6], [4, 0, 4.8, -.8, 1.7, -.6]],
  [62.45, 62.6, [28, 3, 3.85, .12, 1.45, -.8], [24, 3, 3.9, .15, 1.45, -.8]]];
 const ang = (P, t) => { let i = P.findIndex(s => t <= s[1]); if (i < 0) i = P.length - 1; const s = P[i]; if (t >= s[0] || !i) { const u = Math.max(0, (t - s[0]) / (s[1] - s[0])); return s[2].map((v, q) => v + (s[3][q] - v) * u); }
  const p = P[i - 1], h = s[0] - p[1], u = (t - p[1]) / h, u2 = u * u, u3 = u2 * u, LE = Math.hypot(s[2][3] - p[3][3], s[2][4] - p[3][4], s[2][5] - p[3][5]), far = Math.min(1, LE / 10), arc = Math.sin(Math.PI * u) ** 2;
  return s[2].map((B, q) => { const A = p[3][q], va = (p[3][q] - p[2][q]) / (p[1] - p[0]) * h, vb = (s[3][q] - B) / (s[1] - s[0]) * h; return (2 * u3 - 3 * u2 + 1) * A + (u3 - 2 * u2 + u) * va + (3 * u2 - 2 * u3) * B + (u3 - u2) * vb + (q === 2 ? 1.7 * far * arc : q === 1 ? 5 * far * arc : 0); }); };
 window.TOMAK = t => { const K = ang(T, t); if (K[3] > 14 && K[5] > -20) K[3] += .85 * DESB(t); return K; }; window.BARRIDOS = T.slice(1).map((s, i) => { const p = T[i], d = Math.hypot(s[2][3] - p[3][3], s[2][4] - p[3][4], s[2][5] - p[3][5]) / (s[0] - p[1]); return [p[1] + .12, s[0] - .12, d > 7 ? 14 : d > 4 ? 10 : d > 2 ? 6 : 4, .85]; });
}
window.HISTORIA = E => {
 const { D, lx, S, person, def, ss, cl, mix, back, bump, INK, put, mundo, fondo, enP, enS, monta, R, ob, flash, relampago, out } = E, { BAJO, PICO, lluvia, zz } = COMUN(E), PI = Math.PI, abs = Math.abs;
 const u01 = (t, a, b) => ss(cl((t - a) / (b - a))), en = (t, a, b) => t >= a && t < b;
 const JAR = { armB: [40, 760], bendB: 1.4 }, CAD = { armF: [196, 742], bendF: -1.5, armB: [84, 742], bendB: 1.5 };
 
 const nube = (x, y, z, r, c) => { if (r > 2) enP(x, y, z, () => { lx.fillStyle = c; lx.beginPath(); lx.arc(140, 1050, r, 0, 7); lx.arc(140 + r * .8, 1050 + r * .25, r * .7, 0, 7); lx.arc(140 - r * .8, 1050 + r * .3, r * .62, 0, 7); lx.fill(); }, { bw: 3.4 }); };
 const polvo = (t, t0, x, z, n = 12, s = 1, d = 1.2) => { const k = (t - t0) / d; if (k < 0 || k > 1) return; for (let i = 0; i < n; i++) { const a = R(i) * 6.28, q = (1 - Math.pow(1 - k, 3)) * (.5 + R(i + 4)); nube(x + 1.9 * s * q * Math.cos(a), .1 + .8 * s * q * R(i + 9), z + .5 * q * S(a), 78 * s * S(PI * Math.pow(k, .45)) * (.6 + .6 * R(i + 3)), i % 2 ? '#e9c9a4' : '#d8ab84'); } };
 const rayas = (t, a = .8, c = '255,250,235') => enS(() => { lx.strokeStyle = `rgba(${c},${a})`; lx.lineCap = 'round'; const n = Math.floor(t * 12); for (let i = 0; i < 26; i++) { const q = i / 26 * 6.283 + R(i + n) * .2, r = 800 + 160 * R(i * 3 + n), x = Math.cos(q), s = S(q); lx.lineWidth = 3 + 7 * R(i + 2 * n); lx.beginPath(); lx.moveTo(540 + x * r * .72, 860 + s * r); lx.lineTo(540 + x * 1300, 860 + s * 1500); lx.stroke(); } }, { bw: 0 });
 const viento = (t, a = .5, n = 9) => { E.vuelca(); out.save(); out.setTransform(1, 0, 0, 1, 0, 0); out.lineCap = 'round'; for (let i = 0; i < n; i++) { const k = (t * (1.7 + R(i)) + R(i + 9)) % 1, x = 1500 - k * 2100, y = 120 + 1600 * R(i + 20), L = 320 + 300 * R(i + 5), g = out.createLinearGradient(x, 0, x - L, 0); g.addColorStop(0, 'rgba(235,248,255,0)'); g.addColorStop(.6, `rgba(235,248,255,${.55 * a * S(k * PI)})`); g.addColorStop(1, 'rgba(235,248,255,0)'); out.strokeStyle = g; out.lineWidth = 4 + 7 * R(i + 1); out.beginPath(); out.moveTo(x, y); out.bezierCurveTo(x - L * .4, y - 34, x - L * .7, y + 34, x - L, y); out.stroke(); } out.restore(); };
 const aguacero = (t, a) => { E.vuelca(); out.save(); out.setTransform(1, 0, 0, 1, 0, 0); out.lineCap = 'round'; for (let i = 0; i < 170; i++) { const z = R(i + 3) ** 2, k = (t * (2.2 + 1.6 * z) + R(i + 17)) % 1, x = R(i + 41) * 1700 - k * 560, y = k * 2300 - 200, L = 60 + 130 * z; out.strokeStyle = `rgba(214,238,246,${a * (.28 + .42 * z)})`; out.lineWidth = 1.6 + 3.2 * z; out.beginPath(); out.moveTo(x, y); out.lineTo(x - L * .27, y + L); out.stroke(); } out.restore(); };
 const hojas = (t, n = 16) => enS(() => { for (let i = 0; i < n; i++) { const k = (t * (.9 + .8 * R(i)) + R(i + 9)) % 1, x = 1200 - k * 1400, y = 200 + 1300 * R(i + 40) + 90 * S(k * 9 + i); lx.save(); lx.translate(x, y); lx.rotate(t * 7 + i); lx.fillStyle = i % 2 ? '#8fc24a' : '#4c8a30'; lx.beginPath(); lx.ellipse(0, 0, 19, 8, 0, 0, 7); lx.fill(); lx.restore(); } }, { bw: 3 });
 const brillo = (x, y, z, k) => { if (k <= 0 || k >= 1) return; enP(x, y, z, () => { const r = 74 * S(k * PI); lx.save(); lx.translate(140, 1065); lx.rotate(k * 1.2); lx.fillStyle = '#fffdf0'; lx.beginPath(); for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283, q = i % 2 ? r * .22 : r; lx.lineTo(q * Math.cos(a), q * S(a)); } lx.fill(); lx.restore(); }, { bw: 3 }); };
 const RAYOS = [[23.5, 300, 1.6], [25.4, 780, 1.3], [35.3, 240, 1.6], [36.6, 860, 1.8], [39.0, 300, 1.5], [54.0, 820, 1.5]], X0 = -120, PIV = 4.2;
 // chispas de soldar: resplandor y rayas que caen
 const chispas = (t, x, y, z, a = 1) => { if (a <= 0) return; E.vuelca(); const p = E.proj(x, y, z), q = E.proj(x, y + .5, z), e = abs(q.y - p.y) / 100; out.save(); out.setTransform(1, 0, 0, 1, 0, 0); out.globalCompositeOperation = 'lighter'; const f = .8 + .2 * S(t * 90); for (const [r, c] of [[230, `rgba(255,150,40,${.5 * a * f})`], [90, `rgba(255,235,170,${a * f})`]]) { const g = out.createRadialGradient(p.x, p.y, 0, p.x, p.y, r * e); g.addColorStop(0, c); g.addColorStop(1, 'rgba(255,120,20,0)'); out.fillStyle = g; out.fillRect(p.x - r * e, p.y - r * e, 2 * r * e, 2 * r * e); } out.lineCap = 'round'; for (let i = 0; i < 46; i++) { const n = Math.floor(t * 3.4 + R(i)), k = (t * 3.4 + R(i)) % 1, an = R(i * 7 + n) * 6.283, v = (120 + 260 * R(i + n * 3)) * e, P = u => [p.x + Math.cos(an) * v * u, p.y + S(an) * v * u * .8 + 330 * e * u * u], A = P(k), B = P(Math.max(0, k - .13)); out.strokeStyle = i % 3 ? `rgba(255,205,80,${a * (1 - k)})` : `rgba(255,255,230,${a * (1 - k)})`; out.lineWidth = (3 + 5 * R(i)) * Math.min(1.4, e); out.beginPath(); out.moveTo(...A); out.lineTo(...B); out.stroke(); } out.restore(); };
 // gotas que revientan en el suelo
 const salpica = (t, a, cx) => { if (a <= .05) return; E.vuelca(); out.save(); out.setTransform(1, 0, 0, 1, 0, 0); out.lineCap = 'round'; for (let i = 0; i < 70; i++) { const n = Math.floor(t * 5 + R(i)), k = (t * 5 + R(i)) % 1, x = cx + 9 * (R(i + n * 13) - .5), z = -5 + 7.6 * R(i * 3 + n), p = E.proj(x, .02, z), q = E.proj(x + .1, .02, z), e = abs(q.x - p.x); if (!(e > 1) || e > 90) continue; out.strokeStyle = `rgba(225,245,250,${.8 * a * (1 - k)})`; out.lineWidth = Math.max(1.5, e * .1); for (const s of [-1, 0, 1]) { out.beginPath(); out.moveTo(p.x + s * e * k, p.y - e * (.2 + k)); out.lineTo(p.x + s * e * (k + .25), p.y - e * (.55 + 1.3 * k)); out.stroke(); } } out.restore(); };
 const llave = (x, y, r) => { lx.save(); lx.translate(x, y); lx.rotate(r); lx.fillStyle = '#ccd4e2'; lx.beginPath(); lx.roundRect(-8, -100, 16, 124, 7); lx.fill(); lx.beginPath(); lx.arc(0, -108, 27, 0, 7); lx.fill(); lx.fillStyle = '#38405a'; lx.beginPath(); lx.moveTo(-11, -142); lx.lineTo(11, -142); lx.lineTo(9, -106); lx.lineTo(-9, -106); lx.fill(); lx.restore(); };
 const soplete = (x, y, r) => { lx.save(); lx.translate(x, y); lx.rotate(r); lx.fillStyle = '#e8b23c'; lx.beginPath(); lx.roundRect(-14, -58, 28, 84, 9); lx.fill(); lx.fillStyle = '#9a5a1c'; lx.fillRect(-14, -30, 28, 9); lx.fillRect(-14, -8, 28, 9); lx.fillStyle = '#5a6072'; lx.beginPath(); lx.roundRect(-7, -98, 14, 42, 4); lx.fill(); lx.restore(); };
 // ---- quien hace que, en cada momento
 const soldador = t => { const A = (p, o) => ['soldador', p, { ...BAJO, x: -.35, z: -.75, ...o }];
  const sol = () => { const v = 5 * S(t * 23); return A({ front: 0, cara: t < .5 || t > 62.2 ? 'concentra' : t < 1.2 ? 'loco' : 'listillo', look: [6, -2], lean: 10 + 3 * S(t * 6), tilt: -4 + 3 * S(t * 7), hat: 3 * S(t * 11), dy: -3 * abs(S(t * 9)) }, { armF: [330, 560 + v], bendF: -.5, armB: [300, 610], bendB: -.5, hold: () => { soplete(344, 545 + v, .95); D.fist(330, 562 + v); } }); };
  if (t < 7.6 || t > 61.9) return sol();
  if (t < 13.5) return A({ nuca: '#e8742c', front: 1, tilt: 3 * S(t * 5), dy: -3 * abs(S(t * 8)) }, { x: mix(-.35, -.2, u01(t, 7.6, 8)), armF: [262, 520 + 10 * S(t * 12)], bendF: .8, armB: [40, 560], bendB: -1, hold: () => llave(262, 518 + 10 * S(t * 12), .5) });
  if (t < 15.15) { const g = S((t - 13.6) * 11); return A({ front: 0, cara: t > 14.5 ? 'orgullo' : 'concentra', look: [6, -4], lean: 8 + 4 * g, tilt: -6 + 3 * g }, { x: -.15, armF: [336, 520 + 26 * g], bendF: -.6, armB: [310, 590], bendB: -.5, hold: () => { llave(338, 520 + 26 * g, .55 + .35 * g); D.fist(336, 522 + 26 * g); } }); }
  if (t < 17.15) return A({ front: 0, cara: t > 16.3 ? 'burlon' : 'listillo', look: [6, -4], lean: 5, tilt: -5 + 2 * S(t * 6) }, { x: -.1, z: -.4, armF: [330, 400 + 8 * S(t * 7)], bendF: .5, armB: [40, 740], bendB: 1.2 });
  if (t < 22.95) return A({ front: 1, cara: t > 21.8 ? 'burlon' : t > 21.2 ? 'guiña' : 'tranquilo', tilt: 4 * S(t * 4), dy: -3 * abs(S(t * 5)) }, { x: -.25, z: -.6, armF: [262, 640], bendF: 1, armB: [40, 760], bendB: 1.4, hold: () => llave(262, 640, .3 + .5 * S(t * 6)) });
  if (t < 46.9) return A({ front: 1, cara: t < 26 ? 'concentra' : t < 43 ? 'listillo' : 'orgullo', look: [t > 43.2 ? 7 : 0, 0], tilt: 4 * S(t * 5), dy: -4 * abs(S(t * 6)), hat: 6 * S(t * 13) }, { x: -.3, z: -.6, armF: t > 42.6 ? [326, 520 + 8 * S(t * 8)] : [262, 640], bendF: .8, armB: [40, 760], bendB: 1.4 });
  if (t < 51.9) { const c = t > 50.1, q = c ? u01(t, 50.35, 50.7) : Math.max(0, S((t - 47.6) * PI * 2 / 1.5)); return A({ front: 0, cara: c ? 'concentra' : t > 49.2 ? 'loco' : 'risa', look: [6, c ? 0 : -3], lean: 4 + 14 * q, tilt: 3 * S(t * 7), dy: -4 * q }, { x: X0 - 1.75 + .25 * q, z: -.3, armF: [270 + 60 * q, 580], bendF: .7, armB: [262 + 60 * q, 640], bendB: .7 }); }
  if (t < 56.4) return A({ front: 1, cara: 'listillo', look: [7, -3], tilt: 4 * S(t * 5) }, { x: -.3, z: -.6, armF: [326, 480 + 10 * S(t * 8)], bendF: .8, armB: [40, 760], bendB: 1.4 });
  if (t < 58.6) return A({ front: 1, cara: 'tranquilo', tilt: 4 * S(t * 8), hat: 8 * S(t * 17) }, { x: -.5, z: -.4, armF: [196, 742], bendF: -1.5, armB: [84, 742], bendB: 1.5 });
  return A({ front: 1, cara: t > 60.9 ? 'guiña' : 'burlon', look: [t < 60.8 ? 5 : 0, t < 60.8 ? -7 : 0], tilt: 5 * S(t * 4), dy: -5 * abs(S(t * 7)) }, { x: -.45, z: -.4, armF: [300, 430 + 26 * S(t * 13)], bendF: .9, armB: [40, 760], bendB: 1.4 }); };
 const jefe = t => { const J = (p, o) => ['jefe', p, { ...BAJO, x: -1.75, z: -.15, ...o }], g = S(t * 24);
  if (t < 7.5) return null;
  if (t < 9.1) { const k = cl((t - 7.5) / 1.4); return J({ front: 0, cara: 'enfado', look: [6, 0], walk: t * 11, stride: 46 * (k < 1 ? 1 : 0), dy: k < 1 ? -10 * abs(S(t * 11)) : 0, lean: 8, hat: 5 * S(t * 11) }, { x: mix(-5.2, -1.75, k), armF: [250 + 40 * S(t * 11), 700], bendF: 1 }); }
  if (t < 12.15) { const no = t > 10.95; return J({ front: no ? 0 : 1, cara: no ? 'grita' : 'furia', look: [no ? 6 : 0, 0], tilt: 5 * S(t * 15) + 2 * g, dy: -9 * abs(S(t * 12)), squash: .03 * g, hat: 7 * S(t * 14) }, { armF: no ? [334, 470 + 16 * S(t * 17)] : [276, 520 + 30 * S(t * 13)], bendF: .8, armB: no ? [30, 700] : [4, 520 - 30 * S(t * 13)], bendB: -1 }); }
  if (t < 15.4) return J({ front: 0, cara: t > 13 ? 'sinhabla' : 'enfado', look: [6, 0], tilt: 3 * S(t * 9), lean: 4 }, { armF: [214, 742], bendF: -1.2, armB: [70, 742], bendB: 1.4 });
  if (t < 17.2) return J({ front: 1, cara: t > 16.1 ? 'terror' : 'duda', look: [4, -6], tilt: -6, dy: t > 16.1 ? 4 * g : 0 }, { x: -1.85, armF: [230, 560], bendF: 1 });
  if (t < 21) { const w = t > 18.6; return J({ front: w ? 0 : 1, cara: w ? 'grita' : 'furia', look: [6, 0], tilt: 5 * S(t * 13) + 2 * g, dy: -8 * abs(S(t * 13)), hat: 7 * S(t * 14) }, { armF: w ? [330, 520 + 70 * S(t * 7)] : [286, 440 + 24 * S(t * 15)], bendF: .8, armB: [6, 470 - 24 * S(t * 15)], bendB: -1 }); }
  if (t < 24) return J({ front: 1, cara: t > 23.1 ? 'shock' : 'sinhabla', look: [t > 23.1 ? 0 : 6, 0], tilt: 3 * S(t * 7), dy: t > 23.1 ? -8 * abs(S(t * 17)) : 0 }, t > 23.1 ? PICO : {});
  if (t < 46.9) return J({ front: 1, cara: t < 42 ? 'panico' : t < 43.6 ? 'duda' : 'sorpresa', look: [6, -2], tilt: 4 * S(t * 7), hat: 9 * S(t * 12) }, { x: -1.55, armF: [214, 545], bendF: 1 });
  if (t < 51.9) { const a = COL(t), L = PIV - .32; return J({ front: 1, cara: t > 50.6 ? 'sinhabla' : t > 49.1 ? 'shock' : 'risa', tilt: 5 * S(t * 6), hat: -14 * S(a), dy: 0 }, { x: X0 + L * S(a), y: PIV - L * Math.cos(a), z: -.4, rot: a * 57.3 * GI, noshadow: 1, armF: [226, 520], bendF: 1, armB: [54, 520], bendB: -1 }); }
  if (t < 56.4) return J({ front: 1, cara: 'duda', look: [7, -2], tilt: 4 * S(t * 4) }, { x: -1.55, armF: [214, 545], bendF: 1 });
  if (t < 58.3) return J({ front: 1, cara: t < 57.5 ? 'terror' : 'sorpresa', dy: 40 * u01(t, 56.5, 56.7) * (1 - u01(t, 57.6, 57.9)), tilt: 3 * g, hat: 10 * S(t * 15) }, { x: -1.75, ...PICO });
  return J({ front: 1, cara: t > 60.4 ? 'carcajada' : 'estrellas', look: [5, -7], tilt: 5 * S(t * 5), dy: -8 * abs(S(t * 9)) }, { x: -1.6, armF: [286, 470], bendF: 1, armB: t > 60.4 ? [62, 700] : [4, 480], bendB: -1 }); };
 // angulo del columpio: con empujon sube, en contra se para
 const COL = t => { const w = PI * 2 / 1.5, A = mix(.2, .52, u01(t, 47.4, 49.6)) * (1 - u01(t, 50.35, 51.0)); return A * S((t - 47.95) * w); }, GI = -1;
 const invitados = t => t < 5 || t > 59.5 ? [] : t < 7.6 ? [['woman', -9.2, 'risa'], ['duque', -8.55, 'feliz'], ['joven', -7.95, 'estrellas']].map(([k, x, c], i) => [k, { front: 1, cara: c, dy: -9 * abs(S(t * 7 + i)), tilt: 6 * S(t * 5 + i * 2) }, { ...BAJO, x, y: ASC(t) + .1, z: 1.1, sc: .86, noshadow: 1, armF: i === 1 ? [286, 440] : [196, 700], bendF: 1 }])
  : t < 23 || t > 47 ? [] : [['old', -5.2, -.5, 'terror'], ['duque', -4.5, -.1, 'panico'], ['woman', -3.75, .1, 'shock'], ['joven', -3.05, -.4, 'terror']].map(([k, x, z, c], i) => [k, { front: 1, cara: c, look: [4 * S(t * 3 + i), -5], dy: -5 * abs(S(t * 14 + i)), tilt: 4 * S(t * 21 + i) }, { ...BAJO, x, z, sc: k === 'joven' ? .85 : 1, ...(i % 2 ? PICO : { armF: [214, 545], bendF: 1 }) }]);
 const ASC = t => mix(-20, -4.5, cl((t - 5) / 2.6)), DX = t => DESB(t), FIN = 59.5;
 const fiesta = t => { if (t < 24 || t > 62.2) return []; const o = DX(t), b = t * 7.4, h = t > 30.4, m = t > 33, L = [];
  if (t > 59.3) { const k = (t - 59.75) / 1.75, V = (n, p, d, x0, y0, z, c) => { const q = k - d; if (q > -.05 && q < 1.05) L.push([n, { front: 1, cara: c, tilt: 9 * S(t * 11), hat: 0 }, { ...PICO, x: mix(x0, x0 - 11, q), y: y0 + 1.2 * S(q * PI), z, rot: 360 * q * p, noshadow: 1 }]); }; V('fiesta', .8, .2, 5, 2.7, -2.2, 'grita'); V('king', -1, .05, 6.5, 4.0, -5, 'shock'); V('granjero', 1.2, -.02, 5.5, 2.6, -6, 'terror'); return L; }
  if (t > 38 && t < 40) return L;
  const Z = (n, x, z, p, q = {}) => L.push([n, { front: 1, ...p }, { ...BAJO, x: x + o, z, ...q }]);
  const sl = m ? 1.4 * S((t - 30.3) * 2.6 + .5) * u01(t, 33, 34) : 0;
  Z('fiesta', 23.7 + (h ? .5 * sl : 0), .1, h ? { cara: t > 33 ? 'panico' : t > 31.6 ? 'shock' : 'duda', look: [7, 3], dy: -6 * abs(S(t * 15)), tilt: 5 * S(t * 12) } : { cara: t < 27.6 ? 'carcajada' : t < 28.7 ? 'chulo' : t < 29.4 ? 'mofa' : 'loco', dy: -22 * abs(S(b)), tilt: 11 * S(b), hat: 6 * S(b * 2) }, h ? PICO : { armF: [290, 430 + 90 * S(b)], bendF: 1, armB: [-6, 430 - 90 * S(b)], bendB: -1 });
  [['king', 21.9, -1.3], ['granjero', 25.6, -1.0], ['woman', 22.7, -2.2], ['old', 24.9, -2.4], ['mascota', 26.6, -2.0]].forEach(([n, x, z], i) => Z(n, x + sl * (.8 + .3 * i), z, h ? { cara: ['terror', 'panico', 'shock'][i % 3], tilt: 7 * S(t * 11 + i), dy: -9 * abs(S(t * 13 + i)) } : { cara: ['risa', 'estrellas', 'loco'][i % 3], dy: -20 * abs(S(b + i * .7)), tilt: 10 * S(b + i) }, i % 2 && !h ? { armF: [290, 440 + 70 * S(b + i)], bendF: 1, armB: [80, 760] } : PICO));
  return L; };
 const flecha = (n, x, y, z, k, rot) => { if (k > .02) put(n, x, y, z, { sc: k, rot }); };
 const escena = t => { const K = TOMAK(t), cx = K[3], ve = 1.8 + K[2] * .8, cerca = (x, y = 0) => abs(x - cx) < ve && abs(y - K[4]) < ve + 3;
  const parque = u01(t, 46.65, 46.9) * (1 - u01(t, 51.75, 52)), n = u01(t, 22.75, 23.5) * (1 - u01(t, 57.9, 59.2)) * (1 - parque), rg = (B, C) => B.map((v, i) => Math.round(mix(v, C[i], n))).join();
  window.LUZP = { a: mix(.18, .32, n), b: mix(.20, .18, n), fria: rg([70, 60, 120], [16, 50, 70]), cal: rg([255, 236, 180], [255, 205, 120]) }; window.FOCO = K[2]; fondo('#5aa6ea', '#c8e6f4');
  const oa = DESA(t), ob_ = DX(t), tb = cx > 12 || t > 34 && t < 38, r = t > 37.4 && t < 41.75 ? mix(-150, -34, ((t - 37.4) / 4.35) ** 1.4) : t > 55.9 && t < 57.4 ? mix(-46, 18, cl((t - 55.9) / 1.4)) : null;
  // cosas 3D del mundo
  if (t > 4.4 && t < 8.4) put('ascensorB', -8.6, ASC(t), 1.1, {});
  if (tb && t < 59) { const s = t > 32.4 ? 1.6 * S((t - 32.45) * 2.05) : 0; put('piano', 21.0 + ob_ + (t > 32.4 ? mix(0, 5.2, u01(t, 32.5, 34.4)) : 0), 0, 1.5, { ry: .3 + (t > 32.4 ? .5 * S(t * 3) : 0) }); void s; }
  if (t > 59.3 && t < 62.2) { const V = (m, d, x0, y0, z, sc, w) => { const q = (t - 59.75) / 1.75 - d; if (q > -.1 && q < 1.1) put(m, mix(x0, x0 - 13, q), y0 + 1.4 * S(q * PI), z, { sc, ry: q * w, rot: q * 90 * w }); }; V('piano', .12, 7, 3.0, -4.5, 1, 4); V('mesaF', .30, 7.5, 4.2, -7, 1, -5); V('sopera', -.02, 5.5, 3.6, -3, 1.4, 7); }
  if (parque > .5) { put('columpioL', X0, PIV, -.4, { rot: -COL(t) * 57.3 * GI2 }); }
  if (t > 47.6 && t < 51.8) { const w = PI * 2 / 1.5, p = Math.max(0, S((t - 47.6) * w)); if (t < 50) flecha('flechaG', X0 - 1.0 + .4 * p, 3.1, .1, .55 + .5 * p, 0); else { const k = back(cl((t - 50.35) / .25), 1.6) * (1 - cl((t - 51.6) / .2)); flecha('flechaG', X0 - .8, 4.72, .1, .6 * k, 0); flecha('flechaR', X0 + .8, 4.72, .1, .6 * k, 180); } }
  if (t > 53.6 && t < 56.3) { const f = 1 - cl((t - 56) / .25); flecha('flechaR', 1.6 + oa, 12.0, .8, 4.2 * back(cl((t - 53.95) / .3), 1.5) * f, 180); flecha('flechaG', 5.2 + oa + .5 * S(t * 8), 3.2, 3.2, 5 * back(cl((t - 55.0) / .3), 1.5) * f, 0); }
  mundo('torres', { L: { n, a: 0, s: 0 }, wa: WA(t), wb: WB(t), bola: BOLA(t) - WA(t) * .0, bz: 0, tela: cl((t - 45.05) / .5), lam: WB(t) * 6 + .05 * S(t * 2), viento: .12 + .88 * n + (t > 59 ? .6 : 0), frente: t < 30 ? u01(t, 13, 15.6) : 0, racha: r, rh: 1 + 1.6 * u01(t, 39.7, 40.8), rx: t > 50 ? 6 : 8, ry: t > 50 ? -22 : -60 });
  if (n > .3 && !parque) for (const [t0, x, q] of RAYOS) { flash(t - t0, .7, .14); const k = t - t0; if (k >= 0 && k < .28 && K[2] > 5) relampago(x, 40, q, 1 - k / .28); }
  if (t < 3.8 || t > 62.1) chispas(t, .90, 1.52, -.95, t < 3.8 ? 1 - u01(t, 3.2, 3.8) : u01(t, 62.1, 62.3));
  // personajes, de lejos a cerca de la camara
  const mov = p => { if (p && cx > -60 && cx < 12 && p[2].x < 12 && !p[2].noshadow) p[2].x += oa; return p; }, cam = E.cam3.position, dz = p => (p[2].x - cam.x) ** 2 + ((p[2].z || 0) - cam.z) ** 2;
  const G = [soldador(t), jefe(t), ...invitados(t), ...fiesta(t)].map(mov).filter(p => p && cerca(p[2].x, p[2].y || 0) && cam.z - (p[2].z || 0) > .9); G.sort((p, q) => dz(q) - dz(p)); if (cam.z > -20) G.forEach(([k, p, o]) => person(k, def(p), o));
  if (t < 3.8 || t > 62.1) chispas(t, .80, 1.50, -.7, .55 * (t < 3.8 ? 1 - u01(t, 3.2, 3.8) : u01(t, 62.1, 62.3)));
  if (t > 4.4 && t < 8.4) { put('ascensorF', -8.6, ASC(t), 1.1, {}); E.vuelca(); }
  if (tb && t < 38) { put('mesaF', 27.4 + ob_, 0, 1.3, {}); const d = t < 30.6 ? -.8 : t < 32.35 ? -.8 + 2.35 * cl((t - 30.6) / 1.75) ** 1.7 : 1.6 + (t - 32.35) * 2.4, fy = t < 32.35 ? 0 : -2.6 * (t - 32.35) ** 2; if (fy > -1.1) put('sopera', 27.4 + ob_ + d, 1.03 + fy, 1.3, { rot: -6 * S(t * 13) * (t > 30.6 ? 1 : 0) + fy * 60 }); E.vuelca(); }
  if (t > 13.9 && t < 15.1) brillo(.75, 1.95, -.7, (t - 14.7) / .4); if (t > 45 && t < 46.6) { brillo(1.6, 2.15, .1, (t - 45.4) / .5); brillo(2.8, 1.65, .1, (t - 46) / .5); }
  flash(t - 56.65, .6, .16);
  if (n > .05 && !parque) { salpica(t, n, cx); aguacero(t, n); viento(t, (t > 56 ? 1 : .7) * n, t > 56 ? 20 : 10); }
  if (t > 59.4 && t < 62) { viento(t, .5, 9); confeti(t); }
  if (t > 46.55 && t < 47) E.blanco(1 - abs(t - 46.77) / .22); if (t > 51.65 && t < 52.1) E.blanco(1 - abs(t - 51.87) / .22); };
 const GI2 = 1, confeti = t => enS(() => { for (let i = 0; i < 40; i++) { const k = (t * (.7 + .5 * R(i)) + R(i + 5)) % 1; lx.save(); lx.translate(1150 - k * 1300, 100 + 1400 * R(i + 9) + 80 * S(k * 8 + i)); lx.rotate(t * 8 + i); lx.fillStyle = ['#ffd34a', '#ff5fa2', '#3fc8ff', '#7ae05a'][i % 4]; lx.fillRect(-12, -6, 24, 12); lx.restore(); } }, { bw: 2 });
 E.blanco = a => { if (a <= 0) return; E.vuelca(); out.save(); out.setTransform(1, 0, 0, 1, 0, 0); out.globalAlpha = a; out.fillStyle = '#eaf6ff'; out.fillRect(0, 0, 1080, 1920); out.restore(); };
 const F = 48, k = []; for (let i = 0; i <= 62.6 * F; i++) k.push([i / F, ...TOMAK(i / F)]);
 monta([{ b: 999, draw: escena }], [{ a: 0, k }], [[23.5, .02], [35.3, .014], [36.6, .014], [56.6, .06]]);
};
