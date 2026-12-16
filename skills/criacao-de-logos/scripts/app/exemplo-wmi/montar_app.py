# Monta o App da marca da WMI com o motor da skill (scripts/app: app.css + app_client.js), adaptado pela v5:
# tela de Início, cor de destaque da marca, legenda recolhida com "+", conteúdo organizado em grupos.
import os, json, shutil, subprocess, re, datetime
SK = '/root/.claude/skills/synced/869aadc7-ac78-4843-9a9e-cff775da3181_095b9031-0f7c-42da-8519-c51c9db12a79/criacao-de-logos/scripts/app/'
W = '/home/user/nydeprojetos/wmi/'; KIT = W + 'marca/kit/'; NOVO = os.path.dirname(os.path.abspath(__file__)) + '/c/out/'
BB = os.path.dirname(os.path.abspath(__file__)) + '/../bb/'
DL = W + 'dl/'; IMG = W + 'img/'; os.makedirs(DL, exist_ok=True); os.makedirs(IMG, exist_ok=True)
FIX = lambda s: (s or '').replace('Até 6x sem juros e envio para todo o Brasil.', 'Enviamos para todo o Brasil.')
H = '#wmibeachwear #modapraia #biquini #verao2026'
FILES = []
def put(src, name=None):
    name = name or os.path.basename(src); dst = DL + name
    import filecmp
    if not os.path.exists(dst) or not filecmp.cmp(src, dst, shallow=False): shutil.copy(src, dst)
    if name not in FILES: FILES.append(name)
    return name
def poster(mp4name, at=2.0):
    out = IMG + 'p-' + mp4name.rsplit('.', 1)[0] + '.jpg'
    if not os.path.exists(out):
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(at), '-i', DL + mp4name, '-frames:v', '1', '-vf', 'scale=540:-2', out])
    return 'img/' + os.path.basename(out)
def k(b, ext=None):  # arquivo do kit
    for e in ([ext] if ext else ['png', 'jpg', 'mp4', 'webm', 'pdf']):
        p = KIT + 'wmibeachwear-' + b + '.' + e
        if os.path.exists(p): return put(p)
    raise SystemExit('falta ' + b)
def svg(b):
    p = KIT + 'wmibeachwear-' + b + '.svg'
    return put(p) if os.path.exists(p) else None
NOV = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/c/conteudo.json'))
def nv(i): x = next(a for a in NOV if a['id'] == i); return x
def novo(i): ext = 'png' if nv(i)['k'] == 'k' else 'jpg'; return put(NOVO + f'wmibeachwear-{i}.{ext}')

# ---------- POSTS ----------
posts = []
FEEDN = ['Padrão', 'Símbolo', 'Logo', 'Cartões', 'Copos', 'Fachada', 'Tag', 'Foto e frase', 'Totem', 'Paleta', 'Tipografia', 'Papelaria']
for i, n in enumerate(['01-padrao', '02-simbolo', '03-logo', '04-cartoes', '05-copos', '06-fachada', '07-tag', '08-foto-frase', '09-totem', '10-paleta', '11-tipografia', '12-papelaria']):
    posts.append(dict(f=k('post-' + n), t='img', r='4/5', c='feed', n='Arte ' + str(i + 1) + ' · ' + FEEDN[i],
                      cap='A WMI Beachwear tá de cara nova ☀️\nUma marca com cara de verão em cada detalhe.\n\n🛍️ Toca no link da bio e vem conhecer a coleção.\n\n' + H + ' #novamarca'))
LEG = {x['n']: x for x in json.load(open(W + 'legendas.json'))}
# Pôsteres divididos por tema (nunca um balde de 60): data, frase, com foto (lifestyle: amigas, praia, coco) e coleção (peças e cores)
POS_DATA = {6, 12, 14, 33}; POS_FRASE = {11, 29, 40, 50, 53, 56, 58, 60}; POS_FOTO = {9, 32, 35, 37, 41, 51, 52, 54, 55, 57, 59}
def PCAT(n): return 'pos-data' if n in POS_DATA else 'pos-frase' if n in POS_FRASE else 'pos-foto' if n in POS_FOTO else 'pos-colecao'
for n in range(1, 61):
    f = put(W + f'posters/wmi-poster-{n:02d}.jpg', f'wmibeachwear-poster-{n:02d}.jpg')
    posts.append(dict(f=f, t='img', r='4/5', c=PCAT(n), n=f'{n:02d} · ' + LEG[n]['titulo'], cap=FIX(LEG[n]['legenda'])))
