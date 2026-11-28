import { useRef, type ReactNode } from 'react'
import { motion, useScroll, useTransform } from 'framer-motion'

/**
 * Imagem com parallax: o conteúdo interno se desloca mais devagar que a moldura,
 * criando profundidade. A moldura também é revelada com clip-path ao entrar na tela.
 */
export default function Parallax({ children, className = '', amount = 14, reveal = true }: { children: ReactNode; className?: string; amount?: number; reveal?: boolean }) {
  const ref = useRef<HTMLDivElement>(null)
  const { scrollYProgress } = useScroll({ target: ref, offset: ['start end', 'end start'] })
  const y = useTransform(scrollYProgress, [0, 1], [`-${amount}%`, `${amount}%`])
  return (
    <motion.div
      ref={ref}
      className={`relative overflow-hidden ${className}`}
      initial={reveal ? { clipPath: 'inset(100% 0% 0% 0%)' } : undefined}
      whileInView={reveal ? { clipPath: 'inset(0% 0% 0% 0%)' } : undefined}
      viewport={{ once: true, margin: '0px 0px -10% 0px' }}
      transition={{ duration: 1.4, ease: [0.19, 1, 0.22, 1] }}
    >
      <motion.div className="absolute inset-x-0 will-change-transform" style={{ y, top: `-${amount}%`, bottom: `-${amount}%` }}>
        {children}
      </motion.div>
    </motion.div>
  )
}
