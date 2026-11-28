import sys, os, base64
sys.path.insert(0, "/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/feed")
import posts as F
from posts import P, BONE, MIST, STONE, GRAPH, INK, DARK, logo, mono, pattern
OUT = "/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/car/html"; os.makedirs(OUT, exist_ok=True); F.OUT = OUT
PHOTO = "data:image/jpeg;base64," + base64.b64encode(open("/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/capa/photo_s.jpg", "rb").read()).decode()
N = 20
CSS = """.lab{position:absolute;left:80px;right:80px;bottom:70px;display:flex;justify-content:space-between;align-items:flex-end;font-size:17px;letter-spacing:.34em;text-transform:uppercase}
.lab b{display:block;font-weight:500;letter-spacing:.06em;text-transform:none;font-size:30px;margin-bottom:10px}
.tp{position:absolute;left:80px;right:80px;top:70px;display:flex;justify-content:space-between;font-size:17px;letter-spacing:.34em;text-transform:uppercase}"""
def shape(kind, fg, bg_shape, size=520):
    S = size; m = mono(fg, S * .52 * 315 / 230 * .72 if kind else S * .5, bar=kind in ("circle", "ring"))
    if kind == "circle": return f'<div style="width:{S}px;height:{S}px;border-radius:50%;background:{bg_shape};display:flex;align-items:center;justify-content:center">{mono(fg, S*.5)}</div>'
    if kind == "ring": return f'<div style="width:{S}px;height:{S}px;border-radius:50%;border:10px solid {bg_shape};display:flex;align-items:center;justify-content:center">{mono(fg, S*.5)}</div>'
    if kind == "square": return f'<div style="width:{S}px;height:{S}px;border-radius:{S*.24}px;background:{bg_shape};display:flex;align-items:center;justify-content:center">{mono(fg, S*.46, bar=False)}</div>'
def slide(i, bg, inner, name, sub, fg, photo=False):
    bgcss = f"background:url({PHOTO}) center 0%/cover" if photo else f"background:{bg}"
    body = (f'<div style="position:absolute;inset:0;{bgcss}"></div>' + (f'<div style="position:absolute;inset:0;background:rgba(0,0,0,.28)"></div>' if photo else "") +
            f'<div class="c">{inner}</div>'
            f'<div class="tp" style="color:{fg};opacity:.6"><span>nyde creative</span><span>{i:02d} / {N}</span></div>'
            f'<div class="lab" style="color:{fg}"><div><b>{name}</b><span style="opacity:.6">{sub}</span></div></div>')
    F.page(f"{i:02d}", body, css=CSS, bg=bg if not photo else INK)

# 01 capa
F.page("01", f'''<div style="position:absolute;inset:0;opacity:.5">{pattern(1080,1350,190,"#2f2f32",INK,seed=4)}</div>
<div style="position:absolute;left:80px;top:80px;color:{STONE};font-size:18px;letter-spacing:.4em;text-transform:uppercase">criação de logo</div>
<div style="position:absolute;left:80px;right:80px;top:380px;color:{P};font-size:118px;line-height:1;letter-spacing:-.03em">uma marca,<br><b style="font-weight:500">muitas formas.</b></div>
<div style="position:absolute;left:80px;top:690px">{logo(P, 420)}</div>
<div style="position:absolute;left:80px;right:80px;bottom:80px;display:flex;justify-content:space-between;color:{MIST};font-size:18px;letter-spacing:.34em;text-transform:uppercase"><span>@nyde.creative</span><span>arraste →</span></div>''', css=CSS, bg=INK)

# 02 mosaico
cells = [(P, logo(INK, 150)), (DARK, logo(P, 150)), (BONE, logo(GRAPH, 150)), (MIST, logo(INK, 150)),
         (INK, mono(P, 110)), (BONE, mono(INK, 110)), (GRAPH, logo(P, 150)), (DARK, logo(STONE, 150)),
         (MIST, shape("circle", P, DARK, 150)), (P, shape("ring", INK, INK, 150)), (DARK, shape("square", INK, P, 150)), (BONE, shape("square", P, DARK, 150)),
         (INK, logo(P, 150)), (P, mono(GRAPH, 110, bar=False)), (DARK, mono(MIST, 110, bar=False)), (BONE, logo(STONE, 150))]
