import { useRef } from 'react'
import { motion, useReducedMotion, useScroll, useTransform } from 'framer-motion'
import { RevealLines } from '../components/Reveal'
import Marquee from '../components/Marquee'
import { useNormalizedMouse } from '../hooks/useMouse'
import { scrollToTarget } from '../lib/smoothScroll'
import { waLink } from '../lib/data'
import portrait from '../assets/portrait-hero.webp'

const ease = [0.19, 1, 0.22, 1] as const

/**
 * Hero editorial: foto em preto e branco dentro de um cartão arredondado,
 * texto branco sobre a imagem e botões em pílula.
 * No desktop a foto ocupa o lado direito e se funde ao fundo escuro.
 */
export default function Hero({ ready }: { ready: boolean }) {
  const ref = useRef<HTMLElement>(null)
  const { x: mx, y: my } = useNormalizedMouse()
  const reduce = useReducedMotion()
  const { scrollYProgress } = useScroll({ target: ref, offset: ['start start', 'end start'] })
  // parallax: a foto desce mais devagar e aumenta levemente ao rolar
  const imgY = useTransform(scrollYProgress, [0, 1], ['0%', '18%'])
  const imgScale = useTransform(scrollYProgress, [0, 1], [1, 1.12])
  const textY = useTransform(scrollYProgress, [0, 1], ['0%', '40%'])
  const fade = useTransform(scrollYProgress, [0, 0.6], [1, 0])
  // a foto acompanha o mouse de leve (profundidade)
  const imgX = useTransform(mx, [-1, 1], [-14, 14])
  const imgYm = useTransform(my, [-1, 1], [-10, 10])

  return (
    <section id="topo" ref={ref} className="relative px-3 pb-6 pt-[5.5rem] md:px-6 md:pt-24">
      <motion.div
        className="relative h-[82svh] min-h-[560px] overflow-hidden rounded-[1.75rem] bg-ink md:h-[86svh] md:rounded-[2.25rem]"
        initial={{ clipPath: 'inset(6% 4% 6% 4% round 2rem)' }}
        animate={ready ? { clipPath: 'inset(0% 0% 0% 0% round 0rem)' } : {}}
        transition={{ duration: 1.6, ease }}
      >
        {/* foto */}
        <motion.div className="absolute inset-0 md:left-[38%]" style={{ y: imgY, scale: imgScale }}>
          {/* aproximação lenta e contínua (efeito Ken Burns): vai e volta a cada ~10s */}
          <motion.div
            className="h-full w-full origin-[50%_38%]"
            initial={{ scale: 1 }}
            animate={ready && !reduce ? { scale: 1.22 } : { scale: 1 }}
            transition={{ duration: 10, ease: 'easeInOut', repeat: Infinity, repeatType: 'reverse', delay: 1.4 }}
          >
          <motion.img
            src={portrait}
            alt="Stephany Matos, fundadora da NYDE Creative"
            className="h-full w-full object-cover object-[center_18%] grayscale contrast-[1.08]"
            style={{ x: imgX, y: imgYm, scale: 1.08 }}
            initial={{ scale: 1.35, opacity: 0 }}
            animate={ready ? { scale: 1.08, opacity: 1 } : {}}
            transition={{ duration: 2.2, ease }}
          />
          </motion.div>
        </motion.div>
        {/* gradientes para leitura do texto */}
        <div className="pointer-events-none absolute inset-0 bg-gradient-to-t from-black/80 via-black/20 via-45% to-transparent md:hidden" />
        <div className="pointer-events-none absolute inset-0 hidden bg-gradient-to-r from-ink from-[38%] via-ink/50 via-[52%] to-transparent to-[75%] md:block" />
        <div className="pointer-events-none absolute inset-x-0 bottom-0 hidden h-1/3 bg-gradient-to-t from-black/40 to-transparent md:block" />
        <div className="grain pointer-events-none absolute inset-0 overflow-hidden" />

        {/* texto sobre a foto */}
        <motion.div style={{ y: textY, opacity: fade }} className="absolute inset-x-0 bottom-0 z-10 p-6 text-paper md:inset-y-0 md:flex md:max-w-[52%] md:flex-col md:justify-end md:p-14">
          <motion.p className="text-eyebrow mb-4 text-paper/75 md:mb-5" initial={{ opacity: 0, y: 12 }} animate={ready ? { opacity: 1, y: 0 } : {}} transition={{ duration: 1, ease, delay: 0.5 }}>
            Agência criativa
          </motion.p>
          <RevealLines
            as="h1"
            play={ready}
            delay={0.55}
            className="text-display"
            lines={[<>marcas que</>, <>não <b className="font-medium">passam</b></>, <>despercebidas.</>]}
          />
          <motion.p className="mt-5 hidden max-w-sm text-lg leading-relaxed text-paper/80 md:block"
            initial={{ opacity: 0, y: 16 }} animate={ready ? { opacity: 1, y: 0 } : {}} transition={{ duration: 1.2, ease, delay: 1 }}>
            Soluções digitais que conectam sua marca ao seu resultado.
          </motion.p>
          <motion.div className="mt-6 flex gap-2 md:mt-7 md:gap-3"
            initial={{ opacity: 0, y: 16 }} animate={ready ? { opacity: 1, y: 0 } : {}} transition={{ duration: 1.2, ease, delay: 1.15 }}>
            <button onClick={() => scrollToTarget('#projetos')}
              className="rounded-full border border-paper/90 whitespace-nowrap px-4 py-3 text-[0.68rem] uppercase tracking-[0.14em] md:px-7 md:text-xs md:tracking-[0.18em] text-paper transition-colors duration-500 hover:bg-paper hover:text-ink">
              Ver trabalhos
            </button>
            <a href={waLink('Olá! Vim pelo site da NYDE Creative e gostaria de um orçamento.')} target="_blank" rel="noopener"
              className="rounded-full border border-paper bg-paper whitespace-nowrap px-4 py-3 text-[0.68rem] uppercase tracking-[0.14em] md:px-7 md:text-xs md:tracking-[0.18em] text-ink transition-colors duration-500 hover:bg-transparent hover:text-paper">
              Falar no WhatsApp
            </a>
          </motion.div>
        </motion.div>

        {/* indicador de rolagem (desktop) */}
        <motion.button onClick={() => scrollToTarget('#agencia')} aria-label="Rolar para a próxima seção"
          className="absolute bottom-10 right-10 z-10 hidden items-center gap-3 text-xs uppercase tracking-[0.2em] text-paper/80 md:flex"
          initial={{ opacity: 0 }} animate={ready ? { opacity: 1 } : {}} transition={{ delay: 1.6, duration: 1 }}>
          Role
          <motion.span className="block h-10 w-px origin-top bg-paper/70" animate={{ scaleY: [0, 1, 0], originY: [0, 0, 1] }} transition={{ duration: 2.2, repeat: Infinity, ease: 'easeInOut' }} />
        </motion.button>
      </motion.div>

      <motion.div className="relative mt-6 border-y border-mist py-4 text-xl lowercase tracking-tight md:text-3xl"
        initial={{ opacity: 0 }} animate={ready ? { opacity: 1 } : {}} transition={{ duration: 1.5, delay: 1.3 }}>
        <Marquee items={['Sites', 'Identidade visual', 'Catálogos', 'Agendamento', 'Lojas virtuais', 'Planilhas inteligentes']} />
      </motion.div>
    </section>
  )
}
