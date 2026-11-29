import re,html,json
def hl(s): s=html.escape(s); return re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s).replace('\n','<br>')
F=[
('1181447','A','Para lembrar','Comece com **o que você tem**. O resto vem com o tempo.','motiv'),
('1181644','B','Dica de marca','Escreva como você fala. **Texto simples** vende mais do que texto difícil.','marca'),
('1181668','A','Carreira','Sua carreira não é uma linha reta. **E está tudo bem.**','motiv'),
('30234378','B','Dica de rotina','Planeje a semana no domingo: **10 minutos** que salvam a sua segunda-feira.','marca'),
('30703810','C','Para lembrar','Um café, uma meta e **um passo** de cada vez.','motiv'),
('5668833','B','Dica de conteúdo','Anote as perguntas que os clientes mais fazem. **Cada uma vira um post.**','marca'),
('4458602','A','Empreender','Ninguém vê os bastidores, mas é **lá que o seu negócio cresce**.','motiv'),
('7289719','B','Dica para sua loja','Cada pedido embalado com carinho vira **propaganda de graça**.','loja'),
('7857553','A','Dica para sua loja','Prometa menos e entregue mais. **Cliente surpreso volta** e indica.','loja'),
('2180092','C','Dica de marca','Sua marca é a **soma dos detalhes**.','marca'),
('5712512','C','Vida','Pausa não é preguiça. É o que **te mantém de pé**.','motiv'),
('1181257','A','Empreender','Pensar grande é bom. **Começar pequeno** é o que funciona.','motiv'),
]
CSS='''@font-face{font-family:Jost;src:url(jost.woff2) format('woff2');font-weight:100 900}*{margin:0;padding:0;box-sizing:border-box}body{background:#777;font-family:Jost}
.p{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:20px}b{font-weight:500}.cap{font-size:20px;letter-spacing:.34em;text-transform:uppercase;font-weight:500}
.ft{position:absolute;left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;font-size:19px;letter-spacing:.3em;text-transform:uppercase}'''
S=[]
for i,(k,L,cap,t,c) in enumerate(F):
    tl=len(t.replace('*',''));
    if L=='A':
        fs=86 if tl<55 else 76
        b=f'''<div style="position:absolute;inset:0;background:url(bw/{k}.jpg) center/cover"></div><div style="position:absolute;inset:0;background:linear-gradient(rgba(28,28,29,.15),rgba(28,28,29,.05) 35%,rgba(28,28,29,.85) 78%)"></div>
<div style="position:absolute;left:90px;top:100px" class="cap"><span style="color:#F7F7F5">{cap}</span></div>
<div style="position:absolute;left:90px;right:90px;bottom:180px;color:#F7F7F5"><h1 style="font-weight:300;font-size:{fs}px;line-height:1.08">{hl(t)}</h1></div>
<div class="ft" style="color:#D6D5D1"><span>@nyde.creative</span><span>Salve para lembrar</span></div>'''
    elif L=='B':
        fs=66 if tl<60 else 60
        b=f'''<div style="position:absolute;left:0;top:0;width:1080px;height:800px;background:url(bw/{k}.jpg) center/cover"></div>
<div style="position:absolute;left:0;top:800px;width:1080px;height:550px;background:#F7F7F5"></div>
<div style="position:absolute;left:90px;top:870px;right:90px"><div class="cap" style="color:#57565A">{cap}</div><h1 style="font-weight:300;font-size:{fs}px;line-height:1.12;margin-top:26px;color:#1C1C1D">{hl(t)}</h1></div>
<div class="ft" style="color:#57565A"><span>@nyde.creative</span><span>Salve para lembrar</span></div>'''
    else:
        fs=64 if tl<45 else 58
        b=f'''<div style="position:absolute;inset:0;background:url(bw/{k}.jpg) center/cover"></div>
<div style="position:absolute;left:90px;right:90px;bottom:150px;background:#F7F7F5;border-radius:28px;padding:54px 56px;box-shadow:0 30px 60px -30px rgba(0,0,0,.35)"><div class="cap" style="color:#57565A">{cap}</div><h1 style="font-weight:300;font-size:{fs}px;line-height:1.12;margin-top:22px;color:#1C1C1D">{hl(t)}</h1></div>
<div class="ft" style="color:#57565A"><span>@nyde.creative</span><span></span></div>'''
    S.append(f'<section class="p" id="foto-{i+1:02d}">{b}</section>')
open('fotos.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'+''.join(S)+'</body></html>')
json.dump(F,open('fotos.json','w'),ensure_ascii=False)
