// Umfragen (01.12.2026, von Manuel abgesegnet): eine kurze Frage
// als Pop-up. Drei feste Fragearten für die Dauer – Sterne, Skala (z. B. 1–10)
// und Auswahl – dazu optional ein freies Textfeld. Die Fragen kommen vom
// Server (/api/app/umfrage, siehe server/aktionen.js), damit neue Umfragen
// ohne App-Update gehen; jedes Konto beantwortet eine Umfrage nur einmal.
// Ansehen: ?umfrage=1 (Sterne) | 2 (Skala) | 3 (Auswahl) | 4 (Text) | danke
import { useState } from 'react'
import { sprache } from './sprache.js'

const TX = {
  de: { kurz: 'Kurze Frage', von: (a, b) => `${a} von ${b}`, weiter: 'Weiter', senden: 'Absenden', nicht: 'Nicht jetzt', zu: 'Schließen', garNicht: 'gar nicht', sehr: 'sehr gut', mehrere: 'Mehrere möglich', platz: 'Schreib uns, was dir fehlt …', freiwillig: 'freiwillig', danke: 'Danke dir!', dankeSatz: 'Deine Antwort hilft uns, die App besser zu machen.', fertig: 'Weiter lernen' },
  en: { kurz: 'Quick question', von: (a, b) => `${a} of ${b}`, weiter: 'Next', senden: 'Send', nicht: 'Not now', zu: 'Close', garNicht: 'not at all', sehr: 'love them', mehrere: 'Pick as many as you like', platz: 'Tell us what is missing …', freiwillig: 'optional', danke: 'Thank you!', dankeSatz: 'Your answer helps us make the app better.', fertig: 'Keep learning' },
}

/** Beispiel für die Vorschau – später vom Server. */
export const BEISPIEL_UMFRAGE = {
  id: 'toene-2026-12',
  xp: 20,
  fragen: [
    { art: 'sterne', frage: { de: 'Wie gefallen dir die Töne in der App?', en: 'How do you like the sounds in the app?' } },
    { art: 'skala', von: 1, bis: 10, frage: { de: 'Wie wahrscheinlich empfiehlst du die App weiter?', en: 'How likely are you to recommend the app?' },
      enden: { de: ['unwahrscheinlich', 'sehr wahrscheinlich'], en: ['not likely', 'very likely'] } },
    { art: 'auswahl', frage: { de: 'Was sollen wir als Nächstes besser machen?', en: 'What should we improve next?' },
      optionen: { de: ['Lektionen', 'Vokabeltrainer', 'Sprach-Trainer', 'Mediathek', 'Spiele', 'Etwas anderes'], en: ['Lessons', 'Vocabulary trainer', 'Speaking trainer', 'Media library', 'Games', 'Something else'] } },
    { art: 'text', frage: { de: 'Möchtest du uns noch etwas sagen?', en: 'Anything else you want to tell us?' } },
  ],
}

function Stern({ voll }) {
  return (
    <svg viewBox="0 0 24 24" width="38" height="38" aria-hidden="true">
      <path d="M12 2.8l2.75 5.8 6.25.85-4.55 4.4 1.1 6.3L12 17.1l-5.55 3.05 1.1-6.3L3 9.45l6.25-.85L12 2.8z"
        fill={voll ? 'currentColor' : 'none'} stroke="currentColor" strokeWidth="1.8" strokeLinejoin="round" />
    </svg>
  )
}

/**
 * @param {(antworten: object) => void} props.onSenden – letzte Frage abgeschickt (vor dem Danke)
 * @param {(antworten: object|null) => void} props.onFertig – Fenster zu; null = „Nicht jetzt“
 * @param {number|'danke'} props.start – nur für die Vorschau: mit welcher Frage beginnen
 */
