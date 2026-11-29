const $=s=>document.querySelector(s),app=$('#app');
const E=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const MES=['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'],SEM=['Domingo','Segunda','Terça','Quarta','Quinta','Sexta','Sábado'];
const P=DATA.P;
function toast(t,ms){const e=$('#tst');e.textContent=t;e.className='on';clearTimeout(e._t);e._t=setTimeout(()=>e.className='',ms||3000)}
/* ---------- salvar ---------- */
let dlP=null;const getDl=()=>dlP||(dlP=(window.claude&&claude.use)?claude.use('downloads').catch(()=>null):Promise.resolve(null));
const FC={},MT=n=>n.endsWith('.mp4')?'video/mp4':n.endsWith('.png')?'image/png':n.endsWith('.svg')?'image/svg+xml':'image/jpeg';
async function getFile(n){if(FC[n])return FC[n];const r=await fetch('dl/'+n);if(!r.ok)throw 0;const b=await r.blob();return FC[n]=new File([b],n,{type:b.type||MT(n)})}
const GAL=n=>/\.(jpg|jpeg|png|mp4)$/i.test(n);
function canShare(fs){try{return !!(navigator.canShare&&navigator.share&&navigator.canShare({files:fs}))}catch(e){return false}}
function shareNow(fs){if(!canShare(fs))return false;navigator.share({files:fs}).then(()=>toast('Salvo! Confira nas Fotos.')).catch(e=>{if(e&&e.name!=='AbortError')toast('Toque de novo para abrir o menu de salvar.')});return true}
function aDown(n,blob){const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=n;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},4000)}
async function saveOne(n,btn){const dl=await getDl();
 if(dl){btn&&btn.setAttribute('disabled','');try{const f=await getFile(n);await dl.save({filename:n,data:f});toast('Pronto: '+n)}catch(e){const c=e&&e.code;if(c&&c!=='declined')toast(c==='rate_limited'?'Aguarde um instante e tente de novo.':'Abra este link no Safari para salvar.')}finally{btn&&btn.removeAttribute('disabled')}return}
 if(GAL(n)){if(FC[n]){if(!shareNow([FC[n]]))aDown(n,FC[n]);return}
  const l=btn&&btn.textContent;if(btn)btn.textContent='Preparando…';try{await getFile(n)}catch(e){if(btn)btn.textContent=l;toast('Não deu para baixar. Verifique a internet.');return}
  if(!canShare([FC[n]])){if(btn)btn.textContent=l;aDown(n,FC[n]);return}
  if(btn){btn.textContent='Toque para salvar';setTimeout(()=>{if(btn.textContent==='Toque para salvar')btn.textContent=l},8000)}toast('Pronto! Toque de novo para salvar na galeria.');return}
 try{aDown(n,await getFile(n))}catch(e){toast('Não deu para baixar agora.')}}
async function saveMany(names,btn){const dl=await getDl();names=names.filter(Boolean);
 if(dl){let i=0;for(const n of names){btn.textContent='Salvando '+(++i)+' de '+names.length;try{await dl.save({filename:n,data:await getFile(n)})}catch(e){if(e&&e.code==='declined'){btn.textContent='Continuar';return}}}btn.textContent='Salvo ✓';return}
 const g=names.filter(GAL);if(g.every(n=>FC[n])){if(!shareNow(g.map(n=>FC[n])))for(const n of g)aDown(n,FC[n]);return}
 let i=0;for(const n of g){btn.textContent='Preparando '+(++i)+' de '+g.length;try{await getFile(n)}catch(e){}}
 if(!canShare(g.map(n=>FC[n]).filter(Boolean))){for(const n of g)if(FC[n])aDown(n,FC[n]);btn.textContent='Baixado ✓';return}
 btn.textContent='Toque para salvar '+g.length;toast('Tudo pronto! Toque de novo para salvar.')}
