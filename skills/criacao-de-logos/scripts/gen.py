"""Gera os arquivos para download (SVG vetorial + PNG em alta) de cada variação."""
import base64, io, json, os
from PIL import Image

B = "/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/brand"
A = "/home/user/studio-lash/nyde-creative/src/assets"
OUT = f"{B}/dl"
os.makedirs(OUT, exist_ok=True)

LOGO = open(f"{B}/hi/logo.svg").read()
VB = LOGO.split('viewBox="')[1].split('"')[0]
LW, LH = map(float, VB.split()[2:])
PATH = LOGO.split(' d="')[1].split('"')[0]

P, BONE, MIST, STONE, GRAPH, INK, DARK = "#F7F7F5", "#ECEBE8", "#D6D5D1", "#9A9994", "#57565A", "#1C1C1D", "#262628"

im = Image.open(f"{A}/portrait-hero.webp").convert("L").convert("RGB")
buf = io.BytesIO(); im.save(buf, "JPEG", quality=88)
PHOTO = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

jobs = []


def logo_svg(color, bg=None, w=2400, h=1800):
    """Logo vetorial; com bg gera uma arte 4:3 com o logo centralizado em 62% da largura."""
    if bg is None:
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB}"><path fill="{color}" fill-rule="evenodd" d="{PATH}"/></svg>'
    lw = w * .62; s = lw / LW; lh = LH * s
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="{bg}"/>'
            f'<g transform="translate({(w-lw)/2:.1f} {(h-lh)/2:.1f}) scale({s:.5f})"><path fill="{color}" fill-rule="evenodd" d="{PATH}"/></g></svg>')


N_PATH = '<path d="M25 225V107a82 82 0 0 1 164 0v118" fill="none" stroke="{c}" stroke-width="50"/>'
BAR = '<rect x="0" y="300" width="212" height="11" rx="5.5" fill="{c}"/>'


def mono_svg(color, under=True, shape=None, shape_color=None):
    """Monograma n. shape: None | circle | ring | square."""
    n = N_PATH.format(c=color) + (BAR.format(c=color) if under else "")
    nh = 315 if under else 230
    if shape is None:
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 215 {nh}">{n}</svg>'
    S = 1000; k = (S * .52) / nh; ox = (S - 215 * k) / 2; oy = (S - nh * k) / 2
    if shape == "circle":
        bg = f'<circle cx="500" cy="500" r="500" fill="{shape_color}"/>'
    elif shape == "ring":
        bg = f'<circle cx="500" cy="500" r="490" fill="none" stroke="{shape_color}" stroke-width="20"/>'
    else:
        bg = f'<rect width="1000" height="1000" rx="240" fill="{shape_color}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}">{bg}<g transform="translate({ox:.1f} {oy:.1f}) scale({k:.4f})">{n}</g></svg>'


def add(name, svg, w, h, transparent=True, photo=False):
    open(f"{OUT}/{name}.svg", "w").write(svg)
    body = svg
    if photo:  # logo sobre foto: só PNG (a foto é imagem)
        body = f'<div style="width:{w}px;height:{h}px;background:url({PHOTO}) center 22%/cover;display:flex;align-items:center;justify-content:center">{logo_svg(P).replace("<svg ", f"<svg style=\'width:{w*.62}px\' ")}</div>'
        os.remove(f"{OUT}/{name}.svg")
    jobs.append({"file": f"{OUT}/{name}.png", "w": w, "h": h, "transparent": transparent and not photo, "html": body})


# logo em cores, fundo transparente (3000 px de largura)
W3 = 3000; H3 = round(W3 * LH / LW)
for nm, c in [("preto", INK), ("grafite", GRAPH), ("cinza", STONE), ("branco", P)]:
    add(f"nyde-logo-{nm}", logo_svg(c), W3, H3)
# logo com fundo (arte 2400x1800)
for nm, c, bg in [("escuro-fundo-claro", INK, P), ("branco-fundo-grafite", P, DARK), ("grafite-fundo-osso", GRAPH, BONE),
                  ("preto-fundo-nevoa", INK, MIST), ("branco-fundo-preto", P, INK), ("branco-fundo-grafite-medio", P, GRAPH),
                  ("cinza-fundo-escuro", STONE, DARK)]:
    add(f"nyde-logo-{nm}", logo_svg(c, bg), 2400, 1800, transparent=False)
add("nyde-logo-sobre-foto", "", 2400, 1800, photo=True)
# monogramas (2048 px)
for nm, svg in [("nyde-monograma-traco-preto", mono_svg(INK)), ("nyde-monograma-traco-branco", mono_svg(P)),
                ("nyde-monograma-preto", mono_svg(INK, False)), ("nyde-monograma-branco", mono_svg(P, False))]:
    vb = svg.split('viewBox="')[1].split('"')[0].split(); w = 2048; h = round(2048 * float(vb[3]) / float(vb[2]))
    add(nm, svg, w, h)
for nm, svg in [("nyde-avatar-circulo-grafite", mono_svg(P, True, "circle", DARK)),
                ("nyde-selo-circulo-vazado", mono_svg(INK, True, "ring", INK)),
                ("nyde-icone-quadrado-grafite", mono_svg(P, False, "square", DARK)),
                ("nyde-icone-quadrado-claro", mono_svg(INK, False, "square", P))]:
    add(nm, svg, 2048, 2048)
add("nyde-favicon-512", mono_svg(P, False, "square", DARK), 512, 512)

json.dump(jobs, open(f"{B}/jobs.json", "w"))
print(len(jobs), "arquivos")
