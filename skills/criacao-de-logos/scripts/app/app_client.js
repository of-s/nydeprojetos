const $=s=>document.querySelector(s),app=$('#app');
const E=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const MES=['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'],SEM=['Domingo','Segunda','Terça','Quarta','Quinta','Sexta','Sábado'];
function toast(t,ms){const e=$('#tst');e.textContent=t;e.className='on';clearTimeout(e._t);e._t=setTimeout(()=>e.className='',ms||3000)}
/* ---------- salvar ---------- */
let dlP=null;const getDl=()=>dlP||(dlP=(window.claude&&claude.use)?claude.use('downloads').catch(()=>null):Promise.resolve(null));
const FC={},MT=n=>n.endsWith('.mp4')?'video/mp4':n.endsWith('.png')?'image/png':n.endsWith('.svg')?'image/svg+xml':n.endsWith('.pdf')?'application/pdf':'image/jpeg';
async function getFile(n){if(FC[n])return FC[n];const r=await fetch('dl/'+n);if(!r.ok)throw 0;const b=await r.blob();return FC[n]=new File([b],n,{type:b.type||MT(n)})}
const GAL=n=>/\.(jpg|jpeg|png|mp4)$/i.test(n);
function canShare(fs){try{return !!(navigator.canShare&&navigator.share&&navigator.canShare({files:fs}))}catch(e){return false}}
function shareNow(fs){if(!canShare(fs))return false;navigator.share({files:fs}).then(()=>toast('Salvo! Confira nas Fotos.')).catch(e=>{if(e&&e.name!=='AbortError')toast('Toque de novo para abrir o menu de salvar.')});return true}
function aDown(n,blob){const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=n;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},4000)}
async function saveOne(n,btn){const dl=await getDl();
 if(dl){btn&&btn.setAttribute('disabled','');try{const f=await getFile(n);await dl.save({filename:n,data:f});toast('Pronto: '+n)}catch(e){const c=e&&e.code;if(c&&c!=='declined')toast(c==='rate_limited'?'Aguarde um instante e tente de novo.':'Abra este link no Safari para salvar.')}finally{btn&&btn.removeAttribute('disabled')}return}
 if(GAL(n)){if(FC[n]){if(!shareNow([FC[n]])){aDown(n,FC[n])}return}
  const l=btn&&btn.textContent;if(btn)btn.textContent='Preparando…';try{await getFile(n)}catch(e){if(btn)btn.textContent=l;toast('Não deu para baixar. Verifique a internet.');return}
  if(btn){btn.textContent='Toque para salvar';setTimeout(()=>{if(btn.textContent==='Toque para salvar')btn.textContent=l},8000)}toast('Pronto! Toque de novo para salvar na galeria.');return}
 try{aDown(n,await getFile(n))}catch(e){toast('Não deu para baixar agora.')}}
async function saveMany(names,btn){const dl=await getDl();names=names.filter(Boolean);
 if(dl){let i=0;for(const n of names){btn.textContent='Salvando '+(++i)+' de '+names.length;try{await dl.save({filename:n,data:await getFile(n)})}catch(e){if(e&&e.code==='declined'){btn.textContent='Continuar';return}}}btn.textContent='Salvo ✓';return}
 const g=names.filter(GAL);if(g.every(n=>FC[n])){if(!shareNow(g.map(n=>FC[n])))for(const n of g)aDown(n,FC[n]);return}
 const l=btn.textContent;let i=0;for(const n of g){btn.textContent='Preparando '+(++i)+' de '+g.length;try{await getFile(n)}catch(e){}}btn.textContent='Toque para salvar '+g.length;toast('Tudo pronto! Toque de novo para salvar.')}
