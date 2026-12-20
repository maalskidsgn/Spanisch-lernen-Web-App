// Gruppenunterricht – Testmodus (Lehrerin Yulibeth). Eigene Seite unter /lehrer/,
// nicht Teil der App. Lehrerin: Spanisch. Schüler-Ansicht: Deutsch/Englisch.
import { LEKTIONEN, MODULE } from '../src/lektionen.js'
import { API_URL } from '../src/api.js'
import { db } from '../src/supabase.js'

const $ = (s) => document.querySelector(s)
const esc = (t) => String(t ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c])
const kodiere = (o) => btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '')
const dekodiere = (s) => JSON.parse(decodeURIComponent(escape(atob(s.replace(/-/g, '+').replace(/_/g, '/')))))

// ---------- Übungsbibliothek ----------
const SPRECHTHEMEN = [
  ['A1', 'Hablar de uno mismo', '🙋', 'Presentarse, edad, origen, profesión, aficiones'],
  ['A1', 'Pedir en un bar / restaurante', '🍽️', 'Quisiera…, la cuenta, por favor; menú del día, alergias'],
  ['A1', 'La familia', '👨‍👩‍👧', 'Describir familia, posesivos, árbol genealógico'],
  ['A1', 'Mi día a día', '⏰', 'Rutina, verbos reflexivos, horas'],
  ['A2', 'De compras', '🛍️', 'Tallas, precios, comparar, devolver algo'],
  ['A2', 'Pedir y dar direcciones', '🗺️', 'Imperativo, preposiciones de lugar, transporte'],
  ['A2', 'El fin de semana pasado', '📅', 'Pretérito indefinido: qué hiciste, regulares e irregulares'],
  ['A2', 'Cuando era niño/a', '🧸', 'Pretérito imperfecto: costumbres y descripciones del pasado'],
  ['A2', 'En el médico', '🩺', 'Me duele…, síntomas, consejos con tienes que'],
  ['B1', 'Viajes y anécdotas', '✈️', 'Indefinido vs. imperfecto contando una historia'],
  ['B1', 'Planes y deseos', '🌟', 'Futuro, ojalá + subjuntivo, me gustaría'],
  ['B1', 'Dar opiniones y debatir', '💬', 'Creo que / no creo que + subjuntivo, acuerdo y desacuerdo'],
  ['B2', 'Situaciones hipotéticas', '🤔', 'Si tuviera…, condicional, dilemas'],
  ['B2', 'Actualidad y noticias', '📰', 'Resumir, argumentar, conectores'],
].map(([niveau, titel, emoji, info], i) => ({ id: 'tema-' + (i + 1), niveau, titel, emoji, info, modul: 'temas', art: 'Tema de conversación' }))

const modulVon = (l) => MODULE.find((m) => l.kursNr >= m.von && l.kursNr <= m.bis)?.id || ''
const BIB = [
  ...SPRECHTHEMEN,
  ...LEKTIONEN.map((l) => ({
    id: l.id, niveau: l.niveau || 'A1', titel: l.titel, emoji: l.emoji || '📘', modul: modulVon(l), art: 'Lección de la app',
    info: [l.beschreibung, (l.grammatik || []).join(', '), (l.items || []).slice(0, 8).map((x) => x.es).join(', ')].filter(Boolean).join(' · '),
  })),
]

// ---------- Zustand ----------
const LS = 'habloo-gruppe-test'
const neu = () => ({ thema: '', niveau: 'A2', datum: '', uhrzeit: '18:00', link: '', gewaehlt: [], plan: null, verlauf: [], raum: 'habloo-' + Math.random().toString(36).slice(2, 10) + Date.now().toString(36) })
let st = Object.assign(neu(), JSON.parse(localStorage.getItem(LS) || '{}'))
if (!st.raum) st.raum = neu().raum
const speichern = () => localStorage.setItem(LS, JSON.stringify(st))
const url = new URL(location.href)
if (url.searchParams.get('code')) localStorage.setItem(LS + '-code', url.searchParams.get('code'))
let code = localStorage.getItem(LS + '-code') || ''
let filter = { niveau: 'A2', modul: '', text: '' }
let ansicht = 'lehrer', laedt = false, fehler = ''

