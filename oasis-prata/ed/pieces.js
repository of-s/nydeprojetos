// Todas as artes da Oásis Prata (feed, conteúdo, stories, destaques). Usado por art.html (render) e pelo app.
const H = '#oasisprata #joiasdeprata #prata #acessoriosfemininos #joiasfemininas';
const BIO = '\n\n👇 Peças no link da bio\n📲 Pedidos pelo WhatsApp (21) 99182-0325';
const L = [];
const add = (o) => L.push(Object.assign({ w: 1080, h: 1350 }, o));

// ---------- FEED DA MARCA (12, xadrez foto/painel) ----------
add({ id: 'feed-01', cat: 'feed', k: 'fotoLogo', foto: 'f02', pos: '50% 30%', ey: 'Voltamos', t: 'A reposição chegou.', n: 'Voltamos',
  cap: 'VOLTAMOS! 🤍\n\nA reposição tá no ar e as peças que vocês mais pediram voltaram. Corre que tem pouca unidade de cada.' + BIO + '\n\n' + H });
add({ id: 'feed-02', cat: 'feed', k: 'frase', bg: 'osso', t: 'Brilho que não <i>pede licença.</i>', n: 'Brilho que não pede licença',
  cap: 'Prata é aquele detalhe que muda o look inteiro sem fazer esforço nenhum ✨\n\nQual peça não sai do seu corpo?' + BIO + '\n\n' + H });
add({ id: 'feed-03', cat: 'feed', k: 'fotoLogo', foto: 'f01', pos: '50% 30%', ey: 'Detalhes', t: 'É no detalhe que mora o charme.', n: 'Detalhes',
  cap: 'Pulseira com laço, anel delicado e aquele brilho no pulso 🎀\n\nDetalhe pequeno, efeito gigante.' + BIO + '\n\n' + H });
add({ id: 'feed-04', cat: 'feed', k: 'colecoes', bg: 'branco', n: 'Nossas coleções',
  cap: 'Quatro coleções, quatro jeitos de usar prata 🤍\n\nAlura, Street, Glow e Aura. Tá tudo separadinho nos destaques e no site. Qual é a sua cara?' + BIO + '\n\n' + H });
add({ id: 'feed-05', cat: 'feed', k: 'fotoLogo', foto: 'f04', pos: '50% 22%', ey: 'Brinco leque', t: 'Pra iluminar o rosto.', n: 'Brinco leque',
  cap: 'O brinco que ilumina o rosto na hora 🐚\n\nCom cabelo preso ou solto, ele aparece do mesmo jeito.' + BIO + '\n\n' + H });
add({ id: 'feed-06', cat: 'feed', k: 'padraoLogo', bg: 'osso', n: 'A marca',
  cap: 'Oásis Prata e Acessórios 🤍\n\nPeças pensadas pra acompanhar você do dia a dia até a festa.' + BIO + '\n\n' + H });
add({ id: 'feed-07', cat: 'feed', k: 'fotoLogo', foto: 'f12', pos: '50% 25%', ey: 'Mix de prata', t: 'Muito brilho, zero esforço.', n: 'Mix de prata',
  cap: 'Colar, brinco, anel e pulseira: quando é prata, combina tudo 💫\n\nMix sem medo, sem regra.' + BIO + '\n\n' + H });
add({ id: 'feed-08', cat: 'feed', k: 'paleta', bg: 'osso', n: 'Nossas cores',
  cap: 'Preto, prata, osso e o verde da mata: as cores da Oásis 🌿\n\nTudo o que a gente cria nasce daqui.' + BIO + '\n\n' + H });
add({ id: 'feed-09', cat: 'feed', k: 'fotoLogo', foto: 'f13', pos: '50% 20%', ey: 'Anel solitário', t: 'Um anel e pronto.', n: 'Anel solitário',
  cap: 'Sabe quando um anel já resolve o look? Esse é o caso 💍\n\nDelicado, brilhante e combina com tudo.' + BIO + '\n\n' + H });
add({ id: 'feed-10', cat: 'feed', k: 'frase', bg: 'musgo', t: 'Seu <i>o{Á}sis</i> de prata.', n: 'Seu oásis de prata',
  cap: 'Um cantinho pra você se encontrar no espelho 🌿\n\nBem-vinda ao seu oásis.' + BIO + '\n\n' + H });
add({ id: 'feed-11', cat: 'feed', k: 'fotoLogo', foto: 'f10', pos: '50% 25%', ey: 'Look branco', t: 'Prata combina com branco. Sempre.', n: 'Look branco',
  cap: 'Look todo branco e prata nos detalhes: não tem como errar 🤍\n\nJá tá pensando no da virada?' + BIO + '\n\n' + H });
add({ id: 'feed-12', cat: 'feed', k: 'redonda', bg: 'preto', n: 'Loja no link',
  cap: 'Tudo o que você viu aqui tá no site, com foto de cada peça 🔗\n\nÉ só tocar no link da bio e escolher a sua.' + BIO + '\n\n' + H });

// ---------- CONTEÚDO ----------
add({ id: 'cont-01', cat: 'conteudo', k: 'checklist', bg: 'osso', n: 'Como cuidar da sua prata',
  t: 'Como cuidar da <i>sua prata</i>', items: ['Guarde cada peça separada, num saquinho', 'Tire antes do mar, da piscina e do banho', 'Primeiro o perfume e o creme, depois a joia', 'Limpe com flanela macia depois de usar', 'Nada de esponja ou pasta abrasiva'],
  cap: 'Salva esse post pra não esquecer 📌\n\nCom esses cuidados a sua prata fica brilhando por muito mais tempo. Prata escurecer é natural e tem volta: uma flanela já ajuda muito.' + BIO + '\n\n' + H });
add({ id: 'cont-02', cat: 'conteudo', k: 'perguntaFoto', foto: 'f03', pos: '50% 10%', n: 'Por que a prata escurece',
  t: 'Por que a prata <i>escurece?</i>', items: ['O ar tem enxofre, que reage com a prata', 'Suor, cloro e cosméticos aceleram', 'Acontece até com a peça guardada'], foot: 'É natural e tem volta: flanela macia e pronto.',
  cap: 'Sua prata escureceu? Calma que não é defeito 🤍\n\nÉ uma reação natural do metal com o ar, o suor e alguns cosméticos. Guardando certinho e limpando com flanela, o brilho volta.\n\nFicou alguma dúvida? Manda aqui nos comentários.' + BIO + '\n\n' + H });
