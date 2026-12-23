import onnx,json,numpy as np,soundfile as sf,onnxruntime as ort
from kokoro_onnx import Kokoro
from guion import LINES
g=onnx.load('k.onnx'); g.graph.output.append(onnx.helper.make_empty_tensor_value_info('/encoder/Clip_output_0')); onnx.save(g,'kd.onnx')
s=ort.InferenceSession('kd.onnx'); k=Kokoro('k.onnx','voices.bin'); V=k.get_voice_style('am_fenrir'); tk=k.tokenizer
GAP={0:.12,1:.1,2:.2,3:.15,4:.3,5:.15,6:.2,7:.35,8:.35,9:.45,10:.55,11:.3,12:.9}
import re
t=.12; out=[np.zeros(int(.12*24000),np.float32)]; J=[]
for i,l in enumerate(LINES):
    # frases separadas: ritmo y tiempos mas claros
    ws=[];s0=t
    for part in re.findall(r'[^.!]+[.!]+',l):
        part=part.strip(); ph=tk.phonemize(part,'en-us').replace('fɚðə','fɚ ðə').replace('fɚɹə','fɚɹ ə').replace('ɪtɐ','ɪt ɐ'); T=tk.tokenize(ph)
        inp={'tokens':np.array([[0,*T,0]]),'style':V[len(T)].reshape(1,-1).astype(np.float32),'speed':np.array([1.1],np.float32 if 'float' in s.get_inputs()[2].type else np.int32)}
        a,d=s.run(None,inp); a=a.squeeze().astype(np.float32); d=d.squeeze()*600/24000; c=np.concatenate([[0],np.cumsum(d)])
        ix=[j for j,x in enumerate(ph) if x==' ']; b=[0]+[j+1 for j in ix]; e=ix+[len(ph)]; W=part.split(); assert len(W)==len(b),(W,ph)
        nz=np.where(np.abs(a)>.012)[0]; lo,hi=max(0,nz[0]-300),min(len(a),nz[-1]+900); o=t-lo/24000
        for w,x,y in zip(W,b,e):
            y2=y-1 if ph[y-1] in ',.!?' else y
            ws.append([w,round(max(t,c[x+1]+o),3),round(c[y2+1]+o,3)])
        a=a[lo:hi].copy(); n=200; a[:n]*=np.linspace(0,1,n); a[-n:]*=np.linspace(1,0,n); out.append(a); t+=len(a)/24000
        g_=.08; out.append(np.zeros(int(g_*24000),np.float32)); t+=int(g_*24000)/24000
    J.append(dict(s=round(s0,3),e=ws[-1][2],w=ws)); n=int(GAP[i]*24000); out.append(np.zeros(n,np.float32)); t+=n/24000
x=np.concatenate(out); sf.write('narr.wav',x,24000); json.dump(dict(dur=round(len(x)/24000,3),lines=J),open('timing.json','w'))
print(len(x)/24000)
for q in J: print(' '.join(f"{w}@{a:.2f}" for w,a,b in q['w']))
import sherpa_onnx as so,glob
from scipy.signal import resample_poly
p='asr/sherpa-onnx-whisper-base.en/base.en-'; r=so.OfflineRecognizer.from_whisper(p+'encoder.int8.onnx',p+'decoder.int8.onnx',p+'tokens.txt',num_threads=4)
y=resample_poly(x,2,3).astype(np.float32); cut=[0,J[4]['s'],J[8]['s'],len(x)/24000]
for a,b in zip(cut,cut[1:]):
    st=r.create_stream(); st.accept_waveform(16000,y[int(max(0,a-.05)*16000):int((b-.05)*16000)]); r.decode_stream(st); print('ASR:',st.result.text)
