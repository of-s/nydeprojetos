import { useEffect, useState } from 'react'
import { AnimatePresence, motion, useMotionValue, useSpring } from 'framer-motion'
import { useFinePointer } from '../hooks/useMedia'

type Mode = 'default' | 'hover' | 'view' | 'text'

/**
 * Cursor circular personalizado.
 * Use nos elementos: data-cursor="hover" | "view" | "text" e opcionalmente data-cursor-label="Ver".
 */
export default function Cursor() {
  const fine = useFinePointer()
  const x = useMotionValue(-100)
  const y = useMotionValue(-100)
  const ringX = useSpring(x, { stiffness: 260, damping: 26, mass: 0.5 })
  const ringY = useSpring(y, { stiffness: 260, damping: 26, mass: 0.5 })
  const [mode, setMode] = useState<Mode>('default')
  const [label, setLabel] = useState('')
  const [hidden, setHidden] = useState(true)
  const [down, setDown] = useState(false)

  useEffect(() => {
    if (!fine) return
    document.documentElement.classList.add('has-cursor')
    const move = (e: PointerEvent) => { x.set(e.clientX); y.set(e.clientY); setHidden(false) }
    const over = (e: MouseEvent) => {
      const el = (e.target as HTMLElement).closest<HTMLElement>('[data-cursor], a, button, input, textarea, label')
      if (!el) { setMode('default'); setLabel(''); return }
      const m = (el.dataset.cursor as Mode) || (el.matches('input, textarea') ? 'text' : 'hover')
      setMode(m)
      setLabel(el.dataset.cursorLabel ?? (m === 'view' ? 'Ver' : ''))
    }
    const leave = () => setHidden(true)
    const press = () => setDown(true)
    const release = () => setDown(false)
    window.addEventListener('pointermove', move, { passive: true })
    document.addEventListener('mouseover', over)
    document.documentElement.addEventListener('mouseleave', leave)
    window.addEventListener('pointerdown', press)
    window.addEventListener('pointerup', release)
    return () => {
      document.documentElement.classList.remove('has-cursor')
      window.removeEventListener('pointermove', move)
      document.removeEventListener('mouseover', over)
      document.documentElement.removeEventListener('mouseleave', leave)
      window.removeEventListener('pointerdown', press)
      window.removeEventListener('pointerup', release)
    }
  }, [fine, x, y])

  if (!fine) return null

  const size = mode === 'view' ? 96 : mode === 'hover' ? 64 : mode === 'text' ? 6 : 36
  return (
    <>
      {/* anel com atraso suave; inverte as cores do que está embaixo (funciona em fundo claro e escuro) */}
      <motion.div
        aria-hidden
        className={`pointer-events-none fixed left-0 top-0 z-[200] flex items-center justify-center rounded-full border ${mode === 'view' ? '' : 'mix-blend-difference'}`}
        style={{ x: ringX, y: ringY, translateX: '-50%', translateY: '-50%' }}
        animate={{
          width: size, height: size,
          opacity: hidden ? 0 : 1,
          scale: down ? 0.85 : 1,
          backgroundColor: mode === 'view' ? 'rgba(28,28,29,0.92)' : mode === 'hover' ? 'rgba(255,255,255,1)' : 'rgba(255,255,255,0)',
          borderColor: mode === 'view' ? 'rgba(28,28,29,0)' : 'rgba(255,255,255,1)',
        }}
        transition={{ type: 'spring', stiffness: 300, damping: 28 }}
      >
        <AnimatePresence>
          {label && (
            <motion.span
              key={label}
              initial={{ opacity: 0, scale: 0.6 }}
              animate={{ opacity: 1, scale: 1 }}
              exit={{ opacity: 0, scale: 0.6 }}
              className="text-eyebrow text-[0.62rem] text-paper"
            >
              {label}
            </motion.span>
          )}
        </AnimatePresence>
      </motion.div>
      {/* ponto central preciso */}
      <motion.div
        aria-hidden
        className="pointer-events-none fixed left-0 top-0 z-[201] h-1.5 w-1.5 rounded-full bg-white mix-blend-difference"
        style={{ x, y, translateX: '-50%', translateY: '-50%' }}
        animate={{ opacity: hidden || mode === 'view' ? 0 : 1, scale: mode === 'hover' ? 0 : 1 }}
      />
    </>
  )
}
