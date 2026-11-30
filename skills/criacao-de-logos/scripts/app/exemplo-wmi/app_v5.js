/* ---------- v5: filtros (Tudo primeiro, pílula marcada, nunca troca de aba), zoom na tela cheia ---------- */
function zoomable(m){if(!m)return;const el=m.querySelector('img,.kbg');let s=1,tx=0,ty=0,d0=0,s0=1,last=0,px=0,py=0,sx=null;const pts=new Map();
 const ap=()=>{if(!el)return;el.style.transform=`translate(${tx}px,${ty}px) scale(${s})`};
 if(el){el.style.transition='transform .2s';el.draggable=false}
 m.addEventListener('pointerdown',e=>{try{m.setPointerCapture(e.pointerId)}catch(_){}pts.set(e.pointerId,{x:e.clientX,y:e.clientY});if(el)el.style.transition='none';
  if(pts.size===2){const [a,b]=[...pts.values()];d0=Math.hypot(a.x-b.x,a.y-b.y)||1;s0=s;sx=null}else if(pts.size===1){px=e.clientX;py=e.clientY;sx=e.clientX}});
 m.addEventListener('pointermove',e=>{const p=pts.get(e.pointerId);if(!p)return;pts.set(e.pointerId,{x:e.clientX,y:e.clientY});if(!el)return;
  if(pts.size===2){const [a,b]=[...pts.values()];s=Math.min(5,Math.max(1,s0*Math.hypot(a.x-b.x,a.y-b.y)/d0));if(s===1){tx=0;ty=0}ap()}
  else if(s>1){tx+=e.clientX-p.x;ty+=e.clientY-p.y;ap()}});
 const up=e=>{if(!pts.has(e.pointerId))return;pts.delete(e.pointerId);if(el)el.style.transition='transform .2s';if(pts.size)return;
  const now=Date.now(),mv=Math.abs(e.clientX-px)+Math.abs(e.clientY-py);
  if(el&&mv<12&&now-last<320){if(s>1){s=1;tx=0;ty=0}else{s=2.5;const r=el.getBoundingClientRect();tx=(r.left+r.width/2-e.clientX)*1.5;ty=(r.top+r.height/2-e.clientY)*1.5}ap();last=0;sx=null;return}
  last=mv<12?now:0;
  if(s===1&&sx!==null&&VL.length>1){const dx=e.clientX-sx;if(Math.abs(dx)>60){VI=(VI+(dx<0?1:-1)+VL.length)%VL.length;drawV();return}}sx=null};
 m.addEventListener('pointerup',up);m.addEventListener('pointercancel',up);
 m.addEventListener('wheel',e=>{if(!el||!e.ctrlKey)return;e.preventDefault();s=Math.min(5,Math.max(1,s*(e.deltaY<0?1.12:.9)));if(s===1){tx=0;ty=0}ap()},{passive:false})}
/* POSTS */
const PCATS=[['tudo','Tudo'],['carrossel','Carrossel'],['feed','Feed da marca'],['pos-colecao','Pôsteres · coleção'],['pos-foto','Pôsteres · com foto'],['pos-frase','Pôsteres · frase'],['pos-data','Pôsteres · data'],['conteudo','Conteúdo'],['humor','Humor'],['datas','Datas'],['estilos','Estilos'],['stories','Stories'],['destaques','Destaques'],['mockups','Mockups']];