add({ id: 'cont-03', cat: 'conteudo', k: 'menu', bg: 'branco', n: 'Cardápio do dia',
  cap: 'Hoje o cardápio tá servido 🍽️✨\n\nQual prato você pediria primeiro?' + BIO + '\n\n' + H });
add({ id: 'cont-04', cat: 'conteudo', k: 'conversa', bg: 'osso', n: 'Conversa das amigas',
  cap: 'Toda vez que alguém usa Oásis 😂🤍\n\nMarca aqui a amiga que sempre pergunta de onde é.' + BIO + '\n\n' + H });
add({ id: 'cont-05', cat: 'conteudo', k: 'ligacao', bg: 'preto', n: 'Chamada do brinco',
  cap: 'Atende, vai 📞✨\n\nSeu brinco favorito tá pedindo pra sair hoje.' + BIO + '\n\n' + H });
add({ id: 'cont-06', cat: 'conteudo', k: 'posterFoto', foto: 'f14', pos: '15% 30%', bg: 'preto', n: 'Menos é mais',
  t: 'Menos é mais.<br><i>Mas prata é sempre.</i>',
  cap: 'Pode ser minimalista, mas sem abrir mão do brilho 🤍' + BIO + '\n\n' + H });
add({ id: 'cont-07', cat: 'conteudo', k: 'camadas', bg: 'osso', n: 'Como montar o mix de colares',
  cap: 'Colar em camadas tá em alta e é mais fácil do que parece 💫\n\n1. Comece com um fio fininho rente ao pescoço\n2. Depois um médio com pingente\n3. Feche com um mais longo\n\nSalva pra testar no próximo look!' + BIO + '\n\n' + H });
add({ id: 'cont-08', cat: 'conteudo', k: 'humor', bg: 'branco', n: 'Só uma olhadinha',
  cap: 'Quem nunca 🙈😂\n\nMarca aqui quem é assim também.' + BIO + '\n\n' + H });
add({ id: 'cont-09', cat: 'conteudo', k: 'revista', foto: 'f41', pos: '50% 50%', n: 'Capa de revista',
  cap: 'Edição de verão da Oásis ☀️\n\nPrata, look branco e muito verde em volta. Esse ensaio tá um sonho!' + BIO + '\n\n' + H });

// ---------- DATAS (Natal e Ano Novo) ----------
add({ id: 'natal-01', cat: 'datas', k: 'presentes', bg: 'musgo', n: 'Guia de presentes',
  cap: 'Natal chegando e você sem ideia de presente? A gente ajuda 🎁\n\nPra mãe, pra amiga, pra irmã... e pra você também, porque ninguém é de ferro.' + BIO + '\n\n' + H });
add({ id: 'natal-02', cat: 'datas', k: 'fotoLogo', foto: 'f08', pos: '50% 20%', ey: 'Natal', t: 'Presente que brilha.', n: 'Presente que brilha',
  cap: 'Presente bom é aquele que ela vai usar todo dia 🎄✨\n\nGaranta o seu com antecedência.' + BIO + '\n\n' + H });
add({ id: 'natal-03', cat: 'datas', k: 'frase', bg: 'preto', t: 'Feliz <i>Natal</i>', sub: 'Com carinho, Oásis Prata', n: 'Feliz Natal',
  cap: 'Feliz Natal! 🤍🎄\n\nObrigada por cada pedido, cada foto e cada carinho esse ano. Que a sua noite seja leve e cheia de brilho.\n\n' + H });
add({ id: 'ano-01', cat: 'datas', k: 'fotoLogo', foto: 'f10', pos: '50% 20%', ey: 'Réveillon', t: 'De branco e de prata na virada.', n: 'Réveillon de branco',
  cap: 'O look da virada já tá decidido: branco com prata 🥂✨\n\nEscolhe a sua peça pra entrar em 2027 brilhando.' + BIO + '\n\n' + H });
add({ id: 'ano-02', cat: 'datas', k: 'frase', bg: 'osso', t: 'Feliz <i>2027</i>', sub: 'Que o novo ano brilhe como prata', n: 'Feliz 2027',
  cap: 'Feliz 2027! 🥂🤍\n\nQue esse ano venha leve, cheio de brilho e de coisa boa.\n\n' + H });

// ---------- STORIES (9:16) ----------
const S = (o) => add(Object.assign({ w: 1080, h: 1920, cat: 'stories' }, o));
S({ id: 'story-01', k: 'sCaixinha', bg: 'osso', n: 'Caixinha de dúvidas', tip: 'Cole a figurinha de perguntas no espaço em branco.' });
S({ id: 'story-02', k: 'sEnquete', bg: 'preto', fotos: ['f05', 'f14'], n: 'Enquete: qual você usaria?', tip: 'Cole a figurinha de enquete (A ou B) no espaço marcado.' });
S({ id: 'story-03', k: 'sLink', foto: 'f09', pos: '50% 20%', n: 'Reposição no site', tip: 'Cole a figurinha de link (o site) no espaço marcado.' });
S({ id: 'story-04', k: 'sDicas', bg: 'musgo', n: '3 dicas de cuidado', tip: 'Story educativo. Bom para os destaques "Cuidados".' });
S({ id: 'story-05', k: 'sNatal', foto: 'f07', pos: '50% 20%', n: 'Presente de Natal', tip: 'Cole a figurinha de link ou de contagem regressiva para o Natal.' });
S({ id: 'story-06', k: 'sFrase', bg: 'preto', t: 'Feliz <i>Natal</i>', n: 'Feliz Natal (story)', tip: 'Poste no dia 24 e 25/12.' });
S({ id: 'story-07', k: 'sFrase', bg: 'osso', t: 'Feliz <i>2027</i>', n: 'Feliz 2027 (story)', tip: 'Poste no dia 31/12 e 01/01.' });
S({ id: 'story-08', k: 'sSemana', bg: 'branco', n: 'Novidades da semana', tip: 'Segunda-feira: conte o que chegou ou o que voltou no site.' });

