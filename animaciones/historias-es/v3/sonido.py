"""Mezcla de las historias: voz + musica + efectos. uso: sonido.py <pirata|luna|guardia> voz.wav salida.wav  (voz '-' = sin voz)"""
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
def mar(a,b_,g=.05):
    q=tt(b_-a); put(fx,bp(nz(b_-a),250,1600)*(.45+.55*np.sin(2*np.pi*q/4.3)**2)*np.minimum(1,q/.4)*np.minimum(1,(b_-a-q)/.4),a,g)
def llanto(t,n=3,f=1.0,g=.2):
    for i in range(n): q=tt(.38); ph=np.cumsum(f*(330-90*q/.38+14*np.sin(2*np.pi*9*q)))/SR; x=2*(ph%1)-1; put(fx,(bp(x,600,1200)+bp(x,1300,2200)*.4)*np.sin(np.pi*q/.38)**.7,t+i*.46,g)
def oh(t,g=.35): put(fx,bell(84,1.6),t,g*.5); put(mus,pad([45,51,57],1.5,.05),t,g*1.6)
def tensa(a,d,g=.6): put(mus,pad([45,52,53,57],d,.5),a,g)
def trueno(t,g=.8): put(fx,lp(nz(2.4),420)*np.exp(-tt(2.4)*1.7)*(1+.6*np.sin(tt(2.4)*19)),t,g*1.5); put(fx,bp(nz(.2)*np.exp(-tt(.2)*18),900,8000),t,g*.7)
def fuego_(a,b_,g=.03):
    put(fx,lp(nz(b_-a),700)*(1+.4*np.sin(tt(b_-a)*7)),a,g)
    for i in range(int((b_-a)*5)): put(fx,bp(nz(.02)*np.exp(-tt(.02)*220),1500,9000),a+(b_-a)*rng.random(),g*4*rng.random())
def paso(t,g=.2): put(fx,bp(nz(.05)*np.exp(-tt(.05)*70),500,3500),t,g); thud(t,g*.5,120)
def murmullo(a,d,g=.12):
    for k in range(9):
        f=110+22*k; q=tt(d); ph=np.cumsum(f*(1+.10*np.sin(q*(5+k)+k)))/SR; sil=np.clip(np.sin(q*(17+2.3*k)+k*2),0,1); put(fx,(bp(2*(ph%1)-1,400+70*k,1100+120*k))*sil*np.minimum(1,q/.15)*np.minimum(1,(d-q)/.2),a,g/2.2)
def clic(t): put(fx,bp(nz(.03)*np.exp(-tt(.03)*160),1500,9000),t,1.0); q=tt(.25); put(fx,(np.sin(2*np.pi*310*q)+.6*np.sin(2*np.pi*870*q)+.4*np.sin(2*np.pi*1930*q))*np.exp(-q*26),t+.004,.6); thud(t+.02,.7,75)
def cort(L): [whoosh(x,.3,.26) for x in L]
def boton_(t,g=.6): put(fx,bp(nz(.03)*np.exp(-tt(.03)*160),1500,9000),t,g); thud(t,g*.9,95); boing(t+.02,g*.16,240,.25)
def aplauso(a,d,g=.2):
    for i in range(int(d*55)): put(fx,bp(nz(.03)*np.exp(-tt(.03)*150),900,6000),a+d*rng.random(),g*(.4+.6*rng.random()))
def gaviota_(t,g=.3):
    for i in range(3): q=tt(.2); put(fx,bp(2*((np.cumsum(1500-700*q/.2+120*np.sin(q*90))/SR)%1)-1,1200,4500)*np.sin(np.pi*q/.2),t+.24*i,g)
def latido(t,g=.9): thud(t,g,46); thud(t+.16,g*.7,40)
def ducha_(a,b_,g=.12): q=tt(b_-a); put(fx,bp(nz(b_-a),900,9000)*np.minimum(1,q/.1)*np.minimum(1,(b_-a-q)/.1),a,g)
def bajo(a,b_,g=.10):
    q=tt(b_-a); put(fx,lp(nz(b_-a),350)*np.minimum(1,q/.3)*np.minimum(1,(b_-a-q)/.3),a,g*2)
    for i in range(int((b_-a)*2.2)):
        d=.06+.05*rng.random(); w=tt(d); f=350+500*rng.random(); put(fx,np.sin(2*np.pi*np.cumsum(f*(1+1.2*w/d))/SR)*np.sin(np.pi*w/d),a+(b_-a)*rng.random(),g*.9)
def silbido(t,ms,g=.12):
    for i,m in enumerate(ms): q=tt(.24); put(fx,np.sin(2*np.pi*(mf(m)*q+.004*np.sin(q*36)*mf(m)/60))*np.sin(np.pi*q/.24)**.6,t+.25*i,g)
def suave(a,d,g=.6): put(mus,pad([48,55,60,64],d,.4),a,g)
if NOM=='pirata':
    comic(.1,5.5); mar(0,22.5); comic(5.62,9.3); comic(10.84,14.6); triste(14.95); comic(16.4,18.7); comic(18.75,22.3); tensa(22.5,3.6,.8); put(mus,pad([48,60,64,67],2.4,.7),26.0,.6); fan(28.62,(60,64,67,72,76,79,84),.42); comic(28.95,35.4,True); comic(35.5,38.0,True); triste(38.1); fan(40.05,(72,76,79,84),.35); comic(41.0,43.85,True); tensa(45.6,1.6,.45); oh(48.2,.8); mar(26,49.6)
    boing(.2,.18); whoosh(1.62); whoosh(2.3,.2,.2); whoosh(3.05); thud(3.28,.8,55); [cava(3.45+.33*i) for i in range(3)]; whoosh(4.28,.3,.3)
    for i in range(6): put(fx,bp(nz(.07)*np.exp(-tt(.07)*50),1500,8000),4.6+i*.13,.5)
    slide(5.35,300,140,.22,.2); whoosh(5.6); [thud(5.75+.31*i,.14,120) for i in range(4)]; whoosh(7.42); [pop(7.6+.24*i,.14,300) for i in range(4)]; boing(8.1,.25); whoosh(9.3,.4,.4)
    whoosh(10.8); [cava(10.95+.33*i) for i in range(3)]; boing(11.92,.2,150); [cava(12.45+.28*i) for i in range(4)]; [pop(12.42+i*.07,.3,450+60*i) for i in range(10)]; whoosh(13.72); [pop(13.76+i*.02,.22,400+rng.integers(0,900)) for i in range(36)]; boom(13.8,.3)
    pop(14.62,.6,250); slide(14.62,250,800,.3,.2); thud(15.04,.9,58); tink(15.06,.3); llanto(15.3,2)
    whoosh(16.36); q=tt(1.3); put(fx,sum(lp(2*((f*q)%1)-1,700) for f in (98,123,147))*np.minimum(1,q/.1)*np.minimum(1,(1.3-q)/.3),16.4,.13); risa(17.7,.8,.22); whoosh(18.72,.4,.4); whoosh(21.15,.3,.3); tink(21.3,.4)
    lluvia(22.56,25.95,.17); boom(23.42,.95); boom(25.0,.3); agua(24.2,1.7,.3); whoosh(24.1); whoosh(25.92); tink(26.6,.3); pop(26.6,.5); whoosh(27.3,1.1,.45); [tink(28.7+.13*i,.13) for i in range(8)]
    whoosh(30.05); agua(30.15,.8,.35); [plop(30.2+.2*i,.35) for i in range(4)]; whoosh(31.26); [thud(31.3+i*.09,.22,110) for i in range(10)]; risa(31.4,1.5,.12); whoosh(32.14); [risa(32.2+.4*i,1+.25*i,.09) for i in range(4)]; [plop(32.3+.15*i,.25) for i in range(8)]
    whoosh(33.6); pop(33.9,.35); coin(34.85,.55); whoosh(35.46); [coin(35.55+i*.085,.13) for i in range(28)]; risa(36.6,.95,.15)
    whoosh(38.06); whoosh(39.3); whoosh(39.6,.4,.3); coin(40.02,.5); boing(40.02,.2); whoosh(41.0); tink(41.5,.15); whoosh(42.24); [thud(42.35+.24*i,.13,150) for i in range(4)]; whoosh(45.02,.5,.35); whoosh(46.42,.35,.3); [pop(46.6,.2),pop(46.85,.2)]; whoosh(48.15,.3,.3); tink(48.4,.35); whoosh(49.0,.25,.35); pop(49.3,.25)
elif NOM=='guardia':
    comic(.1,2.2); comic(3.75,6.3); comic(6.42,9.2); triste(9.5); put(mus,pad([40,47,52,55],3.0,.4),10.45,.8); comic(14.25,15.4); triste(17.0); comic(18.5,20.7); fan(21.0,(60,64,67,72,76,79,84),.4); tensa(22.6,1.6,.9); comic(24.75,26.25); put(mus,pad([45,52,57,60],2.0,.4),26.35,.7); [put(mus,bell(m,1.0),26.5+.42*i,.16) for i,m in enumerate((81,76,72,69))]; fan(28.4,(57,60,64),.3)
    tensa(30.4,2.8,.5); q=tt(2.1); put(mus,np.sin(2*np.pi*52*q)*(((q*2.2)%1)<.12),33.1,.6); tensa(36.2,1.8,.8); oh(38.3,.55)
    comic(40.95,43.5); comic(47.15,49.4); fan(50.0,(72,76,79,84),.3)
    fuego_(0,51,.022); whoosh(.35,.6,.25); thud(.12,.6,50)
    for i in range(14): beep(2.25+i*.093,900 if i%2 else 1250,.03,.16)
    slide(2.25,250,900,1.2,.10); pop(3.6,.35); whoosh(5.1,.3,.25); creak(5.35,.35,.3,70)
    whoosh(6.4); [tink(6.55+.08*i,.25) for i in range(6)]; coin(7.8,.3); risa(8.35,.8,.16); whoosh(9.2,.25,.3); thud(9.72,.5)
    whoosh(10.42); trueno(10.5,.9); agua(10.5,1.8,.55); lluvia(10.42,13.1,.10); trueno(11.9,.5); [plop(12.4+.3*i,.25) for i in range(3)]; whoosh(13.2,.25,.3); [put(fx,bp(2*((np.cumsum(520+500*np.sin(np.pi*tt(.13)/.13))/SR)%1)-1,900,2600)*np.sin(np.pi*tt(.13)/.13),13.86+.17*i,.45) for i in range(2)]; mar(13.2,14.2,.12)
    whoosh(14.2); [put(fx,bp(nz(.09)*np.exp(-tt(.09)*30),2500,9000),14.5+.35*i,.18) for i in range(3)]; boing(15.45,.2); whoosh(16.2); [put(fx,bp(nz(.09)*np.exp(-tt(.09)*30),2500,9000),16.4+.22*i,.16) for i in range(3)]; whoosh(17.5,.25,.25); triste
    whoosh(18.44); murmullo(18.45,2.3,.34); whoosh(20.72); creak(20.92,.3,.4); [coin(21.05+.07*i,.16) for i in range(16)]
    whoosh(22.34); creak(22.7,.45,.55,60); q=tt(1.3); ph=np.cumsum(62+14*np.sin(q*9)+9*np.sin(q*47))/SR; put(fx,np.tanh(3*lp(2*(ph%1)-1,520))*np.sin(np.pi*q/1.3)**.5,22.8,.42); [thud(22.85+.16*i,.35,55) for i in range(6)]
    whoosh(24.16); creak(24.5,.3,.35); pop(24.9,.4); q=tt(1.1); put(fx,bp(nz(1.1),300,2600)*np.sin(np.pi*q/1.1)*(1+.6*np.sin(q*60*(1+q))),25.1,.30); [plop(25.7+.12*i,.3) for i in range(3)]
    whoosh(26.3); [put(fx,sum(np.sin(2*np.pi*f*tt(.05)) for f in (4100,4350))*np.sin(np.pi*tt(.05)/.05)*(np.sin(2*np.pi*70*tt(.05))>0),26.45+.42*i+.07*j,.05) for i in range(5) for j in range(3)]; creak(27.6,.3,.2,80)
    whoosh(28.36); thud(29.6,.6); thud(30.0,.5); whoosh(30.36); [put(fx,bell(93+rng.integers(0,8),.18),31.75+.075*i,.13) for i in range(17)]; tink(30.85,.3)
    whoosh(33.1); put(fx,bp(nz(.35)*np.sin(np.pi*tt(.35)/.35),1200,5000),33.6,.28); creak(34.5,.85,.5,45); clic(35.42)
    whoosh(36.1,.3,.2); creak(36.35,1.9,.75,52); thud(38.2,.5,48)
    boing(39.95,.22); [paso(39.95+.24*i,.22) for i in range(4)]; whoosh(41.0,.3,.25); whoosh(44.15,.3,.25); [pop(x,.16) for x in (45.3,45.55,46.25,46.45,46.98)]
    [put(fx,sum(np.sin(2*np.pi*f*tt(.05)) for f in (4100,4350))*np.sin(np.pi*tt(.05)/.05)*(np.sin(2*np.pi*70*tt(.05))>0),46.6+.07*j,.05) for j in range(3)]
    creak(47.35,2.2,.65,50); thud(49.7,1.0,46); put(fx,lp(nz(.5),700)*np.exp(-tt(.5)*9),49.7,.7); pop(50.15,.18)
    if sys.argv[2]=='-': comic(15.4,16.9); put(mus,pad([45,52,57,60],2.2,.4),39.9,.0)
