# Sequência de 9 pôsteres que formam um grid 3x3 harmônico (xadrez claro/escuro, logo no centro).
import re, html, json
def hl(s): s = html.escape(s); return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s).replace('\n', '<br>')
C = dict(osso='#F7F7F5', nevoa='#ECEBE8', claro='#D6D5D1', cinza='#9A9994', grafite='#57565A', escuro='#262628', preto='#1C1C1D')

def ft(cor, dir=''):
    return f'<div class="ft" style="color:{cor}"><span>@nyde.creative</span><span>{dir}</span></div>'

def frase(bg, ti, lb, rot, txt, mono, fs=118, aspas=None):
    a = f'<div style="position:absolute;left:70px;top:190px;font-size:400px;line-height:1;font-weight:500;color:{aspas}">“</div>' if aspas else ''
    return f'''{a}<div class="cap" style="position:absolute;left:90px;top:110px;color:{lb}">{rot}</div>
<div style="position:absolute;left:90px;right:90px;top:52%;transform:translateY(-50%)"><h1 style="font-weight:300;font-size:{fs}px;line-height:1.07;color:{ti};letter-spacing:-.01em">{hl(txt)}</h1></div>
<img src="{mono}" style="position:absolute;right:90px;top:100px;height:54px;opacity:.85">{ft(lb)}'''

def lista(bg, ti, tx, lb, rot, tit, itens, mono):
    li = ''.join(f'<div style="display:flex;gap:34px;align-items:baseline;margin-top:42px"><span style="font-size:30px;letter-spacing:.2em;color:{lb};font-weight:500">0{i+1}</span><span style="font-size:48px;font-weight:300;line-height:1.3;color:{tx}">{hl(t)}</span></div>' for i, t in enumerate(itens))
    return f'''<div class="cap" style="position:absolute;left:90px;top:110px;color:{lb}">{rot}</div>
<div style="position:absolute;left:90px;right:90px;top:52%;transform:translateY(-50%)"><h1 style="font-weight:300;font-size:92px;line-height:1.08;color:{ti}">{hl(tit)}</h1>
<div style="width:120px;height:2px;background:{ti};margin:54px 0 10px"></div>{li}</div>
<img src="{mono}" style="position:absolute;right:90px;top:100px;height:54px;opacity:.85">{ft(lb, 'Salve para lembrar')}'''

def foto(img, pos, rot, txt):
    return f'''<img src="{img}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};filter:grayscale(1) contrast(1.02)">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(28,28,29,0) 38%,rgba(28,28,29,.88) 100%)"></div>
<div class="cap" style="position:absolute;left:90px;top:110px;color:#F7F7F5">{rot}</div>
<img src="nyde-monograma-branco.svg" style="position:absolute;right:90px;top:100px;height:54px;opacity:.9">
<div style="position:absolute;left:90px;right:90px;bottom:170px"><h1 style="font-weight:300;font-size:96px;line-height:1.07;color:#F7F7F5">{hl(txt)}</h1></div>{ft('#ECEBE8')}'''

P = [
 # linha 1
 ('01', C['osso'], frase(C['osso'], C['preto'], C['grafite'], 'Para lembrar', 'Marca boa é marca **lembrada**.', 'nyde-monograma-preto.svg', 124, C['claro'])),
 ('02', C['grafite'], lista(C['grafite'], C['osso'], C['nevoa'], C['claro'], 'Dica de marca', 'Toda marca precisa de **3 coisas**:', ['Uma logo que fica boa **até pequena**', 'As **mesmas cores** em tudo', 'Um **jeito próprio** de falar'], 'nyde-monograma-branco.svg')),
 ('03', C['nevoa'], foto('30703810.jpg', '50% 55%', 'Bastidores', 'Toda marca começa com **uma ideia**.')),
 # linha 2
 ('04', C['claro'], frase(C['claro'], C['preto'], C['escuro'], 'Para lembrar', 'Feito é melhor que perfeito. Mas **bem feito vende mais**.', 'nyde-monograma-preto.svg', 104)),
 ('05', C['osso'], ''),  # centro: marca
 ('06', C['grafite'], frase(C['grafite'], C['osso'], C['claro'], 'Para lembrar', 'Quem **aparece** todo dia vence quem só tem talento.', 'nyde-monograma-branco.svg', 104, '#6B6A6E')),
 # linha 3
 ('07', C['nevoa'], foto('6608170.jpg', '50% 30%', 'Empreender', 'O seu sonho merece **uma cara profissional**.')),
 ('08', C['escuro'], lista(C['escuro'], C['osso'], C['nevoa'], C['cinza'], 'Antes de criar a sua logo', 'Responda **3 perguntas**:', ['Quem é o **seu cliente**?', 'O que você quer que ele **sinta**?', 'O que te faz **diferente**?'], 'nyde-monograma-branco.svg')),
 ('09', C['nevoa'], frase(C['nevoa'], C['preto'], C['grafite'], 'Inauguração NYDE', 'Vagas abertas para **criar a sua marca**.\nMe chama no direct.', 'nyde-monograma-preto.svg', 100)),
]
centro = f'''<div style="position:absolute;inset:60px;border:1.5px solid {C['claro']}"></div>
<div style="position:absolute;left:0;right:0;top:44%;transform:translateY(-50%);text-align:center">
<img src="nyde-logo-preto.svg" style="width:560px"></div>
<div style="position:absolute;left:150px;right:150px;top:63%;text-align:center"><p style="font-size:44px;font-weight:300;line-height:1.4;color:{C['escuro']}">Identidade visual, posts e sites para quem quer <b>crescer de verdade</b>.</p>
<div style="width:90px;height:2px;background:{C['preto']};margin:46px auto 40px"></div>
<div class="cap" style="color:{C['grafite']}">Me chama no direct</div></div>'''
P[4] = ('05', C['osso'], centro)

CSS = '''@font-face{font-family:Jost;src:url(jost.woff2) format('woff2');font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}body{background:#777;font-family:Jost,sans-serif}
.p{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:20px}b{font-weight:500}
.cap{font-size:20px;letter-spacing:.34em;text-transform:uppercase;font-weight:500}
.ft{position:absolute;left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;font-size:19px;letter-spacing:.3em;text-transform:uppercase}'''
open('posts.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>' +
    ''.join(f'<section class="p" id="g{i}" style="background:{bg}">{b}</section>' for i, bg, b in P) + '</body></html>')
json.dump([i for i, _, _ in P], open('ids.json', 'w'))
