"""Mundo 3D de Pata (Blender/bpy): materiales, pueblo, campo, personajes y bichos."""
import bpy, bmesh, math, random, os
from mathutils import Vector, noise, Matrix
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); ASSETS=os.path.join(HERE,"..","assets")
FONT=None  # la fija render.py
pi=math.pi; sin=math.sin; cos=math.cos

def lin(h):
    h=h.lstrip('#'); return tuple(((int(h[i:i+2],16)/255)**2.2) for i in (0,2,4))+(1,)
_M={}
def mat(col,rough=.6,var=.0,scale=6,emit=0,metal=0,kind=None):
    key=(col,rough,var,scale,emit,metal,kind)
    if key in _M: return _M[key]
    m=bpy.data.materials.new(col); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links
    b=N["Principled BSDF"]; c=lin(col)
    b.inputs["Base Color"].default_value=c; b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
    if emit: b.inputs["Emission Color"].default_value=c; b.inputs["Emission Strength"].default_value=emit
    dark=tuple(x*(1-var) for x in c[:3])+(1,)
    if var or kind:
        tc=N.new("ShaderNodeTexCoord"); src=tc.outputs["Object"]
        mix=N.new("ShaderNodeMix"); mix.data_type='RGBA'; mix.inputs[6].default_value=c; mix.inputs[7].default_value=dark
        if kind=="cobble":
            t=N.new("ShaderNodeTexVoronoi"); t.feature='DISTANCE_TO_EDGE'; t.inputs["Scale"].default_value=scale
            r=N.new("ShaderNodeMapRange"); r.inputs[1].default_value=.02; r.inputs[2].default_value=.06; r.inputs[3].default_value=1; r.inputs[4].default_value=0
            L.new(src,t.inputs["Vector"]); L.new(t.outputs["Distance"],r.inputs[0]); L.new(r.outputs[0],mix.inputs[0])
            t2=N.new("ShaderNodeTexVoronoi"); t2.inputs["Scale"].default_value=scale; L.new(src,t2.inputs["Vector"])
            hs=N.new("ShaderNodeHueSaturation"); hs.inputs["Color"].default_value=c
            r2=N.new("ShaderNodeMapRange"); r2.inputs[3].default_value=.7; r2.inputs[4].default_value=1.25
            sp=N.new("ShaderNodeSeparateColor"); L.new(t2.outputs["Color"],sp.inputs[0]); L.new(sp.outputs[0],r2.inputs[0]); L.new(r2.outputs[0],hs.inputs["Value"]); L.new(hs.outputs[0],mix.inputs[6])
        elif kind in("check","brick","plank"):
            if kind=="check":
                t=N.new("ShaderNodeTexChecker"); t.inputs["Scale"].default_value=scale; L.new(src,t.inputs["Vector"]); L.new(t.outputs["Fac"],mix.inputs[0])
            else:
                t=N.new("ShaderNodeTexBrick"); t.inputs["Scale"].default_value=scale
                t.inputs["Color1"].default_value=c; t.inputs["Color2"].default_value=tuple(x*.72 for x in c[:3])+(1,); t.inputs["Mortar"].default_value=dark
                t.inputs["Mortar Size"].default_value=.02
                if kind=="plank": t.inputs["Brick Width"].default_value=2.4; t.inputs["Row Height"].default_value=.45; t.inputs["Mortar Size"].default_value=.012
                # proyección según cara: usa x+y en horizontal y z en vertical salvo en suelos
                if kind=="brick":
                    s=N.new("ShaderNodeSeparateXYZ"); L.new(src,s.inputs[0]); a=N.new("ShaderNodeMath"); L.new(s.outputs[0],a.inputs[0]); L.new(s.outputs[1],a.inputs[1])
                    co=N.new("ShaderNodeCombineXYZ"); L.new(a.outputs[0],co.inputs[0]); L.new(s.outputs[2],co.inputs[1]); L.new(co.outputs[0],t.inputs["Vector"])
                else: L.new(src,t.inputs["Vector"])
                mix.inputs[0].default_value=0; L.new(t.outputs["Color"],mix.inputs[6])
        else:
            t=N.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=scale; t.inputs["Detail"].default_value=3; L.new(src,t.inputs["Vector"])
            r=N.new("ShaderNodeMapRange"); r.inputs[1].default_value=.35; r.inputs[2].default_value=.65; L.new(t.outputs[0],r.inputs[0]); L.new(r.outputs[0],mix.inputs[0])
        L.new(mix.outputs[2],b.inputs["Base Color"])
    _M[key]=m; return m

def obj(name,me,m=None,loc=(0,0,0),rot=(0,0,0),scale=(1,1,1),parent=None):
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if m and me and not me.materials: me.materials.append(m)
    o.location=loc; o.rotation_euler=rot; o.scale=scale
    if parent: o.parent=parent
    return o
def empty(loc=(0,0,0),parent=None,rot=(0,0,0)): return obj("e",None,None,loc,rot,parent=parent)
def tomesh(bm,smooth=False):
    me=bpy.data.meshes.new("m"); bm.to_mesh(me); bm.free()
    if smooth:
        for p in me.polygons: p.use_smooth=True
    return me
