import json, wave, subprocess
import numpy as np
D="/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/reel"
SR=44100; d=json.load(open(f"{D}/kev2.json")); T=d["T"]
a=np.zeros(int((T+1)*SR)); rng=np.random.default_rng(5)
def lp(x,f0,f1):
    out=np.empty_like(x); y=0.; fc=np.geomspace(f0,f1,len(x)); k=1-np.exp(-2*np.pi*fc/SR)
    for i in range(len(x)): y+=k[i]*(x[i]-y); out[i]=y
    return out
def env(n,att=.1): t=np.linspace(0,1,n); return np.minimum(1,t/att)*(1-t)**2
def noise(n): return rng.standard_normal(n)
def tt(sec): return np.arange(int(sec*SR))/SR
S={}
t=tt(.18); S['bounce']=.8*np.sin(2*np.pi*(180*np.exp(-t*18)+70)*t)*np.exp(-t*22)+.15*lp(noise(len(t)),3000,400)*np.exp(-t*60)
n=int(.35*SR); w=lp(noise(n),400,5000); S['swish']=.45*w/np.abs(w).max()*np.sin(np.pi*np.linspace(0,1,n))**2
n=int(.4*SR); w=lp(noise(n),8000,300); S['whoosh']=.6*w/np.abs(w).max()*np.sin(np.pi*np.linspace(0,1,n))**1.5
t=tt(.05); S['click']=.6*np.sin(2*np.pi*1800*t)*np.exp(-t*120)+.3*noise(len(t))*np.exp(-t*300)
n=int(1.4*SR); w=lp(noise(n),200,6000); r=np.linspace(0,1,n); S['riser']=.35*w/np.abs(w).max()*r**2*(1-r)**.3+.08*np.sin(2*np.pi*(110+330*r**2)*np.arange(n)/SR)*r
n=int(.16*SR); w=lp(noise(n),6000,700); S['cut']=.5*w/np.abs(w).max()*np.sin(np.pi*np.linspace(0,1,n))+np.pad(.4*np.sin(2*np.pi*2200*tt(.02))*np.exp(-tt(.02)*200),(0,n-int(.02*SR)))
t=tt(1.8); S['impact']=.95*np.sin(2*np.pi*(48+40*np.exp(-t*18))*t)*np.exp(-t*2.4)+.3*lp(noise(len(t)),5000,150)*np.exp(-t*7)
t=tt(2.2); S['chime']=sum(np.sin(2*np.pi*f*t)*np.exp(-t*(2.2+i)) for i,f in enumerate([880,1318.5,1760,2637]))*.12
for tm,k in d["EV"]:
    s=S[k]; st=int(tm*SR)-(int(.12*SR) if k in('swish','whoosh') else int(1.4*SR) if k=='riser' else 0); st=max(0,st)
    a[st:st+len(s)]+=s[:len(a)-st]
# leve "pulso" grave de fundo a 120 BPM durante a parte das palavras e cortes
a=a[:int(T*SR)]; a=a/np.abs(a).max()*.9
with wave.open(f"{D}/k2.wav","wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((a*32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate","30","-i",f"{D}/kfr2/%04d.jpg","-i",f"{D}/k2.wav","-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",f"{D}/nyde-reel-criatividade.mp4"],check=True)
print("ok")
