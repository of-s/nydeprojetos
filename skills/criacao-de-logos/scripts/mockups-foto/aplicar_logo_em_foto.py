import cv2,numpy as np
S='stock/';B='bb/'
def warp(des,quad,shape):
    h,w=des.shape[:2];src=np.float32([[0,0],[w,0],[w,h],[0,h]]);M=cv2.getPerspectiveTransform(src,np.float32(quad))
    return cv2.warpPerspective(des,M,(shape[1],shape[0]),flags=cv2.INTER_LANCZOS4,borderValue=(0,0,0,0))
def load(n):
    d=cv2.imread(B+'ds-'+n+'.png',cv2.IMREAD_UNCHANGED)
    if d.shape[2]==3:d=np.dstack([d,np.full(d.shape[:2],255,np.uint8)])
    return d
def surfmask(quad,shape,shrink=2):
    m=np.zeros(shape[:2],np.uint8);cv2.fillConvexPoly(m,np.int32(quad),255);m=cv2.erode(m,np.ones((3,3),np.uint8),iterations=shrink);return cv2.GaussianBlur(m,(5,5),0)/255.
def ink(photo,n,quad,strength=.92):
    d=warp(load(n),quad,photo.shape).astype(float)/255;a=d[...,3:4]*strength
    return photo*(1-a)+photo*d[...,:3]*a
def replace(photo,n,quad):
    d=warp(load(n),quad,photo.shape).astype(float)/255;m=surfmask(quad,photo.shape)[...,None]
    g=cv2.cvtColor(photo.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(float);ref=np.percentile(g[m[...,0]>.5],97)
    sh=np.clip(g/ref,0,1.08)[...,None]
    return photo*(1-m)+d[...,:3]*255*sh*m
jobs={
 'tag':('px-11485130.jpg',[('ink','tag',[(885,144),(1149,424),(544,979),(280,699)])]),
 'tote':('qx-6787035.jpg',[('ink','tote',[(824,317),(1117,336),(1133,811),(746,784)])]),
 'cards':('px-8947637.jpg',[('rep','card1',[(271,977),(763,936),(816,1697),(331,1735)]),('ink','card2',[(751,703),(1200,566),(1452,1253),(1006,1399)])]),
 'paper':('qx-4464438.jpg',[('ink','paper',[(420,667),(1200,662),(1212,1769),(427,1764)])]),
 'poster':('qx-6373755.jpg',[('rep','poster',[(915,227),(1288,224),(1286,742),(915,741)])]),
}
for k,(f,ops) in jobs.items():
    p=cv2.imread(S+f).astype(float)
    for op,n,q in ops: p=ink(p,n,q) if op=='ink' else replace(p,n,q)
    cv2.imwrite(B+'r-'+k+'.jpg',np.clip(p,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,93])
print('ok')