// ---------- Lehrerin ----------
const FOTO = '/tutoren/yulibeth.jpg'
const LOGO = `<span class="logo"><span class="logo-badge"><svg viewBox="0 0 44 44"><path d="M8 5h28a6 6 0 0 1 6 6v16a6 6 0 0 1-6 6H19l-8 7v-7H8a6 6 0 0 1-6-6V11a6 6 0 0 1 6-6z" fill="currentColor"/><path d="M22 9.5c1 4 2.1 5.1 6.1 6.1-4 1-5.1 2.1-6.1 6.1-1-4-2.1-5.1-6.1-6.1 4-1 5.1-2.1 6.1-6.1z" fill="#ff6c00"/><circle cx="32.5" cy="12" r="2.1" fill="#ff9a40"/></svg></span>Habloo</span>`
function bibliothek() {
  const t = filter.text.toLowerCase()
  const liste = BIB.filter((u) => (!filter.niveau || u.niveau.startsWith(filter.niveau)) && (!filter.modul || u.modul === filter.modul) && (!t || (u.titel + u.info).toLowerCase().includes(t)))
  return `<div class="karte"><h2><span class="nr">1</span>Biblioteca de ejercicios</h2>
  <div class="reihe">
    <select id="fNiv">${['', 'A1', 'A2', 'B1', 'B2'].map((n) => `<option value="${n}" ${filter.niveau === n ? 'selected' : ''}>${n || 'Todos los niveles'}</option>`).join('')}</select>
    <select id="fMod"><option value="">Todos los temas</option><option value="temas" ${filter.modul === 'temas' ? 'selected' : ''}>💬 Temas de conversación</option>
      ${MODULE.map((m) => `<option value="${m.id}" ${filter.modul === m.id ? 'selected' : ''}>${m.emoji} ${esc(m.titel)}</option>`).join('')}</select>
    <input id="fTxt" placeholder="Buscar… (pasado, comida…)" value="${esc(filter.text)}" style="flex:1">
  </div>
  <p class="hinweis">${liste.length} ejercicios · ${st.gewaehlt.length} elegidos para la clase</p>
  <div class="liste">${liste.slice(0, 200).map((u) => `<div class="ueb ${st.gewaehlt.includes(u.id) ? 'an' : ''}" data-id="${u.id}">
    <span class="em">${u.emoji}</span><div><b>${esc(u.titel)}</b> <span class="chip ${u.modul === 'temas' ? 'o' : ''}">${u.niveau}</span><span class="chip">${u.art}</span><small>${esc(u.info.slice(0, 140))}</small></div><span class="haken">✓</span></div>`).join('')}</div></div>`
}

function stundeKarte() {
  const gew = st.gewaehlt.map((id) => BIB.find((u) => u.id === id)).filter(Boolean)
  return `<div class="karte"><h2><span class="nr">2</span>Tu clase · 60 min · 4–8 alumnos</h2>
  <div class="reihe"><input id="sThema" placeholder="Tema, p. ej. Pedir en un restaurante" value="${esc(st.thema)}" style="flex:2">
  <select id="sNiv">${['A1', 'A2', 'B1', 'B2'].map((n) => `<option ${st.niveau === n ? 'selected' : ''}>${n}</option>`).join('')}</select></div>
  <div class="reihe" style="margin-top:8px"><input id="sDat" type="date" value="${st.datum}"><input id="sZeit" type="time" value="${st.uhrzeit}"><input id="sLink" placeholder="Enlace Meet/Zoom" value="${esc(st.link)}" style="flex:1"></div>
  <h3>Ejercicios elegidos</h3>${gew.length ? `<ul>${gew.map((u) => `<li>${u.emoji} ${esc(u.titel)} <a href="#" data-weg="${u.id}">quitar</a></li>`).join('')}</ul>` : '<p class="hinweis">Elige ejercicios en la biblioteca.</p>'}
  ${!code ? `<div class="reihe" style="margin-top:8px"><input id="sCode" placeholder="Código de prueba"></div>` : ''}
  <div class="reihe" style="margin-top:12px"><button class="knopf" id="erzeugen" ${laedt || !gew.length ? 'disabled' : ''}>${laedt ? '<span class="lade"></span>La IA está preparando…' : st.plan ? '✨ Crear de nuevo' : '✨ Crear guía y tareas con IA'}</button>
  ${st.plan ? '' : ''}<button class="knopf h" id="reset">Nueva clase</button></div>
  ${fehler ? `<p class="fehler">${esc(fehler)}</p>` : ''}</div>`
}