const io='IntersectionObserver' in window&&!window.claude?new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){const n=en.target.dataset.pf;if(n&&/\.(jpg|png)$/.test(n))getFile(n).catch(()=>{});io.unobserve(en.target)}}),{rootMargin:'300px'}):null;
function watch(){if(io)document.querySelectorAll('[data-pf]').forEach(e=>{if(e.dataset.pf&&!e._w){e._w=1;io.observe(e)}})}
/* ---------- visualizador (carrossel contínuo, toque amplia) ---------- */
let VL=[],VI=0;const vw=$('#vw');
function openV(list,i){VL=list;VI=i;drawV();vw.hidden=false;document.body.style.overflow='hidden'}
function closeV(){vw.hidden=true;vw.innerHTML='';document.body.style.overflow=''}
const step=d=>{VI=(VI+d+VL.length)%VL.length;drawV()};
const LS={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}},del(k){try{localStorage.removeItem(k)}catch(e){}}};
const capOf=it=>LS.get('oasis-cap-'+it.f)??it.cap;
const artId=it=>{const m=/^oasis-prata-(.+)\.jpg$/.exec(it.f||'');return m&&DATA.editaveis.includes(m[1])?m[1]:null};
function drawV(){const it=VL[VI];if(!window.claude&&GAL(it.f))getFile(it.f).catch(()=>{});
 const media=it.t==='vid'?`<video src="dl/${E(it.f)}" ${it.poster?`poster="${E(it.poster)}"`:''} controls autoplay playsinline></video>`:it.kit?`<div class="kbg" style="background:${E(it.bg||'#F4F2ED')};${it.full?'padding:0':''}"><img src="dl/${E(it.pv||it.f)}" alt=""></div>`:`<img src="dl/${E(it.f)}" alt="${E(it.n)}">`;
 const capE=it.cap?capOf(it):'';const txt=capE||it.tip||'';const ed=it.cap&&LS.get('oasis-cap-'+it.f)!==null;const aid=it.t==='img'&&!it.kit?artId(it):null;
 const inC=!!window.claude;const isImg=it.t==='img'&&!it.kit;
 const dica=it.t==='vid'?(inC?'Dentro do app do Claude o vídeo vai para Arquivos. Pelo link do site no Safari, vai direto para as Fotos.':'Abre o menu do iPhone: toque em Salvar vídeo.'):(inC?'Dentro do app do Claude a imagem vai para Arquivos. Pelo link do site no Safari, toque em Salvar Imagem e ela vai direto para as Fotos.':'Abre o menu do iPhone: toque em Salvar Imagem e ela vai direto para as Fotos.');
 vw.innerHTML=`<div class="vt"><button id="vx" aria-label="Fechar">✕</button><span class="cn">${VL.length>1?(VI+1)+' de '+VL.length:''}</span><span class="nv">${VL.length>1?'<button id="vp" aria-label="Anterior">‹</button><button id="vn" aria-label="Próxima">›</button>':''}</span></div>
 <div class="vm" id="vm">${media}</div>
 <button class="vpill" id="vpill">⌄ Legenda e opções</button>
 <div class="vb" id="vb">${it.meta?`<span class="meta">${E(it.meta)}</span>`:''}<h3>${E(it.n||'')}${ed?' <small class="edt">legenda editada</small>':''}</h3>
  <section class="vs"><button class="btn" id="vs">${it.t==='vid'?'Salvar vídeo':'Salvar na galeria'}</button><p class="hint">${dica}</p></section>
  ${txt?`<section class="vs"><p class="sh">${it.cap?'Legenda':'Como usar'}</p><div class="tx open" id="vtx">${E(txt)}</div>
   <div id="vced" hidden><textarea id="vcta" rows="8" aria-label="Legenda"></textarea><div class="acts"><button class="btn sm" id="vcok">Salvar legenda</button><button class="btn ghost sm" id="vcno">Cancelar</button>${ed?'<button class="btn ghost sm" id="vcrs">Voltar ao original</button>':''}</div></div>
   ${it.cap?'<div class="acts" id="vcacts"><button class="btn ghost sm" id="vc">Copiar legenda</button><button class="btn ghost sm" id="vce">Editar legenda</button></div>':''}</section>`:''}
  ${aid||it.svg?`<section class="vs"><p class="sh">${aid?'Arte':'Arquivo'}</p><div class="acts">${aid?'<button class="btn ghost sm" id="vae">Editar texto e logo da arte</button>':''}${it.svg?'<button class="btn ghost sm" id="vsvg">Baixar SVG</button>':''}</div></section>`:''}
 </div>`;
 $('#vx').onclick=closeV;if($('#vp')){$('#vp').onclick=()=>step(-1);$('#vn').onclick=()=>step(1)}
 $('#vs').onclick=e=>saveOne(it.f,e.currentTarget);if($('#vc'))$('#vc').onclick=()=>copy(capOf(it));
 if($('#vce'))$('#vce').onclick=()=>{$('#vced').hidden=false;$('#vcta').value=capOf(it);$('#vtx').hidden=true;$('#vcacts').hidden=true;$('#vcta').focus()};
 if($('#vcok'))$('#vcok').onclick=()=>{LS.set('oasis-cap-'+it.f,$('#vcta').value);toast('Legenda salva neste celular ✓');drawV()};
 if($('#vcno'))$('#vcno').onclick=()=>drawV();
 if($('#vcrs'))$('#vcrs').onclick=()=>{LS.del('oasis-cap-'+it.f);toast('Legenda original de volta');drawV()};
 if($('#vae'))$('#vae').onclick=()=>openEd(aid,it);if($('#vsvg'))$('#vsvg').onclick=e=>saveOne(it.svg,e.currentTarget);
 $('#vpill').onclick=()=>$('#vb').scrollIntoView({behavior:'smooth',block:'start'});vw.scrollTop=0;
 const m=$('#vm'),im=m.querySelector('img');let x0=null,y0=null,moved=false,multi=false;
 m.ontouchstart=e=>{multi=e.touches.length>1;x0=e.touches[0].clientX;y0=e.touches[0].clientY;moved=false};
 m.ontouchmove=e=>{if(e.touches.length>1)multi=true;if(Math.abs(e.touches[0].clientX-x0)>8)moved=true};
 m.ontouchend=e=>{if(x0===null||multi||(im&&im.classList.contains('z')))return;const dx=e.changedTouches[0].clientX-x0,dy=e.changedTouches[0].clientY-y0;if(Math.abs(dx)>50&&Math.abs(dx)>Math.abs(dy)&&VL.length>1){step(dx<0?1:-1)}x0=null};
 if(im)im.onclick=()=>{if(!moved)openLB(it.kit?(it.pv||it.f):it.f,it.kit?(it.bg||'#F4F2ED'):null)}}
