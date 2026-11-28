import { useState } from 'react'
import { motion, useMotionValueEvent, useScroll } from 'framer-motion'
import Magnetic from './Magnetic'
import { waLink } from '../lib/data'

/** Botão flutuante do WhatsApp, em grafite para manter a paleta. */
export default function WhatsAppButton({ show }: { show: boolean }) {
  // aparece só depois que o visitante passa do hero (lá já existe o botão do WhatsApp)
  const { scrollY } = useScroll()
  const [past, setPast] = useState(false)
  useMotionValueEvent(scrollY, 'change', (v) => setPast(v > window.innerHeight * 0.7))
  const visible = show && past
  return (
    <motion.div style={{ pointerEvents: visible ? 'auto' : 'none' }} className="fixed bottom-5 right-5 z-[85] md:bottom-8 md:right-8"
      initial={{ scale: 0, opacity: 0 }} animate={visible ? { scale: 1, opacity: 1 } : { scale: 0, opacity: 0 }} transition={{ type: 'spring', stiffness: 200, damping: 18 }}>
      <Magnetic strength={0.5}>
        <a href={waLink('Olá! Vim pelo site da NYDE Creative.')} target="_blank" rel="noopener" aria-label="Conversar no WhatsApp"
          className="group relative flex h-14 w-14 items-center justify-center rounded-full bg-ink text-paper shadow-[0_12px_30px_-8px_rgba(0,0,0,0.45)]">
          <span className="absolute inset-0 animate-ping rounded-full bg-ink/30 [animation-duration:2.6s]" />
          <svg viewBox="0 0 24 24" className="relative h-6 w-6 fill-current transition-transform duration-500 group-hover:scale-110" aria-hidden>
            <path d="M12 2a10 10 0 0 0-8.6 15l-1.4 5 5.1-1.3A10 10 0 1 0 12 2zm0 18a8 8 0 0 1-4.1-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8 8 0 1 1 12 20zm4.4-6c-.2-.1-1.4-.7-1.6-.8s-.4-.1-.5.1-.6.8-.8 1-.3.2-.5.1a6.5 6.5 0 0 1-1.9-1.2 7.3 7.3 0 0 1-1.3-1.7c-.1-.2 0-.4.1-.5l.4-.4.3-.4v-.4l-.8-1.8c-.2-.5-.4-.4-.5-.4h-.5a.9.9 0 0 0-.7.3 2.8 2.8 0 0 0-.9 2.1 4.9 4.9 0 0 0 1 2.6 11 11 0 0 0 4.3 3.8c2 .8 2 .5 2.4.5a2.5 2.5 0 0 0 1.6-1.1 2 2 0 0 0 .1-1.1c0-.1-.2-.2-.4-.3z" />
          </svg>
        </a>
      </Magnetic>
    </motion.div>
  )
}
