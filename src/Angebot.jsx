// Angebote (01.12.2026, von Manuel abgesegnet): ein Pop-up und Streichpreise
// in der Kasse. Gesteuert wird alles vom Server (/api/app/angebot, siehe
// server/aktionen.js) – Titel, Rabatt, Enddatum, an/aus –, damit ein Angebot
// ohne App-Update starten und enden kann. Wann das Pop-up kommt: aktionen.js.
// Nur ansehen: ?angebot=50 | ?angebot=30 – Beispiel-Kasse dazu: &kasse
import { useEffect, useState } from 'react'
import { KASSEN_TEXTE } from './Bezahlen.jsx'
import BILDER from './kassenBilder.js'
import Logo from './Logo.jsx'
import { sprache } from './sprache.js'

const TX = {
  de: {
    endet: 'Endet in', tage: 'Tage', std: 'Std', min: 'Min', sek: 'Sek',
    ansehen: 'Angebot ansehen', spaeter: 'Später', zu: 'Schließen',
    proJahr: 'pro Jahr', proMonat: 'pro Monat', einmalig: 'einmalig',
    bleibt: 'Der Preis bleibt, solange dein Abo läuft.',
    monat: 'Monatlich', jahr: 'Jährlich', lifetime: 'Lifetime', fuerImmer: 'Für immer',
    holen: 'Jetzt Premium holen', zurueck: 'Zurück', statt: 'statt',
  },
  en: {
    endet: 'Ends in', tage: 'days', std: 'hrs', min: 'min', sek: 'sec',
    ansehen: 'See the offer', spaeter: 'Later', zu: 'Close',
    proJahr: 'per year', proMonat: 'per month', einmalig: 'one-time',
    bleibt: 'The price stays for as long as you subscribe.',
    monat: 'Monthly', jahr: 'Yearly', lifetime: 'Lifetime', fuerImmer: 'Forever',
    holen: 'Get Premium now', zurueck: 'Back', statt: 'instead of',
  },
}

/** Beispiel-Angebote für die Vorschau – später kommen sie vom Server. */
export function beispielAngebot(rabatt = 50) {
  const neu = rabatt === 30
    ? { monat: '6,99 €', jahr: '62,99 €', lifetime: '104,99 €' }
    : { monat: '4,99 €', jahr: '44,99 €', lifetime: '74,99 €' }
  return {
    rabatt,
    name: { de: 'Nikolaus-Angebot', en: 'Winter offer' },
    titel: rabatt === 30
      ? { de: 'Premium 30 % günstiger', en: 'Premium 30% off' }
      : { de: 'Premium zum halben Preis', en: 'Premium at half price' },
    bis: Date.now() + (2 * 24 + 14) * 3600e3 + 32 * 60e3 + 10e3,
    preise: {
      monat: { alt: '9,99 €', neu: neu.monat },
      jahr: { alt: '89,99 €', neu: neu.jahr },
      lifetime: { alt: '149,00 €', neu: neu.lifetime },
    },
  }
}

/** Preis als Text: Der Server liefert Zahlen (Stripe), der Store fertige Texte. */
export function preisText(betrag, waehrung = 'EUR') {
  if (typeof betrag !== 'number') return betrag ?? ''
  return new Intl.NumberFormat(sprache() === 'en' ? 'en-GB' : 'de-DE', { style: 'currency', currency: waehrung }).format(betrag)
}

function useRest(bis) {
  const [jetzt, setJetzt] = useState(() => Date.now())
  useEffect(() => { const u = setInterval(() => setJetzt(Date.now()), 1000); return () => clearInterval(u) }, [])
  const s = Math.max(0, Math.floor((bis - jetzt) / 1000))
  return { tage: Math.floor(s / 86400), std: Math.floor(s / 3600) % 24, min: Math.floor(s / 60) % 60, sek: s % 60 }
}

function Uhr({ bis, tx, klein }) {
  const r = useRest(bis)
  const teile = [[r.tage, tx.tage], [r.std, tx.std], [r.min, tx.min], [r.sek, tx.sek]]
  return (
    <div className={'ag-uhr' + (klein ? ' klein' : '')} aria-label={tx.endet}>
      {teile.map(([zahl, wort]) => (
        <span key={wort}><b>{String(zahl).padStart(2, '0')}</b><small>{wort}</small></span>
      ))}
    </div>
  )
}

/**
 * Das Pop-up: liegt über der App, ein Blick genügt.
 * @param {() => void} props.onKasse   – zur Kasse mit Angebotspreisen
 * @param {() => void} props.onSpaeter – schließen, später noch einmal zeigen
 */
export function AngebotsPopup({ angebot, onKasse, onSpaeter }) {
  const sp = sprache() === 'en' ? 'en' : 'de'
  const tx = TX[sp]
  const p = angebot.preise?.jahr ?? angebot.preise?.monat ?? null
  const zeitraum = angebot.preise?.jahr ? tx.proJahr : tx.proMonat
  return (
    <div className="ag" role="dialog" aria-modal="true" aria-label={angebot.titel[sp]}>
      <div className="ag-karte">
        <button className="ag-zu" onClick={onSpaeter} aria-label={tx.zu}>
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round"><path d="M6 6l12 12M18 6L6 18" /></svg>
        </button>
        <div className="ag-buehne">
          <div className="ka-pokal ag-pokal" aria-hidden="true" dangerouslySetInnerHTML={{ __html: BILDER.pokal + BILDER.buehne }} />
          <span className="ag-siegel"><b>−{angebot.rabatt} %</b></span>
        </div>
        <span className="ag-marke">{angebot.name[sp]}</span>
        <h2>{angebot.titel[sp]}</h2>
        {p && (
          <p className="ag-preis">
            <s>{preisText(p.alt, p.waehrung)}</s>
            <b>{preisText(p.neu, p.waehrung)}</b>
            <small>{zeitraum}</small>
          </p>
        )}
        {angebot.bis && (
          <div className="ag-frist">
            <span>{tx.endet}</span>
            <Uhr bis={angebot.bis} tx={tx} />
          </div>
        )}
        <button className="pp-knopf ag-knopf" onClick={onKasse}>{tx.ansehen}</button>
        <button className="ag-spaeter" onClick={onSpaeter}>{tx.spaeter}</button>
      </div>
    </div>
  )
}