/* ---------- imagem em tela cheia ---------- */
function openLB(f,bg){const o=document.createElement('div');o.className='lb';o.innerHTML=`<button class="lbx" aria-label="Fechar">✕</button><div class="lbs"><img src="dl/${E(f)}" alt="" style="${bg?'background:'+E(bg)+';padding:8%':''}"></div><p class="lbh">Toque duas vezes para aproximar · toque para fechar</p>`;
 document.body.appendChild(o);const s=o.querySelector('.lbs'),im=o.querySelector('img');let tm=null,z=false;
 const close=()=>o.remove();o.querySelector('.lbx').onclick=close;
 s.onclick=e=>{if(tm){clearTimeout(tm);tm=null;z=!z;const r=im.getBoundingClientRect(),fx=(e.clientX-r.left)/r.width,fy=(e.clientY-r.top)/r.height;im.classList.toggle('z',z);if(z){s.scrollLeft=im.offsetWidth*fx-s.clientWidth/2;s.scrollTop=im.offsetHeight*fy-s.clientHeight/2}return}tm=setTimeout(()=>{tm=null;if(!z)close()},280)}}
/* ---------- editor de texto da arte ---------- */
let EDW=null;
function openEd(id,it){
 const o=document.createElement('div');o.className='ed';o.innerHTML=`<div class="edt-top"><button id="edx" aria-label="Fechar">✕</button><span>Toque no texto para mudar · arraste o ✥ para mover · toque na logo e no + para trocar o estilo</span></div>
 <iframe id="edf" title="Editar arte" src="ed/art.html?edit=1&id=${encodeURIComponent(id)}"></iframe>
 <div class="edt-bot"><button class="btn ghost sm" id="edr">Voltar ao original</button><button class="btn" id="eds" disabled>Salvar imagem</button></div>`;
 document.body.appendChild(o);EDW=o;const fr=o.querySelector('#edf'),bs=o.querySelector('#eds');
 o.querySelector('#edx').onclick=closeEd;o.querySelector('#edr').onclick=()=>fr.contentWindow.postMessage({oasis:'reset'},'*');
 bs.onclick=()=>{bs.disabled=true;bs.textContent='Gerando…';fr.contentWindow.postMessage({oasis:'save'},'*')};
 o._msg=async e=>{if(e.source!==fr.contentWindow)return;const d=e.data||{};
  if(d.oasis==='pronto'){bs.disabled=false}
  if(d.oasis==='erro'){bs.disabled=false;bs.textContent='Salvar imagem';toast('Não deu para gerar agora. Tente de novo.')}
  if(d.oasis==='image'){const f=new File([d.blob],d.name,{type:'image/jpeg'});FC[d.name]=f;bs.disabled=false;bs.textContent='Salvar imagem';
   const dl=await getDl();if(dl){try{await dl.save({filename:d.name,data:f});toast('Arte editada salva ✓')}catch(x){if(x&&x.code&&x.code!=='declined')toast('Abra no Safari para salvar.')}return}
   if(shareNow([f]))return;if(canShare([f])===false)aDown(d.name,f);toast('Arte editada pronta ✓')}};
 addEventListener('message',o._msg)}