function planKarte() {
  if (!st.plan) return `<div class="karte"><h2><span class="nr">3</span>Guía + tareas</h2><div class="leer"><span class="ic">✨</span>Elige ejercicios y pulsa „Crear“.<br>La IA prepara el desarrollo de los 60 minutos, los errores típicos y las tareas para los alumnos. Después puedes ajustarlo en el chat („más hablar“, „más fácil“…).</div></div>`
  const { leitfaden: l, todos: t } = st.plan
  return `<div class="karte"><h2><span class="nr">✨</span>Ajustar con la IA</h2>
  <div class="chat">${st.verlauf.map((m) => `<div class="msg ${m.role === 'user' ? 'u' : 'a'}">${esc(m.content)}</div>`).join('')}</div>
  <div class="reihe"><input id="chatTxt" placeholder="p. ej. más hablar, más fácil, añade un juego de rol…" style="flex:1"><button class="knopf b" id="chatGo" ${laedt ? 'disabled' : ''}>${laedt ? '<span class="lade"></span>' : 'Enviar'}</button></div>
  <div class="reihe" style="margin-top:8px">${['Más hablar', 'Más fácil', 'Más difícil', 'Más juegos'].map((x) => `<button class="knopf h" data-schnell="${x}">${x}</button>`).join('')}</div></div>
  <div class="karte"><h2><span class="nr">3</span>${esc(l.titel)}</h2><p><b>Objetivo:</b> ${esc(l.ziel)}</p>
  ${l.ablauf.map((a) => `<div class="schritt"><b>${esc(a.minuten)}′</b><div><span class="ph">${esc(a.phase)}</span> <span class="chip">${esc(a.art)}</span><div class="hinweis" style="color:var(--b)">${esc(a.anleitung)}</div>${a.beispiele.length ? `<ul>${a.beispiele.map((b) => `<li>${esc(b)}</li>`).join('')}</ul>` : ''}</div></div>`).join('')}
  <h3>Errores típicos</h3><ul>${l.fehlerschwerpunkte.map((f) => `<li>${esc(f)}</li>`).join('')}</ul>
  <h3>Tareas para los alumnos</h3><p class="hinweis">Antes:</p><ul>${t.vorher.map((x) => `<li>${esc(x.de)}</li>`).join('')}</ul><p class="hinweis">Después:</p><ul>${t.nachher.map((x) => `<li>${esc(x.de)}</li>`).join('')}</ul>
  <div class="reihe" style="margin-top:14px"><button class="knopf" id="pdfL">📄 PDF guía profesora</button><button class="knopf b" id="pdfS">📄 PDF hoja alumnos</button><button class="knopf h" id="teilen">🔗 Copiar enlace alumnos</button><button class="knopf h" id="zuSchueler">👀 Ver como alumno</button><button class="knopf b" id="live">🎥 Iniciar clase en vivo</button></div>
  <p class="hinweis" id="teilenInfo"></p></div>`
}

function hero() {
  const h = new Date().getHours(), gruss = h < 12 ? 'Buenos días' : h < 20 ? 'Buenas tardes' : 'Buenas noches'
  return `<section class="hero"><img src="${FOTO}" alt="Yulibeth"><div><h1 class="titel">${gruss}, <span>Yulibeth</span>.</h1>
  <p class="unter">Prepara tu clase grupal en minutos: elige ejercicios, la IA hace el resto.</p>
  <div class="stats"><span class="stat"><b>${st.gewaehlt.length}</b>ejercicios elegidos</span><span class="stat"><b>${esc(st.niveau)}</b>nivel</span><span class="stat"><b>60</b>min · 4–8 alumnos</span>${st.datum ? `<span class="stat"><b>📅</b>${esc(termin())}</span>` : ''}</div></div></section>`
}

function zeigeLehrer() {
  $('#app').innerHTML = kopf(true) + `<main>${hero()}<div class="raster"><div>${bibliothek()}</div><div>${stundeKarte()}${planKarte()}</div></div></main>`
  binde()
}

function kopf(lehrer) {
  return `<div class="kopf"><div class="links">${LOGO}<span class="tag">${lehrer ? 'Clase grupal · beta' : 'Gruppenstunde'}</span></div>
  ${lehrer ? `<div class="tabs"><button class="${ansicht === 'lehrer' ? 'an' : ''}" data-tab="lehrer">Profesora</button><button class="${ansicht === 'schueler' ? 'an' : ''}" data-tab="schueler">Vista alumno</button></div>` : '<div></div>'}
  <div class="rechts">${lehrer ? `<span>Yulibeth</span><img class="ava" src="${FOTO}" alt="">` : ''}</div></div>`
}

