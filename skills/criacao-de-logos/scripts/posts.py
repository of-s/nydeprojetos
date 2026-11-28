"""Posts de apresentação de marca NYDE (1080x1350), estilo feed de identidade visual."""
import base64, os, random
S = "/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad"
OUT = f"{S}/feed/html"; os.makedirs(OUT, exist_ok=True)
FONT = base64.b64encode(open("/home/user/studio-lash/nyde-creative/node_modules/@fontsource-variable/jost/files/jost-latin-wght-normal.woff2", "rb").read()).decode()
LOGO = open(f"{S}/brand/hi/logo.svg").read()
VB = LOGO.split('viewBox="')[1].split('"')[0]; LW, LH = map(float, VB.split()[2:])
PATH = LOGO.split(' d="')[1].split('"')[0]
P, BONE, MIST, STONE, GRAPH, INK, DARK = "#F7F7F5", "#ECEBE8", "#D6D5D1", "#9A9994", "#57565A", "#1C1C1D", "#262628"
ARCH = "M25 225V107a82 82 0 0 1 164 0v118"

def logo(color, w, extra=""):
    return f'<svg {extra} width="{w}" height="{w*LH/LW:.1f}" viewBox="{VB}"><path fill="{color}" fill-rule="evenodd" d="{PATH}"/></svg>'

def mono(color, h, bar=True, extra=""):
    vh = 315 if bar else 230
    b = f'<rect x="0" y="300" width="212" height="11" rx="5.5" fill="{color}"/>' if bar else ""
    return f'<svg {extra} height="{h}" width="{h*215/vh:.1f}" viewBox="0 0 215 {vh}"><path d="{ARCH}" fill="none" stroke="{color}" stroke-width="50"/>{b}</svg>'