for x in NOV:
    if x['c'] in ('conteudo', 'humor', 'datas', 'estilos', 'stories'):
        posts.append(dict(f=novo(x['id']), t='img', r='9/16' if x['k'] == 's' else '4/5', c=x['c'], n=x['n'], cap=x.get('cap'), tip=x.get('tip'), d=x.get('d')))
for s, n in [('story-lancamento', 'Lançamento'), ('story-padrao', 'Padrão da marca'), ('story-perguntas', 'Perguntas')]:
    posts.append(dict(f=k(s), t='img', r='9/16', c='stories', n='Story · ' + n, tip='Story da marca para usar a qualquer momento.'))
DEST = ['biquinis', 'maios', 'saidas', 'novidades', 'avaliacoes', 'contato']
for tom in ['areia', 'turquesa']:
    for d in DEST:
        posts.append(dict(f=k(f'destaque-{tom}-{d}'), t='img', r='9/16', c='destaques', n=f'Destaque {d.capitalize()} · {tom}', tip='Capa de destaque: o desenho fica no círculo do meio.'))
MOCK = [('r-tag.jpg', 'Tag no linho'), ('r-tote.jpg', 'Ecobag'), ('r-cards.jpg', 'Cartões de visita'), ('r-paper.jpg', 'Cartão "obrigada" nas pedras'), ('r-poster.jpg', 'Pôster na parede')]
for f, n in MOCK:
    posts.append(dict(f=put(BB + f, 'wmibeachwear-mockup-' + f[2:]), t='img', r='4/5', c='mockups', n='Mockup · ' + n,
                      cap='A marca na vida real ☀️\n' + n + ' com a identidade nova da WMI.\n\n🛍️ Toca no link da bio e vem conhecer a coleção.\n\n' + H + ' #identidadevisual'))
CARN = ['Logo 3D na parede', 'Prancha da marca', 'Padrão e sacola', 'Monograma na parede', 'Frase sobre a praia', 'A marca em palavras', 'Look e logo', 'Gostou desse verão?']
for i, nm in enumerate(CARN):
    posts.append(dict(f=put(W + f'carrossel-marca/wmibeachwear-carrossel-marca-{i+1:02d}.jpg'), t='img', r='4/5', c='carrossel', n=f'{i+1:02d} · ' + nm, cap='Uma marca com cara de verão ☀️🌊\nDo sol nascendo sobre o mar até a sacola na mão: a WMI tá de cara nova, cheia de detalhe pensado pra você.\n\nArrasta pro lado e vê tudo 👉\n\n🛍️ Toca no link da bio pra garantir o seu. A gente envia pra todo o Brasil.\n\n#wmibeachwear #modapraia #biquini #verao2026 #identidadevisual' if i == 0 else None, tip=None if i == 0 else 'Slide %d de 8: poste todos juntos, na ordem, como carrossel.' % (i+1)))
posts.append(dict(f=put(NOVO + 'wmibeachwear-antes-depois-logo.jpg'), t='img', r='4/5', c='feed', n='Antes e depois da logo',
                  cap='Nova fase, mesma essência 💙\nA WMI Beachwear ganhou uma identidade nova, mais leve e com a cara do verão.\n\nConta pra gente: o que você achou?\n\n' + H + ' #novamarca'))

