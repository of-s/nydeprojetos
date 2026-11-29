# Reels novos (feitos para a WMI, prontos para replicar)

Todos geram MP4 1080×1920, 30 fps, com som feito em numpy (swoosh, clique, batida, impacto). Os caminhos no topo de cada script apontam para a pasta de trabalho da WMI: troque pelas pastas e fotos da nova marca.

- `reel_grade.py`: fotos entram uma a uma numa grade 3×3 em preto e branco, trocam, ganham cor, a câmera entra na célula do meio e seguem cortes rápidos com borrão; final com a foto desfocada, logo, ícone do Instagram piscando e @. **O 1º quadro precisa ser bonito** (é a capa no feed): começa com a foto da cliente em P&B com a logo por cima, nunca com tela preta.
- `reel_grade_case_nyde.py`: a mesma grade para o perfil da NYDE, com as peças da marca (mockups, site, painel) e final com a logo da NYDE e "Reposicionamento de marca · Cliente".
- `reel_teclado.py` + `teclado_layout.html` + `teclado_render.js`: teclado do celular; cada tecla vira a foto redonda de um produto com o som real de discar; botão verde liga; produtos em tela cheia com nome; final com @.
- `vitrine_tela_U.html` + `vitrine_gravar.js`: tela de loja no celular com as pessoas recortadas em **U** (meio maior e embaixo, pontas sobem, menores e mais claras), bolinha branca arrastando, toque abre a peça, escolhe tamanho e adiciona à sacola. `setT(t)` desenha qualquer instante; o gravador tira quadro a quadro.
- `reel_celular_flutuando.py`: celular desenhado (sem mão), flutuando, sobre praia com nuvens andando e mar ondulando.
- `reel_meninas_atras_do_celular.py`: o mesmo celular com o carrossel grande das pessoas atrás, andando junto com a arrastada (a versão que a Stephany amou).
- `reel_vitrine_praia.py` + `vitrine_rotulos.html`: sem celular; carrossel grande na praia, nome embaixo, bolinha na faixa escura de baixo (nunca sobre o corpo), toque final e botão "Garanta o seu · link da bio".
- `site_no_celular_gravar.js`: grava o site real rolando, arrastando o carrossel, abrindo produto, escolhendo tamanho e abrindo a sacola (quadro a quadro, com marcas de toque).