def pattern(w, h, cell, fg, bg, seed=3, scale=.62):
    r = random.Random(seed); k = cell * scale / 230; items = []
    for y in range(-1, h // cell + 2):
        for x in range(-1, w // cell + 2):
            cx = x * cell + (cell / 2 if y % 2 else 0); cy = y * cell
            items.append(f'<use href="#a" transform="translate({cx:.0f} {cy:.0f}) rotate({r.choice([0,90,180,270])}) scale({k:.4f}) translate(-107 -126)"/>')
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block"><rect width="{w}" height="{h}" fill="{bg}"/>'
            f'<defs><path id="a" d="{ARCH}" fill="none" stroke="{fg}" stroke-width="50" stroke-linecap="butt"/></defs>{"".join(items)}</svg>')

GRAIN = ("data:image/svg+xml;base64," + base64.b64encode(b'<svg xmlns="http://www.w3.org/2000/svg" width="300" height="300"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0"/></filter><rect width="300" height="300" filter="url(#n)"/></svg>').decode())
CONCRETE = ("data:image/svg+xml;base64," + base64.b64encode(b'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="5" seed="7"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .9 -.25"/></filter><rect width="600" height="600" filter="url(#n)"/></svg>').decode())

BASE = f"""@font-face{{font-family:Jost;src:url(data:font/woff2;base64,{FONT}) format('woff2');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{font-family:Jost,sans-serif;font-weight:300;position:relative;-webkit-font-smoothing:antialiased}}
.grain:after{{content:"";position:absolute;inset:0;background:url({GRAIN});opacity:.09;mix-blend-mode:multiply;pointer-events:none;z-index:50}}
.c{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}
.cap{{position:absolute;left:0;right:0;bottom:70px;text-align:center;font-size:20px;letter-spacing:.42em;text-transform:uppercase}}
"""

def page(name, body, css="", bg=P, cls="grain"):
    open(f"{OUT}/{name}.html", "w").write(f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body class="{cls}" style="background:{bg}">{body}</body></html>')

# 01 padrão
page("01-padrao", pattern(1080, 1350, 190, "#CFCDC8", "#2B2B2D", seed=11), cls="grain")

# 02 símbolo
page("02-simbolo", f'<div class="c">{mono(INK, 420)}</div><div class="cap" style="color:{STONE}">nyde · símbolo</div>', bg=BONE)

# 03 logo
page("03-logo", f'<div class="c">{logo(GRAPH, 640)}</div>', bg=MIST)

# 04 cartões
card_back = (f'<div class="card back"><div class="pat">{pattern(620, 360, 120, "#3A3A3D", DARK, seed=5)}</div>'
             f'<div class="info"><b>Stephany Matos</b><span>CEO • Fundadora</span><span>(21) 99037-6802</span><span>@nyde.creative</span></div></div>')
card_front = f'<div class="card front">{logo(INK, 330)}<span class="tag">creative studio</span></div>'
page("04-cartoes", card_back + card_front, css=f"""
.card{{position:absolute;width:620px;height:360px;border-radius:6px;overflow:hidden}}
.back{{left:300px;top:640px;transform:rotate(-16deg);background:{DARK};box-shadow:0 2px 3px rgba(0,0,0,.25),20px 40px 60px rgba(40,38,34,.35)}}
.back .pat{{position:absolute;inset:0;opacity:.9}}
.back .info{{position:absolute;right:0;top:0;bottom:0;width:58%;background:{DARK};padding:44px 48px;display:flex;flex-direction:column;justify-content:flex-end;gap:8px;color:{MIST};font-size:19px;letter-spacing:.04em}}
.back .info b{{font-weight:500;font-size:26px;color:{P};margin-bottom:2px;letter-spacing:.01em}}
.front{{left:150px;top:370px;transform:rotate(-8deg);background:{P};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;box-shadow:0 1px 2px rgba(0,0,0,.2),26px 50px 70px rgba(40,38,34,.38)}}
.front .tag{{font-size:15px;letter-spacing:.5em;text-transform:uppercase;color:{STONE};display:none}}
""", bg="#CBC9C4")

# 05 copos
def cup(w, h, body_fill, mark, idx):
    bw = w * .74; off = (w - bw) / 2; ry = w * .11; rb = bw * .11
    shape = f"M0 {ry} L{off:.1f} {h} A{bw/2:.1f} {rb:.1f} 0 0 0 {w-off:.1f} {h} L{w} {ry} A{w/2} {ry} 0 0 0 0 {ry}Z"
    return f'''<svg width="{w}" height="{h+rb+4:.0f}" viewBox="0 0 {w} {h+rb+4:.0f}" style="overflow:visible">
<defs><clipPath id="cc{idx}"><path d="{shape}"/></clipPath>
<linearGradient id="sh{idx}" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".38"/><stop offset=".28" stop-color="#fff" stop-opacity=".16"/><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></linearGradient></defs>
<g clip-path="url(#cc{idx})">{body_fill}{mark}<rect width="{w}" height="{h+rb}" fill="url(#sh{idx})"/></g>
<ellipse cx="{w/2}" cy="{ry}" rx="{w/2}" ry="{ry}" fill="#efeeeb"/><ellipse cx="{w/2}" cy="{ry+3}" rx="{w/2-9}" ry="{ry-6}" fill="#cfcdc8"/>
<ellipse cx="{w/2}" cy="{ry+10}" rx="{w/2-14}" ry="{ry-14}" fill="#bdbbb6" opacity=".6"/></svg>'''
W, H = 330, 470
c1 = cup(W, H, f'<rect width="{W}" height="{H+60}" fill="{DARK}"/>', f'<g transform="translate({W/2-52} 190)">{mono(P, 150)}</g>', 1)
c2 = cup(W, H, f'<g>{pattern(W, H+60, 104, "#2B2B2D", BONE, seed=2)}</g>', f'<rect x="0" y="140" width="{W}" height="190" fill="{BONE}"/><line x1="0" y1="140" x2="{W}" y2="140" stroke="#cfcdc8" stroke-width="2"/><line x1="0" y1="330" x2="{W}" y2="330" stroke="#cfcdc8" stroke-width="2"/><g transform="translate({W/2-100} 196)">{logo(INK, 200)}</g>', 2)
page("05-copos", f'<div class="sh" style="left:180px;top:930px"></div><div class="sh" style="left:595px;top:970px"></div><div style="position:absolute;left:150px;top:470px">{c1}</div><div style="position:absolute;left:565px;top:510px">{c2}</div>',
     css=".sh{position:absolute;width:270px;height:50px;border-radius:50%;background:rgba(30,28,25,.5);filter:blur(16px)}", bg="#E4E3E0")

# 06 fachada
sign = f'''<div class="wall"></div><div class="wallshade"></div>
<div class="bracket"></div>
<div class="sign"><div class="face">{logo(INK, 300)}<span>creative studio</span></div></div>'''
page("06-fachada", sign, css=f"""
.wall{{position:absolute;inset:0;background:#bdbcb8 url({CONCRETE});background-size:600px}}
.wallshade{{position:absolute;inset:0;background:linear-gradient(120deg,rgba(255,255,255,.25),rgba(0,0,0,.18))}}
.bracket{{position:absolute;left:0;top:520px;width:250px;height:34px;background:linear-gradient(#3a3a3d,#1c1c1d);box-shadow:0 30px 40px rgba(0,0,0,.25)}}
.sign{{position:absolute;left:220px;top:330px;width:640px;height:640px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#3d3d40,#161617 70%);padding:30px;box-shadow:60px 70px 80px rgba(0,0,0,.35)}}
.face{{width:100%;height:100%;border-radius:50%;background:radial-gradient(circle at 40% 35%,#fbfbf9,#e2e1dd);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;box-shadow:inset 0 0 30px rgba(0,0,0,.12)}}
.face span{{font-size:17px;letter-spacing:.5em;text-transform:uppercase;color:{GRAPH};margin-left:.5em}}
""", bg="#bdbcb8", cls="")

# 07 caderno
nb = f'''<div class="pen"></div><div class="nb"><div class="pat">{pattern(560, 760, 110, GRAPH, BONE, seed=9)}</div>
<div class="lab"><span>caderno de ideias</span><i></i><i></i><i></i></div></div><div class="tag">{logo(INK, 120)}</div>'''
page("07-caderno", nb, css=f"""
.nb{{position:absolute;left:330px;top:250px;width:560px;height:760px;border-radius:6px 14px 14px 6px;overflow:hidden;transform:rotate(14deg);box-shadow:0 2px 3px rgba(0,0,0,.2),-30px 60px 80px rgba(40,38,34,.35);background:{BONE}}}
.nb .pat{{position:absolute;inset:0}}
.nb .lab{{position:absolute;right:0;bottom:0;width:62%;height:200px;background:{BONE};padding:34px 38px;display:flex;flex-direction:column;gap:22px}}
.nb .lab span{{font-size:16px;letter-spacing:.32em;text-transform:uppercase;color:{INK};font-weight:400}}
.nb .lab i{{display:block;height:1.5px;background:{STONE}}}
.pen{{position:absolute;left:190px;top:200px;width:30px;height:560px;border-radius:15px 15px 8px 8px;background:linear-gradient(90deg,#2a2a2c,#5d5c60 35%,#262628);transform:rotate(-14deg);box-shadow:-20px 40px 50px rgba(40,38,34,.35)}}
.pen:before{{content:"";position:absolute;left:12px;top:-40px;width:7px;height:60px;border-radius:4px;background:#77767a}}
.pen:after{{content:"";position:absolute;left:9px;bottom:-26px;border:6px solid transparent;border-top:28px solid #8e8d91}}
.tag{{position:absolute;left:0;right:0;bottom:70px;display:flex;justify-content:center;opacity:.0}}
""", bg="#D9D8D4")

# 08 frase
page("08-frase", f'''<div style="position:absolute;left:96px;top:120px">{mono(STONE, 70)}</div>
<div style="position:absolute;left:96px;right:96px;top:470px;color:{P};font-size:92px;line-height:1.04;letter-spacing:-.02em">uma marca<br>memorável<br><b style="font-weight:500">começa pela<br>intenção.</b></div>
<div style="position:absolute;left:96px;bottom:110px;color:{STONE};font-size:20px;letter-spacing:.38em;text-transform:uppercase">@nyde.creative</div>''', bg=INK)

# 09 totem
cube = f'''<div class="sky"></div><div class="pole"></div><div class="scene"><div class="cube">
<div class="f front">{logo(P, 300)}</div><div class="f side">{mono(MIST, 200)}</div><div class="f top"></div></div></div>'''
page("09-totem", cube, css=f"""
.sky{{position:absolute;inset:0;background:linear-gradient(#cfd0d1,#ecebe8 70%)}}
.pole{{position:absolute;left:520px;top:900px;width:46px;height:500px;background:linear-gradient(90deg,#6b6a6e,#c9c8c5 40%,#4a494c)}}
.scene{{position:absolute;left:250px;top:300px;width:560px;height:620px;perspective:1800px}}
.cube{{position:relative;width:420px;height:560px;transform-style:preserve-3d;transform:translateX(70px) rotateX(-8deg) rotateY(-38deg)}}
.f{{position:absolute;display:flex;align-items:center;justify-content:center}}
.front{{width:420px;height:560px;background:linear-gradient(160deg,#5f5e62,#46454a);transform:translateZ(210px)}}
.side{{width:420px;height:560px;background:linear-gradient(160deg,#1f1f21,#151516);transform:rotateY(90deg) translateZ(210px)}}
.top{{width:420px;height:420px;background:#7b7a7e;transform:rotateX(90deg) translateZ(210px)}}
""", bg="#ecebe8", cls="")

# 10 paleta
sw = [("Névoa", P, INK), ("Osso", BONE, INK), ("Bruma", MIST, INK), ("Pedra", STONE, INK), ("Grafite", GRAPH, P), ("Carvão", INK, P)]
rows = "".join(f'<div class="sw" style="background:{c};color:{t}"><span>{n}</span><span>{c}</span></div>' for n, c, t in sw)
page("10-paleta", f'<div class="hd">paleta</div><div class="sws">{rows}</div>', css=f"""
.hd{{position:absolute;left:90px;top:90px;font-size:20px;letter-spacing:.4em;text-transform:uppercase;color:{STONE}}}
.sws{{position:absolute;left:90px;right:90px;top:170px;bottom:90px;display:flex;flex-direction:column}}
.sw{{flex:1;display:flex;justify-content:space-between;align-items:flex-end;padding:0 32px 22px;font-size:22px;letter-spacing:.08em}}
.sw:first-child{{box-shadow:inset 0 0 0 1px #e2e1dd}}
""", bg=P)

# 11 tipografia
page("11-tipografia", f'''<div style="position:absolute;left:90px;top:90px;font-size:20px;letter-spacing:.4em;text-transform:uppercase;color:{STONE}">tipografia</div>
<div style="position:absolute;left:80px;top:250px;font-size:420px;line-height:1;color:{INK};letter-spacing:-.04em">Aa</div>
<div style="position:absolute;left:96px;top:760px;color:{INK};font-size:64px">Jost <b style="font-weight:500">Light / Medium</b></div>
<div style="position:absolute;left:96px;right:96px;top:880px;color:{GRAPH};font-size:34px;line-height:1.5;letter-spacing:.02em">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 &amp; @ ç ã é</div>''', bg=BONE)

# 12 papelaria
st = f'''<div class="env">{mono(MIST, 120)}</div><div class="sheet"><div class="hd">{logo(INK, 170)}<span>nyde.creative</span></div>
{"".join(f'<i style="width:{w}%"></i>' for w in [92,100,96,88,100,74,0,98,94,100,60])}
<div class="sig">Stephany Matos<br><small>CEO • Fundadora</small></div></div>'''
page("12-papelaria", st, css=f"""
.sheet{{position:absolute;left:400px;top:130px;width:560px;height:792px;background:{P};transform:rotate(7deg);padding:70px 64px;box-shadow:0 2px 3px rgba(0,0,0,.25),30px 50px 70px rgba(0,0,0,.4)}}
.sheet .hd{{display:flex;justify-content:space-between;align-items:center;margin-bottom:90px}}
.sheet .hd span{{font-size:13px;letter-spacing:.3em;text-transform:uppercase;color:{STONE}}}
.sheet i{{display:block;height:7px;border-radius:4px;background:#dcdbd7;margin-bottom:22px}}
.sig{{margin-top:70px;font-size:22px;color:{INK}}}.sig small{{font-size:14px;letter-spacing:.2em;color:{STONE}}}
.env{{position:absolute;left:70px;top:820px;width:600px;height:390px;z-index:2;background:linear-gradient(150deg,#3c3c3f,#2a2a2c);transform:rotate(-9deg);display:flex;align-items:center;justify-content:flex-start;padding-left:120px;box-shadow:30px 50px 70px rgba(0,0,0,.45)}}
""", bg=GRAPH)
print(len(os.listdir(OUT)))
