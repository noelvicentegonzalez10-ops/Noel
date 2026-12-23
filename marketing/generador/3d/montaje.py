"""python montaje.py durs.json words.json carpeta_voz carpeta_fotogramas fuente.ttf salida.mp4 [--hoja]
Une fotogramas + subtítulos palabra a palabra + voz + música + efectos."""
import sys,os,json,math,wave,subprocess,tempfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(H,"..")]
from guion import planos,FPS,GUION
from musica import musica
durs,words,vz,fr,font,out=sys.argv[1:7]
P,V,T=planos(json.load(open(durs))); WD=json.load(open(words)); SR=44100; N=int(T*SR)+SR; W,HH=1080,1920
# ---------- subtítulos ----------
subs=[]
for (txt,t0,d),ws in zip(V,WD):
    tk=txt.split(); clean=[k.strip("¡!¿?.,…").lower() for k in tk]
    if len(ws)==len(tk): st=[w[1] for w in ws]
    else:
        # reparto por longitud, con pausa tras puntuación
        L=[len(k)+1.5 for k in clean]; st=[];a=0
        for k,l in zip(tk,L): st.append(a); a+=l+(4 if k[-1] in ".!…?" else 1.5 if k[-1]=="," else 0)
        st=[x/a*d for x in st]
    st[0]=0
    for i,w in enumerate(clean):
        w={"sweet":"Sweet","dreams":"Dreams","pata":"Pata","turbo":"Turbo","mimopata":"mimopata.com" if False else "Mimopata"}.get(w,w)
        subs.append((w,t0+st[i],t0+(st[i+1] if i+1<len(st) else d+.12)))
def sprite(w,cache={}):
    if w not in cache:
        f=ImageFont.truetype(font,104); l,t,r,b=f.getbbox(w,stroke_width=11); im=Image.new("RGBA",(r-l+40,b-t+40)); d=ImageDraw.Draw(im)
        d.text((20-l,28-t),w,font=f,fill=(0,0,0,150),stroke_width=11,stroke_fill=(0,0,0,150)); im=im.filter(ImageFilter.GaussianBlur(5)); d=ImageDraw.Draw(im)
        d.text((20-l,20-t),w,font=f,fill=(222,255,70),stroke_width=9,stroke_fill=(18,24,6)); cache[w]=im
    return cache[w]