grid = "".join(f'<div style="background:{b};display:flex;align-items:center;justify-content:center">{x}</div>' for b, x in cells)
F.page("03", f'''<div style="position:absolute;left:80px;top:70px;color:{STONE};font-size:17px;letter-spacing:.34em;text-transform:uppercase">o sistema completo</div>
<div style="position:absolute;right:80px;top:70px;color:{STONE};font-size:17px;letter-spacing:.34em">03 / {N}</div>
<div style="position:absolute;left:80px;right:80px;top:140px;bottom:140px;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(4,1fr);gap:8px">{grid}</div>
<div style="position:absolute;left:80px;bottom:66px;color:{INK};font-size:30px">logo, monograma e aplicações <span style="color:{STONE}">em um só sistema</span></div>''', css=CSS, bg=P)

L = 640
FEED = "/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/feed/png/nyde-post-"
def img(f): return "data:image/png;base64," + base64.b64encode(open(FEED + f + ".png", "rb").read()).decode()
def top(i, fg): return f'<div class="tp" style="color:{fg};opacity:.6;z-index:5"><span>nyde creative</span><span>{i:02d} / {N}</span></div>'
def mock(i, f, name, sub, fg=P, shade=True, bare=False):
    if bare:
        F.page(f"{i:02d}", f'<div style="position:absolute;inset:0;background:url({img(f)}) center/cover"></div><div style="position:absolute;right:80px;top:70px;font-size:17px;letter-spacing:.34em;color:{STONE}">{i:02d} / {N}</div>', css=CSS, bg=INK); return
    F.page(f"{i:02d}", f'<div style="position:absolute;inset:0;background:url({img(f)}) center/cover"></div>'
        + ('<div style="position:absolute;left:0;right:0;bottom:0;height:420px;background:linear-gradient(transparent,rgba(12,12,13,.55))"></div>' if shade else "")
        + top(i, fg) + f'<div class="lab" style="color:{fg};z-index:5"><div><b>{name}</b><span style="opacity:.7">{sub}</span></div></div>', css=CSS, bg=INK)
def bands(i, rows, title, sub, hbg, hfg):
    b = "".join(f'<div style="flex:1;background:{bg};display:flex;align-items:center;justify-content:space-between;padding:0 80px;color:{fg}">{logo(fg, 380)}<span style="font-size:16px;letter-spacing:.3em;text-transform:uppercase;opacity:.75;text-align:right;line-height:1.7">{t}</span></div>' for bg, fg, t in rows)
    F.page(f"{i:02d}", f'<div style="position:absolute;inset:0;display:flex;flex-direction:column"><div style="height:230px;background:{hbg};color:{hfg};padding:70px 80px 0;position:relative"><b style="display:block;font-weight:500;font-size:34px">{title}</b><span style="font-size:17px;letter-spacing:.3em;text-transform:uppercase;opacity:.6">{sub}</span><span style="position:absolute;right:80px;top:74px;font-size:17px;letter-spacing:.34em;opacity:.6">{i:02d} / {N}</span></div>{b}</div>', css=CSS, bg=hbg)
def quad(i, cells, title, sub, bg):
    g = "".join(f'<div style="background:{b};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;border-radius:14px">{x}<span style="font-size:14px;letter-spacing:.3em;text-transform:uppercase;color:{c};opacity:.75">{t}</span></div>' for b, x, t, c in cells)
    F.page(f"{i:02d}", top(i, STONE) + f'<div style="position:absolute;left:80px;right:80px;top:140px;bottom:200px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:14px">{g}</div>'
        f'<div class="lab" style="color:{INK}"><div><b>{title}</b><span style="color:{STONE}">{sub}</span></div></div>', css=CSS, bg=bg)

