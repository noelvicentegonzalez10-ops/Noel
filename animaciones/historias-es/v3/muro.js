// El muro borracho (crinkle crankle wall): UNA SOLA TOMA. La camara no corta nunca: vuela de un sitio a otro del mismo jardin.
// Mapa (x): sitio del albanil -1 · rey 1.5 · pueblo y cartel 3-5.4 · mesa 5.9 · puerta 9.45 · muro recto del vecino 11-24
window.CINE = 1; window.PALO = 1; window.SUAVE = 0; window.LARGO = 12; window.SUBY = 1300; window.SUBT = 96; window.DOF = .4;
window.NECESITA = ['jardin', 'cielo:dia'];
{ // [desde, hasta, encuadre inicial, encuadre final] = [giro, altura, distancia, x, y, z]; entre tramos la camara VUELA (nunca corta). 5o: arco del vuelo [+distancia, +altura]
 const T = window.TOMA = [
  [0, 1.15, [36, 4, 3.7, -.85, 1.2, -.4], [30, 6, 3.6, -.7, 1.2, -.4]],
  [2.05, 2.45, [22, 32, 8.6, .05, .5, -1.1], [16, 31, 8.8, .2, .5, -1.1]],
  [2.95, 3.4, [-10, 1, 2.7, -.95, 1.45, 0], [-6, 1, 2.55, -.92, 1.47, 0]],
  [4.3, 5.35, [10, 3, 4.6, 1.0, 1.3, -.2], [4, 2, 4.0, 1.4, 1.35, -.1]],
  [5.9, 6.75, [0, 0, 2.7, 1.5, 1.5, 0], [-3, 0, 2.3, 1.5, 1.52, 0]],
  [7.45, 8.5, [-24, 5, 4.7, .85, 1.3, .2], [-18, 4, 4.4, .95, 1.32, .15]],
  [8.95, 9.5, [-6, -1, 3.0, 1.4, 1.48, 0], [-2, -1, 2.75, 1.45, 1.5, 0]],
  [10.3, 11.45, [22, 5, 4.6, 13.5, 1.25, -.3], [12, 4, 4.2, 13.6, 1.3, -.3]],
  [12.2, 13.3, [-56, 5, 4.4, 12.9, 1.1, -1.1], [-62, 5, 3.9, 13.8, 1.15, -1.1]],
  [14.05, 15.3, [-6, -2, 2.9, 1.5, 1.5, 0], [2, -2, 2.25, 1.5, 1.53, 0]],
  [15.95, 17.75, [14, 3, 4.4, .75, 1.3, .1], [7, 3, 4.0, .72, 1.34, .1]],
  [18.4, 19.1, [-6, 3, 5.0, 3.5, 1.25, -.2], [-3, 3, 4.8, 3.7, 1.27, -.2]],
  [19.65, 20.4, [4, 3, 4.5, 4.95, 1.25, -.3], [8, 3, 4.1, 5.05, 1.28, -.3]],
  [21.3, 22.85, [-18, 4, 4.4, .55, 1.25, -.1], [-8, 5, 4.0, .4, 1.15, -.1]],
  [23.2, 23.9, [6, 9, 4.6, -.72, .68, 0], [8, 9, 4.3, -.76, .66, 0]],
  [24.8, 26.05, [2, -4, 7.0, -.2, 3.7, -3], [6, -5, 6.6, .1, 3.8, -3]],
  [26.95, 28.5, [24, 4, 5.0, 13.6, 1.3, -.6], [12, 3, 4.6, 13.4, 1.3, -.6]],
  [29.05, 29.95, [-22, 3, 5.2, 13.6, 1.2, -.5], [-14, 6, 5.5, 13.7, 1.1, -.5]],
  [30.4, 30.95, [-10, 22, 6.0, 13.4, .55, -.6], [-6, 23, 6.2, 13.4, .5, -.6]],
  [31.5, 32.3, [6, 5, 3.9, 14.0, 1.05, .2], [2, 4, 3.5, 14.0, 1.1, .2]],
  [33.1, 34.1, [16, 8, 5.4, -.7, .95, -.5], [8, 8, 5.0, -.7, .9, -.4]],
  [34.65, 35.1, [-4, 0, 2.7, 1.5, 1.5, 0], [0, 0, 2.4, 1.5, 1.52, 0]],
  [35.75, 36.15, [-12, 8, 4.0, 5.9, 1.4, .3], [-9, 8, 3.8, 5.9, 1.38, .3]],
  [36.8, 39.2, [8, 9, 3.3, 5.9, 1.28, .5], [-6, 11, 3.0, 5.9, 1.25, .5]],
  [39.75, 40.75, [-14, 38, 3.1, 5.9, .95, .5], [-6, 41, 2.9, 5.9, .95, .5]],
  [41.3, 42.3, [-12, 14, 3.2, 5.9, 1.25, .5], [8, 22, 3.0, 5.9, 1.22, .45]],
  [43.15, 44.15, [6, 46, 8.2, 4.9, .3, -.9], [2, 44, 8.0, 3.9, .3, -1.0]],
  [44.75, 45.35, [-12, 30, 6.4, 1.6, .6, -1], [-9, 32, 6.3, 1.4, .6, -1]],
  [45.85, 47.1, [0, 52, 7.0, 1.0, .4, -1.2], [-6, 55, 6.8, .5, .4, -1.2]],
  [47.85, 49.4, [-12, 1, 3.4, -.7, 1.36, 0], [-4, 1, 3.0, -.66, 1.4, 0]],
  [49.95, 50.8, [18, 3, 4.6, -.15, 1.2, -.3], [13, 3, 4.3, -.05, 1.25, -.3]],
  [51.6, 52.45, [6, 5, 4.6, .2, 1.3, -.2], [2, 4, 4.3, .25, 1.33, -.2]],
  [52.95, 53.65, [-6, 1, 4.0, .25, 1.38, 0], [-8, 1, 3.8, .25, 1.4, 0]],
  [54.55, 55.5, [-10, 4, 5.0, 9.45, 1.35, -.9], [-4, 3, 4.4, 9.45, 1.38, -.9]],
  [56.0, 56.6, [2, 1, 3.0, 9.5, 1.42, -1.6], [2, 1, 2.75, 9.5, 1.44, -1.6]],
  [57.35, 57.6, [40, 3, 3.75, -.92, 1.2, -.4], [36, 4, 3.7, -.85, 1.2, -.4]]];
 const ang = (P, t) => { let i = P.findIndex(s => t <= s[1]); if (i < 0) i = P.length - 1; const s = P[i]; if (t >= s[0] || !i) { const u = Math.max(0, (t - s[0]) / (s[1] - s[0])); return s[2].map((v, q) => v + (s[3][q] - v) * u); }
  const p = P[i - 1], h = s[0] - p[1], u = (t - p[1]) / h, u2 = u * u, u3 = u2 * u, far = Math.min(1, Math.abs(s[2][3] - p[3][3]) / 10), arc = Math.sin(Math.PI * u) ** 2;
  return s[2].map((B, q) => { const A = p[3][q], va = (p[3][q] - p[2][q]) / (p[1] - p[0]) * h, vb = (s[3][q] - B) / (s[1] - s[0]) * h; return (2 * u3 - 3 * u2 + 1) * A + (u3 - 2 * u2 + u) * va + (3 * u2 - 2 * u3) * B + (u3 - u2) * vb + (q === 2 ? 1.7 * far * arc : q === 1 ? 5 * far * arc : 0); }); };
 window.TOMAK = t => ang(T, t); window.BARRIDOS = T.slice(1).map((s, i) => { const p = T[i], d = Math.abs(s[2][3] - p[3][3]) / (s[0] - p[1]); return [p[1] + .12, s[0] - .12, d > 7 ? 14 : d > 4 ? 10 : d > 2 ? 6 : 4, .85]; });
}
window.HISTORIA = E => {
 const { D, lx, S, person, def, ss, cl, mix, back, bump, INK, put, mundo, fondo, enP, enS, monta, R, ob, flash, relampago, out } = E, { BAJO, PICO, lluvia, zz } = COMUN(E), PI = Math.PI, abs = Math.abs;
 const u01 = (t, a, b) => ss(cl((t - a) / (b - a))), en = (t, a, b) => t >= a && t < b;
 const JAR = { armB: [40, 760], bendB: 1.4 }, CAD = { armF: [196, 742], bendF: -1.5, armB: [84, 742], bendB: 1.5 };
 const pal = (x, y, r = 0) => ob('paletaA', x + 10, y, { sc: 1.1, rot: r, rx: .3, ry: -.2 });
 const nube = (x, y, z, r, c) => { if (r > 2) enP(x, y, z, () => { lx.fillStyle = c; lx.beginPath(); lx.arc(140, 1050, r, 0, 7); lx.arc(140 + r * .8, 1050 + r * .25, r * .7, 0, 7); lx.arc(140 - r * .8, 1050 + r * .3, r * .62, 0, 7); lx.fill(); }, { bw: 3.4 }); };
 const polvo = (t, t0, x, z, n = 12, s = 1, d = 1.2) => { const k = (t - t0) / d; if (k < 0 || k > 1) return; for (let i = 0; i < n; i++) { const a = R(i) * 6.28, q = (1 - Math.pow(1 - k, 3)) * (.5 + R(i + 4)); nube(x + 1.9 * s * q * Math.cos(a), .1 + .8 * s * q * R(i + 9), z + .5 * q * S(a), 78 * s * S(PI * Math.pow(k, .45)) * (.6 + .6 * R(i + 3)), i % 2 ? '#e9c9a4' : '#d8ab84'); } };
 const rayas = (t, a = .8, c = '255,250,235') => enS(() => { lx.strokeStyle = `rgba(${c},${a})`; lx.lineCap = 'round'; const n = Math.floor(t * 12); for (let i = 0; i < 26; i++) { const q = i / 26 * 6.283 + R(i + n) * .2, r = 800 + 160 * R(i * 3 + n), x = Math.cos(q), s = S(q); lx.lineWidth = 3 + 7 * R(i + 2 * n); lx.beginPath(); lx.moveTo(540 + x * r * .72, 860 + s * r); lx.lineTo(540 + x * 1300, 860 + s * 1500); lx.stroke(); } }, { bw: 0 });
 const viento = (t, a = .5, n = 9) => enS(() => { lx.lineCap = 'round'; for (let i = 0; i < n; i++) { const k = (t * (1.5 + R(i)) + R(i + 9)) % 1, x = 1500 - k * 2000, y = 200 + 1300 * R(i + 20), L = 260 + 200 * R(i + 5); lx.strokeStyle = `rgba(225,238,255,${a * S(k * PI)})`; lx.lineWidth = 5 + 5 * R(i + 1); lx.beginPath(); lx.moveTo(x, y); lx.bezierCurveTo(x - L * .4, y - 26, x - L * .7, y + 26, x - L, y); if (i % 3 === 0) lx.bezierCurveTo(x - L - 90, y - 30, x - L - 70, y - 100, x - L - 10, y - 74); lx.stroke(); } }, { bw: 0 });
 const hojas = (t, n = 16) => enS(() => { for (let i = 0; i < n; i++) { const k = (t * (.9 + .8 * R(i)) + R(i + 9)) % 1, x = 1200 - k * 1400, y = 200 + 1300 * R(i + 40) + 90 * S(k * 9 + i); lx.save(); lx.translate(x, y); lx.rotate(t * 7 + i); lx.fillStyle = i % 2 ? '#8fc24a' : '#4c8a30'; lx.beginPath(); lx.ellipse(0, 0, 19, 8, 0, 0, 7); lx.fill(); lx.restore(); } }, { bw: 3 });
 const brillo = (x, y, z, k) => { if (k <= 0 || k >= 1) return; enP(x, y, z, () => { const r = 74 * S(k * PI); lx.save(); lx.translate(140, 1065); lx.rotate(k * 1.2); lx.fillStyle = '#fffdf0'; lx.beginPath(); for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283, q = i % 2 ? r * .22 : r; lx.lineTo(q * Math.cos(a), q * S(a)); } lx.fill(); lx.restore(); }, { bw: 3 }); };
 const RAYOS = [[24.75, 300, 1.5], [25.5, 760, 1.3], [26.0, 520, 1.9], [27.4, 260, 1.4], [33.4, 780, 1.4]];
 const pint = k => { const A = [[253, 250, 243], [240, 60, 48], [150, 44, 178]], i = Math.min(1, Math.floor(k * 2)), f = cl(k * 2 - i); return `rgb(${A[i].map((v, j) => Math.round(mix(v, A[i + 1][j], f)))})`; };
 // ---- quien hace que, en cada momento -> [tipo, pose, colocacion]
 const albanil = t => { const A = (p, o) => ['albanil', p, { ...BAJO, ...o }], g = abs(S(t * 7.5));
  const pone = { cara: 'tranquilo', look: [6, 3], lean: 7, dy: 46, squash: .02 * g }, poneO = { x: -1.05, z: -.45, armF: [312, 720 - 60 * g], bendF: .8, hold: () => { pal(316, 716 - 60 * g, 34 - 30 * g); D.fist(312, 720 - 60 * g); }, armB: [270, 760], bendB: 1 };
  const paleta = { armF: [250, 560], bendF: 1, hold: () => { pal(254, 548, -60); D.fist(250, 562); }, ...JAR };
  if (t < 1.75 || t > 56.9) return A(pone, poneO);
  if (t < 3.9) return A({ front: 1, cara: t > 2.5 ? 'listillo' : 'orgullo', tilt: 4 * S(t * 6), dy: -5 * abs(S(t * 7)) }, { x: mix(-1.05, -.95, u01(t, 1.75, 2.1)), z: mix(-.45, 0, u01(t, 1.75, 2.1)), ...paleta });
  if (t < 14.5) return A(t > 8.8 ? { front: 1, cara: 'tranquilo', tilt: 3 } : { nuca: 1, front: 1, tilt: 2 }, { x: mix(-1.0, .12, u01(t, 6.7, 7.4)), z: mix(.1, 1.15, u01(t, 6.7, 7.4)), ...CAD });
  if (t < 20.8) return A({ front: 1, cara: 'tranquilo', blink: bump(t - 16.9, .004) * 1.3, tilt: -3 }, { x: .15, z: .15, ...CAD });
  if (t < 22.95) return A({ front: 1, cara: t > 22.25 ? 'bostezo' : 'aburrido', tilt: 3, look: [6, 3] }, { x: .55, z: 0, ...(t > 22.25 ? { armF: [214, 520], bendF: 1, ...JAR } : CAD) });
  if (t < 34.3) { const k = cl((t - 22.95) / .32); return A({ front: 1, cara: 'dormido', squash: .03 * S(t * 4), tilt: 4 }, { x: .55, z: 0, y: .24 * k, rot: -86 * k * k + 7 * bump(t - 23.4, .012), noshadow: k > .1 ? 1 : 0, armF: [214, 660], bendF: 1, armB: [84, 680], bendB: -1 }); }
  if (t < 44.3) { const h = t < 36.3, m = u01(t, 36.2, 36.6); return A({ front: 1, cara: h ? 'burlon' : t > 38.4 && t < 39.6 ? 'mofa' : t > 41.1 ? 'orgullo' : 'listillo', tilt: 4 * S(t * 5) }, { x: 5.9 - .0 * m, z: -.25, ...(h ? { armF: [318, 590], bendF: 1, armB: [18, 640], bendB: -1, hold: () => D.fist(318, 592) } : t > 39.5 && t < 41.05 ? { armF: [230, 640], bendF: 1, armB: [50, 640], bendB: -1 } : CAD) }); }
  if (t < 49.75) { const k = back(cl((t - 48.6) / .25), 1.7); return A({ front: 1, cara: 'burlon', tilt: 4 * S(t * 5) }, { x: -.95, z: 0, armF: [320, 640 - 30 * k], bendF: 1, hold: () => { ob('ladrilloB', 372, 610 - 30 * k, { sc: 1.5 + .5 * k, rx: .35, ry: -.6 + .5 * S(t * 3) }); D.fist(320, 642 - 30 * k); }, ...JAR }); }
  if (t < 51.1) { const q = Math.max(0, S((t - 49.9) * 11)), k = u01(t, 49.75, 50); return A({ front: 0, cara: 'concentra', look: [6, 0], lean: (16 + 5 * q) * k, tilt: 3 * S(t * 26) }, { x: mix(-.95, -.6, k), z: mix(0, -.8, k), armF: [318, 560], bendF: .7, armB: [312, 640], bendB: .7 }); }
  return A({ front: 1, cara: t > 52.6 ? 'listillo' : 'tranquilo', tilt: t > 52.6 ? 5 * S(t * 5) : 0 }, { x: mix(-.6, -.45, u01(t, 51.1, 51.5)), z: mix(-.8, 0, u01(t, 51.1, 51.5)), ...CAD }); };
 const rey = t => { const K = (k, p, o) => ['king', { front: 1, piel: k > 0 ? pint(k) : null, fuego: k > .85 ? 1 : 0, ...p }, { ...BAJO, ...o }];
  if (t < 5.7) { const x = mix(4.0, 1.5, cl((t - 3.25) / 1.75)), q = t < 5; return K(0, { front: 0, cara: t > 5.05 ? 'sinhabla' : 'orgullo', walk: q ? t * 9 : 0, stride: 40, dy: q ? -8 * abs(S(t * 9)) : 0, look: [7, 0] }, { x, z: 0, flip: -1, armF: [236, 690], bendF: 1 }); }
  if (t < 7.05) { const k = cl((t - 5.75) / .95); return K(k, { cara: k > .55 ? 'furia' : k > .05 ? 'shock' : 'sinhabla', tilt: (k > .4 ? 3 : 0) * S(t * 38), dy: -6 * k * abs(S(t * 22)) }, { x: 1.5, z: 0, armF: [262, 600 + 16 * S(t * 26) * k], bendF: 1, armB: [18, 600 - 16 * S(t * 26) * k], bendB: -1 }); }
  if (t < 13.6) return K(1, { front: 0, cara: 'grita', look: [6, 2], lean: 6, tilt: 3 * S(t * 24), squash: .03 * S(t * 24) }, { x: 1.5, z: 0, flip: -1, armF: [318, 590 + 12 * S(t * 14)], bendF: .8 });
  if (t < 15.65) return K(1, { cara: 'furia', tilt: 4 * S(t * 34), dy: -9 * abs(S(t * 19)), squash: .03 * S(t * 30) }, { x: 1.5, z: 0, armF: [276, 470 + 16 * S(t * 20)], bendF: 1, armB: [4, 470 - 16 * S(t * 20)], bendB: -1 });
  if (t < 18.1) return K(1, { front: 0, cara: 'grita', look: [6, 0], lean: 8, tilt: 3 * S(t * 26) }, { x: 1.4, z: 0, flip: -1, armF: [334, 560 + 12 * S(t * 16)], bendF: .7 });
  if (t < 20.9) return K(1 - cl((t - 18.1) / .3), { cara: 'mofa', dy: -14 * abs(S(t * 11)), tilt: 6 * S(t * 9) }, { x: 1.8, z: 0, armF: [300, 560], bendF: 1 });
  if (t < 34.25) return null;
  if (t < 36) return K(0, { cara: t > 34.8 ? 'duda' : 'sorpresa', tilt: 8 * u01(t, 34.75, 34.95) }, { x: 1.5, z: 0, armF: [214, 545], bendF: 1 });
  if (t < 47.4) return null;
  if (t < 51.1) return K(0, { cara: 'sorpresa' }, { x: .95, z: -.1 });
  if (t < 52.6) return K(0, { front: 0, cara: 'sinhabla', look: [6, 0], tilt: -4 }, { x: .95, z: -.1, flip: -1, armF: [214, 545], bendF: 1 });
  return K(0, { cara: 'incomodo', look: [8 * S(t * 3.4), 0] }, { x: .95, z: -.05 }); };
 const duque = t => { const Q = (p, o) => ['duque', p, { ...BAJO, ...o }], N = (p, o) => ['duqueN', p, { ...BAJO, ...o }];
  if (t < 11.7) return Q({ front: 1, cara: 'chulo', tilt: 4 * S(t * 4), dy: -4 * abs(S(t * 5)) }, { x: 13.0, z: -.1, armF: [330, 560 + 8 * S(t * 5)], bendF: .8, ...JAR });
  if (t < 14.5) return Q({ front: 0, cara: 'orgullo', look: [6, 0], lean: 5, walk: t * 5, stride: 22 }, { x: mix(13.0, 14.1, cl((t - 11.7) / 1.8)), z: mix(-.1, -.85, u01(t, 11.7, 12.6)), armF: [310, 620 + 14 * S(t * 11)], bendF: .8 });
  if (t < 25) return null;
  if (t < 28.72) return N({ front: 0, cara: 'panico', look: [-5, -3], lean: 14, tilt: 3 * S(t * 24) }, { x: 14.35, z: -1.05, flip: -1, armF: [292, 520], bendF: .7, armB: [286, 610], bendB: .7 });
  if (t < 30.02) return N({ front: 1, cara: 'terror', dy: -8 * abs(S(t * 16)), tilt: 3 * S(t * 30) }, { x: mix(14.3, 14.75, u01(t, 29.4, 29.9)), z: mix(-1.0, .5, u01(t, 28.72, 29)), ...PICO });
  if (t < 31.1) return N({ front: 1, cara: 'shock', tilt: 3 * S(t * 30) }, { x: 14.9, z: mix(.5, 1.1, u01(t, 30.02, 30.2)), ...PICO });
  if (t < 34) { const k = u01(t, 31.1, 31.45); return N({ front: 1, cara: 'llanto', dy: (60 - 6 * abs(S(t * 9))) * k }, { x: mix(14.9, 14, k), z: mix(1.1, .35, k), armF: [218, 740], bendF: 1, armB: [62, 740], bendB: -1, hold: k > .8 ? () => { ob('calabaza', 140, 735, { sc: 1.15, sy: .55, rot: 6 * S(t * 9), rx: .4 }); D.fist(218, 740); } : undefined }); }
  if (t < 53.5 || t > 57.3) return null;
  return Q({ front: 1, cara: t > 55.95 ? 'pena' : 'incomodo', tilt: t > 55.95 ? 5 * S(t * 5) : 6, hat: t > 55.95 ? -10 : 0 }, { x: 9.5, z: -2.35, ...(t > 55.95 ? { armF: [168, 640], bendF: 1, armB: [112, 640], bendB: -1 } : { armF: [214, 560], bendF: 1 }) }); };
 const pueblo = t => t < 17.5 || t > 21.2 ? [] : [['old', 2.75, -.5, 'carcajada'], ['woman', 3.35, -.05, 'mofa'], ['joven', 4.05, .1, 'carcajada'], ['granjero', 4.5, -.75, 'mofa']].map(([k, x, z, c], i) => [k, { front: t > 19.4 ? 0 : 1, look: [t > 19.4 ? 7 : 0, 0], cara: c, dy: -14 * abs(S(t * 11 + i)), tilt: 7 * S(t * 9 + i * 2) }, { ...BAJO, x, z, sc: k === 'joven' ? .84 : 1, armF: i % 2 ? [300, 560] : [196, 720], bendF: 1 }]);
 const calab = (z, n = 5, x0 = 12.6) => { for (let i = 0; i < n; i++) put('calabaza', x0 + i * .55 + .1 * R(i), 0, z + .3 * R(i + 5), { sc: .85 + .4 * R(i + 2), ry: i }); };
 const papel = t => { const f = cl((t - 38.2) / .42), k = u01(t, 39.75, 40.85), u = back(cl((t - 41.1) / .3), 1.5), m = u01(t, 36.2, 36.65), v = u01(t, 39.3, 39.75);
  const rx = t < 39.3 ? (f < 1 ? f * f : 1) * 1.55 : t < 41.1 ? 1.5 : 1.5 * (1 - u), y = mix(1.32, 1.0, m) + .30 * S(m * PI) + (t > 39.3 && t < 41.1 ? .03 + .09 * S(k * PI) : 0);
  put('hojaP', mix(6.42, 5.9, m), y, mix(-.12, t > 39.3 && t < 41.1 ? mix(.3, .1, v) : .3, m), { sc: mix(.56, .95, m), k: t < 39.7 ? 0 : k * .75, cur: t < 39.3 ? .25 * S(t * 9) * m * (1 - f) + .9 * bump(f - .5, .1) : 0, rx: rx + (en(t, 37.6, 38.7) ? .05 * S(t * 16) * (1 - f) : 0) }); };
 const curva = t => { const n = cl((t - 45.7) / 1.1), a = 1 - cl((t - 47.1) / .3); if (n <= 0 || a <= 0) return; E.vuelca(); out.save(); out.setTransform(1, 0, 0, 1, 0, 0); out.globalAlpha = a; out.lineCap = out.lineJoin = 'round'; const q = [], x0 = -4.05, L = 9.45; for (let i = 0; i <= 105 * n; i++) { const x = x0 + L * i / 105, p = E.proj(x, 1.62, -1.75 + .52 * S(x * 2 * PI / 2.7)); q.push([p.x, p.y]); } for (const [w, c] of [[40, INK], [28, '#46d65c'], [9, '#c9ffc4']]) { out.strokeStyle = c; out.lineWidth = w; out.beginPath(); q.forEach(p => out.lineTo(...p)); out.stroke(); } out.restore(); };
 const escena = t => { const K = TOMAK(t), cx = K[3], ve = 1.6 + K[2] * .75, cerca = x => abs(x - cx) < ve;
  const s = u01(t, 24.0, 24.7) * (1 - u01(t, 34.15, 34.6)), n = u01(t, 20.45, 21.15) * (1 - u01(t, 34.15, 34.6)), a = u01(t, 50.85, 51.6) * (1 - u01(t, 56.7, 57.3)), mz = (x, y, z) => { const v = mix(x, y, a); return mix(v, z, n); }, rg = (A, B, C) => A.map((v, i) => Math.round(mz(v, B[i], C[i]))).join();
  window.LUZP = { a: mz(.22, .30, .36), b: mz(.22, .30, .20), fria: rg([70, 50, 100], [70, 30, 80], [16, 18, 70]), cal: rg([255, 232, 170], [255, 170, 90], [150, 175, 255]) }; window.FOCO = K[2]; fondo('#7fb6e0', '#c8e0a0');
  // cosas 3D del mundo
  const cae = t < 26.6 ? 0 : t < 28.66 ? .02 * S(t * 40) * u01(t, 27.2, 27.4) : t < 30.02 ? .03 * S(t * 38) + .30 * u01(t, 29.2, 30.02) : t < 34 ? mix(.30, PI / 2, cl((t - 30.02) / .26) ** 2) : 0, roto = t > 30.28 && t < 34;
  const gol = abs(S(t * 7.5)) * (t < 1.75 || t > 56.9 ? 1 : 0); if (cerca(-.4)) put('ladrilloB', -.38, 1.62 + .12 * gol, ON(-.38), { sc: 1.1, ry: -.4 });
  if (cerca(9.45) && !en(t, 53.6, 57.3)) { put('pilares', 9.45, 0, -1.75, {}); put('portonJ', 9.45, 0, -1.75, {}); }
  if (cerca(13.7) && !roto && en(t, 20, 34)) calab(-.75, 4, 12.35);
  if (roto && cerca(13.7)) for (const [x, z, q] of [[12.2, .1, .9], [13.7, -.4, 1], [15.2, 0, .9], [13.0, .7, .8]]) put('escombro', x, .1, z, { sc: q, ry: x });
  if (en(t, 20.6, 34.4) && cerca(1.5)) put('escombro', 1.75, 0, -.55, { sc: .7 });
  if (en(t, 19.35, 24)) put('cartelM', 5.45, mix(1.8, 0, cl((t - 19.35) / .16) ** 2), -.55, { sc: .95, ry: .1, rot: (1 - back(cl((t - 19.5) / .3), 1.8)) * 10 });
  if (en(t, 44.4, 47.5)) for (let i = 0; i < 4; i++) { const k = back(cl((t - 44.5 - i * .12) / .25), 1.4) * (1 - cl((t - 47.2) / .25)), x = -2.7 + i * 1.35 + .68; if (k > .02) put('flechaV', x, .9, mix(1.6, -.15, u01(t, 44.6 + i * .06, 45.2)) + .10 * S(t * 11 + i), { rx: -PI / 2 + .3, rot: -90, sc: .95 * k }); }
  mundo('jardin', { L: { n, s, a }, cae, dx: en(t, 28.66, 30.02) ? .03 * S(t * 55) : 0 });
  if (s > .3) for (const [t0, x, q] of RAYOS) { flash(t - t0, .7, .14); const k = t - t0; if (k >= 0 && k < .28 && K[4] > 3) relampago(x, 60, q, 1 - k / .28); }
  // personajes, de lejos a cerca de la camara
  const G = [albanil(t), rey(t), duque(t), ...pueblo(t)].filter(p => p && cerca(p[2].x) && E.cam3.position.z - (p[2].z || 0) > .9), dz = p => (p[2].x - E.cam3.position.x) ** 2 + ((p[2].z || 0) - E.cam3.position.z) ** 2; G.sort((p, q) => dz(q) - dz(p)); const mesa = cerca(5.9) && t > 24.2 && t < 48 || cerca(5.9) && t > 53, puerta = cerca(9.45) && en(t, 53.6, 57.3);
  const vivos = G.map(p => p[1].fuego && p); G.forEach(([k, p, o]) => person(k, def(p), o)); void vivos;
  if (cerca(13.7) && t < 20) { calab(.45, 4, 13.55); E.vuelca(); }
  if (puerta) { const b = back(cl((t - 55.35) / .4), 1.1), kn = Math.max(0, S((t - 54.72) * 15)) * (en(t, 54.72, 55.3) ? 1 : 0); put('pilares', 9.45, 0, -1.75, {}); put('portonJ', 9.45 - .65 * (1 - Math.cos(b * 1.35)), 0, -1.75 + .65 * S(b * 1.35), { ry: -b * 1.35, rot: kn * 1.1 }); E.vuelca(); }
  if (mesa) { put('mesaT', 5.9, 0, .3, {}); if (en(t, 34.5, 48)) papel(t); E.vuelca(); }
  if (cx > 11) { brillo(14.1, 1.55, -1.5, (t - 12.7) / .5); brillo(12.9, 1.5, -1.5, (t - 13.0) / .5); }
  if (en(t, 41, 42.6)) { brillo(6.35, 1.9, .3, (t - 41.45) / .5); brillo(5.45, 1.85, .3, (t - 41.75) / .5); }
  polvo(t, 30.26, 13.5, .5, 22, 1.7, 1.3); flash(t - 30.27, .7, .14); curva(t);
  if (en(t, 23.4, 34.2) && cerca(-.6)) zz(t, -.75, .78, .1);
  if (en(t, 6.6, 7.0) || en(t, 14.2, 15.5)) rayas(t, .5);
  if (s > .05) { if (t > 26) hojas(t, 14); lluvia(t, .85 * s); viento(t, .65 * s, 11); } if (en(t, 44.6, 47.2)) { hojas(t, 8); viento(t, .5, 7); } };
 const ON = x => -1.75 + .52 * S(x * 2 * PI / 2.7), F = 48, k = []; for (let i = 0; i <= 57.6 * F; i++) k.push([i / F, ...TOMAK(i / F)]);
 monta([{ b: 999, draw: escena }], [{ a: 0, k }], [[19.5, .012], [26.0, .016], [27.4, .012], [30.27, .05]]);
};
