# App da marca da NYDE no padrão da skill (motor do app da WMI, com filtro "Tudo", pôsteres por categoria,
# filtro sem sair da aba, logo da capa com respiro e zoom na tela cheia).
import os, re, json, shutil, subprocess, datetime
SCR = '/tmp/claude-0/-home-user/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad'
HUB = SCR + '/hub2'; A = HUB + '/a/'
OUT = '/home/user/nydeprojetos/nyde/app/'; DL = OUT + 'dl/'; IMG = OUT + 'img/'
for d in (DL, IMG): os.makedirs(d, exist_ok=True)
TPL = open(SCR + '/wmi_app.html').read()
P = json.loads(re.search(r'const P = (\[.*?\]);\n', open(HUB + '/index.html').read(), re.S).group(1).replace('<\\/', '</'))
PID = {p['id']: p for p in P}
def tags5(c):
    if not c: return c
    lines = c.rstrip().split('\n'); last = lines[-1]
    if last.strip().startswith('#'):
        h = [w for w in last.split() if w.startswith('#')][:5]; lines[-1] = ' '.join(h)
    return '\n'.join(lines)
FILES = []
def put(src, name=None):
    name = name or os.path.basename(src); dst = DL + name
    if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src): shutil.copy(src, dst)
    if name not in FILES: FILES.append(name)
    return name
def poster(mp4, at=None):
    out = IMG + 'p-' + os.path.basename(mp4).rsplit('.', 1)[0] + '.jpg'
    if not os.path.exists(out):
        d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.normpath(DL + mp4)], capture_output=True, text=True).stdout or 4)
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(at if at else d * .7), '-i', os.path.normpath(DL + mp4), '-frames:v', '1', '-vf', 'scale=540:-2', out])
    return 'img/' + os.path.basename(out)
H5 = '#nydecreative #identidadevisual #branding #designcomintencao #logodesign'
CTA = '\n\nMe chama pelo link da bio 🖤\n\n' + H5

# ---------- POSTS ----------
posts = []
FEEDN = ['Padrão', 'Símbolo', 'Logo', 'Cartões', 'Copos', 'Fachada', 'Caderno', 'Frase', 'Totem', 'Paleta', 'Tipografia', 'Papelaria']
for i, f in enumerate(sorted(os.listdir(A + 'feed'))):
    posts.append(dict(f=put(A + 'feed/' + f), t='img', r='4/5', c='feed', n='Arte ' + str(i + 1) + ' · ' + FEEDN[i],
        cap='Uma marca, muitas formas ✨\nA identidade da NYDE Creative em cada detalhe.' + CTA))
seq = PID['sequencia']
for it in seq['items']:
    posts.append(dict(f=put(A + it['src'][2:]), t='img', r='4/5', c='lanc', n=it.get('label', ''), cap=tags5(it.get('cap'))))
cap = PID['capa']
posts.append(dict(f=put(A + cap['items'][0]['src'][2:]), t='img', r='4/5', c='lanc', n='Capa de revista · Edição Nº 01', cap=tags5(cap['caption'])))
cl = PID['carrossel-logo']
for i, it in enumerate(cl['items']):
    posts.append(dict(f=put(A + it['src'][2:]), t='img', r='4/5', c='carlogo', n=f'Slide {i+1:02d} de 20', cap=tags5(cl['caption'])))
cm = PID['carrossel-marca']
for i, it in enumerate(cm['items']):
    if it['kind'] == 'img':
        posts.append(dict(f=put(A + it['src'][2:]), t='img', r='4/5', c='carmarca', n=f'Slide {i+1:02d} de 20', cap=tags5(cm['caption'])))
    else:
        f = put(A + it['src'][2:]); posts.append(dict(f=f, t='vid', poster=poster(f), r='4/5', c='carmarca', n=f'Slide {i+1:02d} de 20 · vídeo', cap=tags5(cm['caption'])))
mk = PID['mockups']
for it in mk['items']:
    posts.append(dict(f=put(A + it['src'][2:]), t='img', r='4/5', c='mockdes', n='Mockup · ' + it['src'].split('mockup-')[-1][3:-4].replace('-', ' '), cap=tags5(mk['caption'])))
