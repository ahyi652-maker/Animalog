import React, { useState } from 'react'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export default function Uploader({ onAnimated }) {
  const [file, setFile] = useState(null)
  const [style, setStyle] = useState('reveal')
  const [duration, setDuration] = useState(1.8)
  const [strokeWidth, setStrokeWidth] = useState(2.0)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleFile = (e) => {
    const f = e.target.files?.[0]
    if (f) setFile(f)
  }

  const submit = async (e) => {
    e.preventDefault()
    if (!file) return
    setLoading(true)
    setError('')
    try {
      const form = new FormData()
      form.append('file', file)
      form.append('style', style)
      form.append('duration', duration)
      form.append('stroke_width', strokeWidth)
      const res = await fetch(`${API_URL}/animate`, { method: 'POST', body: form })
      if (!res.ok) {
        const detail = await res.json().catch(()=>({detail:'Erreur inconnue'}))
        throw new Error(detail.detail || 'Erreur serveur')
      }
      const txt = await res.text()
      onAnimated(txt)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <form className="panel" onSubmit={submit}>
      <div className="row">
        <input type="file" accept=".svg" onChange={handleFile} />
        <select value={style} onChange={(e)=>setStyle(e.target.value)}>
          <option value="reveal">Reveal (trait)</option>
          <option value="bounce">Bounce (pop)</option>
          <option value="shine">Shine (lumière)</option>
        </select>
        <label>Durée (s)
          <input type="number" step="0.1" min="0.2" value={duration} onChange={e=>setDuration(e.target.value)} />
        </label>
        {style === 'reveal' && (
          <label>Trait
            <input type="number" step="0.5" min="0.5" value={strokeWidth} onChange={e=>setStrokeWidth(e.target.value)} />
          </label>
        )}
        <button disabled={!file || loading}>{loading ? 'Génération...' : 'Animer'}</button>
      </div>
      {error && <p className="error">{error}</p>}
    </form>
  )
}