// Stripe-Anbindung: Bezahlvorgang starten und Zahlungen verbuchen.
//
// Der Ablauf in drei Schritten:
//
//   1. Die App fragt "/api/bezahlung/start" – wir legen bei Stripe
//      einen Bezahlvorgang an und schicken die Adresse zurück.
//   2. Der Nutzer bezahlt auf einer Seite von Stripe. Wir sehen
//      seine Kartendaten nie.
//   3. Stripe meldet sich bei "/api/bezahlung/melden" und sagt, was
//      passiert ist. ERST DANN tragen wir die Berechtigung ein.
//
// Wichtig ist Schritt 3: Wir glauben niemals dem Browser, dass
// bezahlt wurde. Nur Stripe darf das sagen – und wir prüfen per
// Signatur, dass die Meldung wirklich von Stripe stammt.

import { erfasseRechnung } from './partner.js'
import { meldeNeuesAbo } from './aboMeldung.js'
import Stripe from 'stripe'
import { createClient } from '@supabase/supabase-js'

// Welche App das hier ist. Stripe schickt jedes Ereignis an ALLE
// passenden Webhook-Endpunkte – teilen sich mehrere Apps ein
// Stripe-Konto, bekaeme Habloo auch Davaigos Abos gemeldet und
// wuerde an einer unbekannten Nutzer-Kennung scheitern.
const APP_KENNUNG = process.env.APP_KENNUNG || 'habloo'

let stripe = null

// Die drei Tarife. Die Preise stehen in Stripe und tragen feste
// Kennungen (lookup_key) – so findet der Server sie ohne weitere
// Umgebungsvariablen, und ein neuer Preis braucht keinen Deploy:
// in Stripe anlegen, Kennung uebertragen, fertig.
export const TARIFE = ['monat', 'jahr', 'lifetime']

// 7 Tage gratis testen (30.12.2026, Manuel: Premium enger + Testphase).
// Nur Monats-/Jahresabo im Web, nur wer noch nie ein Abo hatte (Geschenke
// zählen nicht). Stripe nimmt die Zahlungsart sofort auf und bucht am Tag 8.
export const PROBE_TAGE = 7
export async function darfTesten(nutzerId) {
  if (!nutzerId) return false
  try {
    const { data } = await datenbank().from('abos').select('quelle').eq('nutzer_id', nutzerId)
    return !(data || []).some((z) => z.quelle && z.quelle !== 'geschenk')
  } catch {
    return false // im Zweifel ohne Testphase
  }
}
const KENNUNG = (tarif) => `${APP_KENNUNG}_${tarif}`
// Angebotspreise (01.12.2026): eigene, feste Preise in Stripe – dieselben Stufen wie im
// App Store und bei Google. Wer im Angebot kauft, behält den Preis, solange das Abo läuft.
export const RABATTE = [30, 50]
const ANGEBOT_CENT = { monat: { 30: 699, 50: 499 }, jahr: { 30: 6299, 50: 4499 }, lifetime: { 30: 10499, 50: 7499 } }
const KENNUNG_ANGEBOT = (tarif, rabatt) => `${APP_KENNUNG}_${tarif}_${rabatt}`

let preisSpeicher = { zeit: 0, preise: null }
async function preisIds() {
  if (preisSpeicher.preise && Date.now() - preisSpeicher.zeit < 10 * 60 * 1000) {
    return preisSpeicher.preise
  }
  const liste = await client().prices.list({
    // 3 Normalpreise + 6 Angebotspreise – Stripe erlaubt hier höchstens 10 Kennungen
    lookup_keys: [...TARIFE.map(KENNUNG), ...TARIFE.flatMap((t) => RABATTE.map((r) => KENNUNG_ANGEBOT(t, r)))],
    active: true,
    limit: 20,
  })
  const preise = {}
  for (const pr of liste.data) {
    const tarif = TARIFE.find((t) => KENNUNG(t) === pr.lookup_key)
    if (tarif) preise[tarif] = pr
    for (const t of TARIFE) for (const r of RABATTE) if (KENNUNG_ANGEBOT(t, r) === pr.lookup_key) preise[`${t}_${r}`] = pr
  }
  // Rueckfall: alter Einzelpreis aus der Umgebung gilt als Monatspreis
  if (!preise.monat && process.env.STRIPE_PREIS_ID) {
    preise.monat = await client().prices.retrieve(process.env.STRIPE_PREIS_ID)
  }
  preisSpeicher = { zeit: Date.now(), preise }
  return preise
}
export function stripeBereit() {
  return Boolean(process.env.STRIPE_SECRET_KEY)
}