elif NOM=='cola':
    comic(.1,3.5); triste(4.6); comic(5.8,9.5); tensa(9.7,1.9,.5); comic(13.0,16.2); mal(16.35,.2); suave(17.4,2.9,.6); fan(19.0,(60,64,67),.25); comic(20.6,22.6,True); [put(mus,bell(m,1.1),22.75+.24*i,.28) for i,m in enumerate((72,72,72,77,76,74))]; tensa(24.3,4.8,.7); comic(29.4,34.2); oh(36.4,.5); comic(37.9,39.7); triste(40.35); comic(42.95,45.3)
    cort((5.7,9.6,12.95,17.3,20.5,22.7,24.2,29.3,34.4,40.2)); murmullo(0,3.5,.10); murmullo(18.0,2.5,.30); murmullo(20.5,2.1,.18)
    pop(2.35,.2); pop(5.1,.2); pop(7.35,.3); lluvia(10.3,11.05,.22); trueno(10.45,.45); put(fx,bp(nz(1.8),300,900)*np.sin(np.pi*tt(1.8)/1.8),11.05,.18); tink(11.4,.25); tink(11.9,.2)
    [coin(13.3+.33*i,.2) for i in range(7)]; boing(16.4,.2); slide(17.8,200,900,1.6,.08); put(fx,bp(nz(1.6),3000,9000),20.8,.05); pop(21.0,.3); [boing(20.9+.3*i,.07,320,.2) for i in range(5)]; aplauso(22.8,1.3,.16)
    [latido(26.15+.57*i,.8) for i in range(4)]; paso(28.5); paso(28.75); [thud(29.95+.35*i,.3,120) for i in range(4)]; pop(31.4,.25); boing(34.95,.25); pop(35.9,.2); mal(36.95,.18); slide(37.85,500,220,.3,.12); creak(38.0,.3,.15); [pop(x,.14) for x in (41.0,41.3,42.0,42.2)]; [paso(43.0+.26*i) for i in range(6)]
elif NOM=='cuadro':
    fan(.05,(60,64,67),.3); comic(.5,3.6); mal(3.85,.16); triste(4.6); comic(5.65,8.0); fan(8.45,(72,76,79,84),.4); triste(10.0); triste(11.2); comic(12.85,15.5); comic(15.6,17.5); suave(17.7,2.4,.6); comic(20.1,22.2); tensa(22.4,3.3,.8); comic(25.9,27.3); comic(27.45,31.6); comic(31.9,35.3); oh(35.5,.5); tensa(37.0,3.7,.6); oh(40.95,.5); fan(42.6,(60,64,67,72,76),.4); comic(43.4,45.2)
    fuego_(0,45.2,.018); cort((5.55,9.95,12.75,17.65,22.35,27.4,31.75,35.4,40.85)); [tink(1.6+.09*i,.12) for i in range(5)]; [coin(2.0+.12*i,.12) for i in range(8)]; pop(7.4,.2); aplauso(8.4,1.5,.24); llanto(10.0,4,1.0,.18); [plop(10.3+.3*i,.2) for i in range(5)]; pop(15.6,.2); tink(16.9,.3); murmullo(17.7,2.8,.14)
    slide(20.72,900,250,.3,.12); thud(21.02,.8); pop(21.42,.3); slide(21.62,900,250,.25,.12); thud(21.9,.8)
    [paso(22.5+.22*i,.18) for i in range(5)]; put(fx,bp(nz(.35)*np.sin(np.pi*tt(.35)/.35),1200,5000),23.8,.2); creak(25.6,.3,.45); [paso(26.1+.12*i,.25) for i in range(9)]; whoosh(26.6,.5,.35)
    [paso(28.4+.28*i,.25) for i in range(8)]; [tink(28.5+.56*i,.08) for i in range(4)]; pop(31.85,.35); [plop(33.4,.2),plop(34.4,.2)]; [pop(x,.13) for x in (36.4,37.9,38.2,39.8,40.3)]; boom(40.98,.3); thud(42.95,.6); [coin(42.7+.07*i,.2) for i in range(20)]; risa(43.9,1.2,.13)
elif NOM=='casa':
    def ronq(t,g=.4,d=.62):   # ronquido: inspira con vibracion y suelta aire
        q=tt(d); f=62+16*np.sin(np.pi*q/d); ph=np.cumsum(f)/SR; x=lp((2*(ph%1)-1)*(.55+.45*np.sin(2*np.pi*23*q)),900)+.5*bp(nz(d),200,1400); put(fx,x*np.sin(np.pi*q/d)**.8,t,g); q=tt(.42); put(fx,bp(nz(.42),700,3200)*np.sin(np.pi*q/.42)**1.5,t+d+.04,g*.35)
    def uuu(t,d,g=.16,f=300): q=tt(d); p=np.cumsum(f*(1+.5*np.sin(np.pi*q/d))+9*np.sin(2*np.pi*6.5*q))/SR; put(fx,(np.sin(2*np.pi*p)+.35*np.sin(4*np.pi*p))*np.sin(np.pi*q/d)**.7,t,g)
    def spray(t,d=.16,g=.2): q=tt(d); put(fx,bp(nz(d),900,4200)*np.sin(np.pi*q/d),t,g)
    comic(.1,2.0); oh(2.1,.4); tensa(3.35,3.6,.7); comic(7.15,9.0,True); suave(9.1,1.5,.6); tensa(10.62,4.0,1.0); oh(14.74,.5); comic(16.85,18.1); tensa(18.25,2.1,.7); comic(20.4,24.0); tensa(24.1,1.8,.8); comic(26.05,27.8); tensa(27.9,1.7,.7); comic(29.7,31.4); triste(31.6); triste(33.1); comic(34.6,37.6); fan(38.15,(60,64,67,72),.35); comic(39.1,40.9,True); oh(41.0,.35)
    [whoosh(x,.45,.07) for x in (3.3,7.1,9.08,11.35,13.35,15.62,16.8,18.2,20.36,22.08,24.1,25.98,27.88,29.68,31.48,34.5,36.58,37.62)]; murmullo(3.4,3.3,.16); [paso(3.45+.17*i,.24) for i in range(20)]; [uuu(3.5+.8*i,.6,.05,520+60*i) for i in range(4)]; [paso(7.15+.24*i) for i in range(4)]; pop(8.12,.3); coin(8.2,.25)
    [ronq(x,.16) for x in (9.2,)]; thud(10.62,.5,50); mal(10.64,.2); [tink(10.0+.33*i,.04) for i in range(2)]; creak(11.75,1.25,.6,70); uuu(13.45,1.1,.14); boom(14.74,.75); crack(14.76,.2); [pop(x,.16) for x in (15.97,16.52)]; pop(17.4,.25,300); slide(17.45,500,220,.4,.12)
    uuu(18.3,1.0,.12); [(whoosh(20.55+.32*i,.4,.35),thud(21.05+.32*i,.55,110),creak(21.06+.32*i,.12,.2,140)) for i in range(3)]; boing(22.15,.18); slide(23.32,480,200,.4,.12); [spray(24.3+.215*i) for i in range(7)]; uuu(24.2,1.2,.06,260)
    [spray(26.12+.12*i,.09,.16) for i in range(9)]; coin(27.0,.28); slide(27.2,420,180,.4,.12); [uuu(27.92+.42*i,.6,.17,480+70*(i%2)) for i in range(4)]; [ronq(29.72+.9*i,.62,.5) for i in range(2)]; whoosh(30.5,.6,.35); whoosh(31.2,.5,.3)
    [ronq(31.9+1.25*i,.20) for i in range(2)]; [pop(x,.12) for x in (32.9,33.9)]; pop(34.97,.35); creak(35.2,.2,.2,150); thud(35.65,.35,130); [paso(36.65+.2*i,.12) for i in range(5)]; whoosh(37.95,.3,.35); thud(38.12,.95); crack(38.14,.25); [pop(x,.14) for x in (40.05,40.3)]; ronq(40.95,.3,.6)
