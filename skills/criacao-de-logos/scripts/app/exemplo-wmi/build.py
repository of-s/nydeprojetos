# Junta o motor da skill (app.css + app_client.js) com as adaptações da v5 para a WMI e grava wmi/index.html
import json, os, shutil
SK = '/root/.claude/skills/synced/869aadc7-ac78-4843-9a9e-cff775da3181_095b9031-0f7c-42da-8519-c51c9db12a79/criacao-de-logos/scripts/'
HERE = os.path.dirname(os.path.abspath(__file__)); W = '/home/user/nydeprojetos/wmi/'
DATA = json.load(open(HERE + '/data.json'))
CSS = open(SK + 'app/app.css').read(); JS = open(SK + 'app/app_client.js').read()
def rep(s, a, b):
    assert a in s, a[:80]; return s.replace(a, b)

# ---------- CSS: cor da marca (azul/turquesa) + Início + grupos organizados + legenda recolhida ----------
CSS = rep(CSS, '--bg:#F4F3F0;--paper:#FFFFFF;--ink:#1E1E20;--graf:#2A2A2D;--soft:#5C5B5F;--mute:#9A9994;--line:#E5E3DE;--gold:#B39250;',
          '--bg:#F6F2EE;--paper:#FFFFFF;--ink:#16334A;--graf:#1E4B68;--soft:#4F6573;--mute:#8A99A3;--line:#E4E0DA;--gold:#0791AA;')
CSS = rep(CSS, "--sig:'Mrs Saint Delafield',cursive", "--sig:'Allura',cursive")
CSS = rep(CSS, 'grid-template-columns:repeat(4,1fr);padding-left', 'grid-template-columns:repeat(5,1fr);padding-left')
CSS = rep(CSS, '.tabs a.on{color:var(--ink)}', '.tabs a.on{color:var(--gold)}')
CSS = rep(CSS, '.vb .more{background:none;border:0;color:#E6CF97;font-size:13px;padding:0;align-self:flex-start}',
          '.vb .more{display:inline-flex;align-items:center;gap:8px;background:#fff;border:0;border-radius:99px;color:var(--ink);font:500 13px var(--body);padding:7px 14px 7px 8px;align-self:flex-start}.vb .more i{width:20px;height:20px;border-radius:50%;background:linear-gradient(145deg,#0791AA,#1E4B68);color:#fff;font-style:normal;display:flex;align-items:center;justify-content:center;font-size:14px;line-height:1}')
CSS = rep(CSS, '.vb .tx{font-size:14px;line-height:1.5;color:#C9C8C4;white-space:pre-wrap;max-height:5.8em;overflow:hidden;position:relative}',
          '.vb .tx{font-size:14px;line-height:1.5;color:#D2DCE2;white-space:pre-wrap;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}')
