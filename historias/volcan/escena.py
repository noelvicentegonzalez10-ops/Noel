"""El volcán que mueve el culo: escena 3D (bpy/Cycles).
TRAB=dir python escena.py prev | render"""
import bpy,bmesh,json,sys,os,math,random
from math import sin,cos,pi,radians
from mathutils import Vector
S=os.environ["TRAB"]; TL=json.load(open(f"{S}/timeline.json")); FPS=24; BEAT=60/TL["bpm"]
FONT=bpy.data.fonts.load("/usr/share/fonts/opentype/inter/Inter-Black.otf") if os.path.exists("/usr/share/fonts/opentype/inter/Inter-Black.otf") else bpy.data.fonts.load("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf")
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection
FONT=bpy.data.fonts.load("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf")
R=random.Random(4)
# ---------- materiales
MC={}
def hexc(h): return tuple(((int(h[i:i+2],16)/255)**2.2) for i in (0,2,4))+(1,)
def mat(h,rough=.55,bump=.25,scale=9,c2=None,emit=0,vor=False,dot=None):
    k=(h,rough,bump,scale,c2,emit,vor,dot)
    if k in MC: return MC[k]
    m=bpy.data.materials.new(h); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=next(x for x in n if x.type=="BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value=hexc(h); b.inputs["Roughness"].default_value=rough
    if emit: b.inputs["Emission Color"].default_value=hexc(h); b.inputs["Emission Strength"].default_value=emit
    if bump or c2 or dot:
        tc=n.new("ShaderNodeTexCoord")
        if dot: t=n.new("ShaderNodeTexVoronoi"); out=t.outputs["Distance"]; t.inputs["Randomness"].default_value=.3
        elif vor: t=n.new("ShaderNodeTexVoronoi"); out=t.outputs["Distance"]
        else: t=n.new("ShaderNodeTexNoise"); out=t.outputs[0]
        t.inputs["Scale"].default_value=scale; l.new(tc.outputs["Object"],t.inputs["Vector"])
        if bump:
            bp=n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=min(1,bump*2); bp.inputs["Distance"].default_value=.12; l.new(out,bp.inputs["Height"]); l.new(bp.outputs[0],b.inputs["Normal"])
        if c2:
            r=n.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color=hexc(h); r.color_ramp.elements[1].color=hexc(c2)
            r.color_ramp.elements[0].position=.38 if not dot else .30; r.color_ramp.elements[1].position=.62 if not dot else .33
            l.new(out,r.inputs[0]); l.new(r.outputs[0],b.inputs["Base Color"])
    m.cycles.emission_sampling='NONE'; MC[k]=m; return m
# ---------- geometría
def ob(name,me,m,loc=(0,0,0),rot=(0,0,0),sc_=(1,1,1),par=None):
    o=bpy.data.objects.new(name,me); col.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=sc_ if hasattr(sc_,"__len__") else (sc_,)*3
    if par: o.parent=par
    if me and m:
        if not me.materials: me.materials.append(m)
        elif me.materials[0]!=m: o.material_slots[0].link="OBJECT"; o.material_slots[0].material=m
    return o
def E(loc=(0,0,0),par=None): return ob("e",None,None,loc,par=par)
def bm2(bm,smooth=True):
    me=bpy.data.meshes.new("m"); bm.to_mesh(me); bm.free()
    if smooth:
        for p in me.polygons: p.use_smooth=True
    return me
BX={}
def boxm(x,y,z,r=.06,taper=1):
    k=(round(x,3),round(y,3),round(z,3),r,taper)
    if k not in BX:
        bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
        for v in bm.verts:
            f=taper if v.co.z>0 else 1
            v.co=Vector((v.co.x*x*f,v.co.y*y*f,v.co.z*z))
        if r: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(r,.45*min(x,y,z)),segments=3,profile=.6,affect="EDGES")
        BX[k]=bm2(bm,False)
        if r:
            for p in BX[k].polygons: p.use_smooth=True
    return BX[k]
def box(x,y,z,m,loc,par=None,r=.06,rot=(0,0,0),taper=1): return ob("b",boxm(x,y,z,r,taper),m,loc,rot,par=par)
def _sph(seg,rin):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=rin,radius=1); return bm2(bm)
SPH=_sph(32,20); SPL=_sph(14,9)
def sph(m,loc,s,par=None,rot=(0,0,0),lo=False): return ob("s",(SPL if lo else SPH).copy() if False else (SPL if lo else SPH),m,loc,rot,s,par)
SPH.materials.append(mat("ffffff",bump=0)); SPL.materials.append(mat("ffffff",bump=0))
def coneM(r1,r2,h,seg=32):
    k=("c",r1,r2,h,seg)
    if k not in BX:
        bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r1,radius2=r2,depth=h); BX[k]=bm2(bm)
        for p in BX[k].polygons:
            if len(p.vertices)>4: p.use_smooth=False
    return BX[k]
