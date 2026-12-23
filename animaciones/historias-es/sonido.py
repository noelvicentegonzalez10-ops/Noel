"""Mezcla de las historias: voz + musica + efectos. uso: sonido.py <pirata|luna> voz.wav salida.wav"""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
SR=48000; NOM=sys.argv[1]; TM=json.load(open(NOM+'.json')); D=TM['dur']; N=int(D*SR); rng=np.random.default_rng(4)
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


def coin(t,g=.25): put(fx,bell(95+rng.integers(0,6),.5),t,g); put(fx,bell(100+rng.integers(0,6),.6),t+.05,g)
def lluvia(a,b_,g): q=tt(b_-a); put(fx,bp(nz(b_-a),500,7000)*np.minimum(1,q/.3)*np.minimum(1,(b_-a-q)/.3),a,g)
def agua(a,d,g=.3): q=tt(d); put(fx,bp(nz(d),300,1800)*np.sin(np.pi*q/d)**.5*(1+.5*np.sin(q*37)),a,g); [plop(a+i*d/7,.25) for i in range(7)]
def cava(t): put(fx,bp(nz(.16)*np.exp(-tt(.16)*22),700,5000),t,.5); thud(t,.3,90)
def beep(t,f=1200,d=.09,g=.2): q=tt(d); put(fx,np.sin(2*np.pi*f*q)*np.minimum(1,(d-q)/.01)*np.minimum(1,q/.005),t,g)
def ring(t,g=.16): q=tt(.35); put(fx,(np.sin(2*np.pi*880*q)+np.sin(2*np.pi*1108*q))*(np.sin(2*np.pi*22*q)>0)*np.minimum(1,(.35-q)/.02),t,g)
def mal(t,g=.3): q=tt(.42); put(fx,lp(np.sign(np.sin(2*np.pi*130*q))+np.sign(np.sin(2*np.pi*137*q)),1800)*np.minimum(1,(.42-q)/.03),t,g*.5)
def muu(t,d=1.0,g=.5): q=tt(d); f=118+34*np.sin(np.pi*q/d)**.7-18*q/d; ph=np.cumsum(f+2.5*np.sin(2*np.pi*6*q))/SR; x=2*(ph%1)-1; a_=np.minimum(1,q/.12)*np.minimum(1,(d-q)/.25); put(fx,(bp(x,220,480)*1.3+bp(x,650,1000)*.7*np.sin(np.pi*q/d)+lp(x,200)*.4)*a_,t,g)
def motor(a,b_,g=.3): q=tt(b_-a); put(fx,(lp(nz(b_-a),500)*1.6+bp(nz(b_-a),2500,8000)*.35)*np.minimum(1,q/.15)*np.minimum(1,(b_-a-q)/.35),a,g)
def risa(t,f=1.0,g=.2):
    for i in range(6): q=tt(.11); ph=np.cumsum(f*(230-i*8)*(1-.15*q/.11))/SR; x=2*(ph%1)-1; put(fx,(bp(x,650,1100)+bp(x,1100,1700)*.6)*np.sin(np.pi*q/.11),t+i*.135,g)
def fan(t,ms,g=.3): 
    for i,m in enumerate(ms): put(mus,pl(m,.9),t+i*.09,g); put(mus,bell(m+12,.9),t+i*.09,g*.4)
def triste(t): 
    for i,(m,d) in enumerate(((67,.32),(66,.32),(65,.32),(64,.9))): q=tt(d); f=mf(m-12); ph=np.cumsum(f*(1+.012*np.sin(2*np.pi*5.5*q)*(q>.1)))/SR; put(mus,lp(2*(ph%1)-1,1100)*np.minimum(1,q/.03)*np.minimum(1,(d-q)/.06),t+.33*i,.32)
cortes=[]
if NOM=='pirata':
    comic(.1,5.2); comic(5.3,14.4); comic(14.5,19.3); put(mus,pad([45,52,57,60],4.6,.6),19.4,.7); comic(23.8,37.0,True); comic(37.2,40.2,True); put(mus,pad([48,60,64,67],2.2,.02),40.38,.5); fan(40.38,(72,76,79,84,88),.4); triste(41.55); fan(42.86,(48,),.4)
    boing(.2,.2); whoosh(1.42); cava(1.75); thud(1.75,.8,55); cava(2.15); cava(2.55); whoosh(2.84,.3,.3)
    for i in range(6): put(fx,bp(nz(.07)*np.exp(-tt(.07)*50),1500,8000),3.12+i*.13,.45)
    slide(4.05,300,140,.25,.2); pop(4.12,.3); tink(4.85,.3); whoosh(5.3); slide(7.05,500,900,.2,.15); [pop(8.15+.25*i,.35,500+150*i) for i in range(3)]; boing(9.3,.15)
    [cava(10.45+.31*i) for i in range(5)]; pop(12.23,.5); boing(12.27,.25); [pop(12.72+i*.05,.3,500+60*i) for i in range(10)]; [pop(13.55+i*.022,.2,400+rng.integers(0,900)) for i in range(34)]; boom(13.6,.35)
    lluvia(14.48,16.6,.05); q=tt(1.3); put(fx,sum(lp(2*((f*q)%1)-1,700) for f in (98,123,147))*np.minimum(1,q/.1)*np.minimum(1,(1.3-q)/.3),14.6,.13); risa(16.2,.8,.25); risa(17.62,.8,.10); tink(18.7,.35); whoosh(18.62,.3,.3)
    lluvia(19.35,23.75,.16); boom(20.10,.75); boom(22.4,.3); agua(21.6,2.0,.3); whoosh(23.75); tink(24.4,.3); pop(24.35,.5); [tink(25.1+.12*i,.12) for i in range(8)]; fan(25.85,(72,76,79,84),.25)
    whoosh(26.78); [thud(26.85+i*.105,.22,110) for i in range(18)]; risa(27.3,1.5,.13); risa(28.0,1.2,.12); [plop(28.1+i*.2,.35) for i in range(3)]; pop(29.75,.4); coin(29.8,.4); [coin(30.75+i*.09,.13) for i in range(22)]; whoosh(30.72)
    whoosh(32.64); [whoosh(32.8+.35*i,.25,.12) for i in range(3)]; slide(34.7,500,300,.3,.15); whoosh(35.45); whoosh(35.9,.35,.3); coin(36.36,.5); boing(36.36,.2); fan(36.4,(76,79,84),.25)
    whoosh(37.18); [tink(38.6+.3*i,.1) for i in range(5)]; whoosh(40.36,.4,.5); boom(40.4,.5); tink(40.5,.5); [pop(42.4,.2),pop(42.62,.2)]