def box(size,m,loc=(0,0,0),parent=None,bev=.05,rot=(0,0,0)):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=size,verts=bm.verts)
    if bev:
        bmesh.ops.bevel(bm,geom=bm.edges[:]+bm.verts[:],offset=min(bev,min(size)*.45),segments=3,affect='EDGES',profile=.5)
        for f in bm.faces: f.smooth=max(abs(c) for c in f.normal)<.999
    return obj("box",tomesh(bm,False),m,loc,rot,parent=parent)
def ball(r,m,loc=(0,0,0),parent=None,scale=(1,1,1),sub=3,rot=(0,0,0)):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=r); return obj("ball",tomesh(bm,True),m,loc,rot,scale,parent)
def cone(r1,r2,h,m,loc=(0,0,0),parent=None,rot=(0,0,0),seg=16,smooth=False):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r1,radius2=r2,depth=h); return obj("cone",tomesh(bm,smooth),m,loc,rot,parent=parent)
def poly(verts,faces,m,parent=None,loc=(0,0,0),smooth=False):
    me=bpy.data.meshes.new("p"); me.from_pydata(verts,[],faces); me.update()
    if smooth:
        for p in me.polygons:p.use_smooth=True
    return obj("poly",me,m,loc,parent=parent)
def tube(pts,rad,m,parent=None,seg=14,loc=(0,0,0),sub=6):
    """Tubo suave (Catmull-Rom) con radio variable."""
    P=[Vector(p) for p in pts]; Q=[];R=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for k in range(sub):
            t=k/sub; Q.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)); s=t*t*(3-2*t); R.append(rad[i]*(1-s)+rad[i+1]*s)
    Q.append(P[-1]);R.append(rad[-1]); vs=[];fs=[]
    for i,q in enumerate(Q):
        t=(Q[min(i+1,len(Q)-1)]-Q[max(i-1,0)]).normalized(); u=t.cross(Vector((1,0,0)));
        if u.length<.1: u=t.cross(Vector((0,0,1)))
        u.normalize(); w=t.cross(u)
        for j in range(seg):
            a=2*pi*j/seg; vs.append(q+(u*cos(a)+w*sin(a))*R[i])
    for i in range(len(Q)-1):
        for j in range(seg): fs.append((i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j))
    fs.append(tuple(range(seg))[::-1]); fs.append(tuple((len(Q)-1)*seg+j for j in range(seg)))
    return poly(vs,fs,m,parent,loc,True)
def text(s,m,size=1,loc=(0,0,0),rot=(pi/2,0,0),parent=None,ext=.06):
    cu=bpy.data.curves.new("t",'FONT'); cu.body=s; cu.size=size; cu.extrude=ext; cu.align_x='CENTER'; cu.align_y='CENTER'
    if FONT: cu.font=bpy.data.fonts.load(FONT,check_existing=True)
    cu.materials.append(m); return obj("t",cu,None,loc,rot,parent=parent)

# ---------------- vegetación ----------------
def join_meshes(parts):
    """parts: [(objeto)] -> una sola malla multimaterial; borra los objetos."""
    bpy.context.view_layer.update(); bm=bmesh.new(); mats=[]
    for o in parts:
        n0=len(bm.faces); nv=len(bm.verts); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); bm.faces.ensure_lookup_table()
        bmesh.ops.transform(bm,matrix=o.matrix_world,verts=bm.verts[nv:])
        mt=o.data.materials[0]
        if mt not in mats: mats.append(mt)
        for f in bm.faces[n0:]: f.material_index=mats.index(mt)
    me=bpy.data.meshes.new("j"); bm.to_mesh(me); bm.free()
    for mt in mats: me.materials.append(mt)
    for o in parts: bpy.data.objects.remove(o)
    return me
def tree_mesh(seed,g):
    r=random.Random(seed); p=[cone(.35,.22,2.4,mat('#7a4a2a',.8),(0,0,1.2),seg=8)]
    G=mat(g,.55,.25,.8)
    for i in range(6):
        a=i*2.4; d=.95 if i else 0
        p.append(ball(1.25+r.random()*.45,G,(cos(a)*d,sin(a)*d,3+r.random()*1.5+(0.8 if not i else 0)),sub=2))
    return join_meshes(p)
def pine_mesh(g):
    p=[cone(.25,.2,1,mat('#6b4226',.8),(0,0,.5),seg=7)]
    for i in range(4): p.append(cone(1.7-i*.36,.12,1.9,mat(g,.6),(0,0,1.7+i*1.05),seg=8,rot=(0,0,i*.5)))
    return join_meshes(p)