for f in sorted(os.listdir(A + 'mockups')):
    if f.endswith('.jpg') and 'painel' not in f:
        posts.append(dict(f=put(A + 'mockups/' + f), t='img', r='1/1', c='mockfoto', n='Mockup com foto · ' + f[12:-4].replace('-', ' '),
            cap='A marca em todo lugar ✨\nA NYDE Creative aplicada na vida real.' + CTA))
PXN = {'bloco-cortica': 'Bloco na bandeja de cortiça', 'bloco-flores': 'Bloco com flores secas', 'caderno-espiral': 'Caderno espiral', 'caneca': 'Caneca',
       'canecas-dupla': 'Dupla de canecas', 'cartoes-fundo-preto': 'Cartões no fundo preto', 'cartoes-pedra': 'Cartões na pedra', 'cartoes-pretos': 'Cartões pretos com hot stamping',
       'ecobag': 'Ecobag', 'sacola-kraft': 'Sacola kraft'}
for f in sorted(os.listdir(A + 'mockups-px')):
    k = f[15:-4]
    posts.append(dict(f=put(A + 'mockups-px/' + f), t='img', r='1/1' if k == 'canecas-dupla' else '4/5', c='mockpx', n='Mockup foto real · ' + PXN.get(k, k),
        cap='Do papel para a vida real ✨\nA NYDE Creative em cada detalhe: papelaria, embalagem e presença de marca.' + CTA))
# ---------- PROJETOS (portfólio para o feed da NYDE) ----------
from PIL import Image
R0 = '/home/user/nydeprojetos/'
def leg(path):
    try: return tags5(open(R0 + path).read().strip())
    except Exception: return None
def ratio(src):
    if src.endswith('.mp4'):
        o = subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().split(',')
        w, h = int(o[0]), int(o[1])
    else: w, h = Image.open(src).size
    r = w / h
    return '9/16' if r < .62 else ('4/5' if r < .9 else ('1/1' if r < 1.2 else '16/9'))
def proj(c, folder, files, n0, cap):
    for i, f in enumerate(files):
        src = R0 + folder + '/' + f; nm = '../../' + ('' if folder.startswith('nyde/') else '../') + folder.replace('nyde/', '', 1) + '/' + f if folder.startswith('nyde/') else '../../../' + folder + '/' + f
        FILES.append(nm)
        it = dict(f=nm, t='vid' if f.endswith('.mp4') else 'img', r=ratio(src), c=c, n=n0(i, f), cap=cap, tip='Peça de portfólio para o feed da NYDE.')
        if it['t'] == 'vid': it['poster'] = poster(nm)
        posts.append(it)
L = lambda d: sorted(x for x in os.listdir(R0 + d) if x.endswith(('.jpg', '.mp4')))
cw = [x for x in L('nyde/carrossel-case-wmi') if x.startswith('nyde-case-wmi')]
proj('pwmi', 'nyde/carrossel-case-wmi', cw, lambda i, f: f'Case WMI · {i+1:02d} de {len(cw)}', leg('nyde/carrossel-case-wmi/legenda.txt'))
bw = L('nyde/carrossel-brand-board-wmi')
proj('pwmi', 'nyde/carrossel-brand-board-wmi', bw, lambda i, f: f'Brand board WMI · {i+1:02d}', leg('nyde/carrossel-brand-board-wmi/legenda.txt'))
cn = [x for x in L('nyde/case-nathalia-matos') if x.startswith('nyde-case-')]
proj('pnat', 'nyde/case-nathalia-matos', cn, lambda i, f: f'Case Nathalia · {i+1:02d} de {len(cn)}', leg('nyde/case-nathalia-matos/legenda.txt'))
bn = [x for x in L('nyde/case-nathalia-matos') if x.startswith('nyde-brand-board')]
proj('pnat', 'nyde/case-nathalia-matos', bn, lambda i, f: f'Brand board Nathalia · {i+1:02d}', leg('nyde/case-nathalia-matos/legenda-brand-board.txt'))
pcd = 'penteadeiras-coutinho/carrossel-nyde'; capP = leg(pcd + '/legenda.txt')
cp = [x for x in L(pcd) if x.startswith('nyde-penteadeiras')]
proj('ppc', pcd, cp, lambda i, f: f'Case Penteadeiras · {i+1:02d} de {len(cp)}', capP)
proj('ppc', pcd, [x for x in L(pcd) if 'brandboard' in x], lambda i, f: f'Brand board Penteadeiras · {i+1:02d}', capP)
proj('ppc', pcd, [x for x in L(pcd) if '-foto-' in x], lambda i, f: 'Mockup com foto · ' + f.split('-foto-')[1][:-4].replace('-', ' '), capP)
proj('pstory', pcd, [x for x in L(pcd) if x.startswith('story-')], lambda i, f: 'Story Penteadeiras · ' + f[9:-4].replace('-', ' '), None)
for it in reversed(json.load(open(R0 + 'nyde/promo-inauguracao/posts-promo.json'))):
    nm = '../../promo-inauguracao/' + it['f']; FILES.append(nm)
    posts.insert(0, dict(f=nm, t='img', r='4/5', c='promo', n=it['n'], cap=it['cap'], tip='Post da promoção: um a cada dois dias em dezembro.'))
