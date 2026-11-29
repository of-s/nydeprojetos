# Junta as páginas (imagens que ocupam a página inteira) num PDF e põe os links clicáveis
import json, glob
from PIL import Image
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link

fs = sorted(glob.glob('pg3/*.png'))
ims = [Image.open(f).convert('RGB') for f in fs]
# 1620 x 2880 px a 144 dpi = 810 x 1440 pt
ims[0].save('promo3_img.pdf', save_all=True, append_images=ims[1:], resolution=192, quality=86)
r = PdfReader('promo3_img.pdf')
w = PdfWriter()
for pg in r.pages:
    w.add_page(pg)
k = 0.75  # px CSS -> pt
for l in json.load(open('links3.json')):
    H = float(w.pages[l['page']].mediabox.height)
    x0, y1 = l['x'] * k, H - l['y'] * k
    x1, y0 = (l['x'] + l['w']) * k, H - (l['y'] + l['h']) * k
    w.add_annotation(page_number=l['page'], annotation=Link(rect=(x0, y0, x1, y1), url=l['u']))
w.write('promo3.pdf')
print(len(ims), r.pages[0].mediabox)