elif NOM=='presa':
    def viento(a,d,g=.05,lo=250,hi=1200): q=tt(d); put(fx,bp(nz(d),lo,hi)*np.sin(np.pi*q/d)**.6*(1+.5*np.sin(q*3.1)),a,g)
    def lluviaS(a,b_,g=.09): q=tt(b_-a); put(fx,bp(nz(b_-a),1500,8500)*np.minimum(1,q/.3)*np.minimum(1,(b_-a-q)/.25),a,g)
    def trueno(t,g=.8): q=tt(1.7); put(fx,lp(nz(1.7),210)*np.exp(-q*2.2)*(1+.6*np.sin(q*37)),t,g*2.2); put(fx,bp(nz(.25)*np.exp(-tt(.25)*16),400,7000),t,g*.5)
    def fuegoS(a,b_,g=.10): q=tt(b_-a); put(fx,lp(nz(b_-a),500)*(1+.6*np.sin(q*31))*np.minimum(1,q/.1)*np.minimum(1,(b_-a-q)/.15),a,g*1.8)
    [whoosh(round(x-d/2,2),d,g) for x,d,g in [(1.3, 0.6, 0.12), (2.7, 0.6, 0.12), (4.58, 0.75, 0.24), (6.25, 0.8, 0.42), (7.72, 0.45, 0.12), (9.18, 0.35, 0.12), (10.07, 0.45, 0.12), (11.32, 0.45, 0.12), (12.6, 0.6, 0.12), (14.7, 0.6, 0.12), (16.2, 0.4, 0.12), (17.4, 0.5, 0.12), (19.58, 0.55, 0.12), (20.75, 0.5, 0.12), (22.73, 0.8, 0.42), (24.73, 0.45, 0.12), (26.67, 0.55, 0.12), (28.33, 0.45, 0.12), (30.23, 0.65, 0.42), (32.55, 0.8, 0.42), (34.7, 0.6, 0.42), (36.4, 0.8, 0.42), (39.2, 0.6, 0.12), (40.98, 0.8, 0.42), (43.45, 0.5, 0.12), (46.72, 0.8, 0.42), (48.5, 0.6, 0.12), (50.65, 0.6, 0.12), (51.92, 0.75, 0.42), (53.72, 0.65, 0.42), (55.75, 0.4, 0.24), (57.2, 0.5, 0.24), (59.62, 0.65, 0.12)]]
    def agua(a,b_,g=.2,lo=180,hi=2600): q=tt(b_-a); put(fx,(bp(nz(b_-a),lo,hi)+.5*lp(nz(b_-a),240))*(1+.25*np.sin(q*7.3)+.15*np.sin(q*17.1))*np.minimum(1,q/.35)*np.minimum(1,(b_-a-q)/.35),a,g)
    def chof(t,g=.5): q=tt(.9); put(fx,bp(nz(.9),350,5200)*np.exp(-q*5)*np.minimum(1,q/.012),t,g); thud(t,g*.8,75)
    def gota(t,f=900,g=.16): q=tt(.12); put(fx,np.sin(2*np.pi*(f*q+f*3.2*q*q))*np.exp(-q*28),t,g)
    comic(.05,2.8,True); comic(2.9,6.2); comic(6.3,10.0,True); tensa(10.1,2.7,.7); tensa(12.8,1.9,1.0); comic(14.8,17.4,True); comic(17.5,19.4); tensa(19.6,3.0,1.1); comic(22.6,26.6,True); tensa(26.8,3.2,.9); tensa(30.2,2.0,1.1); tensa(32.2,4.4,1.3); fan(36.8,(60,64,67),.3); comic(37.3,40.6); comic(41,46.6,True); comic(47,49); tensa(49.0,4.5,.9); tensa(53.6,1.9,1.2); fan(55.75,(60,64,67,72),.45); comic(57,60.1,True)
    [put(fx,bp(nz(.13)*np.sin(np.pi*tt(.13)/.13),1500,6000),x,.10) for x in list(np.arange(.1,1.6,.24))+list(np.arange(10.3,12.3,.24))]; agua(0,6.2,.035,300,1800); viento(3.0,1.3,.10,120,700); put(fx,np.sin(2*np.pi*110*tt(1.2))*np.sin(np.pi*tt(1.2)/1.2),3.1,.10); fan(4.95,(67,72,76),.35); [pop(5.0+.13*i,.18) for i in range(5)]
    [paso(6.05+.27*i,.26) for i in range(5)]; pop(8.0,.25); [thud(x,.2,110) for x in (8.06,8.62,9.02,9.31)]; boing(9.4,.1); tink(11.75,.3); tink(12.1,.3); boom(13.4,.3); viento(12.6,2.0,.12,150,800); [thud(x,.2,110) for x in (15.2,15.7,16.3,16.7)]; pop(18.1,.2,300); gota(18.75,500,.3)
    lluviaS(19.6,40.8,.10); lluviaS(46.9,56.5,.10); viento(19.6,21.0,.10,170,1000); [trueno(x,g) for x,g in ((20.15,.9),(21.65,.5),(30.55,.7),(33.25,.8),(35.35,.7),(54.25,.6))]; agua(20.6,23.0,.10); [gota(20.8+.2*i,420+70*i,.12) for i in range(8)]
    risa(23.3,.12); risa(25.3,.12); [put(fx,np.sin(2*np.pi*(196*tt(.5)))*np.sin(np.pi*tt(.5)/.5)*.7+np.sin(2*np.pi*(247*tt(.5)))*np.sin(np.pi*tt(.5)/.5)*.5,x,.14) for x in (25.35,26.0)]
    [gota(27.0+.21*i,380+60*(i%3),.18) for i in range(6)]; agua(27.0,28.6,.08); boom(28.63,.8); chof(28.65,.6); crack(28.65,.3); creak(28.8,.8,.35,70); chof(29.55,.4); llanto(29.0,2,.4,.07); agua(29.9,32.7,.42,120,3200); boom(30.4,.5)
    agua(32.4,36.8,.40,60,900); viento(32.8,4.0,.24,500,3500); boom(35.2,.6); whoosh(39.75,.5,.4); [put(fx,bell(b,.9),x,.16) for x,b in ((40.05,91),(40.3,96),(40.5,99))]
    agua(41.0,46.8,.09,900,6000); [gota(41.6+.37*i,700+90*(i%4),.10) for i in range(9)]; [put(fx,np.sin(2*np.pi*np.cumsum(620+260*np.sin(np.pi*tt(.16)/.16))/SR)*np.sin(np.pi*tt(.16)/.16),x,.16) for x in (42.2,42.4,46.1)]; [gota(45.0+.17*i,300+50*(i%3),.24) for i in range(9)]
    agua(48.9,51.9,.34,140,2600); viento(50.6,1.2,.3,90,700); agua(51.8,53.8,.50,100,3400); boom(52.0,.6); agua(53.5,56.6,.45,80,2600); boom(54.45,1.1); chof(54.46,.8); trueno(54.45,.6); creak(54.7,.9,.3,60)
    agua(57.0,59.6,.18); [whoosh(57.5+.45*i,.4,.2) for i in range(3)]; llanto(57.8,2,.35,.08); slide(58.2,.8,1100,300,.12); chof(58.95,.6); [gota(59.1+.11*i,330-30*i,.3) for i in range(4)]; risa(58.5,.12); put(fx,bell(96,.7),59.6,.14)
elif NOM=='arena':
    def viento(a,d,g=.05,lo=250,hi=1200): q=tt(d); put(fx,bp(nz(d),lo,hi)*np.sin(np.pi*q/d)**.6*(1+.5*np.sin(q*3.1)),a,g)
    def lluviaS(a,b_,g=.09): q=tt(b_-a); put(fx,bp(nz(b_-a),1500,8500)*np.minimum(1,q/.3)*np.minimum(1,(b_-a-q)/.25),a,g)
    def trueno(t,g=.8): q=tt(1.7); put(fx,lp(nz(1.7),210)*np.exp(-q*2.2)*(1+.6*np.sin(q*37)),t,g*2.2); put(fx,bp(nz(.25)*np.exp(-tt(.25)*16),400,7000),t,g*.5)
    def fuegoS(a,b_,g=.10): q=tt(b_-a); put(fx,lp(nz(b_-a),500)*(1+.6*np.sin(q*31))*np.minimum(1,q/.1)*np.minimum(1,(b_-a-q)/.15),a,g*1.8)
    [whoosh(round(x-d/2,2),d,g) for x,d,g in [(1.3, 0.6, 0.12), (2.8, 0.6, 0.12), (4.53, 0.65, 0.12), (5.97, 0.75, 0.24), (7.43, 0.45, 0.12), (9.28, 0.45, 0.12), (10.9, 0.6, 0.12), (13.05, 0.5, 0.12), (15.15, 0.5, 0.12), (16.75, 0.5, 0.12), (18.15, 0.5, 0.12), (20.33, 0.8, 0.42), (22.25, 0.7, 0.42), (24.95, 0.7, 0.42), (27.65, 0.5, 0.12), (30.3, 0.6, 0.12), (31.95, 0.5, 0.12), (33.9, 0.6, 0.12), (35.65, 0.7, 0.12), (37.35, 0.7, 0.42), (39.7, 0.8, 0.42), (41.7, 0.6, 0.24), (44.1, 0.4, 0.12), (45.42, 0.65, 0.42), (47.95, 0.5, 0.12), (49.55, 0.5, 0.12), (51.6, 0.8, 0.42), (53.23, 0.55, 0.12), (54.65, 0.5, 0.12), (56.52, 0.45, 0.12), (58.08, 0.55, 0.42), (59.4, 0.4, 0.12), (61.1, 0.4, 0.42), (62.35, 0.8, 0.42), (64.78, 0.45, 0.42)]]
    def ruido(a,b_,g,lo,hi,mod=0): q=tt(b_-a); put(fx,bp(nz(b_-a),lo,hi)*(1+mod*np.sin(2*np.pi*11*q))*np.minimum(1,q/.2)*np.minimum(1,(b_-a-q)/.2),a,g)
    def pito(t,d=.7,g=.2): q=tt(d); put(fx,sum(np.sin(2*np.pi*f*(1+.004*np.sin(2*np.pi*6*q))*q) for f in (622,740,932))/3*np.minimum(1,q/.05)*np.minimum(1,(d-q)/.12)+.12*bp(nz(d),1500,5000)*np.minimum(1,q/.05)*np.minimum(1,(d-q)/.12),t,g)
    def tren(a,b_,v0,v1,g=.2):
        x=a
        while x<b_: k=(x-a)/(b_-a); put(fx,bp(nz(.13),180,1500)*np.exp(-tt(.13)*30),x,g); put(fx,bp(nz(.1),300,2400)*np.exp(-tt(.1)*40),x+.09,g*.7); x+=1/(v0+(v1-v0)*k)
    comic(.05,2.8,True); comic(2.9,5.4); comic(5.6,9.2,True); tensa(9.3,1.6,.6); comic(11,12.9); tensa(13.0,2.1,1.0); comic(15.2,18.1,True); comic(18.2,20.2); tensa(20.4,4.4,1.1); comic(25,30,True); tensa(30.2,3.5,.9); tensa(33.8,3.4,1.2); tensa(37.3,4.2,1.3); fan(41.7,(60,64,67),.3); comic(42.2,45.1); comic(45.4,51.5,True); comic(51.8,53.2); tensa(53.3,3.2,.9); fan(56.6,(60,64,67),.4); tensa(58.1,2.1,1.3); fan(60.35,(60,64,67,72),.45); comic(61.2,62.2); comic(62.4,65.0,True)
    ruido(0,2.8,.16,1800,7000,.2); tink(.3,.2); pito(3.4,.8,.20); fan(4.9,(67,72,76),.35); [pop(4.9+.13*i,.18) for i in range(5)]; ruido(9.4,10.6,.10,1800,7000,.2)
    [paso(5.95+.26*i,.26) for i in range(6)]; pop(7.4,.25); [thud(x,.2,110) for x in (7.6,8.05,8.8,9.0)]; boing(9.3,.1); [paso(10.62+.13*i,.16) for i in range(4)]; ruido(11.5,12.8,.18,1800,7000,.2); thud(13.03,.4,130); boom(14.1,.3); viento(13.0,2.2,.14,150,800); [thud(x,.2,110) for x in (15.7,16.2,17.3)]; slide(17.3,.5,900,500,.1); pop(19.0,.2,300)
    viento(20.0,25.5,.26,170,1100); viento(51.6,9.4,.22,170,1100); boom(20.65,.9); pito(21.2,.7,.16); tren(20.5,30.2,5,5,.17); ruido(20.5,45.2,.05,60,300)
    risa(26.5,.14); risa(27.2,.14); [put(fx,bell(b,.7),x,.14) for x,b in ((28.6,93),(28.9,97),(29.2,100))]; creak(30.55,1.1,.4,210); ruido(30.6,33.6,.20,900,5200,.7); [slide(x,.35,700,1500,.10) for x in (30.7,31.1,31.5)]; slide(32.45,1.1,1000,320,.18); crack(33.75,.35); pop(33.8,.3,240); boom(34.3,.5); tren(34.3,37.2,4,15,.24); viento(34.3,3.0,.3,300,2600); llanto(35.0,2,.4,.07)
    boom(38.3,1.0); ruido(37.6,41.6,.50,40,420,.4); viento(38.0,3.6,.26,400,3000); boom(39.3,.7); boom(40.8,.9); tren(41.7,45.2,2.6,2.4,.14); whoosh(44.45,.5,.4); [put(fx,bell(b,.9),x,.16) for x,b in ((44.7,91),(44.95,96),(45.12,99))]
    [tink(47.1+.35*i,.1) for i in range(4)]; slide(48.6,.55,1500,300,.24); [thud(48.7+.15*i,.45,90) for i in range(4)]; boom(49.24,.7); boing(49.26,.14); risa(49.4,.12); ruido(49.65,50.4,.28,1800,7500); [paso(50.6+.23*i,.26) for i in range(5)]
    creak(51.9,1.0,.3,190); ruido(51.9,54.7,.16,900,5200,.7); [slide(x,.3,700,1400,.08) for x in (52.1,52.6,53.1)]; crack(54.28,.5); thud(54.3,.6,120); ruido(54.7,60.5,.26,2000,8000,.2); boom(56.55,.9); creak(56.55,.4,.25,320); tren(56.6,62.5,2.5,15,.24); pito(57.3,.7,.2)
    ruido(58.1,61.4,.55,40,420,.4); viento(58.2,2.6,.26,400,3000); boom(60.05,1.2); trueno(60.05,.6); pito(61.0,1.0,.24); [pop(61.1+.13*i,.18) for i in range(5)]
    slide(62.2,.5,1100,250,.16); boom(62.75,.5); llanto(63.3,3,.4,.10); [put(fx,bell(b,.6),x,.10) for x,b in ((64.4,98),(64.6,101))]; pop(64.9,.2)