function closeEd(){if(!EDW)return;removeEventListener('message',EDW._msg);EDW.remove();EDW=null}
document.addEventListener('keydown',e=>{if(vw.hidden)return;if(e.key==='Escape')closeV();if(VL.length>1&&e.key==='ArrowRight')step(1);if(VL.length>1&&e.key==='ArrowLeft')step(-1)});
function copy(t){if(navigator.clipboard)navigator.clipboard.writeText(t).then(()=>toast('Copiado ✓'),()=>toast('Não deu para copiar. Segure o dedo no texto.'));else toast('Segure o dedo no texto para copiar.')}
const thumbSrc=it=>it.t==='vid'?(it.poster||''):'dl/'+it.f;
const ic={agenda:'<rect x="3" y="4.5" width="18" height="16" rx="2.5"/><path d="M3 9h18M8 2.5v4M16 2.5v4"/>',posts:'<rect x="3.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.5"/>',videos:'<rect x="3" y="4.5" width="18" height="15" rx="3"/><path d="M10 9l5 3-5 3z"/>',marca:'<path d="M12 3l2.2 6.3L21 12l-6.8 2.7L12 21l-2.2-6.3L3 12l6.8-2.7z"/>'};
/* ---------- INÍCIO ---------- */
function inicio(){const B=[['agenda','Agenda','O que postar a cada dia, já com a legenda'],['posts','Posts','Feed, conteúdo, datas, stories e destaques'],['videos','Vídeos','Reels com som e a logo em movimento'],['marca','Marca','Logo, cores, padrões e arquivos']];
 app.innerHTML=`<section class="wrap home"><div class="porNyde"><span class="rot">identidade criada por</span><img src="img/nyde-logo-preto.svg" alt="NYDE Creative"></div><div class="fio"></div>
 <div class="hero"><div class="halo"><img src="dl/${P}redonda-branca.png" alt="Oásis Prata"></div><div class="bemvinda">Bem-vinda à <i>sua marca</i></div><p class="sub">Tudo o que criamos para a Oásis, num lugar só. Toque para explorar.</p></div>
 <a class="zap" href="${DATA.zap.url}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24"><path d="M4 20l1.3-3.8A8 8 0 1 1 8 19z"/><path d="M9 9.5c.3 1.6 1.9 3.6 4.5 4.6l1.3-1.2 1.7.9-.4 1.6c-3.9.2-7.6-3.6-7.6-7.4l1.6-.4.9 1.7z"/></svg><span><b>Pedidos pelo WhatsApp</b><small>${E(DATA.zap.nome)} · ${E(DATA.zap.num)}</small></span></a>
 <div class="grade">${B.map(([h,t,d])=>`<a class="gbtn" href="#${h}"><span class="ic"><svg viewBox="0 0 24 24">${ic[h]}</svg></span><b>${t}</b><small>${d}</small></a>`).join('')}</div><div class="pat" aria-hidden="true"></div></section>`;
 const lg=app.querySelector('.halo img');if(lg&&!lg.complete)lg.onload=homePat;homePat()}
