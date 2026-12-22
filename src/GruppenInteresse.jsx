/**
 * Startseiten-Karte „Interesse an Gruppenunterricht“ (22.12.2026).
 *
 * Yulibeth stellt sich vor, der Nutzer wählt Wunschzeiten und sagt Ja oder
 * Nein. Eine Antwort je Konto, gespeichert auf dem Server (aktionen.js);
 * wer geantwortet hat, sieht die Karte beim nächsten Öffnen nicht mehr.
 */
import { useEffect, useState } from 'react'
import { Sockel } from './StartInseln.jsx'
import { gruppeOffen, sendeGruppe } from './aktionen.js'
import { sprache, useTexte } from './sprache.js'

const TEXTE = {
  de: {
    marke: 'Bald: Gruppenunterricht',
    titel: 'Spanisch sprechen in der Gruppe',
    unter: 'Live mit Yulibeth · 4–8 Leute · 60 Min pro Woche',
    intro: '„¡Hola! Ich bin Yulibeth. Bei mir sprichst du vom ersten Moment an – Fehler sind erlaubt.“',
    frage: 'Wann würde es dir passen?',
    zeiten: ['Vormittags', 'Abends', 'Wochenende'],
    ja: 'Ja, ich hätte Interesse',
    nein: 'Eher nicht',
    danke: 'Super, du bist vorgemerkt!',
    danke2: 'Sobald genug Leute dabei sind, planen wir die ersten Stunden und melden uns bei dir.',
    aendern: 'Angaben ändern',
    fehler: 'Hat gerade nicht geklappt. Bitte gleich nochmal.',
  },
  en: {
    marke: 'Coming soon: group classes',
    titel: 'Speak Spanish in a group',
    unter: 'Live with Yulibeth · 4–8 people · 60 min a week',
    intro: '“¡Hola! I’m Yulibeth. With me you’ll speak from the very first minute – mistakes welcome.”',
    frage: 'When would suit you?',
    zeiten: ['Mornings', 'Evenings', 'Weekends'],
    ja: 'Yes, I’m interested',
    nein: 'Not really',
    danke: 'Great, you’re on the list!',
    danke2: 'As soon as enough people join, we’ll plan the first classes and get in touch.',
    aendern: 'Change details',
    fehler: 'That didn’t work. Please try again.',
  },
}
const ZEIT_IDS = ['vormittags', 'abends', 'wochenende']
const MERKER = 'gruppe-interesse-'
const FOTO = '/tutoren/yulibeth.jpg'

const lies = (id) => { try { return localStorage.getItem(MERKER + id) === '1' } catch { return false } }
const merke = (id) => { try { localStorage.setItem(MERKER + id, '1') } catch { /* dann fragt nächstes Mal der Server */ } }

export default function GruppenInteresse({ nutzerId }) {
  useTexte()
  const T = TEXTE[sprache() === 'en' ? 'en' : 'de']
  const [offen, setOffen] = useState(false)
  const [wahl, setWahl] = useState([false, true, false])
  const [zugesagt, setZugesagt] = useState(false)
  const [laedt, setLaedt] = useState(false)
  const [fehler, setFehler] = useState(false)

  useEffect(() => {
    if (lies(nutzerId)) return
    let da = true
    gruppeOffen().then((o) => { if (da) setOffen(o) })
    return () => { da = false }
  }, [nutzerId])

  async function antworten(ja) {
    setLaedt(true)
    setFehler(false)
    try {
      await sendeGruppe(ja, ZEIT_IDS.filter((_, i) => wahl[i]))
      merke(nutzerId)
      if (ja) setZugesagt(true)
      else setOffen(false)
    } catch {
      setFehler(true)
    } finally {
      setLaedt(false)
    }
  }

  if (!offen) return null

  return (
    <section className="gi">
      <div className="gi-buehne" aria-hidden="true">
        <span className="gi-blase gi-b1">¡Hola!</span>
        <span className="gi-blase gi-b2">¿Qué tal?</span>
        <div className="gi-foto"><img src={FOTO} alt="" /></div>
        <Sockel />
      </div>

      <div className="gi-innen">
        <span className="gi-marke">{T.marke}</span>
        <h2 className="gi-titel">{T.titel}</h2>
        <p className="gi-unter">{T.unter}</p>

        {!zugesagt ? (
          <>
            <p className="gi-intro">{T.intro}</p>
            <p className="gi-frage">{T.frage}</p>
            <div className="gi-optionen">
              {T.zeiten.map((x, i) => (
                <button key={x} type="button" className={'gi-opt' + (wahl[i] ? ' an' : '')} aria-pressed={wahl[i]}
                  onClick={() => setWahl(wahl.map((w, j) => (j === i ? !w : w)))}>
                  {x}
                </button>
              ))}
            </div>
            <button type="button" className="gi-los" disabled={laedt || !wahl.some(Boolean)} onClick={() => antworten(true)}>
              {laedt ? '…' : T.ja}
            </button>
            {fehler && <p className="error">{T.fehler}</p>}
            <button type="button" className="gi-nein" disabled={laedt} onClick={() => antworten(false)}>{T.nein}</button>
          </>
        ) : (
          <>
            <div className="gi-danke">
              <span className="gi-haken">✓</span>
              <div><b>{T.danke}</b><span>{T.danke2}</span></div>
            </div>
            <button type="button" className="gi-nein" onClick={() => setZugesagt(false)}>{T.aendern}</button>
          </>
        )}
      </div>
    </section>
  )
}
