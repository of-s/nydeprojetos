# Guia detalhado: pesquisas, imagens e vídeos (para sair tudo certo)

Este guia complementa o SKILL.md. Para cada entrega: **medidas**, **como fazer**, **textos**, **som** e **conferência antes de entregar**. Se algo daqui conflitar com um pedido dela na conversa, vale o pedido dela.

---

## Parte A. Pesquisas

### A1. Pesquisa do nicho (sempre, antes dos posts)
**Como fazer**
1. WebSearch em modo `standard` com 4 a 6 buscas em paralelo, em português: "[nicho] dúvidas mais comuns", "[nicho] o que as clientes procuram", "[nicho] tendências [ano]", "[nicho] Instagram ideias de conteúdo", "[serviço] cuidados depois", "[nicho] datas comemorativas". Use `extended` só se o resultado vier raso ou o nicho for muito específico.
2. Se ela mandar prints/perfis de referência, leia as imagens e anote: tipo de post, cores, frequência, o que engaja (comentários, salvamentos).
3. Nunca invente número (preço, estatística, quantidade de clientes). Sem fonte, não use.

**Entregável (resumo de 1 tela para ela aprovar)**
```
NICHO: ...            CIDADE/ALCANCE: ...
PÚBLICO: idade, quem é, onde está, o que valoriza
DORES (frases reais): "..." "..." "..."
DESEJOS (frases reais): "..." "..."
OBJEÇÕES: preço, medo de..., tempo...
SERVIÇOS/PRODUTOS e TERMOS CERTOS: ...
DATAS DO NICHO (próximos 60 dias): ...
CONCORRENTES (3 a 5): @... faz bem X / espaço livre: Y
PILARES (4 ou 5): educativo · bastidores · prova/resultado · humor/identificação · oferta
TOM DE VOZ: (ex.: próximo e elegante, "você", sem gíria pesada)
```
**Conferência**: as dores estão no jeito que a cliente fala (não em linguagem de marketing)? Os termos técnicos estão certos? As datas são reais para o ano corrente?

### A2. Pesquisa da marca da cliente
- Print do perfil do Instagram para confirmar o **@ exato**, a bio e o link (não confie em digitação).
- Site/loja: endereço, se tem catálogo, se os preços podem aparecer (padrão: **não mostrar preço** sem ela confirmar).
- Se for **reposicionamento**, guarde a logo antiga para o "antes e depois".

### A3. Pesquisa de imagens reais (fundos e mockups)
- Fonte: **Pexels**, baixando por ID: `https://images.pexels.com/photos/ID/pexels-photo-ID.jpeg?auto=compress&cs=tinysrgb&w=3000`. A busca do site é bloqueada neste ambiente; teste IDs e confira numa folha de contato antes de usar.
- IDs já testados e aprovados: céu com nuvens **531767**, céu azul com fios de nuvem **912110**, estrada de outono **1563356**, estrada na floresta com neblina **39811**, campo de lavanda **1166209**, mar/praia **15671947**. Mockups: tag **11485130**, ecobag **6787035**, cartões **8947637**, papel com pedras **4464438**, quadro na parede **6373755**.
- Sempre registrar em `creditos-fotos.txt` (link de cada foto). Foto que a cliente mandou de banco pago (Freepik, Shutterstock): avisar para ela conferir a licença.

---

## Parte B. Imagens