function client() {
  if (!stripe) {
    if (!process.env.STRIPE_SECRET_KEY) {
      throw new Error('Auf dem Server fehlt STRIPE_SECRET_KEY.')
    }
    stripe = new Stripe(process.env.STRIPE_SECRET_KEY)
  }
  return stripe
}

// Der Service-Role-Key umgeht die Zugriffsregeln der Datenbank.
// Genau dafür ist er da: Die Tabelle "abos" erlaubt niemandem sonst
// zu schreiben, damit sich kein Nutzer selbst Premium eintragen kann.
function datenbank() {
  return createClient(process.env.SUPABASE_URL, process.env.SUPABASE_SERVICE_KEY, {
    auth: { persistSession: false },
  })
}

/**
 * Legt einen Bezahlvorgang an.
 *
 * Zwei Spielarten derselben Checkout-Sitzung:
 *
 *   'elements' – das Bezahlformular läuft IN der App, auf habloo.de,
 *                im Habloo-Design. Stripe liefert nur das Kartenfeld
 *                zu (ein abgeschirmtes iframe, damit wir die
 *                Kartennummer nie zu sehen bekommen). Zurück kommt
 *                ein client_secret, mit dem der Browser weitermacht.
 *
 *   'hosted'   – der alte Weg: Weiterleitung auf checkout.stripe.com.
 *                Bleibt als Rückfall, falls das Formular in der App
 *                einmal klemmt.
 *
 * Für die Verbuchung macht das keinen Unterschied: Es ist dieselbe
 * Checkout-Sitzung, und der Webhook meldet dasselbe Ereignis.
 *
 * @param {string} nutzerId – die Supabase-Kennung des Nutzers
 * @param {string} email    – für die Quittung
 * @param {string} herkunft – z.B. "https://habloo.de"
 * @param {string} art      – 'elements' (Standard) oder 'hosted'
 */
export async function starteBezahlung(nutzerId, email, herkunft, art = 'elements', tarif = 'monat', rabatt = 0) {
  if (!nutzerId) throw new Error('Ohne Anmeldung geht das nicht.')
  if (!TARIFE.includes(tarif)) tarif = 'monat'
  const allePreise = await preisIds()
  // Läuft ein Angebot und gibt es dafür einen Preis, gilt der – sonst der normale
  const angebotsPreis = RABATTE.includes(rabatt) ? allePreise[`${tarif}_${rabatt}`] : null
  const preis = angebotsPreis ?? allePreise[tarif]
  if (!preis) throw new Error(`Für den Tarif "${tarif}" ist in Stripe kein Preis hinterlegt.`)
  const einmalig = tarif === 'lifetime'
  const probe = !einmalig && (await darfTesten(nutzerId)) ? PROBE_TAGE : 0

  const gemeinsam = {
    // Lifetime ist eine Einmalzahlung, die anderen sind Abos
    mode: einmalig ? 'payment' : 'subscription',
    line_items: [{ price: preis.id, quantity: 1 }],
    customer_email: email || undefined,

    // Die Nutzer-Kennung reist mit und kommt in der Meldung
    // zurück – so wissen wir später, wem die Zahlung gehört.
    client_reference_id: nutzerId,
    ...(einmalig
      ? { payment_intent_data: { metadata: { nutzer_id: nutzerId, app: APP_KENNUNG, tarif } } }
      : { subscription_data: { metadata: { nutzer_id: nutzerId, app: APP_KENNUNG, tarif, ...(probe ? { probe: String(probe) } : {}) }, ...(probe ? { trial_period_days: probe } : {}) } }),
    metadata: { nutzer_id: nutzerId, app: APP_KENNUNG, tarif, ...(angebotsPreis ? { angebot: String(rabatt) } : {}) },

    // Kein Gutschein obendrauf, wenn schon ein Angebotspreis gilt
    allow_promotion_codes: !angebotsPreis,
  }

  if (art === 'hosted') {
    const sitzung = await client().checkout.sessions.create({
      ...gemeinsam,
      success_url: `${herkunft}/?bezahlt=ja`,
      cancel_url: `${herkunft}/?bezahlt=abgebrochen`,
    })
    return { art: 'hosted', url: sitzung.url, probeTage: probe }
  }

  // Beim Formular in der App gibt es kein cancel_url – abbrechen
  // heißt hier einfach: Fenster zu. Nur die Rückkehradresse nach
  // einer Bank-Bestätigung (3-D Secure) muss Stripe kennen.
  const sitzung = await client().checkout.sessions.create({
    ...gemeinsam,
    ui_mode: 'elements',
    return_url: `${herkunft}/?bezahlt=ja&sitzung={CHECKOUT_SESSION_ID}`,
  })

  return { art: 'elements', clientSecret: sitzung.client_secret, probeTage: probe }
}

