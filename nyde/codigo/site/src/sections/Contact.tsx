import { useState, type FormEvent } from 'react'
import { AnimatePresence, motion, type Variants } from 'framer-motion'
import Magnetic from '../components/Magnetic'
import { FadeIn, RevealLines } from '../components/Reveal'
import { nav, socials, waLink } from '../lib/data'
import { scrollToTarget } from '../lib/smoothScroll'
import logoLight from '../assets/logo-light.png'

const ease = [0.19, 1, 0.22, 1] as const
// traço desenhado: anima o comprimento visível do caminho de 0 a 100%
const drawVariants = { hide: { pathLength: 0 }, show: { pathLength: 1 } } as unknown as Variants
const kinds = ['Site', 'Loja / catálogo', 'Identidade visual', 'Agendamento', 'Planilhas / geradores', 'Convite / evento', 'Currículo', 'Outro']

function Field({ label, name, type = 'text', textarea = false, required = true }: { label: string; name: string; type?: string; textarea?: boolean; required?: boolean }) {
  const cls = 'peer w-full border-0 border-b border-ink/15 bg-transparent pb-2 pt-6 text-base font-light outline-none transition-colors focus:border-ink md:text-lg'
  return (
    <label className="relative block">
      {textarea ? <textarea id={name} name={name} rows={3} placeholder=" " required={required} className={`${cls} resize-none`} /> : <input id={name} name={name} type={type} placeholder=" " required={required} className={cls} />}
      <span className="pointer-events-none absolute left-0 top-0 text-xs text-stone transition-all duration-500 ease-[var(--ease-expo)] peer-placeholder-shown:top-6 peer-placeholder-shown:text-base md:peer-placeholder-shown:text-lg peer-focus:top-0 peer-focus:text-xs">{label}</span>
    </label>
  )
}

