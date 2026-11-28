import { useState } from 'react'
import { AnimatePresence, motion } from 'framer-motion'
import { DrawLine, RevealLines } from '../components/Reveal'
import { faq } from '../lib/data'

const ease = [0.19, 1, 0.22, 1] as const

/** Perguntas frequentes: lista que abre e fecha, uma de cada vez. */
export default function Faq() {
  const [open, setOpen] = useState<number | null>(0)
  return (
    <section id="duvidas" className="relative mx-auto max-w-[1600px] px-5 py-24 md:px-10 md:py-36">
      <div className="grid gap-12 md:grid-cols-12">
        <div className="md:col-span-4">
          <span className="text-eyebrow text-stone">Dúvidas</span>
          <RevealLines className="text-huge mt-6" lines={[<>perguntas</>, <><b className="font-medium">frequentes</b></>]} />
          <p className="mt-6 max-w-xs text-base font-light leading-relaxed text-graphite">Não encontrou o que procurava? Chame no WhatsApp.</p>
        </div>
        <div className="md:col-span-7 md:col-start-6">
          <DrawLine />
          {faq.map((f, i) => {
            const isOpen = open === i
            return (
              <div key={f.q}>
                <button onClick={() => setOpen(isOpen ? null : i)} aria-expanded={isOpen}
                  className="group flex w-full items-center justify-between gap-6 py-6 text-left">
                  <span className="text-lg font-light tracking-tight transition-transform duration-700 ease-[var(--ease-expo)] group-hover:translate-x-2 md:text-xl">{f.q}</span>
                  <motion.span animate={{ rotate: isOpen ? 45 : 0 }} transition={{ duration: 0.5, ease }}
                    className="flex h-9 w-9 shrink-0 items-center justify-center rounded-full border border-ink/15 text-lg font-light">+</motion.span>
                </button>
                <AnimatePresence initial={false}>
                  {isOpen && (
                    <motion.div initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }} transition={{ duration: 0.6, ease }} className="overflow-hidden">
                      <p className="max-w-xl pb-7 text-base font-light leading-[1.8] text-graphite">{f.a}</p>
                    </motion.div>
                  )}
                </AnimatePresence>
                <DrawLine delay={i * 0.05} />
              </div>
            )
          })}
        </div>
      </div>
    </section>
  )
}