def compose(i):
    t=i/FPS; im=Image.open(f"{fr}/{i:05}.png").convert("RGB").resize((W,HH),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2,55,2))
    im=Image.composite(im,DARK,VIG)
    for w,a,b in subs:
        if a<=t<b:
            s=sprite(w); k=min(1,(t-a)/.09); z=.72+.36*k if k<1 else 1+.08*max(0,1-(t-a-.09)/.08); s=s.resize((int(s.width*z),int(s.height*z)),Image.BICUBIC); im.paste(s,(W//2-s.width//2,1150-s.height//2),s)
    n,a,b=P[-1]
    if t>=a+.35:  # cierre de marca
        k=min(1,(t-a-.35)/.22); z=k*(1+.18*math.sin(k*math.pi)); f=ImageFont.truetype(font,150); c=Image.new("RGBA",(W,420)); d=ImageDraw.Draw(c)
        d.text((W/2,130),"mimopata",font=f,anchor="mm",fill=(255,255,255),stroke_width=14,stroke_fill=(224,110,40)); d.text((W/2,290),"Link en la bio",font=ImageFont.truetype(font,72),anchor="mm",fill=(222,255,70),stroke_width=8,stroke_fill=(18,24,6))
        c=c.resize((max(1,int(W*z)),max(1,int(420*z)))); im.paste(c,(W//2-c.width//2,400-c.height//2),c)
    return im
y,x=np.mgrid[0:HH,0:W]; r=np.hypot((x-W/2)/(W*.75),(y-HH/2)/(HH*.72)); VIG=Image.fromarray((255*(1-.38*np.clip(r-.55,0,1)**1.3)).clip(0,255).astype("uint8")); DARK=Image.new("RGB",(W,HH),(8,10,25))
if "--hoja" in sys.argv:
    os.makedirs(out,exist_ok=True)
    for n,a,b in P:
        i=int((a+(b-a)*.7)*FPS)
        if os.path.exists(f"{fr}/{i:05}.png"): compose(i).resize((360,640)).save(f"{out}/{i:05}.png")
    sys.exit()
# ---------- audio ----------
rng=np.random.default_rng(1); fx=np.zeros(N)
def put(s,t,g=1): i=max(0,int(t*SR)); s=s[:max(0,N-i)]; fx[i:i+len(s)]+=s*g
tt=lambda d:np.arange(int(d*SR))/SR
def lp(x,f):
    X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(q/f)**4),len(x))
def hp(x,f): return x-lp(x,f)
def whoosh(d=.45,f=2500): t=tt(d); n=hp(lp(rng.standard_normal(len(t)),f),300); return n/np.abs(n).max()*np.sin(np.pi*t/d)**2
def sweep(f0,f1,d): t=tt(d); f=f0*(f1/f0)**(t/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t*200)*np.exp(-t*4/d)
def pop(f=500): return sweep(f,f*2.2,.11)
def thud(f=80,d=.35): t=tt(d); return (np.sin(2*np.pi*(f*t+25*np.exp(-t*30)/30*-10))+.4*lp(rng.standard_normal(len(t)),900))*np.exp(-t*12)
def boing(): t=tt(.55); return np.sin(2*np.pi*(190*t+9*np.sin(2*np.pi*9*t)*np.exp(-t*3)))*np.exp(-t*6)
def spark(n=6): 
    o=np.zeros(int(1.1*SR))
    for i in range(n): t=tt(.4); s=np.sin(2*np.pi*[1047,1319,1568,2093,2637,3136][i%6]*t)*np.exp(-t*9); j=int(i*.07*SR); o[j:j+len(s)]+=s*.5
    return o
def roar(d=.95):
    t=tt(d); f=105-25*t/d+9*np.sin(2*np.pi*23*t); s=2*((np.cumsum(f)/SR)%1)-1; s=np.tanh(3*lp(s+.7*rng.standard_normal(len(t)),900)); return s*np.minimum(1,t*14)*np.minimum(1,(d-t)*5)
def snore(): t=tt(.7); return lp((2*((62*t)%1)-1)*(.5+.5*np.sin(2*np.pi*24*t)),600)*np.sin(np.pi*t/.7)**2
A={n:(a,b) for n,a,b in P}; at=lambda n,u:A[n][0]+(A[n][1]-A[n][0])*u
for n in("aereo","lanzador","animales","unmetro","turbo","entreno","puerta","dragon","premio","ytu"): put(whoosh(.28),A[n][0]-.12,.13)
put(whoosh(.9,1600),0,.3); put(whoosh(),at("lanzador",.43),.55); put(whoosh(.8),at("vuelo",0),.3)
for i in range(4): put(pop(380+90*i),at("animales",min(.95,(i+.4)/7+.04)),.35)
put(roar(.5),at("animales",.55),.12)
put(pop(700),at("hola",.05),.35); put(whoosh(.3),at("unmetro",.27),.35); put(sweep(900,220,.35),at("unmetro",.36),.22); put(thud(),at("unmetro",.53),.8); put(boing(),at("unmetro",.6),.35)
put(sweep(300,520,.5),at("caracol",.1),.18); put(spark(4),at("turbo",.1),.22)
for i in range(26):
    f=rng.uniform(330,800); t0=A["risas"][0]+rng.uniform(0,.35)
    for j in range(7): 
        t=tt(.09); put((2*((f*(1-j*.03)*(1-t))*t%1)-1)*np.sin(np.pi*t/.09)**2,t0+j*.155,.028)
for n,k in(("entreno",2*np.pi/4.2),("diez",2*np.pi/15),("mil",2*np.pi/34)):
    t=A[n][0]+.05
    while t<A[n][1]-.05: put(whoosh(min(.3,k*.6),1300),t,.22); t+=k
put(sweep(180,330,.6),A["una"][0],.2); put(thud(60,.5),A["mil"][0],.6)
put(spark(6),at("bolsa",.42),.35); put(sweep(150,700,.7),at("lanza",.12),.12); put(whoosh(.8,4000),at("lanza",.48),.95); put(thud(48,.8),at("lanza",.53),1.1)
put(whoosh(1.1,1800),at("bosque",0),.35); put(spark(6),at("noche",.05),.3); put(whoosh(1.1,1000),at("noche",0),.2)
t=.5/3.2
while A["puerta"][0]+t<A["puerta"][1]: put(thud(110,.25),A["puerta"][0]+t,1.1); t+=1/3.2
put(sweep(500,1300,.35),at("susto",.1),.2); put(roar(),at("dragon",.05),.42); put(roar(.35),at("cara",.6),.1)
put(whoosh(.35),at("premio",.28),.35)
for i in range(3): put(thud(170,.12),at("premio",.56)+i*.13,.6)
put(spark(6),at("premio",.62),.3); put(snore(),at("duerme",.08),.45); put(snore(),at("duerme",.62),.35)
put(pop(500),at("final",.05),.5); put(spark(6),A["final"][0]+.35,.45)
tmp=tempfile.mkdtemp(); musica(T,tmp+"/m.wav",tonalidad=2,bpm=126,semilla=4)
def rd(f):
    with wave.open(f) as w: return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
mu=np.zeros(N); m=rd(tmp+"/m.wav"); mu[:len(m)]=m; vo=np.zeros(N)
for i,(_,t0,d) in enumerate(V): s=rd(f"{vz}/{i:02}.wav"); j=int(t0*SR); vo[j:j+len(s)]+=s/np.abs(s).max()*.9
env=lp(np.abs(vo),6); duck=1-.45*np.clip(env/.12,0,1); mix=vo+.17*mu*duck+.5*fx; mix=np.tanh(mix*1.05)[:int(T*SR)]
with wave.open(tmp+"/a.wav","wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix/np.abs(mix).max()*.95*32767).astype(np.int16).tobytes())
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{HH}","-r",str(FPS),"-i","-","-i",tmp+"/a.wav","-af","loudnorm=I=-15:TP=-1.5:LRA=9","-ar","44100","-ac","2","-c:v","libx264","-crf","19","-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",out],stdin=subprocess.PIPE)
n=math.ceil(T*FPS-1e-6)
for i in range(n): p.stdin.write(compose(i).tobytes())
p.stdin.close(); p.wait(); print("ok",out,T)
