# Conteúdo novo da WMI (padrões aprovados da skill: estilos, humor, datas, educativos, stories, papelaria)
import json, html
E = html.escape
H = '#wmibeachwear #modapraia #biquini #verao2026'
BIO = '🛍️ Toca no link da bio pra garantir o seu. A gente envia pra todo o Brasil.'
def cap(*linhas, tag='#praia'):
    return '\n'.join(linhas) + '\n\n' + BIO + '\n\n' + H + ' ' + tag

CSS = '''
:root{--cream:#F4EEE8;--paper:#FBF8F5;--blue:#2E6E97;--deep:#1E4B68;--teal:#0791AA;--sky:#CFE3EE;--ink:#173A50}
*{box-sizing:border-box;margin:0}body{background:#777}
.p{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Jost,sans-serif;margin-bottom:20px;color:var(--deep)}
.s{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Jost,sans-serif;margin-bottom:20px;color:var(--deep)}
.k{width:1063px;height:591px;position:relative;overflow:hidden;font-family:Jost,sans-serif;margin-bottom:20px;color:var(--deep)}
.dk{background:var(--deep);color:var(--paper)}.lt{background:var(--cream)}.pp{background:var(--paper)}
.eye{font:400 20px Jost;letter-spacing:.42em;text-transform:uppercase}
.d{font-family:'Cormorant Garamond',serif;font-weight:400;line-height:1.02}.d i{color:var(--teal)}.dk .d i{color:var(--sky)}
.t{font:300 30px/1.45 Jost}
.rule{position:absolute;inset:34px;border:1px solid currentColor;opacity:.3}
.lg{position:absolute;left:50%;transform:translateX(-50%);bottom:76px}
.ph{background-size:cover;background-position:50% 22%}
.row{display:flex;align-items:center;gap:26px;padding:22px 0;border-bottom:1px solid rgba(46,110,151,.22);font:300 34px Jost}
.dk .row{border-color:rgba(207,227,238,.25)}
.ck{width:46px;height:46px;border-radius:50%;border:2px solid var(--teal);display:grid;place-items:center;color:var(--teal);font-size:24px;flex:none}
.bub{max-width:640px;padding:24px 30px;border-radius:34px;font:300 32px/1.35 Jost;margin:14px 0}
.bl{background:#fff;color:var(--deep);border-bottom-left-radius:8px}.br{background:var(--blue);color:#fff;margin-left:auto;border-bottom-right-radius:8px}
.phone{position:absolute;border-radius:52px;background:#0f1c24;padding:14px;box-shadow:0 30px 60px rgba(23,58,80,.3)}
.phone div{width:100%;height:100%;border-radius:40px;background-size:cover;background-position:50% 25%}
'''
P = []   # (id, kind, w, h, html, meta)
def add(i, cat, html_, n, capx=None, tip=None, kind='p'):
    P.append(dict(id=i, c=cat, k=kind, html=html_, n=n, cap=capx, tip=tip))
LOGO_D = '<img class="lg" src="lv-logo-profundo.webp" style="width:210px">'
LOGO_L = '<img class="lg" src="lv-logo-branco.webp" style="width:210px">'
def lg(dark, w=210, v='logo'):
    return f'<img class="lg" src="lv-{v}-{"branco" if dark else "profundo"}.webp" style="width:{w}px">'

# ---------- CONTEÚDO EDUCATIVO (da pesquisa) ----------
def lista(i, dark, eye, tit, itens, n, capx, num=False, v='logo'):
    cls = 'dk' if dark else 'lt'
    rows = ''.join(f'<div class="row"><span class="ck">{(k+1) if num else "✓"}</span>{E(t)}</div>' for k, t in enumerate(itens))
    add(i, 'conteudo' if i.startswith('edu') else 'estilos', f'''<div class="p {cls}"><div class="rule"></div>
<p class="eye" style="position:absolute;left:0;right:0;top:120px;text-align:center;color:var(--teal)">{E(eye)}</p>
<p class="d" style="position:absolute;left:100px;right:100px;top:180px;text-align:center;font-size:84px">{tit}</p>
<div style="position:absolute;left:130px;right:130px;top:{430 if len(itens)>4 else 470}px">{rows}</div>{lg(dark,190,v)}</div>''', n, capx)

