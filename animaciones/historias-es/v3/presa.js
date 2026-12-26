// El agujero en medio del lago (bell-mouth spillway): UNA SOLA TOMA.
// Mapa: presa A x 0 (embudo en 2.6,-3.1; fontanero .1) · presa B x 38 (picnic y yate) · montes al fondo · salida 2.6,-38,16 · bano x -120
window.CINE = 1; window.PALO = 1; window.SUAVE = 0; window.LARGO = 12; window.SUBY = 1300; window.SUBT = 96; window.DOF = .4;
window.NECESITA = ['presa', 'cielo:dia']; window.SUELO = -43;
VUELO([
 [0, 1.0, [20, 5, 4.4, .75, 1.25, -.2], [14, 7, 4.7, 1.0, 1.25, -.4]],
 [1.6, 2.4, [-8, 24, 9.5, 2.1, .6, -2.4], [0, 27, 10.4, 2.2, .5, -2.6]],
 [3.0, 4.2, [10, 74, 9, 2.6, -3, -3.0], [38, 82, 6.2, 2.6, -5, -3.1]],
 [4.95, 5.85, [-14, 6, 50, 1, -13, 3], [-6, 8, 58, 1, -14, 3]],
 [6.65, 7.5, [-14, 3, 5.4, -2.2, 1.35, .6], [-8, 3, 5.0, -1.8, 1.38, .7]],
 [7.95, 9.0, [6, 0, 2.9, -1.95, 1.5, .8], [2, 0, 2.5, -1.95, 1.52, .8]],
 [9.35, 9.85, [-14, 11, 7.6, .8, 1.0, -.6], [-10, 12, 7.4, .9, 1.0, -.6]],
 [10.3, 11.1, [16, 4, 4.0, -.2, 1.35, .2], [10, 4, 3.6, -.2, 1.38, .2]],
 [11.55, 12.3, [-16, 20, 3.4, .9, .5, -.5], [-10, 22, 3.1, 1.0, .5, -.5]],
 [12.9, 14.4, [18, -4, 5.4, -.3, 2.2, 0], [10, -6, 6.0, -.5, 2.8, 0]],
 [15.0, 16.0, [-8, 1, 3.3, -1.75, 1.45, .8], [-3, 1, 2.9, -1.8, 1.48, .8]],
 [16.4, 17.15, [-14, 14, 8.6, .3, .9, -.6], [-8, 16, 8.4, .4, .9, -.6]],
 [17.65, 19.3, [10, 0, 3.0, -.05, 1.5, .3], [4, 0, 2.4, -.05, 1.52, .3]],
 [19.85, 20.5, [-12, 6, 8.2, .8, 1.9, -1], [-8, 7, 7.8, .8, 1.8, -1]],
 [21.0, 22.2, [-16, 16, 2.7, -.8, .05, -1.7], [-8, 18, 2.45, -.8, .1, -1.7]],
 [23.25, 24.5, [16, 4, 5.2, 37.9, 1.4, .7], [8, 3, 4.4, 38, 1.45, .7]],
 [24.95, 26.4, [-16, 7, 8.4, 39.6, 1.6, -1.6], [-6, 7, 7.8, 39.8, 1.6, -1.6]],
 [26.95, 28.1, [14, 24, 5.2, 35.8, .5, .9], [6, 22, 5.0, 36.6, .6, -.2]],
 [28.55, 29.9, [-20, 5, 6.4, 40.2, 1.1, -.4], [-10, 5, 5.8, 40.0, 1.2, -.3]],
 [30.55, 32.1, [-22, 4, 46, 37, -14, 4], [-10, 5, 52, 37, -15, 4]],
 [33.0, 34.4, [-10, 5, 30, 4, 3, -62], [-4, 4, 26, 4, 3.4, -62]],
 [35.0, 36.0, [4, 7, 38, 4, 5, -40], [3, 6, 34, 3, 4, -24]],
 [36.8, 38.9, [-14, 8, 7.0, 1.2, 1.3, -1.0], [-6, 7, 6.6, 1.4, 1.3, -1.2]],
 [39.5, 40.5, [8, 5, 6.4, 2.6, .75, -5.4], [2, 4, 5.6, 2.6, .75, -5.4]],
 [41.45, 43.2, [-12, 22, 6.4, -119.9, 1.7, -.3], [-3, 21, 5.8, -119.9, 1.7, -.3]],
 [43.7, 46.3, [8, 26, 4.4, -120, 1.45, -.5], [-4, 28, 3.6, -120, 1.35, -.6]],
 [47.15, 48.2, [-12, 9, 7.4, 1.2, 1.4, -1.1], [-6, 10, 7.2, 1.3, 1.3, -1.1]],
 [48.8, 50.35, [10, 34, 8.6, 2.5, .1, -2.9], [-6, 38, 7.8, 2.6, 0, -3]],
 [50.95, 51.55, [-30, 78, 8, 2.6, -3.4, -3.1], [-70, 84, 6, 2.6, -8, -3.1]],
 [52.3, 53.4, [-16, 6, 34, 2.6, -36, 20], [-6, 7, 40, 2.6, -34, 20]],
 [54.05, 55.55, [12, 10, 10.6, .7, 1.3, -1.2], [2, 12, 9.8, .8, 1.2, -1.2]],
 [55.95, 56.95, [-14, 5, 52, 1, -11, 3], [-8, 6, 46, 1, -9, 3]],
 [57.45, 59.3, [-8, 20, 11, 1.1, .9, -1.8], [4, 23, 10.2, 1.2, .9, -2.0]],
 [59.95, 60.2, [23, 5, 4.35, .7, 1.25, -.2], [20, 5, 4.4, .75, 1.25, -.2]]]);
