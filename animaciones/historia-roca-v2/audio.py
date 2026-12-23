"""Mezcla final: narracion + musica pizzicato original + efectos sintetizados. uso: audio.py narr.wav salida.wav [voices dir]"""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
SR=48000; D=json.load(open('timing.json'))['dur']; N=int(D*SR); rng=np.random.default_rng(4)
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
comic(.1,29.55)
for a,c in [(29.6,[45,52,57,60]),(32.3,[44,52,56,59]),(34.5,[45,52,57,63]),(36.3,[46,53,58,62]),(38.05,[47,53,59,62])]: put(mus,pad(c,2.9),a,.42)
t=29.8
while t<38: put(mus,bell(rng.choice([81,84,88,93]),1.4),t,.09); t+=b
t=34.6;g=.3
while t<39.6: q=tt(.3); put(mus,np.sin(2*np.pi*(44*q+3*(1-np.exp(-q*25))))*np.exp(-q*10),t,g); put(mus,np.sin(2*np.pi*(44*q+3*(1-np.exp(-q*25))))*np.exp(-q*10),t+.16,g*.6); g+=.03; t+=b*(1.7 if t<37 else 1 if t<38.4 else .5)
r=tt(1.6); put(mus,bp(nz(1.6),300,5000)*(r/1.6)**2.5,38.08,.30); put(mus,np.sin(2*np.pi*np.cumsum(180+500*(r/1.6)**2)/SR)*(r/1.6)**2,38.08,.12)
comic(41.66,D-1.35,True); put(mus,pad([48,60,64,67,72],2.2,.05),39.72,.6)
for m in (60,64,67,72,84): put(mus,pl(m,.9) if m<84 else bell(m),D-1.15+.02*(m-60)/6,.30)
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
for p in [.66,1.66,2.58,3.62,4.42,5.80,6.38,8.36]: plop(p,.42)
for p in [7.55,7.68,7.80]: plop(p,.30)
for p in [26.72,27.12,27.52,27.92]: plop(p,.36)
for c in (1.12,3.16,5.36,6.92,8.02,8.93,10.28,11.6,12.98,13.98,15.82,17.58,19.82,21.33,22.72,24.0,25.14,26.52,26.915,27.31,27.705,28.1,31.06,35.5,37.2,38.1,38.88,39.42,41.66,43.22,44.96,47.86): whoosh(c,.28,.17)
slide(3.9,700,260,.3); thud(4.22,.5,90); whoosh(4.94,.2,.3)
for i in range(13): q=tt(.02); put(fx,np.sign(np.sin(2*np.pi*1800*q))*np.exp(-q*250),26.62+i*.092,.10)
put(fx,bell(91,.9),27.80,.4); put(fx,bell(96,.9),27.86,.3)
whoosh(9.15,.55,.4)
for p in (9.66,9.95,10.23): q=tt(.1); put(fx,lp(nz(.1),500)*np.exp(-q*40),p,.9)
slide(10.36,300,620,.2,.12); q=tt(.2); put(fx,bp(nz(.2),1500,6000)*np.sin(np.pi*q/.2)**3,10.66,.45); pop(10.84,.4,900); [put(fx,bell(m,.8),10.88+.07*i,.18) for i,m in enumerate((84,88,91,96))]
slide(11.6,260,420,.3,.10); [boing(12.0+k*.449,.12,260,.2) for k in range(3)]; whoosh(13.2,.2,.3)
for i in range(7): q=tt(.12); put(fx,np.sin(2*np.pi*np.cumsum(170+14*i+120*np.sin(np.pi*q/.12))/SR)*np.sin(np.pi*q/.12),14.2+i*.165,.36)
g=nz(1.2); put(fx,bp(g,900,5000)*np.minimum(1,tt(1.2)*5)*np.minimum(1,(1.2-tt(1.2))*5),14.2,.10); q=tt(1.1); put(fx,np.sin(2*np.pi*np.cumsum(120+130*q)/SR)*(1+.6*np.sin(2*np.pi*13*q))*np.sin(np.pi*q/1.1)*.5,14.25,.16)
q=tt(.38); put(fx,np.tanh(3*(((np.cumsum(82-40*q/.38+10*np.sin(q*60))/SR)%1)-.5))*np.sin(np.pi*q/.38)**.5*(1+.5*np.sin(2*np.pi*31*q)),15.42,.30); whoosh(15.55,.4,.5); slide(15.5,400,1100,.3,.10)
pop(16.1,.25,240); q=tt(.25); put(fx,bp(nz(.25),700,2500)*(np.sin(2*np.pi*22*q)>0)*np.sin(np.pi*q/.25),16.55,.12)
slide(18.75,1500,600,.5,.12); plop(19.14,.6)
for i in range(1,5): thud(19.7+i*np.pi/10.5,.95,48)
slide(22.02,760,180,.32,.2); thud(22.34,1.1,44); [pop(22.40+.13*i,.14,300) for i in range(2)]
for i in range(3): boing(23.17+i*.698,.2,240,.25)
[put(fx,bell(m,1.2),25.25+.06*i,.17) for i,m in enumerate((79,84,88,91,96,100))]; whoosh(25.5,.9,.3)
pop(28.55,.3,500); boing(28.76,.10,420,.2); thud(30.25,.7,50); put(fx,bell(69,2),30.26,.25)
w=nz(12.2); q=np.arange(len(w))/SR; put(fx,bp(w,250,900)*(.55+.45*np.sin(q*1.7))*np.minimum(1,q/1.5)*np.minimum(1,(len(w)/SR-q)/2.4),29.6,.30)
put(fx,bp(nz(.6)*np.sin(np.pi*tt(.6)/.6)**2,1200,5000),30.35,.12); freeze(31.72); freeze(32.0); freeze(32.22,.55); thud(32.24,.4,80)
q=tt(.5); put(fx,lp(nz(.5),420)*np.sin(np.pi*q/.5)**2*(1+.8*np.sin(2*np.pi*26*q)),32.5,.8)
creak(33.02,.34,.5,60); tink(33.05,.3); crack(33.15,.3); boom(33.36,.42); crack(33.37,.5); tink(33.5,.35); boing(33.42,.2,220,.5); slide(33.70,900,240,.28,.14); thud(33.98,.9,55); crack(33.98,.4); pop(34.31,.35,420)
for t0 in(35.12,35.55): creak(t0-.02,.42,.6,70); crack(t0,.6); thud(t0,.6,40)
boing(35.57,.12,300,.25); creak(36.5,.7,.4,45); tink(36.6,.3); creak(37.22,.7,.6,52); crack(37.25,.6); thud(37.25,.8,38); tink(37.3,.3)
for i in range(5): crack(38.1+i*.26,.4+.07*i); creak(38.1+i*.26,.24,.35,55+8*i)
q=tt(1.6); put(fx,lp(nz(1.6),130)*(q/1.6)**1.3,38.08,2.6); slide(38.92,400,900,.18,.14)
q=tt(.28); put(fx,bp(nz(.28),500,8000)*(q/.28)**2,39.40,.6)
boom(39.68,.6); crack(39.68,.6); crack(39.8,.45); q=tt(1.05); put(fx,np.sin(2*np.pi*np.cumsum(62-26*q)/SR)*np.exp(-q*1.5),39.72,.5); put(fx,lp(nz(1.05),600)*np.minimum(1,q*6)*(1.05-q),39.72,.5)
for i in range(16): thud(40.62+1.0*rng.random()**1.4,.25+.35*rng.random(),45+45*rng.random())
pop(41.14,.35,420)
w=nz(D-39.8); q=np.arange(len(w))/SR; put(fx,bp(w,200,5200)*np.minimum(1,q/.8)*np.interp(q,[0,.9,1.0,1.9,2.6,3.4,3.6,5.1,5.3,20],[.3,.4,.9,.9,1.5,1.3,.45,.42,.12,.1])*(1+.2*np.sin(q*9)),39.8,.24)
for i in range(3): whoosh(43.36+i*.58,.4,.35); thud(43.8+i*.58,.35,85)
whoosh(46.95,.2,.3); [put(fx,bell(m,1.2),47.5+.05*i,.2) for i,m in enumerate((88,96))]; whoosh(48.05,.28,.35); q=tt(.1); put(fx,np.sin(2*np.pi*760*q)*np.exp(-q*45)+.5*np.sin(2*np.pi*1830*q)*np.exp(-q*60),48.24,.45); pop(48.63,.3,300); whoosh(49.0,.2,.3)
for t0 in(49.28,49.5): pop(t0,.18,1100)
# --- risas y gritos (voces Kokoro) ---
try:
    from kokoro_onnx import Kokoro
    m=sys.argv[3]; k=Kokoro(m+'/k.onnx',m+'/voices.bin')
    def ha(v,txt,sp,pitch,t0,t1,g):
        a,_=k.create(txt,voice=v,speed=sp,lang='en-us'); a=resample_poly(a,200,int(100*pitch)); a=a[np.where(np.abs(a)>.02)[0][0]:]; n=int((t1-t0)*SR); a=np.tile(a,int(np.ceil(n/len(a))))[:n]*1.; f=int(.06*SR); a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f); put(fx,a,t0,g)
    ha('am_onyx','Ha ha ha ha ha ha ha!',1.25,1.0,3.3,5.35,.28); ha('af_bella','Ha ha ha ha ha ha!',1.35,1.12,3.45,5.35,.22); ha('bm_george','Ho ho ho ho ho!',1.3,.95,3.2,5.35,.2); ha('af_sky','He he he he he he!',1.4,1.35,3.6,5.35,.2)
    ha('bm_lewis','Ho ho ho! Ha ha ha ha ha ha!',1.2,.92,21.3,22.72,.38); ha('bm_lewis','Aaaaaah! Help! Aaaah!',1.0,1.05,41.8,43.2,.34); ha('am_onyx','Waaaah! Whoa!',1.0,1.1,42.0,43.2,.25)
    ha('af_bella','Yay! Woo hoo! Yay!',1.1,1.15,43.25,44.9,.22); ha('am_puck','Yeah! Woo! Hooray!',1.1,1.05,43.3,44.9,.22); ha('af_sky','Yay! Yay!',1.1,1.35,43.4,44.9,.2)
