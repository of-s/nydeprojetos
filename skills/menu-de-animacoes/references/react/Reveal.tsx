import { motion, type Variants } from 'framer-motion'
import type { ElementType, ReactNode } from 'react'

const ease = [0.19, 1, 0.22, 1] as const

/**
 * Texto que surge linha a linha (máscara + deslize) quando entra na tela.
 * Passe as linhas como array; use <b> dentro para destacar palavras (peso 500).
 */
export function RevealLines({
  lines, as: Tag = 'h2', className = '', delay = 0, play, stagger = 0.09,
}: { lines: ReactNode[]; as?: ElementType; className?: string; delay?: number; play?: boolean; stagger?: number }) {
  const container: Variants = { hidden: {}, show: { transition: { staggerChildren: stagger, delayChildren: delay } } }
  const line: Variants = {
    hidden: { y: '110%', rotate: 2.5 },
    show: { y: '0%', rotate: 0, transition: { duration: 1.25, ease } },
  }
  const controlled = play !== undefined
  return (
    <Tag className={className}>
      <motion.span
        className="block"
        variants={container}
        initial="hidden"
        {...(controlled ? { animate: play ? 'show' : 'hidden' } : { whileInView: 'show', viewport: { once: true, margin: '0px 0px -12% 0px' } })}
      >
        {lines.map((l, i) => (
          <span key={i} className="block overflow-hidden pb-[0.08em] -mb-[0.08em]">
            <motion.span className="block origin-top-left will-change-transform" variants={line}>{l}</motion.span>
          </span>
        ))}
      </motion.span>
    </Tag>
  )
}

/** Bloco que surge gradualmente (fade + leve subida) ao rolar. */
export function FadeIn({ children, className = '', delay = 0, y = 40 }: { children: ReactNode; className?: string; delay?: number; y?: number }) {
  return (
    <motion.div
      className={className}
      initial={{ opacity: 0, y }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true, margin: '0px 0px -10% 0px' }}
      transition={{ duration: 1.1, ease, delay }}
    >
      {children}
    </motion.div>
  )
}

/** Linha horizontal que se desenha da esquerda para a direita. */
export function DrawLine({ className = '', delay = 0 }: { className?: string; delay?: number }) {
  return (
    <motion.div
      className={`h-px origin-left bg-current opacity-20 ${className}`}
      initial={{ scaleX: 0 }}
      whileInView={{ scaleX: 1 }}
      viewport={{ once: true }}
      transition={{ duration: 1.4, ease, delay }}
    />
  )
}