const io='IntersectionObserver' in window&&!window.claude?new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){const n=en.target.dataset.pf;if(n&&/\.(jpg|png)$/.test(n))getFile(n).catch(()=>{});io.unobserve(en.target)}}),{rootMargin:'300px'}):null;
function watch(){if(io)document.querySelectorAll('[data-pf]').forEach(e=>{if(!e._w){e._w=1;io.observe(e)}})}
/* ---------- visualizador ---------- */
let VL=[],VI=0;const vw=$('#vw');
function openV(list,i){VL=list;VI=i;drawV();vw.hidden=false;document.body.style.overflow='hidden'}
function closeV(){vw.hidden=true;vw.innerHTML='';document.body.style.overflow=''}
function drawV(){const it=VL[VI];if(!window.claude&&GAL(it.f))getFile(it.f).catch(()=>{});
 const media=it.t==='vid'?`<video src="dl/${E(it.f)}" ${it.poster?`poster="${E(it.poster)}"`:''} controls autoplay playsinline></video>`:it.kit?`<div class="kbg ${it.bg==='chk'?'chk':''}" style="${it.bg&&it.bg!=='chk'?'background:'+E(it.bg):''}${it.full?';padding:0':''}"><img src="dl/${E(it.pv||it.f)}" alt=""></div>`:`<img src="dl/${E(it.f)}" alt="">`;
 const txt=it.cap||it.tip||'';
 vw.innerHTML=`<div class="vt"><button class="x" id="vx" aria-label="Fechar">✕</button><span class="cn">${VL.length>1?(VI+1)+' de '+VL.length:''}</span><span class="nv">${VL.length>1?'<button id="vp" aria-label="Anterior">‹</button><button id="vn" aria-label="Próxima">›</button>':''}</span></div>
 <div class="vm" id="vm">${media}</div>
 <div class="vb">${it.meta?`<span class="meta">${E(it.meta)}</span>`:''}<h3>${E(it.n||'')}</h3>${txt?`<div class="tx" id="vtx">${E(txt)}</div>${txt.length>180?'<button class="more" id="vmore">Ver legenda completa</button>':''}`:''}
 <div class="acts"><button class="btn" id="vs">${it.t==='vid'?'Salvar vídeo':'Salvar na galeria'}</button>${it.cap?'<button class="btn ghost" id="vc">Copiar legenda</button>':''}${it.svg?'<button class="btn ghost" id="vsvg">Baixar SVG</button>':''}</div>
 ${it.t==='img'&&!it.kit?'<p class="hint">Dica: no Safari, segure o dedo na imagem e toque em Salvar na Fotos.</p>':''}</div>`;
 $('#vx').onclick=closeV;if($('#vp')){$('#vp').onclick=()=>{VI=(VI-1+VL.length)%VL.length;drawV()};$('#vn').onclick=()=>{VI=(VI+1)%VL.length;drawV()}}
 $('#vs').onclick=e=>saveOne(it.f,e.currentTarget);if($('#vc'))$('#vc').onclick=()=>copy(it.cap);if($('#vsvg'))$('#vsvg').onclick=e=>saveOne(it.svg,e.currentTarget);
 if($('#vmore'))$('#vmore').onclick=e=>{$('#vtx').classList.add('open');e.currentTarget.remove()};
 let x0=null;const m=$('#vm');m.ontouchstart=e=>{x0=e.touches[0].clientX};m.ontouchend=e=>{if(x0===null||VL.length<2)return;const dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>50){VI=(VI+(dx<0?1:-1)+VL.length)%VL.length;drawV()}x0=null}}