# ---------------- edificios ----------------
def house_mesh(w,d,h,wall,roof,door=True):
    W=mat(wall,.8,.12,1.5); R=mat(roof,.6,.45,2.2,kind="brick"); K=mat('#5a3822',.7,.2,3); G=mat('#8fc4e8',.15); T=mat('#fff6e6',.7); S=mat('#8b8378',.9,.5,1.2,kind="brick")
    p=[box((w,d,h),W,(0,0,h/2),bev=.04),box((w+.15,d+.15,.8),S,(0,0,.4),bev=.05)]
    rh=w*.42; o=.6; V=[(-w/2-o,-d/2-o,h-.25),(w/2+o,-d/2-o,h-.25),(0,-d/2-o,h+rh),(-w/2-o,d/2+o,h-.25),(w/2+o,d/2+o,h-.25),(0,d/2+o,h+rh)]
    p.append(poly(V,[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1)],R))
    p.append(box((.8,.8,2),S,(w*.25,d*.2,h+rh*.8),bev=.04))
    f=-d/2
    def win(x,z):
        p.append(box((1.3,.16,1.5),T,(x,f-.03,z),bev=.03)); p.append(box((1.05,.2,1.25),G,(x,f-.05,z),bev=.02)); p.append(box((.08,.26,1.3),T,(x,f-.05,z),bev=0)); p.append(box((1.1,.26,.08),T,(x,f-.05,z),bev=0))
        for s in(-1,1): p.append(box((.5,.14,1.5),K,(x+s*.95,f-.05,z),bev=.03))
    fl=int(h//3.2) or 1
    for k in range(fl):
        z=2+k*3
        for s in(-1,1): win(s*w*.31,z)
        if k: win(0,z)
    if door:
        p.append(box((1.9,.2,3.1),T,(0,f-.04,1.55),bev=.04)); p.append(box((1.5,.26,2.8),K,(0,f-.08,1.45),bev=.04)); p.append(ball(.09,mat('#f2c230',.3,metal=.8),(.5,f-.26,1.4),sub=1))
        p.append(box((2.8,1.6,.18),mat(roof,.6,.45,2.2,kind="brick"),(0,f-.75,3.45),bev=.04,rot=(.35,0,0)))
        p.append(box((2.4,1.4,.25),S,(0,f-.7,.12),bev=.05))
    return join_meshes(p)

def mountains(rmin,rmax,hmax,seed,m,a0,a1,na=150,nr=22,base=0):
    vs=[];fs=[]
    for i in range(na+1):
        a=a0+(a1-a0)*i/na
        for j in range(nr+1):
            k=j/nr; r=rmin+(rmax-rmin)*k; x,y=cos(a)*r,sin(a)*r
            n=noise.ridged_multi_fractal(Vector((x*.013+seed,y*.013,seed)),1,2.1,5,1,2)
            vs.append((x,y,base+hmax*sin(pi*min(1,k*.9))**1.1*(.15+.42*n)))
    for i in range(na):
        for j in range(nr): a=i*(nr+1)+j; fs.append((a,a+nr+1,a+nr+2,a+1))
    return poly(vs,fs,m)
def mountain_mat():
    m=bpy.data.materials.new("mt"); m.use_nodes=True; N=m.node_tree.nodes;L=m.node_tree.links; b=N["Principled BSDF"]; b.inputs["Roughness"].default_value=.9
    g=N.new("ShaderNodeNewGeometry"); s=N.new("ShaderNodeSeparateXYZ"); L.new(g.outputs["Position"],s.inputs[0])
    r=N.new("ShaderNodeValToRGB"); mr=N.new("ShaderNodeMapRange"); mr.inputs[2].default_value=125; L.new(s.outputs[2],mr.inputs[0]); L.new(mr.outputs[0],r.inputs[0])
    e=r.color_ramp.elements; e[0].color=lin('#4f9c62'); e[0].position=.06; e[1].color=lin('#dcebf7'); e[1].position=.95
    q=e.new(.3); q.color=lin('#6fa3b8'); q=e.new(.6); q.color=lin('#93b9d6')
    # manchas de pinar y nieve
    v=N.new("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value=.32; L.new(g.outputs["Position"],v.inputs["Vector"])
    n=N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=.03; L.new(g.outputs["Position"],n.inputs["Vector"])
    a=N.new("ShaderNodeMath"); a.operation='SUBTRACT'; L.new(n.outputs[0],a.inputs[0]); L.new(mr.outputs[0],a.inputs[1])
    k=N.new("ShaderNodeMath"); k.operation='MULTIPLY_ADD'; k.inputs[1].default_value=2.2; k.inputs[2].default_value=.35; L.new(a.outputs[0],k.inputs[0])
    lt=N.new("ShaderNodeMath"); lt.operation='LESS_THAN'; L.new(v.outputs["Distance"],lt.inputs[0]); L.new(k.outputs[0],lt.inputs[1])
    f=N.new("ShaderNodeMath"); f.operation='MULTIPLY'; f.inputs[1].default_value=.6; L.new(lt.outputs[0],f.inputs[0])
    mx=N.new("ShaderNodeMix"); mx.data_type='RGBA'; mx.inputs[7].default_value=lin('#3f8f78'); L.new(f.outputs[0],mx.inputs[0]); L.new(r.outputs[0],mx.inputs[6])
    L.new(mx.outputs[2],b.inputs["Base Color"]); return m

def snack_mesh(col='#d9924a'):
    M=mat(col,.55,.25,7); p=[box((1.0,.34,.42),M,bev=.13)]
    for sx in(-1,1):
        for sz in(-1,1): p.append(ball(.32,M,(sx*.56,0,sz*.24),scale=(1,.62,1),sub=2))
    for x in(-.25,0,.25): p.append(ball(.05,mat('#8a5226'),(x,-.17,0),sub=1))
    return join_meshes(p)
def bag(parent=None):
    """Bolsa Sweet Dreams con la foto real del envase."""
    out=os.path.join(bpy.app.tempdir or "/tmp","bolsa_tex.png")
    im=Image.open(os.path.join(ASSETS,"sweetdreams_bolsa.jpg")).convert("RGB"); k=im.width/700
    q=[(224,176),(248,549),(480,561),(492,176)]; im.transform((560,800),Image.QUAD,[c*k for p in q for c in p],Image.BICUBIC).save(out)
    n=14;vs=[];fs=[];uv=[]
    for side in(-1,1):
        for i in range(n+1):
            for j in range(n+1):
                u,v=i/n,j/n; puff=.17*(sin(pi*u)**.6)*(max(0,1-v)**.5)*(min(1,v*7+.35)); vs.append(((u-.5)*1.4*(.9+.1*v),side*(puff+.012),v*2)); uv.append((u,v))
    for s in range(2):
        o=s*(n+1)**2
        for i in range(n):
            for j in range(n):
                a=o+i*(n+1)+j; f=(a,a+n+1,a+n+2,a+1); fs.append(f if s==0 else f[::-1])
    m=bpy.data.materials.new("bag"); m.use_nodes=True; N=m.node_tree.nodes; t=N.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(out); m.node_tree.links.new(t.outputs[0],N["Principled BSDF"].inputs["Base Color"]); N["Principled BSDF"].inputs["Roughness"].default_value=.45
    o=poly(vs,fs,m,parent,smooth=True); ul=o.data.uv_layers.new()
    for l in o.data.loops:
        u,v=uv[l.vertex_index]; ul.data[l.index].uv=((u if l.vertex_index<(n+1)**2 else 1-u),v)
    return o

# ---------------- personaje: perro de bloques ----------------
class Perro:
    """Mira hacia -Y. Altura ~2.9. pose() cambia todo."""
    def __init__(s,fur='#dd9a55',ear='#8a5128',cream='#f7e3c6',shirt=None,pants=None,collar='#e23b35',hat=None):
        F=mat(fur,.75,.16,5);E=mat(ear,.75,.16,5);C=mat(cream,.75,.08,5);K=mat('#17110f',.25);Wt=mat('#ffffff',.3,emit=.25)
        S=mat(shirt,.8,.15,5) if shirt else F; P=mat(pants,.8,.15,5) if pants else F
        s.root=empty(); s.body=empty((0,0,1.0),s.root)
        box((1.15,.62,1.1),S,(0,0,.55),s.body,.1); 
        if not shirt: box((.62,.1,.8),C,(0,-.3,.5),s.body,.045)
        else: box((.4,.06,1.0),C,(0,-.31,.55),s.body,.02)
        box((.86,.72,.16),mat(collar,.45),(0,0,1.1),s.body,.06); ball(.12,mat('#ffcf3a',.25,metal=.7),(0,-.4,1.03),s.body,sub=2)
        s.tail=empty((0,.3,.2),s.body); box((.2,.75,.2),E,(0,.34,.0),s.tail,.08)
        s.head=empty((0,0,1.16),s.body)
        box((1.2,1.0,1.05),F,(0,0,.53),s.head,.17); box((.66,.36,.46),C,(0,-.58,.32),s.head,.13); box((.26,.16,.17),K,(0,-.79,.5),s.head,.07)
        s.ears=[]
        for x in(-1,1):
            e=empty((x*.6,.0,.95),s.head); box((.2,.5,.8),E,(x*.08,0,-.36),e,.09); s.ears.append((x,e))
        s.eyes=[];s.brows=[]
        for x in(-1,1):
            e=empty((x*.3,-.5,.66),s.head); ball(.125,K,(0,0,0),e,(1,.35,1.25)); ball(.042,Wt,(.035,-.045,.06),e,sub=2); ball(.022,Wt,(-.03,-.05,-.05),e,sub=1); s.eyes.append(e)
            b=empty((x*.3,-.52,.9),s.head); box((.27,.06,.07),mat('#5b3216'),(0,0,0),b,.025); s.brows.append((x,b))
        for x in(-1,1): ball(.09,mat('#f08d7a',.8),(x*.46,-.49,.42),s.head,(1,.2,.7),sub=2)
        s.mo=empty((0,-.765,.24),s.head); 
        for rad,co,y,z in((.2,'#5a1518',0,0),(.115,'#f0707a',-.012,-.075)):
            V=[(rad*cos(pi+pi*i/16),y-.012,z*.3+rad*1.0*sin(pi+pi*i/16)*(1 if z==0 else .85)) for i in range(17)]; V+=[(x,y+.03,q) for x,_,q in V]; s_=17
            s.len=poly(V,[tuple(range(17)),tuple(range(17,34))[::-1]]+[(i,i+17,i+18,i+1) for i in range(16)]+[(16,33,17,0)],mat(co),s.mo,(0,0,.06 if z==0 else z))
        s.mt=box((.3,.03,.045),mat('#fffdf5',.3),(0,-.005,.045),s.mo,.01)
        s.mg=empty((0,-.77,.22),s.head); box((.38,.05,.15),mat('#fffdf5',.3),(0,0,0),s.mg,.02)
        for x in(-.1,0,.1): box((.014,.06,.15),K,(x,0,0),s.mg,0)
        box((.38,.055,.014),K,(0,0,0),s.mg,0)
        s.ml=empty((0,-.765,.22),s.head); box((.26,.04,.045),K,(0,0,0),s.ml,.015)
        s.arms=[]
        for x in(-1,1):
            a=empty((x*.78,0,.95),s.body); box((.42,.5,.95),S,(0,0,-.35),a,.1); box((.4,.48,.28),C,(0,0,-.88),a,.1); s.arms.append((x,a))
        s.legs=[]
        for x in(-1,1):
            l=empty((x*.29,0,1.02),s.root); box((.52,.58,.8),P,(0,0,-.42),l,.09); box((.54,.7,.26),C,(0,-.05,-.88),l,.09); s.legs.append((x,l))
        if hat: cone(.62,.62,.08,mat(hat),(0,0,1.08),s.head,seg=24); cone(.42,.42,.6,mat(hat),(0,0,1.4),s.head,seg=24)
        s.pose()
    def pose(s,loc=(0,0,0),rz=0,armR=(0,0),armL=(0,0),leg=0,head=(0,0,0),lean=0,twist=0,face="happy",talk=0,t=0,blink=True,scale=1,squash=0,tail=1,legs=None):
        """arm=(adelante/arriba rad, abrir rad). armR es la derecha del perro (x<0)."""
        s.root.location=loc; s.root.rotation_euler=(0,0,rz); s.root.scale=(scale*(1+squash*.5),scale*(1+squash*.5),scale*(1-squash))
        br=.025*sin(t*5); s.body.scale=(1,1,1+br); s.body.rotation_euler=(lean,0,twist)
        s.head.rotation_euler=head
        for (x,a),(f,o) in zip(s.arms,(armR,armL)): a.rotation_euler=(-f,-x*o*cos(f),0)
        for x,l in s.legs: l.rotation_euler=((x*leg) if legs is None else legs,0,0)
        s.tail.rotation_euler=(.6,0,.6*sin(t*16)*tail)
        for x,e in s.ears: e.rotation_euler=(0,-x*(.18+.1*sin(t*6)+squash*1.5),0)
        bl=.12 if blink and (t%2.3)<.11 else 1; big=1.35 if face=="scared" else 1
        for e in s.eyes: e.scale=(big,1,bl*big*(.62 if face=="angry" else 1))
        for x,b in s.brows: b.rotation_euler=(0,x*{"angry":-.45,"sad":.45,"scared":.35}.get(face,.08),0); b.location.z=.9+{"angry":-.05,"scared":.1}.get(face,.02)
        op={"happy":1,"scared":1.15}.get(face,0)
        s.mo.scale=((1,1,.55+.5*talk) if face!='scared' else (.8,1,1.35)) if op else (0,0,0)
        sc=face=='scared'; s.mo.rotation_euler=(0,pi if sc else 0,0); s.mo.location.z=.1 if sc else .24; s.mt.scale=(0,0,0) if sc else (1,1,1); s.len.scale=s.mt.scale
        s.mg.scale=(1,1,1) if face=="angry" else (0,0,0); s.ml.scale=(1,1,1) if face=="sad" else (0,0,0)
        return s
    def hide(s): s.root.location=(0,0,-500)

class Caracol:
    def __init__(s):
        B=mat('#9ed36a',.45,.15,4);C=mat('#ff9d3c',.4,.2,3);K=mat('#15100f',.2); s.root=empty()
        tube([(0,1.5,.08),(0,.9,.2),(0,0,.28),(0,-.7,.32),(0,-1.05,.75),(0,-1.15,1.2)],[.06,.26,.36,.36,.33,.36],B,s.root)
        ball(.42,B,(0,-1.18,1.3),s.root)
        pts=[];r=[]
        for i in range(26):
            a=i*.55; q=1.0*(1-i/27); pts.append((0,.25+cos(a)*q*.72,1.2+sin(a)*q*.72)); r.append(.42*(1-i/30))
        tube(pts,r,C,s.root,sub=3); ball(.75,mat('#e0762a',.4,.2,3),(0,.25,1.2),s.root,(.45,1,1))
        s.st=[]
        for x in(-1,1):
            e=empty((x*.2,-1.2,1.6),s.root); cone(.07,.06,.6,B,(0,0,.25),e,seg=10,smooth=True); ball(.2,mat('#ffffff',.2),(0,0,.62),e); ball(.115,K,(0,-.13,.63),e); ball(.035,mat('#ffffff',.3,emit=.5),(.04,-.235,.69),e,sub=1); s.st.append((x,e))
        tube([(-.17,-1.54,1.27),(0,-1.6,1.18),(.17,-1.54,1.27)],[.025,.035,.025],K,s.root,seg=8)
    def pose(s,loc,rz=0,t=0,scale=1):
        k=.06*sin(t*7); s.root.location=loc; s.root.rotation_euler=(0,0,rz); s.root.scale=(scale,scale*(1+k),scale*(1-k))
        for x,e in s.st: e.rotation_euler=(.12*sin(t*5+x),x*.25+.1*sin(t*4),0)

class Dragon:
    """Mira hacia -Y. Alto ~7."""
    def __init__(s):
        B=mat('#6d56c9',.4,.3,1.5);L=mat('#39cdbd',.4,.2,1.5);H=mat('#ffd35a',.3,metal=.35);K=mat('#120d1c',.15);W=mat('#ffffff',.25)
        s.root=empty(); s.b=empty((0,0,0),s.root)
        tube([(0,6.5,.3),(0,5,.5),(0,3.3,1.3),(0,1.8,2.3),(0,.2,2.7),(0,-.8,3.3),(0,-1.2,4.2),(0,-1.4,5)],[.08,.4,.85,1.45,1.6,1.25,.85,.8],B,s.b,seg=20)
        tube([(0,1.6,1.4),(0,.1,1.75),(0,-1.25,2.6),(0,-1.65,3.6),(0,-1.75,4.6)],[.5,1.05,.95,.65,.5],L,s.b,seg=16)
        for i,(y,z) in enumerate([(4.8,.95),(3.6,1.95),(2.4,3.2),(1.2,4.05),(0,4.35),(-.25,5.0)]): cone(.34,0,.95,L,(0,y,z+.2),s.b,(-.35,0,0),seg=6)
        s.h=empty((0,-1.4,5.2),s.b); ball(1.15,B,(0,0,.35),s.h,(1.05,1,.92)); ball(.85,B,(0,-1.05,.1),s.h,(1,1.05,.62))
        for x in(-1,1):
            ball(.12,K,(x*.32,-1.85,.35),s.h,(1,.6,1),sub=2)
            tube([(x*.55,.3,1.1),(x*.85,.6,1.8),(x*.8,.4,2.5)],[.28,.18,.02],H,s.h,seg=10)
            ball(.34,W,(x*.52,-.72,.85),s.h,(.85,.6,1.1)); 
            cone(.3,0,.9,L,(x*1.25,.25,.5),s.h,(0,x*1.75,0),seg=5)
        s.pu=[ball(.2,K,(x*.53,-.94,.86),s.h,(.85,.45,1.2)) for x in(-1,1)]
        for x in(-1,1): ball(.06,mat('#ffffff',.3,emit=.6),(x*.53+.06,-1.04,.97),s.h,sub=2)
        s.lid=[ball(.38,B,(x*.52,-.72,.86),s.h,(.92,.68,1.1)) for x in(-1,1)]
        s.j=empty((0,-.3,-.2),s.h); ball(.72,B,(0,-.7,-.12),s.j,(1,1.05,.4)); ball(.55,mat('#d9445a',.5),(0,-.75,.05),s.j,(1,1.1,.25))
        for x in(-1,1):
            for y in(-1.25,-.8): cone(.09,0,.26,W,(x*(.42 if y<-1 else .66),y-.3,-.24),s.h,(pi,0,0),seg=8)
        s.w=[]
        for x in(-1,1):
            w=empty((x*.9,.6,3.6),s.b); P=[(0,0,0),(x*1.6,.2,2.6),(x*4.6,.6,3.4),(x*4.3,1.1,1.2),(x*3.3,1.2,.9),(x*2.9,1.4,-.5),(x*1.9,1.3,-.1),(x*1.0,1.3,-1.0)]
            q=poly(P,[(0,1,2),(0,2,3),(0,3,4),(0,4,5),(0,5,6),(0,6,7)],L,w); q.modifiers.new("s",'SOLIDIFY').thickness=.08
            tube([P[0],P[1],P[2]],[.22,.17,.05],B,w,seg=8); tube([P[1],(x*3,.7,1.9),P[3]],[.12,.09,.03],B,w,seg=8); tube([P[1],(x*2.3,.8,1.2),P[5]],[.12,.09,.03],B,w,seg=8); s.w.append((x,w))
        for x in(-1,1):
            tube([(x*1.0,1.3,2),(x*1.45,1.0,1.1),(x*1.35,1.0,.35)],[.85,.6,.5],B,s.b); ball(.6,B,(x*1.35,.65,.3),s.b,(1,1.3,.55))
            tube([(x*.95,-.7,2.7),(x*1.3,-1.1,1.6),(x*1.2,-1.2,.4)],[.55,.42,.4],B,s.b); ball(.5,B,(x*1.2,-1.5,.28),s.b,(1,1.25,.55))
            for k in(-1,0,1): cone(.1,0,.32,W,(x*1.2+k*.27,-2.12,.2),s.b,(pi/2,0,0),seg=8)
    def pose(s,loc=(0,0,0),rz=0,t=0,scale=1,flap=.3,head=(0,0,0),jaw=.1,sleep=False,pitch=0,bob=0,roll=0):
        s.root.location=(loc[0],loc[1],loc[2]+bob); s.root.rotation_euler=(pitch,roll,rz); s.root.scale=(scale,)*3
        k=.03*sin(t*(2 if sleep else 4)); s.b.scale=(1+k,1,1+k); s.h.rotation_euler=head; s.j.rotation_euler=(jaw,0,0)
        for x,w in s.w: w.rotation_euler=(0,-x*(flap),0)
        for l in s.lid: l.scale=(.95,.98,1.12) if sleep else (.001,)*3

def flat_animal(kind):
    """Animalitos sencillos para el campo. Miran a -Y."""
    r=empty(); K=mat('#17110f',.3)
    if kind=="oveja":
        W=mat('#fbf6ea',.9,.12,3); [ball(.55,W,(cos(a)*.4,sin(a)*.65,1.25+.2*sin(3*a)),r,sub=2) for a in [i*pi/4 for i in range(8)]]; ball(.75,W,(0,0,1.35),r)
        ball(.4,mat('#3a3230'),(0,-1.1,1.6),r,(.85,1,1.05)); ball(.35,W,(0,-.95,1.95),r,sub=2)
        for x in(-1,1): ball(.09,mat('#ffffff'),(x*.17,-1.44,1.72),r,sub=2); ball(.045,K,(x*.17,-1.52,1.72),r,sub=1); [cone(.11,.11,.9,mat('#3a3230'),(x*.38,y,.42),r,seg=10) for y in(-.5,.5)]
    if kind=="conejo":
        G=mat('#f1b7c4',.8,.1,3); ball(.65,G,(0,.2,.75),r,(1,1.2,1)); ball(.48,G,(0,-.5,1.4),r)
        for x in(-1,1): ball(.2,G,(x*.2,-.35,2.2),r,(.7,.5,2.6),rot=(0,x*.15,0)); ball(.08,K,(x*.2,-.93,1.5),r,sub=2); ball(.25,G,(x*.38,-.3,.2),r,(1,1.7,.7),sub=2)
        ball(.25,mat('#ffffff'),(0,1.0,.8),r,sub=2)
    if kind=="vaca":
        W=mat('#fff8ee',.7);B=mat('#5b4034',.7); box((1.4,2.4,1.3),W,(0,0,1.7),r,.3); box((1.46,.7,.8),B,(0,.3,1.95),r,.2); box((.9,.8,.9),W,(0,-1.5,2.3),r,.2); box((.8,.4,.45),mat('#f2a9a0'),(0,-1.95,2.05),r,.15)
        for x in(-1,1): ball(.1,K,(x*.25,-1.9,2.5),r,sub=2); cone(.12,0,.4,mat('#ffe9b0'),(x*.4,-1.4,2.9),r,seg=8); [box((.4,.4,1.2),W,(x*.45,y,.6),r,.1) for y in(-.8,.8)]
    return r

# ---------------- escenario completo ----------------
def world():
    s=bpy.context.scene; rnd=random.Random(5)
    grass=mat('#7ccf3a',.9,.22,.05); 
    poly([(-400,-400,-.06),(400,-400,-.06),(400,400,-.06),(-400,400,-.06)],[(0,1,2,3)],grass)
    # campo y tarima
    poly([(-15,0,0),(15,0,0),(15,190,0),(-15,190,0)],[(0,1,2,3)],mat('#8fe04a',.9,.16,.2,kind="check"))
    WL=mat('#ffffff',.7)
    for x in(-15,15): box((.35,190,.05),WL,(x,95,.02),bev=0)
    for y in range(0,190,10): box((30,.25,.05),WL,(0,y+.3,.02),bev=0)
    box((22,12,2.2),mat('#8f918c',.9,.45,1.1,kind="brick"),(0,-6,1.08),bev=.05)
    box((22.2,12.2,.14),mat('#bd7038',.55,.6,.5,kind="plank"),(0,-6,2.22),bev=.03)
    box((22.4,.35,.2),WL,(0,.0,2.25),bev=.05); box((22,.12,.02),WL,(0,-2.6,2.31),bev=0)
    for y,tx in((1.6,"1 m"),(30,"30 m"),(60,"60 m"),(100,"100 m")):
        x=2.6 if y<5 else 12; k=.42 if y<5 else 1.6
        cone(.06*k,.06*k,2.2*k,mat('#5a3822'),(x,y,1.1*k),seg=8); box((1.9*k,.12*k,1.1*k),mat('#e8f6ff',.5),(x,y,2.3*k),bev=.05); 
        text(tx,mat('#e23b35',.5),.75*k,(x,y+.1*k,2.3*k),(pi/2,0,pi)); text(tx,mat('#e23b35',.5),.75*k,(x,y-.1*k,2.3*k))
    # gradas
    for sx in(-1,1):
        for k in range(5): box((1.3,34,.5),mat(['#e2473f','#3f7ee0','#ffc93a','#42b86a','#e2473f'][k],.6),(sx*(17.5+k*1.3),24,.5+k*.75),bev=.05)
    # plaza
    bm=bmesh.new(); bmesh.ops.create_circle(bm,cap_ends=True,segments=48,radius=26); obj("plaza",tomesh(bm),mat('#a79c90',.85,.55,.75,kind="cobble"),(0,-38,.0))
    cone(3.2,3.2,.8,mat('#b9b2a6',.8,.3,2),(0,-40,.4),seg=28); cone(2.8,2.8,.1,mat('#4fc3f0',.1),(0,-40,.82),seg=28); cone(.35,.2,2.4,mat('#b9b2a6',.8,.3,2),(0,-40,1.5),seg=12)
    # casas
    wall=['#fbeecb','#f6d9a8','#cfe6d8','#f7c9b4','#c9d6f0','#fff4e0']; roof=['#c8452f','#a93a2c','#d8643a','#8f3a4a']
    HM=[house_mesh(7,6,[4.2,7,9.8][i%3],wall[i%6],roof[i%4]) for i in range(8)]
    for i in range(22):
        a=pi*1.0+pi*1.0*i/21; R=33+ (i%2)*2.5; x,y=cos(a)*R,-38+sin(a)*R
        obj("casa",HM[i%8],None,(x,y,0),(0,0,math.atan2(-38-y,-x)+pi/2))
    for i in range(70):
        a=pi*.98+pi*1.04*rnd.random(); R=46+rnd.random()*40; x,y=cos(a)*R,-38+sin(a)*R
        obj("casa",HM[rnd.randrange(8)],None,(x,y,0) if not(-92<x<-30 and y>-48) else (0,-300,-90),(0,0,math.atan2(-38-y,-x)+pi/2+rnd.uniform(-.3,.3)))
    # torre reloj
    T=mat('#f3e6cc',.8,.1,1); box((5,5,17),T,(-9,-74,8.5),bev=.1); box((5.8,5.8,.6),mat('#ffffff'),(-9,-74,17),bev=.1); cone(3.9,.05,7,mat('#35bfb0',.45),(-9,-74,20.7),seg=8)
    c=empty((-9,-71.45,14)); cone(1.7,1.7,.15,mat('#ffffff',emit=.1),(0,0,0),c,(pi/2,0,0),seg=32); box((.18,.1,1.3),mat('#222222'),(0,.13,.5),c,0); box((.9,.1,.18),mat('#222222'),(-.35,.13,0),c,0)
    # casa de Pata (aislada en el lado oeste)
    obj("casaPata",house_mesh(8,6,4.4,'#e6f0c8','#d8542f'),None,(-60,20,0)); 
    # árboles
    TM=[tree_mesh(i,g) for i,g in enumerate(['#6fcf2f','#55b83a','#8bdc3a'])]; PM=[pine_mesh(g) for g in('#2f9a4a','#257f45')]
    for i in range(26):
        a=2*pi*i/26; x,y=cos(a)*24.5,-38+sin(a)*24.5
        if abs(x)<12 and y>-20: continue
        obj("arbol",TM[i%3],None,(x,y,0),(0,0,i),(.8+.25*rnd.random(),)*3)
    for i in range(1500):
        sx=rnd.choice((-1,1)); d=rnd.random()**1.5; x=sx*(27+d*110); y=rnd.uniform(-8,210)
        if -90<x<-30 and -45<y<42: continue
        k=(1+.7*rnd.random())*(1+.4*d); obj("bosque",rnd.choice(PM) if rnd.random()<.55 else rnd.choice(TM),None,(x,y,0),(0,0,rnd.random()*6),(k,)*3)
    for i in range(110):
        x=rnd.uniform(-60,60); y=rnd.uniform(196,235); k=1.2+rnd.random(); obj("bosque",rnd.choice(PM+TM),None,(x,y,0),(0,0,rnd.random()*6),(k,)*3)
    for x,y,k in((-69,16,1.5),(-51,28,1.8),(-70,29,2),(-50,22,1.1),(-64,33,2)): obj("arbol",TM[1],None,(x,y,0),scale=(k,)*3)
    for i in range(160):
        a=pi+pi*rnd.random(); R=92+rnd.random()*55; obj("bosque",rnd.choice(PM+TM),None,(cos(a)*R,-38+sin(a)*R,0),scale=(1.3+rnd.random(),)*3)
    # valla de casa Pata
    for i in range(14): box((.5,.12,1.1),WL,(-69+i*1.35,34 if False else 27.5,.55),bev=.05)
    # montañas
    mountains(215,330,150,3.1,mountain_mat(),0,2*pi,na=420,nr=34)
    # barra de dominadas (plaza)
    B=mat('#3f78c8',.4); s_b=empty((9,-34,0))
    for px in(0,-9,9):
        for x in(-1.7,1.7): cone(.12,.12,4.3,B,(px+x,0 if px==0 else 5,2.15),s_b,seg=12,smooth=True); box((.7,.7,.25),mat('#777777'),(px+x,0 if px==0 else 5,.12),s_b)
        cone(.08,.08,3.5,mat('#334155',.4),(px,0 if px==0 else 5,4.15),s_b,(0,pi/2,0),seg=12,smooth=True)

def sky(mode):
    s=bpy.context.scene; w=bpy.data.worlds.new("w"); s.world=w; w.use_nodes=True; N=w.node_tree.nodes;L=w.node_tree.links; bg=N["Background"]
    tc=N.new("ShaderNodeTexCoord");sp=N.new("ShaderNodeSeparateXYZ");r=N.new("ShaderNodeValToRGB"); L.new(tc.outputs["Generated"],sp.inputs[0]);L.new(sp.outputs[2],r.inputs[0]);L.new(r.outputs[0],bg.inputs[0])
    e=r.color_ramp.elements; cols={"dia":('#c9e9ff','#3f8fe0',1.0),"tarde":('#ffb08a','#6a4f9c',.75),"noche":('#3a5aa8','#0b1238',.55)}[mode]
    e[0].color=lin(cols[0]);e[1].color=lin(cols[1]);e[1].position=.5; bg.inputs[1].default_value=cols[2]
    d=bpy.data.lights.new("sol",'SUN'); d.energy={"dia":4.2,"tarde":2.6,"noche":1.1}[mode]; d.color={"dia":(1,.94,.82),"tarde":(1,.6,.38),"noche":(.6,.72,1)}[mode]; d.angle=.03
    o=obj("sol",d)
    return o