// ---------- DESTAQUES ----------
const D = [['sobre', 'Sobre'], ['colecoes', 'Coleções'], ['alura', 'Alura'], ['street', 'Street'], ['glow', 'Glow'], ['aura', 'Aura'], ['cuidados', 'Cuidados'], ['envios', 'Envios'], ['avaliacoes', 'Avaliações'], ['duvidas', 'Dúvidas']];
D.forEach(([ic, nm]) => ['osso', 'preto'].forEach(bg => add({ id: `destaque-${ic}-${bg}`, cat: 'destaques', k: 'destaque', ic, nm, bg, w: 1080, h: 1920, n: `${nm} · fundo ${bg === 'osso' ? 'claro' : 'escuro'}`, tip: `Nome do destaque: ${nm}` })));
add({ id: 'destaques-previa', cat: 'destaques', k: 'previaDestaques', bg: 'osso', w: 1080, h: 1350, n: 'Prévia dos destaques no perfil', tip: 'Assim fica a fila de destaques no seu perfil.' });


// ---------- PEÇAS E COLEÇÕES (fotos novas, sem preço) ----------
add({ id: 'pecas-01', cat: 'colecoes', k: 'fotoLogo', foto: 'f20', pos: '50% 22%', ey: 'Coleção Alura', t: 'Peças que não gritam, mas marcam.', n: 'Coleção Alura',
  cap: '✨ Alura nasceu pra quem entende que menos é mais.\n\nPeças delicadas, que acompanham você todo dia e fazem diferença no detalhe.' + BIO + '\n\n' + H });
add({ id: 'pecas-02', cat: 'colecoes', k: 'posterFoto', foto: 'f20', pos: '40% 30%', bg: 'musgo', t: 'Um brilho pra levar <i>no peito.</i>', n: 'Colar Alura',
  cap: 'Aquele colar que você coloca de manhã e esquece de tirar 🤍\n\nDa coleção Alura.' + BIO + '\n\n' + H });
add({ id: 'pecas-03', cat: 'pecas', k: 'fotoLogo', foto: 'f23', pos: '50% 50%', ey: 'Bracelete duo', t: 'Prata e dourado no mesmo pulso.', n: 'Bracelete duo',
  cap: 'O bracelete é um curinga no visual: prata e dourado juntos, sem medo de misturar ✨\n\nConhece o Bracelete duo?' + BIO + '\n\n' + H });
add({ id: 'pecas-04', cat: 'pecas', k: 'mosaico', fotos: ['f21', 'f24', 'f25', 'f26'], bg: 'osso', t: 'Bracelete <i>duo</i>', sub: 'com o anel que vira assunto', n: 'Bracelete duo em mosaico',
  cap: 'Quatro jeitos de ver o mesmo brilho 💫\n\nBracelete duo + anel: a dupla que combina com branco, com preto, com tudo.' + BIO + '\n\n' + H });
add({ id: 'pecas-05', cat: 'pecas', k: 'fotoLogo', foto: 'f15', pos: '50% 22%', ey: 'Statement', t: 'Brinco grande, atitude maior.', n: 'Brinco statement',
  cap: 'Tem dia que pede brinco grande 💥\n\nColar, pulseira e anel pra acompanhar. Prata do jeito que você gosta.' + BIO + '\n\n' + H });
add({ id: 'pecas-06', cat: 'colecoes', k: 'fotoLogo', foto: 'f27', pos: '50% 20%', ey: 'Dourados', t: 'Sim, a Oásis também tem dourado.', n: 'Coleção de dourados',
  cap: 'Quem diria, Oásis com uma coleção de dourados? ✨\n\nNem a gente esperava, mas ficou lindo demais. Já viu no site?' + BIO + '\n\n' + H });
add({ id: 'pecas-07', cat: 'pecas', k: 'fotoLogo', foto: 'f28', pos: '50% 40%', ey: 'Anéis finos', t: 'Pra empilhar sem medo.', n: 'Anéis finos',
  cap: 'Um, dois, três anéis... quem disse que tem limite? 💍\n\nAnéis finos foram feitos pra empilhar.' + BIO + '\n\n' + H });
add({ id: 'pecas-08', cat: 'colecoes', k: 'fotoLogo', foto: 'f18', pos: '50% 20%', ey: 'Alura', t: 'Sorriso e prata: combinação que não falha.', n: 'Alura com sorriso',
  cap: 'Peça delicada, sorriso aberto 🤍\n\nColar e piercing fake da coleção Alura.' + BIO + '\n\n' + H });
S({ id: 'story-09', k: 'sLink', up: 1, foto: 'f24', pos: '40% 50%', ey: 'Novidade', t: 'Bracelete <i>duo</i>', n: 'Bracelete duo (story)', tip: 'Cole a figurinha de link do produto no espaço marcado. Sem preço por enquanto.' });


add({ id: 'pecas-09', cat: 'colecoes', k: 'fotoLogo', foto: 'f32', pos: '50% 25%', ey: 'Coleção Aura', t: 'Peças pra você chamar de sua.', n: 'Coleção Aura',
  cap: 'A coleção Aura tá no ar 🚨\n\nPeças imperdíveis pra você chamar de sua. Choker, pulseira e anel pra montar o look do verão.' + BIO + '\n\n' + H });
add({ id: 'pecas-10', cat: 'pecas', k: 'fotoLogo', foto: 'f37', pos: '50% 30%', ey: 'Chocker ondulada', t: 'Uma onda de prata no pescoço.', n: 'Chocker ondulada',
  cap: 'A Chocker ondulada é aquele detalhe que muda o look inteiro 🌊\n\nUsa sozinha ou com um colar mais longo por baixo.' + BIO + '\n\n' + H });
add({ id: 'pecas-11', cat: 'pecas', k: 'mosaico', fotos: ['f35', 'f36', 'f40', 'f32'], bg: 'osso', t: 'Chocker <i>ondulada</i>', sub: 'do jeito que você quiser usar', n: 'Chocker ondulada em mosaico',
  cap: 'Quatro looks, uma choker 💫\n\nCom regata, com óculos branco, com muito sol. Qual é o seu?' + BIO + '\n\n' + H });
add({ id: 'pecas-12', cat: 'pecas', k: 'fotoLogo', foto: 'f43', pos: '50% 30%', ey: 'Colar veneziano bolinhas', t: 'Fininho e cheio de brilho.', n: 'Colar veneziano bolinhas',
  cap: 'O colar veneziano de bolinhas tem 60 cm e cai lindo em qualquer decote ✨\n\nCombina com tudo, do biquíni ao look da noite.' + BIO + '\n\n' + H });