/**
 * Öffnet Stripes eigene Verwaltungsseite, auf der der Nutzer sein
 * Abo kündigen oder die Zahlungsart ändern kann. Das müssen wir
 * nicht selbst bauen – und dürfen es teilweise auch gar nicht.
 */
export async function verwaltungsLink(nutzerId, herkunft) {
  const { data } = await datenbank()
    .from('abos')
    .select('extern_id')
    .eq('nutzer_id', nutzerId)
    .maybeSingle()

  if (!data?.extern_id) throw new Error('Für dieses Konto gibt es kein Abo.')

  // Aus der Abo-Kennung den zugehörigen Kunden ermitteln
  const abo = await client().subscriptions.retrieve(data.extern_id)
  const sitzung = await client().billingPortal.sessions.create({
    customer: abo.customer,
    return_url: `${herkunft}/`,
  })
  return sitzung.url
}

/**
 * Prüft, ob eine Meldung wirklich von Stripe kommt.
 *
 * Stripe unterschreibt jede Meldung mit einem Geheimnis, das nur
 * Stripe und wir kennen. Ohne diese Prüfung könnte jeder eine
 * Nachricht "Zahlung erfolgreich" an uns schicken.
 *
 * @param {Buffer} roherKoerper – der UNVERÄNDERTE Nachrichtentext.
 *   Schon einmal eingelesenes und wieder ausgegebenes JSON passt
 *   nicht mehr zur Signatur, deshalb muss er roh bleiben.
 */
export function pruefeMeldung(roherKoerper, signatur) {
  if (!process.env.STRIPE_WEBHOOK_SECRET) {
    throw new Error('Auf dem Server fehlt STRIPE_WEBHOOK_SECRET.')
  }
  return client().webhooks.constructEvent(
    roherKoerper,
    signatur,
    process.env.STRIPE_WEBHOOK_SECRET
  )
}

/**
 * Ermittelt, bis wann der bezahlte Zeitraum laeuft.
 *
 * Stripe hat "current_period_end" mit der Basil-Version (2025) vom
 * Abo auf die einzelnen Abo-Positionen verschoben. Wir lesen daher
 * zuerst dort und fallen nur fuer aeltere Versionen auf das alte
 * Feld zurueck – sonst stuende hier ein ungueltiges Datum.
 */
function periodenEnde(abo) {
  const ausPosition = abo.items?.data?.[0]?.current_period_end
  const wert = ausPosition ?? abo.current_period_end
  if (!wert || !Number.isFinite(wert)) {
    throw new Error(
      'Stripe hat kein Periodenende geliefert (weder an der Position ' +
        'noch am Abo). Abo: ' + abo.id
    )
  }
  return wert
}

