import subprocess, wave, os, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
D=os.path.dirname(os.path.abspath(__file__)); F='/home/user/nydeprojetos/wmi/fotos/'
W,H=1080,1920; FPS=30; SR=44100; rng=np.random.default_rng(11)
def lp(x,f0,f1):
    out=np.empty_like(x); y=0.0; fc=np.geomspace(f0,f1,len(x)); a=1-np.exp(-2*np.pi*fc/SR)
    for i in range(len(x)): y+=a[i]*(x[i]-y); out[i]=y
    return out
def whoosh(dur,up,g):
    n=int(dur*SR); t=np.linspace(0,1,n); x=rng.standard_normal(n); x=lp(x,600,9000) if up else lp(x,9000,500)
    return g*x*np.sin(np.pi*t)**1.6/(np.abs(x).max()+1e-9)
def tick(g,f=2400):
    n=int(.03*SR); t=np.arange(n)/SR; return g*np.sin(2*np.pi*f*t)*np.exp(-t*240)
def kick(g):
    n=int(.35*SR); t=np.arange(n)/SR; return g*np.sin(2*np.pi*(48+90*np.exp(-t*30))*t)*np.exp(-t*9)
def boom():
    n=int(2.2*SR); t=np.arange(n)/SR
    return np.sin(2*np.pi*(50+30*np.exp(-t*20))*t)*np.exp(-t*2.2)*.9+sum(np.sin(2*np.pi*f*t)*np.exp(-t*2.8) for f in (1318.5,1975.5,2637))*.06
def riser(d):
    n=int(d*SR); t=np.linspace(0,1,n); return lp(rng.standard_normal(n),300,12000)*t**2.2*.3

cache={}
def photo(k):
    if k not in cache: cache[k]=cv2.imread(D+'/src/'+k)
    return cache[k]
FX={'r-poster.jpg':.75,'r-tote.jpg':.65}
FY={'sobre-foto.jpg':0,'fr-modelo.jpg':.08,'site-home.png':0,'site-produto.png':0,'painel.png':0,'site-colecao.png':0,'p42.jpg':.15,'wmi-poster-02.jpg':.3,'wmi-poster-12.jpg':.3,'wmi-poster-09.jpg':.3}
def cover(k,w,h,fy=None):
    fy=FY.get(k,.5) if fy is None else fy
    im=photo(k); ih,iw=im.shape[:2]; s=max(w/iw,h/ih); nw,nh=max(w,int(iw*s+.5)),max(h,int(ih*s+.5))
    r=cv2.resize(im,(nw,nh),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    x=int((nw-w)*FX.get(k,.5)); y=int((nh-h)*fy); return r[y:y+h,x:x+w]
def gray(a): g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); g=cv2.convertScaleAbs(g,alpha=1.15,beta=-12); return cv2.cvtColor(g,cv2.COLOR_GRAY2BGR)
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
def eio(t): t=min(1,max(0,t)); return 4*t**3 if t<.5 else 1-(-2*t+2)**3/2
def full(k,z=1.0,fy=None):
    a=cover(k,int(W*z),int(H*z),fy); y=(a.shape[0]-H)//2; x=(a.shape[1]-W)//2; return a[y:y+H,x:x+W].copy()
def mblur(a,n):
    if n<2: return a
    k=np.zeros((1,n),np.float32); k[:]=1/n; return cv2.filter2D(a,-1,k,borderType=cv2.BORDER_REFLECT)