add({ id: 'pecas-13', cat: 'pecas', k: 'mosaico', fotos: ['f38', 'f39', 'f41', 'f42'], bg: 'osso', t: 'Colar <i>veneziano</i>', sub: 'bolinhas · 60 cm', n: 'Colar veneziano em mosaico',
  cap: 'Fininho, longo e cheio de brilho 🤍\n\nO colar veneziano de bolinhas em quatro looks de verão.' + BIO + '\n\n' + H });
add({ id: 'pecas-14', cat: 'conteudo', k: 'posterFoto', foto: 'f31', pos: '62% 40%', bg: 'preto', t: 'Já parou pra pensar no que você <i>reflete?</i>', n: 'O que você reflete',
  cap: 'Já parou pra pensar no que você reflete? 🪞\n\nAs pessoas te olham e veem o que você mostra. Mostra o seu brilho.' + BIO + '\n\n' + H });
add({ id: 'pecas-15', cat: 'dona', k: 'fotoLogo', foto: 'f34', pos: '50% 30%', ey: 'Presença', t: 'Presença, prazer & poder.', n: 'Presença, prazer e poder',
  cap: 'Presença, prazer & poder: é isso que a Oásis quer que você sinta 🐚\n\nQuem tá na foto é a dona da marca, a Milena Marins (@_millenamarins), com brinco, colar de concha e anel.' + BIO + '\n\n' + H });
S({ id: 'story-10', k: 'sLink', foto: 'f35', pos: '50% 30%', ey: 'Coleção Aura', t: 'Chocker <i>ondulada</i>', n: 'Chocker ondulada (story)', tip: 'Cole a figurinha de link do produto no espaço marcado. Sem preço por enquanto.' });


// ---------- QUEM FAZ A OÁSIS (a dona, @_millenamarins) e GLOW ----------
add({ id: 'dona-01', cat: 'dona', k: 'posterFoto', foto: 'f45', pos: '30% 30%', bg: 'musgo', t: 'Uma pequena região fértil <i>em pleno deserto.</i>', n: 'Por que Oásis',
  cap: 'Por que Oásis? 🌿\n\nOásis é uma pequena região fértil em pleno deserto. E é isso que você é ✨\n\nCada peça foi escolhida pra te lembrar disso todo dia.' + BIO + '\n\n' + H });
add({ id: 'dona-02', cat: 'dona', k: 'fotoLogo', foto: 'f50', pos: '50% 30%', ey: 'Milena Marins', t: 'Quem escolhe cada peça da Oásis.', n: 'Quem faz a Oásis',
  cap: 'Prazer, por trás da Oásis tem a Milena Marins (@_millenamarins) 🤍\n\nÉ ela quem escolhe cada peça, pensa em cada coleção e cuida de cada pedido.' + BIO + '\n\n' + H });
add({ id: 'dona-03', cat: 'dona', k: 'fotoLogo', foto: 'f44', pos: '50% 30%', ey: 'Oásis', t: 'Você é o seu próprio oásis.', n: 'Seu próprio oásis',
  cap: 'Você é uma pequena região fértil em pleno deserto! ✨\n\nCuida de você, se enfeita pra você.' + BIO + '\n\n' + H });
add({ id: 'dona-04', cat: 'colecoes', k: 'fotoLogo', foto: 'f48', pos: '50% 30%', ey: 'Coleção Oásis', t: 'Brilho até no sorriso de lado.', n: 'Coleção Oásis',
  cap: 'Coleção Oásis tá lançada! ✨\n\nArgolinhas, piercing fake e colar fininho pra usar todo dia.' + BIO + '\n\n' + H });
add({ id: 'dona-05', cat: 'pecas', k: 'fotoLogo', foto: 'f47', pos: '50% 55%', ey: 'Brinco gota', t: 'O brinco que emoldura o rosto.', n: 'Brinco gota',
  cap: 'Brinco gota: aquele que emoldura o rosto e combina com tudo 💫\n\nCom cabelo solto ou preso, ele aparece do mesmo jeito.' + BIO + '\n\n' + H });
add({ id: 'glow-01', cat: 'colecoes', k: 'fotoLogo', foto: 'f52', pos: '50% 25%', ey: 'Coleção Glow', t: 'Veio com tudo.', n: 'Coleção Glow',
  cap: 'Coleção Glow veio com tudo ✨\n\nBrinco gota, colar e pulseira pra brilhar do começo ao fim do look.' + BIO + '\n\n' + H });
add({ id: 'glow-02', cat: 'colecoes', k: 'mosaico', fotos: ['f50', 'f51', 'f47', 'f52'], bg: 'osso', t: 'Coleção <i>Glow</i>', sub: 'brilho do começo ao fim do look', n: 'Coleção Glow em mosaico',
  cap: 'Glow em quatro tempos 💫\n\nQual dessas fotos é a sua cara?' + BIO + '\n\n' + H });
S({ id: 'story-12', k: 'sZap', bg: 'osso', n: 'Pedidos pelo WhatsApp', tip: 'Cole a figurinha de link (wa.me/5521991820325) no espaço marcado.' });
S({ id: 'story-11', k: 'sLink', up: 1, lab: 'menção @_millenamarins aqui', foto: 'f48', pos: '50% 30%', ey: 'Quem faz', t: 'Conheça a <i>dona</i>', n: 'Conheça a dona (story)', tip: 'Cole a figurinha de menção @_millenamarins no espaço marcado.' });


// ---------- FRASES COM O Á (a letra A da logo dentro do texto) ----------
const FA = (o) => add(Object.assign({ cat: 'frases', k: 'fraseA' }, o));
FA({ id: 'frase-01', bg: 'osso', ey: 'Oásis', t: 'Seja o seu próprio <i>o{Á}sis.</i>', n: 'Seja o seu próprio oásis',
  cap: 'Seja o seu próprio oásis 🌿\n\nAquele lugar onde você respira, se cuida e se enfeita pra você mesma.' + BIO + '\n\n' + H });
FA({ id: 'frase-02', bg: 'preto', ey: 'Coleção Aura', t: '{A}ura é o que fica <i>quando você sai.</i>', fs: 104, n: 'Aura é o que fica',
  cap: 'Aura é o que fica quando você sai da sala ✨\n\nA coleção Aura foi feita pra isso.' + BIO + '\n\n' + H });
