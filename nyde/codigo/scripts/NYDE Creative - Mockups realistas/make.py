import subprocess, wave
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance
S="/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad"; D=f"{S}/r4"
W,H=1080,1920; FPS=30; SR=44100
P=Image.open(f"{S}/mk2/b-000.png").convert("RGB")
boxes={"outdoor":(0,0,1590,690),"fachada":(1600,0,3072,690),"tv":(0,700,1040,1330),"jornal":(1054,700,2070,1330),"revista":(2080,700,3072,1330),
       "metro":(0,1344,794,2048),"site":(804,1344,1594,2048),"app":(1606,1344,2286,2048),"recepcao":(2296,1344,3072,2048)}
def mid(b,maxr=1.2):
    x0,y0,x1,y1=b; w,h=x1-x0,y1-y0
    if w/h>maxr: nw=int(h*maxr); x0=x0+(w-nw)//2; x1=x0+nw
    return (x0,y0,x1,y1)
imgs={k:P.crop(mid(b,{"outdoor":2.4,"fachada":2.2}.get(k,1.2))) for k,b in boxes.items()}
for i,k in enumerate(["papel","caneca","moletom","notebook","celular","ecobag","cartao","garrafa","bone"],1):
    imgs[k]=Image.open(f"{S}/mk2/a-{i:03d}.png").convert("RGB")
lab={k:Image.open(f"{D}/lab/{k}.png").convert("RGBA") for k in list(imgs)+["handle","t1","t2"]}
def cover(im,w,h):
    r=max(w/im.width,h/im.height); im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x=(im.width-w)//2; y=(im.height-h)//2; return im.crop((x,y,x+w,y+h))
def fit(im,mw,mh):
    r=min(mw/im.width,mh/im.height); return im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.4,60,2))
def rounded(im,rad):
    m=Image.new("L",im.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.width-1,im.height-1),rad,fill=255); return m
pre={}
for k,im in imgs.items():
    bg=ImageEnhance.Brightness(cover(im,W,H).filter(ImageFilter.GaussianBlur(45))).enhance(.42)
    card=fit(im,960,1180); pre[k]=(bg,card,rounded(card,26))
def frame(k,z):
    bg,card,mask=pre[k]; f=bg.copy()
    cw,ch=int(card.width*z),int(card.height*z); c=card.resize((cw,ch),Image.BILINEAR); m=mask.resize((cw,ch),Image.BILINEAR)
    x=(W-cw)//2; y=(H-ch)//2-40
    sh=Image.new("L",(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((x+10,y+30,x+cw+10,y+ch+30),30,fill=150); sh=sh.filter(ImageFilter.GaussianBlur(30))
    f.paste((0,0,0),(0,0),sh); f.paste(c,(x,y),m)
    L=lab[k]; f.paste(L,((W-L.width)//2,y+ch+40),L); h=lab["handle"]; f.paste(h,((W-h.width)//2,1700),h)
    return f
ORDER=["outdoor","fachada","celular","caneca","tv","moletom","app","notebook","jornal","ecobag","revista","cartao","metro","garrafa","site","bone","recepcao","papel"]
FR=[16,15,14,13,12,11,10,9,8,8,7,7,6,6,5,5,5,5]
# som
rng=np.random.default_rng(3)
def lp(x,f0,f1):
    out=np.empty_like(x); y=0.; fc=np.geomspace(f0,f1,len(x)); k=1-np.exp(-2*np.pi*fc/SR)
    for i in range(len(x)): y+=k[i]*(x[i]-y); out[i]=y
    return out
def tt(s): return np.arange(int(s*SR))/SR
def whoosh(d,up): n=int(d*SR); w=lp(rng.standard_normal(n),600 if up else 8000,8000 if up else 600); return .45*w/np.abs(w).max()*np.sin(np.pi*np.linspace(0,1,n))**1.6
def tick(): t=tt(.025); return .35*np.sin(2*np.pi*2300*t)*np.exp(-t*240)
def boom(): t=tt(1.6); return .9*np.sin(2*np.pi*(50+35*np.exp(-t*18))*t)*np.exp(-t*2.5)+.25*lp(rng.standard_normal(len(t)),4000,150)*np.exp(-t*7)
def riser(d): n=int(d*SR); r=np.linspace(0,1,n); return lp(rng.standard_normal(n),300,12000)*r**2.2*.35
def chime(): t=tt(2.2); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(2.2+i)) for i,f in enumerate([880,1318.5,1760,2637]))*.12
INTRO=30; END=75
total=INTRO+sum(FR)+END; a=np.zeros(int(total/FPS*SR)+SR)
def put(s,t,pre=0): st=max(0,int(t*SR)-pre); a[st:st+len(s)]+=s[:len(a)-st]
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-preset","fast",f"{D}/v.mp4"],stdin=subprocess.PIPE)
# abertura
base=Image.new("RGB",(W,H),(20,20,21))
for f in range(INTRO):
    im=base.copy(); u=min(1,f/12); 
    for key,y in (("t1",780),("t2",880)):
        L=lab[key].copy(); L.putalpha(L.split()[3].point(lambda v:int(v*u))); im.paste(L,((W-L.width)//2,y+int((1-u)*20)),L)
    p.stdin.write(im.tobytes())
put(chime()*.6,0)
fr=INTRO
for i,(k,n) in enumerate(zip(ORDER,FR)):
    t=fr/FPS; w=whoosh(min(.2,max(.09,n/FPS*.85)),i%2==0); put(w,t,int(len(w)*.45)); put(tick(),t)
    for f in range(n): p.stdin.write(frame(k,1+.035*f/max(1,n-1)).tobytes())
    fr+=n
t=fr/FPS; r=riser(.6); put(r,t,len(r)); put(boom(),t)
endimg=Image.open(f"{S}/reel/sc/wordmark.png").convert("RGB")
for f in range(END):
    z=1.06-.06*min(1,f/30)**.5; cw,ch=int(W/z),int(H/z); x,y=(W-cw)//2,(H-ch)//2
    p.stdin.write(endimg.crop((x,y,x+cw,y+ch)).resize((W,H),Image.BILINEAR).tobytes())
p.stdin.close(); p.wait()
a=a[:int(total/FPS*SR)]; a=a/np.abs(a).max()*.89
with wave.open(f"{D}/a.wav","wb") as wv: wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((a*32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"{D}/v.mp4","-i",f"{D}/a.wav","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",f"{D}/nyde-reel-mockups.mp4"],check=True)
print(round(total/FPS,1),"s")
