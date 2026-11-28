import { useEffect, useState } from 'react'

type Burst = { id: number; x: number; y: number }
let uid = 0

/**
 * Toque criativo: a cada clique/toque nasce um anel que se expande e faíscas que se espalham.
 * Usa mix-blend-difference para aparecer em fundos claros e escuros.
 */
export default function TapBurst() {
  const [bursts, setBursts] = useState<Burst[]>([])

  useEffect(() => {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
    const down = (e: PointerEvent) => {
      const b = { id: ++uid, x: e.clientX, y: e.clientY }
      setBursts((list) => [...list.slice(-6), b])
      window.setTimeout(() => setBursts((list) => list.filter((i) => i.id !== b.id)), 900)
    }
    window.addEventListener('pointerdown', down, { passive: true })
    return () => window.removeEventListener('pointerdown', down)
  }, [])

  return (
    <div aria-hidden className="pointer-events-none fixed inset-0 z-[190] opacity-40 mix-blend-difference">
      {bursts.map((b) => (
        <span key={b.id} className="absolute" style={{ left: b.x, top: b.y }}>
          <span className="tap-ring" />
          {Array.from({ length: 6 }).map((_, i) => (
            <span key={i} className="tap-spark" style={{ ['--a' as string]: `${i * 60 + (b.id % 3) * 12}deg`, ['--d' as string]: `${22 + (i % 3) * 6}px` }} />
          ))}
        </span>
      ))}
    </div>
  )
}
