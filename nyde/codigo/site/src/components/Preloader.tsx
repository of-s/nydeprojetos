import { useEffect, useState } from 'react'
import { animate, motion } from 'framer-motion'
import '@fontsource/instrument-serif/400.css'
import logo from '../assets/logo-light.png'

const ease = [0.76, 0, 0.24, 1] as const

/** Tela de carregamento: contador 0–100, logo e cortina que sobe revelando o site. */
export default function Preloader({ onDone, onGone }: { onDone: () => void; onGone: () => void }) {
  const [count, setCount] = useState(0)
  const [exit, setExit] = useState(false)

  useEffect(() => {
    const controls = animate(0, 100, {
      duration: 2.2,
      ease: [0.65, 0, 0.35, 1],
      onUpdate: (v) => setCount(Math.round(v)),
      onComplete: () => { setExit(true); setTimeout(onDone, 350); setTimeout(onGone, 1250) },
    })
    return () => controls.stop()
  }, [onDone, onGone])

  return (
    <motion.div
      className="fixed inset-0 z-[150] flex flex-col justify-between bg-ink p-6 text-paper md:p-10"
      initial={{ clipPath: 'inset(0% 0% 0% 0%)' }}
      animate={exit ? { clipPath: 'inset(0% 0% 100% 0%)' } : {}}
      transition={{ duration: 1.1, ease }}
    >
      <div className="text-eyebrow flex justify-between text-stone">
        <span>NYDE Creative</span>
        <span>Portfólio 2026</span>
      </div>

      <div className="flex flex-col items-center gap-8">
        <div className="overflow-hidden">
          <motion.img
            src={logo}
            alt="NYDE Creative"
            className="w-[min(70vw,440px)]"
            initial={{ y: '105%' }}
            animate={{ y: exit ? '-105%' : '0%' }}
            transition={{ duration: 1.1, ease, delay: exit ? 0 : 0.2 }}
          />
        </div>
        <div className="h-px w-[min(70vw,440px)] bg-paper/15">
          <div className="h-full origin-left bg-paper" style={{ transform: `scaleX(${count / 100})` }} />
        </div>
      </div>

      <div className="flex items-end justify-between">
        <span className="text-eyebrow text-stone">Carregando experiência</span>
        <span className="font-serif text-7xl font-normal leading-none tabular-nums md:text-9xl">{count}<span className="text-stone">%</span></span>
      </div>
    </motion.div>
  )
}
