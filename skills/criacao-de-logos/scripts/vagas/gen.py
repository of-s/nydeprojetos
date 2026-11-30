import json
V=json.load(open('vagas.json'));occ=V['ocupadas']
CSS='''@font-face{font-family:Jost;src:url(jost.woff2) format('woff2');font-weight:100 900}*{margin:0;padding:0;box-sizing:border-box}body{background:#777;font-family:Jost}
.p{position:relative;overflow:hidden;background:#1C1C1D;color:#F7F7F5;margin-bottom:20px}.cap{font-size:20px;letter-spacing:.32em;text-transform:uppercase;font-weight:500}
.dot{border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none;position:relative}
.free{border:2px dashed #57565A}.lab{font-size:17px;letter-spacing:.12em;text-transform:uppercase;text-align:center;margin-top:12px;color:#D6D5D1;white-space:nowrap}
.row{display:flex;justify-content:space-between;align-items:baseline}b{font-weight:500}'''
def dot(i,size):
    if i<len(occ):
        o=occ[i]
        if o.get('img'): inner=f'<img src="{o["img"]}" style="width:100%;height:100%;border-radius:50%;object-fit:cover;display:block">';st='background:#1C1C1D;box-shadow:0 0 0 2px #F7F7F5;padding:5px'
        elif o.get('txt'): inner=f'<span style="font-family:Georgia,serif;font-style:italic;font-size:{size*.27}px;color:#1C1C1D">{o["txt"]}</span>';st='background:#ECEBE8'
        else: inner=f'<span style="font-size:{size*.15}px;letter-spacing:.1em;text-transform:uppercase;color:#D6D5D1;text-align:center;line-height:1.3">em<br>criação</span>';st='box-shadow:0 0 0 2px #F7F7F5;background:repeating-linear-gradient(45deg,#262628 0 10px,#1C1C1D 10px 20px)'
        return f'<div style="width:{size}px"><div class="dot" style="width:{size}px;height:{size}px;{st}">{inner}</div><div class="lab" style="color:#F7F7F5">{o["nome"]}</div><div style="font-size:{max(13,int(size*.14))}px;font-weight:300;color:#9A9994;text-align:center;margin-top:4px;white-space:nowrap">{o.get("seg","")}</div></div>'
    return f'<div style="width:{size}px"><div class="dot free" style="width:{size}px;height:{size}px"><span style="font-size:{size*.14}px;letter-spacing:.14em;text-transform:uppercase;color:#57565A">livre</span></div></div>'
def lotes(size,gap,cols,mt):
    h='';k=0
    for L in V['lotes']:
        used=max(0,min(L['total'],len(occ)-k));left=L['total']-used
        dots=''.join(dot(k+j,size) for j in range(L['total']))
        tag=f'<span style="font-size:22px;color:#D6D5D1">{left} vaga{"s" if left!=1 else ""} livre{"s" if left!=1 else ""}</span>' if left else '<span style="font-size:22px;color:#9A9994">esgotado</span>'
        h+=f'''<div style="margin-top:{mt}px"><div class="row" style="border-bottom:1px solid #3A3A3C;padding-bottom:14px"><span><span class="cap" style="color:#9A9994">{L["n"]}</span><span style="font-size:40px;font-weight:500;margin-left:20px">{L["preco"]}</span></span>{tag}</div>
<div style="display:grid;grid-template-columns:repeat({cols},{size}px);justify-content:space-between;row-gap:{gap}px;margin-top:24px">{dots}</div></div>'''
        k+=L['total']
    return h
total=sum(L['total'] for L in V['lotes']);livres=total-len(occ)
first=V['lotes'][0];left1=max(0,first['total']-len(occ))
def page(w,h,size,gap,top,title,mt):
    return f'''<section class="p" style="width:{w}px;height:{h}px;padding:{top}px 80px 0">
<div class="row" style="align-items:center"><img src="img/nyde-logo-branco.png" style="height:60px"><span class="cap" style="color:#9A9994">Inauguração</span></div>
<h1 style="font-size:{title}px;font-weight:300;line-height:1.02;margin-top:50px">vagas da <b>inauguração</b></h1>
<p style="font-size:30px;font-weight:300;color:#D6D5D1;margin-top:20px">Restam <b style="color:#F7F7F5">{left1} vagas</b> no lote 01 por R$ 99.</p>
{lotes(size,gap,5,mt)}
<div style="position:absolute;left:80px;right:80px;bottom:70px" class="row"><span class="cap" style="color:#9A9994;font-size:18px">@nyde.creative</span><span style="background:#F7F7F5;color:#1C1C1D;border-radius:50px;padding:16px 32px;font-size:26px;font-weight:500">Chama no direct</span></div></section>'''
for nm,args in [('post',(1080,1350,104,18,70,76,30)),('story',(1080,1920,140,30,150,100,60))]:
    open(nm+'.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}body{{background:#1C1C1D}}.p{{margin:0}}</style></head><body>'+page(*args)+'</body></html>')