CSS = rep(CSS, '.vb .tx.open{max-height:none}', '.vb .tx.open{display:block;-webkit-line-clamp:unset}')
CSS = rep(CSS, '.vw{position:fixed;inset:0;z-index:50;background:#141415;', '.vw{position:fixed;inset:0;z-index:50;background:#0E1E2A;')
CSS = rep(CSS, '.vb{background:#1E1E20;', '.vb{background:#16334A;')
CSS += r'''
/* ---- v5: Início ---- */
body.ini .top{display:none}
.ini-v{position:relative;min-height:calc(100vh - 84px);padding:34px 0 26px}
.ini-v{position:relative}.ini-v>*{position:relative;z-index:1}.ini-v>.pat{position:absolute;inset:0;z-index:0;pointer-events:none}.pat img{position:absolute;width:34px;height:auto;opacity:.12}
body.ini{background:radial-gradient(120% 60% at 50% -6%,#FFFDFB 0%,rgba(255,253,251,0) 60%),linear-gradient(180deg,#F8F5F2 0%,#F6F2EE 46%,#EFEAE4 100%) fixed}
.porNyde{display:flex;flex-direction:column;align-items:center;gap:10px}
.porNyde .rot{font-size:10.5px;letter-spacing:.34em;text-transform:uppercase;color:var(--mute)}
.porNyde img{width:110px;height:auto}
.fio{width:34px;height:1px;background:linear-gradient(90deg,transparent,var(--gold),transparent);opacity:.7;margin:12px auto 0}
.ihero{display:flex;flex-direction:column;align-items:center;text-align:center;padding:16px 0 18px}
.lw{position:relative;padding:10px}.lw::before{content:"";position:absolute;inset:-64px;border-radius:50%;background:radial-gradient(closest-side,#F6F2EE 0,#F6F2EE 70%,rgba(246,242,238,0) 100%)}.lw::after{content:"";position:absolute;inset:-4px;border-radius:50%;background:radial-gradient(closest-side,rgba(7,145,170,.18),rgba(7,145,170,0) 80%)}
.lw img{position:relative;z-index:1;width:176px;max-width:52vw;border-radius:50%;filter:drop-shadow(0 10px 22px rgba(22,51,74,.22))}
.bv{font:500 25px/1.2 var(--display);margin-top:20px;white-space:nowrap}.bv i{color:var(--gold)}
.ihero .sub{max-width:270px;margin:8px auto 0;color:var(--mute);font-size:13px}
.igr{display:grid;grid-template-columns:1fr 1fr;gap:13px;max-width:520px;margin:0 auto}
.ib{position:relative;border:1px solid var(--line);border-radius:18px;padding:17px 15px 16px;display:flex;flex-direction:column;gap:12px;text-decoration:none;color:var(--ink);overflow:hidden;background:linear-gradient(158deg,#FFFFFF 0%,#FCFAF8 60%,#F6F2EE 100%);box-shadow:0 8px 22px rgba(22,51,74,.07)}
.ib::after{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:linear-gradient(90deg,var(--graf),var(--gold))}
.ib .ch{width:42px;height:42px;border-radius:13px;display:flex;align-items:center;justify-content:center;background:linear-gradient(145deg,#0791AA 0%,#2E6E97 55%,#1E4B68 100%);box-shadow:0 5px 12px rgba(22,51,74,.25),inset 0 1px 0 rgba(255,255,255,.15)}
.ib .ch svg{width:22px;height:22px;fill:none;stroke:#fff;stroke-width:1.5;stroke-linejoin:round;stroke-linecap:round}
.ib .tt{font:600 21px/1 var(--display)}.ib .ds{font-size:11.5px;line-height:1.35;color:var(--mute)}
.inum{display:flex;justify-content:center;gap:18px;margin:22px 0 0;color:var(--mute);font-size:11px;letter-spacing:.16em;text-transform:uppercase}.inum b{display:block;font:500 22px var(--display);color:var(--ink);letter-spacing:0;text-align:center}
/* ---- v5: grupos organizados ---- */
.gh{display:flex;align-items:center;gap:9px}.gh h2{flex:none}
.gc{font:500 11px var(--body);color:#fff;background:var(--gold);border-radius:99px;padding:2px 9px;letter-spacing:.04em}
.mais{margin-top:10px;width:100%;background:var(--paper);border:1px solid var(--line);border-radius:99px;padding:10px;font:500 13px var(--body);color:var(--gold)}
.vl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px}@media (min-width:720px){.vl{grid-template-columns:repeat(4,minmax(0,1fr))}}
.vi{display:flex;align-items:center;justify-content:space-between;gap:8px;background:var(--paper);border:1px solid var(--line);border-radius:13px;padding:11px 12px;text-align:left;min-width:0}
.vi .nm{font-size:12.5px;line-height:1.25;min-width:0;overflow-wrap:anywhere}.vi .bg{font:500 9.5px var(--body);letter-spacing:.08em;color:#fff;background:var(--c);border-radius:6px;padding:2px 6px;flex:none}
.vg{margin-top:16px}.vg .gl{font:500 11px var(--body);letter-spacing:.2em;text-transform:uppercase;margin:0 0 9px;display:flex;gap:8px;align-items:center}
.kt.hid,.th.hid,.vi.hid,.g2>div.hid{display:none}
.chip.on{background:linear-gradient(135deg,#0791AA,#1E4B68);border-color:#0791AA;color:#fff}.chip{font:inherit;font-size:13px}
.vm{overflow:hidden;touch-action:none}.vm img,.vm .kbg{will-change:transform;transform-origin:center center}
.grp>.grid{margin-top:12px}[data-mgrp][hidden]{display:none}
'''