def cone(r1,r2,h,m,loc,par=None,rot=(0,0,0),seg=32): return ob("c",coneM(r1,r2,h,seg),m,loc,rot,par=par)
def torus(Rm,r,m,loc,par=None,rot=(0,0,0),s=(1,1,1),m2=None):
    bm=bmesh.new(); A,B_=40,12; vs=[[bm.verts.new(((Rm+r*cos(2*pi*j/B_))*cos(2*pi*i/A),(Rm+r*cos(2*pi*j/B_))*sin(2*pi*i/A),r*sin(2*pi*j/B_))) for j in range(B_)] for i in range(A)]
    for i in range(A):
        for j in range(B_):
            f=bm.faces.new((vs[i][j],vs[(i+1)%A][j],vs[(i+1)%A][(j+1)%B_],vs[i][(j+1)%B_])); f.material_index=1 if m2 and (i//5)%2 else 0
    me=bm2(bm); me.materials.append(m)
    if m2: me.materials.append(m2)
    return ob("t",me,m,loc,rot,s,par)
def text(tx,size,m,loc,par=None,rot=(pi/2,0,0),ex=.02):
    c=bpy.data.curves.new("t","FONT"); c.body=tx; c.size=size; c.font=FONT; c.align_x="CENTER"; c.align_y="CENTER"; c.extrude=ex; c.materials.append(m)
    return ob("tx",c,None,loc,rot,par=par)
def tree_all(o):
    L=[o]; [L.extend(tree_all(c)) for c in o.children]; return L
KIDS={}
VS={}
def vis(o,on):
    if o not in KIDS: KIDS[o]=tree_all(o)
    for x in KIDS[o]: VS[x]=bool(on)
def aplica():
    for x,on in VS.items():
        if x.hide_render==on: x.hide_render=not on
W_=lambda:mat("ffffff",.3,0); K_=lambda:mat("15101a",.15,0)
# ---------- personajes de juguete (adultos)
class Pj:
    def __init__(s,skin,hair,shirt,pants,shoe="3a2a22",style="corto",hat=None,extra=None,shirt2=None):
        s.r=E(); r=E(par=s.r); s.b=r
        sk=mat(skin,.45,.05,6); sh=mat(shirt,.8,.35,16,c2=shirt2); pa=mat(pants,.8,.3,18); ha=mat(hair,.7,.5,7); so=mat(shoe,.4,.05)
        s.hip=E((0,0,.95),r)
        box(1.05,.62,.35,pa,(0,0,0),s.hip,.1)
        s.t=E((0,0,.1),s.hip); box(1.15,.66,1.15,sh,(0,0,.6),s.t,.13,taper=.9)
        s.h=E((0,0,1.2),s.t); box(1.0,.9,.92,sk,(0,0,.5),s.h,.26)
        s.L=[];s.A=[]
        for d in(-1,1):
            l=E((d*.28,0,-.05),s.hip); box(.45,.48,.72,pa,(0,0,-.36),l,.1); box(.5,.7,.24,so,(0,-.1,-.8),l,.1); s.L.append(l)
            a=E((d*.62,0,1.02),s.t); box(.36,.4,.85,sh,(d*.12,0,-.36),a,.13); sph(sk,(d*.12,0,-.86),.2,a,lo=True); s.A.append(a)
        s.ey=[];s.lid=[];s.br=[]
        for d in(-1,1):
            e=E((d*.22,-.45,.56),s.h); sph(W_(),(0,0,0),(.15,.05,.18),e); s.ey.append(sph(K_(),(0,-.035,0),(.085,.04,.11),e)); sph(W_(),(.03,-.075,.05),(.028,.02,.03),e,lo=True)
            s.lid.append(sph(sk,(0,-.012,.12),(.165,.075,.1),e)); s.br.append(box(.27,.07,.07,ha,(d*.22,-.47,.83),s.h,.03))
        s.m=sph(mat("5a1420",.5,0),(0,-.455,.2),(.14,.03,.03),s.h)
        sph(mat("f08a80",.8,0),(-.36,-.43,.33),(.09,.03,.06),s.h,lo=True); sph(mat("f08a80",.8,0),(.36,-.43,.33),(.09,.03,.06),s.h,lo=True)
        rr=random.Random(hash(hair+shirt)%97 if False else sum(map(ord,hair+shirt)))
        if style!="calvo":
            for i in range(26):
                a=rr.uniform(0,2*pi); q=rr.uniform(0,.5); x=q*cos(a);y=q*sin(a)*.9+.05
                if style=="corto": z=.98-.25*q
                else: z=.98-.3*q
                sph(ha,(x,y,z),(.2,.2,.15),s.h,(rr.random(),rr.random(),0),lo=True)
            for i in range(12):
                z0=.55 if style=="corto" else .15; x=rr.uniform(-.5,.5); sph(ha,(x,.42,rr.uniform(z0,.95)),(.18,.14,.2),s.h,lo=True)
        if style=="mono": sph(ha,(0,.05,1.3),.3,s.h); sph(ha,(-.52,.1,.6),(.12,.3,.35),s.h); sph(ha,(.52,.1,.6),(.12,.3,.35),s.h)
        if hat=="paja": y=mat("e8c060",.9,.5,14); cone(.95,.9,.07,y,(0,0,1.02),s.h); cone(.52,.45,.4,y,(0,0,1.22),s.h); cone(.54,.53,.12,mat("d02a30"),(0,0,1.1),s.h)
        if hat=="gorra": c=mat("d8343a",.7,.2); sph(c,(0,0,.92),(.57,.53,.36),s.h); box(.7,.5,.07,c,(0,-.62,.95),s.h,.03)
        if hat=="chef": w=mat("ffffff",.8,.1); cone(.5,.52,.35,w,(0,0,1.12),s.h); [sph(w,(.3*cos(i*1.05),.3*sin(i*1.05),1.42),.3,s.h) for i in range(6)]
        if hat=="agua": c=mat("ffc414",.35,.05); sph(c,(0,.02,.9),(.58,.54,.42),s.h); cone(.86,.6,.16,c,(0,.02,.9),s.h)
        ex=extra or ""
        if "bigote" in ex: sph(ha,(-.14,-.48,.32),(.18,.07,.075),s.h,(0,.25,0)); sph(ha,(.14,-.48,.32),(.18,.07,.075),s.h,(0,-.25,0))
        if "barba" in ex: [sph(ha,(.46*sin(a),-.3-.12*cos(a),.08+.1*abs(sin(a))),(.17,.16,.18),s.h,lo=True) for a in[-1.4,-1,-.6,-.2,.2,.6,1,1.4]]
        if "gafas" in ex: [torus(.2,.03,mat("d09a20",.3,0),(d*.22,-.52,.56),s.h,(pi/2,0,0)) for d in(-1,1)]; box(.1,.03,.03,mat("d09a20",.3,0),(0,-.52,.58),s.h,.01)
        if "banda" in ex: box(.24,.7,1.45,mat("e02530",.5,0),(0,0,.6),s.t,.03,(0,.68,0)); cone(.14,.14,.06,mat("ffcc20",.25,0),(.3,-.38,.2),s.t,(pi/2,0,0))
        if "bata" in ex: box(1.2,.7,.75,sh,(0,0,-.12),s.hip,.1); 
        if "botones" in ex: [sph(mat("4a3010",.3,0),(0,-.34,.3+.28*i),.05,s.t,lo=True) for i in range(3)]
        if "delantal" in ex: box(.8,.05,1.2,mat("ffffff",.8,.1),(0,-.35,.35),s.t,.02)
        KIDS[s.r]=tree_all(s.r)
    def rest(s):
        s.r.rotation_euler=(0,0,0); s.r.scale=(1,1,1); s.b.rotation_euler=(0,0,0); s.b.location=(0,0,0); s.hip.location=(0,0,.95); s.hip.rotation_euler=(0,0,0); s.t.rotation_euler=(0,0,0); s.h.rotation_euler=(0,0,0)
        for l in s.L: l.rotation_euler=(0,0,0)
        s.arms(.12,.12); s.face()
    def arms(s,a,b,fx=0,fy=0): s.A[0].rotation_euler=(fx,a,0); s.A[1].rotation_euler=(fy,-b,0)
    def face(s,mouth=.0,wide=1,lid=.12,brow=0,look=(0,0),smile=0):
        s.m.scale=(.14*wide,.03,.025+.13*mouth)
        for i,d in enumerate((-1,1)):
            s.lid[i].location=(0,-.012,.13-.0*lid); s.lid[i].scale=(.165,.075,.03+.2*lid); s.lid[i].location.z=.185-.16*lid
            s.br[i].rotation_euler=(0,d*brow,0); s.br[i].location.z=.83+.05*(brow>0)
            s.ey[i].location=(look[0]*.05,-.035,look[1]*.05)
    def at(s,x,y,z=0,rz=0,sc_=1): s.r.location=(x,y,z); s.r.rotation_euler=(0,0,rz); s.r.scale=(sc_,)*3
    def fly(s,t,k):
        s.arms(2.3+.5*sin(t*11+k),2.3+.5*cos(t*12+k)); s.L[0].rotation_euler=(.6*sin(t*10+k),0,0); s.L[1].rotation_euler=(-.6*sin(t*10+k),0,0); s.face(.9,1.1,0,.35)
    def wig(s,t,amp=1,k=0):  # meneo de juguete: cadera a los lados
        p=t/BEAT*pi; w=sin(p*2+k)
        s.hip.location=(.16*w*amp,0,.85-.05*abs(w)); s.hip.rotation_euler=(.3*amp,.22*w*amp,0); s.t.rotation_euler=(-.05,-.3*w*amp,0)
        s.L[0].rotation_euler=(-.3*amp,-.2*w*amp,0); s.L[1].rotation_euler=(-.3*amp,-.2*w*amp,0); s.arms(.9+.3*w,.9-.3*w)
paco=Pj("f0b890","4a2a18","ffc414","24407a","d8342a",hat="agua",extra="barba botones")
alc=Pj("e8a880","6a2a18","7a2a8a","3a1a4a",style="mono",extra="banda")
pan=Pj("f2c0a0","3a2015","ffffff","6a7a9a",style="corto",hat="chef",extra="bigote delantal")
abu=Pj("f0c0a0","e8e8f0","d0409a","5a3a9a",style="mono",extra="gafas",shirt2="ffd0e8")
cie=Pj("c88858","1a1420","f4f6fa","4a3a7a",extra="gafas bata")
cie2=Pj("f2c4a0","d8702a","f4f6fa","2a6a4a",style="mono",extra="gafas bata")
V=[Pj("f0b890","2a1a12","2aa0d8","3a3a5a",hat="paja",shirt2="e8f6ff"),Pj("a86a40","15101a","ff7a2a","2a4a8a",style="mono"),Pj("f2c4a0","c8501a","38b058","5a3a2a",hat="gorra",extra="bigote"),
   Pj("d89868","2a1a12","f04a7a","2a5a6a",style="mono",shirt2="ffe0a0"),Pj("8a5430","15101a","f0e04a","6a2a4a"),Pj("f0b890","e0b040","5a6af0","3a3a3a",style="mono",hat="paja"),Pj("c88858","5a5a62","e03a3a","4a4a6a",style="calvo",extra="barba")]
ALLP=[paco,alc,pan,abu,cie,cie2]+V
# ---------- volcán
VOL=E((0,34,0)); VB=E(par=VOL)
def volcan_mesh():
    from mathutils import noise
    bm=bmesh.new(); A,H=96,44; ring=[]
    for j in range(H+1):
        u=j/H; z=25*u; r=4.6+10.5*(1-u)**1.45
        rr=[]
        for i in range(A):
            a=2*pi*i/A; n=noise.noise(Vector((cos(a)*2.2,sin(a)*2.2,z*.22)))*1.1+noise.noise(Vector((cos(a)*6,sin(a)*6,z*.7)))*.35
            q=r+n*(.5 if u>.95 else 1); rr.append(bm.verts.new((q*cos(a),q*sin(a),z)))
        ring.append(rr)
    c=[bm.verts.new((3.4*cos(2*pi*i/A),3.4*sin(2*pi*i/A),24.1)) for i in range(A)]
    for j in range(H):
        for i in range(A): f=bm.faces.new((ring[j][i],ring[j][(i+1)%A],ring[j+1][(i+1)%A],ring[j+1][i])); f.material_index=0
    for i in range(A): bm.faces.new((ring[H][i],ring[H][(i+1)%A],c[(i+1)%A],c[i]))
    f=bm.faces.new(c); f.material_index=1
    return bm2(bm)
me=volcan_mesh(); me.materials.append(mat("7a4a3c",.9,.5,.9,c2="a2664a")); me.materials.append(mat("ff5a10",.4,0,emit=3)); ob("volcan",me,None,par=VB)
lava=mat("ff3d12",.18,.0,emit=.55); 
for i in range(26):
    a=2*pi*i/26+R.uniform(-.06,.06); L=R.uniform(1.2,4.6); sph(lava,(4.9*cos(a),4.9*sin(a),25),(.8,.8,.75),VB,lo=True)
    for k in range(6):
        z=25-L*k/5; u=z/25; rad=4.6+10.5*(1-u)**1.45+.25; sph(lava,(rad*cos(a),rad*sin(a),z),(.52+.1*(k==5),)*3,VB,lo=True)
# cara (mira a -Y)
F=E((0,0,0),VB)
def fy(z): return -(4.6+10.5*(1-z/25)**1.45)
EY=[];LID=[];BRO=[]
rock=mat("8a5644",.85,.4,1.2)
for d in(-1,1):
    e=E((d*2.75,fy(16)+.9,16.2),F); sph(W_(),(0,0,0),(1.9,1.2,2.1),e)
    p=E((0,0,0),e); sph(mat("38b8a0",.2,0),(0,-.72,-.1),(1.05,.6,1.2),p); sph(K_(),(0,-1.05,-.1),(.66,.36,.8),p); sph(mat("ffffff",.2,0,emit=1),(.32,-1.4,.35),(.24,.12,.28),p,lo=True)
    EY.append(p); LID.append(sph(rock,(0,-.05,.8),(2.05,1.5,1.5),e)); BRO.append(sph(mat("2a1a18",.9,.8,2),(d*2.8,fy(18.5)-.3,19.3),(1.9,.6,.45),F))
sph(rock,(0,fy(12.8)-.3,13),(1.5,1.5,1.15),F); 
[sph(mat("ff7a5a",.8,0),(d*5.2,fy(12.5)+1.6,12.6),(1.2,.7,.8),F) for d in(-1,1)]
MO=E((0,fy(9.3)-.05,9.6),F); mou=sph(mat("4a0f18",.6,0),(0,0,0),(2.6,.9,.3),MO); ton=sph(mat("ff7088",.5,0),(0,-.4,-.5),(1.3,.7,.5),MO); tee=box(1.7,.5,.5,W_(),(0,-.65,.6),MO,.12)
# "culo": dos lomas verdes detrás (+Y)
CU=E((0,11.5,7.4),VB); grass=mat("4fc02c",.95,.9,3.2,c2="2f9a24"); CH=[]
for d in(-1,1):
    c=E((d*4.7,0,0),CU); sph(grass,(0,0,0),(5.5,5.6,6.1),c)
    rr=random.Random(d+5)
    for i in range(34):
        a=rr.uniform(0,2*pi); b=rr.uniform(-.5,1.2); v=Vector((cos(a)*cos(b),sin(a)*cos(b),sin(b)))
        if v.y<-.1: continue
        sph(mat(rr.choice(["fff4a0","ff8ac0","ffffff","ffd030"]),.6,0),(v.x*5.55,v.y*5.65,v.z*6.15),.2,c,lo=True)
    CH.append(c)
# calzoncillos
def halfs():
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=40,v_segments=28,radius=1)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z>.62],context="VERTS"); return bm2(bm)
hs=halfs(); under=mat("ff2a55",.8,0,4.2,c2="ffffff",dot=True); hs.materials.append(under); UN=[ob("calz",hs,under,sc_=(5.75,5.85,6.4),par=c) for c in CH]
UB=[torus(4.62,.42,mat("ff2a55",.7,.2),(0,0,3.95),c,s=(1,1.02,1.1)) for c in CH]
TR=[box(1.6,.08,1.6,under if i%2 else mat("ffffff",.8,.1),(0,0,0),r=.03) for i in range(34)]
# multa
MU=E(); box(5.2,.1,6.6,mat("fffdf0",.8,0),(0,0,0),MU,.04); rj=mat("d8182a",.6,0)
text("MULTA",1.25,rj,(0,-.1,2.1),MU); text("500 €",1.5,mat("20202a",.6,0),(0,-.1,.4),MU); text("por mover",.62,mat("20202a",.6,0),(0,-.1,-1.1),MU); text("el culo",.62,mat("20202a",.6,0),(0,-.1,-1.85),MU)
# humo
HU=[sph(mat("f4f4fa",.9,.1),(0,0,0),1,lo=False) for i in range(9)]
LV=[sph(lava,(0,0,0),1,lo=True) for i in range(40)]
# ---------- pueblo
TOWN=E(); 
gr=mat("49ae34",.95,.8,2.2,c2="2f8c28"); piedra=mat("b8b2ac",.8,.9,1.6,vor=True)
bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=2,y_segments=2,size=1); GP=bm2(bm)
ob("suelo",GP.copy(),gr,(0,60,-.05),sc_=(140,110,1),par=TOWN); box(26,34,.3,piedra,(0,-6,-.14),TOWN,.02)
for i in range(9): x=R.uniform(-70,70); sph(mat("3fa048",.95,.6,.3,c2="2c8040"),(x if abs(x)>24 else x+40*(1 if x>0 else -1),R.uniform(50,95),-2),(R.uniform(14,24),12,R.uniform(9,17)),TOWN)
PAL=["ff9e6b","ffd25a","7ad0e8","ff8fb0","b8e07a","c8a0f0","ffb84a","6fd8b8","ff7f6a","f8efe0"]
def casa(x,y,z,w,h,rz=0,i=0):
    g=E((x,y,z),TOWN); g.rotation_euler=(0,0,rz); c=PAL[i%10]; d=3; ww=mat("fff8ec",.7,.1); gl=mat("8fdcff",.12,0,emit=.25)
    box(w,d,h+3,mat(c,.85,.3,5),(0,0,(h-3)/2),g,.08)
    if i%3: 
        cone(w*.78,.05,1.5,mat("d2542e" if i%2 else "b8402a",.8,.8,3),(0,0,h+.7),g,(0,0,pi/4),4)
        for p in g.children[-1].data.polygons: p.use_smooth=False
    else: box(w+.3,d+.3,.3,ww,(0,0,h),g,.06); cone(.45,.45,.9,mat("2a2a32",.4,0),(w*.25,.4,h+.6),g)
    box(.9,.14,1.5,mat(["a83a2a","2a7a8a","6a3a8a"][i%3],.6,.1),(0,-d/2-.02,.75),g,.05); 
    for kx in((-1,1) if w>3 else(0,)):
        for zz in([2.5] if h<4.2 else [2.4,4.2]):
            if zz+.6>h: continue
            box(.95,.12,1.05,ww,(kx*w*.24,-d/2-.02,zz),g,.04); box(.7,.14,.8,gl,(kx*w*.24,-d/2-.05,zz),g,.03)
            box(1.05,.3,.18,mat("a8582a"),(kx*w*.24,-d/2-.15,zz-.62),g,.04); [sph(mat(["ff4a6a","ffd030","ff8ad0"][q%3],.7,0),(kx*w*.24-.3+.3*q,-d/2-.2,zz-.48),.15,g,lo=True) for q in range(3)]
    if i%4==1:
        for q in range(6): box(w/6,1,.1,mat("e02a3a" if q%2 else "ffffff",.7,0),(-w/2+w/12+q*w/6,-d/2-.45,1.95),g,.02,(.45,0,0))
