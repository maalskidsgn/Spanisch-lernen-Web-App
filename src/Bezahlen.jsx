/**
 * Die Kassenseite – eine eigene Seite auf habloo.de.
 *
 * Vorher wurde der Nutzer auf checkout.stripe.com weitergeleitet:
 * fremde Adresse in der Leiste, fremdes Design, Habloo nur als
 * kleines Logo. Jetzt liegt die Kasse unter habloo.de/kasse und
 * sieht aus wie der Rest der App.
 *
 * Aufbau wie bei jeder Kasse: links steht, was man kauft und was es
 * kostet, rechts bezahlt man. Auf dem Handy untereinander.
 *
 * Wie das geht, ohne dass wir Kartendaten anfassen: Stripe liefert
 * die Eingabefelder in einem abgeschirmten Rahmen (iframe) zu. Die
 * Kartennummer wandert von dort direkt zu Stripe – unser Server
 * bekommt sie nie zu sehen. Nur das Aussehen dieser Felder geben
 * wir vor, über das `appearance`-Objekt unten.
 */

import { GRATIS_MODULE_ZAHL, MODULE_ZAHL } from './gratisModule.js'
import { useRef, useEffect, useState } from 'react'
import { loadStripe } from '@stripe/stripe-js'
import {
  CheckoutElementsProvider,
  PaymentElement,
  useCheckoutElements,
} from '@stripe/react-stripe-js/checkout'
import { API_URL } from './api.js'
import { db, supabaseBereit } from './supabase.js'
import Logo from './Logo.jsx'
import { gemerkterPartnerCode } from './partnerCode.js'
import { useTexte, gebiet, sprache } from './sprache.js'
import BILDER from './kassenBilder.js'
import { AngebotsLeiste, angebotBleibtText } from './Angebot.jsx'

// ---------------------------------------------------------------
//  Habloo-Aussehen für die Stripe-Felder
// ---------------------------------------------------------------
//
// Dieselben Werte wie in App.css – nur müssen sie hier als feste
// Zeichenketten stehen: Das Formular läuft in einem eigenen Rahmen
// und kommt an unsere CSS-Variablen nicht heran.
const AUSSEHEN = {
  theme: 'flat',
  variables: {
    colorPrimary: '#ff6c00',      // Sol – Habloos Orange
    colorBackground: '#ffffff',
    colorText: '#000041',         // Navy
    colorDanger: '#ff4b4b',
    colorTextSecondary: '#756a5c',
    colorTextPlaceholder: '#a79b8c',
    fontFamily: "'Nunito', 'Segoe UI', 'Helvetica Neue', Arial, sans-serif",
    fontSizeBase: '15px',
    borderRadius: '14px',
    spacingUnit: '4px',
  },
  rules: {
    '.Input': {
      border: '1px solid #eee8e0',
      boxShadow: 'none',
      padding: '12px 14px',
      backgroundColor: '#ffffff',
    },
    '.Input:focus': {
      border: '1px solid #ff6c00',
      boxShadow: '0 0 0 3px rgba(255, 108, 0, .12)',
      outline: 'none',
    },
    '.Input--invalid': { border: '1px solid #ff4b4b', boxShadow: 'none' },
    '.Label': {
      fontWeight: '700',
      fontSize: '13px',
      color: '#756a5c',
      marginBottom: '6px',
    },
    '.Tab': {
      border: '1px solid #eee8e0',
      boxShadow: 'none',
      backgroundColor: '#ffffff',
    },
    '.Tab:hover': { border: '1px solid #ff6c00', color: '#ff6c00' },
    '.Tab--selected': {
      border: '1px solid #ff6c00',
      backgroundColor: '#fff3e8',
      color: '#ff6c00',
      boxShadow: 'none',
    },
    '.Error': { fontSize: '13px', fontWeight: '600' },
  },
}

