# Pôsteres de dicas e frases nas variações de cor da NYDE (menos preto).
import re, html, json
def hl(s): s = html.escape(s); return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s).replace('\n', '<br>')

# tons: (fundo, título, texto, rótulo/rodapé, monograma)
T = {
    'osso':    ('#F7F7F5', '#1C1C1D', '#262628', '#57565A', 'mono-p.png'),
    'nevoa':   ('#ECEBE8', '#1C1C1D', '#262628', '#57565A', 'mono-p.png'),
    'claro':   ('#D6D5D1', '#1C1C1D', '#262628', '#57565A', 'mono-p.png'),
    'cinza':   ('#9A9994', '#1C1C1D', '#1C1C1D', '#262628', 'mono-p.png'),
    'grafite': ('#57565A', '#F7F7F5', '#ECEBE8', '#D6D5D1', 'mono-b.png'),
}
ROT = ['claro', 'osso', 'cinza', 'nevoa', 'grafite']

DICAS = [
    ('Responda os comentários **no mesmo dia**.', 'Quem comenta está interessado. Responder rápido mostra cuidado e ajuda o seu post a aparecer para mais gente.'),
    ('Use **legenda curta** e direta.', 'Diga a ideia principal logo na primeira linha. Muita gente não toca em “mais”.'),
    ('Poste quando o seu cliente **está online**.', 'Veja nas estatísticas do Instagram os horários de mais movimento e poste perto deles.'),
    ('Mostre os **bastidores**.', 'Como você prepara, embala ou atende. As pessoas compram de quem elas conhecem.'),
    ('Tenha um **link na bio** que funciona.', 'WhatsApp, catálogo e endereço num só lugar. Facilite a vida de quem quer comprar.'),
    ('Repita o que **dá certo**.', 'Um tipo de post trouxe mais curtidas e mensagens? Faça outros parecidos.'),
    ('Agradeça **cada compra**.', 'Uma mensagem simples depois da entrega faz o cliente voltar e indicar você.'),
    ('O seu preço precisa **pagar o seu tempo**.', 'Some o material, as horas de trabalho e um lucro justo. Preço baixo demais cansa e não se sustenta.'),
]
FRASES = [
    'Comece. **Ajuste depois.**',
    'Quem planta constância **colhe confiança**.',
    'O seu trabalho fala **antes de você**.',
    'Devagar também **é chegar**.',
    'Não é sorte. É **um pouco todo dia**.',
    'Acredite no que você faz **antes de pedir que acreditem**.',
    'Cuidar de você **também é trabalho**.',
    'O primeiro cliente **muda tudo**.',
]

CSS = '''@font-face{font-family:Jost;src:url(jost.woff2) format('woff2');font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}body{background:#777;font-family:Jost,sans-serif}
.p{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:20px}b{font-weight:500}
.cap{font-size:20px;letter-spacing:.34em;text-transform:uppercase;font-weight:500}
.ft{position:absolute;left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;font-size:19px;letter-spacing:.3em;text-transform:uppercase}'''
P = []
for i, (t, x) in enumerate(DICAS):
    tom = ROT[i % len(ROT)]; bg, ti, tx, lb, mono = T[tom]
    tl = len(t.replace('*', '')); fs = 112 if tl < 34 else 98 if tl < 48 else 88
    b = f'''<div style="position:absolute;left:90px;top:110px" class="cap"><span style="color:{lb}">Dica</span></div>
<div style="position:absolute;left:90px;right:90px;top:52%;transform:translateY(-50%)"><h1 style="font-weight:300;font-size:{fs}px;line-height:1.06;color:{ti}">{hl(t)}</h1>
<div style="width:120px;height:2px;background:{ti};margin:56px 0 44px"></div>
<p style="font-size:44px;font-weight:300;line-height:1.48;color:{tx}">{hl(x)}</p></div>
<img src="{mono}" style="position:absolute;right:90px;top:96px;height:56px;opacity:.8">
<div class="ft" style="color:{lb}"><span>@nyde.creative</span><span>Salve para lembrar</span></div>'''
    P.append((f'tom-dica-{i+1:02d}', 'marca', tom, b, bg))
for i, q in enumerate(FRASES):
    tom = ROT[(i + 2) % len(ROT)]; bg, ti, tx, lb, mono = T[tom]
    aspas = '#ECEBE8' if tom in ('claro', 'cinza') else ('#D6D5D1' if tom in ('osso', 'nevoa') else '#6B6A6E')
    if tom == 'cinza': aspas = '#B5B4AF'
    tl = len(q.replace('*', '')); fs = 120 if tl < 40 else 104 if tl < 60 else 94
    b = f'''<div style="position:absolute;left:66px;top:200px;font-size:420px;line-height:1;font-weight:500;color:{aspas}">“</div>
<div style="position:absolute;left:90px;top:120px" class="cap"><span style="color:{lb}">Para lembrar</span></div>
<div style="position:absolute;left:90px;right:90px;top:50%;transform:translateY(-45%)"><h1 style="font-weight:300;font-size:{fs}px;line-height:1.08;color:{ti};letter-spacing:-.01em">{hl(q)}</h1></div>
<img src="{mono}" style="position:absolute;right:90px;bottom:120px;height:80px;opacity:.8">
<div class="ft" style="color:{lb}"><span>@nyde.creative</span><span></span></div>'''
    P.append((f'tom-frase-{i+1:02d}', 'motiv', tom, b, bg))
open('posts3.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>' +
                                ''.join(f'<section class="p" id="{i}" style="background:{bg}">{b}</section>' for i, c, tom, b, bg in P) + '</body></html>')
json.dump([(i, c, tom) for i, c, tom, b, bg in P], open('ids3.json', 'w'))
json.dump(dict(DICAS=DICAS, FRASES=FRASES), open('data3.json', 'w'), ensure_ascii=False)
print(len(P))
