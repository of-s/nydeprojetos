import { motion, useScroll, useSpring, useTransform, useVelocity } from 'framer-motion'

/** Faixa de texto infinita que se inclina e acelera de acordo com a velocidade da rolagem. */
export default function Marquee({ items, className = '' }: { items: string[]; className?: string }) {
  const { scrollY } = useScroll()
  const velocity = useSpring(useVelocity(scrollY), { stiffness: 80, damping: 30 })
  const skew = useTransform(velocity, [-2500, 0, 2500], [6, 0, -6], { clamp: true })
  const row = [...items, ...items]
  return (
    <motion.div className={`overflow-hidden whitespace-nowrap ${className}`} style={{ skewX: skew }}>
      <div className="flex w-max animate-[marquee_38s_linear_infinite]">
        {[0, 1].map((k) => (
          <div key={k} className="flex shrink-0 items-center">
            {row.map((t, i) => (
              <span key={`${k}-${i}`} className="flex items-center">
                <span className={i % 2 ? 'text-stone' : 'font-medium'}>{t}</span>
                <span className="mx-[0.5em] inline-block h-[0.18em] w-[0.18em] rounded-full bg-current opacity-40" />
              </span>
            ))}
          </div>
        ))}
      </div>
    </motion.div>
  )
}
