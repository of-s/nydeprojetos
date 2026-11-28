# Versões em HTML + CSS + JS puro (sem bibliotecas)

Para páginas de arquivo único. Cole a **Base** uma vez e depois só os itens escolhidos. Ajuste as cores à paleta do projeto.

## Base (sempre)

```html
<style>
:root{--ease:cubic-bezier(.19,1,.22,1);--ink:#1C1C1D;--paper:#F7F7F5}
@media (prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important}}
</style>
<script>
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const FINE = matchMedia('(pointer: fine)').matches;
// Dispara a classe .in quando o elemento entra na tela (usado por 8, 9, 10, 11)
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target) } }), { rootMargin: '0px 0px -12% 0px' });
document.querySelectorAll('[data-reveal]').forEach(el => io.observe(el));
</script>
```

## 1. Tela de carregamento

```html
<div id="pre"><span id="preN">0</span></div>
<style>
#pre{position:fixed;inset:0;z-index:999;background:var(--ink);color:var(--paper);display:flex;align-items:flex-end;justify-content:flex-end;padding:6vw;font-size:clamp(64px,14vw,180px);font-weight:200;transition:clip-path 1.2s var(--ease);clip-path:inset(0 0 0 0)}
#pre.out{clip-path:inset(0 0 100% 0)}
</style>
<script>
(()=>{const n=document.getElementById('preN'),p=document.getElementById('pre');let v=0,t0=performance.now();
function f(t){v=Math.min(100,Math.round(((t-t0)/1600)**.7*100));n.textContent=v;v<100?requestAnimationFrame(f):setTimeout(()=>{p.classList.add('out');document.documentElement.classList.add('ready');setTimeout(()=>p.remove(),1300)},250)}
requestAnimationFrame(f)})();
</script>
```
Use `html.ready` para disparar as animações da abertura (2, 3, 4).

## 2. Foto revelada + 3. Aproximação lenta

```html
<div class="hero-img"><img src="foto.jpg" alt=""></div>
<style>
.hero-img{overflow:hidden;clip-path:inset(18% 22% 18% 22%);transition:clip-path 1.6s var(--ease)}
.ready .hero-img{clip-path:inset(0 0 0 0)}
.hero-img img{width:100%;height:100%;object-fit:cover;transform:scale(1);transition:transform 10s ease-out}
.ready .hero-img img{transform:scale(1.22)}
</style>
```

## 4. Textos em sequência / 8. Textos revelados ao rolar

```html
<h1 class="lines" data-reveal><span><i>uma marca</i></span><span><i><b>memorável</b></i></span></h1>
<style>
.lines>span{display:block;overflow:hidden;padding-bottom:.08em}
.lines i{display:block;font-style:normal;transform:translateY(110%) rotate(2.5deg);transform-origin:top left;transition:transform 1.25s var(--ease)}
.lines.in i,.ready .lines.hero i{transform:none}
.lines>span:nth-child(2) i{transition-delay:.09s}.lines>span:nth-child(3) i{transition-delay:.18s}
</style>
```
Na abertura use a classe `hero` (dispara com `.ready`); no resto, `data-reveal`.

## 5. Indicador "role"

```html
<span class="scroll-hint"></span>
<style>
.scroll-hint{display:block;width:1px;height:40px;background:currentColor;opacity:.7;animation:hint 2.2s var(--ease) infinite}
@keyframes hint{0%{transform:scaleY(0);transform-origin:top}45%{transform:scaleY(1);transform-origin:top}55%{transform:scaleY(1);transform-origin:bottom}100%{transform:scaleY(0);transform-origin:bottom}}
</style>
```

## 6. Rolagem suave

```html
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script>
<script>if(!RM){const l=new Lenis({lerp:.09});(function r(t){l.raf(t);requestAnimationFrame(r)})(0)}</script>
```
Em artifact, prefira não usar (o visualizador já tem rolagem própria).

## 7. Profundidade (parallax)

```html
<script>
const px=[...document.querySelectorAll('[data-speed]')];
if(!RM)addEventListener('scroll',()=>{const y=scrollY;px.forEach(el=>el.style.transform=`translateY(${y*el.dataset.speed}px)`)},{passive:true});
</script>
```
Ex.: `<img data-speed=".18">` e `<div data-speed=".4" class="hero-text">`. Para o texto sumir: `el.style.opacity = 1 - y/(innerHeight*.6)`.

