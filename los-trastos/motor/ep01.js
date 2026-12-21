// Episodio 1: cada escena recibe (t local, duración, ayudas)
const PAL = [['#ff7fb0', '#7a2e8f'], ['#5fd0a5', '#1f6f78'], ['#8fb4ff', '#3447b5'], ['#f4f0e6', '#e8432e'], ['#c69bff', '#5b35a8'], ['#ff9a4d', '#8a2f2f'], ['#9be15d', '#2f7d32']];
function lavadero(noche) {
  g.fillStyle = noche ? '#23465a' : '#8fd0cb'; g.fillRect(-300, -300, 1700, 1750);
  g.strokeStyle = noche ? '#1b384a' : '#7abfba'; g.lineWidth = 7;
  for (let y = -300; y < 1450; y += 120) { g.beginPath(); g.moveTo(-300, y); g.lineTo(1400, y); g.stroke(); for (let x = -300 + ((y / 120) & 1 ? 90 : 0); x < 1400; x += 180) { g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + 120); g.stroke(); } }
  g.fillStyle = noche ? '#5a3e55' : '#e9b98a'; g.fillRect(-300, 1450, 1700, 800); g.fillStyle = noche ? '#3f2c44' : '#c98f63'; g.fillRect(-300, 1450, 1700, 22);
}
function balda(noche, x = 90, y = 640) {
  caja(x, y, 420, 30, 8, noche ? '#7d5648' : '#b9774f', 9);
  caja(x + 40, y - 170, 110, 170, 16, noche ? '#3f8f9c' : '#4fb3c4', 9); caja(x + 65, y - 205, 60, 40, 8, '#f3e9d8', 9); circ(x + 95, y - 85, 32, '#ffe14d', 7);
  caja(x + 190, y - 130, 130, 130, 10, noche ? '#b8493c' : '#ef6a4f', 9); linea([[x + 215, y - 80], [x + 295, y - 80]], 10, '#f3e9d8'); linea([[x + 215, y - 50], [x + 270, y - 50]], 10, '#f3e9d8');
}
function vineta(a = .55) { const v = g.createRadialGradient(540, 960, 480, 540, 960, 1250); v.addColorStop(0, 'rgba(10,5,35,0)'); v.addColorStop(1, `rgba(10,5,35,${a})`); g.fillStyle = v; g.fillRect(-100, -100, 1300, 2200); }
function camara(z, x, y, f, r = 0) { g.save(); g.translate(540, 960); g.scale(z, z); g.rotate(r); g.translate(-x, -y); f(); g.restore(); }
const salto = (t, v = 9) => Math.abs(Math.sin(t * v));

