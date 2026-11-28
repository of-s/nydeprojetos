// Conteúdo do site em um só lugar: edite aqui textos, serviços, projetos e contatos.
import type { ArtVariant } from '../components/ProjectArt'

export const WHATSAPP = '5521990376802'
export const waLink = (msg?: string) =>
  `https://wa.me/${WHATSAPP}${msg ? `?text=${encodeURIComponent(msg)}` : ''}`

export const socials = [
  { label: 'WhatsApp', value: '(21) 99037-6802', href: waLink() },
  { label: 'Instagram', value: '@nyde.creative', href: 'https://www.instagram.com/nyde.creative' },
  { label: 'LinkedIn', value: 'Stephany Guimarães', href: 'https://www.linkedin.com/in/stephanyguimaraes' },
]

export const nav = [
  { label: 'Agência', href: '#agencia' },
  { label: 'Serviços', href: '#servicos' },
  { label: 'Pacotes', href: '#pacotes' },
  { label: 'Projetos', href: '#projetos' },
  { label: 'Como funciona', href: '#experiencia' },
  { label: 'Dúvidas', href: '#duvidas' },
  { label: 'Contato', href: '#contato' },
]

export type Category = { key: string; title: string; art: ArtVariant; items: { t: string; d: string }[] }

export const categories: Category[] = [
  { key: 'sites', title: 'Sites', art: 'site-a', items: [
    { t: 'Site link na bio', d: 'Página única para o Instagram' },
    { t: 'Site institucional', d: 'A cara da sua empresa' },
    { t: 'Landing page de venda', d: 'Foco em converter' },
    { t: 'Portfólio online', d: 'Seus trabalhos em destaque' },
    { t: 'Site de uma página', d: 'Tudo em um só lugar' }] },
  { key: 'lojas', title: 'Lojas virtuais', art: 'monolith', items: [
    { t: 'Loja virtual (e-commerce)', d: 'Venda com carrinho' },
    { t: 'Catálogo com carrinho', d: 'Pedido direto' },
    { t: 'Loja no Instagram', d: 'Vitrine integrada' },
    { t: 'Página de produto', d: 'Um produto, bem contado' }] },
  { key: 'catálogos', title: 'Catálogos', art: 'grid', items: [
    { t: 'Catálogo de produtos', d: 'Organizado e bonito' },
    { t: 'Cardápio digital', d: 'Restaurante e delivery' },
    { t: 'Catálogo de serviços', d: 'Com preços' },
    { t: 'Portfólio visual', d: 'Fotos do seu trabalho' }] },
  { key: 'convites', title: 'Convites & eventos', art: 'arch', items: [
    { t: 'Convite digital', d: 'Aniversário, chá, batizado' },
    { t: 'Site de casamento', d: 'História e detalhes' },
    { t: 'Lista de presentes', d: 'O convidado reserva' },
    { t: 'Confirmação de presença', d: 'RSVP automático' },
    { t: 'Save the date', d: 'Com contagem regressiva' }] },
  { key: 'agendamento', title: 'Agendamento', art: 'orbit', items: [
    { t: 'Sistema de agendamento', d: 'O cliente marca sozinho' },
    { t: 'Central de atendimento', d: 'Scripts prontos' },
    { t: 'Confirmação de consulta', d: 'Com lembrete' },
    { t: 'Lembretes automáticos', d: 'Reduz faltas' }] },
  { key: 'planilhas', title: 'Planilhas inteligentes', art: 'site-c', items: [
    { t: 'Planilha inteligente', d: 'Controle que calcula' },
    { t: 'Simulador / calculadora', d: 'Resultado na hora' },
    { t: 'Dashboard de indicadores', d: 'Seus números claros' },
    { t: 'Controle de clientes', d: 'Tudo num lugar' }] },
  { key: 'geradores', title: 'Geradores', art: 'wave', items: [
    { t: 'Gerador de orçamento', d: 'Pronto em 1 minuto' },
    { t: 'Gerador de proposta', d: 'Montada na hora' },
    { t: 'Gerador de mensagens', d: 'WhatsApp e cobrança' },
    { t: 'Gerador de contrato', d: 'Modelo reutilizável' }] },
  { key: 'pdfs', title: 'PDFs & currículos', art: 'site-b', items: [
    { t: 'Proposta comercial', d: 'Com cara profissional' },
    { t: 'Guia ou manual', d: 'Passo a passo' },
    { t: 'Apostila', d: 'Material de curso' },
    { t: 'E-book', d: 'Conteúdo para captar' },
    { t: 'Cartão de visita digital', d: 'Seu contato na palma da mão' },
    { t: 'Currículo essencial', d: 'Modelo limpo, pronto em 24h' },
    { t: 'Currículo profissional', d: 'Design que valoriza sua carreira' },
    { t: 'Organização de LinkedIn', d: 'Perfil alinhado ao currículo' },
    { t: 'Carta de apresentação', d: 'No mesmo estilo do currículo' }] },
  { key: 'identidade', title: 'Identidade visual', art: 'split', items: [
    { t: 'Logo', d: 'A marca da sua marca' },
    { t: 'Paleta de cores', d: 'Identidade coesa' },
    { t: 'Tipografia da marca', d: 'As fontes certas' },
    { t: 'Kit de marca completo', d: 'Tudo junto' }] },
]

