"""Tratamento de cor da marca Oásis: verde vira verde mata (#565A3A), todo o resto vira prata (neutro levemente frio)."""
import sys, numpy as np, cv2
from PIL import Image
def grade(src, dst, verde=1.0):
    im = np.asarray(Image.open(src).convert('RGB'))
    hsv = cv2.cvtColor(im, cv2.COLOR_RGB2HSV_FULL).astype(np.float32)
    hd = hsv[..., 0] * 360 / 255; s = hsv[..., 1] / 255; v = hsv[..., 2] / 255
    g = np.clip(1 - np.abs(hd - 128) / 62, 0, 1) ** .6 * np.clip((s - .1) / .18, 0, 1) * np.clip((v - .04) / .1, 0, 1)
    g = cv2.GaussianBlur(g, (0, 0), 1.2)[..., None] * verde
    lab = cv2.cvtColor(im, cv2.COLOR_RGB2LAB).astype(np.float32)
    L = lab[..., 0]
    # prata: tira a cor, leve tom frio, contraste metálico suave
    Ls = np.clip((L - 128) * 1.06 + 132, 0, 255)
    sil = np.stack([Ls, np.full_like(L, 127.0), np.full_like(L, 125.0)], -1)
    # verde mata (#565A3A em LAB ≈ a -6, b +17), um pouco mais clarinho para ler
    Lm = np.clip(L * .9 + 18, 0, 255)
    mos = np.stack([Lm, np.full_like(L, 128 - 12.0), np.full_like(L, 128 + 27.0)], -1)
    out = sil * (1 - g) + mos * g
    rgb = cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB)
    Image.fromarray(rgb).save(dst, quality=93)
if __name__ == '__main__':
    for a in sys.argv[1:]: grade(a, 'grade/' + a.split('/')[-1])