/* padrão de Á só nos espaços vazios: nenhum símbolo encosta na logo, nos textos, nos botões ou na borda (nunca aparece cortado) */
function homePat(){const sec=app.querySelector('.home'),pat=sec&&sec.querySelector('.pat');if(!pat)return;pat.innerHTML='';
 const R=sec.getBoundingClientRect(),W=sec.clientWidth,H=sec.scrollHeight,h=36,w=Math.round(h*.6),step=66,m=12;
 const av=[...sec.querySelectorAll('.porNyde,.fio,.halo img,.bemvinda,.sub,.zap,.gbtn')].map(el=>{const r=el.getBoundingClientRect(),g=el.matches('.halo img')?30:14;return [r.left-R.left-g,r.top-R.top-g,r.right-R.left+g,r.bottom-R.top+g]});
 let s='';for(let y=m,row=0;y+h<=H-m;y+=step,row++)for(let x=m+(row%2?step/2:0);x+w<=W-m;x+=step){if(av.some(([a,b,c,d])=>x+w>a&&x<c&&y+h>b&&y<d))continue;s+=`<img src="dl/${P}monograma-preto.png" alt="" style="left:${x}px;top:${y}px;height:${h}px">`}
 pat.innerHTML=s}
addEventListener('resize',()=>{if(app.querySelector('.home'))homePat()});

/* ---------- AGENDA ---------- */
const PL=DATA.PLAN;const now=new Date();const tk=String(now.getDate()).padStart(2,'0')+'/'+String(now.getMonth()+1).padStart(2,'0');
let SEL=(PL.find(p=>p.k===tk&&p.y===now.getFullYear())||PL[0]).k,MI=null;
const SPECIAL={'01/12':1,'24/12':1,'25/12':1,'31/12':1,'01/01':1};
function dayItems(p){return p.items.map(it=>({...it,meta:it.lab+' · '+p.k}))}
function agenda(){const p=PL.find(x=>x.k===SEL);const dt=new Date(p.y,p.m,p.d);const items=dayItems(p);if(MI===null)MI=p.y*12+p.m;
 const months=[...new Set(PL.map(x=>x.y*12+x.m))];const ym=MI,y=Math.floor(ym/12),m=ym%12,first=new Date(y,m,1);let cells='';for(const w of ['D','S','T','Q','Q','S','S'])cells+=`<span class="wd">${w}</span>`;
 for(let i=0;i<first.getDay();i++)cells+='<span></span>';const last=new Date(y,m+1,0).getDate();
 for(let d=1;d<=last;d++){const k=String(d).padStart(2,'0')+'/'+String(m+1).padStart(2,'0');const q=PL.find(x=>x.k===k&&x.y===y);cells+=q?`<button class="mc${k===SEL?' on':''}" data-k="${k}"><img src="${E(thumbSrc(q.items[0]))}" alt="" loading="lazy"><b>${d}</b></button>`:`<span class="mc off"><b>${d}</b></span>`}
 app.innerHTML=`<section class="view wrap"><p class="eyb">Agenda de postagens</p><h1 class="h1">O que postar <i>hoje</i></h1>
 <div class="strip" id="strip">${PL.map(q=>{const d=new Date(q.y,q.m,q.d);return `<button class="chipd${q.k===SEL?' on':''}${q.k===tk?' today':''}" data-k="${q.k}">${SPECIAL[q.k]?'<i class="sp"></i>':''}<small>${SEM[d.getDay()].slice(0,3)}</small><b>${q.d}</b></button>`}).join('')}</div>
 <div class="dayh"><div><p class="eyb">${p.k===tk?'Hoje · ':''}${MES[p.m]} ${p.y}</p><h2>${SEM[dt.getDay()]}, ${p.d}</h2></div><button class="btn sm" id="s3">Salvar os 3</button></div>
 <div class="cards">${items.map((it,i)=>`<article class="pc"><button class="med" data-i="${i}" data-pf="${E(it.t==='img'?it.f:'')}" style="aspect-ratio:4/5"><img src="${E(thumbSrc(it))}" alt="" loading="lazy" style="${it.r==='9/16'?'object-position:50% 35%':''}"><span class="tag ${i===0?'dk':''}">${E(it.lab)}</span>${it.t==='vid'?'<span class="play"></span>':''}</button>
  <div class="pcb"><h3>${E(it.n)}</h3><p>${E((it.cap||it.tip||'').split('\n').filter(Boolean)[0]||'')}</p><div class="row"><button class="btn ghost sm" data-i="${i}">Ver e legenda</button><button class="btn sm" data-s="${i}">Salvar</button></div></div></article>`).join('')}</div>
 <div class="month"><div class="mh"><h3>${MES[m].replace(/^./,c=>c.toUpperCase())} ${y}</h3><div class="nav"><button id="mp" ${ym===months[0]?'disabled':''} aria-label="Mês anterior">‹</button><button id="mn" ${ym===months[months.length-1]?'disabled':''} aria-label="Próximo mês">›</button></div></div><div class="mg">${cells}</div></div></section>`;
 app.querySelectorAll('[data-k]').forEach(b=>b.onclick=()=>{SEL=b.dataset.k;const q=PL.find(x=>x.k===SEL);MI=q.y*12+q.m;agenda();scrollTo({top:0,behavior:'smooth'})});
 app.querySelectorAll('[data-i]').forEach(b=>b.onclick=()=>openV(items,+b.dataset.i));app.querySelectorAll('[data-s]').forEach(b=>b.onclick=()=>saveOne(items[+b.dataset.s].f,b));
 $('#s3').onclick=e=>saveMany(items.map(x=>x.f),e.currentTarget);
 $('#mp').onclick=()=>{MI--;agenda()};$('#mn').onclick=()=>{MI++;agenda()};
 const on=$('#strip .on');if(on)on.scrollIntoView({inline:'center',block:'nearest'});watch()}
