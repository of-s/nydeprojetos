import cv2,numpy as np,subprocess,wave,os
D=os.path.dirname(os.path.abspath(__file__)); IMG='/home/user/wmi/img/'
W,H=1080,1920;FPS=30;SR=44100;rng=np.random.default_rng(21)
PH=['p08','p09','p30','p28','p12','p04','p37','p42','p44','p15','p16','p02']
FY={'p28':.2,'p37':.25}
COLS,ROWS,G=3,4,6
cw=(W-G*(COLS-1))//COLS; ch=(H-G*(ROWS-1))//ROWS
cells=[(c*(cw+G),r*(ch+G)) for r in range(ROWS) for c in range(COLS)]
def cover(a,w,h,fy=.3):
    ih,iw=a.shape[:2]; s=max(w/iw,h/ih); r=cv2.resize(a,(int(iw*s)+1,int(ih*s)+1),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    x=(r.shape[1]-w)//2; y=int((r.shape[0]-h)*fy); return r[y:y+h,x:x+w]
SRC={p:cv2.imread(IMG+p+'.webp') for p in PH}
COL=[cover(SRC[p],cw,ch,FY.get(p,.3)).astype(np.float32) for p in PH]
def gray(a): g=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32); g=np.clip(g*1.12-10,0,255); return np.dstack([g,g,g])
GR=[gray(c) for c in COL]
FIN=PH.index('p42')
q=cv2.imread(D+'/q.png',cv2.IMREAD_UNCHANGED).astype(np.float32); al=cv2.imread(D+'/a.png',cv2.IMREAD_UNCHANGED).astype(np.float32); nm=cv2.imread(D+'/n.png',cv2.IMREAD_UNCHANGED).astype(np.float32)
E0=cv2.imread(D+'/E0.png'); E1=cv2.imread(D+'/E1.png')
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
def paste(bg,a,x,y,op=1.0):
    h,w=a.shape[:2]; xa,ya=max(0,x),max(0,y); xb,yb=min(W,x+w),min(H,y+h)
    if xb<=xa or yb<=ya: return
    g=a[ya-y:yb-y,xa-x:xb-x]; m=g[...,3:4]/255*op; bg[ya:yb,xa:xb]=bg[ya:yb,xa:xb]*(1-m)+g[...,:3]*m
# roleta: saltos com intervalo crescendo, terminando no FIN
T0,T1=1.0,7.0; jumps=[]; t=T0; dt=.09
while t<T1: jumps.append(t); t+=dt; dt*=1.085
order=[]; last=-1
for k in range(len(jumps)):
    c=rng.integers(0,len(PH))
    while c==last: c=rng.integers(0,len(PH))
    order.append(int(c)); last=c
order[-1]=FIN
if order[-2]==FIN: order[-2]=(FIN+4)%len(PH)
LAND=jumps[-1]
def active(t):
    if t<T0: return -1
    k=max(i for i,j in enumerate(jumps) if j<=t); return order[k]
ZIN,ZOUT,ALL=LAND+0.9,LAND+3.0,LAND+3.9
N=int((ALL+2.0)*FPS)
def grid(t,act,allc=0.0,dim=0.0):
    bg=np.full((H,W,3),245,np.float32)
    for i,(x,y) in enumerate(cells):
        k=1.0 if i==act else allc
        tile=GR[i]*(1-k)+COL[i]*k
        if dim>0 and i!=act: tile=tile*(1-.55*dim)
        bg[y:y+ch,x:x+cw]=tile
    return bg
