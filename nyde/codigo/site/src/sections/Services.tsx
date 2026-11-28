import { useCallback, useEffect, useRef, useState } from 'react'
import { AnimatePresence, motion, useMotionValueEvent, useScroll } from 'framer-motion'
import { FadeIn, RevealLines } from '../components/Reveal'
import { categories, waLink, type Category } from '../lib/data'
import { getLenis } from '../lib/smoothScroll'

const ease = [0.19, 1, 0.22, 1] as const

/** Pop-up da categoria com todas as opções e botão para o WhatsApp. */
function CategoryModal({ cat, onClose }: { cat: Category | null; onClose: () => void }) {
  useEffect(() => {
    if (!cat) return
    getLenis()?.stop()
    document.body.style.overflow = 'hidden'
    const key = (e: KeyboardEvent) => e.key === 'Escape' && onClose()
    window.addEventListener('keydown', key)
    return () => { getLenis()?.start(); document.body.style.overflow = ''; window.removeEventListener('keydown', key) }
  }, [cat, onClose])

  return (
    <AnimatePresence>
      {cat && (
        <motion.div className="fixed inset-0 z-[120] flex items-end justify-center p-3 md:items-center md:p-8" initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }}>
          <motion.div className="absolute inset-0 bg-ink/40 backdrop-blur-sm" onClick={onClose} />
          <motion.div
            role="dialog" aria-modal="true" aria-labelledby="cat-title"
            className="relative grid max-h-[88vh] w-full max-w-4xl overflow-hidden rounded-[2rem] bg-paper shadow-2xl md:grid-cols-[0.9fr_1.1fr]"
            initial={{ y: 60, opacity: 0, scale: 0.97 }} animate={{ y: 0, opacity: 1, scale: 1 }} exit={{ y: 40, opacity: 0 }}
            transition={{ duration: 0.7, ease }}
          >
            <div className="relative hidden md:block">
              <div className="absolute inset-0 flex flex-col justify-between bg-[#262628] p-10 text-paper">
                <span className="text-eyebrow text-paper/50">NYDE Creative</span>
                <motion.span initial={{ y: 40, opacity: 0 }} animate={{ y: 0, opacity: 1 }} transition={{ duration: 1.2, ease }}
                  className="text-[11rem] font-semibold leading-none tracking-tighter text-transparent [-webkit-text-stroke:1.2px_rgba(247,247,245,0.35)]">
                  {String(categories.indexOf(cat) + 1).padStart(2, '0')}
                </motion.span>
              </div>
            </div>
            <div className="overflow-y-auto p-7 md:p-10" data-lenis-prevent>
              <button onClick={onClose} aria-label="Fechar" className="absolute right-5 top-5 flex h-10 w-10 items-center justify-center rounded-full border border-mist bg-paper transition-colors hover:bg-ink hover:text-paper">✕</button>
              <p className="text-eyebrow text-stone">Serviços</p>
              <h3 id="cat-title" className="mt-3 text-3xl tracking-tight md:text-4xl">{cat.title}</h3>
              <ul className="mt-8 space-y-2">
                {cat.items.map((it, i) => (
                  <motion.li key={it.t} className="flex items-baseline justify-between gap-4 border-b border-mist py-3"
                    initial={{ opacity: 0, x: 20 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: 0.15 + i * 0.05, duration: 0.6, ease }}>
                    <span className="text-lg">{it.t}</span>
                    <span className="text-right text-sm text-stone">{it.d}</span>
                  </motion.li>
                ))}
              </ul>
              <p className="mt-6 text-lg text-graphite">e muito mais ✦</p>
              <a href={waLink(`Olá! Vim pelo site da NYDE Creative e me interessei por *${cat.title}*. Podem me contar como funciona?`)}
                target="_blank" rel="noopener"
                className="group relative mt-8 flex items-center justify-center gap-3 overflow-hidden rounded-full bg-ink px-8 py-4 text-sm text-paper">
                <span className="absolute inset-0 translate-y-full bg-graphite transition-transform duration-500 ease-[var(--ease-expo)] group-hover:translate-y-0" />
                <span className="relative">Quero este serviço</span><span className="relative">→</span>
              </a>
            </div>
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  )
}

