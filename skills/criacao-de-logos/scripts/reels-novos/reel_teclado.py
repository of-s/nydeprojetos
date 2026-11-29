import subprocess, wave, os, json
import numpy as np, cv2
D=os.path.dirname(os.path.abspath(__file__)); IMG='/home/user/wmi/img/'
W,H=1080,1920; FPS=30; SR=44100; rng=np.random.default_rng(5)
P=json.load(open(D+'/prods.json'))
CROP={'p08':(.45,.62,.55),'p09':(.5,.55,.6),'p30':(.55,.55,.55),'p28':(.5,.42,.35),'p12':(.5,.55,.6),'p04':(.5,.52,.6),'p35':(.5,.42,.7),'p42':(.5,.55,.6),'p44':(.45,.5,.55),'p15':(.5,.55,.55)}
FXY={'p08':(.45,.5),'p35':(.5,.5)}
def lp(x,f0,f1):
    out=np.empty_like(x); y=0.0; fc=np.geomspace(f0,f1,len(x)); a=1-np.exp(-2*np.pi*fc/SR)
    for i in range(len(x)): y+=a[i]*(x[i]-y); out[i]=y
    return out
def whoosh(dur,up,g):
    n=int(dur*SR); t=np.linspace(0,1,n); x=rng.standard_normal(n); x=lp(x,600,9000) if up else lp(x,9000,500)
    return g*x*np.sin(np.pi*t)**1.6/(np.abs(x).max()+1e-9)
def dtmf(d,g=.35,dur=.13):
    R={'1':697,'2':697,'3':697,'4':770,'5':770,'6':770,'7':852,'8':852,'9':852,'0':941}; C={'1':1209,'4':1209,'7':1209,'2':1336,'5':1336,'8':1336,'0':1336,'3':1477,'6':1477,'9':1477}
    n=int(dur*SR); t=np.arange(n)/SR; env=np.minimum(1,np.minimum(t/.005,(dur-t)/.02))
    return g*env*(np.sin(2*np.pi*R[d]*t)+np.sin(2*np.pi*C[d]*t))/2
def kick(g):
    n=int(.35*SR); t=np.arange(n)/SR; return g*np.sin(2*np.pi*(48+90*np.exp(-t*30))*t)*np.exp(-t*9)
def tick(g,f=2600):
    n=int(.03*SR); t=np.arange(n)/SR; return g*np.sin(2*np.pi*f*t)*np.exp(-t*240)
def boom():
    n=int(2.2*SR); t=np.arange(n)/SR
    return np.sin(2*np.pi*(50+30*np.exp(-t*20))*t)*np.exp(-t*2.2)*.9+sum(np.sin(2*np.pi*f*t)*np.exp(-t*2.8) for f in (1318.5,1975.5,2637))*.06
def ring():
    n=int(.5*SR); t=np.arange(n)/SR; return .25*(np.sin(2*np.pi*440*t)+np.sin(2*np.pi*480*t))*np.minimum(1,t/.02)*np.exp(-t*3)
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
def eob(t):
    t=min(1,max(0,t)); c=1.7; return 1+(c+1)*(t-1)**3+c*(t-1)**2

im={p:cv2.imread(IMG+p+'.webp') for p,_,_ in P}
def full(p,z=1.0):
    a=im[p]; ih,iw=a.shape[:2]; s=max(W/iw,H/ih)*z; nw,nh=int(iw*s+.5),int(ih*s+.5)
    r=cv2.resize(a,(nw,nh),interpolation=cv2.INTER_CUBIC); fx,fy=FXY.get(p,(.5,.35))
    x=int((nw-W)*fx); y=int((nh-H)*fy); return r[y:y+H,x:x+W].copy()
def circ(p,d):
    a=im[p]; ih,iw=a.shape[:2]; cx,cy,fr=CROP[p]; s=int(iw*fr); x=int(iw*cx-s/2); y=int(ih*cy-s/2)
    x=max(0,min(iw-s,x)); y=max(0,min(ih-s,y)); c=cv2.resize(a[y:y+s,x:x+s],(d,d),interpolation=cv2.INTER_AREA)
    m=np.zeros((d*4,d*4),np.uint8); cv2.circle(m,(d*2,d*2),d*2-2,255,-1,cv2.LINE_AA); m=cv2.resize(m,(d,d),interpolation=cv2.INTER_AREA)
    return c,m.astype(np.float32)/255
def rgba(p): return cv2.imread(p,cv2.IMREAD_UNCHANGED)
def over(bg,ov,a=1.0):
    al=ov[...,3:4].astype(np.float32)/255*a; return (bg*(1-al)+ov[...,:3]*al).astype(np.uint8)
