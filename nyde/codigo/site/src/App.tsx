import { useCallback, useEffect, useState } from 'react'
import Cursor from './components/Cursor'
import Preloader from './components/Preloader'
import Nav from './components/Nav'
import Hero from './sections/Hero'
import About from './sections/About'
import Services from './sections/Services'
import Work from './sections/Work'
import Experience from './sections/Experience'
import Contact from './sections/Contact'
import Faq from './sections/Faq'
import Packs from './sections/Packs'
import Identify from './sections/Identify'
import ForWho from './sections/ForWho'
import WhatsAppButton from './components/WhatsAppButton'
import TapBurst from './components/TapBurst'
import ScrollShapes from './components/ScrollShapes'
import ScrollLine from './components/ScrollLine'
import BackToTop from './components/BackToTop'
import { getLenis, initSmoothScroll, ScrollTrigger } from './lib/smoothScroll'

export default function App() {
  const [ready, setReady] = useState(false)
  const [loaderGone, setLoaderGone] = useState(false)
  const gone = useCallback(() => setLoaderGone(true), [])

  useEffect(() => {
    window.scrollTo(0, 0)
    const lenis = initSmoothScroll()
    lenis?.stop() // trava a rolagem durante o carregamento
  }, [])

  const done = useCallback(() => {
    setReady(true)
    getLenis()?.start()
    requestAnimationFrame(() => ScrollTrigger.refresh())
  }, [])

  return (
    <>
      <Cursor />
      <TapBurst />
      {ready && <ScrollShapes />}
      {ready && <ScrollLine />}
      {!loaderGone && <Preloader onDone={done} onGone={gone} />}
      <Nav ready={ready} />
      <main>
        <Hero ready={ready} />
        <About />
        <Services />
        <Packs />
        <Work />
        <Experience />
        <ForWho />
        <Faq />
        <Identify />
        <Contact />
      </main>
      <WhatsAppButton show={ready} />
      <BackToTop />
    </>
  )
}
