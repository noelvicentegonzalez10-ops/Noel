window.CINE = 1; window.SUAVE = 0;
window.NECESITA = ['palacio', 'dentro', 'ajedrez', 'cielo:taberna', 'ph:marble_bust_01', 'ph:horse_statue_01'];
window.HISTORIA = E => {
 const { D, lx, S, def, person, ss, cl, mix, back, INK, put, mundo, fondo, enP, enS, monta, R } = E, { BAJO, PICO } = COMUN(E), PI = Math.PI;
 const sala = (o = {}) => { window.LUZP = { a: .36, b: .13, fria: '30,12,64', cal: '255,176,90' }; fondo('#1a1024', '#1a1024'); mundo('palacio', o); };
 const P = (k, p, o = {}) => person(k, def(p), { ...BAJO, ...o });
 // maquina completa. m = [x,z], pi/pd = apertura de puertas, mano = [hombro, codo], gi = giro de la cabeza
 const PZS = [['B', 'r', 0, 0], ['B', 'n', 2, 0], ['B', 'k', 4, 0], ['B', 'p', 1, 1], ['B', 'p', 3, 2], ['B', 'p', 5, 1], ['B', 'p', 6, 1], ['N', 'r', 7, 7], ['N', 'k', 3, 7], ['N', 'n', 5, 5], ['N', 'p', 0, 6], ['N', 'p', 2, 5], ['N', 'p', 4, 4], ['N', 'p', 6, 6]];
 const maquina = (t, { x = 0, z = 0, pi = 0, pd = 0, br = [1.15, -.9], bi = [1.25, -1.0], gi = 0, cab = 0, vuela = -1, pzs = PZS } = {}) => {
  put('mueble', x, 0, z); put('puertaI', x - .585, .54, z + .36, { ry: -pi }); put('puertaD', x + .585, .54, z + .36, { ry: pd });
  if (pi + pd > .05) for (const [n, a, b, c, s] of [[0, -.46, .52, .10, 1], [1, -.29, .60, .14, -1.45], [2, -.40, .34, 0, .7], [2, .02, .50, -.05, .8], [0, .27, .62, .08, -1.1], [1, .45, .47, .12, 1.6], [0, .18, .36, .15, -1.1], [2, .42, .60, -.12, .6]]) put('rueda' + n, x + a, b, z + c, { rot: t * 60 * s });
  put('automata', x, .80, z - .50); put('cabezaA', x, 1.44, z - .48, { ry: gi, rx: cab });
  for (const [s, [h, c]] of [[-1, bi], [1, br]]) { const L = .36, hx = x + s * .24, hy = 1.31, hz = z - .46, ax = h, cx = hx + s * .05, cy = hy + L * Math.cos(ax + PI / 2 + .35), cz = hz + L * S(ax + .5); put('brazo1', hx, hy, hz, { rx: PI - (PI / 2 - ax), rot: s * -8 }); const q = PI - (PI / 2 - ax), y2 = hy + L * Math.cos(q), z2 = hz + L * S(q); put('brazo2', hx - s * .0, y2, z2, { rx: q + c, rot: s * 14 }); }
  pzs.forEach(([a, b, i, j], k) => { let X = x - .245 + i * .07, Y = .863, Z = z - .22 + j * .07, r = 0; if (vuela >= 0) { const u = Math.max(0, vuela - .03 * i); X += u * (1.2 + 1.6 * R(k)); Y = Math.max(.02, Y + u * (1.7 + 1.4 * R(k + 9)) - 4.2 * u * u); Z += u * (.5 + .9 * R(k + 4)); r = u * 700 * (R(k + 2) - .3); } put('pz' + a + b, X, Y, Z, { rot: r, sc: 1.15 }); });
 };
 const T = (a, ...k) => ({ a, k });
 const CAMARA = [T(0, [0, 0, 1, 5.2, 0, 1.45, 0], [1, 4, 1, 5.0, 0, 1.45, 0]), T(1, [1, -16, 10, 2.3, .05, 1.2, 0], [2, -10, 9, 2.2, .05, 1.2, 0]), T(2, [2, 14, 5, 3.3, 0, .95, 0], [3, 10, 5, 3.2, 0, .95, 0]), T(3, [3, -6, 2, 4.9, .1, 1.45, 0], [4, -4, 2, 4.7, .1, 1.45, 0]), T(4, [4, 0, 3, 6.2, 0, 1.95, -1.5], [5, 2, 3, 6.0, 0, 1.95, -1.5]), T(5, [5, -3, 2, 4.7, .05, 1.5, -.2], [6, 3, 2, 4.5, .05, 1.5, -.2])];
 monta([
  { b: 1, draw: t => { maquina(t, { z: -.3 }); sala(); P('napoleon', { front: 1, cara: 'sospecha', look: [-6, 0] }, { x: .92, z: .3, flip: -1, armF: [150, 716], bendF: .8 }); P('inventor', { front: 1, cara: 'orgullo' }, { x: -.95, z: .1, armF: [250, 600], bendF: 1 }); } },
  { b: 2, draw: t => { maquina(t, { br: [1.2, -1.1] }); sala(); } },
  { b: 3, draw: t => { maquina(t, { pi: 1.9, pd: 2.0 }); sala(); } },
  { b: 4, draw: t => { maquina(t, { x: -.45, z: -.3, vuela: .28, br: [1.6, -.2], gi: .4 }); sala(); P('napoleon', { front: 1, cara: 'shock', look: [-5, 0], lean: 6 }, { x: .95, z: .3, ...PICO }); } },
  { b: 5, draw: t => { sala(); P('emperatriz', { front: 1, cara: 'aburrido' }, { x: 0, z: -2.6, y: .3 }); P('inventor', { cara: 'feliz', look: [6, -3] }, { x: -.8, z: -.6, armF: [262, 560], bendF: 1 }); } },
  { b: 99, draw: t => { window.LUZP = { a: .5, b: .2, fria: '18,10,58', cal: '255,160,70' }; fondo('#120a18', '#120a18'); mundo('dentro', { iman: 8 }); P('escondido', { front: 1, sit: .9, cara: 'concentra', look: [3, -11], tilt: -4 }, { x: -.12, z: 0, armF: [262, 400], bendF: 1 }); } },
 ], CAMARA, []);
};
