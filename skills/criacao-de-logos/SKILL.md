---
name: criacao-de-logos
description: Skill de criação de design de logos da Stephany (padrão NYDE Creative) - vetoriza o logo, gera as variações monocromáticas em PNG e SVG, manual de marca com downloads, feed e carrossel 4:5 com mockups, logo em movimento, reels de identidade com som (estilo Acelera e tipografia em movimento) e um Acervo único com tudo. Use SOMENTE quando ela pedir explicitamente esta skill, com frases como "skill para criação de design de logos", "skill de criação de logos", "traz a skill de logos" ou "/criacao-de-logos". NÃO use automaticamente só porque ela mencionou logo, marca ou identidade visual; nesses casos responda normalmente sem carregar esta skill.
---

# Criação de design de logos (padrão NYDE)

Reproduz o que foi feito para a NYDE Creative: logo vetorizado, folha de variações monocromáticas com download e feed de apresentação. Exemplos do resultado em `exemplo/`.

## 0. Mini-entrevista (AskUserQuestion, uma vez)
- **Marca**: nome, arquivo do logo (PNG/JPG/SVG) e, se tiver, foto para a versão "sobre foto".
- **Paleta**: monocromática em cinzas (padrão NYDE: #F7F7F5, #ECEBE8, #D6D5D1, #9A9994, #57565A, #262628, #1C1C1D) ou tirar as cores do logo.
- **Monograma**: qual letra ou símbolo (na NYDE foi o arco do "n" com traço embaixo, redesenhado em vetor).
- **Entregas**: (a) folha de variações com download (recomendado), (b) feed de apresentação 4:5, (c) ambos.

## 1. Vetorizar o logo
`pip install potracer pillow numpy` e depois `python3 scripts/vectorize.py logo.png logo.svg`.
- Amplia 3x e traça com potrace; usa uma margem e descarta o contorno do fundo (que encosta nas bordas).
- Sempre confira renderizando o SVG num `<img>` dentro de uma página aberta com `file://` (setContent em about:blank não carrega arquivos locais). Veja se nenhuma letra sumiu.
- Se o logo vier em SVG, pule esta etapa.

## 2. Gerar os arquivos (scripts/gen.py)
Edite o topo: caminhos `B`, `A`, a paleta e as listas de nomes. Ele cria SVGs e um `jobs.json`; depois rode `node scripts/render_files.js .../jobs.json` para gerar os PNGs.
Conjunto padrão (nomes `marca-...`):
- Logo com fundo transparente, 3000 px de largura: preto, grafite, cinza e branco.
- Logo sobre fundo, arte 2400 × 1800: escuro no claro, branco no grafite, grafite no osso, preto na névoa, branco no preto, branco no grafite médio, cinza no escuro.
- Logo sobre foto, em JPG (só PNG/JPG, porque a foto é imagem).
- Monograma com e sem traço, preto e branco, 2048 px.
- Avatar em círculo grafite, selo em círculo vazado, ícone quadrado grafite e claro, favicon de 512 px.
Depois, junte tudo num .zip para a pasta do projeto.

## 3. Folha de variações (scripts/build.py)
HTML único com tudo embutido (fontes Jost e IBM Plex Mono em base64, logo como máscara SVG), com seções: 01 logo principal, versões com fundo, monograma, aplicações (avatar, selo, ícone, favicon), sobre foto, área de proteção e usos. Cada quadro tem botões **↓ PNG** e **↓ SVG** (função `tile(..., files=[...])`).
- **Importante, celular**: arquivo .html enviado por anexo abre como código no celular. Para ela ver e baixar no celular, publique como artifact (passo 4).

## 4. Publicar como link (artifact) com downloads
- Gere uma versão sem `<html><head>`: `<meta charset="utf-8"><title>…</title><style>…</style>` + corpo + script.
- Declare `capabilities: {downloads: true}`. Nos botões: `const dl = await claude.use("downloads")`; `fetch('dl/'+arquivo)` → `dl.save({filename, data: blob})`. Trate `declined` (não fazer nada), `host_unavailable`/`unavailable` (avisar para abrir no navegador), `rate_limited` (aguardar). Sem capacidade (`null`): abrir o arquivo em nova aba.
- Publique os arquivos em `files` como `dl/<nome>`. **.zip não pode ser publicado**: gere o "Baixar tudo" no navegador com JSZip (`scripts/jszip.min.js`, publicado junto; o CDN pode estar bloqueado no ambiente).
- Fundo claro explícito e `color-scheme: light`.
- Explique a ela: no iPhone abre o menu de compartilhar, e aí é só escolher "Salvar Imagem" ou "Salvar em Arquivos".

## 5. Feed de apresentação (opcional, scripts/posts.py + render_posts.js)
12 artes 1080 × 1350: padrão com o símbolo repetido em rotações aleatórias, símbolo, logo, cartões de visita, copos, fachada (placa redonda), caderno com caneta, frase, totem em cubo 3D, paleta, tipografia, papelaria. Mockups desenhados em HTML/CSS/SVG com granulado (feTurbulence) e sombras suaves; sem fotos.
- Troque nome, contatos, frase e paleta no topo das funções.
- Monte uma folha de conferência 3 colunas e revise: textos cobertos por outros elementos, sombras descoladas do objeto, peças escondidas.
- Publique uma prévia tipo perfil do Instagram (grade 3 colunas, toque abre a arte, "Salvar arte" e "Baixar todas" via JSZip).
- Dica para ela: no perfil, a última arte postada aparece primeiro; para o perfil ficar igual à prévia, poste de trás para frente (da 12 até a 1).

## 6. Logo em movimento (opcional, scripts/logo_motion.html + record_motion.js)
6 vídeos verticais 1080 × 1920, 30 fps, sem som, de 4 a 6 s: **desenho** (o arco do monograma se desenha e vira a logo), **máscara** (letras sobem uma a uma), **padrão** (arcos giram, se alinham e dão zoom até a logo), **cores** (passa pelas versões de cor e termina na principal), **selo** (anel se desenha, texto circular gira, monograma entra), **cortina** (painel sobe revelando a logo).
- Troque `PATH` (logo vetorizado), `ARCH` (monograma) e a paleta `C`. Separe o logo em `PARTS` (n, y, d, e, bar, cr) **pelos contornos do próprio path**: divida o `d` em subcaminhos (cada `M...Z`) e atribua cada um pela posição do centro do contorno (furos vão junto com a letra). Nunca recorte letras com retângulos: a borda do recorte aparece como uma linha fina no vídeo. A janela fixa `WIN` (um retângulo por parte, sem cortar a letra em repouso) cria o efeito de máscara.
- Para carrossel 4:5 use `logo_motion_4x5.html` + `record_motion_4x5.js jobs.json pasta_saida` (cada job: animação, nome do arquivo, número do slide, cor e rótulo).
- Não dê a uma função o mesmo nome de um id do HTML (o navegador cria variáveis globais pelos ids).
- Gravação: `node record_motion.js desenho mascara padrao cores selo cortina` (Playwright tira cada quadro com `frame(k,t)` e o ffmpeg junta em MP4 H.264). Revise com uma tira de quadros (ffmpeg -ss) antes de entregar.
- Publique uma página com os vídeos em loop (`autoplay muted loop playsinline`) e botão de salvar (mp4 é aceito pela capacidade downloads).

## 7. Carrossel da marca (até 20 slides, scripts/carrossel.py)
Formato 4:5 (1080 × 1350), no máximo 20 itens (limite do Instagram). Ordem que funcionou: capa ("uma marca, muitas formas.") → **por que o nome** (história da pessoa) → mosaico do sistema → principal/negativa → **versões parecidas agrupadas** (claras em faixas, escuras em faixas, monograma 2×2, aplicações 2×2) → sobre foto (logo na parte de baixo, nunca sobre o rosto) → mockups (padrão, cartões, copos, fachada, caderno, papelaria) → chamada final ("quer uma marca assim?").
- Pode misturar **vídeos** (as animações da etapa 6 refeitas em 4:5, com o rótulo do slide por cima) e imagens no mesmo carrossel.
- Nos mockups, a faixa da logo precisa de margem: confira se o padrão não invade nem corta letras (ex.: copo).
- Em posts avulsos (sequência de feed), **não coloque contador "02 / 09"**: ela pode postar em outra ordem. Em carrossel o "01 / 20" é opcional; pergunte.

## 8. Reels de identidade (scripts/reels/)
**Formato favorito dela: "Acelera"**: logo fixa no centro, fundo trocando a cada corte, cortes que começam em ~0,47 s e encurtam até ~0,07 s, terminando na assinatura. Sempre **com som de transição** e ofereça variações (escuro, claro, com fotos da pessoa).
- Cenas em `reel.html` (`show(k)`): fundo cinza com textos laterais, folha com luz do sol, pedra, app + barra de site, retrato desfocado, foto nítida, close do rosto, pôster preto, ícones com logo vazada, padrão escuro/claro, desenho técnico, holofote, "n" gigante, cartão preto/branco, parede, flashes de cor da paleta, assinatura final. Logo sempre na mesma posição (`.lg`).
- `shots.js` gera os PNG das cenas; `make2.py`/`make3.py` montam o vídeo (zoom leve em cada corte) e **criam o som com numpy** (swoosh de ruído filtrado em cada corte + clique, subida antes da assinatura, impacto grave com brilho). Som próprio, sem direitos autorais.
- **Reel manifesto / tipografia em movimento** (`kinetic2.html` + `krec2.js` + `ksound2.py`, canvas 1080 × 1920): palavras uma a uma com bolinha quicando (fundo alterna preto/osso) → pêndulo com frases em duas linhas, em que **a bolinha funciona como borracha** (no rastro dela aparece a frase nova, recortando pelo x da bolinha a cada meia oscilação) → cortina em leque → bolinha vira lâmpada e um cone de luz revela a frase principal → cortes rápidos com palavras (serviços) sobre os fundos (`bgshots.js` gera fundos sem logo) → partículas formam a logo → assinatura. Eventos de som exportados pela página (`EVENTS`).
- Escreva o texto com a **história e o negócio da pessoa** (nada de marcas de terceiros da referência). Confira palavras longas para não estourar a largura.
- Revise com tiras de quadros (ffmpeg -ss) antes de entregar; volume com `volumedetect` (pico ~ -1 dB).

## 9. Acervo (um lugar só para tudo, scripts/acervo_tpl.html + acervo_build.py)
Ela quer **tudo dentro de um único artifact**, sem mandar para outros links: página inicial com filtros (Marca, Instagram, Site e vendas, Skills) e cartões 4:5; cada cartão abre uma tela própria (#id) com grade de imagens/vídeos, visualizador com arrastar, legenda para copiar, "Salvar" e "Salvar todas na galeria". Converta posts para JPG q92 para caber (limite de 64 MB por publicação). A cada novo projeto, acrescente em `P` e republique no mesmo link.

## Salvar tudo no celular (sem zip)
Zip é ruim no iPhone. Ofereça **"Salvar todas na galeria"**: pré-carregue os arquivos como `File` e chame `navigator.share({files})` no toque (abre o menu do iPhone com "Salvar imagens/vídeos"); se não for possível, salve um por um com `downloads.save` em sequência, mostrando "Salvando 3 de 20…" e continuando de onde parou. Mantenha o .zip só como opção para computador.

## Estilo (preferências dela)
Minimalista chique, editorial, Jost light (300) com destaques em 500, letras espaçadas em caixa alta para rótulos, português sem travessão, nada de visual corporativo pesado.
