"""Narracion de una voz, parrafo a parrafo sin trocear, con tiempos por palabra. uso: voz_seguida.py <modelos kokoro> <historia> <voz> <velocidad> <salida.wav>"""
import json,sys,re,numpy as np,soundfile as sf,onnxruntime as ort
from kokoro_onnx import Kokoro
M,nom,vn,sp,O=sys.argv[1:6]; sp=float(sp); s=ort.InferenceSession(M+'/kd.onnx'); k=Kokoro(M+'/k.onnx',M+'/voices.bin'); tk=k.tokenizer; R=24000; mez=[q.split(':') for q in vn.split('+')]; V=sum(k.get_voice_style(q[0])*float(q[1] if len(q)>1 else 1) for q in mez); import os; AG=float(os.environ.get('AGUDO',1)); sp/=AG; G=json.load(open(nom+'-guion.json'))
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(q[-1]+1,p[j]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
lim=lambda x:re.sub('[ˈˌ,.!?:;… ]','',x)
def separa(ph,W):
    """parte los grupos de fonemas que juntan dos o tres palabras (alineacion por distancia de edicion)"""
    T=ph.split(' '); S=[lim(tk.phonemize(w,'en-us')) for w in W]; F={(0,0):(0,None)}
    def corta(x,L):
        if len(L)==1: return ed(lim(x),L[0]),[x]
        b=(1e9,None)
        for i in range(1,len(x)):
            if x[i-1] in 'ˈˌ': continue
            c,r=corta(x[i:],L[1:]); c+=ed(lim(x[:i]),L[0])
            if c<b[0]: b=(c,[x[:i]]+r)
        return b
    for j in range(len(T)):
        for i in range(len(W)):
            if (i,j) not in F: continue
            for n in (1,2,3):
                if i+n>len(W): break
                c,r=corta(T[j],S[i:i+n])
                if r is None: continue
                c+=F[i,j][0]+.3*(n-1)
                if (i+n,j+1) not in F or c<F[i+n,j+1][0]: F[i+n,j+1]=(c,(i,j,r))
    k=(len(W),len(T)); o=[]
    if k not in F: return ph
    while F[k][1]: i,j,r=F[k][1]; o=r+o; k=(i,j)
    return ' '.join(o)
t=.10; out=[np.zeros(int(.10*R),np.float32)]; J=[]
for L in G:
    txt=' '.join(x for _,x in L['t']); W=txt.split(); who=sum([[v]*len(x.split()) for v,x in L['t']],[])
    ph=tk.phonemize(txt,'en-us'); 
    # une fonemas de contracciones que el fonemizador junta con la palabra siguiente
    ph=ph.replace('fɚðə','fɚ ðə').replace('fɚɹə','fɚɹ ə').replace('ɪtɐ','ɪt ɐ').replace('ɔnðə','ɔn ðə').replace('ʌvðə','ʌv ðə').replace('ɪtwʌz','ɪt wʌz').replace('ðætwʌz','ðæt wʌz').replace('aɪvbɪn','aɪv bɪn').replace('ðɛɹwʌz','ðɛɹ wʌz').replace('ðɛɹwˌʌz','ðɛɹ wˌʌz').replace('wʌzɐ','wʌz ɐ').replace('hizoʊ','hiz oʊ')
    for a,b in L.get('fix',[]): ph=ph.replace(a,b)
    if len(ph.split(' '))<len(W): ph=separa(ph,W); print('separado:',ph)
    T=tk.tokenize(ph); inp={'tokens':np.array([[0,*T,0]]),'style':V[min(len(T),509)].reshape(1,-1).astype(np.float32),'speed':np.array([sp*L.get('v',1)],np.float32 if 'float' in s.get_inputs()[2].type else np.int32)}
    a,d=s.run(None,inp); a=a.squeeze().astype(np.float32); c=np.concatenate([[0],np.cumsum(d.squeeze()*600/R)])
    ix=[j for j,x in enumerate(ph) if x==' ']; b=[0]+[j+1 for j in ix]; e=ix+[len(ph)]
    if len(W)!=len(b): print('NO CUADRA',len(W),len(b),W,ph); sys.exit(1)
    nz=np.where(np.abs(a)>.008)[0]; lo,hi=max(0,nz[0]-500),min(len(a),nz[-1]+2400); o=t-lo/R; ws=[]
    for w,x,y,q in zip(W,b,e,who):
        y2=y
        while y2>x+1 and ph[y2-1] in ',.!?:;…—"': y2-=1
        ws.append([w,round(max(.02,c[x+1]+o),3),round(c[min(y2+1,len(c)-1)]+o,3),q])
    a=a[lo:hi].copy(); a[:480]*=np.linspace(0,1,480); a[-1900:]*=np.linspace(1,0,1900)**1.5; out.append(a); t+=len(a)/R
    J.append(dict(s=ws[0][1],e=ws[-1][2],w=ws)); n=int(L['g']*R); out.append(np.zeros(n,np.float32)); t+=n/R
x=np.concatenate(out)
if AG!=1:
    from scipy.signal import resample_poly
    x=resample_poly(x,1000,round(1000*AG)).astype(np.float32); q=lambda v:round(v/AG,3)
    for l in J: l['s']=q(l['s']); l['e']=q(l['e']); l['w']=[[a,q(b),q(c),d] for a,b,c,d in l['w']]
sf.write(O,x,R)
if len(sys.argv)<7: json.dump(dict(dur=round(len(x)/R,3),lines=J),open(nom+'.json','w'),ensure_ascii=False)
print(nom,vn,len(x)/R); [print(' '.join(f"{w}@{a:.2f}" for w,a,b,_ in q['w'])) for q in J]
