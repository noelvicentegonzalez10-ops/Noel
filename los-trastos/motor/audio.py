"""Voces + música + efectos de un episodio.
uso: python audio.py episodio.json carpeta_trabajo [--voz eleven|piper] [--piper modelo.onnx]
Deja mezcla.wav y tiempos.json (que usa la animación para sincronizar bocas y subtítulos)."""
import argparse, hashlib, json, os, subprocess, urllib.request
import numpy as np
from scipy.io import wavfile
SR = 44100
ap = argparse.ArgumentParser()
ap.add_argument("episodio"); ap.add_argument("trabajo")
ap.add_argument("--voz", default="eleven", choices=["eleven", "piper"]); ap.add_argument("--piper")
A = ap.parse_args(); os.makedirs(A.trabajo, exist_ok=True)
ep = json.load(open(A.episodio, encoding="utf8"))

def a_wav(src, dst, filtro="anull"):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-af", filtro, "-ac", "1", "-ar", str(SR), dst], check=True)

_piper = None
def voz(quien, texto):
    global _piper
    c = ep["voces"][quien]
    h = hashlib.md5(json.dumps([A.voz, c, texto]).encode()).hexdigest()[:12]
    dst = f"{A.trabajo}/voz-{h}.wav"
    if not os.path.exists(dst):
        if A.voz == "eleven":   # la clave la añade el proxy del entorno
            r = urllib.request.Request(
                f"https://api.elevenlabs.io/v1/text-to-speech/{c['eleven']}?output_format=mp3_44100_128",
                json.dumps({"text": texto, "model_id": "eleven_multilingual_v2", "voice_settings":
                    {"stability": c["estabilidad"], "similarity_boost": .75, "style": .5}}).encode(),
                {"Content-Type": "application/json"})
            open(dst + ".mp3", "wb").write(urllib.request.urlopen(r, timeout=60).read())
            a_wav(dst + ".mp3", dst)
        else:
            from piper import PiperVoice, SynthesisConfig
            import wave
            _piper = _piper or PiperVoice.load(A.piper)
            with wave.open(dst + ".raw.wav", "wb") as w:
                _piper.synthesize_wav(texto, w, syn_config=SynthesisConfig(length_scale=c["ritmo"], noise_scale=.7, noise_w_scale=.8))
            k = 2 ** (c["tono"] / 12)
            a_wav(dst + ".raw.wav", dst, f"aresample={SR},asetrate={int(SR*k)},aresample={SR},atempo={1/k**.6:.4f}")
    x = wavfile.read(dst)[1].astype(float) / 32768
    on = np.where(np.abs(x) > .012)[0]; x = x[max(0, on[0]-600):on[-1]+2500]
    return x / np.sqrt(np.mean(x[np.abs(x) > .02] ** 2)) * .17

# ---------- línea de tiempo ----------
t = 0.; frases = []; escenas = []; pistas = []
for e in ep["escenas"]:
    ini = t; t += e["antes"]
    for i, (q, txt) in enumerate(e["frases"]):
        if i: t += .22
        x = voz(q, txt); d = len(x) / SR
        n = int(np.ceil(d * 30)) + 1
        env = [float(np.sqrt(np.mean(x[int(k*SR/30):int((k+1)*SR/30)+1] ** 2 + 1e-12))) for k in range(n) if int(k*SR/30) < len(x)]
        m = np.percentile(env, 92)
        frases.append(dict(quien=q, texto=txt, ini=t, fin=t+d, env=[round(min(1, v/m), 3) for v in env], escena=e["id"]))
        pistas.append((t, x)); t += d
    t += e["despues"]
    escenas.append(dict(id=e["id"], ini=ini, fin=t, musica=e["musica"]))
