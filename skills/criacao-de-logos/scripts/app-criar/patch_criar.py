# Acrescenta ao App da NYDE: aba Criar (editar texto), escolha 4:5 / 1:1 nos Posts e "Editar texto" na arte.
# Chamado no fim do build_nyde_app.py, antes de gravar o index.html.
import os, re, json

R0 = '/home/user/nydeprojetos/'
SQD = R0 + 'nyde/conteudo/sq/'


def eds():
    """Texto editável de cada post de conteúdo (mesmo texto das artes)."""
    ns = {}
    exec(open(R0 + 'nyde/codigo/scripts/conteudo/data.py').read(), ns)
    F = json.load(open(R0 + 'nyde/codigo/scripts/conteudo/fotos.json'))
    E = {}
    for i, (t, x) in enumerate(ns['MARCA']): E[f'marca-{i+1:02d}'] = dict(m='dica', cap='Dica de marca', t=t, x=x)
    for i, (t, x) in enumerate(ns['LOJA']): E[f'loja-{i+1:02d}'] = dict(m='loja', cap='Dica para sua loja', t=t, x=x)
    for i, q in enumerate(ns['MOTIV']): E[f'motiv-{i+1:02d}'] = dict(m='frase', cap='Para lembrar', t=q, x='')
    for i, (q, k) in enumerate(ns['HUMOR']):
        if k is None: E[f'humor-{i+1:02d}'] = dict(m='humor', cap='Vida de quem empreende', t=q, x='')
    for i, (k, L, cap, t, c) in enumerate(F): E[f'foto-{i+1:02d}'] = dict(m='foto', cap=cap, t=t, x='', ph='../conteudo/fotos/' + k + '.jpg')
    # segunda leva (data2.py e fotos2.json)
    d2 = R0 + 'nyde/codigo/scripts/conteudo/data2.py'
    if os.path.exists(d2):
        ns2 = {}; exec(open(d2).read(), ns2)
        for i, (t, x) in enumerate(ns2['MARCA']): E[f'marca-{i+9:02d}'] = dict(m='dica', cap='Dica de marca', t=t, x=x)
        for i, (t, x) in enumerate(ns2['LOJA']): E[f'loja-{i+9:02d}'] = dict(m='loja', cap='Dica para sua loja', t=t, x=x)
        for i, q in enumerate(ns2['MOTIV']): E[f'motiv-{i+9:02d}'] = dict(m='frase', cap='Para lembrar', t=q, x='')
        for i, (q, k) in enumerate(ns2['HUMOR']): E[f'humor-{i+9:02d}'] = dict(m='humor', cap='Vida de quem empreende', t=q, x='')
        F2 = json.load(open(R0 + 'nyde/codigo/scripts/conteudo/fotos2.json'))
        for i, (k, L, cap, t, c) in enumerate(F2): E[f'foto-{i+13:02d}'] = dict(m='foto', cap=cap, t=t, x='', ph='../conteudo/fotos/' + k + '.jpg')
    return E


def enrich(posts):
    E = eds()
    for p in posts:
        m = re.search(r'/conteudo/nyde-([a-z]+-\d\d)\.jpg', p['f'])
        if not m: continue
        k = m.group(1)
        if k in E:
            p['ed'] = E[k]
            if os.path.exists(SQD + k + '.jpg'): p['sq'] = '../../conteudo/sq/' + k + '.jpg'


CSS = '''.seg{display:inline-flex;border:1px solid var(--line);border-radius:99px;padding:3px;background:var(--paper)}
.seg button{border:0;background:none;border-radius:99px;padding:7px 14px;font:inherit;font-size:13px;color:var(--soft);cursor:pointer}.seg button.on{background:var(--ink);color:#fff}
.crprev{margin:16px 0;background:#E9E7E3;border-radius:14px;padding:14px;display:flex;justify-content:center}.crprev canvas{width:100%;max-width:420px;height:auto;border-radius:6px;display:block}
.crl{display:block;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--soft);margin-top:14px}
.crl input,.crl textarea{display:block;width:100%;margin-top:6px;font:400 16px var(--body);letter-spacing:0;text-transform:none;color:var(--ink);border:1px solid var(--line);border-radius:12px;padding:12px 14px;background:#fff;resize:vertical}
.crfotos{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}.crfotos button{border:2px solid transparent;border-radius:10px;padding:0;overflow:hidden;background:none;aspect-ratio:1}.crfotos button.on{border-color:var(--ink)}.crfotos img{width:100%;height:100%;object-fit:cover;display:block}
.crup{display:flex;align-items:center;justify-content:center;border:1px dashed var(--soft);border-radius:10px;font-size:12px;color:var(--soft);aspect-ratio:1;text-align:center;cursor:pointer}
'''
PEN = '<svg viewBox="0 0 24 24"><path d="M4 20l1.2-4.6L15.6 5a2 2 0 0 1 2.8 0l.6.6a2 2 0 0 1 0 2.8L8.6 18.8z"/><path d="M13.5 7l3.5 3.5"/></svg>'


