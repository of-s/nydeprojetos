# Oásis Prata · código que gera tudo

1. `python3 brand.py && node render.js out/jobs-kit.json` · kit da marca (logo vetorizada `logo.svg`, sem mudar o desenho).
2. Gerar `shapes.js` (ver brand.py) e `node render.js out/jobs-posts.json` · artes de `pieces.js` pelo modelo `art.html`.
3. `python3 reels.py` · Acelera e logo revelando, com som feito em numpy.
4. `python3 build_app.py` · monta o app em `oasis-prata/`.

Fontes (Jost e Cormorant Garamond) baixadas do Google Fonts para `fonts/`. Fotos em `fotos/` recortadas dos prints do perfil @oasis.prata.

5. `python3 audit.py` antes de publicar: confere que nenhum rosto sai cortado nem fica embaixo de texto/logo (caixas em `faces.py`).
6. `python3 pack.py` · pack de vídeos com fundo vivo (precisa das máscaras em out/masks, geradas com rembg u2net_human_seg).