/**
 * Hat das Konto schon Zugang aus einer ANDEREN Quelle (Web-Abo, App
 * Store, Google Play, Geschenk), der mindestens so lange hält wie der
 * neue Stand? Dann bleibt die Zeile, wie sie ist.
 *
 * Wer doppelt gekauft hat (z.B. im Web und im App Store), verliert
 * sonst Premium, sobald das eine Abo ausläuft – obwohl das andere noch
 * bezahlt ist. Die Zeile hält deshalb immer die Quelle, die am
 * längsten reicht, und das Ende einer Quelle zählt nur für sie selbst.
 */
function andereQuelleHaelt(jetzt, quelle, neuAktiv, neuEnde) {
  if (!jetzt || jetzt.quelle === quelle) return false
  const laeuft =
    ['aktiv', 'gekuendigt'].includes(jetzt.status) &&
    (!jetzt.laeuft_ab || new Date(jetzt.laeuft_ab) > new Date())
  if (!laeuft) return false
  if (!neuAktiv) return true
  if (!jetzt.laeuft_ab) return true
  return Boolean(neuEnde) && new Date(jetzt.laeuft_ab) > new Date(neuEnde)
}

/**
 * Schreibt oder aktualisiert die Berechtigung eines Nutzers.
 *
 * Die Spaltennamen stammen aus dem urspruenglichen Schema
 * (laeuft_ab, tarif) – deshalb heissen sie hier nicht so wie in
 * Stripe. "tarif" ist ein Pflichtfeld mit fester Auswahl, also
 * uebersetzen wir Stripes Abrechnungszeitraum darauf.
 */
async function setzeBerechtigung(nutzerId, { status, laeuftAb, externId, zeitraum, lifetime = false }) {
  const tarif = lifetime ? 'lifetime' : zeitraum === 'year' ? 'jaehrlich' : 'monatlich'

  // Wer Lifetime hat, behaelt es – ein altes Abo, das spaeter
  // ausläuft, darf das nicht ueberschreiben.
  if (!lifetime) {
    const { data: jetzt } = await datenbank()
      .from('abos')
      .select('tarif, status, quelle, laeuft_ab')
      .eq('nutzer_id', nutzerId)
      .maybeSingle()
    if (jetzt?.tarif === 'lifetime' && jetzt.status === 'aktiv') return
    // Läuft schon ein Store-Abo oder Geschenk, das länger reicht, bleibt
    // es stehen – auch wenn dieses Web-Abo endet.
    const neuAktiv = status === 'aktiv' || status === 'gekuendigt'
    if (andereQuelleHaelt(jetzt, 'stripe', neuAktiv, new Date(laeuftAb * 1000).toISOString())) return
  }

  const { error } = await datenbank()
    .from('abos')
    .upsert(
      {
        nutzer_id: nutzerId,
        status,
        tarif,
        laeuft_ab: lifetime ? null : new Date(laeuftAb * 1000).toISOString(),
        quelle: 'stripe',
        extern_id: externId,
      },
      { onConflict: 'nutzer_id' }
    )
  if (error) throw new Error('Konnte das Abo nicht speichern: ' + error.message)
}

/**
 * Verarbeitet eine geprüfte Meldung von Stripe.
 *
 * Wir hören auf die Abo-Ereignisse statt nur auf "bezahlt": Nur so
 * bekommen wir auch Verlängerungen, Kündigungen und geplatzte
 * Lastschriften mit.
 */
