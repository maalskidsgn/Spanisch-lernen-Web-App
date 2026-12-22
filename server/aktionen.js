// Angebote und Umfragen – vom Server gesteuert, ohne App-Update (01.12.2026).
//
// Ein Angebot oder eine Umfrage startet und endet, indem hier eine kleine
// Datei geschrieben wird; die Apps fragen beim Start nach (/api/app/angebot,
// /api/app/umfrage). Kein Deploy, kein neues App-Paket.
//
// Ablage: Supabase Storage, privater Eimer „app-steuerung“ – nur der Server
// (Service-Key) kommt heran:
//   angebot.json                      das laufende Angebot (oder { an: false })
//   umfrage.json                      die laufende Umfrage
//   umfragen/<umfrage>/<nutzer>.json  je Konto eine Antwort
//
// Bedienen (im Container): node --input-type=module, dann
//   import('./server/aktionen.js') → angebotSetzen({...}) / umfrageSetzen({...}) / umfrageErgebnis('id')

const EIMER = 'app-steuerung'
const basis = () => `${process.env.SUPABASE_URL}/storage/v1`
const kopf = (extra = {}) => ({
  apikey: process.env.SUPABASE_SERVICE_KEY,
  Authorization: `Bearer ${process.env.SUPABASE_SERVICE_KEY}`,
  ...extra,
})

let eimerDa = false
async function eimer() {
  if (eimerDa) return
  const r = await fetch(`${basis()}/bucket`, {
    method: 'POST',
    headers: kopf({ 'Content-Type': 'application/json' }),
    body: JSON.stringify({ id: EIMER, name: EIMER, public: false }),
  })
  // „gibt es schon“ ist genauso gut wie „angelegt“
  if (r.ok || /exist/i.test(await r.text())) eimerDa = true
  else throw new Error('Ablage für Angebote/Umfragen ließ sich nicht anlegen.')
}

async function lesen(pfad) {
  // Mit Zeitstempel in der Adresse: Die Ablage merkt sich Dateien sonst bis zu einer
  // Stunde – ein ausgeschaltetes Angebot wäre so lange weitergelaufen.
  const r = await fetch(`${basis()}/object/${EIMER}/${pfad}?t=${Date.now()}`, { headers: kopf(), cache: 'no-store' })
  if (!r.ok) return null
  try { return await r.json() } catch { return null }
}

async function schreiben(pfad, inhalt) {
  await eimer()
  const r = await fetch(`${basis()}/object/${EIMER}/${pfad}`, {
    method: 'POST',
    headers: kopf({ 'Content-Type': 'application/json', 'x-upsert': 'true', 'cache-control': 'max-age=0' }),
    body: JSON.stringify(inhalt),
  })
  if (!r.ok) throw new Error(`Speichern fehlgeschlagen (${r.status}): ${(await r.text()).slice(0, 200)}`)
}

// Die beiden Steuerdateien eine Minute merken – sie werden bei jedem App-Start gefragt
const MERK_MS = 60 * 1000
const gemerkt = new Map()
async function steuerdatei(name) {
  const m = gemerkt.get(name)
  if (m && Date.now() - m.zeit < MERK_MS) return m.wert
  const wert = await lesen(name)
  gemerkt.set(name, { zeit: Date.now(), wert })
  return wert
}

// ---------------------------------------------------------------
//  Angebote
// ---------------------------------------------------------------
const TITEL = {
  30: { de: 'Premium 30 % günstiger', en: 'Premium 30% off' },
  50: { de: 'Premium zum halben Preis', en: 'Premium at half price' },
}

/**
 * Das Angebot, das für dieses Konto gerade gilt – oder null.
 * @param {{email?: string}|null} nutzer – nur nötig für Test-Angebote (nurFuer)
 */
