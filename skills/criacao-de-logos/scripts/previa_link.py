#!/usr/bin/env python3
"""Arte de prévia de link 1200x630 (WhatsApp/Instagram/Facebook).
Uso: python3 previa_link.py --fundo foto.jpg --logo logo.png [--pessoa recorte.png] [--linha1 "SUMMER COLLECTION"]
       [--linha2 "frase"] [--cor-texto 5a4a40] [--cor-linha 2e6e97] [--saida previa.jpg]
Uma logo só, fundo cobrindo a arte inteira (sem faixas), véu claro do lado do texto."""
import argparse
from PIL import Image, ImageDraw, ImageFont
ap=argparse.ArgumentParser()
ap.add_argument('--fundo',required=True); ap.add_argument('--logo',required=True); ap.add_argument('--pessoa')
ap.add_argument('--linha1',default=''); ap.add_argument('--linha2',default='')
ap.add_argument('--cor-texto',default='5a4a40'); ap.add_argument('--cor-linha',default='2e6e97'); ap.add_argument('--saida',default='previa.jpg')
a=ap.parse_args(); W,H=1200,630
hx=lambda h:tuple(int(h[i:i+2],16) for i in (0,2,4))
bg=Image.open(a.fundo).convert('RGB'); k=max(W/bg.width,H/bg.height); bg=bg.resize((int(bg.width*k)+1,int(bg.height*k)+1),Image.LANCZOS)
ox=int((bg.width-W)*.2); oy=(bg.height-H)//2; og=bg.crop((ox,oy,ox+W,oy+H)).convert('RGBA')
veil=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(veil)
for x in range(W): d.line([(x,0),(x,H)],fill=(250,244,236,int(max(0,min(1,(x-470)/240))*225)))
og=Image.alpha_composite(og,veil)
if a.pessoa:
    p=Image.open(a.pessoa).convert('RGBA'); h=610; p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS); og.alpha_composite(p,(100,H-h))
cx=885 if a.pessoa else W//2
lg=Image.open(a.logo).convert('RGBA'); lw=500; lg=lg.resize((lw,int(lg.height*lw/lg.width)),Image.LANCZOS); y0=110; og.alpha_composite(lg,(cx-lw//2,y0))
d=ImageDraw.Draw(og)
try: f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20); f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',19)
except Exception: f=f2=ImageFont.load_default()
y=y0+lg.height+40
if a.linha1:
    sp=4; w=sum(d.textlength(c,font=f) for c in a.linha1)+sp*(len(a.linha1)-1); x=cx-w/2
    for c in a.linha1: d.text((x,y),c,font=f,fill=hx(a.cor_texto)); x+=d.textlength(c,font=f)+sp
    d.line([(cx-40,y+44),(cx+40,y+44)],fill=hx(a.cor_linha),width=2)
if a.linha2: d.text((cx-d.textlength(a.linha2,font=f2)/2,y+64),a.linha2,font=f2,fill=hx(a.cor_texto))
og.convert('RGB').save(a.saida,quality=86,optimize=True); print('ok')