add({ id: 'frase-03', cat: 'frases', k: 'fotoLogo', foto: 'f20', pos: '50% 22%', ey: 'Coleção Alura', t: '{A}lura: menos é mais.', n: 'Alura: menos é mais',
  cap: 'Alura: menos é mais 🤍\n\nPeças delicadas que não gritam, mas marcam.' + BIO + '\n\n' + H });
FA({ id: 'frase-04', bg: 'musgo', ey: 'Prata', t: 'Pr{a}ta que <i>acompanha</i> você.', n: 'Prata que acompanha você',
  cap: 'Do café da manhã ao rolê da noite: prata que acompanha você ✨' + BIO + '\n\n' + H });
add({ id: 'frase-05', cat: 'frases', k: 'fotoLogo', foto: 'f32', pos: '50% 25%', ey: 'Coleção Aura', t: '{A}titude também brilha.', n: 'Atitude também brilha',
  cap: 'Atitude também brilha, e combina com prata 💫' + BIO + '\n\n' + H });
FA({ id: 'frase-06', bg: 'osso', ey: 'Você', t: 'Você é um <i>o{Á}sis</i> em pleno deserto.', fs: 108, n: 'Você é um oásis',
  cap: 'Você é uma pequena região fértil em pleno deserto ✨\n\nNunca esquece disso.' + BIO + '\n\n' + H });
add({ id: 'frase-07', cat: 'frases', k: 'posterFoto', foto: 'f52', pos: '30% 30%', bg: 'preto', t: '{A}mor-próprio <i>também brilha.</i>', n: 'Amor-próprio também brilha',
  cap: 'Amor-próprio também brilha 🤍\n\nSe enfeita pra você.' + BIO + '\n\n' + H });
FA({ id: 'frase-08', bg: 'preto', ey: 'Novidade', t: '{A}cabou de <i>chegar.</i>', n: 'Acabou de chegar',
  cap: 'Acabou de chegar e já tá no site 👀✨\n\nCorre que tem pouca unidade.' + BIO + '\n\n' + H });
S({ id: 'story-13', k: 'sFrase', bg: 'osso', t: '{A}cabou de <i>chegar</i>', n: 'Acabou de chegar (story)', tip: 'Poste quando entrar peça nova e cole a figurinha de link embaixo.' });
S({ id: 'story-14', k: 'sFrase', bg: 'preto', t: 'Seu <i>o{Á}sis</i> de prata', n: 'Seu oásis de prata (story)', tip: 'Bom para abrir a semana ou fechar os stories do dia.' });


// ---------- PACK DE FIM DE ANO (fotos reais do Pexels: bolinhas, estrela, globos, champanhe) ----------
const HN = '\n\n#oasisprata #joiasdeprata #natal #presentedenatal #acessoriosfemininos', HA = '\n\n#oasisprata #joiasdeprata #reveillon #anonovo #acessoriosfemininos';
const FX = (o) => add(Object.assign({ cat: 'festas' }, o));
// fotos reais do Pexels com o tratamento de cor da marca: tudo prata, o verde vira verde mata
FX({ id: 'festa-01', k: 'fotoCartao', foto: 'y01', pos: '50% 50%', dark: 1, ey: 'Natal', t: 'Feliz <i>Natal</i>', sub: 'Que a sua noite brilhe como prata.', n: 'Feliz Natal (fundo verde)',
  cap: 'Feliz Natal! 🤍🎄\n\nQue a sua noite seja leve, cheia de gente querida e de brilho. Obrigada por estar com a Oásis esse ano.' + BIO + HN });
FX({ id: 'festa-02', k: 'fotoCartao', foto: 'y04', pos: '50% 50%', ey: 'Presente de Natal', t: 'Presente que <i>brilha</i> o ano todo.', fs: 70, n: 'Presente que brilha',
  cap: 'Presente bom é aquele que ela usa todo dia, não só no Natal ✨\n\nChama a gente no WhatsApp que a gente te ajuda a escolher.' + BIO + HN });
FX({ id: 'festa-03', k: 'posterFoto', foto: 'y02', pos: '50% 50%', bg: 'musgo', t: 'A estrela da noite <i>é você.</i>', n: 'A estrela da noite',
  cap: 'Na noite de Natal, a estrela é você ⭐🤍\n\nCapricha no look e deixa a prata fazer o resto.' + BIO + HN });
FX({ id: 'festa-04', k: 'fotoCartao', foto: 'y06', pos: '50% 50%', ey: 'Natal', t: 'Guia de <i>presentes</i>', sub: 'Pra mãe, pra amiga, pra irmã… e pra você.', fs: 76, n: 'Guia de presentes (foto)',
  cap: 'Não sabe o que dar de presente? A gente ajuda 🎁\n\nPra mãe, um colar delicado. Pra amiga, um brinco que chama atenção. Pra irmã, uma pulseira. E pra você… o que quiser 😌' + BIO + HN });
FX({ id: 'festa-05', k: 'fotoTopo', foto: 'y03', pos: '50% 60%', ey: 'Natal', t: 'Feliz <i>Natal</i>', sub: 'com carinho, Oásis Prata', n: 'Feliz Natal (árvore)',
  cap: 'Feliz Natal! 🎄🤍\n\nQue a sua noite seja cheia de luz.' + BIO + HN });
FX({ id: 'festa-06', k: 'fotoCartao', foto: 'y10', pos: '50% 40%', dark: 1, ey: 'Réveillon', t: 'Feliz <i>2027</i>', sub: 'Que o novo ano brilhe como prata.', n: 'Feliz 2027 (globos)',
  cap: 'Feliz 2027! 🥂✨\n\nQue esse ano venha leve, cheio de brilho e de coisa boa pra você.' + BIO + HA });
FX({ id: 'festa-07', k: 'posterFoto', foto: 'y13', pos: '40% 50%', bg: 'musgo', t: 'Brilho pra <i>virada.</i>', n: 'Brilho pra virada',
  cap: 'O look da virada já tá decidido: branco com prata 🥂\n\nEscolhe a sua peça e chega em 2027 brilhando.' + BIO + HA });
FX({ id: 'festa-08', k: 'posterFoto', foto: 'y11', pos: '50% 50%', bg: 'musgo', t: 'Que 2027 venha <i>leve.</i>', n: 'Que 2027 venha leve',
  cap: 'Que 2027 venha leve, verde e cheio de brilho 🌿✨\n\nObrigada por cada pedido e cada carinho em 2026.' + BIO + HA });
