// Uso: node historia.js 10-pimienta [--muestra carpeta]   -> videos/sin-audio/ID.mp4, y guion con tiempos (portada: portada.js)
const {chromium}=require('playwright'),{spawn,execFileSync}=require('child_process'),fs=require('fs'),os=require('os'),path=require('path');
const D=__dirname,id=process.argv[2],mu=process.argv[4],FPS=30,N=mu?1:4;
(async()=>{const br=await Promise.all([...Array(N)].map(()=>chromium.launch()));
 const abre=async b=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{throw e});await p.goto('file://'+D+'/motor.html');await p.addScriptTag({path:`${D}/historias/${id}.js`});await p.evaluate(async()=>{await document.fonts.load('900 50px Rubik');carga()});return p};
 const ps=await Promise.all(br.map(abre)),tot=await ps[0].evaluate(()=>total()),g=await ps[0].evaluate(()=>guion());
 console.log('duración',tot.toFixed(1));
 if(mu){const fin=await ps[0].evaluate(()=>ES.map(e=>e.ini+e.dur-.15));let k=0;for(const t of [0,...fin]){await ps[0].evaluate(t=>pinta(t),t);await ps[0].screenshot({path:`${mu}/h_${String(k++).padStart(2,'0')}.png`})}}
 else{fs.writeFileSync(`${D}/historias/${id}-guion.txt`,g.map(([t,v])=>`${String(Math.floor(t/60))}:${String(Math.floor(t%60)).padStart(2,'0')}  ${v}`).join('\n')+'\n');
  const n=Math.round(tot*FPS),tmp=fs.mkdtempSync(path.join(os.tmpdir(),'hist-'));
  // cada navegador hace un tramo; luego se unen
  await Promise.all(ps.map(async(p,j)=>{const a=Math.floor(n*j/N),b=Math.floor(n*(j+1)/N),ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-an','-c:v','libx264','-preset','veryfast','-threads','1','-crf','19','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',`${tmp}/${j}.mp4`],{stdio:['pipe','inherit','inherit']}),ok=new Promise((r,x)=>ff.on('close',c=>c?x(Error('ffmpeg '+c)):r()));
   for(let f=a;f<b;f++){await p.evaluate(t=>pinta(t),f/FPS);const s=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(s))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await ok}));
  fs.writeFileSync(tmp+'/l.txt',ps.map((_,j)=>`file '${j}.mp4'`).join('\n'));execFileSync('ffmpeg',['-y','-loglevel','error','-f','concat','-i',tmp+'/l.txt','-c','copy','-movflags','+faststart',`${D}/videos/sin-audio/${id}.mp4`]);fs.rmSync(tmp,{recursive:true})}
 await Promise.all(br.map(b=>b.close()))})().catch(e=>{console.error(e);process.exit(1)});