document.addEventListener('keydown',e=>{if(vw.hidden)return;if(e.key==='Escape')closeV();if(e.key==='ArrowRight'&&VL.length>1){VI=(VI+1)%VL.length;drawV()}if(e.key==='ArrowLeft'&&VL.length>1){VI=(VI-1+VL.length)%VL.length;drawV()}});
function copy(t){if(navigator.clipboard)navigator.clipboard.writeText(t).then(()=>toast('Legenda copiada ✓'),()=>toast('Não deu para copiar. Segure o dedo no texto.'));else toast('Segure o dedo no texto para copiar.')}
/* ---------- helpers de tela ---------- */
const thumbSrc=it=>it.t==='vid'?(it.poster||''):'dl/'+it.f;
const CATN={conteudo:'Conteúdo',natal:'Natal em prata',anonovo:'Ano Novo',estilos:'Estilos',carrossel:'Carrossel',feed:'Feed da marca',stories:'Stories'};
/* ---------- AGENDA ---------- */
const P=DATA.PLAN;const now=new Date();const tk=String(now.getDate()).padStart(2,'0')+'/'+String(now.getMonth()+1).padStart(2,'0');
let SEL=(P.find(p=>p.k===tk&&p.y===now.getFullYear())||P[0]).k,MI=null;
const SPECIAL={'24/12':1,'25/12':1,'31/12':1,'01/01':1};
function dayItems(p){const kinds=['Feed','Stories','Extra'];return p.items.map((it,i)=>({...it,n:it.cap?(it.cap.split('\n')[0]).replace(/[^\p{L}\p{N} ,.!?·]/gu,'').trim():(it.lab||kinds[i]),kind:kinds[i],meta:kinds[i]+(it.lab&&it.lab!==kinds[i]?' · '+it.lab:'')+' · '+p.k}))}
function agenda(){const p=P.find(x=>x.k===SEL);const dt=new Date(p.y,p.m,p.d);const items=dayItems(p);if(MI===null)MI=p.y*12+p.m;
 const months=[...new Set(P.map(x=>x.y*12+x.m))];const ym=MI,y=Math.floor(ym/12),m=ym%12,first=new Date(y,m,1);let cells='';for(const w of ['D','S','T','Q','Q','S','S'])cells+=`<span class="wd">${w}</span>`;
 for(let i=0;i<first.getDay();i++)cells+='<span></span>';const last=new Date(y,m+1,0).getDate();
 for(let d=1;d<=last;d++){const k=String(d).padStart(2,'0')+'/'+String(m+1).padStart(2,'0');const q=P.find(x=>x.k===k&&x.y===y);cells+=q?`<button class="mc${k===SEL?' on':''}" data-k="${k}"><img src="${E(thumbSrc(q.items[0]))}" alt="" loading="lazy"><b>${d}</b></button>`:`<span class="mc off"><b>${d}</b></span>`}
 app.innerHTML=`<section class="view wrap"><p class="eyb">Agenda de postagens</p><h1 class="h1">O que postar <i>hoje</i></h1>
 <div class="strip" id="strip">${P.map(q=>{const d=new Date(q.y,q.m,q.d);return `<button class="chipd${q.k===SEL?' on':''}${q.k===tk?' today':''}" data-k="${q.k}">${SPECIAL[q.k]?'<i class="sp"></i>':''}<small>${SEM[d.getDay()].slice(0,3)}</small><b>${q.d}</b></button>`}).join('')}</div>
 <div class="dayh"><div><p class="eyb">${p.k===tk?'Hoje · ':''}${MES[p.m]} ${p.y}</p><h2>${SEM[dt.getDay()]}, ${p.d}</h2></div><button class="btn sm" id="s3">Salvar os 3</button></div>
 <div class="cards">${items.map((it,i)=>`<article class="pc"><button class="med" data-i="${i}" data-pf="${E(it.t==='img'?it.f:'')}"><img src="${E(thumbSrc(it))}" alt="" loading="lazy"><span class="tag ${i===0?'dk':''}">${E(it.kind)}</span>${it.t==='vid'?'<span class="play"></span>':''}</button>
  <div class="pcb"><h3>${E(it.meta.split(' · ').slice(0,2).join(' · '))}</h3><p>${E((it.cap||it.tip||'').split('\n').filter(Boolean)[0]||'')}</p><div class="row"><button class="btn ghost sm" data-i="${i}">Ver e legenda</button><button class="btn sm" data-s="${i}">Salvar</button></div></div></article>`).join('')}</div>
 <div class="month"><div class="mh"><h3>${MES[m].replace(/^./,c=>c.toUpperCase())} ${y}</h3><div class="nav"><button id="mp" ${ym===months[0]?'disabled':''} aria-label="Mês anterior">‹</button><button id="mn" ${ym===months[months.length-1]?'disabled':''} aria-label="Próximo mês">›</button></div></div><div class="mg">${cells}</div></div></section>`;
 app.querySelectorAll('[data-k]').forEach(b=>b.onclick=()=>{SEL=b.dataset.k;const q=P.find(x=>x.k===SEL);MI=q.y*12+q.m;agenda();scrollTo({top:0,behavior:'smooth'})});
 app.querySelectorAll('[data-i]').forEach(b=>b.onclick=()=>openV(items,+b.dataset.i));app.querySelectorAll('[data-s]').forEach(b=>b.onclick=()=>saveOne(items[+b.dataset.s].f,b));
 $('#s3').onclick=e=>saveMany(items.map(x=>x.f),e.currentTarget);
 $('#mp').onclick=()=>{MI--;agenda()};$('#mn').onclick=()=>{MI++;agenda()};
 const on=$('#strip .on');if(on)on.scrollIntoView({inline:'center',block:'nearest'});if(!window.claude)items.forEach(it=>it.t==='img'&&getFile(it.f).catch(()=>{}));watch()}
