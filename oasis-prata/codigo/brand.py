"""Kit da marca Oásis Prata: gera SVGs + jobs.json para render.js"""
import re, json, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = 'out/kit'; os.makedirs(OUT, exist_ok=True)
P = 'oasis-prata-'
C = dict(preto='#141414', grafite='#3A3A38', prata='#BFC1C0', prataclara='#DCDDDA', osso='#F4F2ED',
         branco='#FFFFFF', musgo='#565A3A', areia='#B6966E')

s = open('logo.svg').read()
d = re.search(r' d="([^"]+)"', s).group(1)
subs = re.findall(r'M[^M]+', d)
def bbox(sp):
    n = list(map(float, re.findall(r'-?\d+\.?\d*', sp))); return min(n[0::2]), max(n[0::2]), min(n[1::2]), max(n[1::2])
keep = [sp for sp in subs if len(sp) > 400]  # tira pontinhos soltos
LOGO = ''.join(keep)
xs = [bbox(sp) for sp in keep]
LX0, LX1, LY0, LY1 = min(b[0] for b in xs), max(b[1] for b in xs), min(b[2] for b in xs), max(b[3] for b in xs)
LW, LH = LX1 - LX0, LY1 - LY0
MONO = ''.join(sp for sp in keep if 2200 < bbox(sp)[0] < 2800 and bbox(sp)[1] < 3700)
mb = [bbox(sp) for sp in keep if 2200 < bbox(sp)[0] < 2800 and bbox(sp)[1] < 3700]
MX0, MX1, MY0, MY1 = min(b[0] for b in mb), max(b[1] for b in mb), min(b[2] for b in mb), max(b[3] for b in mb)
MW, MH = MX1 - MX0, MY1 - MY0
print('logo', LW, LH, 'mono', MW, MH)

def text_path(txt, font='fonts/jost300.ttf', size=100, track=0.0):
    f = TTFont(font); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f['head'].unitsPerEm
    sc = size / upm; x = 0; out = []
    for ch in txt:
        g = cmap.get(ord(ch))
        if g is None: x += size * .3; continue
        pen = SVGPathPen(gs); tp = TransformPen(pen, (sc, 0, 0, -sc, x, 0)); gs[g].draw(tp)
        out.append(pen.getCommands()); x += gs[g].width * sc + track * size
    return ''.join(out), x - track * size

def logo_g(color, x, y, w):
    k = w / LW
    return f'<path fill="{color}" fill-rule="evenodd" transform="translate({x:.1f} {y:.1f}) scale({k:.5f}) translate({-LX0:.1f} {-LY0:.1f})" d="{LOGO}"/>', LH * k

def mono_g(color, x, y, h):
    k = h / MH
    return f'<path fill="{color}" fill-rule="evenodd" transform="translate({x:.1f} {y:.1f}) scale({k:.5f}) translate({-MX0:.1f} {-MY0:.1f})" d="{MONO}"/>', MW * k

def svg(w, h, body, bg=None):
    r = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{r}{body}</svg>'

TAG, TAGW = text_path('PRATA  E  ACESSÓRIOS', size=100, track=.42)
def tag_g(color, cx, y, w):
    k = w / TAGW
    return f'<path fill="{color}" transform="translate({cx - w/2:.1f} {y:.1f}) scale({k:.4f})" d="{TAG}"/>'

jobs = []; files = []
def save(name, content, png_w=None, png_h=None, transparent=False, jpg=False):
    open(f'{OUT}/{P}{name}.svg', 'w').write(content); files.append(P + name + '.svg')
    w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', content).groups())
    if png_w:
        ext = 'jpg' if jpg else 'png'
        jobs.append(dict(svg=f'{OUT}/{P}{name}.svg', out=f'{OUT}/{P}{name}.{ext}', w=png_w, h=round(png_w * h / w), transparent=transparent))
        files.append(f'{P}{name}.{ext}')

# 1. Logo transparente
for nm, col in [('preto', C['preto']), ('grafite', C['grafite']), ('prata', C['prata']), ('branco', C['branco']), ('musgo', C['musgo'])]:
    pad = 60; g, hh = logo_g(col, pad, pad, 2000)
    save(f'logo-{nm}', svg(2000 + 2 * pad, round(hh + 2 * pad), g), 3000, transparent=True)
