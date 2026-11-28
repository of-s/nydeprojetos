// monta o plano de 3 posts por dia (29/11/2026 a 15/01/2027)
const fs=require('fs');const P='nathalia-matos-';
module.exports=function(){
const CT=require('./conteudo_dados.js');const NT=JSON.parse(fs.readFileSync('out/natal/meta.json','utf8'));const AN=JSON.parse(fs.readFileSync('out/anonovo/meta.json','utf8'));const ES=JSON.parse(fs.readFileSync('out/estilos/meta.json','utf8'));
const H='#lashdesigner #extensaodecilios #cilios #lashdesign #lashmatos',WA='📲 Agende pelo WhatsApp (21) 98802-3290';
const nf=k=>{const x=NT.feed.find(p=>p.f.includes(k));return {t:'img',f:x.f,cap:x.cap,lab:'Natal',sec:'natal'}};
const ns=k=>{const x=NT.stories.find(p=>p.f.includes('story-'+k));return {t:'img',f:x.f,tip:x.tip,lab:'Stories',sec:'natal',v:1}};
const af=k=>{const x=AN.feed.find(p=>p.f.includes(k));return {t:'img',f:x.f,cap:x.cap,lab:'Ano Novo',sec:'anonovo'}};
const as=k=>{const x=AN.stories.find(p=>p.f.includes(k));return {t:'img',f:x.f,tip:x.tip,lab:'Stories',sec:'anonovo',v:1}};
const reel=(k,lab,cap)=>({t:'vid',f:P+k+'.mp4',poster:k.startsWith('movimento')?'img/p-'+P+k+'.jpg':'img/poster-'+k+'.jpg',cap:cap+'\n\n'+WA+'\n\n'+H,lab,sec:k.startsWith('movimento')?'animadas':'reels-som'});
const est=ES.map(x=>({t:'img',f:x.f,cap:x.cap,lab:'Estilo',sec:'estilos'}));let ei=0;const nextEst=()=>est[(ei++)%est.length];
const EXTRA={'29/11':{t:'img',f:P+'carrossel-01-capa.jpg',cap:'Nova marca, o mesmo cuidado ✨\n\nArrasta para o lado e conhece a nova identidade 👉 (poste os 20 slides do carrossel juntos)\n\n'+H,lab:'Carrossel',sec:'carrossel'},
 '01/12':nf('agenda-de-natal'),'02/12':reel('reels-acelera-escuro','Reels','Nova identidade, mesmo cuidado com o seu olhar ✨'),'05/12':reel('movimento-cilios-escuro','Reels','Do risco ao olhar pronto 👁️✨'),
 '06/12':nf('olhar-pronto'),'08/12':reel('reels-manifesto','Reels','Seu olhar, desenhado com cuidado 🤍'),'11/12':nf('vale-presente'),'13/12':nf('contagem-natal'),
 '15/12':reel('reels-acelera-claro','Reels','Cada detalhe pensado para o seu olhar ✨'),'17/12':nf('ultimas-vagas'),'20/12':reel('reels-acelera-retrato','Reels','Quem cuida do seu olhar 🤍'),
 '22/12':reel('movimento-cilios-claro','Reels','O olhar abrindo para as festas ✨'),'24/12':est.find(x=>x.f.includes('foto-com-frase')),'26/12':nf('reveillon-prata'),'28/12':af('simpatias'),'29/12':af('metas'),'30/12':reel('reels-acelera-escuro','Reels','Últimas vagas para a virada 🥂'),'31/12':af('brinde')};
const JANF={'01/01':af('olhar-renovado'),'02/01':af('resolucao'),'03/01':af('desejo'),'04/01':af('planeje'),'05/01':af('ferias')};
const JANX=['movimento-mascara','movimento-padrao','movimento-cores','movimento-selo','movimento-cortina'];
const out=[];const d0=new Date(Date.UTC(2026,10,29));
for(let i=0;i<48;i++){const dt=new Date(d0.getTime()+i*864e5);const dd=String(dt.getUTCDate()).padStart(2,'0'),mm=String(dt.getUTCMonth()+1).padStart(2,'0'),key=dd+'/'+mm,wd=dt.getUTCDay();
 let feed,story,extra;
 const ci=CT.findIndex(p=>p.d===key);
 if(ci>=0){const p=CT[ci];feed={t:'img',f:P+'conteudo-'+String(ci+1).padStart(2,'0')+'.jpg',cap:p.cap,lab:'Feed',sec:'conteudo'}}
 else if(JANF[key])feed={...JANF[key],lab:'Feed'};
 else{const n=i-37;feed={t:'img',f:P+'post-'+String(((n%12)+12)%12+1).padStart(2,'0')+'.jpg',cap:'Conheça a nova identidade da Nathalia Matos Lash Design ✨\n\n'+WA+'\n\n'+H,lab:'Feed',sec:'feed'}}
 // stories
 if(key==='24/12'||key==='25/12')story=ns('feliz-natal');
 else if(key==='31/12'||key==='01/01')story=as('feliz-2027');
 else if(mm==='01')story=(i%2)?as('agenda-janeiro'):as('meta-enquete');
 else if(wd===1)story=ns('vagas-da-semana');
 else if(key>='26/12'&&mm==='12'&&dd>='26')story=(i%2)?ns('enquete'):as('contagem-reveillon');
 else if(mm==='12'&&+dd>=18)story=(i%2)?ns('contagem'):ns('foto-agenda');
 else story=[ns('agenda-natal'),ns('dica-24h'),ns('caixinha'),ns('dica-oleo'),ns('dica-verao'),ns('foto-agenda')][i%6];
 // extra
 if(EXTRA[key])extra=EXTRA[key];else if(mm==='01'&&+dd>=6&&+dd<=10)extra=reel(JANX[+dd-6],'Reels','Nathalia Matos · Lash Design ✨');else extra=nextEst();
 out.push({k:key,y:dt.getUTCFullYear(),m:dt.getUTCMonth(),d:dt.getUTCDate(),wd,items:[feed,story,extra]});}
return out};
if(require.main===module){const p=module.exports();console.log(p.length,p[0],p.filter(x=>x.items.some(i=>!i)).length);const fs2=new Set();p.forEach(d=>d.items.forEach(i=>fs2.add(i.f)));console.log(fs2.size)}