function binde() {
  document.querySelectorAll('[data-tab]').forEach((b) => (b.onclick = () => { ansicht = b.dataset.tab; zeige() }))
  const f = (id, k, ev = 'change') => { const e = $(id); if (e) e['on' + ev] = () => { filter[k] = e.value; zeigeLehrer(); if (k === 'text') { const n = $('#fTxt'); n.focus(); n.setSelectionRange(99, 99) } } }
  f('#fNiv', 'niveau'); f('#fMod', 'modul'); f('#fTxt', 'text', 'input')
  document.querySelectorAll('.ueb').forEach((e) => (e.onclick = () => {
    const id = e.dataset.id
    st.gewaehlt = st.gewaehlt.includes(id) ? st.gewaehlt.filter((x) => x !== id) : [...st.gewaehlt, id]
    if (!st.thema) { const u = BIB.find((x) => x.id === id); st.thema = u.titel; st.niveau = u.niveau.slice(0, 2) }
    speichern(); zeigeLehrer()
  }))
  document.querySelectorAll('[data-weg]').forEach((a) => (a.onclick = (ev) => { ev.preventDefault(); st.gewaehlt = st.gewaehlt.filter((x) => x !== a.dataset.weg); speichern(); zeigeLehrer() }))
  for (const [id, k] of [['#sThema', 'thema'], ['#sNiv', 'niveau'], ['#sDat', 'datum'], ['#sZeit', 'uhrzeit'], ['#sLink', 'link']]) { const e = $(id); if (e) e.onchange = () => { st[k] = e.value; speichern() } }
  const c = $('#sCode'); if (c) c.onchange = () => { code = c.value.trim(); localStorage.setItem(LS + '-code', code) }
  $('#erzeugen') && ($('#erzeugen').onclick = () => frageKi(null))
  $('#reset') && ($('#reset').onclick = () => { if (confirm('¿Empezar una clase nueva?')) { st = neu(); speichern(); zeigeLehrer() } })
  $('#chatGo') && ($('#chatGo').onclick = () => { const t = $('#chatTxt').value.trim(); if (t) frageKi(t) })
  $('#chatTxt') && ($('#chatTxt').onkeydown = (e) => { if (e.key === 'Enter') $('#chatGo').click() })
  document.querySelectorAll('[data-schnell]').forEach((b) => (b.onclick = () => frageKi(b.dataset.schnell)))
  $('#pdfL') && ($('#pdfL').onclick = pdfLehrerin)
  $('#live') && ($('#live').onclick = () => oeffneRaum(st.raum, 'Yulibeth (profesora)', st.plan?.leitfaden.titel || st.thema, true))
  $('#pdfS') && ($('#pdfS').onclick = pdfSchueler)
  $('#teilen') && ($('#teilen').onclick = async () => { const l = schuelerLink(); try { await navigator.clipboard.writeText(l); $('#teilenInfo').textContent = '¡Enlace copiado! ' + l } catch { $('#teilenInfo').textContent = l } })
  $('#zuSchueler') && ($('#zuSchueler').onclick = () => { ansicht = 'schueler'; zeige() })
}

async function frageKi(nachricht) {
  if (!code) { fehler = 'Introduce el código de prueba.'; return zeigeLehrer() }
  laedt = true; fehler = ''
  if (nachricht) st.verlauf.push({ role: 'user', content: nachricht })
  zeigeLehrer()
  try {
    const uebungen = st.gewaehlt.map((id) => BIB.find((u) => u.id === id)).filter(Boolean).map(({ id, titel, info }) => ({ id, titel, info }))
    const r = await fetch(API_URL + '/api/gruppe/ki', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ code, thema: st.thema, niveau: st.niveau, uebungen, verlauf: nachricht ? st.verlauf : [], plan: nachricht ? st.plan : null }),
    })
    const d = await r.json()
    if (!r.ok) throw new Error(d.error || 'Error ' + r.status)
    st.plan = { leitfaden: d.leitfaden, todos: d.todos }
    if (!nachricht) st.verlauf = []
    st.verlauf.push({ role: 'assistant', content: d.antwort })
  } catch (e) {
    fehler = e.message
    if (nachricht) st.verlauf.pop()
  }
  laedt = false; speichern(); zeigeLehrer()
}

