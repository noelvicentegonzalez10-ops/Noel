"""Bloque Croqueta, cap. 1: voces de dibujo animado, música y efectos sintetizados. uso: python audio.py dialogos01.js salida.wav"""
import sys, json, subprocess, numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter, butter, sosfilt
SR = 44100; D = 42.5; N = int(D*SR); mu = np.zeros(N+3*SR); fx = np.zeros(N+3*SR); R = np.random.default_rng(1)
def pon(b, s, x, v=1.): i = int(s*SR); x = x[:max(0, len(b)-i)]; b[i:i+len(x)] += x*v
T = lambda d: np.arange(int(d*SR))/SR
hz = lambda m: 440*2**((m-69)/12)
def filt(x, f, t="low"): return sosfilt(butter(2, f, t, fs=SR, output="sos"), x)
def ton(a, b, d, r=None, at=.004):
    t = T(d); return np.sin(2*np.pi*np.cumsum(np.geomspace(a, b, len(t)))/SR)*np.minimum(1, t/at)*np.exp(-t/(r or d/3))
def aire(d, f0, f1): # barrido
    n = int(d*SR); x = R.standard_normal(n); o = np.zeros(n); k = 8
    for i in range(k):
        a, b = n*i//k, n*(i+1)//k; f = f0*(f1/f0)**(i/(k-1)); o += filt(x, [f*.7, f*1.4], "band")*np.interp(np.arange(n), [a-n/k, (a+b)/2, b+n/k], [0, 1, 0])
    return o/np.max(np.abs(o))*np.hanning(n)**.6
def boom(d=1.4): t = T(d); return np.tanh(3*ton(130, 32, d, .45))*.8 + filt(R.standard_normal(len(t)), 1800)*np.exp(-t*6)*1.6
def metal(ns, d=.35, g=1.): # golpe de metales
    t = T(d); x = sum(2*((hz(n)*q*t) % 1)-1 for n in ns for q in (1, 1.006, .995)); return filt(np.tanh(x*.4), 2600)*np.minimum(1, t/.012)*np.exp(-t/(d*.6))*g
def campana(m, d=1.6): t = T(d); return sum(a*np.sin(2*np.pi*hz(m)*q*t)*np.exp(-t*k) for q, a, k in ((1, 1, 2.4), (2.01, .35, 5), (4.1, .15, 9)))
def timbre(d): t = T(d); return filt(np.sign(np.sin(2*np.pi*1450*t))+np.sign(np.sin(2*np.pi*1830*t)), 5000)*(.35+.65*(np.sin(2*np.pi*22*t) > 0))*np.minimum(1, (d-t)/.05)
def pum(s, v=.5): pon(fx, s, ton(190, 55, .16), v); pon(fx, s, filt(R.standard_normal(2500), 3000)*np.exp(-np.arange(2500)/500), v*.5)

VOC = [(800, 1250), (480, 1900), (330, 2300), (500, 900), (360, 750)]  # a e i o u
PER = dict(mila=(330, 1.18, 3.2), salami=(118, .88, 1.6), cosme=(205, 1., 1.))
def voz(q, d, texto, grito=False):       # sílabas inventadas que siguen las vocales del texto
    f0, fm, dur = PER[q]; n = int(d*SR); t = np.arange(n)/SR; sil = np.pi/20; vs = [c for c in texto.lower() if c in "aeiouáéíóú"]
    vs = ["aeiou".index({"á":"a","é":"e","í":"i","ó":"o","ú":"u"}.get(c, c)) for c in vs]; o = np.zeros(n); k = 0; pre = q == "salami"
    while k*sil < d-.05:
        largo = grito and k >= 3; a = int(k*sil*SR); b = n if largo else min(n, a+int(sil*SR)); m = b-a; tt = np.arange(m)/SR
        v = vs[min(int(k*sil/d*len(vs)), len(vs)-1)]; v = 0 if grito and "PAGA" in texto else (1 if largo else v)
        p = f0*(1+.22*np.sin(k*2.3+1))*(1.0+.12*(k*sil > d-.35)*(1 if "?" in texto or "¡" in texto else -1))
        w = p*(1.35 if largo else 1)*(1+(.05*np.sin(2*np.pi*7*tt) if largo or q == "cosme" else 0)+(.12*np.minimum(1, tt/.5) if largo else 0))
        ph = np.cumsum(w)/SR; x = 2*(ph % 1)-1; x = np.tanh(x*dur)+.08*R.standard_normal(m)*dur
        y = sum(filt(x, [max(80, f*fm*.86), f*fm*1.16], "band")*g for f, g in zip(VOC[v], (1.6, 1.1)))+.12*filt(x, 700)
        e = np.minimum(1, tt/.018)*np.minimum(1, (m/SR-tt)/(.12 if largo else .05)); o[a:b] += y*e
        if not largo: c = filt(R.standard_normal(min(700, m)), 2500, "high"); o[a:a+len(c)] += c*np.exp(-np.arange(len(c))/180)*.12
        k += 1
        if largo: break
    r = np.sqrt(np.mean(o**2)); return np.tanh(o/r*(.55 if grito else .3))
