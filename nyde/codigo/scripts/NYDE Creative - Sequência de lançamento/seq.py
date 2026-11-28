import sys, os
sys.path.insert(0, "/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/feed")
import posts as F  # reaproveita base, logo, monograma, padrão (e regenera feed/html, sem problema)
from posts import P, BONE, MIST, STONE, GRAPH, INK, DARK, logo, mono, pattern
OUT = "/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/seq/html"; os.makedirs(OUT, exist_ok=True)
F.OUT = OUT
CSS = f"""
.pad{{position:absolute;inset:96px}}
.ey{{font-size:19px;letter-spacing:.4em;text-transform:uppercase}}
.n{{position:absolute;right:96px;top:96px;font-size:19px;letter-spacing:.3em}}
.h{{font-size:92px;line-height:1.02;letter-spacing:-.025em}}.h b{{font-weight:500}}
.foot{{position:absolute;left:96px;right:96px;bottom:84px;display:flex;justify-content:space-between;align-items:center;font-size:17px;letter-spacing:.32em;text-transform:uppercase}}
.p{{font-size:32px;line-height:1.5}}
"""
def frame(num, dark, inner, eyebrow):
    fg, sub = (P, STONE) if dark else (INK, STONE)
    return (f'<div class="pad" style="color:{fg}"><p class="ey" style="color:{sub}">{eyebrow}</p></div>'
            f'{inner}'
            f'<div class="foot" style="color:{sub}"><span>@nyde.creative</span>{mono(sub, 34, extra="")}</div>')
def pg(name, num, dark, eyebrow, inner, css=""):
    F.page(name, frame(num, dark, inner, eyebrow), css=CSS + css, bg=INK if dark else (BONE if num % 4 == 3 else P))

# 02 manifesto
pg("02-manifesto", 2, True, "manifesto", f'''<div style="position:absolute;left:96px;right:96px;top:420px;color:{P}" class="h">antes do bonito,<br><b>vem o porquê.</b></div>
<p class="p" style="position:absolute;left:96px;right:200px;top:760px;color:{MIST}">Cada projeto da NYDE começa pela intenção: quem você quer atrair, o que precisa transmitir e onde quer chegar.</p>''')

# 03 quem sou eu
pg("03-sobre", 3, False, "quem está por trás", f'''<div style="position:absolute;left:96px;right:96px;top:300px" class="h" >criatividade<br><b>está no meu<br>sangue.</b></div>
<p class="p" style="position:absolute;left:96px;right:140px;top:720px;color:{GRAPH}">Sempre fui muito criativa. Fui premiada em inovação, entre as <b style="font-weight:500;color:{INK}">10 melhores</b> da empresa em que trabalhava. Hoje, é isso que eu faço todos os dias.</p>
<p style="position:absolute;left:96px;top:1080px;font-size:30px;color:{INK}">Stephany Matos <span style="color:{STONE};font-size:18px;letter-spacing:.3em;margin-left:14px">CEO • FUNDADORA</span></p>''')

# 04 o que eu faço
items = ["Sites", "Landing pages", "Identidade visual", "Link na bio", "Catálogos digitais", "Convites e eventos", "Planilhas inteligentes", "Currículos e LinkedIn"]
lis = "".join(f'<li><span>{i+1:02d}</span>{t}</li>' for i, t in enumerate(items))
pg("04-servicos", 4, True, "o que eu faço", f'<ul class="sv">{lis}</ul>', css=f"""
.sv{{position:absolute;left:96px;right:96px;top:250px;list-style:none;color:{P}}}
.sv li{{display:flex;gap:34px;align-items:baseline;font-size:54px;letter-spacing:-.01em;padding:17px 0;border-bottom:1px solid rgba(247,247,245,.14)}}
.sv li span{{font-size:18px;letter-spacing:.2em;color:{STONE};width:40px}}""")

# 05 como funciona
steps = [("Conversa", "Dia 1", "Você conta sua ideia pelo WhatsApp."), ("Proposta", "Em até 24h", "Escopo, prazo e investimento. Sem surpresas."),
         ("Criação", "Até 7 dias úteis", "A primeira versão completa, com você acompanhando."), ("Ajustes e entrega", "Até 3 dias úteis", "Refinamos até você aprovar e colocamos no ar.")]
