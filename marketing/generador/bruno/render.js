// node render.js tl.json carpeta_frames [t1,t2,... para capturas de prueba]
const {chromium}=require('playwright'),fs=require('fs');const [,,tl,out,ts]=process.argv;const TLd=JSON.parse(fs.readFileSync(tl));fs.mkdirSync(out,{recursive:true});
const n=Math.round(TLd.dur*30),jobs=ts?ts.split(',').map((t,i)=>[+t,i]):[...Array(n)].map((_,i)=>[i/30,i]);
(async()=>{const b=await chromium.launch();await Promise.all([0,1,2,3].map(async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+__dirname+'/escena.html');await p.evaluate(d=>{TL=d},TLd);
for(let j;j=jobs.shift();){await p.evaluate(t=>render(t),j[0]);await p.screenshot({path:`${out}/${String(j[1]).padStart(5,'0')}.jpg`,type:'jpeg',quality:93})}}));await b.close()})();
