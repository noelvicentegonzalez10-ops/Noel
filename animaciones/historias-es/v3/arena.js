// El maquinista que echaba arena en la via (sander): UNA SOLA TOMA.
// Mapa: estacion x 0 (morro 4.1, cajon de arena 1.5) · subida nevada: tren A en 110 + DA(t), rival B 11 por delante en z -5 · fondo x 66 · escalera x -120
window.CINE = 1; window.PALO = 1; window.SUAVE = 0; window.LARGO = 12; window.SUBY = 1300; window.SUBT = 96; window.DOF = .4;
window.NECESITA = ['arena', 'cielo:dia'];
const YV = x => 1.35 * Math.log(1 + Math.exp((x - 66) / 5));
// avance del tren A desde 110: integral de su velocidad
const DA = (() => { const V = [[19, 5], [29, 4], [33, 2.2], [37, 1.4], [42, 1], [51.7, .7], [53.4, .05], [56.4, .05], [58, 3], [60, 9], [62, 11], [66, 11]], L = [0], v = t => { for (let i = 1; i < V.length; i++) if (t <= V[i][0]) return V[i - 1][1] + (V[i][1] - V[i - 1][1]) * Math.max(0, (t - V[i - 1][0]) / (V[i][0] - V[i - 1][0])); return 11; }; for (let i = 1; i < 2400; i++) L.push(L[i - 1] + v(19 + i / 50) / 50); return t => { const q = Math.max(0, Math.min(2398, (t - 19) * 50)), i = Math.floor(q); return L[i] + (L[i + 1] - L[i]) * (q - i); }; })();
const c_ = (g, h, d, lx, ly, z) => [g, h, d, 110 + lx * .966 - ly * .26, YV(110) + lx * .26 + ly * .966, z], w_ = (g, h, d, x, y, z, t) => [g, h, d, x - DA(t), y - .27 * DA(t), z];
VUELO([
 [0, 1.0, [16, 7, 5.6, 5.15, 1.15, .7], [10, 8, 5.8, 5.15, 1.15, .7]],
 [1.6, 2.5, [-14, 15, 11.5, 3.7, 1.5, 0], [-6, 16, 12.2, 3.6, 1.5, 0]],
 [3.1, 4.2, [34, 4, 9.6, 2.0, 1.7, 0], [26, 4, 9.0, 1.6, 1.7, 0]],
 [4.85, 5.6, [-10, 7, 24, 2.6, 3.8, -5], [-5, 8, 26, 2.6, 3.8, -5]],
 [6.35, 7.2, [-14, 3, 5.6, 6.9, 1.35, 1.2], [-8, 3, 5.0, 7.1, 1.38, 1.2]],
 [7.65, 9.05, [6, 0, 3.0, 7.25, 1.5, 1.3], [2, 0, 2.6, 7.25, 1.52, 1.3]],
 [9.5, 10.6, [-10, 8, 7.4, 6.4, 1.15, 1.0], [-6, 9, 7.0, 6.35, 1.15, 1.0]],
 [11.2, 12.8, [16, 9, 4.8, 2.05, 1.35, 1.3], [8, 10, 4.4, 2.0, 1.4, 1.3]],
 [13.3, 14.9, [-12, -1, 7.0, 3.2, 1.75, .8], [-8, -2, 7.6, 3.2, 1.95, .8]],
 [15.4, 16.5, [8, 1, 3.3, 4.05, 1.45, 1.4], [3, 1, 2.9, 4.05, 1.5, 1.4]],
 [17.0, 17.9, [-14, 7, 5.6, 3.2, 1.05, .9], [-8, 8, 5.4, 3.1, 1.0, .9]],
 [18.4, 19.8, [8, 0, 3.0, 2.5, 1.5, 1.9], [3, 0, 2.4, 2.5, 1.52, 1.9]],
 [20.85, 21.9, c_(-16, 5, 17, 2, 2.4, -2), c_(-8, 6, 15, 2, 2.4, -2)],
 [22.6, 24.6, c_(10, 6, 8.6, -13, 2.4, .5), c_(-4, 6, 8, -5.5, 2.4, .5)],
 [25.3, 27.4, c_(14, 3, 5.2, 9.2, 2.35, -4.6), c_(6, 2, 4.2, 9.2, 2.45, -4.6)],
 [27.9, 30.0, c_(-16, 4, 7.2, 11.6, 1.7, -4.2), c_(-6, 5, 6.4, 11.6, 1.7, -4.2)],
 [30.6, 31.7, c_(14, 3, 3.4, 12.2, .95, -4.1), c_(8, 3, 3.0, 12, .9, -4.1)],
 [32.2, 33.6, c_(-10, 10, 4.3, 8.95, 2.25, -4.6), c_(-4, 11, 3.9, 8.9, 2.2, -4.6)],
 [34.2, 35.3, c_(-20, 6, 13, 8, 2.4, -3), c_(-14, 7, 14, 5, 2.4, -3)],
 [36.0, 37.0, c_(10, 8, 17, 0, 2.4, -2.5), c_(18, 9, 19, -3, 2, -2.5)],
 [37.7, 39.3, w_(-8, 2, 44, 172, 58, -64, 38.5), w_(-2, 3, 38, 172, 54, -60, 38.5)],
 [40.1, 41.4, c_(6, 9, 27, 4, 7, -12), c_(2, 9, 23, 3, 6, -9)],
 [42.0, 43.9, c_(-10, 3, 5.2, -1.4, 2.35, .6), c_(-4, 3, 4.6, -1.5, 2.4, .6)],
 [44.3, 45.1, c_(8, 4, 5.0, 1.5, 2.6, .9), c_(4, 3, 4.2, 1.5, 2.66, .9)],
 [45.75, 47.7, [-12, 6, 9.0, -121.1, 2.0, -.6], [-4, 7, 8.6, -121.1, 2.0, -.6]],
 [48.2, 49.3, [8, 8, 10.4, -120.1, 1.6, -.4], [4, 9, 10, -119.9, 1.5, -.4]],
 [49.8, 51.2, [-8, 11, 10.4, -120.2, 1.6, -.4], [-2, 11, 9.8, -120.0, 1.55, -.4]],
 [52.0, 52.95, c_(-14, 5, 12, -.5, 2.0, 0), c_(-8, 6, 11, 0, 2.0, 0)],
 [53.5, 54.4, c_(10, 3, 3.9, -1.75, 2.15, .5), c_(5, 3, 3.5, -1.65, 2.1, .5)],
 [54.9, 56.3, c_(-16, 6, 4.6, 2.2, .95, .8), c_(-6, 7, 4.0, 1.8, .85, .8)],
 [56.75, 57.8, c_(12, 4, 7.4, .9, 1.6, .5), c_(6, 5, 7.8, 1.2, 1.6, .5)],
 [58.35, 59.2, c_(34, 9, 24, -20, 4.5, -6), c_(42, 9, 21, -18, 4, -5)],
 [59.6, 60.9, c_(40, 9, 25, -24, 4.2, -1), c_(34, 9, 25, -24, 4.4, -1)],
 [61.3, 61.95, c_(8, 4, 15, 2, 4, 0), c_(12, 3, 17, 3, 5, 0)],
 [62.75, 64.55, [-12, 9, 12, 65.5, YV(66) + 1.9, -4], [-3, 8, 9.4, 65, YV(66) + 1.8, -4]],
 [65.0, 65.1, [16.4, 7, 5.55, 5.15, 1.15, .7], [16, 7, 5.6, 5.15, 1.15, .7]]],
 (K, t) => { const k = Math.max(0, Math.min(1, (K[3] - 68) / 9)); K[3] += DA(t) * k; K[4] += .27 * DA(t) * k; return K; });
