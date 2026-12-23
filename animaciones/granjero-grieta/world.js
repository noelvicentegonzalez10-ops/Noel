// Mundo 3D: roca, suelo y aldea con texturas "pintadas" y bordes de tinta
import * as THREE from 'three';
export const C = new THREE.Vector3(0.90, 1.30, -0.12);            // punto de la grieta que recibe el agua
const N0 = new THREE.Vector3(-0.50, 0.03, 0.865).normalize();
const lib = `
precision highp float;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec2 h2(vec2 p){float n=h1(p);return vec2(n,h1(p+n+7.1));}
float h3(vec3 p){p=fract(p*vec3(.1031,.1030,.0973)*7.13);p+=dot(p,p.yxz+33.33);return fract((p.x+p.y)*p.z);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),
 mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*vn(p);p=p*2.03+11.7;a*=.5;}return s;}
// pincelada: manchas con borde semi-duro
float blot(vec3 p,float t,float w){return smoothstep(t-w,t+w,fbm(p));}
vec3 brush(vec3 c,vec3 p){float a=blot(p*2.2,.5,.05)-.5,b=blot(p*vec3(6.,2.4,6.)+3.,.52,.06)-.5,d=vn(p*vec3(60.,14.,60.))-.5;
 return c*(1.+.13*a+.09*b+.07*d);}
const vec3 INK=vec3(.075,.085,.085);
varying vec3 vP;varying vec3 vW;varying vec2 vUv;varying vec3 vN;
vec3 fog(vec3 c){float d=smoothstep(3.2,15.,-vW.z+1.5);return mix(c,vec3(.55,.77,.76),d*.72);}
`;
const vert = `varying vec3 vP;varying vec3 vW;varying vec2 vUv;varying vec3 vN;
void main(){vP=position;vUv=uv;vN=normalize(mat3(modelMatrix)*normal);vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`;
const mat = (frag, uniforms = {}, o = {}) => new THREE.ShaderMaterial({ vertexShader: vert, fragmentShader: lib + frag, uniforms, ...o });
const inkMat = new THREE.ShaderMaterial({ side: THREE.BackSide, vertexShader: vert, fragmentShader: lib + `void main(){gl_FragColor=vec4(fog(INK),1.);}` });
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