# ---------- VÍDEOS ----------
vids = []
RB = '\n\n🛍️ Toca no link da bio pra garantir o seu. A gente envia pra todo o Brasil.\n\n#wmibeachwear #modapraia #biquini #verao2026 #reels'
ARR = 'Arrasta pro lado e escolhe o seu ☀️👉\nMinimal Black, Argola Off White, Balconet Turquesa, Tomara que Caia Royal… qual tem a sua cara?\n\nComenta aqui qual você levaria 👇'
RC = {'roleta': 'Qual biquíni tem a sua cara? ☀️\nA roleta parou no Tomara que Caia Argola Royal… mas escolher um só é difícil, né? 😅\n\nComenta aqui onde a roleta devia parar 👇', 'vitrine': ARR, 'arraste-mao': ARR, 'arraste': ARR,
      'celular': 'Seu próximo biquíni tá a um toque ☀️📱\nEscolhe o modelo, a cor e o tamanho e pronto: vai direto pra sacola.', 'teclado': 'Disca o seu verão ☎️☀️\nDo Minimal Black ao Pink Neon: qual número é o seu?\n\nComenta aqui o número do seu favorito 👇',
      'grade': 'Um verão inteiro em 17 segundos ☀️🌊\nCada peça pensada pra valorizar o seu corpo nos dias de sol.\n\nQual é a sua favorita? Comenta aqui 👇', 'acelera-fotos': 'Uma marca, muitas meninas e um verão só ☀️\nVem conhecer a coleção completa da WMI Beachwear.', 'suave': 'Devagar, no ritmo da maré 🌊\nA Summer Collection da WMI pra curtir cada dia de sol.'}
def RCAP(f): return RC[f.replace('wmibeachwear-reel-', '').replace('.mp4', '')] + RB
RL = [x for x in json.load(open(W + 'legendas-reels.json'))]
GI = json.loads(re.search(r'^const I=(\[.*\]);$', open(W + 'galeria.html' if os.path.exists(W + 'galeria.html') else W + 'index.html').read(), re.M).group(1))
for x in [g for g in GI if g['g'] == 'reels']:
    fn = x['src'].split('/')[-1].split('?')[0]; f = put(W + 'reels/' + fn, fn.replace('wmi-', 'wmibeachwear-'))
    vids.append(dict(f=f, t='vid', poster=poster(f, 1.2 if 'grade' not in f else 1.5), r='9/16', c='som', n=x['nome'].replace('Reel ', ''), cap=RCAP(f), tip='Com som próprio, sem direitos autorais.'))
NOVOS = [('ei-ei-ei', 'Ei, ei, ei: olha isso', 'Ei, ei, ei… para tudo e olha isso ☀️\nBiquíni novo pro verão que tá chegando, cada um com a sua cara.\n\nQual você levaria? Comenta aqui 👇'),
 ('quebra-cabeca', 'Quebra-cabeça na areia', 'Peça por peça, o verão vai se montando 🧩☀️\nQuatro looks, um verão só.\n\nQual tem a sua cara? Comenta aqui 👇'),
 ('ei-ei-ei-3', 'Ei, ei, ei · versão 3', 'Ei, ei, ei… para tudo que chegou cor nova ☀️\nNude, turquesa, neon, amarelo e oliva: tem pra todo gosto.\n\nQual é a sua? Comenta aqui 👇'),
 ('quebra-cabeca-3', 'Quebra-cabeça · versão 3', 'Peça por peça, look por look 🧩☀️\nDo azul ao preto básico, cada uma com o seu estilo.\n\nQual você montaria? Comenta aqui 👇'),
 ('caca-palavras-3', 'Caça-palavras · versão 3', 'Achou as quatro? 👀☀️\nBronze, sol, areia e WMI: a receita do verão perfeito.\n\nMarca quem vai com você pra praia 👇'),
 ('ei-ei-ei-2', 'Ei, ei, ei · versão 2', 'Ei, ei, ei… olha isso aqui ☀️\nCinco looks, cinco praias e um verão inteiro pela frente.\n\nQual você levaria? Comenta aqui 👇'),
 ('quebra-cabeca-2', 'Quebra-cabeça · versão 2', 'Monta aí o seu verão 🧩🌊\nDo rosa ao turquesa, peça por peça.\n\nQual tem a sua cara? Comenta aqui 👇'),
 ('caca-palavras-2', 'Caça-palavras · versão 2', 'Achou as quatro? 👀\nBiquíni, verão, praia e WMI: o resumo perfeito do fim de ano.\n\nMarca quem já tá na contagem pro verão 👇'),
 ('caca-palavras', 'Caça-palavras na beira-mar', 'Achou? 👀\nBiquíni, verão, praia… e no fim, WMI. Tudo o que a gente mais ama num caça-palavras só.\n\nMarca aquela amiga que já tá contando os dias pro verão 👇')]
