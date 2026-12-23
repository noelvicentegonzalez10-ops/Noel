"""python render.py durs.json carpeta [--planos a,b] [--prueba] [--fuente ttf]"""
import sys,os,json,time,math,argparse
ap=argparse.ArgumentParser(); ap.add_argument("durs");ap.add_argument("out");ap.add_argument("--planos");ap.add_argument("--prueba",action="store_true");ap.add_argument("--fuente");ap.add_argument("--w",type=int,default=720);ap.add_argument("--spp",type=int,default=16);ap.add_argument("--max",type=int,default=0)
A=ap.parse_args(); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, mundo as M
from mundo import *
from guion import planos,FPS
M.FONT=A.fuente
P,V,T=planos(json.load(open(A.durs)))
def E(k): k=max(0,min(1,k)); return k*k*(3-2*k)
def L(a,b,k):
    return tuple(x+(y-x)*k for x,y in zip(a,b)) if isinstance(a,tuple) else a+(b-a)*k
def reset(mode):
    bpy.ops.wm.read_factory_settings(use_empty=True); M._M.clear()
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.samples=A.spp; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'
    c.max_bounces=3; c.diffuse_bounces=2; c.glossy_bounces=1; c.transmission_bounces=0; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.caustics_reflective=False;c.caustics_refractive=False
    s.render.resolution_x=A.w; s.render.resolution_y=A.w*16//9; s.render.use_persistent_data=True
    s.view_settings.view_transform='Standard'; s.view_settings.look='None'; s.view_settings.exposure=-.25
    cam=bpy.data.cameras.new("c"); cam.sensor_fit='VERTICAL'; cam.clip_end=2000; co=obj("cam",cam); s.camera=co; world(); sun=sky(mode); return co,sun
def look(c,pos,tgt,fov=48,sh=0,t=0,roll=0):
    p=Vector(pos)+Vector((sin(t*41),cos(t*53),sin(t*47)))*sh; c.location=p; q=(Vector(tgt)-p).to_track_quat('-Z','Y'); c.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler(); c.data.angle=math.radians(fov)
def sundir(s,az,el):
    """az: grados, dirección desde la que viene la luz (0=+Y, 90=+X)"""
    a=math.radians(az);e=math.radians(el); d=Vector((sin(a)*cos(e),cos(a)*cos(e),sin(e))); s.rotation_euler=d.to_track_quat('Z','Y').to_euler()
PLAT=2.29
def hand(d,side=0):
    bpy.context.view_layer.update(); return d.arms[side][1].matrix_world@Vector((0,-.05,-1.05))
def throwpose(k):
    """k 0..1: carga (0-.45) y lanza (.45-.6), sigue"""
    if k<.45: q=E(k/.45); return dict(armR=(-.3+3.7*q,.2),armL=(1.2*q,.2),twist=-.55*q,lean=.22*q,legs=0)
    q=E((k-.45)/.14); return dict(armR=(3.4-2.6*q,.2),armL=(1.2-1.9*q,.3),twist=-.55+1.1*q,lean=.22-.55*q,legs=0)
def moon(pos,r=9): ball(r,mat('#fdfbe8',emit=3),pos,sub=3)
def crowd(n,area,seed=3):
    import random; r=random.Random(seed); cols=['#e8c08a','#8a5a38','#f2ece0','#4a4550','#c98548','#b0a49a']; sh=['#3f7ee0','#e2473f','#42b86a','#8a5ad0','#ffb52e','#2fb8b0',None]
    out=[]
    base=[Perro(fur=cols[i%6],ear=['#5a3420','#3a2a20','#c9a27a','#2a2630','#7a4420','#6a5c52'][i%6],shirt=sh[i%7],pants='#46608f' if i%7<6 else None,collar=['#ffd23a','#35bfb0','#e23b35'][i%3]) for i in range(n)]
    for i,b in enumerate(base): out.append((b,area(i,r),r.random()*6))
    return out

SH={}
def shot(mode="dia"):
    def d(f): SH[f.__name__]=(mode,f); return f
    return d
# Cada plano: recibe (cam,sol) y devuelve f(u,t)
@shot()
def aereo(c,s):
    sundir(s,140,42)
    return lambda u,t: look(c,L((14,-165,95),(4,-104,40),E(u*.9)),L((0,20,0),(0,-12,0),E(u)),56)
