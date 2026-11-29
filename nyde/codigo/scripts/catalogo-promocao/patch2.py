import re
s = open('cat.html').read()
B = 'https://of-s.github.io/nydeprojetos/'

# --- posts: as artes mais bonitas de cada marca
old_posts = re.search(r'<div class="grid" style="grid-template-columns:1fr 1fr 1fr;margin-top:50px"><img src="img/post1\.jpg".*?</div>', s, re.S).group(0)
new_posts = '<div class="grid" style="grid-template-columns:1fr 1fr 1fr;margin-top:50px">' + ''.join(
    f'<img src="img/q{i}.jpg" style="aspect-ratio:4/5">' for i in range(1, 7)) + '</div>'
s = s.replace(old_posts, new_posts)
s = s.replace('Exemplos de projetos reais: Penteadeiras Coutinho, Nathalia Matos e WMI Beachwear.',
              'Exemplos de projetos reais: WMI Beachwear, Nathalia Matos e Penteadeiras Coutinho.')

# --- vídeos: quadros mais bonitos, cada um clicável
a = s.index('<!-- 6 VIDEOS -->')
b = s.index('<!-- 7 APP -->')
V = [('vw1', 'wmi/reels/wmi-reel-ei-ei-ei.mp4', 'WMI'), ('vw2', 'wmi/reels/wmi-reel-vitrine.mp4', 'WMI'),
     ('vw4', 'wmi/reels/wmi-reel-ei-ei-ei-3.mp4', 'WMI'), ('vw3', 'wmi/reels/wmi-reel-acelera-fotos.mp4', 'WMI'),
     ('vp', 'penteadeiras-coutinho/dl/penteadeiras-coutinho-reel-acelera-penteadeiras.mp4', 'Penteadeiras'),
     ('vn2', 'nyde/promo-inauguracao/nyde-reel-sua-marca-99.mp4', 'NYDE')]
tiles = ''.join(
    f'<div data-link="{B}{u}"><div class="play"><img src="img/{k}.jpg" style="aspect-ratio:4/5;object-position:50% 25%"></div>'
    f'<div style="font-size:20px;letter-spacing:.2em;text-transform:uppercase;color:#9A9994;margin-top:12px">{n} · ver vídeo</div></div>'
    for k, u, n in V)
videos = f'''<!-- 6 VIDEOS -->
<section class="pg" style="background:#1C1C1D;color:#F7F7F5">
 <div class="num" style="top:90px;-webkit-text-stroke-color:#3A3A3C">03</div>
 <div class="cap" style="color:#9A9994">O que você recebe</div>
 <h1>8 vídeos <b>da sua marca</b></h1>
 <p style="font-size:32px;font-weight:300;line-height:1.5;color:#D6D5D1;margin-top:30px"><b style="color:#F7F7F5;font-weight:500">6 vídeos da logo em movimento</b> para stories e reels, e <b style="color:#F7F7F5;font-weight:500">2 reels com som próprio</b> apresentando a sua marca.</p>
 <div class="grid" style="grid-template-columns:1fr 1fr 1fr;margin-top:46px;row-gap:30px">{tiles}</div>
 <div data-link="{B}nyde/app/#videos" style="display:inline-block;margin-top:44px;border:1.5px solid #F7F7F5;border-radius:60px;padding:22px 40px;font-size:32px;font-weight:500">Toque para ver todos os vídeos →</div>
 <div class="ft" style="border-color:#3A3A3C;color:#9A9994"><img src="img/nyde-logo-branco.png"><span>06</span></div>
</section>

'''
s = s[:a] + videos + s[b:]

# --- perguntas: mais simples, com exemplo embaixo
a = s.index('<!-- PERGUNTAS -->')
b = s.index('<!-- 9 CONDICOES -->')
Q = [('Sobre o seu negócio', [
        ('Qual é o nome da sua marca?', 'Do jeito que vai aparecer na logo.'),
        ('O que você vende?', 'Ex.: biquínis, bolos, cílios, consultoria.'),
        ('Quem compra de você?', 'Ex.: mulheres de 20 a 35 anos, noivas, empresas.')]),
     ('Sobre a sua marca', [
        ('Você já tem logo?', 'Se tiver, manda uma foto. Se não tiver, tudo bem.'),
        ('Quais cores você gosta?', 'E se tiver alguma que você não quer, me conta.'),
        ('Qual palavra combina com você?', 'Delicada, moderna, elegante, divertida ou simples.'),
        ('Tem um Instagram que você acha bonito?', 'Manda o @ que eu me inspiro.')]),
     ('Para os seus posts', [
        ('Qual é o seu @ do Instagram?', ''),
        ('Qual WhatsApp vai aparecer nos posts?', ''),
        ('Você tem site?', 'Se tiver, manda o link.'),
        ('Manda de 5 a 10 fotos', 'Suas, dos produtos ou do seu trabalho. Pode ser do celular.')])]
n = 0
blocks = ''
for t, qs in Q:
    rows = ''
    for q, ex in qs:
        n += 1
        exh = f'<div style="font-size:24px;font-weight:300;color:#57565A;margin-top:4px">{ex}</div>' if ex else ''
        rows += (f'<div style="display:flex;gap:22px;padding:13px 0;border-bottom:1px solid #D6D5D1">'
                 f'<span style="flex:none;width:44px;font-size:26px;font-weight:500;color:#9A9994;padding-top:3px">{n:02d}</span>'
                 f'<div><div style="font-size:31px;font-weight:400;line-height:1.3">{q}</div>{exh}</div></div>')
    blocks += f'<div class="cap" style="margin-top:28px;color:#1C1C1D">{t}</div>{rows}'
perg = f'''<!-- PERGUNTAS -->
<section class="pg" style="padding-top:100px">
 <div class="cap">Para começar</div>
 <h1 style="font-size:84px">me conta <b>sobre você</b></h1>
 <p class="l" style="margin-top:18px;font-size:30px">São respostas curtas. Pode mandar por texto ou áudio no direct.</p>
 {blocks}
 <div class="ft"><img src="img/nyde-logo-preto.png"><span>10</span></div>
</section>

'''
s = s[:a] + perg + s[b:]
open('cat.html', 'w').write(s)
print('ok', s.count('data-link'))
