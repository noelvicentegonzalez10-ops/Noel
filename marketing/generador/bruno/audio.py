"""Voz (Piper), música original y efectos de "Bruno". Uso: python audio.py voz.onnx carpeta_salida"""
import sys,json,subprocess,wave,os
import numpy as np
voz,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True); SR=44100
# (texto, [(trozo EN, *clave*)], subtítulo ES, pausa posterior)
L=[
("Your battery was just murdered, by this guy!",["Your *BATTERY*","was just *MURDERED*","by this *GUY.*"],"A tu batería la acaba de matar este tipo.",.75),
("At home, twenty percent lasts three hours.",["At home,","*20%* lasts","*THREE* hours."],"En casa, el 20% dura tres horas.",.35),
("Because Bruno is asleep.",["Because *BRUNO*","is *ASLEEP.*"],"Porque Bruno está dormido.",1.0),
("But then, you go outside. Without a charger.",["But then, you go","*OUTSIDE.*","Without a *CHARGER.*"],"Pero sales a la calle. Sin cargador.",.7),
("And Bruno pulls the lever.",["And Bruno pulls","the *LEVER.*"],"Y Bruno tira de la palanca.",1.0),
("One percent.",["*ONE* percent."],"Uno por ciento.",.8),
("So, you buy a power bank.",["So you buy","a *POWER BANK.*"],"Así que te compras una batería externa.",.7),
("Bruno packs his bags.",["Bruno packs","his *BAGS.*"],"Bruno hace las maletas.",.8),
("And moves into the power bank.",["And moves into","the *POWER BANK.*"],"Y se muda a la batería externa.",.4),
("New house. Bigger lever.",["New *HOUSE.*","Bigger *LEVER.*"],"Casa nueva. Palanca más grande.",1.7)]
def tts(i,txt):
    f=f"{out}/v{i}.wav"
    subprocess.run([sys.executable,"-m","piper","-m",voz,"-f",f,"--length-scale","0.95"],input=txt.encode(),check=True,stderr=subprocess.DEVNULL)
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
root=[38,38,43,37]; mel=[62,None,65,69,68,None,69,65, 62,None,65,69,74,73,None,69, 67,None,70,74,73,None,74,70, 69,68,69,73,76,None,73,None]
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
        else: add(mus,t,pizz([53,57,56,57][(k//2)%4]+12,.2),.16)
        if k%4==2: add(mus,t,hat(),.3)
        t+=E;k+=1
def nana(a,b):
    for k,m in enumerate([77,74,72,74,77,81,79,77]*4):
        if a+k*E*1.4<b-.1: add(mus,a+k*E*1.4,bell(m),.2)
s=[l["t"] for l in tl]+[DUR]
def boom(): x=tt(1.1); return np.tanh((np.sin(2*np.pi*(38*x+10*(1-np.exp(-x*12))))*1.6+noise(1.1)[:len(x)]*np.exp(-x*18))*np.exp(-x*4))
def whoosh(d=.35):
    x=tt(d); n=np.convolve(noise(d),np.ones(14)/14,"same")[:len(x)]; return n*np.sin(np.pi*x/d)**2*2
def clunk(): x=tt(.2); return (np.sin(2*np.pi*310*x)+np.sin(2*np.pi*487*x)*.7+noise(.2)[:len(x)]*.5)*np.exp(-x*35)
def slide(a,b,d): x=tt(d); f=a*(b/a)**(x/d); p=2*np.pi*np.cumsum(f)/SR; return np.sign(np.sin(p))*.3*np.minimum(1,(d-x)/.05)
def snore(): x=tt(.75); return np.convolve(noise(.75),np.ones(40)/40,"same")[:len(x)]*(1+np.sin(2*np.pi*28*x))*np.sin(np.pi*x/.75)*2.2
tema(0,s[1]); sigilo(s[1],s[2]); nana(s[2],s[3]); sigilo(s[3],s[4]); 
x=tt(s[5]-s[4]); add(mus,s[4],np.sin(2*np.pi*73*x)*(.5+.5*np.sin(2*np.pi*11*x))*x/x[-1],.4)
for k,m in enumerate([62,61,60,57]): add(mus,s[5]+.15+k*.28,brass(m-5,.26 if k<3 else .6),.26)
for k,m in enumerate([62,66,69,74,69,74,78]): add(mus,s[6]+k*E*.8,brass(m,E*.75),.24); add(mus,s[6]+k*E*.8,kick(),.4)
for k,m in enumerate([69,65,62,61,62]): add(mus,s[7]+k*B*.8,bell(m),.3)
sigilo(s[8],s[9]); tema(s[9],DUR-.9)
c=[q[0] for q in tl[0]["en"]]
add(fx,c[1]-.1,whoosh(.25),.6); add(fx,c[1]+.1,boom(),.8); add(fx,c[2],whoosh(),.6); add(fx,c[2]+.75,bell(98,.8),.25)
add(fx,s[2]+.9,snore(),.8); add(fx,s[2]+1.8,snore(),.6)
o=tl[3]["en"]; add(fx,o[1][0],clunk(),.6)
for k in range(4): add(fx,o[2][0]+.1+k*.36,slide(880,620,.3),.26)
j=tl[4]["fin"]; add(fx,j,clunk(),.8); add(fx,j+.08,boom(),.8); add(fx,j+.1,slide(900,90,.8),.3)
add(fx,tl[6]["fin"]-.1,clunk(),.7); add(fx,tl[6]["fin"],slide(200,1200,.55),.22)
add(fx,s[8],whoosh(.6),.7)
j=tl[9]["fin"]+.3; add(fx,j,clunk(),.9); add(fx,j+.08,boom(),.95); add(fx,j+.1,slide(1200,60,.9),.3)
for t,a in vs: add(voc,t,a/np.sqrt((a**2).mean())*.17)
env=np.convolve(np.abs(voc)>.02,np.ones(6000)/6000,"same"); mix=voc+mus*(.55-.33*np.minimum(1,env*1.6))+fx*.5
mix=np.tanh(mix[:int(DUR*SR)]*1.35); mix/=abs(mix).max()/.93
w=wave.open(f"{out}/mix.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
print(DUR); [print(l["t"],l["fin"],l["en"]) for l in tl]