// ---------- PDFs (Druckansicht → „Als PDF sichern“) ----------
const DRUCK_CSS = `@page{size:A4;margin:14mm}*{box-sizing:border-box}body{font-family:Nunito,sans-serif;color:#000041;background:#fdf7f1;margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.k{background:#fff;border-radius:18px;padding:14px 18px;margin:0 0 12px;break-inside:avoid;border:1.5px solid #f1e7dc}
.top{background:#000041;color:#fff;border-radius:22px;padding:20px 24px;margin-bottom:14px}.top b{font-size:22px;font-weight:900}.top b span{color:#ff6c00}
.top h1{margin:8px 0 4px;font-size:26px;font-weight:900}.top p{margin:0;opacity:.85}
h2{font-size:16px;margin:0 0 8px;color:#ff6c00;font-weight:900}.s{border-left:4px solid #ff6c00;padding:4px 12px;margin:8px 0}.s b{color:#ff6c00}
ul{margin:4px 0;padding-left:20px}li{margin:2px 0}.chip{font-size:10px;font-weight:800;background:#fdf7f1;border-radius:99px;padding:1px 7px}
.box{display:inline-block;width:13px;height:13px;border:2px solid #ff6c00;border-radius:4px;margin-right:8px;vertical-align:-2px}.z{border-bottom:1.5px dashed #ccc;padding:7px 0}
.fuss{text-align:center;font-size:11px;color:#6b6b85;margin-top:10px}`
function drucke(titel, inhalt) {
  const w = window.open('', '_blank')
  if (!w) return alert('Permite ventanas emergentes para descargar el PDF.')
  w.document.write(`<!doctype html><html><head><meta charset="utf-8"><title>${esc(titel)}</title><link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;800;900&display=swap" rel="stylesheet"><style>${DRUCK_CSS}</style></head><body>${inhalt}<div class="fuss">habloo.de · Clase grupal</div></body></html>`)
  w.document.close()
  w.onload = () => w.document.fonts.ready.then(() => setTimeout(() => w.print(), 300))
}
const termin = (lang = 'es') => st.datum ? new Date(st.datum + 'T' + (st.uhrzeit || '18:00')).toLocaleString(lang, { weekday: 'long', day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' }) : ''
function pdfLehrerin() {
  const { leitfaden: l, todos: t } = st.plan
  drucke('Guía – ' + l.titel, `<div class="top"><b>Hab<span>loo</span></b> · Guía para la profesora<h1>${esc(l.titel)}</h1><p>Nivel ${esc(st.niveau)} · 60 min · 4–8 alumnos ${termin() ? '· ' + esc(termin()) : ''}</p></div>
  <div class="k"><h2>Objetivo</h2>${esc(l.ziel)}${l.material.length ? `<h2 style="margin-top:10px">Material</h2><ul>${l.material.map((m) => `<li>${esc(m)}</li>`).join('')}</ul>` : ''}</div>
  <div class="k"><h2>Desarrollo de la clase</h2>${l.ablauf.map((a) => `<div class="s"><b>${esc(a.minuten)} min</b> · <strong>${esc(a.phase)}</strong> <span class="chip">${esc(a.art)}</span><div>${esc(a.anleitung)}</div>${a.beispiele.length ? `<ul>${a.beispiele.map((b) => `<li>${esc(b)}</li>`).join('')}</ul>` : ''}</div>`).join('')}</div>
  <div class="k"><h2>Errores típicos y corrección</h2><ul>${l.fehlerschwerpunkte.map((f) => `<li>${esc(f)}</li>`).join('')}</ul></div>
  <div class="k"><h2>Tareas de los alumnos</h2><b>Antes de la clase</b><ul>${t.vorher.map((x) => `<li>${esc(x.de)}</li>`).join('')}</ul><b>Después</b><ul>${t.nachher.map((x) => `<li>${esc(x.de)}</li>`).join('')}</ul></div>`)
}
function pdfSchueler(lang = 'de') {
  if (typeof lang !== 'string') lang = 'de'
  const d = schuelerDaten(), en = lang === 'en'
  drucke((en ? 'Worksheet – ' : 'Übungsblatt – ') + d.thema, `<div class="top"><b>Hab<span>loo</span></b> · ${en ? 'Group class' : 'Gruppenstunde'}<h1>${esc(d.thema)}</h1><p>${en ? 'Level' : 'Niveau'} ${esc(d.niveau)} ${d.datum ? '· ' + esc(termin(lang)) : ''}</p></div>
  <div class="k"><h2>${en ? 'Before class' : 'Vor der Stunde'}</h2>${d.vorher.map((x) => `<div><span class="box"></span>${esc(x[lang])}</div>`).join('')}</div>
  ${d.blatt.map((a, i) => `<div class="k"><h2>${i + 1}. ${esc(en ? a.aufgabe_en : a.aufgabe_de)}</h2>${a.zeilen.map((z) => `<div class="z">${esc(z)}</div>`).join('')}</div>`).join('')}
  <div class="k"><h2>${en ? 'After class' : 'Nach der Stunde'}</h2>${d.nachher.map((x) => `<div><span class="box"></span>${esc(x[lang])}</div>`).join('')}</div>`)
}

// ---------- Schüler-Ansicht ----------
const schuelerDaten = () => ({ thema: st.plan?.leitfaden.titel || st.thema, niveau: st.niveau, datum: st.datum, uhrzeit: st.uhrzeit, link: st.link, raum: st.raum,
  vorher: st.plan?.todos.vorher || [], nachher: st.plan?.todos.nachher || [], blatt: st.plan?.todos.uebungsblatt || [] })
const schuelerLink = () => location.origin + location.pathname + '#s=' + kodiere(schuelerDaten())
let sprache = (navigator.language || 'de').startsWith('de') ? 'de' : 'en'

// ---------- Live-Videoraum (Jitsi, direkt auf der Seite) ----------
// Für den Test über meet.jit.si. Für echten Betrieb eigener Jitsi-Server
// (z. B. meet.habloo.de) – dann nur VIDEO_DOMAIN ändern.
const VIDEO_DOMAIN = 'meet.jit.si'
let jitsi = null
function ladeJitsi() {
  if (window.JitsiMeetExternalAPI) return Promise.resolve()
  return new Promise((ok, f) => { const sc = document.createElement('script'); sc.src = `https://${VIDEO_DOMAIN}/external_api.js`; sc.onload = ok; sc.onerror = f; document.head.appendChild(sc) })
}
async function oeffneRaum(raum, name, thema, lehrer) {
  const T = (de, en, es) => (lehrer ? es : sprache === 'en' ? en : de)
  let o = document.getElementById('raum')
  if (!o) { o = document.createElement('div'); o.id = 'raum'; document.body.appendChild(o) }
  o.innerHTML = `<div class="raum-kopf"><div class="links">${LOGO}<span class="live">● LIVE</span><b class="raum-titel">${esc(thema || '')}</b></div>
    <button class="knopf h" id="raumZu">${T('Verlassen', 'Leave', 'Salir')}</button></div><div id="raumVideo"><div class="leer" style="color:#fff">${T('Videoraum wird geladen…', 'Loading video room…', 'Cargando sala…')}</div></div>`
  document.body.style.overflow = 'hidden'
  const zu = () => { jitsi?.dispose(); jitsi = null; o.remove(); document.body.style.overflow = '' }
  $('#raumZu').onclick = zu
  try {
    await ladeJitsi()
    $('#raumVideo').innerHTML = ''
    jitsi = new window.JitsiMeetExternalAPI(VIDEO_DOMAIN, {
      roomName: raum, parentNode: $('#raumVideo'), width: '100%', height: '100%', lang: lehrer ? 'es' : sprache,
      userInfo: { displayName: name },
      configOverwrite: { prejoinPageEnabled: lehrer, disableDeepLinking: true, subject: thema || 'Habloo', startWithAudioMuted: !lehrer },
      interfaceConfigOverwrite: { SHOW_JITSI_WATERMARK: false, MOBILE_APP_PROMO: false },
    })
    jitsi.addListener('readyToClose', zu)
    if (!lehrer) warteraum(o)
  } catch { $('#raumVideo').innerHTML = `<div class="leer" style="color:#fff">${T('Video konnte nicht geladen werden.', 'Could not load video.', 'No se pudo cargar el vídeo.')}</div>` }
}

// ---------- Warteraum: bis die Tutorin im Raum ist ----------
const WARTE_SAETZE = [
  ['¿Qué tal tu semana?', 'Wie war deine Woche?', 'How was your week?'],
  ['Hoy estoy un poco nervioso/a.', 'Heute bin ich ein bisschen nervös.', "I'm a little nervous today."],
  ['¿Puedes repetir, por favor?', 'Kannst du das bitte wiederholen?', 'Can you repeat that, please?'],
  ['¿Cómo se dice … en español?', 'Wie sagt man … auf Spanisch?', 'How do you say … in Spanish?'],
  ['Más despacio, por favor.', 'Langsamer, bitte.', 'Slower, please.'],
]
function warteraum(o) {
  const en = sprache === 'en', T = (de, e) => (en ? e : de)
  const w = document.createElement('div'); w.className = 'warte'
  w.innerHTML = `<div class="warte-innen"><div class="atem"><span></span><span></span><img src="${FOTO}" alt=""></div>
    <h2 class="warte-titel">${T('Yulibeth erscheint gleich', 'Yulibeth will join shortly')}</h2>
    <p class="warte-text">${T('Lehn dich zurück. Sobald deine Tutorin da ist, geht es los – dein Mikro ist noch stumm.', "Sit back and relax. As soon as your tutor arrives, we'll start – your mic is still muted.")}</p>
    <div class="atem-hinweis">${T('Atme mit dem Kreis: ein … und aus …', 'Breathe with the circle: in … and out …')}</div>
    <div class="warte-satz"><small>${T('Zum Aufwärmen', 'Warm-up phrase')}</small><b id="wsEs"></b><span id="wsUe"></span></div>
    <button class="knopf glas" id="wRein">${T('Schon mal in den Raum', 'Enter the room anyway')}</button></div>`
  o.appendChild(w)
  let i = 0
  const satz = () => { const [es, de, e] = WARTE_SAETZE[i++ % WARTE_SAETZE.length]; w.querySelector('#wsEs').textContent = es; w.querySelector('#wsUe').textContent = en ? e : de }
  satz(); const takt = setInterval(satz, 7000)
  const weg = () => { clearInterval(takt); w.classList.add('weg'); setTimeout(() => w.remove(), 600) }
  w.querySelector('#wRein').onclick = weg
  const istTutorin = (n) => /profesora|yulibeth/i.test(n || '')
  jitsi.addListener('participantJoined', (p) => { if (istTutorin(p.displayName)) weg() })
  jitsi.addListener('videoConferenceJoined', async () => { try { const l = await jitsi.getRoomsInfo(); if (l?.rooms?.[0]?.participants?.some((p) => istTutorin(p.displayName))) weg() } catch { /* egal */ } })
}

// ---------- Schüler: Anmeldung mit Habloo-Konto ----------
let sitzung = null
const nameVon = (u) => u?.user_metadata?.name || u?.user_metadata?.full_name || (u?.email || '').split('@')[0] || 'Alumno'
async function pruefeSitzung() { try { sitzung = (await db?.auth.getSession())?.data?.session || null } catch { sitzung = null } }

function zeigeLogin(daten) {
  const en = sprache === 'en', T = (de, e) => (en ? e : de)
  $('#app').innerHTML = kopf(false) + `<main class="schmal"><section class="karte login">
    <div class="login-bild"><img src="${FOTO}" alt=""><span class="punkt"></span></div>
    <h1 class="titel" style="font-size:30px">${T('Willkommen in deiner Gruppe', 'Welcome to your group')}</h1>
    <p class="unter">${T('Melde dich mit deinem Habloo-Konto an, um', 'Sign in with your Habloo account to see')} <b>${esc(daten.thema || '')}</b> ${T('mit Yulibeth zu sehen.', 'with Yulibeth.')}</p>
    <button class="knopf voll weiss" id="lgGoogle"><svg width="18" height="18" viewBox="0 0 48 48"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-7.9l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>${T('Mit Google anmelden', 'Continue with Google')}</button>
    <div class="oder"><span>${T('oder mit E-Mail', 'or with email')}</span></div>
    <input id="lgMail" type="email" placeholder="${T('E-Mail', 'Email')}" autocomplete="email">
    <input id="lgPw" type="password" placeholder="${T('Passwort', 'Password')}" autocomplete="current-password">
    <button class="knopf voll" id="lgGo">${T('Anmelden', 'Sign in')}</button>
    <p class="fehler" id="lgFehler"></p>
    <p class="hinweis">${T('Noch kein Konto?', 'No account yet?')} <a href="/" id="lgNeu">${T('Kostenlos bei Habloo registrieren', 'Sign up for free on Habloo')}</a></p>
  </section></main>`
  const merke = () => localStorage.setItem('habloo-gruppe-ziel', location.href)
  $('#lgNeu').onclick = merke
  $('#lgGoogle').onclick = async () => { merke(); await db.auth.signInWithOAuth({ provider: 'google', options: { redirectTo: location.origin + '/lehrer/' } }) }
  const go = async () => {
    $('#lgFehler').textContent = ''
    const { error } = await db.auth.signInWithPassword({ email: $('#lgMail').value.trim(), password: $('#lgPw').value })
    if (error) return ($('#lgFehler').textContent = T('Anmeldung fehlgeschlagen – E-Mail oder Passwort prüfen.', 'Sign-in failed – check email and password.'))
    await pruefeSitzung(); zeige()
  }
  $('#lgGo').onclick = go
  $('#lgPw').onkeydown = (e) => { if (e.key === 'Enter') go() }
}

function zeigeSchueler(daten, nurSchueler) {
  if (nurSchueler && !sitzung) return zeigeLogin(daten)
  const en = sprache === 'en', T = (de, e) => (en ? e : de)
  const key = 'habloo-gruppe-erledigt-' + (daten.raum || daten.thema || '') + daten.datum
  const erledigt = JSON.parse(localStorage.getItem(key) || '{}')
  const start = daten.datum ? new Date(daten.datum + 'T' + (daten.uhrzeit || '18:00')) : null
  const tag = start ? start.toLocaleDateString(sprache, { weekday: 'long', day: 'numeric', month: 'long' }) : T('Termin folgt', 'Date to be announced')
  const uhr = start ? start.toLocaleTimeString(sprache, { hour: '2-digit', minute: '2-digit' }) : ''
  const diff = start ? start - Date.now() : null
  const bald = diff !== null && diff < 15 * 60e3 && diff > -75 * 60e3
  const countdown = diff === null ? '' : diff > 864e5 ? T(`in ${Math.round(diff / 864e5)} Tagen`, `in ${Math.round(diff / 864e5)} days`)
    : diff > 36e5 ? T(`in ${Math.round(diff / 36e5)} Std.`, `in ${Math.round(diff / 36e5)} h`) : diff > 0 ? T(`in ${Math.round(diff / 6e4)} Min.`, `in ${Math.round(diff / 6e4)} min`) : bald ? T('läuft gerade', 'live now') : T('vorbei', 'finished')
  const alle = daten.vorher.length + daten.nachher.length, fertig = Object.values(erledigt).filter(Boolean).length
  const pct = alle ? Math.round((fertig / alle) * 100) : 0
  const ich = nameVon(sitzung?.user) || T('Schüler', 'Student')
  const todo = (x, k) => `<label class="todo ${erledigt[k] ? 'fertig' : ''}"><input type="checkbox" data-k="${k}" ${erledigt[k] ? 'checked' : ''}><span>${esc(x[sprache])}${x.lektion ? ` <span class="chip o">${T('App-Lektion', 'App lesson')}</span>` : ''}</span></label>`
  $('#app').innerHTML = kopf(!nurSchueler) + `<main class="schmal">
  <div class="reihe" style="justify-content:space-between;margin-bottom:16px"><span class="hinweis">${T('Hallo', 'Hi')} <b style="color:var(--b)">${esc(ich)}</b> 👋</span>
    <div class="tabs klein"><button class="${!en ? 'an' : ''}" data-spr="de">DE</button><button class="${en ? 'an' : ''}" data-spr="en">EN</button></div></div>
  <section class="karte held">
    <div class="wer"><img src="${FOTO}" alt="">${T('Gruppenstunde mit', 'Group class with')} <b>Yulibeth</b></div>
    <p class="gross">${esc(daten.thema || T('Noch kein Thema', 'No topic yet'))}</p>
    <div class="meta"><span>📅 ${esc(tag)}</span>${uhr ? `<span>🕒 ${uhr}</span>` : ''}<span>⏱ 60 Min</span><span>🎯 ${esc(daten.niveau)}</span></div>
    <div class="reihe" style="margin-top:22px;position:relative;z-index:1">
      ${daten.raum ? `<button class="knopf ${bald ? 'puls' : ''}" id="beitreten">🎥 ${T('Live-Stunde beitreten', 'Join live class')}</button>` : ''}
      ${countdown ? `<span class="zaehler">${esc(countdown)}</span>` : ''}
      ${daten.link ? `<a class="knopf glas" href="${esc(daten.link)}" target="_blank" rel="noopener">${T('Ersatz-Link', 'Backup link')}</a>` : ''}
    </div>
  </section>
  <div class="zwei">
    <section class="karte"><div class="reihe" style="justify-content:space-between"><h2 style="margin:0">${T('Deine To-dos', 'Your to-dos')}</h2>
      <div class="ring" style="--p:${pct}"><span>${fertig}/${alle}</span></div></div>
      <h3>${T('Vor der Stunde', 'Before class')}</h3>${daten.vorher.map((x, i) => todo(x, 'v' + i)).join('') || `<p class="hinweis">–</p>`}
      <h3>${T('Nach der Stunde', 'After class')}</h3>${daten.nachher.map((x, i) => todo(x, 'n' + i)).join('') || `<p class="hinweis">–</p>`}
    </section>
    <div>
      ${daten.blatt.length ? `<section class="karte"><h2>📄 ${T('Übungsblatt', 'Worksheet')}</h2><p class="hinweis">${T(`${daten.blatt.length} Übungen zum Ausdrucken oder am Bildschirm.`, `${daten.blatt.length} exercises to print or do on screen.`)}</p><button class="knopf h voll" id="sPdf">${T('Als PDF öffnen', 'Open as PDF')}</button></section>` : ''}
      <section class="karte"><h2>💡 ${T('So läuft die Stunde', 'How it works')}</h2><ul class="tipps">
        <li>${T('Kamera & Mikro an – du sprichst ca. 70 % der Zeit', 'Camera & mic on – you speak ~70% of the time')}</li>
        <li>${T('4–8 Leute auf deinem Niveau', '4–8 people at your level')}</li>
        <li>${T('Fehler sind erwünscht – Yulibeth korrigiert sanft', 'Mistakes welcome – Yulibeth corrects gently')}</li></ul></section>
    </div>
  </div></main>`
  document.querySelectorAll('[data-tab]').forEach((b) => (b.onclick = () => { ansicht = b.dataset.tab; zeige() }))
  document.querySelectorAll('[data-spr]').forEach((b) => (b.onclick = () => { sprache = b.dataset.spr; zeigeSchueler(daten, nurSchueler) }))
  document.querySelectorAll('[data-k]').forEach((c) => (c.onchange = () => { erledigt[c.dataset.k] = c.checked; localStorage.setItem(key, JSON.stringify(erledigt)); zeigeSchueler(daten, nurSchueler) }))
  $('#beitreten') && ($('#beitreten').onclick = () => oeffneRaum(daten.raum, ich, daten.thema, false))
  $('#sPdf') && ($('#sPdf').onclick = () => { const alt = st; st = { ...neu(), niveau: daten.niveau, datum: daten.datum, uhrzeit: daten.uhrzeit, thema: daten.thema, plan: { leitfaden: { titel: daten.thema }, todos: { vorher: daten.vorher, nachher: daten.nachher, uebungsblatt: daten.blatt } } }; pdfSchueler(sprache); st = alt })
}

function zeige() {
  const ziel = localStorage.getItem('habloo-gruppe-ziel')
  if (ziel && !location.hash && sitzung) { localStorage.removeItem('habloo-gruppe-ziel'); location.replace(ziel); return }
  const h = location.hash.match(/#s=(.+)/)
  if (h) { try { return zeigeSchueler(dekodiere(h[1]), true) } catch { /* kaputter Link */ } }
  ansicht === 'schueler' ? zeigeSchueler(schuelerDaten(), false) : zeigeLehrer()
}
pruefeSitzung().then(zeige)
db?.auth.onAuthStateChange((_e, neu) => { const vorher = !!sitzung; sitzung = neu; if (vorher !== !!neu) zeige() })
