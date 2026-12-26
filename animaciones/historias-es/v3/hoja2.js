window.NECESITA = ['castillo', 'cielo:taberna', 'cielo:dia', 'cielo:alba', 'ph:chess_set']; window.SUAVE = 0;
window.HISTORIA = E => { const { def, person, mundo, fondo, monta, put } = E, { orb } = COMUN(E);
 monta([{ b: 99, draw: t => { fondo('#2a0a10', '#2a0a10'); put('ph:chess_set', 0, 1, 0, { sc: t > 2 ? 1 : 1 }); mundo('castillo', {}); if (t < 1) person('king', def({ front: 1 }), { x: -.5, z: .1 }); } }], [orb(0, 1.9, 0, [0, 1.6, 0], 5, 5, 0, 0, 0, 0), orb(2, 2.9, 0, [0, 1.6, -3], 9, 9, 10, 10, 8, 8), orb(3, 99, 0, [0, 1.05, 0], 1.4, 1.4, 20, 20, 20, 20)]); };
