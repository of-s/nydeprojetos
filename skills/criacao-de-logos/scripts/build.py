"""Folha de variações de logo da NYDE Creative (HTML único, tudo embutido)."""
import base64, io
from PIL import Image

A = "/home/user/studio-lash/nyde-creative/src/assets"
NM = "/home/user/studio-lash/nyde-creative/node_modules"
OUT = "/home/user/studio-lash/NYDE Creative - Variações de logo.html"


def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()


LOGO_SVG = open("/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/brand/hi/logo.svg").read()
LOGO = "data:image/svg+xml;base64," + base64.b64encode(LOGO_SVG.replace("currentColor", "#000").encode()).decode()  # máscara vetorial
# foto em jpg leve para o exemplo "sobre foto"
im = Image.open(f"{A}/portrait-hero.webp").convert("L").convert("RGB")
im.thumbnail((700, 900))
buf = io.BytesIO(); im.save(buf, "JPEG", quality=78)
PHOTO = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
JOST = b64(f"{NM}/@fontsource-variable/jost/files/jost-latin-wght-normal.woff2", "font/woff2")
JOSTX = b64(f"{NM}/@fontsource-variable/jost/files/jost-latin-ext-wght-normal.woff2", "font/woff2")
PLEX = b64(f"{NM}/@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2", "font/woff2")

# monograma "n" redesenhado em vetor a partir das proporções do logo (arco + pernas + traço)
def mono(under=True, cls="mono"):
    bar = '<rect x="0" y="300" width="212" height="11" rx="5.5"/>' if under else ""
    vb = "0 0 215 315" if under else "0 0 215 230"
    return (f'<svg class="{cls}" viewBox="{vb}" aria-label="Monograma n">'
            f'<path d="M25 225V107a82 82 0 0 1 164 0v118" fill="none" stroke="currentColor" stroke-width="50"/>'
            f'<g fill="currentColor">{bar}</g></svg>')


def logo(cls="", color="var(--ink)"):
    return f'<div class="logo {cls}" style="background:{color}" role="img" aria-label="NYDE Creative"></div>'


DL = {}  # nome_arquivo -> data URI (preenchido depois da renderização)
JOBS = []  # arquivos a gerar


def dl_links(files):
    if not files:
        return ""
    return '<div class="dl">' + "".join(f'<a class="dlb" data-file="{f}" download="{f}">↓ {f.rsplit(".",1)[1].upper()}</a>' for f in files) + '</div>'


def tile(bg, inner, label, sub="", fg="var(--ink)", extra="", files=None):
    return (f'<figure class="tile {extra}"><div class="stage" style="background:{bg};color:{fg}">{inner}{dl_links(files)}</div>'
            f'<figcaption><b>{label}</b><span>{sub}</span></figcaption></figure>')


P = "#f7f7f5"; BONE = "#ecebe8"; MIST = "#d6d5d1"; STONE = "#9a9994"; GRAPH = "#57565a"; INK = "#1c1c1d"; DARK = "#262628"

sec = []

sec.append(f'''<section><p class="eyebrow">01 · logo principal</p><h2>a assinatura<br><b>completa</b></h2>
<p class="lead">Use sempre que houver espaço. É a versão mais forte e mais reconhecível da marca.</p>
<div class="grid g2">
{tile(P, logo("lg", INK), "Principal escura", "Sobre fundos claros · #1C1C1D", extra="big", files=['nyde-logo-escuro-fundo-claro.png', 'nyde-logo-preto.svg'])}
{tile(DARK, logo("lg", P), "Principal branca", "Sobre grafite e fundos escuros · #F7F7F5", fg=P, extra="big", files=['nyde-logo-branco-fundo-grafite.png', 'nyde-logo-branco.svg'])}
</div></section>''')

