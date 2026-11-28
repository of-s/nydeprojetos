# NYDE Creative — site demonstrativo

Experiência digital premium para a agência **NYDE Creative**: React + TypeScript + Tailwind CSS v4 + Framer Motion + GSAP (ScrollTrigger) + Lenis (rolagem suave).

## Executar localmente

Requisito: Node.js 20 ou superior.

```bash
cd nyde-creative
npm install      # instala as dependências (só na primeira vez)
npm run dev      # abre em http://localhost:5173 com recarga automática
npm run build    # gera a versão final otimizada em /dist
npm run preview  # testa a versão final em http://localhost:4173
```

## Onde editar

| O que mudar | Arquivo |
|---|---|
| Textos, categorias de serviço, projetos, quiz, números e WhatsApp | `src/lib/data.ts` |
| Cores e fontes da identidade | `src/index.css` (bloco `@theme`) |
| Logo e retrato | `src/assets/` (`logo-dark.png`, `logo-light.png`, `portrait.webp`) |
| Hero, Agência, Serviços, Portfólio, Experiência, Contato | `src/sections/*.tsx` |
| Cursor, carregamento, menu, parallax, animações de texto | `src/components/*.tsx` |

**Trocar as artes dos projetos por fotos reais:** coloque as imagens em `src/assets/`, importe em `src/sections/Work.tsx` e troque `<ProjectArt variant={p.art} />` por `<img src={...} className="h-full w-full object-cover" />`.

**WhatsApp:** o número fica em `WHATSAPP` (`src/lib/data.ts`). O formulário de contato, o quiz e o pop-up de cada serviço abrem o WhatsApp com a mensagem já escrita.

**Portfólio:** lista simples de links em `projects` (`src/lib/data.ts`). Para adicionar um trabalho, inclua nome, categoria e link.

## Interações implementadas

1. Cursor circular personalizado (`Cursor.tsx`): cresce em links, vira "Ver" sobre projetos e inverte as cores em fundos escuros.
2. Textos revelados linha a linha ao rolar (`Reveal.tsx`) e manifesto que se acende palavra por palavra.
3. Parallax nas imagens (`Parallax.tsx`) e parallax horizontal dentro dos cards do portfólio (GSAP).
4. Elementos do hero que flutuam com o mouse em camadas de profundidade, cartão com inclinação 3D e botões magnéticos.
5. Transições entre seções: portfólio fixado com rolagem horizontal e bloco escuro que se expande até ocupar a tela.
6. Hover nas imagens: zoom, prévia flutuante que segue o cursor nos serviços e preenchimento animado das linhas.
7. Tela de carregamento com contador, logo e cortina.
8. Elementos que surgem gradualmente (fade + subida) durante a navegação.
9. Profundidade e sobreposição: painel 3D com camadas `translateZ`, cartões de processo que se empilham e holofote que segue o mouse.
10. Desempenho: animações via `transform`/`opacity`, imagens leves (SVG e WebP), cursor desativado no celular e respeito à preferência de "reduzir movimento".

## Publicar

- **Netlify:** New site → Import from Git → escolha o repositório → Base directory `nyde-creative`, Build command `npm run build`, Publish directory `nyde-creative/dist`. (Ou rode `npm run build` e arraste a pasta `dist` em app.netlify.com/drop.)
- **Vercel:** Import project → Root Directory `nyde-creative` → framework Vite (detectado automaticamente).
- **Qualquer hospedagem estática:** envie o conteúdo de `dist/` (o build usa caminhos relativos e funciona em subpastas).