CAPV = open(R0 + 'nyde/promo-inauguracao/legenda-vagas.txt').read()
for fn, rr, nn in [('nyde-vagas-story.jpg', '9/16', 'Vagas · story'), ('nyde-vagas-post.jpg', '4/5', 'Vagas · post')]:
    nm = '../../promo-inauguracao/' + fn; FILES.append(nm)
    posts.insert(0, dict(f=nm, t='img', r=rr, c='promo', n=nn, cap=CAPV, tip='Atualize as bolinhas a cada marca fechada.'))
CAPC = open(R0 + 'nyde/promo-inauguracao/legenda-carrossel.txt').read()
for i in range(10, 0, -1):
    nm = '../../promo-inauguracao/nyde-carrossel-inauguracao-%02d.jpg' % i; FILES.append(nm)
    posts.insert(0, dict(f=nm, t='img', r='4/5', c='promo', n='Carrossel contínuo · %02d de 10' % i, cap=CAPC, tip='Poste os 10 juntos, em ordem, num só carrossel.'))
CMAP = {'marca': 'cmarca', 'loja': 'cloja', 'foto': 'cfoto', 'como': 'ccomo', 'motiv': 'cmotiv', 'humor': 'chumor'}
for it in json.load(open(R0 + 'nyde/conteudo/posts.json')):
    nm = '../../conteudo/' + it['f']; FILES.append(nm)
    posts.append(dict(f=nm, t='img', r='4/5', c=CMAP[it['c']], n=it['n'], cap=it['cap'], tip='Conteúdo para variar o feed. Veja o plano em nyde/conteudo.'))
DN = {'sobre': 'Sobre', 'servicos': 'Serviços', 'portfolio': 'Portfólio', 'logos': 'Logos', 'sites': 'Sites', 'avaliacoes': 'Avaliações', 'promo': 'Promoção', 'processo': 'Processo', 'duvidas': 'Dúvidas', 'contato': 'Contato'}
for v in ('claro', 'escuro', 'grafite'):
    for k, nmk in DN.items():
        nm = '../../destaques/nyde-destaque-%s-%s.jpg' % (v, k); FILES.append(nm)
        posts.append(dict(f=nm, t='img', r='9/16', c='destaques', n='Destaque ' + v + ' · ' + nmk, cap=None, tip='Capa de destaque: no Instagram, Destaques > Editar destaque > Editar capa. Nome curto: ' + nmk + '.'))