## 9. Blocos que surgem

```html
<style>[data-reveal].fade{opacity:0;transform:translateY(40px);transition:opacity 1.1s var(--ease),transform 1.1s var(--ease)}[data-reveal].fade.in{opacity:1;transform:none}</style>
```
Uso: `<div class="fade" data-reveal>`.

## 10. Imagens reveladas

```html
<style>.img-rev{clip-path:inset(100% 0 0 0);transition:clip-path 1.4s var(--ease)}.img-rev.in{clip-path:inset(0)}</style>
```
Uso: `<figure class="img-rev" data-reveal>`.

## 11. Linha que se desenha

```html
<style>.draw{height:1px;background:currentColor;opacity:.2;transform:scaleX(0);transform-origin:left;transition:transform 1.4s var(--ease)}.draw.in{transform:scaleX(1)}</style>
```
Uso: `<div class="draw" data-reveal></div>`.

## 12. Faixa de palavras infinita

```html
<div class="mq"><div class="mq-t"><span>Sites · Identidade visual · Landing pages · </span><span>Sites · Identidade visual · Landing pages · </span></div></div>
<style>
.mq{overflow:hidden;white-space:nowrap;font-size:clamp(40px,8vw,110px);font-weight:300}
.mq-t{display:inline-flex;animation:mq 38s linear infinite}.mq-t span{padding-right:.5em}
@keyframes mq{to{transform:translateX(-50%)}}
</style>
<script>
(()=>{const m=document.querySelector('.mq');let last=scrollY,sk=0;
(function f(){const v=scrollY-last;last=scrollY;sk+=(Math.max(-6,Math.min(6,-v*.15))-sk)*.08;m.style.transform=`skewX(${sk}deg)`;requestAnimationFrame(f)})()})();
</script>
```

## 13. Formas flutuantes

```html
<div class="shapes" aria-hidden="true"><i style="left:8%;--s:.35;--r:.12"></i><i style="left:78%;--s:.22;--r:-.08"></i><i style="left:46%;--s:.5;--r:.05"></i></div>
<style>
.shapes{position:fixed;inset:0;pointer-events:none;z-index:1}
.shapes i{position:absolute;top:0;width:60px;height:60px;border:1px solid currentColor;opacity:.12;border-radius:50%}
.shapes i:nth-child(2){border-radius:0}.shapes i:nth-child(3){width:40px;height:40px;border-radius:40% 0}
</style>
<script>
if(!RM){const sh=[...document.querySelectorAll('.shapes i')],H=()=>innerHeight+120;
addEventListener('scroll',()=>sh.forEach((el,i)=>{const s=+getComputedStyle(el).getPropertyValue('--s'),r=+getComputedStyle(el).getPropertyValue('--r');
const y=((i*.33*H()-scrollY*s)%H()+H())%H()-60;el.style.transform=`translateY(${y}px) rotate(${scrollY*r}deg)`}),{passive:true});dispatchEvent(new Event('scroll'))}
</script>
```

## 14. Traço lateral

```html
<svg class="sline" viewBox="0 0 40 1000" preserveAspectRatio="none" aria-hidden="true"><path id="slp" d="M20 0 C34 80,6 140,20 220 S36 330,14 420 S4 520,26 600 S36 720,16 800 S10 920,20 1000" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="1.2" vector-effect="non-scaling-stroke"/></svg>
<style>.sline{position:fixed;right:12px;top:0;height:100vh;width:40px;mix-blend-mode:difference;pointer-events:none;z-index:60}@media (max-width:1023px){.sline{display:none}}</style>
<script>
(()=>{const p=document.getElementById('slp'),L=p.getTotalLength();p.style.strokeDasharray=L;
const u=()=>{const k=scrollY/(document.documentElement.scrollHeight-innerHeight||1);p.style.strokeDashoffset=L*(1-k)};addEventListener('scroll',u,{passive:true});u()})();
</script>
```

## 15. Cartões empilhados