const RAT=c=>(c==='stories'||c==='destaques')?'9/16':'4/5';
function thumbs(list,key,lim){return `<div class="grid" data-grp="${key}">${list.map((x,i)=>`<button type="button" class="th${i>=lim?' hid':''}" style="aspect-ratio:${RAT(x.c)}" data-k2="${key}" data-i="${i}" data-pf="${E(x.t==='img'?x.f:'')}"><img src="${E(thumbSrc(x))}" alt="${E(x.n)}" loading="lazy">${x.d?`<span class="dt">${x.d}</span>`:''}${x.t==='vid'?'<span class="play"></span>':''}</button>`).join('')}</div>${list.length>lim?`<button type="button" class="mais" data-more="${key}">+ ver todas (${list.length})</button>`:''}`}
function chipRow(id,cats,cur,count){return `<div class="chips" id="${id}">${cats.map(([c,n])=>`<button type="button" class="chip${c===cur?' on':''}" aria-pressed="${c===cur}" data-c="${c}">${n}<small>${count(c)}</small></button>`).join('')}</div>`}
function bindChips(id,set){const ch=document.getElementById(id);if(!ch)return;ch.addEventListener('click',e=>{const b=e.target.closest('[data-c]');if(!b)return;e.preventDefault();e.stopPropagation();set(b.dataset.c)})}
function keepChips(id,fn){const o=document.getElementById(id),sl=o?o.scrollLeft:0;fn();const n=document.getElementById(id);if(n){n.scrollLeft=sl;const on=n.querySelector('.on');if(on){const r=on.getBoundingClientRect(),R=n.getBoundingClientRect();if(r.left<R.left||r.right>R.right)n.scrollLeft+=r.left-R.left-16}}}
function posts(){const all=DATA.posts.map(x=>({...x,meta:CATN[x.c]+(x.d?' · '+x.d:'')}));const L={};
 const cnt=c=>c==='tudo'?all.length:all.filter(x=>x.c===c).length;let body;
 if(PF==='tudo')body=PCATS.slice(1).map(([c,n])=>{const l=L[c]=all.filter(x=>x.c===c);return `<div class="grp"><div class="gh"><h2>${n}</h2><span class="gc">${l.length}</span></div>${thumbs(l,c,6)}</div>`}).join('');
 else{const l=L[PF]=all.filter(x=>x.c===PF);body=`<div class="bar"><p>${l.length} ${PF==='stories'?'stories':PF==='destaques'?'capas':'artes'}${PF==='datas'?' · poste no dia marcado':''}</p><button type="button" class="btn ghost sm" id="sall">Salvar todos</button></div>${thumbs(l,PF,12)}`}
 app.innerHTML=`<section class="view wrap"><p class="eyb">Biblioteca</p><h1 class="h1">Posts <i>prontos</i></h1><p class="sub">Toque numa arte para ver grande, ampliar, copiar a legenda e salvar.</p>${chipRow('pchips',PCATS,PF,cnt)}${body}</section>`;
 bindChips('pchips',c=>{if(c===PF)return;PF=c;keepChips('pchips',posts)});
 app.querySelectorAll('.th[data-k2]').forEach(b=>b.onclick=e=>{e.preventDefault();openV(L[b.dataset.k2],+b.dataset.i)});
 const sa=$('#sall');if(sa)sa.onclick=e=>saveMany(L[PF].map(x=>x.f),e.currentTarget);bindMais();watch()}