export default function Contact() {
  const [kind, setKind] = useState<string[]>(['Site'])
  const [sent, setSent] = useState(false)

  // monta a mensagem com os dados do formulário e abre a conversa no WhatsApp
  const submit = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    const f = new FormData(e.currentTarget)
    const msg = `Olá! Vim pelo site da NYDE Creative.\n\n*Nome:* ${f.get('nome')}\n${f.get('negocio') ? `*Negócio:* ${f.get('negocio')}\n` : ''}*Tenho interesse em:* ${kind.join(', ') || 'a definir'}\n\n${f.get('mensagem')}`
    window.open(waLink(msg), '_blank', 'noopener')
    setSent(true)
  }

  return (
    <section id="contato" className="relative bg-paper">
      <div className="mx-auto max-w-[1600px] px-5 pb-10 pt-32 md:px-10 md:pt-48">
        <span className="text-eyebrow text-stone">Contato</span>
        <div className="mt-6 flex flex-col gap-12 lg:flex-row lg:items-end lg:justify-between">
          <RevealLines className="text-display" lines={[<>Vamos criar</>, <>algo <b className="relative inline-block font-medium text-graphite">memorável?
            {/* traço feito à mão que se desenha ao aparecer */}
            <svg viewBox="0 0 300 20" preserveAspectRatio="none" className="pointer-events-none absolute -bottom-[0.02em] left-[2%] h-[0.12em] w-[88%]" aria-hidden>
              <motion.path d="M4 14 C 60 4, 120 4, 170 10 S 260 16, 296 6" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" vectorEffect="non-scaling-stroke"
                variants={drawVariants} initial="hide" whileInView="show" viewport={{ once: true }} transition={{ duration: 1.6, delay: 0.9, ease: [0.65, 0, 0.35, 1] }} />
            </svg></b></>]} />
          <Magnetic strength={0.25} className="self-start lg:self-end">
            {/* botão em pílula: o fundo sobe, o texto troca rolando e a seta atravessa o círculo */}
            <a href={waLink('Olá! Vim pelo site da NYDE Creative e quero iniciar um projeto.')} target="_blank" rel="noopener"
              className="group relative inline-flex items-center gap-5 overflow-hidden rounded-full border border-ink/80 py-2 pl-7 pr-2">
              <span className="absolute inset-0 translate-y-full rounded-full bg-ink transition-transform duration-700 ease-[var(--ease-expo)] group-hover:translate-y-0" />
              <span className="relative block h-[1.4em] overflow-hidden text-sm uppercase leading-[1.4em] tracking-[0.2em]">
                <span className="block transition-transform duration-700 ease-[var(--ease-expo)] group-hover:-translate-y-full">Iniciar projeto</span>
                <span className="block text-paper transition-transform duration-700 ease-[var(--ease-expo)] group-hover:-translate-y-full">Vamos conversar</span>
              </span>
              <span className="relative flex h-12 w-12 items-center justify-center overflow-hidden rounded-full bg-ink text-paper transition-colors duration-700 group-hover:bg-paper group-hover:text-ink">
                <motion.span className="absolute" animate={{ x: [0, 3, 0], y: [0, -3, 0] }} transition={{ duration: 2.4, repeat: Infinity, ease: 'easeInOut' }}>
                  <span className="block transition-transform duration-700 ease-[var(--ease-expo)] group-hover:translate-x-6 group-hover:-translate-y-6">↗</span>
                </motion.span>
                <span className="absolute -translate-x-6 translate-y-6 transition-transform duration-700 ease-[var(--ease-expo)] group-hover:translate-x-0 group-hover:translate-y-0">↗</span>
              </span>
            </a>
          </Magnetic>
        </div>

        <div className="mt-16 grid gap-14 md:mt-24 md:grid-cols-12 md:gap-10">
          {/* contatos: grade compacta (2 colunas no celular) */}
          <FadeIn className="order-2 md:order-1 md:col-span-4">
            <dl className="grid grid-cols-2 gap-x-6 gap-y-8 md:grid-cols-1 md:gap-y-10">
              {socials.map((c) => (
                <div key={c.label} className="min-w-0">
                  <dt className="text-eyebrow mb-2 text-[0.62rem] text-stone">{c.label}</dt>
                  <dd>
                    <a href={c.href} target="_blank" rel="noopener" className="group relative inline-block break-words text-base font-light md:text-lg">
                      {c.value}
                      <span className="absolute -bottom-0.5 left-0 h-px w-full origin-left scale-x-0 bg-current transition-transform duration-700 ease-[var(--ease-expo)] group-hover:scale-x-100" />
                    </a>
                  </dd>
                </div>
              ))}
              <div className="min-w-0">
                <dt className="text-eyebrow mb-2 text-[0.62rem] text-stone">Atendimento</dt>
                <dd className="text-base font-light md:text-lg">Brasil e mundo, 100% online</dd>
              </div>
            </dl>
          </FadeIn>

          {/* formulário em cartão */}
          <div className="relative order-1 md:order-2 md:col-span-7 md:col-start-6">
            <AnimatePresence mode="wait">
              {sent ? (
                <motion.div key="ok" initial={{ opacity: 0, y: 30 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 1, ease }} className="rounded-[2rem] bg-bone p-8 md:p-12">
                  <p className="text-3xl font-light">quase lá!</p>
                  <p className="mt-4 text-base font-light text-graphite md:text-lg">Abrimos o WhatsApp com a sua mensagem pronta. É só tocar em enviar e respondemos em até 24 horas.</p>
                  <button onClick={() => setSent(false)} className="mt-8 text-sm underline underline-offset-4">Enviar outra mensagem</button>
                </motion.div>
              ) : (
                <FadeIn>
                  <motion.form key="form" onSubmit={submit} exit={{ opacity: 0, y: -20 }} className="space-y-8 rounded-[2rem] bg-bone/70 p-6 md:p-10">
                    <div>
                      <p className="text-lg font-light lowercase tracking-tight md:text-xl">conte sobre o seu <span className="font-medium">projeto</span></p>
                      <p className="mt-1 text-sm font-light text-stone">Respondemos em até 24 horas pelo WhatsApp.</p>
                    </div>
                    <div>
                      <p className="text-eyebrow mb-3 text-[0.62rem] text-stone">Tipo de projeto</p>
                      <div className="flex flex-wrap gap-1.5">
                        {kinds.map((k) => {
                          const on = kind.includes(k)
                          return (
                            <button type="button" key={k} aria-pressed={on} onClick={() => setKind(on ? kind.filter((x) => x !== k) : [...kind, k])}
                              className={`rounded-full border px-3.5 py-1.5 text-[0.8rem] font-light transition-all duration-500 ${on ? 'border-ink bg-ink text-paper' : 'border-ink/15 bg-paper/60 hover:border-ink'}`}>
                              {k}
                            </button>
                          )
                        })}
                      </div>
                    </div>
                    <div className="grid gap-6 md:grid-cols-2">
                      <Field label="Seu nome" name="nome" />
                      <Field label="Seu negócio (opcional)" name="negocio" required={false} />
                    </div>
                    <Field label="Conte um pouco sobre o projeto" name="mensagem" textarea />
                    <button type="submit" className="group flex w-full items-center justify-between rounded-full bg-ink py-2 pl-6 pr-2 text-paper transition-colors duration-500 hover:bg-graphite md:w-auto md:min-w-[18rem]">
                      <span className="text-xs uppercase tracking-[0.18em]">Enviar pelo WhatsApp</span>
                      <span className="flex h-10 w-10 items-center justify-center rounded-full bg-paper text-ink transition-transform duration-500 group-hover:translate-x-0.5">→</span>
                    </button>
                  </motion.form>
                </FadeIn>
              )}
            </AnimatePresence>
          </div>
        </div>

      </div>
      {/* rodapé organizado em colunas */}
      <footer className="px-3 pb-3 md:px-6 md:pb-6">
        <div className="grain relative overflow-hidden rounded-[2rem] bg-[#262628] px-6 pb-8 pt-14 text-paper md:px-14 md:pt-20">
          <div className="relative z-[2] flex items-start justify-between gap-6">
            <p className="max-w-md text-2xl font-light leading-snug tracking-tight md:text-4xl">
              soluções digitais que conectam sua marca ao seu <span className="font-medium">resultado.</span>
            </p>
            <button onClick={() => scrollToTarget(0)} aria-label="Voltar ao topo"
              className="group flex shrink-0 flex-col items-center gap-3">
              <span className="flex h-14 w-14 items-center justify-center overflow-hidden rounded-full border border-white/25 transition-colors duration-500 group-hover:bg-paper group-hover:text-ink md:h-20 md:w-20">
                <span className="relative block h-5 overflow-hidden md:h-6">
                  <span className="block transition-transform duration-500 ease-[var(--ease-expo)] group-hover:-translate-y-full">↑</span>
                  <span className="block transition-transform duration-500 ease-[var(--ease-expo)] group-hover:-translate-y-full">↑</span>
                </span>
              </span>
              <span className="text-eyebrow text-[0.6rem] text-paper/50">Voltar ao topo</span>
            </button>
          </div>

          <div className="relative z-[2] mt-14 grid grid-cols-2 gap-x-6 gap-y-10 border-t border-white/10 pt-10 md:mt-20 md:grid-cols-4">
            <div>
              <p className="text-eyebrow mb-4 text-[0.62rem] text-paper/45">Navegação</p>
              <ul className="space-y-2.5">
                {nav.map((l) => (
                  <li key={l.href}><a href={l.href} onClick={(e) => { e.preventDefault(); scrollToTarget(l.href) }} className="text-sm font-light text-paper/80 transition-colors hover:text-paper">{l.label}</a></li>
                ))}
              </ul>
            </div>
            <div>
              <p className="text-eyebrow mb-4 text-[0.62rem] text-paper/45">Contato</p>
              <ul className="space-y-2.5">
                {socials.map((c) => (
                  <li key={c.label}><a href={c.href} target="_blank" rel="noopener" className="text-sm font-light text-paper/80 transition-colors hover:text-paper">{c.label}</a></li>
                ))}
              </ul>
            </div>
            <div>
              <p className="text-eyebrow mb-4 text-[0.62rem] text-paper/45">Atendimento</p>
              <p className="text-sm font-light leading-relaxed text-paper/80">Brasil e mundo<br />100% online</p>
            </div>
            <div>
              <p className="text-eyebrow mb-4 text-[0.62rem] text-paper/45">Resposta</p>
              <p className="text-sm font-light leading-relaxed text-paper/80">Em até 24h<br />pelo WhatsApp</p>
            </div>
          </div>

          <motion.div className="relative z-[2] mt-14 overflow-hidden md:mt-20" initial={{ opacity: 0 }} whileInView={{ opacity: 1 }} viewport={{ once: true }} transition={{ duration: 1.2 }}>
            <motion.img src={logoLight} alt="NYDE Creative" className="w-full opacity-90" initial={{ y: '40%' }} whileInView={{ y: '0%' }} viewport={{ once: true }} transition={{ duration: 1.6, ease }} />
          </motion.div>
          <div className="relative z-[2] mt-6 flex flex-col gap-2 border-t border-white/10 pt-6 pr-16 text-xs font-light text-paper/45 md:flex-row md:justify-between md:pr-28">
            <span>© 2026 NYDE Creative. Todos os direitos reservados.</span>
            <span>Feito com estratégia, estética e tecnologia.</span>
          </div>
        </div>
      </footer>
    </section>
  )
}
