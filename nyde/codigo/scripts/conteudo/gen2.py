import re,json,html
from data2 import *
def hl(s): s=html.escape(s); return re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s).replace('\n','<br>')
CSS='''@font-face{font-family:Jost;src:url(jost.woff2) format('woff2');font-weight:100 900}
:root{--osso:#F7F7F5;--nevoa:#ECEBE8;--claro:#D6D5D1;--cinza:#9A9994;--grafite:#57565A;--escuro:#262628;--preto:#1C1C1D}
*{margin:0;padding:0;box-sizing:border-box}body{background:#777;font-family:Jost,sans-serif}
.p{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:20px}
.cap{font-size:20px;letter-spacing:.34em;text-transform:uppercase;font-weight:500}
.ft{position:absolute;left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;font-size:19px;letter-spacing:.3em;text-transform:uppercase}
b{font-weight:500}
'''
P=[]
def add(id,cat,body,cls,style=''):P.append((id,cat,f'<section class="p {cls}" id="{id}" style="{style}">{body}</section>'))
ICON_MARCA='<svg width="64" height="64" viewBox="0 0 64 64" fill="none" stroke="#57565A" stroke-width="2"><path d="M18 50V30a14 14 0 0 1 28 0v20"/><path d="M16 58h32"/></svg>'
ICON_LOJA='<svg width="64" height="64" viewBox="0 0 64 64" fill="none" stroke="#57565A" stroke-width="2"><path d="M14 22h36l-3 34H17z"/><path d="M24 26v-6a8 8 0 0 1 16 0v6"/></svg>'
def dica(i,t,x,kind):
    bg='#F7F7F5' if kind=='marca' else '#ECEBE8';lab='Dica de marca' if kind=='marca' else 'Dica para sua loja';ic=ICON_MARCA if kind=='marca' else ICON_LOJA
    tl=len(re.sub(r'\*','',t));fs=112 if tl<34 else 98 if tl<48 else 88
    body=f'''<div style="position:absolute;left:90px;top:110px;display:flex;align-items:center;gap:22px">{ic}<span class="cap" style="color:#57565A">{lab}</span></div>
<div style="position:absolute;left:90px;right:90px;top:52%;transform:translateY(-50%)"><h1 style="font-weight:300;font-size:{fs}px;line-height:1.06;letter-spacing:-.01em;color:#1C1C1D">{hl(t)}</h1>
<div style="width:120px;height:2px;background:#1C1C1D;margin:56px 0 44px"></div>
<p style="font-size:44px;font-weight:300;line-height:1.48;color:#262628">{hl(x)}</p></div>
<div class="ft" style="color:#57565A"><span>@nyde.creative</span><span>Salve para lembrar</span></div>'''
    add(f'{kind}-{i+9:02d}','dica'+kind,body,'',f'background:{bg}')
