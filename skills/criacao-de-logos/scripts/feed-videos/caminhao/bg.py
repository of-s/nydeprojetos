import cv2, numpy as np, os, math, subprocess
D=os.path.dirname(os.path.abspath(__file__)); W,H=1080,1350; FPS=30
ph=cv2.imread(f"{D}/road-1563356.jpg").astype(np.float32)
VX,VY=1433,1117; FX,FY=540,754; S0=1350/2000*1.02*1.42
N=len(os.listdir(f"{D}/ov")); CYC=2.6; GROW=1.42
def layer(z):
    s=S0*z; M=np.float32([[s,0,FX-VX*s],[0,s,FY-VY*s]])
    return cv2.warpAffine(ph,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
up=np.clip((FY+30-yy)/(FY+30),0,1)**1.2          # balanço só acima da estrada
side=np.clip(np.abs(xx-FX)/300,0,1)                 # mais nas laterais (árvores)
rng=np.random.default_rng(5)
L=[dict(x=rng.uniform(0,W),y=rng.uniform(-H,H),vx=rng.uniform(-40,40),vy=rng.uniform(60,160),r=rng.uniform(5,13),a=rng.uniform(0,6.3),w=rng.uniform(2,6),c=[(40,80,200),(30,60,170),(50,110,215),(35,50,140)][rng.integers(4)]) for _ in range(34)]
vig=((1-0.55*np.clip(((xx-W/2)**2/(W*.75)**2+(yy-H/2)**2/(H*.75)**2),0,1))[...,None]).astype(np.float32)
fourcc=None
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",f"{D}/a.wav","-c:v","libx264","-pix_fmt","yuv420p","-crf","24","-preset","slow","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",f"{D}/nyde-feed-caminhao.mp4"],stdin=subprocess.PIPE)
for i in range(N):
    t=i/FPS; ov=cv2.imread(f"{D}/ov/{i:04d}.png",cv2.IMREAD_UNCHANGED).astype(np.float32)
    if t<9.2:
        ph_=(t/CYC)%1; w=0.5-0.5*math.cos(math.pi*ph_)    # suave
        A=layer(GROW**ph_); B=layer(GROW**(ph_-1))
        bg=A*(1-w)+B*w
        # vento nas árvores
        dx=(7*np.sin(2*np.pi*.55*t+yy*.012+xx*.004)+4*np.sin(2*np.pi*1.3*t+yy*.03))*up*side
        dy=2.5*np.sin(2*np.pi*.8*t+xx*.01)*up*side
        bg=cv2.remap(bg,xx+dx,yy+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        # folhas voando (vindo em direção à câmera)
        for l in L:
            y=(l['y']+l['vy']*t)%(H+200)-100; x=(l['x']+l['vx']*t+ (l['x']-FX)*0.15*t)%(W+100)-50
            ang=l['a']+l['w']*t; r=l['r']*(0.6+0.8*y/H)
            cv2.ellipse(bg,(int(x),int(y)),(int(r),max(2,int(r*.45*abs(math.cos(ang))+1))),math.degrees(ang),0,360,l['c'],-1,cv2.LINE_AA)
        bg=bg*vig
        # leve tremida
        sh=np.float32([[1,0,1.2*math.sin(t*23)],[0,1,1.0*math.sin(t*29)]]); bg=cv2.warpAffine(bg,sh,(W,H),borderMode=cv2.BORDER_REFLECT)
    else: bg=np.zeros((H,W,3),np.float32)
    if ov.shape[2]==4:
        a=ov[...,3:4]/255.0; out=bg*(1-a)+ov[...,:3]*a
    else: out=ov
    p.stdin.write(np.clip(out,0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print('ok',N)
