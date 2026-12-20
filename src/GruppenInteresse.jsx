/**
 * Startseiten-Karte „Interesse an Gruppenunterricht“ (Entwurf C1, 20.12.2026).
 *
 * Yulibeth stellt sich vor, der Nutzer wählt Wunschzeiten und meldet
 * Interesse. Gespeichert wird in Listmonk (Tutoren-Liste, Attribute
 * gruppe_zeiten), damit Manuel bei genug Zusagen Termine planen kann.
 *
 * NOCH NICHT EINGEBUNDEN – in Home.jsx z. B. unter der Begrüßung:
 *   <GruppenInteresse nutzerEmail={nutzerEmail} />
 */
import { useState } from 'react'
import { Sockel } from './StartInseln.jsx'
import { API_URL } from './api.js'
import { sprache } from './sprache.js'

const TEXTE = {
  de: {
    marke: 'Bald: Gruppenunterricht',
    titel: 'Spanisch sprechen in der Gruppe',
    unter: 'Live per Video mit Yulibeth, 4–8 Leute auf deinem Niveau, 1× pro Woche 60 Min.',
    rolle: 'Deine Tutorin · Spanisch ist ihre Muttersprache',
    intro: '„¡Hola! Ich bin Yulibeth. In meiner Gruppe sprechen wir vom ersten Moment an Spanisch – über Alltag, Reisen und alles, was dich interessiert. Fehler sind ausdrücklich erlaubt, dafür bin ich da. ¡Nos vemos!“',
    tags: ['Konversation', 'Anfänger willkommen', 'Alltagsspanisch'],
    frage: 'Wann würde es dir passen?',
    zeiten: ['Vormittags', 'Abends', 'Wochenende'],
    ja: 'Ja, ich hätte Interesse',
    nein: 'Eher nicht',
    spaeter: 'Okay, vielleicht später 🙂',
    danke: 'Super, du bist vorgemerkt!',
    danke2: 'Sobald genug Leute dabei sind, planen wir die ersten Stunden und melden uns bei dir.',
    schritte: ['Interesse gemeldet', 'Wir planen Termine', 'Du bekommst eine Einladung'],
    aendern: 'Angaben ändern',
    fehler: 'Hat gerade nicht geklappt. Bitte gleich nochmal.',
  },
  en: {
    marke: 'Coming soon: group classes',
    titel: 'Speak Spanish in a group',
    unter: 'Live on video with Yulibeth, 4–8 people at your level, once a week for 60 min.',
    rolle: 'Your tutor · native Spanish speaker',
    intro: '“¡Hola! I’m Yulibeth. In my group we speak Spanish from the very first minute – about everyday life, travel and whatever you’re into. Mistakes are more than welcome, that’s what I’m here for. ¡Nos vemos!”',
    tags: ['Conversation', 'Beginners welcome', 'Everyday Spanish'],
    frage: 'When would suit you?',
    zeiten: ['Mornings', 'Evenings', 'Weekends'],
    ja: 'Yes, I’m interested',
    nein: 'Not really',
    spaeter: 'Okay, maybe later 🙂',
    danke: 'Great, you’re on the list!',
    danke2: 'As soon as enough people join, we’ll plan the first classes and get in touch.',
    schritte: ['Interest noted', 'We plan dates', 'You get an invitation'],
    aendern: 'Change details',
    fehler: 'That didn’t work. Please try again.',
  },
}
const SYMBOLE = ['🌅', '🌙', '🏖️']
const ZEIT_IDS = ['vormittags', 'abends', 'wochenende']
const MERKER = 'gruppe-interesse'
const FOTO = '/tutoren/yulibeth.jpg'

export default function GruppenInteresse({ nutzerEmail }) {
  const T = TEXTE[sprache() === 'en' ? 'en' : 'de']
  const gemerkt = (() => { try { return JSON.parse(localStorage.getItem(MERKER) || 'null') } catch { return null } })()
  const [wahl, setWahl] = useState(gemerkt?.zeiten ?? [false, true, false])
  const [zugesagt, setZugesagt] = useState(Boolean(gemerkt?.ja))
  const [nein, setNein] = useState(false)
  const [laedt, setLaedt] = useState(false)
  const [fehler, setFehler] = useState('')

  async function zusagen() {
    setLaedt(true)
    setFehler('')
    try {
      const r = await fetch(API_URL + '/api/gruppe/interesse', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email: nutzerEmail, zeiten: ZEIT_IDS.filter((_, i) => wahl[i]), sprache: sprache() }),
      })
      if (!r.ok) throw new Error()
      localStorage.setItem(MERKER, JSON.stringify({ ja: true, zeiten: wahl }))
      setZugesagt(true)
    } catch {
      setFehler(T.fehler)
    } finally {
      setLaedt(false)
    }
  }

  return (
    <section className="gi">
      <div className="gi-buehne" aria-hidden="true">
        <span className="gi-blase gi-b1">¡Hola!</span>
        <span className="gi-blase gi-b2">¿Qué tal?</span>
        <span className="gi-blase gi-b3">¡Vamos!</span>
        <div className="gi-foto"><img src={FOTO} alt="" /></div>
        <Sockel />
      </div>

      <div className="gi-innen">
        <span className="gi-marke">{T.marke}</span>
        <h2 className="gi-titel">{T.titel}</h2>
        <p className="gi-unter">{T.unter}</p>

        <div className="gi-intro">
          <div className="gi-intro-kopf">
            <img src={FOTO} alt="Yulibeth" />
            <div><b>Yulibeth M. 🇪🇸</b><span>{T.rolle}</span></div>
          </div>
          <p>{T.intro}</p>
          <div className="gi-tags">{T.tags.map((x) => <span key={x}>{x}</span>)}</div>
        </div>

        {!zugesagt ? (
          <>
            <p className="gi-frage">{T.frage}</p>
            <div className="gi-optionen">
              {T.zeiten.map((x, i) => (
                <button key={x} type="button" className={'gi-opt' + (wahl[i] ? ' an' : '')} aria-pressed={wahl[i]}
                  onClick={() => setWahl(wahl.map((w, j) => (j === i ? !w : w)))}>
                  <span aria-hidden="true">{SYMBOLE[i]}</span>{x}
                </button>
              ))}
            </div>
            <button type="button" className="gi-los" disabled={laedt || !wahl.some(Boolean)} onClick={zusagen}>
              {laedt ? '…' : T.ja}
            </button>
            {fehler && <p className="error">{fehler}</p>}
            <button type="button" className="gi-nein" onClick={() => setNein(true)}>{nein ? T.spaeter : T.nein}</button>
          </>
        ) : (
          <>
            <div className="gi-danke">
              <span className="gi-haken">✓</span>
              <div><b>{T.danke}</b><span>{T.danke2}</span></div>
            </div>
            <ol className="gi-schritte">
              {T.schritte.map((x, i) => (
                <li key={x} className={i === 0 ? 'an' : ''}><i>{i === 0 ? '✓' : i + 1}</i>{x}</li>
              ))}
            </ol>
            <button type="button" className="gi-nein" onClick={() => setZugesagt(false)}>{T.aendern}</button>
          </>
        )}
      </div>
    </section>
  )
}