/* ---------- ROCA ---------- */
const NP = 34, planes = [];
export const wet = { value: 0 }, time = { value: 0 };
const T = new THREE.Vector3().crossVectors(new THREE.Vector3(0, 1, 0), N0).normalize();
const CEN = C.clone().addScaledVector(N0, -1.6).add(new THREE.Vector3(0.52, 0.15, 0));
{
  planes.push(new THREE.Vector4(N0.x, N0.y, N0.z, N0.dot(C.clone().sub(CEN))));
  const ga = Math.PI * (3 - Math.sqrt(5));
  for (let i = 1; i < NP; i++) {
    const y = 1 - (i - .5) / (NP - 1) * 2, r = Math.sqrt(1 - y * y), a = i * ga + rnd() * .5;
    const n = new THREE.Vector3(Math.cos(a) * r, y + rnd() * .2 - .1, Math.sin(a) * r).normalize();
    const d0 = n.dot(N0);
    let d = 1.66 + rnd() * .28; if (d0 > .93) d += .3; else if (d0 > .6) d -= .02; if (n.y < -.12 && d0 > -.3) d += 1.2; // la cara de la grieta domina
    planes.push(new THREE.Vector4(n.x, n.y, n.z, d));
  }
}
// contornos izquierdo / derecho de la grieta: altura relativa, izq, der
const K = [[1.75, .02, .022], [1.35, -.035, -.012], [1.12, .0, .05], [.86, -.055, .015], [.70, -.03, .075], [.46, -.095, .10], [.30, -.105, .055], [.12, -.075, .085], [-.06, -.06, .10],
[-.26, -.02, .115], [-.42, -.045, .06], [-.62, .0, .085], [-.82, -.02, .03], [-1.05, .025, .05], [-1.35, .0, .004]];
function rock() {
  const g = new THREE.IcosahedronGeometry(1, 70), p = g.attributes.position, v = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i).normalize(); let r = 9;
    for (const q of planes) { const k = v.x * q.x + v.y * q.y + v.z * q.z; if (k > .05) r = Math.min(r, q.w / k); }
    v.multiplyScalar(r); p.setXYZ(i, v.x, v.y, v.z);
  }
  g.computeVertexNormals();
  const m = new THREE.Mesh(g, mat(`
uniform vec4 pl[${NP}];uniform vec3 K[${K.length}];uniform vec3 uC,uT,uN;uniform float wet,time;
void main(){
 vec3 p=vP; float e1=9.,e2=9.;vec3 n1=vec3(0),n2=vec3(0);float id=0.;
 for(int i=0;i<${NP};i++){float w=(vn(p*3.1+float(i)*5.)-.5)*.07+(vn(p*13.+float(i)*3.)-.5)*.022;
  float d=pl[i].w-dot(pl[i].xyz,p)+w; if(d<e1){e2=e1;n2=n1;e1=d;n1=pl[i].xyz;id=float(i);}else if(d<e2){e2=d;n2=pl[i].xyz;}}
 float ed=(e2-e1)/max(length(n1-n2),.15);
 vec3 L=normalize(vec3(-.45,.75,.6)); float li=dot(n1,L);
 // foco de luz teal sobre la grieta
 vec3 q=vW-uC; float pool=1.-smoothstep(.25,1.55,length(q*vec3(1.,.72,1.)+vec3(.12,-.12,0.))+(fbm(p*2.6)-.5)*.75);
 pool=mix(pool,floor(pool*4.+.5)/4.,.55);
 vec3 dk=vec3(.085,.205,.225),md=vec3(.225,.415,.415),hi=vec3(.69,.93,.86);
 vec3 c=mix(dk,md,clamp(.42+.62*li+(h1(vec2(id,3.))-.5)*.3,0.,1.));
 c=mix(c,hi,pool*clamp(.35+.75*li,0.,1.));
 c=mix(c,vec3(.60,.72,.80),blot(p*1.3+20.,.57,.03)*.35*pool);
 {vec2 a=vec2(dot(p,uT)+p.z*.4,p.y)*1.15;a+=(vec2(vn(p*2.),vn(p*2.+9.))-.5)*.6;vec2 n=floor(a),f=fract(a);float m1=8.,m2=8.;vec2 bi=vec2(0);for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec2 g=vec2(i,j);vec2 r=g+h2(n+g+3.)-f;float d=length(r);if(d<m1){m2=m1;m1=d;bi=n+g;}else if(d<m2)m2=d;}
  c*=.80+.42*h1(bi+1.7);float vis=blot(p*1.7+6.,.47,.03);float e=m2-m1;c=mix(c,c*1.3+.03,smoothstep(.09,.05,e)*vis*.6);c=mix(c,INK*1.6,smoothstep(.030,.014,e+(vn(p*16.)-.5)*.03)*vis*.85);}
 c=mix(c,vec3(dot(c,vec3(.33))),.22);
 c=brush(c,p);
 float wash=blot(p*vec3(3.,1.1,3.)+vec3(0.,0.,9.),.56,.02); c=mix(c,c*vec3(.70,.86,.86),wash*.55);
 // motas y rayitas de tinta
 vec2 uv=vec2(dot(p,uT)+p.z*.3,p.y); vec2 gi=floor(uv*17.);vec2 gf=fract(uv*17.)-.5;vec2 r=h2(gi);
 float an=r.x*6.28; gf-=(r-.5)*.6; gf=mat2(cos(an),-sin(an),sin(an),cos(an))*gf;
 float sp=step(.72,h1(gi+9.))*smoothstep(.05,.02,length(gf*vec2(.28+r.y*.5,1.))); c=mix(c,c*.42,sp*.85);
 // filo iluminado + tinta en aristas
 float wob=.35+1.3*vn(p*7.);
 c=mix(c,mix(c,vec3(.86,1.,.94),.55),smoothstep(.034,.012,ed)*step(.001,li)*step(dot(n1,L)-dot(n2,L),.25)*(.25+.75*pool)*blot(p*4.,.42,.05));
 c=mix(c,INK*vec3(.8,1.1,1.15),smoothstep(.0125*wob+.003,.0125*wob-.002,ed));
 // nieve seca en la parte alta
 float sn=smoothstep(.72,.76,n1.y+(fbm(p*3.)-.5)*1.1); c=mix(c,mix(vec3(.62,.79,.82),vec3(.90,.97,.96),clamp(li,0.,1.)),sn*.92);
 // GRIETA
 float u=dot(q,uT),v=q.y; float jag=(vn(vec3(u*0.,v*26.,2.))-.5)*.016+(vn(vec3(v*70.,1.,2.))-.5)*.006;
 if(dot(q,uN)>-.55){
  float Lx=9.,Rx=-9.,seg=0.;
  for(int i=0;i<${K.length - 1};i++){ if(v<=K[i].x&&v>K[i+1].x){float t=(K[i].x-v)/(K[i].x-K[i+1].x);Lx=mix(K[i].y,K[i+1].y,t);Rx=mix(K[i].z,K[i+1].z,t);seg=float(i);} }
  Lx+=jag;Rx-=jag*.8;
  // mancha mojada
  if(wet>0.){float w=(.035+.022*wet)*(1.+.8*(fbm(vec3(u*9.,v*3.,4.))-.5)); float len=.22+.30*wet; float mid=.5*(max(Lx,-.2)+min(Rx,.2));
   float dx=max(max(Lx-u,u-Rx),0.); float wm=smoothstep(w,w*.82,dx+max(0.,v+.03)*1.1+max(0.,-v-len)*.7)*step(.001,wet)*step(Lx,8.);
   c=mix(c,c*vec3(.40,.60,.68),wm*.72*min(wet*2.,1.));
   float gl=wm*smoothstep(.70,.74,vn(vec3(u*70.,v*7.+time*.6,1.))); c=mix(c,vec3(.75,.97,1.),gl*.38*min(wet,1.)); }
  float o=.011*(.6+.9*vn(vec3(v*9.,3.,u*4.)));
  if(u>Lx-o&&u<Rx+o){c=INK*vec3(.5,.7,.75);}
  if(u>Lx+.002&&u<Rx-.002){
   vec3 V=normalize(cameraPosition-vW); float par=dot(V,uT)*.05; float wd=Rx-Lx;
   float f=(u-Lx)/wd; float bend=.52+.22*sin(seg*2.4)+par*2.+abs(fract(v*3.1)-.5)*.34;
   float top=smoothstep(-.5,.75,v);
   c=mix(vec3(.018,.028,.032),vec3(.075,.105,.11),top*step(f,bend));
   c=mix(c,c*1.75+.012,step(f,bend)*step(.5,h1(vec2(seg,4.)))*top);
   if(wet>0.){float st=smoothstep(1.,.75,abs(u-mix(Lx,Rx,.42)-.006*sin(v*13.)-.004*sin(v*31.))/(.0035+.0075*vn(vec3(v*9.+time*5.,1.,3.))))*step(v,.03)*step(-.12-wet*.42,v); c=mix(c,mix(vec3(.30,.68,.80),vec3(.82,.98,1.),step(.62,vn(vec3(u*90.,v*14.+time*7.,1.)))),st*.9*min(1.,wet*3.));}
  }
  // borde claro del labio derecho
  float lip=smoothstep(.012,.004,abs(u-Rx-o-.010))*step(Rx,2.)*blot(vec3(u,v*5.,1.),.45,.05); c=mix(c,vec3(.88,1.,.95),lip*.6*step(-8.,Rx));
  // grietas finas secundarias
  for(int k=0;k<4;k++){float fk=float(k);float sg=mod(fk,2.)*2.-1.;float y0=.72-.42*fk;float x=sg>0.?u:-u;float xs=x-.05;float ln=.24+.09*fk;
   float y=y0+xs*(.55-.5*fk*.4)*1.+(vn(vec3(xs*22.,fk,1.))-.5)*.07; float th=.0062*(1.-xs/ln);
   if(xs>0.&&xs<ln&&!(u>Lx&&u<Rx))c=mix(c,INK,smoothstep(th+.002,th,abs(v-y)));}
 }
 // oclusion junto al suelo
 c*=mix(.42,1.,smoothstep(-.05,.65,vW.y+(fbm(p*3.)-.5)*.25));
 gl_FragColor=vec4(fog(c),1.);}`, {
    pl: { value: planes }, K: { value: K.map(k => new THREE.Vector3(...k)) }, uC: { value: C }, uT: { value: T }, uN: { value: N0 }, wet, time
  }));
  m.position.copy(CEN);
  const o = new THREE.Mesh(g, inkMat); o.position.copy(CEN); o.scale.setScalar(1.011);
  return [m, o];
}

