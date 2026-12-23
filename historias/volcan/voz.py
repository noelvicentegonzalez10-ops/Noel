"""Genera la voz (Piper, voces libres) y la línea de tiempo -> audio/*.wav + timeline.json"""
import json,subprocess,wave,re,os,numpy as np,sys
from piper_tts import PiperVoice, SynthesisConfig
S=os.environ.get("TRAB","."); V=f"{S}/voz/"; O=f"{S}/w/"; os.makedirs(O,exist_ok=True)
SR=44100
vs={}
def tts(txt,v,spk,semi,speed,out):
    if v not in vs: vs[v]=PiperVoice.load(V+v+".onnx")
    with wave.open(O+"tmp.wav","wb") as w: vs[v].synthesize_wav(txt,w,syn_config=SynthesisConfig(speaker_id=spk,length_scale=1.0,noise_scale=.7,noise_w_scale=.7))
    r=wave.open(O+"tmp.wav").getframerate(); p=2**(semi/12)
    subprocess.run(["ffmpeg","-v","error","-y","-i",O+"tmp.wav","-af",f"asetrate={int(r*p)},aresample={SR},atempo={speed/p:.4f},silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse,highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-15:TP=-1.5","-ar",str(SR),"-ac","1",out],check=True)
    w=wave.open(out); return w.getnframes()/SR
N=("es_ES-davefx-medium",None,1.2,1.06)      # narrador (Paco)
M=("es_ES-sharvard-medium",1,1,1.12)          # alcaldesa
B=("es_ES-sharvard-medium",0,-1,1.0)          # panadero
A=("es_ES-sharvard-medium",1,-1.5,1.0)        # abuela
# (id, voz, texto, pausa_después, mínimo)
G=[
("s1",N,"En este pueblo hay un volcán.",.12,0),
("s2",N,"Y todos los días, a las siete de la mañana,",.12,0),
("s3",N,"se da la vuelta,",.25,0),
("s3b",N,"y mueve el culo.",.15,0),
("c1",None,"MUEVE MUEVE MUEVE",0,3),
("s4",N,"Y el pueblo entero sale volando.",.2,0),
("s5",N,"Los científicos dicen que es un terremoto.",.2,0),
("s5b",N,"Yo digo que es un culo.",.35,0),
("s6",N,"La alcaldesa le puso una multa.",.25,0),
("s6b",N,"Y se limpió con ella.",.45,0),
("s7",N,"Le hicimos unos calzoncillos gigantes.",.25,0),
("s7b",N,"Duraron tres segundos.",.1,0),
("c2",None,"MUEVE MUEVE MUEVE",0,3),
("s8",N,"El panadero reparte el pan volando.",.05,0),
("s8b",B,"¡Paaaan!",.2,1.0),
("s9",N,"Mi abuela lleva tres años sin tocar el suelo.",.15,0),
("s9b",A,"¡Qué vistas, hijo!",.35,0),
("s10",N,"Pero un día, a las siete,",.3,0),
("s10b",N,"nada.",.9,0),
("s11",N,"El volcán estaba triste.",.4,0),
("s12",N,"Así que nos dimos la vuelta todos,",.2,0),
("s12b",N,"y lo movimos nosotros.",.15,0),
("c3",None,"MUEVE MUEVE MUEVE",0,2),
("s13",N,"Y el volcán contestó.",.3,0),
("c4",None,"MUEVE MUEVE MUEVE",0,4),
("s14",N,"Mamá, hoy no llego a comer.",.5,0),
("s15",N,"Un momento.",.6,0),
("s15b",N,"¿La luna también tiene culo?",.35,0),
("c5",None,"MUEVE MUEVE",0,1.5),
]
BPM=132; BAR=60/BPM*2
import sherpa_onnx as so,difflib,shutil
_d=S+"/asr/sherpa-onnx-whisper-small/small-"
_r=so.OfflineRecognizer.from_whisper(encoder=_d+"encoder.int8.onnx",decoder=_d+"decoder.int8.onnx",tokens=_d+"tokens.txt",language="es",num_threads=4)
def nota(f,txt):
    a=np.frombuffer(wave.open(f).readframes(10**9),np.int16)/32768.; a=np.r_[np.zeros(8000),a,np.zeros(16000)].astype(np.float32); st=_r.create_stream(); st.accept_waveform(44100,a); _r.decode_stream(st)
    n=lambda x: re.sub(r"[^a-zñ0-9 ]","",x.lower().translate(str.maketrans("áéíóú","aeiou")).replace("7","siete").replace("3","tres")).strip(); return difflib.SequenceMatcher(None,n(txt),n(st.result.text)).ratio(),st.result.text
def mejor(txt,v,out):
    b=(-1,)
    for k in range(5):
        d=tts(txt,*v,out+".t.wav"); q,h=nota(out+".t.wav",txt)
        if q>b[0]: b=(q,d,h); shutil.copy(out+".t.wav",out)
        if q>.985: break
    print("TOMA",round(b[0],2),txt,"|",b[2]); return b[1]
def syl(w): return max(1,len(re.findall(r"[aeiouáéíóúü]+",w.lower())))+ .25+ .04*len(w)
t=0; TL=[]
for id,v,txt,pau,mi in G:
    if v is None:
        d=mi*BAR; e=dict(id=id,t0=t,t1=t+d,txt=txt,words=[])
    else:
        d=mejor(txt,v,f"{O}{id}.wav"); W=txt.split(); 
        x=np.array([syl(w)+(1.0 if w[-1] in ",.:" and i<len(W)-1 else 0) for i,w in enumerate(W)]); c=np.r_[0,np.cumsum(x)]/x.sum()*d
        e=dict(id=id,t0=t,t1=t+max(d,mi)+pau,txt=txt,words=[[w,t+c[i],t+c[i+1]] for i,w in enumerate(W)],voz=("N" if v is N else "X"))
        # pausas reales en comas: ajustar con el silencio más largo
        a=np.frombuffer(wave.open(f"{O}{id}.wav").readframes(10**9),np.int16)/32768.; h=441; env=np.sqrt(np.mean(a[:len(a)//h*h].reshape(-1,h)**2,1)); e["env"]=[round(float(z),3) for z in env]
    t=e["t1"]; TL.append(e)
json.dump(dict(dur=t,bpm=BPM,ev=TL),open(f"{S}/timeline.json","w"),ensure_ascii=False)
for e in TL: print(e["id"],round(e["t0"],2),round(e["t1"]-e["t0"],2),e["txt"])
print("TOTAL",t)
