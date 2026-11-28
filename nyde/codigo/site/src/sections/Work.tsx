import { motion } from 'framer-motion'
import { DrawLine, RevealLines } from '../components/Reveal'
import { projects } from '../lib/data'

const ease = [0.19, 1, 0.22, 1] as const

/** Portfólio minimalista: só o nome de cada projeto, com link para o site. */
export default function Work() {
  return (
    <section id="projetos" className="relative mx-auto max-w-[1600px] px-5 py-24 md:px-10 md:py-36">
      <div className="mb-12 grid gap-8 md:mb-16 md:grid-cols-12">
        <div className="md:col-span-7">
          <span className="text-eyebrow text-stone">Portfólio</span>
          <RevealLines className="text-huge mt-6" lines={[<>projetos</>, <><b className="font-medium">entregues</b></>]} />
        </div>
        <p className="self-end text-lg leading-relaxed text-graphite md:col-span-4 md:col-start-9">
          Alguns sites que já criamos. Toque para visitar.
        </p>
      </div>

      <DrawLine />
      {projects.map((p, i) => (
        <motion.div key={p.title} initial={{ opacity: 0, y: 24 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true, margin: '-10% 0px' }} transition={{ duration: 1, ease, delay: i * 0.08 }}>
          <a href={p.url} target="_blank" rel="noopener" data-cursor-label="Visitar"
            className="group flex items-center gap-5 py-6 md:gap-10 md:py-8">
            <span className="text-eyebrow w-6 text-stone">{String(i + 1).padStart(2, '0')}</span>
            <span className="flex-1">
              <span className="block text-2xl lowercase tracking-tight transition-transform duration-700 ease-[var(--ease-expo)] group-hover:translate-x-3 md:text-[2.4rem]">{p.title}</span>
              <span className="mt-1 block text-sm text-stone md:hidden">{p.category}</span>
            </span>
            <span className="hidden text-sm text-stone md:block">{p.category}</span>
            <span className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full border border-ink/20 transition-all duration-500 group-hover:rotate-45 group-hover:border-ink group-hover:bg-ink group-hover:text-paper">↗</span>
          </a>
          <DrawLine />
        </motion.div>
      ))}
    </section>
  )
}