window.HISTORIA = E => {
 const { D, lx, S, person, def, ss, cl, mix, back, bump, put, mundo, fondo, monta, R, flash, out, BAJO, PICO, PI, abs, u01, JAR, CAD, viento, brillo, chispas, T0, radial, cromo, golpe, onda, sol3, lente, escombros, confeti, fundido, flecha } = EFECTOS(E);
 const X0 = -120, VIA = window.VIA, subida = t => t > 20.05 && t < 62.7, XA = t => subida(t) ? 110 + DA(t) : 0, RB_ = t => t < 34.2 ? 11 - .5 * u01(t, 30.5, 34) : 10.5 - 1.55 * (t - 34.2) ** 2, XB = t => !subida(t) ? (t > 60 ? 66 : -17) : t > 45 ? 66 : Math.max(66, XA(t) + RB_(t));
 const cubo = (x, y, r, k = 1) => { lx.save(); lx.translate(x, y); lx.rotate(r); lx.fillStyle = '#2f7fd8'; lx.beginPath(); lx.moveTo(-46, 0); lx.lineTo(46, 0); lx.lineTo(34, 82); lx.lineTo(-34, 82); lx.closePath(); lx.fill(); lx.fillStyle = '#1d5cab'; lx.fillRect(-46, -2, 92, 14); if (k) { lx.fillStyle = '#e8c27a'; lx.beginPath(); lx.ellipse(0, -2, 42, 17, 0, PI, 0); lx.fill(); } lx.restore(); };
 // chorro de arena que cae del cubo (en mano, de (x,y) hacia abajo L)
 const cae = (t, x, y, L, w = 20) => { lx.save(); lx.fillStyle = '#e2b566'; lx.beginPath(); lx.moveTo(x - w * .4, y); lx.quadraticCurveTo(x - w, y + L * .5, x - w * 1.3 + 4 * S(t * 30), y + L); lx.lineTo(x + w * 1.3, y + L); lx.quadraticCurveTo(x + w, y + L * .5, x + w * .5, y); lx.closePath(); lx.fill(); for (let i = 0; i < 14; i++) { const k = (t * 3 + R(i)) % 1; lx.fillStyle = i % 2 ? '#fbe0a4' : '#b98a48'; lx.beginPath(); lx.arc(x + (R(i + 5) - .5) * w * 3.4 * (.4 + k), y + L * k, 5, 0, 7); lx.fill(); } lx.restore(); };
 const maq = t => { const A = (p, o) => ['maquinista', p, { ...BAJO, x: 5.85, z: 1.5, flip: -1, ...o }];
  const echa = c => { const v = S(t * 6); return A({ front: 0, cara: c, look: [6, 6], lean: 9 + 2 * v, tilt: 4 + 2 * v, dy: -2 * abs(v) }, { armF: [330, 560 + 8 * v], bendF: .5, armB: [300, 640 + 8 * v], bendB: .6, hold: () => { cae(t, 392, 612, 400, 17); cubo(352, 590 + 8 * v, 1.15, 0); D.fist(326, 560 + 8 * v); } }); };
  if (t < 10.6 || t > 64.8) return echa(t < 6 || t > 64.8 ? (t < 1.4 || t > 64 ? 'loco' : 'listillo') : t < 9.6 ? 'tranquilo' : 'orgullo');
  if (t < 11.15) { const k = ss((t - 10.6) / .55); return A({ front: 0, cara: 'decidido', walk: t * 14, stride: 50, dy: -9 * abs(S(t * 14)), lean: 8 }, { x: mix(5.85, 2.55, k), z: mix(1.5, 1.95, k), armF: [290, 640], hold: () => { cubo(292, 660, 0); D.fist(292, 640); } }); }
  if (t < 13.05) { const v = S(t * 6), u = cl((t - 11.2) / .3); return A({ front: 0, cara: 'concentra', look: [6, 2], lean: 6 * u, tilt: 3 * v }, { x: 2.55, z: 1.95, armF: [330, 480 + 6 * v], bendF: .6, armB: [306, 560], bendB: .7, hold: () => { if (u > .8 && t < 12.75) cae(t, 398, 520, 190, 15); cubo(356, 505 + 6 * v, 1.15 * u, 0); D.fist(328, 480 + 6 * v); } }); }
  if (t < 15.1) return A({ front: 0, cara: t > 14.2 ? 'guiña' : 'listillo', look: [5, -6], lean: -4, tilt: -6 + 2 * S(t * 6) }, { x: 2.55, z: 1.95, armF: [326, 400 + 8 * S(t * 7)], bendF: .5, armB: [40, 740], bendB: 1.2 });
  if (t < 20.05) return A({ front: 1, cara: t > 19.4 ? 'burlon' : t > 18.9 ? 'guiña' : 'tranquilo', tilt: 4 * S(t * 4), dy: -3 * abs(S(t * 5)) }, { x: 2.55, z: 1.95, flip: 1, armF: [272, 700], bendF: 1, ...JAR, hold: () => { cubo(280, 716, .06 * S(t * 5)); D.fist(276, 700); } });
  if (t > 62.6) return null;
  if (t > 45.2 && t < 51.85) return A({ front: t > 49.4 && t < 50.4 ? 0 : 1, cara: t < 47 ? 'duda' : t < 49.4 ? 'risa' : t < 50.5 ? 'decidido' : 'orgullo', look: [-6, 2], tilt: 4 * S(t * 5), dy: -4 * abs(S(t * 6)) }, t > 49.4 && t < 50.4 ? { x: X0 + 1.85, z: .9, armF: [mix(250, 336, bump(cl((t - 49.6) / .5)) + 0), 520], bendF: .6, hold: () => { cubo(270, 640, .1); } } : { x: X0 + 1.85, z: .9, armF: [262, 640], bendF: 1, ...JAR });
  const p = VIA.loc(XA(t), t > 53 && t < 56.5 ? mix(-2.25, -1.7, u01(t, 54.0, 54.35)) : -1.75, 1.13), tira = u01(t, 54.0, 54.35), pr = -.5 * tira, kn = VIA.loc(XA(t), -1.65 - 1.2 * S(pr), 1.12 + 1.2 * Math.cos(pr)), kx = (kn[0] - p[0]) / .98, ky = (kn[1] - p[1]) / .98, mano = [140 + 400 * (kx * .9945 + ky * .1045), 1065 - 400 * (ky * .9945 - kx * .1045)]; const C = (q, o) => A(q, { x: p[0], y: p[1], z: .35, flip: 1, sc: .98, rot: -6, noshadow: 1, ...o });
  if (t > 53.0 && t < 56.5) return C({ front: 0, cara: t < 54 ? 'decidido' : 'grita', look: [6, 2], lean: mix(-3, 7, tira), tilt: 3 * S(t * 8) }, { armF: mano, bendF: .5, armB: [70, 700], bendB: 1.2 });
  if (t > 41.6 && t < 45.2) return C({ front: 1, cara: t < 43.4 ? 'listillo' : 'orgullo', tilt: 4 * S(t * 5), dy: -4 * abs(S(t * 6)) }, { armF: [322, 610 + 14 * S(t * 7)], bendF: .8, ...JAR });
  return C({ front: 0, cara: t < 30 ? 'decidido' : t < 41.6 ? 'concentra' : t > 56.5 ? 'risa' : 'decidido', look: [6, 0], tilt: 3 * S(t * 7), dy: -4 * abs(S(t * 9)), hat: 5 * S(t * 15) }, { armF: [308, 600 + 10 * S(t * 9)], bendF: .6, armB: t > 57 ? [20, 430 + 20 * S(t * 12)] : [70, 700], bendB: -1 }); };
 const jefe = t => { const J = (p, o) => ['patron', p, { ...BAJO, x: 7.25, z: 1.3, ...o }], g = S(t * 24);
  if (t < 5.9) return null;
  if (t < 7.3) { const k = cl((t - 5.95) / 1.3); return J({ front: 0, cara: 'enfado', look: [6, 0], walk: t * 11, stride: 46, dy: -10 * abs(S(t * 11)), lean: 8, hat: 5 * S(t * 11) }, { flip: -1, x: mix(11.5, 7.25, k), armF: [250 + 40 * S(t * 11), 700], bendF: 1 }); }
  if (t < 9.3) { const no = t > 8.4; return J({ front: 1, cara: no ? 'grita' : 'furia', tilt: 5 * S(t * 15) + 2 * g, dy: -9 * abs(S(t * 12)), squash: .03 * g, hat: 7 * S(t * 14) }, { armF: no ? [334, 520 + 30 * S(t * 17)] : [276, 520 + 30 * S(t * 13)], bendF: .8, armB: no ? [-54, 520 - 30 * S(t * 17)] : [4, 520 - 30 * S(t * 13)], bendB: -1 }); }
  if (t < 10.75) return J({ front: 0, cara: t > 10 ? 'sinhabla' : 'enfado', look: [6, 2], tilt: 3 * S(t * 9), lean: 4 }, { flip: -1, armF: [214, 742], bendF: -1.2, armB: [70, 742], bendB: 1.4 });
  if (t < 15.1) { const k = cl((t - 10.75) / .6); return J({ front: k < 1 ? 0 : 1, cara: t > 14.1 ? 'terror' : 'duda', look: [k < 1 ? 6 : -5, t > 13.2 ? -6 : 2], walk: k < 1 ? t * 13 : 0, stride: k < 1 ? 46 : 0, tilt: -5, dy: t > 14.1 ? 4 * g : 0 }, { flip: k < 1 ? -1 : 1, x: mix(7.25, 4.05, k), z: 1.5, armF: [214, 560], bendF: 1 }); }
  if (t < 18.1) { const w = t > 16.7; return J({ front: w ? 0 : 1, cara: w ? 'puchero' : 'furia', look: [6, 4], tilt: 5 * S(t * 13) + 2 * g, dy: -8 * abs(S(t * 13)), hat: 7 * S(t * 14) }, { flip: w ? -1 : 1, x: 4.05, z: 1.5, armF: w ? [336, 690 + 14 * S(t * 7)] : [286, 440 + 24 * S(t * 15)], bendF: .7, armB: [6, 470 - 24 * S(t * 15)], bendB: -1 }); }
  if (t < 20.05) return J({ front: 1, cara: 'sinhabla', look: [-6, 0], tilt: 3 * S(t * 7) }, { x: 4.05, z: 1.5 });
  if (t > 62.6) return null;
  if (t > 45.2 && t < 51.85) { // escalera: resbala y luego baja seguro
   const es = x => { const i = x < -1.45 ? 0 : Math.min(4, Math.floor((x + 1.45) / .95) + 1); return Math.max(0, 1.8 - .45 * i) + .08; };
   if (t < 48.62) { const pa = t > 47; return J({ front: pa ? 0 : 1, cara: t < 46.4 ? 'chulo' : t < 48.2 ? 'duda' : 'shock', look: [5, 5], tilt: (pa ? 6 : 4) * S(t * (pa ? 11 : 5)), lean: pa ? 4 * S(t * 13) : 0, walk: pa ? t * 5 : 0, stride: pa ? 24 : 0 }, { x: X0 + mix(-2.3, -1.7, u01(t, 47, 48.5)), z: -.2, y: 1.88, armF: [326, 560 + 24 * S(t * 11)], bendF: .5, armB: [-46, 560 - 24 * S(t * 11)], bendB: -.5 }); }
   if (t < 49.45) { const k = cl((t - 48.62) / .62), x = mix(-1.7, .95, k); return J({ front: 1, cara: 'panico', tilt: 12 * S(t * 30) }, { ...PICO, x: X0 + x, z: -.2, y: Math.max(.35, 1.88 - 1.7 * k + .16 * abs(S(k * PI * 4))), rot: -82 * Math.min(1, k * 3) - (k >= 1 ? 4 * S(t * 20) : 0) }); }
   const k = u01(t, 50.55, 51.7), x = mix(-2.3, -.3, k); return J({ front: k > 0 ? 0 : 1, cara: k > .1 ? 'orgullo' : t < 50.1 ? 'mareo' : 'sorpresa', look: [5, 3], walk: k > 0 ? t * 9 : 0, stride: k > 0 ? 34 : 0, tilt: 4 * S(t * 7), dy: -5 * abs(S(t * 9)) }, { x: X0 + x, z: -.2, y: es(x), armF: [250, 700], bendF: 1 }); }
  const p = VIA.loc(XA(t), -2.95, 1.13); return J({ front: 1, cara: t < 25 ? 'miedo' : t < 41.6 ? 'terror' : t < 45.2 ? 'sorpresa' : t < 56.6 ? 'panico' : t < 60.4 ? 'shock' : 'estrellas', look: [5, 0], tilt: 5 * S(t * 11), dy: -5 * abs(S(t * 13)) }, { ...(t < 41.6 || (t > 51 && t < 60.4) ? PICO : { armF: [214, 545], bendF: 1 }), x: p[0], y: p[1], z: .25, sc: .92, rot: -6, noshadow: 1 }); };
 const rival = t => { if (t > 62.4 && t < 64.9) { const p = [64.2, VIA.y(66) + 1.0]; return ['brillo', { front: 1, cara: t < 63.6 ? 'mareo' : 'llanto', tilt: 8 * S(t * 5), dy: 0 }, { ...PICO, x: p[0], y: p[1], z: -2.6, noshadow: 1 }]; }
  if (t < 24.9 || t > 37.6) return null; const r = RB_(t); if (r - 2 < 5.2) return null; const h = t > 30.4, p = VIA.loc(XB(t), h && t < 33.7 ? -2.75 : -2.5, 1.13);
  return ['brillo', h ? { front: t < 31.9 || t > 33.7 ? 1 : 0, cara: t < 31.9 ? 'duda' : t < 32.8 ? 'sorpresa' : t < 34 ? 'shock' : 'panico', look: [6, 4], tilt: 6 * S(t * 12), dy: -7 * abs(S(t * 13)) } : { front: 1, cara: t < 26 ? 'chulo' : t < 27.6 ? 'carcajada' : t < 28.6 ? 'burlon' : 'orgullo', tilt: 6 * S(t * 6), dy: -8 * abs(S(t * 8)) }, { ...(h && t > 32.6 ? PICO : h ? { armF: [300, 640], bendF: .8, armB: [70, 700], bendB: 1.2 } : t < 27.6 ? { ...BAJO, armF: [290, 470 + 24 * S(t * 7)], bendF: 1, ...JAR } : { ...BAJO, armF: [330, 660 + 10 * S(t * 8)], bendF: .7, ...JAR }), x: p[0], y: p[1], z: -4.7, sc: .98, rot: -6, noshadow: 1 }]; };
 // ventisca: copos en capas, con estela
 const nevada = (t, a) => { if (a <= .03) return; T0(() => { out.lineCap = 'round'; for (let i = 0; i < 230; i++) { const z = R(i + 3) ** 2, k = (t * (.5 + .9 * z) + R(i + 17)) % 1, x = 1500 - k * 2000 + 700 * (R(i + 41) - .5), y = 2100 * R(i + 71) - 260 + k * 620 + 40 * S(t * 3 + i), r = 3 + 9 * z, L = (30 + 60 * z) * a, g = out.createLinearGradient(x, y, x + L, y - L * .3), A = a * (.55 + .4 * z); g.addColorStop(0, `rgba(248,251,255,${A})`); g.addColorStop(1, 'rgba(248,251,255,0)'); out.strokeStyle = g; out.lineWidth = r * .8; out.beginPath(); out.moveTo(x, y); out.lineTo(x + L, y - L * .3); out.stroke(); out.fillStyle = `rgba(250,253,255,${A})`; out.beginPath(); out.arc(x, y, r * .72, 0, 7); out.fill(); } }); };
 const escarcha = a => { if (a <= .03) return; T0(() => { const g = out.createRadialGradient(540, 860, 640, 540, 960, 1220); g.addColorStop(0, 'rgba(232,244,255,0)'); g.addColorStop(1, `rgba(232,244,255,${.75 * a})`); out.fillStyle = g; out.fillRect(0, 0, 1080, 1920); }); };
 const AX = 110 + DA(60.3) - 38;
 const escena = t => { const K = TOMAK(t), cx = K[3], ve = 1.8 + K[2] * .8, cerca = (x, y = 0) => abs(x - cx) < ve && abs(y - K[4]) < ve + 3;
  const esc = cx < -60, n = u01(t, 20.0, 20.7) * (1 - u01(t, 60.6, 61.8)) * (1 - u01(t, 45.3, 45.45) * (1 - u01(t, 51.75, 51.9)) * .62), rg = (B, C) => B.map((v, i) => Math.round(mix(v, C[i], n))).join();
  window.LUZP = { a: mix(.18, .30, n), b: mix(.20, .18, n), fria: rg([70, 60, 120], [26, 54, 96]), cal: rg([255, 236, 180], [255, 214, 140]) }; window.FOCO = K[2]; fondo('#5aa6ea', '#d4e6f6');
  const xa = XA(t), xb = XB(t), a1 = t > 37.3 && t < 41.75, a2 = t > 58 && t < 62.4, k1 = cl((t - 37.4) / 4), k2 = cl((t - 58.1) / 2.3), pat = u01(t, 51.9, 52.4) * (1 - u01(t, 56.3, 56.7)), lz = u01(t, 54.6, 54.85) * (1 - u01(t, 60, 61));
  mundo('arena', { L: { n, a: 0, s: 0 }, xa, xb, ga: xa + (t > 51 ? 22 * Math.max(0, Math.min(t, 56.6) - 51.7) : 0), gb: t > 30.4 && t < 45 ? xb + 26 * (Math.min(t, 34.2) - 30.4) - (t > 34.2 ? 0 : 0) : xb, viento: .15 + .85 * n, frente: t < 21 ? u01(t, 12.4, 14.2) : 0, nieve: subida(t) ? .35 + .65 * u01(t, 21, 40) : t > 60 && t < 64.8 ? 1 : 0, tiembla: pat + .4 * lz, tiemblaB: u01(t, 30.5, 31) * (1 - u01(t, 34, 34.3)), vuelca: t > 62.3 && t < 64.95 ? 1 : 0, fin: t > 62 && t < 64.98, palanca: u01(t, 54.0, 54.35), tapa: u01(t, 12.85, 13.05) * (t < 64.8 ? 1 : 0), tela: t > 64.8 ? 0 : cl((t - 44.5) / .5), sopa: u01(t, 32.45, 33.5) + (t > 33.5 ? cl((t - 33.5) / .5) : 0), chorro: lz, patA: pat * (1 - lz), patB: u01(t, 30.7, 31.1) * (1 - u01(t, 36, 37)), huella: t > 54.7 && t < 62.6, arp: esc ? u01(t, 49.75, 50.35) : 0,
   alud: a1 ? mix(-66, -12, k1 ** 1.5) : a2 ? mix(-50, 9, k2) : null, ax: a1 ? mix(172, xa + 2, k1) : AX, aw: a1 ? 62 : 26, ah: a1 ? 8 + 4 * k1 : 13 });
  if (n < .7 && !esc) sol3(t, (1 - n) * .55 * (t > 60 && t < 62.6 ? 1.7 : 1), 900, 170);
  const cam = E.cam3.position, dz = p => (p[2].x - cam.x) ** 2 + ((p[2].z || 0) - cam.z) ** 2, G = [maq(t), jefe(t), rival(t)].filter(p => p && cerca(p[2].x, p[2].y || 0) && cam.z - (p[2].z || 0) > .9); G.sort((p, q) => dz(q) - dz(p)); G.forEach(([k, p, o]) => person(k, def(p), o));
  if (t > 62.4 && t < 64.95) put('nievon', 64.25, VIA.y(66) + .95, -2.2, { sc: .85 });
  // arena al vuelo en la escalera
  if (esc && t > 49.65 && t < 50.4) T0(() => { const k = (t - 49.65) / .7; for (let i = 0; i < 90; i++) { const u = cl(k * 1.3 - .3 * R(i)), x = X0 + 1.4 - (.4 + 3.4 * R(i + 5)) * u, y = 1.3 + 2.3 * u * (1 - u) * (1 + R(i + 9)) + (R(i + 2) - .5) * .5 * u + (x < X0 - .5 ? .7 * u : -.4 * u), p = E.proj(x, y, .2); out.fillStyle = ['#c99448', '#f0cd88', '#e0ac58'][i % 3]; out.beginPath(); out.arc(p.x, p.y, 4 + 7 * R(i + 7), 0, 7); out.fill(); } });
  if (t > 28 && t < 30.2) for (const [i, lx_] of [[0, 8.5], [1, 11.8], [2, 13.35]]) { const p = VIA.loc(xa, lx_, 1.2); brillo(p[0], p[1], -4, ((t - 28.3 - i * .3) % .95) / .5); } if (t > 44.6 && t < 45.3) { const p = VIA.loc(xa, .5, 3.0), q = VIA.loc(xa, 2.6, 2.5); brillo(p[0], p[1], 1.2, (t - 44.7) / .45); brillo(q[0], q[1], 1.2, (t - 44.85) / .45); } if (t < .8) brillo(5.1, .4, 1, (t - .3) / .4);
  if (pat > .3 && t < 54.7) { const p = VIA.loc(xa, 2.1, .2), q = VIA.loc(xa, .75, .2); chispas(t, p[0], p[1], .8, .35 * pat); chispas(t + .3, q[0], q[1], .8, .3 * pat); } if (t > 30.7 && t < 34) { const p = VIA.loc(xb, 2.35, .2); chispas(t, p[0], p[1], -4.1, .5); } if (t > 56.5 && t < 57.2) { const p = VIA.loc(xa, 2.1, .2); chispas(t, p[0], p[1], .8, 1 - (t - 56.5) / .7); }
  { const p = VIA.loc(xa, 2.1, .4); onda(t, 56.55, p[0], p[1], .8, 6); escombros(t, 56.55, p[0], p[1], .9, 12, .5, ['#e8c27a', '#c99a54', '#f6dc9c']); } { const p = VIA.loc(xb, 1, 1); onda(t, 30.55, p[0], p[1], -4, 4, .5); } onda(t, 48.62 + .62, X0 + .95, .3, 0, 4, .5); if (a2 && t > 60) onda(t, 60.05, AX + 6, VIA.y(AX) + 2, 0, 16, .8); escombros(t, 60.05, AX + 12, VIA.y(AX) + 2, 1, 26, 1.6, ['#eef4fd', '#c6d4ea', '#aebfdc']);
  const nv = n * (esc ? .5 : 1); if (nv > .04) { nevada(t, nv); if (!esc) { viento(t, .7 * n, 9); lente(t, .8 * n * u01(t, 21, 22), 9); } escarcha(nv * (.55 + .15 * S(t * 2))); }
  if (t < 5.9 && t > 4.6) confeti(t, u01(t, 4.6, 4.9)); if (t > 61 && t < 62.3) confeti(t, u01(t, 61, 61.3) * (1 - u01(t, 62, 62.3)));
  if (t > 45.1 && t < 45.8) fundido(1.1 - abs(t - 45.42) / .28); if (t > 51.45 && t < 52.1) fundido(1.1 - abs(t - 51.8) / .28); if (t > 62.2 && t < 62.9) fundido(1.1 - abs(t - 62.55) / .28); if (t > 64.6) fundido(1.1 - abs(t - 64.88) / .2);
  const pg = (t0, a, d = .3) => t >= t0 && t < t0 + d ? a * (1 - (t - t0) / d) ** 2 : 0; radial(pg(20.65, 1.2, .5) + pg(56.55, 1) + pg(60.05, 1.3, .5) + (t > 34.8 && t < 37 ? .22 : 0)); cromo(pg(20.65, 1) + pg(30.55, .8) + pg(44.55, .7) + pg(49.24, .8) + pg(56.55, 1) + pg(60.05, 1.4, .5)); golpe(pg(8.03, .06) + pg(8.79, .07) + pg(19.84, .05) + pg(44.75, .06) + pg(49.24, .06) + pg(54.3, .05) + pg(60.05, .1, .4)); };
 const F = 48, k = []; for (let i = 0; i <= 65.2 * F; i++) k.push([i / F, ...TOMAK(i / F)]);
 monta([{ b: 999, draw: escena }], [{ a: 0, k }], [[20.65, .03], [30.55, .02], [34.4, .014], [39.2, .016], [41, .03], [49.24, .04], [52, .012], [56.55, .03], [60.05, .06]]);
};