export type Project = { title: string; category: string; url: string }

export const projects: Project[] = [
  { title: 'Dra. Yasmin de Almeida', category: 'Site · Medicina', url: 'https://drayasmin.github.io/web/' },
  { title: 'Dra. Livia Horovitz', category: 'Página · Ginecologia', url: 'https://of-s.github.io/DraLivia-/' },
  { title: 'Humaniza Office', category: 'Site · Serviços', url: 'https://humaoffice.github.io/o/' },
]

// Etapas reais com prazos (ajuste os prazos aqui)
export const process = [
  { n: '01', title: 'Conversa', when: 'Dia 1', desc: 'Você conta sua ideia pelo WhatsApp. Entendemos seu negócio, seu público e o que você precisa.' },
  { n: '02', title: 'Proposta', when: 'Em até 24h', desc: 'Você recebe a proposta com escopo, prazo e investimento. Sem surpresas.' },
  { n: '03', title: 'Criação', when: 'Até 7 dias úteis', desc: 'Criamos a primeira versão completa e você acompanha tudo de perto.' },
  { n: '04', title: 'Ajustes e entrega', when: 'Até 3 dias úteis', desc: 'Refinamos cada detalhe até você aprovar e colocamos tudo no ar.' },
]

export const reasons = [
  { title: 'Direto com a fundadora', desc: 'Você fala com quem cria. Sem intermediários, sem atendimento genérico.' },
  { title: 'Olhar de quem vende', desc: '10 anos de mercado e vendas aplicados para o seu site converter, não só ficar bonito.' },
  { title: 'Pronto para o WhatsApp', desc: 'Cada projeto é pensado para levar o cliente até a conversa e o fechamento.' },
]

export const guarantee = {
  title: 'ajustes até você aprovar',
  desc: 'Você paga 50% para começar e os outros 50% só quando aprovar o resultado final.',
}

export const faq = [
  { q: 'Quanto tempo leva para ficar pronto?', a: 'Em média de 7 a 15 dias úteis, dependendo do projeto. O prazo exato vem na proposta.' },
  { q: 'Como funciona o pagamento?', a: '50% para iniciar e 50% na aprovação final. Aceitamos Pix e cartão.' },
  { q: 'O domínio e a hospedagem estão inclusos?', a: 'O domínio próprio (ex.: seunegocio.com.br) é comprado à parte, no seu nome, e ajudamos você a registrar. Se preferir, também podemos publicar em plataformas gratuitas. Em ambos os casos, cuidamos de toda a publicação do site.' },
  { q: 'Posso pedir alterações?', a: 'Sim. Os ajustes estão inclusos até 15 dias após a aprovação. Depois desse prazo, novas alterações têm custo à parte.' },
  { q: 'Preciso ter logo e textos prontos?', a: 'Não. Ajudamos com os textos e, se precisar, criamos também a sua identidade visual.' },
  { q: 'Vocês atendem fora do Rio?', a: 'Sim. O atendimento é 100% online, para todo o Brasil e o mundo.' },
]

export const stats = [
  { value: 10, prefix: '', suffix: '+', label: 'Anos de experiência' },
  { value: 100, prefix: '', suffix: '%', label: 'Feito sob medida para você' },
  { value: 24, prefix: 'até ', suffix: 'h', label: 'Para responder no WhatsApp' },
]

/* ── Quiz: sugere serviços com base nas respostas ── */
export type QOpt = { t: string; w: Record<string, number>; track?: 'neg' | 'evt' }
export type QQuestion = { q: string; opts: QOpt[] }

export const quizStart: QQuestion = { q: 'O seu projeto é para...', opts: [
  { t: 'Um negócio ou empresa', track: 'neg', w: { sites: 2, identidade: 1, pdfs: 1 } },
  { t: 'Uma loja ou vendas', track: 'neg', w: { lojas: 2, 'catálogos': 1, sites: 1 } },
  { t: 'Uma clínica ou consultório', track: 'neg', w: { agendamento: 2, sites: 1 } },
  { t: 'Conteúdo ou infoproduto', track: 'neg', w: { pdfs: 2, sites: 1, identidade: 1 } },
  { t: 'Um evento ou algo pessoal', track: 'evt', w: {} },
] }

export const quizBusiness: QQuestion[] = [
  { q: 'O que você mais precisa agora?', opts: [
    { t: 'Ser encontrado na internet', w: { sites: 2, identidade: 1 } },
    { t: 'Vender mais', w: { lojas: 2, 'catálogos': 1, sites: 1 } },
    { t: 'Organizar agenda e atendimento', w: { agendamento: 2, planilhas: 1 } },
    { t: 'Economizar tempo no dia a dia', w: { geradores: 2, planilhas: 1 } },
    { t: 'Ter uma marca mais profissional', w: { identidade: 2, pdfs: 1 } }] },
  { q: 'Como está a sua presença online hoje?', opts: [
    { t: 'Não tenho nada ainda', w: { sites: 2, identidade: 1 } },
    { t: 'Só o Instagram', w: { sites: 2 } },
    { t: 'Tenho site, mas está fraco', w: { sites: 1, identidade: 1 } },
    { t: 'Já tenho tudo, quero otimizar', w: { geradores: 2, planilhas: 1 } }] },
]