CATN_EXTRA = {'promo': 'Promoção · Inauguração', 'cmarca': 'Conteúdo · Dicas de marca', 'cloja': 'Conteúdo · Dicas para loja', 'cfoto': 'Conteúdo · Com foto', 'ccomo': 'Conteúdo · Como começar', 'cmotiv': 'Conteúdo · Para lembrar', 'chumor': 'Conteúdo · Humor', 'pwmi': 'Projeto · WMI Beachwear', 'pnat': 'Projeto · Nathalia Matos', 'ppc': 'Projeto · Penteadeiras Coutinho', 'pstory': 'Projeto · Stories', 'lanc': 'Lançamento', 'carlogo': 'Carrossel · Criação de logo', 'carmarca': 'Carrossel · Marca com vídeos', 'mockdes': 'Mockups · Estúdio', 'mockfoto': 'Mockups · Foto real', 'mockpx': 'Mockups · Fotos reais (novos)'}

# ---------- VÍDEOS ----------
vids = []
def addv(f, c, n, r, cap=None, tip=None):
    f = put(A + 'reel/' + f) if os.path.exists(A + 'reel/' + f) else put(A + 'motion/' + f)
    vids.append(dict(f=f, t='vid', poster=poster(f), r=r, c=c, n=n, cap=tags5(cap), tip=tip))
nm = '../../promo-inauguracao/nyde-reel-sua-marca-99.mp4'; FILES.append(nm)
vids.insert(0, dict(f=nm, t='vid', poster=poster(nm, 2.6), r='9/16', c='promo', n='Reel · Ei, para e olha isso', cap=open(R0 + 'nyde/promo-inauguracao/legenda-reel.txt').read(), tip='Reel da promoção com som próprio. Poste como reel.'))
nm2 = '../../promo-inauguracao/nyde-reel-colagem.mp4'; FILES.append(nm2)
vids.insert(1, dict(f=nm2, t='vid', poster=poster(nm2, 5.2), r='9/16', c='promo', n='Reel · Colagem peça por peça', cap=open(R0 + 'nyde/promo-inauguracao/legenda-reel-colagem.txt').read(), tip='Reel em stop motion com som de papel. Poste como reel.'))
SOM = 'Com som próprio, sem direitos autorais.'
ri = PID['reel-identidade']; capR = ri['caption']
for f, n in [('nyde-reel-acelera.mp4', 'Acelera'), ('nyde-reel-acelera-escuro.mp4', 'Acelera escuro'), ('nyde-reel-acelera-claro.mp4', 'Acelera claro'),
             ('nyde-reel-acelera-retrato.mp4', 'Acelera retrato'), ('nyde-reel-rapido.mp4', 'Rápido'), ('nyde-reel-relampago.mp4', 'Relâmpago')]:
    addv(f, 'som', n, '9/16', capR, SOM)
rm = PID['reel-manifesto']
addv('nyde-reel-criatividade.mp4', 'som', 'Manifesto · Criatividade', '9/16', rm['caption'], SOM)
addv('nyde-reel-manifesto.mp4', 'som', 'Manifesto · Intenção', '9/16', rm['caption'], SOM)
rs = PID['reel-simbolo']
addv('nyde-reel-simbolo-v2.mp4', 'som', 'Símbolo iluminado', '9/16', rs['caption'], SOM)
addv('nyde-reel-simbolo.mp4', 'som', 'Símbolo', '9/16', rs['caption'], SOM)
addv('nyde-reel-mockups.mp4', 'som', 'A marca em todo lugar', '9/16', PID['reel-mockups']['caption'], SOM)
def addp(folder, f, n, cap):
    src = R0 + folder + '/' + f; nm = '../../' + folder.replace('nyde/', '', 1) + '/' + f; FILES.append(nm); vids.append(dict(f=nm, t='vid', poster=poster(nm), r=ratio(src), c='proj', n=n, cap=cap, tip='Reel de portfólio para o feed da NYDE.'))
