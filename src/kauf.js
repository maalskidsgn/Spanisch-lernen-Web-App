import { t } from './sprache.js'
/**
 * Kaufen in der App (Apple App Store, Google Play).
 *
 * Apple und Google verlangen für digitale Inhalte ihre eigene Kasse.
 * Im Browser auf habloo.de bleibt Stripe erlaubt – deshalb hängt es
 * hier an der Plattform, welcher Weg gezeigt wird:
 *
 *   Browser  → Bezahlen.jsx (Stripe)
 *   iOS/Android → KaufNativ.jsx (diese Datei)
 *
 * Die Berechtigung selbst wird nicht hier entschieden. Der Kauf geht
 * an RevenueCat, RevenueCat meldet ihn unserem Server, der Server
 * schreibt in "abos" – und premium.js liest ausschliesslich dort.
 * So gibt es weiterhin nur eine Wahrheit, egal woher das Geld kam.
 */

import { Capacitor } from '@capacitor/core'
import { Purchases, LOG_LEVEL } from '@revenuecat/purchases-capacitor'
import { db, supabaseBereit } from './supabase.js'

/** Der Name der Berechtigung, wie er im RevenueCat-Dashboard steht. */
export const BERECHTIGUNG = 'premium'

/** Läuft die App als echte App – oder im Browser? */
export function istApp() {
  try {
    return Capacitor.isNativePlatform()
  } catch {
    return false
  }
}

/** 'ios' | 'android' | 'web' */
export function plattform() {
  try {
    return Capacitor.getPlatform()
  } catch {
    return 'web'
  }
}

function schluessel() {
  return plattform() === 'ios'
    ? import.meta.env.VITE_REVENUECAT_APPLE_KEY
    : import.meta.env.VITE_REVENUECAT_GOOGLE_KEY
}

/** Ist der Kaufweg überhaupt eingerichtet? */
/**
 * Keine Kasse erreichbar? Nur dann bleiben Premium-Hinweise versteckt:
 * im Browser zahlt man per Stripe, in der Store-App per Apple/Google
 * (kaufMoeglich). Vor dem In-App-Kauf (bis 12.11.2026) waren die Hinweise
 * in der App ganz aus – das hatte sich mit dem Kauf nicht mitgeändert (15.11.).
 */
export function ohneKasse() {
  return istApp() && !kaufMoeglich()
}

export function kaufMoeglich() {
  return istApp() && Boolean(schluessel())
}

/* ---------------------------------------------------------------- *
 *  Anmelden
 * ---------------------------------------------------------------- */

let eingerichtet = ''

/**
 * RevenueCat mit der eigenen Nutzer-Kennung verbinden.
 *
 * Entscheidend ist die appUserID: Genau die schickt RevenueCat später
 * im Webhook mit, und nur dadurch findet der Server die richtige
 * Zeile in "abos". Ohne sie wäre ein Kauf an ein anonymes Gerät
 * gebunden und beim Handywechsel verloren.
 */
export async function kaufVorbereiten(nutzerId) {
  if (!kaufMoeglich() || !nutzerId) return false
  if (eingerichtet === nutzerId) return true
  try {
    if (import.meta.env.DEV) {
      await Purchases.setLogLevel({ level: LOG_LEVEL.DEBUG })
    }
    await Purchases.configure({ apiKey: schluessel(), appUserID: nutzerId })
    eingerichtet = nutzerId
    return true
  } catch (fehler) {
    console.error('[kauf] Einrichten fehlgeschlagen:', fehler?.message)
    return false
  }
}

/** Beim Abmelden die Verbindung lösen, damit kein Kauf hängen bleibt. */
export async function kaufBeenden() {
  if (!eingerichtet) return
  eingerichtet = ''
  try {
    await Purchases.logOut()
  } catch {
    /* war nie angemeldet – dann gibt es auch nichts zu trennen */
  }
}

/* ---------------------------------------------------------------- *
 *  Angebote
 * ---------------------------------------------------------------- */

/**
 * Die kaufbaren Pakete, so wie sie der Store gerade anbietet.
 *
 * Preis und Währung kommen vom Store, nicht von uns: Apple rechnet
 * je nach Land in anderer Währung ab, und ein selbst hingeschriebenes
 * "9,99 €" wäre dort schlicht falsch.
 *
 * @returns {Promise<Array<{id, name, preisText, zeitraum, paket}>>}
 */
export async function ladeAngebote(angebotId = '') {
  if (!kaufMoeglich()) return []
  const { current, all } = await Purchases.getOfferings()
  // Läuft ein Angebot (aktionen.js), nennt der Server das passende Store-Angebot
  // (z. B. „angebot50“). Gibt es das im Store nicht, bleibt es beim normalen.
  const sonder = angebotId ? all?.[angebotId] : null
  const quelle = sonder?.availablePackages?.length ? sonder : current
  if (!quelle?.availablePackages?.length) return []
  // Normalpreise zum Durchstreichen: dasselbe Paket im normalen Angebot
  const normal = new Map((quelle !== current ? current?.availablePackages ?? [] : []).map((p) => [p.packageType, p.product]))
  // Testphase (30.12.2026): Apple sagt selbst, wer sie noch bekommt – wer schon
  // ein Abo in der Gruppe hatte, nicht. Google liefert ohnehin nur passende Angebote.
  let berechtigt = null
  if (Capacitor.getPlatform() === 'ios') {
    try {
      berechtigt = await Purchases.checkTrialOrIntroductoryPriceEligibility({ productIdentifiers: quelle.availablePackages.map((p) => p.product.identifier) })
    } catch { berechtigt = {} }
  }

  return quelle.availablePackages.map((p) => {
    const produkt = p.product
    const alt = normal.get(p.packageType)
    return {
      id: p.identifier,
      name: nameVon(p.packageType),
      // Der fertig formatierte Preis des Stores, inklusive Währung
      preisText: produkt.priceString,
      // nur gesetzt, wenn dieses Paket gerade günstiger ist als normal
      altText: alt && alt.price > produkt.price ? alt.priceString : '',
      betrag: produkt.price,
      zeitraum: zeitraumVon(p.packageType),
      lifetime: p.packageType === 'LIFETIME',
      probeTage: p.packageType === 'LIFETIME' || (berechtigt && berechtigt[produkt.identifier]?.status !== 2) ? 0 : probeTageVon(produkt),
      paket: p,
    }
  })
}

