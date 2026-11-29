import cv2,numpy as np,subprocess,wave,os
D=os.path.dirname(os.path.abspath(__file__));W,H=1080,1920;FPS=30;SR=44100;rng=np.random.default_rng(9)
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
LAB=[cv2.imread(D+f'/lab{i}.png',cv2.IMREAD_UNCHANGED).astype(np.float32) for i in range(17)]
CTA=cv2.imread(D+'/cta.png',cv2.IMREAD_UNCHANGED).astype(np.float32)
top=cv2.imread(D+'/top.png',cv2.IMREAD_UNCHANGED).astype(np.float32); E0=cv2.imread(D+'/E0.png'); E1=cv2.imread(D+'/E1.png')
# bolinha
R=52; yy,xx=np.mgrid[-R-6:R+7,-R-6:R+7]; rr=np.sqrt(xx**2+yy**2)
DOT=np.zeros(rr.shape+(4,),np.float32); DOT[...,:3]=255; DOT[...,3]=np.clip(R-rr+1,0,1)*150+np.clip(1-abs(rr-R)/2.5,0,1)*90
TAP=8.3; N=int(10.6*FPS)
def frame(i):
    t=i/FPS; bg=seaframe(t); p=pos(min(t,TAP)); zf=1+.08*ease((t-TAP-.1)/.5)
    items=[(abs(k-p),k) for k in range(len(GL)) if abs(k-p)<3.6]
    for d,k in sorted(items,reverse=True):
        dd=k-p; s=max(.38,1-.25*abs(dd))*(zf if abs(dd)<.5 else 1); a=GIR[GL[k]]
        w=max(2,int(a.shape[1]*s)); h=max(2,int(a.shape[0]*s)); g=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
        cx=540+dd*330*(1-.08*abs(dd)); bot=1900-int(420*(1-s)); op=1.0 if abs(dd)<1 else max(.5,1-.22*(abs(dd)-1))
        if t>TAP and abs(dd)>=.5: op*=1-.6*ease((t-TAP)/.5)
        paste(bg,g,int(cx-w/2),bot-h,op)
    # degradê embaixo para o texto
    gr=np.clip((yy0[...,None]-1350)/450,0,1)*.55; bg=bg*(1-gr)+np.array([79,61,11],np.float32)*gr
    ci=int(round(p)); la=LAB[ci]; ac=1.0
    for s,dd_,a,b in DRS:
        if s<=t<s+dd_: ac=.55+.45*abs((pos(t)%1)-.5)*2
    paste(bg,la,0,1560,ac)
    if t>TAP+.4: paste(bg,CTA,0,1740,ease((t-TAP-.4)/.4))
    # bolinha arrastando
    da=0; dx=0; dyc=1810
    for s,d,a,b in DRS:
        if s-.18<=t<=s+d+.12:
            u=ease((t-s)/d); da=ease((t-s+.18)/.18) if t<s else (1-ease((t-s-d)/.12) if t>s+d else 1); dx=820-560*u
    if TAP-.2<=t<TAP+.4: da=ease((t-TAP+.2)/.2) if t<TAP else 1-ease((t-TAP-.15)/.25); dx=540; dyc=1810
    if da>0:
        sc=1-.18*np.sin(min(1,max(0,(t-TAP)/.2))*np.pi) if t>=TAP else 1
        d2=cv2.resize(DOT,None,fx=sc,fy=sc); paste(bg,d2,int(dx-d2.shape[1]/2),int(dyc-d2.shape[0]/2),da)
    ta=ease((i-6)/14); paste(bg,top,0,110,ta)
    return np.clip(bg,0,255).astype(np.uint8)
EN=66; total=N+EN
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-preset","medium",D+"/vn.mp4"],stdin=subprocess.PIPE)
last=None
for i in range(N): last=frame(i); p.stdin.write(last.tobytes())
for j in range(EN):
    e=E1 if (j//6)%2==0 and j>18 else E0; k=ease(j/12)
    p.stdin.write((last*(1-k)+e*k).astype(np.uint8).tobytes() if j<12 else e.tobytes())
p.stdin.close();p.wait()
def lp(x,f0,f1):
    out=np.empty_like(x); y=0.0; fc=np.geomspace(f0,f1,len(x)); a=1-np.exp(-2*np.pi*fc/SR)
    for i in range(len(x)): y+=a[i]*(x[i]-y); out[i]=y
    return out
def whoosh(d,g):
    n=int(d*SR);t=np.linspace(0,1,n);x=lp(rng.standard_normal(n),700,6000);return g*x*np.sin(np.pi*t)**1.6/np.abs(x).max()
def click(g):
    n=int(.04*SR);t=np.arange(n)/SR;return g*np.sin(2*np.pi*1800*t)*np.exp(-t*180)
def ding():
    n=int(1.0*SR);t=np.arange(n)/SR;return .3*sum(np.sin(2*np.pi*f*t)*np.exp(-t*4) for f in (1318.5,1975.5))
def boom():
    n=int(2*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(50+30*np.exp(-t*20))*t)*np.exp(-t*2.4)*.8+sum(np.sin(2*np.pi*f*t)*np.exp(-t*2.8) for f in (1318.5,1975.5,2637))*.05
au=np.zeros(int(total/FPS*SR)+3*SR); n=len(au)
amb=lp(rng.standard_normal(n),500,500); au+=amb/np.abs(amb).max()*.06
for b in np.arange(0,total/FPS,60/96): k=int(b*SR); m=int(.25*SR); seg=np.sin(2*np.pi*55*np.arange(m)/SR)*np.exp(-np.arange(m)/SR*10)*.25; au[k:k+m]+=seg[:len(au)-k]
def add(f,x): k=int(f/FPS*SR); au[k:k+len(x)]+=x[:len(au)-k]
for s,d,a,b in DRS: add(int(s*FPS),whoosh(d+.15,.35))
add(int(TAP*FPS),click(.6)); add(int((TAP+.4)*FPS),ding()); add(N,boom())
au=au[:int(total/FPS*SR)]; au=au/np.abs(au).max()*.88
with wave.open(D+'/an.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((au*32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",D+"/vn.mp4","-i",D+"/an.wav","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",D+"/wmi-reel-vitrine.mp4"],check=True)
print(total,total/FPS)
