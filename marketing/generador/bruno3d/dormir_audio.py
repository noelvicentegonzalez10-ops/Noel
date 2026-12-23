"""Voz (Piper), música original y efectos de "Dormir". Uso: python audio.py voz.onnx carpeta_salida"""
import sys,json,subprocess,wave,os
import numpy as np
voz,out=sys.argv[1:3]; INTRO=sys.argv[3] if len(sys.argv)>3 else None; os.makedirs(out,exist_ok=True); SR=44100
# (texto, [(trozo EN, *clave*)], subtítulo ES, pausa posterior)
L=[
("What happens to your body, if you stop sleeping?",["What happens","to your *BODY*","if you stop *SLEEPING?*"],"",.75),
("Day one. You act, like you're drunk.",["*DAY ONE.*","You act","like you're *DRUNK.*"],"",.7),
("Day two. The world, starts to melt.",["*DAY TWO.*","The world starts","to *MELT.*"],"",.7),
("Day three. You see things, that are not there.",["*DAY THREE.* You see","things that","*AREN'T* there."],"",.9),
("And then, you believe them.",["And then","you *BELIEVE* them."],"",.8),
("In nineteen sixty four, a teenager reached, day eleven.",["In *1964*","a teenager reached","*DAY ELEVEN.*"],"",.7),
("He could not, remember things.",["He could *NOT*","*REMEMBER* things."],"",.8),
("Then he slept, for fourteen hours.",["Then he *SLEPT*","for *14 HOURS.*"],"",.7),
("Today, that record is banned.",["Today, that record","is *BANNED.*"],"",1.0),
("So put the phone down. And go to sleep.",["So put the","*PHONE* down.","And go to *SLEEP.*"],"",1.5)]
def tts(i,txt):
    f=f"{out}/v{i}.wav"
    if not os.path.exists(f): subprocess.run([sys.executable,"-m","piper","-m",voz,"-f",f,"--length-scale","0.95"],input=txt.encode(),check=True,stderr=subprocess.DEVNULL)
    w=wave.open(f); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768; r=w.getframerate()
    k=np.where(abs(a)>.015)[0]; a=a[max(0,k[0]-200):k[-1]+900]
    return np.interp(np.arange(int(len(a)*SR/r))*r/SR,np.arange(len(a)),a)
T=.12; tl=[]; vs=[]
for i,(txt,ch,es,gap) in enumerate(L):
    a=tts(i,txt); d=len(a)/SR; n=[len(c.replace('*',''))+3 for c in ch]; c0=0; cs=[]
    for c,k in zip(ch,n): cs.append([round(T+d*c0/sum(n),3),c]); c0+=k
    tl.append(dict(t=0 if i==0 else round(T-.06,3),voz=round(T,3),fin=round(T+d,3),en=cs,es=es)); vs.append((T,a)); T+=d+gap
DUR=T; json.dump(dict(dur=round(DUR,3),lineas=tl),open(f"{out}/tl.json","w"),ensure_ascii=False,indent=1)
N=int(DUR*SR)+SR; mus=np.zeros(N); fx=np.zeros(N); voc=np.zeros(N); rng=np.random.default_rng(4)
def add(b,t,s,g=1):
    i=int(t*SR); s=s[:max(0,N-i)]; b[i:i+len(s)]+=s*g
