import cv2,numpy as np,glob,subprocess,wave,os
D=os.path.dirname(os.path.abspath(__file__));W,H=1080,1920;FPS=30;SR=44100;rng=np.random.default_rng(3)
fr=sorted(glob.glob(D+'/fr/*.jpg')); N=len(fr)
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
CX,CY=540,1130
def comp(i):
    t=i/FPS; bg=seaframe(t)
    img,al=phone(i); rot=1.6*np.sin(t*.8); dy=10*np.sin(t*1.1); dx=4*np.sin(t*.7)
    # sombra
    sh=SHD; M=cv2.getRotationMatrix2D((sh.shape[1]/2,sh.shape[0]/2),rot,1.0); M[0,2]+=CX-sh.shape[1]/2+dx+18; M[1,2]+=CY-sh.shape[0]/2+dy+34
    s=cv2.warpAffine(sh,M,(W,H))[...,None]*.45; bg=bg*(1-s)
    M=cv2.getRotationMatrix2D((PW/2,PH/2),rot,1.0); M[0,2]+=CX-PW/2+dx; M[1,2]+=CY-PH/2+dy
    p=cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR); a=cv2.warpAffine(al,M,(W,H))[...,None]
    out=bg*(1-a)+p*a
    ta=top[...,3:4].astype(np.float32)/255*ease((i-6)/14); y=110
    out[y:y+top.shape[0]]=out[y:y+top.shape[0]]*(1-ta)+top[...,:3]*ta
    return np.clip(out,0,255).astype(np.uint8)
EN=66; total=N+EN
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-preset","medium",D+"/vp.mp4"],stdin=subprocess.PIPE)
last=None
for i in range(N): last=comp(i); p.stdin.write(last.tobytes())
for j in range(EN):
    e=E1 if (j//6)%2==0 and j>18 else E0; k=ease(j/12)
    p.stdin.write((last*(1-k)+e*k).astype(np.uint8).tobytes() if j<12 else e.tobytes())
p.stdin.close();p.wait()
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",D+"/vp.mp4","-i",D+"/a.wav","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",D+"/wmi-reel-arraste.mp4"],check=True)
print(total,total/FPS)
