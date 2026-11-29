from PIL import Image,ImageDraw,ImageFilter
K='/home/user/nydeprojetos/nyde/acervo/a/kit/'
n=Image.open(K+'nyde-monograma-traco-preto.png').convert('RGBA');n=n.crop(n.split()[3].getbbox())
D=72;ss=4
b=Image.new('RGBA',(D*ss+40*ss,D*ss+40*ss),(0,0,0,0));sh=Image.new('RGBA',b.size,(0,0,0,0))
ImageDraw.Draw(sh).ellipse((20*ss,24*ss,20*ss+D*ss,24*ss+D*ss),fill=(0,0,0,70));sh=sh.filter(ImageFilter.GaussianBlur(8*ss))
b=Image.alpha_composite(b,sh);ImageDraw.Draw(b).ellipse((20*ss,20*ss,20*ss+D*ss,20*ss+D*ss),fill=(247,247,245,240))
h=int(D*ss*.46);m=n.resize((int(n.width*h/n.height),h),Image.LANCZOS);b.alpha_composite(m,((b.width-m.width)//2,(b.height-m.height)//2))
bd=b.resize((b.width//ss,b.height//ss),Image.LANCZOS)
for i in range(1,7):
    f=f'out/nyde-brandboard-wmi-0{i}.jpg';im=Image.open(f).convert('RGBA');im.alpha_composite(bd,(1080-36-D-20,1350-36-D-20));im.convert('RGB').save(f,quality=92)
