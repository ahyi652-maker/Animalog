import React, { useState } from 'react'
import Uploader from './components/Uploader'
import Preview from './components/Preview'
import './styles.css'

export default function App() {
  const [animatedSVG, setAnimatedSVG] = useState('')
  return (
    <div className="container">
      <header>
        <h1>Logo → Animation (Lite)</h1>
        <p>Charge un logo SVG, choisis un style, ajuste la durée et le trait, puis télécharge.</p>
      </header>
      <Uploader onAnimated={setAnimatedSVG} />
      <Preview svg={animatedSVG} />
      <footer>
        <p>Presets: Reveal (trait), Bounce (pop), Shine (lumière).</p>
      </footer>
    </div>
  )
}