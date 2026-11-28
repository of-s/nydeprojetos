import { motion, useScroll, useSpring, useTransform, type MotionValue } from 'framer-motion'
import { useMedia } from '../hooks/useMedia'

/** Uma forma que atravessa a tela verticalmente e gira conforme a rolagem, reaparecendo em ciclo. */
function Shape({ scrollY, speed, left, start, size, spin, children }: {
  scrollY: MotionValue<number>; speed: number; left: string; start: number; size: number; spin: number; children: React.ReactNode
}) {
  const span = typeof window !== 'undefined' ? window.innerHeight + size * 2 : 1000
  const y = useTransform(scrollY, (v) => {
    const p = ((start * span - v * speed) % span + span) % span
    return p - size
  })
  const rotate = useTransform(scrollY, (v) => v * spin)
  return (
    <motion.div className="absolute top-0" style={{ left, y, rotate, width: size, height: size }}>
      {children}
    </motion.div>
  )
}

/** Camada de formas de desenho (estrela, círculo, arco, cruz) que flutuam e giram ao rolar. */
export default function ScrollShapes() {
  const reduce = useMedia('(prefers-reduced-motion: reduce)')
  const { scrollY } = useScroll()
  const smooth = useSpring(scrollY, { stiffness: 120, damping: 30, mass: 0.4 })
  if (reduce) return null
  const stroke = { fill: 'none', stroke: 'white', strokeWidth: 1.4, strokeLinecap: 'round' as const }
  return (
    <div aria-hidden className="pointer-events-none fixed inset-0 z-[60] overflow-hidden opacity-20 mix-blend-difference md:opacity-25">
      <Shape scrollY={smooth} speed={0.35} left="91%" start={0.25} size={26} spin={0.25}>
        <svg viewBox="0 0 24 24" className="h-full w-full"><path d="M12 1c.8 6 4.9 10.2 11 11-6.1.8-10.2 5-11 11-.8-6-4.9-10.2-11-11 6.1-.8 10.2-5 11-11z" fill="white" /></svg>
      </Shape>
      <Shape scrollY={smooth} speed={0.22} left="-3%" start={0.7} size={40} spin={-0.12}>
        <svg viewBox="0 0 40 40" className="h-full w-full"><circle cx="20" cy="20" r="18" {...stroke} /></svg>
      </Shape>
    </div>
  )
}