```html
<section class="stack"><article class="sc">1</article><article class="sc">2</article><article class="sc">3</article></section>
<style>.stack .sc{position:sticky;top:12vh;height:70vh;border-radius:28px;margin-bottom:6vh;transform-origin:top center;background:#262628;color:#fff}</style>
<script>
(()=>{const cs=[...document.querySelectorAll('.stack .sc')];
addEventListener('scroll',()=>cs.forEach((c,i)=>{const nx=cs[i+1];if(!nx)return;const r=nx.getBoundingClientRect(),k=Math.min(1,Math.max(0,1-(r.top-innerHeight*.12)/(innerHeight*.7)));
c.style.transform=`scale(${1-k*.05*(cs.length-i)})`;c.style.filter=`brightness(${1-k*.5})`}),{passive:true})})();
</script>
```

## 16. Bloco que se expande

```html
<script>
(()=>{const b=document.querySelector('.expand');addEventListener('scroll',()=>{const r=b.getBoundingClientRect(),k=Math.min(1,Math.max(0,1-r.top/innerHeight));
b.style.marginInline=(4*(1-k))+'vw';b.style.borderRadius=(48*(1-k))+'px'},{passive:true})})();
</script>
```

## 17. Menu que se esconde

```html
<style>header.nav{position:fixed;inset:0 0 auto;transition:transform .6s var(--ease)}header.nav.hide{transform:translateY(-110%)}</style>
<script>(()=>{let l=0;const n=document.querySelector('header.nav');addEventListener('scroll',()=>{const y=scrollY;n.classList.toggle('hide',y>l&&y>120);l=y},{passive:true})})();</script>
```

## 18. Toque criativo

```html
<style>
.tb{position:fixed;pointer-events:none;z-index:9999;mix-blend-mode:difference}
.tb .r{position:absolute;left:-20px;top:-20px;width:40px;height:40px;border:1px solid #fff;border-radius:50%;animation:tbr .8s var(--ease) forwards}
.tb .s{position:absolute;width:4px;height:4px;margin:-2px;background:#fff;border-radius:50%;animation:tbs .7s var(--ease) forwards}
@keyframes tbr{from{transform:scale(.2);opacity:1}to{transform:scale(2.2);opacity:0}}
@keyframes tbs{to{transform:translate(var(--x),var(--y)) scale(.3);opacity:0}}
</style>
<script>
if(!RM)addEventListener('pointerdown',e=>{const b=document.createElement('div');b.className='tb';b.style.left=e.clientX+'px';b.style.top=e.clientY+'px';
let h='<i class="r"></i>';for(let i=0;i<7;i++){const a=i/7*6.283,d=38+Math.random()*18;h+=`<i class="s" style="--x:${Math.cos(a)*d}px;--y:${Math.sin(a)*d}px"></i>`}
b.innerHTML=h;document.body.appendChild(b);setTimeout(()=>b.remove(),900)},{passive:true});
</script>
```

## 19. Cursor personalizado

```html
<div id="cur"></div>
<style>
#cur{position:fixed;left:0;top:0;width:36px;height:36px;margin:-18px;border:1px solid #fff;border-radius:50%;pointer-events:none;z-index:9998;mix-blend-mode:difference;transition:width .4s var(--ease),height .4s var(--ease),margin .4s var(--ease),background .3s}
#cur.h{width:64px;height:64px;margin:-32px;background:#fff}
@media (pointer:coarse){#cur{display:none}}
</style>
<script>
if(FINE){const c=document.getElementById('cur');let x=-99,y=-99,cx=x,cy=y;addEventListener('pointermove',e=>{x=e.clientX;y=e.clientY});
(function f(){cx+=(x-cx)*.2;cy+=(y-cy)*.2;c.style.transform=`translate(${cx}px,${cy}px)`;requestAnimationFrame(f)})();
document.addEventListener('mouseover',e=>c.classList.toggle('h',!!e.target.closest('a,button')))}
</script>
```

## 20. Botões magnéticos