for kk, n, c in NOVOS:
    f = put(W + f'reels/wmi-reel-{kk}.mp4', f'wmibeachwear-reel-{kk}.mp4')
    vids.insert(0, dict(f=f, t='vid', poster=poster(f, 2.5 if kk.startswith('quebra') else 0.0), r='9/16', c='som', n=n, cap=c + RB, tip='Com som próprio, sem direitos autorais. Fundo de praia real (Pexels).'))
AN = [('mar', 'Mar ilustrado'), ('modelo', 'Milena no mar'), ('onda', 'Onda'), ('sol', 'Sol nascendo'), ('brilho', 'Brilho'), ('cascata', 'Cascata'), ('traco', 'Traço'), ('mono', 'Monograma')]
for a, n in AN:
    f = k(f'logo-animado-{a}-story', 'mp4'); vids.append(dict(f=f, t='vid', poster=poster(f, 3), r='9/16', c='logo', n=n + ' · 9:16', tip='Sem som: escolha a música no Instagram.'))
f = k('poster-animado', 'mp4'); vids.append(dict(f=f, t='vid', poster=poster(f, 3), r='9/16', c='logo', n='Pôster animado', tip='Sem som.'))
for a, n in AN:
    f = put(NOVO + f'wmibeachwear-logo-animado-{a}-4x5.mp4'); vids.append(dict(f=f, t='vid', poster=poster(f, 3), r='4/5', c='feed45', n=n + ' · 4:5', tip='Para o feed (4:5). Sem som.'))
for a, n in AN:
    if a == 'modelo': continue
    for c in ['branco', 'profundo']:
        if not os.path.exists(KIT + f'wmibeachwear-logo-animado-{a}-transparente-{c}.webm'): continue
        f = k(f'logo-animado-{a}-transparente-{c}', 'webm')
        vids.append(dict(f=f, t='file', r='1/1', c='transp', n=f'{n} · {c}', tip='Vídeo com fundo transparente (webm) para colocar por cima no CapCut ou no editor.'))
f = put(NOVO + 'wmibeachwear-antes-depois-logo.mp4'); vids.append(dict(f=f, t='vid', poster=poster(f, 1.5), r='9/16', c='antes', n='Logo antes e depois', tip='Reposicionamento: a logo antiga vira a nova. Com som.',
    cap='Nova fase, mesma essência 💙\nOlha só o antes e depois da nossa marca 👀\n\nConta pra gente: o que você achou?\n\n' + H + ' #novamarca'))

# ---------- MARCA (organizada em grupos, do mais usado para o menos) ----------
def it(b, n, bg='#fff', full=0, src=None):
    f = put(src) if src else k(b); s = None if src else svg(b)
    return dict(f=f, svg=s, pv=s or f, t='img', r='1/1', n=n, bg=bg, full=full)
