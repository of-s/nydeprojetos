import json, wave, subprocess
import numpy as np
D="/tmp/claude-0/-home-user/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/spot"
SR=44100; d=json.load(open(f"{D}/ev.json")); T=d["T"]; a=np.zeros(int((T+1)*SR)); rng=np.random.default_rng(9)
def lp(x,f0,f1):
    out=np.empty_like(x); y=0.; fc=np.geomspace(f0,f1,len(x)); k=1-np.exp(-2*np.pi*fc/SR)
    for i in range(len(x)): y+=k[i]*(x[i]-y); out[i]=y
    return out
def tt(s): return np.arange(int(s*SR))/SR
def noise(n): return rng.standard_normal(n)
def thud(g): t=tt(.3); return g*(np.sin(2*np.pi*(90*np.exp(-t*12)+45)*t)*np.exp(-t*14)+.25*lp(noise(len(t)),2500,200)*np.exp(-t*40))+g*.25*np.sin(2*np.pi*1400*t)*np.exp(-t*90)
def sw(d,f0,f1,g): n=int(d*SR); w=lp(noise(n),f0,f1); return g*w/np.abs(w).max()*np.sin(np.pi*np.linspace(0,1,n))**1.6
def click(): t=tt(.6); return .55*np.sin(2*np.pi*1900*t)*np.exp(-t*160)+.4*noise(len(t))*np.exp(-t*220)+.12*(np.sin(2*np.pi*110*t)+.6*np.sin(2*np.pi*220*t))*np.minimum(1,t/.05)*np.exp(-t*2.2)
def impact(): t=tt(1.8); return .95*np.sin(2*np.pi*(48+40*np.exp(-t*18))*t)*np.exp(-t*2.4)+.3*lp(noise(len(t)),5000,150)*np.exp(-t*7)
def chime(): t=tt(2.2); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(2.2+i)) for i,f in enumerate([880,1318.5,1760,2637]))*.13
S={'thud':lambda:thud(.9),'thud2':lambda:thud(.5),'thud3':lambda:thud(.28),'whoosh':lambda:sw(.45,500,7000,.5),'click':click,'swish':lambda:sw(.5,300,4000,.35),'wipe':lambda:sw(.25,7000,600,.5),'impact':impact,'chime':chime}
for tm,k in d["EV"]:
    s=S[k](); st=max(0,int(tm*SR)-(int(len(s)*.4) if k in('whoosh','swish','wipe') else 0)); a[st:st+len(s)]+=s[:len(a)-st]
a=a[:int(T*SR)]; a=a/np.abs(a).max()*.9
with wave.open(f"{D}/a.wav","wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((a*32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate","30","-i",f"{D}/fr/%04d.jpg","-i",f"{D}/a.wav","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",f"{D}/nyde-feed-holofote.mp4"],check=True)
print("ok")
