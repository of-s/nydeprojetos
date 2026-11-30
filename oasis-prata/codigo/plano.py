"""Agenda: 3 sugestões por dia (Feed, Stories, Extra) de 29/11/2026 a 05/01/2027."""
import datetime as dt, json
P = 'oasis-prata-'
def plan():
    feed = [f'feed-{i:02d}' for i in range(1, 13)]; cont = [f'cont-{i:02d}' for i in range(1, 10)]
    pecas = ['vit-01', 'dona-02', 'decote-00', 'vit-02', 'vit-06', 'frase-01', 'decote-01', 'dona-01', 'frase-03', 'decote-02', 'glow-01', 'decote-04', 'frase-02', 'frase-05', 'vit-03', 'decote-06', 'frase-04', 'decote-08', 'frase-06', 'frase-07', 'vit-04', 'decote-03', 'frase-08', 'decote-05', 'decote-07'] + [f'pecas-{i:02d}' for i in range(1, 16)] + ['dona-04', 'glow-02', 'dona-03', 'dona-05']
    seq = []
    for i in range(22):
        if i < len(feed): seq.append(feed[i])
        if i < len(pecas): seq.append(pecas[i])
        if i < len(cont): seq.append(cont[i])
    pin = {'01/12': 'natal-01', '05/12': 'festa-04', '08/12': 'vit-05', '15/12': 'vit-05', '10/12': 'natal-02', '13/12': 'festa-02', '16/12': 'festa-09', '18/12': 'festa-03', '20/12': 'festa-01', '24/12': 'festa-05', '25/12': 'festa-01', '27/12': 'festa-07', '28/12': 'ano-01', '30/12': 'festa-08', '31/12': 'festa-06', '01/01': 'ano-02'}
    vids = ['reels-acelera-dona', 'reels-acelera-fotos', 'logo-revelando-claro', 'feed-acelera-4x5', 'logo-revelando-escuro', 'logo-revelando-4x5']
    out = []; d0 = dt.date(2026, 11, 29); si = 0; vi = 0; xi = 0
    for i in range(38):
        d = d0 + dt.timedelta(i); k = d.strftime('%d/%m'); wd = (d.weekday() + 1) % 7
        if k in pin: f = pin[k]
        else: f = seq[si % len(seq)]; si += 1
        if k in ('24/12', '25/12'): s = 'story-15'
        elif k in ('31/12', '01/01'): s = 'story-16'
        elif d.month == 12 and 18 <= d.day <= 23: s = 'story-18' if d.day % 2 else 'story-17'
        elif wd == 1: s = 'story-08'
        elif wd == 5: s = 'story-12'
        elif d.month == 12 and d.day <= 23 and i % 3 == 0: s = 'story-05'
        else: s = ['story-01', 'story-11', 'story-13', 'story-02', 'story-09', 'story-04', 'story-14', 'story-10', 'story-03'][i % 9]
        if wd in (3, 6) or i == 0:
            x = ('vid', vids[vi % len(vids)]); vi += 1
        else:
            x = ('img', cont[(xi * 4 + 2) % len(cont)]); xi += 1
            if x[1] == f: x = ('img', cont[(xi * 4 + 3) % len(cont)])
        out.append(dict(k=k, y=d.year, m=d.month - 1, d=d.day, wd=wd, items=[('img', f), ('img', s), x]))
    return out
if __name__ == '__main__': print(json.dumps(plan()[:3], indent=1))