/* ---------- POSTS ---------- */
let PF='tudo';
function posts(){const cats=['tudo',...Object.keys(DATA.CATN)];const nm=c=>c==='tudo'?'Tudo':DATA.CATN[c];
 const list=DATA.posts.filter(x=>PF==='tudo'||x.c===PF).map(x=>({...x,meta:DATA.CATN[x.c]}));
 app.innerHTML=`<section class="view wrap"><p class="eyb">Biblioteca</p><h1 class="h1">Posts <i>prontos</i></h1><p class="sub">Toque numa arte para ver grande, copiar a legenda e salvar.</p>
 <div class="chips" id="chips">${cats.map(c=>`<button class="chip${c===PF?' on':''}" data-c="${c}">${nm(c)}<small>${c==='tudo'?DATA.posts.length:DATA.posts.filter(x=>x.c===c).length}</small></button>`).join('')}</div>
 <div class="bar"><p>${list.length} artes${PF==='destaques'?' · suba como capa de cada destaque':''}</p><button class="btn ghost sm" id="sall">Salvar todos</button></div>
 <div class="grid">${list.map((x,i)=>`<button class="th" style="aspect-ratio:${PF==='stories'||PF==='destaques'?'9/16':'4/5'}" data-i="${i}" data-pf="${E(x.f)}"><img src="dl/${E(x.f)}" alt="${E(x.n)}" loading="lazy"></button>`).join('')}</div></section>`;
 app.querySelectorAll('[data-c]').forEach(b=>b.onclick=e=>{e.preventDefault();PF=b.dataset.c;const sx=$('#chips').scrollLeft;posts();$('#chips').scrollLeft=sx});
 app.querySelectorAll('.th').forEach(b=>b.onclick=()=>openV(list,+b.dataset.i));
 $('#sall').onclick=e=>saveMany(list.map(x=>x.f),e.currentTarget);watch()}