export async function aktuellesAngebot(nutzer = null) {
  const a = await steuerdatei('angebot.json')
  if (!a?.an) return null
  const jetzt = Date.now()
  if (a.von && Date.parse(a.von) > jetzt) return null
  if (a.bis && Date.parse(a.bis) <= jetzt) return null
  // Test: nur für bestimmte Konten sichtbar
  const nur = Array.isArray(a.nurFuer) ? a.nurFuer.map((x) => String(x).toLowerCase()) : []
  if (nur.length && !nur.includes(String(nutzer?.email || '').toLowerCase())) return null
  const rabatt = Number(a.rabatt) === 30 ? 30 : 50
  return {
    id: String(a.id || `angebot-${rabatt}`),
    rabatt,
    name: a.name?.de ? a.name : { de: 'Angebot', en: 'Special offer' },
    titel: a.titel?.de ? a.titel : TITEL[rabatt],
    bis: a.bis ? Date.parse(a.bis) : null,
    // So heißt das passende Angebot im App Store / bei Google (RevenueCat-Offering)
    store: `angebot${rabatt}`,
  }
}

/**
 * Angebot starten, ändern oder beenden.
 * @param {object} a { an, id, rabatt: 30|50, name: {de,en}, titel?: {de,en}, von?, bis?, nurFuer?: [E-Mail] }
 */
export async function angebotSetzen(a) {
  await schreiben('angebot.json', { ...a, geaendert: new Date().toISOString() })
  gemerkt.delete('angebot.json')
  return lesen('angebot.json')
}

// ---------------------------------------------------------------
//  Umfragen
// ---------------------------------------------------------------
/** Alle Antwort-Dateien eines Ordners (seitenweise, je 1000). */
async function dateien(ordner) {
  let namen = []
  for (let offset = 0; ; offset += 1000) {
    const r = await fetch(`${basis()}/object/list/${EIMER}`, {
      method: 'POST', headers: kopf({ 'Content-Type': 'application/json' }),
      body: JSON.stringify({ prefix: ordner, limit: 1000, offset }),
    })
    const teil = r.ok ? await r.json() : []
    namen = namen.concat(teil.map((d) => d.name).filter((n) => n?.endsWith('.json')))
    if (teil.length < 1000) break
  }
  return namen
}

const sicher = (s) => String(s).replace(/[^a-zA-Z0-9_-]/g, '').slice(0, 80)

/** Die laufende Umfrage, wenn dieses Konto sie noch nicht beantwortet hat. */
export async function aktuelleUmfrage(nutzerId) {
  const u = await steuerdatei('umfrage.json')
  if (!u?.an || !u.id || !Array.isArray(u.fragen) || !u.fragen.length) return null
  if (u.bis && Date.parse(u.bis) <= Date.now()) return null
  if (await lesen(`umfragen/${sicher(u.id)}/${sicher(nutzerId)}.json`)) return null
  return { id: String(u.id), xp: Number(u.xp) || 0, abXp: Number(u.abXp ?? 200), fragen: u.fragen }
}

/**
 * Umfrage starten oder beenden.
 * @param {object} u { an, id, xp, abXp, bis?, fragen: [{ art: 'sterne'|'skala'|'auswahl'|'text', frage: {de,en}, von?, bis?, enden?, optionen? }] }
 */
export async function umfrageSetzen(u) {
  await schreiben('umfrage.json', { ...u, geaendert: new Date().toISOString() })
  gemerkt.delete('umfrage.json')
  return lesen('umfrage.json')
}

/** Eine Antwort ablegen (ein Konto, eine Umfrage, eine Datei). */
export async function antwortSpeichern(nutzerId, umfrageId, antworten, zusatz = {}) {
  const u = await steuerdatei('umfrage.json')
  if (!u?.id || String(u.id) !== String(umfrageId)) throw new Error('Diese Umfrage läuft nicht mehr.')
  // Nur festhalten, was zur Frage passt – und Texte kürzen
  const sauber = {}
  u.fragen.forEach((f, i) => {
    const w = antworten?.[i]
    if (w == null || w === '') return
    if (f.art === 'sterne' || f.art === 'skala') { if (Number.isFinite(Number(w))) sauber[i] = Number(w) }
    else if (f.art === 'auswahl') { if (Array.isArray(w)) sauber[i] = w.map((x) => String(x).slice(0, 80)).slice(0, 12) }
    else sauber[i] = String(w).slice(0, 600)
  })
  await schreiben(`umfragen/${sicher(umfrageId)}/${sicher(nutzerId)}.json`, {
    antworten: sauber, am: new Date().toISOString(), ...zusatz,
  })
}

