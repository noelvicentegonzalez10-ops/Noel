"""Mezcla: voz + música original sintetizada + efectos -> mezcla.wav"""
import json,os,wave,subprocess,numpy as np
from scipy.signal import butter,sosfilt
S=os.environ["TRAB"]; TL=json.load(open(S+"/timeline.json")); EV={e["id"]:e for e in TL["ev"]}; SR=44100; N=int((TL["dur"]+.05)*SR); B=60/TL["bpm"]; rng=np.random.default_rng(3)
mus=np.zeros(N+SR*4); fx=np.zeros(N+SR*4); voz=np.zeros(N+SR*4)
def add(b,x,t,g=1):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    x=x[:len(b)-i]; b[i:i+len(x)]+=x*g
T=lambda d:np.arange(int(d*SR))/SR
def filt(x,f,k="low",o=2): return sosfilt(butter(o,f,k,fs=SR,output="sos"),x)
hz=lambda m:440*2**((m-69)/12)
def kick(): t=T(.32); return np.tanh(2.2*np.sin(2*np.pi*(48*t+ (150/28)*(1-np.exp(-28*t))))*np.exp(-t*8))
def snare(): t=T(.2); return filt(rng.standard_normal(len(t)),1200,"high")*np.exp(-t*24)*.6+np.sin(2*np.pi*210*t)*np.exp(-t*30)*.6
def hat(): t=T(.05); return filt(rng.standard_normal(len(t)),7000,"high")*np.exp(-t*80)
def bass(m,d): t=T(d); return np.tanh(2.5*np.sin(2*np.pi*hz(m)*t+.6*np.sin(2*np.pi*hz(m)*t)))*np.minimum(1,t/.005)*np.exp(-t*2.2)*np.minimum(1,(d-t)/.02)
def brass(m,d): t=T(d); x=sum(((hz(m)*q*t)%1*2-1) for q in(1,1.006,.994)); return filt(x,2400)*np.minimum(1,t/.012)*np.minimum(1,(d-t)/.04)*.33
def pizz(m): t=T(.35); return (np.sin(2*np.pi*hz(m)*t)+.5*np.sin(4*np.pi*hz(m)*t)*np.exp(-t*12)+.2*np.sin(6*np.pi*hz(m)*t)*np.exp(-t*20))*np.exp(-t*11)
def boing(f=130,d=.3): t=T(d); return np.sin(2*np.pi*np.cumsum(f*(1+.9*t/d+.35*np.sin(2*np.pi*22*t)*np.exp(-t*6)))/SR)*np.exp(-t*7)
def woosh(d,a=400,b=3000):
    x=rng.standard_normal(int(d*SR)); t=np.linspace(0,1,len(x)); lo=filt(x,a);hi=filt(x,[a,b],"band"); return (lo*(1-t)+hi*t)*np.sin(np.pi*t)**1.5
def slide(f0,f1,d,vib=6): t=T(d); f=f0*(f1/f0)**(t/d)*(1+.02*np.sin(2*np.pi*vib*t)); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*np.minimum(1,t/d))**.4
def bell(f,d=.9): t=T(d); return sum(g*np.sin(2*np.pi*f*q*t)*np.exp(-t*k) for q,g,k in((1,1,5),(2.76,.5,8),(5.4,.25,14)))
K,SN=kick(),snare()
def rd(f): w=wave.open(f); return np.frombuffer(w.readframes(10**9),np.int16)/32768.
# coro: "¡mueve!" con varias voces
from piper_tts import PiperVoice,SynthesisConfig
CH=[]
for v,spk,ps in(("es_ES-davefx-medium",None,(0,4,-5)),("es_ES-sharvard-medium",1,(0,3)),("es_ES-sharvard-medium",0,(0,))):
    pv=PiperVoice.load(f"{S}/voz/{v}.onnx"); f=f"{S}/w/mv.wav"
    with wave.open(f,"wb") as w: pv.synthesize_wav("¡Mueve!",w,syn_config=SynthesisConfig(speaker_id=spk,length_scale=.8))
    for p in ps:
        q=2**(p/12); subprocess.run(["ffmpeg","-v","error","-y","-i",f,"-af",f"asetrate=22050*{q},aresample={SR},atempo={1/q:.4f},silenceremove=start_periods=1:start_threshold=-38dB,areverse,silenceremove=start_periods=1:start_threshold=-38dB,areverse","-ac","1",f+"2.wav"],check=True)
        x=rd(f+"2.wav"); CH.append(x/np.abs(x).max())