CR, DP, TQ = '#F4EEE8', '#1E4B68', '#0791AA'
M = [
 dict(id='logo', n='Logo', d='A logo principal em cada cor. Use a azul no fundo claro e a branca no fundo escuro.', it=[
   it('logo-profundo', 'Azul profundo', CR), it('logo-turquesa', 'Turquesa', CR), it('logo-branco', 'Branca', DP), it('logo-abismo', 'Abismo', CR),
   it(None, 'Azul · transparente', CR, src=W + 'marca/wmi-logo-azul-transparente.png'), it(None, 'Branca · transparente', DP, src=W + 'marca/wmi-logo-branca-transparente.png')]),
 dict(id='pequeno', n='Para tamanhos pequenos', d='"Moda praia" mais grosso: use quando a logo ficar com menos de 200 px (menu do site, etiqueta, e-mail).', it=[
   it(None, 'Reforçada · azul', CR, src=NOVO + 'wmibeachwear-logo-reforcado-profundo.png'), it(None, 'Reforçada · turquesa', CR, src=NOVO + 'wmibeachwear-logo-reforcado-turquesa.png'), it(None, 'Reforçada · branca', DP, src=NOVO + 'wmibeachwear-logo-reforcado-branco.png')]),
 dict(id='horizontal', n='Horizontal e logotipo', d='Para faixas, rodapé e lugares baixinhos.', it=[it('horizontal-profundo', 'Horizontal azul', CR), it('horizontal-turquesa', 'Horizontal turquesa', CR), it('horizontal-branco', 'Horizontal branca', DP), it('horizontal-areia', 'Horizontal areia', DP), it('logotipo-profundo', 'Logotipo azul', CR), it('logotipo-branco', 'Logotipo branco', DP)]),
 dict(id='monograma', n='Monograma e símbolo', d='O "wmi" e o sol. Servem para ícone, bordado, carimbo e tamanhos mínimos.', it=[it('monograma-profundo', 'Monograma azul', CR), it('monograma-turquesa', 'Monograma turquesa', CR), it('monograma-branco', 'Monograma branco', DP), it('monograma-traco-profundo', 'Com traço · azul', CR), it('monograma-traco-turquesa', 'Com traço · turquesa', CR), it('monograma-traco-branco', 'Com traço · branco', DP), it('sol-profundo', 'Sol azul', CR), it('sol-turquesa', 'Sol turquesa', CR), it('sol-branco', 'Sol branco', DP)]),
 dict(id='selo', n='Selo, avatar e ícones', d='Foto de perfil, selo redondo e ícones do site.', it=[it('selo-profundo', 'Selo azul', CR), it('selo-branco', 'Selo branco', DP), it('selo-areia-no-turquesa', 'Selo no turquesa', '#fff', 1), it('avatar-turquesa', 'Avatar turquesa', '#fff'), it('avatar-profundo', 'Avatar azul', '#fff'), it('avatar-areia', 'Avatar areia', '#fff'), it(None, 'Logo redonda', '#fff', src=W + 'marca/wmi-logo-redonda-512.png'), it('icone-turquesa', 'Ícone turquesa', '#fff'), it('icone-profundo', 'Ícone azul', '#fff'), it('icone-areia', 'Ícone areia', '#fff')]),
 dict(id='fundos', n='Fundos e foto', d='A logo pronta sobre as cores da marca e sobre a foto da Milena.', it=[*[it('fundo-' + b, b.replace('-', ' ').capitalize(), '#fff', 1) for b in ['branco-no-profundo', 'branco-no-turquesa', 'branco-no-mar', 'agua-no-abismo', 'profundo-na-areia', 'profundo-na-espuma', 'turquesa-na-areia', 'turquesa-no-branco']], it(None, 'Sobre foto · 4:5', '#fff', 1, src=KIT + 'wmibeachwear-sobre-foto.jpg'), it(None, 'Sobre foto · story', '#fff', 1, src=KIT + 'wmibeachwear-sobre-foto-story.jpg')]),
 dict(id='padroes', n='Padrões', d='Para papel de seda, sacola, embalagem e fundo de stories.', it=[it('pattern-' + b, 'Padrão ' + b, '#fff', 1) for b in ['profundo', 'turquesa', 'areia', 'bloco', 'transparente']]),
 dict(id='dagua', n="Marca d'água", d='Para proteger as fotos: coloque bem clarinho no canto.', it=[it('marca-dagua-' + b + '-' + c, b.capitalize() + ' · ' + c, CR if c == 'profundo' else DP) for b in ['logo', 'horizontal', 'monograma', 'selo', 'sol'] for c in ['profundo', 'branco']]),
 dict(id='pranchetas', n='Pranchetas', d='Cada versão da logo em cada cor da marca, prontas para apresentação.', it=[it(f'prancheta-{v}-{c}', f'{v.capitalize()} · {c}', '#fff', 1) for v in ['horizontal', 'monograma', 'selo', 'sol'] for c in ['profundo', 'mar', 'turquesa', 'abismo', 'areia', 'branco']]),
 dict(id='mockups', n='Mockups com foto real', d='A marca aplicada em fotos reais (Pexels).', it=[dict(f=p['f'], pv=p['f'], t='img', r='1/1', n=p['n'].replace('Mockup · ', ''), full=1) for p in posts if p['c'] == 'mockups']),
 dict(id='antes', n='Antes e depois', d='A logo antiga e a nova lado a lado (reposicionamento).', it=[dict(f=put(NOVO + 'wmibeachwear-antes-depois-logo.jpg'), pv='wmibeachwear-antes-depois-logo.jpg', t='img', r='1/1', n='Antes e depois', full=1)]),
 dict(id='site', n='Site e link', d='Ícones do site (só o símbolo) e a prévia que aparece no WhatsApp.', it=[it(None, 'Favicon 32 px', '#fff', src=W + 'marca/wmi-favicon-32.png'), it(None, 'Ícone iPhone 180 px', '#fff', src=W + 'marca/wmi-icone-180.png'), it('favicon', 'Favicon 512 px', '#fff'), it(None, 'Prévia de link 1200 × 630', '#fff', 1, src=W + 'marca/wmi-previa-link-1200x630.jpg'), it('guia-bento', 'Guia de uso da marca', '#fff', 1)]),
]
papel = [
 dict(n='Cartão de agradecimento', s='Vai dentro do pedido', d='Frente e verso com a logo e uma mensagem de obrigada.', pdf=None, fr=k('cartao-obrigada-frente'), vs=k('cartao-obrigada-verso')),
 dict(n='Tag do biquíni', s='Etiqueta de peça', d='Frente e verso, com faca de corte para a gráfica.', pdf=None, fr=k('tag-biquini-frente'), vs=k('tag-biquini-verso')),
 dict(n='Adesivo lacre 40 mm', s='Fecha a embalagem', d='Redondo, com faca de corte.', pdf=None, fr=k('adesivo-lacre-40mm'), vs=k('adesivo-lacre-40mm')),
 dict(n='Cartão fidelidade', s='90 × 50 mm', d='10 sóis para carimbar. Combine com a Milena qual será o presente ao completar.', pdf=put(NOVO + 'wmibeachwear-cartao-fidelidade-grafica.pdf'), fr=novo('cartao-fidelidade-frente'), vs=novo('cartao-fidelidade-verso')),
 dict(n='Cartão de cuidados', s='90 × 50 mm', d='Vai junto com o biquíni: 5 cuidados para ele durar mais.', pdf=put(NOVO + 'wmibeachwear-cartao-cuidados-grafica.pdf'), fr=novo('cartao-cuidados-frente'), vs=novo('cartao-cuidados-verso')),
]
for p in papel[:3]:
    nm = {'Cartão de agradecimento': 'cartao-obrigada-frente', 'Tag do biquíni': 'tag-biquini-frente', 'Adesivo lacre 40 mm': 'adesivo-lacre-40mm'}[p['n']]
    p['pdf'] = k(nm, 'pdf')