// ---------------------------------------------------------------
//  Interesse an Gruppenunterricht (Startseiten-Karte, 22.12.2026)
//  gruppe-interesse/<nutzer>.json – je Konto eine Antwort, ohne E-Mail
// ---------------------------------------------------------------
const GRUPPE = 'gruppe-interesse'
const GRUPPE_ZEITEN = ['vormittags', 'abends', 'wochenende']

export const gruppeAntwort = (nutzerId) => lesen(`${GRUPPE}/${sicher(nutzerId)}.json`)

export async function gruppeSpeichern(nutzerId, { ja, zeiten, sprache, plattform }) {
  await schreiben(`${GRUPPE}/${sicher(nutzerId)}.json`, {
    ja: ja === true,
    zeiten: ja === true && Array.isArray(zeiten) ? GRUPPE_ZEITEN.filter((z) => zeiten.includes(z)) : [],
    sprache: sprache === 'en' ? 'en' : 'de',
    plattform: ['ios', 'android', 'web'].includes(plattform) ? plattform : 'web',
    am: new Date().toISOString(),
  })
}

/** Beim Löschen des Kontos mit entfernen. */
export async function gruppeLoeschen(nutzerId) {
  await fetch(`${basis()}/object/${EIMER}/${GRUPPE}/${sicher(nutzerId)}.json`, { method: 'DELETE', headers: kopf() })
}

/** Nur Zahlen, keine Konten – für das Cockpit. */
export async function gruppeStand() {
  const alle = (await Promise.all((await dateien(GRUPPE)).map((n) => lesen(`${GRUPPE}/${n}`)))).filter(Boolean)
  const ja = alle.filter((a) => a.ja)
  return {
    ja: ja.length,
    nein: alle.length - ja.length,
    zeiten: Object.fromEntries(GRUPPE_ZEITEN.map((z) => [z, ja.filter((a) => a.zeiten?.includes(z)).length])),
    sprachen: { de: ja.filter((a) => a.sprache !== 'en').length, en: ja.filter((a) => a.sprache === 'en').length },
  }
}

/** Auswertung: je Frage Schnitt, Verteilung, gewählte Optionen und Freitexte. */
export async function umfrageErgebnis(umfrageId) {
  const u = await lesen('umfrage.json')
  const ordner = `umfragen/${sicher(umfrageId)}`
  const namen = await dateien(ordner)
  const alle = (await Promise.all(namen.map((n) => lesen(`${ordner}/${n}`)))).filter(Boolean)
  const fragen = (u?.id === umfrageId ? u.fragen : []) ?? []
  const je = {}
  for (const a of alle) for (const [i, w] of Object.entries(a.antworten ?? {})) (je[i] ??= []).push(w)
  return {
    umfrage: umfrageId,
    antworten: alle.length,
    fragen: Object.entries(je).map(([i, werte]) => {
      const f = fragen[i] ?? {}
      const kopfzeile = { frage: f.frage?.de ?? `Frage ${Number(i) + 1}`, art: f.art ?? '?', anzahl: werte.length }
      if (typeof werte[0] === 'number') {
        const vert = {}
        for (const w of werte) vert[w] = (vert[w] || 0) + 1
        return { ...kopfzeile, schnitt: Math.round((werte.reduce((s, w) => s + w, 0) / werte.length) * 10) / 10, verteilung: vert }
      }
      if (Array.isArray(werte[0])) {
        const zahl = {}
        for (const w of werte) for (const o of w) zahl[o] = (zahl[o] || 0) + 1
        return { ...kopfzeile, gewaehlt: Object.fromEntries(Object.entries(zahl).sort((a, b) => b[1] - a[1])) }
      }
      return { ...kopfzeile, texte: werte }
    }),
  }
}