### Regras gerais (valem para todas)
- **Feed 4:5 = 1080 × 1350**; stories/reels **9:16 = 1080 × 1920**; quadrado **1080 × 1080**; prévia de link **1200 × 630**. Renderizar com `deviceScaleFactor: 2` quando for para ampliar (mockups, capa), salvar posts em **JPG qualidade 92** (PNG só para logo transparente).
- **Margem de segurança**: 80 px nas laterais no feed; nos stories, nada importante nos **250 px de cima e 300 px de baixo** (barra do Instagram e botão de responder).
- **Tipografia**: Jost (300 para texto, 500 para destaque), títulos com uma palavra em negrito ou itálico; rótulos em CAIXA ALTA espaçada (letter-spacing 0,3 a 0,4 em). Tamanho mínimo de texto no feed: **26 px** (corpo) e **60 px** (título). Sem travessão.
- **Paleta**: só as cores da marca. Feed alterna **claro e escuro** para conversar. Nada de moldura, recorte em formato aleatório ou fundo colorido por produto.
- **Logo**: sempre a versão certa para o fundo (escura no claro, clara no escuro); em tamanho pequeno, usar a **reforçada**; nunca esticar, nunca sobre o rosto.
- **Conferência obrigatória**: montar uma **folha de contato** (todas lado a lado) e olhar: texto cortado ou sobreposto, sombra solta, logo cortada (ex.: copo), contraste fraco, legibilidade no tamanho da miniatura do perfil (≈ 360 px).

### B1. Logo (opções e kit)
- Opções: 6 a 8 estilos (SKILL etapa 0c), cada uma numa prancheta 1080 × 1350 com fundo claro em cima, escuro embaixo e um mockup pequeno. Nome da opção embaixo.
- Kit: PNG 3000 px transparente + SVG de cada versão; fundos 2400 × 1800; monogramas e ícones 2048; favicon 32/180/512; vetores PDF/EPS. Testar o favicon em 32 px de verdade.

### B2. Feed da marca (12)
- Ordem que conversa (posta-se de trás para frente; o perfil mostra a última primeiro): alternar claro/escuro em xadrez.
- Conteúdo: padrão do símbolo, símbolo, logo, cartões, copos, fachada, caderno, frase, totem, paleta, tipografia, papelaria.
- **Sem contador "1/12"** em posts avulsos.

### B3. Carrossel (até 20 slides)
- Capa forte (pergunta ou frase curta) → história/por que o nome → sistema completo (mosaico) → versões **agrupadas** (claras numa, escuras noutra, monograma 2×2, aplicações 2×2) → sobre foto (logo embaixo, longe do rosto) → mockups → chamada final ("quer uma marca assim?").
- Pode misturar **vídeos** (4:5, mesma numeração). Numeração "01 / 20" só em carrossel e se ela quiser.

### B4. Mockups
- **Desenhados** (estilo da referência aprovada): fundo liso, uma peça por imagem, sombra e luz suaves, alternando claro/escuro; capa em **mosaico 2 × 4** quadriculado claro/escuro. Renderizar em 2160 × 2700.
- **Com foto real** (Pexels por ID): logo aplicada em perspectiva (`aplicar_logo_em_foto.py`), com a cor e o grão da foto; conferir se a logo está nítida e sem distorção.
- Mãos, rostos e objetos realistas **não desenhar** (fica feio): usar foto real ou pedir a foto.

### B5. Posts de conteúdo do nicho
- 1 ideia por post, título de até 8 palavras, no máximo 3 linhas de apoio.
- Estilos aprovados: checklist, menu, citação, conversa (balões), lembretes, ligação, três celulares, revista, pôster (foto inteira alternando com painel de texto), humor (meme limpo na paleta).
- Cada post tem **legenda pronta**: gancho na 1ª linha, 2 a 4 linhas de valor, chamada para o **link da bio**, **no máximo 5 hashtags**.

### B6. Datas comemorativas e agenda
- Agenda de 30 a 60 dias, **3 sugestões por dia** (Feed, Stories, Extra) com legenda; datas reais do ano corrente; segunda = vagas da semana; contagem antes de Natal/Réveillon.

### B7. Stories e ícones do Instagram
- Stories 1080 × 1920 respeitando a área segura; enquetes/caixas desenhadas como espaço vazio para ela colocar a figurinha.
- Capas de destaque e foto de perfil: ver SKILL etapa 18 (círculo seguro, traço fino, claro e escuro, prévia em fila).

