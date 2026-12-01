import { GRENZEN } from './grenzen.js'
import { kiChat, HAIKU, claudeFetch } from './ki.js'
/**
 * Bilinguale E-Books für Habloo.
 *
 * Ein E-Book besteht aus Absatzpaaren: links der spanische Text,
 * rechts die deutsche Übersetzung. So kann man lesen und bei jedem
 * Satz nachschauen, ohne das Wörterbuch zu bemühen.
 *
 * Erzeugt werden sie von OpenAI. Der Server ist bewusst die einzige
 * Stelle, die Bücher anlegen darf – sonst könnte man das Monatslimit
 * im Browser einfach umgehen.
 */

const OPENAI_URL = 'https://api.openai.com/v1/chat/completions'
const MODELL = 'gpt-4o-mini'

/** Wie viele Bücher darf ein kostenloser Zugang pro Monat erzeugen? */
export const FREI_PRO_MONAT = 3

// ---------------------------------------------------------------
//  Aufbau der Antwort, den wir von OpenAI erwarten
// ---------------------------------------------------------------
//
// Das Schema haengt von der Zweitsprache ab: Die Beschreibungen
// sagen dem Modell, in welcher Sprache die rechte Spalte steht.
// Als Konstante waere das fuer immer Deutsch.
const schemaFuer = (ziel = 'Deutsch') => ({
  type: 'object',
  properties: {
    titel_es: { type: 'string', description: 'Spanischer Titel' },
    titel_de: { type: 'string', description: `Titel auf ${ziel}` },
    autor: { type: 'string', description: 'Name der Autorin oder des Autors' },
    untertitel_es: { type: 'string', description: 'Kurzer spanischer Untertitel, ein Satz' },
    untertitel_de: { type: 'string', description: `Derselbe Untertitel auf ${ziel}` },
    kapitel: {
      type: 'array',
      description: 'Die Kapitel – jedes kurz und in sich abgeschlossen',
      items: {
        type: 'object',
        properties: {
          label_es: {
            type: 'string',
            description: 'Kurze Einordnung, z. B. "Introducción", "Capítulo 1", "Conclusión"',
          },
          label_de: { type: 'string', description: `Dieselbe Einordnung auf ${ziel}` },
          titel_es: {
            type: 'string',
            description:
              'Die Kernaussage des Kapitels als Überschrift auf Spanisch – eine Aussage, kein Etikett',
          },
          titel_de: { type: 'string', description: `Dieselbe Überschrift auf ${ziel}` },
          text_es: {
            type: 'string',
            description: 'Der Kapiteltext auf Spanisch, 100–150 Wörter, 2–3 Absätze mit \\n\\n getrennt',
          },
          text_de: {
            type: 'string',
            description: `Derselbe Text auf ${ziel}, natürlich formuliert, gleiche Absatzaufteilung`,
          },
        },
        required: ['label_es', 'label_de', 'titel_es', 'titel_de', 'text_es', 'text_de'],
        additionalProperties: false,
      },
    },
    vokabeln: {
      type: 'array',
      description: 'Die 10 wichtigsten Wörter aus dem Text',
      items: {
        type: 'object',
        properties: {
          es: { type: 'string' },
          de: { type: 'string' },
        },
        required: ['es', 'de'],
        additionalProperties: false,
      },
    },
  },
  required: [
    'titel_es', 'titel_de', 'autor', 'untertitel_es', 'untertitel_de', 'kapitel', 'vokabeln',
  ],
  additionalProperties: false,
})

// ---------------------------------------------------------------
//  Erzeugen
// ---------------------------------------------------------------

/**
 * Lässt OpenAI ein bilinguales E-Book schreiben.
 * @param {string} thema  – worum es gehen soll, z. B. "Ein Tag in Barcelona"
 * @param {string} niveau – A1 | A2 | B1 | B2
 */
