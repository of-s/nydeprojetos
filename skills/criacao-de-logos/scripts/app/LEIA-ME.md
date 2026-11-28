# App da marca (modelo Nathalia Matos)

Arquivos usados no projeto da Nathalia Matos Lash Design (of-s/nydeprojetos/nathalia-matos):

- `app.js`: monta o `index.html`. Lê as listas de artes (posts, stories, vídeos, kit da marca), o plano do calendário e junta CSS + JS numa página só. Saída em `out/site/index.html`; os arquivos ficam em `dl/` e as capas de vídeo em `img/`.
- `app.css`: visual (osso, grafite, cartões brancos, abas fixas embaixo, tela cheia escura).
- `app_client.js`: abas com rotas (#agenda, #posts, #videos, #marca), calendário, filtros, tela cheia com arrastar, copiar legenda e salvar na galeria (navigator.share no iPhone, `downloads.save` dentro do Claude).
- `plano.js`: distribui 3 sugestões por dia (Feed, Stories, Extra) a partir das listas de conteúdo, datas comemorativas, estilos e reels.

Para outra marca: troque as listas de origem no topo do `app.js` e do `plano.js` (nomes dos arquivos, categorias e datas), mantenha o CSS e o JS.