### B8. Capa de revista (apresentação pessoal)
- Foto da pessoa recortada (fundo removido) com o **título da revista atrás da cabeça** (logo grande no topo), chamadas laterais, nome grande embaixo, "Edição Nº 01".
- Renderizar no **tamanho nativo da foto** (não esticar além do original: fica borrado). Se a foto for pequena, pedir a original em alta.

---

## Parte C. Vídeos

### Regras gerais
- **Formatos**: Reels/Stories 1080 × 1920; feed 1080 × 1350 (4:5). **30 fps**, H.264 `yuv420p`, `-movflags +faststart`; áudio AAC 192 k.
- **Duração**: 8 a 17 s (Acelera 9 s; manifesto ~21 s). Terminar sempre com **logo + ícone/@** por pelo menos 1,5 s.
- **Gravação**: cena em HTML/canvas com `frame(t)`/`show(k)`, Playwright tira quadro a quadro, ffmpeg junta. Para fundo real em movimento, gravar a parte desenhada com fundo transparente (`window.NOBG=1`, PNG `omitBackground`) e compor em Python/OpenCV.
- **Som (sempre)**: feito em numpy, sem direitos autorais. Biblioteca: swoosh (ruído filtrado subindo/descendo, 0,1 a 0,5 s) em cada corte; clique (2 a 2,4 kHz, 25 ms); impacto grave (50 → 85 Hz caindo, 1,6 s) na logo final; sino (880/1318/1760/2637 Hz) no fim; subida (ruído filtrado crescente 0,6 a 1,4 s) antes da revelação. Normalizar pico em −1 dB (`volumedetect`).
- **Conferência obrigatória**: (1) tira de 5 a 13 quadros em momentos-chave (`ffmpeg -ss`), conferindo texto cortado, linha/emenda no meio de letras, logo no lugar, objeto flutuando; (2) duração e trilha de áudio presentes (`ffprobe`); (3) tamanho: comprimir com `-crf 24 -preset slow` para ficar abaixo de **16 MB** (limite do Acervo).
- **Fundo**: ela prefere **real e em movimento** (foto/vídeo do Pexels). Foto parada vira movimento com zoom contínuo para o ponto de fuga (duas camadas cruzando para não ter emenda), vento (`cv2.remap` só nas árvores/acima do horizonte) e partículas (folhas, poeira). Avisar que é foto animada, não filmagem.
- **Nunca** copiar o vídeo de outro criador trocando a logo; refazer a ideia do zero.

### C1. Logo em movimento (6 animações, 9:16 + 4:5 + transparente)
| Nome | O que acontece | Duração |
|---|---|---|
| Desenho | o arco do símbolo se desenha (stroke-dashoffset), as partes do nome sobem e a logo se completa | 5 s |
| Máscara | letras sobem uma a uma por trás de uma linha | 4,5 s |
| Padrão | grade de símbolos girando se alinha, zoom e a logo aparece desfocando | 5,5 s |
| Cores | a logo troca de cor a cada 0,55 s pelas versões e termina na principal | 4,6 s |
| Selo | anel se desenha, texto circular gira, monograma entra com leve quique | 5 s |
| Cortina | painel escuro sobe revelando a logo e a frase da marca | 4,2 s |
- **Separar as letras pelos contornos do próprio desenho** (subcaminhos do SVG), nunca por recorte retangular: o recorte deixa uma **linha** no meio da letra.
- Transparente: exportar webm `-c:v libvpx-vp9 -pix_fmt yuva420p` para usar no editor.

### C2. Acelera (favorito dela)
- Logo **fixa no centro, sempre na mesma posição**; o fundo troca a cada corte; cortes começam em ~0,47 s e encurtam até ~0,07 s; para de uma vez na assinatura.
- Sequência de quadros por corte: `[14,14,12,12,10,10,9,8,8,7,7,6,6,5,5,5,4,4,4,4,3,…,2]` a 30 fps (~9 s).
- Fundos: foto da pessoa (inteira, close, desfocada), holofote, pôster, pedra, planta técnica, símbolo gigante, padrão claro/escuro, cartão, parede, app + barra do site, flashes de cor da paleta.
- Versões: **escuro**, **claro**, **retrato** (destaque nas fotos da pessoa), **com fotos da marca**. Swoosh + clique em cada corte; subida + impacto na assinatura.