```html
<script>
if(FINE)document.querySelectorAll('.mag').forEach(el=>{el.style.transition='transform .5s var(--ease)';
el.addEventListener('pointermove',e=>{const r=el.getBoundingClientRect();el.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.35}px,${(e.clientY-r.top-r.height/2)*.35}px)`});
el.addEventListener('pointerleave',()=>el.style.transform='')});
</script>
```
Uso: `<a class="mag btn">`.

## 21. Foto que segue o mouse

```html
<script>if(FINE){const im=document.querySelector('.hero-img img');addEventListener('pointermove',e=>{const mx=e.clientX/innerWidth*2-1,my=e.clientY/innerHeight*2-1;im.style.translate=`${mx*14}px ${my*10}px`})}</script>
```

## 22. Crachá balançando

```html
<div class="badge-wrap"><div class="cord"></div><div class="badge" id="badge"><img src="logo-branca.svg" alt=""><b>Nome</b><small>CEO • Fundadora</small></div></div>
<style>
.badge-wrap{position:relative;width:220px;margin:0 auto;transform-origin:top center}
.cord{width:2px;height:120px;margin:0 auto;background:#9A9994}
.badge{width:220px;border-radius:18px;background:#262628;color:#F7F7F5;padding:28px 22px;display:flex;flex-direction:column;gap:6px;box-shadow:0 30px 60px rgba(0,0,0,.25);touch-action:none;cursor:grab}
</style>
<script>
(()=>{const w=document.querySelector('.badge-wrap');let a=0,v=0,last=scrollY,t=0;
addEventListener('scroll',()=>{v+=(scrollY-last)*.012;last=scrollY},{passive:true});
w.addEventListener('pointerdown',e=>{v+=(e.offsetX<110?1:-1)*2.2});
(function f(){t+=.016;const idle=RM?0:Math.sin(t*1.3)*2;v+=(-a*.04);v*=.94;a+=v;a=Math.max(-11,Math.min(11,a));w.style.transform=`rotate(${a+idle}deg)`;requestAnimationFrame(f)})()})();
</script>
```

## 23. Janela que sobe

```html
<style>
.modal{position:fixed;inset:0;display:flex;align-items:flex-end;justify-content:center;background:rgba(0,0,0,.4);opacity:0;pointer-events:none;transition:opacity .4s}
.modal.on{opacity:1;pointer-events:auto}
.modal .box{transform:translateY(60px) scale(.97);transition:transform .8s var(--ease)}.modal.on .box{transform:none}
.modal li{opacity:0;transform:translateX(20px);transition:.6s var(--ease)}.modal.on li{opacity:1;transform:none}
.modal.on li:nth-child(2){transition-delay:.05s}.modal.on li:nth-child(3){transition-delay:.1s}.modal.on li:nth-child(4){transition-delay:.15s}
</style>
```

## 24. Dúvidas (FAQ) animadas

```html
<details class="faq"><summary>Pergunta <span>+</span></summary><div class="ans"><p>Resposta</p></div></details>
<style>
.faq summary{list-style:none;display:flex;justify-content:space-between;cursor:pointer;padding:20px 0}
.faq summary::-webkit-details-marker{display:none}
.faq summary span{transition:transform .5s var(--ease)}.faq[open] summary span{transform:rotate(45deg)}
.faq .ans{display:grid;grid-template-rows:0fr;transition:grid-template-rows .6s var(--ease)}.faq[open] .ans{grid-template-rows:1fr}.faq .ans>*{overflow:hidden}
</style>
```

## 25. Menu do celular em círculo

```html
<style>
.mnav{position:fixed;inset:0;background:var(--paper);clip-path:circle(0% at 8% 4%);transition:clip-path .9s var(--ease);z-index:90}
.mnav.on{clip-path:circle(150% at 8% 4%)}
.mnav a{display:block;overflow:hidden}.mnav a span{display:block;transform:translateY(100%);transition:transform .8s var(--ease)}
.mnav.on a span{transform:none}.mnav.on a:nth-child(2) span{transition-delay:.06s}.mnav.on a:nth-child(3) span{transition-delay:.12s}
</style>
```

## 26. Voltar ao topo

```html
<button id="top" aria-label="Voltar ao topo">↑</button>
<style>#top{position:fixed;right:18px;bottom:18px;width:48px;height:48px;border-radius:50%;border:1px solid rgba(0,0,0,.15);background:var(--paper);opacity:0;transform:translateY(16px);transition:.5s var(--ease);pointer-events:none}#top.on{opacity:1;transform:none;pointer-events:auto}</style>
<script>(()=>{const b=document.getElementById('top');addEventListener('scroll',()=>b.classList.toggle('on',scrollY>innerHeight),{passive:true});b.onclick=()=>scrollTo({top:0,behavior:'smooth'})})();</script>
```