elif NOM=='bola':
    def viento(a,d,g=.05,lo=250,hi=1200): q=tt(d); put(fx,bp(nz(d),lo,hi)*np.sin(np.pi*q/d)**.6*(1+.5*np.sin(q*3.1)),a,g)
    def lluviaS(a,b_,g=.09): q=tt(b_-a); put(fx,bp(nz(b_-a),1500,8500)*np.minimum(1,q/.3)*np.minimum(1,(b_-a-q)/.25),a,g)
    def trueno(t,g=.8): q=tt(1.7); put(fx,lp(nz(1.7),210)*np.exp(-q*2.2)*(1+.6*np.sin(q*37)),t,g*2.2); put(fx,bp(nz(.25)*np.exp(-tt(.25)*16),400,7000),t,g*.5)
    def fuegoS(a,b_,g=.10): q=tt(b_-a); put(fx,lp(nz(b_-a),500)*(1+.6*np.sin(q*31))*np.minimum(1,q/.1)*np.minimum(1,(b_-a-q)/.15),a,g*1.8)
    [whoosh(round(x-d/2,2),d,g) for x,d,g in [(1.23, 0.55, 0.12), (2.77, 0.75, 0.12), (4.03, 0.65, 0.42), (5.47, 0.75, 0.42), (7.65, 0.7, 0.24), (9.28, 0.55, 0.12), (10.97, 0.45, 0.12), (12.07, 0.45, 0.12), (13.68, 0.55, 0.12), (15.2, 0.7, 0.12), (17.27, 0.55, 0.12), (18.85, 0.5, 0.12), (20.52, 0.45, 0.12), (22.73, 0.65, 0.12), (23.98, 0.45, 0.12), (26.42, 0.8, 0.42), (28.75, 0.5, 0.12), (30.6, 0.5, 0.12), (32.48, 0.55, 0.12), (34.65, 0.7, 0.12), (37.7, 0.8, 0.42), (39.95, 0.5, 0.42), (41.6, 0.8, 0.42), (44.5, 0.6, 0.12), (46.72, 0.8, 0.42), (50.17, 0.45, 0.12), (51.9, 0.8, 0.42), (53.55, 0.7, 0.12), (56.3, 0.6, 0.12), (58.2, 0.6, 0.12), (59.67, 0.55, 0.12), (61.38, 0.35, 0.12), (62.23, 0.45, 0.12)]]
    def soldar(a,b_,g=.16): q=tt(b_-a); put(fx,bp(nz(b_-a),2200,9500)*(.45+.55*(np.sin(q*173)*np.sin(q*61+1)>0))*np.minimum(1,q/.04)*np.minimum(1,(b_-a-q)/.2),a,g); put(fx,np.sign(np.sin(2*np.pi*100*q))*np.minimum(1,(b_-a-q)/.2),a,g*.12)
    def gemido(t,d=.9,g=.3): creak(t,d,g,62); put(fx,lp(nz(d),160)*np.sin(np.pi*tt(d)/d),t,g*1.6)
    comic(.05,3.6,True); comic(3.7,7.5); comic(7.6,12.1,True); tensa(12.2,3.0,.7); tensa(15.4,1.9,1.0); comic(17.2,20.6,True); comic(20.7,22.7); tensa(22.9,3.2,1.1); comic(26.5,30.5,True); tensa(30.7,3.3,.9); tensa(34.4,3.0,1.1); tensa(37.6,4.0,1.3); fan(41.9,(60,64,67),.3); comic(42.4,46.4); comic(46.8,51.5,True); comic(52,53.7); tensa(53.8,2.0,.9); tensa(56.0,1.9,1.2); fan(58.35,(60,64,67,72),.45); comic(59.5,62.5,True)
    soldar(0,3.5); soldar(62.15,62.6); creak(1.6,.8,.12,90); viento(3.9,1.7,.14,200,1500); viento(4.2,1.2,.08,1200,5000)
    [put(fx,np.sin(2*np.pi*(180+20*tt(2.2))*tt(2.2))*np.sin(np.pi*tt(2.2)/2.2),5.3,.04)]; put(fx,bell(88,.8),7.35,.2); risa(6.3,.08)
    [paso(7.6+.27*i,.26) for i in range(5)]; pop(9.6,.25); [thud(x,.2,110) for x in (9.75,10.35,10.96,11.65)]; boing(11.7,.1); [(tink(x,.3),creak(x,.16,.12,300)) for x in (13.75,14.3,14.8)]; put(fx,bell(98,.7),14.75,.12); boom(15.9,.3)
    viento(15.0,2.2,.12,150,800); [thud(x,.2,110) for x in (17.6,18.1,18.9,19.7)]; tink(20.5,.3); pop(21.3,.2,300)
    lluviaS(22.9,46.7,.10); lluviaS(51.9,58.8,.10); viento(22.9,23.6,.12,170,1000); viento(51.9,6.6,.12,170,1000); [trueno(x,g) for x,g in ((23.45,.9),(25.4,.5),(35.25,.8),(36.6,.9),(38.95,.5),(54.0,.5))]
    [put(fx,np.sin(2*np.pi*(55*np.exp(-tt(.14)*9)+48)*tt(.14))*np.exp(-tt(.14)*16),x,.5) for x in np.arange(26.6,30.5,.4245)]; risa(27.0,.12); risa(28.2,.12); risa(29.5,.12)
    slide(30.7,1.6,500,1100,.08); [tink(30.8+.18*i,.12) for i in range(9)]; crack(32.6,.35); tink(32.6,.4)
    put(fx,lp(nz(2.0),260)*np.sin(np.pi*tt(2.0)/2.0),32.5,.7); [put(fx,bell(b,.5),32.7+.17*i,.09) for i,b in enumerate((60,66,59,69,62,71,58,67))]; boom(34.4,.4); [gemido(x) for x in (33.2,34.8,36.0,37.0)]; llanto(35.6,2,.4,.08)
    viento(37.7,4.2,.34,90,900); viento(38.4,3.4,.2,900,5000); boom(41.0,.4); whoosh(45.05,.5,.4); [put(fx,bell(b,.9),x,.16) for x,b in ((45.4,91),(45.7,96),(46.0,99))]
    [(whoosh(47.5+1.5*i,.55,.2),creak(48.1+1.5*i,.4,.10,320)) for i in range(2)]; risa(48.6,.12); thud(50.4,.5,120); creak(50.5,.5,.25,220); pop(51.1,.3)
    [put(fx,np.sin(2*np.pi*(2900+700*np.sin(2*np.pi*11*tt(.2)))*tt(.2))*np.sin(np.pi*tt(.2)/.2),x,.025) for x in (47.1,48.0,49.4,50.9,59.8,61.0)]
    gemido(53.6,1.2,.4); whoosh(54.9,.7,.4); gemido(55.1,.9,.3); viento(55.9,1.6,.5,90,1500); boom(56.62,1.0); trueno(56.62,.7); [(whoosh(x,.55,.3),creak(x+.1,.5,.25,70)) for x in (56.7,57.45,58.2)]
    viento(59.6,2.2,.16,300,2500); [whoosh(x,.45,.3) for x in (59.9,60.4,60.9)]; [put(fx,bell(b,.4),60.6+.09*i,.08) for i,b in enumerate((72,65,69,60,64,57))]; risa(60.5,.14); put(fx,bell(96,.7),61.7,.14)
elif NOM=='muro':
    def viento(a,d,g=.05,lo=250,hi=1200): q=tt(d); put(fx,bp(nz(d),lo,hi)*np.sin(np.pi*q/d)**.6*(1+.5*np.sin(q*3.1)),a,g)
    def lluviaS(a,b_,g=.09): q=tt(b_-a); put(fx,bp(nz(b_-a),1500,8500)*np.minimum(1,q/.3)*np.minimum(1,(b_-a-q)/.25),a,g)
    def trueno(t,g=.8): q=tt(1.7); put(fx,lp(nz(1.7),210)*np.exp(-q*2.2)*(1+.6*np.sin(q*37)),t,g*2.2); put(fx,bp(nz(.25)*np.exp(-tt(.25)*16),400,7000),t,g*.5)
    def fuegoS(a,b_,g=.10): q=tt(b_-a); put(fx,lp(nz(b_-a),500)*(1+.6*np.sin(q*31))*np.minimum(1,q/.1)*np.minimum(1,(b_-a-q)/.15),a,g*1.8)
    [whoosh(round(x-d/2,2),d,g) for x,d,g in [(1.6, 0.55, 0.13), (2.7, 0.5, 0.14), (3.85, 0.55, 0.17), (5.62, 0.55, 0.12), (7.1, 0.55, 0.12), (8.72, 0.45, 0.12), (9.9, 0.55, 0.42), (11.82, 0.55, 0.12), (13.68, 0.55, 0.42), (15.62, 0.55, 0.13), (18.07, 0.55, 0.2), (19.38, 0.55, 0.15), (20.85, 0.55, 0.25), (23.02, 0.35, 0.14), (24.35, 0.55, 0.12), (26.5, 0.55, 0.42), (28.77, 0.55, 0.1), (30.17, 0.45, 0.11), (31.23, 0.55, 0.12), (32.7, 0.55, 0.42), (34.38, 0.55, 0.18), (35.42, 0.55, 0.25), (36.47, 0.55, 0.1), (39.48, 0.55, 0.1), (41.02, 0.55, 0.1), (42.72, 0.55, 0.14), (44.45, 0.55, 0.22), (45.6, 0.5, 0.12), (47.48, 0.55, 0.16), (49.67, 0.55, 0.12), (51.2, 0.55, 0.11), (52.7, 0.5, 0.1), (54.1, 0.55, 0.42), (55.75, 0.5, 0.1), (56.98, 0.55, 0.42)]]
    comic(.05,3.4,True); comic(3.55,5.5); tensa(5.6,1.3,.9); comic(7.2,9.5); comic(9.6,13.6,True); tensa(13.8,1.9,.8); comic(15.7,18.0); comic(18.05,20.6,True); comic(20.7,23.0); tensa(24.2,2.4,1.0); tensa(26.9,1.7,.9); tensa(28.7,1.3,1.1); triste(31.3); comic(32.5,34.3,True); fan(34.55,(60,63),.25); comic(35.3,39.4); comic(39.5,41.0,True); fan(41.15,(60,64,67,72),.4); comic(42.9,47.3,True); comic(47.4,51.0,True); comic(51.2,53.9); comic(54.0,57.4,True)
    [(tink(x,.35),thud(x,.22,220)) for x in (.21,.63,1.05,1.47)]; viento(1.5,1.3,.05); pop(2.76,.25); fan(2.95,(72,76),.2)
    [paso(3.6+.28*i,.24) for i in range(6)]; slide(5.75,.9,250,1500,.10); boom(6.62,.3); fuegoS(6.6,9.58); [thud(7.25+.25*i,.15,90) for i in range(8)]; pop(9.02,.25)
    boing(9.7,.12); [thud(x,.18,150) for x in (10.0,10.4)]; put(fx,bell(96,.8),12.8,.12); put(fx,bell(100,.8),13.1,.12)
    fuegoS(13.8,18.05,.12); boom(13.85,.35); boom(17.35,.25); [thud(13.9+.2*i,.2,85) for i in range(8)]
    risa(18.1); risa(18.55); risa(19.75); whoosh(19.3,.2,.25); thud(19.52,.7,95); crack(19.52,.25)
    [put(fx,np.sin(2*np.pi*4300*tt(.05))*np.sin(np.pi*tt(.05)/.05)*(1+np.sin(2*np.pi*60*tt(.05))),x,.03) for x in np.arange(20.75,24.0,.19)]; creak(22.3,.45,.12,180)
    for x in (23.15,33.0): put(fx,lp(nz(.7),380)*np.sin(np.pi*tt(.7)/.7)*(1+.9*np.sin(2*np.pi*27*tt(.7))),x,.5)
    lluviaS(24.1,34.45); viento(24.1,10.3,.13,180,1000); trueno(24.62,.5); trueno(25.52,.55); trueno(26.12,.9); trueno(27.25,.5); trueno(33.0,.4); [viento(x,.9,.12,400,2400) for x in (26.8,27.7,28.7,29.4)]
    thud(27.3,.6,70); [(thud(x,.35,80),tink(x+.03,.12)) for x in np.arange(28.7,29.95,.14)]; creak(29.2,.8,.4,70); whoosh(29.95,.32,.5); boom(30.27,1.0); thud(30.27,1.0,55); [(crack(30.3+.07*i,.25*(1-i/12)),thud(30.33+.08*i,.3*(1-i/12),120+20*i)) for i in range(10)]; put(fx,lp(nz(.4),500)*np.exp(-tt(.4)*9),31.0,.5); llanto(31.45,3,.35,.13)
    pop(34.8,.3,300); [put(fx,bp(nz(.09)*np.exp(-tt(.09)*30),1800,9000),x,.16) for x in (35.4,36.25,36.6)]; put(fx,bp(nz(.4),900,5000)*np.sin(np.pi*tt(.4)/.4),38.2,.13); thud(38.62,.3,190)
    [(put(fx,bp(nz(.1)*np.exp(-tt(.1)*28),2200,9500),x,.24),tink(x,.08)) for x in (39.95,40.15,40.35,40.55,40.75,40.92)]; pop(41.12,.35); [put(fx,bell(b,.7),x,.14) for x,b in ((41.45,91),(41.75,96))]; viento(42.0,.6,.12,500,3000)
    viento(44.5,1.0,.13,300,2200); [thud(x,.4,85) for x in (45.12,45.2)]; [pop(45.5+.16*i,.2) for i in range(4)]; slide(45.6,1.1,500,1300,.07); pop(48.62,.35); tink(48.62,.35); [thud(49.98+.571*i,.45,95) for i in range(2)]; creak(50.0,.5,.10,140)
    [put(fx,np.sin(2*np.pi*np.cumsum((3000+900*np.sin(2*np.pi*13*tt(.18))))/SR)*np.sin(np.pi*tt(.18)/.18),x,.035) for x in (51.2,51.5,52.4,53.2,54.1)]; [(thud(x,.65,150),tink(x,.08)) for x in (54.74,54.95,55.16)]; creak(55.35,.45,.4,90); fan(56.78,(67,72),.3); pop(57.0,.2)