i=0
for row,(y,z) in enumerate([(3,0),(7,1.3),(11,2.7)]):
    for sx in(-1,1):
        x=4.2-.35*row
        while x<20: w=R.uniform(2.7,3.7); i+=1; casa(sx*(x+w/2),y+R.uniform(-.3,.3),z,w,R.uniform(3.2,4.8),0,i); x+=w+.2
for sx in(-1,1):
    for q,y in enumerate((-2.5,-6.6,-10.7)): i+=1; casa(sx*(8.3),y,0,3.5,4.4,sx*pi/2*-1 if False else (-pi/2 if sx<0 else pi/2)*-1 if False else (pi/2 if sx<0 else -pi/2),i)
for k in range(13): box(6.4-.05*k,1.0,.32,mat(PAL[k%10],.6,.1),(0,3+k*.85,.05+k*.24),TOWN,.04)
def arbol(x,y,z,s,palm=False):
    g=E((x,y,z),TOWN); g.scale=(s,)*3
    if palm:
        for k in range(7): cone(.24-.012*k,.2,.62,mat("a8703a",.9,.4),(.03*k*k,0,.3+.58*k),g)
        for k in range(9):
            a=k*2*pi/9; [sph(mat("38b038",.7,.3),(1.4+cos(a)*(.5+.5*q),sin(a)*(.5+.5*q),4.3+.12*q-.11*q*q),(.42,.42,.1),g,(0,.2*q*cos(a),a),lo=True) for q in range(4)]
    else:
        cone(.22,.16,1.4,mat("7a4a28",.9,.4),(0,0,.7),g); [sph(mat("3cae36",.95,.8,2.5,c2="2a8a2c"),(.55*cos(k*1.3),.55*sin(k*1.3),1.8+.35*(k%3)),.8,g,lo=True) for k in range(6)]