// Was Premium kann – dieselbe Liste wie in den Einstellungen.
// Nur die Schlüssel, nicht die Texte: t() auf Modulebene würde die
// Sprache einfrieren, die beim Laden gerade eingestellt war.
// Seit 09.11.2026 (Entwurf A): Vorteile mit den echten Gratis-Grenzen
// aus limits.js / premium.js daneben.
export const KASSEN_TEXTE = {
  de: {
    marke: 'Habloo Premium',
    titel1: 'Spanisch lernen',
    titel2: 'ohne Grenzen',
    lead: 'Alles freigeschaltet – sofort nach der Zahlung.',
    freiTitel: 'Das schaltest du frei',
    obergrenzen: 'Monatliche Obergrenzen (faire Nutzung)',
    sofort: 'sofort aktiv',
    gratis: 'Gratis',
    probeTitel: (t) => `${t} Tage gratis testen`,
    probeKnopf: (t) => `${t} Tage gratis testen, danach zahlungspflichtig`,
    probeDanach: (t, p, z) => `Heute 0 €. Ab Tag ${t + 1} ${p} ${z}. Kündigst du vorher, zahlst du nichts.`,
    jaehrlich: ' · jährlich',
    monatlich: ' · monatlich',
    vorteile: [
      ['lektion', 'Alle Lektionen', 'alles offen', `${GRATIS_MODULE_ZAHL} von ${MODULE_ZAHL} Modulen`],
      ['mikro', 'Sprach-Trainer', '120 Min. / Monat', '10 Min.'],
      ['karten', 'Vokabeltrainer', 'unbegrenzt', '200 Wörter · 30 Sätze · 5 Texte'],
      ['zauber', 'KI‑Wortlisten', '300 / Monat', '5 / Monat'],
      ['buch', 'Sätze & Texte', 'teilen sich die 300', 'teilen sich die 5'],
      ['buch', 'Alle E‑Books + eigene', 'bis 50 neue / Monat', '6 der Bibliothek'],
      ['video', 'Eigene YouTube‑Videos', '100 / Monat', 'nur Mediathek'],
    ],
  },
  en: {
    marke: 'Habloo Premium',
    titel1: 'Learn Spanish',
    titel2: 'without limits',
    lead: 'Everything unlocked – right after payment.',
    freiTitel: 'What you unlock',
    obergrenzen: 'Monthly limits (fair use)',
    sofort: 'instantly',
    gratis: 'Free',
    probeTitel: (t) => `${t}-day free trial`,
    probeKnopf: (t) => `Start ${t}-day free trial – then paid`,
    probeDanach: (t, p, z) => `€0 today. From day ${t + 1}: ${p} ${z}. Cancel before and you pay nothing.`,
    jaehrlich: ' · yearly',
    monatlich: ' · monthly',
    vorteile: [
      ['lektion', 'All lessons', 'all unlocked', `${GRATIS_MODULE_ZAHL} of ${MODULE_ZAHL} modules`],
      ['mikro', 'Speaking trainer', '120 min / month', '10 min'],
      ['karten', 'Vocabulary trainer', 'unlimited', '200 words · 30 sentences · 5 texts'],
      ['zauber', 'AI word lists', '300 / month', '5 / month'],
      ['buch', 'Sentences & texts', 'share the 300', 'share the 5'],
      ['buch', 'All e‑books + your own', 'up to 50 new / month', '6 library books'],
      ['video', 'Your own YouTube videos', '100 / month', 'library only'],
    ],
  },
}

// Stripe.js wird einmal geladen und dann wiederverwendet. Der
// Schlüssel kommt vom Server (/api/bezahlung/status), damit
// derselbe Build für Test- und Echtbetrieb passt.
let stripeLader = null
function stripeHolen(schluessel) {
  if (!stripeLader) {
    stripeLader = loadStripe(schluessel, {
      // Stripes "Testing Assistant" abschalten: ein schwarzes
      // Entwickler-Fenster unten rechts, das Stripe von sich aus
      // einblendet, solange der Testmodus läuft. Es erscheint nicht
      // nur bei uns, sondern bei JEDEM Besucher der Kasse – und
      // verdeckt dort die halbe Zahlungsspalte.
      developerTools: { assistant: { enabled: false } },
    })
  }
  return stripeLader
}

