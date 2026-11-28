import subprocess, wave, random
import numpy as np
from PIL import Image
D="/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/reel"
FPS=30; SR=44100
ALL=['flank','paper','stone','app','portrait','poster','icons','pattern','grid','card','photo','face','spot','bigmono','patternlight','cardwhite','blueprint','wall','white']
FLASH=['bone','mist','graph','white']
imgs={}
def img(k):
    if k not in imgs: imgs[k]=Image.open(f"{D}/sc/{k}.png").convert("RGB")
    return imgs[k]
def zoom(im,z):
    w,h=im.size; cw,ch=int(w/z),int(h/z); x,y=(w-cw)//2,(h-ch)//2
    return im.crop((x,y,x+cw,y+ch)).resize((w,h),Image.BILINEAR)
rng=np.random.default_rng(7)
def lp_sweep(x,f0,f1):
    out=np.empty_like(x); y=0.0; n=len(x)
    fc=np.geomspace(f0,f1,n); a=1-np.exp(-2*np.pi*fc/SR)
    for i in range(n): y+=a[i]*(x[i]-y); out[i]=y
    return out
def whoosh(dur=.16,up=True,gain=.55):
    n=int(dur*SR); t=np.linspace(0,1,n)
    x=rng.standard_normal(n); x=lp_sweep(x,600,9000) if up else lp_sweep(x,9000,500)
    env=np.sin(np.pi*t)**1.6
    return gain*x*env/ (np.abs(x).max()+1e-9)
def tick(gain=.5):
    n=int(.025*SR); t=np.arange(n)/SR
    return gain*np.sin(2*np.pi*2400*t)*np.exp(-t*260)
def boom():
    n=int(1.6*SR); t=np.arange(n)/SR
    sub=np.sin(2*np.pi*(52+30*np.exp(-t*20))*t)*np.exp(-t*2.6)
    nz=lp_sweep(rng.standard_normal(n),4000,200)*np.exp(-t*6)*.35
    shimmer=sum(np.sin(2*np.pi*f*t)*np.exp(-t*3.5) for f in (1318.5,1975.5,2637))*.05
    return (sub*.9+nz+shimmer)
def riser(dur):
    n=int(dur*SR); t=np.linspace(0,1,n)
    return lp_sweep(rng.standard_normal(n),300,12000)*t**2.2*.35
def build(name, shots, end_frames=66, flash_every=0):
    total=sum(f for _,f in shots)+end_frames
    audio=np.zeros(int(total/FPS*SR)+SR)
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r",str(FPS),"-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-preset","fast",f"{D}/v_{name}.mp4"],stdin=subprocess.PIPE)
    fr=0
    for idx,(k,n) in enumerate(shots):
        s=int(fr/FPS*SR)
        a=whoosh(dur=min(.2,max(.09,n/FPS*.9)),up=idx%2==0,gain=.42)
        t=tick(.3); seg=np.zeros(max(len(a),len(t))); seg[:len(a)]+=a; seg[:len(t)]+=t
        st=max(0,s-int(len(a)*.45)); audio[st:st+len(seg)]+=seg[:len(audio)-st]
        for f in range(n): p.stdin.write(zoom(img(k),1+.03*f/max(1,n)).tobytes())
        fr+=n
    # final
    r=riser(.6); s=int(fr/FPS*SR); audio[max(0,s-len(r)):s]+=r[-(s-max(0,s-len(r))):]
    b=boom(); audio[s:s+len(b)]+=b[:len(audio)-s]
    W=img('wordmark')
    for f in range(end_frames): p.stdin.write(zoom(W,1.06-.06*min(1,f/(1.0*FPS))**.5).tobytes())
    p.stdin.close(); p.wait()
    audio=audio[:int(total/FPS*SR)]; audio=audio/np.abs(audio).max()*.89
    pcm=(audio*32767).astype(np.int16)
    with wave.open(f"{D}/a_{name}.wav","wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"{D}/v_{name}.mp4","-i",f"{D}/a_{name}.wav","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",f"{D}/nyde-reel-{name}.mp4"],check=True)
    print(name, round(total/FPS,1),"s", len(shots),"cortes")
fr=[14,14,12,12,10,10,9,8,8,7,7,6,6,5,5,5,4,4,4,4,3,3,3,3,3,3,3,3,3,3,2,2,2,2,2,2]
def cyc(lst,n): return (lst*10)[:n]
DARK=['spot','poster','stone','icons','pattern','bigmono','blueprint','cardwhite','portrait','face']
LIGHT=['flank','paper','app','grid','patternlight','wall','white','card','bone','mist']
PH=['photo','face','portrait','spot','photo','bigmono','face','poster','portrait','stone','photo','icons']
build("acelera-escuro",list(zip(cyc(DARK,len(fr)),fr)),end_frames=75)
build("acelera-claro",list(zip(cyc(LIGHT,len(fr)),fr)),end_frames=75)
build("acelera-retrato",list(zip(cyc(PH,len(fr)),fr)),end_frames=75)