FX({ id: 'festa-09', k: 'perguntaFoto', foto: 'y07', pos: '50% 50%', t: 'Últimos dias para o <i>presente</i>', items: ['Escolha a peça no catálogo', 'Chame no WhatsApp', 'A gente confirma o envio pra você'], foot: 'Prata é presente que não sai de moda.', n: 'Últimos dias para o presente',
  cap: 'Ainda dá tempo de garantir o presente de Natal 🎁\n\nChama no WhatsApp que a gente confirma o prazo de envio pra sua cidade.' + BIO + HN });
// stories
S({ id: 'story-15', cat: 'festas', k: 'fotoCartao', dark: 1, foto: 'y02', pos: '50% 50%', ey: 'Natal', t: 'Feliz <i>Natal</i>', sub: 'que a sua noite brilhe como prata', n: 'Feliz Natal (story)', tip: 'Poste no dia 24 e no dia 25/12.' });
S({ id: 'story-16', cat: 'festas', k: 'fotoCartao', dark: 1, foto: 'y10', pos: '50% 50%', ey: 'Réveillon', t: 'Feliz <i>2027</i>', sub: 'obrigada por esse ano com a gente', n: 'Feliz 2027 (story)', tip: 'Poste no dia 31/12 e no dia 01/01.' });
S({ id: 'story-17', cat: 'festas', k: 'fotoCartao', foto: 'y08', pos: '50% 50%', ey: 'Natal', t: 'Garanta o <i>presente</i>', sub: 'chama no WhatsApp (21) 99182-0325', lab: 'figurinha de link aqui', n: 'Garanta o presente (story)', tip: 'Cole a figurinha de link do WhatsApp ou do catálogo no espaço marcado.' });
S({ id: 'story-18', cat: 'festas', k: 'fotoCartao', dark: 1, foto: 'y14', pos: '50% 50%', ey: 'Contagem', t: 'Falta <i>pouco</i> pro Natal', sub: 'cole a figurinha de contagem regressiva abaixo', n: 'Contagem pro Natal (story)', tip: 'Cole a figurinha de contagem regressiva do Instagram.' });


// ---------- COLAR × DECOTE (série no estilo do guia de camadas) ----------
const DX = (o) => add(Object.assign({ cat: 'decotes', k: 'decote', bg: 'osso' }, o));
add({ id: 'decote-00', cat: 'decotes', k: 'decoteCapa', bg: 'osso', t: 'Qual colar combina com o <i>seu decote?</i>', nomes: ['V', 'Redondo', 'Cavado', 'Tomara que caia', 'Ombro a ombro', 'Gola alta', 'Frente única', 'Camisa aberta'], n: 'Qual colar combina com o seu decote',
  cap: 'Salva esse guia pra não errar mais na combinação 📌\n\nCada decote pede um colar diferente. Nos próximos posts a gente mostra um por um.' + BIO + '\n\n' + H });
DX({ id: 'decote-01', k: 'decoteFoto', foto: 'f20', pos: '45% 30%', dec: 'v', t: 'Decote <i>em V</i>', kit: [['1 colar', 'Chocker aro V', 'acompanha o V', 'k01'], ['Mix', '+ pingente de concha', 'dois níveis', 'k04'], ['Brinco', 'Brinco gota', 'alonga o rosto', 'k05']], n: 'Decote em V',
  cap: 'Decote em V: o kit perfeito 🤍\n\n1 colar: Chocker aro V\nMix: pingente de concha\nBrinco: Brinco gota\n\nSalva pra montar o seu look. Qual peça você levaria?' + BIO + '\n\n' + H });
DX({ id: 'decote-02', k: 'decoteFoto', foto: 'f33', pos: '20% 50%', dec: 'redondo', t: 'Decote <i>redondo</i>', kit: [['1 colar', 'Chocker ondulada', 'rente ao pescoço', 'k02'], ['Mix', '+ colar veneziano', 'o longo por cima', 'k03'], ['Brinco', 'Piercing fake sereia', 'delicado', 'k09']], n: 'Decote redondo',
  cap: 'Decote redondo: o kit perfeito 🤍\n\n1 colar: Chocker ondulada\nMix: colar veneziano\nBrinco: Piercing fake sereia\n\nSalva pra montar o seu look. Qual peça você levaria?' + BIO + '\n\n' + H });
DX({ id: 'decote-03', k: 'decoteFoto', foto: 'd03', pos: '45% 30%', dec: 'cavado', t: 'Decote <i>cavado</i>', kit: [['1 colar', 'Pingente de concha', 'no meio do colo', 'k04'], ['Mix', '+ Chocker aro V', 'fio curto em cima', 'k01'], ['Brinco', 'Brinco leque', 'médio, sem pesar', 'k06']], n: 'Decote cavado',
  cap: 'Decote cavado: o kit perfeito 🤍\n\n1 colar: Pingente de concha\nMix: Chocker aro V\nBrinco: Brinco leque\n\nSalva pra montar o seu look. Qual peça você levaria?' + BIO + '\n\n' + H });
DX({ id: 'decote-04', k: 'decoteFoto', foto: 'f52', pos: '50% 30%', dec: 'tomara', t: 'Tomara que <i>caia</i>', kit: [['1 colar', 'Chocker ondulada', 'brilho no colo', 'k02'], ['Mix', '+ colar veneziano', 'camadas livres', 'k03'], ['Brinco', 'Brinco gota', 'combina com o colo à mostra', 'k05']], n: 'Tomara que caia',
  cap: 'Tomara que caia: o kit perfeito 🤍\n\n1 colar: Chocker ondulada\nMix: colar veneziano\nBrinco: Brinco gota\n\nSalva pra montar o seu look. Qual peça você levaria?' + BIO + '\n\n' + H });
DX({ id: 'decote-05', k: 'decoteFoto', foto: 'd02', pos: '70% 20%', dec: 'canoa', t: 'Ombro a <i>ombro</i>', kit: [['1 colar', 'Chocker aro V', 'o colo de moldura', 'k01'], ['Mix', '+ Chocker ondulada', 'dois níveis', 'k02'], ['Brinco', 'Brinco leque', 'os ombros pedem destaque', 'k06']], n: 'Ombro a ombro',
  cap: 'Ombro a ombro: o kit perfeito 🤍\n\n1 colar: Chocker aro V\nMix: Chocker ondulada\nBrinco: Brinco leque\n\nSalva pra montar o seu look. Qual peça você levaria?' + BIO + '\n\n' + H });
