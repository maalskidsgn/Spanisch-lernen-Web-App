/**
 * Rückläufer-Sperre (07.12.2026, Manuel: „die Mails bekomme ich ziemlich oft“).
 * Liest stündlich im Postfach SMTP_USER (lernen@…) die Meldungen vom
 * MAILER-DAEMON (unzustellbar ODER verzögert, z. B. Postfach voll), sucht die
 * betroffene Adresse und setzt beim Konto app_metadata.erinnerung_mail_aus –
 * damit bekommt es keine Erinnerungs-Mails mehr. Die Meldung wandert danach
 * (aus Posteingang oder Papierkorb) in den Ordner „Rücklauf“, der Posteingang bleibt sauber.
 * Aus: RUECKLAEUFER_AUS=1. IMAP: IMAP_HOST/IMAP_PORT, sonst SMTP_HOST:993.
 */
import { ImapFlow } from 'imapflow'
import { alleKonten } from './push.js'

const ORDNER = 'Rücklauf'
const kopf = () => ({
  apikey: process.env.SUPABASE_SERVICE_KEY,
  Authorization: `Bearer ${process.env.SUPABASE_SERVICE_KEY}`,
  'Content-Type': 'application/json',
})

/** Empfängeradressen aus einer Bounce-Meldung (DSN oder Klartext). */
export function adressenAus(text) {
  const raus = new Set()
  for (const m of text.matchAll(/^(?:Final|Original)-Recipient:\s*rfc822;\s*<?([^\s>]+@[^\s>]+)>?/gim)) raus.add(m[1].toLowerCase())
  if (!raus.size) {
    const block = text.split(/Original message headers|Diagnostic information/i)[0]
    for (const m of block.matchAll(/[\w.+-]+@[\w-]+(?:\.[\w-]+)+/g)) raus.add(m[0].toLowerCase())
  }
  const eigene = (process.env.SMTP_USER || '').toLowerCase()
  return [...raus].filter((a) => a !== eigene && !/mailer-daemon|postmaster|kasserver\.com$/i.test(a))
}

async function sperren(konto, adresse) {
  await fetch(`${process.env.SUPABASE_URL}/auth/v1/admin/users/${konto.id}`, {
    method: 'PUT', headers: kopf(),
    body: JSON.stringify({ app_metadata: { erinnerung_mail_aus: true, erinnerung_mail_grund: 'ruecklauf ' + new Date().toISOString().slice(0, 10) } }),
  })
  console.log('[ruecklaeufer] gesperrt', adresse)
}

export async function ruecklaeuferPruefen() {
  const client = new ImapFlow({
    host: process.env.IMAP_HOST || process.env.SMTP_HOST,
    port: Number(process.env.IMAP_PORT || 993), secure: true,
    auth: { user: process.env.SMTP_USER, pass: process.env.SMTP_PASS },
    logger: false,
  })
  await client.connect()
  const adressen = new Set()
  const erledigt = []
  try {
    await client.mailboxCreate(ORDNER).catch(() => {})
    for (const box of ['INBOX', 'Papierkorb']) {
      const lock = await client.getMailboxLock(box).catch(() => null)
      if (!lock) continue
      try {
        const uids = await client.search({ from: 'MAILER-DAEMON' }, { uid: true })
        for (const uid of uids || []) {
          const m = await client.fetchOne(uid, { source: true }, { uid: true })
          adressenAus(m?.source?.toString('utf8') ?? '').forEach((a) => adressen.add(a))
        }
        if (uids?.length) {
          await client.messageMove(uids, ORDNER, { uid: true })
          erledigt.push(...uids)
        }
      } finally {
        lock.release()
      }
    }
  } finally {
    await client.logout().catch(() => {})
  }
  if (!adressen.size) return { meldungen: erledigt.length, gesperrt: 0 }
  let gesperrt = 0
  for (const k of await alleKonten()) {
    const a = (k.email || '').toLowerCase()
    if (adressen.has(a) && !k.app_metadata?.erinnerung_mail_aus) {
      await sperren(k, a)
      gesperrt++
    }
  }
  return { meldungen: erledigt.length, gesperrt }
}

/** Einmal beim Serverstart aufrufen. */
export function ruecklaeuferStarten() {
  if (process.env.RUECKLAEUFER_AUS === '1' || !process.env.SMTP_USER || !process.env.SMTP_PASS) return
  const runde = () => ruecklaeuferPruefen()
    .then((r) => r.meldungen && console.log('[ruecklaeufer]', JSON.stringify(r)))
    .catch((f) => console.warn('[ruecklaeufer]', f.message))
  setTimeout(runde, 2 * 60 * 1000).unref?.()
  setInterval(runde, 60 * 60 * 1000).unref?.()
}