kp=cv2.imread(D+'/kp.png'); L=[rgba(D+f'/L{i}.png') for i in range(10)]; E0=cv2.imread(D+'/E0.png'); E1=cv2.imread(D+'/E1.png')
xs=[270,540,810]; ys=[600,870,1140,1410]
order=[(0,'1'),(1,'2'),(2,'3'),(3,'4'),(4,'5'),(5,'6'),(6,'7'),(7,'8'),(8,'9'),(10,'0')]
keypos=[(xs[k%3],ys[k//3]) for k,_ in order]
cache_c={}
def keypad(f):
    fr=kp.copy()
    for i,(cx,cy) in enumerate(keypos):
        t=(f-6-i*7)/7
        if t<=0: continue
        s=eob(t); d=int(230*min(1.08,s)); d=max(4,d)
        key=(i,d)
        if key not in cache_c: cache_c[key]=circ(P[i][0],d)
        c,m=cache_c[key]; x0,y0=cx-d//2,cy-d//2; a=min(1,t*1.6)
        reg=fr[y0:y0+d,x0:x0+d]; mm=(m*a)[...,None]; fr[y0:y0+d,x0:x0+d]=(reg*(1-mm)+c*mm).astype(np.uint8)
    return fr
def zoomblur(a,cx,cy,z,n=6,spread=.12):
    acc=np.zeros_like(a,np.float32)
    for k in range(n):
        zz=z*(1+spread*k/n); M=cv2.getRotationMatrix2D((cx,cy),0,zz); acc+=cv2.warpAffine(a,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
    return (acc/n).astype(np.uint8)

frames=[]; ev=[]
KP=96
for f in range(KP): frames.append(('kp',f))
for i,(_,d) in enumerate(order): ev.append((6+i*7,'dtmf',d))
ev.append((84,'ring'))
TR=12
for j in range(TR): frames.append(('tr',j))
ev.append((KP,'whoosh'))
SH=24
for i in range(10):
    for j in range(SH): frames.append(('sh',i,j))
    ev.append((KP+TR+i*SH,'cut'))
EN=84
for j in range(EN): frames.append(('end',j))
ev.append((KP+TR+10*SH,'boom'))
total=len(frames); print(total,total/FPS)

def render(fr):
    t=fr[0]
    if t=='kp':
        f=fr[1]; a=keypad(f)
        if 84<=f<92:  # aperta o botão de ligar
            s=1-.08*np.sin(np.pi*(f-84)/8); M=cv2.getRotationMatrix2D((540,1680),0,1);
        return a
    if t=='tr':
        j=fr[1]; u=ease(j/(TR-1)); base=keypad(KP)
        z=1+6*u**2; a=zoomblur(base,540,1680,z,8,.25*u+.02)
        b=full(P[0][0],1.0); b=zoomblur(b,540,960,1+.4*(1-u),6,.2*(1-u)) if u<1 else b
        k=ease((j-4)/7); return (a*(1-k)+b*k).astype(np.uint8)
    if t=='sh':
        _,i,j=fr; a=full(P[i][0],1.0+.06*j/SH)
        if j<2 and i>0: a=cv2.addWeighted(a,.6,np.full_like(a,255),.4,0) if j==0 else a
        return over(a,L[i],min(1,(j+2)/5))
    if t=='end':
        j=fr[1]; base=E1 if (j//6)%2==0 and j>18 else E0
        if j<10:
            last=over(full(P[-1][0],1.06),L[-1]); k=ease(j/9); return (zoomblur(last,540,960,1+.3*k,6,.2*k)*(1-k)+base*k).astype(np.uint8)
        return base

p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-preset","medium",D+"/v.mp4"],stdin=subprocess.PIPE)
for fr in frames: p.stdin.write(render(fr).tobytes())
p.stdin.close(); p.wait()
audio=np.zeros(int(total/FPS*SR)+3*SR)
def add(f,x):
    s=int(f/FPS*SR); audio[s:s+len(x)]+=x[:len(audio)-s]
for e in ev:
    f,k=e[0],e[1]
    if k=='dtmf': add(f,dtmf(e[2]))
    elif k=='ring': add(f,ring())
    elif k=='whoosh': add(f,whoosh(.45,True,.5))
    elif k=='cut': add(f-3,whoosh(.16,f%2==0,.4)); add(f,kick(.5)); add(f,tick(.18))
    elif k=='boom': add(f,boom())
audio=audio[:int(total/FPS*SR)]; audio=audio/np.abs(audio).max()*.89
with wave.open(D+'/a.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((audio*32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",D+"/v.mp4","-i",D+"/a.wav","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",D+"/wmi-reel-teclado.mp4"],check=True)
print('ok')