def coro(t0,t1,A=1):
    nb=round((t1-t0)/B); root=[33,33,36,31]
    for b in range(nb):
        t=t0+b*B; r=root[(b//2)%4]
        add(mus,K,t,.95); add(mus,SN,t+B*.75,.5); add(mus,SN,t+B*.5,.35 if b%2 else .15)
        for h in range(4): add(mus,hat(),t+h*B/4,.16 if h%2 else .1)
        add(mus,bass(r+12,B*.45),t,.5); add(mus,bass(r+12,B*.24),t+B*.75,.45)
        for m in(0,3,7): add(mus,brass(r+36+m,B*.2),t+B*.5,.13)
        mel=[12,15,12,10,7,10,12,15][b%8]; add(mus,brass(r*0+57+mel,B*.42),t,.22)
        add(fx,boing(115 if b%2 else 150,.32),t,.42*A)
        if b%4!=3 or b==nb-1:
            for k,x in enumerate(CH): add(voz,x,t+k*.004,.17*A)
    t=T(t1-t0); add(fx,filt(rng.standard_normal(len(t)),90)*4*np.minimum(1,(t1-t0-t)/.2),t0,.25*A)
def cama(a,b,modo=0,g=.2):
    t=a;k=0; n={0:[57,64,60,64,57,65,60,65],1:[57,60,64,60],2:[45,52,57,52]}[modo]; st=B/2 if modo==0 else B
    while t<b-.05: add(mus,pizz(n[k%len(n)]+(12 if modo==0 and k%16>7 else 0)),t,g); (k%4==0 and modo==0) and add(mus,K,t,.22); (k%4==2 and modo==0) and add(mus,hat(),t,.12); t+=st;k+=1
ids=[e["id"] for e in TL["ev"]]
for e in TL["ev"]:
    if e["id"][0]=="c": coro(e["t0"],e["t1"],1.15 if e["id"]=="c4" else (.75 if e["id"]=="c3" else 1))
    elif e["words"]: add(voz,rd(f"{S}/w/{e['id']}.wav"),e["t0"],1.0)
z=lambda i:EV[i]["t0"]; f=lambda i:EV[i]["t1"]
cama(0,z("s3"),0,.2); cama(f("c1"),z("s7b"),0,.17); cama(f("c2"),z("s10b")-.05,0,.17); cama(z("s11"),z("s12b"),1,.24); cama(z("s12b"),z("c3"),0,.14); cama(z("s14"),z("c5"),2,.2)
# efectos
for i in range(3): add(fx,bell(1320 if i%2 else 1050,.5),z("s2")+1.0+i*.13,.16)
add(fx,slide(180,420,.8),z("s3")+.05,.12); add(fx,K,z("s3")+.86,1.1); add(fx,woosh(.8),z("s3"),.25)
add(fx,slide(300,160,.4),z("s3b"),.08)
add(fx,woosh(1.5),z("s4")-.1,.6); add(fx,slide(500,1500,1.5,9),z("s4")+.1,.1); add(fx,slide(700,1900,1.2,11),z("s4")+.35,.07)
for i in range(14): add(fx,bell(1900,.06),z("s5")+i*.13,.05)
add(fx,woosh(.5),z("s6")+.45,.5); add(fx,SN,z("s6")+.95,.9)
for i in range(6): add(fx,slide(500 if i%2 else 750,750 if i%2 else 500,.17,0)*.5+filt(rng.standard_normal(int(.17*SR)),3000,"high")*.25,z("s6b")+i*.19,.2)
add(fx,woosh(.6),z("s6b")+1.15,.5)
add(fx,slide(900,250,.45),z("s7"),.12); add(fx,boing(90,.5),z("s7")+.4,.6)
for i in range(16): add(fx,pizz(60+i)*.5,z("s7b")+i*(f("s7b")-z("s7b"))/16,.12)
r=filt(rng.standard_normal(int(.4*SR)),900,"high")*(np.sign(np.sin(2*np.pi*55*T(.4)))*.5+.5)*np.exp(-T(.4)*5); add(fx,r,z("c2")+2*B,.9)
add(fx,slide(1200,500,1.0,8),z("s8b"),.06); add(fx,woosh(1.6),z("s8"),.3)
for i in range(3): add(fx,bell(1320 if i%2 else 1050,.5),z("s10")+.75+i*.13,.15)
for j in range(4):  # grillos
    for q in range(4): add(fx,np.sin(2*np.pi*4300*T(.03))*np.hanning(int(.03*SR)),EV["s10b"]["words"][0][2]+.12+j*.27+q*.045,.13)
add(fx,slide(900,1500,.12,0),z("s11")+1.2,.15)
add(fx,slide(300,520,.4),z("s12")+.35,.1)
t=T(1.3); add(fx,filt(rng.standard_normal(len(t)),140)*5*(t/1.3)**2,z("s13")+.1,.7)
t4=z("c4")+4*B; add(fx,filt(rng.standard_normal(int(1.4*SR)),300)*3*np.exp(-T(1.4)*2.5),t4,.9); add(fx,slide(400,2200,1.7,10),t4,.13); add(fx,slide(600,1700,1.5,12),t4+.1,.09); add(fx,woosh(1.6),t4,.7)
t=T(2.4); add(fx,filt(rng.standard_normal(len(t)),110)*5*(t/2.4),z("s15")+.2,.5)
add(fx,slide(300,2400,1.2,9),z("c5")+.05,.14)
# ducking y limitador
env=filt(np.abs(voz),6); duck=1/(1+4.5*np.clip(env,0,.25)); x=(voz*1.0+mus*.62*duck+fx*.75*(.4+.6*duck))[:N]
x=np.tanh(x*1.15); x/=np.abs(x).max()/.94
w=wave.open(S+"/mezcla0.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg","-v","error","-y","-i",S+"/mezcla0.wav","-af","loudnorm=I=-14:TP=-1.2:LRA=8","-ar","44100","-ac","2",S+"/mezcla.wav"],check=True)
