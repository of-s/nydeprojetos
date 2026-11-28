import { useRef } from 'react'
import { motion, useScroll, useTransform, type MotionValue } from 'framer-motion'
import { DrawLine, FadeIn } from '../components/Reveal'
import Badge from '../components/Badge'

const manifesto =
  'Somos um estúdio criativo que une estratégia, estética e tecnologia para deixar o seu negócio mais atraente aos olhos do cliente e devolver o que você tem de mais valioso: o seu tempo.'

function Word({ children, progress, range }: { children: string; progress: MotionValue<number>; range: [number, number] }) {
  const opacity = useTransform(progress, range, [0.18, 1])
  return <motion.span style={{ opacity }} className="mr-[0.25em] inline-block">{children}</motion.span>
}

export default function About() {
  const textRef = useRef<HTMLParagraphElement>(null)
  // palavras ganham opacidade conforme a rolagem avança
  const { scrollYProgress } = useScroll({ target: textRef, offset: ['start 0.85', 'end 0.45'] })
  const words = manifesto.split(' ')

  return (
    <section id="agencia" className="relative mx-auto max-w-[1600px] px-5 py-32 md:px-10 md:py-48">
      <div className="mb-16 flex items-center gap-6">
        <span className="text-eyebrow text-stone">A agência</span>
        <DrawLine className="flex-1" />
        <span className="text-eyebrow text-stone">Brasil e mundo</span>
      </div>

      <p ref={textRef} className="max-w-[30ch] text-[1.65rem] font-light lowercase leading-[1.3] tracking-[-0.01em] text-graphite md:max-w-[34ch] md:text-[2.6rem] md:leading-[1.25] lg:text-[3rem]">
        {words.map((w, i) => (
          <Word key={i} progress={scrollYProgress} range={[i / words.length, Math.min(1, (i + 3) / words.length)]}>{w}</Word>
        ))}
      </p>

      {/* bloco escuro: quem está por trás */}
      <FadeIn y={60} className="mt-24 md:mt-32">
        <div className="grain relative grid overflow-hidden rounded-[2rem] bg-[#262628] px-7 pb-12 text-paper md:grid-cols-12 md:gap-8 md:px-14 md:pb-20">
          {/* crachá pendurado a partir da borda de cima do bloco */}
          <div className="relative z-[2] md:col-span-5">
            <Badge />
          </div>
          <div className="relative z-[2] self-center md:col-span-6 md:col-start-7">
            <p className="text-eyebrow mb-5 text-paper/50">Quem está por trás</p>
            <h2 className="mb-8 text-4xl font-semibold normal-case tracking-tight text-paper md:text-5xl">Stephany Matos</h2>
            <p className="text-base font-light leading-[1.8] text-paper/85 md:text-lg">
              Mais de 10 anos na indústria e no mercado financeiro, lidando na prática com gestão de tempo,
              produtividade, indicadores e vendas.
            </p>
            <p className="mt-5 text-base font-light leading-[1.8] text-paper/55 md:text-lg">
              Hoje esse olhar estratégico está em cada entrega da NYDE, para que o seu negócio conquiste o cliente mais rápido.
            </p>
          </div>
        </div>
      </FadeIn>
    </section>
  )
}
