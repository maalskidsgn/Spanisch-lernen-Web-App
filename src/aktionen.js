// Angebote und Umfragen aus Sicht der App (01.12.2026).
// Der Server sagt, OB etwas läuft (server/aktionen.js) – hier steht, WANN
// die App es zeigt: nie mitten im Lernen, nie zwei Pop-ups in einer Sitzung,
// und nicht bei jedem Öffnen wieder.
import { API_URL } from './api.js'
import { loginKopf } from './limits.js'
import { kaufMoeglich, ladeAngebote, plattform } from './kauf.js'
import { sprache } from './sprache.js'

const lies = (k) => { try { return JSON.parse(localStorage.getItem(k) || '{}') } catch { return {} } }
const schreib = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)) } catch { /* egal */ } }
const heute = () => new Date().toLocaleDateString('sv-SE')

/** Das laufende Angebot – oder null. In der App nur, wenn der Store die Angebotspreise auch hat. */
export async function ladeAngebot() {
  try {
    const r = await fetch(API_URL + '/api/app/angebot', { headers: await loginKopf() })
    const a = (await r.json()).angebot
    if (!a) return null
    if (!kaufMoeglich()) return a // Web: Preise kommen vom Server (Stripe)
    // App: Preise aus dem Store. Fehlt dort das Angebot, gibt es auch kein Pop-up –
    // sonst würben wir mit einem Rabatt, den die Kasse nicht hat.
    const pakete = await ladeAngebote(a.store)
    const preise = {}
    for (const p of pakete) {
      if (!p.altText) continue
      preise[p.lifetime ? 'lifetime' : /annual|year|jahr/i.test(p.id) ? 'jahr' : 'monat'] = { alt: p.altText, neu: p.preisText }
    }
    return Object.keys(preise).length ? { ...a, preise } : null
  } catch {
    return null
  }
}

/** Pop-up höchstens einmal am Tag und viermal je Angebot. */
export function angebotFaellig(a) {
  const s = lies('ag-' + a.id)
  return s.tag !== heute() && (s.n || 0) < 4
}
export function angebotGezeigt(a) {
  const s = lies('ag-' + a.id)
  schreib('ag-' + a.id, { tag: heute(), n: (s.n || 0) + 1 })
}

export async function ladeUmfrage() {
  try {
    const r = await fetch(API_URL + '/api/app/umfrage', { headers: await loginKopf() })
    return (await r.json()).umfrage || null
  } catch {
    return null
  }
}

/** Gruppenunterricht: true, wenn dieses Konto die Karte noch nicht beantwortet hat. */
export async function gruppeOffen() {
  try {
    const r = await fetch(API_URL + '/api/gruppe/interesse', { headers: await loginKopf() })
    return r.ok && (await r.json()).beantwortet === false
  } catch {
    return false
  }
}

export async function sendeGruppe(ja, zeiten) {
  const r = await fetch(API_URL + '/api/gruppe/interesse', {
    method: 'POST',
    headers: await loginKopf({ 'Content-Type': 'application/json' }),
    body: JSON.stringify({ ja, zeiten, sprache: sprache() === 'en' ? 'en' : 'de', plattform: plattform() }),
  })
  if (!r.ok) throw new Error('Gruppe: ' + r.status)
}

/** „Nicht jetzt“ → nach drei Tagen noch einmal fragen, insgesamt höchstens zweimal. */
export function umfrageFaellig(u) {
  const s = lies('um-' + u.id)
  if (s.fertig || (s.n || 0) >= 2) return false
  return !s.zuletzt || Date.now() - s.zuletzt > 3 * 864e5
}
export function umfrageGezeigt(u, fertig) {
  const s = lies('um-' + u.id)
  schreib('um-' + u.id, { n: (s.n || 0) + 1, zuletzt: Date.now(), fertig: Boolean(fertig) || Boolean(s.fertig) })
}

export async function sendeUmfrage(id, antworten) {
  try {
    await fetch(API_URL + '/api/app/umfrage', {
      method: 'POST',
      headers: await loginKopf({ 'Content-Type': 'application/json' }),
      body: JSON.stringify({ id, antworten, sprache: sprache() === 'en' ? 'en' : 'de', plattform: plattform() }),
    })
  } catch { /* die Antwort ist nett zu haben, kein Grund für eine Fehlermeldung */ }
}
