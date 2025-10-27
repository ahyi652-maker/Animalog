import React from 'react'

export default function Preview({ svg }) {
  if (!svg) return null

  const download = () => {
    const blob = new Blob([svg], { type: 'image/svg+xml' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = 'logo-animated.svg'
    a.click()
    URL.revokeObjectURL(url)
  }

  return (
    <div className="panel">
      <h3>Prévisualisation</h3>
      <div className="stage" dangerouslySetInnerHTML={{ __html: svg }} />
      <div className="row">
        <button onClick={download}>Télécharger l’animation (SVG)</button>
      </div>
    </div>
  )
}