import { useEffect } from 'react'
import { useMotionValue, useSpring, type SpringOptions } from 'framer-motion'

/** Posição do mouse normalizada (-1 a 1) com mola, para elementos que flutuam com o cursor. */
export function useNormalizedMouse(spring: SpringOptions = { stiffness: 60, damping: 20, mass: 0.6 }) {
  const x = useMotionValue(0)
  const y = useMotionValue(0)
  useEffect(() => {
    const move = (e: PointerEvent) => {
      x.set((e.clientX / window.innerWidth) * 2 - 1)
      y.set((e.clientY / window.innerHeight) * 2 - 1)
    }
    window.addEventListener('pointermove', move, { passive: true })
    return () => window.removeEventListener('pointermove', move)
  }, [x, y])
  return { x: useSpring(x, spring), y: useSpring(y, spring) }
}
