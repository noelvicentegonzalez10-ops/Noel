// Uso: node generar.js            -> todos los vídeos y portadas
//      node generar.js 02-smi     -> solo uno      (--solo-portadas: sin vídeo)
const {chromium}=require('playwright'),{spawn,execFileSync}=require('child_process'),fs=require('fs'),path=require('path'),os=require('os');
const D=__dirname,FPS=30,args=process.argv.slice(2),solo=args.includes('--solo-portadas'),ids=args.filter(a=>!a.startsWith('--'));
const lista=JSON.parse(fs.readFileSync(D+'/noticias.json')).filter(n=>!ids.length||ids.includes(n.id));
(async()=>{const br=await chromium.launch();
 await Promise.all(lista.map(async n=>{
  const p=await br.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+D+'/plantilla.html');await p.evaluate(()=>document.fonts.load('900 50px Rubik'));
  await p.evaluate(n=>carga(n),n);await p.evaluate(()=>pinta(0));await p.screenshot({path:`${D}/portadas/${n.id}.png`});
  if(solo)return;
  const total=await p.evaluate(()=>TOTAL),wav=path.join(os.tmpdir(),n.id+'.wav');
  execFileSync('python3',['-c','import sys;sys.path.insert(0,sys.argv[1]);from musica import musica;musica(float(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]))',D+'/../marketing/generador',String(total),wav,String(n.tono),String(n.bpm)]);
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-i',wav,'-filter:a','volume=0.5','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',`${D}/videos/${n.id}.mp4`],{stdio:['pipe','inherit','inherit']});
  const fin=new Promise((ok,ko)=>ff.on('close',c=>c?ko(Error('ffmpeg '+c)):ok()));
  for(let f=0;f<Math.round(total*FPS);f++){await p.evaluate(t=>pinta(t),f/FPS);const b=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(b))await new Promise(r=>ff.stdin.once('drain',r))}
  ff.stdin.end();await fin;fs.unlinkSync(wav);console.log('ok',n.id)}));
 await br.close()})().catch(e=>{console.error(e);process.exit(1)});