export async function erzeugeEbook(thema, niveau = 'A2', sprache = 'de') {
  // Die Zweitsprache des Buches: links Spanisch, rechts die Sprache
  // der Oberflaeche. Die Feldnamen im Schema heissen weiterhin
  // "_de" - sie sind ein interner Schluessel, keine Anzeige.
  const ziel = sprache === 'en' ? 'Englisch' : 'Deutsch'
  const schluessel = process.env.ANTHROPIC_API_KEY
  if (!schluessel) throw new Error('Kein KI-Schlüssel hinterlegt.')

  const vorgaben = {
    A1: 'sehr einfache Sätze, nur Präsens, Grundwortschatz; 4 Kapitel',
    A2: 'einfache Sätze, Präsens und einfache Vergangenheit, Alltagswortschatz; 5 Kapitel',
    B1: 'natürliche Sprache, verschiedene Zeiten; 5 Kapitel',
    B2: 'anspruchsvolle Sprache mit Redewendungen; 6 Kapitel',
  }[niveau] ?? 'einfache Sätze; 5 Kapitel'

  const antwort = await claudeFetch(OPENAI_URL, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${schluessel}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      model: MODELL,
      messages: [
        {
          role: 'system',
          content:
            'Du schreibst kurze Sachbuch-Zusammenfassungen im Stil von Blinkist für ' +
            'deutschsprachige Spanischlernende – Lesedauer insgesamt etwa 10 Minuten. ' +
            'Aufbau: eine Einführung ("Introducción"), dann Kapitel, zum Schluss eine ' +
            'knappe Schlussfolgerung ("Conclusión"). Jede Kapitelüberschrift ist eine ' +
            `Kernaussage, kein Etikett. Alles liegt vollständig auf Spanisch UND ` +
            `${ziel} vor; die Fassung auf ${ziel} ist natürlich formuliert, nicht Wort ` +
            'für Wort übersetzt.',
        },
        {
          role: 'user',
          content:
            `Schreibe eine solche Zusammenfassung zum Thema "${thema}" ` +
            `für Sprachniveau ${niveau}: ${vorgaben}, je Kapitel 100–150 Wörter. ` +
            'Existiert zum Thema ein bekanntes Sachbuch, fasse dessen Kernideen ' +
            'zusammen und nenne den echten Autor. Sonst schreibe einen eigenen ' +
            'Ratgebertext und erfinde einen passenden Autorennamen. ' +
            'Wähle zum Schluss die 10 nützlichsten Vokabeln aus dem Text.',
        },
      ],
      response_format: {
        type: 'json_schema',
        json_schema: { name: 'ebook', schema: schemaFuer(ziel), strict: true },
      },
    }),
  })

  if (!antwort.ok) {
    const text = await antwort.text()
    // Häufigste Fälle verständlich machen
    if (antwort.status === 401) throw new Error('Der OpenAI-Schlüssel wird nicht akzeptiert.')
    if (antwort.status === 429) throw new Error('OpenAI-Kontingent erschöpft. Bitte später erneut versuchen.')
    throw new Error(`OpenAI antwortet mit ${antwort.status}: ${text.slice(0, 200)}`)
  }

  const daten = await antwort.json()
  const inhalt = daten.choices?.[0]?.message?.content
  if (!inhalt) throw new Error('OpenAI hat keinen Text geliefert.')

  const buch = JSON.parse(inhalt)
  return { ...buch, niveau, thema }
}

// ---------------------------------------------------------------
//  Themen-Vokabellisten (für den Trainer)
// ---------------------------------------------------------------

const listenSchemaFuer = (ziel = 'Deutsch', anzahl = 12) => ({
  type: 'object',
  properties: {
    begruendung: {
      type: 'string',
      description:
        `Ein bis zwei Sätze auf ${ziel}: Was fiel am bisherigen Wortschatz auf, ` +
        'und warum passen genau diese Wörter als nächster Schritt? ' +
        'Persönlich formuliert, direkte Anrede.',
    },
    thema: {
      type: 'string',
      description: 'Kurzer Name für diese Liste, z. B. "Im Restaurant bestellen"',
    },
    vokabeln: {
      type: 'array',
      // Die Zahl muss zur Bestellung passen: Stand hier fest „12“, lieferte das
      // Modell immer 12 – egal, wie viele verlangt waren.
      description: `${anzahl} nützliche Vokabeln zum Thema`,
      items: {
        type: 'object',
        properties: {
          wort: { type: 'string', description: 'Das spanische Wort, bei Nomen mit Artikel' },
          uebersetzung: { type: 'string', description: `Die ${ziel}e Übersetzung` },
          beispiel: { type: 'string', description: 'Ein kurzer spanischer Beispielsatz' },
        },
        required: ['wort', 'uebersetzung', 'beispiel'],
        additionalProperties: false,
      },
    },
  },
  required: ['begruendung', 'thema', 'vokabeln'],
  additionalProperties: false,
})