sec.append(f'''<section><p class="eyebrow">02 · tons monocromáticos</p><h2>uma cor,<br><b>vários tons</b></h2>
<p class="lead">A marca é sempre de uma cor só. Escolha o tom pelo contraste com o fundo.</p>
<div class="grid g4">
{tile(P, logo("md", INK), "Preto suave", "#1C1C1D sobre claro", files=['nyde-logo-preto.png', 'nyde-logo-preto.svg'])}
{tile(P, logo("md", GRAPH), "Grafite", "#57565A sobre claro", files=['nyde-logo-grafite.png', 'nyde-logo-grafite.svg'])}
{tile(BONE, logo("md", GRAPH), "Grafite no cinza", "#57565A sobre #ECEBE8", files=['nyde-logo-grafite-fundo-osso.png', 'nyde-logo-grafite-fundo-osso.svg'])}
{tile(MIST, logo("md", INK), "Preto no cinza", "#1C1C1D sobre #D6D5D1", files=['nyde-logo-preto-fundo-nevoa.png', 'nyde-logo-preto-fundo-nevoa.svg'])}
{tile(INK, logo("md", P), "Branca no preto", "#F7F7F5 sobre #1C1C1D", fg=P, files=['nyde-logo-branco-fundo-preto.png', 'nyde-logo-branco-fundo-preto.svg'])}
{tile(GRAPH, logo("md", P), "Branca no grafite", "#F7F7F5 sobre #57565A", fg=P, files=['nyde-logo-branco-fundo-grafite-medio.png', 'nyde-logo-branco-fundo-grafite-medio.svg'])}
{tile(DARK, logo("md", STONE), "Cinza no escuro", "#9A9994 sobre #262628", fg=P, files=['nyde-logo-cinza-fundo-escuro.png', 'nyde-logo-cinza-fundo-escuro.svg'])}
{tile(f"url({PHOTO}) center 22%/cover", logo("md", P), "Sobre foto", "Branca, foto em preto e branco", fg=P, extra="photo", files=['nyde-logo-sobre-foto.jpg'])}
</div></section>''')

sec.append(f'''<section><p class="eyebrow">03 · monograma</p><h2>a primeira letra,<br><b>o “n”</b></h2>
<p class="lead">Para espaços pequenos ou quadrados: foto de perfil, ícone, selo, favicon e detalhes de papelaria.</p>
<div class="grid g4">
{tile(P, mono(), "n com traço", "Escuro sobre claro", files=['nyde-monograma-traco-preto.png', 'nyde-monograma-traco-preto.svg'])}
{tile(DARK, mono(), "n com traço", "Branco sobre grafite", fg=P, files=['nyde-monograma-traco-branco.png', 'nyde-monograma-traco-branco.svg'])}
{tile(P, mono(False), "n simples", "Escuro sobre claro", files=['nyde-monograma-preto.png', 'nyde-monograma-preto.svg'])}
{tile(INK, mono(False), "n simples", "Branco sobre preto", fg=P, files=['nyde-monograma-branco.png', 'nyde-monograma-branco.svg'])}
{tile(BONE, '<div class="badge circle dark">' + mono(cls="mono sm") + '</div>', "Círculo cheio", "Foto de perfil", files=['nyde-avatar-circulo-grafite.png', 'nyde-avatar-circulo-grafite.svg'])}
{tile(P, '<div class="badge circle line">' + mono(cls="mono sm") + '</div>', "Círculo vazado", "Selo e carimbo", files=['nyde-selo-circulo-vazado.png', 'nyde-selo-circulo-vazado.svg'])}
{tile(BONE, '<div class="badge square dark">' + mono(False, "mono sm") + '</div>', "Quadrado arredondado", "Ícone de app e favicon", files=['nyde-icone-quadrado-grafite.png', 'nyde-icone-quadrado-grafite.svg'])}
{tile(DARK, '<div class="badge square light">' + mono(False, "mono sm") + '</div>', "Quadrado claro", "Ícone sobre fundo escuro", fg=P, files=['nyde-icone-quadrado-claro.png', 'nyde-icone-quadrado-claro.svg'])}
</div></section>''')