lista('edu-tamanho', False, 'Antes de comprar', 'Acerta o <i>tamanho</i> de primeira',
      ['Dá uma olhada na tabela de medidas', 'Mede busto, cintura e quadril', 'Cada marca tem a sua modelagem', 'Ficou na dúvida? Chama no direct'],
      'Como acertar o tamanho',
      cap('Acerta o tamanho do biquíni de primeira 📏', 'Cada marca tem a sua modelagem, então a tabela de medidas é a sua melhor amiga. Mede busto, cintura e quadril e compara antes de escolher.', 'Ficou entre dois tamanhos? Chama a gente no direct que a gente te ajuda.', tag='#dicasdemoda'))
lista('edu-lavar', True, 'Cuidados', 'Seu biquíni dura <i>muito mais</i> assim',
      ['Enxágua logo depois da praia', 'Lava à mão, com sabão neutro', 'Não torce: enrola na toalha', 'Seca na sombra, deitadinho', 'Só guarda depois de bem seco'],
      'Como lavar o biquíni', cap('Quer que o seu biquíni aguente o verão inteiro (e o próximo)? ☀️', 'Enxágua logo depois da praia ou da piscina pra tirar o sal e o cloro, lava à mão com sabão neutro, não torce e deixa secar na sombra. Só guarda quando estiver bem sequinho.', 'Salva esse post pra não esquecer 💙', tag='#cuidados'), num=True)
add('edu-torcer', 'conteudo', f'''<div class="p lt"><div class="rule"></div>
<p class="eye" style="position:absolute;left:0;right:0;top:150px;text-align:center;color:var(--teal)">Dica de cuidado</p>
<p class="d" style="position:absolute;left:110px;right:110px;top:330px;text-align:center;font-size:118px">Nunca <i>torce</i><br>o seu biquíni</p>
<p class="t" style="position:absolute;left:170px;right:170px;top:720px;text-align:center">Torcer deforma o tecido e o bojo. Enrola numa toalha seca pra tirar o excesso de água.</p>{lg(False)}</div>''',
    'Nunca torça o biquíni', cap('Nunca torce o seu biquíni 🙅‍♀️', 'Torcer deforma o tecido, tira a elasticidade e pode amassar o bojo. O truque: enrola a peça numa toalha seca e aperta de leve.', 'Simples e faz toda a diferença.', tag='#cuidados'))
add('edu-mancha', 'conteudo', f'''<div class="p pp"><div class="rule"></div>
<p class="eye" style="position:absolute;left:0;right:0;top:120px;text-align:center;color:var(--teal)">Conversa de praia</p>
<div style="position:absolute;left:120px;right:120px;top:250px">
<div class="bub bl">Amiga, meu biquíni ficou com uma mancha amarela 😩</div>
<div class="bub br">Isso é protetor solar com cloro, acontece muito</div>
<div class="bub bl">E agora?</div>
<div class="bub br">Enxágua logo depois de usar e lava à mão com sabão neutro. Ajuda muito!</div></div>{lg(False)}</div>''',
    'Mancha amarela no biquíni', cap('Mancha amarela no biquíni? 😩', 'Geralmente é o protetor solar misturado com o cloro. O melhor é prevenir: enxágua logo depois de usar e lava à mão com sabão neutro.', 'Marca aquela amiga que precisa saber disso 👇', tag='#cuidados'))
add('edu-cortininha', 'conteudo', f'''<div class="p dk"><div style="position:absolute;inset:0" class="ph" ></div>
<div style="position:absolute;left:0;top:0;width:560px;height:1350px;background:url(p01.jpg) 50% 20%/cover"></div>
<div style="position:absolute;left:560px;right:0;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;padding:0 60px;text-align:center">
<p class="eye" style="color:var(--sky);font-size:16px">Tendência do verão</p><p class="d" style="font-size:86px;margin-top:24px">A volta da <i>cortininha</i></p>
<p class="t" style="margin-top:30px;font-size:26px">Minimalista, versátil e com acabamento moderno.</p><img src="lv-logo-branco.webp" style="width:170px;margin:46px auto 0"></div></div>''',
    'A volta da cortininha', cap('A cortininha voltou com tudo 💙', 'Minimalista, versátil e com acabamento moderno, ela tá entre as apostas da moda praia pro próximo verão. Na WMI tem em várias cores.', 'Qual cor é a sua? Conta aqui 👇', tag='#tendencia'))