elif NOM=='emu':
    def emu_(t,g=.4,f=62,d=.5):   # tamborileo grave del emu
        q=tt(d); put(fx,np.sin(2*np.pi*f*q)*np.maximum(0,np.sin(2*np.pi*9*q))**.6*np.sin(np.pi*q/d)**.5,t,g); put(fx,np.sin(2*np.pi*f*3.1*q)*np.maximum(0,np.sin(2*np.pi*9*q))**.6*np.sin(np.pi*q/d)**.5,t,g*.3)
    def grazna(t,g=.2,f=330): q=tt(.22); p_=np.cumsum(f*(1.25-.5*q/.22)*(1+.05*np.sin(q*190)))/SR; put(fx,bp(np.sign(np.sin(2*np.pi*p_))*np.sin(np.pi*q/.22)**.6,350,2600),t,g)
    def estampida(a,b_,g=.2,n=26): q=tt(b_-a); put(fx,lp(nz(b_-a),170)*np.minimum(1,q/.3)*np.minimum(1,(b_-a-q)/.25),a,g*2.2); [thud(x,g*(.4+.8*rng.random()),70+50*rng.random()) for x in np.sort(a+(b_-a)*rng.random(int(n*(b_-a))))]
    def rafaga(a,b_,g=.42): [(put(fx,bp(nz(.09)*np.exp(-tt(.09)*48),180,5200),x,g),put(fx,np.sin(2*np.pi*95*tt(.07))*np.exp(-tt(.07)*40),x,g*.9)) for x in np.arange(a,b_,.085)]
    def motor(a,b_,g=.16,f=44): q=tt(b_-a); w=np.cumsum(f*(1+.12*np.sin(q*3)))/SR; put(fx,lp(np.sign(np.sin(2*np.pi*w))+.6*np.sign(np.sin(2*np.pi*w*1.5)),420)*np.minimum(1,q/.2)*np.minimum(1,(b_-a-q)/.25),a,g)
    def viento(a,d,g=.05): q=tt(d); put(fx,bp(nz(d),250,1200)*np.sin(np.pi*q/d)**.6*(1+.4*np.sin(q*2.3)),a,g)
    viento(0,45.2,.035); [whoosh(x,.34,.4) for x in (.75,18.0,27.42,29.8,40.65,45.05)]; [whoosh(x,.24,.10) for x in (2.02,2.88,5.46,7.12,8.56,9.5,10.4,11.98,13.2,14.6,15.82,19.9,21.32,23.0,24.3,26.7,28.02,31.62,33.2,34.4,35.72,37.36,38.05,39.75,41.18,42.9)]
    tensa(.05,1.1,.6); comic(1.2,2.8,True); comic(2.95,8.5); comic(8.6,10.3,True); triste(10.4); comic(12.0,15.7,True); comic(15.9,19.8,True); fan(20.6,(67,63,60,55),.25); comic(21.4,24.2); tensa(24.3,2.4,1.0); triste(27.55); comic(28.1,31.5,True); comic(31.7,33.1); tensa(33.2,1.9,.7); fan(35.15,(60,64,67,72),.3); triste(36.0); comic(37.4,40.3); comic(41.25,42.8,True); fan(42.95,(60,64,67,72,76,79),.4); comic(43.4,45.2,True)
    emu_(.05,.5); grazna(.42,.22); rafaga(1.25,1.95,.36); estampida(2.02,2.88,.28); [grazna(x,.16,300+60*i) for i,x in enumerate((2.1,2.4,2.65))]; estampida(2.88,8.5,.13,18); emu_(5.6,.4); [grazna(x,.13,280+50*(i%3)) for i,x in enumerate((5.8,6.2,6.7,7.3,7.7,8.1))]; pop(7.2,.25); boing(7.25,.15)
    [crack(8.65+.3*i,.16) for i in range(3)]; [pop(8.7+.3*i,.16,300) for i in range(6)]; llanto(9.6,2,.4,.12); [thud(10.5+.2*i,.22,90) for i in range(7)]; put(fx,sum(np.sin(2*np.pi*f*tt(.5)) for f in (1650,1980))*(1+.8*np.sign(np.sin(2*np.pi*24*tt(.5))))*np.sin(np.pi*tt(.5)/.5)**.3,12.05,.05); grazna(12.9,.16)
    motor(13.2,14.65,.2,52); creak(14.2,.35,.3,220); [paso(14.65+.16*i,.2) for i in range(5)]; thud(14.7,.6,95); tink(14.75,.35); tink(15.4,.3); rafaga(16.82,17.88,.4); estampida(17.88,19.9,.26); rafaga(18.0,18.7,.2); [grazna(17.95+.27*i,.17,270+70*(i%3)) for i in range(7)]; grazna(20.3,.2); emu_(20.8,.4)
    put(fx,bp(nz(.3),1800,8000)*np.sin(np.pi*tt(.3)/.3),21.5,.16); [pop(x,.18) for x in (22.0,22.3,22.6)]; whoosh(23.15,.3,.3); thud(23.3,.4,120); [latido(x,.55) for x in (23.8,24.4,25.0,25.5,25.95,26.35)]; estampida(24.4,26.6,.09,12); emu_(25.3,.45,58,.8)
    [(tink(x,.5),thud(x,.35,260)) for x in (26.9,27.12,27.3)]; boing(27.5,.25); put(fx,bp(nz(.6)*np.exp(-tt(.6)*5),2500,9000),26.75,.14); creak(28.3,.3,.2,90); whoosh(28.75,.3,.4); thud(29.0,.9,75); tink(29.02,.5); crack(29.0,.3); motor(29.62,31.6,.24,66); estampida(29.7,31.6,.2,20); [thud(29.8+.37*i,.35,80) for i in range(5)]; grazna(30.95,.24); grazna(31.25,.24,380)
    [pop(x,.14) for x in (32.0,32.6)]; emu_(33.3,.6,54,.8); [thud(33.3+.25*i,.25,75) for i in range(4)]; grazna(34.55,.18); grazna(35.15,.32,420); estampida(35.2,35.75,.32,40); creak(36.0,.4,.15,80); llanto(36.85,2,.35,.12); motor(37.36,38.05,.12,48); [grazna(37.45+.17*i,.14,290+60*(i%3)) for i in range(4)]
    llanto(38.4,3,.5,.09); boom(40.62,.4); [thud(x,.35,110) for x in (40.62,40.84)]; put(fx,bell(91,1.0),41.76,.25); emu_(42.1,.4); [put(fx,bell(100+4*(i%2),.35),43.0+.1*i,.09) for i in range(8)]; coin(43.3,.4); [tink(43.8+.2*i,.2) for i in range(3)]; emu_(44.75,.5)
