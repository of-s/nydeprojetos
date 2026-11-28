import { motion } from 'framer-motion'
import { FadeIn, RevealLines } from '../components/Reveal'
import { brl, packs, waLink } from '../lib/data'

/** Pacotes promocionais: combinações de serviços com desconto, cada um com botão para o WhatsApp. */
export default function Packs() {
  return (
    <section id="pacotes" className="relative mx-auto max-w-[1600px] px-5 py-24 md:px-10 md:py-36">
      <div className="mb-12 grid gap-8 md:mb-16 md:grid-cols-12">
        <div className="md:col-span-7">
          <span className="text-eyebrow text-stone">Pacotes</span>
          <RevealLines className="text-huge mt-6" lines={[<>pacotes</>, <><b className="font-medium">promocionais</b></>]} />
        </div>
        <p className="self-end text-lg leading-relaxed text-graphite md:col-span-4 md:col-start-9">
          Combinações prontas para o seu momento, por um valor menor do que contratar cada serviço separado.
        </p>
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        {packs.map((p, i) => {
          const dark = !!p.hot
          return (
            <FadeIn key={p.title} delay={(i % 3) * 0.1}>
              <article className={`group relative flex h-full flex-col overflow-hidden rounded-[1.75rem] p-7 transition-transform duration-700 ease-[var(--ease-expo)] hover:-translate-y-1 ${dark ? 'bg-[#262628] text-paper' : 'bg-bone text-ink'}`}>
                <span aria-hidden className={`pointer-events-none absolute -right-1 -top-4 text-[6rem] font-semibold leading-none tracking-tighter text-transparent ${dark ? '[-webkit-text-stroke:1.5px_rgba(247,247,245,0.28)]' : '[-webkit-text-stroke:1.5px_rgba(28,28,29,0.18)]'}`}>
                  {String(i + 1).padStart(2, '0')}
                </span>
                {p.hot && <span className="relative mb-3 self-start rounded-full bg-paper px-3 py-1 text-[0.65rem] uppercase tracking-[0.16em] text-ink">mais escolhido</span>}
                <h3 className="relative max-w-[70%] text-[1.9rem] font-semibold leading-none tracking-[-0.03em]">{p.title}</h3>
                <p className={`relative mt-3 text-sm font-light ${dark ? 'text-paper/65' : 'text-graphite'}`}>{p.who}</p>
                <ul className={`relative mt-6 border-t ${dark ? 'border-white/12' : 'border-ink/10'}`}>
                  {p.items.map((it) => (
                    <li key={it} className="flex items-center gap-3 py-2.5 text-[0.95rem] font-light">
                      <span className={`flex h-5 w-5 shrink-0 items-center justify-center rounded-full text-[0.6rem] ${dark ? 'bg-paper text-ink' : 'bg-ink text-paper'}`}>✓</span>
                      {it}
                    </li>
                  ))}
                </ul>
                <div className={`relative mt-auto flex items-end justify-between gap-3 border-t pt-5 ${dark ? 'border-white/12' : 'border-ink/10'}`}>
                  <div>
                    <p className={`text-xs ${dark ? 'text-paper/50' : 'text-stone'}`}>separado <s>{brl(p.separate)}</s></p>
                    <p className="mt-1 text-3xl font-medium tracking-tight">{brl(p.price)}</p>
                  </div>
                  <span className={`rounded-full px-3 py-1.5 text-xs ${dark ? 'bg-paper text-ink' : 'bg-graphite text-paper'}`}>economize {brl(p.separate - p.price)}</span>
                </div>
                <motion.a
                  href={waLink(`Olá! Vim pelo site da NYDE Creative e tenho interesse no pacote *${p.title}* (${brl(p.price)}). Podem me contar como funciona?`)}
                  target="_blank" rel="noopener"
                  whileTap={{ scale: 0.97 }}
                  className={`relative mt-6 rounded-full border py-3 text-center text-xs uppercase tracking-[0.18em] transition-colors duration-500 ${dark ? 'border-paper hover:bg-paper hover:text-ink' : 'border-ink hover:bg-ink hover:text-paper'}`}
                >
                  Quero este pacote
                </motion.a>
              </article>
            </FadeIn>
          )
        })}
      </div>
      <p className="mt-6 text-xs font-light text-stone">Valores promocionais para projetos fechados até 31/01/2027.</p>
    </section>
  )
}
