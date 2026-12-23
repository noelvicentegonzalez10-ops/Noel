"""Sonido del video del cartel. uso: cartel_audio.py salida.wav modelos_kokoro"""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
SR=48000; D=7.2; N=int(D*SR); rng=np.random.default_rng(4)
mus=np.zeros(N+SR*4); fx=np.zeros(N+SR*4)
def put(b,x,t,g=1):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    x=x[:len(b)-i]; b[i:i+len(x)]+=x*g
tt=lambda d:np.arange(int(d*SR))/SR
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
lp=lambda x,f:sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
nz=lambda d:rng.standard_normal(int(d*SR)); mf=lambda m:440*2**((m-69)/12)
def pluck(m,d=.5,br=.5):   # Karplus-Strong
    f=mf(m);p=int(SR/f);n=int(d*SR);b=lp(rng.uniform(-1,1,p),2500+4500*br);o=np.empty(n+p);o[:p]=b
    for i in range(p,n+p,p-1):
        e=min(i+p-1,n+p); s=o[i-p:e-p]; o[i:e]=.5*(s+o[i-p+1:e-p+1])*.992
    o=o[p:]; return o/(np.abs(o).max()+1e-9)*np.exp(-tt(d)[:n]*5)
def bell(m,d=1.2): t=tt(d);f=mf(m);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6)+.2*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*12))*np.exp(-t*4)*.6
def pad(ms,d,a=.4): t=tt(d);x=sum(np.sin(2*np.pi*mf(m)*k*t+.3*np.sin(2*np.pi*4.6*t))/k**1.6 for m in ms for k in(1,2,3,4));return x*np.minimum(1,t/a)*np.minimum(1,(d-t)/a)/len(ms)*.5
def bassn(m,d=.4): t=tt(d);f=mf(m);return np.tanh(1.6*np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t))*np.exp(-t*5)*np.minimum(1,t/.004)
# --- musica: comica/picara (0-29.6), misterio (29.6-39.7), triunfo (39.7-fin) ---
b=60/116; P={}
def pl(m,d=.5): 
    k=(m,d); P.setdefault(k,pluck(m,d)); return P[k]