/* VÍDEOS */
const VG=[['som','Reels com som','Som próprio, sem direitos autorais. Prontos para postar.'],['antes','Antes e depois da logo','Reposicionamento: a logo antiga vira a nova.'],['logo','Logo em movimento · 9:16','Para stories e reels. Sem som: escolha a música no Instagram.'],['feed45','Logo em movimento · 4:5','Para o feed, no tamanho certo do Instagram.'],['transp','Fundo transparente','Logo animada sem fundo (WEBM) para colocar por cima dos seus vídeos no CapCut. Toque para baixar.']];
let VF='tudo';
function videos(){const cats=[['tudo','Tudo'],...VG.map(g=>[g[0],g[0]==='som'?'Reels':g[0]==='antes'?'Antes e depois':g[0]==='logo'?'Logo 9:16':g[0]==='feed45'?'Logo 4:5':'Transparente'])];
 const cnt=c=>c==='tudo'?DATA.vids.length:DATA.vids.filter(x=>x.c===c).length;const lim=VF==='tudo'?LIM:999;
 const grp=([c,n,d])=>{const l=DATA.vids.filter(x=>x.c===c);
  if(c==='transp')return `<div class="grp" data-grp="v${c}"><div class="gh"><h2>${n}</h2><span class="gc">${l.length}</span></div><p>${d}</p><div class="vl">${l.map((x,i)=>`<button type="button" class="vi${i>=lim?' hid':''}" data-tf="${E(x.f)}"><span class="nm">${E(x.n)}</span><span class="bg" style="--c:#0791AA">WEBM</span></button>`).join('')}</div>${l.length>lim?maisBtn(l.length,'v'+c):''}</div>`;
  return `<div class="grp" data-grp="v${c}"><div class="gh"><h2>${n}</h2><span class="gc">${l.length}</span></div><p>${d}</p><div class="g2">${l.map((x,i)=>`<div class="${i>=lim?'hid':''}"><button type="button" class="th" style="aspect-ratio:${x.r||'9/16'}" data-g="${c}" data-i="${i}"><img src="${E(thumbSrc(x)||'')}" alt="" loading="lazy"><span class="play"></span></button><p class="cap1">${E(x.n)}</p></div>`).join('')}</div>${l.length>lim?maisBtn(l.length,'v'+c):''}</div>`};
 app.innerHTML=`<section class="view wrap"><p class="eyb">Vídeos</p><h1 class="h1">Reels e <i>animações</i></h1>${chipRow('vchips',cats,VF,cnt)}${VG.filter(g=>VF==='tudo'||g[0]===VF).map(grp).join('')}</section>`;
 bindChips('vchips',c=>{if(c===VF)return;VF=c;keepChips('vchips',videos)});bindMais();
 app.querySelectorAll('.th[data-g]').forEach(b=>b.onclick=e=>{e.preventDefault();const c=b.dataset.g;const l=DATA.vids.filter(x=>x.c===c).map(x=>({...x,meta:VG.find(g=>g[0]===c)[1]}));openV(l,+b.dataset.i)});
 app.querySelectorAll('[data-tf]').forEach(b=>b.onclick=e=>{e.preventDefault();saveOne(b.dataset.tf,b)})}
/* MARCA: atalhos são filtros dentro da aba */
let MF='tudo';
function marcaF(){document.querySelectorAll('#mchips [data-j]').forEach(b=>{const on=b.dataset.j===MF;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});
 document.querySelectorAll('.view .grp[id^="m-"]').forEach(g=>{g.hidden=!(MF==='tudo'||g.id==='m-'+MF)})}

/* Início: padrão só com marcas INTEIRAS, longe da logo, dos textos, dos botões e das bordas */
function padraoInicio(){const v=document.querySelector('.ini-v');if(!v)return;let L=v.querySelector('.pat');if(L)L.remove();L=document.createElement('div');L.className='pat';v.prepend(L);
 const R=v.getBoundingClientRect(),W=R.width,H=v.scrollHeight,mw=34,mh=8,gx=70,gy=56,pad=12;
 const lw=v.querySelector('.lw').getBoundingClientRect(),cx=lw.left+lw.width/2-R.left,cy=lw.top+lw.height/2-R.top,rr=lw.width/2+44;
 const rect=e=>{if(e.matches('.bv,.ihero .sub,.porNyde .rot,.inum')){const g=document.createRange();g.selectNodeContents(e);return g.getBoundingClientRect()}return e.getBoundingClientRect()};const boxes=[...v.querySelectorAll('.porNyde .rot,.porNyde img,.fio,.bv,.ihero .sub,.ib,.inum')].map(e=>{const b=rect(e);return [b.left-R.left-12,b.top-R.top-12,b.right-R.left+12,b.bottom-R.top+12]});
 const vw=document.documentElement.clientWidth;let html='';
 for(let r=0;r*gy<H;r++)for(let c=-1;c*gx<W+gx;c++){const x=c*gx+(r%2?gx/2:0)+(W%gx)/2,y=r*gy+20;
  const ax=x+R.left;if(ax<pad||ax+mw>vw-pad||y+mh>H-pad)continue;
  if(Math.hypot(Math.max(x,Math.min(cx,x+mw))-cx,Math.max(y,Math.min(cy,y+mh))-cy)<rr)continue;
  if(boxes.some(b=>x<b[2]&&x+mw>b[0]&&y<b[3]&&y+mh>b[1]))continue;
  html+=`<img src="img/marca-wmi.png" alt="" style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px">`}
 L.innerHTML=html}
addEventListener('resize',()=>{if(document.body.classList.contains('ini'))padraoInicio()});
