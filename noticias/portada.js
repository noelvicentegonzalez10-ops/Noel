// Uso: node portada.js [ID...]  -> portadas/ID.png (1080x1920; todo lo importante queda dentro del recorte 3:4 del perfil)
const {chromium}=require('playwright'),D=__dirname;
const P={
'10-pimienta':{f:'sol',t:['¿Tienes esta','*pimienta*?'],s:'Míralo antes de cocinar',o:"[[DIB.molinillo(),110,810,500,-6],[DIB.semillas(),590,790,370,8],[sello('ALERTA'),560,1190,420,-6]]"},
'11-gordo':{f:'menta',t:['¿Te tocó','el *Gordo*?'],s:'No vayas al banco sin ver esto',o:"[[DIB.decimo(),130,830,820,-6],[DIB.monedas(),110,1140,290,0],[carta('−72.000 €',R,T,92),420,1230,560,-4]]"},
'13-movil':{f:'sol',t:['Te suben','el *móvil*'],s:'Y puedes irte sin penalización',o:"[[DIB.telefono(),130,870,400,-7],[DIB.candado(),590,860,330,6],[carta('ENERO',R,T,120),440,1235,540,-5]]"},
'12-pensiones':{f:'violeta',t:['Tu *pensión*','sube en enero'],s:'Mira cuánto te toca',o:"[[DIB.pareja(),110,830,640,0],[DIB.sube(),720,830,270,0],[carta('+3,5 %',S,T,120),470,1190,500,-5]]"}};
(async()=>{const b=await chromium.launch(),ids=process.argv.slice(2);
 for(const id of ids.length?ids:Object.keys(P)){const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+D+'/motor.html');
  await p.evaluate(async c=>{await document.fonts.load('900 50px Rubik');const[a,o]=F[c.f],os=c.f=='violeta';let s=`<rect width="1080" height="1920" fill="${a}"/>`;for(let k=9;k>0;k--)s+=`<circle cx="540" cy="1050" r="${k*150}" fill="none" stroke="${o}" stroke-width="46"/>`;$('#fondo').innerHTML=s;
   const q=os?'background:#FFDF3D;color:#141B3C':'background:#6B3DF5;color:#fff';
   $('#esc').innerHTML=`<div id="tt" style="position:absolute;left:50px;right:50px;top:290px;text-align:center;font-weight:900;line-height:1.1;letter-spacing:-4px;font-size:160px;color:${os?'#fff':T}">${c.t.map(l=>`<div style="white-space:nowrap">${l.replace(/\*(.+?)\*/g,`<span style="${q};border-radius:34px;padding:0 28px 8px">$1</span>`)}</div>`).join('')}</div><div style="position:absolute;left:0;right:0;top:665px;text-align:center"><span style="display:inline-block;background:${T};color:#fff;font-weight:700;font-size:54px;border-radius:60px;padding:16px 44px;white-space:nowrap">${c.s}</span></div>`+eval(c.o).map(o=>`<div class="obj" style="left:${o[1]}px;top:${o[2]}px;width:${o[3]}px;transform:rotate(${o[4]}deg)">${o[0]}</div>`).join('')+`<div style="position:absolute;left:0;right:0;top:1500px;text-align:center;font-weight:900;font-size:62px;letter-spacing:-2px;color:${os?'#fff':T}">Te <span style="${q};border-radius:20px;padding:2px 18px 8px">afecta</span></div>`;
   let f=160;while([...document.querySelectorAll('#tt div')].some(d=>d.scrollWidth>980)&&f>70)$('#tt').style.fontSize=(f-=4)+'px'},P[id]);
  await p.screenshot({path:`${D}/portadas/${id}.png`});await p.close()}
 await b.close()})().catch(e=>{console.error(e);process.exit(1)});
