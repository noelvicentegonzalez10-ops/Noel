"""Locución (Piper, voz es_ES davefx, CC0) + música suave. Escribe el WAV y muestra la duración de cada escena.
Uso: python3 audio.py ID salida.wav    PIPER_MODELO=ruta al .onnx"""
import json,os,sys,wave
import numpy as np
from piper import PiperVoice,SynthesisConfig
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D+'/../marketing/generador')
from musica import musica,SR
n=next(x for x in json.load(open(D+'/noticias.json')) if x['id']==sys.argv[1]);out=sys.argv[2]
v=PiperVoice.load(os.environ.get('PIPER_MODELO',D+'/voz/es_ES-davefx-medium.onnx'))
q,a,b=n['pregunta'];guion=n['voz'][:4]+[f'{q} {a}, o {b}. Te leo.']+n['voz'][4:]
trozos,dur=[],[]
for i,t in enumerate(guion):
    a=np.concatenate([c.audio_float_array for c in v.synthesize(t,SynthesisConfig(length_scale=0.92))])
    r=v.config.sample_rate;m=int(len(a)*SR/r);a=np.interp(np.arange(m)*r/SR,np.arange(len(a)),a)
    d=round((0.15+len(a)/SR+(0.9 if i==5 else 0.3))*30)/30   # múltiplo exacto de fotograma
    s=np.zeros(round(d*SR));p=int(.15*SR);s[p:p+len(a)]=a;trozos.append(s);dur.append(d)
voz=np.concatenate(trozos);voz/=np.abs(voz).max()
musica(len(voz)/SR,out,n['tono'],n['bpm'])
with wave.open(out) as w: mus=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
mus=np.pad(mus,(0,max(0,len(voz)-len(mus))))[:len(voz)]
mix=voz*.85+mus*.09
with wave.open(out,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes())
print(json.dumps(dur))