addp('nyde/carrossel-case-wmi', 'nyde-reel-case-wmi.mp4', 'Case WMI · 9:16', leg('nyde/carrossel-case-wmi/legenda-reel.txt'))
addp('nyde/carrossel-case-wmi', 'nyde-reel-case-wmi-4x5.mp4', 'Case WMI · 4:5', leg('nyde/carrossel-case-wmi/legenda-reel.txt'))
addp('nyde/case-nathalia-matos', 'nyde-reel-nathalia-matos.mp4', 'Case Nathalia · 9:16', leg('nyde/case-nathalia-matos/legenda-reel.txt'))
addp('nyde/case-nathalia-matos', 'nyde-feed-nathalia-matos-4x5.mp4', 'Case Nathalia · 4:5', leg('nyde/case-nathalia-matos/legenda-video-feed.txt'))
for f, n in [('nyde-feed-caminhao.mp4', 'A gente segura o seu negócio'), ('nyde-feed-traco.mp4', 'O traço que escreve'), ('nyde-feed-holofote.mp4', 'Logo no holofote')]:
    pid = {'nyde-feed-caminhao.mp4': 'feed-caminhao', 'nyde-feed-traco.mp4': 'feed-traco', 'nyde-feed-holofote.mp4': 'feed-holofote'}[f]
    addv(f, 'feed45', n, '4/5', PID[pid]['caption'], 'Formato do feed (4:5). ' + SOM)
for f, n in [('nyde-logo-desenho.mp4', 'Desenho'), ('nyde-logo-mascara.mp4', 'Máscara'), ('nyde-logo-padrao.mp4', 'Padrão'),
             ('nyde-logo-cores.mp4', 'Cores'), ('nyde-logo-selo.mp4', 'Selo'), ('nyde-logo-cortina.mp4', 'Cortina')]:
    addv(f, 'logo', n + ' · 9:16', '9/16', None, 'Sem som: escolha a música no Instagram.')

# ---------- MARCA ----------
K = A + 'kit/'
def kit(b, n, bg, full=0):
    png = b + ('.jpg' if b.endswith('foto') else '.png'); f = put(K + png)
    s = put(K + b + '.svg') if os.path.exists(K + b + '.svg') else None
    return dict(f=f, svg=s, pv=s or f, t='img', r='1/1', n=n, bg=bg, full=full)
CL = '#F4F3F0'; DK = '#262628'
M = [
 dict(id='logo', n='Logo', d='A logo principal em cada cor. Escura no fundo claro, branca no fundo escuro.', it=[
   kit('nyde-logo-preto', 'Preta', CL), kit('nyde-logo-grafite', 'Grafite', CL), kit('nyde-logo-cinza', 'Cinza', CL), kit('nyde-logo-branco', 'Branca', DK)]),
 dict(id='fundos', n='Fundos e foto', d='A logo já aplicada nos fundos da paleta e sobre foto.', it=[
   kit('nyde-logo-escuro-fundo-claro', 'Escura no claro', None, 1), kit('nyde-logo-branco-fundo-grafite', 'Branca no grafite', None, 1),
   kit('nyde-logo-grafite-fundo-osso', 'Grafite no osso', None, 1), kit('nyde-logo-preto-fundo-nevoa', 'Preta na névoa', None, 1),
   kit('nyde-logo-branco-fundo-preto', 'Branca no preto', None, 1), kit('nyde-logo-branco-fundo-grafite-medio', 'Branca no grafite médio', None, 1),
   kit('nyde-logo-cinza-fundo-escuro', 'Cinza no escuro', None, 1), kit('nyde-logo-sobre-foto', 'Sobre foto', None, 1)]),
 dict(id='monograma', n='Monograma e símbolo', d='O “n” da NYDE, com e sem o traço.', it=[
   kit('nyde-monograma-traco-preto', 'Com traço · preto', CL), kit('nyde-monograma-traco-branco', 'Com traço · branco', DK),
   kit('nyde-monograma-preto', 'Símbolo · preto', CL), kit('nyde-monograma-branco', 'Símbolo · branco', DK)]),
 dict(id='selo', n='Selo, avatar e ícones', d='Para foto de perfil, aplicativo, favicon e etiquetas.', it=[
   kit('nyde-avatar-circulo-grafite', 'Avatar (foto de perfil)', CL), kit('nyde-selo-circulo-vazado', 'Selo', CL),
   kit('nyde-icone-quadrado-grafite', 'Ícone grafite', CL), kit('nyde-icone-quadrado-claro', 'Ícone claro', DK), kit('nyde-favicon-512', 'Favicon 512', CL)]),
]
pdf = put(A + 'catalogo/nyde-catalogo-de-servicos.pdf')
papel = [dict(n='Catálogo de serviços', s='PDF de 15 páginas', d='Serviços, valores e pacotes, no formato de celular.', pdf=pdf,
              fr=put(A + 'catalogo/pagina-01.jpg', 'nyde-catalogo-p01.jpg'), vs=put(A + 'catalogo/pagina-02.jpg', 'nyde-catalogo-p02.jpg'))]