DX({ id: 'decote-06', k: 'decoteFoto', foto: 'd01', pos: '55% 75%', dec: 'gola', t: 'Gola <i>alta</i>', kit: [['1 colar', 'Colar veneziano', 'longo, por cima', 'k03'], ['Extra', 'Hand chain bolinhas', 'brilho na mão', 'k10'], ['Brinco', 'Brinco gota', 'lindo com cabelo preso', 'k05']], n: 'Gola alta',
  cap: 'Gola alta: o kit perfeito 🤍\n\n1 colar: Colar veneziano\nExtra: Hand chain bolinhas\nBrinco: Brinco gota\n\nSalva pra montar o seu look. Qual peça você levaria?' + BIO + '\n\n' + H });
DX({ id: 'decote-07', k: 'decoteFoto', foto: 'f02', pos: '35% 20%', dec: 'halter', t: 'Frente <i>única</i>', kit: [['Brinco', 'Brinco gota', 'o protagonista', 'k05'], ['Ou', 'Brinco leque', 'statement', 'k06'], ['Ou', 'Argolinhas + piercing', 'moderno', 'k07']], n: 'Frente única',
  cap: 'Frente única: o kit perfeito 🤍\n\nBrinco: Brinco gota\nOu: Brinco leque\nOu: Argolinhas + piercing\n\nSalva pra montar o seu look. Qual peça você levaria?' + BIO + '\n\n' + H });
DX({ id: 'decote-08', k: 'decoteFoto', foto: 'f45', pos: '35% 40%', dec: 'camisa', t: 'Camisa <i>aberta</i>', kit: [['1 colar', 'Colar com pingente', 'no meio da gola', 'k08'], ['Mix', '+ Chocker aro V', 'camadas finas', 'k01'], ['Brinco', 'Argolinhas + piercing', 'combinação moderna', 'k07']], n: 'Camisa aberta',
  cap: 'Camisa aberta: o kit perfeito 🤍\n\n1 colar: Colar com pingente\nMix: Chocker aro V\nBrinco: Argolinhas + piercing\n\nSalva pra montar o seu look. Qual peça você levaria?' + BIO + '\n\n' + H });


// ---------- VITRINE DO CATÁLOGO (fotos e nomes oficiais do catálogo Kyte, sem preço) ----------
const VX = (o) => add(Object.assign({ cat: 'catalogo', bg: 'osso' }, o));
VX({ id: 'vit-01', k: 'vitrine', ey: 'Vitrine', t: 'Nossos <i>anéis</i>', itens: [['c05', 'Anel Jane'], ['c06', 'Anel quadrado'], ['c07', 'Anel solitário'], ['c08', 'Anel zircônia oval']], n: 'Vitrine de anéis',
  cap: 'Qual desses é a sua cara? 💍\n\nAnel Jane, quadrado, solitário ou zircônia oval. Cada um com o número na descrição do catálogo.' + BIO + '\n\n' + H });
VX({ id: 'vit-02', k: 'produto', foto: 'c04', t: 'O V que valoriza <i>o colo</i>', nome: 'Chocker aro V', desc: 'Fininho, rente ao pescoço e com o V na medida certa. Combina com decote, regata e camisa aberta.', n: 'Chocker aro V',
  cap: 'A Chocker aro V é aquele colar que você coloca e não tira mais 🤍\n\nFininho, com o V na medida, valoriza qualquer decote.' + BIO + '\n\n' + H });
VX({ id: 'vit-03', k: 'produto', foto: 'c02', t: 'Brilho até <i>na mão</i>', nome: 'Hand chain bolinhas', desc: 'Pulseira que sobe até o dedo, com bolinhas delicadas. Diferente, leve e cheia de charme.', n: 'Hand chain bolinhas',
  cap: 'Já conhece a hand chain? 💫\n\nUma pulseira que sobe até o dedo, com bolinhas delicadas. É detalhe que todo mundo repara.' + BIO + '\n\n' + H });
VX({ id: 'vit-04', k: 'produto', foto: 'c03', t: 'Brilho <i>sem furar</i>', nome: 'Piercing fake sereia', desc: 'Encaixa na orelha, sem furo novo. Cara de vários piercings com zero dor.', n: 'Piercing fake sereia',
  cap: 'Quer cara de piercing sem furar nada? 🧜‍♀️\n\nO Piercing fake sereia encaixa na orelha e dá aquele brilho a mais.' + BIO + '\n\n' + H });
VX({ id: 'vit-05', k: 'produto', foto: 'c01', ey: 'Natal', t: 'Presente <i>pra ele</i>', nome: 'Cordão cartie masculino', desc: 'Corrente de elos alongados, no comprimento certo pra usar por cima da camiseta.', n: 'Presente pra ele',
  cap: 'Natal chegando e o presente dele ainda não tá resolvido? 🎁\n\nO Cordão cartie masculino é aquele presente que ele vai usar todo dia.' + BIO + '\n\n' + H });
VX({ id: 'vit-06', k: 'checklist', t: 'Descubra o número <i>do seu anel</i>', items: ['Pegue um anel que sirva no dedo que você quer usar', 'Meça a parte de dentro com uma régua, em milímetros', 'Ou enrole uma tira de papel no dedo e meça a volta', 'Manda a medida no WhatsApp', 'A gente te diz o número certo'], n: 'Descubra o número do seu anel',
  cap: 'Na dúvida do tamanho do anel? Salva esse post 📏\n\nMede em casa e manda pra gente no WhatsApp que a gente te ajuda a escolher o número certo.' + BIO + '\n\n' + H });
S({ id: 'story-19', cat: 'catalogo', k: 'vitrine', bg: 'osso', ey: 'Catálogo', t: 'Já viu o <i>catálogo?</i>', itens: [['c04', 'Chocker aro V'], ['c05', 'Anel Jane'], ['c02', 'Hand chain'], ['c03', 'Piercing fake']], lab: 'figurinha de link aqui', n: 'Catálogo (story)', tip: 'Cole a figurinha de link do catálogo no espaço marcado.' });