/* ---------- VÍDEOS ---------- */
function videos(){const G=[['vivo','Suaves','Fotos passando devagar, com transição lenta e som calmo.'],['som','Reels com som','Som próprio, sem direitos autorais. Prontos para postar.'],['logo','Logo em movimento','Seis animações da logo, com som. Use sozinhas ou no começo e no fim dos Reels.'],['logo4','Logo em movimento · feed 4:5','As mesmas animações no formato do feed e do carrossel.'],['final','Para editar','Encerramento com @ e a logo animada transparente para o CapCut.']];
 app.innerHTML=`<section class="view wrap"><p class="eyb">Vídeos</p><h1 class="h1">Reels e <i>animações</i></h1>${G.map(([c,n,d])=>{const l=DATA.vids.filter(x=>x.c===c);if(!l.length)return '';return `<div class="grp"><div class="gh"><h2>${n}</h2><span>${l.length}</span></div><p>${d}</p><div class="g2">${l.map((x,i)=>x.t==='file'?`<div><button class="th dlf" style="aspect-ratio:${x.r};display:flex;align-items:center;justify-content:center;background:#141414;color:#EDEDEA;font:500 12px var(--body);letter-spacing:.14em" data-f="${E(x.f)}">WEBM ↓</button><p class="cap1">${E(x.n)}</p></div>`:`<div><button class="th" style="aspect-ratio:${x.r}" data-g="${c}" data-i="${i}"><img src="${E(x.poster)}" alt="" loading="lazy"><span class="play"></span></button><p class="cap1">${E(x.n)}</p></div>`).join('')}</div></div>`}).join('')}</section>`;
 app.querySelectorAll('.dlf').forEach(b=>b.onclick=e=>{e.stopPropagation();saveOne(b.dataset.f,b)});app.querySelectorAll('.th:not(.dlf)').forEach(b=>b.onclick=()=>{const c=b.dataset.g;const g=G.find(x=>x[0]===c);openV(DATA.vids.filter(x=>x.c===c&&x.t!=='file').map(x=>({...x,meta:g[1]})),+b.dataset.i)})}
