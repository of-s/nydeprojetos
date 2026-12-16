# Mockups com foto real (Pexels) e a logo da WMI aplicada: 3D na parede, pintada na parede, impressa na sacola
import numpy as np
from PIL import Image, ImageFilter, ImageChops
M='/tmp/claude-0/-home-user/59312b4b-6085-5002-8ee4-6ac9e5ab4c19/scratchpad/mock2/'
K='/home/user/nydeprojetos/wmi/marca/kit/wmibeachwear-'
O='/tmp/claude-0/-home-user/59312b4b-6085-5002-8ee4-6ac9e5ab4c19/scratchpad/post2/'
def logo(name,width,rot=0):
    im=Image.open(K+name+'.png').convert('RGBA');im=im.crop(im.getbbox())
    h=int(im.height*width/im.width);im=im.resize((width,h),Image.LANCZOS)
    if rot: im=im.rotate(rot,resample=Image.BICUBIC,expand=True)
    return np.asarray(im.split()[3]).astype(float)/255
def place(a,H,W,cx,cy):
    m=np.zeros((H,W));h,w=a.shape;x0=int(cx-w/2);y0=int(cy-h/2);m[y0:y0+h,x0:x0+w]=a;return m
def shift(m,dx,dy):
    return np.roll(np.roll(m,dy,0),dx,1)
def logo3d(bgfile,name,width,cx,cy,face,side,crop,out,depth=10):
    bg=Image.open(M+bgfile).convert('RGB');B=np.asarray(bg).astype(float);H,W=B.shape[:2]
    a=place(logo(name,width),H,W,cx,cy)
    lum=B.mean(2);ref=np.percentile(lum,97);shade=np.clip(lum/ref,0.35,1.05)
    # sombra projetada na parede
    sh=Image.fromarray((shift(a,18,24)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(12));sh=np.asarray(sh).astype(float)/255
    R=B*(1-0.38*sh[...,None])
    # espessura (laterais mais escuras) e frente
    for i in range(depth,0,-1):
        s=shift(a,i,i);col=np.array(side)*(0.82+0.18*(1-i/depth))
        R=R*(1-s[...,None])+(col*shade[...,None])*s[...,None]
    R=R*(1-a[...,None])+(np.array(face)*shade[...,None]*1.02)*a[...,None]
    im=Image.fromarray(np.clip(R,0,255).astype(np.uint8)).crop(crop).resize((1080,1350),Image.LANCZOS);im.save(O+out,quality=93);return im
def pintado(bgfile,name,width,cx,cy,color,crop,out,op=.92):
    bg=Image.open(M+bgfile).convert('RGB');B=np.asarray(bg).astype(float);H,W=B.shape[:2]
    a=place(logo(name,width),H,W,cx,cy)*op
    lum=B.mean(2);ref=np.percentile(lum,97);shade=np.clip(lum/ref,0.4,1.05)
    R=B*(1-a[...,None])+(np.array(color)*shade[...,None])*a[...,None]
    im=Image.fromarray(np.clip(R,0,255).astype(np.uint8)).crop(crop).resize((1080,1350),Image.LANCZOS);im.save(O+out,quality=93);return im
def impresso(bgfile,items,crop,size,out):
    bg=Image.open(M+bgfile).convert('RGB');B=np.asarray(bg).astype(float);H,W=B.shape[:2];R=B.copy()
    for name,width,rot,cx,cy,color,op in items:
        a=place(logo(name,width,rot),H,W,cx,cy)
        a=np.asarray(Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))).astype(float)/255*op
        ink=np.array(color)/255.0
        R=R*(1-a[...,None])+(R*ink)*a[...,None]   # tinta multiplicada no papel (textura do kraft aparece)
    im=Image.fromarray(np.clip(R,0,255).astype(np.uint8)).crop(crop).resize(size,Image.LANCZOS);im.save(O+out,quality=93);return im
DEEP=(30,75,104);TURQ=(7,145,170);CREAM=(244,238,232)
if __name__=='__main__':
    logo3d('m20435869.jpg','logo-profundo',900,880,900,face=(14,150,174),side=(8,96,114),crop=(0,60,1600,2060),out='mk-parede-3d.jpg',depth=7)
    pintado('m5858235.jpg','monograma-traco-profundo',720,760,360,DEEP,crop=(0,0,1600,2000),out='mk-parede-monograma.jpg')
    impresso('m346748.jpg',[('logo-profundo',300,21,905,760,DEEP,.95),('monograma-profundo',120,-40,590,815,DEEP,.9)],crop=(692,0,1119,1067),size=(540,1350),out='mk-sacola.jpg')
