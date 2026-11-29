import cv2,numpy as np
S='../stock2/';L='/home/user/nydeprojetos/nyde/app/dl/'
def png(n):
    d=cv2.imread(L+n,cv2.IMREAD_UNCHANGED);ys,xs=np.where(d[...,3]>0);return d[ys.min():ys.max()+1,xs.min():xs.max()+1]
def canvas(art,W,H,s=.6,cy=.5,cx=.5):
    c=np.zeros((H,W,4),np.uint8);h,w=art.shape[:2];k=min(W*s/w,H*s/h);a=cv2.resize(art,(max(1,int(w*k)),max(1,int(h*k))),interpolation=cv2.INTER_AREA)
    y=int(H*cy-a.shape[0]/2);x=int(W*cx-a.shape[1]/2);c[y:y+a.shape[0],x:x+a.shape[1]]=a;return c
def warp(des,quad,shape):
    h,w=des.shape[:2];M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(quad))
    return cv2.warpPerspective(des,M,(shape[1],shape[0]),flags=cv2.INTER_LANCZOS4,borderValue=(0,0,0,0)).astype(float)/255
def qsize(q):
    q=np.float32(q);return int(np.linalg.norm(q[1]-q[0])),int(np.linalg.norm(q[3]-q[0]))
def blend(p,d,mode,st):
    a=d[...,3:4]*st
    if mode=='ink':
        hi=np.clip(p-cv2.GaussianBlur(p,(0,0),18),0,255)  # keep gloss/texture over the print
        return p*(1-a)+p*d[...,:3]*a+hi*a*.9
    if mode=='scr':
        tex=p-cv2.GaussianBlur(p,(0,0),40)  # light variation of the card
        return p*(1-a)+np.clip(214+3*tex,0,255)*d[...,:3]*a+p*(1-d[...,:3])*a
def cyl(p,art,cx,R,y0,y1,half,mode='ink',st=.9):
    # wrap art around a vertical cylinder centred at cx with radius R, spanning +-half radians
    H,W=p.shape[:2];h=y1-y0;aw=int(2*R*np.sin(half))
    a=canvas(art,1000,int(1000*h/aw),.92)
    mx=np.zeros((H,W),np.float32);my=np.zeros((H,W),np.float32)
    xs=np.arange(W,dtype=np.float32);t=np.clip((xs-cx)/R,-1,1);th=np.arcsin(t)
    u=(th/half+1)/2*(a.shape[1]-1);u[np.abs(th)>half]=-10
    ys=np.arange(H,dtype=np.float32);v=(ys-y0)/h*(a.shape[0]-1)
    mx[:]=u[None,:];my[:]=v[:,None]
    d=cv2.remap(a,mx,my,cv2.INTER_LANCZOS4,borderValue=(0,0,0,0)).astype(float)/255
    shade=np.clip(np.cos(th),0,1)**.35;d[...,3]*=shade[None,:]
    return blend(p,d,mode,st)
def flat(p,art,q,mode='ink',st=.92,s=.6,cy=.5,cx=.5):
    w,h=qsize(q);return blend(p,warp(canvas(art,w*2,h*2,s,cy,cx),q,p.shape),mode,st)
logo=png('nyde-logo-preto.png');logow=png('nyde-logo-branco.png');logog=png('nyde-logo-grafite.png')
mono=png('nyde-monograma-traco-preto.png');monow=png('nyde-monograma-traco-branco.png');selo=png('nyde-selo-circulo-vazado.png')
out={}
def load(k):return cv2.imread(S+'px-'+k+'.jpg').astype(float)
p=load('11075707');out['caneca']=cyl(p,logo,828,268,470,640,.62)
p=load('6312177');p=cyl(p,logo,532,168,520,620,.6);out['canecas-dupla']=cyl(p,mono,965,168,450,690,.45)
p=load('4466420');p=flat(p,logow,[(319,746),(665,741),(690,1295),(344,1312)],'scr',.95,.62)
out['cartoes-pretos']=flat(p,monow,[(718,740),(1043,740),(1068,1275),(742,1292)],'scr',.95,.34)
p=load('6193318');out['caderno-espiral']=flat(p,logo,[(301,730),(1187,725),(1179,1977),(307,1972)],'ink',.9,.46,.5,.53)
p=load('8489953');p=flat(p,mono,[(547,307),(1007,293),(1011,555),(553,566)],'ink',.9,.3,.42)
out['cartoes-pedra']=flat(p,logo,[(651,485),(1112,483),(1113,743),(654,748)],'ink',.92,.55)
p=load('8489955');p=flat(p,logo,[(213,1450),(682,789),(1063,1066),(581,1723)],'ink',.92,.55)
out['cartoes-fundo-preto']=flat(p,mono,[(618,1966),(1071,1331),(1449,1587),(982,2196)],'ink',.9,.32)
p=load('8947692');out['bloco-cortica']=flat(p,logo,[(410,904),(1092,685),(1408,1667),(721,1885)],'ink',.9,.5,.55)
p=load('8947763');out['bloco-flores']=flat(p,mono,[(522,1099),(1201,1098),(1193,2089),(505,2084)],'ink',.9,.26,.5)
p=load('8490370');out['sacola-kraft']=flat(p,logo,[(636,816),(1116,811),(1123,989),(643,994)],'ink',.88,.95)
p=load('9869067');m=np.zeros(p.shape[:2],np.uint8);cv2.circle(m,(1051,936),36,255,-1)
p=cv2.inpaint(p.astype(np.uint8),m,9,cv2.INPAINT_TELEA).astype(float)
out['ecobag']=flat(p,logo,[(658,560),(958,560),(958,694),(658,694)],'ink',.86,.95)
import os;os.makedirs('out',exist_ok=True)
for k,v in out.items(): cv2.imwrite('out/nyde-mockup-px-'+k+'.jpg',np.clip(v,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,92])
print(len(out))
