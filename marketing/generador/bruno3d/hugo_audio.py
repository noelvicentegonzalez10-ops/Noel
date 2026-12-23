"""Voz (Piper), música original y efectos de "Hugo". Uso: python audio.py voz.onnx carpeta_salida"""
import sys,json,subprocess,wave,os
import numpy as np
voz,out=sys.argv[1:3]; INTRO=sys.argv[3] if len(sys.argv)>3 else None; os.makedirs(out,exist_ok=True); SR=44100
# (texto, [(trozo EN, *clave*)], subtítulo ES, pausa posterior)
L=[
("Your brother was just buried alive, by this guy!",["Your *BROTHER*","was just *BURIED* alive","by this *GUY.*"],"",.75),
("His name is Hugo. The landlord.",["His name is *HUGO.*","The *LANDLORD.*"],"",.6),
("This closet, is a luxury apartment.",["This *CLOSET*","is a *LUXURY*","apartment."],"",.6),
("Nine hundred a month. Air, not included.",["*900* a month.","*AIR* not included."],"",.8),
("But behind the wall, is Hugo's mansion.",["But behind the *WALL*","is Hugo's *MANSION.*"],"",.8),
("So every night, he pushes the wall.",["So every *NIGHT*","he *PUSHES* the wall."],"",.8),
("One inch. Two inches. Ten feet!",["*ONE* inch.","*TWO* inches.","*TEN* FEET!"],"",1.1),
("Now Hugo lives, in the closet.",["Now *HUGO* lives","in the *CLOSET.*"],"",.7),
("Nine hundred a month. Air, not included.",["*900* a month.","*AIR* not included."],"",1.9)]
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
else: rag(0,s[4])
rag(s[4],s[5],0)
for k,m in enumerate([77,74,72,74,77,81,79,77,74,72]):
    if s[5]+k*.3<s[6]-.1: add(mus,s[5]+k*.3,bell(m),.2)
    if s[5]+k*.3<s[6]-.1 and k%2==0: add(mus,s[5]+k*.3,pizz(50-(k%4)*2,.3),.35)
sigilo(s[6],tl[6]["en"][2][0]); rag(tl[6]["en"][2][0]+.35,DUR-.8)
def pop(f=500): x=tt(.12); return np.sin(2*np.pi*(f*x+f*4*x*x))*np.exp(-x*22)
add(fx,c[1]+.05,clunk(),1.2); add(fx,c[1]+.06,boom(),1); add(fx,c[1]+.38,clunk(),.7); add(fx,c[1]+.52,clunk(),.8); add(fx,c[2],whoosh(),.5); add(fx,c[2]+.75,bell(98,.8),.3)
for k in range(5): add(fx,s[1]+.1+k*.17,bell(100+k%2*3,.2),.1)
add(fx,tl[1]["en"][1][0],slide(240,420,.35),.12)
add(fx,tl[2]["en"][1][0]+.12,clunk(),.8); add(fx,tl[2]["en"][1][0]+.2,bell(93,1),.35); add(fx,tl[2]["en"][1][0]+.32,bell(98,1),.35)
for q in(3,8):
    e=tl[q]["en"]; add(fx,e[0][0]+.25,clunk(),.6); add(fx,e[1][0]+.1,clunk(),.6); add(fx,e[1][0]+.8,bell(100,.5),.35); add(fx,e[1][0]+.88,bell(105,.6),.35)
add(fx,tl[4]["en"][1][0]-.1,whoosh(.5),.8)
def roce(d): x=tt(d); return np.convolve(noise(d),np.ones(30)/30,"same")[:len(x)]*(1+np.sin(2*np.pi*23*x))*np.sin(np.pi*x/d)*2
e=tl[5]["en"][1][0]; add(fx,s[5]+.5,snore(),.5); add(fx,e,roce(.5),.8); add(fx,e+.7,roce(.5),.8); add(fx,e+.25,snore(),.4)
for k,q in enumerate(tl[6]["en"]): add(fx,q[0],roce(.3),1); add(fx,q[0]+.18,boom() if k==2 else clunk(),[.5,.7,1.1][k])
add(fx,tl[6]["en"][2][0]+.1,slide(400,1500,.4),.25); add(fx,tl[7]["en"][1][0]+.12,clunk(),.8)
e=tl[8]["fin"]; add(fx,e+.22,clunk(),1.2); add(fx,e+.23,boom(),.9); add(fx,e+.55,bell(98,.8),.35); add(fx,DUR-.75,boom(),.9)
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