@shot()
def lanzador(c,s):
    sundir(s,35,48); d=Perro('#f2ece0','#c9a27a',shirt='#3f7ee0',pants='#46608f',collar='#ffd23a'); o=obj("sn",snack_mesh(),scale=(1.3,)*3); cr=crowd(5,lambda i,r:(-5+i*2.3,-9.5,PLAT))
    for i,(b,p,ph) in enumerate(cr): b.pose(p,pi)
    def f(u,t):
        k=u*1.05; d.pose((0,-1.6,PLAT),pi-.25,t=t,face="angry" if k<.5 else "happy",**throwpose(k))
        if k<.5: o.location=hand(d); o.rotation_euler=(t*2,0,.5)
        else: q=(k-.5)/.5; o.location=(L(.3,1.5,q),-1+q*13,5.4+q*3.2); o.rotation_euler=(t*14,t*5,0)
        for i,(b,p,ph) in enumerate(cr): b.pose((p[0],p[1],p[2]+abs(sin(t*7+ph))*.35),pi,armR=(2.8,.3),armL=(2.8,.3),t=t+ph)
        look(c,L((2.6,8.5,3.6),(1.8,6.6,3.4),u),(0.1,-1.6,4.1),46)
    return f
@shot()
def vuelo(c,s):
    sundir(s,150,45); o=obj("sn",snack_mesh(),scale=(1.7,)*3)
    def f(u,t):
        y=8+u*62; z=5+9*sin(pi*(.15+.7*u)); o.location=(sin(u*3)*.8,y,z); o.rotation_euler=(-t*13,t*3,.4); look(c,(1.8-u,y-7.5,z+1.3+u),(0,y+4,z-1.6),58,roll=.05*sin(t*3))
    return f
@shot()
def animales(c,s):
    sundir(s,150,45); a=Caracol(); an=[(flat_animal("conejo"),(3.4,13,0),1.25),(flat_animal("oveja"),(-3.6,21,0),1.5),(flat_animal("vaca"),(4.4,33,0),1.7)]; g=Dragon()
    def f(u,t):
        a.pose((-1.5,5,0),.15,t,1.0)
        for i,(r,p,k) in enumerate(an): q=min(1,max(.001,u*7-i-.4)); q=q*(1+.25*sin(q*pi)); r.location=(p[0],p[1],abs(sin(t*6+i*2))*.6); r.scale=(k*q,)*3; r.rotation_euler=(0,.07*sin(t*6+i),0)
        q=E(u*4-1.8); g.pose((-2.5,56,0),.05,t,max(.001,2.0*q),flap=.3+.35*sin(t*8),jaw=.35)
        look(c,L((.6,-3.6,5.3),(.3,-1.4,6.6),E(u)),L((0,14,1.5),(0,24,4),E(u)),54)
    return f
@shot()
def hola(c,s):
    sundir(s,215,45); d=Perro()
    def f(u,t):
        d.pose((-60,14.6,0),0,armR=(2.75,.35+.4*sin(t*15)),armL=(.1*sin(t*5),.15),head=(0,.1*sin(t*7),0),t=t+.4,talk=abs(sin(t*13)),squash=.12*max(0,1-u*4)*cos(u*30)); look(c,L((-58.6,7.6,2.2),(-59.1,8.9,2.3),E(u)),(-60,14.6,1.85),46)
    return f
@shot()
def unmetro(c,s):
    sundir(s,40,48); d=Perro(); o=obj("sn",snack_mesh(),scale=(.75,)*3)
    def f(u,t):
        k=min(1,u*1.75)
        d.pose((0,-1.5,PLAT),pi-.1,t=t,face="angry" if u<.42 else ("scared" if u<.62 else "sad"),head=(.35*E(u*3-1.4),0,0),blink=u>.5,**throwpose(k))
        if k<.5: o.location=hand(d)
        else:
            q=min(1,(k-.5)*2.4); b=max(0,u-.52)*2.2; o.location=(L(-.1,1.7,q),L(-.9,2.1,q),max(.25,4.9+q*.6-5.2*q*q+(.8*abs(sin(b*9))*math.exp(-b*6) if q>=1 else 0)-(.1 if q>=1 else 0)))
        o.rotation_euler=(min(k,.93)*14,0,.6)
        look(c,L((4.6,7.6,3.0),(4.1,6.4,2.8),E(u)),(.95,-.6,2.6),53)
    return f