// ---------- CROQUI DE ESTILISTA: colar × decote (desenho) ----------
const CQ = (o) => add(Object.assign({ cat: 'croquis', k: 'croquiPost', bg: 'osso' }, o));
CQ({ id: 'croqui-01', dec: 'v', hair: 'coque', t: 'Decote <i>em V</i>', looks: [{ rot: 'Só um colar', colares: ['aroV'], brinco: 'gota', pecas: ['Chocker aro V', 'Brinco gota'] }, { rot: 'Mix', colares: ['aroV', 'concha'], brinco: 'gota', pecas: ['Chocker aro V', '+ pingente de concha', 'Brinco gota'] }], n: 'Croqui · decote em V',
  cap: 'Decote em V, desenhado do jeito certo ✏️🤍\n\nSó um colar: Chocker aro V.\nMix: Chocker aro V + pingente de concha.\nBrinco gota nos dois.\n\nQual você usaria?' + BIO + '\n\n' + H });
CQ({ id: 'croqui-02', dec: 'redondo', hair: 'solto', t: 'Decote <i>redondo</i>', looks: [{ rot: 'Só um colar', colares: ['ondulada'], brinco: 'piercing', pecas: ['Chocker ondulada', 'Piercing + ear cuff'] },{ rot: 'Mix', colares: ['ondulada', 'veneziano'], brinco: 'piercing', pecas: ['Chocker ondulada', '+ veneziano bolinhas', 'Piercing + ear cuff'] }], n: 'Croqui · decote redondo',
  cap: 'Decote redondo pede colar rente ao pescoço.\n\nSó um colar: Chocker ondulada.\nMix: Chocker ondulada + veneziano bolinhas.\nPiercing e ear cuff pra completar.\n\nQual você usaria?' + BIO + '\n\n' + H });
CQ({ id: 'croqui-03', dec: 'cavado', hair: 'cachos', t: 'Decote <i>cavado</i>', looks: [{ rot: 'Só um colar', colares: ['concha'], brinco: 'leque', pecas: ['Colar de concha', 'Brinco leque'] },{ rot: 'Mix', colares: ['aroV', 'concha'], brinco: 'leque', pecas: ['Chocker aro V', '+ colar de concha', 'Brinco leque'] }], n: 'Croqui · decote cavado',
  cap: 'Decote cavado é espaço pra pingente aparecer 🐚\n\nSó um colar: colar de concha.\nMix: Chocker aro V + colar de concha.\nBrinco leque nos dois.\n\nQual você usaria?' + BIO + '\n\n' + H });
CQ({ id: 'croqui-04', dec: 'tomara', hair: 'coque', t: 'Tomara <i>que caia</i>', looks: [{ rot: 'Só um colar', colares: ['ondulada'], brinco: 'gota', pecas: ['Chocker ondulada', 'Brinco gota'] },{ rot: 'Mix', colares: ['ondulada', 'veneziano'], brinco: 'gota', pecas: ['Chocker ondulada', '+ veneziano bolinhas', 'Brinco gota'] }], n: 'Croqui · tomara que caia',
  cap: 'Ombro de fora, colo livre: é aqui que a prata brilha.\n\nSó um colar: Chocker ondulada.\nMix: Chocker ondulada + veneziano bolinhas.\nBrinco gota nos dois.\n\nQual você usaria?' + BIO + '\n\n' + H });
CQ({ id: 'croqui-05', dec: 'ombro', hair: 'solto', t: 'Ombro <i>a ombro</i>', looks: [{ rot: 'Só um colar', colares: ['aroV'], brinco: 'leque', pecas: ['Chocker aro V', 'Brinco leque'] },{ rot: 'Mix', colares: ['aroV', 'ondulada'], brinco: 'leque', pecas: ['Chocker aro V', '+ Chocker ondulada', 'Brinco leque'] }], n: 'Croqui · ombro a ombro',
  cap: 'Ombro a ombro combina com choker e brinco que aparece.\n\nSó um colar: Chocker aro V.\nMix: aro V + ondulada, uma em cima da outra.\nBrinco leque nos dois.\n\nQual você usaria?' + BIO + '\n\n' + H });
CQ({ id: 'croqui-06', dec: 'gola', hair: 'coque', t: 'Gola <i>alta</i>', looks: [{ rot: 'Só um colar', colares: ['veneziano'], brinco: 'gota', pecas: ['Veneziano bolinhas longo', 'Brinco gota'] },{ rot: 'Sem colar', colares: [], brinco: 'leque', pecas: ['Só o brinco leque', '(a gola já enfeita)'] }], n: 'Croqui · gola alta',
  cap: 'Gola alta: ou colar longo por cima, ou deixa o brinco brilhar sozinho.\n\nOpção 1: veneziano bolinhas longo + brinco gota.\nOpção 2: sem colar, só o brinco leque.\n\nQual você usaria?' + BIO + '\n\n' + H });
CQ({ id: 'croqui-07', dec: 'halter', hair: 'cachos', t: 'Frente <i>única</i>', looks: [{ rot: 'Brinco gota', colares: [], brinco: 'gota', pecas: ['Sem colar', 'Brinco gota'] },{ rot: 'Brinco leque', colares: [], brinco: 'leque', pecas: ['Sem colar', 'Brinco leque'] }], n: 'Croqui · frente única',
  cap: 'Frente única já tem a alça no pescoço: o destaque fica no brinco.\n\nOpção 1: brinco gota.\nOpção 2: brinco leque.\nColar aqui é dispensável.\n\nQual você usaria?' + BIO + '\n\n' + H });
CQ({ id: 'croqui-08', dec: 'camisa', hair: 'coque', t: 'Camisa <i>aberta</i>', looks: [{ rot: 'Só um colar', colares: ['placa'], brinco: 'argolas', pecas: ['Colar com pingente', 'Argolas + ear cuff'] },{ rot: 'Mix', colares: ['aroV', 'placa'], brinco: 'argolas', pecas: ['Chocker aro V', '+ colar com pingente', 'Argolas + ear cuff'] }], n: 'Croqui · camisa aberta',
  cap: 'Camisa aberta no colo é a vitrine do pingente.\n\nSó um colar: colar com pingente.\nMix: Chocker aro V + colar com pingente.\nArgolas e ear cuff nos dois.\n\nQual você usaria?' + BIO + '\n\n' + H });

if (typeof module !== 'undefined') module.exports = { L, H, D }; else window.PIECES = L, window.DEST = D;