# ---------- JS ----------
JS = rep(JS, "const CATN={conteudo:'Conteúdo',natal:'Natal em prata',anonovo:'Ano Novo',estilos:'Estilos',carrossel:'Carrossel',feed:'Feed da marca',stories:'Stories'};",
 "const CATN={carrossel:'Carrossel da marca',feed:'Feed da marca',posteres:'Pôsteres','pos-colecao':'Pôsteres · coleção','pos-foto':'Pôsteres · com foto','pos-frase':'Pôsteres · frase','pos-data':'Pôsteres · data',conteudo:'Conteúdo',humor:'Humor',datas:'Datas',estilos:'Estilos',stories:'Stories',destaques:'Destaques',mockups:'Mockups',som:'Reels',logo:'Logo em movimento',feed45:'Logo 4:5',antes:'Antes e depois'};\n"
 "const LIM=8;function maisBtn(n,key){return n>LIM?`<button class=\"mais\" data-more=\"${key}\">+ ver todas (${n})</button>`:''}\n"
 "function bindMais(){app.querySelectorAll('[data-more]').forEach(b=>b.onclick=()=>{const k=b.dataset.more;app.querySelectorAll('[data-grp=\"'+k+'\"] .hid').forEach(e=>e.classList.remove('hid'));b.remove()})}")
# legenda recolhida com "+"
JS = rep(JS, "${txt.length>180?'<button class=\"more\" id=\"vmore\">Ver legenda completa</button>':''}",
 "${txt.length>120||txt.split('\\n').length>3?'<button class=\"more\" id=\"vmore\"><i>+</i><span>Ver legenda completa</span></button>':''}")
JS = rep(JS, "if($('#vmore'))$('#vmore').onclick=e=>{$('#vtx').classList.add('open');e.currentTarget.remove()};",
 "if($('#vmore'))$('#vmore').onclick=e=>{const o=$('#vtx').classList.toggle('open');const b=e.currentTarget;b.querySelector('i').textContent=o?'−':'+';b.querySelector('span').textContent=o?'Ver menos':'Ver legenda completa'};")
JS = rep(JS, "const media=it.t==='vid'?", "const media=it.t==='file'?`<div class=\"kbg\" style=\"background:#1E4B68;color:#fff;flex-direction:column;gap:8px;text-align:center\"><b style=\"font:400 26px var(--display)\">${E(it.f.split('.').pop().toUpperCase())}</b><small>${E(it.n)}</small></div>`:it.t==='vid'?")
JS = rep(JS, "it.t==='vid'?'Salvar vídeo':'Salvar na galeria'", "it.t==='vid'||it.t==='file'?'Salvar vídeo':'Salvar na galeria'")
# agenda: datas especiais da WMI
JS = rep(JS, "let x0=null;const m=$('#vm');m.ontouchstart=e=>{x0=e.touches[0].clientX};m.ontouchend=e=>{if(x0===null||VL.length<2)return;const dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>50){VI=(VI+(dx<0?1:-1)+VL.length)%VL.length;drawV()}x0=null}}", "zoomable($('#vm'))}")
JS = rep(JS, "Dica: no Safari, segure o dedo na imagem e toque em Salvar na Fotos.", "Dica: use dois dedos ou dois toques para ampliar. No Safari, segure o dedo na imagem para salvar.")
JS = rep(JS, "const SPECIAL={'24/12':1,'25/12':1,'31/12':1,'01/01':1};", "const SPECIAL={'29/11':1,'01/12':1,'18/12':1,'20/12':1,'21/12':1,'24/12':1,'28/12':1,'31/12':1,'01/01':1};")
# posts: categorias da WMI, grupos grandes com "+ ver todas"
JS = rep(JS, "const cats=['conteudo','natal','anonovo','estilos','carrossel','stories','feed'];", "const cats=['feed','posteres','conteudo','humor','datas','estilos','stories','destaques','mockups'];")
JS = rep(JS, "let PF='conteudo';", "let PF='tudo';")
JS = rep(JS, "const r=PF==='stories'?'9/16':'4/5';", "const r=(PF==='stories'||PF==='destaques')?'9/16':'4/5';")
JS = rep(JS, "${list.length} ${PF==='stories'?'stories':'artes'}${PF==='carrossel'?' · poste na ordem, juntos':''}${PF==='conteudo'?' · uma por dia, de 29/11 a 31/12':''}",
 "${list.length} ${PF==='stories'?'stories':PF==='destaques'?'capas':'artes'}${PF==='posteres'?' · a ordem está na Agenda':''}${PF==='datas'?' · poste no dia marcado':''}")