elif NOM=='robot':
    WT=json.load(open('robot-tiempos.json')); inv=lambda t: float(np.interp(t,[w[1] for w in WT],[w[0] for w in WT])); put0,comic0=put,comic; MAPA=[1]
    def put(b_,x,t,g=1): put0(b_,x,inv(t) if MAPA[0] else t,g)
    def comic(a,b_,m=False): MAPA[0]=0; comic0(inv(a),inv(b_),m); MAPA[0]=1
    def tic(a,b_,p=.18,g=.16): [tink(x,g) for x in np.arange(a,b_,p)]; [put(fx,bp(nz(.03)*np.exp(-tt(.03)*150),1500,6000),x,g*1.6) for x in np.arange(a,b_,p)]
    def pieza(t,g=.5): thud(t,g,230); put(fx,bp(nz(.05)*np.exp(-tt(.05)*110),700,4500),t,g*.8)
    def servo(t,d=.45,g=.10): creak(t,d,g*2,150); tic(t,t+d,.07,g)
    def lluviap(t,n=22,d=1.1): [pieza(t+d*rng.random()**1.4,.16+.3*rng.random()) for _ in range(n)]
    tensa(.05,1.0,.7); comic(1.0,2.6); comic(2.7,4.4); tensa(4.45,1.9,.9); comic(6.4,10.5,True); tensa(10.6,1.25,.6); comic(11.9,14.1,True); comic(14.2,19.0); tensa(19.1,1.4,.6); tensa(20.5,2.4,1.0); [put(mus,bell(m,1.0),21.3+.22*i,.16) for i,m in enumerate((76,75,71,69,65))]
    fan(23.0,(60,64,67,72),.3); comic(23.7,26.6,True); comic(26.7,31.2); comic(31.3,33.0,True); tensa(33.05,.8,1.0); triste(36.5); comic(35.45,36.4); tensa(37.85,2.4,.9); fan(40.45,(67,72,76,79),.35); comic(41.9,49.1); comic(49.16,53.4,True); tensa(53.55,2.0,.5); fan(55.65,(67,72,76,79),.35)
    [whoosh(x,.34,.42) for x in (.7,2.2,16.94,18.5,18.86,25.8,34.5,37.1,39.55,40.55,45.0,56.55)]; [whoosh(x,.24,.10) for x in (2.66,4.42,6.36,8.46,10.62,11.87,14.22,19.13,20.52,22.95,28.34,29.55,31.3,33.02,35.45,36.4,41.86,46.88,48.05,49.16,53.55)]
    servo(.05,.4); thud(1.1,.8,75); whoosh(1.1,.3,.6); lluviap(1.3); servo(3.0,.55); creak(5.0,.7,.4,60); [pop(x,.22) for x in (5.62,5.7)]; creak(8.7,.45,.35,75); creak(8.95,.45,.3,90); thud(9.2,.4,110); tic(9.2,10.6,.12,.18); [creak(10.9+.2*i,.12,.3,170) for i in range(5)]; put(fx,bell(96,1.0),11.75,.25)
    servo(12.05,.5,.13); pieza(12.55,.3); servo(12.75,.4,.13); pieza(13.24,.8); murmullo(13.1,1.1,.14); aplauso(13.3,.85,.14); servo(16.15,.4); pieza(16.62,.8); boing(16.9,.2); [llanto(18.2,1,.4,.10)]; [thud(x,.4,90) for x in (18.62,18.95)]; murmullo(19.2,1.3,.10); boom(21.25,.35); slide(21.3,260,620,1.2,.12); slide(21.5,620,300,1.2,.08)
    [paso(23.0+.35*i,.3) for i in range(5)]; put(fx,bell(91,1.0),24.45,.2); slide(26.2,300,700,.3,.10); pieza(26.55,.5); servo(26.75,.4,.13); pieza(27.8,.8); servo(27.95,.35); pop(28.0,.25); slide(28.75,300,700,.35,.10); pieza(29.2,.5); servo(29.6,.45,.13); slide(30.15,300,900,.5,.12); pop(30.6,.3)
    [pieza(31.5+.14*i,.35) for i in range(10)]; [risa(31.6+.3*i,f,.12) for i,f in enumerate((.8,.9,.8,.95))]; [creak(33.05+.12*i,.1,.35,190+30*i) for i in range(6)]; tic(33.05,33.8,.05,.2); whoosh(33.9,.35,.8); boom(33.96,.8); lluviap(34.1,34,1.3); boing(34.6,.15)
    servo(35.8,.35); pieza(36.2,.6); pieza(36.72,.7); pieza(36.84,.35); boom(36.75,.3); llanto(37.15,2,.4,.12); creak(38.7,.5,.4,65); tic(39.2,41.6,.13,.2); [creak(39.4+.3*i,.25,.14,70) for i in range(4)]; pop(40.95,.35); boing(40.97,.15)
    [latido(x,.5) for x in (42.0,42.6)]; creak(42.2,.6,.3,70); put(fx,bp(nz(.7),300,1500)*np.sin(np.pi*tt(.7)/.7),43.12,.35); thud(43.85,.5,100); tic(41.9,46.8,.24,.07); [put(fx,bell(100+3*(i%3),.3),45.5+.11*i,.14) for i in range(11)]; [creak(46.95+.45*i,.3,.3,85) for i in range(3)]; servo(48.1,.4,.13); pieza(48.86,.8)
    murmullo(49.16,4.3,.12); aplauso(49.3,4.0,.22); [pop(x,.14) for x in (50.0,51.2,52.3)]; servo(53.8,.5,.08); creak(55.6,.3,.4,80); pop(55.72,.4); boing(55.75,.16)
elif NOM=='torre':
    WT=json.load(open('torre-tiempos.json')); WO=[w for w in WT if w[1]<90]; inv=lambda t: float(np.interp(t,[w[1] for w in WO],[w[0] for w in WO])); T0=[w[0] for w in WT if w[1]>=100]; put0,comic0=put,comic; MAPA=[1]
    def put(b_,x,t,g=1): put0(b_,x,inv(t) if MAPA[0] else t,g)
    def comic(a,b_,m=False): MAPA[0]=0; comic0(inv(a),inv(b_),m); MAPA[0]=1
    MAPA[0]=0; comic0(T0[0],T0[1],True); [paso(T0[0]+.09*i,.3) for i in range(int((T0[1]-T0[0])/.09))]; put(fx,sum(np.sin(2*np.pi*f*tt(.35)) for f in (2900,3100))*(1+.6*np.sin(2*np.pi*28*tt(.35)))*np.sin(np.pi*tt(.35)/.35)**.4,T0[0]+.15,.07); whoosh(T0[0],.4,.4); whoosh(T0[1],.35,.35); MAPA[0]=1
    [whoosh(x,.26,.13) for x in (2.12,6.0,7.35,8.7,10.15,12.05,13.42,14.45,15.7,16.72,17.6,18.66,19.86,20.8,22.0,23.5,24.78,25.85,27.0,28.66,29.75,30.7,32.5,34.4,36.15,37.8,39.1,40.5,42.48,43.7)]
    def sello(t): thud(t,.8,95); thud(t+.02,.4,190); put(fx,bp(nz(.06)*np.exp(-tt(.06)*60),300,2500),t,.4)
    def papel_(t,d=.18,g=.16): q=tt(d); put(fx,bp(nz(d),1800,8000)*np.sin(np.pi*q/d)*(1+.6*np.sin(q*160)),t,g)
    def tren_(a,b_,g=.3): [(thud(x,g,85),thud(x+.13,g*.7,75)) for x in np.arange(a,b_,.52)]; q=tt(b_-a); put(fx,lp(nz(b_-a),420)*np.minimum(1,q/.2)*np.minimum(1,(b_-a-q)/.3),a,g*.35)
    comic(.05,3.4,True); comic(3.85,8.6); fan(9.12,(67,72,76,79),.35); comic(10.2,16.6,True); tensa(16.7,1.0,.8); tensa(18.6,1.1,.8); comic(19.9,26.9,True); oh(27.7,.5); comic(28.75,32.4,True); triste(32.6); comic(34.5,37.7); suave(37.9,2.5,.7); triste(40.55); tensa(42.45,1.2,.6); comic(43.7,46.85,True)
    murmullo(0,3.4,.07); sello(.72); coin(.8,.35); put(fx,bell(91,1.0),2.8,.25); papel_(3.75); papel_(4.6); pop(5.2,.3); [tink(6.2+.42*i,.3) for i in range(5)]; creak(6.1,.8,.25,60); creak(7.4,.9,.25,52); put(fx,bell(96,1.2),9.15,.35); pop(9.12,.35)
    [sello(x) for x in (10.72,11.3,11.8)]; papel_(10.95); papel_(11.5); [paso(12.15+.26*i,.2) for i in range(6)]; put(fx,bell(93,1.4),13.8,.3); [pop(14.9+.16*i,.25,420+70*i) for i in range(5)]; [murmullo(15.0,1.6,.07)]
    creak(17.65,.7,.45,48); boom(18.1,.9); crack(18.15,.5); [tink(18.0+.09*i,.35) for i in range(7)]; whoosh(18.7,.4,.2); murmullo(18.7,1.0,.14)
    put(fx,bell(98,1.0),20.85,.3); put(fx,bell(103,1.0),20.95,.25); [paso(20.2+.42*i,.12) for i in range(4)]; thud(22.7,.5,75); coin(23.35,.4); [coin(23.5+.22*i,.2) for i in range(5)]; papel_(25.3,.3,.2); pop(25.9,.3); coin(26.1,.3)
    boing(27.75,.25); [risa(27.9+.22*i,f,.15) for i,f in enumerate((.8,1.1,.95))]; tren_(28.7,32.5,.28); put(fx,sum(np.sin(2*np.pi*f*tt(.7)) for f in (587,740,880))*np.sin(np.pi*tt(.7)/.7)**.5,28.75,.07); [papel_(30.8+.3*i,.14,.14) for i in range(5)]; [coin(x,.18) for x in (31.0,31.6,32.1)]
    [paso(34.55+.25*i,.2) for i in range(5)]; pop(36.0,.25); slide(36.4,600,260,.35,.12); [paso(36.8+.18*i,.22) for i in range(6)]; whoosh(36.85,.35,.3); papel_(38.0,.3); papel_(39.15,.3); [tink(x,.12) for x in (38.4,39.5)]; papel_(40.55,.25); boing(41.3,.12)
    put(fx,bell(88,.9),42.98,.25); tren_(43.7,45.1,.28); [paso(43.8+.22*i,.2) for i in range(6)]; whoosh(45.05,.5,.25); pop(45.9,.3); murmullo(45.1,1.7,.07)
elif NOM=='otis':
    def sierra(a,d,g=.12): [tink(a+i*.11,g*.5) for i in range(int(d/.11))]   # trinquete del torno
    def viento(a,d,g=.10): q=tt(d); put(fx,bp(nz(d),200,1400)*np.sin(np.pi*q/d)**1.4*(1+.4*np.sin(q*9)),a,g)
    tensa(.1,5.3,.9); oh(6.6,.5); comic(7.5,11.0,True); comic(11.3,14.5); tensa(14.6,2.3,1.0); triste(17.8); comic(19.8,23.1); suave(23.3,2.6,.7); triste(26.0); comic(27.8,29.2,True); fan(29.4,(60,64,67,72),.3); comic(30.4,34.5,True); tensa(34.6,3.5,1.0); tensa(38.9,1.3,1.0); suave(42.5,2.0,.6); comic(44.5,48.0); tensa(48.1,1.6,.7); fan(52.6,(67,72,76),.3); fan(54.3,(60,64,67,72,76,79),.4); comic(55.4,57.3,True); comic(57.5,61.9); suave(62.0,2.5,1.0); [put(mus,bell(60+m,1.1),62.1+.2*i,.2) for i,m in enumerate((0,4,7,12,16,19,24,28,31,36))]; suave(64.6,3.9,.6); tensa(68.7,1.15,.8)
    murmullo(0,6.4,.10); viento(0,5.8,.06); [creak(x,.5,.16,60) for x in (.7,2.2,4.4)]; [latido(x,.4) for x in (2.6,3.3,4.0,4.7,5.4)]; tink(3.5,.3); murmullo(6.5,1.0,.3); murmullo(7.5,3.7,.06); pop(9.75,.25); [creak(11.3+.62*i,.4,.16,75) for i in range(5)]; sierra(11.3,3.2,.10)
    crack(14.75,.5); whoosh(15.1,.5,.5); slide(15.7,900,160,.85,.13); viento(15.65,.95,.3); boom(16.55,.9); crack(16.6,.4); thud(17.6,.25,120); creak(18.4,.5,.2,70); [paso(19.9+.31*i,.22) for i in range(11)]; [creak(20.05+.62*i,.2,.10,130) for i in range(5)]
    sierra(23.6,1.6,.16); [thud(23.4+.3*i,.3,190) for i in range(3)]; put(fx,bell(96,1.0),25.2,.2); [paso(26.2+.25*i,.16) for i in range(6)]; [risa(27.8+.36*i,f,.17) for i,f in enumerate((.8,1.1,.7,1.0))]; aplauso(29.4,2.0,.10); murmullo(29.4,5.1,.10); [paso(29.5+.3*i,.14) for i in range(7)]; [paso(31.75+.26*i,.24) for i in range(3)]; thud(32.6,.4,90)
    sierra(33.0,1.6,.2); creak(33.0,1.5,.25,60); thud(34.6,.4,70); [latido(x,.7) for x in (34.9,35.6,36.3,37.0,37.6)]; creak(37.4,.5,.12,90); whoosh(38.25,.32,.7); thud(38.36,1.0,80); crack(38.38,.6); whoosh(38.75,.6,.5); slide(39.95,700,200,.3,.16); boom(40.27,.8); [tink(40.27+.03*i,.45) for i in range(3)]; put(fx,bell(52,1.6),40.27,.35); [creak(x,.3,.16,60) for x in (40.6,41.1)]; pop(41.6,.25)
    creak(42.6,.6,.2,80); boing(43.2,.16); [creak(x,.8,.14,55) for x in (45.3,46.5)]; crack(48.05,.45); whoosh(48.3,.5,.4); boing(49.2,.3); tink(49.22,.5); put(fx,bell(56,1.2),49.22,.25); tink(51.27,.6); put(fx,bell(64,1.2),51.27,.3); thud(51.27,.6,110); tink(52.3,.3)
    whoosh(54.35,.4,.3); aplauso(55.9,1.9,.35); murmullo(55.9,1.9,.2); [paso(57.6+.4*i,.10) for i in range(6)]; put(fx,bell(91,1.2),58.8,.2); sierra(60.2,1.6,.10); aplauso(60.2,1.6,.12); [thud(62.3+.14*i,.42,60+5*i) for i in range(14)]; viento(62.2,2.4,.18)
    put(fx,sum(np.sin(2*np.pi*f*tt(3.9)) for f in (62,93,124))*np.minimum(1,tt(3.9)/.3),64.65,.012); [beep(64.95+.32*i,1500,.04,.05) for i in range(10)]; [put(fx,bell(m,1.0),x,.28) for m,x in ((88,68.15),(84,68.35))]; whoosh(68.65,.5,.3); murmullo(68.7,1.15,.10); creak(68.9,.5,.16,60)