/**
 * Die Kassenseite.
 *
 * @param {Function} onFertig    – nach erfolgreicher Zahlung
 * @param {Function} onAbbrechen – zurück in die App
 */
export default function Bezahlen({ onFertig, onAbbrechen, angebot = null }) {
  const t = useTexte()
  const KT = KASSEN_TEXTE[sprache() === 'en' ? 'en' : 'de']
  const [clientSecret, setClientSecret] = useState(null)
  const [probeTage, setProbeTage] = useState(0) // Testphase (30.12.2026), nur Web-Abo, nur beim ersten Abo
  const [stripe, setStripe] = useState(null)
  const [preise, setPreise] = useState(null) // { monat, jahr, lifetime }
  const [tarif, setTarif] = useState('jahr')
  const [fehler, setFehler] = useState('')

  useEffect(() => {
    let abgebrochen = false

    async function vorbereiten() {
      setClientSecret(null)
      setFehler('')
      try {
        if (!supabaseBereit) throw new Error(t('bz9.bitteZuerstAnmelden'))
        const { data } = await db.auth.getSession()
        const token = data?.session?.access_token
        if (!token) throw new Error(t('bz9.bitteZuerstAnmelden'))

        // Preis, Schlüssel und Bezahlvorgang parallel holen –
        // nacheinander dauerte es dreimal so lang.
        const [status, start] = await Promise.all([
          fetch(API_URL + '/api/bezahlung/status').then((r) => r.json()),
          fetch(API_URL + '/api/bezahlung/start', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + token },
            body: JSON.stringify({ herkunft: window.location.origin, art: 'elements', tarif }),
          }).then((r) => r.json()),
        ])

        if (abgebrochen) return
        if (start.error) throw new Error(start.error)
        if (!status.schluessel) {
          throw new Error(
            t('bzm.aufDemServer')
          )
        }
        if (!start.clientSecret) throw new Error(t('bzm.derBezahlvorgangKam'))

        const s = await stripeHolen(status.schluessel)
        if (abgebrochen) return
        setPreise(status.preise ?? (status.preis ? { monat: status.preis } : null))
        setStripe(s)
        setProbeTage(start.probeTage || 0)
        setClientSecret(start.clientSecret)
      } catch (f) {
        if (!abgebrochen) setFehler(f.message)
      }
    }

    vorbereiten()
    return () => {
      abgebrochen = true
    }
  }, [tarif]) // anderer Tarif = neuer Bezahlvorgang

  const geld = (p) =>
    // Ganze Beträge ohne „,00“ (149 € statt 149,00 €, 16.11.2026)
    p ? p.betrag.toLocaleString(gebiet(), { style: 'currency', currency: p.waehrung, minimumFractionDigits: Number.isInteger(p.betrag) ? 0 : 2 }) : null
  const preis = preise?.[tarif] ?? null
  // Läuft ein Angebot (aktionen.js)? Dann gilt je Tarif der Angebotspreis – der Server
  // rechnet ihn beim Bezahlen selbst ein, hier steht er nur zur Anzeige.
  const ap = (id) => (preise?.[id] && angebot?.preise?.[id]?.neu < preise[id].betrag ? angebot.preise[id] : null)
  const imAngebot = Boolean(preise && ['monat', 'jahr', 'lifetime'].some((id) => ap(id)))
  const preisText = geld(ap(tarif) ? { ...preis, betrag: ap(tarif).neu } : preis)
  const altText = ap(tarif) ? geld(preis) : ''
  const zeitraum = { monat: t('bz9.proMonat'), jahr: t('bz9.proJahr'), lifetime: t('bz9.einmalig') }[tarif]
  const abrechnung = {
    monat: t('bz9.monatlichJederzeitKuendbar'),
    jahr: t('bz9.jaehrlichJederzeitKuendbar'),
    lifetime: t('bzm.einmalZahlenFuer'),
  }[tarif]
  // Ersparnis des Jahrestarifs gegenueber 12 Monaten
  const ersparnis =
    preise?.monat && preise?.jahr
      ? Math.round((1 - preise.jahr.betrag / (preise.monat.betrag * 12)) * 100)
      : null
  const TARIF_KARTEN = [
    { id: 'monat', name: t('bz.monatlich'), unter: t('bz9.proMonat') },
    {
      id: 'jahr',
      name: t('bz.jaehrlich'),
      unter: preise?.jahr ? t('bzc.proMonatEtwa', { w0: geld({ ...preise.jahr, betrag: (ap('jahr')?.neu ?? preise.jahr.betrag) / 12 }) }) : t('bz9.proJahr'),
      marke: ersparnis > 0 ? `−${ersparnis} %` : 'Beliebt',
    },
    {
      id: 'lifetime',
      name: t('bz9.lifetime'),
      unter: t('bz9.einmalig'),
      marke: t('bz9.fuerImmer'),
    },
  ].filter((k) => preise?.[k.id])

  return (
    <div className="kassen-seite">
      {/* Eigener Kopf statt der Tab-Leiste: Auf einer Kassenseite
          soll man bezahlen, nicht weiterklicken. */}
      <header className="kassen-kopf">
        <button className="btn-zurueck" onClick={onAbbrechen}>
          <span className="zurueck-pfeil" aria-hidden="true"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round"><path d="M15 18l-6-6 6-6"/></svg></span>{t('app.zurueck')}
        </button>
        <Logo />
        <span className="kassen-sicher" title={t('bz.verschluesselteVerbindung')}>
          <SchlossIcon /> Sichere Zahlung
        </span>
      </header>

      <div className="kassen-raster ka-raster">
        {/* ---------- Links: was man kauft ---------- */}
        <aside className="kassen-bestellung ka-a">
          {/* Entwurf A (09.11.2026): Pokal-Bühne + strahlende Premium-Schatzkammer */}
          <div className="ka-held">
            <div className="ka-held-text">
              <span className="ka-eyebrow">{KT.marke}</span>
              <h1 className="kassen-titel">{KT.titel1} <em>{KT.titel2}</em></h1>
              <p className="ka-lead">{KT.lead}</p>
            </div>
            <div className="ka-pokal" aria-hidden="true" dangerouslySetInnerHTML={{ __html: BILDER.pokal + BILDER.buehne }} />
          </div>

          <div className="ka-karte">
            {imAngebot && <AngebotsLeiste angebot={angebot} />}
            {TARIF_KARTEN.length > 1 && (
              <div className={'kassen-tarife' + (imAngebot ? ' ag-tarife' : '')} role="radiogroup" aria-label={t('bz.tarifWaehlen')}>
                {TARIF_KARTEN.map((k) => (
                  <button
                    key={k.id}
                    type="button"
                    role="radio"
                    aria-checked={tarif === k.id}
                    className={'kassen-tarif tarif-' + k.id + (tarif === k.id ? ' ist-aktiv' : '')}
                    onClick={() => setTarif(k.id)}
                  >
                    {ap(k.id)
                      ? <span className="kassen-tarif-marke ag-rabatt">−{angebot.rabatt} %</span>
                      : k.marke && <span className="kassen-tarif-marke">{k.marke}</span>}
                    <span className="kassen-tarif-name">{k.name}</span>
                    {ap(k.id) && <s className="ag-alt">{geld(preise[k.id])}</s>}
                    <b>{geld(ap(k.id) ? { ...preise[k.id], betrag: ap(k.id).neu } : preise[k.id])}</b>
                    <span className="kassen-tarif-unter">{k.unter}</span>
                  </button>
                ))}
              </div>
            )}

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
                    <span className="ka-funkel ka-f1" aria-hidden="true" dangerouslySetInnerHTML={{ __html: BILDER.funkel }} />
                    <span className="ka-funkel ka-f2" aria-hidden="true" dangerouslySetInnerHTML={{ __html: BILDER.funkel }} />
                    <span
                      className="ka-bild"
                      aria-hidden="true"
                      dangerouslySetInnerHTML={{ __html: '<span class="ka-halo"></span>' + BILDER.icons[icon] + (n % 2 ? BILDER.trommel2 : BILDER.trommel1) }}
                    />
                    <span className="ka-txt">
                      <b>{titel}</b>
                      <span className="ka-prem">{prem}</span>
                      <small>{KT.gratis}: {gratis}</small>
                    </span>
                  </li>
                ))}
              </ul>
            </div>

            {preisText && (
              <div className="kassen-summe">
                <div className="kassen-zeile">
                  <span>{t('bz.hablooPremium')}{tarif === 'jahr' ? KT.jaehrlich : tarif === 'monat' ? KT.monatlich : ''}</span>
                  <span>{preisText}</span>
                </div>
                <div className="kassen-zeile kassen-zeile-klein">
                  <span>{t('bz.abrechnung')}</span>
                  <span>{abrechnung}</span>
                </div>
                <div className="kassen-zeile kassen-gesamt">
                  <span>{t('bz.heuteFaellig')}</span>
                  <span>{probeTage > 0 && tarif !== 'lifetime' ? '0 €' : <>{altText && <s className="ag-alt ag-alt-summe">{altText}</s>}{preisText}</>}</span>
                </div>
                {probeTage > 0 && tarif !== 'lifetime' && (
                  <p className="kasse-probe"><b>{KT.probeTitel(probeTage)}</b> {KT.probeDanach(probeTage, preisText, zeitraum)}</p>
                )}
                {altText && tarif !== 'lifetime' && <p className="ag-bleibt">{angebotBleibtText()}</p>}
              </div>
            )}
          </div>
        </aside>

        {/* ---------- Rechts: bezahlen ---------- */}
        <section className="kassen-zahlung">
          {fehler ? (
            <>
              <p className="error">{fehler}</p>
              <button className="btn-plain" onClick={onAbbrechen}>{t('bz2.zurueckZurApp')}</button>
            </>
          ) : !clientSecret || !stripe ? (
            <div className="kasse-laedt">
              <span className="kasse-spinner" aria-hidden="true" />
              <p>{t('bz.bezahlungWirdVorbereitet')}</p>
            </div>
          ) : (
            <CheckoutElementsProvider
              stripe={stripe}
              options={{ clientSecret, elementsOptions: { appearance: AUSSEHEN } }}
            >
              <KassenFormular onFertig={onFertig} onAbbrechen={onAbbrechen} tarif={tarif} probeTage={tarif === 'lifetime' ? 0 : probeTage} />
            </CheckoutElementsProvider>
          )}
        </section>
      </div>

      <footer className="kassen-fuss">
        <p>
          {t('bzc.stripeHinweis')}{' '}
          {tarif === 'lifetime'
            ? t('bzm.einmaligeZahlungKein')
            : t('bz9.jederzeitKuendbarIn')}
        </p>
        <p className="kassen-grenzen"><a href={KT.obergrenzen.startsWith('Month') ? '/en/limits/' : '/obergrenzen/'} target="_blank" rel="noopener">{KT.obergrenzen}</a></p>
      </footer>
    </div>
  )
}

