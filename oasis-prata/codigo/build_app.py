"""Monta o App da marca Oásis Prata em /home/user/nydeprojetos/oasis-prata/"""
import json, os, shutil, subprocess, glob
from plano import plan
SRC = os.path.dirname(os.path.abspath(__file__)); os.chdir(SRC)
OUT = '/home/user/nydeprojetos/oasis-prata'; P = 'oasis-prata-'
for d in ('dl', 'img'): os.makedirs(f'{OUT}/{d}', exist_ok=True)
pieces = json.loads(subprocess.check_output(['node', '-e', "console.log(JSON.stringify(require('./pieces.js').L))"]))
PC = {p['id']: p for p in pieces}
files = set()
def cp(src, name=None):
    name = name or os.path.basename(src); shutil.copy(src, f'{OUT}/dl/{name}'); files.add(name); return name
# kit
for f in glob.glob('out/kit/*'):
    if f.endswith('.svg') or f.endswith('.png') or f.endswith('.jpg'): cp(f)
for f in glob.glob('out/posts/*.jpg'): cp(f)
for f in glob.glob('out/videos/*.mp4'):
    n = cp(f); poster = f'{OUT}/img/p-{n[:-4]}.jpg'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '3.8' if 'logo' in n else ('2.0' if 'encerramento' in n else '0'), '-i', f, '-frames:v', '1', '-q:v', '3', '-vf', 'scale=540:-1', poster])
shutil.copy('/root/.claude/skills/synced/869aadc7-ac78-4843-9a9e-cff775da3181_095b9031-0f7c-42da-8519-c51c9db12a79/criacao-de-logos/scripts/jszip.min.js', OUT)
shutil.copy('/home/user/nydeprojetos/nyde/app/dl/nyde-logo-preto.svg', f'{OUT}/img/nyde-logo-preto.svg')
shutil.copy('out/kit/oasis-prata-padrao-claro.jpg', f'{OUT}/img/padrao.jpg')

CATN = {'feed': 'Feed da marca', 'dona': 'Quem faz a Oásis', 'frases': 'Frases com o Á', 'decotes': 'Colar × decote', 'catalogo': 'Vitrine do catálogo', 'festas': 'Natal e Réveillon (fotos)', 'colecoes': 'Coleções', 'pecas': 'Peças', 'conteudo': 'Conteúdo', 'datas': 'Natal e Ano Novo', 'stories': 'Stories', 'destaques': 'Capas de destaque'}
posts = []
for p in pieces:
    r = '9/16' if p['h'] == 1920 else '4/5'
    posts.append(dict(f=f"{P}{p['id']}.jpg", t='img', r=r, c=p['cat'], n=p['n'], cap=p.get('cap', ''), tip=p.get('tip', '')))
