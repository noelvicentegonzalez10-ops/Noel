# python banner.py carpeta_recortes salida.png "WORSE" "KARMA" "LEMA"   -> banner de YouTube 2560x1440 (zona segura central 1546x423)
import sys,os,json,base64,io,subprocess,math
import numpy as np
from PIL import Image
R,O,T1,T2,L=sys.argv[1:6]; im={}
for n in("perro","vito","rico","hugo"):
    a,b=[np.asarray(Image.open(f"{R}/{n}-{s}.png").convert("RGB")).astype(float) for s in"ab"]
    al=np.clip(1-(b-a).mean(2)/245,0,1); al[al<.06]=0; al[al>.94]=1
    c=Image.fromarray(np.dstack([np.clip(a/np.maximum(al,.05)[...,None],0,255),al*255]).astype(np.uint8)); c=c.crop(c.getbbox())
    f=io.BytesIO(); c.save(f,"png"); im[n]=(base64.b64encode(f.getvalue()).decode(),c.size)
F=1190
def fig(n,cx,h,z): w=im[n][1][0]/im[n][1][1]*h; return f'<div style="position:absolute;left:{cx-w*.42}px;top:{F-14}px;width:{w*.95}px;height:46px;border-radius:50%;background:repeating-linear-gradient(35deg,#17131c 0 4px,transparent 4px 9px);z-index:1"></div><img src="data:image/png;base64,{im[n][0]}" style="position:absolute;left:{cx-w/2}px;top:{F-h+18}px;height:{h}px;z-index:{z}">'
cx,cy=1180,900; rays="".join(f'<path d="M{cx} {cy}L{cx+2600*math.cos(i*math.pi/14-.05)} {cy+2600*math.sin(i*math.pi/14-.05)}L{cx+2600*math.cos(i*math.pi/14+.06)} {cy+2600*math.sin(i*math.pi/14+.06)}Z" fill="#f0c456" stroke="#17131c" stroke-width="4"/>' for i in range(28))
t=lambda s,y,z,c:f'<div style="position:absolute;left:1178px;top:{y}px;transform:translateX(-50%) rotate(-3deg);font:900 {z}px/1 Inter;letter-spacing:-6px;color:{c};-webkit-text-stroke:34px #17131c;paint-order:stroke fill;white-space:nowrap;z-index:9">{s}</div>'
h=f'''<!doctype html><meta charset=utf8><body style="margin:0;width:2560px;height:1440px;overflow:hidden;background:#e0a92e;position:relative"><svg width=2560 height=1440 style="position:absolute;left:0;top:0">{rays}<rect x=-10 y={F-45} width=2600 height=400 fill="#d0662f" stroke="#17131c" stroke-width=8 /></svg>
{fig("perro",700,650,5)}{fig("vito",1610,655,2)}{fig("rico",1785,615,3)}{fig("hugo",1935,560,4)}{t(T1,530,160,"#fff")}{t(T2,674,160,"#ffcf3f")}
<div style="position:absolute;left:1178px;top:842px;transform:translateX(-50%) rotate(-3deg);background:#17131c;color:#fff;font:900 32px/1 Inter;padding:14px 24px;white-space:nowrap;z-index:9">{L}</div></body>'''
open(R+"/b.html","w").write(h)
open(R+"/b.js","w").write("const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:2560,height:1440}});await p.goto('file://'+process.argv[2]);await p.waitForTimeout(500);await p.screenshot({path:process.argv[3]});await b.close()})()")
subprocess.run(["node",R+"/b.js",os.path.abspath(R+"/b.html"),os.path.abspath(O)],check=True); print(os.path.getsize(O)/1e6,"MB")