def comic(t0,t1,maj=False):
    ch=[(45,[57,60,64]),(40,[56,59,64]),(45,[57,60,64]),(38,[57,62,65]),(45,[57,60,64]),(41,[57,60,65]),(40,[56,59,64]),(45,[57,60,64])] if not maj else [(48,[60,64,67]),(43,[59,62,67]),(45,[60,64,69]),(41,[60,65,69])]
    mel=[[76,None,75,76,72,None,69,None],[71,None,70,71,68,None,64,None],[69,72,76,None,81,None,76,None],[77,None,76,74,72,None,74,None],[76,None,75,76,72,None,69,None],[77,76,72,None,69,None,72,None],[71,None,74,None,80,79,77,74],[76,None,72,None,69,None,None,None]] if not maj else [[76,79,84,None,83,84,79,None],[74,79,83,None,81,79,74,None],[76,81,84,None,88,86,84,None],[81,None,84,86,84,81,77,79]]
    i=0;t=t0
    while t<t1-.05:
        r,c=ch[i//8%len(ch)];k=i%8
        if k%4==0: put(mus,bassn(r if k==0 else r-5+(12 if r<41 else 0)),t,.42)
        if k%4==2: [put(mus,pl(m,.3),t,.17) for m in c]
        m=mel[i//8%len(mel)][k]
        if m and t<t1-.1: put(mus,pl(m,.6),t,.30); 
        if m and maj: put(mus,bell(m+12,.7),t,.10)
        h=nz(.05)*np.exp(-tt(.05)*90); put(mus,bp(h,6000,14000),t,.10 if k%2 else .05)
        if maj:
            if k%4==0: q=tt(.25); put(mus,np.sin(2*np.pi*(48*q+4*(1-np.exp(-q*30))))*np.exp(-q*12),t,.55)
            if k%4==2: put(mus,bp(nz(.15)*np.exp(-tt(.15)*28),900,7000),t,.28)
        i+=1;t+=b/2

# redoble y musica
for i in range(15): t=.95+i*b/2; put(mus,bassn(40 if i%2==0 else 47),t,.34) if t<3.0 else None
t=3.6
while t<4.95: put(mus,bp(nz(.06)*np.exp(-tt(.06)*60),900,6000),t,.10+.20*(t-3.6)/1.35); t+=.055
comic(5.05,6.7,True); put(mus,pad([48,60,64,67,72],1.8,.04),5.03,.6)
for m in (60,64,67,72,84): put(mus,pl(m,.9) if m<84 else bell(m),6.62+.02*(m-60)/6,.34)
# --- efectos ---
def plop(t,g=.5):
    q=tt(.13); put(fx,np.sin(2*np.pi*np.cumsum(420+900*(q/.13)**1.5)/SR)*np.exp(-q*22),t+.12,g)
    for i in range(5): q=tt(.05);f=900+1600*rng.random(); put(fx,np.sin(2*np.pi*(f*q+f*4*q*q))*np.exp(-q*70),t+.17+.05*i+.02*rng.random(),g*.35)
    put(fx,bp(nz(.22)*np.exp(-tt(.22)*16),1500,7000),t+.1,g*.22)
def whoosh(t,d=.35,g=.3): q=tt(d); put(fx,bp(nz(d),400,4200)*np.sin(np.pi*q/d)**2,t-d/2,g)
def pop(t,g=.4,f=500): q=tt(.09); put(fx,np.sin(2*np.pi*np.cumsum(f+1400*q/.09)/SR)*np.exp(-q*35),t,g)
def boom(t,g=1): q=tt(1.3); put(fx,np.tanh(2.2*np.sin(2*np.pi*(38*q+7*(1-np.exp(-q*14))))*np.exp(-q*4)),t,g*.8); put(fx,lp(nz(1.1),2600)*np.exp(-tt(1.1)*6),t,g*.8); put(fx,bp(nz(.12)*np.exp(-tt(.12)*30),1500,9000),t,g*.7)
def creak(t,d=.4,g=.4,f=95): q=tt(d); ph=np.cumsum(f*(1+.9*q/d+.25*np.sin(q*31)))/SR; x=(np.diff(np.floor(ph),prepend=0)>0)*1.; ir=sum(np.sin(2*np.pi*ff*tt(.03))*np.exp(-tt(.03)*170) for ff in(420,980,1730)); put(fx,fftconvolve(x,ir)[:len(q)]*np.sin(np.pi*q/d)**.5,t,g)
def crack(t,g=.5):
    for i in range(7): put(fx,bp(nz(.04)*np.exp(-tt(.04)*120),900,9000),t+abs(rng.normal(0,.05)),g*(1-.1*i))
def tink(t,g=.2):
    for i in range(6): put(fx,bell(98+rng.integers(0,14),.4),t+.05*i*rng.random()*2,g*.5)
def thud(t,g=.7,f=62): q=tt(.35); put(fx,np.sin(2*np.pi*(f*q+3*(1-np.exp(-q*30))))*np.exp(-q*13),t,g); put(fx,lp(nz(.12),900)*np.exp(-tt(.12)*35),t,g*.7)
def boing(t,g=.25,f=190,d=.4): q=tt(d); put(fx,np.sin(2*np.pi*np.cumsum(f*(1+.9*q/d)+45*np.sin(2*np.pi*17*q)*np.exp(-q*6))/SR)*np.exp(-q*6),t,g)
def slide(t,a,b,d,g=.16): q=tt(d); put(fx,np.sin(2*np.pi*np.cumsum(a*(b/a)**(q/d)+6*np.sin(q*40))/SR)*np.sin(np.pi*q/d)**.6,t,g)
def freeze(t,g=.4): crack(t,g*.7); tink(t,g); tink(t+.05,g); whoosh(t,.2,.2)

for q0 in (.35,.6): whoosh(q0,.6,.30)
for i in range(9): tink(.2+.07*i,.05)
for n,h_ in enumerate((1.0,1.7,2.4)): creak(h_-.05,.38,.45,75+10*n); whoosh(h_+.1,.25,.22); thud(h_+.33,.35,80)
slide(2.95,1100,330,.28,.20); thud(3.21,1.0,50); crack(3.22,.35); boing(3.24,.2,200,.45); [creak(3.4+.1*i,.1,.2,120) for i in range(2)]
creak(3.62,.6,.55,60); slide(3.72,260,900,.5,.12); whoosh(3.95,.5,.4); thud(4.24,1.1,46); put(fx,bell(57,1.2),4.24,.45); tink(4.25,.4)
for i in range(16): pop(4.36+i*.029,.12,700+60*i)
for t0,d in ((4.80,.06),(4.92,.04)): q=tt(d); put(fx,np.sign(np.sin(2*np.pi*120*q))*.5,t0,.25)
pop(5.02,.5,300); put(fx,bell(72,1.6),5.02,.5); put(fx,bell(79,1.6),5.04,.4); put(fx,bell(84,1.6),5.06,.4); q=tt(1.9); put(fx,lp(np.sign(np.sin(2*np.pi*120*q)),900)*np.exp(-q*1.2),5.02,.05)
for t0 in (5.03,5.09): pop(t0,.6,180); put(fx,bp(nz(.5)*np.exp(-tt(.5)*9),1200,9000),t0,.35)
w=nz(2.0); q=tt(2.0); put(fx,bp(w*(rng.random(len(w))>.985),700,5000)*np.minimum(1,q*5)*np.exp(-q*.7),5.1,2.2)
from kokoro_onnx import Kokoro
k=Kokoro(sys.argv[2]+'/k.onnx',sys.argv[2]+'/voices.bin')
def di(v,txt,sp,pitch,t0,g,mx=9):
    a,_=k.create(txt,voice=v,speed=sp,lang='en-us'); a=resample_poly(a,200,int(100*pitch)); o=np.where(np.abs(a)>.02)[0]; a=a[o[0]:o[-1]+1]/np.abs(a).max(); a=a[:int(mx*SR)]*1.; n=int(.05*SR); a[-n:]*=np.linspace(1,0,n); print(txt,round(len(a)/SR,2)); put(fx,a,t0,g)
for h_ in (1.0,1.7,2.4): di('af_sky','Heave!',1.1,1.32,h_-.16,.55,.62)
for v,p,g in (('am_onyx',1.0,.26),('bm_george',.95,.24)): di(v,'Whoa! Whoa!',1.2,p,2.98,g,.62)
di('af_sky','Pull!',1.0,1.32,3.55,.6,.6)
for v,p,x in (('am_onyx',1.0,'Yeah! Hooray!'),('bm_george',1.0,'Hooray!'),('af_sky',1.35,'Yay! Yay! Yay!'),('am_puck',1.05,'Woo hoo! Yeah!'),('af_bella',1.15,'Woo! Hooray!')): di(v,x,1.05,p,5.08+.05*rng.random(),.24,1.7)
ir=nz(.6)*np.exp(-tt(.6)*8); ir/=np.sqrt((ir**2).sum()); wet=lambda x,g:x+g*fftconvolve(x,ir)[:len(x)]
mus,fx=wet(mus,.18)[:N],wet(fx,.14)[:N]; ch=[]; e=int(.12*SR)
for g in (0,1): x=.6*np.roll(mus,int(.009*SR)*g)+.62*fx; x[-e:]*=np.linspace(1,0,e); ch.append(np.tanh(x))
o=np.stack(ch,1); sf.write(sys.argv[1],o/np.abs(o).max()*.95,SR)