JS = rep(JS, "<div class=\"grid\">${list.map((x,i)=>`<button class=\"th\" style", "<div class=\"grid\" data-grp=\"p\">${list.map((x,i)=>`<button class=\"th${i>=12?' hid':''}\" style")
JS = rep(JS, "${x.t==='vid'?'<span class=\"play\"></span>':''}</button>`).join('')}</div></section>`;\n app.querySelectorAll('[data-c]')",
 "${x.t==='vid'?'<span class=\"play\"></span>':''}</button>`).join('')}</div>${list.length>12?`<button class=\"mais\" data-more=\"p\">+ ver todas (${list.length})</button>`:''}</section>`;bindMais();\n app.querySelectorAll('[data-c]')")
# vídeos: grupos da WMI (com contador) + lista organizada dos transparentes
JS = rep(JS, "const G=[['som','Reels com som','Som próprio, sem direitos autorais. Prontos para postar.'],['logo','Logo em movimento','Sem som: escolha a música no Instagram.'],['antes','Antes e depois','Modelo, transição, encerramento e etiquetas para montar com os vídeos da Nathalia no CapCut.']];",
 "const G=[['som','Reels com som','Som próprio, sem direitos autorais. Prontos para postar.'],['antes','Antes e depois da logo','Reposicionamento: a logo antiga vira a nova. Poste no dia da virada da marca.'],['logo','Logo em movimento · 9:16','Para stories e reels. Sem som: escolha a música no Instagram.'],['feed45','Logo em movimento · 4:5','Para o feed, no tamanho certo do Instagram.']];")
JS = rep(JS, "`<div class=\"grp\"><h2>${n}</h2><p>${d}</p><div class=\"g2\">${l.map((x,i)=>`<div><button class=\"th\" style=\"aspect-ratio:${x.t==='img'?'1/1':'9/16'};",
 "`<div class=\"grp\" data-grp=\"v${c}\"><div class=\"gh\"><h2>${n}</h2><span class=\"gc\">${l.length}</span></div><p>${d}</p><div class=\"g2\">${l.map((x,i)=>`<div class=\"${i>=LIM?'hid':''}\"><button class=\"th\" style=\"aspect-ratio:${x.t==='img'?'1/1':(x.r||'9/16')};")
JS = rep(JS, "<p class=\"cap1\">${E(x.n)}</p></div>`).join('')}</div></div>`}).join('')}</section>`;",
 "<p class=\"cap1\">${E(x.n)}</p></div>`).join('')}</div>${maisBtn(l.length,'v'+c)}</div>`}).join('')}${(()=>{const t=DATA.vids.filter(x=>x.c==='transp');return `<div class=\"grp\" data-grp=\"vt\"><div class=\"gh\"><h2>Fundo transparente</h2><span class=\"gc\">${t.length}</span></div><p>Logo animada sem fundo (WEBM) para colocar por cima dos seus vídeos no CapCut. Toque para baixar.</p><div class=\"vl\">${t.map((x,i)=>`<button class=\"vi${i>=LIM?' hid':''}\" data-tf=\"${E(x.f)}\"><span class=\"nm\">${E(x.n)}</span><span class=\"bg\" style=\"--c:#0791AA\">WEBM</span></button>`).join('')}</div>${maisBtn(t.length,'vt')}</div>`})()}</section>`;bindMais();app.querySelectorAll('[data-tf]').forEach(b=>b.onclick=()=>saveOne(b.dataset.tf,b));")
