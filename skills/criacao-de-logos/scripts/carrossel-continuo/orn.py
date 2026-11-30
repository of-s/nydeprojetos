import numpy as np,cv2,json
def ball(kind,R=200):
    S=4;W=int(R*3.4);H=int(R*3.5);Hs=H*S;Ws=W*S;Rs=R*S
    cx=Ws//2;cy=int(Hs-Rs*1.75)
    yy,xx=np.mgrid[0:Hs,0:Ws].astype(np.float32)
    x=(xx-cx)/Rs;y=(yy-cy)/Rs;r2=x*x+y*y;inside=r2<=1
    z=np.sqrt(np.clip(1-r2,0,1))
    Lv=np.array([-.45,-.65,.62]);Lv/=np.linalg.norm(Lv)
    nd=np.clip(x*Lv[0]+y*Lv[1]+z*Lv[2],0,1);rz=2*nd*z-Lv[2];spec=np.clip(rz,0,1)
    fres=(1-z)**2.5;env=np.clip(.5-.5*y,0,1)
    P={'preto':(0.05,0.20,0.30,30,0.18),'grafite':(0.19,0.30,0.30,26,0.16),'prata':(0.40,0.38,0.60,40,0.15),'branco':(0.86,0.14,0.28,22,0.05)}
    base,dif,sp,ex,fr=P[kind]
    v=base+dif*nd+sp*spec**ex+fr*fres*env-(.10 if kind!='branco' else .06)*(np.clip(y,0,1)**2)
    if kind=='prata': v+=.22*(env-.5)
    v=np.clip(v+np.random.default_rng(1).normal(0,.005,v.shape),0,1)
    col=np.dstack([v*0.985,v*0.99,v])*255;a=inside.astype(np.float32)
    cw,ch=.30*Rs,.22*Rs;top=cy-Rs*0.96-ch
    cap=(np.abs(xx-cx)<=cw/2)&(yy>=top)&(yy<=cy-Rs*0.90)
    cu=(xx-cx)/(cw/2);capv=np.clip(.45+.35*np.cos((cu+.3)*1.6)+.08*np.sin(cu*18),0,1)*.85
    col[cap]=(np.dstack([capv]*3)*255*.92)[cap];a[cap]=1
    rr=np.hypot(xx-cx,yy-(top-.07*Rs));ring=(np.abs(rr-.07*Rs)<.018*Rs);col[ring]=110;a[ring]=1
    col=cv2.resize(col,(W,H),interpolation=cv2.INTER_AREA);a=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA)
    sh=np.zeros((H,W),np.float32);cv2.circle(sh,(int(cx/S+R*.22),int(cy/S+R*.28)),int(R*.98),1,-1);sh=cv2.GaussianBlur(sh,(0,0),R*.22)*.18
    A=np.clip(a+sh*(1-a),0,1);C=(col*a[...,None])/np.maximum(A,1e-4)[...,None]
    return np.dstack([np.clip(C,0,255),A*255]).astype(np.uint8),int(top/S-.14*R),int(cy/S)
meta={}
for k in ['preto','grafite','prata','branco']:
    im,rt,cyy=ball(k);cv2.imwrite(f'orn/{k}.png',im);meta[k]=dict(w=im.shape[1],h=im.shape[0],ring=rt,cy=cyy,R=200)
json.dump(meta,open('orn/meta.json','w'))