window.HISTORIA = E => {
 const { D, lx, S, person, def, ss, cl, mix, back, bump, put, mundo, fondo, monta, R, flash, relampago, out, BAJO, PICO, PI, abs, u01, JAR, CAD, viento, aguacero, brillo, salpica, radial, cromo, golpe, onda, sol3, lente, chapuzon, escombros, confeti, fundido, flecha } = EFECTOS(E);
 const RAYOS = [[20.2, 300, 1.6], [21.7, 800, 1.2], [30.6, 240, 1.6], [33.3, 760, 1.6], [35.4, 260, 1.5], [54.3, 820, 1.5]], X0 = -120, HX = 2.6, HZ = -3.1, BX = 38;
 const cepillo = (x, y, r) => { lx.save(); lx.translate(x, y); lx.rotate(r); lx.fillStyle = '#d99a4a'; lx.beginPath(); lx.roundRect(-9, -128, 18, 158, 8); lx.fill(); lx.fillStyle = '#c23a2e'; lx.beginPath(); lx.moveTo(-15, -124); lx.lineTo(15, -124); lx.bezierCurveTo(22, -150, 42, -152, 44, -178); lx.lineTo(-44, -178); lx.bezierCurveTo(-42, -152, -22, -150, -15, -124); lx.fill(); lx.fillStyle = '#ff7a62'; lx.fillRect(-30, -170, 24, 7); lx.restore(); };
 const trapo = (x, y, r) => { lx.save(); lx.translate(x, y); lx.rotate(r); lx.fillStyle = '#ffd34a'; lx.beginPath(); lx.moveTo(-40, -8); lx.quadraticCurveTo(-10, -26, 36, -12); lx.quadraticCurveTo(52, 10, 34, 24); lx.quadraticCurveTo(0, 14, -34, 28); lx.closePath(); lx.fill(); lx.restore(); };
 // alturas del agua
 const NA = t => mix(-1.75, -.42, .72 * u01(t, 20, 22.6) + .28 * u01(t, 47.6, 49.2)) * 1 + .13 * u01(t, 53.7, 54.5) * (1 - u01(t, 56.4, 57.4)) + (-1.33) * u01(t, 59.45, 59.9), NB = t => mix(-.55, .13, u01(t, 26.3, 29.4));
 const TR = t => t > 48.9 && t < 59.9 ? u01(t, 48.9, 49.8) * (1 - u01(t, 59.4, 59.8)) : 0;
 const fontanero = t => { const A = (p, o) => ['fontanero', p, { ...BAJO, x: .05, z: .35, ...o }];
  const pule = (c = 'concentra') => { const v = S(t * 13); return A({ front: 0, cara: c, look: [6, 5], lean: 13 + 4 * v, tilt: 4 + 3 * S(t * 7), hat: 3 * S(t * 11), dy: 34 - 3 * abs(v) }, { x: .3, z: .15, armF: [322 + 26 * v, 700], bendF: .4, armB: [262, 720], bendB: .8, hold: () => { trapo(330 + 26 * v, 704, .2 * v); D.fist(322 + 26 * v, 698); } }); };
  if (t < 6 || t > 59.5) return pule(t < .6 || t > 59.5 ? 'concentra' : t < 1.4 ? 'loco' : 'listillo');
  if (t < 12.45) return pule(t < 9.9 ? 'tranquilo' : t < 11.2 ? 'silba' in CARA ? 'silba' : 'tranquilo' : 'orgullo');
  if (t < 14.6) return A({ front: 0, cara: t > 13.8 ? 'burlon' : 'listillo', look: [6, -4], lean: 5, tilt: -5 + 2 * S(t * 6) }, { armF: [330, 420 + 8 * S(t * 7)], bendF: .5, armB: [40, 740], bendB: 1.2 });
  if (t < 19.5) return A({ front: 1, cara: t > 18.7 ? 'burlon' : t > 18.1 ? 'guiña' : 'tranquilo', tilt: 4 * S(t * 4), dy: -3 * abs(S(t * 5)) }, { x: -.05, armF: [272, 650], bendF: 1, ...JAR, hold: () => { cepillo(272, 650, .16 + .25 * S(t * 5)); D.fist(272, 650); } });
  if (t < 40.8) return A({ front: 1, cara: t < 22.4 ? 'tranquilo' : t < 37.6 ? 'listillo' : 'orgullo', look: [t > 38 ? 7 : 0, 0], tilt: 4 * S(t * 5), dy: -4 * abs(S(t * 6)), hat: 6 * S(t * 13) }, { x: -.2, armF: t > 37.2 ? [326, 540 + 10 * S(t * 8)] : [272, 650], bendF: .8, ...JAR, hold: t > 37.2 ? undefined : () => { cepillo(272, 650, .2); D.fist(272, 650); } });
  if (t < 46.8) return A({ front: 1, cara: t > 45.2 ? 'guiña' : 'listillo', look: [-6, 3], tilt: 4 * S(t * 5), dy: -4 * abs(S(t * 6)) }, { x: X0 + 1.75, z: -.75, flip: 1, armF: [262, 640], bendF: 1, armB: [-40, 600 + 8 * S(t * 7)], bendB: -.6 });
  if (t < 53.6) return A({ front: 1, cara: 'listillo', look: [7, 3], tilt: 4 * S(t * 5), dy: -4 * abs(S(t * 6)) }, { x: -.2, armF: [326, 600 + 12 * S(t * 7)], bendF: .8, ...JAR });
  if (t < 57.1) return A({ front: 1, cara: 'tranquilo', tilt: 4 * S(t * 8), hat: 8 * S(t * 17) }, { x: -.3, z: .6, ...CAD });
  return A({ front: 0, cara: t > 58.7 ? 'risa' : 'burlon', look: [6, 3], tilt: 4 * S(t * 4), dy: -5 * abs(S(t * 7)) }, { x: -.25, armF: [320, 470 + 30 * S(t * 13)], bendF: .9, ...JAR }); };
 const edil = t => { const J = (p, o) => ['edil', p, { ...BAJO, x: -1.95, z: .8, ...o }], g = S(t * 24);
  if (t < 6) return null;
  if (t < 7.6) { const k = cl((t - 6) / 1.4); return J({ front: 0, cara: 'enfado', look: [6, 0], walk: t * 11, stride: 46 * (k < 1 ? 1 : 0), dy: k < 1 ? -10 * abs(S(t * 11)) : 0, lean: 8, hat: 5 * S(t * 11) }, { x: mix(-5.6, -1.95, k), armF: [250 + 40 * S(t * 11), 700], bendF: 1 }); }
  if (t < 9.9) { const no = t > 9.0; return J({ front: no ? 0 : 1, cara: no ? 'grita' : 'furia', look: [no ? 6 : 0, 0], tilt: 5 * S(t * 15) + 2 * g, dy: -9 * abs(S(t * 12)), squash: .03 * g, hat: 7 * S(t * 14) }, { armF: no ? [334, 560 + 16 * S(t * 17)] : [276, 520 + 30 * S(t * 13)], bendF: .8, armB: no ? [30, 700] : [4, 520 - 30 * S(t * 13)], bendB: -1 }); }
  if (t < 12.9) return J({ front: 0, cara: t > 10.8 ? 'sinhabla' : 'enfado', look: [6, 2], tilt: 3 * S(t * 9), lean: 4 }, { armF: [214, 742], bendF: -1.2, armB: [70, 742], bendB: 1.4 });
  if (t < 14.75) return J({ front: 1, cara: t > 13.8 ? 'terror' : 'duda', look: [4, -6], tilt: -6, dy: t > 13.8 ? 4 * g : 0 }, { armF: [230, 560], bendF: 1 });
  if (t < 17.4) { const w = t > 16.1; return J({ front: w ? 0 : 1, cara: w ? 'grita' : 'furia', look: [6, 2], tilt: 5 * S(t * 13) + 2 * g, dy: -8 * abs(S(t * 13)), hat: 7 * S(t * 14) }, { armF: w ? [330, 600 + 60 * S(t * 7)] : [286, 440 + 24 * S(t * 15)], bendF: .8, armB: [6, 470 - 24 * S(t * 15)], bendB: -1 }); }
  if (t < 22.6) return J({ front: 1, cara: t > 20.1 ? 'shock' : 'sinhabla', look: [t > 20.1 ? 6 : 6, t > 20.6 ? 5 : 0], tilt: 3 * S(t * 7), dy: t > 20.1 ? -8 * abs(S(t * 17)) : 0 }, t > 20.1 ? PICO : {});
  if (t < 40.8) return J({ front: 1, cara: t < 37.8 ? 'duda' : 'sorpresa', look: [6, 2], tilt: 4 * S(t * 7), hat: 9 * S(t * 12) }, { x: -1.6, armF: [214, 545], bendF: 1 });
  if (t < 46.8) return J({ front: 1, cara: t < 43.4 ? 'duda' : t < 44.9 ? 'shock' : t < 46 ? 'sorpresa' : 'estrellas', look: [6, 5], tilt: 5 * S(t * 5), dy: t > 43.6 && t < 45 ? -7 * abs(S(t * 15)) : 0 }, { x: X0 - 1.75, z: -.75, ...(t > 43.5 && t < 45 ? PICO : { armF: [214, 545], bendF: 1 }) });
  if (t < 53.6) return J({ front: 1, cara: t < 49 ? 'duda' : 'shock', look: [7, 4], tilt: 4 * S(t * 4) }, { x: -1.6, armF: [214, 545], bendF: 1 });
  if (t < 55.5) return J({ front: 1, cara: 'terror', dy: 30 * u01(t, 54, 54.3), tilt: 3 * g, hat: 10 * S(t * 15) }, { x: -1.65, ...PICO });
  return J({ front: 1, cara: t > 58.4 ? 'carcajada' : 'estrellas', look: [6, 3], tilt: 5 * S(t * 5), dy: -8 * abs(S(t * 9)) }, { x: -1.5, armF: [286, 470], bendF: 1, armB: t > 58.4 ? [62, 700] : [4, 480], bendB: -1 }); };
 // yate: posicion del casco y su capitan
 const yate = t => { if (t < 57) { const m = 2.0 * S((t - 22) * .8) * (t < 28.3 ? .35 : 0), ch = t > 28.6 ? .22 * abs(S((t - 28.62) * 4.6)) * Math.exp(-(t - 28.62) * .45) : 0; return { x: BX + 2.6 + m, y: NB(t) + .05 * S(t * 2), z: mix(-3.6, -1.25, u01(t, 27.4, 28.65)) - 1.2 * ch, r: 4 * S(t * 2.1) + (t > 28.6 ? 9 * S((t - 28.6) * 6) * Math.exp(-(t - 28.6) * .8) : 0), ry: .12 * S(t), s: 1 }; }
  const k = cl((t - 57.2) / 2.25), a = 2.4 - 9.5 * k * (1 + .5 * k), r = 3.6 * (1 - k ** 1.6) + .05; return { x: HX + r * Math.cos(a), y: -.35 - 5.5 * cl((k - .74) / .26) ** 1.7, z: HZ + r * S(a) * .9, r: 10 * S(t * 7) + 60 * cl((k - .74) / .26), ry: -a - PI / 2, s: 1.0 - .25 * k, k }; };
 const barco = t => { if (t < 22.4 || t > 58.98 || (t > 32.4 && t < 57)) return null; const y = yate(t), h = t > 28.6; return ['capitan', { front: 1, ...(t > 57 ? { cara: t > 58.7 ? 'terror' : 'panico', tilt: 12 * S(t * 11), dy: 0 } : h ? { cara: t < 29.2 ? 'shock' : 'panico', tilt: 8 * S(t * 9), dy: -8 * abs(S(t * 14)) } : { cara: 'chulo', tilt: 5 * S(t * 4) }) }, { ...(t > 57 || h ? PICO : { ...BAJO, armF: [290, 470 + 20 * S(t * 6)], bendF: 1 }), x: y.x + (t > 57 ? 0 : .75), y: y.y + (t > 57 ? .7 * y.s : .72), z: y.z + .1, sc: t > 57 ? .8 * y.s : .92, rot: -(y.r || 0) * .6, noshadow: 1 }]; };
 const fiesta = t => { if (t < 22.3 || t > 33) return []; const L = [], b = t * 7.4, h = t > 27, m = Math.max(0, NB(t)); const Z = (n, x, z, p, q = {}) => L.push([n, { front: 1, ...p }, { ...BAJO, x: BX + x, z, ...q }]);
  if (t < 24.75) Z('capitan', 0, .9, { cara: t < 23.9 ? 'carcajada' : 'chulo', dy: -14 * abs(S(b)), tilt: 9 * S(b), hat: 5 * S(b * 2) }, { armF: [290, 440 + 60 * S(b)], bendF: 1, armB: [-6, 440 - 60 * S(b)], bendB: -1 });
  [['woman', -1.15, .3, 'risa'], ['old', 1.2, .5, 'estrellas'], ['joven', -2.05, .9, 'risa']].forEach(([n, x, z, c], i) => Z(n, x - (h && i !== 1 ? .5 : 0), z, h ? { cara: ['shock', 'panico', 'terror'][i], look: [5, 4], tilt: 7 * S(t * 11 + i), dy: -10 * abs(S(t * 13 + i)) } : { cara: c, dy: -16 * abs(S(b + i * .7)), tilt: 9 * S(b + i) }, { sc: n === 'joven' ? .85 : 1, ...(h ? PICO : { armF: [290, 440 + 70 * S(b + i)], bendF: 1, armB: [80, 760] }) })); void m; return L; };
 const CARA = {};
 const escena = t => { const K = TOMAK(t), cx = K[3], ve = 1.8 + K[2] * .8, cerca = (x, y = 0) => abs(x - cx) < ve && abs(y - K[4]) < ve + 3;
  const bano = u01(t, 40.75, 41.0) * (1 - u01(t, 46.7, 46.95)), n = u01(t, 19.4, 20.3) * (1 - u01(t, 55.7, 57)) * (1 - bano), rg = (B, C) => B.map((v, i) => Math.round(mix(v, C[i], n))).join();
  window.LUZP = { a: mix(.18, .32, n), b: mix(.20, .18, n), fria: rg([70, 60, 120], [16, 50, 70]), cal: rg([255, 236, 180], [255, 205, 120]) }; window.FOCO = K[2]; fondo('#5aa6ea', '#c8e6f4');
  const r = t > 32.2 && t < 36.7 ? mix(-92, -14, cl((t - 32.6) / 3.9) ** 1.5) : t > 53.5 && t < 55.6 ? mix(-40, -11, cl((t - 53.5) / .95)) : null, fin = t > 54.45 ? 1 - u01(t, 54.7, 55.6) : 1;
  if (t < 59.7) { const y = yate(t); if ((cx > 12 && t < 33) || t > 57) put('yate', y.x, y.y, y.z, { sc: y.s, ry: y.ry, rot: y.r }); }
  if (cx > 12) { const k = cl((t - 26.9) / 4), f = t > 26.8; put('picnic', BX - 2.0 + (f ? 2.6 * k : 0), .02 + (f ? Math.max(0, NB(t)) + .06 + .05 * S(t * 3) : 0), 1.0 - (f ? 2.6 * u01(t, 27, 29.4) : 0), { ry: f ? .8 * k + .1 * S(t * 2) : 0, rot: f ? 4 * S(t * 2.6) : 0 }); }
  if (t > 48.7 && t < 50.6) for (let i = 0; i < 3; i++) { const k = (t * .9 + i / 3) % 1, a = -.6 + i * 1.6; flecha('flechaG', HX + (3.4 - 1.5 * k) * Math.cos(a), .35, HZ + (3.4 - 1.5 * k) * S(a), .8 * S(k * PI) * u01(t, 48.7, 49), a > 1.2 && a < 4.4 ? 0 : 180); }
  if (bano > .5 && t > 44.7 && t < 46.6) { const k = back(cl((t - 44.8) / .3), 1.5) * (1 - cl((t - 46.4) / .2)); put('flechaG', X0 + .52 + .06 * S(t * 9), 1.42, -.78, { sc: .42 * k, rot: 180 }); }
  mundo('presa', { L: { n, a: 0, s: 0 }, nA: NA(t), nB: NB(t), traga: TR(t), sale: u01(t, 50.9, 51.8) * (1 - u01(t, 58, 59.4)), reb: u01(t, 29.7, 30.7) * (1 - u01(t, 41, 41.5)), tela: cl((t - 39.75) / .5), viento: .12 + .88 * n, frente: t < 30 ? u01(t, 10.5, 13.2) : 0, racha: r, rx: 3, rh: (t < 40 ? 9 + 3 * u01(t, 34.6, 35.6) : 5.5) * fin, ra: t < 40 ? 42 : 17, lav: bano > .5 ? mix(.82, 1.28, u01(t, 42.6, 45.2)) : .8, cerrado: 0 });
  if (n > .3 && bano < .1) for (const [t0, x, q] of RAYOS) { flash(t - t0, .6, .14); const k = t - t0; if (k >= 0 && k < .28 && K[2] > 4) relampago(x, 40, q, 1 - k / .28); }
  if (n < .7 && bano < .5 && (t < 6 || t > 56.2)) sol3(t, (1 - n) * (t < 6 ? 1 - u01(t, 5.7, 6) : u01(t, 56.2, 57)) * (K[1] > 45 ? .25 : .55), 900, 170);
  const cam = E.cam3.position, dz = p => (p[2].x - cam.x) ** 2 + ((p[2].z || 0) - cam.z) ** 2, G = [fontanero(t), edil(t), barco(t), ...fiesta(t)].filter(p => p && cerca(p[2].x, p[2].y || 0) && cam.z - (p[2].z || 0) > .9 && !(p[0] === 'capitan' && t < 24.75 && p[2].noshadow)); G.sort((p, q) => dz(q) - dz(p)); if (cam.z > -18 && K[4] > -24) G.forEach(([k, p, o]) => person(k, def(p), o));
  if (t > 11.5 && t < 12.6) { brillo(1.0, -.2, -1.5, (t - 11.75) / .4); brillo(1.7, -.25, -1.2, (t - 12.1) / .4); } if (t > 39.8 && t < 41) { brillo(1.4, 1.2, -6.2, (t - 40.0) / .5); brillo(3.9, .5, -6.2, (t - 40.3) / .5); }
  // agua por delante
  if (bano < .1) { chapuzon(t, 28.64, BX + 2.4, .1, -.3, 46, .8); chapuzon(t, 29.55, BX + 1.6, .1, .6, 40, .7); chapuzon(t, 54.45, 2.4, -.2, -2.6, 60, .8); chapuzon(t, 54.62, 3.6, -.2, -2.6, 44, .7); chapuzon(t, 58.95, HX, -.3, HZ, 50, .8); }
  if (bano > .5) { const a = u01(t, 45.0, 45.3); if (a > .1) for (let i = 0; i < 3; i++) chapuzon(t, 45.1 + i * .42, X0, 1.3, -.8, 10, .16); }
  escombros(t, 28.63, BX + 1.8, .2, -.1, 14, .6, ['#ff9ac0', '#f2e2ec', '#8a6ad8']);
  onda(t, 28.63, BX + 2, .5, -.4, 5); onda(t, 39.8, HX, .7, -6, 6); onda(t, 54.45, HX, .2, HZ, 11, .8); onda(t, 58.95, HX, -.2, HZ, 7);
  if (n > .05 && bano < .1) { salpica(t, n * (cx < 20 ? 1 : .8), cx); aguacero(t, n); viento(t, .7 * n, 10); lente(t, n * u01(t, 20.4, 21.2) * (1 - u01(t, 55.4, 56.2)), 20); }
  if (t < 5.9 && t > 4.7) confeti(t, u01(t, 4.7, 5)); if (t > 57.6 && t < 59.9) confeti(t, 1 - u01(t, 59.5, 59.9));
  if (t > 40.6 && t < 41.3) fundido(1 - abs(t - 40.95) / .28); if (t > 46.3 && t < 47.2) fundido(1.5 - abs(t - 46.68) / .26); if (t > 51.45 && t < 52.3) fundido(1.25 * (1 - abs(t - 51.9) / .36), '#0b2436');
  // golpes de camara
  const pg = (t0, a, d = .3) => t >= t0 && t < t0 + d ? a * (1 - (t - t0) / d) ** 2 : 0; radial(pg(28.63, 1) + pg(54.45, 1.4, .5) + (t > 50.7 && t < 51.7 ? S((t - 50.7) * PI) : 0) + (t > 3.0 && t < 4.3 ? .5 : 0)); cromo(pg(20.2, 1, .25) + pg(28.63, 1) + pg(39.8, .7) + pg(54.45, 1.5, .5) + pg(58.95, .8)); golpe(pg(8.06, .06) + pg(9.31, .07) + pg(18.73, .05) + pg(39.8, .06) + pg(54.45, .10, .4)); };
 const F = 48, k = []; for (let i = 0; i <= 60.25 * F; i++) k.push([i / F, ...TOMAK(i / F)]);
 monta([{ b: 999, draw: escena }], [{ a: 0, k }], [[20.2, .016], [28.63, .04], [30.6, .012], [35.4, .016], [54.45, .06], [58.95, .02]]);
};