# marca
JS = rep(JS, '<img src="dl/nathalia-matos-logo-principal-premium.svg" alt="Nathalia Matos Lash Design">', '<img src="dl/wmibeachwear-logo-profundo.svg" alt="WMI Beachwear">')
JS = rep(JS, "['cores','Cores'],['fontes','Fontes'],['papelaria','Papelaria'],['regras','Regras']", "['cores','Cores'],['fontes','Fontes'],['papelaria','Papelaria'],['vetores','Vetores'],['regras','Regras']")
JS = rep(JS, '<div class="jump">${[...M.map', '<div class="jump chips" id="mchips">${[[\'tudo\',\'Tudo\'],...M.map')
JS = rep(JS, '`<a class="chip" href="#marca" data-j="${id}">${n}</a>`', '`<button type="button" class="chip" data-j="${id}">${n}</button>`')
JS = rep(JS, "app.querySelectorAll('[data-j]').forEach(a=>a.onclick=e=>{e.preventDefault();const t=document.getElementById('m-'+a.dataset.j);if(t)scrollTo({top:t.getBoundingClientRect().top+scrollY-70,behavior:'smooth'})});", "app.querySelectorAll('[data-j]').forEach(a=>a.onclick=e=>{e.preventDefault();e.stopPropagation();MF=a.dataset.j;marcaF()});marcaF();")
JS = rep(JS, "`<div class=\"grp\" id=\"m-${s.id}\"><h2>${s.n}</h2><p>${E(s.d)}</p><div class=\"kg\">${s.it.map((x,i)=>`<button class=\"kt\" data-s",
 "`<div class=\"grp\" id=\"m-${s.id}\" data-grp=\"m${si}\"><div class=\"gh\"><h2>${s.n}</h2><span class=\"gc\">${s.it.length}</span></div><p>${E(s.d)}</p><div class=\"kg\">${s.it.map((x,i)=>`<button class=\"kt${i>=9?' hid':''}\" data-s")
JS = rep(JS, "<span>${E(x.n)}</span></button>`).join('')}</div></div>`).join('')}", "<span>${E(x.n)}</span></button>`).join('')}</div>${s.it.length>9?`<button class=\"mais\" data-more=\"m${si}\">+ ver todas (${s.it.length})</button>`:''}</div>`).join('')}")
JS = rep(JS, "Grafite e prata são a base. O dourado aparece pouco, só nos detalhes. Toque para copiar o código.", "Creme e azul profundo são a base; o turquesa é o destaque. Toque para copiar o código.")
JS = rep(JS, "n==='Prata'?'linear-gradient(110deg,#8E8E93,#E4E4E7 50%,#8E8E93)':h", "h")
JS = rep(JS, '<div class="ty"><div style="font:400 54px/1.1 var(--sig)">Nathalia Matos</div><small>Mrs Saint Delafield · só para o nome</small></div>',
 '<div class="ty"><div style="font:400 54px/1.1 var(--sig);color:var(--gold)">moda praia</div><small>Allura · palavras de destaque, com moderação</small></div>')
JS = rep(JS, 'Extensão de cílios, volume brasileiro e lash lifting.', 'Biquínis, maiôs e saídas de praia para o seu verão.')
JS = rep(JS, '<h2>Papelaria</h2><p>PDFs com 3 mm de sangria, prontos para a gráfica.</p>', '<div class="gh"><h2>Papelaria</h2><span class="gc">${DATA.papel.length}</span></div><p>PDFs com 3 mm de sangria, prontos para a gráfica.</p>')
JS = rep(JS, '<div class="grp" id="m-regras"><h2>Regras de uso</h2><ul class="rules"><li><b>Respiro:</b> deixe espaço livre em volta do logo, do tamanho de um quarto da altura do N.</li><li><b>Tamanho mínimo:</b> 3 cm no impresso e 180 px na tela. Abaixo disso, use o traço reforçado ou o monograma.</li><li><b>Não faça:</b> esticar, girar, mudar as cores, colocar sombra ou usar a versão escura em fundo escuro.</li><li><b>Sobre foto:</b> o logo fica sempre embaixo, nunca sobre o rosto.</li></ul></div>',
 '${vetores()}<div class="grp" id="m-regras"><h2>Regras de uso</h2><ul class="rules"><li><b>Respiro:</b> deixe em volta da logo um espaço livre do tamanho do sol.</li><li><b>Tamanho mínimo:</b> 3 cm no impresso e 200 px na tela. Abaixo disso, use a logo reforçada ou o monograma.</li><li><b>Fundo:</b> azul no fundo claro, branca no fundo escuro ou na foto. Nunca turquesa sobre azul.</li><li><b>Não faça:</b> esticar, girar, trocar as cores ou colocar sombra e contorno.</li><li><b>Sobre foto:</b> a logo fica em área lisa (céu, mar, areia), nunca sobre o rosto ou o corpo.</li></ul></div>')
