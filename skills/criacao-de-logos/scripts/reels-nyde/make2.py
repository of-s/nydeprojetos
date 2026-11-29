import subprocess, wave
import numpy as np
from PIL import Image, ImageOps
D="/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/r3"
FPS=30; SR=44100; rng=np.random.default_rng(11)
SEQ=[('paperCard',8),('rock',8),('gridLight',7),('gridDark',7),('badge',10),('toteLit',12),('toteLit~',5),('phoneHand',10),('coffee',9),('coffee~',5),('laptop',9),('glass',7),('hands',30),('phoneFull',10),('app',8),('tag',8),('tag~',5),('gradient',7),('rock',22),('end',75)]
cache={}
def img(k):
    if k not in cache:
        base=Image.open(f"{D}/sc/{k.rstrip('~')}.png").convert("RGB")
        cache[k]=ImageOps.invert(base) if k.endswith('~') else base
    return cache[k]
def zoom(im,z):
    w,h=im.size; cw,ch=int(w/z),int(h/z); x,y=(w-cw)//2,(h-ch)//2
    return im.crop((x,y,x+cw,y+ch)).resize((w,h),Image.BILINEAR)
def lp(x,f0,f1):
    out=np.empty_like(x); y=0.; fc=np.geomspace(f0,f1,len(x)); k=1-np.exp(-2*np.pi*fc/SR)
    for i in range(len(x)): y+=k[i]*(x[i]-y); out[i]=y
    return out
def tt(s): return np.arange(int(s*SR))/SR
def whoosh(d,up):
    n=int(d*SR); w=lp(rng.standard_normal(n),600 if up else 8000,8000 if up else 600); return .45*w/np.abs(w).max()*np.sin(np.pi*np.linspace(0,1,n))**1.6
def tick(): t=tt(.025); return .35*np.sin(2*np.pi*2300*t)*np.exp(-t*240)
def glitch(): n=int(.09*SR); return .3*np.sign(np.sin(2*np.pi*90*tt(.09)))*np.exp(-tt(.09)*30)+.15*rng.standard_normal(n)*np.exp(-tt(.09)*40)
def boom(): t=tt(1.6); return .9*np.sin(2*np.pi*(50+35*np.exp(-t*18))*t)*np.exp(-t*2.5)+.25*lp(rng.standard_normal(len(t)),4000,150)*np.exp(-t*7)
def hum(d): t=tt(d); return .12*(np.sin(2*np.pi*220*t)+.5*np.sin(2*np.pi*330*t))*np.minimum(1,t/.15)*np.exp(-t*1.2)
def chime(): t=tt(2.2); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(2.2+i)) for i,f in enumerate([880,1318.5,1760,2637]))*.12
total=sum(n for _,n in SEQ); a=np.zeros(int(total/FPS*SR)+SR)
def put(snd,t,pre=0):
    s=max(0,int(t*SR)-pre); a[s:s+len(snd)]+=snd[:len(a)-s]
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r",str(FPS),"-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-preset","fast",f"{D}/v.mp4"],stdin=subprocess.PIPE)
fr=0
for i,(k,n) in enumerate(SEQ):
    t=fr/FPS
    if k=='end': put(chime(),t)
    elif k.endswith('~'): put(glitch(),t)
    else:
        w=whoosh(min(.2,max(.1,n/FPS*.8)),i%2==0); put(w,t,int(len(w)*.45)); put(tick(),t)
    if k=='hands': put(boom(),t); put(hum(n/FPS),t)
    z0=1.0; z1=1.05 if n>15 else 1.03
    for f in range(n):
        im=img(k); z=z0+(z1-z0)*f/max(1,n-1)
        if k=='end': z=1+.02*(1-f/n)
        p.stdin.write(zoom(im,z).tobytes())
    fr+=n
p.stdin.close(); p.wait()
a=a[:int(total/FPS*SR)]; a=a/np.abs(a).max()*.89
with wave.open(f"{D}/a.wav","wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a*32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"{D}/v.mp4","-i",f"{D}/a.wav","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",f"{D}/nyde-reel-simbolo-v2.mp4"],check=True)
print(round(total/FPS,1),"s")