lista('edu-viagem', True, 'Indo viajar?', 'Leva pelo menos <i>dois</i>', ['Um seca enquanto o outro vai pro mar', 'Mais fotos com looks diferentes', 'Dá pra misturar as peças'],
      'Leve dois biquínis na viagem', cap('Vai viajar? Leva pelo menos dois biquínis ✈️', 'Assim um seca enquanto o outro vai pro mar, e você ainda ganha mais foto com look diferente.', 'Já separou os seus?', tag='#ferias'))

# ---------- HUMOR (meme limpo na paleta) ----------
HU = [('Eu: vou só dar uma olhadinha no site', 'Eu, 5 minutos depois: 3 biquínis na sacola'),
      ('Previsão do tempo: 38 °C no Rio', 'Eu: de biquíni desde as 7 da manhã'),
      ('Ninguém:', 'Eu em dezembro: preciso de um biquíni novo pra cada praia'),
      ('Minha mala de viagem:', '2 shorts, 1 blusa e 7 biquínis'),
      ('O único acessório que nunca sai de moda:', 'a marquinha do biquíni'),
      ('Amiga: qual biquíni eu levo?', 'Eu: te mandando o link da WMI'),
      ('Biquíni novo', '= foto nova. É lei.'),
      ('Eu jurando que esse é o último biquíni do verão', 'Eu, cinco minutos depois: favoritando mais dois')]
for k, (a, b) in enumerate(HU):
    dark = k % 2 == 1
    add(f'humor-{k+1:02d}', 'humor', f'''<div class="p {'dk' if dark else 'lt'}"><div class="rule"></div>
<p class="eye" style="position:absolute;left:0;right:0;top:140px;text-align:center;color:{'var(--sky)' if dark else 'var(--teal)'}">Só quem ama verão</p>
<div style="position:absolute;left:120px;right:120px;top:300px;bottom:300px;display:flex;flex-direction:column;justify-content:center;text-align:center">
<p class="t" style="font-size:44px;opacity:.85">{E(a)}</p><div style="width:70px;height:1px;background:currentColor;opacity:.4;margin:44px auto"></div>
<p class="d" style="font-size:88px">{E(b)}</p></div>{lg(dark,180)}</div>''',
        f'Humor: {a[:28]}…', cap(f'{a} {b} 😅', 'Quem nunca? Marca aquela amiga que é assim 👇', tag='#humor'))

# ---------- DATAS (dezembro e janeiro) ----------
DT = [('01/12', 'dezembro', False, 'Dezembro', 'Dezembro <i>chegou</i>', 'E o calor veio junto. Bora escolher o biquíni das festas?'),
      ('18/12', 'contagem', True, 'Contagem', 'Faltam <i>7 dias</i> pro Natal', 'Ainda dá tempo de garantir o seu (ou o presente de alguém).'),
      ('20/12', 'presente', False, 'Presente de Natal', 'Um presente que <i>vai pra praia</i>', 'Biquíni é presente certeiro pra quem ama o verão.'),
      ('21/12', 'verao', True, 'Hoje começa', 'O <i>verão</i> chegou', 'A estação mais esperada do ano começou. Que venha muito sol!'),
      ('24/12', 'natal', False, 'Feliz Natal', 'Feliz <i>Natal</i>', 'Que o seu Natal seja leve, cheio de amor e com cheiro de verão.'),
      ('28/12', 'reveillon', True, 'Réveillon', 'Virada de <i>biquíni</i> por baixo', 'Do pé na areia ao primeiro mergulho do ano.'),
      ('31/12', 'virada', False, 'Último dia do ano', 'Que 2027 venha <i>com sol</i>', 'Obrigada por fazer parte do nosso ano. Feliz virada!'),
      ('01/01', 'ano-novo', True, 'Feliz 2027', 'Ano novo, <i>verão</i> inteiro pela frente', 'Que esse ano seja de muita praia.')]
