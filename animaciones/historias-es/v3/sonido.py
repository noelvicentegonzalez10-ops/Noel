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
    def trueno(t,g=.8): put(fx,lp(nz(2.4),420)*np.exp(-tt(2.4)*1.7)*(1+.6*np.sin(tt(2.4)*19)),t,g*1.5); put(fx,bp(nz(.2)*np.exp(-tt(.2)*18),900,8000),t,g*.7)
    def fuego_(a,b_,g=.03):
        put(fx,lp(nz(b_-a),700)*(1+.4*np.sin(tt(b_-a)*7)),a,g)
        for i in range(int((b_-a)*5)): put(fx,bp(nz(.02)*np.exp(-tt(.02)*220),1500,9000),a+(b_-a)*rng.random(),g*4*rng.random())
    def paso(t,g=.2): put(fx,bp(nz(.05)*np.exp(-tt(.05)*70),500,3500),t,g); thud(t,g*.5,120)
    def murmullo(a,d,g=.12):
        for k in range(9):
            f=110+22*k; q=tt(d); ph=np.cumsum(f*(1+.10*np.sin(q*(5+k)+k)))/SR; sil=np.clip(np.sin(q*(17+2.3*k)+k*2),0,1); put(fx,(bp(2*(ph%1)-1,400+70*k,1100+120*k))*sil*np.minimum(1,q/.15)*np.minimum(1,(d-q)/.2),a,g/2.2)
    def clic(t): put(fx,bp(nz(.03)*np.exp(-tt(.03)*160),1500,9000),t,1.0); q=tt(.25); put(fx,(np.sin(2*np.pi*310*q)+.6*np.sin(2*np.pi*870*q)+.4*np.sin(2*np.pi*1930*q))*np.exp(-q*26),t+.004,.6); thud(t+.02,.7,75)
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