/* ---------- SUELO ---------- */
const ground = () => {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(60, 40), mat(`
void main(){vec2 x=vW.xz*2.1; x+=(vec2(vn(vec3(x*1.3,1.)),vn(vec3(x*1.3,5.)))-.5)*.55; vec2 n=floor(x),f=fract(x),mg,mr;float md=8.;
 for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec2 g=vec2(i,j),r=g+h2(n+g)-f;float d=dot(r,r);if(d<md){md=d;mr=r;mg=g;}}
 md=8.;for(int j=-2;j<=2;j++)for(int i=-2;i<=2;i++){vec2 g=mg+vec2(i,j),r=g+h2(n+g)-f;if(dot(mr-r,mr-r)>.00001)md=min(md,dot(.5*(mr+r),normalize(r-mr)));}
 vec3 p=vec3(vW.x,vW.z*1.,0.)*1.4; float id=h1(n+mg);
 vec3 c=mix(vec3(.225,.300,.290),vec3(.40,.43,.375),id*.6+.4*blot(p*1.2,.5,.08)); c=brush(c,p*1.6);
 c=mix(c,c*1.25+.02,smoothstep(.13,.07,md)*step(mr.y,0.)*.7);
 c=mix(c,vec3(.10,.105,.10),smoothstep(.045,.030,md+(vn(vec3(x*7.,2.))-.5)*.03));
 float s=blot(p*.9+4.,.515,.012); c=mix(c,brush(vec3(.68,.86,.87),p),s*.88); c=mix(c,vec3(.33,.50,.54),(blot(p*.9+4.,.500,.008)-s)*.8);
 float lp=1.-smoothstep(.3,2.4,length(vW.xz-vec2(.3,.3))); c*=.72+.65*lp;
 float sh=smoothstep(1.,.55,length((vW.xz-vec2(.10,.0))*vec2(2.3,6.5))); c*=1.-.5*sh;
 float rs=smoothstep(2.5,1.75,length(vW.xz-vec2(${CEN.x.toFixed(2)},${CEN.z.toFixed(2)}))); c*=1.-.45*rs;
 gl_FragColor=vec4(fog(c),1.);}`)); m.rotation.x = -Math.PI / 2; m.position.z = -14; return [m];
};

