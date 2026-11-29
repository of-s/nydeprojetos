# NYDE Creative · Projetos

Um repositório para todos os trabalhos da NYDE Creative. Cada trabalho fica numa pasta e ganha o seu próprio link no GitHub Pages:

| Trabalho | Link |
|---|---|
| Página inicial (portfólio) | https://of-s.github.io/nydeprojetos/ |
| NYDE Creative · acervo da marca | https://of-s.github.io/nydeprojetos/nyde/acervo/ |
| Nathalia Matos Lash Design · manual da marca | https://of-s.github.io/nydeprojetos/nathalia-matos/ |
| Ensina Banco · posts de dezembro | https://of-s.github.io/nydeprojetos/ensina-banco/ |
| Oásis Prata · app da marca | https://of-s.github.io/nydeprojetos/oasis-prata/ |
| Stephany Guimarães · Studio LinkedIn | https://of-s.github.io/nydeprojetos/stephany-linkedin/ |
| Penteadeiras Coutinho · manual da marca | https://of-s.github.io/nydeprojetos/penteadeiras-coutinho/ |

## Estrutura

- `index.html`: página inicial com todos os trabalhos (lista `TRABALHOS` no fim do arquivo).
- `nyde/`: a marca NYDE Creative.
  - `acervo/`: página com logo, mockups, carrosséis, posts, reels e catálogo.
  - `codigo/site/`: código do site (React + Vite).
  - `codigo/scripts/`: scripts que geraram posts, carrosséis e vídeos.
- `nathalia-matos/`: identidade da Nathalia Matos Lash Design (manual com todos os arquivos em `dl/`).
- `ensina-banco/`: posts de dezembro da Ensina Banco (PNGs em `img/`, zips em `dl/`).
- `penteadeiras-coutinho/`: identidade da Penteadeiras Coutinho (manual com todos os arquivos em `dl/`; código que gera tudo no repositório of-s/nyde, pasta `penteadeiras-coutinho/identidade/scripts/`).
- `oasis-prata/`: app da marca da Oásis Prata (arquivos em `dl/`; código que gera tudo em `oasis-prata/codigo/`).
- `stephany-linkedin/`: Studio LinkedIn da Stephany (app de posts, fotos em `fotos/`; código fonte em of-s/nyde, pasta `linkedin/`).
- `skills/`: skills do Claude (criação de logos e menu de animações). O `criacao-de-logos.zip` é o pacote para instalar no Claude (Configurações › Skills).

## Novo trabalho

1. Criar a pasta `nome-do-cliente/` com um `index.html`.
2. Acrescentar o trabalho na lista `TRABALHOS` do `index.html` da raiz.
3. O link fica `https://of-s.github.io/nydeprojetos/nome-do-cliente/`.