export default function UmfragePopup({ umfrage = BEISPIEL_UMFRAGE, onSenden, onFertig, start = 0 }) {
  const sp = sprache() === 'en' ? 'en' : 'de'
  const tx = TX[sp]
  const [nr, setNr] = useState(start === 'danke' ? umfrage.fragen.length : start)
  // In der Vorschau (start > 0) sind die Fragen davor schon beantwortet
  const [antworten, setAntworten] = useState(() => {
    const a = {}
    if (start === 0) return a
    umfrage.fragen.forEach((q, i) => { a[i] = q.art === 'sterne' ? 4 : q.art === 'skala' ? 8 : q.art === 'auswahl' ? [q.optionen[sp][0]] : '' })
    return a
  })
  const fertig = nr >= umfrage.fragen.length
  const f = umfrage.fragen[nr]
  const wert = antworten[nr]
  const setze = (v) => setAntworten((a) => ({ ...a, [nr]: v }))
  const letzte = nr === umfrage.fragen.length - 1
  const darfWeiter = f?.art === 'text' || (f?.art === 'skala' ? wert != null && wert !== '' : Array.isArray(wert) ? wert.length > 0 : Boolean(wert))

  return (
    <div className="ag um" role="dialog" aria-modal="true" aria-label={tx.kurz}>
      <div className="ag-karte um-karte">
        <button className="ag-zu" onClick={() => onFertig(fertig ? antworten : null)} aria-label={tx.zu}>
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round"><path d="M6 6l12 12M18 6L6 18" /></svg>
        </button>

        {fertig ? (
          <>
            <span className="um-haken" aria-hidden="true">
              <svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="#fff" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5" /></svg>
            </span>
            <h2>{tx.danke}</h2>
            <p className="um-satz">{tx.dankeSatz}</p>
            {umfrage.xp > 0 && <span className="um-xp">+{umfrage.xp} XP</span>}
            <button className="um-weiter" onClick={() => onFertig(antworten)}>{tx.fertig}</button>
          </>
        ) : (
          <>
            <span className="ag-marke">{tx.kurz} · {tx.von(nr + 1, umfrage.fragen.length)}</span>
            <div className="um-striche" aria-hidden="true">{umfrage.fragen.map((_, i) => <span key={i} className={i <= nr ? 'an' : ''} />)}</div>
            <h2>{f.frage[sp] ?? f.frage.de}</h2>

            {f.art === 'sterne' && (
              <>
                <div className="um-sterne" role="radiogroup">
                  {[1, 2, 3, 4, 5].map((n) => (
                    <button key={n} type="button" role="radio" aria-checked={wert === n} aria-label={String(n)}
                      className={(wert ?? 0) >= n ? 'an' : ''} onClick={() => setze(n)}><Stern voll={(wert ?? 0) >= n} /></button>
                  ))}
                </div>
                <div className="um-skala"><span>{tx.garNicht}</span><span>{tx.sehr}</span></div>
              </>
            )}

            {f.art === 'skala' && (() => {
              const von = f.von ?? 1, bis = f.bis ?? 10
              const zahlen = Array.from({ length: bis - von + 1 }, (_, i) => von + i)
              return (
                <>
                  <div className="um-zahlen" role="radiogroup" style={{ gridTemplateColumns: `repeat(${zahlen.length}, 1fr)` }}>
                    {zahlen.map((n) => (
                      <button key={n} type="button" role="radio" aria-checked={wert === n} className={wert === n ? 'an' : ''} onClick={() => setze(n)}>{n}</button>
                    ))}
                  </div>
                  <div className="um-skala breit"><span>{(f.enden?.[sp] ?? f.enden?.de ?? [])[0]}</span><span>{(f.enden?.[sp] ?? f.enden?.de ?? [])[1]}</span></div>
                </>
              )
            })()}

            {f.art === 'auswahl' && (
              <>
                <p className="um-hinweis">{tx.mehrere}</p>
                <div className="um-chips">
                  {(f.optionen[sp] ?? f.optionen.de).map((o) => {
                    const an = (wert ?? []).includes(o)
                    return <button key={o} type="button" className={an ? 'an' : ''} aria-pressed={an}
                      onClick={() => setze(an ? wert.filter((x) => x !== o) : [...(wert ?? []), o])}>{o}</button>
                  })}
                </div>
              </>
            )}

            {f.art === 'text' && (
              <>
                <p className="um-hinweis">{tx.freiwillig}</p>
                <textarea className="um-text" rows={4} maxLength={600} placeholder={tx.platz} value={wert ?? ''} onChange={(e) => setze(e.target.value)} />
              </>
            )}

            <button className="um-weiter" disabled={!darfWeiter} onClick={() => { if (letzte) onSenden?.(antworten); setNr(nr + 1) }}>{letzte ? tx.senden : tx.weiter}</button>
            <button className="ag-spaeter" onClick={() => onFertig(null)}>{tx.nicht}</button>
          </>
        )}
      </div>
    </div>
  )
}