# 2. Assinatura (logo + PRATA E ACESSÓRIOS)
for nm, col in [('preto', C['preto']), ('branco', C['branco']), ('grafite', C['grafite'])]:
    pad = 80; g, hh = logo_g(col, pad, pad, 2000)
    t = tag_g(col, pad + 1000, pad + hh + 260, 1500)
    save(f'assinatura-{nm}', svg(2160, round(hh + 2 * pad + 300), g + t), 3000, transparent=True)
# 3. Logo redonda (como o perfil)
for nm, bg, fg in [('branca', C['branco'], C['preto']), ('osso', C['osso'], C['preto']), ('preta', C['preto'], C['branco']),
                   ('musgo', C['musgo'], C['branco']), ('prata', C['prataclara'], C['preto'])]:
    S = 2048; g, hh = logo_g(fg, S * .2, 0, S * .6)
    g = g.replace('translate(409.6 0.0)', f'translate({S*.2:.1f} {S/2 - hh/2 - S*.005:.1f})')
    save(f'redonda-{nm}', svg(S, S, f'<circle cx="{S/2}" cy="{S/2}" r="{S/2}" fill="{bg}"/>' + g), 2048, transparent=True)
# 4. Monograma Á
for nm, col in [('preto', C['preto']), ('branco', C['branco']), ('prata', C['prata']), ('musgo', C['musgo'])]:
    S = 2048; h = S * .8; g, w = mono_g(col, 0, S * .1, h)
    g = g.replace(f'translate(0.0 {S*.1:.1f})', f'translate({(S - w)/2:.1f} {S*.1:.1f})')
    save(f'monograma-{nm}', svg(S, S, g), 2048, transparent=True)
# 5. Avatar / ícones / favicon
def mono_circle(S, bg, fg, scale=.56, shape='circle', reforco=0):
    h = S * scale; g, w = mono_g(fg, 0, 0, h)
    if reforco: g = g.replace('fill-rule="evenodd"', f'fill-rule="evenodd" stroke="{fg}" stroke-width="{reforco}" stroke-linejoin="round"')
    g = g.replace('translate(0.0 0.0)', f'translate({(S - w)/2 - S*.01:.1f} {(S - h)/2:.1f})')
    sh = f'<circle cx="{S/2}" cy="{S/2}" r="{S/2}" fill="{bg}"/>' if shape == 'circle' else f'<rect width="{S}" height="{S}" rx="{S*.22}" fill="{bg}"/>'
    return svg(S, S, sh + g)
save('avatar-preto', mono_circle(1080, C['preto'], C['branco']), 1080, transparent=True)
save('avatar-osso', mono_circle(1080, C['osso'], C['preto']), 1080, transparent=True)
save('icone-preto', mono_circle(1024, C['preto'], C['branco'], .6, 'sq'), 1024, transparent=True)
save('icone-osso', mono_circle(1024, C['osso'], C['preto'], .6, 'sq'), 1024, transparent=True)
for px, rf in ((32, 110), (180, 30), (512, 12)):
    save(f'favicon-{px}', mono_circle(512, C['preto'], C['branco'], .66, 'sq', rf), px, transparent=True)
# Selo: anel + texto circular + Á
def selo(S, bg, fg):
    r = S * .4; body = f'<circle cx="{S/2}" cy="{S/2}" r="{S/2}" fill="{bg}"/><circle cx="{S/2}" cy="{S/2}" r="{S*.47}" fill="none" stroke="{fg}" stroke-width="{S*.004}"/>'
    t = 'OÁSIS PRATA · PRATA E ACESSÓRIOS · '
    tp, tw = text_path(t, size=100, track=.36)
    import math
    # texto no círculo: cada letra posicionada
    f = TTFont('fonts/jost400.ttf'); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f['head'].unitsPerEm
    size = S * .042; sc = size / upm; adv = []
    for ch in t:
        g = cmap.get(ord(ch)); adv.append((g, gs[g].width * sc if g else size * .3))
    total = sum(a for _, a in adv) + len(t) * size * .3
    circ = 2 * math.pi * r; k = circ / total; ang = -90
    for g, a in adv:
        a2 = (a + size * .3) * k
        if g and g != 'space':
            pen = SVGPathPen(gs); gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, 0, 0)))
            th = ang + (a2 / circ) * 180
            body += f'<path fill="{fg}" transform="translate({S/2} {S/2}) rotate({th + 90:.2f}) translate({-a/2:.1f} {-r:.1f})" d="{pen.getCommands()}"/>'
        ang += a2 / circ * 360
    h = S * .36; g, w = mono_g(fg, 0, 0, h); g = g.replace('translate(0.0 0.0)', f'translate({(S-w)/2:.1f} {(S-h)/2:.1f})')
    return svg(S, S, body + g)
