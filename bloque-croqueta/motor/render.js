// node render.js ep01.js carpeta_trabajo salida.mp4        -> vídeo
// node render.js ep01.js carpeta_trabajo hoja.png 1,4.5,9  -> hoja de fotogramas para revisar
const { chromium } = require('playwright'), { spawn, execFileSync } = require('child_process'), fs = require('fs'), path = require('path');
const [ep, W, out, marcas] = process.argv.slice(2), FPS = 30; let TOTAL;
(async () => {
  const br = await chromium.launch();
  const pag = async () => { const p = await br.newPage(); p.on('pageerror', e => { console.error(e); process.exit(1); }); await p.goto('file://' + path.resolve(__dirname, 'pagina.html')); await p.addScriptTag({ path: path.resolve(__dirname, ep) }); TOTAL = await p.evaluate(async () => { await document.fonts.load('80px Bangers'); return TOTAL; }); return p; };
  const jpg = async (p, t) => Buffer.from((await p.evaluate(t => cuadro(t), t)).split(',')[1], 'base64');
  if (marcas) {
    const p = await pag(), ts = marcas.split(','); for (let i = 0; i < ts.length; i++) fs.writeFileSync(`${W}/h${String(i).padStart(2, '0')}.jpg`, await jpg(p, +ts[i]));
    execFileSync('ffmpeg', ['-nostdin', '-v', 'error', '-y', '-i', `${W}/h%02d.jpg`, '-frames:v', '1', '-vf', `trim=end_frame=${ts.length},scale=432:-1,tile=${Math.min(5, ts.length)}x${Math.ceil(ts.length / 5)}`, out]);
  } else {
    const pp = await Promise.all([1, 2, 3, 4].map(pag)), N = Math.floor(TOTAL * FPS), K = 4, seg = [];
    await Promise.all([...Array(K)].map(async (_, k) => {
      const p = pp[k], f = `${W}/s${k}.mp4`; seg[k] = f;
      const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', FPS, '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-vf', 'scale=out_range=tv:out_color_matrix=bt709,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-threads', '1', f], { stdio: ['pipe', 'inherit', 'inherit'] });
      for (let i = Math.floor(N * k / K); i < Math.floor(N * (k + 1) / K); i++) if (!ff.stdin.write(await jpg(p, i / FPS))) await new Promise(r => ff.stdin.once('drain', r));
      ff.stdin.end(); await new Promise((r, x) => ff.on('close', c => c ? x(c) : r()));
    }));
    fs.writeFileSync(W + '/l.txt', seg.map(s => `file '${path.resolve(s)}'`).join('\n'));
    execFileSync('ffmpeg', ['-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', W + '/l.txt', '-i', W + '/mezcla.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out]);
  }
  await br.close();
})();