total = t; N = int(total * SR) + SR
vz, mu, fx = np.zeros(N), np.zeros(N), np.zeros(N); rng = np.random.default_rng(3)
def pon(b, s, x, g=1.):
    i = int(s * SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[:max(0, N - i)]; b[i:i+len(x)] += x * g
for s, x in pistas: pon(vz, s, x)

# ---------- instrumentos ----------
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def T(d): return np.arange(int(d * SR)) / SR
def cuerda(m, d=1., brillo=.5):          # Karplus-Strong: ukelele / pizzicato
    from scipy.signal import lfilter
    p = int(SR / hz(m)); n = int(d * SR); x = np.zeros(n); r = rng.uniform(-1, 1, p)
    x[:p] = lfilter([brillo], [1, brillo - 1], r); a = np.zeros(p + 2); a[0] = 1; a[p] = a[p+1] = -.4975
    return lfilter([1], a, x) * np.minimum(1, (n - np.arange(n)) / 2000)
def ruido(d, f0, f1, q=.35):             # barrido de aire
    n = int(d * SR); x = rng.standard_normal(n); y = np.zeros(n); lo = bp = 0.
    f = 2 * np.sin(np.pi * np.geomspace(f0, f1, n) / SR)
    for i in range(n): lo += f[i]*bp; hi = x[i]-lo-q*bp; bp += f[i]*hi; y[i] = bp
    return y / np.max(np.abs(y))
def tono(f0, f1, d, a=.005, r=None):
    tt = T(d); f = np.geomspace(f0, f1, len(tt)); w = np.sin(2*np.pi*np.cumsum(f)/SR)
    return w * np.minimum(1, tt/a) * np.exp(-tt/(r or d/3))
for e in escenas:
    a, b = e["ini"], e["fin"]
    if e["musica"] == "misterio":
        paso = 60 / 126; k = 0; bajo = [45, 48, 52, 51, 50, 48, 47, 44]
        while a + k*paso < b - .1:
            s = a + k*paso; pon(mu, s, cuerda(bajo[k % 8], .6, .35), .5)
            if k % 2: pon(mu, s, rng.standard_normal(1800) * np.exp(-np.arange(1800)/350), .035)
            if k % 8 in (3, 6): pon(mu, s, cuerda(69 + [0, 3][k % 8 == 6], .35), .22); pon(mu, s, cuerda(72 + [0, 3][k % 8 == 6], .35), .18)
            k += 1
    elif e["musica"] == "playa":
        paso = 60 / 118 / 2; ac = [[60,64,67,72],[57,60,64,69],[65,69,72,77],[67,71,74,79]]; k = 0
        while a + .35 + k*paso < b - .05:
            s = a + .35 + k*paso; c = ac[(k // 8) % 4]
            if k % 8 in (0, 2, 3, 5, 6, 7):
                o = c if k % 2 == 0 else c[::-1]
                for j, m in enumerate(o): pon(mu, s + j*.012, cuerda(m, .55, .6), .16)
            if k % 4 == 0: pon(mu, s, cuerda(c[0]-24, .6, .3), .4)
            if k % 2: pon(mu, s, rng.standard_normal(1500) * np.exp(-np.arange(1500)/300), .05)
            k += 1
        d = b - a; ola = ruido(d, 500, 700, 1.2) * (.5 + .5*np.sin(2*np.pi*T(d)/3.2)[:int(d*SR)]); pon(fx, a, ola, .05)
E_ = {e["id"]: e for e in escenas}
F = lambda esc: [f for f in frases if f["escena"] == esc]
if "tunel" in E_:   # efectos del episodio 1
    pon(fx, E_["interrogatorio"]["ini"], tono(170, 45, .5), .5)               # golpe de lámpara
    pon(fx, E_["corcho"]["ini"], ruido(.25, 600, 3000), .15)
    for i in range(5): pon(fx, E_["corcho"]["ini"] + .1 + i*.09, tono(900+90*i, 300, .06), .18)
    p = F("puerta")[-1]["fin"]; pon(fx, p + .1, tono(260, 620, .5, .05, .4), .16); pon(fx, p + .1, ruido(1.4, 200, 1800) * np.linspace(0, 1, int(1.4*SR))**2, .35)
    s = E_["tunel"]["ini"]; pon(fx, s, ruido(1.7, 1800, 350) * np.hanning(int(1.7*SR))**.4, .3)
    for i in range(9): pon(fx, s + .1 + i*.17, tono(300+rng.random()*300, 900+rng.random()*500, .09), .1)
    s = E_["playa"]["ini"]; pon(fx, s, tono(1500, 400, .5, .02, 1), .1); pon(fx, s + .5, tono(160, 50, .3), .5); pon(fx, s + .5, ruido(.35, 2500, 500) * np.exp(-T(.35)*9), .3)
    g = F("playa")[-1]["fin"] + .35
    for i, m in enumerate([79, 84, 88, 91]): pon(fx, g + i*.05, tono(hz(m), hz(m), .6, .003, .18), .09)  # gafas
    g = F("humano")[-1]["fin"] + .45
    tt = T(.5); er = np.sign(np.sin(2*np.pi*np.cumsum(75+25*np.sin(tt*9))/SR)) * (.6+.4*np.sin(2*np.pi*27*tt)) * np.sin(np.pi*tt/.5)
    pon(fx, g, np.convolve(er, np.ones(40)/40, "same"), .28); pon(fx, g + .45, tono(400, 1300, .1), .3)  # eructo + plop
    pon(fx, g + 1.0, tono(1800, 1700, .12), .12); pon(fx, g + 1.13, tono(2100, 2000, .1), .07)
# la música se aparta cuando alguien habla
hab = np.zeros(N)
for f in frases: hab[int(f["ini"]*SR):int(f["fin"]*SR)] = 1
hab = np.convolve(hab[::100], np.ones(60)/60, "same"); hab = np.interp(np.arange(N), np.arange(len(hab))*100, hab)
mix = vz + mu * (.62 - .34*hab) + fx * .9
mix = np.tanh(mix * 1.3)[:int(total * SR)]; mix[-3000:] *= np.linspace(1, 0, 3000)
wavfile.write(f"{A.trabajo}/bruto.wav", SR, (mix / np.max(np.abs(mix)) * 32000).astype(np.int16))
a_wav(f"{A.trabajo}/bruto.wav", f"{A.trabajo}/mezcla.wav", "loudnorm=I=-14:TP=-1.5")
json.dump(dict(total=total, frases=frases, escenas=escenas), open(f"{A.trabajo}/tiempos.json", "w"), ensure_ascii=False)
for e in escenas: print(f"{e['ini']:6.2f}-{e['fin']:6.2f} {e['id']}")