/**
 * Vergleichbare Form eines Wortes: klein geschrieben, ohne Artikel
 * und Satzzeichen. So gilt "el menú" als dasselbe Wort wie "Menú".
 */
function wortKern(wort) {
  return String(wort)
    .toLowerCase()
    .replace(/^(el|la|los|las|un|una|unos|unas)\s+/, '')
    .replace(/[¿?¡!.,;:()"]/g, '')
    .trim()
}

/**
 * Beschreibt dem Modell, was die Person schon kann.
 * Die Liste wird gekürzt, damit die Anfrage nicht unnötig groß wird.
 */
function bekanntesAlsHinweis(bekannt) {
  const woerter = [...new Set((bekannt ?? []).map(wortKern).filter(Boolean))]
  if (!woerter.length) return ''

  // Die zuletzt gesammelten Wörter sagen am meisten über den Stand aus
  // Früher nur die letzten 600: Bei großem Wortschatz schlug die KI dann lauter
  // Wörter vor, die es schon gab – am 01.12.2026 kamen so 0 statt 10 an.
  const auswahl = woerter.slice(-4000)
  return (
    `\n\nDiese ${woerter.length} Wörter kennt die Person bereits – nimm KEINES davon ` +
    `noch einmal auf, sondern wähle Wörter, die inhaltlich darauf aufbauen ` +
    `und etwas anspruchsvoller sind:\n${auswahl.join(', ')}`
  )
}

/** Entfernt Vorschläge, die die Person schon kennt oder die doppelt sind. */
function ohneBekannte(vorschlaege, bekannt) {
  const gesperrt = new Set((bekannt ?? []).map(wortKern))
  const gesehen = new Set()

  return (vorschlaege ?? []).filter((v) => {
    const kern = wortKern(v.wort)
    if (!kern || gesperrt.has(kern) || gesehen.has(kern)) return false
    gesehen.add(kern)
    return true
  })
}

/**
 * Lässt OpenAI eine Themen-Vokabelliste zusammenstellen.
 * @param {string}   thema   – z. B. "Restaurant"
 * @param {string[]} bekannt – Wörter, die die Person schon gesammelt hat
 */
// Wortart-Vorgaben für den Generator. 'alle' = gemischt wie bisher.
const WORTART_REGEL = {
  verben:
    'Wähle AUSSCHLIESSLICH Verben, immer im Infinitiv (z. B. "hablar"). ' +
    'Keine Artikel. Nimm die im Alltag nützlichsten.',
  adjektive:
    'Wähle AUSSCHLIESSLICH Adjektive (z. B. "rápido"). Keine Artikel. ' +
    'Nimm häufige, alltagstaugliche.',
  nomen: 'Wähle AUSSCHLIESSLICH Nomen (Substantive), jedes mit seinem Artikel (el/la).',
  alle: 'Mische sinnvoll Nomen (mit Artikel el/la), Verben und Adjektive.',
}

export async function erzeugeVokabelliste(thema, bekannt = [], wortart = 'alle', sprache = 'de') {
  const ziel = sprache === 'en' ? 'Englisch' : 'Deutsch'
  const schluessel = process.env.ANTHROPIC_API_KEY
  if (!schluessel) throw new Error('Kein KI-Schlüssel hinterlegt.')

  // Ohne Thema übernimmt die KI die Auswahl: sie schaut sich den
  // bisherigen Wortschatz an und schlägt den nächsten sinnvollen
  // Schritt vor – etwa passende Verben zu vorhandenen Nomen.
  const automatisch = !thema?.trim()
  const wortartRegel = WORTART_REGEL[wortart] ?? WORTART_REGEL.alle

  const auftrag =
    (automatisch
      ? 'Schau dir den bisherigen Wortschatz an und wähle selbst aus, was als ' +
        'Nächstes am meisten bringt. Achte darauf: Welche Themen tauchen auf? ' +
        'Fehlen zu vorhandenen Nomen die passenden Verben? Fehlen Wörter, die ' +
        'man im Alltag ständig braucht? Wähle ein zusammenhängendes Thema statt ' +
        'wahlloser Einzelwörter.'
      : `Thema: ${thema}`) +
    '\n' + wortartRegel +
    bekanntesAlsHinweis(bekannt)

  // Immer genau ZIEL Wörter. Das Modell schlägt bewusst mehr vor, weil
  // danach alles rausfliegt, was die Person schon kennt – vorher kamen
  // so manchmal nur 1–6 Wörter an. Reicht es nicht, wird mit den
  // aussortierten Wörtern als Sperrliste nachgefragt (max. 3 Runden).
  const ZIEL = 10 // Manuel, 01.12.2026: jede Liste bringt 10 NEUE Wörter – mehr nicht
  let gesammelt = []
  let begruendung = ''
  let gefundenesThema = ''
  const abgelehnt = []

  let quote = bekannt.length > 300 ? 0.6 : 0.85 // erwarteter Anteil wirklich neuer Wörter
  for (let runde = 0; runde < 5 && gesammelt.length < ZIEL; runde++) {
    const fehlen = ZIEL - gesammelt.length
    // So viele bestellen, dass nach dem Aussortieren der bekannten Wörter genug
    // übrig bleibt – gemessen an der Trefferquote der Runde davor.
    const bestellt = Math.min(40, Math.ceil(fehlen / quote) + 2)
    const sperre = [...bekannt, ...gesammelt.map((v) => v.wort), ...abgelehnt]
    const nachschlag = runde
      ? `\n\nNICHT erlaubt (schon vorhanden oder schon vorgeschlagen): ${[
          ...new Set([...gesammelt.map((v) => v.wort), ...abgelehnt]),
        ].join(', ')}`
      : ''
    const ausweichen = runde
      ? '\n\nDie Person kennt zu diesem Thema schon sehr viel. Weiche auf speziellere oder ' +
        'angrenzende Wörter aus, die NICHT unter den bekannten Wörtern stehen.'
      : ''

    const ergebnis = await frageListe(schluessel, auftrag + nachschlag + ausweichen, bestellt, ziel)
    if (!begruendung) begruendung = ergebnis.begruendung ?? ''
    if (!gefundenesThema) gefundenesThema = ergebnis.thema ?? ''

    const neu = ohneBekannte(ergebnis.vokabeln, sperre)
    quote = Math.min(0.9, Math.max(0.25, neu.length / Math.max(1, (ergebnis.vokabeln ?? []).length)))
    const gesperrt = new Set(sperre.map(wortKern))
    for (const v of ergebnis.vokabeln ?? []) if (gesperrt.has(wortKern(v.wort))) abgelehnt.push(v.wort)
    gesammelt = gesammelt.concat(neu)
  }

  return {
    vokabeln: gesammelt.slice(0, ZIEL),
    begruendung,
    thema: gefundenesThema || thema || '',
  }
}

/** Eine einzelne Anfrage an das Modell für eine Themenliste. */
async function frageListe(schluessel, auftrag, anzahl, ziel = 'Deutsch') {
  const antwort = await claudeFetch(OPENAI_URL, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${schluessel}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      model: MODELL,
      messages: [
        {
          role: 'system',
          content:
            `Du stellst Vokabellisten für ${ziel === 'Englisch' ? 'englisch' : 'deutsch'}sprachige Spanischlernende zusammen: ` +
            `genau ${anzahl} Wörter, jedes mit einem kurzen, lebendigen Beispielsatz. ` +
            'Wähle Wörter, die Muttersprachler im Alltag WIRKLICH ständig benutzen – ' +
            'echte, nützliche Wörter, bei denen man denkt "oh ja, das brauche ich". ' +
            'Sortiere nach Nutzen: zuerst die häufigsten, die im echten Gespräch fallen. ' +
            'Gern auch typische Alltagsausdrücke, die in Lehrbüchern fehlen (z. B. "el suelto", ' +
            '"hacer cola"). Nomen IMMER mit Artikel el/la, Verben im Infinitiv. ' +
            'Keine Anglizismen, keine exotischen Fachbegriffe, keine Wortgruppen über 3 Wörter. ' +
            'Keine seltenen, steifen oder lehrbuchhaften Wörter, keine Allerweltswörter ' +
            'wie "y", "de", "el". Jedes Wort genau einmal. Halte dich an die vorgegebene ' +
            'Wortart. Erkläre in der Begründung kurz und persönlich (2 Sätze), warum du ' +
            'gerade diese Auswahl getroffen hast.',
        },
        { role: 'user', content: auftrag },
      ],
      response_format: {
        type: 'json_schema',
        json_schema: { name: 'vokabelliste', schema: listenSchemaFuer(ziel, anzahl), strict: true },
      },
    }),
  })

  if (!antwort.ok) {
    if (antwort.status === 429) throw new Error('OpenAI-Kontingent erschöpft. Bitte später erneut versuchen.')
    throw new Error(`OpenAI antwortet mit ${antwort.status}`)
  }

  const daten = await antwort.json()
  return JSON.parse(daten.choices[0].message.content)
}