export const quizEvent: QQuestion[] = [
  { q: 'Qual é a ocasião?', opts: [
    { t: 'Casamento', w: { 'site de casamento': 3, 'lista de presentes': 1 } },
    { t: 'Aniversário ou festa', w: { 'convite digital': 3 } },
    { t: 'Chá ou batizado', w: { 'convite digital': 3 } },
    { t: 'Outro evento', w: { 'convite digital': 2 } }] },
  { q: 'O que você quer para o evento?', opts: [
    { t: 'Um convite digital lindo', w: { 'convite digital': 3 } },
    { t: 'Lista de presentes online', w: { 'lista de presentes': 3 } },
    { t: 'Confirmar presença dos convidados', w: { 'confirmação de presença': 3 } },
    { t: 'Uma página completa do evento', w: { 'site de casamento': 2, 'confirmação de presença': 1 } }] },
]

export const quizReco: Record<string, { title: string; desc: string }> = {
  sites: { title: 'Site', desc: 'Um site que posiciona sua marca e passa confiança' },
  lojas: { title: 'Loja virtual', desc: 'Para vender direto, sem intermediários' },
  'catálogos': { title: 'Catálogo digital', desc: 'Seus produtos apresentados com elegância' },
  agendamento: { title: 'Agendamento', desc: 'Sistema para o cliente marcar sozinho' },
  planilhas: { title: 'Planilhas inteligentes', desc: 'Controles que calculam por você' },
  geradores: { title: 'Geradores', desc: 'Orçamentos e propostas prontos em minutos' },
  pdfs: { title: 'PDFs & currículos', desc: 'Propostas, materiais e currículos com cara profissional' },
  identidade: { title: 'Identidade visual', desc: 'Uma marca com personalidade e coerência' },
  'site de casamento': { title: 'Site de casamento', desc: 'História, local e detalhes em uma página linda' },
  'convite digital': { title: 'Convite digital', desc: 'Para chamar os convidados com estilo' },
  'lista de presentes': { title: 'Lista de presentes', desc: 'Os convidados escolhem e reservam' },
  'confirmação de presença': { title: 'Confirmação de presença', desc: 'RSVP automático, sem planilha na mão' },
}

/* ── Diagnóstico: "marque o que você se identifica" ── */
export const pains = [
  'Meu Instagram tem seguidores, mas não vira cliente',
  'Perco horas respondendo as mesmas dúvidas no WhatsApp',
  'Meu negócio parece amador perto da concorrência',
  'Não tenho um link profissional para mandar aos clientes',
]

/* ── Para quem é ── */
export const forWho = {
  yes: [
    'Quer uma marca com cara profissional',
    'Valoriza design bem feito e atendimento próximo',
    'Quer transformar visitas em conversas no WhatsApp',
    'Busca um parceiro criativo para crescer junto',
  ],
  no: [
    'Quer um modelo pronto, igual ao de todo mundo',
    'Quer só um site no ar, sem pensar em estratégia',
  ],
}

/* ── Pacotes promocionais (preços em reais) ── */
export type Pack = { title: string; who: string; items: string[]; separate: number; price: number; hot?: boolean }

export const packs: Pack[] = [
  { title: 'carreira essencial', who: 'Para quem busca emprego e quer algo rápido.', items: ['Currículo essencial', 'Organização de LinkedIn'], separate: 108.9, price: 89.9 },
  { title: 'carreira completa', who: 'Para se destacar em processos seletivos.', items: ['Currículo profissional', 'Organização de LinkedIn', 'Carta de apresentação'], separate: 248, price: 179 },
  { title: 'presença digital', who: 'Para quem está começando no Instagram.', items: ['Site link na bio', 'Cartão de visita digital', 'Kit para redes sociais'], separate: 639, price: 549 },
  { title: 'negócio no ar', who: 'Para o pequeno negócio que precisa vender online.', items: ['Logo', 'Landing page de venda', 'Site link na bio'], separate: 1630, price: 1390, hot: true },
  { title: 'clínica e consultório', who: 'Saúde, estética e serviços com agenda.', items: ['Site de uma página', 'Página de agendamento', 'Central de atendimento'], separate: 2070, price: 1690 },
  { title: 'marca completa', who: 'Para criar uma marca forte do zero.', items: ['Identidade visual completa', 'Site institucional', 'Kit para redes sociais'], separate: 4070, price: 3390 },
]

export const brl = (v: number) =>
  v.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL', minimumFractionDigits: Number.isInteger(v) ? 0 : 2, maximumFractionDigits: 2 })