for k in range(46):
    x=R.uniform(-24,24); y=R.uniform(14.5,19); arbol(x,y,0+2*(1-abs(x)/26)*0+1.2,R.uniform(.8,1.5),k%4==0)
for x,y in((-5.4,-1.6),(5.4,-1.8),(-5.6,-9)): arbol(x,y,0,.9,True)
# fuente, farolas, banderines
fu=E((0,-1.2,0),TOWN); az=mat("2a90e0",.6,.1); cone(1.7,1.7,.6,mat("ffffff",.5,.3,3,c2="2a90e0"),(0,0,.3),fu); cone(1.5,1.5,.1,mat("6fd8ff",.08,.4,4),(0,0,.6),fu); cone(.25,.18,1.5,W_(),(0,0,1),fu); sph(mat("8fe4ff",.1,0),(0,0,1.9),(.5,.5,.35),fu)
for x in(-4.6,4.6):
    for y in(-3.8,-8): cone(.09,.07,3.4,mat("2a3040",.4,0),(x,y,1.7),TOWN); sph(mat("fff0b0",.3,0,emit=2),(x,y,3.6),.32,TOWN)
for y,z in((1.2,5.1),(-3.8,5.3),):
    for k in range(17):
        u=(k-8)/8; box(.62,.03,.62,mat(PAL[(k*3)%10],.7,0),(u*6.6,y,z-1.0*(1-u*u)),TOWN,.01,(.1*(k%3-1),0,0))
# nubes
NU=E(); 
for k in range(11):
    g=E((R.uniform(-60,60),R.uniform(70,100),R.uniform(24,62)),NU); s=R.uniform(2.2,4.2)
    for q in range(6): sph(mat("ffffff",.95,.05,emit=.35),((q-2.5)*s*.75,R.uniform(-1,1),R.uniform(-.3,.5)*s),s*R.uniform(.7,1.15)*(1-.12*abs(q-2.5)),g)
