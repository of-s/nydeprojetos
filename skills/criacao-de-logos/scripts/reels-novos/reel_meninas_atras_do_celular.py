import cv2,numpy as np,glob,subprocess,wave,os
D=os.path.dirname(os.path.abspath(__file__));W,H=1080,1920;FPS=30;SR=44100;rng=np.random.default_rng(3)
fr=sorted(glob.glob(D+'/fr2/*.jpg')); N=len(fr)
# fundo: praia em movimento
SEA0=cv2.resize(cv2.imread(D+'/sea-15671947.jpg'),(1440,1920),interpolation=cv2.INTER_AREA)[:,180:1260].astype(np.float32)
HZ=560; yy0,xx0=np.mgrid[0:H,0:W].astype(np.float32); vg=np.linspace(0,1,H)[:,None,None]
SKY=np.concatenate([SEA0[:HZ+20],cv2.flip(SEA0[:HZ+20],1),SEA0[:HZ+20]],1)
def seaframe(t):
    mx=xx0.copy(); my=yy0.copy(); w=np.clip((yy0-HZ)/(H-HZ),0,1)
    mx+=(2+5*w)*np.sin(yy0/14.0+t*2.6)*(yy0>HZ); my+=(1.5+4*w)*np.sin(xx0/38.0+t*1.9+yy0/60)*(yy0>HZ)
    fb=np.exp(-((yy0-1330)/120)**2); my+=14*np.sin(t*1.3)*fb
    out=cv2.remap(SEA0,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    off=int(t*22)%(W*2); sky=SKY[:,off:off+W]; bl=np.clip((HZ+20-yy0[:HZ+20])/20,0,1)[...,None]
    out[:HZ+20]=sky*bl+out[:HZ+20]*(1-bl); out=cv2.GaussianBlur(out,(0,0),4)
    return out*(1-.18*(1-vg))
GL=["p08","p17","p09","p02","p23","p07","p12","p16","p34","p24","p26","p19","p15","p28","p37","p44","p42"]
DRS=[[1.0,.7,0,1],[1.9,.65,1,2],[2.7,.6,2,3],[3.4,.75,3,5],[4.25,.75,5,7],[5.1,.8,7,10],[6.0,.85,10,13],[6.95,.8,13,16]]
def eo(t): t=max(0,min(1,t)); return 1-(1-t)**3
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
def pos(t):
    p=0
    for s,d,a,b in DRS:
        if t>=s+d: p=b; continue
        if t>=s: p=a+(b-a)*eo((t-s)/d)
        break
    return p
GIR={}
for g in GL:
    a=cv2.imread(D+'/'+g+'.png',cv2.IMREAD_UNCHANGED); hh=1500; ww=int(a.shape[1]*hh/a.shape[0]); a=cv2.resize(a,(ww,hh),interpolation=cv2.INTER_AREA).astype(np.float32)
    f=np.ones(hh,np.float32); f[int(hh*.74):]=np.linspace(1,0,hh-int(hh*.74)); a[...,3]*=f[:,None]; GIR[g]=a
def paste(bg,a,x1,y1,op=1.0):
    h,w=a.shape[:2]; xa,ya=max(0,x1),max(0,y1); xb,yb=min(W,x1+w),min(H,y1+h)
    if xb<=xa or yb<=ya: return
    g=a[ya-y1:yb-y1,xa-x1:xb-x1]; al=g[...,3:4]/255*op; bg[ya:yb,xa:xb]=bg[ya:yb,xa:xb]*(1-al)+g[...,:3]*al

def girlsbg(t):
    bg=seaframe(t); p=pos(min(t,8.3))
    items=[(abs(k-p),k) for k in range(len(GL)) if abs(k-p)<3.6]
    for d,k in sorted(items,reverse=True):
        dd=k-p; s=max(.38,1-.25*abs(dd)); a=GIR[GL[k]]
        w=max(2,int(a.shape[1]*s)); hh=max(2,int(a.shape[0]*s)); gg=cv2.resize(a,(w,hh),interpolation=cv2.INTER_AREA)
        cx=540+dd*330*(1-.08*abs(dd)); bot=1900-int(420*(1-s)); op=1.0 if abs(dd)<1 else max(.5,1-.22*(abs(dd)-1))
        paste(bg,gg,int(cx-w/2),bot-hh,op)
    return bg
# celular desenhado (sem mão)
SW,SH=600,1298; BZ=20; PW,PH=SW+2*BZ,SH+2*BZ; RS,RP=62,80; SS=3
def rr(w,h,r,s=SS):
    m=np.zeros((h*s,w*s),np.uint8); cv2.rectangle(m,(r*s,0),((w-r)*s,h*s),255,-1); cv2.rectangle(m,(0,r*s),(w*s,(h-r)*s),255,-1)
    for cx,cy in [(r,r),(w-r,r),(r,h-r),(w-r,h-r)]: cv2.circle(m,(cx*s,cy*s),r*s,255,-1,cv2.LINE_AA)
    return cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
MP=rr(PW,PH,RP); MS=rr(SW,SH,RS)
body=np.zeros((PH,PW,3),np.float32); body[:]=(20,18,17)
edge=MP-cv2.erode((MP*255).astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32)/255
body+=edge[...,None]*np.array([140,140,150],np.float32)  # aro metálico
isl=rr(150,40,20)
def phone(i):
    sc=cv2.resize(cv2.imread(fr[min(i,N-1)]),(SW,SH),interpolation=cv2.INTER_AREA).astype(np.float32)
    img=body.copy(); a=MS[...,None]; img[BZ:BZ+SH,BZ:BZ+SW]=img[BZ:BZ+SH,BZ:BZ+SW]*(1-a)+sc*a
    # reflexo leve
    yy,xx=np.mgrid[0:PH,0:PW]; gl=np.clip(1-((xx-60)+(yy-120)*.55)/700,0,1)*.08
    img=img*(1-gl[...,None])+255*gl[...,None]
    ix,iy=(PW-150)//2,BZ+18; ia=isl[...,None]; img[iy:iy+40,ix:ix+150]=img[iy:iy+40,ix:ix+150]*(1-ia)
    return img,MP
SHD=cv2.GaussianBlur(np.pad(MP,60),(0,0),28)
top=cv2.imread(D+'/top.png',cv2.IMREAD_UNCHANGED); E0=cv2.imread(D+'/E0.png'); E1=cv2.imread(D+'/E1.png')
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
CX,CY=540,1290
PS=.76
def comp(i):
    t=i/FPS; bg=girlsbg(t)
    img,al=phone(i); rot=1.6*np.sin(t*.8); dy=10*np.sin(t*1.1); dx=4*np.sin(t*.7)
    # sombra
    sh=SHD; M=cv2.getRotationMatrix2D((sh.shape[1]/2,sh.shape[0]/2),rot,PS); M[0,2]+=CX-sh.shape[1]/2+dx+18; M[1,2]+=CY-sh.shape[0]/2+dy+34
    s=cv2.warpAffine(sh,M,(W,H))[...,None]*.45; bg=bg*(1-s)
    M=cv2.getRotationMatrix2D((PW/2,PH/2),rot,PS); M[0,2]+=CX-PW/2+dx; M[1,2]+=CY-PH/2+dy
    p=cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR); a=cv2.warpAffine(al,M,(W,H))[...,None]
    out=bg*(1-a)+p*a
    ta=top[...,3:4].astype(np.float32)/255*ease((i-6)/14); y=110
    out[y:y+top.shape[0]]=out[y:y+top.shape[0]]*(1-ta)+top[...,:3]*ta
    return np.clip(out,0,255).astype(np.uint8)
EN=66; total=N+EN
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-preset","medium",D+"/vp2.mp4"],stdin=subprocess.PIPE)
last=None
for i in range(N): last=comp(i); p.stdin.write(last.tobytes())
for j in range(EN):
    e=E1 if (j//6)%2==0 and j>18 else E0; k=ease(j/12)
    p.stdin.write((last*(1-k)+e*k).astype(np.uint8).tobytes() if j<12 else e.tobytes())
p.stdin.close();p.wait()
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",D+"/vp2.mp4","-i",D+"/a2.wav","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",D+"/wmi-reel-arraste-mao.mp4"],check=True)
print(total,total/FPS)
