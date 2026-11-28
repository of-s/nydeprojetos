import { useMemo, useState } from 'react'
import { AnimatePresence, motion } from 'framer-motion'
import { FadeIn, RevealLines } from '../components/Reveal'
import { quizBusiness, quizEvent, quizReco, quizStart, waLink, type QQuestion } from '../lib/data'

const ease = [0.19, 1, 0.22, 1] as const

/** Quiz de 3 perguntas que recomenda serviços e já monta a mensagem do WhatsApp. */
export default function Quiz() {
  const [step, setStep] = useState(0)
  const [picks, setPicks] = useState<number[][]>([])
  const [done, setDone] = useState(false)

  const first = picks[0]?.[0]
  const flow: QQuestion[] = useMemo(
    () => [quizStart, ...(first !== undefined && quizStart.opts[first].track === 'evt' ? quizEvent : quizBusiness)],
    [first],
  )
  const q = flow[step]
  const sel = picks[step] ?? []
  const multi = step > 0

  const toggle = (i: number) => {
    if (!multi) { setPicks([[i]]); return } // trocar a 1ª resposta reinicia o caminho
    const next = sel.includes(i) ? sel.filter((x) => x !== i) : [...sel, i]
    const copy = [...picks]; copy[step] = next; setPicks(copy)
  }

  const results = useMemo(() => {
    const scores: Record<string, number> = {}
    picks.forEach((s, si) => s.forEach((idx) => {
      const o = flow[si]?.opts[idx]
      if (o) for (const k in o.w) scores[k] = (scores[k] ?? 0) + o.w[k]
    }))
    return Object.entries(scores).sort((a, b) => b[1] - a[1]).slice(0, 3).map(([k]) => k).filter((k) => quizReco[k])
  }, [picks, flow])

  const message = () => {
    const p0 = first !== undefined ? quizStart.opts[first].t : ''
    const needs = (picks[1] ?? []).map((i) => flow[1].opts[i].t.toLowerCase()).join(', ')
    let m = 'Olá! Fiz o quiz no site da NYDE Creative e gostaria de conversar.'
    if (p0) m += `\n\nMeu projeto é para *${p0.toLowerCase()}*.`
    if (needs) m += `\nO que mais preciso agora: ${needs}.`
    m += `\n\nMe interessei principalmente por: ${results.map((k) => `*${quizReco[k].title}*`).join(', ')}.`
    return m + '\n\nPodem me contar como funciona?'
  }

  const reset = () => { setPicks([]); setStep(0); setDone(false) }

  return (
    <section id="quiz" className="relative mx-auto max-w-[1600px] px-5 py-28 md:px-10 md:py-44">
      <div className="grid gap-14 md:grid-cols-12">
        <div className="md:col-span-5">
          <span className="text-eyebrow text-stone">(05) — Descubra</span>
          <RevealLines className="text-huge mt-6" lines={[<>O que o seu</>, <><b className="font-medium text-graphite">negócio</b> precisa?</>]} />
          <FadeIn delay={0.2}>
            <p className="mt-8 max-w-sm text-lg leading-relaxed text-graphite">Responda 3 perguntas rápidas e sugerimos os serviços ideais para você.</p>
          </FadeIn>
        </div>

        <FadeIn className="md:col-span-7" y={60}>
          <div className="relative overflow-hidden rounded-[2rem] border border-mist bg-bone/60 p-6 md:p-12">
            <div className="mb-10 flex gap-2">
              {[0, 1, 2].map((i) => (
                <div key={i} className="h-[3px] flex-1 overflow-hidden rounded-full bg-mist">
                  <motion.div className="h-full bg-ink" initial={false} animate={{ scaleX: done || i <= step ? 1 : 0 }} style={{ originX: 0 }} transition={{ duration: 0.8, ease }} />
                </div>
              ))}
            </div>

            <AnimatePresence mode="wait">
              {!done ? (
                <motion.div key={`q-${step}`} initial={{ opacity: 0, x: 40 }} animate={{ opacity: 1, x: 0 }} exit={{ opacity: 0, x: -40 }} transition={{ duration: 0.6, ease }}>
                  <p className="text-eyebrow text-stone">Pergunta {step + 1} de 3</p>
                  <h3 className="mt-3 text-2xl tracking-tight md:text-3xl">{q.q}</h3>
                  {multi && <p className="mt-2 text-sm text-stone">Pode marcar mais de uma opção.</p>}
                  <div className="mt-8 grid gap-2.5">
                    {q.opts.map((o, i) => {
                      const on = sel.includes(i)
                      return (
                        <button key={o.t} onClick={() => toggle(i)} aria-pressed={on}
                          className={`group flex items-center justify-between rounded-2xl border px-5 py-4 text-left text-base transition-all duration-500 ${on ? 'border-ink bg-ink text-paper' : 'border-mist bg-paper hover:border-ink hover:pl-7'}`}>
                          {o.t}
                          <span className={`flex h-6 w-6 items-center justify-center rounded-full border text-xs transition-all ${on ? 'border-paper bg-paper text-ink' : 'border-mist'}`}>{on ? '✓' : ''}</span>
                        </button>
                      )
                    })}
                  </div>
                  <div className="mt-8 flex items-center justify-between gap-4">
                    {step > 0 ? <button onClick={() => setStep(step - 1)} className="text-sm text-stone hover:text-ink">← Voltar</button> : <span />}
                    <button disabled={!sel.length} onClick={() => (step < 2 ? setStep(step + 1) : setDone(true))}
                      className="rounded-full bg-ink px-8 py-3.5 text-sm text-paper transition-all duration-500 hover:bg-graphite disabled:opacity-25">
                      {step < 2 ? 'Continuar →' : 'Ver resultado →'}
                    </button>
                  </div>
                </motion.div>
              ) : (
                <motion.div key="res" initial={{ opacity: 0, y: 30 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0 }} transition={{ duration: 0.8, ease }}>
                  <p className="text-eyebrow text-stone">Com base nas suas respostas</p>
                  <h3 className="mt-3 text-2xl tracking-tight md:text-3xl">Recomendamos <b className="font-medium text-graphite">para você</b></h3>
                  <div className="mt-8 space-y-3">
                    {results.map((k, i) => (
                      <motion.div key={k} className="flex items-center gap-5 rounded-2xl border border-mist bg-paper p-5"
                        initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.2 + i * 0.12, duration: 0.7, ease }}>
                        <span className="text-3xl font-extralight text-stone">{i + 1}</span>
                        <div><p className="text-lg">{quizReco[k].title}</p><p className="text-sm text-stone">{quizReco[k].desc}</p></div>
                      </motion.div>
                    ))}
                  </div>
                  <a href={waLink(message())} target="_blank" rel="noopener"
                    className="mt-8 flex items-center justify-center gap-3 rounded-full bg-ink px-8 py-4 text-sm text-paper transition-colors duration-500 hover:bg-graphite">
                    Conversar no WhatsApp →
                  </a>
                  <button onClick={reset} className="mx-auto mt-5 block text-sm text-stone hover:text-ink">Refazer o quiz</button>
                </motion.div>
              )}
            </AnimatePresence>
          </div>
        </FadeIn>
      </div>
    </section>
  )
}