for d, k, dark, eye, tit, t in DT:
    add(f'data-{k}', 'datas', f'''<div class="p {'dk' if dark else 'lt'}"><div class="rule"></div>
<p class="eye" style="position:absolute;left:0;right:0;top:150px;text-align:center;color:{'var(--sky)' if dark else 'var(--teal)'}">{E(eye)}</p>
<img src="lv-sol-{'branco' if dark else 'turquesa'}.webp" style="position:absolute;left:50%;transform:translateX(-50%);top:290px;width:240px;opacity:.9">
<p class="d" style="position:absolute;left:110px;right:110px;top:450px;text-align:center;font-size:108px">{tit}</p>
<p class="t" style="position:absolute;left:170px;right:170px;top:850px;text-align:center">{E(t)}</p>{lg(dark,200)}</div>''',
        f'{eye} · {d}', cap(tit.replace('<i>', '').replace('</i>', '') + ' ☀️', t, tag='#verao'))
    P[-1]['d'] = d

# ---------- ESTILOS (padrões aprovados) ----------
add('estilo-ligacao', 'estilos', f'''<div class="p dk">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,#1E4B68,#0F2C3E)"></div>
<p class="t" style="position:absolute;left:0;right:0;top:170px;text-align:center;opacity:.7;font-size:28px">chamada recebida</p>
<p class="d" style="position:absolute;left:0;right:0;top:230px;text-align:center;font-size:120px">Verão ☀️</p>
<p class="t" style="position:absolute;left:0;right:0;top:400px;text-align:center;font-size:30px;opacity:.85">"Já escolheu o biquíni?"</p>
<div style="position:absolute;left:50%;top:560px;transform:translateX(-50%);width:300px;height:300px;border-radius:50%;background:url(p19.jpg) 50% 18%/cover;box-shadow:0 0 0 10px rgba(207,227,238,.15)"></div>
<div style="position:absolute;left:0;right:0;top:990px;display:flex;justify-content:space-between;padding:0 190px"><div style="width:150px;display:flex;flex-direction:column;align-items:center;gap:22px"><div style="width:140px;height:140px;border-radius:50%;background:#E5484D;display:flex;align-items:center;justify-content:center"><div style="transform:rotate(135deg);display:flex"><svg viewBox="0 0 24 24" width="60" height="60" fill="#fff"><path d="M6.6 10.8c1.4 2.8 3.8 5.1 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg></div></div><p class="t" style="font-size:26px;opacity:.8;line-height:1">Recusar</p></div><div style="width:150px;display:flex;flex-direction:column;align-items:center;gap:22px"><div style="width:140px;height:140px;border-radius:50%;background:#34C759;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="60" height="60" fill="#fff"><path d="M6.6 10.8c1.4 2.8 3.8 5.1 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg></div><p class="t" style="font-size:26px;opacity:.8;line-height:1">Atender</p></div></div></div>''',
    'Ligação do verão', cap('O verão tá te ligando… vai atender? ☀️📞', 'Escolhe o seu biquíni e vem pro sol com a gente.', tag='#verao'))
lista('estilo-lembretes', False, 'Lembretes', 'Lembretes do <i>verão</i>', ['Passar protetor de 2 em 2 horas', 'Beber muita água', 'Biquíni novo pro fim de semana', 'Foto no pôr do sol do Arpoador'],
      'Lembretes do verão', cap('Lembretes do verão ✅', 'Protetor, água, biquíni novo e foto no pôr do sol. Qual você vai cumprir primeiro?', tag='#verao'))
lista('estilo-menu', True, 'Cardápio do verão', 'Escolha o <i>seu</i>', ['Minimal · cortininha clássica', 'Argola · detalhe dourado', 'Balconet · com aro', 'Tomara que caia · sem alça'],
      'Cardápio do verão', cap('Cardápio do verão 🍹', 'Minimal, Argola, Balconet ou Tomara que caia: qual tem mais a sua cara?', 'Conta aqui 👇', tag='#biquinis'), v='logo')
add('estilo-citacao', 'estilos', f'''<div class="p lt"><div class="rule"></div>
<p class="d" style="position:absolute;left:0;right:0;top:250px;text-align:center;font-size:220px;color:var(--teal);opacity:.5">“</p>
<p class="d" style="position:absolute;left:130px;right:130px;top:470px;text-align:center;font-size:98px;font-style:italic">O sol nasce para quem veste o verão.</p>{lg(False,200)}</div>''',
    'Frase da marca', cap('O sol nasce para quem veste o verão ☀️', 'Bom dia de praia pra você.', tag='#verao'))
