"""Banda sonora del episodio 1 (todo sintetizado, sin derechos). uso: python audio.py salida.wav"""
import sys, subprocess, numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter, butter, sosfilt
SR = 44100; D = 30.6; N = int(D*SR); mu = np.zeros(N+3*SR); fx = np.zeros(N+3*SR); R = np.random.default_rng(1)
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
def accion(a, b, sube=0): # batería, bajo y metales a 160 bpm
    p = 60/160/2; rf = [40, 40, 43, 40, 45, 40, 46, 45]; k = 0
    while a+k*p < b-.04:
        s = a+k*p
        if k % 4 in (0, 3) or k % 16 == 6: pon(mu, s, ton(150, 45, .2, .07), .8)
        if k % 4 == 2: pon(mu, s, filt(R.standard_normal(7000), 900, "high")*np.exp(-np.arange(7000)/1500), .33)
        pon(mu, s, filt(R.standard_normal(1600), 6000, "high")*np.exp(-np.arange(1600)/350), .16)
        t = T(p*.95); pon(mu, s, filt(np.tanh(4*np.sin(2*np.pi*hz(rf[k % 8]+sube)*t)), 900)*np.exp(-t*5), .4)
        if k % 16 in (0, 3, 6, 11): pon(mu, s, metal([n+sube for n in ([52, 59, 64, 67], [55, 59, 62, 67], [57, 60, 64, 69], [58, 62, 65, 70])[(0, 3, 6, 11).index(k % 16)]], .22), .24)
        k += 1
def nana(a, b): # cajita de música: Capitán Siesta duerme
    p = .3; mel = [76, 79, 84, 79, 83, 79, 81, 77, 74, 77, 79, 76]; k = 0
    while a+k*p < b-.1: pon(mu, a+k*p, campana(mel[k % 12]), .17); (k % 3 == 0) and pon(mu, a+k*p, campana(mel[k % 12]-24 if k % 6 else 48), .13); k += 1
def ronquido(s): t = T(.95); x = filt(R.standard_normal(len(t)), 700)*(.5+.5*np.sign(np.sin(2*np.pi*31*t)))*np.sin(np.pi*t/.95); pon(fx, s, x, .75); pon(fx, s+1, ton(900, 1500, .4, .2, .1), .06)
accion(0, 6.55); pon(fx, 0, timbre(1.0), .16); pon(fx, 0, boom(.8), .5)
for s in (.7, 3.2, 3.4, 4.75, 4.9): pum(s)
pon(fx, 6.6, aire(.95, 300, 5000), .35); t = T(.95); pon(mu, 6.6, filt(R.standard_normal(len(t)), 2500, "high")*(.2+.8*(np.sin(2*np.pi*17*t) > 0))*(t/.95)**2, .2)
for s, c in ((7.55, [52, 59, 64, 68, 71]), (7.75, [54, 61, 66, 70, 73]), (7.95, [59, 64, 68, 71, 76])): pon(mu, s, metal(c, 1. if s > 7.9 else .18), .3); pum(s, .6)
x = aire(.35, 4000, 300); pon(fx, 8.8, x, .2); nana(9.05, 10.95); ronquido(9.1); pum(9.65, .3)
accion(11, 14.85, 3)
for s in (11.3, 12.45, 12.8): pon(fx, s, aire(.35, 500, 5000), .55)
for s in (11, 12.25, 13.45): pum(s, .4)
pon(fx, 13.6, ton(500, 1100, .3, .3), .16)
nana(14.9, 16.25); pon(fx, 15.2, np.sin(2*np.pi*np.cumsum(150+70*np.sin(np.pi*T(1.1)/1.1))/SR)*np.sin(np.pi*T(1.1)/1.1)*.3, 1); pon(fx, 16.15, aire(.3, 300, 6000), .5)
pon(fx, 16.4, boom(1.6), 1.3); pon(fx, 16.42, timbre(.5)*np.exp(-T(.5)*5), .25); pon(mu, 16.4, metal([40, 52, 59, 64, 67], 1.3), .4)
for i in range(9): pon(fx, 16.7+i*.11, ton(700+R.random()*1800, 500, .12), .08)
pon(fx, 17.9, ton(1900, 380, 1.15, 2, .03), .2); pon(fx, 18.95, campana(100, .9), .28)
nana(20, 24.0); ronquido(20.9); pum(20, .25); pum(21.5, .25); ronquido(22.4)
for s in (24.1, 24.75): pon(fx, s, filt(np.sign(np.sin(2*np.pi*155*T(.5))), 1200)*(np.minimum(1, (.5-T(.5))/.03)), .3); pon(fx, s, campana(88, .4), .12); pon(fx, s+.12, campana(92, .4), .12)
pum(25.4, .5); pon(fx, 25.95, metal([64, 65, 70, 71], .75), .45); pon(fx, 25.95, boom(.7), .5)
t = T(3.9); gr = filt(np.tanh(3*np.sin(2*np.pi*41*t)+2*np.sin(2*np.pi*43.5*t)), 500)*np.minimum(1, (3.9-t)/.3); pon(mu, 26.7, gr, .5); pon(fx, 26.7, boom(1.6), 1.2); pon(fx, 26.7, filt(R.standard_normal(len(t)), 900)*np.minimum(1, (3.9-t)/.4), .22)
for i, s in enumerate(np.arange(27, 30.2, .5)): pon(mu, s, ton(95, 40, .3), .8)
for s in (28.6, 28.8): pon(mu, s, metal([40, 46, 52, 58], 1.2 if s > 28.7 else .16), .4)
m = np.tanh((mu*.75+fx)*1.1)[:N]; m[-4000:] *= np.linspace(1, 0, 4000)
wavfile.write(sys.argv[1]+".tmp.wav", SR, (m/np.max(np.abs(m))*32000).astype(np.int16))
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", sys.argv[1]+".tmp.wav", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "44100", sys.argv[1]], check=True)