sec.append(f'''<section><p class="eyebrow">04 · aplicações</p><h2>a marca<br><b>no dia a dia</b></h2>
<div class="grid g3">
<figure class="tile"><div class="stage" style="background:{BONE}">
  <div class="ig"><div class="badge circle dark avatar">{mono(cls="mono sm")}</div>
  <div><b>nyde.creative</b><span>Agência criativa · Brasil e mundo</span></div></div>{dl_links(["nyde-avatar-circulo-grafite.png"])}
</div><figcaption><b>Instagram e WhatsApp</b><span>Monograma no círculo grafite</span></figcaption></figure>

<figure class="tile"><div class="stage" style="background:{BONE}">
  <div class="tab"><div class="dots"><i></i><i></i><i></i></div><div class="tabchip"><div class="badge square dark fav">{mono(False, "mono xs")}</div>NYDE Creative</div></div>
  {dl_links(["nyde-favicon-512.png","nyde-favicon-512.svg"])}<div class="favs"><div class="badge square dark f64">{mono(False, "mono xs")}</div><div class="badge square dark f32">{mono(False, "mono xs")}</div><div class="badge square dark f16">{mono(False, "mono xs")}</div></div>
</div><figcaption><b>Favicon</b><span>64, 32 e 16 px</span></figcaption></figure>

<figure class="tile"><div class="stage cards" style="background:{MIST}">
  <div class="bcard front">{logo("sm", P)}</div>
  <div class="bcard back"><b>Stephany Matos</b><span>CEO · Fundadora</span><span>(21) 99037-6802 · @nyde.creative</span>{mono(cls="mono corner")}</div>
</div><figcaption><b>Cartão de visita</b><span>Frente grafite, verso claro</span></figcaption></figure>
</div></section>''')

sec.append(f'''<section><p class="eyebrow">05 · regras de uso</p><h2>respiro e<br><b>tamanho mínimo</b></h2>
<div class="grid g2">
<figure class="tile"><div class="stage" style="background:{P}">
  <div class="clear"><span class="x t">x</span><span class="x l">x</span>{logo("md", INK)}</div>
</div><figcaption><b>Área de proteção</b><span>Deixe livre ao redor uma distância igual à largura de uma perna do “n” (x)</span></figcaption></figure>
<figure class="tile"><div class="stage" style="background:{P}">
  <div class="mins"><div>{logo("min1", INK)}<span>logo · mín. 90 px</span></div><div>{mono(False, "mono min2")}<span>monograma · mín. 16 px</span></div></div>
</div><figcaption><b>Tamanho mínimo</b><span>Abaixo disso, a leitura fica comprometida</span></figcaption></figure>
</div>
<p class="eyebrow mt">evite</p>
<div class="grid g4">
{tile(P, logo("md wrong stretch", INK), "Não distorcer", "Mantenha a proporção", extra="no")}
{tile(P, logo("md wrong rot", INK), "Não girar", "Sempre na horizontal", extra="no")}
{tile(P, logo("md", "#b5651d"), "Não colorir", "Só tons da paleta", extra="no")}
{tile(f"url({PHOTO}) center 22%/cover", logo("md", INK), "Sem contraste", "Escura sobre foto escura", extra="no photo")}
</div></section>''')

sw = [("Papel", P, INK), ("Osso", BONE, INK), ("Névoa", MIST, INK), ("Pedra", STONE, INK), ("Grafite", GRAPH, P), ("Tinta", INK, P)]
sec.append(f'''<section><p class="eyebrow">06 · cores e tipografia</p><h2>a paleta<br><b>monocromática</b></h2>
<div class="swatches">{''.join(f'<div class="sw" style="background:{c};color:{t}"><b>{n}</b><span>{c.upper()}</span></div>' for n,c,t in sw)}</div>
<div class="type">
  <div><p class="eyebrow">fonte principal · Jost</p><p class="t1">marcas que não <b>passam</b> despercebidas.</p><p class="t2">Leve (300) para textos · Média (500) para destaques · Semibold (600) para títulos curtos</p></div>
  <div><p class="eyebrow">fonte de apoio · IBM Plex Mono</p><p class="t3">ETAPA 01 · ID 0001 · NYDE CREATIVE</p><p class="t2">Para etiquetas e pequenos detalhes técnicos</p></div>
</div></section>''')