/* ---------- POSTS ---------- */
let PF='conteudo';
function posts(){const cats=['conteudo','natal','anonovo','estilos','carrossel','stories','feed'];const list=DATA.posts.filter(x=>x.c===PF).map(x=>({...x,meta:CATN[x.c]+(x.d?' · '+x.d:'')}));
 const r=PF==='stories'?'9/16':'4/5';
 app.innerHTML=`<section class="view wrap"><p class="eyb">Biblioteca</p><h1 class="h1">Posts <i>prontos</i></h1><p class="sub">Toque numa arte para ver grande, copiar a legenda e salvar.</p>
 <div class="chips">${cats.map(c=>`<button class="chip${c===PF?' on':''}" data-c="${c}">${CATN[c]}<small>${DATA.posts.filter(x=>x.c===c).length}</small></button>`).join('')}</div>
 <div class="bar"><p>${list.length} ${PF==='stories'?'stories':'artes'}${PF==='carrossel'?' · poste na ordem, juntos':''}${PF==='conteudo'?' · uma por dia, de 29/11 a 31/12':''}</p><button class="btn ghost sm" id="sall">Salvar todos</button></div>
 <div class="grid">${list.map((x,i)=>`<button class="th" style="aspect-ratio:${r}" data-i="${i}" data-pf="${E(x.t==='img'?x.f:'')}"><img src="${E(thumbSrc(x))}" alt="${E(x.n)}" loading="lazy">${x.d?`<span class="dt">${x.d}</span>`:''}${x.t==='vid'?'<span class="play"></span>':''}</button>`).join('')}</div></section>`;
 app.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>{PF=b.dataset.c;posts()});app.querySelectorAll('.th').forEach(b=>b.onclick=()=>openV(list,+b.dataset.i));
 $('#sall').onclick=e=>saveMany(list.map(x=>x.f),e.currentTarget);watch()}
/* ---------- VÍDEOS ---------- */
function videos(){const G=[['som','Reels com som','Som próprio, sem direitos autorais. Prontos para postar.'],['logo','Logo em movimento','Sem som: escolha a música no Instagram.'],['antes','Antes e depois','Modelo, transição, encerramento e etiquetas para montar com os vídeos da Nathalia no CapCut.']];
 app.innerHTML=`<section class="view wrap"><p class="eyb">Vídeos</p><h1 class="h1">Reels e <i>animações</i></h1>${G.map(([c,n,d])=>{const l=DATA.vids.filter(x=>x.c===c).map(x=>({...x,meta:n}));return `<div class="grp"><h2>${n}</h2><p>${d}</p><div class="g2">${l.map((x,i)=>`<div><button class="th" style="aspect-ratio:${x.t==='img'?'1/1':'9/16'};${x.dark?'background:#4a4a4e;padding:12%':''}" data-g="${c}" data-i="${i}"><img src="${E(thumbSrc(x)||'')}" alt="" loading="lazy" style="${x.dark?'object-fit:contain':''}">${x.t==='vid'?'<span class="play"></span>':''}</button><p class="cap1">${E(x.n)}</p></div>`).join('')}</div></div>`}).join('')}</section>`;
 app.querySelectorAll('.th').forEach(b=>b.onclick=()=>{const c=b.dataset.g;const l=DATA.vids.filter(x=>x.c===c).map(x=>({...x,meta:G.find(g=>g[0]===c)[1]}));openV(l,+b.dataset.i)})}