cores = [['Névoa', '#F7F7F5', 'Fundo claro principal'], ['Osso', '#ECEBE8', 'Fundo claro alternativo'], ['Bruma', '#D6D5D1', 'Detalhes e linhas'],
         ['Pedra', '#9A9994', 'Textos de apoio'], ['Grafite', '#57565A', 'Painéis e destaques'], ['Carvão', '#1C1C1D', 'Logo e fundo escuro']]
VET = [dict(g='Logo e versões', it=[dict(f=x['svg'], n=x['n'], x='SVG') for s in M for x in s['it'] if x.get('svg')])]

# ---------- AGENDA (30 dias) ----------
feedp = [p for p in posts if p['c'] in ('lanc', 'feed')]; extras = [p for p in posts if p['c'] in ('mockpx', 'mockdes', 'mockfoto')] + [v for v in vids if v['c'] == 'feed45']
reels = [v for v in vids if v['c'] in ('som', 'logo')]
PLAN = []; d0 = datetime.date(2026, 11, 30); SPECIAL = {}
for i in range(30):
    d = d0 + datetime.timedelta(days=i); k = d.strftime('%d/%m')
    f1 = feedp[i % len(feedp)]; f2 = reels[i % len(reels)]; f3 = extras[i % len(extras)]
    PLAN.append(dict(k=k, y=d.year, m=d.month - 1, d=d.day, wd=(d.weekday() + 1) % 7, items=[
        dict(t=f1['t'], f=f1['f'], cap=f1.get('cap'), tip=None, lab='Feed', sec='feed'),
        dict(t=f2['t'], f=f2['f'], poster=f2.get('poster'), cap=f2.get('cap'), tip='Reels ou stories. ' + (f2.get('tip') or ''), lab='Reels', sec='stories'),
        dict(t=f3['t'], f=f3['f'], poster=f3.get('poster'), cap=f3.get('cap'), tip=None, lab='Extra', sec='extra')]))
for k in ['24/12', '25/12', '31/12', '01/01']: SPECIAL[k] = 1
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import patch_criar; patch_criar.enrich(posts)
DATA = dict(posts=posts, vids=vids, M=M, papel=papel, cores=cores, PLAN=PLAN, ALL=FILES, VET=VET)

