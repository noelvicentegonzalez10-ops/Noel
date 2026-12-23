"""Voz (Piper), música original y efectos de "Vito". Uso: python audio.py voz.onnx carpeta_salida [intro.wav mono 44.1k]"""
import sys,json,subprocess,wave,os
import numpy as np
voz,out=sys.argv[1:3]; INTRO=sys.argv[3] if len(sys.argv)>3 else None; os.makedirs(out,exist_ok=True); SR=44100
# (texto, [(trozo EN, *clave*)], subtítulo ES, pausa posterior)
L=[
("Your family was just wiped out, by this guy!",["Your *FAMILY*","was just *WIPED OUT*","by this *GUY.*"],"A tu familia la acaba de liquidar este tipo.",.75),
("His name is Vito. Three cups. One ball.",["His name is *VITO.*","*THREE* cups.","*ONE* ball."],"Se llama Vito. Tres cubiletes. Una bola.",.6),
("Grandma bet all your savings.",["*GRANDMA* bet","all your *SAVINGS.*"],"La abuela apostó todos tus ahorros.",.7),
("But the ball is never there.",["But the *BALL*","is *NEVER* there."],"Pero la bola nunca está ahí.",.9),
("So grandma, brings her own cups.",["So *GRANDMA*","brings her *OWN* cups."],"Así que la abuela trae sus cubiletes.",.8),
("Much, bigger cups.",["*MUCH*","*BIGGER* cups."],"Mucho más grandes.",.9),
("Round, and round, and round.",["*ROUND*","and *ROUND*","and *ROUND.*"],"Vueltas, y vueltas, y vueltas.",.5),
("Where is Vito?",["Where is *VITO?*"],"¿Dónde está Vito?",1.5),
("Ten years. No tricks.",["*TEN* years.","No *TRICKS.*"],"Diez años. Sin trucos.",1.9)]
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
if INTRO:
    w=wave.open(INTRO); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768; add(mus,0,a/np.sqrt((a**2).mean())*.24); sigilo(len(a)/SR-.1,s[3])
else: tema(0,s[1]); sigilo(s[1],s[3]); sigilo(s[3],s[4])
for k,m in enumerate([57,60,64,69,68,69]): add(mus,s[4]+k*E*.9,brass(m,E*.85 if k<5 else .8),.26); add(mus,s[4]+k*E*.9,kick(),.5)
c5=tl[5]["en"][1][0]; x=tt(c5-s[5]); add(mus,s[5],np.sin(2*np.pi*70*x)*x/x[-1],.4)
tema(s[6],s[7])
for k in range(8): add(mus,s[7]+k*.12,snare(),.12+.02*k)
for k,m in enumerate([69,73,76,81]): add(mus,s[7]+1.0+k*.12,brass(m,.14 if k<3 else .7),.28)
tema(s[8],DUR-.8)
def pop(f=500): x=tt(.12); return np.sin(2*np.pi*(f*x+f*4*x*x))*np.exp(-x*22)
add(fx,c[1]-.25,slide(1500,300,.3),.2); add(fx,c[1]+.05,boom(),1); add(fx,c[1]+.45,whoosh(.35),.8); add(fx,c[2],whoosh(),.5); add(fx,c[2]+.75,bell(98,.8),.3)
e=tl[1]["en"]
for k in range(3): add(fx,e[1][0]+.12+k*.1,clunk(),.6)
for k in range(5): add(fx,e[1][0]+.6+k*.26,whoosh(.22),.5)
add(fx,e[2][0],pop(700),.6); add(fx,tl[2]["en"][1][0]+.15,boom(),.4)
for k in range(3): add(fx,s[3]+.15+k*.22,pop(380+k*70),.6)
add(fx,tl[3]["en"][1][0]+.2,bell(93,.8),.35)
add(fx,tl[4]["en"][1][0]+.05,whoosh(.4),.7); add(fx,tl[4]["en"][1][0]+.4,bell(98,.8),.35)
add(fx,s[5],slide(1400,250,c5-s[5]+.05),.22); add(fx,c5+.08,boom(),1.3); add(fx,c5+.6,clunk(),.5); add(fx,c5+.75,clunk(),.5)
k=0
while s[6]+k*.27<s[7]-.1: add(fx,s[6]+k*.27,whoosh(.25),.6); k+=1
for k in range(2): add(fx,s[7]+.27+k*.36,pop(330),.7)
add(fx,s[7]+1.0,boom(),.6); add(fx,s[8]+.02,clunk(),1); add(fx,s[8]+.05,boom(),.4); add(fx,tl[8]["fin"]+.25,bell(98,.8),.35); add(fx,DUR-.75,boom(),.9)
for t,a in vs: add(voc,t,a/np.sqrt((a**2).mean())*.17)
env=np.convolve(np.abs(voc)>.02,np.ones(6000)/6000,"same"); mix=voc+mus*(.55-.33*np.minimum(1,env*1.6))+fx*.5
mix=np.tanh(mix[:int(DUR*SR)]*1.35); mix/=abs(mix).max()/.93
w=wave.open(f"{out}/mix.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
print(DUR); [print(l["t"],l["fin"],l["en"]) for l in tl]