# reloj 7:00
RE=E(); text("7:00 AM",2.6,mat("ffe31a",.3,0,emit=.9),(0,0,0),RE,ex=.25); t2=text("7:00 AM",2.6,mat("2a1a05",.5,0),(0.1,.35,-.14),RE,ex=.25); t2.data.offset=.09
# objetos voladores
OBJ=[]
def barra(par): g=E(par=par); sph(mat("d8923a",.7,.4,5),(0,0,0),(.24,.24,1.05),g); [box(.34,.1,.08,mat("f8dfa8"),(0,-.18,-.5+.33*k),g,.03,(0,.5,0)) for k in range(4)]; return g
for k in range(10): OBJ.append(barra(None))
for k in range(4): g=E(); cone(.55,.55,1.2,mat("a8662a",.8,.4),(0,0,0),g); torus(.56,.05,mat("555a66",.3,0),(0,0,.3),g); torus(.56,.05,mat("555a66",.3,0),(0,0,-.3),g); OBJ.append(g)
for k in range(3): g=E(); cone(1.3,.05,.7,mat(["ff4a4a","2ab0e0","ffd030"][k],.7,.1),(0,0,.5),g,seg=8); cone(.05,.05,1.9,W_(),(0,0,-.3),g); OBJ.append(g)
for k in range(3): g=E(); box(.9,.8,.12,mat("c87a3a",.8,.3),(0,0,0),g); box(.9,.1,.9,mat("c87a3a",.8,.3),(0,.38,.5),g); [box(.1,.1,.7,mat("8a4a20"),(a*.36,b*.3,-.4),g,.02) for a in(-1,1) for b in(-1,1)]; OBJ.append(g)
PO=[sph(mat("f3e6d2",.95,.1),(0,0,0),1,lo=True) for k in range(26)]   # polvo
SILLA=E(); box(1.7,1.3,.4,mat("e04a5a",.9,.4,8),(0,.1,.75),SILLA,.15); box(1.7,.4,1.8,mat("e04a5a",.9,.4,8),(0,.65,1.4),SILLA,.18); [box(.35,1.3,.8,mat("c83a4a",.9,.4,8),(d*.95,.1,.9),SILLA,.15) for d in(-1,1)]
for k in range(5): sph(mat(["ffcc20","2ab0f0","ff5aa0","58d068","ff7a2a"][k],.15,0),(-1.1+.55*k,.6,5.2+.4*(k%2)),(.62,.62,.75),SILLA); cone(.015,.015,3,W_(),(-1.1+.55*k,.6,3.4),SILLA)
SIS=E(); box(1.5,.9,1.1,mat("3a8a9a",.5,.1),(0,0,1.2),SIS); box(1.2,.05,.7,mat("fffbe8",.6,0),(0,-.47,1.25),SIS); [box(.06,.03,.1+.45*abs(sin(k*2.3)),mat("e02030",.5,0),(-.5+.09*k,-.51,1.25),SIS,.01) for k in range(12)]; [cone(.06,.06,.7,K_(),(d*.55,0,.35),SIS) for d in(-1,1)]
# ---------- luna
LU=E(); gl_=mat("b4b4be",.95,.5,.7,c2="8c8c9a"); sph(gl_,(0,30,-59.6),(80,80,60),LU)
bpy.context.view_layer.update()
for k in range(16):
    x=R.uniform(-9,9); y=R.uniform(1,20); rr_=R.uniform(.5,1.7); torus(rr_,.22*rr_,gl_,(x,y,-.0-((y-30)**2+x*x)/213*0+ (-59.6+60*math.sqrt(max(0,1-((y-30)/80)**2-(x/80)**2)))),LU,s=(1,1,.4))
TI=E((4,95,46),LU); em=mat("1a6ae0",.9,0,1.9,c2="3aa848"); sph(em,(0,0,0),1,TI)
for n in em.node_tree.nodes:
    if n.type=="VALTORGB": n.color_ramp.elements[0].position=.50; n.color_ramp.elements[1].position=.52; q=n.color_ramp.elements.new(.66); q.color=hexc("d8c070")
    if n.type=="TEX_NOISE": n.inputs["Detail"].default_value=6
TI.scale=(26,26,26)
ST=mat("ffffff",.5,0,emit=6); [sph(ST,(R.uniform(-90,90),150,R.uniform(-5,150)),R.uniform(.15,.42),LU,lo=True) for k in range(130)]
LC=E((0,17,0),LU); LCH=[]; 
for d in(-1,1):
    c=E((d*3.5,0,0),LC); sph(gl_,(0,0,0),(4.1,4,4.6),c)
    for k in range(9): a=R.uniform(-.9,.9); b=R.uniform(-.2,1); torus(R.uniform(.25,.6),.12,gl_,(4.1*sin(a)*cos(b),-4*cos(a)*cos(b),4.6*sin(b)),c,(pi/2-b,0,a))
    LCH.append(c)
# ---------- luz, mundo, cámara
sun=bpy.data.objects.new("sun",bpy.data.lights.new("sun","SUN")); col.objects.link(sun); sun.data.angle=.03
wd=bpy.data.worlds.new("w"); sc.world=wd; wd.use_nodes=True; wn=wd.node_tree; bg=next(x for x in wn.nodes if x.type=="BACKGROUND")
tc=wn.nodes.new("ShaderNodeTexCoord"); sx=wn.nodes.new("ShaderNodeSeparateXYZ"); rp=wn.nodes.new("ShaderNodeValToRGB"); wn.links.new(tc.outputs["Generated"],sx.inputs[0]); wn.links.new(sx.outputs[2],rp.inputs[0]); wn.links.new(rp.outputs[0],bg.inputs[0])
rp.color_ramp.elements[0].position=.0; rp.color_ramp.elements[1].position=.55
cam=bpy.data.objects.new("cam",bpy.data.cameras.new("cam")); col.objects.link(cam); sc.camera=cam; cam.data.sensor_fit="VERTICAL"; cam.data.sensor_height=24; cam.data.clip_end=500
def luz(mode):
    a,b,st,ss,sc_={"dia":("9fdcff","0f5fe0",.85,3.6,"fff0d8"),"gris":("8a9ab0","4a5a78",.75,1.1,"d8e0ff"),"luna":("000005","000008",.6,4.2,"fff8f0")}[mode]
    rp.color_ramp.elements[0].color=hexc(a); rp.color_ramp.elements[1].color=hexc(b); bg.inputs[1].default_value=st; sun.data.energy=ss; sun.data.color=hexc(sc_)[:3]
    sun.rotation_euler=(radians(48),radians(8),radians(-32))
def look(p,q,lens=32,sh=0,t=0):
    p=Vector(p)+Vector((sin(t*47)*sh,0,sin(t*61+1)*sh)); cam.location=p; cam.rotation_euler=(Vector(q)-p).to_track_quat("-Z","Y").to_euler(); cam.data.lens=lens
# ---------- animación
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def back(x): x=max(0,min(1,x))-1; return 1+x*x*(2.7*x+1.7)
def mix(a,b,x): return tuple(p+(q-p)*x for p,q in zip(a,b)) if hasattr(a,"__len__") else a+(b-a)*x
def vface(lid=.1,mouth=0,sm=0,look_=(0,0),brow=0,wide=1):
    for i,d in enumerate((-1,1)):
        LID[i].location=(0,-.05,2.6-2.5*lid); LID[i].scale=(2.05,1.5,.6+1.7*lid);
        if lid>.75: LID[i].location=(0,-.08,.05); LID[i].scale=(2.12,1.62,2.3)
        EY[i].location=(look_[0]*.5,0,look_[1]*.5); BRO[i].rotation_euler=(0,-d*brow,0); BRO[i].location.z=19.4+1.0*max(0,-brow)-.7*max(0,brow)
    mou.scale=(2.6*wide,.9,.28+1.35*mouth); o=mouth>.3
    for x,b in((ton,o),(tee,o)):
        VS[x]=bool(b)
    tee.location.z=.95*mouth; ton.location.z=-.8*mouth
def culo(t,amp):
    w=t/BEAT*2*pi
    for i,d in enumerate((-1,1)):
        s=sin(w+(0 if i else pi)); sq=.13*amp*cos(w*1+(0 if i else pi))
        CH[i].location=(d*4.7+.5*amp*sin(w/2),.7*amp*s,1.9*amp*s); CH[i].scale=(1-sq*.7,1,1+sq)
    VB.rotation_euler=(0,.075*amp*sin(w/2),.05*amp*sin(w/2)); VB.scale=(1+.02*amp*sin(w),1+.02*amp*sin(w),1-.045*amp*sin(w))