else:
    comic(.1,4.9); comic(5.0,8.2); comic(8.4,14.3); put(mus,pad([45,52,57],2.6,.4),14.44,.8); comic(17.1,20.55); comic(20.65,25.5,True); comic(27.1,35.0,True); triste(35.75); put(mus,pad([57,60,64,69],2.6,.4),37.4,.6); comic(39.2,44.3); fan(45.5,(60,64,67,72),.3)
    motor(0,2.3,.5); whoosh(2.36); [beep(2.5+.4*i,900,.08,.16) for i in range(6)]; whoosh(4.9); mal(5.95,.35); thud(5.95,.6); whoosh(6.46); mal(7.5,.35); thud(7.5,.6); whoosh(8.24); fan(8.72,(76,79,84,88),.35); pop(8.72,.5); boing(8.75,.2)
    ring(9.65); risa(10.3,.85,.25); pop(12.75,.45); tink(12.8,.25); risa(14.0,.85,.12); [beep(14.5+i*1.0,1500,.03,.18) for i in range(3)]; [beep(15.0+i*1.0,1100,.03,.18) for i in range(2)]; boom(15.85,.35)
    whoosh(17.05); [pop(17.9+i*.048,.16,700+rng.integers(0,500)) for i in range(26)]; creak(17.3,.4,.35); creak(18.9,.5,.35)
    [put(fx,bp(nz(.05)*np.exp(-tt(.05)*50),2000,9000),19.72+i*.065,.4) for i in range(14)]; q=tt(1.1); put(fx,bp(nz(1.1),3000,12000)*(q/1.1)**1.5,19.75,.3); boom(20.85,.9); motor(20.8,27.75,.30); slide(20.85,250,1400,1.2,.13)
    whoosh(22.18,.4,.5); whoosh(22.6,.5,.4); whoosh(23.24,.3,.3); [beep(23.5+.12*i,1700+200*(i%3),.06,.13) for i in range(7)]; whoosh(24.48,.3,.3); muu(24.75,.85,.6); [pop(25.95,.2),pop(26.15,.2)]
    slide(27.05,1100,240,.75,.13); boom(27.83,.6); thud(27.85,.9); [beep(27.9+.22*i,1500,.09,.2) for i in range(5)]; whoosh(29.28); fan(29.5,(72,76,79),.2); fan(31.7,(72,76,79,84,88),.35); [pop(31.3,.5,200),pop(31.4,.5,240)]; risa(32.0,1.4,.12)
    [put(fx,bp(nz(.06)*np.exp(-tt(.06)*50),1200,7000),32.65+i*.16,.35) for i in range(7)]; whoosh(33.8); boing(34.15,.25); thud(34.3,.5)
    [put(fx,bp(nz(.12)*np.exp(-tt(.12)*20),2000,7000),35.15+.17*i,.2) for i in range(3)]; plop(35.75,.8); plop(36.15,.6); [pop(36.85,.2)]
    whoosh(39.15); pop(40.6,.45); fan(40.65,(76,81),.3); ring(41.35); fan(43.0,(72,76,79),.2); whoosh(44.42); muu(44.75,.95,.75)
v,r_=sf.read(sys.argv[2]); v=resample_poly(v,2,1); v=v[:N]; v=np.pad(v,(0,N-len(v))); v=sosfilt(butter(2,85,'high',fs=SR,output='sos'),v); v+=.25*bp(v,2500,6000); e=np.sqrt(np.convolve(v**2,np.ones(2400)/2400,'same')); v=v*np.clip((.10/(e+.02)),.6,1.6)**.35; v/=np.abs(v).max()
env=np.convolve((e>.012)*1.,np.hanning(9600)/np.hanning(9600).sum(),'same'); ir=nz(.4)*np.exp(-tt(.4)*10); ir/=np.sqrt((ir**2).sum()); wet=lambda x,g:x+g*fftconvolve(x,ir)[:len(x)]
m_,f_=wet(mus,.15)[:N],wet(fx,.12)[:N]; ch=[]; k_=int(.15*SR)
for g in (0,1): x=.95*v+.55*np.roll(m_,int(.008*SR)*g)*(1-.55*env)+.42*f_*(1-.35*env); x[-k_:]*=np.linspace(1,0,k_); ch.append(np.tanh(x*.9))
o=np.stack(ch,1); sf.write(sys.argv[3],o/np.abs(o).max()*.95,SR); r=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9); w=env>.6; print(NOM,'voz',r(v[w]),'mus',r((.55*m_*(1-.55*env))[w]),'fx',r((.42*f_*(1-.35*env))[w]))