st = "".join(f'<div class="st"><span class="k">0{i+1}</span><div><p class="t">{a}<em>{w}</em></p><p class="d">{d}</p></div></div>' for i, (a, w, d) in enumerate(steps))
pg("05-como-funciona", 5, False, "como funciona", f'<div class="h" style="position:absolute;left:96px;top:220px;font-size:80px">do papel<br><b>para o ar.</b></div><div class="sts">{st}</div>', css=f"""
.sts{{position:absolute;left:96px;right:96px;top:520px}}
.st{{display:flex;gap:36px;padding:26px 0;border-top:1px solid #dcdbd7}}
.k{{font-size:20px;letter-spacing:.2em;color:{STONE};padding-top:10px}}
.t{{font-size:40px;color:{INK}}}.t em{{font-style:normal;font-size:17px;letter-spacing:.24em;text-transform:uppercase;color:{STONE};margin-left:20px}}
.d{{font-size:25px;color:{GRAPH};margin-top:6px}}""")

# 06 por que a NYDE
rs = [("Direto com a fundadora", "Você fala com quem cria. Sem intermediários."), ("Olhar de quem vende", "10 anos de mercado e vendas para o seu site converter, não só ficar bonito."), ("Pronto para o WhatsApp", "Tudo pensado para levar o cliente até a conversa.")]
r = "".join(f'<div class="r"><p class="t">{a}</p><p class="d">{b}</p></div>' for a, b in rs)
pg("06-por-que", 6, True, "por que a nyde", f'<div class="h" style="position:absolute;left:96px;top:220px;color:{P};font-size:80px">bonito é o<br><b>mínimo.</b></div><div class="rs">{r}</div>', css=f"""
.rs{{position:absolute;left:96px;right:96px;top:560px}}
.r{{padding:30px 0;border-top:1px solid rgba(247,247,245,.14)}}
.r .t{{font-size:42px;color:{P};font-weight:500}}.r .d{{font-size:26px;color:{MIST};margin-top:8px;line-height:1.45}}""")

# 07 pacote
pk = ["Logo", "Landing page de venda", "Site link na bio"]
pg("07-pacote", 7, False, "pacote em destaque", f'''<div class="card"><p class="tag">mais escolhido</p><p class="tt">negócio<br><b>no ar</b></p>
<p class="who">Para o pequeno negócio que precisa vender online.</p>
<ul>{"".join(f"<li>{x}</li>" for x in pk)}</ul>
<p class="old">de R$ 1.630</p><p class="pr">R$ 1.390</p></div>''', css=f"""
.card{{position:absolute;left:96px;right:96px;top:210px;bottom:180px;background:{INK};color:{P};border-radius:28px;padding:70px 64px}}
.tag{{display:inline-block;font-size:15px;letter-spacing:.3em;text-transform:uppercase;border:1px solid rgba(247,247,245,.3);border-radius:99px;padding:10px 18px;color:{MIST}}}
.tt{{font-size:86px;line-height:1;letter-spacing:-.02em;margin-top:40px}}.tt b{{font-weight:500}}
.who{{font-size:26px;color:{MIST};margin-top:22px}}
.card ul{{list-style:none;margin-top:38px}}.card li{{font-size:31px;padding:13px 0;border-top:1px solid rgba(247,247,245,.14)}}
.card li:before{{content:"+";color:{STONE};margin-right:18px}}
.old{{position:absolute;left:64px;bottom:168px;font-size:24px;color:{STONE};text-decoration:line-through}}
.pr{{position:absolute;left:64px;bottom:60px;font-size:76px;font-weight:500;letter-spacing:-.02em}}""")

# 08 garantia
pg("08-garantia", 8, True, "garantia", f'''<div style="position:absolute;left:96px;top:250px;color:{P};font-size:300px;font-weight:200;line-height:1;letter-spacing:-.04em">50<span style="font-size:120px">%</span></div>
<div class="h" style="position:absolute;left:96px;right:96px;top:600px;color:{P};font-size:72px">para começar.<br><b>o resto, só quando<br>você aprovar.</b></div>
<p class="p" style="position:absolute;left:96px;right:160px;top:960px;color:{MIST};font-size:28px">Ajustes até você aprovar o resultado final. O restante só é pago quando você estiver satisfeito com o resultado.</p>''')

# 09 CTA
pg("09-cta", 9, False, "vamos conversar?", f'''<div style="position:absolute;left:0;right:0;top:250px;display:flex;justify-content:center">{mono(INK, 230)}</div>
<div class="h" style="position:absolute;left:96px;right:96px;top:580px;text-align:center;font-size:84px">vamos tirar sua<br><b>ideia do papel?</b></div>
<div style="position:absolute;left:0;right:0;top:890px;display:flex;justify-content:center"><span style="background:{INK};color:{P};border-radius:999px;padding:26px 46px;font-size:22px;letter-spacing:.28em;text-transform:uppercase">chama no WhatsApp · link na bio</span></div>''')
print(sorted(os.listdir(OUT)))