# vetores e arquivos de gráfica / Canva (lista organizada)
VG = [('Logo principal', r'^logo-(profundo|turquesa|branco|abismo)$'), ('Logo horizontal', r'^horizontal-'), ('Logotipo', r'^logotipo-'), ('Monograma', r'^monograma-'),
      ('Símbolo e selo', r'^(sol|selo)-'), ('Ícones e avatar', r'^(icone|avatar|favicon)'), ("Marca d'água", r'^marca-dagua-'), ('Fundos', r'^fundo-'), ('Padrões', r'^pattern-'),
      ('Pranchetas', r'^prancheta-'), ('Papelaria', r'^(cartao|tag|adesivo)'), ('Arquivos para o Canva', r'^canva-')]
vet = []
allv = sorted(f for f in os.listdir(KIT) if f.endswith(('.svg', '.pdf', '.eps')))
for g, rx in VG:
    items = []
    for f in allv:
        b = f.replace('wmibeachwear-', '').rsplit('.', 1)[0]
        if re.search(rx, b): items.append(dict(f=put(KIT + f), n=b.replace('-', ' ').replace('dagua', "d'água").capitalize(), x=f.rsplit('.', 1)[1].upper()))
    if items: vet.append(dict(g=g, it=items))
cores = [['Creme', '#F4EEE8', 'Fundo claro principal dos posts'], ['Céu', '#CFE3EE', 'Detalhes no fundo escuro'], ['Turquesa', '#0791AA', 'Destaques e palavras em itálico'],
         ['Azul', '#2E6E97', 'Painéis e botões'], ['Azul profundo', '#1E4B68', 'Fundo escuro e textos'], ['Abismo', '#0B3D4F', 'Logo principal']]

