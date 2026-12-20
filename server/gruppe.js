// Gruppenunterricht – TESTMODUS (20.12.2026, für Yulibeth).
// Die Lehrerin wählt Übungen, Claude schreibt daraus einen Leitfaden
// für die 60 Minuten und To-dos für die Schüler. Nur mit Testcode
// (GRUPPE_CODE, Standard „yulibeth“), damit Fremde keine KI-Kosten erzeugen.
import { kiChat, SONNET } from './ki.js'

const CODE = () => process.env.GRUPPE_CODE || 'yulibeth'
const ZEIT = new Map() // ip → [Zeitstempel] – höchstens 40 Aufrufe/Stunde

const SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['antwort', 'leitfaden', 'todos'],
  properties: {
    antwort: { type: 'string', description: 'Kurze Antwort an die Lehrerin im Chat, auf Spanisch, 1–3 Sätze.' },
    leitfaden: {
      type: 'object',
      additionalProperties: false,
      required: ['titel', 'ziel', 'fehlerschwerpunkte', 'material', 'ablauf'],
      properties: {
        titel: { type: 'string' },
        ziel: { type: 'string' },
        fehlerschwerpunkte: { type: 'array', items: { type: 'string' } },
        material: { type: 'array', items: { type: 'string' } },
        ablauf: {
          type: 'array',
          items: {
            type: 'object',
            additionalProperties: false,
            required: ['minuten', 'phase', 'art', 'anleitung', 'beispiele'],
            properties: {
              minuten: { type: 'string', description: 'z. B. "0–5"' },
              phase: { type: 'string' },
              art: { type: 'string', enum: ['calentamiento', 'vocabulario', 'hablar', 'juego de rol', 'gramática', 'corrección', 'cierre'] },
              anleitung: { type: 'string' },
              beispiele: { type: 'array', items: { type: 'string' } },
            },
          },
        },
      },
    },
    todos: {
      type: 'object',
      additionalProperties: false,
      required: ['vorher', 'nachher', 'uebungsblatt'],
      properties: {
        vorher: { type: 'array', items: { $ref: '#/$defs/todo' } },
        nachher: { type: 'array', items: { $ref: '#/$defs/todo' } },
        uebungsblatt: {
          type: 'array',
          items: {
            type: 'object',
            additionalProperties: false,
            required: ['aufgabe_de', 'aufgabe_en', 'zeilen'],
            properties: {
              aufgabe_de: { type: 'string' },
              aufgabe_en: { type: 'string' },
              zeilen: { type: 'array', items: { type: 'string' }, description: 'Sätze/Lücken auf Spanisch, Lücken als ____' },
            },
          },
        },
      },
    },
  },
  $defs: {
    todo: {
      type: 'object',
      additionalProperties: false,
      required: ['de', 'en', 'lektion'],
      properties: {
        de: { type: 'string' },
        en: { type: 'string' },
        lektion: { type: 'string', description: 'ID einer App-Lektion aus der Liste oder leer' },
      },
    },
  },
}

const SYSTEM = `Eres asistente didáctico de Habloo, una app para aprender español (alumnos germanohablantes y angloparlantes).
Ayudas a la profesora a preparar UNA clase grupal online (Google Meet/Zoom) de 60 minutos, 4–8 alumnos del mismo nivel.
Prioridad: que los alumnos HABLEN mucho (parejas, salas pequeñas, juegos de rol), poca teoría.
Devuelve siempre el plan COMPLETO actualizado (no solo cambios):
- leitfaden: en español, para la profesora. "ablauf" suma exactamente 60 minutos (calentamiento → … → cierre), con instrucciones concretas, frases modelo y preguntas reales en "beispiele".
- fehlerschwerpunkte: errores típicos de alumnos alemanes/ingleses en este tema y cómo corregirlos.
- todos.vorher: 2–3 tareas antes de la clase (en la app: lecciones de la lista, vocabulario), en alemán (de) e inglés (en).
- todos.nachher: 2–4 tareas después (repasar, escribir, grabar audio, lección siguiente).
- todos.uebungsblatt: 3–5 ejercicios imprimibles para los alumnos (instrucción en de/en, contenido en español, nivel adecuado).
Usa en "lektion" solo IDs de la lista de ejercicios elegidos (o vacío).
Si la profesora pide cambios en el chat ("más hablar", "más fácil" …), adapta todo el plan y explica brevemente en "antwort" (español).`

// Claude liefert hier manchmal doppelt kodierte Akzente („mÃ¡s“ statt „más“) – reparieren
const reparieren = (x) => typeof x === 'string'
  ? x.replace(/[\u00C2-\u00F4][\u0080-\u00BF]{1,3}/g, (m) => { const t = Buffer.from(m, 'latin1').toString('utf8'); return t.includes('\uFFFD') ? m : t })
  : Array.isArray(x) ? x.map(reparieren)
  : x && typeof x === 'object' ? Object.fromEntries(Object.entries(x).map(([k, v]) => [k, reparieren(v)])) : x

export async function gruppeKi(req, res) {
  try {
    if ((req.body?.code || '') !== CODE()) return res.status(403).json({ error: 'Código de prueba incorrecto.' })
    const ip = req.headers['x-forwarded-for']?.split(',')[0] || req.ip
    const jetzt = Date.now()
    const liste = (ZEIT.get(ip) || []).filter((t) => jetzt - t < 3600e3)
    if (liste.length >= 40) return res.status(429).json({ error: 'Demasiadas solicitudes. Intenta en una hora.' })
    ZEIT.set(ip, [...liste, jetzt])

    const { thema = '', niveau = '', uebungen = [], verlauf = [], plan = null } = req.body
    const kontext = `Tema: ${String(thema).slice(0, 200)}\nNivel: ${String(niveau).slice(0, 20)}\nEjercicios elegidos (id | título | contenido):\n` +
      uebungen.slice(0, 20).map((u) => `- ${u.id} | ${u.titel} | ${String(u.info || '').slice(0, 400)}`).join('\n') +
      (plan ? `\n\nPlan actual (JSON):\n${JSON.stringify(plan).slice(0, 12000)}` : '')
    const messages = [
      { role: 'system', content: SYSTEM },
      { role: 'user', content: kontext + '\n\nCrea el plan de la clase.' },
      ...verlauf.slice(-8).map((m) => ({ role: m.role === 'assistant' ? 'assistant' : 'user', content: String(m.content).slice(0, 2000) })),
    ]
    const r = await kiChat({ messages, response_format: { type: 'json_schema', json_schema: { schema: SCHEMA } } }, SONNET, { maxTokens: 12000 })
    res.json(reparieren(JSON.parse(r.choices[0].message.content)))
  } catch (e) {
    console.error('gruppe/ki', e)
    res.status(500).json({ error: e.message || 'Error' })
  }
}
