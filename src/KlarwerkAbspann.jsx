/**
 * Der Abspann im Profil: „Gebaut von Klarwerk Apps“ (22.12.2026).
 *
 * Dasselbe Zeichen und dieselbe Bewegung wie auf dem Startbildschirm
 * (index.html, #start-kw): Die Karten fächern auf, sobald der Hinweis ins
 * Bild kommt. Schrift GeistKW und die Bewegungen kw-* stehen in index.html.
 * Ein schlichter Link nach außen; die Stores erlauben das, solange
 * darüber nichts innerhalb der App verkauft wird.
 */
import { useEffect, useRef, useState } from 'react'
import { sprache } from './sprache.js'

export default function KlarwerkAbspann({ unter }) {
  const ort = useRef(null)
  const [lauf, setLauf] = useState(typeof IntersectionObserver === 'undefined')

  useEffect(() => {
    if (lauf || !ort.current) return
    const waechter = new IntersectionObserver(([e]) => { if (e.isIntersecting) setLauf(true) }, { threshold: 0.6 })
    waechter.observe(ort.current)
    return () => waechter.disconnect()
  }, [lauf])

  return (
    <a ref={ort} className={'kw-abspann' + (lauf ? ' lauf' : '')} href="https://klarwerk-digital.com" target="_blank" rel="noopener noreferrer">
      <span className="kw-logo">
        <svg viewBox="0 0 64 64" aria-hidden="true"><clipPath id="c-kwp"><rect width="64" height="64" rx="15"/></clipPath><g className="grund"><rect width="64" height="64" rx="15" fill="#4f5bff"/></g><g clipPath="url(#c-kwp)">
        <g className="karte" style={{ '--i': 0 }}><rect x="18" y="6" width="32" height="32" rx="9" fill="#22d3a6" transform="rotate(28 34 22)"/></g>
        <g className="karte" style={{ '--i': 1 }}><rect x="16" y="9" width="33" height="33" rx="9" fill="#ffb020" transform="rotate(18 32 26)"/></g>
        <g className="karte" style={{ '--i': 2 }}><rect x="14" y="12" width="34" height="34" rx="9" fill="#ff4f8b" transform="rotate(8 31 29)"/></g>
        <g className="karte" style={{ '--i': 3 }}><rect x="10" y="20" width="38" height="38" rx="11" fill="#fff" transform="rotate(-4 29 39)"/></g>
        <g className="zeichen"><g fill="#4f5bff" transform="translate(16 25) scale(.46) rotate(-4 32 32)"><path d="M8 14 q0-4 4-4 l14 6 q3 1.5 3 5 v30 q0 4-4 4 l-14-6 q-3-1.5-3-5z"/><path d="M33 26 l19-13 q4-2.5 4 2 v13 q0 3-2.5 4.5 L36 41 q-3 2-3-1.5z"/><path d="M33 44 l17 8 q3 1.5 3 5 v-14 q0-4-4-3 l-16 7z"/></g></g></g></svg>
        <span className="wort"><span>{sprache() === 'en' ? 'Built by' : 'Gebaut von'}</span><b>Klarwerk Apps</b></span>
      </span>
      <small>{unter}</small>
    </a>
  )
}
