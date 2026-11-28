import { FadeIn, RevealLines } from '../components/Reveal'
import { forWho } from '../lib/data'

const Check = () => (
  <svg viewBox="0 0 24 24" className="mt-1 h-4 w-4 shrink-0" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden><path d="M5 12l5 5 9-10" /></svg>
)
const Cross = () => (
  <svg viewBox="0 0 24 24" className="mt-1 h-4 w-4 shrink-0" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden><path d="M6 6l12 12M18 6L6 18" /></svg>
)

/** "É para você / Não é para você": qualifica o cliente e reforça o posicionamento. */
export default function ForWho() {
  return (
    <section id="para-quem" className="relative mx-auto max-w-[1600px] px-5 py-20 md:px-10 md:py-32">
      <span className="font-mono text-[0.7rem] uppercase tracking-[0.2em] text-stone">para quem é</span>
      <RevealLines className="text-huge mt-6" lines={[<>a NYDE é <b className="font-medium">para você</b>?</>]} />
      <div className="mt-12 grid gap-4 md:grid-cols-12">
        <FadeIn className="md:col-span-7">
          <div className="h-full rounded-[2rem] bg-[#262628] p-8 text-paper md:p-12">
            <p className="font-mono text-[0.7rem] uppercase tracking-[0.2em] text-paper/50">é para você que</p>
            <ul className="mt-6 space-y-4">
              {forWho.yes.map((t) => <li key={t} className="flex gap-4 text-base font-light md:text-lg"><Check />{t}</li>)}
            </ul>
          </div>
        </FadeIn>
        <FadeIn delay={0.12} className="md:col-span-5">
          <div className="h-full rounded-[2rem] border border-ink/10 p-8 md:p-12">
            <p className="font-mono text-[0.7rem] uppercase tracking-[0.2em] text-stone">não é para você que</p>
            <ul className="mt-6 space-y-4">
              {forWho.no.map((t) => <li key={t} className="flex gap-4 text-base font-light text-graphite md:text-lg"><Cross />{t}</li>)}
            </ul>
          </div>
        </FadeIn>
      </div>
    </section>
  )
}
