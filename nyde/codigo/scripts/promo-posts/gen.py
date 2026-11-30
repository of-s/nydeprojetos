# Posts da promoção de inauguração (feed 4:5), cada um com uma técnica de venda.
import json
M = json.load(open('img/meta.json'))['preto']
CSS = '''@font-face{font-family:Jost;src:url(jost.woff2) format('woff2');font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}body{background:#777;font-family:Jost}
.p{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:20px;padding:0 90px}
.L{background:#F7F7F5;color:#1C1C1D}.D{background:#1C1C1D;color:#F7F7F5}
.cap{font-size:21px;letter-spacing:.32em;text-transform:uppercase;font-weight:500}
.L .cap{color:#57565A}.D .cap{color:#9A9994}
h1{font-weight:300;line-height:1.02;letter-spacing:-.01em}b{font-weight:500}
.ft{position:absolute;left:90px;right:90px;bottom:64px;display:flex;justify-content:space-between;align-items:center;font-size:19px;letter-spacing:.3em;text-transform:uppercase}
.L .ft{color:#57565A}.D .ft{color:#9A9994}
.btn{display:inline-block;border-radius:60px;padding:22px 40px;font-size:30px;font-weight:500}
.D .btn{background:#F7F7F5;color:#1C1C1D}.L .btn{background:#1C1C1D;color:#F7F7F5}
.strike{position:relative;display:inline-block}.strike:after{content:'';position:absolute;left:-6px;right:-6px;top:54%;height:3px;background:currentColor;transform:rotate(-6deg)}
.row{display:flex;justify-content:space-between;align-items:center}
.av{width:150px;height:150px;border-radius:50%;padding:6px;box-shadow:0 0 0 2px #F7F7F5;background:#1C1C1D}.av img{width:100%;height:100%;border-radius:50%;display:block}
'''


def balls(lst, color_line='#9A9994'):
    """Bolinhas de Natal minimalistas penduradas por fio fino: (x, centro_y, raio, cor)."""
    svg = f'<svg style="position:absolute;left:0;top:0" width="1080" height="600" stroke="{color_line}" stroke-width="1.3">'
    imgs = ''
    for x, cy, r, c in lst:
        k = r / 200
        svg += f'<line x1="{x}" y1="0" x2="{x}" y2="{cy-(M["cy"]-M["ring"])*k:.1f}"/>'
        imgs += f'<img src="img/{c}.png" style="position:absolute;left:{x-M["w"]/2*k:.1f}px;top:{cy-M["cy"]*k:.1f}px;width:{M["w"]*k:.1f}px">'
    return svg + '</svg>' + imgs


def foot(right='Chama no direct'):
    return f'<div class="ft"><span>@nyde.creative</span><span>{right}</span></div>'


P = []

# 1 · Escassez: restam 5 vagas
P.append(('promo-vagas', 'D', balls([(820, 150, 56, 'prata'), (930, 260, 32, 'branco')]) + f'''
<img src="img/nyde-logo-branco.svg" style="position:absolute;left:90px;top:96px;height:64px">
<div style="position:absolute;left:90px;right:90px;top:400px"><div class="cap">Inauguração · lote 01</div>
<h1 style="font-size:150px;margin-top:24px">Restam<br><b>5 vagas.</b></h1>
<p style="font-size:38px;font-weight:300;color:#D6D5D1;margin-top:40px;line-height:1.4">Sua marca nova por <b style="color:#F7F7F5">R$ 99</b>.<br>Quando acabar, o preço sobe.</p>
<div style="display:flex;gap:14px;margin-top:50px">{''.join('<i style="width:44px;height:44px;border-radius:50%;background:#F7F7F5;display:block"></i>' for _ in range(5))}{''.join('<i style="width:44px;height:44px;border-radius:50%;border:2px dashed #57565A;display:block"></i>' for _ in range(5))}</div>
<div style="font-size:22px;letter-spacing:.2em;text-transform:uppercase;color:#9A9994;margin-top:18px">5 ocupadas · 5 livres</div></div>''' + foot()))