def humo(t,k=1):
    for i,h in enumerate(HU):
        u=(t*.28+i/len(HU))%1; vis(h,True); h.location=(VOL.location.x+1.8*sin(i*2.1+u*3)+2*u,34+cos(i*1.7),25+10*u*k); h.scale=(.5+1.7*sin(pi*min(1,u*1.15))**.8 if u<.87 else .5*(1-u)/.13+.01,)*3
def lavas(t,n=40):
    for i,h in enumerate(LV[:n]):
        r=random.Random(i); u=(t*.9+r.random())%1.0; a=r.uniform(0,2*pi); v=r.uniform(3,9); vis(h,True); h.location=(v*cos(a)*u*1.4,34+v*sin(a)*u*1.4,25+r.uniform(16,27)*u-20*u*u); h.scale=(r.uniform(.35,.95),)*3
def polvo(t,y0=0,d=1):
    for i,h in enumerate(PO):
        r=random.Random(i+50); u=t/d
        if u<0 or u>1: continue
        a=r.uniform(0,2*pi); q=1+6*u**.5*r.uniform(.5,1); vis(h,True); h.location=(q*cos(a),y0+q*sin(a)*.8,.3+1.6*u*r.random()); h.scale=(.75*(1-u)*r.uniform(.6,1.3)+.01,)*3
def vuelo(t,who,objs=True,y=6,z=11,sp=7,seed=0,vz=5):
    for k,p in enumerate(who):
        r=random.Random(k*7+seed); p.rest(); vis(p.r,True); x0=(((k*5+2)%len(who)+.5)/len(who)*2-1)*sp; x=x0*(.55+.55*t)
        p.r.location=(x,y+r.uniform(-4,4),z+r.uniform(-7,6)+vz*t-1.6*t*t); p.r.rotation_euler=(r.uniform(-3,3)*t+r.uniform(-.5,.5),r.uniform(-4,4)*t+r.uniform(-1,1),r.uniform(-1,1)); p.fly(t,k); p.r.scale=(1.25,)*3
    if objs:
        for k,g in enumerate(OBJ):
            r=random.Random(k*13+seed+3); vis(g,True); g.location=(r.uniform(-1,1)*sp*(.6+.6*t),y+r.uniform(-5,5),z+r.uniform(-8,8)+vz*1.1*t-1.6*t*t); g.rotation_euler=(r.uniform(-6,6)*t+k,r.uniform(-6,6)*t,k)
def talk(e,t):
    v=e.get("env") or []; i=int(t*100); return min(1,(v[i] if 0<=i<len(v) else 0)*4.2)
def pueblo(t,n=7,wig=False):
    P=[(-3.1,-3.6),(-1.5,-5.2),(3.2,-3.4),(1.7,-5.6),(-3.4,-7),(3.5,-7.2),(.1,-3.5)]
    for k,p in enumerate(V[:n]): p.rest(); vis(p.r,True); p.at(P[k][0],P[k][1],0,random.Random(k).uniform(-.6,.6)); p.arms(.15+.1*sin(t*4+k),.15); p.face(.1)
GR=[p.r for p in ALLP]+OBJ+PO+HU+LV+TR+[MU,RE,SILLA,SIS,TOWN,NU,LU,VOL]
def base(mode="dia"):
    for g in GR: vis(g,False)
    luz(mode); VB.location=(0,0,0); CU.location=(0,11.5,7.4)
    if mode!="luna":
        vis(TOWN,True); vis(NU,True); vis(VOL,True); [vis(o,False) for o in UN+UB]
        VOL.rotation_euler=(0,0,0); culo(0,0); vface()
