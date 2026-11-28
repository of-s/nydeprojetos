import os, json, glob
H = "/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad/hub2"
S = "/tmp/claude-0/-home-user-studio-lash/69ae0dcf-76e4-56e4-aa0b-45b13bc1d4ab/scratchpad"
os.chdir(H)
def ls(d, ext=None): return sorted(f for f in os.listdir(f"a/{d}") if not ext or f.split('.')[-1] in ext)
seq_caps = [c.split("\n\n", 1)[1].strip() for c in open(f"{S}/seqkit/legendas.txt").read().split("\n\n==========\n\n")]
seq_titles = [c.split("\n", 1)[0].split(" · ", 1)[1] for c in open(f"{S}/seqkit/legendas.txt").read().split("\n\n==========\n\n")]
capa_cap = """Edição Nº 01 ✨

Prazer, eu sou a Stephany, a mente por trás da NYDE Creative.

Eu sempre fui uma pessoa muito criativa. Daquelas que olham para qualquer coisa e já imaginam como ela poderia ser diferente, mais bonita, mais funcional.

Essa criatividade me levou longe: fui premiada em inovação e fiquei entre as 10 melhores da empresa em que trabalhava. Ali eu tive certeza de que isso está no meu sangue. E, mais do que isso, é uma das coisas que eu mais amo fazer.

Foi daí que nasceu a NYDE. Um lugar para transformar ideias em marcas, sites e presenças digitais que as pessoas lembram.

E agora eu estou aqui para mostrar para vocês um pouco desse meu mundo. Fica por perto, porque essa é só a primeira edição 🖤

📩 Orçamentos pelo link da bio

#nydecreative #designcomintencao #identidadevisual #branding #webdesign #criatividade #inovacao #empreendedorismofeminino #marcapessoal #designminimalista"""
def media(d, files, ratio):
    return [{"src": f"a/{d}/{f}", "name": f, "kind": "video" if f.endswith(".mp4") else "img"} for f in files]
# kit: pares png/svg
kit = []
ORD = lambda f: (["logo-preto","logo-grafite","logo-cinza","logo-branco","logo-escuro","logo-branco-fundo","logo-grafite-fundo","logo-preto-fundo","logo-cinza-fundo","logo-sobre","monograma","avatar","selo","icone","favicon"].index(next(k for k in ["logo-preto-fundo","logo-grafite-fundo","logo-cinza-fundo","logo-branco-fundo","logo-escuro","logo-sobre","logo-preto","logo-grafite","logo-cinza","logo-branco","monograma","avatar","selo","icone","favicon"] if k in f)), f)
for f in sorted(ls("kit", {"png", "jpg"}), key=ORD):
    base = f.rsplit(".", 1)[0]; svg = f"{base}.svg"
    label = base.replace("nyde-", "").replace("-", " ")
    kit.append({"src": f"a/kit/{f}", "name": f, "kind": "img", "label": label, "svg": f"a/kit/{svg}" if os.path.exists(f"a/kit/{svg}") else None})