for i,(t,x) in enumerate(MARCA): dica(i,t,x,'marca')
for i,(t,x) in enumerate(LOJA): dica(i,t,x,'loja')
for i,(n,t,x) in enumerate(COMO):
    if n=='capa':
        body=f'''<div style="position:absolute;inset:0;background:#1C1C1D"></div><img src="mono-b.png" style="position:absolute;right:90px;top:100px;height:120px;opacity:.9">
<div style="position:absolute;left:90px;right:90px;top:420px;color:#F7F7F5"><div class="cap" style="color:#9A9994">Guia rápido</div><h1 style="font-weight:300;font-size:118px;line-height:1.02;margin-top:30px">{hl(t)}</h1><p style="font-size:40px;font-weight:300;color:#D6D5D1;margin-top:50px;line-height:1.45">{hl(x)}</p></div>
<div class="ft" style="color:#D6D5D1"><span>@nyde.creative</span><span>Arraste →</span></div>'''
    elif n=='cta':
        body=f'''<div style="position:absolute;inset:0;background:#1C1C1D"></div>
<div style="position:absolute;left:90px;right:90px;top:430px;color:#F7F7F5"><div class="cap" style="color:#9A9994">Depois dos 5 passos</div><h1 style="font-weight:300;font-size:104px;line-height:1.04;margin-top:30px">{hl(t)}</h1><p style="font-size:40px;font-weight:300;color:#D6D5D1;margin-top:50px;line-height:1.45">{hl(x)}</p>
<div style="display:inline-block;margin-top:56px;background:#F7F7F5;color:#1C1C1D;border-radius:60px;padding:24px 44px;font-size:36px;font-weight:500">Chama no direct</div></div>
<img src="logo-b.png" style="position:absolute;right:90px;bottom:120px;height:70px"><div class="ft" style="color:#D6D5D1"><span>@nyde.creative</span><span></span></div>'''
    else:
        body=f'''<div style="position:absolute;right:60px;top:40px;font-size:520px;font-weight:200;line-height:1;color:transparent;-webkit-text-stroke:2px #D6D5D1">{n}</div>
<div style="position:absolute;left:90px;top:110px" class="cap"><span style="color:#57565A">Como começar a sua marca · passo {n}</span></div>
<div style="position:absolute;left:90px;right:90px;top:640px"><h1 style="font-weight:300;font-size:96px;line-height:1.05;color:#1C1C1D">{hl(t)}</h1><div style="width:120px;height:2px;background:#1C1C1D;margin:50px 0 40px"></div><p style="font-size:40px;font-weight:300;line-height:1.5;color:#262628">{hl(x)}</p></div>
<div class="ft" style="color:#57565A"><span>@nyde.creative</span><span>Arraste →</span></div>'''
    add(f'como-{i+1:02d}','como',body,'','background:#F7F7F5')
for i,q in enumerate(MOTIV):
    tl=len(re.sub(r'\*','',q));fs=120 if tl<40 else 106 if tl<60 else 94
    body=f'''<div style="position:absolute;left:66px;top:200px;font-size:420px;line-height:1;font-weight:500;color:#262628">“</div>
<div style="position:absolute;left:90px;top:120px" class="cap"><span style="color:#9A9994">Para lembrar</span></div>
<div style="position:absolute;left:90px;right:90px;top:50%;transform:translateY(-45%)"><h1 style="font-weight:300;font-size:{fs}px;line-height:1.08;color:#F7F7F5;letter-spacing:-.01em">{hl(q)}</h1></div>
<img src="mono-b.png" style="position:absolute;right:90px;bottom:120px;height:80px;opacity:.8"><div class="ft" style="color:#9A9994"><span>@nyde.creative</span><span></span></div>'''
    add(f'motiv-{i+9:02d}','motiv',body,'','background:#1C1C1D')
for i,(q,kind) in enumerate(HUMOR):
    tl=len(re.sub(r'\*','',q));fs=64 if tl<110 else 58 if tl<150 else 52
    extra=''
    if kind=='logo':
        extra='<div style="margin:40px -70px -70px;height:500px;overflow:hidden;position:relative;background:#F7F7F5;border-top:1px solid #ECEBE8"><img src="logo-p.png" style="position:absolute;left:-180px;top:40px;height:760px"></div>'
    body=f'''<div style="position:absolute;left:90px;top:110px" class="cap"><span style="color:#57565A">Vida de quem empreende</span></div>
<div style="position:absolute;left:90px;right:90px;top:50%;transform:translateY(-46%);background:#fff;border-radius:34px;padding:70px 70px;box-shadow:0 30px 60px -30px rgba(0,0,0,.25);overflow:hidden">
<div style="display:flex;align-items:center;gap:22px;margin-bottom:40px"><div style="width:100px;height:100px;border-radius:50%;background:#1C1C1D;display:flex;align-items:center;justify-content:center"><img src="mono-b.png" style="height:54px"></div><div><div style="font-size:38px;font-weight:500;color:#1C1C1D">NYDE Creative</div><div style="font-size:30px;color:#9A9994">@nyde.creative</div></div></div>
<p style="font-size:{fs}px;font-weight:300;line-height:1.38;color:#1C1C1D">{hl(q)}</p>{extra}</div>
<div class="ft" style="color:#57565A"><span>@nyde.creative</span><span>Marca quem é assim</span></div>'''
    add(f'humor-{i+9:02d}','humor',body,'','background:#ECEBE8')
open('posts2.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'+''.join(b for _,_,b in P)+'</body></html>')
json.dump([(i,c) for i,c,_ in P],open('ids2.json','w'))
print(len(P))