# 2 · Ancoragem de preço
P.append(('promo-preco', 'L', balls([(160, 120, 40, 'preto'), (900, 180, 50, 'prata')]) + '''
<div style="position:absolute;left:90px;right:90px;top:330px"><div class="cap">Faça as contas</div>
<div style="font-size:40px;font-weight:300;color:#57565A;margin-top:50px">Uma logo no mercado</div>
<div class="strike" style="font-size:130px;font-weight:300;color:#9A9994;margin-top:4px">R$ 1.500</div>
<div style="font-size:40px;font-weight:300;color:#57565A;margin-top:50px">Na inauguração da NYDE, com 30 posts e 8 vídeos</div>
<div style="font-size:300px;font-weight:500;line-height:.85;letter-spacing:-.04em;margin-top:10px"><span style="font-size:100px;font-weight:300;vertical-align:top;margin-right:12px;letter-spacing:0">R$</span>99</div></div>''' + foot()))

# 3 · Prova social: marcas que já garantiram
logos = [('wmi', 'WMI', 'Loja de biquínis'), ('nm', 'Lash', 'Extensão de cílios'), ('pc', 'Penteadeiras', 'Loja de penteadeiras'), ('oasis', 'Oasis', 'Loja de pratas')]
grid = ''.join(f'<div style="text-align:center"><div class="av" style="margin:0 auto"><img src="img/{k}.svg"></div><div style="font-size:24px;letter-spacing:.14em;text-transform:uppercase;margin-top:20px">{n}</div><div style="font-size:21px;font-weight:300;color:#9A9994;margin-top:6px">{s}</div></div>' for k, n, s in logos)
P.append(('promo-prova', 'D', f'''
<div style="position:absolute;left:90px;right:90px;top:150px"><div class="cap">Elas já garantiram</div>
<h1 style="font-size:96px;margin-top:24px">Marcas que já<br><b>confiaram na NYDE</b></h1></div>
<div style="position:absolute;left:90px;right:90px;top:560px;display:grid;grid-template-columns:repeat(4,1fr);gap:20px">{grid}</div>
<div style="position:absolute;left:90px;right:90px;top:940px"><p style="font-size:40px;font-weight:300;color:#D6D5D1;line-height:1.4">A próxima pode ser a sua.<br><b style="color:#F7F7F5">Lote 01 por R$ 99.</b></p></div>''' + foot()))

# 4 · O que vem (valor)
itens = [('Logo exclusiva', 'com cores, fontes e foto de perfil'), ('30 posts', 'prontos, com legenda'), ('8 vídeos', 'logo em movimento e reels'), ('App da marca', 'tudo organizado no celular')]
lis = ''.join(f'<div style="display:flex;gap:30px;align-items:center;padding:30px 0;border-bottom:1px solid #D6D5D1"><span style="flex:none;width:70px;height:70px;border-radius:50%;background:#1C1C1D;color:#F7F7F5;display:flex;align-items:center;justify-content:center;font-size:30px">✓</span><span style="font-size:42px;font-weight:300;line-height:1.25"><b>{a}</b><br><span style="font-size:30px;color:#57565A">{b}</span></span></div>' for a, b in itens)
P.append(('promo-oque', 'L', f'''
<div style="position:absolute;left:90px;right:90px;top:140px"><div class="cap">Por R$ 99 você recebe</div>
<h1 style="font-size:96px;margin-top:24px">Uma marca<br><b>pronta para vender</b></h1>
<div style="margin-top:50px">{lis}</div></div>''' + foot('Salve para lembrar')))

# 5 · Presente de Natal (sazonal)
P.append(('promo-presente', 'D', balls([(200, 160, 58, 'prata'), (330, 280, 34, 'branco'), (760, 120, 44, 'grafite'), (880, 230, 66, 'prata')]) + '''
<img src="img/nyde-monograma-traco-preto.png" style="position:absolute;left:852px;top:200px;height:58px;opacity:.85">
<div style="position:absolute;left:90px;right:90px;top:470px"><div class="cap">Natal da NYDE</div>
<h1 style="font-size:104px;margin-top:24px">O melhor presente<br>para o seu negócio<br><b>é uma marca.</b></h1>
<p style="font-size:36px;font-weight:300;color:#D6D5D1;margin-top:40px">Lote 01 por R$ 99, só para os primeiros.</p></div>''' + foot()))

