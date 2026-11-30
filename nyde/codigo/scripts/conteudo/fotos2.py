import re,html,json
def hl(s): s=html.escape(s); return re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s).replace('\n','<br>')
F=[
('30234387','A','Rotina','Organize o seu dia **antes de abrir o celular**.','motiv'),
('2736499','B','Dica de rotina','Separe uma hora por semana **só para planejar** o seu negócio.','marca'),
('261579','C','Para lembrar','Leia, aprenda e **coloque em prática**. Nessa ordem.','motiv'),
('7289708','B','Dica para sua loja','Cada pedido bem embalado é uma chance de **ser lembrado**.','loja'),
('7857531','A','Empreender','Organização **também vende**.','motiv'),
('6608170','C','Para lembrar','O seu momento **é agora**.','motiv'),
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
    S.append(f'<section class="p" id="foto-{i+13:02d}">{b}</section>')
open('fotos2.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'+''.join(S)+'</body></html>')
json.dump(F,open('fotos2.json','w'),ensure_ascii=False)