HS = '\n\n👇 Peças no link da bio\n📲 Pedidos pelo WhatsApp (21) 99182-0325\n\n#oasisprata #joiasdeprata #prata #acessoriosfemininos #joiasfemininas'
VC = {
 'reels-suave': ('vivo', 'Suave', '9/16', 'As fotos passam devagar, com zoom leve e transição suave. Som de piano e sininho.', 'Prata e um respiro no meio do verde 🌿✨' + HS),
 'feed-suave-4x5': ('vivo', 'Suave · feed 4:5', '4/5', 'Mesma ideia no formato do feed.', 'Seu oásis de prata 🌿' + HS),
 'reels-suave-dona': ('vivo', 'Suave com a dona', '9/16', 'Só a Milena, com transições lentas.', 'Quem faz a Oásis 🤍 Milena Marins (@_millenamarins)' + HS),
 'reels-acelera-fotos': ('som', 'Acelera com as meninas', '9/16', 'A logo fica fixa e as fotos trocam cada vez mais rápido. Som próprio.', 'Prata, verde e muito brilho ✨' + HS),
 'reels-acelera-claro': ('som', 'Acelera claro', '9/16', 'Versão com painéis claros entre as fotos.', 'Brilho que não pede licença 🤍' + HS),
 'reels-acelera-dona': ('som', 'Acelera com a dona', '9/16', 'Só fotos da @_millenamarins.', 'Quem faz a Oásis 🤍 Milena Marins (@_millenamarins)' + HS),
 'feed-acelera-4x5': ('som', 'Acelera · feed 4:5', '4/5', 'O Acelera no formato do feed.', 'Seu oásis de prata ✨' + HS),
 'reels-manifesto': ('som', 'Manifesto', '9/16', '"Você é uma pequena região fértil em pleno deserto", palavra por palavra, as coleções e a logo.', 'Você é uma pequena região fértil em pleno deserto ✨' + HS),
 'reels-grade': ('som', 'Grade 3×3', '9/16', 'As fotos entram numa grade em preto e branco, ganham cor e a câmera entra na do meio.', 'Qual dessas é a sua cara? 👀' + HS),
 'reels-roleta': ('som', 'Roleta', '9/16', 'Um quadradinho acende até parar no Bracelete duo. Sem preço.', 'Deixei a roleta escolher… e deu Bracelete duo 💫 Qual você ia querer?' + HS),
 'reels-teclado': ('som', 'Teclado', '9/16', 'Cada tecla vira uma peça, com som de discar, e a ligação abre as peças em tela cheia.', 'Liga pra Oásis 📞✨' + HS),
 'reels-vitrine': ('som', 'Vitrine', '9/16', 'As meninas recortadas passam como numa vitrine, com o nome da peça embaixo.', 'Passa pro lado e escolhe a sua 👉' + HS),
 'logo-revelando-claro': ('logo', 'Máscara · claro', '9/16', 'As letras sobem uma a uma e o acento cai.', 'Oásis Prata e Acessórios ✨' + HS),
 'logo-revelando-escuro': ('logo', 'Máscara · escuro', '9/16', 'A mesma animação no fundo preto.', 'Oásis Prata e Acessórios 🤍' + HS),
 'logo-desenho': ('logo', 'Desenho', '9/16', 'O Á se desenha, encolhe e vira a letra da logo.', 'Oásis ✨' + HS),
 'logo-padrao': ('logo', 'Padrão', '9/16', 'Os Á giram, se alinham e a câmera entra até a logo.', 'Oásis ✨' + HS),
 'logo-cores': ('logo', 'Cores', '9/16', 'A logo passa pelas cores da marca.', 'Oásis ✨' + HS),
 'logo-selo': ('logo', 'Selo', '9/16', 'O anel se desenha, o texto gira e o Á entra.', 'Oásis ✨' + HS),
 'logo-cortina': ('logo', 'Cortina', '9/16', 'Um painel sobe e revela a logo.', 'Oásis ✨' + HS),
 'logo-cortina-escuro': ('logo', 'Cortina · escuro', '9/16', 'A cortina no fundo preto.', 'Oásis ✨' + HS),
 'logo-revelando-4x5': ('logo4', 'Máscara · 4:5', '4/5', 'Para o feed ou carrossel.', 'Oásis ✨' + HS),
 'logo-desenho-4x5': ('logo4', 'Desenho · 4:5', '4/5', 'Para o feed ou carrossel.', 'Oásis ✨' + HS),
 'logo-padrao-4x5': ('logo4', 'Padrão · 4:5', '4/5', 'Para o feed ou carrossel.', 'Oásis ✨' + HS),
 'logo-cores-4x5': ('logo4', 'Cores · 4:5', '4/5', 'Para o feed ou carrossel.', 'Oásis ✨' + HS),
 'logo-selo-4x5': ('logo4', 'Selo · 4:5', '4/5', 'Para o feed ou carrossel.', 'Oásis ✨' + HS),
 'logo-cortina-4x5': ('logo4', 'Cortina · 4:5', '4/5', 'Para o feed ou carrossel.', 'Oásis ✨' + HS),
 'reels-encerramento': ('final', 'Encerramento com @', '9/16', 'Cole no fim dos seus Reels: logo, @oasis.prata e "peças no link da bio".', ''),
}
vids = [dict(f=f'{P}{k}.mp4', t='vid', poster=f'img/p-{P}{k}.jpg', c=c, n=n, r=r, tip=tip, cap=cap) for k, (c, n, r, tip, cap) in VC.items() if os.path.exists(f'out/videos/{P}{k}.mp4')]
if os.path.exists(f'out/videos/{P}logo-desenho-transparente.webm'): cp(f'out/videos/{P}logo-desenho-transparente.webm'); vids.append(dict(f=f'{P}logo-desenho-transparente.webm', t='file', c='final', n='Logo animada transparente (webm)', r='9/16', tip='Fundo transparente para usar no CapCut ou no editor por cima dos seus vídeos.', poster='img/p-transparente.jpg', cap=''))
VIDK = {v['f']: v for v in vids}
def kit(n, b, bg=None, full=False):
    ext = '.png' if os.path.exists(f'out/kit/{P}{b}.png') else '.jpg'
    return dict(f=P + b + ext, svg=P + b + '.svg', pv=P + b + '.svg', n=n, bg=bg, full=full, t='img')