/**
 * Wählt aus einem Video-Transkript die lernenswertesten Wörter aus.
 * @param {string}   text    – das Transkript
 * @param {string[]} bekannt – schon gesammelte Wörter
 */
export async function erzeugeVideoVokabeln(text, bekannt = [], sprache = 'de') {
  const ziel = sprache === 'en' ? 'Englisch' : 'Deutsch'
  const schluessel = process.env.ANTHROPIC_API_KEY
  if (!schluessel) throw new Error('Kein KI-Schlüssel hinterlegt.')

  const antwort = await claudeFetch(OPENAI_URL, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${schluessel}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      model: MODELL,
      messages: [
        {
          role: 'system',
          content:
            'Du wählst aus einem spanischen Video-Transkript die 12 Wörter aus, ' +
            'die sich für deutschsprachige Lernende am meisten zu lernen lohnen: ' +
            'häufig gebraucht, alltagstauglich, keine Eigennamen und keine ' +
            'Allerweltswörter wie "y", "de" oder "que". Nomen mit Artikel, ' +
            'Verben im Infinitiv. Der Beispielsatz stammt möglichst aus dem Text.',
        },
        {
          role: 'user',
          content: `Transkript:\n${text.slice(0, 8000)}` + bekanntesAlsHinweis(bekannt),
        },
      ],
      response_format: {
        type: 'json_schema',
        json_schema: { name: 'vokabelliste', schema: listenSchemaFuer(ziel), strict: true },
      },
    }),
  })

  if (!antwort.ok) {
    if (antwort.status === 429) throw new Error('OpenAI-Kontingent erschöpft. Bitte später erneut versuchen.')
    throw new Error(`OpenAI antwortet mit ${antwort.status}`)
  }

  const daten = await antwort.json()
  const vorschlaege = JSON.parse(daten.choices[0].message.content).vokabeln
  return ohneBekannte(vorschlaege, bekannt)
}

