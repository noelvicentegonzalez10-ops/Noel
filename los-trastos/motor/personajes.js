// Personajes y utilería de Los Trastos (canvas 2D). Lienzo lógico 1080x1920.
const TAU = Math.PI * 2, INK = '#1d1a2b';
let g;                                   // contexto actual
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = k => { k = clamp(k); return k * k * (3 - 2 * k); };
const back = k => { k = clamp(k); const c = 1.9; return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2; };
const rnd = i => { const x = Math.sin(i * 127.1 + 3.7) * 43758.5453; return x - Math.floor(x); };
const en = (x, y, s, r, f) => { g.save(); g.translate(x, y); g.rotate(r || 0); if (Array.isArray(s)) g.scale(s[0], s[1]); else g.scale(s, s); f(); g.restore(); };
function pinta(fill, lw = 9, stroke = INK) { if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.lineJoin = g.lineCap = 'round'; g.stroke(); } }
const circ = (x, y, r, fill, lw) => { g.beginPath(); g.arc(x, y, r, 0, TAU); pinta(fill, lw); };
const elip = (x, y, a, b, fill, lw, rot = 0) => { g.beginPath(); g.ellipse(x, y, Math.max(a, .1), Math.max(b, .1), rot, 0, TAU); pinta(fill, lw); };
const caja = (x, y, w, h, r, fill, lw) => { g.beginPath(); g.roundRect(x, y, w, h, r); pinta(fill, lw); };
const linea = (pts, lw, col = INK) => { g.beginPath(); pts.forEach((p, i) => i ? (p.length > 2 ? g.quadraticCurveTo(...p) : g.lineTo(...p)) : g.moveTo(...p)); g.lineWidth = lw; g.strokeStyle = col; g.lineCap = g.lineJoin = 'round'; g.stroke(); };
const parpadeo = (t, s = 0) => { const p = (t + s) % 2.9; return p < .14 ? Math.sin(p / .14 * Math.PI) : 0; };

