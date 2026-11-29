import subprocess, wave, random, glob, os
import numpy as np
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); OUT='/home/user/nydeprojetos/wmi/reels'
FPS=30; SR=44100; rng=np.random.default_rng(7)
cache={}
def img(k):
    if k not in cache: cache[k]=Image.open(f"{D}/sc/{k}").convert("RGB")
    return cache[k]
def zoom(im,z):
    w,h=im.size; cw,ch=int(w/z),int(h/z); x,y=(w-cw)//2,(h-ch)//2
    return im.crop((x,y,x+cw,y+ch)).resize((w,h),Image.BILINEAR)
def lp(x,f0,f1):
    out=np.empty_like(x); y=0.0; fc=np.geomspace(f0,f1,len(x)); a=1-np.exp(-2*np.pi*fc/SR)
    for i in range(len(x)): y+=a[i]*(x[i]-y); out[i]=y
    return out
def whoosh(dur,up,g):
    n=int(dur*SR); t=np.linspace(0,1,n); x=rng.standard_normal(n); x=lp(x,600,9000) if up else lp(x,9000,500)
    return g*x*np.sin(np.pi*t)**1.6/(np.abs(x).max()+1e-9)
def tick(g):
    n=int(.025*SR); t=np.arange(n)/SR; return g*np.sin(2*np.pi*2400*t)*np.exp(-t*260)
def boom():
    n=int(1.6*SR); t=np.arange(n)/SR
    return np.sin(2*np.pi*(52+30*np.exp(-t*20))*t)*np.exp(-t*2.6)*.9+lp(rng.standard_normal(n),4000,200)*np.exp(-t*6)*.35+sum(np.sin(2*np.pi*f*t)*np.exp(-t*3.5) for f in (1318.5,1975.5,2637))*.05
def riser(d):
    n=int(d*SR); t=np.linspace(0,1,n); return lp(rng.standard_normal(n),300,12000)*t**2.2*.35
def waves(sec):
    n=int(sec*SR); t=np.arange(n)/SR; x=lp(rng.standard_normal(n),900,900)
    env=.55+.45*np.sin(2*np.pi*t/4.2-1.2)**2; return x*env/np.abs(x).max()*.5
def enc(name,frames_iter,total,audio):
    v=f"{D}/v_{name}.mp4"
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r",str(FPS),"-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-preset","fast",v],stdin=subprocess.PIPE)
    for fr in frames_iter: p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    audio=audio[:int(total/FPS*SR)]; audio=audio/np.abs(audio).max()*.89
    with wave.open(f"{D}/a_{name}.wav","wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((audio*32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",v,"-i",f"{D}/a_{name}.wav","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",f"{OUT}/wmi-reel-{name}.mp4"],check=True)
    print(name,round(total/FPS,1),"s")
def acelera(name,seq,fr,end='end.png',endf=75):
    shots=list(zip(seq,fr)); total=sum(fr)+endf; audio=np.zeros(int(total/FPS*SR)+SR)
    f0=0
    for i,(k,n) in enumerate(shots):
        s=int(f0/FPS*SR); a=whoosh(min(.2,max(.09,n/FPS*.9)),i%2==0,.42); t=tick(.3)
        seg=np.zeros(max(len(a),len(t))); seg[:len(a)]+=a; seg[:len(t)]+=t
        st=max(0,s-int(len(a)*.45)); audio[st:st+len(seg)]+=seg[:len(audio)-st]; f0+=n
    s=int(f0/FPS*SR); r=riser(.6); audio[max(0,s-len(r)):s]+=r[-(s-max(0,s-len(r))):]; b=boom(); audio[s:s+len(b)]+=b[:len(audio)-s]
    def it():
        for k,n in shots:
            for f in range(n): yield zoom(img(k),1+.03*f/max(1,n))
        E=img(end)
        for f in range(endf): yield zoom(E,1.06-.06*min(1,f/30)**.5)
    enc(name,it(),total,audio)
def mare(name,seq,hold=54,fade=18,endf=90):
    total=len(seq)*hold+endf; audio=np.zeros(int(total/FPS*SR)+SR); audio[:int(total/FPS*SR)]+=waves(total/FPS)
    s=int(len(seq)*hold/FPS*SR); b=boom()*.5; audio[s:s+len(b)]+=b[:len(audio)-s]
    def it():
        L=seq+['end.png']
        for i,k in enumerate(seq):
            for f in range(hold):
                A=zoom(img(k),1+.05*f/hold)
                if f>=hold-fade:
                    B=zoom(img(L[i+1]),1.0); A=Image.blend(A,B,(f-(hold-fade))/fade)
                yield A
        E=img('end.png')
        for f in range(endf): yield zoom(E,1+.03*f/endf)
    enc(name,it(),total,audio)
FR=[14,14,12,12,10,10,9,8,8,7,7,6,6,5,5,5,4,4,4,4,3,3,3,3,3,3,3,3,3,3,2,2,2,2,2,2]
F=sorted(os.path.basename(x) for x in glob.glob(D+'/sc/f_*.jpg')); M=sorted(os.path.basename(x) for x in glob.glob(D+'/sc/m_*.jpg')); Z=sorted(os.path.basename(x) for x in glob.glob(D+'/sc/z_*.jpg'))
random.seed(5); random.shuffle(F); random.shuffle(M)
acelera('acelera-fotos',(F*2)[:len(FR)],FR)
mare('suave',F[:7])