/* ---------- MARCA ---------- */
const OPEN={};
function marca(){const M=DATA.M;
 app.innerHTML=`<section class="view wrap"><p class="eyb">Marca</p><h1 class="h1">Sua <i>identidade</i></h1>
 <div class="mhero"><img src="dl/${P}logo-preto.svg" alt="Oásis"><p class="sub" style="margin:0">A logo continua a mesma que você ama, agora em vetor e com um sistema completo em volta.</p></div>
 <div class="chips">${[...M.map(s=>[s.id,s.n]),['cores','Cores'],['fontes','Fontes'],['zap','WhatsApp'],['bio','Bio do Instagram'],['pesquisa','Pesquisa do nicho'],['regras','Regras']].map(([id,n])=>`<a class="chip" href="#marca" data-j="${id}">${n}</a>`).join('')}</div>
 ${M.map((s,si)=>{const lim=OPEN[s.id]?s.it.length:6;return `<div class="grp" id="m-${s.id}"><div class="gh"><h2>${s.n}</h2><span>${s.it.length}</span></div><p>${E(s.d)}</p><div class="kg">${s.it.slice(0,lim).map((x,i)=>`<button class="kt" data-s="${si}" data-i="${i}"><div class="pv ${x.full?'full':''}" style="${x.bg?'background:'+E(x.bg):''}"><img src="dl/${E(x.pv)}" alt="" loading="lazy"></div><span class="nm">${E(x.n)}<span class="fmt">${x.f.endsWith(".jpg")?"JPG":"PNG"} · SVG</span></span></button>`).join('')}</div>${s.it.length>6&&!OPEN[s.id]?`<button class="more" data-o="${s.id}">+ ver todas (${s.it.length})</button>`:''}</div>`}).join('')}
 <div class="grp" id="m-cores"><div class="gh"><h2>Cores</h2><span>${DATA.cores.length}</span></div><p>Preto e prata são a base; o verde da mata e a areia vêm do ensaio. Toque para copiar o código.</p><div class="sw">${DATA.cores.map(([n,h,u])=>`<button class="swc" data-hex="${h}"><i style="background:${n==='Prata'?'var(--sil)':h}"></i><span><b>${n}</b> <code>${h}</code><br>${u}</span></button>`).join('')}</div></div>
 <div class="grp" id="m-fontes"><div class="gh"><h2>Fontes</h2><span>2</span></div><p>As duas são gratuitas no Google Fonts e no Canva.</p>
 <div class="ty"><div style="font:400 46px/1 var(--display)">Brilho que <i>não pede licença</i></div><small>Cormorant Garamond · títulos e frases (uma palavra em itálico)</small></div>
 <div class="ty"><div style="font:300 18px/1.5 var(--body)">Brincos, colares, anéis e pulseiras em prata.</div><div style="font:500 11px var(--body);letter-spacing:.3em;text-transform:uppercase;margin-top:8px">Prata e acessórios</div><small>Jost Light · textos; Jost Medium em caixa alta espaçada · rótulos</small></div></div>
 <div class="grp" id="m-zap"><div class="gh"><h2>WhatsApp de pedidos</h2></div><p>Já está em todas as legendas, nas bios e no story de pedidos.</p><div class="bio" style="align-items:center"><pre style="font-size:15px"><b>${E(DATA.zap.nome)}</b>${E(DATA.zap.num)}\n<span style="color:#00376b">wa.me/5521991820325</span></pre><button class="btn ghost sm" data-zc="1">Copiar</button></div></div>
 <div class="grp" id="m-bio"><div class="gh"><h2>Bio do Instagram</h2><span>${DATA.bios.length}</span></div><p>Três opções prontas. Toque em copiar e cole no Instagram.</p>${DATA.bios.map((b,i)=>`<div class="bio"><div class="av"><img src="dl/${P}redonda-branca.png" alt=""></div><pre><b>OÁSIS PRATA</b>${E(b)}\n<span style="color:#00376b">oasis-prata.kyte.site</span></pre><button class="btn ghost sm" data-b="${i}">Copiar</button></div>`).join('')}</div>
 <div class="grp" id="m-pesquisa"><div class="gh"><h2>Pesquisa do nicho</h2><span>${DATA.res.blocos.length}</span></div><p>Referências, tendências e ideias para criar conteúdo da Oásis. Fontes no fim de cada bloco.</p>${DATA.res.blocos.map(bk=>`<details class="rs"><summary>${E(bk.t)}</summary><ul>${bk.i.map(x=>`<li>${E(x)}</li>`).join('')}</ul>${bk.f&&bk.f.length?`<p class="fonte">Fontes: ${bk.f.map(u=>{let h='';try{h=new URL(u).hostname.replace('www.','')}catch(e){};return u.startsWith('https://')?`<a href="${E(u)}" target="_blank" rel="noopener">${E(h)}</a>`:''}).join(' · ')}</p>`:''}</details>`).join('')}</div>
 <div class="grp" id="m-regras"><div class="gh"><h2>Regras de uso</h2></div><ul class="rules"><li><b>Respiro:</b> deixe em volta da logo um espaço livre da altura do acento do Á.</li><li><b>Tamanho mínimo:</b> 2,5 cm no impresso e 120 px na tela. Menor que isso, use o monograma Á.</li><li><b>Não faça:</b> esticar, girar, mudar o desenho do A, colocar sombra ou usar a logo preta em fundo escuro.</li><li><b>Sobre foto:</b> logo branca, sempre longe do rosto (embaixo ou em cima).</li><li><b>Favicon e ícones:</b> só o Á, nunca o nome inteiro.</li><li><b>A da marca nas frases:</b> use o A da logo em uma palavra-chave por frase (Aura, Alura, Oásis, Acabou). No editor do App ele já vem pronto nas artes da série "Frases com o Á".</li></ul></div></section>`;
 app.querySelectorAll('.kt').forEach(b=>b.onclick=()=>{const s=M[+b.dataset.s];openV(s.it.map(x=>({...x,kit:1,meta:s.n})),+b.dataset.i)});
 app.querySelectorAll('[data-o]').forEach(b=>b.onclick=()=>{OPEN[b.dataset.o]=1;const y=scrollY;marca();scrollTo(0,y)});
 app.querySelectorAll('[data-j]').forEach(a=>a.onclick=e=>{e.preventDefault();const t=document.getElementById('m-'+a.dataset.j);if(t)scrollTo({top:t.getBoundingClientRect().top+scrollY-16,behavior:'smooth'})});
 app.querySelectorAll('.swc').forEach(b=>b.onclick=()=>copy(b.dataset.hex));
 app.querySelectorAll('[data-b]').forEach(b=>b.onclick=()=>copy(DATA.bios[+b.dataset.b]));app.querySelectorAll('[data-zc]').forEach(b=>b.onclick=()=>copy(DATA.zap.num))}
/* ---------- rotas ---------- */
const V={inicio,agenda,posts,videos,marca};
function route(){const v=(location.hash||'#inicio').slice(1);const k=V[v]?v:'inicio';document.querySelectorAll('.tabs a').forEach(a=>a.classList.toggle('on',a.dataset.v===k));closeV();V[k]();scrollTo(0,0)}
addEventListener('hashchange',route);route();
