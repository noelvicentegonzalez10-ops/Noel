"""Voces + música + efectos de un episodio.
uso: python audio.py episodio.json carpeta_trabajo [--voz eleven|piper] [--piper masculina.onnx,femenina.onnx]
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

_piper = {}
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
            mod = A.piper.split(",")[0 if c["locutor"] is None else 1]
            _piper.setdefault(mod, None); _piper[mod] = _piper[mod] or PiperVoice.load(mod)
            with wave.open(dst + ".raw.wav", "wb") as w:
                _piper[mod].synthesize_wav(texto, w, syn_config=SynthesisConfig(speaker_id=c["locutor"], length_scale=c["ritmo"], noise_scale=.7, noise_w_scale=.8))
            k = 2 ** (c["tono"] / 12)
            a_wav(dst + ".raw.wav", dst, f"aresample={SR},asetrate={int(SR*k)},aresample={SR},atempo={1/k**.6:.4f}")
    x = wavfile.read(dst)[1].astype(float) / 32768
    on = np.where(np.abs(x) > .012)[0]; x = x[max(0, on[0]-600):on[-1]+2500]
    return x / np.sqrt(np.mean(x[np.abs(x) > .02] ** 2)) * .17

# ---------- línea de tiempo ----------
t = 0.; frases = []; escenas = []; pistas = []
for e in ep["escenas"]:
    ini = t; t += e["antes"]
    for i, (q, txt, *dicho) in enumerate(e["frases"]):   # dicho: cómo se pronuncia, si difiere del subtítulo
        if i: t += .22
        x = voz(q, dicho[0] if dicho else txt); d = len(x) / SR
        n = int(np.ceil(d * 30)) + 1
        env = [float(np.sqrt(np.mean(x[int(k*SR/30):int((k+1)*SR/30)+1] ** 2 + 1e-12))) for k in range(n) if int(k*SR/30) < len(x)]
        m = np.percentile(env, 92)
        frases.append(dict(quien=q, texto=txt, ini=t, fin=t+d, env=[round(min(1, v/m), 3) for v in env], escena=e["id"]))
        pistas.append((t, x)); t += d
    t += e["despues"]
    if "dura" in e: assert t <= ini + e["dura"], (e["id"], t - ini); t = ini + e["dura"]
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
def filt(x, f, t="low"):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(2, f, t, fs=SR, output="sos"), x)
def metal(ns, d):
    tt = T(d); x = sum(2*((hz(n)*q*tt) % 1)-1 for n in ns for q in (1, 1.005)); return filt(np.tanh(x*.45), 3200) * np.minimum(1, tt/.01) * np.minimum(1, (d-tt)/.03) * np.exp(-tt*3)
def tranqui(a, b):
    k = 0; p = .27; ba = [48, 0, 55, 0, 52, 0, 55, 0, 53, 0, 57, 0, 55, 0, 50, 0]
    while a + k*p < b - .1:
        if ba[k % 16]: pon(mu, a+k*p, cuerda(ba[k % 16], .5, .35), .45)
        elif k % 4 == 1: [pon(mu, a+k*p, cuerda(ba[(k-1) % 16]+q, .3, .5), .13) for q in (12, 16, 19)]
        k += 1
MER = 60 / 138
def merengue(a, b):          # güira, tambora, piano y metales
    p = MER / 2; prog = [(57, [69, 72, 76]), (57, [69, 72, 76]), (52, [68, 71, 74]), (52, [68, 71, 74]), (52, [68, 71, 76]), (52, [68, 71, 74]), (57, [69, 72, 76]), (57, [69, 72, 76])]; k = 0
    gan = {0: 76, 3: 76, 4: 77, 6: 76, 8: 74, 11: 74, 12: 72, 14: 71, 16: 74, 19: 74, 20: 76, 22: 74, 24: 72, 27: 71, 28: 69}
    while a + k*p < b - .03:
        s = a + k*p; r, c = prog[(k // 4) % 8]
        for q, v in ((0, 1.), (.5, .45), (.75, .6)):
            n = 2600 if q == 0 else 1300; pon(mu, s + q*p, filt(rng.standard_normal(n), 5200, "high") * np.exp(-np.arange(n)/(n*.3)), .16*v)
        if k % 2 == 0: pon(mu, s, tono(120, 52, .2, r=.08), .75)
        if k % 8 in (3, 6, 7): pon(mu, s, tono(260, 190, .12, r=.05), .4)
        if k % 2 == 0: pon(mu, s, cuerda(r - 12 + (7 if k % 4 == 2 else 0), .4, .3), .75)
        pon(mu, s, cuerda(c[(0, 1, 2, 1)[k % 4]] + (12 if k % 2 else 0), .22, .75), .3); pon(mu, s, cuerda(c[(2, 0, 1, 2)[k % 4]], .22, .75), .2)
        if k % 32 in gan: n = gan[k % 32]; pon(mu, s, metal([n, n - 3 if n % 12 in (0, 7) else n - 4, n + 12], p*1.6), .12)
        k += 1
tr = []
for e in escenas:            # une escenas seguidas con la misma música
    if tr and tr[-1][2] == e["musica"]: tr[-1][1] = e["fin"]
    else: tr.append([e["ini"], e["fin"], e["musica"]])
for a, b, m in tr: {"tranqui": tranqui, "merengue": merengue}.get(m, lambda a, b: 0)(a, b)
E_ = {e["id"]: e for e in escenas}
F = lambda esc: [f for f in frases if f["escena"] == esc]
def palma(s, v=.6): pon(fx, s, filt(rng.standard_normal(5000), [900, 3500], "band") * np.exp(-np.arange(5000)/700), v * 2)
s = E_["palmas"]["ini"]; palma(s + .45); palma(s + .85); pon(fx, s + .95, tono(200, 900, .5, .1, 2), .15); pon(fx, s + .95, ruido(.5, 300, 5000) * np.linspace(0, 1, int(.5*SR)), .25)
s = E_["baile2"]["ini"]; pon(fx, s + 1.35, ruido(.5, 500, 3000) * np.hanning(int(.5*SR)), .4); pon(fx, s + 2.1, tono(150, 70, .15), .35)
o = E_["ole"]; [palma(o["ini"] + i*MER, .22) for i in range(int((o["fin"]-o["ini"])/MER))]
s = E_["crack"]["ini"]; [pon(fx, s + .08 + i*.035, filt(rng.standard_normal(900), 1500, "high") * np.exp(-np.arange(900)/120), 1.) for i in range(5)]
pon(fx, s, filt(rng.standard_normal(int(.35*SR)), [500, 2500], "band") * np.sign(np.sin(2*np.pi*np.cumsum(np.linspace(18, 5, int(.35*SR)))/SR)), .5)
s = F("pago")[-1]["fin"]; pon(fx, s + .15, ruido(1.7, 1200, 2600) * np.hanning(int(1.7*SR))**.5, .5); pon(fx, s + .3, tono(120, 45, .6), .5)
for i in range(26): pon(fx, s + .25 + rng.random()*1.4, tono(2600+rng.random()*2200, 2500+rng.random()*2000, .16, .002, .04), .07)
f = F("final"); s = E_["final"]["ini"]
for i in range(3): pon(fx, s + .1 + i*.17, tono(130, 60, .15), .9); pon(fx, s + .1 + i*.17, filt(rng.standard_normal(2500), 1500) * np.exp(-np.arange(2500)/400), .6)
s = f[-1]["fin"] + .25
for i, c in enumerate(([57, 60, 63], [56, 59, 62], [55, 58, 61])): pon(mu, s + i*.28, metal(c, .26 if i < 2 else 1.1), .3)
pon(fx, s + 1.05, tono(110, 45, .4), .6)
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