### C3. Manifesto (tipografia em movimento, 9:16 ~21 s)
1. Palavras uma a uma com **bolinha quicando** (fundo alterna preto/osso, 0,42 s por palavra).
2. **Pêndulo**: frases em duas linhas; a bolinha é uma **borracha**: no rastro dela aparece a frase nova (recorte pelo x da bolinha a cada meia oscilação), com 5 "bolinhas fantasma" atrás.
3. Cortina em leque escurece a tela; a bolinha vira **lâmpada** e o cone de luz revela a frase principal.
4. Cortes rápidos com **serviços** (palavras grandes) sobre fundos e fotos.
5. Partículas formam a logo, flash, assinatura (nome, cargo, @).
- Texto sempre com a **história e o negócio da pessoa**; palavras longas com fonte menor para não cortar.

### C4. Vídeos de feed 4:5 (com som)
- **Holofote** (~11 s): cai e quica 2 vezes (sombra cresce), sobe pelo cabo, acende (clique), o feixe **mira a logo** enquanto balança e atravessa; painéis com 4 palavras da marca (cortina lateral); logo com luz; ícone + @.
- **Traço que escreve** (~17 s): o traço da logo voa e revela as frases (texto recortado no x do traço), passa pelos serviços (0,45 s cada, alternando claro/escuro), desenha o símbolo e um sublinhado à mão, revela a logo e **pousa no lugar dele**. Som de "escrita" em tiques.
- **Caminhões / "a gente segura o seu negócio"** (~11 s): fundo real em movimento (estrada Pexels + zoom contínuo + vento + folhas); caminhões de foto recortada, pequenos perto do horizonte, cada um numa faixa, com sombra; o "SEU NEGÓCIO" inclina para o lado do caminhão da marca, que chega por trás e o endireita. Som: motor, rangido, buzina, chegada, "tum", impacto, sino.

### C5. Reel do símbolo e "a marca em todo lugar"
- Símbolo no centro passando por objetos (cartão, pedra gravada, desenho técnico, crachá, sacola com luz de estúdio, vidro, celular, café, notebook, tela cheia), com cortes **em negativo** (cores invertidas) e som de falha.
- "A marca em todo lugar": mockups reais em cartão grande no centro com a mesma foto desfocada ao fundo (fotos pequenas não podem ir em tela cheia), nome do lugar embaixo, ritmo Acelera.

### C6. Revelação, pessoa/serviço, reposicionamento
- Ver `receitas-videos.md` (papel rasgando, cartaz, folha da parede, texto em círculo, adesivos, discagem, escolha o procedimento, abrindo os olhos, modelo antes e depois, chroma, encerramento com @, logo antes e depois).

### C7. Reels novos (scripts prontos)
- Grade, teclado, roleta, vitrine em U, celular flutuando, pessoas atrás do celular, vitrine na praia, site no celular, Acelera com fotos e Suave: ver `scripts/reels-novos/LEIA-ME.md`.

---

## Parte D. Entrega
- Tudo no **App da marca** (abas Agenda, Posts, Vídeos, Marca) + GitHub Pages `nydeprojetos/nome-do-cliente/` + cartão no Acervo NYDE.
- Salvar no iPhone: `navigator.share({files})` com arquivo pré-carregado; dentro do Claude, `downloads.save`; zip só para computador.
- Ao terminar, mandar para ela: link do App, 3 a 5 prévias (capa do feed, um vídeo, a logo) e a **ordem de postagem** sugerida.
- Repositório: cada entrega numa cópia `claude/...` e avisar que ela precisa dar **Merge**; se outra conversa mexeu no mesmo arquivo (Acervo), juntar as versões sem perder nada.
