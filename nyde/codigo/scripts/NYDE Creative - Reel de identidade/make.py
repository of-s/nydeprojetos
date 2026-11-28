import subprocess
from PIL import Image
D="/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/reel"
SEQ=['flank','paper','stone','app','portrait','poster','icons','pattern','grid','flank','paper','card','portrait','stone','app','poster','grid','flank','card','portrait','icons','pattern','paper','stone']
FPS=30; CUT=14  # 0,467 s por corte = 128 BPM
imgs={k:Image.open(f"{D}/sc/{k}.png").convert("RGB") for k in set(SEQ+['wordmark'])}
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r",str(FPS),"-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-movflags","+faststart",f"{D}/nyde-reel-identidade.mp4"],stdin=subprocess.PIPE)
def put(im): p.stdin.write(im.tobytes())
def zoom(im,z):
    w,h=im.size; cw,ch=int(w/z),int(h/z); x,y=(w-cw)//2,(h-ch)//2
    return im.crop((x,y,x+cw,y+ch)).resize((w,h),Image.BILINEAR)
for k in SEQ:
    for f in range(CUT): put(zoom(imgs[k],1+.035*f/CUT))
W=imgs['wordmark']
for f in range(int(2.8*FPS)): put(zoom(W,1.06-.06*min(1,f/(1.2*FPS))**.5))
p.stdin.close(); p.wait()
print(round((len(SEQ)*CUT+int(2.8*FPS))/FPS,1),"s")