/* ---------- CASAS ---------- */
const wallM = (w, h, base) => mat(`uniform vec2 S;uniform vec3 B;
void main(){vec2 s=vUv*S;vec3 p=vec3(s*1.6,vN.x*3.+B.x*9.);vec2 b=s/vec2(.30,.135);b.y+=(vn(vec3(s*5.,2.))-.5)*.25;float row=floor(b.y);b.x+=.5*mod(row,2.)+(h1(vec2(row,2.))-.5)*.2;
 vec2 f=fract(b);vec2 id=vec2(floor(b.x),row);float m=min(min(f.x,1.-f.x)*.30,min(f.y,1.-f.y)*.135)+(vn(vec3(s*30.,1.))-.5)*.01;
 float show=blot(p*1.1+B*20.,.47,.02);
 vec3 c=B*(.93+.25*blot(p,.5,.05)); vec3 bc=B*vec3(.86,.72,.66)*(.8+.45*h1(id)); bc=mix(bc,INK*1.3,smoothstep(.013,.007,m)); c=mix(c,bc,show);
 c=brush(c,p*1.3); float li=.52+.6*max(0.,dot(vN,normalize(vec3(.35,.4,.8)))); c*=li*mix(.55,1.05,smoothstep(0.,.7,s.y));
 c*=mix(.55,1.,smoothstep(0.,.28,(1.-vUv.y)*S.y));
 float ed=min(min(s.x,S.x-s.x),min(s.y,S.y-s.y))+(vn(vec3(s*6.,3.))-.5)*.02; c=mix(INK,c,smoothstep(.010,.022,ed));
 gl_FragColor=vec4(fog(c),1.);}`, { S: { value: new THREE.Vector2(w, h) }, B: { value: new THREE.Vector3(...base) } });