JS = rep(JS, "app.querySelectorAll('[data-pdf]').forEach(b=>b.onclick=()=>saveOne(b.dataset.pdf,b))}",
 "app.querySelectorAll('[data-pdf]').forEach(b=>b.onclick=()=>saveOne(b.dataset.pdf,b));bindMais();app.querySelectorAll('[data-vf]').forEach(b=>b.onclick=()=>saveOne(b.dataset.vf,b))}\n"
 "const BC={SVG:'#2E6E97',PDF:'#0791AA',EPS:'#6B7A82'};\n"
 "function vetores(){const V=DATA.VET,n=V.reduce((a,g)=>a+g.it.length,0);return `<div class=\"grp\" id=\"m-vetores\"><div class=\"gh\"><h2>Vetores para gráfica e Canva</h2><span class=\"gc\">${n}</span></div><p>SVG, PDF e EPS em alta qualidade, organizados por tipo. Toque para baixar.</p>${V.map((g,gi)=>`<section class=\"vg\" data-grp=\"x${gi}\"><p class=\"gl\">${E(g.g)} <span class=\"gc\">${g.it.length}</span></p><div class=\"vl\">${g.it.map((x,i)=>`<button class=\"vi${i>=LIM?' hid':''}\" data-vf=\"${E(x.f)}\"><span class=\"nm\">${E(x.n)}</span><span class=\"bg\" style=\"--c:${BC[x.x]||'#2E6E97'}\">${x.x}</span></button>`).join('')}</div>${maisBtn(g.it.length,'x'+gi)}</section>`).join('')}</div>`}\n"
 "/* ---------- INÍCIO (v5) ---------- */\n"
 "const IC={agenda:'<rect x=\"3\" y=\"4.5\" width=\"18\" height=\"16\" rx=\"2.5\"/><path d=\"M3 9h18M8 2.5v4M16 2.5v4\"/>',posts:'<rect x=\"3.5\" y=\"3.5\" width=\"7\" height=\"7\" rx=\"1.5\"/><rect x=\"13.5\" y=\"3.5\" width=\"7\" height=\"7\" rx=\"1.5\"/><rect x=\"3.5\" y=\"13.5\" width=\"7\" height=\"7\" rx=\"1.5\"/><rect x=\"13.5\" y=\"13.5\" width=\"7\" height=\"7\" rx=\"1.5\"/>',videos:'<rect x=\"3\" y=\"4.5\" width=\"18\" height=\"15\" rx=\"2.5\"/><path d=\"M10 9.2l5 2.8-5 2.8z\"/>',marca:'<path d=\"M12 2.6l2.4 6.9H21l-5.3 4.2 2 6.9L12 16.8 6.3 20.6l2-6.9L3 9.5h6.6z\"/>'};\n"
 "function inicio(){const B=[['agenda','Agenda','O que postar a cada dia, já com a legenda'],['posts','Posts','Todas as artes do feed e dos stories'],['videos','Vídeos','Reels com som e logo em movimento'],['marca','Marca','Logo, cores, fontes e papelaria']];\n"
 " app.innerHTML=`<section class=\"view wrap ini-v\"><div class=\"porNyde\"><span class=\"rot\">identidade criada por</span><img src=\"dl/nyde-logo-preto.svg\" alt=\"NYDE Creative\"></div><div class=\"fio\"></div>\n"
 " <div class=\"ihero\"><div class=\"lw\"><img src=\"dl/wmibeachwear-logo-redonda.png\" alt=\"WMI Beachwear\"></div><div class=\"bv\">Bem-vinda à <i>sua marca</i></div><p class=\"sub\">Tudo o que criamos para a WMI, num lugar só. Toque para explorar.</p></div>\n"
 " <div class=\"igr\">${B.map(([v,t,d])=>`<a class=\"ib\" href=\"#${v}\"><span class=\"ch\"><svg viewBox=\"0 0 24 24\">${IC[v]}</svg></span><span class=\"tt\">${t}</span><span class=\"ds\">${d}</span></a>`).join('')}</div>\n"
 " <div class=\"inum\"><span><b>${DATA.PLAN.length}</b>dias</span><span><b>${DATA.posts.length}</b>artes</span><span><b>${DATA.vids.length}</b>vídeos</span></div></section>`;requestAnimationFrame(padraoInicio)}")
