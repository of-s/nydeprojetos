"""Vetoriza um logo em PNG (fundo transparente OU fundo claro) para um SVG de caminho único.
Uso: python3 vectorize.py logo.png saida.svg   (precisa: pip install potracer pillow numpy)"""
import sys, numpy as np, potrace
from PIL import Image, ImageOps
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGBA")
a = np.array(im)
# máscara: tinta = alfa alto e (se não houver transparência) pixel escuro
if (a[..., 3] < 250).mean() > .05:
    ink = a[..., 3] > 128
else:
    ink = np.array(ImageOps.grayscale(im)) < 128
m = Image.fromarray((ink * 255).astype("uint8"))
PAD, S = 20, 3  # margem evita contorno no limite; 3x = curvas mais lisas
m = ImageOps.expand(m, PAD, 0).resize(((m.width + 2 * PAD) * S, (m.height + 2 * PAD) * S), Image.LANCZOS)
bm = np.array(m) > 128
# potracer traça o fundo como forma; trace o bitmap invertido e use evenodd
path = potrace.Bitmap(~bm).trace(turdsize=8, alphamax=1.0, opticurve=True, opttolerance=.2)
W, H = m.size
parts = []
for c in path:
    pts = [c.start_point] + [s.end_point for s in c.segments]
    # o contorno que encosta nas bordas do canvas é o "fundo": descarta
    if min(q.x for q in pts) < 2 and min(q.y for q in pts) < 2 and max(q.x for q in pts) > W - 2 and max(q.y for q in pts) > H - 2:
        continue
    sp = c.start_point; d = [f"M{sp.x:.1f} {sp.y:.1f}"]
    for s in c.segments:
        if s.is_corner: d.append(f"L{s.c.x:.1f} {s.c.y:.1f}L{s.end_point.x:.1f} {s.end_point.y:.1f}")
        else: d.append(f"C{s.c1.x:.1f} {s.c1.y:.1f} {s.c2.x:.1f} {s.c2.y:.1f} {s.end_point.x:.1f} {s.end_point.y:.1f}")
    parts.append("".join(d) + "Z")
D = "".join(parts)
open(out, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{PAD*S} {PAD*S} {W-2*PAD*S} {H-2*PAD*S}"><path fill="currentColor" fill-rule="evenodd" d="{D}"/></svg>')
print("ok", out, len(path), "contornos")
