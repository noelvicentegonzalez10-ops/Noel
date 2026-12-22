// Uso: node generar.js            -> todos los vídeos SIN AUDIO y sus portadas (--con-voz: con locución)
// La voz necesita piper-tts, numpy y el modelo es_ES-davefx-medium (ver GUIA.md).
//      node generar.js 02-smi     -> solo uno      (--solo-portadas: sin vídeo)
const {chromium}=require('playwright'),{spawn,execFileSync}=require('child_process'),fs=require('fs'),path=require('path'),os=require('os');
const D=__dirname,FPS=30,args=process.argv.slice(2),solo=args.includes('--solo-portadas'),conVoz=args.includes('--con-voz'),ids=args.filter(a=>!a.startsWith('--'));
const lista=JSON.parse(fs.readFileSync(D+'/noticias.json')).filter(n=>!ids.length||ids.includes(n.id));
(async()=>{const br=await chromium.launch();
 await Promise.all(lista.map(async n=>{
  const p=await br.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+D+'/plantilla.html');await p.evaluate(()=>document.fonts.load('900 50px Rubik'));
  const tmp=path.join(os.tmpdir(),'teafecta-'+n.id);fs.mkdirSync(tmp,{recursive:true});
  if(conVoz&&!n.voz)throw Error(n.id+' no tiene guion en "voz"');
  if(!solo&&conVoz)n.dur=JSON.parse(execFileSync(process.env.PIPER_PYTHON||'python3',[D+'/audio.py',n.id,tmp+'/audio.wav']).toString());
  await p.evaluate(n=>carga(n),n);await p.evaluate(()=>pinta(0));await p.screenshot({path:`${D}/portadas/${n.id}.png`});
  if(solo)return;
  const total=await p.evaluate(()=>total()),wav=tmp+'/audio.wav';
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-',...(conVoz?['-i',wav,'-filter:a','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','44100']:['-an']),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',`${D}/videos/${conVoz?'':'sin-audio/'}${n.id}.mp4`],{stdio:['pipe','inherit','inherit']});
  const fin=new Promise((ok,ko)=>ff.on('close',c=>c?ko(Error('ffmpeg '+c)):ok()));
  for(let f=0;f<Math.round(total*FPS);f++){await p.evaluate(t=>pinta(t),f/FPS);const b=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(b))await new Promise(r=>ff.stdin.once('drain',r))}
  ff.stdin.end();await fin;fs.rmSync(tmp,{recursive:true});console.log('ok',n.id)}));
 await br.close()})().catch(e=>{console.error(e);process.exit(1)});