/* ---------- MARCA ---------- */
function marca(){const M=DATA.M;
 app.innerHTML=`<section class="view wrap"><div class="hero"><img src="dl/nathalia-matos-logo-principal-premium.svg" alt="Nathalia Matos Lash Design"><p class="sub" style="margin:0">Todos os arquivos da marca. Toque para ver e baixar em PNG ou SVG.</p></div>
 <div class="jump">${[...M.map(s=>[s.id,s.n]),['cores','Cores'],['fontes','Fontes'],['papelaria','Papelaria'],['regras','Regras']].map(([id,n])=>`<a class="chip" href="#marca" data-j="${id}">${n}</a>`).join('')}</div>
 ${M.map((s,si)=>`<div class="grp" id="m-${s.id}"><h2>${s.n}</h2><p>${E(s.d)}</p><div class="kg">${s.it.map((x,i)=>`<button class="kt" data-s="${si}" data-i="${i}"><div class="pv ${x.bg==='chk'?'chk':''} ${x.full?'full':''}" style="${x.bg&&x.bg!=='chk'?'background:'+E(x.bg):''}"><img src="dl/${E(x.pv)}" alt="" loading="lazy"></div><span>${E(x.n)}</span></button>`).join('')}</div></div>`).join('')}
 <div class="grp" id="m-cores"><h2>Cores</h2><p>Grafite e prata são a base. O dourado aparece pouco, só nos detalhes. Toque para copiar o código.</p><div class="sw">${DATA.cores.map(([n,h,u])=>`<button class="swc" data-hex="${h}"><i style="background:${n==='Prata'?'linear-gradient(110deg,#8E8E93,#E4E4E7 50%,#8E8E93)':h}"></i><span><b>${n}</b> <code>${h}</code><br>${u}</span></button>`).join('')}</div></div>
 <div class="grp" id="m-fontes"><h2>Fontes</h2><p>Todas gratuitas no Google Fonts e no Canva.</p>
 <div class="ty"><div style="font:500 52px/1 var(--display)">Aa Bb Cc</div><small>Cormorant Garamond · títulos e frases</small></div>
 <div class="ty"><div style="font:400 54px/1.1 var(--sig)">Nathalia Matos</div><small>Mrs Saint Delafield · só para o nome</small></div>
 <div class="ty"><div style="font:300 20px/1.5 var(--body)">Extensão de cílios, volume brasileiro e lash lifting.</div><small>Jost Light · textos e rótulos em caixa alta espaçada</small></div></div>
 <div class="grp" id="m-papelaria"><h2>Papelaria</h2><p>PDFs com 3 mm de sangria, prontos para a gráfica.</p>${DATA.papel.map((p,pi)=>`<div class="pp"><div class="im"><button data-pp="${pi}" data-w="fr"><img src="dl/${E(p.fr)}" alt="" loading="lazy"></button><button data-pp="${pi}" data-w="vs"><img src="dl/${E(p.vs)}" alt="" loading="lazy"></button></div><div class="tx"><p class="eyb">${E(p.s)} · frente e verso</p><h3>${E(p.n)}</h3><p>${E(p.d)}</p><button class="btn sm" data-pdf="${E(p.pdf)}">Baixar PDF da gráfica</button></div></div>`).join('')}</div>
 <div class="grp" id="m-regras"><h2>Regras de uso</h2><ul class="rules"><li><b>Respiro:</b> deixe espaço livre em volta do logo, do tamanho de um quarto da altura do N.</li><li><b>Tamanho mínimo:</b> 3 cm no impresso e 180 px na tela. Abaixo disso, use o traço reforçado ou o monograma.</li><li><b>Não faça:</b> esticar, girar, mudar as cores, colocar sombra ou usar a versão escura em fundo escuro.</li><li><b>Sobre foto:</b> o logo fica sempre embaixo, nunca sobre o rosto.</li></ul></div></section>`;
 app.querySelectorAll('.kt').forEach(b=>b.onclick=()=>{const s=M[+b.dataset.s];openV(s.it.map(x=>({...x,kit:1,meta:s.n})),+b.dataset.i)});
 app.querySelectorAll('[data-j]').forEach(a=>a.onclick=e=>{e.preventDefault();const t=document.getElementById('m-'+a.dataset.j);if(t)scrollTo({top:t.getBoundingClientRect().top+scrollY-70,behavior:'smooth'})});
 app.querySelectorAll('.swc').forEach(b=>b.onclick=()=>{const h=b.dataset.hex;navigator.clipboard?navigator.clipboard.writeText(h).then(()=>toast('Cor '+h+' copiada'),()=>toast('Código: '+h)):toast('Código: '+h)});
 app.querySelectorAll('[data-pp]').forEach(b=>b.onclick=()=>{const p=DATA.papel[+b.dataset.pp];const l=[{f:p.fr,t:'img',n:p.n+' · frente',meta:'Papelaria'},{f:p.vs,t:'img',n:p.n+' · verso',meta:'Papelaria'}];openV(l,b.dataset.w==='fr'?0:1)});
 app.querySelectorAll('[data-pdf]').forEach(b=>b.onclick=()=>saveOne(b.dataset.pdf,b))}
/* ---------- rotas ---------- */
const V={agenda,posts,videos,marca};
function route(){const v=(location.hash||'#agenda').slice(1);const f=V[v]||agenda;document.querySelectorAll('.tabs a').forEach(a=>a.classList.toggle('on',a.dataset.v===(V[v]?v:'agenda')));closeV();f();if(v!=='marca')scrollTo(0,0)}
addEventListener('hashchange',route);route();
/* baixar tudo (computador) */
$('#tall').onclick=async e=>{const b=e.currentTarget;if(!window.JSZip){toast('Abra no computador para baixar tudo.');return}if(!confirm||true){}b.disabled=true;const z=new JSZip();let i=0;for(const n of DATA.ALL){b.textContent=(++i)+'/'+DATA.ALL.length;try{const r=await fetch('dl/'+n);z.file(n,await r.blob())}catch(x){}}b.textContent='Compactando…';const blob=await z.generateAsync({type:'blob'});b.disabled=false;b.textContent='Baixar tudo';const dl=await getDl();if(dl){try{await dl.save({filename:'nathalia-matos-identidade.zip',data:blob})}catch(x){}}else aDown('nathalia-matos-identidade.zip',blob)};
