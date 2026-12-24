// utilidades compartidas por las historias
window.COMUN = E => {
 const { D, W, HH, out, lx, S, bump, R, proj, ln, habla, INK, person, def, ob, luz, grade } = E;
 const parp = (t, ...q) => 1.4 * Math.max(0, ...q.map(a => bump(t - a, .002))), boca = (t, v) => ({ mouth: 'open', open: Math.max(.07, habla(t, v)), big: 1.15 });
 const BAJO = { armF: [196, 800], bendF: -.4, armB: [84, 800], bendB: .4 }, PICO = { armF: [262, 470], bendF: 1, armB: [18, 470], bendB: -1 }, FRENTE = { armF: [286, 640], bendF: 1, armB: [84, 800], bendB: .4 };
 const sudor = (t, n = 2) => () => { const P = { front: window.FRENTE_ }; for (let i = 0; i < n; i++) { const k = (t * .8 + i / n) % 1; D.drop(P && P.front ? (i % 2 ? 60 : 246) : (i % 2 ? 44 : 62), (P && P.front ? 430 : i % 2 ? 410 : 380) + 130 * k * k, 11 * (1 - .4 * k), 0); } }, lloro = t => () => { for (const q of [0, .33, .66]) { D.tear(212, 410, t * 1.5 + q, 1.4); D.tear(72, 410, t * 1.5 + q + .2, -1.4); } };
 const pinta = f => { E.vuelca(); out.save(); out.setTransform(1, 0, 0, 1, 0, 0); out.globalAlpha = 1; f(out); out.restore(); };
 const lluvia = (t, a = 1) => pinta(() => { out.lineCap = 'round'; for (let i = 0; i < 230; i++) { const z = R(i) ** 2, k = (t * (2.4 + z) + R(i + 7)) % 1, x = R(i + 30) * (W + 400) - 60 - k * 200, y = k * (HH + 300) - 150; out.strokeStyle = `rgba(215,230,248,${a * (.16 + .3 * z)})`; out.lineWidth = 1 + 3 * z; out.beginPath(); out.moveTo(x, y); out.lineTo(x - 13 * (.6 + z), y + 76 * (.6 + z)); out.stroke(); } });
 const nieve = (t, a = 1) => pinta(() => { for (let i = 0; i < 210; i++) { const z = R(i) ** 1.6, k = (t * (.32 + .3 * z) + R(i + 7)) % 1, x = R(i + 30) * (W + 120) - 60 + 34 * S(t * 2 + i), y = k * (HH + 80) - 40; out.fillStyle = `rgba(255,255,255,${a * (.55 + .4 * z)})`; out.beginPath(); out.arc(x, y, 3 + 10 * z, 0, 7); out.fill(); } });
 // gente en fila mirando a la derecha; pos(k): k=0 protagonista, k>0 delante, k<0 detras
 const pos = (k, dx = .64, dz = .30) => [k * dx, -k * dz];
 return { parp, boca, BAJO, PICO, FRENTE, sudor, lloro, pinta, lluvia, nieve, pos };
};
