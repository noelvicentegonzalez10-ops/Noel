"""Subtítulos palabra a palabra + montaje final 1080x1920. uso: montaje.py salida.mp4"""
import json,os,sys,subprocess,math
from PIL import Image,ImageDraw,ImageFont
S=os.environ["TRAB"]; TL=json.load(open(S+"/timeline.json")); FPS=24; W,H=1080,1920; B=60/TL["bpm"]
FN="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"; C={}
def spr(tx,size,colr):
    k=(tx,size,colr)
    if k not in C:
        f=ImageFont.truetype(FN,size); 
        while f.getlength(tx)>W*.88: size-=4; f=ImageFont.truetype(FN,size)
        b=f.getbbox(tx,stroke_width=13); im=Image.new("RGBA",(b[2]-b[0]+40,b[3]-b[1]+50),(0,0,0,0)); d=ImageDraw.Draw(im); o=(20-b[0],16-b[1])
        d.text((o[0],o[1]+9),tx,font=f,fill=(0,0,0,255),stroke_width=13,stroke_fill=(0,0,0,255)); d.text(o,tx,font=f,fill=colr,stroke_width=13,stroke_fill=(0,0,0,255)); d.text(o,tx,font=f,fill=colr); C[k]=im
    return C[k]
CORTAS={"en","el","la","las","los","un","una","y","a","de","se","le","lo","que","es","con","no","su","mi","al","nos","unos","ha","pero","por","está","hay"}
def grupos(ws):
    G=[];c=[]
    for w in ws:
        c.append(w); t=w[0].lower().strip("¿¡.,!?:")
        if not(t in CORTAS and len(c)<3): G.append(c); c=[]
    if c: G.append(c)
    return [(" ".join(w[0] for w in g).upper().strip(".,:"),g[0][1],g[-1][2]) for g in G]
SUB=[]
for e in TL["ev"]:
    if e["words"]:
        g=grupos(e["words"]); y="s8b s9b".split(); 
        for i,(t,a,b) in enumerate(g): SUB.append((a,g[i+1][1] if i+1<len(g) else min(b+.12,e["t1"]),t,e["id"] in y,.81 if e["id"] in("s5","s5b","s6","s10b","s13","s14","s15","s15b") else .69))
def frame(f):
    t=(f+.5)/FPS; im=Image.open(f"{S}/f/{f:05d}.jpg").convert("RGB").resize((W,H),Image.LANCZOS)
    for e in TL["ev"]:
        if e["id"][0]=="c" and e["t0"]<=t<e["t1"]:
            u=t-e["t0"]; k=int(u/B); q=(u/B)%1; s=spr("MUEVE MUEVE MUEVE" if e["id"]!="c5" else "MUEVE MUEVE",92,(255,222,40)); z=1+.10*math.exp(-q*5); s=s.resize((int(s.width*z),int(s.height*z)),Image.BICUBIC).rotate(4 if k%2 else -4,Image.BICUBIC,expand=True); im.paste(s,((W-s.width)//2,int(H*(.17 if e["id"]!="c5" else .86))-s.height//2),s); return im
    for a,b,tx,am,yy in SUB:
        if a<=t<b:
            s=spr(tx,100,(255,222,40) if am else (255,255,255)); z=min(1,.72+.28*(t-a)/.07)
            if z<1: s=s.resize((int(s.width*z),int(s.height*z)),Image.BICUBIC)
            im.paste(s,((W-s.width)//2,int(H*yy)-s.height//2),s); break
    return im
if __name__=="__main__":
    if sys.argv[1]=="test":
        for f in map(int,sys.argv[2:]): frame(f).save(f"{S}/p/m{f:05d}.jpg")
        sys.exit()
    N=int(TL["dur"]*FPS); p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",S+"/mezcla.wav","-vf","unsharp=5:5:0.5,eq=saturation=1.08:contrast=1.03","-c:v","libx264","-preset","medium","-crf","22","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",sys.argv[1]],stdin=subprocess.PIPE)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex:
        for b in range(0,N,48):
            for im in ex.map(frame,range(b,min(N,b+48))): p.stdin.write(im.tobytes())
    p.stdin.close(); sys.exit(p.wait())