const thatch = mat(`
void main(){float a=vUv.x*46.;float y=vUv.y; float st=vn(vec3(a*3.,y*5.,1.)),ln=fract(a+vn(vec3(a*.5,y*3.,4.))*1.2);
 float tier=fract(y*4.+(vn(vec3(a*1.2,2.,1.))-.5)*.35);
 vec3 c=mix(vec3(.40,.31,.17),vec3(.80,.66,.36),st*.8+.25*tier); c*=mix(.5,1.,smoothstep(.0,.20,tier)); c=mix(INK*1.6,c,smoothstep(.02,.12,ln)*.6+.4);
 c*=.55+.55*clamp(dot(vN,normalize(vec3(-.4,.6,.7))),0.,1.);
 float s=smoothstep(.02,-.02,.50-y+(fbm(vec3(vUv.x*14.,y*4.,2.))-.5)*.75); vec3 sc=mix(vec3(.55,.73,.78),vec3(.93,.98,.97),clamp(dot(vN,normalize(vec3(-.5,.5,.7))),0.,1.)); c=mix(c,INK,s*0.);c=mix(c,sc,s);
 gl_FragColor=vec4(fog(c),1.);}`, {}, { side: THREE.DoubleSide });
const flat = (r, g, b, glow = 0) => mat(`void main(){vec3 c=brush(vec3(${r},${g},${b}),vP*3.);c=mix(c,vec3(1.,.72,.30),${glow.toFixed(2)}*(1.-length(vUv-.5)));gl_FragColor=vec4(fog(c),1.);}`);
const withInk = (mesh, t = .018) => { const s = new THREE.Vector3(); mesh.geometry.computeBoundingBox(); mesh.geometry.boundingBox.getSize(s); const o = new THREE.Mesh(mesh.geometry, inkMat); o.scale.set(1 + 2 * t / s.x, 1 + 2 * t / s.y, 1 + 2 * t / Math.max(s.z, .02)); mesh.add(o); return mesh; };
function hut(x, z, w, h, ry, base, roofH = .9) {
  const g = new THREE.Group(), d = w * .9;
  const b = withInk(new THREE.Mesh(new THREE.BoxGeometry(w, h, d), wallM(w, h, base))); b.position.y = h / 2; g.add(b);
  const r = withInk(new THREE.Mesh(new THREE.ConeGeometry(w * .92, roofH, 9, 1, true), thatch), .02); r.position.y = h + roofH / 2 - .10; r.rotation.y = .3; g.add(r);
  const dr = withInk(new THREE.Mesh(new THREE.BoxGeometry(w * .26, h * .62, .06), flat('.20', '.13', '.085')), .022); dr.position.set(-w * .2, h * .31, d / 2); g.add(dr);
  const wi = withInk(new THREE.Mesh(new THREE.BoxGeometry(w * .2, w * .2, .06), flat('.85', '.38', '.12', .9)), .028); wi.position.set(w * .24, h * .58, d / 2); g.add(wi);
  for (const s of [0, 1]) { const bar = new THREE.Mesh(new THREE.BoxGeometry(s ? .02 : w * .2, s ? w * .2 : .02, .08), flat('.13', '.09', '.07')); bar.position.copy(wi.position); g.add(bar); }
  g.position.set(x, 0, z); g.rotation.y = ry; return g;
}
/* ---------- ARBOL SECO / VALLA ---------- */
const bark = mat(`void main(){vec3 c=brush(mix(vec3(.16,.13,.115),vec3(.42,.38,.33),smoothstep(-.2,.9,dot(vN,normalize(vec3(-.6,.5,.5))))),vW*4.);gl_FragColor=vec4(fog(c),1.);}`);
function limb(g, a, b, r0, r1) {
  const d = b.clone().sub(a), L = d.length(), q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize());
  for (const [m, e] of [[bark, 0], [inkMat, .013]]) { const c = new THREE.Mesh(new THREE.CylinderGeometry(r1 + e * (r1 > .003 ? 1 : .3), r0 + e, L + e, 8), m); c.position.copy(a).add(b).multiplyScalar(.5); c.quaternion.copy(q); g.add(c); }
}
function tree(x, z, s, sd) {
  seed = sd; const g = new THREE.Group();
  const grow = (p, dir, L, r, n) => { const e = p.clone().addScaledVector(dir, L); limb(g, p, e, r, n ? r * .72 : .002); if (n)
    for (let i = 0; i < (n > 3 ? 2 : 2 + (rnd() > .6)); i++) grow(e, dir.clone().add(new THREE.Vector3((rnd() - .5) * 2.5, rnd() * .25, (rnd() - .5) * .8)).normalize(), L * (.66 + rnd() * .2), r * .70, n - 1); };
  grow(new THREE.Vector3(), new THREE.Vector3(.08, 1, 0).normalize(), .95, .075, 6); g.position.set(x, 0, z); g.scale.setScalar(s); return g;
}
/* ---------- CIELO Y COLINAS ---------- */
const sky = () => { const m = new THREE.Mesh(new THREE.PlaneGeometry(70, 40), mat(`
void main(){vec2 s=vW.xy;float y=clamp((s.y-1.)/11.,0.,1.);vec3 c=mix(vec3(.80,.93,.87),vec3(.19,.43,.48),pow(y,.75));
 float cl=blot(vec3(s.x*.13,s.y*.42,2.),.52,.025),c2=blot(vec3(s.x*.16+.12,s.y*.5+.25,2.),.58,.02);c=mix(c,mix(c,vec3(.80,.94,.92),.5),cl);c=mix(c,vec3(.90,.98,.94),c2*.5);
 c*=1.+.06*(vn(vec3(s*vec2(2.,9.),1.))-.5);gl_FragColor=vec4(c,1.);}`)); m.position.set(0, 8, -24); return m; };