# 6 · Objeções (perguntas frequentes)
faq = [('Preciso já ter uma logo?', 'Não. Eu crio do zero. Se você já tiver, eu melhoro.'), ('Em quanto tempo fica pronta?', 'A marca em até 7 dias úteis.'), ('E se eu não gostar?', 'Ajustamos até você aprovar.'), ('Como eu pago?', 'Pix ou cartão.')]
fq = ''.join(f'<div style="padding:26px 0;border-bottom:1px solid #D6D5D1"><div style="font-size:38px;font-weight:500">{q}</div><div style="font-size:32px;font-weight:300;color:#57565A;margin-top:6px">{a}</div></div>' for q, a in faq)
P.append(('promo-duvidas', 'L', f'''
<div style="position:absolute;left:90px;right:90px;top:140px"><div class="cap">Dúvidas comuns</div>
<h1 style="font-size:96px;margin-top:24px">Antes de garantir<br><b>a sua vaga</b></h1>
<div style="margin-top:40px">{fq}</div></div>''' + foot()))

# 7 · Resultado (antes da marca x com marca) com mockup
P.append(('promo-resultado', 'D', '''
<div style="position:absolute;left:0;top:0;width:1080px;height:800px;background:url(img/cartoes.jpg) center 45%/cover"></div>
<div style="position:absolute;left:0;top:640px;width:1080px;height:160px;background:linear-gradient(transparent,#1C1C1D)"></div>
<div style="position:absolute;left:90px;right:90px;top:830px"><div class="cap">Imagine a sua marca assim</div>
<h1 style="font-size:84px;margin-top:20px">No cartão, na embalagem<br>e no feed. <b>Por R$ 99.</b></h1></div>''' + foot()))

# 8 · 2027 (urgência de data)
P.append(('promo-2027', 'L', balls([(820, 170, 60, 'preto'), (940, 270, 34, 'prata'), (700, 110, 28, 'grafite')]) + '''
<img src="img/nyde-monograma-traco-branco.png" style="position:absolute;left:799px;top:178px;height:60px">
<div style="position:absolute;left:70px;top:330px;font-size:330px;font-weight:200;line-height:1;color:transparent;-webkit-text-stroke:2px #9A9994">2027</div>
<div style="position:absolute;left:90px;right:90px;top:760px"><h1 style="font-size:86px">Comece o ano com<br>a marca <b>que você merece.</b></h1>
<p style="font-size:34px;font-weight:300;color:#57565A;margin-top:34px">Lote 01 por R$ 99. Restam 5 vagas.</p></div>''' + foot()))

# 9 · Como funciona (facilidade)
pas = [('1', 'Me chama no direct', 'e responde perguntas rápidas'), ('2', 'Eu crio a sua marca', 'em até 7 dias úteis'), ('3', 'Você aprova', 'e recebe tudo no app')]
ps = ''.join(f'<div style="display:flex;gap:34px;align-items:center;padding:34px 0;border-bottom:1px solid #3A3A3C"><span style="flex:none;font-size:90px;font-weight:200;width:80px;color:#9A9994">{n}</span><span style="font-size:42px;font-weight:300;line-height:1.25"><b>{a}</b><br><span style="font-size:30px;color:#D6D5D1">{b}</span></span></div>' for n, a, b in pas)
P.append(('promo-passos', 'D', f'''
<div style="position:absolute;left:90px;right:90px;top:150px"><div class="cap">Simples assim</div>
<h1 style="font-size:100px;margin-top:24px">Sua marca<br><b>em 3 passos</b></h1>
<div style="margin-top:60px">{ps}</div></div>''' + foot()))

# 10 · Fechamento (chamada direta)
P.append(('promo-quero', 'D', balls([(860, 150, 56, 'prata'), (960, 250, 30, 'branco')]) + '''
<div style="position:absolute;left:90px;top:190px;width:400px;height:400px;border-radius:50%;padding:8px;box-shadow:0 0 0 2px #F7F7F5"><div style="width:100%;height:100%;border-radius:50%;background:url(img/foto.png) 50% 24%/108% auto;filter:grayscale(1)"></div></div>
<div style="position:absolute;left:90px;right:90px;top:680px"><div class="cap">Stephany · fundadora da NYDE</div>
<h1 style="font-size:116px;margin-top:20px">Me manda<br><b>“QUERO”</b></h1>
<p style="font-size:36px;font-weight:300;color:#D6D5D1;margin-top:30px;line-height:1.4">no direct que eu te explico tudo<br>e garanto a sua vaga por R$ 99.</p></div>''' + foot('Lote 01 · R$ 99')))

html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>' + ''.join(f'<section class="p {c}" id="{i}">{b}</section>' for i, c, b in P) + '</body></html>'
open('posts.html', 'w').write(html)
json.dump([i for i, _, _ in P], open('ids.json', 'w'))
print(len(P))