except Exception as e: print('sin risas:',e)
# --- mezcla ---
v,s=sf.read(sys.argv[1]); v=resample_poly(v,2,1); v=sosfilt(butter(2,75,'high',fs=SR,output='sos'),v); v=v+.22*bp(v,2500,7000); v/=np.abs(v).max(); v=np.tanh(1.7*v)/np.tanh(1.7); v=np.pad(v,(0,max(0,N-len(v))))[:N]
env=np.sqrt(np.maximum(lp(v**2,6),0)); duck=1-.45*np.clip(env/.12,0,1)
ir=nz(.7)*np.exp(-tt(.7)*7); ir/=np.sqrt((ir**2).sum()); wet=lambda x,g:x+g*fftconvolve(x,ir)[:len(x)]
mus,fx=wet(mus,.18)[:N],wet(fx,.12)[:N]
f=int(.03*SR); ch=[]
GUIA='--sinvoz' not in sys.argv
if not GUIA: v=v*0; duck=duck*0+1
for sgn in(-1,1):
    dl=int(.009*SR) if sgn>0 else 0; m2=np.roll(mus,dl)
    x=.92*v+.56*m2*duck+.62*fx*(1-.25*(1-duck)/.45); x[-f:]*=np.linspace(1,0,f); ch.append(np.tanh(x*.95))
o=np.stack(ch,1); sf.write(sys.argv[2],o/np.abs(o).max()*.95 if GUIA else o,SR); print(o.shape[0]/SR)
rm=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for a,b_ in((.1,3),(3.3,5.3),(21.4,22.7),(29.7,31),(33.3,33.8),(39.6,40.2),(42,44.5)): i,j=int(a*SR),int(b_*SR); print(a,'voz %.0f mus %.0f fx %.0f'%(rm(.92*v[i:j]),rm(.4*(mus*duck)[i:j]),rm(.62*fx[i:j])))
