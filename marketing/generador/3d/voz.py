"""Voz con Piper (varias tomas, elige la que Whisper entiende mejor):
python voz.py modelo.onnx hablante carpeta_whisper salida -> 00.wav.. + durs.json + words.json"""
import sys,os,wave,json,re,difflib,subprocess,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from guion import GUION
from piper import PiperVoice,SynthesisConfig
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
v=PiperVoice.load(sys.argv[1]); sp=int(sys.argv[2]); m=WhisperModel(sys.argv[3],compute_type="int8",cpu_threads=4); o=sys.argv[4]; os.makedirs(o,exist_ok=True)
n=lambda s:re.sub(r"[^a-zñ ]","",s.lower().translate(str.maketrans("áéíóúü","aeiouu"))).strip().replace("mil","mil")
def rd(f):
    with wave.open(f) as w: return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768,w.getframerate()
D=[];WD=[]
for i,(t,_) in enumerate(GUION):
    best=None
    for k,(ls,tx) in enumerate([(1.12,t),(1.2,t),(1.2,t.replace("Sweet Dreams","suit drims").replace("snack","esnac")),(1.28,t)]):
        if i==2: ls*=1.15
        f=f"{o}/{i:02}_{k}.wav"
        with wave.open(f+".r","wb") as w: v.synthesize_wav(tx,w,syn_config=SynthesisConfig(length_scale=ls,speaker_id=sp,noise_scale=.6,noise_w_scale=.6))
        S="silenceremove=start_periods=1:start_threshold=-45dB"
        subprocess.run(["ffmpeg","-v","error","-y","-f","wav","-i",f+".r","-af",f"{S},areverse,{S},areverse,aresample=44100,asetrate=44100*1.04,aresample=44100,acompressor=threshold=-18dB:ratio=3:makeup=2",f],check=True); os.remove(f+".r")
        x,sr=rd(f); s,_=m.transcribe(resample_poly(x,160,441).astype(np.float32),language="es",word_timestamps=True,beam_size=3); ws=[(q.word.strip(),float(q.start),float(q.end)) for g in s for q in g.words]
        h=" ".join(q[0] for q in ws); sc=difflib.SequenceMatcher(None,n(t),n(h)).ratio()
        if best is None or sc>best[0]+.001: best=(sc,f,ws,len(x)/sr,h)
        if sc>.97: break
    os.replace(best[1],f"{o}/{i:02}.wav"); D.append(best[3]); WD.append(best[2]); print(i,round(best[0],2),round(best[3],2),best[4],flush=True)
    for k in range(4):
        if os.path.exists(f"{o}/{i:02}_{k}.wav"): os.remove(f"{o}/{i:02}_{k}.wav")
json.dump(D,open(f"{o}/durs.json","w")); json.dump(WD,open(f"{o}/words.json","w")); print("total",sum(D))