const hills = (z, a, col, sd) => { const sh = new THREE.Shape(); sh.moveTo(-25, -1); for (let x = -25; x <= 25; x += .5) sh.lineTo(x, a + Math.sin(x * .33 + sd) * .7 + Math.sin(x * .9 + sd * 2) * .28 + rnd() * .10); sh.lineTo(25, -1);
  const g = new THREE.ShapeGeometry(sh); const m = new THREE.Mesh(g, mat(`void main(){vec3 c=brush(vec3(${col}),vP*vec3(.5,1.3,1.));gl_FragColor=vec4(c,1.);}`)); m.position.z = z;
  const o = new THREE.Mesh(g, flat('.20', '.33', '.35')); o.position.set(0, .07, z - .05); return [m, o]; };

export function build() {
  const s = new THREE.Scene(), add = a => [].concat(a).forEach(o => s.add(o));
  add(sky()); add(hills(-20, 3.0, '.50,.72,.73', 1)); add(hills(-15, 1.7, '.39,.60,.61', 4)); add(ground()); add(rock());
  add(hut(-1.75, -2.9, 1.9, 1.35, .42, [.80, .47, .30], 1.05)); add(hut(-.75, -6.6, 1.9, 1.3, .15, [.72, .56, .40], 1.1)); add(hut(-3.6, -8, 2.2, 1.5, .5, [.70, .45, .32], 1.2)); add(hut(1.0, -10.5, 2.2, 1.4, -.2, [.66, .52, .40], 1.2));
  add(tree(-.42, -4.6, 1.02, 41)); add(tree(-2.6, -5.6, 1.3, 77));
  const f = new THREE.Group(), v = (x, y, z) => new THREE.Vector3(x, y, z); for (let i = 0; i < 5; i++) limb(f, v(-1.5 + i * .42, -.05, -1.75 - i * .12), v(-1.48 + i * .42 + (i % 2) * .05, .52 + (i % 3) * .05, -1.75 - i * .12), .034, .028);
  limb(f, v(-1.7, .36, -1.68), v(.35, .40, -2.2), .022, .02); limb(f, v(-1.7, .20, -1.68), v(.35, .17, -2.2), .02, .022); add(f);
  return s;
}