elif NOM=='boton':
    comic(.1,3.1); tensa(3.3,2.1,.5); comic(5.65,8.2); tensa(8.4,.9,.5); triste(9.4); comic(12.1,20.0,True); comic(20.3,23.6); suave(23.9,4.4,.8); [put(mus,bell(m,1.0),24.0+.45*i,.2) for i,m in enumerate((72,76,79,84,83,79,76,79,72))]; triste(31.5); triste(33.3); tensa(34.5,1.5,.6); oh(35.95,.5); suave(36.75,3.0,.8); tensa(39.95,1.5,.6); fan(41.5,(60,64,67,72),.35); comic(42.2,43.9)
    put(fx,bp(nz(23.5),250,700)*(1+.5*np.sin(tt(23.5)*1.3)),0,.018); cort((5.5,8.4,12.0,14.3,15.75,17.4,20.1,23.75,31.3,34.4,36.6,39.8)); [paso(.1+.3*i,.16) for i in range(6)]; pop(1.85,.25); [paso(5.7+.25*i,.16) for i in range(6)]; whoosh(7.75,.3,.3); boing(7.8,.12)
    [boton_(x) for x in (8.86,10.62,11.0)]; [put(fx,sum(np.sin(2*np.pi*f*tt(.05)) for f in (4100,4350))*np.sin(np.pi*tt(.05)/.05)*(np.sin(2*np.pi*70*tt(.05))>0),b_+.07*j,.06) for b_ in (9.6,9.95,11.5,11.8) for j in range(3)]
    [boton_(12.33+.575*i,.5) for i in range(4)]; lluvia(13.15,13.73,.16); [boton_(x,.55) for x in (14.7,15.2,15.57,16.3,16.72,17.12)]; [boton_(17.5+.15*i,.34) for i in range(17)]; slide(17.6,300,1300,1.6,.08); [boton_(x,.45) for x in (21.17,21.77,22.77,23.37)]
    ducha_(23.75,31.3,.10); ducha_(31.3,36.0,.07); silbido(24.4,(79,81,83,86,83,79)); silbido(26.7,(79,83,86,88)); [(slide(x,500,1500,.25,.2),put(fx,bp(nz(.32),2500,9000)*np.exp(-tt(.32)*5),x,.35)) for x in (28.78,29.5,30.12)]; [(tink(x,.35),tink(x+.08,.3),slide(x,1200,400,.22,.14)) for x in (29.12,29.75,30.5)]
    pop(32.05,.3); [put(fx,bell(88+3*(i%2),.12),32.1+.14*i,.12) for i in range(7)]; [paso(33.35+.22*i,.22) for i in range(4)]; thud(34.25,.6); llanto(33.4,3,1.0,.12); [slide(x,500,1500,.2,.14) for x in (34.45,35.5)]; tink(35.05,.3); boom(35.95,.35); [paso(36.7+.3*i,.18) for i in range(10)]; [paso(39.9+.24*i,.18) for i in range(5)]; pop(41.35,.35); boton_(43.5,.7)
elif NOM=='pescador':
    comic(.1,4.0); triste(4.3); comic(6.5,9.1); fan(9.3,(72,76,79),.3); comic(10.6,14.0); suave(14.3,4.8,.8); [put(mus,bell(m,1.0),14.5+.6*i,.16) for i,m in enumerate((72,76,79,76,74,71,72))]; triste(19.4); [put(mus,bell(m,.8),20.85+.23*i,.26) for i,m in enumerate((67,67,69,67,72,71))]; comic(22.5,24.4); suave(24.6,3.2,.8); tensa(27.9,3.3,.8); comic(31.45,34.7,True); fan(35.0,(72,76,79,84),.35); comic(35.6,41.0,True); triste(41.2); tensa(43.6,2.4,.6); fan(46.1,(60,64,67,72,76,79),.4); comic(46.9,48.1)
    mar(0,29.6,.045); mar(46.0,48.27,.05); bajo(29.5,46.0,.12); cort((6.4,9.2,10.5,14.2,19.2,20.8,22.5,24.5,31.4,34.8,37.2,41.0,43.5,46.0)); creak(1.2,.5,.10,60); plop(.3,.25); gaviota_(2.2,.05); pop(5.4,.15)
    [(agua(x,.4,.4),plop(x,.7),creak(x+.05,.3,.2,120)) for x in (7.05,8.05)]; mal(7.35,.14); boing(9.3,.18); [risa(10.55+.12*i,f,.13) for i,f in enumerate((.75,1.5,1.0))]; pop(12.05,.25); plop(17.5,.4); pop(16.45,.2)
    lluvia(19.2,20.8,.2); trueno(19.4,.5); pop(21.0,.3); gaviota_(22.6,.28); thud(22.95,.35); gaviota_(24.0,.14); creak(27.0,.4,.12,60); plop(29.6,1.0); agua(29.6,.8,.5); slide(29.6,900,250,1.4,.08); tink(31.0,.2)
    put(fx,bell(96,1.2),31.42,.35); [pop(33.4,.2),pop(33.6,.2)]; [put(fx,bell(100+i,.4),35.0+.4*i,.05) for i in range(5)]; [slide(x,1400,500,.4,.12) for x in (37.25,38.35,39.45,39.57,39.69)]; [tink(x+.4,.25) for x in (37.25,38.35,39.45,39.57,39.69)]; [plop(37.8+.35*i,.2) for i in range(8)]; put(fx,bell(96,1.0),38.45,.25)
    creak(45.1,.3,.3,130); creak(45.5,.3,.3,130); plop(46.05,.8); creak(46.05,.7,.45,110); [plop(46.4+.3*i,.35) for i in range(3)]; boing(46.4,.18); pop(46.4,.3)
elif NOM=='dragon':
    comic(.1,4.4,True); triste(4.8); comic(7.0,8.6); fan(8.75,(67,72,76),.3); comic(10.1,13.1); triste(13.25); comic(13.95,15.2); suave(16.5,2.7,.7); tensa(19.3,3.0,.7); tensa(22.4,3.7,.8); comic(29.35,32.1,True); fan(32.2,(72,76,79,84),.35); comic(33.4,39.1,True); triste(39.4); suave(41.1,2.6,.8); comic(43.75,45.3,True); tensa(45.5,1.6,.45); triste(47.7); fan(49.55,(60,64,67,72,76,79),.4); comic(50.9,53.1,True); comic(53.25,55.9); fan(56.0,(72,76,79,84),.3)
    aplauso(.1,4.3,.18); fuego_(19.3,53.2,.035); fuego_(55.95,57.7,.035); cort((4.65,6.95,8.7,11.8,13.95,16.45,19.25,22.3,26.0,29.2,32.2,34.5,39.3,43.65,45.35,49.25,50.9,53.2,55.95)); [paso(.3+.39*i,.16) for i in range(11)]
    [thud(x,.3,200) for x in (7.2,7.4)]; pop(10.1,.35); put(fx,bell(98,.9),11.9,.25); [tink(13.35+.07*i,.35) for i in range(5)]; thud(13.35,.6); mal(13.55,.14); thud(15.6,.9); boom(15.62,.35); [tink(15.65+.1*i,.2) for i in range(4)]; [paso(16.6+.35*i,.16) for i in range(8)]; creak(18.6,.4,.18,80); thud(20.7,.3,50); [tink(20.7+.3*i,.12) for i in range(5)]
    [latido(x,.7) for x in (22.5,23.2,23.9)]; [paso(22.6+.3*i,.12) for i in range(5)]; [latido(x,.5) for x in (26.3,26.95,27.5)]; pop(28.05,.4); boing(28.07,.14); murmullo(29.3,2.8,.14); [risa(29.35+.4*i,f,.16) for i,f in enumerate((.8,.65,1.0))]; [tink(x,.3) for x in (30.2,30.9,31.5)]; put(fx,bell(100,.8),32.3,.3); boing(34.55,.2); pop(36.7,.3); tink(37.9,.35); put(fx,bell(103,.9),38.1,.3)
    [whoosh(x,.25,.3) for x in (39.5,40.1)]; tink(39.8,.35); [plop(43.8+.3*i,.3) for i in range(5)]; mal(45.4,.12); llanto(48.0,2,.7,.10); pop(49.9,.5); put(fx,bell(96,1.3),49.95,.35); aplauso(50.9,2.3,.25); [pop(51+.25*i,.15) for i in range(6)]; [paso(53.4+.39*i,.16) for i in range(6)]; aplauso(53.3,2.4,.14); murmullo(55.95,1.7,.14); [risa(56.1+.35*i,f,.16) for i,f in enumerate((.8,1.0,.65))]
elif NOM=='ladron':
    tensa(.1,2.6,.6); comic(2.8,3.9); triste(4.0); fan(5.95,(60,64,67,72,76),.35); comic(6.6,8.1,True); tensa(8.2,1.8,.4); comic(10.2,15.4,True); comic(15.5,18.0); comic(18.2,24.5,True); comic(24.7,28.5); triste(28.8); suave(31.0,2.4,.7); tensa(33.4,1.6,.4); comic(35.1,38.6); triste(38.9); suave(41.0,3.3,.9); suave(44.4,2.2,.8); fan(46.6,(60,64,67,72),.3); suave(47.5,3.0,.8); comic(50.6,52.0,True); fan(52.3,(72,76,79,84),.35)
    cort((3.8,8.05,10.15,11.75,13.2,15.45,18.1,19.75,20.5,21.45,22.6,24.55,26.6,28.6,33.25,35.05,36.75,38.75,44.2,49.1)); [paso(.3+.4*i,.13) for i in range(8)]; creak(.2,.5,.2,70); [slide(.8+1.3*i,190,120,.6,.05) for i in range(2)]; pop(4.35,.4); boing(4.4,.2); boom(4.42,.25); put(fx,bell(96,1),5.97,.3); [latido(x,.4) for x in (8.4,9.1)]; tink(10.4,.3); tink(11.0,.3)
    [pop(x,.25) for x in (11.9,12.2,12.6)]; [risa(13.3+.5*i,f,.2) for i,f in enumerate((.7,1.1,.8,1.0))]; [tink(x,.4) for x in (16.9,17.1)]; put(fx,bell(103,.8),17.3,.3); [paso(18.2+.17*i,.14) for i in range(8)]; [tink(x,.3) for x in (19.6,20.4,21.3,22.0,22.8,23.2,23.6)]; put(fx,bell(100,.8),24.0,.25); coin(25.6,.2); [tink(26.7+.12*i,.22) for i in range(12)]; coin(27.4,.3)
    [thud(x,.18,300) for x in (29.2,30.2,31.2,32.2)]; pop(33.7,.3); put(fx,bell(91,1),34.0,.2); [paso(35.15+.2*i,.2) for i in range(8)]; creak(36.8,.5,.3,110); [thud(x,.4) for x in (37.3,38.4)]; [tink(42.0+.16*i,.15) for i in range(10)]; pop(44.45,.25); put(fx,bell(96,1),46.65,.28); tink(49.6,.3); [tink(x,.4) for x in (51.7,51.9)]; [risa(52.4+.3*i,f,.14) for i,f in enumerate((.75,1.05))]
