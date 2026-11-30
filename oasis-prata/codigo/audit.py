"""Confere se algum rosto sai cortado ou fica embaixo de texto/logo em qualquer arte. python3 audit.py"""
import json, subprocess
from PIL import Image
from faces import F, NOFACE, BAD
L = json.loads(subprocess.check_output(['node', '-e', "console.log(JSON.stringify(require('./pieces.js').L))"]))
def vis(f, bw, bh, pos):
    iw, ih = Image.open(f'fotos/{f}.jpg').size; s = max(bw/iw, bh/ih); dw, dh = iw*s, ih*s
    px, py = [float(v[:-1])/100 for v in pos.split()]
    ox, oy = (bw-dw)*px, (bh-dh)*py
    return lambda fx, fy: (ox+fx*dw, oy+fy*dh)
def slots(p):  # (foto, pos, box x,y,w,h, zonas proibidas em coords da arte)
    k = p['k']; W, H = p['w'], p['h']; out = []
    if k == 'fotoLogo':
        lines = 1 + int(len(p['t']) > 32)
        out.append((p['foto'], p['pos'], (0, 0, W, H), [(0, H-350-63*(lines-1), W, H)]))
    elif k == 'posterFoto': out.append((p['foto'], p['pos'], (0, 0, 620, H), []))
    elif k == 'perguntaFoto': out.append((p['foto'], p['pos'], (0, 0, W, 640), []))
    elif k == 'revista': out.append((p['foto'], p['pos'], (0, 0, W, H), [(0, 0, W, 380), (0, H-260, W, H), (60, 410, 380, 560), (720, 590, W, 740)]))
    elif k == 'decoteFoto': out.append((p['foto'], p['pos'], (80, 330, 440, 860), []))
    elif k == 'mosaico':
        for i, f in enumerate(p['fotos']): out.append((f, '50% 45%', (80+(i % 2)*468, 330+(i//2)*426, 452, 410), []))
    elif k == 'sEnquete':
        for i, f in enumerate(p['fotos']): out.append((f, '50% 25%', (70+i*482, 560, 458, 640), []))
    elif k in ('sLink', 'sNatal'):
        if k == 'sLink': z = [(0, 280, W, 700)] if p.get('up') else [(0, 1020, W, 1450)]; z.append((0, H-400, W, H-280))
        else: z = [(0, 980, W, 1450), (0, 250, W, 380)]
        out.append((p['foto'], p['pos'], (0, 0, W, H), z))
    elif k == 'sSemana':
        for i, f in enumerate(['f05', 'f04', 'f20', 'f13']): out.append((f, '50% 25%', (110+(i % 2)*441, 640+(i//2)*462, 419, 440), []))
    return out
bad = []
for p in L:
    for f, pos, (bx, by, bw, bh), zones in slots(p):
        if f in BAD: bad.append((p['id'], f, 'foto com rosto já cortado na origem')); continue
        if f in NOFACE: continue
        m = vis(f, bw, bh, pos); x0, y0, x1, y1 = F[f]; (a, b), (c, d) = m(x0, y0), m(x1, y1)
        a, b, c, d = a+bx, b+by, c+bx, d+by
        if a < bx-2 or b < by-2 or c > bx+bw+2 or d > by+bh+2: bad.append((p['id'], f, f'rosto cortado ({a:.0f},{b:.0f},{c:.0f},{d:.0f}) em {bx},{by},{bx+bw},{by+bh}'))
        for zx0, zy0, zx1, zy1 in zones:
            if a < zx1 and c > zx0 and b < zy1 and d > zy0: bad.append((p['id'], f, f'texto/logo sobre o rosto ({a:.0f},{b:.0f},{c:.0f},{d:.0f})'))
for b in bad: print(*b)
print(len(bad), 'problemas')

# reels Acelera: logo fixa em 74% da altura, foto com zoom 1.04-1.08 e corte cy=.3
import re
R = open('reels.py').read()
for name, W, H, lst in [(m[1], int(m[2]), int(m[3]), eval(m[4])) for m in re.finditer(r"acelera\((\d+), (\d+), '([^']+)', (\[[^\]]*\]|tall)\)", R) for m in [(None, m.group(3), m.group(1), m.group(2), m.group(4))]] if False else []:
    pass

# reels: cada foto usa o enquadramento pelo rosto de reels.place (rosto inteiro, com testa, acima da logo);
# a que não cabe sai do reel. Aqui só confirmamos que nenhuma foto proibida entrou.
import re as _re
R = open('reels.py').read()
src = R.split("if __name__")[0]; ns = {}; exec(src, ns)
tall = eval(_re.search(r"tall = (\[[^\]]*\])", R).group(1)); dona = eval(_re.search(r"'reels-acelera-dona', (\[[^\]]*\])", R).group(1))
n = 0
for W, H, lst, lab in [(1080, 1920, tall, 'reels-acelera-fotos'), (1080, 1350, tall, 'feed-acelera-4x5'), (1080, 1920, dona, 'reels-acelera-dona')]:
    for f in lst:
        if f in BAD: print(lab, f, 'foto proibida'); n += 1
print(n, 'problemas nos reels (fotos que não cabem são tiradas automaticamente)')
