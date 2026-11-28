import { motion, useScroll, useSpring, useTransform } from 'framer-motion'
import { useMedia } from '../hooks/useMedia'

/** Traço feito à mão na lateral (desktop) que se desenha conforme a página é rolada. */
export default function ScrollLine() {
  const desktop = useMedia('(min-width: 1024px) and (prefers-reduced-motion: no-preference)')
  const { scrollYProgress } = useScroll()
  const draw = useSpring(scrollYProgress, { stiffness: 90, damping: 28 })
  const tipY = useTransform(draw, [0, 1], ['2%', '98%'])
  if (!desktop) return null
  return (
    <div aria-hidden className="pointer-events-none fixed bottom-0 right-3 top-0 z-[60] w-10 mix-blend-difference">
      <svg viewBox="0 0 40 1000" preserveAspectRatio="none" className="h-full w-full">
        <path d="M20 0 C 34 80, 6 140, 20 220 S 36 330, 14 420 S 4 520, 26 600 S 36 720, 16 800 S 10 920, 20 1000" fill="none" stroke="white" strokeOpacity="0.06" strokeWidth="1" vectorEffect="non-scaling-stroke" />
        <motion.path d="M20 0 C 34 80, 6 140, 20 220 S 36 330, 14 420 S 4 520, 26 600 S 36 720, 16 800 S 10 920, 20 1000" fill="none" stroke="white" strokeOpacity="0.3" strokeWidth="1" strokeLinecap="round" vectorEffect="non-scaling-stroke" style={{ pathLength: draw }} />
      </svg>
      <motion.span className="absolute left-1/2 h-1 w-1 -translate-x-1/2 rounded-full bg-white/40" style={{ top: tipY }} />
    </div>
  )
}