export default function Services() {
  const strip = useRef<HTMLDivElement>(null)
  const [open, setOpen] = useState<Category | null>(null)
  const [index, setIndex] = useState(0)
  const close = useCallback(() => setOpen(null), [])
  const drag = useRef({ down: false, x: 0, left: 0, moved: false })

  // progresso da faixa horizontal (barra abaixo dos cartões)
  const { scrollXProgress } = useScroll({ container: strip })
  useMotionValueEvent(scrollXProgress, 'change', (v) => setIndex(Math.round(v * (categories.length - 1))))

  const step = (dir: number) => {
    const el = strip.current
    if (!el) return
    const card = el.querySelector<HTMLElement>('[data-card]')
    el.scrollBy({ left: dir * ((card?.offsetWidth ?? 320) + 16), behavior: 'smooth' })
  }

  return (
    <section id="servicos" className="relative py-24 md:py-36">
      <div className="mx-auto mb-12 grid max-w-[1600px] gap-8 px-5 md:mb-16 md:grid-cols-12 md:px-10">
        <div className="md:col-span-7">
          <span className="text-eyebrow text-stone">Serviços</span>
          <RevealLines className="text-huge mt-6" lines={[<>o que criamos</>, <>com <b className="font-medium">excelência</b></>]} />
        </div>
        <div className="flex flex-col justify-end gap-6 md:col-span-4 md:col-start-9">
          <p className="text-lg leading-relaxed text-graphite">Arraste para o lado e toque em uma categoria para ver tudo o que fazemos.</p>
          <div className="hidden gap-2 md:flex">
            {[-1, 1].map((d) => (
              <button key={d} onClick={() => step(d)} aria-label={d < 0 ? 'Anterior' : 'Próximo'}
                className="flex h-12 w-12 items-center justify-center rounded-full border border-ink/20 transition-colors duration-500 hover:bg-ink hover:text-paper">
                {d < 0 ? '←' : '→'}
              </button>
            ))}
          </div>
        </div>
      </div>

      <FadeIn y={60}>
        <div
          ref={strip}
          data-lenis-prevent-horizontal
          data-cursor="view"
          data-cursor-label="Arraste"
          className="flex snap-x snap-mandatory gap-4 overflow-x-auto scroll-px-5 px-5 pb-2 [scrollbar-width:none] md:scroll-px-10 md:px-10 [&::-webkit-scrollbar]:hidden"
          onPointerDown={(e) => {
            if (e.pointerType !== 'mouse' || !strip.current) return
            drag.current = { down: true, x: e.clientX, left: strip.current.scrollLeft, moved: false }
            strip.current.style.scrollSnapType = 'none'
          }}
          onPointerMove={(e) => {
            const d = drag.current
            if (!d.down || !strip.current) return
            const dx = e.clientX - d.x
            if (Math.abs(dx) > 6) d.moved = true
            strip.current.scrollLeft = d.left - dx
          }}
          onPointerUp={() => { drag.current.down = false; if (strip.current) strip.current.style.scrollSnapType = '' }}
          onPointerLeave={() => { drag.current.down = false; if (strip.current) strip.current.style.scrollSnapType = '' }}
        >
          {categories.map((c, i) => {
            const active = i === index // cartão em destaque fica escuro
            return (
              <article
                key={c.key}
                data-card
                onClick={() => { if (!drag.current.moved) setOpen(c) }}
                className={`group relative flex min-h-[440px] w-[82vw] shrink-0 snap-start select-none flex-col overflow-hidden rounded-[1.75rem] p-6 transition-colors duration-700 sm:w-[340px] md:p-7 ${active ? 'bg-[#262628] text-paper' : 'bg-bone text-ink hover:bg-mist/60'}`}
              >
                {/* número grande vazado no canto superior */}
                <span aria-hidden className={`pointer-events-none absolute -right-1 -top-4 text-[6.5rem] font-semibold leading-none tracking-tighter text-transparent transition-all duration-700 group-hover:-translate-x-1 ${active ? '[-webkit-text-stroke:1.5px_rgba(247,247,245,0.3)]' : '[-webkit-text-stroke:1.5px_rgba(28,28,29,0.2)]'}`}>
                  {String(i + 1).padStart(2, '0')}
                </span>
                <div className="relative">
                  <h3 className="max-w-[62%] text-[2rem] font-semibold leading-[0.95] tracking-[-0.03em] md:text-[2.2rem]">{c.title}</h3>
                  <span className={`mt-3 inline-block rounded-full px-3 py-1 text-[0.68rem] transition-colors duration-700 ${active ? 'bg-paper text-ink' : 'bg-graphite text-paper'}`}>{c.items.length}+ opções</span>
                </div>
                {/* lista das opções no lugar da imagem */}
                <ul className="relative mb-6 mt-8">
                  {c.items.map((it) => (
                    <li key={it.t} className={`flex items-center justify-between gap-3 border-t py-2.5 text-[0.95rem] font-light ${active ? 'border-white/12' : 'border-ink/10'}`}>
                      <span>{it.t}</span>
                      <span className={`text-xs ${active ? 'text-paper/40' : 'text-stone'}`}>✦</span>
                    </li>
                  ))}
                </ul>
                <span className={`relative mt-auto rounded-full border py-3 text-center text-xs uppercase tracking-[0.18em] transition-colors duration-500 ${active ? 'border-paper text-paper group-hover:bg-paper group-hover:text-ink' : 'border-ink group-hover:bg-ink group-hover:text-paper'}`}>
                  Ver tudo
                </span>
              </article>
            )
          })}
          <div className="w-1 shrink-0" aria-hidden />
        </div>
      </FadeIn>

      {/* indicador de posição */}
      <div className="mx-auto mt-8 flex max-w-[1600px] items-center gap-4 px-5 md:px-10">
        <span className="text-xs tabular-nums text-stone">{String(index + 1).padStart(2, '0')} / {String(categories.length).padStart(2, '0')}</span>
        <div className="h-px flex-1 bg-mist">
          <motion.div className="h-full origin-left bg-ink" style={{ scaleX: scrollXProgress }} />
        </div>
      </div>

      <CategoryModal cat={open} onClose={close} />
    </section>
  )
}