# ---------- HTML a partir do motor da WMI ----------
s = TPL
m = re.search(r'const DATA\s*=\s*(\{.*?\});\n', s, re.S)
s = s[:m.start(1)] + json.dumps(DATA, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + s[m.end(1):]
R = [
 ('<title>WMI Beachwear · App da marca</title>', '<title>NYDE Creative · App da marca</title>'),
 ('href="dl/wmibeachwear-favicon.png"', 'href="dl/nyde-favicon-512.png"'), ('href="marca/wmi-icone-180.png"', 'href="dl/nyde-icone-quadrado-grafite.png"'),
 ('family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Jost:wght@300;400;500&family=Allura', 'family=Jost:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400'),
 ("--bg:#F6F2EE;--paper:#FFFFFF;--ink:#16334A;--graf:#1E4B68;--soft:#4F6573;--mute:#8A99A3;--line:#E4E0DA;--gold:#0791AA;",
  "--bg:#F4F3F0;--paper:#FFFFFF;--ink:#1C1C1D;--graf:#2A2A2D;--soft:#57565A;--mute:#9A9994;--line:#E5E3DE;--gold:#9A9994;"),
 ("--display:'Cormorant Garamond',Georgia,serif;", "--display:'Jost','Helvetica Neue',Arial,sans-serif;"), ("--sig:'Allura',cursive;", "--sig:'Jost',sans-serif;"),
 ('<meta name="theme-color" content="#F6F2EE">', '<meta name="theme-color" content="#F4F3F0">'),
 ('src="dl/wmibeachwear-monograma-traco-profundo.svg" alt="" class="tlogo"><div class="tname"><b>WMI Beachwear</b><span>Moda praia · app da marca</span>',
  'src="dl/nyde-monograma-traco-preto.svg" alt="" class="tlogo"><div class="tname"><b>NYDE Creative</b><span>Design com intenção · app da marca</span>'),
 ('<img src="dl/wmibeachwear-logo-profundo.svg" alt="WMI Beachwear">', '<img src="dl/nyde-logo-preto.svg" alt="NYDE Creative" style="max-width:260px">'),
 ('<div class="porNyde"><span class="rot">identidade criada por</span><img src="dl/nyde-logo-preto.svg" alt="NYDE Creative"></div><div class="fio"></div>',
  '<div class="porNyde"><span class="rot">app da marca</span></div><div class="fio"></div>'),
 ('<img src="dl/wmibeachwear-logo-redonda.png" alt="WMI Beachwear">', '<img src="dl/nyde-avatar-circulo-grafite.png" alt="NYDE Creative">'),
 ('Tudo o que criamos para a WMI, num lugar só. Toque para explorar.', 'Tudo o que criamos para a NYDE, num lugar só. Toque para explorar.'),
 ('url(img/padrao-wmi.png) 0 0/150px 150px repeat;opacity:.06', 'url(dl/nyde-monograma-preto.svg) 0 0/70px 76px repeat;opacity:.035'),
 ('<p>Creme e azul profundo são a base; o turquesa é o destaque. Toque para copiar o código.</p>', '<p>Seis tons de cinza, do névoa ao carvão. Toque para copiar o código.</p>'),
 ('<div class="ty"><div style="font:500 52px/1 var(--display)">Aa Bb Cc</div><small>Cormorant Garamond · títulos e frases</small></div>\n <div class="ty"><div style="font:400 54px/1.1 var(--sig);color:var(--gold)">moda praia</div><small>Allura · palavras de destaque, com moderação</small></div>\n <div class="ty"><div style="font:300 20px/1.5 var(--body)">Biquínis, maiôs e saídas de praia para o seu verão.</div><small>Jost Light · textos e rótulos em caixa alta espaçada</small></div>',
  '<div class="ty"><div style="font:300 52px/1 var(--display)">Aa <b style="font-weight:500">Bb</b> Cc</div><small>Jost Light e Medium · títulos com uma palavra em destaque</small></div>\n <div class="ty"><div style="font:300 20px/1.5 var(--body)">Design com intenção, do Brasil para o mundo.</div><small>Jost Light · textos e rótulos em caixa alta espaçada</small></div>'),
 ('<li><b>Respiro:</b> deixe em volta da logo um espaço livre do tamanho do sol.</li>', '<li><b>Respiro:</b> deixe em volta da logo um espaço livre da altura do “n”.</li>'),
 ('<li><b>Fundo:</b> azul no fundo claro, branca no fundo escuro ou na foto. Nunca turquesa sobre azul.</li>', '<li><b>Fundo:</b> escura no fundo claro, branca no fundo escuro ou na foto. Mantenha o contraste.</li>'),
 ('<li><b>Sobre foto:</b> a logo fica em área lisa (céu, mar, areia), nunca sobre o rosto ou o corpo.</li>', '<li><b>Sobre foto:</b> a logo fica em área lisa, nunca sobre o rosto.</li>'),
 ("filename:'wmibeachwear-identidade.zip'", "filename:'nyde-creative-app.zip'"), ("aDown('wmibeachwear-identidade.zip',blob)", "aDown('nyde-creative-app.zip',blob)"),
 ('#0791AA', '#57565A'), ('#2E6E97', '#3A3A3D'), ('#1E4B68', '#2A2A2D'), ('rgba(7,145,170', 'rgba(87,86,90'), ('rgba(22,51,74', 'rgba(28,28,29'),
 ('#F8F5F2', '#F4F3F0'), ('rgba(248,245,242', 'rgba(244,243,240'), ('#16334A', '#1C1C1D'),
]
for a, b in R:
    if a not in s: print('aviso: não achei', a[:60])
    s = s.replace(a, b)
# categorias novas dos posts e dos vídeos
s = s.replace("const CATN={tudo:'Tudo',posteres:'Pôsteres',", "const CATN={tudo:'Tudo',posteres:'Pôsteres'," + ','.join(f"{k}:'{v}'" for k, v in CATN_EXTRA.items()) + ",")
s = s.replace("const cats=['tudo','feed','pcol','pcor','pfra','conteudo','humor','datas','estilos','stories','destaques','mockups']",
              "const cats=['tudo','promo','cmarca','cloja','cfoto','ccomo','cmotiv','chumor','destaques','pwmi','pnat','ppc','pstory','feed','lanc','carlogo','carmarca','mockpx','mockdes','mockfoto','pcol','pcor','pfra','conteudo','humor','datas','estilos','stories','mockups']")
s = s.replace("const ar=x=>(x.c==='stories'||x.c==='destaques')?'9/16':'4/5';", "const ar=x=>(x.c==='stories'||x.c==='destaques')?'9/16':(x.r||'4/5');")
s = re.sub(r"const G=\[\['som','Reels com som'.*?\]\];",
  "const G=[['promo','Promoção · Inauguração','Reel da promoção com som próprio.'],['proj','Projetos de clientes','Reels dos cases para postar no feed da NYDE.'],['som','Reels com som','Som próprio, sem direitos autorais. Prontos para postar.'],['feed45','Vídeos para o feed · 4:5','No tamanho certo do feed, com som.'],['logo','Logo em movimento · 9:16','Para stories e reels. Sem som: escolha a música no Instagram.']];", s, count=1, flags=re.S)
s = s.replace('new File([b],n,', "new File([b],n.split('/').pop(),").replace('a.download=n;', "a.download=n.split('/').pop();")
s = re.sub(r'filename:n([,}])', lambda mm: "filename:n.split('/').pop()" + mm.group(1), s)
s = re.sub(r"const SPECIAL=\{[^}]*\};", "const SPECIAL=" + json.dumps(SPECIAL) + ";", s, count=1)
# versão nos arquivos novos para o celular não mostrar cópia antiga
import time as _t
def _ver(m):
    p = m.group(1); fp = os.path.normpath(DL + p)
    v = int(os.path.getmtime(fp)) if os.path.exists(fp) else int(_t.time())
    return '"f":"' + p + '?v=' + str(v) + '"'
s = re.sub(r'"f":"(\.\./\.\./(?:promo-inauguracao|destaques|conteudo)/[^"?]+)"', _ver, s)
s = s.replace("split('/').pop()", "split('/').pop().split('?')[0]")
if 'http-equiv="Cache-Control"' not in s:
    s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta http-equiv="Cache-Control" content="no-cache">', 1)
s = s.replace("GAL=n=>/\\.(jpg|jpeg|png|mp4)$/i.test(n);", "GAL=n=>/\\.(jpg|jpeg|png|mp4)$/i.test(n.split('?')[0]);")
s = s.replace("MT=n=>n.endsWith('.mp4')?'video/mp4':n.endsWith('.png')?'image/png':n.endsWith('.svg')?'image/svg+xml':n.endsWith('.pdf')?'application/pdf':'image/jpeg'",
              "MT=m=>{const n=m.split('?')[0];return n.endsWith('.mp4')?'video/mp4':n.endsWith('.png')?'image/png':n.endsWith('.svg')?'image/svg+xml':n.endsWith('.pdf')?'application/pdf':'image/jpeg'}")
s = patch_criar.patch_html(s)
open(OUT + 'index.html', 'w').write(s)
shutil.copy(SCR + '/hub2/a/kit/nyde-avatar-circulo-grafite.png', OUT + 'thumb.jpg') if False else None
print('posts', len(posts), 'vids', len(vids), 'arquivos', len(FILES))
