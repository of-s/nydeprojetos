"""Reels da Oásis Prata: Acelera (fotos + som) e logo revelando (9:16 e 4:5), com som feito em numpy."""
import numpy as np, subprocess, wave, os
from PIL import Image, ImageFilter, ImageDraw, ImageFont
os.makedirs('out/videos', exist_ok=True); os.makedirs('out/tmp', exist_ok=True)
FPS = 30; SR = 44100
OSSO = (244, 242, 237); PRETO = (20, 20, 20); MUSGO = (86, 90, 58)
LW = Image.open('out/kit/oasis-prata-logo-branco.png').convert('RGBA')
LB = Image.open('out/kit/oasis-prata-logo-preto.png').convert('RGBA')
jost = lambda s, w=300: ImageFont.truetype(f'fonts/jost{w}.ttf', s)

def fit(im, W, H, z=1.0, cy=.35):
    s = max(W / im.width, H / im.height) * z; im2 = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = (im2.width - W) // 2; y = int((im2.height - H) * cy); return im2.crop((x, y, x + W, y + H))

def spaced(d, cx, y, txt, font, fill, track):
    ws = [font.getlength(c) for c in txt]; tot = sum(ws) + track * (len(txt) - 1); x = cx - tot / 2
    for c, w in zip(txt, ws): d.text((x, y), c, font=font, fill=fill); x += w + track

# ---------- som ----------
def noise(n): return np.random.default_rng(len(str(n)) + n).standard_normal(n)
def lowpass(x, a):
    y = np.zeros_like(x); acc = 0
    for i in range(len(x)): acc += a * (x[i] - acc); y[i] = acc
    return y
def swoosh(dur=.3, up=True):
    n = int(SR * dur); x = noise(n); t = np.linspace(0, 1, n)
    a = .02 + .25 * (t if up else 1 - t); y = np.zeros(n); acc = 0
    for i in range(n): acc += a[i] * (x[i] - acc); y[i] = acc
    env = np.sin(np.pi * t) ** 1.5; return y * env * 2.2
def click():
    n = int(SR * .025); t = np.arange(n) / SR; return np.sin(2 * np.pi * 2200 * t) * np.exp(-t * 180) * .5
def impact():
    n = int(SR * 1.6); t = np.arange(n) / SR; f = 85 - 35 * np.minimum(t / .4, 1)
    ph = 2 * np.pi * np.cumsum(f) / SR; s = np.sin(ph) * np.exp(-t * 2.6)
    sh = sum(np.sin(2 * np.pi * fr * t) * np.exp(-t * 3) for fr in (1318, 1760, 2637)) * .07
    return s + sh
def riser(dur=1.0):
    n = int(SR * dur); t = np.linspace(0, 1, n); x = noise(n); y = np.zeros(n); acc = 0
    for i in range(n): acc += (.01 + .3 * t[i] ** 2) * (x[i] - acc); y[i] = acc
    return y * t ** 2 * 2.5
def bell():
    n = int(SR * 2.2); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * (2 + i)) / (i + 1) for i, f in enumerate((880, 1318, 1760, 2637))) * .35
def mix(total, events):
    a = np.zeros(int(SR * total) + SR)
    for t0, s, g in events:
        i = int(t0 * SR); a[i:i + len(s)] += s[:len(a) - i] * g
    a = a[:int(SR * total)]; a /= np.abs(a).max() / .89  # pico ~ -1 dB
    return a
def write_wav(path, a):
    with wave.open(path, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype('<i2').tobytes())

def encode(frames_fn, n, W, H, wav, out):
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', wav, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k',
                          '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for k in range(n): p.stdin.write(frames_fn(k).convert('RGB').tobytes())
    p.stdin.close(); p.wait(); print('ok', out)

from faces import F, NOFACE, BAD
def place(f, iw, ih, W, H, z, band_top):
    """Escala e posição que deixam o rosto inteiro e acima da logo. Devolve (s, ox, oy, cover)."""
    x0, y0, x1, y1 = F.get(f, (.3, .3, .7, .6)) if f not in NOFACE else (.5, .5, .5, .5)
    y0 = max(0, y0 - .3 * (y1 - y0))  # testa e um pouco de cabelo sempre dentro
    m = 40
    for cover in (True,):
        s = (max(W/iw, H/ih) if cover else W/iw) * z
        dw, dh = iw*s, ih*s
        cx = (x0+x1)/2*dw; ox = min(0, max(W-dw, W/2-cx))
        oy_hi = m - y0*dh; oy_lo = band_top - m - y1*dh  # rosto entre m e a faixa da logo
        lo, hi = (min(0, H-dh), 0) if cover else (-1e9, 1e9)
        oy = min(hi, max(lo, min(oy_hi, max(oy_lo, (H-dh)*.3))))
        ok = ox+x0*dw >= 0 and ox+x1*dw <= W and oy+y0*dh >= m-1 and oy+y1*dh <= band_top-m+1
        if ok: return s, ox, oy, cover
    raise ValueError(f'{f}: rosto não cabe sem cortar')
