#!/usr/bin/env python3
"""Separa uma logo clara (ou escura) de um fundo com foto, textura ou cor.
Uso: python3 extrair_logo.py entrada.png saida.png [--canal r|g|b|l] [--corte 120] [--faixa 80]
       [--escura] [--caixa x0,y0,x1,y1 ...] [--engrossar 3 --engrossar-de-y 700] [--cores 2e6e97,ffffff] [--largura 900]
Gera saida.png (primeira cor) e saida-<cor>.png para as demais, todas com fundo transparente."""
import argparse, os
import numpy as np
from PIL import Image, ImageFilter
ap=argparse.ArgumentParser()
ap.add_argument('entrada'); ap.add_argument('saida')
ap.add_argument('--canal',default='r'); ap.add_argument('--corte',type=float,default=120); ap.add_argument('--faixa',type=float,default=80)
ap.add_argument('--escura',action='store_true',help='logo escura sobre fundo claro')
ap.add_argument('--caixa',action='append',default=[],help='x0,y0,x1,y1 da área a manter (pode repetir)')
ap.add_argument('--engrossar',type=int,default=0); ap.add_argument('--engrossar-de-y',type=int,default=0)
ap.add_argument('--cores',default='ffffff'); ap.add_argument('--largura',type=int,default=900)
a=ap.parse_args()
im=Image.open(a.entrada).convert('RGBA'); arr=np.asarray(im).astype(float)
ch={'r':arr[...,0],'g':arr[...,1],'b':arr[...,2],'l':arr[...,:3].mean(-1)}[a.canal]
if a.escura: ch=255-ch
m=np.clip((ch-a.corte)/a.faixa,0,1)
H,W=m.shape
if a.caixa:
    keep=np.zeros_like(m,dtype=bool); yy,xx=np.mgrid[0:H,0:W]
    for c in a.caixa:
        x0,y0,x1,y1=map(int,c.split(',')); keep|=(xx>=x0)&(xx<=x1)&(yy>=y0)&(yy<=y1)
    m*=keep
if a.engrossar:
    big=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(a.engrossar))).astype(float)/255
    yy=np.arange(H)[:,None]
    m=np.where(yy>=a.engrossar_de_y,np.maximum(m,big*.85),m)
ys,xs=np.where(m>.05)
if not len(ys): raise SystemExit('Nada encontrado: ajuste --canal/--corte')
m=m[max(0,ys.min()-4):ys.max()+5, max(0,xs.min()-4):xs.max()+5]
base,ext=os.path.splitext(a.saida)
for i,hx in enumerate(a.cores.split(',')):
    r,g,b=int(hx[0:2],16),int(hx[2:4],16),int(hx[4:6],16)
    out=np.zeros(m.shape+(4,),dtype='uint8'); out[...,0],out[...,1],out[...,2]=r,g,b; out[...,3]=(m*255).astype('uint8')
    img=Image.fromarray(out); w=a.largura; img=img.resize((w,round(img.height*w/img.width)),Image.LANCZOS)
    img.save(a.saida if i==0 else f'{base}-{hx}{ext}')
print('ok')
