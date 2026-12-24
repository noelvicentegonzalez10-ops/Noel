// utilidades compartidas por las historias
window.COMUN = E => {
 const { D, W, HH, out, lx, S, bump, mix, R, proj, ln, habla, INK, person, def, ob, luz, grade, enP } = E;
 const parp = (t, ...q) => 1.4 * Math.max(0, ...q.map(a => bump(t - a, .002))), boca = (t, v) => ({ mouth: 'open', open: Math.max(.07, habla(t, v)), big: 1.15 });
 const BAJO = { armF: [196, 800], bendF: -.4, armB: [84, 800], bendB: .4 }, PICO = { armF: [262, 470], bendF: 1, armB: [18, 470], bendB: -1 }, FRENTE = { armF: [286, 640], bendF: 1, armB: [84, 800], bendB: .4 };
 const sudor = () => null, lloro = () => null;
 const pinta = f => { E.vuelca(); out.save(); out.setTransform(1, 0, 0, 1, 0, 0); out.globalAlpha = 1; f(out); out.restore(); };
 const lluvia = (t, a = 1) => pinta(() => { out.lineCap = 'round'; for (let i = 0; i < 230; i++) { const z = R(i) ** 2, k = (t * (2.4 + z) + R(i + 7)) % 1, x = R(i + 30) * (W + 400) - 60 - k * 200, y = k * (HH + 300) - 150; out.strokeStyle = `rgba(215,230,248,${a * (.16 + .3 * z)})`; out.lineWidth = 1 + 3 * z; out.beginPath(); out.moveTo(x, y); out.lineTo(x - 13 * (.6 + z), y + 76 * (.6 + z)); out.stroke(); } });
 const nieve = (t, a = 1) => pinta(() => { for (let i = 0; i < 210; i++) { const z = R(i) ** 1.6, k = (t * (.32 + .3 * z) + R(i + 7)) % 1, x = R(i + 30) * (W + 120) - 60 + 34 * S(t * 2 + i), y = k * (HH + 80) - 40; out.fillStyle = `rgba(255,255,255,${a * (.55 + .4 * z)})`; out.beginPath(); out.arc(x, y, 3 + 10 * z, 0, 7); out.fill(); } });
 // gente en fila mirando a la derecha; pos(k): k=0 protagonista, k>0 delante, k<0 detras
 const pos = (k, dx = .64, dz = .30) => [k * dx, -k * dz];
 // camara: tramo en orbita de a hasta b
 const orb = (a, b, w, [x, y, z = 0], d0, d1, g0, g1, h0 = 0, h1 = 0) => { const m = a + (b - a) * .45, K = [[a, g0, h0, d0, x, y, z], [m, mix(g0, g1, .55), mix(h0, h1, .5), mix(d0, d1, .6), x, y, z], [b, g1, h1, d1, x, y, z]]; return { a, ...(w ? { w } : {}), k: K }; };
 // mesa por delante de los personajes, con cosas encima: [modelo, x, y, escala]
 const mesaD = (x, z, L = [], s = 1, y = .72) => enP(x, 0, z, () => { ob('mesaO', 140, 1065 - 400 * y, { sc: s, rx: .22, cache: 1 }); ob('mantel', 140, 1055 - 400 * y, { sc: s, rx: .22, cache: 1 }); for (const [n, a, b, c = 1, o = {}] of L) ob(n, 140 + 400 * a, 1050 - 400 * (y + b), { sc: c, rx: .2, cache: 1, ...o }); }, { bw: 0 });
 const cora = (t, x, y, z, s = 1) => enP(x, y + .05 * S(t * 4), z, () => ob('corazon', 140, 1030, { sc: s * (1.0 + .13 * Math.abs(S(t * 6))), rx: .05, ry: .6 * S(t * 2.6) }), { bw: 0 });
 const estr = (x, y, r, rot, i = 0) => ob('estrella', x, y, { sc: r / 30, rot: rot * 57, rx: .1, ry: .5 * S(rot * 2 + i) }), zz = (t, x, y, z) => enP(x, y, z, () => { for (let i = 0; i < 3; i++) { const k = (t * .4 + i / 3) % 1; ob('zeta', 140 + 90 * k + 14 * S(k * 9), 1040 - 210 * k, { sc: .35 + .75 * k, rot: 14 * S(k * 7), rx: .1, ry: .3 * S(t + i), a: Math.min(1, 5 * k, 5 * (1 - k)) }); } }, { bw: 0 });
 const colch = (x, y, z, w, h) => enP(x, y, z, () => ob('colcha', 170, 960, { sx: w / 270, sy: h / 92, rx: .16, ry: -.06, cache: 1 }), { bw: 0 });
 const vapor = (t, x, y, n = 4, s = 1) => { for (let i = 0; i < n; i++) { const k = (t * .7 + i / n) % 1; ob('humo', x + 14 * S(i * 3 + t * 3), y - 150 * k * s, { v: i, sc: s * (.15 + .28 * k), a: .7 * (1 - k) }); } };
 const conf = (t, a = 1) => pinta(() => { for (let i = 0; i < 60; i++) { const k = (t * .55 + R(i)) % 1; out.save(); out.globalAlpha = a; out.translate(R(i + 5) * W + 40 * S(t * 3 + i), k * HH); out.rotate(t * 4 + i); out.fillStyle = ['#ffd84a', '#ff7f9f', '#8fe3ff', '#fff'][i % 4]; out.fillRect(-9, -5, 18, 10); out.restore(); } });
 return { orb, mesaD, cora, estr, zz, colch, vapor, conf, parp, boca, BAJO, PICO, FRENTE, sudor, lloro, pinta, lluvia, nieve, pos };
};