CAMV=((0,-25,7.5),(0,34,13.2),30)  # general
def shot(e,t):
    id=e["id"]; d=e["t1"]-e["t0"]; u=t/d; g=e["t0"]+t; base("dia" if id not in("s10b","s11","s12","s12b") else "gris"); T=talk(e,t)
    if id in("s14","s15","s15b","c5"): return luna(id,t,u,T,e)
    humo(g)
    if id=="s1": pueblo(g); vface(.92); look(mix((0,-27,8.5),(0,-23.5,7.3),ease(u)),(0,34,12.6),30)
    elif id=="s2":
        pueblo(g); o=back((t-1.0)/.25); vface(.92-.67*max(0,o),0,0,(0,-.5)); look(mix((0,-23.5,7.3),(0,-20,7.5),ease(u)),(0,34,13.4),30)
        if t>1.0: vis(RE,True); RE.location=(0,2,14.2); RE.scale=(max(.01,back((t-1.0)/.25))*.98,)*3; RE.rotation_euler=(0,.03*sin(t*30),0)
    elif id=="s3":
        pueblo(g); a=ease(t/.85); VOL.rotation_euler=(0,0,pi*a); VB.location.z=1.6*sin(pi*a); vface(.2,0,0,(.6 if u<.4 else 0,0),.25); look((0,-20,7.5),(0,34,12.5),30,.12 if a<1 else 0,g)
        for p in V: p.face(.5,1,0,.3); p.h.rotation_euler=(-.2,0,p.r.rotation_euler.z*-.5+0); 
    elif id=="s3b": VOL.rotation_euler=(0,0,pi); culo(t,.18); pueblo(g); look(mix((0,-12,7),(0,-4,8.5),ease(u)),(0,24,8.8),30)
    elif id in("c1","c2","c4"):
        VOL.rotation_euler=(0,0,pi); n=int(t/BEAT); A=1.0 if id!="c4" else 1.25; culo(t,A)
        if id=="c2":
            if t<BEAT*2: [vis(o,True) for o in UN+UB]
            else:
                q=t-BEAT*2
                for k,o in enumerate(TR):
                    r=random.Random(k); vis(o,True); o.location=(r.uniform(-7,7)*(1+.5*q),19-6*q+r.uniform(-2,2),8+r.uniform(-4,5)*(1+.4*q)+9*q-5.5*q*q); o.rotation_euler=(r.uniform(-9,9)*q,r.uniform(-9,9)*q,k)
        if id=="c4":
            lavas(g)
            if t<BEAT*4: look(mix((0,-13,5),(0,-9,6),u),(0,24,10.5),25,.12,g); [ (p.rest(),vis(p.r,True),p.at(-4.2+1.4*k,-2+(k%2)*1.3,0,pi if k!=3 else pi),p.wig(t,1,0)) for k,p in enumerate(V)]
            else: vuelo(t-BEAT*4+.1,V+[alc,pan,abu,paco],True,4,8.5,6.5,5,7); look((0,-17,8.5),(0,30,12.5+3*(t-BEAT*4)/d),27,.22,g)
        elif t<BEAT*(4 if id=="c1" else 6): look(mix((0,-7,7.8),(0,-2,8.8),u) if id=="c1" else (0,-7,8),(0,24,8.8),29,.1,g)
        else: 
            pueblo(g)
            for k,p in enumerate(V): p.r.location.z=max(0,1.5*abs(sin((t/BEAT)*pi))); p.fly(t,k); p.r.rotation_euler=(0,.3*sin(t*9+k),p.r.rotation_euler.z)
            look((0,-19,4.5),(0,24,8.8),29,.2,g); polvo((t/BEAT%1)*BEAT,-4,BEAT)
    elif id=="s4":
        VOL.rotation_euler=(0,0,pi); culo(t,.7); vuelo(t+.15,V+[alc,pan,cie2],True,3,9,6.5,1,7); look(mix((0,-19,7),(0,-21,9),u),(0,30,13),29,.05,g); polvo(t,-3,1)
    elif id=="s5":
        VOL.rotation_euler=(0,0,pi); culo(g,.45); vis(SIS,True); SIS.location=(0,-7.4,0); SIS.rotation_euler=(0,.05*sin(t*40),0)
        for k,(p,x) in enumerate(((cie,-1.3),(cie2,1.3))): p.rest(); vis(p.r,True); p.at(x,-7.2,.05*abs(sin(t*20)),(.35 if x<0 else -.35)); p.arms(.3,2.4 if k==0 else .3) ; p.face(.35*abs(sin(t*11+k)),1,.05,.2,(.6 if x<0 else -.6,0)); p.h.rotation_euler=(0,.06*sin(t*9+k),0)
        look(mix((0,-16.6,3),(0,-15.4,2.9),u),(0,-2,3.6),24)
    elif id=="s5b":
        VOL.rotation_euler=(0,0,pi); culo(g,.6 if t<.9 else .25); paco.rest(); vis(paco.r,True); paco.at(0,-9,0); paco.face(T,1,.42,0,(0,0)); paco.arms(.1,2.75 if t>.45 else .1,0,0); paco.h.rotation_euler=(0,.05*sin(t*8),0); look(mix((0,-14.8,2.7),(0,-13.6,2.8),ease(u)),(0,0,3.9),24)
    elif id=="s6":
        VOL.rotation_euler=(0,0,pi); culo(0,0); alc.rest(); vis(alc.r,True); alc.at(.95,-7.2,0,.3); alc.face(.6*abs(sin(t*12)),1,.15,-.4); alc.arms(2.3+.2*sin(t*16),.4); vis(MU,True); k=ease((t-.5)/.45)
        MU.location=mix((-.4,-7.6,3.6),(-2.4,14.5,10.6),k); MU.location.z+=3*sin(pi*k); MU.scale=(mix(.17,1,k),)*3; MU.rotation_euler=(0,.12+6.28*k,0); look((0,-15.6,3.4),(0,6,6.2),24,.12 if 0<t-.95<.15 else 0,g)
    elif id=="s6b":
        VOL.rotation_euler=(0,0,pi); vis(MU,True); w=sin(t*2*pi*2.6); k=ease((t-1.15)/.35); CH[0].location.z=.5*w*(1-k); CH[1].location.z=-.3*w*(1-k)
        MU.location=(0+16*k,15.6-4*k,10.2+2.6*w*(1-k)+9*k); MU.scale=(.9,)*3; MU.rotation_euler=(-.25*w,.1+5*k,.1*w); VB.rotation_euler=(0,.03*w,0); look((0,-6,8),(0,24,8.8),29,.03,g)
    elif id=="s7":
        VOL.rotation_euler=(0,0,pi); [vis(o,True) for o in UN+UB]; z=(1-back(t/.6))*14
        for o in UN: o.location.z=-0+z
        for o in UB: o.location.z=3.95+z
        pueblo(g); [ (p.at(p.r.location.x,p.r.location.y,.5*abs(sin(t*9+k)),0),p.arms(2.6,2.6),p.face(.7,1.2,0)) for k,p in enumerate(V)]; look(mix((0,-20,5),(0,-17,6),u),(0,24,9),29)
    elif id=="s7b":
        VOL.rotation_euler=(0,0,pi); [vis(o,True) for o in UN+UB]; w=sin(t*60)*.07*u; CH[0].scale=(1+w,1,1+w+.06*u); CH[1].scale=(1-w,1,1-w+.06*u); look(mix((0,-6,8),(0,1.5,8.5),ease(u)),(0,24,8.4),29,.06*u,g)
        for o in UN: o.location.z=0
        for o in UB: o.location.z=3.95
    elif id in("s8","s8b"):
        q=t if id=="s8" else t+1.7; VOL.rotation_euler=(0,0,.0); vface(.45,0,0,(sin(q)*.8,.0)); pan.rest(); vis(pan.r,True); pan.r.location=(-3.6+1.9*q,-4,9.6+.5*sin(q*3)); pan.r.rotation_euler=(.25,.25*sin(q*4),-.3+.2*sin(q*3)); pan.r.scale=(1.25,)*3; pan.fly(q,1); pan.face(.2+.8*(T if id=="s8b" else 0),1.2,0,.2)
        for k,b in enumerate(OBJ[:10]): r=random.Random(k); v=(q*1.1+k*.31)%2.2; vis(b,True); b.location=(-3.6+1.9*q-.5+r.uniform(-1,1)*2.2*v,-3.6+r.uniform(-1,1.5),10.2+2.2*v-4.2*v*v); b.rotation_euler=(5*v+k,3*v,k)
        look((0+.25*q,-14.5,9.2),(0+.7*q,10,10.6),23)
    elif id in("s9","s9b"):
        q=t if id=="s9" else t+1.9; VOL.rotation_euler=(0,0,0 if id=="s9" else pi); vface(.3,0,0,(0,-.6)); culo(q,0 if id=="s9" else .6); vis(SILLA,True); z=12+.5*sin(q*2); SILLA.location=(0,-4,z); SILLA.rotation_euler=(.04*sin(q*2.3),.09*sin(q*1.7),0 if id=="s9" else 0)
        abu.rest(); vis(abu.r,True); abu.r.location=(0,-4.15,z); abu.r.rotation_euler=SILLA.rotation_euler; [setattr(l,"rotation_euler",(-1.35+.2*sin(q*5+k),0,0)) for k,l in enumerate(abu.L)]
        abu.arms(.35,.35,-1.0+.25*sin(q*14),-1.0-.25*sin(q*14)); abu.face(max(.15,T) if id=="s9b" else .1,1.3,.3,.15)
        if id=="s9b": abu.arms(2.5+.3*sin(q*12),.6); abu.h.rotation_euler=(0,.1*sin(q*7),0)
        look((0,-14.5,z*.3+9.6) if id=="s9" else (0,-13.6,14),(0,6,14.6 if id=="s9" else 13.8),23)
    elif id=="s10": 
        pueblo(g); [p.h.rotation_euler.__setitem__(2,0) or p.at(p.r.location.x,p.r.location.y,0,pi) for p in V]; vface(.55,0,0,(0,-.6),-.3); vis(RE,True); RE.location=(0,2,14.2); RE.scale=(.98*max(.01,back((t-.75)/.25)),)*3; look(mix((0,-21,6.5),(0,-19.5,6.8),u),(0,34,13.2),30)
    elif id=="s10b":
        [ (p.rest(),vis(p.r,True),p.at(-1.95+1.3*k,-7.4+.5*(k%2),0,0),p.face(.05,1,.35 if t<.8 or t>.95 else 1,0,(.7*sin(t*3+k),0))) for k,p in enumerate(V[:4])]; paco.rest(); vis(paco.r,True); paco.at(0,-8.9,0); paco.face(T*.6,.8,.25 if not .85<t<.97 else 1,0,(.8 if t>.6 else 0,0)); vface(.75,0,0,(0,-1),-.5); look((0,-15,2.8),(0,0,4.4),24)
    elif id=="s11": 
        vface(.6,0,0,(-.2,-.9),-.55,.7); VB.scale=(1.02,1.02,.95+.012*sin(t*4)); mou.scale=(1.3,.9,.35); look(mix((0,-6,13),(0,0,13.2),ease(u)),(0,34,14),30)
        L=LV[0]; vis(L,True); L.scale=(.6,.5,.8); L.location=(-2.9,34-9.6-1.6*u,14.4-5.5*u); L.material_slots[0].link="OBJECT"; L.material_slots[0].material=mat("6fd0ff",.05,0,emit=.2)
    elif id in("s12","s12b","c3"):
        LV[0].material_slots[0].material=lava
        who=V+[alc,pan]; pos=[(-3.6,-2.6),(-2.2,-4.4),(-.8,-2.4),(.8,-2.6),(2.2,-4.2),(3.6,-2.8),(0,-4.6),(-3.4,-5.9),(3.3,-6)]
        a=ease((t-.4)/.6) if id=="s12" else 1
        for k,p in enumerate(who): p.rest(); vis(p.r,True); p.at(pos[k][0],pos[k][1],.7*sin(pi*a) if 0<a<1 else 0,pi*(1-a)); p.face(.4,1.2,.1,.1); 
        if id!="s12":
            for k,p in enumerate(who): (p.wig(t,1.7 if id=="c3" else 1.2),setattr(p.b,'location',(0,0,.35*abs(sin(t/BEAT*2*pi)) if id=="c3" else 0)))
        # de espaldas al volcán = de cara a nosotros
        o=0 if id=="s12" else (ease((t-.3)/.8) if id=="s12b" else 1); vface(.6-.5*o,.0 if id!="c3" else .5*ease(t/.7),0,(0,-.7),-.5+.6*o); VB.rotation_euler=(0,(.03*sin(t/BEAT*pi) if id=="c3" else 0),0)
        look(mix((0,-16.5,3.6),(0,-15,4),u) if id!="c3" else mix((0,-15.5,4),(0,-17.5,5),u),(0,14,7.4),24,.04 if id=="c3" else 0,g)
        if id=="c3": luz("dia")
    elif id=="s13": 
        vface(.0+.25*(t<.25),1.0*ease(t/.4),0,(0,-.3),.3,1.3); lavas(g,int(40*u)); look(mix((0,-2,12.5),(0,3,13),ease(u)),(0,34,14.5),30,.1,g); VOL.rotation_euler=(0,0,ease((t-.95)/.4)*1.4)