export async function verarbeiteMeldung(ereignis) {
  const d = ereignis.data.object

  switch (ereignis.type) {
    // Abo neu, verlängert oder geändert
    case 'customer.subscription.created':
    case 'customer.subscription.updated': {
      const nutzerId = d.metadata?.nutzer_id
      if (!nutzerId) return { erledigt: false, grund: 'keine Nutzer-Kennung' }

      // Gehoert das Abo ueberhaupt zu dieser App? Aeltere Abos ohne
      // Kennung lassen wir durch, sonst wuerden sie stehenbleiben.
      if (d.metadata?.app && d.metadata.app !== APP_KENNUNG) {
        return { erledigt: false, grund: 'gehoert zu ' + d.metadata.app }
      }

      // "gekuendigt" heißt: läuft noch bis zum Periodenende, aber
      // verlängert sich nicht mehr. Premium bleibt bis dahin.
      const status = d.cancel_at_period_end
        ? 'gekuendigt'
        : ['active', 'trialing'].includes(d.status)
          ? 'aktiv'
          : 'abgelaufen'

      await setzeBerechtigung(nutzerId, {
        status,
        laeuftAb: periodenEnde(d),
        externId: d.id,
        zeitraum: d.items?.data?.[0]?.plan?.interval,
      })
      // Testphase vorbei und bezahlt → jetzt erst die Kauf-Mail (30.12.2026)
      if (ereignis.type === 'customer.subscription.updated' && ereignis.data.previous_attributes?.status === 'trialing' && d.status === 'active') {
        try {
          const rechnung = d.latest_invoice ? await client().invoices.retrieve(typeof d.latest_invoice === 'string' ? d.latest_invoice : d.latest_invoice.id) : null
          const iv = d.items?.data?.[0]?.plan?.interval
          meldeNeuesAbo({ nutzerId, tarif: iv === 'year' ? 'jaehrlich' : 'monatlich', quelle: 'stripe', betrag: (rechnung?.amount_paid ?? 0) / 100, waehrung: rechnung?.currency || d.currency, test: d.livemode === false })
        } catch { /* Meldung ist nur Info */ }
      }
      return { erledigt: true, nutzerId, status }
    }

    // Einmalkauf (Lifetime) abgeschlossen
    case 'checkout.session.completed': {
      if (d.mode !== 'payment') return { erledigt: false, grund: 'Abo – kommt über subscription.*' }
      const nutzerId = d.metadata?.nutzer_id || d.client_reference_id
      if (!nutzerId) return { erledigt: false, grund: 'keine Nutzer-Kennung' }
      if (d.metadata?.app && d.metadata.app !== APP_KENNUNG) {
        return { erledigt: false, grund: 'gehoert zu ' + d.metadata.app }
      }
      if (d.payment_status !== 'paid') return { erledigt: false, grund: 'noch nicht bezahlt' }
      await setzeBerechtigung(nutzerId, {
        status: 'aktiv',
        laeuftAb: null,
        externId: d.payment_intent || d.id,
        lifetime: true,
      })
      meldeNeuesAbo({ nutzerId, tarif: 'lifetime', quelle: 'stripe', betrag: (d.amount_total ?? 0) / 100, waehrung: d.currency, test: d.livemode === false })
      return { erledigt: true, nutzerId, status: 'lifetime' }
    }

    // Abo endgültig beendet
    case 'invoice.paid': {
      // Erste bezahlte Rechnung eines neuen Web-Abos → Glückwunsch-Mail
      if (d.billing_reason === 'subscription_create' && (d.amount_paid ?? 0) > 0) { // 0 € = Testphase, Mail kommt bei Umwandlung
        const meta = d.subscription_details?.metadata || d.parent?.subscription_details?.metadata || {}
        if (!meta.app || meta.app === APP_KENNUNG) {
          // Neuere Stripe-Versionen haben in der Rechnungszeile kein price/plan mehr –
          // deshalb zuerst den Tarif aus den Abo-Metadaten nehmen (monat | jahr).
          const zeile = d.lines?.data?.[0]
          const zeitraum = meta.tarif === 'jahr' ? 'year' : meta.tarif === 'monat' ? 'month'
            : zeile?.price?.recurring?.interval || zeile?.plan?.interval || zeile?.pricing?.price_details?.recurring?.interval
          meldeNeuesAbo({ nutzerId: meta.nutzer_id, tarif: zeitraum === 'year' ? 'jaehrlich' : 'monatlich', quelle: 'stripe', betrag: (d.amount_paid ?? 0) / 100, waehrung: d.currency, test: d.livemode === false })
        }
      }
      return erfasseRechnung(client(), d)
    }

    case 'customer.subscription.deleted': {
      const nutzerId = d.metadata?.nutzer_id
      if (!nutzerId) return { erledigt: false, grund: 'keine Nutzer-Kennung' }
      if (d.metadata?.app && d.metadata.app !== APP_KENNUNG) {
        return { erledigt: false, grund: 'gehoert zu ' + d.metadata.app }
      }
      await setzeBerechtigung(nutzerId, {
        status: 'abgelaufen',
        laeuftAb: d.ended_at ?? Math.floor(Date.now() / 1000),
        externId: d.id,
        zeitraum: d.items?.data?.[0]?.plan?.interval,
      })
      return { erledigt: true, nutzerId, status: 'abgelaufen' }
    }

    default:
      // Alles andere interessiert uns nicht – wir bestätigen es
      // trotzdem, sonst versucht Stripe es tagelang erneut.
      return { erledigt: false, grund: 'nicht zuständig für ' + ereignis.type }
  }
}