def patch_html(s):
    # estilos
    s = s.replace('</style>', CSS + '</style>', 1)
    # aba Criar (6 colunas)
    s = s.replace('grid-template-columns:repeat(5,1fr)', 'grid-template-columns:repeat(6,1fr)', 1)
    i = s.index('<nav class="tabs"'); j = s.index('</div>', s.index('class="tabin"', i))
    s = s[:j] + f' <a href="#criar" data-v="criar">{PEN}<span>Criar</span></a>' + s[j:]
    # rota
    s = s.replace('const V={inicio,agenda,posts,videos,marca};', 'const V={inicio,agenda,posts,videos,marca,criar:()=>window.criar()};', 1)
    # script do editor antes do script principal
    k = s.rfind('<script>', 0, s.index('const V={'))
    s = s[:k] + '<script src="criar.js"></script>' + s[k:]
    # Posts: escolha 4:5 / 1:1
    s = s.replace("function posts(){", "let SQ=false;function posts(){", 1)
    s = s.replace("const list=DATA.posts.filter(x=>PF==='tudo'||x.c===PF).map(x=>({...x,meta:CATN[x.c]+(x.d?' · '+x.d:'')}));",
                  "const hasSq=DATA.posts.some(x=>(PF==='tudo'||x.c===PF)&&x.sq);const list=DATA.posts.filter(x=>PF==='tudo'||x.c===PF).map(x=>({...x,meta:CATN[x.c]+(x.d?' · '+x.d:''),...(SQ&&x.sq?{f:x.sq,r:'1/1',sqOn:1}:{})}));", 1)
    s = s.replace('<button type="button" class="btn ghost sm" id="sall">Salvar todos</button></div>',
                  '${hasSq?`<div class="seg" id="szs"><button type="button" class="${SQ?\'\':\'on\'}" data-sz="0">4:5</button><button type="button" class="${SQ?\'on\':\'\'}" data-sz="1">1:1</button></div>`:\'\'}<button type="button" class="btn ghost sm" id="sall">Salvar todos</button></div>', 1)
    s = s.replace("$('#sall').onclick=e=>{e.preventDefault();saveMany(list.map(x=>x.f),e.currentTarget)};watch()}",
                  "$('#sall').onclick=e=>{e.preventDefault();saveMany(list.map(x=>x.f),e.currentTarget)};app.querySelectorAll('[data-sz]').forEach(b=>b.onclick=e=>{e.preventDefault();SQ=b.dataset.sz==='1';const y=scrollY;posts();scrollTo(0,y)});watch()}", 1)
    # visualizador: botão Editar texto
    s = s.replace("${it.svg?'<button class=\"btn ghost\" id=\"vsvg\">Baixar SVG</button>':''}</div>",
                  "${it.svg?'<button class=\"btn ghost\" id=\"vsvg\">Baixar SVG</button>':''}${it.ed?'<button class=\"btn ghost\" id=\"ved\">Editar texto</button>':''}</div>", 1)
    s = s.replace("if($('#vsvg'))$('#vsvg').onclick=e=>saveOne(it.svg,e.currentTarget);",
                  "if($('#vsvg'))$('#vsvg').onclick=e=>saveOne(it.svg,e.currentTarget);if($('#ved'))$('#ved').onclick=()=>{closeV();window.criarCom(Object.assign({sz:it.sqOn?'11':'45'},it.ed))};", 1)
    for need in ['data-v="criar"', 'criar.js', 'id="szs"', 'id="ved"', 'sqOn']:
        assert need in s, need
    return patch_postados(s)


POST_CSS = """.th.posted img{opacity:.45}.th.posted::after{content:'✓ postado';position:absolute;left:6px;bottom:6px;background:var(--ink);color:#fff;font-size:10px;letter-spacing:.08em;border-radius:99px;padding:3px 8px}
.btn.done{background:#E9E7E3;color:var(--ink)}"""


def patch_postados(s):
    """Marcar os posts que já foram postados (fica salvo no celular)."""
    s = s.replace('</style>', POST_CSS + '</style>', 1)
    js = ("const PKEY='nyde-postados';const PNAME=f=>String(f||'').split('?')[0].split('/').pop();"
          "let POSTED=new Set();try{POSTED=new Set(JSON.parse(localStorage.getItem(PKEY)||'[]'))}catch(e){}"
          "const isP=f=>POSTED.has(PNAME(f));const togP=f=>{const n=PNAME(f);POSTED.has(n)?POSTED.delete(n):POSTED.add(n);try{localStorage.setItem(PKEY,JSON.stringify([...POSTED]))}catch(e){}};")
    s = s.replace("let SQ=false;function posts(){", js + "let SQ=false;function posts(){", 1)
    s = s.replace('<button type="button" class="th${i>=12?\' hid\':\'\'}"', '<button type="button" class="th${i>=12?\' hid\':\'\'}${isP(x.f)?\' posted\':\'\'}"', 1)
    s = s.replace("<div class=\"bar\"><p>${list.length} ", "<div class=\"bar\"><p>${list.filter(x=>isP(x.f)).length?list.filter(x=>isP(x.f)).length+' postados · ':''}${list.length} ", 1)
    s = s.replace("${it.ed?'<button class=\"btn ghost\" id=\"ved\">Editar texto</button>':''}</div>",
                  "${it.ed?'<button class=\"btn ghost\" id=\"ved\">Editar texto</button>':''}${it.t==='img'?`<button class=\"btn ghost${isP(it.f)?' done':''}\" id=\"vpo\">${isP(it.f)?'✓ Postado (desmarcar)':'Marcar como postado'}</button>`:''}</div>", 1)
    s = s.replace("if($('#ved'))$('#ved').onclick=",
                  "if($('#vpo'))$('#vpo').onclick=()=>{togP(it.f);drawV();if(location.hash==='#posts'){const y=scrollY;posts();scrollTo(0,y)}};if($('#ved'))$('#ved').onclick=", 1)
    for need in ['nyde-postados', "id=\"vpo\"", "' posted'", 'postados · ']:
        assert need in s, need
    return s