add('estilo-conversa', 'estilos', f'''<div class="p lt"><div class="rule"></div>
<p class="eye" style="position:absolute;left:0;right:0;top:120px;text-align:center;color:var(--teal)">Grupo da praia</p>
<div style="position:absolute;left:120px;right:120px;top:250px">
<div class="bub bl">Gente, qual biquíni vocês vão usar sábado?</div><div class="bub br">Vou de Balconet Turquesa 💙</div>
<div class="bub bl">Tô entre o Minimal Black e o Argola Off White 😩</div><div class="bub br">Leva os dois, ué</div></div>{lg(False)}</div>''',
    'Conversa do grupo', cap('Todo grupo de amigas tem essa conversa 😂', 'E você, qual vai usar no fim de semana?', tag='#amigas'))
add('estilo-celulares', 'estilos', f'''<div class="p pp"><div class="rule"></div>
<p class="d" style="position:absolute;left:0;right:0;top:120px;text-align:center;font-size:84px">Qual é a <i>sua</i>?</p>
<div class="phone" style="left:80px;top:330px;width:290px;height:600px"><div style="background-image:url(p08.jpg)"></div></div>
<div class="phone" style="left:395px;top:290px;width:290px;height:640px"><div style="background-image:url(p42.jpg)"></div></div>
<div class="phone" style="left:710px;top:330px;width:290px;height:600px"><div style="background-image:url(p19.jpg)"></div></div>
<p class="eye" style="position:absolute;left:0;right:0;top:1010px;text-align:center;font-size:17px">Black · Royal · Turquesa</p>{lg(False,190)}</div>''',
    'Três celulares', cap('Black, Royal ou Turquesa? 💙', 'Vota aqui embaixo: qual você levaria pra praia? 👇', tag='#biquinis'))
add('estilo-revista', 'estilos', f'''<div class="p dk"><div style="position:absolute;inset:0;background:url(p42.jpg) 50% 20%/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,44,62,.55),transparent 30%,transparent 60%,rgba(15,44,62,.85))"></div>
<img src="lv-logotipo-branco.webp" style="position:absolute;left:50%;transform:translateX(-50%);top:90px;width:800px">
<p class="eye" style="position:absolute;left:80px;top:250px;font-size:17px">Edição verão 2027</p>
<p class="d" style="position:absolute;left:80px;right:80px;bottom:250px;font-size:96px">Do sol <i>ao mar</i></p>
<p class="t" style="position:absolute;left:80px;bottom:160px;font-size:26px">Tomara que Caia Argola Royal · coleção verão</p></div>''',
    'Capa de revista', cap('Edição verão 2027 📰', 'Do sol ao mar, com o Tomara que Caia Argola Royal.', tag='#verao'))
lista('estilo-mala', False, 'Checklist', 'Mala de <i>praia</i>', ['Biquíni (ou três)', 'Protetor solar', 'Chapéu e óculos', 'Saída de praia', 'Garrafinha de água'],
      'Mala de praia', cap('Checklist da mala de praia ✅', 'Biquíni (ou três), protetor, chapéu, saída e água. Esqueceu de algo?', 'Salva pra não esquecer 💙', tag='#praia'))

# ---------- STORIES (área segura: nada nos 250 px de cima e 300 de baixo) ----------
def st(i, dark, inner, n, tip, d=None):
    add(i, 'stories', f'<div class="s {"dk" if dark else "lt"}">{inner}</div>', n, None, tip, kind='s'); P[-1]['d'] = d
st('story-bom-dia', False, f'''<div style="position:absolute;inset:0;background:url(p19.jpg) 50% 20%/cover"></div><div style="position:absolute;inset:0;background:linear-gradient(transparent 40%,rgba(244,238,232,.9) 62%,rgba(244,238,232,.98))"></div>
<p class="d" style="position:absolute;left:80px;right:80px;bottom:420px;text-align:center;font-size:110px">Bom dia de <i>sol</i></p><img src="lv-logo-profundo.webp" style="position:absolute;left:50%;transform:translateX(-50%);bottom:330px;width:200px">''',
   'Bom dia de sol', 'Poste de manhã. Cole a figurinha de localização ou de clima.')