# rotas: abre no Início
JS = rep(JS, "const V={agenda,posts,videos,marca};", "const V={inicio,agenda,posts,videos,marca};")
JS = rep(JS, "function route(){const v=(location.hash||'#agenda').slice(1);const f=V[v]||agenda;document.querySelectorAll('.tabs a').forEach(a=>a.classList.toggle('on',a.dataset.v===(V[v]?v:'agenda')));",
 "function route(){const v=(location.hash||'#inicio').slice(1);const f=V[v]||inicio;document.body.classList.toggle('ini',f===inicio);document.querySelectorAll('.tabs a').forEach(a=>a.classList.toggle('on',a.dataset.v===(V[v]?v:'inicio')));")
JS = JS.replace("nathalia-matos-identidade.zip", "wmibeachwear-identidade.zip")
JS = rep(JS, '/* ---------- rotas ---------- */', open(HERE + '/app_v5.js').read() + '/* ---------- rotas ---------- */')
assert 'nathalia' not in JS.lower(), [l for l in JS.split('\n') if 'nathalia' in l.lower()]

TAB = lambda v, n, svg: f'<a href="#{v}" data-v="{v}"><svg viewBox="0 0 24 24">{svg}</svg><span>{n}</span></a>'
html = f'''<!doctype html><html lang="pt-br"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>WMI Beachwear · App da marca</title>
<meta name="theme-color" content="#F6F2EE"><link rel="icon" href="dl/wmibeachwear-favicon.png"><link rel="apple-touch-icon" href="marca/wmi-icone-180.png">
<link rel="artifact-thumbnail" href="thumb.jpg"><meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Jost:wght@300;400;500&family=Allura&display=swap">
<style>{CSS}</style></head><body>
<header class="top"><div class="tin"><img src="dl/wmibeachwear-monograma-traco-profundo.svg" alt="" class="tlogo"><div class="tname"><b>WMI Beachwear</b><span>Moda praia · app da marca</span></div><button class="tall" id="tall" aria-label="Baixar tudo">Baixar tudo</button></div></header>
<main id="app"></main>
<nav class="tabs" aria-label="Seções"><div class="tabin">
{TAB('inicio','Início','<path d="M3.5 11L12 4l8.5 7M6 9.5V20h12V9.5"/>')}
{TAB('agenda','Agenda','<rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>')}
{TAB('posts','Posts','<rect x="3.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.5"/>')}
{TAB('videos','Vídeos','<rect x="3.5" y="4.5" width="17" height="15" rx="3"/><path d="M10 9l5 3-5 3z"/>')}
{TAB('marca','Marca','<path d="M12 3l2.2 6.3L21 12l-6.8 2.7L12 21l-2.2-6.3L3 12l6.8-2.7z"/>')}</div></nav>
<div id="vw" class="vw" hidden></div><div id="tst" role="status"></div>
<script src="jszip.min.js"></script>
<script>const DATA={json.dumps(DATA, ensure_ascii=False).replace('<', '\\u003c')};
{JS}</script></body></html>'''
if not os.path.exists(W + 'galeria.html'): shutil.copy(W + 'index.html', W + 'galeria.html')
shutil.copy(SK + 'jszip.min.js', W + 'jszip.min.js')
open(W + 'index.html', 'w').write(html)
print('ok', round(len(html) / 1024), 'KB')
