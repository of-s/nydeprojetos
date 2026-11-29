# Reels de praia (WMI, nov/2026)
Três reels 9:16 com fundo real de praia (vídeos do Pexels por ID) e som próprio (`sfx.py`):
- `r1.html` **Ei, ei, ei**: texto que chama atenção ("Ei / PARA / Olha isso......") sobre o mar turquesa, cenas "Isso" com recortes das meninas na praia, a palavra "verão" atravessando a tela e final com logo + Instagram + @.
- `r2.html` **Quebra-cabeça**: a foto se monta em peças sobre a areia, troca peça por peça para outras fotos, cobre de turquesa com o anel "MODA PRAIA • WMIBEACHWEAR • VERÃO", as peças somem e fecha com o final.
- `r3.html` **Caça-palavras**: grade de letras sobre a beira-mar vista de cima; círculos feitos à mão em BIQUÍNI, VERÃO e PRAIA e, por último, na palavra escondida WMI (a marca), antes do final. Não usar linha solta sem sentido no fim.
Como gerar: `node render.js r1.html f1 14 30` (quadros PNG transparentes) e depois `ffmpeg` junta o vídeo de fundo (recortado em 1080×1920, com um véu na cor da marca), os quadros e o som. Comandos usados estão no histórico do projeto WMI.
Regras: o primeiro quadro já mostra texto (é a capa), nada importante nos 250 px de cima e 300 de baixo, texto nunca em cima do rosto, círculo nunca encosta nas letras vizinhas, escurecer o fundo quando houver espuma branca atrás de letra branca.

Variar sempre: há 64 fotos da WMI. Não repetir as mesmas meninas e fotos de um reel para o outro; usar outras modelos, outros looks e outras praias (versões 2: r1b.html e r2b.html).