M = [
 dict(id='logo', n='Logo principal', d='A logo que você já usa, agora em vetor: nítida em qualquer tamanho, em todas as cores.',
      it=[kit('Preta', 'logo-preto', '#F4F2ED'), kit('Branca', 'logo-branco', '#141414'), kit('Grafite', 'logo-grafite', '#F4F2ED'), kit('Prata', 'logo-prata', '#141414'), kit('Verde mata', 'logo-musgo', '#F4F2ED')]),
 dict(id='assinatura', n='Assinatura', d='Logo com "prata e acessórios" embaixo. Para etiqueta, cartão e rodapé do site.',
      it=[kit('Preta', 'assinatura-preto', '#F4F2ED'), kit('Branca', 'assinatura-branco', '#141414'), kit('Grafite', 'assinatura-grafite', '#F4F2ED')]),
 dict(id='redonda', n='Logo redonda', d='Igual à foto do seu perfil. Use em adesivo, tag e embalagem.',
      it=[kit('Branca', 'redonda-branca', '#E4E2DC'), kit('Osso', 'redonda-osso', '#E4E2DC'), kit('Preta', 'redonda-preta', '#E4E2DC'), kit('Verde mata', 'redonda-musgo', '#E4E2DC'), kit('Prata', 'redonda-prata', '#E4E2DC')]),
 dict(id='monograma', n='Monograma Á', d='O A com o acento é o símbolo da marca. Para ícone, carimbo, gravação e tamanhos pequenos.',
      it=[kit('Preto', 'monograma-preto', '#F4F2ED'), kit('Branco', 'monograma-branco', '#141414'), kit('Prata', 'monograma-prata', '#141414'), kit('Verde mata', 'monograma-musgo', '#F4F2ED')]),
 dict(id='letra', n='Letra A da marca', d='O A da logo para usar dentro de frases, no lugar do A de uma palavra-chave (Aura, Alura, Oásis). Uma palavra por frase, nunca em todas.',
      it=[kit('Preta', 'letra-a-preto', '#F4F2ED'), kit('Branca', 'letra-a-branco', '#141414'), kit('Verde mata', 'letra-a-musgo', '#F4F2ED')]),
 dict(id='aplicacoes', n='Ícones, avatar e selo', d='Foto de perfil, ícone de app e selo redondo para lacre de embalagem.',
      it=[kit('Avatar preto', 'avatar-preto', '#E4E2DC'), kit('Avatar osso', 'avatar-osso', '#E4E2DC'), kit('Ícone preto', 'icone-preto', '#E4E2DC'), kit('Ícone osso', 'icone-osso', '#E4E2DC'), kit('Selo preto', 'selo-preto', '#E4E2DC'), kit('Selo osso', 'selo-osso', '#E4E2DC')]),
 dict(id='site', n='Site e link', d='Ícones da aba do navegador e do celular (só o símbolo, para não virar borrão).',
      it=[kit('Favicon 32 px', 'favicon-32', '#F4F2ED'), kit('Ícone iPhone 180 px', 'favicon-180', '#F4F2ED'), kit('Ícone 512 px', 'favicon-512', '#F4F2ED')]),
 dict(id='fundos', n='Fundos', d='Artes prontas 2400 × 1800 px, nas cores da marca.',
      it=[kit(n, b, None, True) for n, b in [('Preto no osso', 'fundo-preto-no-osso'), ('Branco no preto', 'fundo-branco-no-preto'), ('Branco no verde', 'fundo-branco-no-musgo'), ('Preto na prata', 'fundo-preto-na-prata'), ('Prata no grafite', 'fundo-prata-no-grafite'), ('Preto na areia', 'fundo-preto-na-areia')]]),
 dict(id='padroes', n='Padrões', d='Só símbolos inteiros. Para papel de seda, saquinho, caixa e fundo de stories.',
      it=[kit('Claro', 'padrao-claro', None, True), kit('Escuro', 'padrao-escuro', None, True), kit('Verde mata', 'padrao-musgo', None, True)]),
]
cores = [['Ônix', '#141414', 'A cor da logo. Textos e fundos escuros.'], ['Prata', '#BFC1C0', 'O brilho da marca. Detalhes e logo sobre preto.'], ['Osso', '#F4F2ED', 'Fundo claro principal.'],
         ['Mata', '#565A3A', 'O verde do ensaio. Fundo de destaque.'], ['Areia', '#B6966E', 'Tom quente, só em detalhes.'], ['Grafite', '#3A3A38', 'Textos de apoio.']]
bios = ['Oásis Prata e Acessórios ✨\nPrata pra usar todo dia, do básico ao brilho\n📲 Pedidos: (21) 99182-0325\n👇 Peças no site',
        '🤍 Seu oásis de prata\nPeças delicadas e marcantes pra todo look\nPor @_millenamarins · 📲 (21) 99182-0325\n👇 Compre pelo link',
        'Prata que acompanha você 🌿\nBrincos, colares, anéis e pulseiras\nNovidades toda semana no site\n👇 Garanta a sua']