def tt(d): return np.arange(int(d*SR))/SR
mf=lambda m:440*2**((m-69)/12)
def pizz(m,d=.35): x=tt(d); f=mf(m); return sum(np.sin(2*np.pi*f*k*x)/k**1.4*np.exp(-x*(7+4*k)) for k in range(1,7))
def brass(m,d): x=tt(d); f=mf(m)*(1+.004*np.sin(2*np.pi*5.5*x)); p=2*np.pi*np.cumsum(f)/SR; e=np.minimum(1,x/.025)*np.minimum(1,(d-x)/.05); return np.tanh(sum(np.sin(p*k)/k for k in range(1,9))*e)*.6
def bell(m,d=1.2): x=tt(d); f=mf(m); return (np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*3.01*x)*np.exp(-x*6))*np.exp(-x*3.5)
def noise(d): return rng.uniform(-1,1,int(d*SR))
def kick(): x=tt(.25); return np.sin(2*np.pi*(48*x+7*(1-np.exp(-x*28))))*np.exp(-x*13)
def snare(): x=tt(.16); return (noise(.16)[:len(x)]*.7+np.sin(2*np.pi*190*x)*.5)*np.exp(-x*24)
def hat(): x=tt(.05); return np.diff(noise(.05),prepend=0)*np.exp(-x*80)*.5
B=60/104; E=B/2
root=[45,45,41,40]; mel=[69,72,76,None,75,76,72,None, 69,72,76,None,77,76,74,72, 65,69,72,None,74,72,69,None, 68,71,74,76,80,None,76,None]
def tema(a,b):  # tema enérgico original
    k=0; t=a
    while t<b-.03:
        r=root[(k//8)%4]
        add(mus,t,pizz(r if k%2==0 else r+(12 if k%4==1 else 7),.4),.55)
        if k%2==0: add(mus,t,kick(),.6)
        if k%4==2: add(mus,t,snare(),.4)
        add(mus,t,hat(),.3); add(mus,t+E/2,hat(),.18)
        m=mel[k%32]
        if m: add(mus,t,brass(m,E*.85),.24); add(mus,t,pizz(m+12),.12)
        t+=E;k+=1
def sigilo(a,b):
    k=0;t=a
    while t<b-.03:
        r=root[(k//8)%4]
        if k%2==0: add(mus,t,pizz(r+12,.4),.42)
        else: add(mus,t,pizz([57,60,59,60][(k//2)%4]+12,.2),.16)
        if k%4==2: add(mus,t,hat(),.3)
        t+=E;k+=1
s=[l["t"] for l in tl]+[DUR]
def boom(): x=tt(1.1); return np.tanh((np.sin(2*np.pi*(38*x+10*(1-np.exp(-x*12))))*1.6+noise(1.1)[:len(x)]*np.exp(-x*18))*np.exp(-x*4))
def whoosh(d=.35):
    x=tt(d); n=np.convolve(noise(d),np.ones(14)/14,"same")[:len(x)]; return n*np.sin(np.pi*x/d)**2*2
def clunk(): x=tt(.2); return (np.sin(2*np.pi*310*x)+np.sin(2*np.pi*487*x)*.7+noise(.2)[:len(x)]*.5)*np.exp(-x*35)
def slide(a,b,d): x=tt(d); f=a*(b/a)**(x/d); p=2*np.pi*np.cumsum(f)/SR; return np.sign(np.sin(p))*.3*np.minimum(1,(d-x)/.05)
def snore(): x=tt(.75); return np.convolve(noise(.75),np.ones(40)/40,"same")[:len(x)]*(1+np.sin(2*np.pi*28*x))*np.sin(np.pi*x/.75)*2.2
c=[q[0] for q in tl[0]["en"]]
# tema de trilero: ragtime alegre original (tuba, banjo, clarinete y palmas)
RAG=[[48,(64,67,72)],[45,(61,64,67)],[50,(66,69,72)],[43,(65,67,71)],[48,(64,67,72)],[45,(61,64,67)],[50,(66,69,72)],[43,(65,67,71)]]
RM=[76,75,76,79,None,76,72,None, 73,None,76,79,81,79,76,73, 74,73,74,78,None,81,78,74, 77,76,74,71,67,None,69,71,
    72,None,76,79,84,None,79,76, 81,80,81,79,76,None,73,76, 78,None,81,78,74,76,78,81, 79,77,74,71,72,None,84,None]
def clar(m,d):
    x=tt(d); f=mf(m)*(1-.05*np.exp(-x*45))*(1+.005*np.sin(2*np.pi*6*x)); p=2*np.pi*np.cumsum(f)/SR
    return (np.sin(p)+.42*np.sin(3*p)+.2*np.sin(5*p)+.08*np.sin(2*p))*np.minimum(1,x/.012)*np.minimum(1,(d-x)/.03)*.55
def palma(): x=tt(.09); return noise(.09)[:len(x)]*np.exp(-x*45)
def rag(a,b,lead=1,e=.148):
    k=0;t=a
    while t<b-.03:
        r,ch=RAG[(k//8)%8]; h=t+(.022 if k%2 else 0)
        if k%4==0: add(mus,h,pizz(r-(5 if k%8==4 else 0),.4),.8); add(mus,h,kick(),.35)
        if k%4==2:
            for n,c in enumerate(ch): add(mus,h+n*.006,pizz(c,.18),.24)
            add(mus,h,palma(),.35*lead+.1)
        if k%2: add(mus,h,hat(),.22)
        m=RM[k%64]
        if m and lead: add(mus,h,clar(m,e*.92),.3); add(mus,h,pizz(m,.2),.12)
        t+=e;k+=1
if INTRO:  # wav mono 44.1k: su bajada de ritmo (segundo CAIDA) se alinea con el final del gancho
    w=wave.open(INTRO); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768; CAIDA=float(sys.argv[4]); a=a[int((CAIDA-s[1])*SR):].copy()
    n=int(.5*SR); a[-n:]*=np.linspace(1,0,n); a[:200]*=np.linspace(0,1,200); cancion=a/np.sqrt((a[:int(s[1]*SR)]**2).mean())*.27; add(mus,0,cancion); sigilo(len(a)/SR-.35,s[4])
else: rag(0,s[1])
def nana(a,b,e=.34):  # nana de caja de musica
    k=0;t=a;N_=[76,None,79,76,None,79,76,79,84,83,81,81,79,None,74,76,77,74,None,74,76,77,None,74]
    while t<b-.03:
        m=N_[k%24]
        if m: add(mus,t,bell(m,1.0),.22)
        if k%3==0: add(mus,t,pizz([48,43,45,43][(k//6)%4],.5),.4)
        t+=e;k+=1
rag(s[1],s[2],1,.19)
sigilo(s[2],tl[3]["en"][1][0]); rag(s[4],s[5],1,.125)
sigilo(s[5],s[6]); sigilo(s[6],s[7]); nana(s[7],s[8]); add(mus,s[8],brass(57,.3),.3); add(mus,s[8]+.3,brass(60,.3),.3); nana(s[9],DUR,.36)
def pop(f=500): x=tt(.12); return np.sin(2*np.pi*(f*x+f*4*x*x))*np.exp(-x*22)
def baa(f0=420): x=tt(.6); f=f0*(1+.06*np.sin(2*np.pi*9*x)); p=2*np.pi*np.cumsum(f)/SR; return np.tanh(2.5*np.sin(p)+1.2*np.sin(2*p))*(1+.4*np.sin(2*np.pi*9*x))*np.sin(np.pi*x/.6)**.6*.4
def hipo(): x=tt(.13); f=380+2600*x; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x/.13)
def blub(d): x=tt(d); f=260-90*x/d+70*np.sin(2*np.pi*2.2*x); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x/d)*.6
for k in range(4): add(fx,.2+k*.35,clunk(),.13)
add(fx,c[1]-.05,whoosh(),.5); add(fx,c[2]+.38,slide(700,180,.2),.3); add(fx,c[2]+.52,clunk(),1.2); add(fx,c[2]+.54,boom(),.8)
for k in range(3): add(fx,c[2]+.62+k*.09,clunk(),.25)
e=tl[1]["en"]; add(fx,e[0][0]+.45,hipo(),.4); add(fx,e[2][0]+.2,hipo(),.5); add(fx,tl[1]["fin"]+.15,hipo(),.5)
for k in range(5): add(fx,e[2][0]+k*.22,bell(96+k%2*4,.3),.13)
e=tl[2]["en"][1][0]; add(fx,e,blub(1.5),.55); add(fx,e+.1,slide(900,250,1.1),.1)
e=tl[3]["en"][1][0]; add(fx,e,boom(),.6); add(fx,e+.05,baa(),.6); add(fx,e+.4,baa(520),.5); add(fx,e+.6,pop(300),.6); add(fx,e+.95,baa(360),.5)
for k in range(4): add(fx,s[4]+.1+k*.42,baa(400+k%3*70),.42)
e=tl[5]["en"][1][0]
for k in range(10): add(fx,e-.1+k*.095,clunk(),.4)
add(fx,e+.88,boom(),.6)
for k in range(4): add(fx,s[6]+.1+k*.13,clunk(),.5)
for k in range(10): add(fx,s[6]+.2+k*.12,noise(.07)*np.sin(np.pi*np.arange(int(.07*SR))/(.07*SR)),.2)
for k in range(3): add(fx,s[7]+.15+k*1.0,snore(),.5)
e=tl[8]["en"][1][0]; add(fx,s[8],whoosh(),.6); add(fx,e+.1,clunk(),1.3); add(fx,e+.11,boom(),1.1)
e=tl[9]; add(fx,s[9]+.55,pop(300),.7); add(fx,e["en"][2][0]-.35,whoosh(.35),.8); add(fx,e["fin"],clunk(),.9); add(fx,e["fin"]+.45,snore(),.55)
for t,a in vs: add(voc,t,a/np.sqrt((a**2).mean())*.17)
env=np.convolve(np.abs(voc)>.02,np.ones(6000)/6000,"same"); mix=voc+mus*(.55-.33*np.minimum(1,env*1.6))+fx*.5
if os.environ.get("SOLO_FX"):  # sin voz: canción de arranque + efectos + pop en cada subtítulo + ambiente
    X=np.arange(len(fx))/SR
    def ruido(fc): z=np.fft.rfft(np.random.default_rng(3).standard_normal(len(fx))); z[int(fc*len(fx)/SR):]=0; z=np.fft.irfft(z,len(fx)); return z/z.std()
    amb=ruido(300)*.013; [add(fx,k*.5+.25,clunk(),.05+.02*(k%2)) for k in range(int(DUR*2)-1)]
    for l in tl:
        for q in l["en"]: add(fx,q[0],pop(420 if "*" in q[1] else 330),.32)
    mix=fx*.8+amb
    if INTRO: mix[:len(cancion)]+=cancion*.6  # la canción solo al principio
mix=np.tanh(mix[:int(DUR*SR)]*1.35); mix/=abs(mix).max()/.93
w=wave.open(f"{out}/"+("fx.wav" if os.environ.get("SOLO_FX") else "mix.wav"),"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
print(DUR); [print(l["t"],l["fin"],l["en"]) for l in tl]