FULL=cover(SRC['p42'],W,H,.2).astype(np.float32)
def frame(i):
    t=i/FPS
    if t<ZIN:
        a=active(t); dim=ease((t-LAND-.15)/.4) if t>LAND else 0
        out=grid(t,a,0,dim)
        if t>LAND: # pulso de luz no escolhido
            x,y=cells[FIN]; p=.5+.5*np.sin((t-LAND)*14); cv2.rectangle(out,(x+4,y+4),(x+cw-5,y+ch-5),(255,255,255),max(2,int(8*p*(1-ease((t-LAND)/.9)))+2))
        gr=np.clip(1-(np.arange(H)[:,None,None]/520),0,1)*.6; out=out*(1-gr)
        paste(out,q,0,120,ease(t/.6))
        return out
    if t<ZOUT:
        u=ease((t-ZIN)/.55); x,y=cells[FIN]
        if u<1:
            base=grid(t,FIN,0,1); x0=x*(1-u); y0=y*(1-u); w=cw+(W-cw)*u; h=ch+(H-ch)*u
            im=cv2.resize(FULL if u>.5 else COL[FIN],(int(w),int(h))); base[int(y0):int(y0)+im.shape[0],int(x0):int(x0)+im.shape[1]]=im[:H-int(y0),:W-int(x0)]
            return base
        out=FULL.copy(); gr=np.clip((np.arange(H)[:,None,None]-1250)/600,0,1)*.7; out=out*(1-gr)+np.array([79,61,11],np.float32)*gr
        paste(out,nm,0,1560,ease((t-ZIN-.55)/.4)); return out
    if t<ALL:
        u=ease((t-ZOUT)/.55); g=grid(t,FIN,0,0)
        x,y=cells[FIN]; w=W+(cw-W)*u; h=H+(ch-H)*u; x0=x*u; y0=y*u
        im=cv2.resize(FULL if u<.5 else COL[FIN],(max(2,int(w)),max(2,int(h)))); g[int(y0):int(y0)+im.shape[0],int(x0):int(x0)+im.shape[1]]=im[:H-int(y0),:W-int(x0)]
        return g
    # todas coloridas, uma a uma bem rápido
    k=(t-ALL)/.5; out=np.full((H,W,3),245,np.float32)
    for j,(x,y) in enumerate(cells):
        c=ease(k*len(cells)/3-j/3) if j!=FIN else 1; out[y:y+ch,x:x+cw]=GR[j]*(1-c)+COL[j]*c
    gr=np.clip(1-(np.arange(H)[:,None,None]/520),0,1)*.55; out=out*(1-gr)
    paste(out,al,0,150,ease((t-ALL-.2)/.4)); return out
EN=66; total=N+EN
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-preset","medium",D+"/v.mp4"],stdin=subprocess.PIPE)
last=None
for i in range(N): last=np.clip(frame(i),0,255).astype(np.uint8); p.stdin.write(last.tobytes())
for j in range(EN):
    e=E1 if (j//6)%2==0 and j>18 else E0; k=ease(j/12)
    p.stdin.write((last*(1-k)+e*k).astype(np.uint8).tobytes() if j<12 else e.tobytes())
p.stdin.close();p.wait()
def lp(x,f0,f1):
    out=np.empty_like(x); y=0.0; fc=np.geomspace(f0,f1,len(x)); a=1-np.exp(-2*np.pi*fc/SR)
    for i in range(len(x)): y+=a[i]*(x[i]-y); out[i]=y
    return out
def tick(g,f):
    n=int(.05*SR); t=np.arange(n)/SR; return g*np.sin(2*np.pi*f*t)*np.exp(-t*90)
def whoosh(d,g):
    n=int(d*SR);t=np.linspace(0,1,n);x=lp(rng.standard_normal(n),700,7000);return g*x*np.sin(np.pi*t)**1.6/np.abs(x).max()
def ding():
    n=int(1.2*SR);t=np.arange(n)/SR;return .35*sum(np.sin(2*np.pi*f*t)*np.exp(-t*3.5) for f in (1318.5,1975.5,2637))
def boom():
    n=int(2*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(50+30*np.exp(-t*20))*t)*np.exp(-t*2.4)*.8+sum(np.sin(2*np.pi*f*t)*np.exp(-t*2.8) for f in (1318.5,1975.5,2637))*.05
au=np.zeros(int(total/FPS*SR)+3*SR)
def add(tt,x): k=int(tt*SR); au[k:k+len(x)]+=x[:len(au)-k]
for k,j in enumerate(jumps): add(j,tick(.45,[1046,1318,1568,1760][k%4]))
add(LAND+.05,ding()); add(ZIN,whoosh(.6,.4)); add(ZOUT,whoosh(.6,.35))
for j in range(12): add(ALL+j*.04,tick(.25,2093))
add(N/FPS,boom())
au=au[:int(total/FPS*SR)]; au=au/np.abs(au).max()*.88
with wave.open(D+'/a.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((au*32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",D+"/v.mp4","-i",D+"/a.wav","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",D+"/wmi-reel-roleta.mp4"],check=True)
print(len(jumps),round(LAND,2),total,total/FPS)
