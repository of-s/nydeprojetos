import { useState } from 'react'
import { motion, useMotionValueEvent, useScroll } from 'framer-motion'
import { scrollToTarget } from '../lib/smoothScroll'

/** Seta flutuante "voltar ao topo" com anel que mostra quanto da página já foi lido. */
export default function BackToTop() {
  const { scrollY, scrollYProgress } = useScroll()
  const [show, setShow] = useState(false)
  useMotionValueEvent(scrollY, 'change', (v) => setShow(v > window.innerHeight * 1.5))
  return (
    <motion.button
      onClick={() => scrollToTarget(0)}
      aria-label="Voltar ao topo"
      className="fixed bottom-[5.5rem] right-[1.4rem] z-[85] flex h-12 w-12 items-center justify-center rounded-full bg-paper/90 text-ink shadow-[0_8px_24px_-8px_rgba(0,0,0,0.3)] backdrop-blur md:bottom-[7rem] md:right-[2.4rem]"
      style={{ pointerEvents: show ? 'auto' : 'none' }}
      initial={false}
      animate={show ? { opacity: 1, y: 0, scale: 1 } : { opacity: 0, y: 16, scale: 0.8 }}
      transition={{ type: 'spring', stiffness: 260, damping: 22 }}
      whileHover={{ y: -3 }}
    >
      <svg viewBox="0 0 48 48" className="absolute inset-0 h-full w-full -rotate-90" aria-hidden>
        <circle cx="24" cy="24" r="22" fill="none" stroke="currentColor" strokeOpacity="0.12" strokeWidth="1.5" />
        <motion.circle cx="24" cy="24" r="22" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" style={{ pathLength: scrollYProgress }} />
      </svg>
      <svg viewBox="0 0 24 24" className="relative h-4 w-4" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden>
        <path d="M12 19V5M6 11l6-6 6 6" />
      </svg>
    </motion.button>
  )
}