// ---------------------------------------------------------------
//  Zugriff auf die Datenbank (mit service_role, umgeht RLS)
// ---------------------------------------------------------------

function supabaseKopf() {
  const key = process.env.SUPABASE_SERVICE_KEY
  return {
    apikey: key,
    Authorization: `Bearer ${key}`,
    'Content-Type': 'application/json',
  }
}

/** Prüft anhand des Anmelde-Tokens, wer gerade fragt. */
export async function nutzerAusToken(token) {
  if (!token) return null

  const antwort = await fetch(`${process.env.SUPABASE_URL}/auth/v1/user`, {
    headers: {
      apikey: process.env.SUPABASE_ANON_KEY,
      Authorization: `Bearer ${token}`,
    },
  })
  if (!antwort.ok) return null

  const nutzer = await antwort.json()
  return nutzer?.id ? nutzer : null
}

/** Zählt, wie viele Bücher dieser Nutzer im laufenden Monat erzeugt hat. */
export async function anzahlDiesenMonat(nutzerId) {
  const monatsAnfang = new Date()
  monatsAnfang.setDate(1)
  monatsAnfang.setHours(0, 0, 0, 0)

  const antwort = await fetch(
    `${process.env.SUPABASE_URL}/rest/v1/ebooks` +
      `?select=id&nutzer_id=eq.${nutzerId}` +
      `&erstellt_am=gte.${monatsAnfang.toISOString()}`,
    { headers: { ...supabaseKopf(), Prefer: 'count=exact' } }
  )

  if (!antwort.ok) return 0
  return (await antwort.json()).length
}

