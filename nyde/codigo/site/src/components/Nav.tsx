import { useEffect, useState } from 'react'
import { AnimatePresence, motion, useMotionValueEvent, useScroll } from 'framer-motion'
import logo from '../assets/logo-dark.png'
import { nav, waLink } from '../lib/data'
import { scrollToTarget } from '../lib/smoothScroll'
import Magnetic from './Magnetic'

const ease = [0.19, 1, 0.22, 1] as const

export default function Nav({ ready }: { ready: boolean }) {
  const { scrollY, scrollYProgress } = useScroll()
  const [hidden, setHidden] = useState(false)
  const [scrolled, setScrolled] = useState(false)
  const [open, setOpen] = useState(false)

  // esconde ao rolar para baixo, reaparece ao rolar para cima
  useMotionValueEvent(scrollY, 'change', (v) => {
    const prev = scrollY.getPrevious() ?? 0
    setHidden(v > prev && v > 300 && !open)
    setScrolled(v > 40)
  })

  useEffect(() => { document.body.style.overflow = open ? 'hidden' : '' }, [open])

  const go = (href: string) => { setOpen(false); setTimeout(() => scrollToTarget(href), open ? 350 : 0) }

  return (
    <>
      <motion.div className="fixed left-0 right-0 top-0 z-[90] h-[2px] origin-left bg-ink" style={{ scaleX: scrollYProgress }} />
      <motion.header
        className="fixed inset-x-0 top-0 z-[80] px-4 pt-4 md:px-8"
        initial={{ y: -100, opacity: 0 }}
        animate={{ y: ready && !hidden ? 0 : -110, opacity: ready ? 1 : 0 }}
        transition={{ duration: 0.9, ease }}
      >
        <nav className={`relative mx-auto flex max-w-[1600px] items-center justify-between rounded-2xl px-3 py-2 transition-all duration-700 md:rounded-full md:px-6 md:py-3 ${scrolled ? 'bg-paper/80 shadow-[0_8px_40px_-12px_rgba(0,0,0,0.12)] backdrop-blur-xl' : ''}`}>
          <button onClick={() => setOpen((o) => !o)} aria-label="Abrir menu" aria-expanded={open}
              className="relative flex h-11 w-11 flex-col items-center justify-center gap-1.5 md:hidden">
              <motion.span className="h-px w-5 bg-ink" animate={open ? { rotate: 45, y: 3.5 } : { rotate: 0, y: 0 }} />
              <motion.span className="h-px w-5 bg-ink" animate={open ? { rotate: -45, y: -3.5 } : { rotate: 0, y: 0 }} />
            </button>
          <a href="#topo" onClick={(e) => { e.preventDefault(); go('#topo') }} aria-label="NYDE Creative — início" className="block max-md:absolute max-md:left-1/2 max-md:-translate-x-1/2">
            <img src={logo} alt="NYDE Creative" className="h-7 w-auto md:h-8" />
          </a>
          <ul className="hidden items-center gap-9 text-sm lowercase tracking-wide lg:flex">
            {nav.map((l) => (
              <li key={l.href}>
                <a href={l.href} onClick={(e) => { e.preventDefault(); go(l.href) }} className="group relative inline-block overflow-hidden py-1">
                  <span className="block transition-transform duration-500 ease-[var(--ease-expo)] group-hover:-translate-y-full">{l.label}</span>
                  <span className="absolute inset-0 block translate-y-full font-medium transition-transform duration-500 ease-[var(--ease-expo)] group-hover:translate-y-0">{l.label}</span>
                </a>
              </li>
            ))}
          </ul>
          <div className="flex items-center gap-3">
            <div className="hidden md:block"><Magnetic>
              <a href="#contato" onClick={(e) => { e.preventDefault(); go('#contato') }}
                className="group relative inline-flex items-center gap-2 overflow-hidden rounded-full bg-ink px-5 py-2.5 text-sm text-paper">
                <span className="absolute inset-0 translate-y-full rounded-full bg-graphite transition-transform duration-500 ease-[var(--ease-expo)] group-hover:translate-y-0" />
                <span className="relative">Vamos conversar</span>
                <span className="relative h-1.5 w-1.5 rounded-full bg-paper" />
              </a>
            </Magnetic></div>
            <button onClick={() => setOpen((o) => !o)} aria-label="Abrir menu" aria-expanded={open}
              className="relative flex h-11 w-11 flex-col items-center justify-center gap-1.5 rounded-full border border-mist hidden md:flex lg:hidden">
              <motion.span className="h-px w-5 bg-ink" animate={open ? { rotate: 45, y: 3.5 } : { rotate: 0, y: 0 }} />
              <motion.span className="h-px w-5 bg-ink" animate={open ? { rotate: -45, y: -3.5 } : { rotate: 0, y: 0 }} />
            </button>
            <a href={waLink('Olá! Vim pelo site da NYDE Creative.')} target="_blank" rel="noopener" aria-label="WhatsApp"
              className="flex h-11 w-11 items-center justify-center md:hidden">
              <svg viewBox="0 0 24 24" className="h-[22px] w-[22px]" fill="none" stroke="currentColor" strokeWidth="1.4" aria-hidden>
                <path d="M21 11.5a8.4 8.4 0 0 1-8.5 8.5 8.6 8.6 0 0 1-3.8-.9L3 21l1.9-5.6A8.5 8.5 0 1 1 21 11.5z" />
              </svg>
            </a>
          </div>
        </nav>
      </motion.header>

      <AnimatePresence>
        {open && (
          <motion.div className="fixed inset-0 z-[70] flex flex-col justify-end bg-paper px-6 pb-12"
            initial={{ clipPath: 'circle(0% at 8% 4%)' }} animate={{ clipPath: 'circle(150% at 8% 4%)' }} exit={{ clipPath: 'circle(0% at 8% 4%)' }}
            transition={{ duration: 0.8, ease: [0.76, 0, 0.24, 1] }}>
            <ul className="space-y-1">
              {nav.map((l, i) => (
                <li key={l.href} className="overflow-hidden border-b border-mist">
                  <motion.a href={l.href} onClick={(e) => { e.preventDefault(); go(l.href) }}
                    className="flex items-baseline justify-between py-3 text-4xl font-light lowercase tracking-tight"
                    initial={{ y: '100%' }} animate={{ y: 0 }} transition={{ delay: 0.2 + i * 0.06, duration: 0.8, ease }}>
                    {l.label}<span className="text-eyebrow text-stone">0{i + 1}</span>
                  </motion.a>
                </li>
              ))}
            </ul>
            <p className="mt-8 text-sm text-stone">contato@nydecreative.com</p>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  )
}