_G = {}
def GRAD(W, H):
    if (W, H) not in _G:
        y = np.linspace(0, 1, H)[:, None]; a = np.clip(.18 + .55 * np.clip((y - .4) / .5, 0, 1), 0, .73)
        _G[(W, H)] = Image.fromarray((np.repeat(a, W, 1) * 255).astype('uint8'))
    return _G[(W, H)]
# ---------- ACELERA ----------
def acelera(W, H, name, fotos, panels_every=4):
    seq = [14, 14, 12, 12, 10, 10, 9, 8, 8, 7, 7, 6, 6, 5, 5, 5, 4, 4, 4, 4, 3, 3, 3, 3, 3, 2, 2, 2, 2, 2, 2, 2]
    assert not set(fotos) & BAD, 'foto com rosto cortado na origem'
    imgs = []
    for f in fotos:
        src = Image.open(f'fotos/{f}.jpg').convert('RGB'); bt = int(H * .74 - int(W * .62 * .357) / 2 - 20)
        try:
            for z in (1.04, 1.08): place(f, src.width, src.height, W, H, z, bt)
            imgs.append((f, src))
        except ValueError: print('  fora deste reel (rosto não cabe inteiro acima da logo):', name, f)
    lw = int(W * .62); logo_w = LW.resize((lw, round(LW.height * lw / LW.width)), Image.LANCZOS)
    logo_b = LB.resize(logo_w.size, Image.LANCZOS)
    pat = Image.open('out/kit/oasis-prata-padrao-escuro.jpg').convert('RGB')
    bgs = []
    for i, n in enumerate(seq):
        if i % panels_every == 3:
            kind = ['preto', 'musgo', 'padrao', 'osso'][(i // panels_every) % 4]
        else: kind = 'foto'
        bgs.append((kind, imgs[i % len(imgs)], n))
    final = int(FPS * 2.4); total = sum(seq) + final
    cuts = np.cumsum([0] + seq)
    def frame(k):
        if k >= cuts[-1]:
            im = Image.new('RGB', (W, H), OSSO); d = ImageDraw.Draw(im)
            lb = logo_b; im.paste(lb, ((W - lb.width) // 2, (H - lb.height) // 2), lb)
            f = jost(int(W * .026), 400); spaced(d, W / 2, H / 2 + lb.height / 2 + W * .06, 'PRATA E ACESSÓRIOS', f, (58, 58, 56), W * .012)
            f2 = jost(int(W * .03), 300); spaced(d, W / 2, H - H * .2, '@oasis.prata', f2, (90, 90, 86), W * .004)
            return im
        i = int(np.searchsorted(cuts, k, side='right') - 1); kind, ph, n = bgs[i]; t = (k - cuts[i]) / max(n, 1)
        if kind == 'foto':
            fn, src = ph; lhh = int(W * .62 * .357)
            s, ox, oy, cover = place(fn, src.width, src.height, W, H, 1.04 + .04 * t, int(H * .74 - lhh / 2 - 20))
            big = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
            im = Image.new('RGB', (W, H))
            if not cover:
                im = fit(src, W, H, 1.2).filter(ImageFilter.GaussianBlur(40))
            im.paste(big, (round(ox), round(oy)))
            im = Image.composite(Image.new('RGB', (W, H), (12, 12, 10)), im, GRAD(W, H)); lg = logo_w
        elif kind == 'padrao': im = fit(pat, W, H, 1.0 + .05 * t); lg = logo_w
        elif kind == 'osso': im = Image.new('RGB', (W, H), OSSO); lg = logo_b
        else: im = Image.new('RGB', (W, H), PRETO if kind == 'preto' else MUSGO); lg = logo_w
        im.paste(lg, ((W - lg.width) // 2, int(H * .74) - lg.height // 2), lg); return im
    ev = []
    for i, c in enumerate(cuts[1:-1]): ev += [(c / FPS - .05, swoosh(.18 + .2 * (seq[i] / 14)), .5), (c / FPS, click(), .6)]
    ev += [(cuts[-1] / FPS - 1.0, riser(1.0), .7), (cuts[-1] / FPS, impact(), 1.0), (cuts[-1] / FPS + .05, bell(), .5)]
    wav = f'out/tmp/{name}.wav'; write_wav(wav, mix(total / FPS, ev))
    encode(frame, total, W, H, wav, f'out/videos/oasis-prata-{name}.mp4')

# ---------- LOGO REVELANDO (letras sobem por trás de uma linha, acento cai) ----------
def reveal(W, H, name, bg=OSSO, dark=False):
    src = LW if dark else LB; lw = int(W * .64); L = src.resize((lw, round(src.height * lw / src.width)), Image.LANCZOS)
    a = np.array(L)[..., 3]; cols = a.max(axis=0) > 10
    # separa as letras por colunas vazias (sem cortar nenhuma letra)
    segs = []; inside = False
    for x, c in enumerate(cols):
        if c and not inside: s0 = x; inside = True
        if not c and inside: segs.append((s0, x)); inside = False
    if inside: segs.append((s0, len(cols)))
    rows = a.max(axis=1) > 10; ys = np.where(rows)[0]
    # acento: parte de cima, acima da linha das maiúsculas
    cap_top = np.where(a[:, segs[0][0]:segs[0][1]].max(axis=1) > 10)[0].min()
    letters = [L.crop((x0, 0, x1, L.height)) for x0, x1 in segs]
    x0s = [x0 for x0, _ in segs]
    ox, oy = (W - L.width) // 2, (H - L.height) // 2
    tot = int(FPS * 5.2); ink = (230, 230, 226) if dark else (58, 58, 56)
    def ease(t): t = min(max(t, 0), 1); return 1 - (1 - t) ** 3
    def frame(k):
        t = k / FPS; im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
        # linha que se desenha
        lt = ease(t / .7); lx = W / 2 - L.width / 2 * lt
        if t < 2.6: d.line([(lx, oy + L.height + 8), (W - lx, oy + L.height + 8)], fill=ink, width=2)
        for i, (lt_im, x0) in enumerate(zip(letters, x0s)):
            st = .5 + i * .16; e = ease((t - st) / .55)
            if e <= 0: continue
            piece = lt_im.copy()
            if i == 1:  # A com acento: acento separado cai depois
                arr = np.array(piece); arr[:cap_top - 4, :, 3] = 0; piece = Image.fromarray(arr)
            dy = int((1 - e) * L.height)
            vis = piece.crop((0, 0, piece.width, L.height - dy))
            im.paste(vis, (ox + x0, oy + dy), vis)
        # acento
        e = ease((t - 1.6) / .5)
        if e > 0:
            arr = np.array(letters[1]); arr[cap_top - 4:, :, 3] = 0; acc = Image.fromarray(arr)
            acc.putalpha(acc.getchannel('A').point(lambda v: int(v * e)))
            im.paste(acc, (ox + x0s[1], oy - int((1 - e) * 120)), acc)
        e = ease((t - 2.4) / .8)
        if e > 0:
            f = jost(int(W * .027), 400); layer = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(layer)
            spaced(dl, W / 2, oy + L.height + W * .07 + (1 - e) * 20, 'PRATA E ACESSÓRIOS', f, ink + (int(255 * e),), W * .013)
            im.paste(layer, (0, 0), layer)
        return im
    ev = [(0.0, swoosh(.6), .5)] + [(.5 + i * .16, click(), .45) for i in range(len(letters))] + [(1.6, swoosh(.35, False), .5), (2.05, impact(), .8), (2.4, bell(), .45)]
    wav = f'out/tmp/{name}.wav'; write_wav(wav, mix(tot / FPS, ev))
    encode(frame, tot, W, H, wav, f'out/videos/oasis-prata-{name}.mp4')

if __name__ == '__main__':
    tall = ['f04', 'f20', 'f15', 'f09', 'f27', 'f18', 'f02', 'f13', 'f16', 'f32', 'f43', 'f10', 'f34', 'f12', 'f14']
    acelera(1080, 1920, 'reels-acelera-fotos', tall)
    acelera(1080, 1350, 'feed-acelera-4x5', tall)
    import sys
    acelera(1080, 1920, 'reels-acelera-dona', ['f52', 'f44', 'f48', 'f47', 'f34', 'f50', 'f45', 'f51', 'f33'])
    if 'so-acelera' in sys.argv: raise SystemExit
    reveal(1080, 1920, 'logo-revelando-claro')
    reveal(1080, 1920, 'logo-revelando-escuro', PRETO, True)
    reveal(1080, 1350, 'logo-revelando-4x5')
