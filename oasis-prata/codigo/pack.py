"""Pack de vídeos da Oásis Prata (padrão da skill), com FUNDO VIVO: as plantas e a luz se mexem atrás da modelo.
Regras: rosto sempre inteiro e acima da logo/texto (reels.place), nada de preço, som próprio feito em numpy.
Uso: python3 pack.py [nome ...]   (sem nome = todos)"""
import sys, math, subprocess, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import binary_fill_holes
from scipy.signal import lfilter
from reels import (FPS, SR, OSSO, PRETO, MUSGO, LW, LB, jost, spaced, swoosh, click, impact, riser, bell, mix, write_wav, place)
from faces import F, NOFACE, BAD

OUT = 'out/videos'; P = 'oasis-prata-'; os.makedirs(OUT, exist_ok=True); os.makedirs('out/tmp', exist_ok=True)
PRATA = (191, 193, 192); AREIA = (182, 150, 110); GRAF = (58, 58, 56)
corm = lambda s, it=False: ImageFont.truetype('fonts/corm-it.ttf' if it else 'fonts/corm400.ttf', s)
MONO_B = Image.open('out/kit/oasis-prata-monograma-branco.png').convert('RGBA'); MONO_B = MONO_B.crop(MONO_B.getbbox())
MONO_P = Image.open('out/kit/oasis-prata-monograma-preto.png').convert('RGBA'); MONO_P = MONO_P.crop(MONO_P.getbbox())
ease = lambda t: 1 - (1 - min(max(t, 0), 1)) ** 3
ease2 = lambda t: (lambda u: 3 * u * u - 2 * u ** 3)(min(max(t, 0), 1))

def rs(im, w): return im.resize((int(w), round(im.height * w / im.width)), Image.LANCZOS)
def paste_c(base, im, cx, cy, op=1.0):
    if op < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * op)))
    base.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)
def logo_band(W, H): return int(H * .74 - int(W * .62 * .357) / 2 - 20)

# ---------------- som ----------------
def noise(n, seed=1): return np.random.default_rng(seed).standard_normal(n)
def lp(x, fc): a = 1 - math.exp(-2 * math.pi * fc / SR); return lfilter([a], [1, a - 1], x)
def wind(sec, seed=3):
    n = int(sec * SR); t = np.arange(n) / SR
    x = lp(noise(n, seed), 500) - lp(noise(n, seed), 120) * .5
    env = .35 + .3 * np.sin(2 * np.pi * t / 5.3) ** 2 + .2 * np.sin(2 * np.pi * t / 2.1 + 1) ** 2
    leaves = lp(noise(n, seed + 9), 4000) - lp(noise(n, seed + 9), 1500)
    lenv = np.clip(np.sin(2 * np.pi * t / 3.7) ** 8, 0, 1) * .5
    y = x * env + leaves * lenv; return y / np.abs(y).max() * .6
def chime(f0=1046.5):
    n = int(SR * 2.4); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * (1.6 + i)) / (i + 1) for i, f in enumerate((f0, f0 * 1.5, f0 * 2, f0 * 3))) * .25
def pad(sec, notes=(220, 277.2, 329.6)):
    n = int(sec * SR); t = np.arange(n) / SR; env = np.minimum(1, t / 1.5) * np.minimum(1, (sec - t) / 1.5)
    return sum(np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * .2 * t)) for f in notes) * env * .12
def dtmf(key, d=.16):
    lo = {1: 697, 2: 697, 3: 697, 4: 770, 5: 770, 6: 770, 7: 852, 8: 852, 9: 852, 0: 941}; hi = {1: 1209, 4: 1209, 7: 1209, 2: 1336, 5: 1336, 8: 1336, 0: 1336, 3: 1477, 6: 1477, 9: 1477}
    t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * lo[key] * t) + np.sin(2 * np.pi * hi[key] * t)) * .25 * np.minimum(1, (d - t) / .02)
def ring(d=1.6):
    t = np.arange(int(d * SR)) / SR; on = ((t % .5) < .35).astype(float)
    return (np.sin(2 * np.pi * 440 * t) + np.sin(2 * np.pi * 480 * t)) * .18 * on
def pop():
    t = np.arange(int(.09 * SR)) / SR; return np.sin(2 * np.pi * (900 - 4000 * t) * t) * np.exp(-t * 45) * .6