/** Die Leiste über den Tarifen in beiden Kassen: Name, Rabatt, Countdown. */
export function AngebotsLeiste({ angebot }) {
  const sp = sprache() === 'en' ? 'en' : 'de'
  const tx = TX[sp]
  return (
    <div className="ag-leiste">
      <span className="ag-leiste-text"><b>{angebot.name[sp]}</b><small>−{angebot.rabatt} %{angebot.bis ? ` · ${tx.endet.toLowerCase()}` : ''}</small></span>
      {angebot.bis && <Uhr bis={angebot.bis} tx={tx} klein />}
    </div>
  )
}

/** Der Satz unter dem Kaufknopf: Der Angebotspreis bleibt. */
export function angebotBleibtText() {
  return TX[sprache() === 'en' ? 'en' : 'de'].bleibt
}

/**
 * Nur zum Ansehen (?angebot=50&kasse): die App-Kasse (wie KaufNativ) mit Angebotspreisen,
 * damit man sie ohne Store ansehen kann. Im echten Einbau bekommen
 * KaufNativ und Bezahlen dieselben Karten.
 */
export function AngebotsKasseVorschau({ angebot, onZurueck }) {
  const sp = sprache() === 'en' ? 'en' : 'de'
  const tx = TX[sp]
  const KT = KASSEN_TEXTE[sp]
  const [gewaehlt, setGewaehlt] = useState('jahr')
  const karten = [
    { id: 'monat', name: tx.monat, unter: tx.proMonat },
    { id: 'jahr', name: tx.jahr, unter: tx.proJahr },
    { id: 'lifetime', name: tx.lifetime, unter: tx.einmalig },
  ]
  return (
    <div className="kassen-seite">
      <header className="kassen-kopf">
        <button className="btn-zurueck" onClick={onZurueck}>
          <span className="zurueck-pfeil" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round"><path d="M15 18l-6-6 6-6" /></svg>
          </span>{tx.zurueck}</button>
        <Logo />
        <span className="kassen-sicher">über App Store</span>
      </header>
      <div className="kn kn-a">
        <div className="ka-held">
          <div className="ka-held-text">
            <span className="ka-eyebrow">{KT.marke}</span>
            <h1 className="kassen-titel">{KT.titel1} <em>{KT.titel2}</em></h1>
            <p className="ka-lead">{KT.lead}</p>
          </div>
          <div className="ka-pokal" aria-hidden="true" dangerouslySetInnerHTML={{ __html: BILDER.pokal + BILDER.buehne }} />
        </div>

        <div className="ka-karte">
          <AngebotsLeiste angebot={angebot} />
          <div className="kassen-tarife ag-tarife" role="radiogroup">
            {karten.map((k) => (
              <button key={k.id} type="button" role="radio" aria-checked={gewaehlt === k.id}
                className={'kassen-tarif tarif-' + k.id + (gewaehlt === k.id ? ' ist-aktiv' : '')}
                onClick={() => setGewaehlt(k.id)}>
                <span className="kassen-tarif-marke ag-rabatt">−{angebot.rabatt} %</span>
                <span className="kassen-tarif-name">{k.name}</span>
                <s className="ag-alt">{angebot.preise[k.id].alt}</s>
                <b>{angebot.preise[k.id].neu}</b>
                <span className="kassen-tarif-unter">{k.unter}</span>
              </button>
            ))}
          </div>

          <div className="ka-schatz">
            <span className="ka-strahlen" aria-hidden="true" />
            <div className="ka-schatz-kopf">
              <span aria-hidden="true" dangerouslySetInnerHTML={{ __html: BILDER.krone }} />
              <b>{KT.freiTitel}</b>
              <span className="ka-pill">{KT.sofort}</span>
            </div>
            <ul className="ka-inseln">
              {KT.vorteile.map(([icon, titel, prem, gratis], n) => (
                <li key={titel} className={'ka-insel' + (KT.vorteile.length === 5 && n > 2 ? ' ka-breit' : '')}>
                  <span className="ka-haken" aria-hidden="true" dangerouslySetInnerHTML={{ __html: BILDER.haken }} />
                  <span className="ka-bild" aria-hidden="true" dangerouslySetInnerHTML={{ __html: '<span class="ka-halo"></span>' + BILDER.icons[icon] + (n % 2 ? BILDER.trommel2 : BILDER.trommel1) }} />
                  <span className="ka-txt">
                    <b>{titel}</b>
                    <span className="ka-prem">{prem}</span>
                    <small>{KT.gratis}: {gratis}</small>
                  </span>
                </li>
              ))}
            </ul>
          </div>

          <button className="kn-kaufen" onClick={onZurueck}>{tx.holen}</button>
          {gewaehlt !== 'lifetime' && <p className="ag-bleibt">{tx.bleibt}</p>}
        </div>
      </div>
    </div>
  )
}
