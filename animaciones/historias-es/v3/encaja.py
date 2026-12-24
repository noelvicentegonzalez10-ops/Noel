"""Encaja una voz grabada en los tiempos del video. uso: encaja.py <voz.wav 48k mono> <segmentos.json> <plan.json> <salida.wav>
plan: {"dur":s,"lineas":[{"seg":[[i,t],...],"fin":t}]}  i = trozo de voz, t = inicio de su subtitulo"""
import sys,json,subprocess,numpy as np,soundfile as sf
x,SR=sf.read(sys.argv[1]); seg=json.load(open(sys.argv[2])); P=json.load(open(sys.argv[3])); N=int(P['dur']*SR); o=np.zeros(N+SR)
# reparto: tempo parecido en todo el video, cada trozo cerca de su subtitulo (puede adelantarse o atrasarse un poco)
F=np.arange(1.0,1.42,.02); G=.045; T=.02; est={0:(0.,None,None)}   # fin(en pasos de T) -> (coste, anterior, datos); programacion dinamica por linea
capas=[{(0,1.2):(0.,None,None)}]
for q,L in enumerate(P['lineas']):
    sig={}
    for (fk,fa),(c0,_,_) in capas[-1].items():
        for f in F:
            fin=fk*T; r=[]; c=c0+6*(f-1.2)**2*len(L['seg'])+9*(f-fa)**2
            for n,(i,t) in enumerate(L['seg']):
                a=max(t-(.22 if q<len(P['lineas'])-1 else 0),fin+(G if n else (.12 if q else .05))); d=(seg[i][1]-seg[i][0])/f; r.append((i,a,d)); fin=a+d; e=a-t; c+=e*e*(1.5 if e<0 else 1)
            if fin>P['dur']-.35: continue
            k=(round(fin/T),round(float(f),2))
            if k not in sig or c<sig[k][0]: sig[k]=(c,(fk,fa),(float(f),r,fin))
    mejores=sorted(sig.items(),key=lambda z:z[1][0])[:250]; capas.append(dict(mejores))
k=min(capas[-1],key=lambda z:capas[-1][z][0]); plan=[]
for C in capas[:0:-1]: _,k,dat=C[k]; plan.append(dat)
maxd=0
for L,(f,r,fin) in zip(P['lineas'],plan[::-1]):
    des=[a-t for (i,a,d),(_,t) in zip(r,L['seg'])]; maxd=max(maxd,max(map(abs,des))); print('tempo %.2f  fin %.2f/%.2f  desfase'%(f,fin,L['fin']),[round(q,2) for q in des])
    for i,a,d in r:
        s0,s1=max(0,seg[i][0]-.03),seg[i][1]+.04; y=x[int(s0*SR):int(s1*SR)].copy(); k=int(.02*SR); y[:k]*=np.linspace(0,1,k); y[-k:]*=np.linspace(1,0,k)
        y*=.1/(np.sqrt((y**2).mean())+1e-9)*(np.sqrt((y**2).mean())/.1)**.35
        sf.write('/dev/shm/a.wav',y,SR,subtype='FLOAT'); subprocess.run(['ffmpeg','-v','error','-y','-i','/dev/shm/a.wav','-af',f'rubberband=tempo={f}:pitchq=quality:window=standard:formant=preserved','-ar',str(SR),'-c:a','pcm_f32le','/dev/shm/b.wav'],check=True)
        z,_=sf.read('/dev/shm/b.wav'); j=max(0,int((a-.03/f)*SR)); z=z[:len(o)-j]; o[j:j+len(z)]+=z
o=o[:N]; sf.write(sys.argv[4],o/np.abs(o).max()*.9,SR); print('desfase maximo %.2f s'%maxd)