elif NOM=='botella':
    mar(0,13.9,.05); mar(18.9,21.9,.05); mar(23.2,53.45,.05); suave(.1,2.7,.6); comic(2.95,5.6); triste(5.95); comic(7.5,9.5,True); fan(9.6,(72,76),.25); comic(11.55,13.9); comic(14.0,17.0,True); suave(17.1,1.8,.8); comic(18.95,24.6,True); suave(24.7,2.8,.9); triste(27.7); triste(29.7); suave(31.7,2.2,.6); tensa(34.0,2.4,.6); fan(37.9,(60,64,67,72,76,79),.4); suave(39.3,3.4,.8); fan(42.8,(72,76,79),.3); tensa(44.2,1.8,.4); triste(46.2); comic(47.3,50.5); suave(50.6,2.8,.9)
    cort((2.95,5.95,7.35,9.6,11.5,13.95,17.05,18.9,20.35,21.15,21.95,23.2,24.65,27.55,28.9,29.7,30.65,31.75,33.95,36.45,39.25,42.75,47.3,48.75,50.6)); gaviota_(1.0,.10); pop(3.4,.2); whoosh(4.75,.5,.4); plop(5.7,.7); mal(6.2,.14); [plop(x,.35) for x in (7.6,8.0)]; pop(8.6,.4); boing(8.62,.12); [risa(15.2+.5*i,1.5,.18) for i in range(3)]; tink(17.3,.3); put(fx,bell(96,1),18.1,.22); [put(fx,bell(100+i,.5),20.4+.2*i,.12) for i in range(3)]
    lluvia(21.15,21.95,.22); trueno(21.2,.5); tink(22.2,.3); [tink(23.25+.05*i,.22) for i in range(16)]; [latido(x,.4) for x in (26.95,27.35)]; lluvia(30.65,31.75,.18); trueno(30.8,.4); [paso(31.8+.28*i,.12) for i in range(5)]; llanto(32.9,2,.8,.10); pop(35.0,.4); gaviota_(36.6,.14); creak(37.0,.5,.16,70); put(fx,bell(96,1.2),37.95,.3); [risa(42.85,.75,.2)]; [plop(44.6+.3*i,.35) for i in range(8)]; creak(44.8,.7,.3,80); mal(46.8,.12); boing(47.35,.16); [risa(49.9+.15*i,f,.14) for i,f in enumerate((.75,1.45))]
elif NOM=='pan':
    suave(.1,3.0,.8); suave(3.3,2.2,.7); comic(5.6,8.2); suave(8.4,1.8,.7); suave(10.2,3.6,.9); triste(14.0); triste(16.2); suave(17.1,1.9,.6); suave(19.0,1.9,.8); comic(21.0,24.3,True); triste(24.5); tensa(26.1,3.2,.35); triste(29.6); suave(32.0,3.5,.9); suave(35.7,4.7,1.0); fan(40.75,(60,64,67,72,76),.3); suave(41.8,1.95,1.0)
    fuego_(0,3.2,.05); cort((3.25,8.3,10.15,13.95,15.3,17.0,19.0,21.0,23.15,24.45,26.0,31.95,35.55,40.55)); tink(1.8,.2); thud(4.75,.3,140); put(fx,bell(100,.8),4.8,.2); boing(5.55,.10); [paso(9.0+.25*i,.12) for i in range(4)]; [paso(10.4+.2*i,.10) for i in range(6)]; pop(12.2,.35); put(fx,bell(96,1),12.9,.25); put(fx,lp(nz(2.8),500)*np.sin(np.pi*tt(2.8)/2.8),14.0,.25); [put(fx,bp(nz(.05)*np.exp(-tt(.05)*50),2000,9000),15.5+.2*i,.12) for i in range(6)]; coin(18.0,.3); thud(20.0,.25,140)
    [pop(x,.35) for x in (21.8,22.4)]; [paso(23.2+.25*i,.15) for i in range(5)]; [paso(26.2+.4*i,.12) for i in range(3)]; creak(27.7,.5,.2,60); llanto(30.7,2,.65,.07); put(fx,bell(96,1.4),33.65,.22); creak(35.6,.5,.3,80); put(fx,bell(91,1.2),37.25,.25); put(fx,bell(98,1.2),42.8,.25)
elif NOM=='vaquero':
    W=lambda t,g=.12: silbido(t,(69,74,69,74,69),g)
    comic(.1,4.8); W(.3,.08); tensa(4.9,1.9,.5); comic(7.0,8.6); triste(8.8); comic(11.5,15.2,True); triste(15.4); fan(17.5,(72,76,79,84),.3); tensa(19.7,3.6,.8); tensa(23.5,2.0,.6); comic(25.7,27.6); tensa(27.8,2.0,.5); triste(30.0); comic(33.1,40.9,True); tensa(41.0,3.8,.7); fan(45.0,(60,64,67,72),.35); comic(46.0,50.4,True); comic(50.9,55.2); fan(55.3,(72,76,79,84),.35)
    cort((4.85,6.95,8.7,11.45,15.25,17.45,19.65,23.45,25.65,27.7,31.2,33.1,35.1,36.7,39.1,41.05,43.35,44.95,47.1,50.85,53.05,55.2)); W(19.8); W(41.2); [paso(x,.22) for x in (.6,1.8,2.7,7.2,8.2,12.0,13.2,14.4,15.6,16.5,41.4,42.3,43.1,53.4,54.4,55.3,56.2)]; put(fx,bell(84,1.6),5.95,.35); thud(9.05,.9); boing(9.1,.2); [tink(9.4+.2*i,.12) for i in range(4)]; boing(16.65,.16); [pop(18.3+.22*i,.4) for i in range(3)]; [risa(18.4+.25*i,1.5,.10) for i in range(4)]; [paso(19.8+.45*i,.3) for i in range(3)]; boom(21.2,.4)
    murmullo(25.7,3.4,.12); [put(fx,bell(84,1.5),x,.3) for x in (27.83,28.35,29.08,30.0)]; [thud(28+.5*i,.14,300) for i in range(6)]; put(fx,bp(nz(1.8),400,1400)*np.sin(np.pi*tt(1.8)/1.8)**2,31.2,.10); [pop(33.12+.29*i,.25) for i in range(7)]; tink(35.4,.35); [pop(x,.2) for x in (36.9,37.3)]; risa(38.15,.7,.2); risa(38.3,1.45,.16); pop(39.4,.3); boom(43.45,.35); put(fx,bell(96,1),45.0,.3); boing(45.05,.16); put(fx,bell(100,.7),49.0,.25); put(fx,bell(96,1.2),55.4,.25)
else:
    comic(.1,2.8); triste(3.5); comic(4.95,8.7); fan(9.0,(72,76,79,84),.35); comic(10.15,13.4); tensa(13.5,2.1,.5); fan(15.72,(60,64,67,72),.3); put(mus,pad([45,52,57,60],3.0,.5),17.9,.8); comic(20.85,25.5,True); comic(27.3,32.2,True); fan(33.05,(72,76,79,84,88),.35); put(mus,pad([48,55,60,64,67],2.0,.3),33.9,.7); comic(35.7,37.0,True); triste(39.1); comic(40.3,42.0); put(mus,pad([48,55,64,67],2.3,.5),42.15,.7); put(mus,pad([53,57,60,65],2.0,.4),44.4,.75); fan(45.25,(72,76,79,84),.3); comic(46.3,48.4,True); tensa(48.6,3.3,.5); comic(52.1,54.3); fan(54.45,(48,),.4)
    [put(fx,bell(100+(i%2)*3,.15),.25+.35*i,.16) for i in range(7)]; motor(1.0,4.9,.5); boom(1.75,.35); whoosh(2.86); whoosh(4.9); [beep(5.0+.5*i,900,.08,.15) for i in range(4)]; whoosh(7.24); whoosh(8.74); pop(9.02,.5); boing(9.06,.2); q=tt(.6); put(fx,lp(np.sign(np.sin(2*np.pi*np.cumsum(60+25*np.sin(q*21))/SR)),420)*np.sin(np.pi*q/.6),9.45,.3)
    whoosh(10.12); beep(10.13,1300,.06,.15); whoosh(12.28,.25,.3); whoosh(13.42); [pop(13.75,.2),pop(13.98,.2)]; whoosh(14.3,.5,.25); thud(15.7,.4); whoosh(15.68); whoosh(17.86); thud(19.02,.7,50); whoosh(20.82); thud(21.4,.5); whoosh(22.45); creak(22.7,.4,.35); [pop(23.42+i*.04,.16,700+rng.integers(0,500)) for i in range(24)]; creak(24.0,.4,.35)
    [put(fx,bp(nz(.05)*np.exp(-tt(.05)*50),2000,9000),24.8+i*.065,.4) for i in range(13)]; q=tt(.95); put(fx,bp(nz(.95),3000,12000)*(q/.95)**1.5,24.75,.3); boom(25.72,1.0); motor(25.7,33.05,.30); slide(25.72,250,1400,1.2,.13)
    whoosh(27.24,.4,.5); whoosh(27.7,.5,.4); whoosh(28.34,.3,.3); [beep(28.75+.12*i,1700+200*(i%3),.06,.13) for i in range(6)]; whoosh(29.58,.3,.3); muu(30.12,.75,.55); whoosh(30.8,.3,.3); [pop(31.15,.2),pop(31.35,.2)]
    slide(32.3,1100,240,.7,.13); boom(33.05,.6); thud(33.07,.9); whoosh(33.86); llanto(34.1,3,1.3,.13); whoosh(35.66); whoosh(37.03,.25,.35); thud(37.1,.4); whoosh(39.04); [put(fx,bp(nz(.06)*np.exp(-tt(.06)*45),700,4000),39.15+.21*i,.35) for i in range(5)]; whoosh(40.24,.35,.4); motor(40.24,42.1,.14); tink(40.5,.2)
    whoosh(42.12); q=tt(.7); put(fx,bp(nz(.7),500,2400)*np.sin(np.pi*q/.7)**2,43.3,.12); whoosh(44.36); pop(45.2,.4); whoosh(46.18); [put(fx,bp(nz(.06)*np.exp(-tt(.06)*50),1200,7000),46.3+i*.26,.28) for i in range(8)]; whoosh(48.42); boing(49.05,.2,150); whoosh(50.1); plop(50.75,.8); plop(51.0,.6); whoosh(51.1,.6,.4); whoosh(52.08); whoosh(54.4,.3,.3); muu(54.7,1.0,.75)
if sys.argv[2]=='-' and NOM=='luna': comic(37.0,39.0,True); put(mus,pad([45,52,57,60],1.8,.4),16.3,.7)
if sys.argv[2]=='-': v=e=np.zeros(N)   # sin voz: solo musica y efectos
else:
    v,r_=sf.read(sys.argv[2]); v=resample_poly(v,SR//r_,1) if r_<SR else v; v=v[:N]; v=np.pad(v,(0,N-len(v))); v=sosfilt(butter(2,85,'high',fs=SR,output='sos'),v); v+=(.25 if r_<SR else .06)*bp(v,2500,6000); e=np.sqrt(np.convolve(v**2,np.ones(2400)/2400,'same')); v=v*np.clip((.10/(e+.02)),.6,1.6)**.35; v/=np.abs(v).max()
env=np.convolve((e>.012)*1.,np.hanning(9600)/np.hanning(9600).sum(),'same'); ir=nz(.4)*np.exp(-tt(.4)*10); ir/=np.sqrt((ir**2).sum()); wet=lambda x,g:x+g*fftconvolve(x,ir)[:len(x)]
m_,f_=wet(mus,.15)[:N],wet(fx,.12)[:N]; ch=[]; k_=int(.15*SR)
for g in (0,1): x=.95*v+.55*np.roll(m_,int(.008*SR)*g)*(1-.55*env)+.42*f_*(1-.35*env); x[-k_:]*=np.linspace(1,0,k_); ch.append(np.tanh(x*.9))
o=np.stack(ch,1); sf.write(sys.argv[3],o/np.abs(o).max()*.95,SR); r=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9); w=env>(.6 if v.any() else -1); print(NOM,'voz',r(v[w]),'mus',r((.55*m_*(1-.55*env))[w]),'fx',r((.42*f_*(1-.35*env))[w]))