# 02 por que nyde
F.page("02", top(2, STONE) + f'''<div style="position:absolute;left:80px;top:170px">{mono(P, 120)}</div>
<div style="position:absolute;left:80px;right:80px;top:370px;color:{P};font-size:84px;line-height:1;letter-spacing:-.025em">por que<br><b style="font-weight:500">nyde?</b></div>
<div style="position:absolute;left:80px;right:110px;top:600px;color:{MIST};font-size:30px;line-height:1.55">
<p>NYDE é a forma de mostrar para o mundo uma das coisas que eu mais amo fazer, e de trazer para dentro desse projeto o que eu mais amo nessa vida: <b style="font-weight:500;color:{P}">a minha família.</b></p>
<p style="margin-top:26px">O nome nasceu da variação dos nomes dos meus filhos, a coisa mais importante para mim.</p>
<p style="margin-top:26px">NYDE me inspira sonho, realização, conquistas e vontade de fazer. <b style="font-weight:500;color:{P}">Tudo isso me faz querer ser mais.</b></p></div>
<div style="position:absolute;left:80px;bottom:70px;color:{STONE};font-size:17px;letter-spacing:.34em;text-transform:uppercase">Stephany Matos · CEO • Fundadora</div>''', css=CSS, bg=INK)

slide(4, P, logo(INK, L), "Principal", "a assinatura completa", INK)
slide(5, DARK, logo(P, L), "Negativa", "branco sobre grafite", P)
bands(6, [(BONE, GRAPH, "grafite<br>sobre osso"), (MIST, INK, "preto<br>sobre névoa"), (P, STONE, "cinza<br>sobre claro")], "Versões claras", "para fundos claros e papelaria", P, INK)
bands(7, [(INK, P, "branco<br>sobre preto"), (GRAPH, P, "branco<br>sobre grafite"), (DARK, STONE, "cinza<br>sobre escuro")], "Versões escuras", "para fundos escuros e redes", INK, P)
slide(8, "photo", '<div style="transform:translateY(360px)">' + logo(P, 520) + '</div>', "Sobre foto", "branco sobre imagem", P, photo=True)
quad(9, [(BONE, mono(INK, 190), "com traço", INK), (INK, mono(P, 190), "negativo", P), (MIST, mono(INK, 150, bar=False), "símbolo", INK), (GRAPH, mono(P, 150, bar=False), "símbolo negativo", P)], "Monograma e símbolo", "o n da nyde em quatro versões", P)
quad(10, [(P, shape("circle", P, DARK, 230), "avatar", INK), (P, shape("ring", INK, INK, 230), "selo", INK), (P, shape("square", P, DARK, 220), "ícone", INK), (DARK, shape("square", INK, P, 220), "ícone claro", P)], "Aplicações", "perfil, selo, aplicativo e favicon", BONE)
mock(11, "01-padrao", "Padrão", "o arco do n em movimento")
mock(12, "04-cartoes", "Cartões de visita", "frente e verso")
mock(13, "05-copos", "Copos", "embalagens e brindes", fg=INK, shade=False)
mock(14, "06-fachada", "Fachada", "placa de parede")
mock(15, "07-caderno", "Caderno", "papelaria com o padrão", fg=INK, shade=False)
mock(16, "09-totem", "Totem", "sinalização externa", fg=INK, shade=False)
mock(17, "12-papelaria", "Papelaria", "papel timbrado e envelope")
mock(18, "10-paleta", "", "", bare=True)
mock(19, "11-tipografia", "", "", bare=True)

# 20 CTA
F.page("20", f'''<div style="position:absolute;left:0;right:0;top:250px;display:flex;justify-content:center">{mono(INK, 200)}</div>
<div style="position:absolute;left:80px;right:80px;top:540px;text-align:center;color:{INK};font-size:88px;line-height:1.02;letter-spacing:-.025em">quer uma marca<br><b style="font-weight:500">assim?</b></div>
<p style="position:absolute;left:150px;right:150px;top:780px;text-align:center;color:{GRAPH};font-size:30px;line-height:1.5">Eu crio a identidade visual do seu negócio, com todas as versões prontas para usar.</p>
<div style="position:absolute;left:0;right:0;top:1000px;display:flex;justify-content:center"><span style="background:{INK};color:{P};border-radius:999px;padding:26px 46px;font-size:22px;letter-spacing:.28em;text-transform:uppercase">orçamento · link na bio</span></div>
<div style="position:absolute;right:80px;top:70px;color:{STONE};font-size:17px;letter-spacing:.34em">20 / {N}</div>''', css=CSS, bg=BONE)
print(len(os.listdir(OUT)))