CSS = f'''
@font-face{{font-family:Jost;src:url({JOST}) format('woff2');font-weight:100 900}}
@font-face{{font-family:Jost;src:url({JOSTX}) format('woff2');font-weight:100 900;unicode-range:U+0100-024F}}
@font-face{{font-family:Plex;src:url({PLEX}) format('woff2')}}
:root{{--paper:{P};--bone:{BONE};--mist:{MIST};--stone:{STONE};--graphite:{GRAPH};--ink:{INK};--dark:{DARK}}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{background:var(--paper);color:var(--ink);font-family:Jost,system-ui,sans-serif;font-weight:300;-webkit-font-smoothing:antialiased}}
b{{font-weight:500}}
.wrap{{max-width:1200px;margin:0 auto;padding:0 max(20px,env(safe-area-inset-right)) 80px max(20px,env(safe-area-inset-left))}}
.top{{display:flex;justify-content:space-between;align-items:center;padding:28px 0}}
.top .logo{{width:120px}}
.eyebrow{{font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:var(--stone);font-weight:400}}
.hero{{background:var(--dark);color:var(--paper);border-radius:28px;padding:56px 40px;margin-bottom:24px}}
.hero h1{{font-weight:300;font-size:clamp(34px,6vw,64px);line-height:1.04;letter-spacing:-.02em;margin-top:14px}}
.hero p.lead{{color:rgba(247,247,245,.7)}}
section{{padding:64px 0 8px;border-top:1px solid var(--mist)}}
.hero+section{{border-top:0}}
h2{{font-weight:300;font-size:clamp(28px,4vw,44px);line-height:1.06;letter-spacing:-.02em;margin:12px 0 10px}}
.lead{{max-width:560px;font-size:16px;line-height:1.6;color:var(--graphite);margin-bottom:26px}}
.mt{{margin-top:34px;margin-bottom:12px}}
.grid{{display:grid;gap:14px}}
.g2{{grid-template-columns:repeat(2,minmax(0,1fr))}}
.g3{{grid-template-columns:repeat(3,minmax(0,1fr))}}
.g4{{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(max-width:900px){{.g4{{grid-template-columns:repeat(2,minmax(0,1fr))}}.g3{{grid-template-columns:1fr}}}}
@media(max-width:560px){{.g2{{grid-template-columns:1fr}}.hero{{padding:40px 24px}}}}
.tile{{min-width:0}}
.stage{{position:relative;aspect-ratio:4/3;border-radius:20px;display:flex;align-items:center;justify-content:center;overflow:hidden;border:1px solid rgba(28,28,29,.06)}}
.big .stage{{aspect-ratio:16/9}}
figcaption{{display:flex;flex-direction:column;gap:2px;padding:10px 4px 0;font-size:13px}}
figcaption b{{font-weight:500}}
figcaption span{{color:var(--stone)}}
.logo{{aspect-ratio:3492/1557;-webkit-mask:url({LOGO}) center/contain no-repeat;mask:url({LOGO}) center/contain no-repeat}}
.logo.lg{{width:min(62%,420px)}}
.logo.md{{width:62%}}
.logo.sm{{width:58%}}
.mono{{height:52%;width:auto}}
.mono.sm{{height:52%}}
.mono.xs{{height:58%}}
.badge{{display:flex;align-items:center;justify-content:center}}
.badge.circle{{width:46%;aspect-ratio:1;border-radius:50%}}
.badge.square{{width:42%;aspect-ratio:1;border-radius:24%}}
.badge.dark{{background:var(--dark);color:var(--paper)}}
.badge.light{{background:var(--paper);color:var(--ink)}}
.badge.line{{border:2px solid var(--ink);color:var(--ink)}}
.photo .stage{{border:0}}
.ig{{display:flex;align-items:center;gap:14px;background:var(--paper);border-radius:18px;padding:16px 18px;width:84%}}
.ig .avatar{{width:62px;flex:none}}
.ig b{{display:block;font-size:15px}}
.ig span{{font-size:12px;color:var(--stone)}}
.tab{{position:absolute;top:16px;left:16px;right:16px;display:flex;align-items:center;gap:12px;background:var(--paper);border-radius:12px;padding:8px 10px}}
.dots{{display:flex;gap:5px}} .dots i{{width:8px;height:8px;border-radius:50%;background:var(--mist)}}
.tabchip{{display:flex;align-items:center;gap:8px;font-size:12px;background:var(--bone);border-radius:8px;padding:5px 10px}}
.fav{{width:16px;border-radius:4px}}
.favs{{display:flex;align-items:flex-end;gap:18px;margin-top:46px}}
.favs .badge.f64{{width:64px;border-radius:15px}} .favs .badge.f32{{width:32px;border-radius:8px}} .favs .badge.f16{{width:16px;border-radius:4px}}
.tab .badge.fav{{width:16px;border-radius:4px}}
.cards{{gap:12px;padding:0 16px}}
.bcard{{position:relative;width:46%;aspect-ratio:85/55;border-radius:8px;display:flex;flex-direction:column;justify-content:center;padding:10px;box-shadow:0 14px 28px -14px rgba(0,0,0,.35)}}
.bcard.front{{background:var(--dark);align-items:center}}
.bcard.back{{background:var(--paper);gap:2px;font-size:9px}}
.bcard.back b{{font-size:11px}}
.bcard.back span{{color:var(--graphite)}}
.mono.corner{{position:absolute;right:9px;bottom:9px;height:28%;color:var(--ink)}}
.clear{{position:relative;width:70%;padding:5.5%;outline:1px dashed var(--stone)}}
.clear .logo{{width:100%}}
.x{{position:absolute;font-family:Plex,monospace;font-size:11px;color:var(--stone)}}
.x.t{{top:2px;left:50%}} .x.l{{left:4px;top:45%}}
.mins{{display:flex;align-items:flex-end;gap:40px}}
.mins div{{display:flex;flex-direction:column;align-items:center;gap:10px;font-size:11px;color:var(--stone)}}
.logo.min1{{width:90px}} .mono.min2{{height:16px;color:var(--ink)}}
.no .stage::after{{content:'✕';position:absolute;top:10px;right:12px;width:26px;height:26px;border-radius:50%;background:var(--ink);color:var(--paper);display:flex;align-items:center;justify-content:center;font-size:12px}}
.wrong.stretch{{transform:scaleX(1.45) scaleY(.75)}}
.wrong.rot{{transform:rotate(-14deg)}}
.swatches{{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px;margin-top:20px}}
@media(max-width:700px){{.swatches{{grid-template-columns:repeat(3,minmax(0,1fr))}}}}
.sw{{aspect-ratio:1;border-radius:18px;padding:14px;display:flex;flex-direction:column;justify-content:flex-end;border:1px solid rgba(28,28,29,.08)}}
.sw b{{font-size:14px}} .sw span{{font-family:Plex,monospace;font-size:11px;opacity:.75}}
.type{{display:grid;grid-template-columns:1.4fr 1fr;gap:14px;margin-top:14px}}
@media(max-width:800px){{.type{{grid-template-columns:1fr}}}}
.type>div{{background:var(--bone);border-radius:20px;padding:26px}}
.t1{{font-size:clamp(28px,4vw,40px);line-height:1.08;letter-spacing:-.02em;margin:14px 0 10px}}
.t2{{font-size:13px;color:var(--graphite)}}
.t3{{font-family:Plex,monospace;font-size:15px;letter-spacing:.12em;margin:18px 0 10px}}
/* botões de download */
.dl{{position:absolute;right:10px;bottom:10px;display:flex;gap:6px;z-index:2}}
.dlb{{display:inline-flex;align-items:center;gap:4px;border-radius:999px;padding:7px 12px;font-size:11px;font-weight:500;letter-spacing:.06em;text-decoration:none;background:rgba(247,247,245,.92);color:#1c1c1d;border:1px solid rgba(28,28,29,.12);box-shadow:0 6px 16px -8px rgba(0,0,0,.35);backdrop-filter:blur(6px)}}
.dlb:hover{{background:#1c1c1d;color:#f7f7f5}}
.dlb:active{{transform:scale(.96)}}
.no .dl{{display:none}}
footer{{margin-top:56px;padding-top:20px;border-top:1px solid var(--mist);display:flex;justify-content:space-between;font-size:12px;color:var(--stone)}}
'''

