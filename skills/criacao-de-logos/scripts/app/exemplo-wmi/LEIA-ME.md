# App da marca da WMI (exemplo v5)
- `montar_app.py`: junta o kit, as artes novas, os vídeos e a agenda de 60 dias em `data.json` e copia tudo para `wmi/dl/` (capas dos vídeos em `wmi/img/`). Gera o padrão de fundo com `GERAR-PADRAO.py`.
- `build.py`: pega o `app.css` e o `app_client.js` da skill e aplica as mudanças da v5 (aba Início, cor da marca, legenda recolhida com "+", grupos com contador e "+ ver todas", lista de vetores com etiqueta SVG/PDF/EPS). Grava `wmi/index.html`.
- Para outra cliente: troque caminhos, nomes, cores e textos no topo dos dois arquivos.
- No artefato do Claude, EPS não é aceito: tire os EPS da lista (ficam só no GitHub). Publique em lotes de até 64 MB.
