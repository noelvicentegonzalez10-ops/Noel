"""Narracion con tiempos por palabra. uso: voz.py <carpeta modelos kokoro> <carpeta salida>"""
import json,sys,re,numpy as np,soundfile as sf,onnxruntime as ort
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
from guion import HISTORIAS,VOCES
M,O=sys.argv[1:3]; s=ort.InferenceSession(M+'/kd.onnx'); k=Kokoro(M+'/k.onnx',M+'/voices.bin'); tk=k.tokenizer; R=24000
for nom,H in HISTORIAS.items():
    t=.12; out=[np.zeros(int(.12*R),np.float32)]; J=[]
    for L,gap in H:
        ws=[]; s0=t
        for vz,txt in L:
            vn,pit,sp=VOCES[vz]; V=k.get_voice_style(vn)
            for part in re.findall(r'[^.!?:]+(?:\.\.\.|[.!?:])+',txt):
                part=part.strip(); W=part.split(); ph=tk.phonemize(part,'es-419'); T=tk.tokenize(ph)
                inp={'tokens':np.array([[0,*T,0]]),'style':V[len(T)].reshape(1,-1).astype(np.float32),'speed':np.array([sp/pit],np.float32 if 'float' in s.get_inputs()[2].type else np.int32)}
                a,d=s.run(None,inp); a=a.squeeze().astype(np.float32); d=d.squeeze()*600/R; c=np.concatenate([[0],np.cumsum(d)])/pit
                if pit!=1: a=resample_poly(a,100,int(100*pit)).astype(np.float32)
                ix=[j for j,x in enumerate(ph) if x==' ']; b=[0]+[j+1 for j in ix]; e=ix+[len(ph)]; assert len(W)==len(b),(W,ph)
                nz=np.where(np.abs(a)>.012)[0]; lo,hi=max(0,nz[0]-300),min(len(a),nz[-1]+900); o=t-lo/R
                for w,x,y in zip(W,b,e):
                    y2=y
                    while y2>x+1 and ph[y2-1] in ',.!?:…': y2-=1
                    ws.append([w,round(max(t,c[x+1]+o),3),round(c[min(y2+1,len(c)-1)]+o,3),vz])
                a=a[lo:hi].copy(); n=200; a[:n]*=np.linspace(0,1,n); a[-n:]*=np.linspace(1,0,n); out.append(a); t+=len(a)/R
                g=.26 if part.endswith('...') else .08; out.append(np.zeros(int(g*R),np.float32)); t+=int(g*R)/R
        J.append(dict(s=round(s0,3),e=ws[-1][2],w=ws)); n=int(gap*R); out.append(np.zeros(n,np.float32)); t+=n/R
    x=np.concatenate(out); sf.write(f'{O}/{nom}.wav',x,R); json.dump(dict(dur=round(len(x)/R,3),lines=J),open(nom+'.json','w'),ensure_ascii=False)
    print(nom,len(x)/R)
    for q in J: print(' '.join(f"{w}@{a:.2f}" for w,a,b,_ in q['w']))