def luna(id,t,u,T,e):
    base("luna"); vis(LU,True); paco.rest(); vis(paco.r,True); TI.rotation_euler=(.2,.1,(e["t0"]+t)*.05); up=0; amp=0
    paco.at(0,0,0,0)
    if id=="s14": paco.face(T,1,.3,-.1); paco.arms(.12,2.45,0,-.5); paco.b.location.z=.12*abs(sin(t*3)); look(mix((0,-8.4,2.4),(0,-7.2,2.4),u),(0,10,5.6),24)
    else:
        up={"s15":ease(t/1.1)*.5,"s15b":.5+.5*ease(t/.7),"c5":1}[id]
        if id=="s15": paco.face(T,1,.1,0,(.9 if t>.5 else 0,0)); paco.b.location=(.03*sin(t*70),0,0)
        elif id=="s15b": paco.h.rotation_euler=(0,0,2.3*ease(t/.3)*(1-ease((t-1.15)/.25))); paco.face(T,1,0,.3)
        else: paco.fly(t,0); paco.r.location=(0,0,9*t*t*2); paco.r.rotation_euler=(0,3*t,0); amp=1
        look(mix((0,-10,2.6),(0,-11,2.8),u) if id!="c5" else (0,-11,2.8),(0,14,5.4),24,.12*amp,t)
    for i,d in enumerate((-1,1)): s=sin(t/BEAT*2*pi+(pi if i else 0)); LCH[i].location=(d*3.5,0,1.3*amp*s); LCH[i].scale=(1-.08*amp*s,1,1+.1*amp*s)
    LC.location=(0,17,-7+10.0*up); vis(LC,up>0)
    if id=="s15b" or id=="c5": pass
# ---------- salida
def setup(sam=2,pct=100):
    r=sc.render; r.engine="CYCLES"; r.resolution_x,r.resolution_y=608,1080; r.resolution_percentage=pct; r.use_persistent_data=True; r.fps=FPS
    c=sc.cycles; c.samples=sam; c.use_denoising=True; c.denoiser="OPENIMAGEDENOISE"; c.denoising_quality="FAST"; c.max_bounces=2; c.diffuse_bounces=1; c.glossy_bounces=1; c.transmission_bounces=0; c.sample_clamp_indirect=3; c.sample_clamp_direct=6; c.seed=3; c.use_adaptive_sampling=False; c.use_light_tree=False; c.caustics_reflective=False; c.caustics_refractive=False; wd.cycles.sampling_method='NONE'
    if os.environ.get('B')=='1': c.max_bounces=1; c.diffuse_bounces=0; c.use_fast_gi=False
    if os.environ.get('B')=='2': c.use_fast_gi=True; c.ao_bounces_render=1; wd.light_settings.distance=8
    r.threads_mode="FIXED"; r.threads=int(os.environ.get("TH","1")); sc.view_settings.view_transform="Standard"; r.image_settings.file_format="JPEG"; r.image_settings.quality=95
def frame(f,out):
    t=(f+.5)/FPS
    for e in TL["ev"]:
        if e["t0"]<=t<e["t1"]: break
    shot(e,t-e["t0"]); aplica(); sc.render.filepath=out; bpy.ops.render.render(write_still=True)
if __name__=="__main__":
    import time; mode=sys.argv[1]; os.makedirs(f"{S}/f",exist_ok=True); os.makedirs(f"{S}/p",exist_ok=True)
    if mode=="prev":
        setup(2,60); w,n=int(sys.argv[2]),int(sys.argv[3]); L=[(e["id"],q) for e in TL["ev"] for q in((.5,) if e["id"][0]!="c" else(.2,.85))]
        if len(sys.argv)>4: L=[x for x in L if x[0] in sys.argv[4].split(",")]
        for i,(id,q) in enumerate(L):
            if i%n!=w: continue
            k=time.time(); e=next(x for x in TL["ev"] if x["id"]==id); frame(int((e["t0"]+q*(e["t1"]-e["t0"]))*FPS),f"{S}/p/{int(e['t0']*100):05d}_{int(q*100)}_{id}.jpg"); print("PV",id,q,round(time.time()-k,1),flush=True)
    elif mode=="bench":
        setup(int(sys.argv[2])); 
        for f in range(700,703): k=time.time(); frame(f,f"{S}/p/bench{sys.argv[2]}{os.environ.get('B')}.jpg"); print("BN",round(time.time()-k,2),flush=True)
    else:
        setup(); N=int(TL["dur"]*FPS); k0=time.time(); c=0
        for b in range(0,N,12):
            try: os.close(os.open(f"{S}/f/lock_{b}",os.O_CREAT|os.O_EXCL))
            except FileExistsError: continue
            for f in range(b,min(N,b+12)):
                o=f"{S}/f/{f:05d}.jpg"
                if not os.path.exists(o): frame(f,o); c+=1
            print("BLK",b,c,round((time.time()-k0)/max(c,1),2),flush=True)