/** Das eigentliche Formular – braucht den Provider darüber. */
function KassenFormular({ onFertig, onAbbrechen, tarif, probeTage = 0 }) {
  const KT = KASSEN_TEXTE[sprache() === 'en' ? 'en' : 'de']
  const t = useTexte()
  const zustand = useCheckoutElements()
  const [laeuft, setLaeuft] = useState(false)
  const [fehler, setFehler] = useState('')
  const [codeEingabe, setCodeEingabe] = useState('')
  const [codeFehler, setCodeFehler] = useState('')
  const [codeLaeuft, setCodeLaeuft] = useState(false)
  const codeVersucht = useRef(false)

  // Kam jemand ueber einen Partner-Link, steht der Code schon bereit.
  useEffect(() => {
    if (zustand.type !== 'success' || codeVersucht.current) return
    codeVersucht.current = true
    const c = gemerkterPartnerCode()
    if (c) zustand.checkout.applyPromotionCode(c).catch(() => {})
  }, [zustand.type])

  if (zustand.type === 'loading') {
    return (
      <div className="kasse-laedt">
        <span className="kasse-spinner" aria-hidden="true" />
        <p>{t('bz.einenMoment')}</p>
      </div>
    )
  }

  if (zustand.type === 'error') {
    return <p className="error">{zustand.error.message}</p>
  }

  const kasse = zustand.checkout
  // Stripe liefert „149,00 €“ – ganze Beträge ohne „,00“ (16.11.2026)
  const summe = kasse.total?.total?.amount?.replace(/([.,])00(?!\d)/, '')

  const aktiverCode = kasse.discountAmounts?.[0]?.promotionCode

  async function codeEinloesen(wert) {
    const c = String(wert).trim()
    if (!c) return
    setCodeLaeuft(true)
    setCodeFehler('')
    const r = await kasse.applyPromotionCode(c)
    setCodeLaeuft(false)
    if (r.type === 'error') {
      setCodeFehler(t('bzc.codeFehler'))
      return
    }
    setCodeEingabe('')
  }

  async function bezahlen(e) {
    e.preventDefault()
    if (laeuft) return
    setLaeuft(true)
    setFehler('')

    const ergebnis = await kasse.confirm()
    // Bei Erfolg schickt Stripe den Browser zur return_url – wir
    // landen hier also nur, wenn etwas schiefging ODER wenn keine
    // Weiterleitung nötig war.
    if (ergebnis.type === 'error') {
      setFehler(ergebnis.error.message)
      setLaeuft(false)
      return
    }
    onFertig?.()
  }

  return (
    <form className="kasse-form" onSubmit={bezahlen}>
      <h2 className="kassen-abschnitt">{t('bz.zahlungsart')}</h2>
      <PaymentElement options={{ layout: 'accordion' }} />

      <div className="kasse-code">
        {aktiverCode ? (
          <p className="kasse-code-aktiv">
            {t('bzc.codeAktiv', { w0: aktiverCode })}
            <button type="button" className="btn-plain" onClick={() => kasse.removePromotionCode()}>{t('bzc.codeEntfernen')}</button>
          </p>
        ) : (
          <>
            <label htmlFor="kasse-code">{t('bzc.codeFrage')}</label>
            <div>
              <input id="kasse-code" value={codeEingabe} placeholder={t('bzc.codeFeld')} autoCapitalize="characters" onChange={(e) => setCodeEingabe(e.target.value)} />
              <button type="button" className="btn-plain" disabled={!codeEingabe.trim() || codeLaeuft} onClick={() => codeEinloesen(codeEingabe)}>{t('bzc.codeKnopf')}</button>
            </div>
          </>
        )}
        {codeFehler && <p className="error">{codeFehler}</p>}
      </div>

      {fehler && <p className="error kasse-fehler">{fehler}</p>}

      <button type="submit" className="btn kasse-los" disabled={!kasse.canConfirm || laeuft}>
        {laeuft ? (
          <>{t('bz.zahlungLaeuft')}<span className="studio-punkte" /></>
        ) : probeTage > 0 ? (
          KT.probeKnopf(probeTage)
        ) : summe ? (
          tarif === 'lifetime' ? t('bzc.summeEinmalig', { w0: summe }) : t('bzc.summeAbonnieren', { w0: summe })
        ) : (
          t('bz9.zahlungspflichtigAbonnieren')
        )}
      </button>

      <button type="button" className="btn-plain" onClick={onAbbrechen} disabled={laeuft}>
        Abbrechen
      </button>
    </form>
  )
}

function SchlossIcon() {
  return (
    <svg viewBox="0 0 24 24" width="13" height="13" aria-hidden="true">
      <path
        d="M6 10V7a6 6 0 0 1 12 0v3"
        fill="none"
        stroke="currentColor"
        strokeWidth="2.2"
        strokeLinecap="round"
      />
      <rect x="4" y="10" width="16" height="11" rx="2.5" fill="currentColor" />
    </svg>
  )
}