dial = json.loads(open(sys.argv[1], encoding="utf8").read().split("=", 1)[1].strip().rstrip(";")); hab = np.zeros(len(mu))
for q in dial:
    tx = " ".join(q["x"]); g = tx.startswith("¡¡"); pon(fx, q["t"], voz(q["q"], q["d"], tx, g), .85 if g else .7); hab[int(q["t"]*SR):int((q["t"]+q["d"])*SR)] = 1
def tuba(m, d=.2): t = T(d); return filt(np.tanh(2.2*np.sin(2*np.pi*hz(m)*t)), 700)*np.minimum(1, t/.01)*np.exp(-t*6)
def pizz(m, d=.3): t = T(d); return (np.sin(2*np.pi*hz(m)*t)+.4*np.sin(4*np.pi*hz(m)*t))*np.exp(-t*16)
def clar(m, d): t = T(d); return filt(np.sign(np.sin(2*np.pi*hz(m)*t+.12*np.sin(2*np.pi*5.5*t))), 1900)*np.minimum(1, t/.015)*np.minimum(1, (d-t)/.03)
def comedia(a, b, sube=0, prisa=1.): # polca de comunidad de vecinos
    p = 60/132/2/prisa; ba = [48, 55, 48, 55, 53, 48, 55, 43]; ac = [[64, 67, 72]]*4+[[65, 69, 72], [64, 67, 72], [65, 67, 71], [65, 67, 71]]
    mel = [79, 0, 76, 77, 79, 0, 84, 0, 83, 81, 79, 0, 76, 0, 72, 0, 81, 0, 77, 79, 81, 0, 79, 76, 74, 76, 77, 74, 71, 0, 67, 0]; k = 0
    while a+k*p < b-.05:
        s = a+k*p; c = (k//2) % 8
        if k % 2 == 0: pon(mu, s, tuba(ba[c]+sube, .24), .5); pon(mu, s, ton(110, 50, .12, .05), .3)
        else:
            for n in ac[c]: pon(mu, s, pizz(n+sube), .12)
            pon(mu, s, filt(R.standard_normal(1500), 5000, "high")*np.exp(-np.arange(1500)/300), .12)
        if mel[k % 32]: pon(mu, s, clar(mel[k % 32]+sube, p*.85), .085)
        k += 1
def chiste(s): pum(s, .5); pum(s+.13, .5); x = filt(R.standard_normal(int(.7*SR)), 5000, "high")*np.exp(-T(.7)*6); pon(fx, s+.3, x, .3); pum(s+.3, .4)
def cristal(s, n=26):
    for i in range(n): pon(fx, s+R.random()**2*1.1, ton(2200+R.random()*4200, 2100+R.random()*3000, .1+R.random()*.15, .04), .07)
def golpe(s): pon(fx, s, metal([52, 59, 64, 68], .5), .32); pum(s, .6)
cristal(.15, 40); pon(fx, 2.0, ton(300, 260, .2), .1); comedia(2.2, 4.65); golpe(4.65); comedia(5.2, 9.35, 0)
pon(fx, 9.4, boom(.9), .8); cristal(9.45, 12); comedia(9.9, 11.35, 5); golpe(11.35); golpe(11.55); comedia(12.0, 18.3, 5)
pon(fx, 18.4, campana(88, .8), .22); pon(fx, 18.75, aire(.4, 300, 1500), .4); pon(fx, 18.85, boom(.9), .9); chiste(21.95-.05)
for i in range(4): # grillos
    for j in range(3): t = T(.045); pon(fx, 22.6+i*.4+j*.065, np.sin(2*np.pi*4300*t)*np.sin(np.pi*t/.045), .12)
for i, m_ in enumerate([60, 59, 58, 57, 56, 55]): pon(mu, 24.4+i*.4, tuba(m_-12, .3), .5)
for m_, s in ((55, 27.4), (51, 27.4), (48, 27.4), (39, 27.4)): pon(mu, s, clar(m_, 1.2), .1)
pon(fx, 27.4, boom(1.2), .6); pon(fx, 28.8, aire(.42, 300, 4000), .5); pon(fx, 29.25, boom(1.5), 1.1); cristal(29.6, 40)
pon(fx, 29.6, ton(500, 1900, 1.4, 3, .1), .1); t = T(1.); pon(fx, 30.9, filt(R.standard_normal(len(t)), 700)*np.exp(-t*3), .7)
pon(fx, 32.1, ton(1800, 350, .3, 1), .15); pum(32.4, .7); pon(fx, 32.45, ton(260, 200, .7, .25)*(1+.6*np.sin(2*np.pi*14*T(.7))), .25)
comedia(33.1, 36.6, 0, .8); chiste(36.3); chiste(38.5); comedia(39.1, 42.2, 2, 1.12); golpe(39.1); pum(39.25, .5); golpe(42.05)
hab = np.interp(np.arange(len(mu)), np.arange(len(mu))[::200], np.convolve(hab[::200], np.ones(24)/24, "same"))
m = np.tanh((mu*(.8-.38*hab)+fx)*1.05)[:N]; m[-3000:] *= np.linspace(1, 0, 3000); s_ = sys.argv[2]
wavfile.write(s_+".tmp.wav", SR, (m/np.max(np.abs(m))*32000).astype(np.int16))
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", s_+".tmp.wav", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "44100", s_], check=True)