/**
 * Holt den hinterlegten Preis aus Stripe.
 *
 * So steht der Preis nur an EINER Stelle – im Stripe-Dashboard.
 * Aenderst du ihn dort, aendert sich die Anzeige mit, ohne dass
 * jemand Code anfassen muss.
 */
export async function holePreis() {
  return (await holePreise()).monat ?? null
}

/** Alle drei Preise fuer die Anzeige. */
export async function holePreise() {
  const preise = await preisIds()
  const aus = {}
  for (const [tarif, pr] of Object.entries(preise)) {
    if (!TARIFE.includes(tarif)) continue // Angebotspreise stehen in holeAngebotsPreise()
    aus[tarif] = {
      betrag: pr.unit_amount / 100,
      waehrung: pr.currency.toUpperCase(),
      zeitraum: pr.recurring?.interval ?? null,
    }
  }
  return aus
}

/**
 * Beendet ein Abo sofort – nicht erst zum Periodenende.
 *
 * Wird beim Loeschen eines Kontos gebraucht: Danach gibt es
 * niemanden mehr, dem eine Verlaengerung zugeordnet werden koennte.
 */
export async function kuendigeSofort(aboId) {
  if (!aboId) return null
  return client().subscriptions.cancel(aboId)
}

/** Alter und neuer Preis je Tarif für ein laufendes Angebot – nur wo es den Angebotspreis gibt. */
export async function holeAngebotsPreise(rabatt) {
  const preise = await preisIds()
  const aus = {}
  for (const t of TARIFE) {
    const normal = preise[t], angebot = preise[`${t}_${rabatt}`]
    if (!normal || !angebot) continue
    aus[t] = { alt: normal.unit_amount / 100, neu: angebot.unit_amount / 100, waehrung: angebot.currency.toUpperCase() }
  }
  return aus
}

/**
 * Legt die sechs Angebotspreise in Stripe an (einmalig, wiederholbar):
 * gleiche Produkte, gleiche Laufzeit wie die Normalpreise, nur günstiger.
 */
export async function angebotsPreiseAnlegen() {
  preisSpeicher = { zeit: 0, preise: null }
  const preise = await preisIds()
  const bericht = []
  for (const t of TARIFE) {
    const normal = preise[t]
    if (!normal) { bericht.push(`${t}: kein Normalpreis – übersprungen`); continue }
    for (const r of RABATTE) {
      if (preise[`${t}_${r}`]) { bericht.push(`${t} −${r} %: schon da (${preise[`${t}_${r}`].unit_amount / 100})`); continue }
      const neu = await client().prices.create({
        product: typeof normal.product === 'string' ? normal.product : normal.product.id,
        currency: normal.currency,
        unit_amount: ANGEBOT_CENT[t][r],
        ...(normal.recurring ? { recurring: { interval: normal.recurring.interval, interval_count: normal.recurring.interval_count } } : {}),
        ...(normal.tax_behavior && normal.tax_behavior !== 'unspecified' ? { tax_behavior: normal.tax_behavior } : {}),
        lookup_key: KENNUNG_ANGEBOT(t, r),
        nickname: `Angebot −${r} % (${t})`,
        metadata: { app: APP_KENNUNG, tarif: t, angebot: String(r) },
      })
      bericht.push(`${t} −${r} %: angelegt ${neu.unit_amount / 100} ${neu.currency.toUpperCase()} statt ${normal.unit_amount / 100}`)
    }
  }
  preisSpeicher = { zeit: 0, preise: null }
  return bericht
}