@shot()
def caracol(c,s):
    sundir(s,30,48); a=Caracol(); o=obj("sn",snack_mesh(),None,(1.0,3.3,.2),(0,0,.5),(.6,)*3)
    def f(u,t): a.pose((L(-3.6,-.1,E(u*1.4)),1.9,0),pi+L(1.1,.42,E(u*1.6-.4)),t,1.0); look(c,L((.7,9.6,1.7),(.2,8.2,1.45),E(u)),(-.3,2,1.25),44)
    return f
@shot()
def turbo(c,s):
    sundir(s,215,45); d=Perro(); a=Caracol()
    def f(u,t):
        h=abs(sin(t*8))*.12; d.pose((-60,14.6,h),0,armR=(1.35,-.1),armL=(1.35,-.1),t=t+.5,talk=abs(sin(t*12)),head=(-.05,.09*sin(t*6),0)); a.pose((-60,13.4,.95+h),.7,t,.55); look(c,L((-59.2,8.4,2.3),(-59.6,9.5,2.25),E(u)),(-60,14.5,1.95),44)
    return f
@shot()
def risas(c,s):
    sundir(s,30,50); d=Perro()
    cr=crowd(26,lambda i,r:((i%9-4)*1.55+(i//9%2)*.7+r.uniform(-.2,.2),-5.2-(i//9)*1.9,PLAT))
    def f(u,t):
        d.pose((0,-1.6,PLAT),pi,face="sad",head=(.3,0,.12*sin(t*3)),armR=(.1,.02),armL=(.1,.02),t=t+.4,tail=0)
        for b,p,ph in cr: q=abs(sin(t*10+ph)); b.pose((p[0],p[1],p[2]+q*.22),pi,lean=-.15+.2*q,armR=(1.2 if ph<3 else 2.7,.3*q),armL=(.6,.1),talk=q,t=t+ph,head=(-.25*q,0,0),blink=False)
        look(c,L((0,10.5,4.3),(0,7.2,4.0),E(u)),(0,-3,3.75),48,.012,t)
    return f
def pull(d,ph,**k):
    q=.5-.5*cos(ph); d.pose((9,-34,1.27+.72*q),k.pop("rz",pi),armR=(pi,.12+1.0*q),armL=(pi,.12+1.0*q),legs=-.15+.3*sin(ph),tail=.4,**k)
@shot("tarde")
def entreno(c,s):
    sundir(s,60,20); d=Perro(); o=[Perro('#8a5a38','#3a2a20',shirt='#42b86a',pants='#46608f'),Perro('#f2ece0','#c9a27a',shirt='#8a5ad0',pants='#46608f')]
    def f(u,t):
        pull(d,t*4.2,face="angry",t=t)
        for i,b in enumerate(o): q=.5-.5*cos(t*5+i*2); b.pose((9+(-9,9)[i],-29,1.27+.72*q),pi,armR=(pi,.12+q),armL=(pi,.12+q),face="angry",t=t+i)
        a=L(-.55,.35,E(u)); look(c,(9+sin(a)*9,-34+cos(a)*9,1.9),(9,-34,2.9),50)
    return f
@shot()
def una(c,s):
    sundir(s,35,45); d=Perro()
    def f(u,t): pull(d,u*pi*1.1,face="angry",t=t,blink=False,head=(-.15,.05*sin(t*40),0)); look(c,L((9.3,-28.6,3.0),(9.2,-29.6,3.5),u),(9,-34,3.6),44,.01,t)
    return f
@shot()
def diez(c,s):
    sundir(s,60,45); d=Perro()
    def f(u,t): pull(d,t*15,face="angry",t=t,blink=False); look(c,(13.6,-30.2,2.5+u*.4),(9,-34,3.2),46,.02,t,.08)
    return f
@shot("noche")
def mil(c,s):
    sundir(s,30,40); d=Perro('#e8743f','#a03a20'); moon((40,-330,150),15); l=bpy.data.lights.new("p",'POINT'); l.energy=900; l.color=(1,.65,.3); l.shadow_soft_size=.6; obj("p",l,loc=(10.5,-28,4))
    st=[ball(.09,mat('#bfe6ff',.1),sub=2) for _ in range(10)]
    def f(u,t):
        pull(d,t*34,face="angry",t=t,blink=False)
        for i,b in enumerate(st): q=(t*2.2+i*.1)%1; a=i*2.4; b.location=(9+sin(a)*(.6+q*1.8),-33.3+q*.6,3.9+q*1.2-q*q*3)
        look(c,L((9,-27.4,2.1),(9,-28.8,2.4),u),(9,-34,3.6),48,.05,t)
    return f
@shot()
def bolsa(c,s):
    sundir(s,30,48); d=Perro(); b=empty(); bb=bag(b); cr=crowd(10,lambda i,r:((i%5-2)*2.3+(i//5)*1.1,-8-(i//5)*2,PLAT))
    def f(u,t):
        k=E(u*1.8); st=t*11*(1-E(u*2.6-.6)); y=L(-6.5,-1.7,k); d.pose((0,y,PLAT+abs(sin(st))*.12),pi,armR=(1.5,-.05),armL=(1.5,-.05),leg=.6*sin(st)*(1-k),face="angry" if u<.35 else "happy",talk=.5,t=t)
        b.location=(0,y+1.3,PLAT+.55+abs(sin(st))*.12+.05*sin(t*5)); b.rotation_euler=(-.05,.05*sin(t*4),pi); b.scale=(.82,)*3
        for q,p,ph in cr: q.pose(p,pi,face="scared",t=t+ph,talk=.6)
        look(c,L((1.6,6.6,3.2),(.5,4.3,3.75),E(u)),L((0,-2,3.9),(0,-1.7,3.75),u),46)
    return f
@shot()
def lanza(c,s):
    sundir(s,35,48); d=Perro(); o=obj("sn",snack_mesh(),scale=(1.15,)*3); ring=[ball(.35,mat('#f4e6cf',.9),sub=2) for _ in range(16)]
    def f(u,t):
        k=u*.95 if u<.47 else .45+(u-.47)*1.6; d.pose((0,-1.5,PLAT),pi-.15,t=t,face="angry",blink=False,**throwpose(k))
        rel=u-.53
        if rel<0: o.location=hand(d); o.rotation_euler=(t*3,0,.5)
        else: o.location=(-.4+rel*2,-.6+rel*26,5.3+rel*9); o.rotation_euler=(t*25,0,.3)
        for i,b in enumerate(ring): a=2*pi*i/16; q=max(0,rel)*4; b.location=(cos(a)*(.6+q*2.2),-1.5+sin(a)*(.6+q*1.5),PLAT+.15+q*.25); b.scale=(max(.001,min(q*4,1)*(1-q*.6)) if rel>0 and q<1.65 else .001,)*3
        look(c,L((3.4,6.6,2.9),(2.2,5.2,2.7),E(u*1.7)) if rel<0 else (2.2,5.6+rel*3,2.8),(0,-1.4,4.2+max(0,rel)*.8),48,.0 if rel<0 else .09*math.exp(-rel*6),t,.07)
    return f
@shot()
def bosque(c,s):
    sundir(s,140,40); o=obj("sn",snack_mesh(),scale=(2.2,)*3)
    def f(u,t): y=60+u*75;x=8+u*14; o.location=(x,y,30+5*sin(u*2)); o.rotation_euler=(-t*12,t*4,.4); look(c,(x+4-u*3,y-13,35),(x,y+4,29),58,.02,t,.06*sin(t*2))
    return f
@shot("noche")
def noche(c,s):
    sundir(s,200,40); o=obj("sn",snack_mesh('#f0a85a'),scale=(2.4,)*3); moon((-55,520,235),22)
    l=bpy.data.lights.new("p",'POINT'); l.energy=9000; l.color=(1,.75,.4); l.shadow_soft_size=1; lo=obj("p",l)
    tr=[ball(.32,mat('#ffd76a',emit=4),sub=1) for _ in range(12)]
    def f(u,t):
        y=120+u*40; pos=(sin(u*2)*2,y,62+4*sin(u*3)); o.location=pos; o.rotation_euler=(-t*9,t*3,.4); lo.location=(pos[0]+3,y-7,pos[2]+4)
        for i,b in enumerate(tr): b.location=(pos[0]+.8*sin(i*2.1+t*3),y-1.5-i*.8,pos[2]-.15*i+.7*cos(i*1.7)); b.scale=(1-i/13,)*3
        look(c,(6-u*4,y-17,66),(0,y+10,64),56,.015,t)
    return f
@shot()
def puerta(c,s):
    sundir(s,140,42); g=Dragon(); hs=bpy.data.objects["casaPata"]
    def f(u,t):
        k=(t*3.2)%1; hit=max(0,1-abs(k-.5)*5); g.pose((-59.2,10.6,0),pi,t,1.02,flap=.1+.1*sin(t*4),head=(.5+.35*hit,0,0),pitch=-.05*hit); hs.location=(-60,20+.12*hit,0); hs.scale=(1+.02*hit,1,1-.03*hit)
        look(c,L((-37,-3.5,3.6),(-38.5,-2.2,3.4),u),(-59.6,11.2,3.7),42,.07*hit,t)
    return f
@shot()
def susto(c,s):
    sundir(s,215,40); d=Perro()
    def f(u,t): j=.03*sin(t*70); d.pose((-60+j,14.9,0),0,face="scared",armR=(2.2,-.35),armL=(2.2,-.35),talk=.8,t=t,blink=False,head=(-.25,j*2,0),tail=0); look(c,L((-59.2,8.6,2.0),(-59.7,11.1,2.3),E(u)),(-60,14.8,2.3),44)
    return f
@shot()
def dragon(c,s):
    sundir(s,210,42); g=Dragon()
    def f(u,t):
        y=L(3,-5.5,E(u)); g.pose((-60,y,0),.0,t,1,flap=.35+.4*sin(t*9),head=(L(.1,.35,u),.06*sin(t*5),0),jaw=.15+.25*E(u*2),bob=abs(sin(t*6))*.35); look(c,(-58.4,-14.5,1.1),(-60,y,L(3.9,4.6,u)),58,.05*abs(sin(t*6)),t)
    return f
@shot()
def cara(c,s):
    sundir(s,200,42); g=Dragon(); d=Perro()
    def f(u,t):
        k=E(u*1.6-.25); j=.025*sin(t*60)*(1-k); g.pose((-62.2,12.6,0),pi/2-.35,t,.95,flap=.15,head=(.75+.05*sin(t*6),.25*sin(t*4)*k,0),jaw=.12+.12*abs(sin(t*9))*k,pitch=0)
        d.pose((-56.5+j,12.6,0),pi*1.5,face="scared" if u<.62 else "happy",armR=(1.9,-.2) if u<.62 else (.2,.15),armL=(1.9,-.2) if u<.62 else (.2,.15),t=t,talk=.6,blink=u>.6,head=(-.35,0,.0)); look(c,L((-57.2,-3.8,2.8),(-57.6,-2.2,3),E(u)),(-58.7,13,3.5),48)
    return f
@shot()
def premio(c,s):
    sundir(s,200,42); g=Dragon(); d=Perro(); o=obj("sn",snack_mesh(),scale=(1.1,)*3); H=[text("♥",mat('#ff5a7a',.4,emit=.6),1) for _ in range(5)]
    for h in H: bpy.data.objects.remove(h)
    H=[]
    for i in range(6): e=empty(); m=mat('#ff4f74',.35,emit=.4); ball(.2,m,(-.14,0,.1),e,sub=2);ball(.2,m,(.14,0,.1),e,sub=2); box((.36,.3,.36),m,(0,0,-.05),e,.05,(0,pi/4,0)); H.append(e)
    def f(u,t):
        rel=E((u-.3)/.22); g.pose((-62.2,12.6,0),pi/2-.35,t,.95,flap=.2+.45*sin(t*11)*E(u*3-1),head=(.7-.25*rel,0,0),jaw=.4*(1-E(u*5-2.6))+.12*abs(sin(t*16))*(u>.55),bob=.5*abs(sin(t*9))*(u>.55))
        d.pose((-56.4,12.6,0),pi*1.5,armR=(1.2+1.6*E(u*4),.1),armL=(1.2+1.6*E(u*4-1),.1),t=t,talk=.8,head=(-.3,0,0),scale=1); p0=Vector((-57.4,12.5,2.6));p1=Vector((-59.6,12.6,4.4)); p=p0.lerp(p1,rel); p.z+=1.3*sin(pi*rel); o.location=p; o.rotation_euler=(0,-t*10,0); o.scale=(1.1 if u<.54 else .001,)*3
        for i,h in enumerate(H): q=max(0,min(1,(u-.55)*2.6-i*.09)); h.location=(-61.5+i*.75+.2*sin(t*5+i),12,6.2+q*2.2); h.scale=(max(.001,1.3*sin(pi*min(1,q*1.05+.0))),)*3
        look(c,L((-57.2,-2.8,3),(-57.6,-1.8,3.2),E(u)),(-58.7,13,3.8),50)
    return f
@shot("noche")
def duerme(c,s):
    sundir(s,200,50); g=Dragon(); d=Perro(); a=Caracol(); moon((-90,240,125),13); l=bpy.data.lights.new("p",'POINT'); l.energy=2300; l.color=(1,.72,.4); l.shadow_soft_size=.7; obj("p",l,loc=(-59.5,5,8))
    Z=[text("Z",mat('#7fb6ff',.4,emit=.8),1,ext=.12) for _ in range(3)]
    def f(u,t):
        g.pose((-57.3,13.8,1.55),-.5,t,.85,flap=-.2,head=(.25,0,0),jaw=.05+.05*sin(t*2),sleep=True,roll=-pi/2*.93)
        d.pose((-58.0,8.3,-.45),-.1,armR=(.5,.1),armL=(.5,.1),legs=-1.45,t=t,face="happy",talk=.1,head=(.05,.12*sin(t*2),0)); a.pose((-60.6,7.6,0),.6,t*.5,.6)
        for i,z in enumerate(Z): q=(t*.45+i/3)%1; z.location=(-60.6+q*1.6+.3*sin(q*6),9.5,3.2+q*3.6); z.scale=(.4+q*1.2,)*3 if q<.92 else ((1-q)*18,)*3; z.rotation_euler=(pi/2,.25*sin(t*2+i),0)
        look(c,L((-59,-5.4,4.6),(-59.2,-4,4.3),E(u)),(-59.4,11,2.6),48)
    return f
@shot()
def ytu(c,s):
    sundir(s,35,48); d=Perro(); cr=crowd(8,lambda i,r:((i%4-1.5)*2.6,-7.5-(i//4)*2,PLAT))
    def f(u,t):
        k=E(u*3); d.pose((0,-1.6,PLAT),pi,armR=(L(.2,1.55,k),.0),armL=(.2,.25),talk=abs(sin(t*13)),t=t+.6,head=(0,.14*sin(t*4),0),lean=.1*k)
        for q,p,ph in cr: q.pose((p[0],p[1],p[2]+abs(sin(t*7+ph))*.3),pi,armR=(2.8,.3),armL=(2.8,.3),t=t+ph)
        look(c,L((.5,6.4,4.0),(.25,3.8,4.0),E(u)),(0,-1.6,4.0),44)
    return f
@shot()
def final(c,s):
    sundir(s,30,45); d=Perro(); g=Dragon(); a=Caracol(); b=empty(); bag(b); an=[(flat_animal("oveja"),(-5.2,3),1.0),(flat_animal("conejo"),(4.6,5.5),1.0)]
    def f(u,t):
        q=min(1,t*3.2); q=q*(1+.3*sin(q*pi)); b.location=(-1.35,9.6,.05+.06*sin(t*4)); b.scale=(max(.01,1.45*q),)*3; b.rotation_euler=(-.05,.04*sin(t*3),pi+.12)
        d.pose((1.35,9.2,abs(sin(t*7))*.4),pi-.1,armR=(2.8,.3+.2*sin(t*12)),armL=(2.8,.3+.2*sin(t*12)),t=t,talk=.8,scale=1.0); g.pose((0,1.6,0),pi,t,.95,flap=.4+.35*sin(t*8),head=(.15,.12*sin(t*4),0),jaw=.3); a.pose((3.2,10.3,0),pi-.4,t,.6)
        for i,(r,p,k) in enumerate(an): r.location=(p[0],p[1],abs(sin(t*6+i*2))*.6); r.scale=(k,)*3; r.rotation_euler=(0,0,pi)
        look(c,L((.4,21.5,2.6),(0,19.8,2.8),E(u)),(0,6,3.6),48)
    return f

if __name__=="__main__":
    sel=A.planos.split(",") if A.planos else [p[0] for p in P]; os.makedirs(A.out,exist_ok=True)
    for n,a,b in P:
        if n not in sel: continue
        mode,fn=SH[n]; t0=time.time(); c,s=reset(mode); f=fn(c,s); tb=time.time()-t0
        i0=math.ceil(a*FPS-1e-6); i1=math.ceil(b*FPS-1e-6); fr=range(i0,i1)
        if A.prueba: k=i1-i0; fr=[i0+k//6,i0+k*5//6]
        if A.max: fr=list(fr)[:A.max]
        for i in fr:
            o=os.path.join(A.out,(f"{n}_{i:05}.png" if A.prueba else f"{i:05}.png"))
            if os.path.exists(o) and not A.prueba: continue
            t=i/FPS-a; f(t/(b-a),t); bpy.context.scene.render.filepath=o; bpy.ops.render.render(write_still=True)
        print("PLANO",n,"montar %.1f"%tb,"por fotograma %.2f"%((time.time()-t0-tb)/max(1,len(fr))),flush=True)
