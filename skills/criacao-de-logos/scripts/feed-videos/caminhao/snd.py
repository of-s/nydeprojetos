import json, wave, subprocess
import numpy as np
D="/tmp/claude-0/-home-user/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/truck"
SR=44100; d=json.load(open(f"{D}/ev.json")); T=d["T"]; a=np.zeros(int((T+1)*SR)); rng=np.random.default_rng(6)
def lp(x,f0,f1):
    out=np.empty_like(x); y=0.; fc=np.geomspace(f0,f1,len(x)); k=1-np.exp(-2*np.pi*fc/SR)
    for i in range(len(x)): y+=k[i]*(x[i]-y); out[i]=y
    return out
def tt(s): return np.arange(int(s*SR))/SR
def engine(d):
    t=tt(d); n=len(t); rum=lp(rng.standard_normal(n),180,180)
    s=.16*np.sin(2*np.pi*48*t+2*np.sin(2*np.pi*3*t))+.08*np.sin(2*np.pi*96*t)+.5*rum/np.abs(rum).max()*.25
    env=np.minimum(1,t/.4)*np.minimum(1,(d-t)/.6); return s*env
def creak(): t=tt(.35); f=180+60*np.sin(2*np.pi*3*t); return .3*np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-t*8)*.5+.2*np.sin(2*np.pi*70*t)*np.exp(-t*12)
def honk(): t=tt(.45); s=.22*(np.sign(np.sin(2*np.pi*370*t))+np.sign(np.sin(2*np.pi*466*t)))*np.minimum(1,t/.02)*np.minimum(1,(.45-t)/.05); return lp(s,2500,2500)
def whoosh(): n=int(.9*SR); w=lp(rng.standard_normal(n),300,5000); return .45*w/np.abs(w).max()*np.sin(np.pi*np.linspace(0,1,n))**1.4
def thud(g=.9): t=tt(.4); return g*(np.sin(2*np.pi*(80*np.exp(-t*10)+45)*t)*np.exp(-t*12))+g*.3*lp(rng.standard_normal(len(t)),2000,200)*np.exp(-t*30)
def lift(): n=int(1.2*SR); t=np.linspace(0,1,n); return .18*np.sin(2*np.pi*(90+60*t)*np.arange(n)/SR)*np.sin(np.pi*t)
def impact(): t=tt(1.8); return .95*np.sin(2*np.pi*(48+40*np.exp(-t*18))*t)*np.exp(-t*2.4)+.3*lp(rng.standard_normal(len(t)),5000,150)*np.exp(-t*7)
def chime(): t=tt(2.0); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(2.2+i)) for i,f in enumerate([880,1318.5,1760,2637]))*.13
for e in d["EV"]:
    tm,k=e[0],e[1]
    s={'engine':lambda:engine(e[2]),'creak':creak,'honk':honk,'whoosh':whoosh,'thud':lambda:thud(.9),'lift':lift,'settle':lambda:thud(.45),'impact':impact,'chime':chime}[k]()
    st=max(0,int(tm*SR)-(int(.45*SR) if k=='whoosh' else 0)); a[st:st+len(s)]+=s[:len(a)-st]
a=a[:int(T*SR)]; a=a/np.abs(a).max()*.9
with wave.open(f"{D}/a.wav","wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((a*32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate","30","-i",f"{D}/fr/%04d.jpg","-i",f"{D}/a.wav","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",f"{D}/nyde-feed-caminhao.mp4"],check=True)
print("ok")
