# sons feitos em numpy (sem direitos autorais)
import numpy as np, wave
SR=44100
def mk(d): return np.zeros(int(SR*d))
def env(n,a=.005,r=.2):
    t=np.arange(n)/SR; e=np.minimum(1,t/a)*np.exp(-t/r); return e
def pop(f=520,d=.18):
    n=int(SR*d);t=np.arange(n)/SR;fr=f*(1+1.5*np.exp(-t*40));return np.sin(2*np.pi*np.cumsum(fr)/SR)*env(n,.002,.05)
def thump(d=.35):
    n=int(SR*d);t=np.arange(n)/SR;fr=60+120*np.exp(-t*30);return np.sin(2*np.pi*np.cumsum(fr)/SR)*env(n,.002,.12)*1.2
def tick():
    n=int(SR*.04);p=pop(2400,.04);return (np.random.rand(n)*2-1)*env(n,.0005,.006)*.6+p[:n]*.3
def noise(n): return np.random.rand(n)*2-1
def lp(x,a): y=np.zeros_like(x);acc=0
def swoosh(d=.45,up=True):
    n=int(SR*d);x=noise(n);t=np.linspace(0,1,n);
    k=np.sin(np.pi*t)**2;y=np.zeros(n);a=0
    cut=(.02+.25*t) if up else (.27-.25*t)
    for i in range(n): a+= cut[i]*(x[i]-a); y[i]=a
    return y*k*1.6
def bell(f=880,d=1.6):
    n=int(SR*d);t=np.arange(n)/SR;return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.01*t)+.25*np.sin(2*np.pi*f*3.02*t))*np.exp(-t*2.5)*.35
def impact():
    a=thump(.6)*1.2;s=swoosh(.25,False)*.5;a[:len(s)]+=s;return a
def wave_bed(d,vol=.12):
    n=int(SR*d);x=noise(n);y=np.zeros(n);a=0
    for i in range(n): a+=.02*(x[i]-a);y[i]=a
    t=np.arange(n)/SR;return y*(0.55+0.45*np.sin(2*np.pi*t/5.5))*vol*6
def kick(): return thump(.25)
def scribble(d):
    n=int(SR*d);x=noise(n);y=np.zeros(n);a=0
    for i in range(n): a+=.35*(x[i]-a);y[i]=a
    t=np.arange(n)/SR;return y*(0.5+0.5*np.abs(np.sin(2*np.pi*t*7)))*.35
def clack():
    n=int(SR*.06);p=pop(1300,.06);return (noise(n)*env(n,.0005,.012)+p[:n]*.6)*.8
def add(buf,snd,at,vol=1.0):
    i=int(at*SR);j=min(len(buf),i+len(snd));buf[i:j]+=snd[:j-i]*vol
def save(buf,path):
    m=np.max(np.abs(buf))+1e-9;buf=buf/m*0.89;st=np.stack([buf,buf],1)
    w=wave.open(path,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype(np.int16).tobytes());w.close()
