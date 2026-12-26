// prueba de movimientos de camara: zoom out, barrido, giro, grua y golpe
window.SUAVE = .25;
window.BARRIDOS = [[.8, 1.35], [2.15, 2.7], [9.85, 10.15]];
window.NECESITA = ['paris', 'publico', 'hotel', 'torreP', 'parisC0', 'parisC1', 'parisC2', 'parisC3', 'cielo:dia', 'cielo:alba', 'cielo:taberna', 'farola', 'ph:vintage_suitcase', 'ph:painted_wooden_bench', 'ph:vintage_oil_lamp'];
window.HISTORIA = E => {
 const { D, lx, S, def, person, ss, cl, mix, INK, put, mundo, fondo, enP, enS, monta, R } = E, { BAJO, PICO } = COMUN(E);
 const P = (k, p, o = {}) => person(k, def(p), { ...BAJO, ...o }), paris = (t, o = {}) => { fondo('#9cc6e4', '#e8f1f5'); mundo('paris', o); };
 const T = (a, ...k) => ({ a, k });   // k: [t, giro, altura, distancia, x, y, z]
 const caja = (x, y, w, h, c, r, l) => { lx.fillStyle = c; lx.strokeStyle = INK; lx.lineWidth = l; lx.beginPath(); lx.roundRect(x, y, w, h, r); lx.fill(); if (l) lx.stroke(); };
 const papel = (x, y, r, s) => { lx.save(); lx.translate(x, y); lx.rotate(r); lx.scale(s, s); caja(-62, -84, 124, 168, '#fff8e4', 4, 6); lx.font = '900 21px Montserrat'; lx.textAlign = 'center'; lx.fillStyle = '#1f1a18'; lx.fillText('OFFICIAL', 0, -38); lx.fillStyle = 'rgba(40,30,30,.55)'; for (let i = 0; i < 5; i++) lx.fillRect(-46, -22 + i * 14, 92 - 22 * R(i), 5); lx.strokeStyle = lx.fillStyle = '#c8263a'; lx.lineWidth = 7; lx.beginPath(); lx.arc(24, 54, 18, 0, 7); lx.stroke(); lx.beginPath(); lx.arc(24, 54, 8, 0, 7); lx.fill(); lx.restore(); };
 const calle = t => { paris(t, { amanece: 1, pub: 1 }); P('lustig', { front: 1, cara: t > 1.5 ? 'chulo' : 'feliz', look: [t > 1.9 ? 8 : 0, 0], tilt: 3 * S(t * 3) }, { x: -.42, z: .1, armF: [282, 560], bendF: 1, hold: () => { papel(292, 520, .06, .8); D.fist(284, 566); } }); P('chatarra', { front: 1, cara: t > 2.7 ? 'shock' : 'feliz', look: [-8, 0], dy: -18 * Math.max(0, S((t - 2.7) * 9)) * Math.exp(-3 * Math.max(0, t - 2.7)) }, { x: 2.15, z: .1, ...(t > 2.7 ? PICO : {}) }); };
 const CAMARA = [
  T(0, [0, 0, 0, 1.05, -.05, 1.38, 0], [.85, 3, 0, .9, -.04, 1.38, 0]), T(.85, [.85, 3, 0, .9, -.04, 1.38, 0], [1.3, -2, -2, 4.3, -.1, 1.65, 0]), T(1.3, [1.3, -2, -2, 4.3, -.1, 1.65, 0], [2.2, 1, -2, 4.0, -.08, 1.65, 0]),
  T(2.2, [2.2, 1, -2, 4.0, -.08, 1.65, 0], [2.65, 2, -1, 3.4, 2.12, 1.62, 0]), T(2.65, [2.65, 2, -1, 3.4, 2.12, 1.62, 0], [3.9, -1, -1, 2.9, 2.15, 1.65, 0]),
  T(3.9, [3.9, -34, 9, 3.5, 0, 1.25, .1], [5.2, 4, 7, 3.3, 0, 1.25, .1], [6.0, 26, 5, 3.0, 0, 1.25, .1], [6.9, 32, 1, 1.5, 0, 1.45, .1]),
  T(6.9, [6.9, 5, 1, 4.0, .1, 1.5, 0], [7.5, 4, 0, 4.1, .1, 1.7, 0], [8.5, 0, 16, 5.6, 0, 3.0, -3], [9.5, -3, 18, 6.0, 0, 3.3, -3.4]),
  T(9.5, [9.5, -3, 0, 4.4, 0, 1.6, 0], [9.88, -2, 0, 4.2, 0, 1.6, 0]), T(9.88, [9.88, -2, 0, 4.2, 0, 1.6, 0], [10.12, 2, 0, 1.9, 0, 1.68, 0]), T(10.12, [10.12, 2, 0, 1.9, 0, 1.68, 0], [11, 3, 0, 1.7, 0, 1.68, 0])];
 monta([
  { b: 3.9, draw: calle },
  { b: 6.9, draw: t => { put('mesaC', 0, 0, .1, { sc: 1.05 }); put('torreP', .02, .82, .1, { sc: .085, ry: .3 }); fondo('#2a0a10', '#2a0a10'); mundo('hotel', {}); } },
  { b: 9.5, draw: t => { paris(t, { pub: 1 }); P('lustig', { front: 1, cara: 'orgullo', look: [0, -6] }, { x: .25, z: .1 }); enP(-.42, .2, 1.5, () => { lx.filter = 'blur(14px)'; caja(40, 380, 210, 1500, '#b3263a', 10, 9); caja(66, 410, 158, 1500, '#c8343f', 8, 0); lx.fillStyle = '#f0c050'; lx.fillRect(20, 360, 250, 26); lx.filter = 'none'; }, { bw: 0 }); } },
  { b: 99, draw: t => { paris(t, { amanece: 1, pub: 1 }); const k = t > 9.9; P('chatarra', { front: 1, cara: k ? 'panico' : 'sinhabla', look: [0, 0], tilt: k ? 2.5 * S(t * 30) : 0 }, { x: 0, z: .1, ...(k ? PICO : {}) }); if (t > 10) enS(() => { lx.strokeStyle = 'rgba(255,255,255,.8)'; lx.lineCap = 'round'; const n = Math.floor(t * 12); for (let i = 0; i < 26; i++) { const a = i / 26 * 6.283 + R(i + n) * .2, r = 760 + 160 * R(i * 3 + n), c = Math.cos(a), s = S(a); lx.lineWidth = 3 + 7 * R(i + 2 * n); lx.beginPath(); lx.moveTo(540 + c * r * .72, 860 + s * r); lx.lineTo(540 + c * 1300, 860 + s * 1500); lx.stroke(); } }, { bw: 0 }); } },
 ], CAMARA, [[10.1, .010]]);
};