/** Legt ein erzeugtes Buch für den Nutzer ab. */
export async function speichereEbook(nutzerId, buch) {
  const antwort = await fetch(`${process.env.SUPABASE_URL}/rest/v1/ebooks`, {
    method: 'POST',
    headers: { ...supabaseKopf(), Prefer: 'return=representation' },
    body: JSON.stringify({
      nutzer_id: nutzerId,
      titel: buch.titel_es,
      titel_de: buch.titel_de,
      untertitel_es: buch.untertitel_es,
      untertitel_de: buch.untertitel_de,
      autor: buch.autor,
      thema: buch.thema,
      niveau: buch.niveau,
      kapitel: buch.kapitel,
      vokabeln: buch.vokabeln,
      ist_beispiel: false,
    }),
  })

  if (!antwort.ok) {
    throw new Error('Buch konnte nicht gespeichert werden: ' + (await antwort.text()).slice(0, 200))
  }
  return (await antwort.json())[0]
}

// ---------------------------------------------------------------
//  Buch-Generator im Blinkist-Stil (10.11.2026)
// ---------------------------------------------------------------
// Ein echtes Buch (Titel/Autor oder eingefügter Text) → 8 Kapitel,
// jeder Absatz auf Spanisch UND in der Oberflächensprache. Läuft über
// Claude Haiku (server/ki.js). Gespeichert wird nur die Zusammenfassung,
// nie der eingefügte Buchtext.


/** Premium: Fair-Use-Grenze im Monat. Gratis zählt in den KI-Topf. */
export const BUECHER_PREMIUM_PRO_MONAT = GRENZEN.buecherPremiumMonat
/** So viel eingefügter Text geht mit (≈150 Buchseiten). */
export const BUCHTEXT_MAX = GRENZEN.buchtextZeichen

const PAAR = (beschreibung, ziel) => ({
  type: 'object',
  properties: {
    es: { type: 'string', description: `${beschreibung} auf Spanisch` },
    de: { type: 'string', description: `${beschreibung} auf ${ziel}` },
  },
  required: ['es', 'de'],
  additionalProperties: false,
})

const buchSchema = (ziel) => ({
  type: 'object',
  properties: {
    bekannt: { type: 'boolean', description: 'true nur, wenn du das Buch sicher kennst ODER ein Buchtext mitgeliefert wurde' },
    titel: { type: 'string', description: 'Titel des Buches auf Spanisch (so, wie es auf Spanisch erschienen ist)' },
    titel_de: { type: 'string', description: `Titel auf ${ziel} (gängiger Titel der Übersetzung, sonst sinngemäß)` },
    autor: { type: 'string' },
    kurz: PAAR('Ein Satz: worum es im Buch geht', ziel),
    kapitel: {
      type: 'array',
      description: 'Genau 10 Kapitel: 1 Einführung, 8 Kernideen, 1 Fazit',
      items: {
        type: 'object',
        properties: {
          titel: PAAR('Kapitelüberschrift als Aussage, kein Etikett', ziel),
          absaetze: { type: 'array', description: '4–6 Absätze; jeder ein eigener Gedanke (Idee, Beispiel, Anwendung)', items: PAAR('Absatz', ziel) },
          kern: PAAR('Die Kernaussage des Kapitels in einem Satz', ziel),
          vokabeln: {
            type: 'array',
            description: '5 nützliche spanische Wörter aus diesem Kapitel',
            items: {
              type: 'object',
              properties: { wort: { type: 'string' }, uebersetzung: { type: 'string' } },
              required: ['wort', 'uebersetzung'],
              additionalProperties: false,
            },
          },
        },
        required: ['titel', 'absaetze', 'kern', 'vokabeln'],
        additionalProperties: false,
      },
    },
  },
  required: ['bekannt', 'titel', 'titel_de', 'autor', 'kurz', 'kapitel'],
  additionalProperties: false,
})