st('story-enquete', True, f'''<p class="eye" style="position:absolute;left:0;right:0;top:300px;text-align:center;color:var(--sky)">Enquete</p>
<p class="d" style="position:absolute;left:80px;right:80px;top:370px;text-align:center;font-size:96px">Qual você <i>levaria</i>?</p>
<div style="position:absolute;left:110px;top:620px;width:410px;height:620px;border-radius:30px;background:url(p08.jpg) 50% 22%/cover"></div>
<div style="position:absolute;right:110px;top:620px;width:410px;height:620px;border-radius:30px;background:url(p42.jpg) 50% 22%/cover"></div>
<div style="position:absolute;left:140px;right:140px;top:1320px;height:170px;border:2px dashed rgba(207,227,238,.5);border-radius:30px;display:grid;place-items:center;font:300 26px Jost;opacity:.7">cole a figurinha de enquete aqui</div>''',
   'Enquete: qual você levaria?', 'Cole a figurinha de enquete no espaço tracejado: "Black" e "Royal".')
st('story-caixinha', False, f'''<p class="d" style="position:absolute;left:80px;right:80px;top:380px;text-align:center;font-size:104px">Dúvidas sobre <i>tamanho</i>?</p>
<p class="t" style="position:absolute;left:150px;right:150px;top:700px;text-align:center">Manda aqui que a gente te ajuda a escolher.</p>
<div style="position:absolute;left:140px;right:140px;top:900px;height:330px;border:2px dashed rgba(46,110,151,.45);border-radius:30px;display:grid;place-items:center;font:300 26px Jost;opacity:.7">cole a caixinha de perguntas aqui</div>''',
   'Caixinha de perguntas', 'Cole a figurinha de perguntas no espaço tracejado.')
st('story-contagem', True, f'''<img src="lv-sol-branco.webp" style="position:absolute;left:50%;transform:translateX(-50%);top:420px;width:300px">
<p class="d" style="position:absolute;left:80px;right:80px;top:620px;text-align:center;font-size:110px">Contagem pro <i>Natal</i></p>
<div style="position:absolute;left:140px;right:140px;top:1000px;height:220px;border:2px dashed rgba(207,227,238,.5);border-radius:30px;display:grid;place-items:center;font:300 26px Jost;opacity:.7">cole a figurinha de contagem regressiva aqui</div>''',
   'Contagem pro Natal', 'Cole a figurinha de contagem regressiva com a data 25/12.', '18/12')
st('story-novidade', False, f'''<div style="position:absolute;left:0;right:0;top:0;height:1200px;background:url(p29.jpg) 50% 20%/cover"></div>
<p class="eye" style="position:absolute;left:0;right:0;top:1260px;text-align:center;color:var(--teal)">Novidade no site</p>
<p class="d" style="position:absolute;left:80px;right:80px;top:1320px;text-align:center;font-size:92px">Chegou <i>coleção nova</i></p>
<div style="position:absolute;left:300px;right:300px;top:1500px;height:90px;border:2px dashed rgba(46,110,151,.45);border-radius:45px;display:grid;place-items:center;font:300 22px Jost;opacity:.7">figurinha de link</div>''',
   'Novidade no site', 'Cole a figurinha de link com o endereço do site.')
st('story-provador', True, f'''<p class="eye" style="position:absolute;left:0;right:0;top:300px;text-align:center;color:var(--sky)">Provador</p>
<p class="d" style="position:absolute;left:80px;right:80px;top:370px;text-align:center;font-size:100px">Qual é o seu <i>tamanho</i>?</p>
<div style="position:absolute;left:160px;right:160px;top:700px">{''.join(f'<div class="row" style="justify-content:space-between"><b style="font-weight:500">{t}</b><span>meça busto, cintura e quadril</span></div>' for t in ['P','M','G','GG'])}</div>
<p class="t" style="position:absolute;left:140px;right:140px;top:1260px;text-align:center;font-size:28px">Confere a tabela de medidas no site ou chama no direct.</p>''',
   'Provador: qual é o seu tamanho', 'Use junto com a tabela de medidas do site.')
