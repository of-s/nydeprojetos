import { useEffect, useRef } from 'react'
import { animate, motion, useInView, useMotionTemplate, useMotionValue, useScroll, useSpring, useTransform, useVelocity } from 'framer-motion'
import portrait from '../assets/portrait-hero.webp'
import logoLight from '../assets/logo-light.png'

/**
 * Crachá pendurado numa fita, que balança como um pêndulo.
 * Arraste para o lado (mouse ou dedo): ao soltar ele volta balançando e gira em 3D.
 */
export default function Badge() {
  const ref = useRef<HTMLDivElement>(null)
  const inView = useInView(ref, { once: true, margin: '-15% 0px' })
  const angle = useMotionValue(0) // inclinação do pêndulo (arrastar / entrada), em graus
  // balanço causado pela rolagem: segue a velocidade e oscila ao parar
  const { scrollY } = useScroll()
  const scrollVel = useVelocity(scrollY)
  const scrollPush = useTransform(scrollVel, [-2000, 0, 2000], [11, 0, -11], { clamp: true })
  const scrollSwing = useSpring(scrollPush, { stiffness: 26, damping: 5, mass: 1.2 })
  // balanço leve e contínuo, como um crachá pendurado de verdade
  const idle = useMotionValue(0)
  useEffect(() => {
    const c = animate(idle, [-2, 2], { duration: 3.6, ease: 'easeInOut', repeat: Infinity, repeatType: 'mirror' })
    return () => c.stop()
  }, [idle])
  const total = useTransform<number, number>([angle, scrollSwing, idle], ([a, b, c]) => a + b + c)
  // giro 3D conforme a velocidade do balanço
  const vel = useSpring(useVelocity(total), { stiffness: 120, damping: 20 })
  const rotateY = useTransform(vel, [-300, 300], [-25, 25], { clamp: true })
  const sheenX = useTransform(rotateY, [-40, 40], [-60, 160])
  const sheen = useMotionTemplate`linear-gradient(105deg, transparent ${useTransform(sheenX, (v) => v - 30)}%, rgba(255,255,255,0.55) ${sheenX}%, transparent ${useTransform(sheenX, (v) => v + 30)}%)`
  const drag = useRef<{ x: number; a: number; id: number; moved: boolean } | null>(null)

  const swingBack = (velocity = 0) =>
    animate(angle, 0, { type: 'spring', stiffness: 28, damping: 4.5, mass: 1.2, velocity })

  // entrada: o crachá cai do alto e chega balançando
  useEffect(() => {
    if (!inView) return
    angle.set(9)
    const c = swingBack()
    return () => c.stop()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [inView])

  return (
    <div ref={ref} className="relative flex h-[540px] justify-center md:h-[560px]">
      <motion.div
        className="absolute top-0 flex origin-top flex-col items-center [perspective:1000px]"
        style={{ rotate: total }}
        initial={{ y: -520 }}
        animate={inView ? { y: 0 } : {}}
        transition={{ type: 'spring', stiffness: 70, damping: 11, mass: 1.1 }}
      >
        {/* cordão fino + argola */}
        <div className="h-[130px] w-[3px] rounded-full bg-gradient-to-b from-[#9a9994] via-[#c9c8c3] to-[#d6d5d1] md:h-[150px]" />
        <div className="-mt-1 h-6 w-6 rounded-full border-[3px] border-[#d6d5d1] shadow-[0_2px_6px_rgba(0,0,0,0.4)]" />
        {/* cartão (arrastável) */}
        <motion.div
          className="w-[212px] cursor-grab touch-pan-y select-none active:cursor-grabbing md:w-[230px]"
          style={{ rotateY, transformStyle: 'preserve-3d' }}
          data-cursor="view"
          data-cursor-label="Puxe"
          onPointerDown={(e) => {
            drag.current = { x: e.clientX, a: angle.get(), id: e.pointerId, moved: false }
            angle.stop()
            ;(e.currentTarget as HTMLElement).setPointerCapture(e.pointerId)
          }}
          onPointerMove={(e) => {
            if (!drag.current) return
            const dx = e.clientX - drag.current.x
            if (Math.abs(dx) > 4) drag.current.moved = true
            const next = drag.current.a - dx * 0.16
            angle.set(Math.max(-35, Math.min(35, next)))
          }}
          onPointerUp={() => {
            if (!drag.current) return
            const tapped = !drag.current.moved
            drag.current = null
            // toque simples: dá um empurrão para um lado aleatório
            swingBack(tapped ? (Math.random() > 0.5 ? 1 : -1) * 110 : angle.getVelocity())
          }}
          onPointerEnter={(e) => {
            // no computador, o mouse passando por cima empurra o crachá
            if (e.pointerType !== 'mouse' || drag.current) return
            const r = e.currentTarget.getBoundingClientRect()
            swingBack(angle.getVelocity() + (e.clientX < r.left + r.width / 2 ? -60 : 60))
          }}
          onPointerCancel={() => { drag.current = null; swingBack() }}
        >
          <div className="relative -mt-3 overflow-hidden rounded-[1.75rem] bg-[#161617] p-3 shadow-[0_40px_70px_-25px_rgba(0,0,0,0.85)] ring-1 ring-white/10">
            {/* furo do cordão */}
            <div className="mx-auto mb-3 mt-1 h-2 w-12 rounded-full bg-[#262628] shadow-[inset_0_1px_2px_rgba(0,0,0,0.6)]" />
            <div className="mb-3 flex items-center justify-between px-1">
              <img src={logoLight} alt="NYDE Creative" draggable={false} className="h-8 w-auto" />
            </div>
            {/* foto ocupando o cartão, com o nome por cima */}
            <div className="relative aspect-[4/5] overflow-hidden rounded-[1.1rem]">
              <img src={portrait} alt="Stephany Matos" draggable={false} className="h-full w-full object-cover object-[center_22%] grayscale" />
              <div className="absolute inset-0 bg-gradient-to-t from-black/80 via-black/10 to-transparent" />
              <div className="absolute inset-x-4 bottom-4 text-paper">
                <p className="text-[1.4rem] font-semibold leading-none tracking-tight">Stephany Matos</p>
                <p className="mt-1.5 text-xs font-light text-paper/75">CEO • Fundadora</p>
              </div>
            </div>
            <div className="mt-3 flex items-center justify-between px-1 pb-1 text-[0.62rem] uppercase tracking-[0.2em] text-paper/45">
              <span>Brasil e mundo</span>
              <span aria-hidden>✦</span>
            </div>
            {/* brilho holográfico que corre conforme o cartão gira */}
            <motion.div className="pointer-events-none absolute inset-0 mix-blend-soft-light" style={{ background: sheen }} />
          </div>
        </motion.div>
      </motion.div>
    </div>
  )
}
