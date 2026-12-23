// npm run build && node portadas.js carpeta_salida [es]   -> portada-{vito,rico,hugo}.png (1080x1920; lo importante cabe en el recorte 3:4 del perfil)
const {chromium}=require('playwright'),fs=require('fs'),out=process.argv[2];fs.mkdirSync(out,{recursive:true});
const P={vito:['HE WIPED OUT','YOUR *FAMILY*','VITO','THE HUSTLER'],rico:['HE TOOK YOUR',"*MOTHER'S LIFE*",'RICO','THE PICKPOCKET'],hugo:['HE BURIED YOUR','*BROTHER ALIVE*','HUGO','THE LANDLORD']};
if(process.argv[3]=='es')Object.assign(P,{vito:['HA BORRADO','A TU *FAMILIA*','VITO','EL TRILERO'],rico:['LE HA QUITADO LA VIDA','*A TU MADRE*','RICO','EL CARTERISTA'],hugo:['HA ENTERRADO VIVO','*A TU HERMANO*','HUGO','EL CASERO']});const suf=process.argv[3]=='es'?'-es':'';
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
await Promise.all(Object.entries(P).map(async([k,[a,c,n,r]])=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.setDefaultTimeout(120000);p.on('pageerror',e=>console.log(k,e.message));await p.goto('file://'+__dirname+'/'+k+'.html');
await p.evaluate(([a,c,n,r])=>{setTL({dur:9,lineas:[0,1].map(i=>({t:i*4,fin:i*4+3,en:[[i*4,''],[i*4+1,''],[i*4+2,'']]}))});render(-1);
const h=document.createElement('div');h.style.cssText='position:absolute;inset:0;z-index:9;text-align:center;font-family:Inter;color:#fff;white-space:nowrap';
const L=(t,y,max,col)=>{const d=document.createElement('div');d.innerHTML=t.replace(/\*(.+?)\*/g,'<b style="color:#ffcf3f;font-weight:900">$1</b>');d.style.cssText=`position:absolute;left:50%;top:${y}px;transform:translateX(-50%) rotate(-3deg);font-weight:900;letter-spacing:-4px;line-height:1;-webkit-text-stroke:30px #17131c;paint-order:stroke fill;font-size:100px`;h.append(d);document.body.append(h);d.style.fontSize=Math.min(max,100*900/d.offsetWidth)+'px'};
L(a,290,130);L(c,415,190);
const g=document.createElement('div');g.innerHTML=`<span style="background:#ffcf3f;color:#17131c;padding:14px 30px">${n}</span><span style="background:#17131c;padding:14px 30px">${r}</span>`;g.style.cssText='position:absolute;left:60px;top:1525px;transform:rotate(-3deg);display:flex;font-weight:900;font-size:58px;letter-spacing:-1px;line-height:1.1;border:8px solid #17131c';h.append(g)},[a,c,n,r]);
await p.screenshot({path:`${out}/portada-${k}${suf}.png`});}));await b.close()})();