st('story-natal', False, f'''<img src="lv-sol-turquesa.webp" style="position:absolute;left:50%;transform:translateX(-50%);top:480px;width:300px">
<p class="d" style="position:absolute;left:80px;right:80px;top:700px;text-align:center;font-size:130px">Feliz <i>Natal</i></p><img src="lv-logo-profundo.webp" style="position:absolute;left:50%;transform:translateX(-50%);top:1100px;width:240px">''',
   'Feliz Natal', 'Poste nos dias 24 e 25/12.', '24/12')
st('story-2027', True, f'''<p class="d" style="position:absolute;left:80px;right:80px;top:560px;text-align:center;font-size:150px">Feliz <i>2027</i></p>
<p class="t" style="position:absolute;left:150px;right:150px;top:900px;text-align:center">Que venha um ano inteiro de sol.</p><img src="lv-logo-branco.webp" style="position:absolute;left:50%;transform:translateX(-50%);top:1080px;width:240px">''',
   'Feliz 2027', 'Poste nos dias 31/12 e 01/01.', '31/12')

# ---------- PAPELARIA (90 × 50 mm) ----------
K = []
def card(i, dark, inner):
    K.append(dict(id=i, html=f'<div class="k {"dk" if dark else "lt"}">{inner}</div>'))
card('cartao-fidelidade-frente', True, '<img src="lv-logo-branco.webp" style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:520px">')
card('cartao-fidelidade-verso', False, '<p class="eye" style="position:absolute;left:70px;top:60px;font-size:16px;color:var(--teal)">Cartão fidelidade</p><p class="d" style="position:absolute;left:70px;top:100px;font-size:54px">Junte os <i>sóis</i></p>' +
     '<div style="position:absolute;left:70px;right:70px;top:200px;display:grid;grid-template-columns:repeat(5,110px);gap:24px 60px;justify-content:center">' + ''.join('<div style="aspect-ratio:1;border-radius:50%;border:2px solid rgba(46,110,151,.35);display:grid;place-items:center"><img src="lv-sol-turquesa.webp" style="width:62%;opacity:.18"></div>' for _ in range(10)) + '</div>' +
     '<p class="t" style="position:absolute;left:70px;bottom:36px;font-size:19px;opacity:.75">Nome: ________________________</p><img src="lv-monograma-traco-profundo.webp" style="position:absolute;right:70px;bottom:36px;width:90px">')
card('cartao-cuidados-frente', False, '<img src="lv-logo-profundo.webp" style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:500px">')
card('cartao-cuidados-verso', True, '<p class="eye" style="position:absolute;left:70px;top:56px;font-size:16px;color:var(--sky)">Cuidados com o seu biquíni</p>' +
     '<div style="position:absolute;left:70px;right:70px;top:110px">' + ''.join(f'<p class="t" style="font-size:24px;padding:9px 0;border-bottom:1px solid rgba(207,227,238,.2)">{k+1}. {t}</p>' for k, t in enumerate(['Enxágua logo depois do mar ou da piscina', 'Lava à mão com sabão neutro', 'Não torce: enrola numa toalha seca', 'Seca na sombra, deitado', 'Só guarda depois de seco'])) + '</div>' +
     '<img src="lv-sol-branco.webp" style="position:absolute;right:70px;bottom:34px;width:110px;opacity:.8">')

doc = '<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=Jost:wght@300;400;500&display=swap"><style>' + CSS + '</style></head><body>'
for p in P: doc += p['html'].replace('class="p ', f'id="{p["id"]}" class="p ', 1).replace('class="s ', f'id="{p["id"]}" class="s ', 1)
for k in K: doc += k['html'].replace('class="k ', f'id="{k["id"]}" class="k ', 1)
doc += '<script>window.READY=1</script></body></html>'
open('conteudo.html', 'w').write(doc)
json.dump([{k: v for k, v in p.items() if k != 'html'} for p in P] + [{'id': k['id'], 'c': 'papelaria', 'k': 'k'} for k in K], open('conteudo.json', 'w'), ensure_ascii=False, indent=1)
print(len(P), 'artes +', len(K), 'cartões')