// Länge je Kapitel nach Niveau (17.11.2026, Manuel: „wie bei Blinkist, nicht nur ein Textabschnitt“)
const KAPITEL_LAENGE = {
  A1: '4 Absätze, zusammen 110–150 Wörter',
  A2: '4–5 Absätze, zusammen 150–200 Wörter',
  B1: '5 Absätze, zusammen 200–260 Wörter',
  B2: '5–6 Absätze, zusammen 240–300 Wörter',
  C1: '5–6 Absätze, zusammen 260–340 Wörter',
}
const NIVEAU_TEXT = {
  A1: 'sehr kurze Sätze, nur Präsens, Grundwortschatz',
  A2: 'kurze Sätze, Präsens und einfache Vergangenheit, Alltagswortschatz',
  B1: 'natürliche Sprache, verschiedene Zeiten, wenige Redewendungen',
  B2: 'anspruchsvolle, flüssige Sprache mit Redewendungen',
  C1: 'Sprache wie in einem echten Sachbuch',
}

/**
 * @param {{ titel: string, text?: string, niveau?: string, sprache?: string }} eingabe
 */
export async function erzeugeBuchZusammenfassung({ titel, text = '', niveau = 'A2', sprache = 'de' }) {
  const ziel = sprache === 'en' ? 'Englisch' : 'Deutsch'
  const auszug = String(text || '').slice(0, BUCHTEXT_MAX).trim()
  const daten = await kiChat({
    messages: [
      {
        role: 'system',
        content:
          'Du schreibst Buchzusammenfassungen im Stil von Blinkist für Spanischlernende. ' +
          `Jeder Absatz steht auf Spanisch und auf ${ziel}; die Fassung auf ${ziel} ist natürlich formuliert, nicht Wort für Wort. ` +
          'Genau 10 Kapitel: eine Einführung, acht Kernideen des Buches, ein Fazit. ' +
          `Je Kapitel ${KAPITEL_LAENGE[niveau] ?? KAPITEL_LAENGE.A2} auf Spanisch – das ist eine Mindestlänge, kürzere Kapitel sind zu dünn. Lieber ein Beispiel mehr erzählen. ` +
          'Jedes Kapitel liest sich wie ein Blink bei Blinkist: die Idee erklären, ein konkretes Beispiel aus dem Buch, was man daraus fürs eigene Leben mitnimmt. ' +
          'Fasse in eigenen Worten zusammen, zitiere keine längeren Passagen aus dem Buch. ' +
          'Erfinde nichts: Kennst du das Buch nicht sicher und liegt kein Buchtext vor, setze bekannt=false, ' +
          'schreibe trotzdem 10 Kapitel nur über das, was der Titel sicher erkennen lässt, und sage das in der Einführung offen.',
      },
      {
        role: 'user',
        content:
          `Buch: ${titel || '(ohne Titel)'}\nNiveau ${niveau}: ${NIVEAU_TEXT[niveau] ?? NIVEAU_TEXT.A2}.` +
          (auszug ? `\n\nBuchtext oder Auszug (Grundlage der Zusammenfassung):\n"""\n${auszug}\n"""` : ''),
      },
    ],
    response_format: { type: 'json_schema', json_schema: { name: 'buch', schema: buchSchema(ziel), strict: true } },
  }, HAIKU, { maxTokens: 20000 }) // mehr lehnt das SDK ohne Streaming ab
  const buch = JSON.parse(daten.choices[0].message.content)
  return { ...buch, niveau, mitText: Boolean(auszug) }
}