PL = plan()
def item(kind, key, lab):
    if kind == 'vid':
        v = VIDK[f'{P}{key}.mp4']; return dict(v, lab=lab)
    p = PC[key]; return dict(f=f'{P}{key}.jpg', t='img', r='9/16' if p['h'] == 1920 else '4/5', n=p['n'], cap=p.get('cap', ''), tip=p.get('tip', ''), lab=lab, c=p['cat'])
for d in PL:
    d['items'] = [item(k, key, lab) for (k, key), lab in zip(d['items'], ['Feed', 'Stories', 'Extra'])]
ALL = sorted(files)
RES = json.load(open('pesquisa.json'))
# editor: cópia do modelo das artes, fontes, fotos leves e html-to-image
ED = f'{OUT}/ed'; os.makedirs(f'{ED}/fotos', exist_ok=True); os.makedirs(f'{ED}/fonts', exist_ok=True)
for fn in ('art.html', 'shapes.js', 'pieces.js', 'html-to-image.js'): shutil.copy(fn, f'{ED}/{fn}')
for fn in os.listdir('fonts'): shutil.copy(f'fonts/{fn}', f'{ED}/fonts/{fn}')
from PIL import Image as _I
for fn in os.listdir('fotos'):
    if not os.path.exists(f'{ED}/fotos/{fn}') or os.path.getmtime(f'fotos/{fn}') > os.path.getmtime(f'{ED}/fotos/{fn}'):
        _I.open(f'fotos/{fn}').convert('RGB').save(f'{ED}/fotos/{fn}', quality=82, optimize=True)
EDITAVEIS = [p['id'] for p in pieces if p['cat'] != 'destaques']
DATA = dict(editaveis=EDITAVEIS, zap={'num': '(21) 99182-0325', 'url': 'https://wa.me/5521991820325', 'nome': 'Milena Marins'}, res=RES, posts=posts, vids=vids, M=M, cores=cores, bios=bios, PLAN=PL, ALL=ALL, CATN=CATN, P=P)
CSS = open('app/app.css').read(); JS = open('app/client.js').read()
html = f'''<!doctype html><html lang="pt-br"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Oásis Prata · App da marca</title>
<meta name="description" content="Identidade, posts, agenda e vídeos da Oásis Prata, criados pela NYDE Creative.">
<meta property="og:title" content="Oásis Prata · App da marca"><meta property="og:description" content="Tudo da marca num lugar só: agenda, posts, vídeos e arquivos.">
<meta property="og:image" content="https://of-s.github.io/nydeprojetos/oasis-prata/img/previa.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:url" content="https://of-s.github.io/nydeprojetos/oasis-prata/"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#F4F2ED">
<link rel="icon" href="dl/{P}favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="dl/{P}favicon-180.png">
<link rel="artifact-thumbnail" href="img/previa.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Jost:wght@300;400;500&display=swap">
<style>{CSS}</style></head><body>
<main id="app"></main>
<nav class="tabs" aria-label="Seções"><div class="tabin">
<a href="#inicio" data-v="inicio"><svg viewBox="0 0 24 24"><path d="M4 11.5L12 5l8 6.5V19a1.5 1.5 0 0 1-1.5 1.5H15v-5h-6v5H5.5A1.5 1.5 0 0 1 4 19z"/></svg><span>Início</span></a>
<a href="#agenda" data-v="agenda"><svg viewBox="0 0 24 24"><rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg><span>Agenda</span></a>
<a href="#posts" data-v="posts"><svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.5"/></svg><span>Posts</span></a>
<a href="#videos" data-v="videos"><svg viewBox="0 0 24 24"><rect x="3.5" y="4.5" width="17" height="15" rx="3"/><path d="M10 9l5 3-5 3z"/></svg><span>Vídeos</span></a>
<a href="#marca" data-v="marca"><svg viewBox="0 0 24 24"><path d="M12 3l2.2 6.3L21 12l-6.8 2.7L12 21l-2.2-6.3L3 12l6.8-2.7z"/></svg><span>Marca</span></a></div></nav>
<div id="vw" class="vw" hidden></div><div id="tst" role="status"></div>
<script src="jszip.min.js"></script>
<script>const DATA={json.dumps(DATA, ensure_ascii=False).replace('</', '<\\/')};
{JS}</script></body></html>'''
open(f'{OUT}/index.html', 'w').write(html)
print('ok', len(posts), len(vids), sum(len(s['it']) for s in M), len(ALL), round(len(html) / 1024), 'KB')
