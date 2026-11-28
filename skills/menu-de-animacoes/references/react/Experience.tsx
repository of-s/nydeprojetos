import { useRef } from 'react'
import { motion, useMotionTemplate, useMotionValue, useScroll, useTransform } from 'framer-motion'
import { FadeIn, RevealLines } from '../components/Reveal'
import { guarantee, process, reasons } from '../lib/data'

function ProcessCard({ step, i, total }: { step: (typeof process)[number]; i: number; total: number }) {
  const ref = useRef<HTMLDivElement>(null)
  // cada cartão diminui e escurece quando o próximo se sobrepõe (efeito de pilha)
  const { scrollYProgress } = useScroll({ target: ref, offset: ['start start', 'end start'] })
  const scale = useTransform(scrollYProgress, [0, 1], [1, 1 - (total - i) * 0.04])
  const dim = useTransform(scrollYProgress, [0, 1], [0, 0.5])
  return (
    <div ref={ref} className="sticky h-[60vh] md:h-[66vh]" style={{ top: `calc(14vh + ${i * 24}px)` }}>
      <motion.div style={{ scale }} className="relative flex h-[44vh] origin-top flex-col justify-between overflow-hidden rounded-[2rem] border border-white/10 bg-[#28282a] p-7 md:h-[46vh] md:flex-row md:items-end md:p-12">
        <div className="flex items-center justify-between md:absolute md:left-12 md:right-12 md:top-10">
          <span className="text-eyebrow text-stone">Etapa {step.n}</span>
          <span className="rounded-full border border-white/20 px-4 py-1.5 text-xs font-light text-paper/80">{step.when}</span>
        </div>
        <div className="max-w-xl">
          <h3 className="text-3xl tracking-tight md:text-5xl">{step.title}</h3>
          <p className="mt-4 text-base font-light leading-relaxed text-mist/75 md:text-lg">{step.desc}</p>
        </div>
        <span className="hidden text-[9rem] font-extralight leading-none text-white/10 md:block">{step.n}</span>
        <motion.div className="pointer-events-none absolute inset-0 bg-black" style={{ opacity: dim }} />
      </motion.div>
    </div>
  )
}

export default function Experience() {
  const wrap = useRef<HTMLDivElement>(null)
  // transição de seção: o bloco escuro "expande" até ocupar a tela inteira
  const { scrollYProgress } = useScroll({ target: wrap, offset: ['start end', 'start start'] })
  const inset = useTransform(scrollYProgress, [0, 1], ['4vw', '0vw'])
  const radius = useTransform(scrollYProgress, [0, 1], ['3rem', '0rem'])
  const clip = useMotionTemplate`inset(0 ${inset} 0 ${inset} round ${radius})`

  // holofote que segue o mouse
  const sx = useMotionValue(-1000)
  const sy = useMotionValue(-1000)
  const spot = useMotionTemplate`radial-gradient(600px circle at ${sx}px ${sy}px, rgba(255,255,255,0.06), transparent 70%)`

  return (
    <div ref={wrap} id="experiencia" className="relative bg-paper">
      <motion.section
        style={{ clipPath: clip }}
        className="grain relative overflow-clip bg-ink pb-24 pt-28 text-paper md:pb-40 md:pt-44"
        onPointerMove={(e) => { const r = e.currentTarget.getBoundingClientRect(); sx.set(e.clientX - r.left); sy.set(e.clientY - r.top) }}
      >
        <motion.div className="pointer-events-none absolute inset-0 z-0" style={{ background: spot }} />
        <div className="relative z-[2] mx-auto max-w-[1600px] px-5 md:px-10">
          {/* por que a NYDE */}
          <div className="grid gap-8 md:grid-cols-12">
            <div className="md:col-span-7">
              <span className="text-eyebrow text-stone">Por que a NYDE</span>
              <RevealLines className="text-huge mt-6" lines={[<>feito sob medida,</>, <>do <b className="font-medium">primeiro oi</b> ao site no ar</>]} />
            </div>
          </div>
          <div className="mt-14 grid gap-4 md:mt-20 md:grid-cols-3">
            {reasons.map((r, i) => (
              <FadeIn key={r.title} delay={i * 0.12} className="rounded-[1.75rem] border border-white/10 p-7 transition-colors duration-500 hover:bg-white/[0.04] md:p-9">
                <span className="text-sm font-extralight text-stone">0{i + 1}</span>
                <h3 className="mt-5 text-2xl normal-case md:mt-10 tracking-tight md:text-[1.7rem]">{r.title}</h3>
                <p className="mt-3 text-base font-light leading-relaxed text-mist/70">{r.desc}</p>
              </FadeIn>
            ))}
          </div>

          {/* como funciona */}
          <div className="mt-28 flex items-end justify-between border-b border-white/10 pb-8 md:mt-40">
            <h3 className="text-2xl tracking-tight md:text-4xl">como <b className="font-medium">funciona</b></h3>
            <span className="text-eyebrow text-stone">4 etapas</span>
          </div>
          <div className="relative mt-4">
            {process.map((s, i) => <ProcessCard key={s.n} step={s} i={i} total={process.length} />)}
          </div>

          {/* garantia */}
          <FadeIn y={50} className="mt-10">
            <div className="flex flex-col gap-6 rounded-[2rem] bg-paper p-8 text-ink md:flex-row md:items-center md:justify-between md:p-12">
              <div className="flex items-start gap-5">
                <span className="flex h-12 w-12 shrink-0 items-center justify-center rounded-full bg-ink text-paper" aria-hidden>
                  <svg viewBox="0 0 24 24" className="h-5 w-5" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round"><path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z" /><path d="M9 12l2 2 4-4" /></svg>
                </span>
                <div>
                  <p className="text-eyebrow text-stone">Nossa garantia</p>
                  <p className="mt-2 text-2xl tracking-tight md:text-3xl">{guarantee.title}</p>
                  <p className="mt-2 max-w-xl text-base font-light leading-relaxed text-graphite">{guarantee.desc}</p>
                </div>
              </div>
            </div>
          </FadeIn>
        </div>
      </motion.section>
    </div>
  )
}