/** Tage der Gratis-Testphase eines Store-Produkts (0 = keine). */
function probeTageVon(produkt) {
  const gratis = produkt?.defaultOption?.freePhase?.billingPeriod?.iso8601
  const intro = produkt?.introPrice && produkt.introPrice.price === 0 ? produkt.introPrice.period : ''
  const m = /^P(\d+)([DWM])$/.exec(gratis || intro || '')
  return m ? Number(m[1]) * { D: 1, W: 7, M: 30 }[m[2]] : 0
}

function nameVon(art) {
  const schluessel = {
    MONTHLY: 'ka.monatlich',
    ANNUAL: 'ka.jaehrlich',
    SIX_MONTH: 'ka.halbjaehrlich',
    THREE_MONTH: 'ka.vierteljaehrlich',
    WEEKLY: 'ka.woechentlich',
  }[art]
  if (schluessel) return t(schluessel)
  return art === 'LIFETIME' ? 'Lifetime' : 'Premium'
}

function zeitraumVon(art) {
  const schluessel = {
    MONTHLY: 'ka.proMonat',
    ANNUAL: 'ka.proJahr',
    LIFETIME: 'ka.einmalig',
    SIX_MONTH: 'ka.proHalbjahr',
    THREE_MONTH: 'ka.proQuartal',
    WEEKLY: 'ka.proWoche',
  }[art]
  return schluessel ? t(schluessel) : ''
}

/* ---------------------------------------------------------------- *
 *  Kaufen
 * ---------------------------------------------------------------- */

/**
 * Ein Paket kaufen.
 *
 * @returns {Promise<'gekauft'|'abgebrochen'>}
 * @throws bei echten Fehlern – Abbruch ist keiner.
 */
export async function kaufe(paket) {
  try {
    const { customerInfo } = await Purchases.purchasePackage({ aPackage: paket })
    return hatPremium(customerInfo) ? 'gekauft' : 'abgebrochen'
  } catch (fehler) {
    // Wer im Apple-Dialog auf "Abbrechen" tippt, hat nichts falsch
    // gemacht – das darf keine rote Fehlermeldung geben.
    if (fehler?.code === '1' || fehler?.userCancelled) return 'abgebrochen'
    throw new Error(lesbar(fehler))
  }
}

/**
 * Käufe wiederherstellen.
 *
 * Apple verlangt diesen Knopf in jeder App mit Käufen: Wer sein Handy
 * wechselt oder die App neu installiert, muss ohne Support an seinen
 * bezahlten Zugang kommen.
 *
 * @returns {Promise<boolean>} ob danach Premium besteht
 */
export async function stelleWiederHer() {
  const { customerInfo } = await Purchases.restorePurchases()
  return hatPremium(customerInfo)
}

function hatPremium(info) {
  return Boolean(info?.entitlements?.active?.[BERECHTIGUNG])
}

/**
 * Was der Store gerade über diesen Nutzer weiss.
 *
 * Nur als schnelle Auskunft direkt nach dem Kauf gedacht: Die
 * verbindliche Antwort steht in "abos" und kommt über den Webhook.
 * Der braucht aber ein, zwei Sekunden – so lange wäre der Nutzer
 * sonst nach dem Bezahlen immer noch ohne Premium.
 */
export async function kaufStand() {
  if (!kaufMoeglich()) return false
  try {
    const { customerInfo } = await Purchases.getCustomerInfo()
    return hatPremium(customerInfo)
  } catch {
    return false
  }
}

/** Technische Meldungen in etwas übersetzen, das man lesen kann. */
function lesbar(fehler) {
  const text = String(fehler?.message || '')
  if (/network|connection|internet/i.test(text)) return t('ka.keineVerbindung')
  if (/already|owned/i.test(text)) return t('ka.schonGekauft')
  if (/not allowed|restricted/i.test(text)) return t('ka.gesperrt')
  return text || t('ka.nichtGeklappt')
}

/* ---------------------------------------------------------------- *
 *  Warten, bis der Server Bescheid weiss
 * ---------------------------------------------------------------- */

/**
 * Nach dem Kauf so lange nachfragen, bis die Berechtigung steht.
 *
 * Der Weg ist: Store → RevenueCat → unser Webhook → Tabelle "abos".
 * Das dauert meist unter einer Sekunde, manchmal länger. Ohne dieses
 * Warten sähe der Nutzer direkt nach dem Bezahlen noch die Werbung
 * für Premium – und würde zu Recht denken, das Geld sei weg.
 */
export async function warteAufFreischaltung(sekunden = 12) {
  if (!supabaseBereit) return false
  const ende = Date.now() + sekunden * 1000
  let pause = 600
  while (Date.now() < ende) {
    const { data } = await db.from('abos').select('status').maybeSingle()
    if (data?.status === 'aktiv') return true
    await new Promise((r) => setTimeout(r, pause))
    // Abstände wachsen lassen, statt zwanzigmal im Sekundentakt
    // dieselbe Frage zu stellen.
    pause = Math.min(pause * 1.4, 2500)
  }
  return false
}