def shift(a,dx):
    M=np.float32([[1,0,dx],[0,1,0]]); return cv2.warpAffine(a,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
def rgba(p):
    im=cv2.imread(p,cv2.IMREAD_UNCHANGED); return im
def over(bg,ov,x,y,alpha=1.0):
    h,w=ov.shape[:2]; x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    o=ov[y0-y:y1-y,x0-x:x1-x]; a=o[...,3:4].astype(np.float32)/255*alpha
    bg[y0:y1,x0:x1]=(bg[y0:y1,x0:x1]*(1-a)+o[...,:3]*a).astype(np.uint8)

# grade 3x3
M,G=30,14; cw=(W-2*M-2*G)//3; ch=int(cw*16/9); top=(H-3*ch-2*G)//2
cells=[(M+c*(cw+G),top+r*(ch+G)) for r in range(3) for c in range(3)]
g0=['r-tote.jpg','site-home.png','r-tag.jpg','sobre-foto.jpg','logo-mar.jpg','r-cards.jpg','r-paper.jpg','site-produto.png','r-poster.jpg']
swaps={50:{2:'painel.png',6:'fr-modelo.jpg'},66:{0:'mono-deep.jpg',8:'pattern.jpg'}}
seq=[('logo-mar.jpg',30),('r-tag.jpg',27),('site-home.png',25),('r-cards.jpg',23),('sobre-foto.jpg',21),('r-tote.jpg',19),('site-produto.png',18),('r-paper.jpg',17),('painel.png',16),('mono-deep.jpg',15),('fr-modelo.jpg',14),('r-poster.jpg',14)]
END='r-tag.jpg'; A_end=84

frames=[]; ev=[]  # eventos de som (frame, tipo)
BGC={}
def grid_frame(f,imgs,colorfrac,popf=None):
    fr=np.zeros((H,W,3),np.uint8)
    if f<46:
        if 'b' not in BGC: BGC['b']=gray(full('sobre-foto.jpg')).astype(np.float32)
        fr=(BGC['b']*(1-ease(f/46))).astype(np.uint8)
    for i,(x,y) in enumerate(cells):
        if popf is not None:
            t=(f-i*4)/6
            if t<=0: continue
            s=.86+.14*ease(t); a=ease(t)
        else: s,a=1,1
        c=cover(imgs[i],cw,ch); g=gray(c); m=min(1,max(0,colorfrac[i])); c=(g*(1-m)+c*m).astype(np.uint8)
        if s<1:
            sw,sh=int(cw*s),int(ch*s); c=cv2.resize(c,(sw,sh)); xx,yy=x+(cw-sw)//2,y+(ch-sh)//2
        else: sw,sh,xx,yy=cw,ch,x,y
        fr[yy:yy+sh,xx:xx+sw]=(fr[yy:yy+sh,xx:xx+sw]*(1-a)+c*a).astype(np.uint8)
    return fr

imgs=list(g0); total=0
# A: entra uma a uma (0-36)
for f in range(36):
    frames.append(('grid',f,list(imgs),[0]*9,True))
for i in range(9): ev.append((i*4,'tick'))
# B: segura em P&B com trocas (36-84)
for f in range(36,84):
    if f in swaps:
        for k,v in swaps[f].items(): imgs[k]=v
        ev.append((f,'swoosh'))
    frames.append(('grid',f,list(imgs),[0]*9,False))
# C: ganha cor célula a célula (84-120)
order=[4,1,3,5,7,0,2,6,8]
for f in range(84,120):
    cf=[0]*9
    for j,i in enumerate(order): cf[i]=ease((f-84-j*3)/8)
    frames.append(('grid',f,list(imgs),cf,False))
for j in range(9): ev.append((84+j*3,'tick2'))
ev.append((100,'riser'))
# D: zoom para a célula do centro (120-146)
for f in range(120,146): frames.append(('zoom',(f-120)/25,list(imgs)))
ev.append((122,'swoosh'))
# E: cortes em tela cheia
f0=146
for i,(k,n) in enumerate(seq):
    for j in range(n): frames.append(('shot',i,j,n))
    if i>0: ev.append((f0,'cut'))
    f0+=n
# F: final
endn=504-f0
for j in range(endn): frames.append(('end',j,endn))
ev.append((f0,'boom'))
total=len(frames); print('frames',total,total/FPS)

logo=rgba(D+'/nyde-logo-branco.png'); lh=int(logo.shape[0]*420/logo.shape[1]); logo=cv2.resize(logo,(420,lh),interpolation=cv2.INTER_AREA)
sub=rgba(D+'/sub.png'); igw=rgba(D+'/ig-w.png'); igc=rgba(D+'/ig-c.png')

def render(fr):
    t=fr[0]
    if t=='grid':
        _,f,im,cf,pop=fr; return grid_frame(f,im,cf,f if pop else None)
    if t=='zoom':
        _,u,im=fr; e=eio(u); cx,cy=cells[4]; z=1+(W/cw-1)*e
        # transformação: célula central vira a tela cheia
        ox=cx+cw/2; oy=cy+ch/2; out=np.zeros((H,W,3),np.uint8)
        for i,(x,y) in enumerate(cells):
            nx=(x-ox)*z+W/2+(W/2-W/2); ny=(y-oy)*z+H/2; nw,nh=int(cw*z+.5),int(ch*z+.5)
            # interpola centro da célula para o centro da tela
            nx=(x-ox)*z+ (ox+(W/2-ox)*e); ny=(y-oy)*z+(oy+(H/2-oy)*e)
            x0,y0=int(nx),int(ny)
            if x0>=W or y0>=H or x0+nw<=0 or y0+nh<=0: continue
            c=cover(im[i],nw,nh); xa,ya=max(0,x0),max(0,y0); xb,yb=min(W,x0+nw),min(H,y0+nh)
            out[ya:yb,xa:xb]=c[ya-y0:yb-y0,xa-x0:xb-x0]
        return mblur(out,int(1+18*np.sin(np.pi*e)))
    if t=='shot':
        _,i,j,n=fr; k=seq[i][0]; z=1.0+.07*(j/n); a=full(k,z)
        if j<4 and i>0: b=4-j; a=shift(mblur(a,10*b+1),-60*b if i%2 else 60*b)
        if j>=n-3 and i<len(seq)-1: b=j-(n-4); a=shift(mblur(a,10*b+1),60*b if i%2 else -60*b)
        return a
    if t=='end':
        _,j,n=fr; a=full(END,1.0+.05*j/n); u=ease(j/16); r=int(1+40*u)|1; a=cv2.GaussianBlur(a,(r,r),0) if r>1 else a; d=1-.62*u; a=(a*d).astype(np.uint8)
        if j<4: a=mblur(a,10*(4-j)+1)
        la=ease((j-6)/12); over(a,logo,(W-logo.shape[1])//2,int(700-20*la),la)
        over(a,sub,(W-sub.shape[1])//2,int(700-20*la)+logo.shape[0]+40,ease((j-10)/12)); ia=ease((j-14)/10); ic=igc if (j//6)%2==0 and j>20 else igw
        over(a,ic,(W-ic.shape[1])//2,1080,ia)
        return a

p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-preset","medium",D+"/v.mp4"],stdin=subprocess.PIPE)
for fr in frames: p.stdin.write(render(fr).tobytes())
p.stdin.close(); p.wait()

audio=np.zeros(int(total/FPS*SR)+3*SR)
def add(f,x):
    s=int(f/FPS*SR); audio[s:s+len(x)]+=x[:len(audio)-s]
for f,k in ev:
    if k=='tick': add(f,tick(.35))
    elif k=='tick2': add(f,tick(.25,3200))
    elif k=='swoosh': add(f,whoosh(.35,True,.4))
    elif k=='riser': add(f,riser(1.4))
    elif k=='cut': add(f-3,whoosh(.18,f%2==0,.45)); add(f,kick(.5)); add(f,tick(.2))
    elif k=='boom': add(f,boom())
# pulso leve de fundo
for b in range(0,146,15): add(b,kick(.18))
audio=audio[:int(total/FPS*SR)]; audio=audio/np.abs(audio).max()*.89
with wave.open(D+'/a.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((audio*32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",D+"/v.mp4","-i",D+"/a.wav","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",D+"/nyde-reel-case-wmi.mp4"],check=True)
print('ok')
