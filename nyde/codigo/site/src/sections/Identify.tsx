import { useState } from 'react'
import { AnimatePresence, motion } from 'framer-motion'
import { FadeIn, RevealLines } from '../components/Reveal'
import { pains, waLink } from '../lib/data'

const ease = [0.19, 1, 0.22, 1] as const

/** "Marque o que você se identifica": o visitante reconhece o próprio problema antes da solução. */
export default function Identify() {
  const [sel, setSel] = useState<number[]>([])
  const toggle = (i: number) => setSel((s) => (s.includes(i) ? s.filter((x) => x !== i) : [...s, i]))
  const msg = `Olá! Vim pelo site da NYDE Creative e me identifiquei com:\n${sel.map((i) => `• ${pains[i]}`).join('\n')}\n\nPodem me ajudar?`

  return (
    <section id="diagnostico" className="relative mx-auto max-w-[1600px] px-5 py-20 md:px-10 md:py-32">
      <div className="grid gap-12 md:grid-cols-12">
        <div className="md:col-span-5">
          <span className="font-mono text-[0.7rem] uppercase tracking-[0.2em] text-stone">diagnóstico rápido</span>
          <RevealLines className="text-huge mt-6" lines={[<>marque o que</>, <>você se <b className="font-medium">identifica</b></>]} />
          <p className="mt-6 font-mono text-sm text-stone">
            <motion.span key={sel.length} initial={{ y: -8, opacity: 0 }} animate={{ y: 0, opacity: 1 }} className="inline-block text-ink">{sel.length}</motion.span> de {pains.length}
          </p>
        </div>

        <div className="md:col-span-7">
          <div className="grid gap-2.5">
            {pains.map((p, i) => {
              const on = sel.includes(i)
              return (
                <FadeIn key={p} delay={i * 0.06}>
                  <button onClick={() => toggle(i)} aria-pressed={on}
                    className={`group flex w-full items-center gap-5 rounded-2xl border px-5 py-5 text-left transition-all duration-500 md:px-7 ${on ? 'border-ink bg-ink text-paper' : 'border-ink/10 bg-bone/50 hover:border-ink/40'}`}>
                    <span className="font-mono text-xs text-stone">0{i + 1}</span>
                    <span className="flex-1 text-base font-light md:text-lg">{p}</span>
                    <span className={`flex h-7 w-7 shrink-0 items-center justify-center rounded-full border transition-all duration-500 ${on ? 'border-paper bg-paper text-ink' : 'border-ink/20'}`}>
                      <motion.svg viewBox="0 0 24 24" className="h-3.5 w-3.5" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round" initial={false} animate={{ opacity: on ? 1 : 0, scale: on ? 1 : 0.4 }}>
                        <path d="M5 12l5 5 9-10" />
                      </motion.svg>
                    </span>
                  </button>
                </FadeIn>
              )
            })}
          </div>

          <AnimatePresence>
            {sel.length > 0 && (
              <motion.div initial={{ opacity: 0, height: 0 }} animate={{ opacity: 1, height: 'auto' }} exit={{ opacity: 0, height: 0 }} transition={{ duration: 0.7, ease }} className="overflow-hidden">
                <div className="pt-8">
                  <p className="text-xl font-light leading-snug tracking-tight text-graphite md:text-2xl">
                    O que falta não é mais um post. <span className="font-medium text-ink">É uma presença digital pensada para vender.</span>
                  </p>
                  <a href={waLink(msg)} target="_blank" rel="noopener"
                    className="group mt-6 inline-flex items-center gap-4 rounded-full bg-ink py-2 pl-6 pr-2 text-paper transition-colors duration-500 hover:bg-graphite">
                    <span className="text-xs uppercase tracking-[0.18em]">Quero resolver isso</span>
                    <span className="flex h-10 w-10 items-center justify-center rounded-full bg-paper text-ink transition-transform duration-500 group-hover:translate-x-0.5">→</span>
                  </a>
                </div>
              </motion.div>
            )}
          </AnimatePresence>
        </div>
      </div>
    </section>
  )
}