save('selo-preto', selo(2048, C['preto'], C['branco']), 2048, transparent=True)
save('selo-osso', selo(2048, C['osso'], C['preto']), 2048, transparent=True)
# 6. Fundos 2400x1800
for nm, bg, fg in [('preto-no-osso', C['osso'], C['preto']), ('branco-no-preto', C['preto'], C['branco']), ('branco-no-musgo', C['musgo'], C['branco']),
                   ('preto-na-prata', C['prataclara'], C['preto']), ('prata-no-grafite', C['grafite'], C['prataclara']), ('preto-na-areia', '#E9DFD1', C['preto'])]:
    W, H = 2400, 1800; g, hh = logo_g(fg, 600, 0, 1200); g = g.replace('translate(600.0 0.0)', f'translate(600 {H/2 - hh/2:.1f})')
    save(f'fundo-{nm}', svg(W, H, g, bg), 2400, jpg=True)
# 7. Padrão (só símbolos inteiros)
def padrao(bg, fg, op):
    W = 2400; step = 300; h = 150; body = ''
    for row in range(0, 9):
        for col in range(0, 9):
            x = 150 + col * step + (step / 2 if row % 2 else 0); y = 120 + row * step - 20
            g, w = mono_g(fg, 0, 0, h)
            if x - w / 2 < 60 or x + w / 2 > W - 60 or y < 60 or y + h > W - 60: continue
            body += g.replace('translate(0.0 0.0)', f'translate({x - w/2:.1f} {y:.1f})')
    return svg(W, W, f'<g opacity="{op}">{body}</g>', bg)
save('padrao-claro', padrao(C['osso'], C['preto'], .14), 2400, jpg=True)
save('padrao-escuro', padrao(C['preto'], C['prata'], .28), 2400, jpg=True)
save('padrao-musgo', padrao(C['musgo'], C['osso'], .2), 2400, jpg=True)
json.dump(jobs, open('out/jobs-kit.json', 'w')); json.dump(files, open('out/files-kit.json', 'w'))
_ms = re.findall(r'M[^M]+', MONO); _ab = [bbox(sp) for sp in _ms]
ANA = ''.join(sp for sp, bx in zip(_ms, _ab) if bx[3] - bx[2] > 600)  # A sem acento (contorno + miolo)
_aa = [bx for bx in _ab if bx[3] - bx[2] > 600]
AX0, AX1, AY0, AY1 = min(b[0] for b in _aa), max(b[1] for b in _aa), min(b[2] for b in _aa), max(b[3] for b in _aa)
# letra A solta, para usar em frases (com e sem acento)
for nm, col in [('preto', C['preto']), ('branco', C['branco']), ('musgo', C['musgo'])]:
    k = 1800 / (AY1 - AY0); w = (AX1 - AX0) * k
    save(f'letra-a-{nm}', svg(round(w + 120), 1920, f'<path fill="{col}" fill-rule="evenodd" transform="translate(60 60) scale({k:.5f}) translate({-AX0:.1f} {-AY0:.1f})" d="{ANA}"/>'), 1200, transparent=True)
json.dump(dict(ANA=ANA, AB=[AX0, AY0, AX1 - AX0, AY1 - AY0], LOGO=LOGO, LB=[LX0, LY0, LW, LH], MONO=MONO, MB=[MX0, MY0, MW, MH], TAG=TAG, TAGW=TAGW, C=C), open('out/shapes.json', 'w'))
print(len(jobs), 'jobs')
json.dump(jobs, open('out/jobs-kit.json', 'w')); json.dump(files, open('out/files-kit.json', 'w'))