const ESCENAS = {
  cesto(t, d, a) {
    const b = a.boca('paco'), ent = back(t / .32);
    camara(1.12 + t * .035, 540, 1010, () => {
      lavadero(true); balda(true, 560, 560);
      // ventana con luna
      caja(110, 330, 300, 360, 20, '#15203f', 14); circ(300, 440, 52, '#fff3c4', 0); linea([[260, 335], [260, 685]], 11); linea([[115, 510], [405, 510]], 11);
      elip(560, 1535, 400, 40, 'rgba(10,5,30,.35)', 0);
      en(560, 1240, 1, 0, () => { elip(0, 0, 330, 70, '#5b3a2c', 12); });
      en(780, 1235, 1, .5 + Math.sin(t * 3) * .02, () => caja(-70, -130, 150, 200, 40, '#8fb4ff', 10)); en(330, 1240, 1, -.4, () => caja(-70, -110, 150, 200, 40, '#ff7fb0', 10));
      g.save(); g.beginPath(); g.rect(-300, -300, 1700, 1800); g.clip();
      calcetin(540, lerp(1900, 1480, ent) - b * 14, 1.32, { sinSombra: 1, boca: b, gesto: 'triste', cejas: [-.42, 4 + b * 14], look: [Math.sin(t * 2) * .2, -.1], parpado: parpadeo(t, 1.5), lagrimas: t, lean: Math.sin(t * 7) * .05, squash: b * .05 });
      g.restore();
      g.beginPath(); g.moveTo(230, 1240); g.quadraticCurveTo(560, 1385, 890, 1240); g.lineTo(840, 1520); g.quadraticCurveTo(560, 1575, 280, 1520); g.closePath(); pinta('#d99a57', 12);
      g.save(); g.clip(); for (let r = 0; r < 4; r++) for (let i = 0; i < 9; i++) caja(215 + i * 80 + (r % 2) * 40, 1330 + r * 58 - 28 * (1 - ((i - 4) / 4.5) ** 2) * -1, 52, 22, 11, '#a86a34', 0); g.restore();
      linea([[230, 1240], [560, 1385, 890, 1240]], 34); linea([[230, 1240], [560, 1385, 890, 1240]], 17, '#f0b670');
      for (const x of [395, 700]) circ(x, 1303, 32, '#ffc02e', 9);
    }); vineta(.5);
  },
  interrogatorio(t, d, a) {
    const bp = a.boca('paco'), bl = a.boca('lavadora'), hL = a.t > a.ini('lavadora', 0) - .12, z = ease((a.t - a.ini('lavadora', 0) + .1) / .35);
    const sw = Math.sin(t * 2.6) * .16 * Math.exp(-t * .18);
    camara(lerp(1.04, 1.12, z), lerp(540, 570, z), lerp(1000, 1040, z), () => {
      lavadero(true); balda(true, 60, 700); g.fillStyle = 'rgba(12,6,40,.5)'; g.fillRect(-300, -300, 1700, 2600);
      en(600, -120, 1, sw, () => { const l = g.createLinearGradient(0, 520, 0, 1750); l.addColorStop(0, 'rgba(255,228,130,.62)'); l.addColorStop(1, 'rgba(255,228,130,.12)'); g.fillStyle = l; g.beginPath(); g.moveTo(-90, 540); g.lineTo(90, 540); g.lineTo(620, 1760); g.lineTo(-620, 1760); g.fill(); });
      lavadora(700, 1590, .98, { t, boca: bl, look: hL ? [-.25, .1] : [-.8, .1], parpado: hL ? .45 : .34 + parpadeo(t) * .6, ceja: hL ? .05 : .2, mando: t, squash: bl * .015 });
      caja(80, 1440, 290, 160, 16, '#8a5a3c', 11); linea([[90, 1495], [360, 1495]], 8); linea([[90, 1548], [360, 1548]], 8);
      const ap = [235 + bp * 24, -250 - bp * 34];
      calcetin(215, 1440 - bp * 16, .92, { boca: bp, gesto: hL ? 'plana' : 'triste', cejas: [.42, hL ? -10 : -4], look: [.85, -.05], parpado: parpadeo(t, .6), lean: hL ? 0 : .12 + bp * .1, manoDelante: hL ? [40, -110] : ap, manoAtras: [-130, -110] });
      en(600, -120, 1, sw, () => { linea([[0, -100], [0, 430]], 12); g.beginPath(); g.moveTo(-44, 425); g.lineTo(44, 425); g.lineTo(130, 540); g.lineTo(-130, 540); g.closePath(); pinta('#d9583f', 12); elip(0, 545, 64, 26, '#fff3b0', 9); });
    }); vineta(.75);
  },
  corcho(t, d, a) {
    const b = a.boca('paco'), z = ease(t / d);
    camara(lerp(1.0, 1.1, z), 540, lerp(930, 970, z), () => {
      g.fillStyle = '#2c3a56'; g.fillRect(-300, -300, 1700, 2600); caja(50, 330, 980, 840, 18, '#7a4b2f', 14); caja(86, 366, 908, 768, 6, '#d8a468', 9);
      for (let i = 0; i < 90; i++) circ(100 + rnd(i) * 880, 380 + rnd(i + 200) * 740, 4 + rnd(i + 9) * 5, 'rgba(120,70,30,.35)', 0);
      const P = [[220, 540], [460, 500], [700, 545], [870, 760], [250, 830], [500, 960], [760, 990]];
      P.forEach((p, i) => { const k = back((t - .08 - i * .08) / .16); if (t < .08 + i * .08) return; en(p[0], p[1], k * 1, (rnd(i + 5) - .5) * .28, () => { caja(-88, -104, 176, 208, 6, '#fbf6ea', 8); caja(-72, -90, 144, 142, 3, i === 5 ? '#ffd9d0' : '#a9c4cf', 6);
        g.save(); g.beginPath(); g.rect(-72, -90, 144, 142); g.clip(); const c = i === 5 ? ['#ffc02e', '#e8432e'] : PAL[i]; calcetin(-14, 72, .33, { color: c[0], raya: c[1], sinSombra: 1, look: [0, 0], boca: 0, gesto: i % 3 ? 'normal' : 'plana', parpado: i % 4 === 2 ? .5 : 0 }); g.restore();
        g.font = '30px Lilita'; g.fillStyle = INK; g.textAlign = 'center'; g.fillText(['ROSITA', 'VERDI', 'AZULÓN', 'BLANCA', 'LILO', 'MANOLO', 'EL KIWI'][i], 0, 88); }); });
      const lk = ease((t - .75) / .5); g.save(); g.beginPath(); g.rect(0, 0, 100 + lk * 900, 1300); g.clip(); linea([[220, 445], [460, 405], [700, 450], [870, 665], [500, 865], [250, 735], [460, 405]], 7, '#e0202f'); linea([[500, 865], [760, 895], [870, 665]], 7, '#e0202f'); g.restore();
      P.forEach((p, i) => { if (t > .08 + i * .08) circ(p[0], p[1] - 95, 13, '#e0202f', 6); });
      if (t > 1.2) { const k = ease((t - 1.2) / .3); g.save(); g.beginPath(); g.ellipse(500, 960, 135, 150, -.1, -1.4, -1.4 + TAU * k); pinta(null, 14, '#e0202f'); g.restore(); }
      calcetin(350, 1690 - b * 20, 1.12, { boca: b, gesto: 'triste', cejas: [.3, 4 + b * 14], look: [t < d * .6 ? .4 : 0, t < d * .6 ? -.7 : 0], pupila: .36, parpado: parpadeo(t, .4), lean: -.05 + Math.sin(t * 6) * .04, manoDelante: [190 + b * 20, -430 - b * 25], manoAtras: [-160, -290 - b * 60] });
    }); vineta(.6);
  },
  puerta(t, d, a) {
    const bl = a.boca('lavadora'), tp = a.fin('lavadora', 0) + .1 - a.e.ini, p = clamp((t - tp) / .45), s = clamp((t - tp - .45) / .85), z = ease(t / tp);
    const tem = p > 0 ? Math.sin(t * 70) : 0;
    camara(lerp(1.02, 1.12, z) + s * s * s * 5, lerp(520, 540, z) + s * 60, lerp(1060, 1110, z) + s * 194, () => {
      lavadero(true); g.fillStyle = 'rgba(12,6,40,.42)'; g.fillRect(-300, -300, 1700, 2600);
      if (p > 0) { g.save(); g.globalAlpha = p * .5; espiral(600, 1300, 1500, t * 2.4, '#8fe9ff', 7); g.restore(); }
      lavadora(600, 1590, 1.06, { t, boca: bl, look: [p > 0 ? 0 : -.45, p > 0 ? .5 : .15], parpado: p > 0 ? .1 : .48 + parpadeo(t) * .4, ceja: p > 0 ? -.1 : .12, puerta: p, temblor: tem });
      const k = s * s, ang = k * 9, R = (1 - k) * 415;
      const x = 600 - Math.cos(ang) * R, y = lerp(1590, 1310, k) + Math.sin(ang) * R * .5;
      calcetin(x, y, .82 * (1 - k * .93), { sinSombra: s > 0, rot: k * 11, boca: p > 0 ? .9 : 0, gesto: p > 0 ? 'triste' : 'plana', cejas: [p > 0 ? -.4 : .1, p * 18], look: [.8, -.2], pupila: p > 0 ? .3 : .46, parpado: p > 0 ? 0 : parpadeo(t, 1), lean: p * .3, manoDelante: p > 0 ? [170, -330] : [60, -110], manoAtras: p > 0 ? [-180, -360] : [-120, -110], gotaSudor: t });
    }); vineta(.6 * (1 - s));
    if (s > .85) { g.fillStyle = `rgba(255,255,255,${(s - .85) / .15})`; g.fillRect(0, 0, 1080, 1920); }
  },
  tunel(t, d) {
    const k = t / d; g.fillStyle = '#4a2fc0'; g.fillRect(0, 0, 1080, 1920);
    espiral(540, 900, 1500, t * 3.2, '#6f55ee', 6); espiral(540, 900, 1000, t * 4.6, '#37b6e9', 6); espiral(540, 900, 480, t * 6.4, '#a5f1ff', 5);
    const c = g.createRadialGradient(540, 900, 10, 540, 900, 260 + k * 200); c.addColorStop(0, '#fff'); c.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = c; g.fillRect(0, 0, 1080, 1920);
    for (let i = 0; i < 26; i++) { const z = (rnd(i) + t * .75) % 1, an = rnd(i + 40) * TAU + t * 1.3, R = 80 + z * z * 1150; circ(540 + Math.cos(an) * R, 900 + Math.sin(an) * R, 8 + z * 60, 'rgba(255,255,255,.28)', 5); }
    for (let i = 0; i < 6; i++) { const z = (i / 6 + t * .6) % 1, an = i * 2.4 + t * 1.6, R = 130 + z * z * 950, q = PAL[i]; calcetin(540 + Math.cos(an) * R, 900 + Math.sin(an) * R, .12 + z * .5, { color: q[0], raya: q[1], sinSombra: 1, rot: t * 4 + i, boca: .8 }); }
    const s = 1.05 * (1 - ease((k - .72) / .28) * .97);
    calcetin(540 + Math.sin(t * 5) * 90 * s, 1130 - 230 * (1 - s) + Math.cos(t * 4) * 50, s, { sinSombra: 1, rot: Math.sin(t * 6) * .7, boca: 1, gesto: 'triste', cejas: [-.4, 22], pupila: .28, look: [Math.cos(t * 14) * .6, Math.sin(t * 14) * .6], manoDelante: [190, -380 + Math.sin(t * 25) * 60], manoAtras: [-190, -380 - Math.sin(t * 25) * 60] });
    if (t < .15 || k > .9) { g.fillStyle = `rgba(255,255,255,${t < .15 ? 1 - t / .15 : (k - .9) / .1})`; g.fillRect(0, 0, 1080, 1920); }
  },
  playa(t, d, a) {
    const bp = a.boca('paco'), bm = a.boca('manolo'), cae = clamp((t - .12) / .42), y0 = 1640, yp = lerp(-300, y0, cae * cae), im = t - .54, sq = im > 0 ? Math.exp(-im * 7) * Math.cos(im * 20) * .34 : -.12;
    const tg = a.fin('manolo', 1) - a.e.ini + .3, gf = clamp((t - tg) / .4), tP = a.ini('paco', 0), tO = a.ini('manolo', 1), cerca = ease((a.t - tP + .15) / .3) - ease((a.t - a.fin('manolo', 1) - .1) / .35);
    const sac = im > 0 && im < .25 ? Math.sin(im * 90) * 14 * (1 - im * 4) : 0;
    camara(1.03 + cerca * .24, 540, 980 + cerca * 170 + sac, () => {
      const c = g.createLinearGradient(0, 0, 0, 1050); c.addColorStop(0, '#2cb5ee'); c.addColorStop(1, '#c9f4f0'); g.fillStyle = c; g.fillRect(-300, -300, 1700, 1400);
      en(850, 330, 1, t * .25, () => { g.fillStyle = 'rgba(255,240,150,.55)'; for (let i = 0; i < 12; i++) { g.rotate(TAU / 12); g.beginPath(); g.moveTo(-26, 130); g.lineTo(26, 130); g.lineTo(0, 215); g.fill(); } }); circ(850, 330, 108, '#ffe14d', 11);
      for (const [x, y, s] of [[160 + t * 14, 330, 1], [560 + t * 9, 520, .7]]) en(x, y, s, 0, () => { g.fillStyle = '#fff'; for (const [q, w, r] of [[-80, 0, 50], [0, -28, 72], [80, 0, 54]]) { g.beginPath(); g.arc(q, w, r, 0, TAU); g.fill(); } g.fillRect(-80, 0, 160, 53); });
      g.fillStyle = '#1690b8'; g.fillRect(-300, 930, 1700, 330); for (let r = 0; r < 4; r++) for (let i = 0; i < 9; i++) linea([[-80 + i * 150 + r * 60 + Math.sin(t * 1.5 + r) * 24, 970 + r * 45], [-50 + i * 150 + r * 60 + Math.sin(t * 1.5 + r) * 24, 958 + r * 45, -20 + i * 150 + r * 60 + Math.sin(t * 1.5 + r) * 24, 970 + r * 45]], 8, '#7fe0ee');
      const o = Math.sin(t * 2) * 18; g.beginPath(); g.moveTo(-300, 1140 + o); for (let x = -300; x <= 1400; x += 40) g.lineTo(x, 1140 + o + Math.sin(x * .02) * 14); g.lineTo(1400, 2300); g.lineTo(-300, 2300); g.fillStyle = '#fff'; g.fill();
      g.beginPath(); g.moveTo(-300, 1165 + o); for (let x = -300; x <= 1400; x += 40) g.lineTo(x, 1165 + o + Math.sin(x * .02) * 14); g.lineTo(1400, 2300); g.lineTo(-300, 2300); g.fillStyle = '#ffdf9c'; g.fill();
      for (let i = 0; i < 60; i++) circ(rnd(i) * 1080, 1220 + rnd(i + 77) * 760, 5, 'rgba(200,140,60,.4)', 0);
      // palmera
      linea([[70, 1300], [10, 960, 120, 690]], 74); linea([[70, 1300], [10, 960, 120, 690]], 54, '#a8693c');
      for (let i = 0; i < 6; i++) en(120, 690, 1, -2.9 + i * .56 + Math.sin(t * 1.6 + i) * .05, () => { g.beginPath(); g.moveTo(0, 0); g.quadraticCurveTo(150, -100, 330, 40); g.quadraticCurveTo(150, 10, 0, 0); pinta(i % 2 ? '#2fae62' : '#239250', 9); });
      circ(105, 725, 27, '#6b3f27', 8); circ(155, 735, 27, '#6b3f27', 8);
      // tendedero de vecinos bailando
      [[355, 1235, 0], [520, 1250, 2], [690, 1235, 3], [860, 1250, 4]].forEach(([x, y, i]) => { const j = salto(t + i * .13, 6.2); calcetin(x, y - j * 34, .4, { color: PAL[i][0], raya: PAL[i][1], boca: .5, look: [0, 0], gafas: i % 2 ? 1 : 0, lean: Math.sin(t * 6.2 + i) * .13, manoDelante: [180, -380], manoAtras: [-170, -370], flip: i > 2, squash: (1 - j) * .1 }); });
      // sombrilla y toalla
      g.beginPath(); g.moveTo(520, 1600); g.lineTo(1030, 1600); g.lineTo(1090, 1735); g.lineTo(480, 1735); g.closePath(); pinta('#ff6f91', 10); for (let i = 0; i < 4; i++) linea([[600 + i * 125, 1606], [580 + i * 145, 1729]], 20, '#fff');
      calcetin(790, 1660 - bm * 12, 1.0, { flip: 1, boca: bm || (gf > .5 ? .5 : 0), gafas: 1, look: [0, 0], lean: .06 + Math.sin(t * 3) * .04, manoAtras: [-155, a.t < tP ? -400 + Math.sin(t * 12) * 40 : -250], manoDelante: [165, -215], extra: () => en(195, -235, 1, .1, () => { linea([[12, -30], [40, -110]], 11, '#ff4d6d'); g.beginPath(); g.arc(0, 0, 52, 0, Math.PI); g.closePath(); pinta('#7a4a2e', 9); elip(0, 0, 52, 15, '#fffaf0', 8); en(-32, -14, .5, -.4, () => { g.beginPath(); g.moveTo(-60, 0); g.quadraticCurveTo(0, -70, 60, 0); g.closePath(); pinta('#ffe14d', 10); }); }) });
      calcetin(265, yp - bp * 14 - (gf >= 1 ? salto(t - tg, 9) * 42 : 0), 1.0, { sinSombra: cae < 1, squash: sq, boca: cae < 1 ? 1 : gf > .3 ? .75 : im < .5 ? .3 : bp, gesto: cae < 1 ? 'triste' : 'normal', cejas: gf > 0 ? null : [-.15, 14 + bp * 14], look: a.t > tP - .1 ? [.8, 0] : [Math.sin(t * 5) * .7, -.1], pupila: im < .6 ? .3 : .52, parpado: gf > 0 ? 0 : parpadeo(t, .9), gafas: gf, lean: gf > 0 ? Math.sin(t * 9) * .1 : .06, manoDelante: gf > .2 ? [170, -390] : cae < 1 ? [180, -400] : [110, -120], manoAtras: gf > .2 ? [-160, -390] : cae < 1 ? [-180, -400] : [-130, -120] });
      if (im > 0 && im < .6) for (let i = 0; i < 12; i++) { const an = Math.PI * (1 + i / 11), r = im * 620; circ(290 + Math.cos(an) * r, 1640 + Math.sin(an) * r * .6 + im * im * 700, 17 * (1 - im), '#f1c272', 6); }
    });
    if (t < .18) { g.fillStyle = `rgba(255,255,255,${1 - t / .18})`; g.fillRect(0, 0, 1080, 1920); }
  },
  humano(t, d, a) {
    const bh = a.boca('humano'), bl = a.boca('lavadora'), er = a.fin('lavadora', 0) - a.e.ini + .45, ku = clamp((t - er) / .5), pl = t - er - .45, z = ease((a.t - a.ini('lavadora', 0) + .15) / .35);
    camara(lerp(1.0, 1.24, z), lerp(540, 620, z), lerp(980, 1110, z), () => {
      lavadero(false); balda(false, 90, 560);
      caja(690, 300, 280, 340, 18, '#bdf0ff', 13); circ(880, 400, 44, '#ffe14d', 0); linea([[830, 305], [830, 635]], 10); linea([[695, 470], [965, 470]], 10);
      const hin = ku > 0 && ku < 1 ? Math.sin(ku * Math.PI) : 0;
      lavadora(690, 1590, .98, { t, boca: hin > 0 ? .3 + hin * .6 : bl, gesto: 'plana', look: a.t < a.ini('lavadora', 0) - .1 ? [-.7, -.6] : pl > .1 ? [.85, -.5] : [-.1, 0], parpado: pl > .1 ? .3 : .38 + parpadeo(t, .4) * .5, ceja: pl > .1 ? -.22 : .1, temblor: hin * Math.sin(t * 80), squash: -hin * .05 });
      // piernas del humano (nunca se le ve la cara)
      const pz = Math.max(0, Math.sin(t * 11)) * (bh > .1 ? 22 : 0);
      for (const [x, up] of [[120, pz], [300, 0]]) {
        elip(x + 20, 1660, 120, 22, 'rgba(60,20,40,.25)', 0);
        g.beginPath(); g.moveTo(x - 62, 1210); g.lineTo(x - 44, 1560 - up); g.quadraticCurveTo(x - 66, 1660 - up, x, 1660 - up); g.lineTo(x + 105, 1660 - up); g.quadraticCurveTo(x + 150, 1655 - up, x + 130, 1610 - up); g.quadraticCurveTo(x + 60, 1590 - up, x + 48, 1540 - up); g.lineTo(x + 66, 1210); g.closePath(); pinta('#e9a77f', 12);
        for (let i = 0; i < 3; i++) linea([[x + 78 + i * 20, 1634 - up], [x + 84 + i * 20, 1650 - up]], 7); for (let i = 0; i < 6; i++) linea([[x - 30 + rnd(i) * 60, 1330 + i * 34], [x - 24 + rnd(i) * 60, 1346 + i * 34]], 5, '#8a5238');
        g.beginPath(); g.moveTo(x - 108, 500); g.lineTo(x - 92, 1260); g.quadraticCurveTo(x, 1290, x + 98, 1260); g.lineTo(x + 105, 500); g.closePath(); pinta('#5b6ee0', 12); for (let i = 0; i < 9; i++) circ(x - 60 + (i % 3) * 58, 760 + i * 52, 13, '#ffe14d', 0);
      }
      g.beginPath(); g.moveTo(-60, -300); g.lineTo(-40, 800); g.quadraticCurveTo(210, 850, 455, 800); g.lineTo(480, -300); g.closePath(); pinta('#f2efe6', 12);
      const mv = bh * 26, br = [[430, -120], [610, 380, 480, 700 - mv]], mg = [[430, -120], [490, 60, 512, 270]]; linea(br, 92); linea(br, 68, '#e9a77f'); linea(mg, 150); linea(mg, 126, '#f2efe6'); circ(462, 715 - mv, 52, '#e9a77f', 11); 
      // las gafas de Manolo salen despedidas
      if (pl > 0) { const k = clamp(pl / .55), bo = pl > .55 ? Math.abs(Math.sin((pl - .55) * 9)) * Math.exp(-(pl - .55) * 5) * 90 : 0; en(lerp(690, 500, k), lerp(1320, 1690, k * k) - Math.sin(k * Math.PI) * 160 - bo, 1.15, k * TAU * 2 - .08, () => { linea([[-85, -12], [85, -12]], 12); for (const q of [-44, 44]) { g.beginPath(); g.roundRect(q - 41, -26, 82, 58, [8, 8, 30, 30]); pinta('#2a2350', 9); linea([[q - 20, 14], [q, -12]], 8, '#8f86e8'); } }); }
      if (t > er) for (let i = 0; i < 7; i++) { const k = t - er - .15 - i * .11; if (k > 0) circ(690 + Math.sin(k * 3 + i) * 90 + (rnd(i) - .5) * 160, 1300 - k * 420, 16 + rnd(i + 3) * 26, 'rgba(210,248,255,.7)', 6); }
    }); vineta(.25);
    if (t > er + .75) { const k = back((t - er - .75) / .3); en(540, 400, k, -.03, () => { g.font = '104px Lilita'; g.textAlign = 'center'; for (const [s, y] of [['¿CUÁNTOS HAS', 0], ['PERDIDO TÚ?', 112]]) { g.lineJoin = 'round'; g.lineWidth = 30; g.strokeStyle = INK; g.strokeText(s, 0, y); g.fillStyle = '#ffe14d'; g.fillText(s, 0, y); } }); }
  }
};
