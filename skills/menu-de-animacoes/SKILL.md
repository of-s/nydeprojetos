---
name: menu-de-animacoes
description: Cardápio de animações premium (estilo site NYDE Creative) para a Stephany escolher e aplicar em qualquer projeto web (site, landing page, link da bio, página HTML, React). Use SEMPRE que ela pedir "animação", "animações", "efeitos", "movimento", "deixar mais vivo/dinâmico", "efeito ao rolar", "efeito no toque" ou disser "coloca as animações", mesmo sem dizer a palavra skill. Mostra o menu numerado, ela escolhe os números (ou um pacote pronto) e só então aplica.
---

# Menu de animações (padrão NYDE Creative)

São as animações do site da NYDE Creative, organizadas como um cardápio. A Stephany escolhe; você aplica só o que ela escolheu.

## Fluxo

1. **Mostre o menu abaixo** (copie a lista numerada como está, em português, sem travessão), seguido dos pacotes prontos.
2. Pergunte com AskUserQuestion qual caminho ela quer:
   - **Pacote Delicado (Recomendado)**: 1, 2, 4, 6, 8, 9, 15, 20
   - **Pacote Completo**: todas, menos 22 (crachá) se o projeto não tiver apresentação pessoal
   - **Pacote Leve (link da bio / página simples)**: 4, 8, 9, 13, 20
   - **Escolher pelos números** (ela digita, ex.: "1, 3, 8, 15")
3. Aplique só os itens escolhidos, usando a referência do tipo de projeto:
   - Projeto React (Vite, Framer Motion): copie e adapte de `references/react/` (arquivo indicado em cada item).
   - HTML único / sem framework (ex.: skill site-premium-linkbio, páginas de artifact): use `references/vanilla.md`, que tem cada item em HTML + CSS + JS puro, sem bibliotecas.
4. Regras que valem para todas:
   - Sempre suave e elegante: curva `cubic-bezier(.19,1,.22,1)`, durações de 0,8 a 1,4 s. Nada exagerado (ela já pediu para reduzir efeitos em excesso).
   - Respeite `prefers-reduced-motion`: com ele ativo, desligue movimento contínuo e mostre o conteúdo direto.
   - Efeitos de mouse (5, 16, 17, 18) só em computador (`pointer: fine`); no celular, nada quebra.
   - Teste no celular (390 px) antes de entregar.
5. No fim, diga em lista curta quais números foram aplicados e onde.

## Menu

**Abertura**
1. **Tela de carregamento**: contador de 0 a 100 e a tela sobe como uma cortina. `Preloader.tsx`
2. **Foto revelada**: a imagem principal abre do centro para as bordas. `Hero.tsx`
3. **Aproximação lenta (Ken Burns)**: a foto principal se aproxima devagar por ~10 s. `Hero.tsx`
4. **Textos em sequência**: título e frases sobem e aparecem um depois do outro. `Reveal.tsx` (RevealLines)
5. **Indicador "role"**: linha fininha que se desenha e apaga sem parar. `Hero.tsx`

**Ao rolar**
6. **Rolagem suave**: a página desliza macia (Lenis). `smoothScroll.ts`
7. **Profundidade (parallax)**: foto e texto do topo em velocidades diferentes, texto some aos poucos. `Hero.tsx`, `Parallax.tsx`
8. **Textos revelados ao rolar**: linhas sobem por trás de uma máscara. `Reveal.tsx`
9. **Blocos que surgem**: aparecem com leve subida e opacidade. `Reveal.tsx` (FadeIn)
10. **Imagens reveladas**: a moldura abre de baixo para cima. `Parallax.tsx`
11. **Linha que se desenha**: divisória horizontal se desenha da esquerda para a direita. `Reveal.tsx` (DrawLine)
12. **Faixa de palavras infinita**: passa sem parar e inclina com a velocidade da rolagem. `Marquee.tsx`
13. **Formas flutuantes**: formas discretas atravessam a tela girando. `ScrollShapes.tsx`
14. **Traço lateral**: linha "à mão" na lateral que se desenha com a rolagem (só computador). `ScrollLine.tsx`
15. **Cartões empilhados**: cada cartão diminui e escurece quando o próximo passa por cima. `Experience.tsx`
16. **Bloco que se expande**: seção começa arredondada com margem e abre até a tela cheia. `Experience.tsx`
17. **Menu que se esconde**: some ao descer e volta ao subir. `Nav.tsx`

**Toque e mouse**
18. **Toque criativo**: a cada toque nasce um anel com faíscas. `TapBurst.tsx`
19. **Cursor personalizado**: círculo que segue o mouse e cresce sobre links (só computador). `Cursor.tsx`
20. **Botões magnéticos**: o botão é puxado de leve pelo mouse (só computador). `Magnetic.tsx`
21. **Foto que segue o mouse**: a imagem principal acompanha o mouse levemente. `Hero.tsx`
22. **Crachá balançando**: crachá pendurado que balança sozinho, na rolagem e no toque. `Badge.tsx`

**Detalhes de interface**
23. **Janela que sobe**: modal entra de baixo e os itens aparecem um a um. (padrão do `Services.tsx` do site; ver vanilla.md)
24. **Dúvidas (FAQ) animadas**: o "+" gira para "×" e a resposta desliza. `Faq.tsx`
25. **Menu do celular em círculo**: abre num círculo que cresce do canto e os links sobem. `Nav.tsx`
26. **Voltar ao topo**: seta que aparece depois de rolar e sobe suave ao tocar. `BackToTop.tsx`

## Observações

- Os arquivos em `references/react/` são o código real do site NYDE (Tailwind v4 com tokens `paper`, `ink`, `stone`, `graphite`). Troque as cores pela paleta do projeto novo.
- O crachá (22) usa a logo e o cargo da pessoa: pergunte nome, cargo e logo antes de aplicar.