def encode(frames, n, W, H, events, out, rgba=False):
    total = n / FPS; wav = f'out/tmp/{os.path.basename(out)}.wav'
    if events is not None: write_wav(wav, mix(total, events))
    if rgba:
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
               '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-b:v', '2M', '-auto-alt-ref', '0', out]
    else:
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-']
        cmd += (['-i', wav, '-c:a', 'aac', '-b:a', '192k', '-shortest'] if events is not None else [])
        cmd += ['-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '21', '-preset', 'medium', '-movflags', '+faststart', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(n):
        im = frames(k); p.stdin.write((im if rgba else im.convert('RGB')).tobytes())
    p.stdin.close(); p.wait(); print('ok', out)

# ---------------- FUNDO VIVO ----------------
class Vivo:
    """Foto com o fundo (folhas, céu) balançando ao vento, luz passando e brilhinhos; a pessoa fica parada e nítida."""
    cache = {}
    def __init__(self, f, seed=0):
        assert f not in BAD
        ph = np.asarray(Image.open(f'fotos/{f}.jpg').convert('RGB')).astype(np.float32)
        m = np.asarray(Image.open(f'out/masks/{f}.png').convert('L')) > 110
        m = binary_fill_holes(cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)) > 0)
        a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2.2)[..., None]
        H, W = m.shape; sm = .3
        dil = cv2.dilate(m.astype(np.uint8), np.ones((31, 31), np.uint8))
        small = cv2.resize(ph.astype(np.uint8), None, fx=sm, fy=sm, interpolation=cv2.INTER_AREA)
        ms = cv2.resize(dil, (small.shape[1], small.shape[0]), interpolation=cv2.INTER_NEAREST)
        inp = cv2.inpaint(small, ms, 9, cv2.INPAINT_TELEA)
        inp = cv2.GaussianBlur(cv2.resize(inp, (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 6).astype(np.float32)
        dd = cv2.GaussianBlur(dil.astype(np.float32), (0, 0), 8)[..., None]
        self.bg = ph * (1 - dd) + inp * dd; self.ph = ph; self.a = a; self.H, self.W = H, W
        self.yy, self.xx = np.mgrid[0:H, 0:W].astype(np.float32)
        rng = np.random.default_rng(seed + len(f)); self.sp = rng.random((26, 4))
        k = np.exp(-((np.mgrid[-14:15, -14:15] ** 2).sum(0)) / 30.).astype(np.float32); self.k = k
        self.seed = seed
    def frame(self, t):
        H, W = self.H, self.W; s = W / 1179; ph = self.seed
        g = .55 + .45 * math.sin(2 * math.pi * t / 3.3 + ph) ** 2
        top = 1.15 - .6 * (self.yy / H)
        dx = 9 * s * g * top * (np.sin(2 * np.pi * (.42 * t + self.yy / (300 * s) + self.xx / (1100 * s)) + ph) + .45 * np.sin(2 * np.pi * (.9 * t + self.yy / (130 * s)) + 2 * ph))
        dy = 3.5 * s * g * np.sin(2 * np.pi * (.33 * t + self.xx / (340 * s)) + ph)
        z = 1 + .012 * math.sin(2 * math.pi * t / 7)
        cx, cy = W / 2, H / 2
        mx = cx + (self.xx - cx) / z + dx; my = cy + (self.yy - cy) / z + dy
        bg = cv2.remap(self.bg, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        # luz do sol passando (feixe quente diagonal)
        lx = W * (-.3 + 1.6 * ((t / 6 + ph * .1) % 1)); band = np.exp(-(((self.xx - lx) + .55 * (self.yy - H * .3)) / (W * .22)) ** 2)
        light = band[..., None] * np.array([255, 232, 190], np.float32) * .16
        img = bg + light * (1 - self.a * .6)
        # brilhinhos subindo devagar (só no fundo)
        ov = np.zeros((H, W), np.float32)
        for i, (x0, y0, sp, tw) in enumerate(self.sp):
            x = int((x0 * W + 18 * s * math.sin(t * .8 + i)) % W); y = int((y0 * H - t * (25 + 40 * sp) * s) % H)
            amp = (.5 + .5 * math.sin(t * (2 + 3 * tw) + i * 1.7)) ** 3
            if 14 < x < W - 15 and 14 < y < H - 15: ov[y - 14:y + 15, x - 14:x + 15] += self.k * amp
        img = img + (ov[..., None] * 140 * (1 - self.a))
        out = img * (1 - self.a) + (self.ph + light * .25) * self.a
        return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

def vivo(f, seed=0):
    if f not in Vivo.cache: Vivo.cache[f] = Vivo(f, seed)
    return Vivo.cache[f]

def framed(f, W, H, t, z=1.04, band=None, live=True, bw=False):
    """Foto f enquadrada pelo rosto (rosto inteiro, acima da faixa `band`), com fundo vivo."""
    src = vivo(f).frame(t) if (live and f in F) else Image.open(f'fotos/{f}.jpg').convert('RGB')
    band = band if band is not None else H - 40
    if f in NOFACE or f not in F:
        s = max(W / src.width, H / src.height) * z; im = src.resize((round(src.width * s), round(src.height * s)), Image.BILINEAR)
        im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
    else:
        s, ox, oy, _ = place(f, src.width, src.height, W, H, z, band)
        big = src.resize((round(src.width * s), round(src.height * s)), Image.BILINEAR)
        im = Image.new('RGB', (W, H)); im.paste(big, (round(ox), round(oy)))
    return im.convert('L').convert('RGB') if bw else im

def fits(f, W, H, band, zs=(1.0, 1.06)):
    if f in BAD: return False
    if f in NOFACE or f not in F: return True
    iw, ih = Image.open(f'fotos/{f}.jpg').size
    try:
        for z in zs: place(f, iw, ih, W, H, z, band)
        return True
    except ValueError: return False

def shade(im, top=.35, bot=.75):
    W, H = im.size; y = np.linspace(0, 1, H)[:, None]; a = np.clip(.15 + bot * np.clip((y - .45) / .5, 0, 1), 0, bot)
    return Image.composite(Image.new('RGB', (W, H), (12, 12, 10)), im, Image.fromarray((np.repeat(a, W, 1) * 255).astype('uint8')))

def logo_on(im, W, H, color='w', op=1.0, cy=None):
    L = LW if color == 'w' else LB; lg = rs(L, W * .62); paste_c(im, lg, W / 2, cy or H * .74, op); return im

def endcard(W, H, t, dark=False):
    bg = PRETO if dark else OSSO; ink = (236, 234, 228) if dark else GRAF
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
    e = ease(t / .6); lg = rs(LW if dark else LB, W * .58); paste_c(im, lg, W / 2, H / 2 - 30 + (1 - e) * 30, e)
    e2 = ease((t - .35) / .6)
    if e2 > 0:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        spaced(dl, W / 2, H / 2 + lg.height / 2 + W * .05, 'PRATA E ACESSÓRIOS', jost(int(W * .026), 400), ink + (int(255 * e2),), W * .012)
        spaced(dl, W / 2, H * .8, '@oasis.prata', jost(int(W * .034), 300), ink + (int(255 * e2),), W * .004)
        spaced(dl, W / 2, H * .8 + W * .055, 'link na bio', jost(int(W * .024), 300), ink + (int(200 * e2),), W * .006)
        im.paste(lay, (0, 0), lay)
    return im

# ======================= 1. MATA VIVA (suave, fundo vivo) =======================
def mata_viva(W, H, name, fotos, frase='Seu oásis de prata'):
    band = logo_band(W, H); fotos = [f for f in fotos if fits(f, W, H, band, (1.0, 1.05))]
    seg, fade, endd = 3.0, .7, 2.6; n = int((len(fotos) * seg + endd) * FPS)
    def frame(k):
        t = k / FPS; i = int(t // seg)
        if i >= len(fotos): return endcard(W, H, t - len(fotos) * seg)
        u = (t - i * seg) / seg
        im = shade(framed(fotos[i], W, H, t, 1.0 + .05 * u, band))
        if i + 1 < len(fotos) and t - i * seg > seg - fade:
            v = (t - i * seg - (seg - fade)) / fade
            nx = shade(framed(fotos[i + 1], W, H, t, 1.0, band)); im = Image.blend(im, nx, ease2(v))
        elif i + 1 == len(fotos) and t - i * seg > seg - fade:
            im = Image.blend(im, endcard(W, H, 0), ease2((t - i * seg - (seg - fade)) / fade))
        logo_on(im, W, H, 'w', 1.0 if i < len(fotos) else 0)
        if i == 0:
            e = ease((t - .5) / .8) * (1 - ease((t - 2.4) / .5))
            if e > 0:
                lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
                spaced(dl, W / 2, H * .74 + W * .12, frase.upper(), jost(int(W * .026), 400), (255, 255, 255, int(255 * e)), W * .012); im.paste(lay, (0, 0), lay)
        return im
    tot = n / FPS; ev = [(0, wind(tot), .55), (0, pad(tot), .5)] + [(i * seg + seg - fade, chime(880 if i % 2 else 1046.5), .35) for i in range(len(fotos))] + [(len(fotos) * seg, bell(), .5)]
    encode(frame, n, W, H, ev, f'{OUT}/{P}{name}.mp4')

# ======================= 2. ACELERA com fundo vivo =======================
def acelera_vivo(W, H, name, fotos, panels=('preto', 'musgo', 'padrao', 'osso')):
    seq = [14, 14, 12, 12, 10, 10, 9, 8, 8, 7, 7, 6, 6, 5, 5, 5, 4, 4, 4, 4, 3, 3, 3, 3, 3, 2, 2, 2, 2, 2, 2, 2]
    band = logo_band(W, H); fotos = [f for f in fotos if fits(f, W, H, band)]
    pat = Image.open('out/kit/oasis-prata-padrao-escuro.jpg').convert('RGB')
    cuts = np.cumsum([0] + seq); fin = int(FPS * 2.4); n = int(cuts[-1]) + fin; fi = 0; plan = []
    for i, c in enumerate(seq):
        if i % 4 == 3: plan.append(('p', panels[(i // 4) % len(panels)]))
        else: plan.append(('f', fotos[fi % len(fotos)])); fi += 1
    def frame(k):
        t = k / FPS
        if k >= cuts[-1]: return endcard(W, H, (k - cuts[-1]) / FPS)
        i = int(np.searchsorted(cuts, k, side='right') - 1); u = (k - cuts[i]) / seq[i]; kind, v = plan[i]
        if kind == 'f': im = shade(framed(v, W, H, t, 1.04 + .04 * u, band)); return logo_on(im, W, H, 'w')
        if v == 'padrao':
            s = 1 + .05 * u; im = pat.resize((int(pat.width * s * W / pat.width), int(pat.height * s * W / pat.width))); im = im.crop((0, 0, W, H)) if im.height >= H else im.resize((W, H))
            return logo_on(im, W, H, 'w')
        im = Image.new('RGB', (W, H), {'preto': PRETO, 'musgo': MUSGO, 'osso': OSSO}[v]); return logo_on(im, W, H, 'b' if v == 'osso' else 'w')
    ev = []
    for i, c in enumerate(cuts[1:-1]): ev += [(c / FPS - .05, swoosh(.18 + .2 * (seq[i] / 14)), .45), (c / FPS, click(), .55)]
    ev += [(0, wind(n / FPS), .25), (cuts[-1] / FPS - 1, riser(1), .7), (cuts[-1] / FPS, impact(), 1), (cuts[-1] / FPS + .05, bell(), .5)]
    encode(frame, n, W, H, ev, f'{OUT}/{P}{name}.mp4')

# ======================= 3. LOGO EM MOVIMENTO (6) =======================
def letters():
    L = LB; a = np.array(L)[..., 3]; cols = a.max(0) > 10; segs = []; ins = False
    for x, c in enumerate(cols):
        if c and not ins: s0 = x; ins = True
        if not c and ins: segs.append((s0, x)); ins = False
    if ins: segs.append((s0, len(cols)))
    return segs

def logo_anim(kind, W, H, dark=False, rgba=False):
    bg = PRETO if dark else OSSO; ink = (236, 234, 228) if dark else GRAF
    L = LW if dark else LB; lw = int(W * .64); Lg = rs(L, lw); M = MONO_B if dark else MONO_P
    segs = [(int(a * lw / L.width), int(b * lw / L.width) + 1) for a, b in letters()]
    ox, oy = (W - Lg.width) // 2, (H - Lg.height) // 2
    pal = [(PRETO, LW), (OSSO, LB), (MUSGO, LW), ((220, 221, 218), LB), (GRAF, LW), ((233, 223, 209), LB), (PRETO, LW)]
    dur = {'desenho': 5.0, 'padrao': 5.5, 'cores': 4.6, 'selo': 5.0, 'cortina': 4.4}[kind]; n = int(dur * FPS)
    ring_txt = None
    if kind == 'selo':
        R = int(W * .3); ring_txt = Image.new('RGBA', (2 * R + 80, 2 * R + 80), (0, 0, 0, 0)); txt = 'OÁSIS PRATA  ·  PRATA E ACESSÓRIOS  ·  '
        f = jost(int(W * .028), 400); c0 = ring_txt.width / 2; ang = -90
        per = 360 / len(txt)
        for ch in txt:
            g = Image.new('RGBA', (60, 60), (0, 0, 0, 0)); ImageDraw.Draw(g).text((30, 30), ch, font=f, fill=ink + (255,), anchor='mm')
            g = g.rotate(-(ang + 90), resample=Image.BICUBIC); x = c0 + (R - 25) * math.cos(math.radians(ang)); y = c0 + (R - 25) * math.sin(math.radians(ang))
            ring_txt.paste(g, (int(x - 30), int(y - 30)), g); ang += per
    pat_cells = [(x, y, np.random.default_rng(int((x + 5) * 31 + y + 5)).random() * 360) for y in range(-1, 12) for x in range(-1, 8)]
    def frame(k):
        t = k / FPS
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0) if rgba else bg + (255,)); d = ImageDraw.Draw(im)
        if kind == 'desenho':
            # Á grande se desenha (varredura diagonal), encolhe e vira a letra da logo; as outras letras sobem
            big = rs(M, W * .5); e = ease(t / 1.4)
            mask = Image.new('L', big.size, 0); dm = ImageDraw.Draw(mask); r = (big.width + big.height) * e
            dm.polygon([(0, 0), (r, 0), (0, r)], fill=255); bm = big.copy(); bm.putalpha(Image.fromarray(np.minimum(np.array(big.getchannel('A')), np.array(mask))))
            s2 = ease((t - 1.8) / .9)
            ax0, ax1 = segs[1]; tgt_w = (ax1 - ax0) * 1.0; tw = big.width + (tgt_w * big.width / big.width * (M.width / M.width) - big.width) * s2
            cur = rs(bm, max(10, big.width * (1 - s2) + (Lg.height / big.height * big.width) * s2))
            cx = W / 2 * (1 - s2) + (ox + (ax0 + ax1) / 2) * s2; cy = H / 2 * (1 - s2) + (oy + Lg.height / 2) * s2
            if t < 2.75: paste_c(im, cur, cx, cy)
            for i, (a0, a1) in enumerate(segs):
                st = 2.2 + i * .1; e3 = ease((t - st) / .5)
                if t >= 2.75 and i == 1: e3 = 1
                if e3 <= 0 or (i == 1 and t < 2.75): continue
                pc = Lg.crop((a0, 0, a1, Lg.height)); pc.putalpha(pc.getchannel('A').point(lambda v: int(v * e3)))
                im.paste(pc, (ox + a0, oy + int((1 - e3) * 40)), pc)
        elif kind == 'padrao':
            s = ease((t - 2.4) / 1.4); step = W / 6; mono = rs(M, step * .32)
            for x, y, r0 in pat_cells:
                rot = r0 * (1 - ease(t / 2.2)); z = 1 + 3 * s
                px = W / 2 + (x * step + (step / 2 if y % 2 else 0) - W / 2) * z; py = H / 2 + (y * step - H / 2) * z
                op = (1 - s) * .55
                if op > .01 and -200 < px < W + 200 and -200 < py < H + 200:
                    g = rs(mono, mono.width * z).rotate(rot, expand=True, resample=Image.BICUBIC); paste_c(im, g, px, py, op)
            e = ease((t - 3.2) / .9)
            if e > 0: paste_c(im, Lg.filter(ImageFilter.GaussianBlur((1 - e) * 12)) if e < 1 else Lg, W / 2, H / 2, e)
        elif kind == 'cores':
            i = min(int(t / .55), len(pal) - 1); b, l = pal[i]
            im = Image.new('RGBA', (W, H), b + (255,)); paste_c(im, rs(l, lw), W / 2, H / 2)
            if t > 3.6:
                lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); e = ease((t - 3.6) / .6)
                spaced(ImageDraw.Draw(lay), W / 2, H / 2 + Lg.height / 2 + W * .06, 'PRATA E ACESSÓRIOS', jost(int(W * .026), 400), (236, 234, 228, int(255 * e)), W * .012); im.paste(lay, (0, 0), lay)
        elif kind == 'selo':
            R = int(W * .3); e = ease(t / 1.4)
            d.arc([W / 2 - R, H / 2 - R, W / 2 + R, H / 2 + R], -90, -90 + 360 * e, fill=ink, width=3)
            d.arc([W / 2 - R + 50, H / 2 - R + 50, W / 2 + R - 50, H / 2 + R - 50], 90, 90 + 360 * ease((t - .3) / 1.4), fill=ink, width=1)
            e2 = ease((t - 1.0) / .8)
            if e2 > 0:
                rt = ring_txt.rotate(-t * 25, resample=Image.BICUBIC); paste_c(im, rt, W / 2, H / 2, e2)
            e3 = (t - 1.8) / .5
            if e3 > 0:
                sc = 1 + .12 * math.sin(min(e3, 1) * math.pi) if e3 < 1 else 1
                paste_c(im, rs(M, W * .17 * sc), W / 2, H / 2, min(1, e3 * 2))
        elif kind == 'cortina':
            paste_c(im, Lg, W / 2, H / 2)
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); spaced(ImageDraw.Draw(lay), W / 2, H / 2 + Lg.height / 2 + W * .06, 'PRATA E ACESSÓRIOS', jost(int(W * .026), 400), ink + (255,), W * .012); im.paste(lay, (0, 0), lay)
            e = ease((t - .6) / 1.5); top = int(H * (1 - e) - H * .0)
            panel = PRETO if not dark else OSSO
            d2 = ImageDraw.Draw(im); d2.rectangle([0, 0, W, top], fill=panel + (255,))
            if top > 0 and top < H:
                ml = rs(MONO_B if not dark else MONO_P, W * .07); paste_c(im, ml, W / 2, top - W * .12) if top > W * .2 else None
        return im if rgba else im.convert('RGB')
    ev = {'desenho': [(0, swoosh(1.2), .5), (1.8, swoosh(.6, False), .5)] + [(2.2 + i * .1, click(), .4) for i in range(len(segs))] + [(2.9, impact(), .7), (3.0, bell(), .4)],
          'padrao': [(0, swoosh(2.2), .45), (2.4, riser(1.0), .6), (3.3, impact(), .8), (3.4, bell(), .4)],
          'cores': [(i * .55, click(), .5) for i in range(len(pal))] + [(3.6, bell(), .45)],
          'selo': [(0, swoosh(1.4), .45), (1.0, riser(.8), .4), (1.8, pop(), .8), (1.85, impact(), .6), (2.0, chime(), .4)],
          'cortina': [(.6, swoosh(1.5), .6), (2.0, impact(), .7), (2.1, bell(), .45)]}[kind]
    tag = f"logo-{kind}{'-escuro' if dark else ''}"
    fmt = '' if H == 1920 else '-4x5'
    if rgba: encode(frame, n, W, H, None, f'{OUT}/{P}{tag}-transparente.webm', rgba=True)
    else: encode(frame, n, W, H, ev, f'{OUT}/{P}{tag}{fmt}.mp4')

# ======================= 4. GRADE 3x3 =======================
def grade(W, H, name, fotos):
    cw, ch = W // 3, H // 3
    pool = fotos + ['f02', 'f09', 'f10', 'f12', 'f14', 'f16', 'f18', 'f20', 'f27', 'f32', 'f36', 'f38', 'f40', 'f47', 'f50', 'f52']
    fotos = [f for i, f in enumerate(pool) if f not in pool[:i] and fits(f, cw, ch, ch - 20)][:9]
    cells = {}
    def cell(f, t, bw=False):
        im = framed(f, cw, ch, t, 1.02, ch - 20)
        return im.convert('L').convert('RGB') if bw else im
    order = [4, 0, 8, 2, 6, 1, 7, 3, 5]; T_in, T_col, T_zoom = 2.2, 4.2, 5.2
    cuts_f = [fotos[i % len(fotos)] for i in (4, 0, 2, 6, 8, 5)]; cut_t = 5.2; cut_d = [.45, .38, .32, .26, .22, .2]
    band = logo_band(W, H); end_t = cut_t + sum(cut_d); n = int((end_t + 2.6) * FPS)
    def frame(k):
        t = k / FPS
        if t >= end_t: return endcard(W, H, t - end_t)
        if t >= cut_t:
            acc = cut_t
            for f, dd in zip(cuts_f, cut_d):
                if t < acc + dd:
                    if not fits(f, W, H, band): f = fotos[4]
                    im = shade(framed(f, W, H, t, 1.05, band)); u = (t - acc) / dd
                    if u < .25: im = im.filter(ImageFilter.GaussianBlur(10 * (1 - u / .25)))
                    return logo_on(im, W, H)
                acc += dd
        if t < .8:
            im = shade(framed(fotos[4], W, H, t, 1.0, band, bw=True)); logo_on(im, W, H, 'w')
            if t > .5: im = Image.blend(im, Image.new('RGB', (W, H), OSSO), ease((t - .5) / .3))
            return im
        im = Image.new('RGB', (W, H), OSSO)
        for j, idx in enumerate(order):
            if t < .8 + .2 * j: continue
            col = t > T_in + (T_col - T_in) * j / 9
            c = cell(fotos[idx], t, not col); x, y = (idx % 3) * cw, (idx // 3) * ch
            e = ease((t - .8 - .2 * j) / .35); c2 = rs(c.convert('RGBA'), cw * (.85 + .15 * e)); im.paste(c2.convert('RGB'), (int(x + (cw - c2.width) / 2), int(y + (ch - c2.height) / 2)))
        d = ImageDraw.Draw(im)
        for i in (1, 2): d.line([(i * cw, 0), (i * cw, H)], fill=OSSO, width=6); d.line([(0, i * ch), (W, i * ch)], fill=OSSO, width=6)
        if t > T_col:
            z = 1 + 2 * ease2((t - T_col) / (T_zoom - T_col)); cx, cy = W / 2, H / 2
            im = im.resize((int(W * z), int(H * z)), Image.BILINEAR); im = im.crop((int((im.width - W) / 2), int((im.height - H) / 2), int((im.width - W) / 2) + W, int((im.height - H) / 2) + H))
        return im
    ev = [(.8 + .2 * j, pop(), .5) for j in range(9)] + [(T_in + (T_col - T_in) * j / 9, click(), .4) for j in range(9)] + [(T_col, riser(1), .5)]
    acc = cut_t
    for dd in cut_d: ev += [(acc, swoosh(.2), .5), (acc, click(), .5)]; acc += dd
    ev += [(end_t, impact(), .9), (end_t, bell(), .45), (0, wind(n / FPS), .2)]
    encode(frame, n, W, H, ev, f'{OUT}/{P}{name}.mp4')

# ======================= 5. ROLETA =======================
def roleta(W, H, name, fotos, pick, rotulo):
    cols, rows = 3, 4; m = 40; top = 270; cw = (W - 2 * m) // cols; ch = int(cw * 1.04)
    cells = [(m + (i % cols) * cw, top + (i // cols) * ch) for i in range(cols * rows)]
    pool = fotos + ['f21', 'f24', 'f25', 'f28', 'f36', 'f38', 'f40', 'f50', 'f02', 'f09', 'f10', 'f14']
    fotos = [f for i, f in enumerate(pool) if f not in pool[:i] and fits(f, cw - 12, ch - 12, ch - 30, (1.02,))][:12]
    assert pick in fotos
    thumbs = {}
    def th(f, bw):
        key = (f, bw)
        if key not in thumbs: thumbs[key] = framed(f, cw - 12, ch - 12, 0, 1.02, ch - 30, live=False, bw=bw)
        return thumbs[key]
    # sequência de destaques desacelerando até `pick`
    steps = []; tt = 0; dly = .07; k = 0; target = fotos.index(pick)
    while True:
        steps.append((tt, k % 12)); tt += dly; dly *= 1.09; k += 1
        if dly > .5 and k % 12 == target: steps.append((tt, target)); break
    t_sel = tt + .4; t_full = t_sel + .6; t_all = t_full + 2.6; t_end = t_all + 2.4; n = int((t_end + 2.4) * FPS)
    band = logo_band(W, H)
    def frame(k):
        t = k / FPS
        if t >= t_end: return endcard(W, H, t - t_end)
        if t_full <= t < t_all:
            im = shade(framed(pick, W, H, t, 1.0 + .03 * (t - t_full), band)); logo_on(im, W, H)
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); e = ease((t - t_full) / .5)
            spaced(dl, W / 2, H * .74 + W * .11, f'ESCOLHIDO ✓  {rotulo.upper()}', jost(int(W * .028), 400), (255, 255, 255, int(255 * e)), W * .01); im.paste(lay, (0, 0), lay)
            return im
        im = Image.new('RGB', (W, H), OSSO); d = ImageDraw.Draw(im)
        allc = t >= t_all
        cur = max([s for s in steps if s[0] <= t], default=(0, -1))[1] if t < t_full else target
        for i, (x, y) in enumerate(cells):
            on = allc or i == cur
            im.paste(th(fotos[i], not on), (x + 6, y + 6))
            if i == cur and not allc: d.rectangle([x + 2, y + 2, x + cw - 2, y + ch - 2], outline=PRETO, width=6)
        f1 = corm(int(W * .085)); txt = 'Qual é a sua?' if not allc else 'Ou leva todas?'
        d.text((W / 2, 170), txt, font=f1, fill=PRETO, anchor='mm')
        lg = rs(LB, W * .3); paste_c(im, lg, W / 2, top + rows * ch + 100)
        return im
    ev = [(s, click(), .5) for s, _ in steps] + [(t_sel, impact(), .7), (t_full, swoosh(.4), .5), (t_all, chime(), .5), (t_end, bell(), .45), (0, pad(n / FPS), .4)]
    encode(frame, n, W, H, ev, f'{OUT}/{P}{name}.mp4')

# ======================= 6. TECLADO =======================
def teclado(W, H, name, itens):
    """Teclado do celular: cada tecla vira a foto redonda de uma peça (som de discar), liga, peças em tela cheia com o nome."""
    keys = [1, 2, 3, 4, 5, 6, 7, 8, 9, '*', 0, '#']; R = int(W * .105); gx = W * .22; gy = W * .23; x0 = W / 2 - gx; y0 = H * .36
    pos = [(x0 + (i % 3) * gx, y0 + (i // 3) * gy) for i in range(12)]
    press = [0, 4, 8, 1, 6, 2, 10, 5, 3, 7][:len(itens) + 3]
    circ = {}
    def circle(f):
        if f not in circ:
            im = framed(f, 2 * R, 2 * R, 0, 1.0, 2 * R - 10, live=False).convert('RGBA')
            mk = Image.new('L', im.size, 0); ImageDraw.Draw(mk).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255); im.putalpha(mk); circ[f] = im
        return circ[f]
    t_key = .35; t_call = .6 + len(press) * t_key + .3; t_show = t_call + 1.6; per = 1.4; t_end = t_show + per * len(itens); n = int((t_end + 2.4) * FPS)
    photos = [c for c, f, _ in itens]; band = logo_band(W, H)
    def frame(k):
        t = k / FPS
        if t >= t_end: return endcard(W, H, t - t_end, dark=True)
        if t >= t_show:
            i = int((t - t_show) // per); _, f, nm = itens[i]; u = (t - t_show - i * per) / per
            im = shade(framed(f, W, H, t, 1.02 + .04 * u, band)); logo_on(im, W, H)
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.text((W / 2, H * .74 + W * .18), nm, font=corm(int(W * .07), True), fill=(255, 255, 255, int(255 * ease(u / .2))), anchor='mm'); im.paste(lay, (0, 0), lay)
            return im
        im = Image.new('RGB', (W, H), (16, 16, 15)); d = ImageDraw.Draw(im)
        d.text((W / 2, H * .17), 'Oásis', font=corm(int(W * .1)), fill=(236, 234, 228), anchor='mm')
        dial = ''.join(str(keys[p]) for j, p in enumerate(press) if t > .6 + j * t_key)
        d.text((W / 2, H * .24), dial or ' ', font=jost(int(W * .06), 300), fill=(200, 198, 192), anchor='mm')
        for i, (x, y) in enumerate(pos):
            j = press.index(i) if i in press else None
            pressed = j is not None and t > .6 + j * t_key and j < len(photos)
            if pressed:
                e = ease((t - .6 - j * t_key) / .25); c = circle(photos[j]); paste_c(im, rs(c, 2 * R * (.7 + .3 * e)), x, y)
            else:
                d.ellipse([x - R, y - R, x + R, y + R], fill=(52, 52, 50)); d.text((x, y), str(keys[i]), font=jost(int(W * .07), 300), fill=(236, 234, 228), anchor='mm')
        bx, by = W / 2, y0 + 4 * gy + 10; call = t > t_call
        d.ellipse([bx - R, by - R, bx + R, by + R], fill=(48, 164, 108) if not call or int(t * 4) % 2 else (70, 190, 130))
        d.text((bx, by), '✆', font=jost(int(W * .07), 400), fill='white', anchor='mm')
        if call: d.text((W / 2, by + R + 60), 'chamando a Oásis...', font=jost(int(W * .032), 300), fill=(200, 198, 192), anchor='mm')
        return im
    ev = [(.6 + j * t_key, dtmf(keys[p] if isinstance(keys[p], int) else 0), .6) for j, p in enumerate(press)]
    ev += [(t_call, ring(1.5), .7), (t_show, impact(), .7)] + [(t_show + i * per, swoosh(.3), .45) for i in range(len(itens))] + [(t_end, bell(), .5)]
    encode(frame, n, W, H, ev, f'{OUT}/{P}{name}.mp4')

# ======================= 7. VITRINE (modelos recortadas em carrossel) =======================
def vitrine(W, H, name, itens):
    cut = {}
    def person(f):
        if f not in cut:
            ph = Image.open(f'fotos/{f}.jpg').convert('RGB'); m = Image.open(f'out/masks/{f}.png').convert('L')
            m = Image.fromarray((binary_fill_holes(np.array(m) > 110) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))
            a = np.array(m).astype(float); hgt = a.shape[0]; fade = np.clip((hgt - np.arange(hgt)) / (hgt * .12), 0, 1)[:, None]
            m = Image.fromarray((a * fade).astype(np.uint8)); ph.putalpha(m); bb = m.getbbox(); cut[f] = ph.crop(bb)
        return cut[f]
    n_it = len(itens); per = 1.3; t_tap = per * n_it + .3; t_end = t_tap + 2.0; n = int((t_end + 2.4) * FPS)
    pat = Image.open('out/kit/oasis-prata-padrao-claro.jpg').convert('RGB').resize((W, W))
    bgimg = Image.new('RGB', (W, H), OSSO); [bgimg.paste(pat, (0, y)) for y in range(0, H, W)]
    bgimg = Image.blend(bgimg, Image.new('RGB', (W, H), OSSO), .55)
    def frame(k):
        t = k / FPS
        if t >= t_end: return endcard(W, H, t - t_end)
        pos = min(t / per, n_it - 1) if t < t_tap else n_it - 1
        pos = math.floor(pos) + ease2((pos - math.floor(pos)) / .55) if t < per * n_it else n_it - 1
        im = bgimg.copy()
        for i, (f, nm) in sorted(enumerate(itens), key=lambda x: -abs(x[0] - pos)):
            dlt = i - pos
            if abs(dlt) > 2.2: continue
            sc = 1 - .3 * min(abs(dlt), 1.5); p = person(f); hh = H * .6 * sc; pi = rs(p, p.width * hh / p.height)
            cx = W / 2 + dlt * W * .52; cy = H * .79 - hh / 2 - abs(dlt) * 60
            if abs(dlt) > .01:
                wh = Image.new('RGBA', pi.size, OSSO + (0,)); a = pi.getchannel('A').point(lambda v: int(v * .45)); pi = Image.composite(pi, Image.new('RGBA', pi.size, OSSO + (255,)), a)
                pi.putalpha(a)
            paste_c(im, pi, cx, cy)
        d = ImageDraw.Draw(im)
        d.rectangle([0, H * .78, W, H], fill=PRETO)
        ci = int(round(pos)); nm = itens[min(ci, n_it - 1)][1]
        d.text((W / 2, H * .82), nm, font=corm(int(W * .07), True), fill=(236, 234, 228), anchor='mm')
        lg = rs(LB, W * .34); paste_c(im, lg, W / 2, H * .09)
        # bolinha arrastando (na faixa escura, nunca sobre o corpo)
        bx = W * (.75 - .5 * ((t / per) % 1)) if t < per * n_it else W / 2; by = H * .9
        if t < t_tap: d.ellipse([bx - 22, by - 22, bx + 22, by + 22], fill=(255, 255, 255))
        else:
            e = ease((t - t_tap) / .5); d.rounded_rectangle([W * .2, H * .88, W * .8, H * .88 + 110], 55, fill=(244, 242, 237))
            d.text((W / 2, H * .88 + 55), 'Garanta a sua · link da bio', font=jost(int(W * .034), 400), fill=PRETO, anchor='mm')
            if t - t_tap < .4: d.ellipse([W / 2 - 40 * e, H * .88 + 55 - 40 * e, W / 2 + 40 * e, H * .88 + 55 + 40 * e], outline=(150, 150, 150), width=3)
        return im
    ev = [(i * per, swoosh(.5), .45) for i in range(n_it)] + [(t_tap, pop(), .8), (t_tap + .1, chime(), .4), (t_end, bell(), .45), (0, pad(n / FPS, (196, 246.9, 293.7)), .4)]
    encode(frame, n, W, H, ev, f'{OUT}/{P}{name}.mp4')

# ======================= 8. MANIFESTO (tipografia em movimento) =======================
def manifesto(W, H, name, fotos):
    words = ['Você', 'é', 'uma', 'pequena', 'região', 'fértil', 'em pleno', 'deserto.']
    t_w = .42; t1 = len(words) * t_w; frases = [('Isso é', 'Oásis.'), ('Prata que', 'acompanha.'), ('Brilho que', 'não pede licença.')]
    t_f = 1.25; t2 = t1 + len(frases) * t_f; serv = [('Alura', fotos[0]), ('Street', fotos[1]), ('Glow', fotos[2]), ('Aura', fotos[3]), ('Você.', fotos[4])]
    t_s = .55; t3 = t2 + len(serv) * t_s; n = int((t3 + 2.6) * FPS); band = logo_band(W, H)
    def frame(k):
        t = k / FPS
        if t >= t3: return endcard(W, H, t - t3, dark=True)
        if t < t1:
            i = int(t / t_w); dark = i % 2 == 0; im = Image.new('RGB', (W, H), PRETO if dark else OSSO); d = ImageDraw.Draw(im)
            u = (t - i * t_w) / t_w; fs = int(W * (.2 if len(words[i]) < 8 else .15))
            d.text((W / 2, H / 2), words[i], font=corm(fs, i % 3 == 2), fill=(236, 234, 228) if dark else PRETO, anchor='mm')
            by = H / 2 - fs * .9 - abs(math.sin(u * math.pi)) * 160; bx = W / 2 + (u - .5) * W * .3
            d.ellipse([bx - 16, by - 16, bx + 16, by + 16], fill=AREIA); return im
        if t < t2:
            i = int((t - t1) / t_f); a, b = frases[i]; u = (t - t1 - i * t_f) / t_f
            im = Image.new('RGB', (W, H), PRETO); d = ImageDraw.Draw(im)
            # luz que revela (cone)
            r = W * (.2 + .6 * ease(u / .4)); glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).ellipse([W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r], fill=60)
            im = Image.composite(Image.new('RGB', (W, H), (60, 60, 52)), im, glow.filter(ImageFilter.GaussianBlur(120))); d = ImageDraw.Draw(im)
            e = ease(u / .3); d.text((W / 2, H / 2 - 70), a, font=corm(int(W * .1)), fill=(236, 234, 228), anchor='mm')
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((W / 2, H / 2 + 60), b, font=corm(int(W * (.12 if len(b) < 12 else .085)), True), fill=(236, 234, 228, int(255 * ease((u - .2) / .3))), anchor='mm'); im.paste(lay, (0, 0), lay)
            return im
        i = int((t - t2) / t_s); w, f = serv[i]; u = (t - t2 - i * t_s) / t_s
        im = shade(framed(f, W, H, t, 1.03 + .04 * u, band)); d = ImageDraw.Draw(im)
        d.text((W / 2, H * .74), w, font=corm(int(W * .16), w.endswith('.')), fill=(255, 255, 255), anchor='mm'); return im
    ev = [(i * t_w, pop(), .55) for i in range(len(words))] + [(t1 + i * t_f, swoosh(.8), .5) for i in range(len(frases))] + [(t1 + i * t_f + .25, chime(660 + 110 * i), .3) for i in range(len(frases))]
    ev += [(t2 + i * t_s, click(), .6) for i in range(len(serv))] + [(t3 - 1, riser(1), .6), (t3, impact(), .9), (t3, bell(), .45)]
    encode(frame, n, W, H, ev, f'{OUT}/{P}{name}.mp4')

# ======================= 9. ENCERRAMENTO com @ =======================
def encerramento(W, H, name, foto):
    n = int(3.2 * FPS); band = logo_band(W, H)
    def frame(k):
        t = k / FPS; im = shade(framed(foto, W, H, t, 1.0 + .02 * t, band)).filter(ImageFilter.GaussianBlur(8 * ease(t / 1)))
        im = Image.blend(im, Image.new('RGB', (W, H), PRETO), .35 * ease(t / 1)); e = ease((t - .5) / .6)
        logo_on(im, W, H, 'w', e, cy=H / 2)
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); e2 = ease((t - .9) / .6)
        spaced(dl, W / 2, H / 2 + W * .14, '@oasis.prata', jost(int(W * .04), 300), (255, 255, 255, int(255 * e2)), W * .004)
        spaced(dl, W / 2, H / 2 + W * .21, 'PEÇAS NO LINK DA BIO', jost(int(W * .026), 400), (255, 255, 255, int(220 * e2)), W * .012)
        spaced(dl, W / 2, H / 2 + W * .29, 'WHATSAPP (21) 99182-0325', jost(int(W * .026), 400), (255, 255, 255, int(220 * e2)), W * .01); im.paste(lay, (0, 0), lay)
        return im
    encode(frame, n, W, H, [(0, wind(3.2), .3), (.5, swoosh(.5), .5), (.9, chime(), .45)], f'{OUT}/{P}{name}.mp4')

# ======================= lista do pack =======================
FOLHAS = ['f04', 'f27', 'f15', 'f20', 'f52', 'f09', 'f13', 'f47', 'f43', 'f02']
DONA = ['f52', 'f48', 'f50', 'f45', 'f51', 'f34', 'f33', 'f44', 'f47']
JOBS = {
 'mata-viva': lambda: mata_viva(1080, 1920, 'reels-mata-viva', FOLHAS[:7]),
 'mata-viva-4x5': lambda: mata_viva(1080, 1350, 'feed-mata-viva-4x5', FOLHAS[:6]),
 'mata-viva-dona': lambda: mata_viva(1080, 1920, 'reels-mata-viva-dona', DONA, 'Quem faz a Oásis'),
 'acelera': lambda: acelera_vivo(1080, 1920, 'reels-acelera-fotos', ['f04', 'f20', 'f15', 'f09', 'f27', 'f18', 'f02', 'f13', 'f16', 'f32', 'f43', 'f10', 'f34', 'f12', 'f14']),
 'acelera-4x5': lambda: acelera_vivo(1080, 1350, 'feed-acelera-4x5', ['f04', 'f20', 'f15', 'f09', 'f27', 'f18', 'f02', 'f13', 'f16', 'f32', 'f43', 'f10', 'f34', 'f12', 'f14']),
 'acelera-dona': lambda: acelera_vivo(1080, 1920, 'reels-acelera-dona', DONA),
 'acelera-claro': lambda: acelera_vivo(1080, 1920, 'reels-acelera-claro', ['f27', 'f02', 'f20', 'f36', 'f09', 'f40', 'f13', 'f38', 'f52', 'f42'], ('osso', 'padrao', 'osso', 'musgo')),
 'grade': lambda: grade(1080, 1920, 'reels-grade', ['f13', 'f20', 'f43', 'f37', 'f04', 'f52', 'f38', 'f27', 'f15']),
 'roleta': lambda: roleta(1080, 1920, 'reels-roleta', ['f37', 'f43', 'f23', 'f33', 'f15', 'f52', 'f18', 'f27', 'f26', 'f28', 'f44', 'f20'], 'f23', 'Bracelete duo'),
 'teclado': lambda: teclado(1080, 1920, 'reels-teclado', [('f23', 'f23', 'Bracelete duo'), ('f35', 'f35', 'Choker ondulada'), ('f41', 'f43', 'Colar veneziano'), ('f52', 'f52', 'Coleção Glow'), ('f17', 'f20', 'Coleção Alura'), ('f32', 'f32', 'Coleção Aura')]),
 'vitrine': lambda: vitrine(1080, 1920, 'reels-vitrine', [('f41', 'Colar veneziano'), ('f36', 'Choker ondulada'), ('f08', 'Coleção Alura'), ('f50', 'Coleção Glow'), ('f42', 'Mix de prata'), ('f10', 'Look branco')]),
 'manifesto': lambda: manifesto(1080, 1920, 'reels-manifesto', ['f20', 'f35', 'f52', 'f32', 'f48']),
 'encerramento': lambda: encerramento(1080, 1920, 'reels-encerramento', 'f27'),
}
for kd in ('desenho', 'padrao', 'cores', 'selo', 'cortina'):
    JOBS[f'logo-{kd}'] = (lambda kd=kd: logo_anim(kd, 1080, 1920))
    JOBS[f'logo-{kd}-4x5'] = (lambda kd=kd: logo_anim(kd, 1080, 1350))
JOBS['logo-desenho-transparente'] = lambda: logo_anim('desenho', 1080, 1920, rgba=True)
JOBS['logo-cortina-escuro'] = lambda: logo_anim('cortina', 1080, 1920, dark=True)

if __name__ == '__main__':
    names = sys.argv[1:] or list(JOBS)
    for nm in names: JOBS[nm]()