function ojo(x, y, r, o) {               // o: look[x,y], parpado 0..1, color, ceja[ang,alto]
  g.save(); elip(x, y, r, r * 1.08, '#fff', 0);
  g.save(); g.beginPath(); g.ellipse(x, y, r, r * 1.08, 0, 0, TAU); g.clip();
  const px = x + (o.look?.[0] || 0) * r * .45, py = y + (o.look?.[1] || 0) * r * .45, pr = r * (o.pupila || .46);
  circ(px, py, pr, INK, 0); circ(px - pr * .3, py - pr * .35, pr * .33, '#fff', 0);
  const l = clamp(o.parpado || 0);
  if (l > 0) { g.beginPath(); g.rect(x - r * 1.3, y - r * 1.4, r * 2.6, r * 1.4 + (l * 2 - 1) * r * 1.12 + (l >= .99 ? r : 0)); pinta(o.color, 7); }
  g.restore(); g.beginPath(); g.ellipse(x, y, r, r * 1.08, 0, 0, TAU); pinta(null, 8); g.restore();
  if (o.ceja) en(x, y - r * 1.45 - o.ceja[1], 1, o.ceja[0], () => linea([[-r * .8, 0], [0, -r * .22, r * .8, 0]], 15));
}
function boca(x, y, w, ab, tipo = 'normal') {   // ab: apertura 0..1
  if (ab < .1) { const c = tipo === 'triste' ? -w * .32 : tipo === 'plana' ? 0 : w * .32; linea([[x - w * .5, y], [x, y + c, x + w * .5, y]], 9); return; }
  const h = 14 + ab * w * .72;
  const contorno = () => { g.beginPath();
  if (tipo === 'triste') { g.moveTo(x - w * .5, y + h * .6); g.quadraticCurveTo(x, y - h * .75, x + w * .5, y + h * .6); g.quadraticCurveTo(x, y + h * .75, x - w * .5, y + h * .6); }
  else { g.moveTo(x - w * .5, y - h * .15); g.quadraticCurveTo(x, y - h * .4, x + w * .5, y - h * .15); g.quadraticCurveTo(x + w * .42, y + h * .95, x, y + h * .95); g.quadraticCurveTo(x - w * .42, y + h * .95, x - w * .5, y - h * .15); }
  g.closePath(); };
  g.save(); contorno(); g.fillStyle = '#6b1530'; g.fill(); g.save(); g.clip();
  elip(x, y + h * .95, w * .34, h * .42, '#ff7d86', 0); g.restore(); contorno(); pinta(null, 9); g.restore();
}
function brazo(x0, y0, x1, y1, col, codo = 40) {
  const mx = (x0 + x1) / 2 + (y1 - y0) * .15, my = (y0 + y1) / 2 + codo;
  linea([[x0, y0], [mx, my, x1, y1]], 36); linea([[x0, y0], [mx, my, x1, y1]], 19, col); circ(x1, y1, 25, col, 8);
}
// Calcetín. Origen: suelo, bajo el talón. ~450 de alto
function calcetin(x, y, s, o = {}) {
  const col = o.color || '#ffc02e', ray = o.raya || '#e8432e', q = o.squash || 0;
  if (!o.sinSombra) en(x, y, s, 0, () => elip(40, 4, 190, 24, 'rgba(15,10,40,.28)', 0));
  en(x, y, [s * (o.flip ? -1 : 1) * (1 + q * .5), s * (1 - q)], o.rot || 0, () => {
    g.transform(1, 0, -(o.lean || 0), 1, 0, 0);
    if (o.manoAtras) brazo(-60, -190, ...o.manoAtras, col);
    const cuerpo = () => { g.beginPath(); g.moveTo(-80, -410); g.lineTo(-82, -80); g.quadraticCurveTo(-82, 0, 0, 0); g.lineTo(150, 0); g.quadraticCurveTo(232, 0, 232, -68); g.quadraticCurveTo(230, -138, 150, -140); g.quadraticCurveTo(80, -145, 82, -210); g.lineTo(84, -410); g.closePath(); };
    cuerpo(); g.fillStyle = col; g.fill(); g.save(); g.clip();
    g.fillStyle = ray; g.fillRect(-120, -178, 260, 26); g.fillRect(-120, -138, 230, 26);
    elip(232, -60, 74, 100, ray, 0); elip(-84, -6, 74, 66, ray, 0);
    g.fillStyle = 'rgba(20,0,50,.13)'; g.fillRect(-120, -420, 62, 440); g.fillRect(-120, -20, 400, 30);
    g.restore(); cuerpo(); pinta(null, 10);
    caja(-96, -464, 194, 74, 24, ray, 10);
    for (let i = -2; i <= 2; i++) linea([[i * 34, -448], [i * 34, -408]], 6, 'rgba(29,26,43,.4)');
    const px = o.parpado || 0, L = o.look || [.3, 0];
    ojo(-26, -312, 45, { look: L, parpado: px, color: col, ceja: o.cejas && [o.cejas[0], o.cejas[1]], pupila: o.pupila });
    ojo(56, -312, 45, { look: L, parpado: px, color: col, ceja: o.cejas && [-o.cejas[0], o.cejas[1]], pupila: o.pupila });
    boca(18, -232, 74, o.boca || 0, o.gesto);
    if (o.lagrimas != null) for (let i = 0; i < 6; i++) { const k = (o.lagrimas * 1.5 + i / 6) % 1, d = i % 2 ? 1 : -1; en(15 + d * (66 + k * 110), -300 - Math.sin(k * 2.6) * 60 + k * k * 190, 1 - k * .4, d * -.4, () => elip(0, 0, 11, 17, '#7fdcff', 5)); }
    if (o.gafas > 0) en(16, lerp(-620, -314, back(o.gafas)), 1, lerp(-.6, 0, ease(o.gafas)), () => { linea([[-100, -12], [100, -12]], 12); for (const d of [-44, 44]) { g.beginPath(); g.roundRect(d - 41, -26, 82, 58, [8, 8, 30, 30]); pinta('#2a2350', 9); linea([[d - 20, 14], [d, -12]], 8, '#8f86e8'); } });
    if (o.gotaSudor) elip(-60, -350 + (o.gotaSudor % 1) * 60, 9, 15, '#7fdcff', 5);
    if (o.manoDelante) brazo(70, -190, ...o.manoDelante, col);
    if (o.extra) o.extra();
  });
}
// Lavadora mafiosa. Origen: suelo, centro. 600x760
function lavadora(x, y, s, o = {}) {
  en(x, y, s, 0, () => {
    elip(0, 6, 350, 34, 'rgba(10,5,30,.35)', 0);
    g.translate((o.temblor || 0) * 7, 0); g.scale(1 + (o.squash || 0) * .4, 1 - (o.squash || 0));
    caja(-250, -26, 70, 30, 8, '#3a3650', 9); caja(180, -26, 70, 30, 8, '#3a3650', 9);
    caja(-300, -760, 600, 740, 46, '#efe6d6', 13);
    g.save(); g.beginPath(); g.roundRect(-300, -760, 600, 740, 46); g.clip(); g.fillStyle = 'rgba(60,30,90,.14)'; g.fillRect(-300, -760, 56, 760); g.fillRect(-300, -70, 600, 60);
    g.fillStyle = '#d9583f'; g.fillRect(-300, -760, 600, 104); g.restore();
    linea([[-296, -656], [296, -656]], 9); caja(-300, -760, 600, 740, 46, null, 13);
    caja(-262, -734, 190, 54, 12, '#f8f1e4', 8); linea([[-200, -707], [-134, -707]], 8);
    circ(10, -708, 26, '#f8f1e4', 8); en(10, -708, 1, (o.mando || 0), () => linea([[0, 0], [0, -17]], 8));
    for (let i = 0; i < 3; i++) circ(100 + i * 56, -708, 13, i === (Math.floor((o.t || 0) * 3) % 3) ? '#ffe14d' : '#8d3427', 6);
    const L = o.look || [0, 0];
    ojo(-88, -566, 62, { look: L, parpado: Math.max(o.parpado ?? .42, o.guino || 0), color: '#d8ccb8', ceja: [o.ceja ?? .16, 2] });
    ojo(88, -566, 62, { look: L, parpado: o.parpado ?? .42, color: '#d8ccb8', ceja: [-(o.ceja ?? .16), 2] });
    // tambor
    const cy = -270; circ(0, cy, 214, '#b9c3cf', 12); circ(0, cy, 172, '#173a52', 10);
    g.save(); g.beginPath(); g.arc(0, cy, 166, 0, TAU); g.clip();
    if (o.puerta > 0) { const gr = g.createRadialGradient(0, cy, 10, 0, cy, 170); gr.addColorStop(0, '#fff'); gr.addColorStop(.35, '#b9f3ff'); gr.addColorStop(1, '#5a3fd0'); g.fillStyle = gr; g.fillRect(-180, cy - 180, 360, 360); espiral(0, cy, 210, (o.t || 0) * 7, 'rgba(255,255,255,.55)'); }
    else {
      g.fillStyle = '#2f9fc4'; g.beginPath(); g.moveTo(-190, cy + 200); for (let i = -190; i <= 190; i += 10) g.lineTo(i, cy + 62 + Math.sin(i * .035 + (o.t || 0) * 5) * 12); g.lineTo(190, cy + 200); g.fill();
      for (let i = 0; i < 9; i++) circ(-130 + i * 33, cy + 72 + Math.sin(i * 2 + (o.t || 0) * 4) * 12, 14 + rnd(i) * 12, 'rgba(255,255,255,.75)', 0);
      boca(0, cy - 10, 190, o.boca || 0, o.gesto || 'plana');
    }
    g.restore();
    if (!(o.puerta > 0)) { g.beginPath(); g.arc(0, cy, 142, 3.5, 4.3); pinta(null, 13, 'rgba(255,255,255,.5)'); }
    if (o.puerta > 0) en(-205, cy, [lerp(1, -.42, ease(o.puerta)), 1], 0, () => { g.beginPath(); g.arc(205, 0, 205, 0, TAU); pinta('rgba(150,220,240,.35)', 12); circ(205, 0, 160, 'rgba(180,235,255,.35)', 9); });
    else caja(178, cy - 34, 34, 68, 12, '#efe6d6', 8);
  });
}
function espiral(x, y, R, a, col, brazos = 5) { g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = col; for (let b = 0; b < brazos; b++) { g.beginPath(); for (let i = 0; i <= 24; i++) { const r = R * i / 24, th = b / brazos * TAU + i * .13; g.lineTo(r * Math.cos(th), r * Math.sin(th)); } for (let i = 24; i >= 0; i--) { const r = R * i / 24, th = (b + .5) / brazos * TAU + i * .13; g.lineTo(r * Math.cos(th), r * Math.sin(th)); } g.fill(); } g.restore(); }
