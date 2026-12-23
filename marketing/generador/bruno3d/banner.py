# python banner.py carpeta_recortes salida.png "WORSE" "KARMA" "LEMA"   -> banner de YouTube 2560x1440 (zona segura central 1546x423)
import sys,os,json,base64,io,subprocess,math
import numpy as np
from PIL import Image
R,O,T1,T2,L=sys.argv[1:6]; im={}
for n in("chistera","esposas","sirena","bola","saco","moneda"):
    a,b=[np.asarray(Image.open(f"{R}/{n}-{s}.png").convert("RGB")).astype(float) for s in"ab"]
    al=np.clip(1-(b-a).mean(2)/245,0,1); al[al<.06]=0; al[al>.94]=1
    c=Image.fromarray(np.dstack([np.clip(a/np.maximum(al,.05)[...,None],0,255),al*255]).astype(np.uint8)); c=c.crop(c.getbbox())
    f=io.BytesIO(); c.save(f,"png"); im[n]=(base64.b64encode(f.getvalue()).decode(),c.size)
def ob(n,cx,cy,w,g=0,z=3): return f'<img src="data:image/png;base64,{im[n][0]}" style="position:absolute;left:{cx-w/2}px;top:{cy-w*im[n][1][1]/im[n][1][0]/2}px;width:{w}px;transform:rotate({g}deg);z-index:{z}">'
cx,cy=1280,720; P=lambda a,r=2600:f"{cx+r*math.cos(a)} {cy+r*math.sin(a)}"
rays="".join(f'<path d="M{cx} {cy}L{P(i*math.pi/14-.056)}L{P(i*math.pi/14+.056)}Z" fill="#7a5296" stroke="#17131c" stroke-width="4"/>' for i in range(28))
t=lambda s,y,z,c:f'<div style="position:absolute;left:1280px;top:{y}px;transform:translateX(-50%) rotate(-3deg);font:900 {z}px/1 Inter;letter-spacing:-6px;color:{c};-webkit-text-stroke:34px #17131c;paint-order:stroke fill;white-space:nowrap;z-index:9">{s}</div>'
D=[("esposas",745,625,310,-14),("saco",680,815,190,-8),("moneda",850,790,95,12),("sirena",1790,630,225,8),("bola",1895,845,280,-4),("moneda",1700,835,95,-15), # zona segura
("moneda",420,600,110,20),("saco",255,790,210,10),("bola",120,560,300,6),("moneda",470,860,90,-20),("moneda",2130,570,100,-10),("esposas",2330,650,320,18),("saco",2240,860,190,-10),("moneda",2470,850,110,15), # ordenador
("moneda",300,260,150,14),("esposas",760,250,360,10),("moneda",1240,190,130,-20),("saco",1720,240,240,12),("sirena",2230,250,290,-8),("moneda",90,1010,130,0),("sirena",420,1190,290,-10),("moneda",840,1080,130,18),("bola",1180,1230,400,4),("moneda",1600,1100,140,-12),("esposas",1950,1220,370,-16),("saco",2380,1160,250,8)] # tele
h=f'''<!doctype html><meta charset=utf8><body style="margin:0;width:2560px;height:1440px;overflow:hidden;background:#5d3a75;position:relative"><svg width=2560 height=1440 style="position:absolute;left:0;top:0">{rays}</svg>
{"".join(ob(*d) for d in D)}{t(T1,530,164,"#fff")}{t(T2,676,164,"#ffcf3f")}{ob("chistera",953,590,150,-22,10)}
<div style="position:absolute;left:1280px;top:846px;transform:translateX(-50%) rotate(-3deg);background:#ffcf3f;color:#17131c;font:900 32px/1 Inter;padding:14px 24px;white-space:nowrap;z-index:9">{L}</div></body>'''
open(R+"/b.html","w").write(h)
open(R+"/b.js","w").write("const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:2560,height:1440}});await p.goto('file://'+process.argv[2]);await p.waitForTimeout(500);await p.screenshot({path:process.argv[3]});await b.close()})()")
subprocess.run(["node",R+"/b.js",os.path.abspath(R+"/b.html"),os.path.abspath(O)],check=True); print(os.path.getsize(O)/1e6,"MB")