html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>NYDE Creative · Variações de logo</title><style>{CSS}</style></head><body><div class="wrap">
<div class="top">{logo("", INK)}<span class="eyebrow">manual de marca · 2026</span></div>
<div class="hero"><p class="eyebrow" style="color:rgba(247,247,245,.55)">variações de logo</p>
<h1>uma marca,<br><b>muitas formas</b></h1>
<p class="lead" style="margin:18px 0 0">Todas as versões monocromáticas da NYDE Creative. Toque em <b>↓ PNG</b> (imagem em alta, até 3000 px) ou <b>↓ SVG</b> (vetor, qualidade infinita) para baixar.</p></div>
{''.join(sec)}
<footer><span>NYDE Creative · variações de logo</span><span>Brasil e mundo</span></footer>
</div></body></html>'''

# ── versão publicada (link): botões chamam a capacidade "downloads" e buscam os arquivos publicados ao lado
import os as _os, shutil as _sh
K = "/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/brandkit"
_os.makedirs(K + "/dl", exist_ok=True)
for _f in _os.listdir("/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/brand/dl"):
    _sh.copy("/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/brand/dl/" + _f, K + "/dl/" + _f)
_sh.copy("/home/user/studio-lash/NYDE Creative - Logos.zip", K + "/dl/NYDE-Creative-Logos.zip")
body = html.split("<body>", 1)[1].rsplit("</body>", 1)[0]
body = body.replace(
    "Toque em <b>↓ PNG</b> (imagem em alta, até 3000 px) ou <b>↓ SVG</b> (vetor, qualidade infinita) para baixar.</p></div>",
    "Toque em <b>↓ PNG</b> (imagem em alta, até 3000 px) ou <b>↓ SVG</b> (vetor, qualidade infinita) para salvar. No celular, escolha “Salvar Imagem” ou “Salvar em Arquivos”.</p>"
    '<div class="all"><a class="dlb big" data-file="NYDE-Creative-Logos.zip">↓ Baixar tudo (.zip)</a><span>41 arquivos · PNG + SVG</span></div></div>')
KITCSS = """
:root{color-scheme:light}
.all{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-top:24px}
.all span{font-size:12px;color:rgba(247,247,245,.55)}
.dlb.big{position:static;padding:12px 20px;font-size:12px;letter-spacing:.14em;text-transform:uppercase}
.dlb{cursor:pointer}
.dlb.busy{opacity:.5;pointer-events:none}
.toast{position:fixed;left:50%;bottom:calc(20px + env(safe-area-inset-bottom,0px));transform:translateX(-50%) translateY(20px);opacity:0;transition:.4s;background:#1c1c1d;color:#f7f7f5;border-radius:999px;padding:11px 18px;font-size:13px;z-index:50;max-width:calc(100% - 32px);text-align:center}
.toast.on{opacity:1;transform:translateX(-50%) translateY(0)}
"""
SCRIPT = """<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>
(function(){
  var toastEl=document.getElementById('toast'),t;
  function toast(m){toastEl.textContent=m;toastEl.classList.add('on');clearTimeout(t);t=setTimeout(function(){toastEl.classList.remove('on')},2600)}
  var links=[].slice.call(document.querySelectorAll('a.dlb[data-file]'));
  // sem a capacidade, o link abre o arquivo (segure o dedo sobre a imagem para salvar)
  links.forEach(function(a){a.href='dl/'+a.getAttribute('data-file');a.target='_blank';a.rel='noopener';a.removeAttribute('download')});
  var ready=(window.claude&&window.claude.use)?window.claude.use('downloads').catch(function(){return null}):Promise.resolve(null);
  links.forEach(function(a){
    a.addEventListener('click',function(ev){
      ev.preventDefault();
      var f=a.getAttribute('data-file');
      ready.then(function(dl){
        if(!dl){window.open('dl/'+f,'_blank');return}
        a.classList.add('busy');
        return fetch('dl/'+f).then(function(r){return r.blob()}).then(function(b){return dl.save({filename:f,data:b})})
          .then(function(){toast('Pronto: '+f)})
          .catch(function(e){var c=e&&e.code;
            if(c==='declined')return;
            if(c==='host_unavailable'||c==='unavailable')toast('Abra esta página no navegador ou no computador para salvar.');
            else if(c==='rate_limited')toast('Aguarde um instante e toque de novo.');
            else toast('Não foi possível salvar agora.')})
          .finally(function(){a.classList.remove('busy')});
      });
    });
  });
})();
</script>"""
kit_html = ('<title>NYDE Brand Kit</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
            f'<style>{CSS}{KITCSS}</style>\n' + body + SCRIPT)
open(K + "/kit.html", "w").write(kit_html)
print("kit", round(len(kit_html) / 1024), "KB")

import os, re
DLD = "/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/brand/dl"
MIME = {"png": "image/png", "svg": "image/svg+xml", "jpg": "image/jpeg"}
cache = {}
def uri(f):
    if f not in cache:
        cache[f] = f"data:{MIME[f.rsplit('.',1)[1]]};base64," + base64.b64encode(open(f"{DLD}/{f}", "rb").read()).decode()
    return cache[f]
html = re.sub(r'data-file="([^"]+)"', lambda m: f'href="{uri(m.group(1))}"', html)
open(OUT, "w").write(html)
print(OUT, round(len(html) / 1024), "KB")