# ---------- AGENDA (60 dias, 3 por dia: Feed, Stories, Extra) ----------
PF = json.load(open(W + 'plano-feed.json'))
byday = {}
for x in PF: byday.setdefault(x['data'], x)
DATAS = {x['d']: x for x in NOV if x['c'] == 'datas'}
def P_(f): return next(p for p in posts if p['f'] == f)
def asitem(p, lab, sec):
    o = dict(t=p['t'], f=p['f'], cap=p.get('cap'), tip=p.get('tip'), lab=lab, sec=sec)
    if p.get('poster'): o['poster'] = p['poster']
    return o
stories_rot = [p for p in posts if p['c'] == 'stories' and not p.get('d')]
extras = []
pools = [[v for v in vids if v['c'] == 'som'], [p for p in posts if p['c'] == 'humor'], [p for p in posts if p['c'] == 'conteudo'], [p for p in posts if p['c'] == 'estilos'], [v for v in vids if v['c'] == 'feed45'], [p for p in posts if p['c'] == 'mockups']]
labs = ['Reels', 'Humor', 'Conteúdo', 'Estilo', 'Logo 4:5', 'Mockup']
idx = [0] * len(pools)
PLAN = []; d0 = datetime.date(2026, 11, 29)
for i in range(60):
    d = d0 + datetime.timedelta(days=i); key = d.strftime('%d/%m'); wd = (d.weekday() + 1) % 7
    if key == '29/11': feed = asitem(P_('wmibeachwear-antes-depois-logo.jpg'), 'Nova fase', 'feed')
    elif key in DATAS: feed = asitem(P_(f"wmibeachwear-{DATAS[key]['id']}.jpg"), 'Data', 'datas')
    elif key in byday and 'reels/' in byday[key]['src']:
        fn = byday[key]['src'].split('/')[-1].replace('wmi-', 'wmibeachwear-'); feed = asitem(next((v for v in vids if v['f'] == fn), next(v for v in vids if 'roleta' in v['f'])), 'Reels', 'som')
    elif key in byday:
        n = int(re.search(r'poster-(\d+)', byday[key]['src']).group(1)); feed = asitem(P_(f'wmibeachwear-poster-{n:02d}.jpg'), 'Pôster', 'posteres')
    else: feed = asitem(posts[i % 12], 'Feed da marca', 'feed')
    if key in ('24/12', '25/12'): st = P_('wmibeachwear-story-natal.jpg')
    elif key in ('31/12', '01/01'): st = P_('wmibeachwear-story-2027.jpg')
    elif key in ('18/12', '19/12', '20/12', '21/12', '22/12', '23/12'): st = P_('wmibeachwear-story-contagem.jpg')
    elif wd == 1: st = P_('wmibeachwear-story-novidade.jpg')
    else: st = stories_rot[i % len(stories_rot)]
    story = asitem(st, 'Stories', 'stories')
    j = i % len(pools); pool = pools[j]; x = pool[idx[j] % len(pool)]; idx[j] += 1
    extra = asitem(x, labs[j], x['c'])
    if key == '29/11': extra = asitem(next(v for v in vids if v['c'] == 'antes'), 'Reels', 'antes')
    PLAN.append(dict(k=key, y=d.year, m=d.month - 1, d=d.day, wd=wd, items=[feed, story, extra]))

for g in ['wmibeachwear-logo-redonda.png']: pass
put(W + 'marca/wmi-logo-redonda-512.png', 'wmibeachwear-logo-redonda.png')
put('/home/user/nydeprojetos/nyde/acervo/a/kit/nyde-logo-preto.svg', 'nyde-logo-preto.svg')
put(KIT + 'wmibeachwear-logo-profundo.svg'); put(KIT + 'wmibeachwear-monograma-traco-profundo.svg')
# padrão de fundo da tela de Início (GERAR-PADRAO.py da skill, com o monograma da WMI)
pass  # tile do Início feito à parte: monograma pequeno e inteiro no centro do tile (nunca cortado)
ALL = [f for f in FILES]
DATA = dict(posts=posts, vids=vids, M=M, papel=papel, cores=cores, PLAN=PLAN, ALL=ALL, VET=vet)
json.dump(DATA, open(os.path.dirname(os.path.abspath(__file__)) + '/data.json', 'w'), ensure_ascii=False)
print('posts', len(posts), 'vids', len(vids), 'marca', sum(len(m['it']) for m in M), 'vet', sum(len(v['it']) for v in vet), 'arquivos', len(FILES))
