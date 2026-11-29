import json, wave, subprocess
import numpy as np
D="/tmp/claude-0/-home-user/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/traco"
SR=44100; d=json.load(open(f"{D}/ev.json")); T=d["T"]; a=np.zeros(int((T+1)*SR)); rng=np.random.default_rng(4)
def lp(x,f0,f1):
    out=np.empty_like(x); y=0.; fc=np.geomspace(f0,f1,len(x)); k=1-np.exp(-2*np.pi*fc/SR)
    for i in range(len(x)): y+=k[i]*(x[i]-y); out[i]=y
    return out
def tt(s): return np.arange(int(s*SR))/SR
def fly(d): n=int(min(.5,max(.15,d))*SR); w=lp(rng.standard_normal(n),900,6000); return .32*w/np.abs(w).max()*np.sin(np.pi*np.linspace(0,1,n))**1.5
def scribe(d):  # "escrita": ticks rápidos de caneta
    n=int(d*SR); s=np.zeros(n); k=0
    while k<n:
        t=tt(.012); s[k:k+len(t)]+= (.22*np.sin(2*np.pi*(3200+rng.random()*900)*t)*np.exp(-t*500))[:n-k]; k+=int((.035+rng.random()*.02)*SR)
    return s+.04*lp(rng.standard_normal(n),5000,2500)
def cut(): t=tt(.04); return .25*np.sin(2*np.pi*900*t)*np.exp(-t*140)
def land(): t=tt(.4); return .5*np.sin(2*np.pi*(320*np.exp(-t*8)+160)*t)*np.exp(-t*12)
def impact(): t=tt(1.6); return .9*np.sin(2*np.pi*(50+36*np.exp(-t*18))*t)*np.exp(-t*2.5)
def chime(): t=tt(2.2); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(2.2+i)) for i,f in enumerate([880,1318.5,1760,2637]))*.13
for tm,k,du in d["EV"]:
    s={'fly':lambda:fly(du),'scribe':lambda:scribe(du),'cut':cut,'land':land,'impact':impact,'chime':chime}[k]()
    st=max(0,int(tm*SR)); a[st:st+len(s)]+=s[:len(a)-st]
a=a[:int(T*SR)]; a=a/np.abs(a).max()*.9
with wave.open(f"{D}/a.wav","wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((a*32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate","30","-i",f"{D}/fr/%04d.jpg","-i",f"{D}/a.wav","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",f"{D}/nyde-feed-traco.mp4"],check=True)
print("ok")