marca_files = sorted(ls("carmarca"), key=lambda x: x.split('.')[0])
seen = {}
for f in marca_files: seen[f.split('.')[0]] = f if f.endswith('.mp4') or f.split('.')[0] not in seen else seen[f.split('.')[0]]
marca_order = [seen[k] for k in sorted(seen)]
P = [
 {"id": "reel-mockups", "area": "instagram", "kind": "Reel · 9 s com som", "title": "Reel “a marca em todo lugar”", "desc": "Seus mockups realistas em cortes que vão acelerando: outdoor, fachada, celular na mão, caneca, TV, moletom, app, notebook, jornal, ecobag, revista, cartão, metrô, garrafa, site, boné, recepção e papelaria.", "thumb": "t/reelmock.jpg", "ratio": "9/16", "items": media("reel", ["nyde-reel-mockups.mp4"], "9/16"), "caption": "A marca em todo lugar ✨\n\nDo outdoor à caneca, da fachada ao celular na sua mão. Uma identidade bem feita funciona em qualquer lugar e é reconhecida de longe.\n\nEssa é a NYDE Creative 🖤\n\nQuer ver a sua marca assim? Me chama pelo link da bio.\n\n#nydecreative #identidadevisual #branding #mockup #designcomintencao", "tip": "No estilo Acelera, com swoosh em cada corte e impacto na assinatura final."},
 {"id": "mockups", "area": "marca", "kind": "Mockups · 19 imagens", "title": "Mockups realistas", "desc": "A marca aplicada em outdoor, fachada, TV, jornal, revista, metrô, site, celular, recepção, papelaria, caneca, moletom, notebook, ecobag, cartão, garrafa e boné.", "thumb": "t/mockups.jpg", "ratio": "1/1", "items": media("mockups", sorted(__import__("os").listdir("a/mockups")), "1/1")},
 {"id": "reel-simbolo", "area": "instagram", "kind": "Reels · 2 versões com som", "title": "Reel do símbolo", "desc": "O “n” da NYDE no centro passando por objetos com luz de estúdio: mãos com o símbolo brilhando, celular na mão, xícara de café, notebook, tela cheia, sacola, crachá, pedra gravada e etiqueta, com cortes em negativo.", "thumb": "t/simbolo.jpg", "ratio": "9/16", "items": [dict(m, label=l) for m, l in zip(media("reel", ["nyde-reel-simbolo-v2.mp4", "nyde-reel-simbolo.mp4"], "9/16"), ["Iluminado · 9 s · mãos com o símbolo brilhando, celular na mão, café, notebook e tela cheia", "Original · 8 s · cartão, pedra, crachá, sacola, vidro e etiqueta"])], "caption": "Um símbolo, muitas formas ✨\n\nO “n” da NYDE foi pensado para funcionar em tudo: no papel, na tela, na embalagem, no crachá, na etiqueta e até gravado na pedra.\n\nÉ isso que uma identidade bem feita faz: aparece com a mesma força em qualquer lugar.\n\nQuer um símbolo assim para a sua marca? Me chama pelo link da bio 🖤\n\n#nydecreative #identidadevisual #branding #logodesign #simbolo #designcomintencao", "tip": "Já tem som: swoosh em cada corte, um ruído de falha nos cortes em negativo, um grave no brilho e um sino no final."},
 {"id": "reel-manifesto", "area": "instagram", "kind": "Reels · 2 versões com som", "title": "Reel manifesto", "desc": "Tipografia em movimento: palavras com a bolinha quicando, pêndulo, luz que revela a frase, cortes sobre fundos e partículas formando a logo.", "thumb": "t/manifesto.jpg", "ratio": "9/16", "items": [dict(m, label=l) for m, l in zip(media("reel", ["nyde-reel-criatividade.mp4", "nyde-reel-manifesto.mp4"], "9/16"), ["Criatividade · 21 s · sua história: sangue criativo, prêmio, família, filhos e serviços", "Intenção · 22 s · eu não faço só logos, eu crio marcas"])], "caption": "Criatividade está no meu sangue. 🖤\n\nPremiada em inovação, inspirada na minha família. O nome NYDE vem dos meus filhos, e carrega tudo o que me move: sonho, realização e vontade de ser mais.\n\nHoje eu transformo essa criatividade em sites, logos, marcas, posts e vídeos para quem quer ser lembrado.\n\nCriatividade é o meu jeito de ver o mundo. Vem ver o seu negócio por esse olhar? Link na bio ✨\n\n#nydecreative #criatividade #identidadevisual #branding #empreendedorismofeminino #designcomintencao", "tip": "Já tem som: quique da bolinha, balanço do pêndulo, clique da luz, cortes e impacto final. Se colocar música, deixe o volume baixo."},
 {"id": "reel-identidade", "area": "instagram", "kind": "Reels · 7 versões com som", "title": "Reels de identidade", "desc": "A logo fica no centro e o fundo troca no ritmo: sua foto, papel, pedra, app, site, desenho técnico e mais. Três versões rápidas com som de transição e a versão original.", "thumb": "t/reel.jpg", "ratio": "9/16", "items": [dict(m, label=l) for m, l in zip(media("reel", ["nyde-reel-acelera.mp4", "nyde-reel-acelera-escuro.mp4", "nyde-reel-acelera-claro.mp4", "nyde-reel-acelera-retrato.mp4", "nyde-reel-rapido.mp4", "nyde-reel-relampago.mp4", "nyde-reel-identidade.mp4"], "9/16"), ["Acelera · 9 s · a favorita", "Acelera escuro · 9 s · só cenas escuras", "Acelera claro · 9 s · só cenas claras", "Acelera retrato · 9 s · com destaque nas suas fotos", "Rápido · 12 s · corte a cada 0,27 s", "Relâmpago · 12 s · cortes de 0,17 s com flashes de cor", "Original · 14 s · sem som, para usar com música"])], "caption": "Cada detalhe pensado com intenção ✨\n\nUma marca não é só uma logo. É como ela aparece no papel, na tela, no site, no seu perfil e na vida real.\n\nEssa é a NYDE Creative. Do Brasil para o mundo 🖤\n\nQuer uma identidade assim para o seu negócio? Me chama pelo link da bio.\n\n#nydecreative #identidadevisual #branding #logodesign #motiondesign #designcomintencao", "tip": "As três primeiras já têm som de transição (swoosh em cada corte e um impacto na logo final). Toque no vídeo para ouvir. Se quiser música também, adicione no Instagram com o volume baixo."},
 {"id": "carrossel-marca", "area": "instagram", "kind": "Carrossel · 20 slides com vídeo", "title": "Carrossel da marca", "desc": "6 vídeos com a logo em movimento e 14 imagens: história do nome, variações e aplicações.", "thumb": "t/carmarca.jpg", "ratio": "4/5", "items": media("carmarca", marca_order, "4/5"), "caption": open(f"{S}/marcakit/legenda.txt").read(), "tip": "No Instagram: + › selecione do 01 ao 20 na ordem (fotos e vídeos juntos) e escolha uma música suave."},
 {"id": "logo-movimento", "area": "marca", "kind": "Vídeos · 9:16", "title": "Logo em movimento", "desc": "6 animações curtas da logo para Reels e Stories.", "thumb": "t/motion.jpg", "ratio": "9/16", "items": media("motion", ["nyde-logo-desenho.mp4","nyde-logo-mascara.mp4","nyde-logo-padrao.mp4","nyde-logo-cores.mp4","nyde-logo-selo.mp4","nyde-logo-cortina.mp4"], "9/16"), "tip": "Os vídeos não têm som: escolha a música no Instagram."},
 {"id": "carrossel-logo", "area": "instagram", "kind": "Carrossel · 20 slides", "title": "Carrossel criação de logo", "desc": "As variações da logo, mockups e o porquê do nome NYDE.", "thumb": "t/carlogo.jpg", "ratio": "4/5", "items": media("carlogo", ls("carlogo"), "4/5"), "caption": open(f"{S}/carkit/legenda.txt").read(), "tip": "No Instagram: + › selecione do 01 ao 20 na ordem."},
 {"id": "sequencia", "area": "instagram", "kind": "Posts · 9 artes", "title": "Posts de lançamento", "desc": "Apresentação, manifesto, serviços, como funciona, pacote, garantia e chamada final.", "thumb": "t/seq.jpg", "ratio": "4/5", "items": [dict(m, cap=seq_caps[i], label=f"{i+1:02d} · {seq_titles[i]}") for i, m in enumerate(media("seq", ls("seq"), "4/5"))], "tip": "A ordem é só uma sugestão: poste na sequência que preferir. Toque num post para ver e copiar a legenda dele."},
 {"id": "capa", "area": "instagram", "kind": "Imagem · 4:5", "title": "Capa de revista", "desc": "Sua foto com a logo da NYDE em estilo capa, edição Nº 01.", "thumb": "t/capa.jpg", "ratio": "4/5", "items": media("capa", ls("capa"), "4/5"), "caption": capa_cap},
 {"id": "feed-marca", "area": "marca", "kind": "Feed · 12 artes", "title": "Apresentação da marca", "desc": "Padrão, símbolo, cartões, copos, fachada, caderno, totem, paleta e tipografia.", "thumb": "t/feed.jpg", "ratio": "4/5", "items": media("feed", ls("feed"), "4/5")},
 {"id": "kit", "area": "marca", "kind": "Kit · 21 versões", "title": "Kit de marca", "desc": "Todas as versões da logo e do monograma. PNG em alta e SVG em vetor.", "thumb": "t/marca.jpg", "ratio": "1/1", "kit": True, "items": kit, "tip": "PNG serve para redes e documentos. SVG é vetor: use para gráfica, fachada e qualquer tamanho."},
 {"id": "site", "area": "vendas", "kind": "Site", "title": "Site NYDE Creative", "desc": "O site completo com animações, serviços, pacotes e contato pelo WhatsApp.", "thumb": "t/site.jpg", "site": "a/site/index.html"},
 {"id": "catalogo", "area": "vendas", "kind": "PDF · 15 páginas", "title": "Catálogo de serviços", "desc": "Serviços, valores de mercado, preços NYDE e pacotes, no formato de celular.", "thumb": "t/cat.jpg", "ratio": "120/213", "items": media("catalogo", ls("catalogo", {"jpg"}), "x"), "pdf": "a/catalogo/nyde-catalogo-de-servicos.pdf", "tip": "Para mandar a clientes, use o PDF (botão acima)."},
 {"id": "skill-logos", "area": "skills", "kind": "Skill", "title": "criacao-de-logos", "desc": "Vetoriza o logo, gera variações, manual com downloads, feed de mockups e logo em movimento. Abre só quando você pedir: “me traz a skill para criação de design de logos”.", "skill": True},
 {"id": "skill-animacoes", "area": "skills", "kind": "Skill", "title": "menu-de-animacoes", "desc": "Cardápio com 26 animações do site para escolher quando você pedir animações num projeto.", "skill": True},
]
import re as _re
if os.path.exists("live_base.json"):
    _lb = json.load(open("live_base.json")); _mine = {x["id"]: x for x in P}
    P = [x for x in P if x["id"] not in {y["id"] for y in _lb["projects"]}] + [_mine.get(y["id"], y) for y in _lb["projects"]]
tpl = open("hub_tpl.html").read()
if os.path.exists("live_base.json"): tpl = _re.sub(r'const AREAS = .*?;\n', lambda m: _lb["areas"], tpl, count=1)
out = tpl.replace("/*__DATA__*/[]", json.dumps(P, ensure_ascii=False).replace("</", "<\\/"))
open("index.html", "w").write(out)
files = {f"a/{d}/{f}": f"a/{d}/{f}" for d in os.listdir("a") for f in os.listdir(f"a/{d}")}
files.update({f"t/{f}": f"t/{f}" for f in os.listdir("t")}); files["thumb.png"] = "thumb.png"
json.dump(files, open("files.json", "w"))
print(len(files), "files", round(len(out)/1024), "KB")
