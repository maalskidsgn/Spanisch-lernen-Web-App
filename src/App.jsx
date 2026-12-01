import LadeKreis from './LadeKreis.jsx'
import { pausierteSchluessel, MAX_VOKABELN, kontingentLeer, holeKontingent } from './limits.js'
import { pushEinrichten } from './push.js'
import { usePremium, TESTPHASE_ALLES_FREI } from './premium.js'
import { IconSprache, IconFunken, IconLesezeichen, IconMediathek } from './icons.jsx'
import { sichereMerker } from './kontoMerker.js'
import { serieAusVerlauf } from './verlauf.js'
import { ladeListen } from './videoListen.js'
import NavBild from './NavBild.jsx'
import { API_URL } from './api.js'
import { db, holeVideoMitTranskript, supabaseBereit } from './supabase.js'
import { useNutzer } from './auth.js'
import {
  zusammenfuehren,
  speichereVokabeln,
  speichereStatistik,
  speichereFortschritt,
} from './sync.js'
import Login from './Login.jsx'
import NeuesPasswort from './NeuesPasswort.jsx'
import { Impressum, Datenschutz, AGB, KontoLoeschen } from './Recht.jsx'
import LandUndLeute from './LandUndLeute.jsx'
import Gespraech from './Gespraech.jsx'
import BereichsIntro, { BEREICHE, RUNDGANG_REIHE, gesehene } from './Rundgang.jsx'
import Willkommen from './Willkommen.jsx'
import { seitenaufruf } from './messung.js'
import Onboarding from './Onboarding.jsx'
import { BenutzernameWahl } from './Rangliste.jsx'
import MeilensteinMeldung from './MeilensteinMeldung.jsx'
import { neueMeilensteine, meilensteineGleichsetzen, meilensteineStillSetzen, MEILENSTEIN_XP } from './meilensteine.js'
// Pakete, die man geschenkt bekommt – zählen nicht für Meilensteine
const GESCHENKT = new Set(['Grundpaket', 'Startpaket', 'Startgeschenk'])
import { summeWiederholungen } from './aktivitaet.js'
import { ladeBenutzername } from './rangliste.js'
import { zeigeMichAn, verschwinde } from './praesenz.js'
import { kaufMoeglich, kaufVorbereiten, kaufBeenden, istApp } from './kauf.js'
import { baueBrueckenPlayer } from './ytBruecke.js'
import Bezahlen from './Bezahlen.jsx'
import Sprechen from './Sprechen.jsx'
import PremiumDanke from './PremiumDanke.jsx'
import KaufNativ from './KaufNativ.jsx'
import { gleicheGeraetedatenAb } from './geraeteSync.js'
import { merkeGelernt } from './lernkurve.js'
import { gleicheVideosAb, ladeGeloeschteLokal, speichereGeloeschteLokal } from './videoSync.js'
import Feed from './Feed.jsx'
import Logo from './Logo.jsx'
import { useState, useEffect, useRef } from 'react'
import { uebersetzungsAdresse } from './satzUmfeld.js'
import { useTexte, sprache } from './sprache.js'

/** Zieht die YouTube-ID aus einem Link oder gibt eine reine ID zurück. */
function videoIdAusEingabe(eingabe) {
  const text = String(eingabe).trim()
  if (/^[\w-]{11}$/.test(text)) return text
  const treffer = text.match(/(?:v=|youtu\.be\/|embed\/|shorts\/)([\w-]{11})/)
  return treffer ? treffer[1] : null
}
import Trainer from './Trainer.jsx'
import Library from './Library.jsx'
import VocabGenerator from './VocabGenerator.jsx'
import Settings from './Settings.jsx'
import Lessons from './Lessons.jsx'
import Home, { Leitfaden } from './Home.jsx'
import { naechsteLektion, LEKTIONEN } from './lektionen.js'

// Der Name der App – an dieser einen Stelle änderbar
export const APP_NAME = 'Habloo'
import { newEntry, withSrsDefaults, isDue } from './srs.js'
import { neueWoerterZurLektion } from './wissenVokabeln.js'
import {
  ladeSaetzeLokal,
  speichereSaetzeLokal,
  ladeSaetze,
  speichereSaetze,
  neuerSatz,
  satzSchluessel,
} from './saetze.js'
import {
  ladeTexteLokal,
  speichereTexteLokal,
  ladeTexte,
  speichereTexte,
  neuerText,
} from './lesetexte.js'
import { GRUNDPAKET_VERSION, STARTGESCHENK_WOERTER, GRUNDPAKET_SAETZE } from './grundpaket.js'
import { geschenkWoerter, geschenkSaetze, geschenkText, woerterInSprache, saetzeInSprache, textInSprache } from './geschenkSprache.js'
import StartGeschenk from './StartGeschenk.jsx'
import Einrichtung from './Einrichtung.jsx'
import Einfuehrung from './Einfuehrung.jsx'
import EinfuehrungKurz from './EinfuehrungKurz.jsx'
import PremiumPause from './PremiumPause.jsx'
import { AngebotsPopup, AngebotsKasseVorschau, beispielAngebot } from './Angebot.jsx'
import UmfragePopup from './Umfrage.jsx'
import { ladeAngebot, angebotFaellig, angebotGezeigt, ladeUmfrage, umfrageFaellig, umfrageGezeigt, sendeUmfrage } from './aktionen.js'
import RundenAbschluss from './RundenAbschluss.jsx'
import { pauseGezeigt } from './pause.js'
import {
  XP,
  loadProgress,
  serieAufraeumen,
  applyXp,
  xpHeute,
  levelFromXp,
  xpForLevel,
  levelName,
} from './gamification.js'
import { hakeAb } from './tagesplan.js'
import { erfolgston } from './erfolgston.js'
import './App.css'
import LevelEmblem from './LevelEmblem.jsx'
import Flamme from './Flamme.jsx'
import { lebenszeichen } from './lernzeit.js'

// Moderne Icons für die Menüleiste (schlanke SVG-Zeichnungen im Lucide-Stil)
const ICONS = {
  start: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <path d="M3 10.5L12 3l9 7.5" />
      <path d="M5 9.5V21h5v-6h4v6h5V9.5" />
    </svg>
  ),
  trainer: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <rect x="3" y="8" width="13" height="13" rx="2.5" />
      <path d="M8 8V6a2.5 2.5 0 0 1 2.5-2.5h8A2.5 2.5 0 0 1 21 6v8a2.5 2.5 0 0 1-2.5 2.5H16" />
    </svg>
  ),
  bibliothek: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      {/* YouTube-artig: abgerundeter Bildschirm mit Play-Dreieck */}
      <rect x="2.5" y="5" width="19" height="14" rx="4.5" />
      <path d="M10 9.2v5.6l4.8-2.8z" fill="currentColor" />
    </svg>
  ),
  lektionen: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <path d="M22 9.5L12 4.5 2 9.5l10 5 10-5z" />
      <path d="M6 11.8V17c0 1.7 2.7 3 6 3s6-1.3 6-3v-5.2" />
    </svg>
  ),
  mehr: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <circle cx="12" cy="12" r="3" />
      <path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z" />
    </svg>
  ),
}

/**
 * Steht in der Adresse eine der drei Pflichtseiten?
 *
 * Caddy schickt jede unbekannte Adresse an index.html (try_files),
 * deshalb kommt /datenschutz hier ueberhaupt an. Alles andere
 * ergibt null – dann startet die App ganz normal.
 */
const RECHT_ADRESSEN = ['impressum', 'datenschutz', 'agb', 'konto-loeschen']

// Onboarding ausgeblendet (22.10., Manuels Wunsch): Wer sich anmeldet,
// soll sofort in der App stehen statt erst drei Fragen zu beantworten.
// Der ganze Trichter samt Startpaket bleibt fertig im Code – diese
// eine Zeile holt ihn zurueck.
const ONBOARDING_ZEIGEN = false

function rechtAusAdresse() {
  const pfad = window.location.pathname.replace(/^\/+|\/+$/g, '')
  return RECHT_ADRESSEN.includes(pfad) ? pfad : null
}

// Lektions-Fortschritt aus dem Browser-Speicher laden
function loadLessonProgress() {
  try {
    return JSON.parse(localStorage.getItem('lektionen')) || {}
  } catch {
    return {}
  }
}

// Einstellungen aus dem Browser-Speicher laden (mit sinnvollen Standardwerten)
function loadSettings() {
  try {
    return {
      tagesziel: 30,
      erinnerungen: true,
      ...JSON.parse(localStorage.getItem('einstellungen')),
    }
  } catch {
    return { tagesziel: 30, erinnerungen: true }
  }
}

// ---------------------------------------------------------------
//  Wie weit man in einem Video schon gekommen ist (in Prozent)
// ---------------------------------------------------------------
export function ladeVideoFortschritt() {
  try {
    return JSON.parse(localStorage.getItem('videoFortschritt')) || {}
  } catch {
    return {}
  }
}

// Wird beim Abspielen laufend aufgerufen – deshalb nur schreiben,
// wenn sich der Wert um mindestens einen Prozentpunkt geändert hat.
let letzterFortschritt = {}
function merkeFortschritt(videoId, prozent, sekunden) {
  if (letzterFortschritt[videoId] === prozent) return
  letzterFortschritt[videoId] = prozent
  const alle = ladeVideoFortschritt()
  // Prozent fuer die Kachel, Sekunden zum Weiterschauen. Aeltere
  // Eintraege sind nur eine Zahl – die lesen wir weiter unten ab.
  alle[videoId] = { prozent, sekunden: Math.round(sekunden) }
  localStorage.setItem('videoFortschritt', JSON.stringify(alle))
}

/** Wie weit war man in diesem Video? Versteht auch alte Eintraege. */
export function standVon(videoId) {
  const eintrag = ladeVideoFortschritt()[videoId]
  if (typeof eintrag === 'number') return { prozent: eintrag, sekunden: 0 }
  return { prozent: eintrag?.prozent ?? 0, sekunden: eintrag?.sekunden ?? 0 }
}

// Gespeicherte Videos aus dem Browser-Speicher laden
function loadSavedVideos() {
  try {
    return JSON.parse(localStorage.getItem('videos')) || []
  } catch {
    return []
  }
}

// Wörter werden im Browser gespeichert (localStorage), damit sie beim
// nächsten Besuch noch da sind. Status: "neu" (blau), "lernen" (gelb), "gewusst".
function loadVocab() {
  try {
    return JSON.parse(localStorage.getItem('vokabeln')) || {}
  } catch {
    return {}
  }
}

// Der Grammatik-Karteikasten liegt getrennt von den Vokabeln:
// { bausteinId: srsEintrag }. Getrennt, weil die Schluessel sonst
// kollidieren koennten – eine Vokabel "tener" und der Baustein
// "tener" waeren im selben Objekt dasselbe Feld.
function loadBausteine() {
  try {
    return JSON.parse(localStorage.getItem('bausteine')) || {}
  } catch {
    return {}
  }
}

// Macht aus einem Wort eine saubere Kleinschreibung ohne Satzzeichen,
// damit "Hola," und "hola" als dasselbe Wort zählen.
function cleanWord(word) {
  return word.toLowerCase().replace(/[^a-záéíóúüñ]/gi, '')
}

// Lädt die YouTube-Player-API (einmalig). Über sie erfahren wir,
// an welcher Sekunde das Video gerade ist.
let ytApiPromise = null
function loadYouTubeApi() {
  if (!ytApiPromise) {
    ytApiPromise = new Promise((resolve) => {
      if (window.YT?.Player) return resolve(window.YT)
      const tag = document.createElement('script')
      tag.src = 'https://www.youtube.com/iframe_api'
      document.head.appendChild(tag)
      window.onYouTubeIframeAPIReady = () => resolve(window.YT)
    })
  }
  return ytApiPromise
}


/**
 * Fertige Übersetzung einer Mediathek-Zeile für Zeile (09.11.2026).
 * Liegt als public/uebersetzungen/<youtube_id>.<sprache>.json im Build –
 * kostet nichts und ist sofort da. Fehlt sie: null, dann übersetzt der
 * Server wie bisher beim Einschalten.
 */
async function ladeFertigeUebersetzung(id, laenge) {
  try {
    const r = await fetch(`/uebersetzungen/${encodeURIComponent(id)}.${sprache()}.json`)
    if (!r.ok) return null
    const z = await r.json()
    return Array.isArray(z) && z.length === laenge ? z : null
  } catch {
    return null
  }
}

export default function App() {
  const { premium: appPremium, laedt: appPremiumLaedt } = usePremium()
  const t = useTexte()
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [video, setVideo] = useState(null) // { videoId, title, lines }
  const [vocab, setVocab] = useState(loadVocab)
  // Der Satz-Karteikasten liegt getrennt von den Vokabeln: dort steht
  // ein Wort auf der Karte, hier ein ganzer Satz.
  const [saetze, setSaetze] = useState(ladeSaetzeLokal)
  // Die Wissenstexte zum Lesen und Wiederlesen
  const [texte, setTexte] = useState(ladeTexteLokal)
  const [bausteinStand, setBausteinStand] = useState(loadBausteine)
  const [selected, setSelected] = useState(null) // { word, translation, loading }
  const [cardExit, setCardExit] = useState(null) // 'lernen'|'gewusst' – Erfolgs-Animation der Wortkarte
  const [genOpen, setGenOpen] = useState(false) // Vokabelgenerator-Panel offen?
  const [saveOpen, setSaveOpen] = useState(false) // Speichern-Panel offen?
  const [showDe, setShowDe] = useState(false) // deutsche Übersetzung eingeblendet?
  const [deLines, setDeLines] = useState(null) // die übersetzten Zeilen
  const [deLoading, setDeLoading] = useState(false)
  // Warum ein Fehlerzustand: Frueher wurde ein Fehlschlag stumm
  // verschluckt. Der Schalter sprang um, es passierte nichts, und
  // niemand konnte wissen, ob der Dienst hakt oder man selbst etwas
  // falsch gemacht hat. Genau so ist der Google-Ausfall wochenlang
  // unbemerkt geblieben.
  const [deFehler, setDeFehler] = useState('')
  const [activeLine, setActiveLine] = useState(-1) // welche Zeile gerade gesprochen wird
  const [autoScroll, setAutoScroll] = useState(true)
  const [laeuft, setLaeuft] = useState(false) // spielt das Video gerade?
  const [tempo, setTempo] = useState(1) // Abspielgeschwindigkeit
  const [weiterAb, setWeiterAb] = useState(null) // Hinweis "weiter bei ..."
  const [aktuelleArt, setAktuelleArt] = useState('video') // 'video' | 'musik'
  // Kommt der Nutzer von Spotify zurueck (Adresse /spotify?code=...),
  // starten wir gleich im Songs-Bereich – sonst landet er auf der
  // Startseite und der Code wird nie eingeloest.
  const [view, setView] = useState(() =>
    new URLSearchParams(window.location.search).get('code') ? 'videos' : 'start'
  ) // 'start', 'lesen', 'lektionen', 'trainer', 'videos', 'mehr'
  const [savedVideos, setSavedVideos] = useState(loadSavedVideos)
  const [categoryInput, setCategoryInput] = useState('')
  const [progress, setProgress] = useState(() => serieAufraeumen(loadProgress())) // XP, Streak, letzter Lerntag
  const [settings, setSettings] = useState(loadSettings) // Tagesziel, Erinnerungen …
  const [lessonProgress, setLessonProgress] = useState(loadLessonProgress) // welche Lektionen geschafft sind

  // Serie gegen die echten Lerntage prüfen (07.11.): Ist der Verlauf
  // länger als der Zähler, gilt der Verlauf. Nur nach oben – nie
  // kürzen, ältere Serien reichen weiter zurück als der Verlauf.
  useEffect(() => {
    const pruefe = () => {
      const echt = serieAusVerlauf()
      setProgress((p) => {
        const q = serieAufraeumen(p) // gerissene Serie auf 0
        return echt > (q.streak || 0) ? { ...q, streak: echt } : q
      })
    }
    pruefe()
    window.addEventListener('aktivitaet', pruefe)
    window.addEventListener('lernkurve', pruefe)
    return () => {
      window.removeEventListener('aktivitaet', pruefe)
      window.removeEventListener('lernkurve', pruefe)
    }
  }, [])

  const [levelUp, setLevelUp] = useState(null) // welches Level gerade erreicht wurde
  const prevLevelRef = useRef(levelFromXp(loadProgress().xp))

  // ---------- Konto & Abgleich ----------
  const { nutzer, laedt: nutzerLaedt, passwortNeuSetzen, passwortGesetzt } = useNutzer()

  // Push-Benachrichtigungen (14.11.2026): nach der Anmeldung Gerät beim
  // Server anmelden. Bleibt aus, bis VITE_PUSH_AKTIV=1 (siehe push.js).
  useEffect(() => {
    if (!nutzer?.id) return
    pushEinrichten(nutzer.id, (link) => {
      // Erinnerung Tag 1/Tag 3 (15.11.2026): direkt in die nächste offene Lektion
      if (link === '/lektionen') {
        setView('lektionen')
        setErsteLektion(Date.now())
        return
      }
      window.history.pushState({}, '', link)
      window.dispatchEvent(new PopStateEvent('popstate'))
    })
  }, [nutzer?.id])

  // Link aus der Erinnerungs-Mail (?ziel=lektionen, 22.11.2026): direkt in die nächste offene Lektion
  useEffect(() => {
    if (!nutzer?.id) return
    try {
      const u = new URL(window.location.href)
      if (u.searchParams.get('ziel') !== 'lektionen') return
      u.searchParams.delete('ziel'); window.history.replaceState(null, '', u)
      setView('lektionen')
      setErsteLektion(Date.now())
    } catch { /* egal */ }
  }, [nutzer?.id])

  // Das Onboarding laeuft genau EINMAL, und zwar je Konto. Der
  // Schluessel traegt die Nutzerkennung: Wer sich auf demselben
  // Geraet mit einem zweiten Konto anmeldet, ist ein neuer Mensch und
  // bekommt seine eigenen drei Fragen.
  const [onboardingFertig, setOnboardingFertig] = useState(false)
  // Laeuft gerade der Trichter VOR der Anmeldung?
  const [trichterOffen, setTrichterOffen] = useState(false)
  // Welche Pflichtseite ist offen? Bewusst getrennt von `view`:
  // Sie muss auch VOR der Anmeldung erreichbar sein, und dort
  // gibt es `view` noch gar nicht.
  //
  // Die drei Pflichtseiten sind die EINZIGEN mit einer eigenen
  // Adresse. Das ist kein nachtraeglich eingebauter Router, sondern
  // eine Notwendigkeit: Der Play Store verlangt eine oeffentlich
  // aufrufbare Adresse zur Datenschutzerklaerung, und "irgendwo in
  // der App unter Profil" ist keine Adresse. Dasselbe gilt fuer das
  // Impressum, auf das man von aussen verlinken koennen muss.
  const [rechtSeite, setRechtSeite] = useState(rechtAusAdresse)
  // Die Kassenseite – eigene Vollbildseite unter /kasse
  const [kasseOffen, setKasseOffen] = useState(
    () => window.location.pathname.replace(/^\/+|\/+$/g, '') === 'kasse'
  )
  // Der Sprach-Trainer – eigene Seite unter /sprechen
  // Stripe schickt nach der Zahlung mit ?bezahlt=ja zurück
  const [dankeOffen, setDankeOffen] = useState(
    () => new URLSearchParams(window.location.search).get('bezahlt') === 'ja'
  )
  const [sprechenOffen, setSprechenOffen] = useState(
    () => window.location.pathname.replace(/^\/+|\/+$/g, '') === 'sprechen'
  )
  // Jeder Tab beginnt oben, nicht an der Scrollstelle des vorigen.
  useEffect(() => { window.scrollTo(0, 0) }, [view])

  useEffect(() => {
    const auf = () => setSprechenOffen(true)
    window.addEventListener('sprechen-oeffnen', auf)
    return () => window.removeEventListener('sprechen-oeffnen', auf)
  }, [])

  // Bereichs-Einführungen: Welche Infobox ist gerade offen, und läuft
  // der Rundgang (Index in RUNDGANG_REIHE)? null = nichts davon.
  const [intro, setIntro] = useState(null)
  const [rundgangNr, setRundgangNr] = useState(null)

  // Erstes Betreten eines Bereichs: die Infobox einmalig zeigen.
  // Während des Rundgangs übernimmt der die Anzeige selbst.
  useEffect(() => {
    if (rundgangNr !== null) return
    if (view === 'start') return // erklärt der Rundgang, nicht die erste Sitzung
    if (BEREICHE[view] && !gesehene()[view]) setIntro(view)
  }, [view, rundgangNr])

  function starteRundgang() {
    setRundgangNr(0)
    setView(RUNDGANG_REIHE[0])
    setIntro(RUNDGANG_REIHE[0])
  }

  function rundgangWeiter() {
    const naechste = rundgangNr + 1
    if (naechste >= RUNDGANG_REIHE.length) return rundgangEnde()
    setRundgangNr(naechste)
    setView(RUNDGANG_REIHE[naechste])
    setIntro(RUNDGANG_REIHE[naechste])
  }

  function rundgangEnde() {
    setRundgangNr(null)
    setIntro(null)
    setView('start')
  }

  // Der Cookie-Banner haengt neben <App/> im Baum (App steigt fuer
  // Abgemeldete frueh aus), kann also keine Prop bekommen. Deshalb
  // meldet er sich ueber ein Fenster-Ereignis.
  useEffect(() => {
    const auf = (e) => setRechtSeite(e.detail)
    window.addEventListener('recht', auf)
    return () => window.removeEventListener('recht', auf)
  }, [])

  // Adresse und Seite gleich halten – in beide Richtungen.
  //
  // Hin: Wer eine Pflichtseite oeffnet, soll die Adresse in der
  // Leiste sehen und weitergeben koennen.
  // Zurueck: Der Zurueck-Knopf des Browsers muss die Seite schliessen
  // und nicht die ganze App verlassen.
  useEffect(() => {
    const soll = rechtSeite ? '/' + rechtSeite : kasseOffen ? '/kasse' : sprechenOffen ? '/sprechen' : '/'
    if (window.location.pathname !== soll) {
      window.history.pushState({ recht: rechtSeite, kasse: kasseOffen, sprechen: sprechenOffen }, '', soll)
    }
  }, [rechtSeite, kasseOffen, sprechenOffen])

  useEffect(() => {
    const zurueck = () => {
      setRechtSeite(rechtAusAdresse())
      setKasseOffen(window.location.pathname.replace(/^\/+|\/+$/g, '') === 'kasse')
      setSprechenOffen(window.location.pathname.replace(/^\/+|\/+$/g, '') === 'sprechen')
    }
    window.addEventListener('popstate', zurueck)
    return () => window.removeEventListener('popstate', zurueck)
  }, [])

  // Jeden Ansichtswechsel an die Messung melden.
  //
  // Ohne das zaehlte Google genau EINEN Seitenaufruf pro Sitzung:
  // Habloo hat keinen Router, die Adresse in der Leiste aendert sich
  // nie. Wer zwei Stunden durch die App geht, saehe in der Statistik
  // aus wie jemand, der sofort wieder weg ist.
  useEffect(() => {
    seitenaufruf(view)
  }, [view])

  // Das Paket aus dem Trichter überlebt die Anmeldung im Speicher des
  // Geräts. Es MUSS dort liegen und nicht im Zustand: Zwischen "Konto
  // anlegen" und der fertigen Sitzung liegt bei Supabase je nach
  // Einstellung eine Bestätigungs-Mail und ein neuer Seitenaufruf.
  const PAKET_SCHLUESSEL = 'startpaket:offen'

  function merkeOffenesPaket(antworten, paket) {
    try {
      localStorage.setItem(PAKET_SCHLUESSEL, JSON.stringify({ antworten, paket }))
    } catch { /* dann geht das Paket eben verloren, nicht die Anmeldung */ }
  }

  function holeOffenesPaket() {
    try {
      const roh = localStorage.getItem(PAKET_SCHLUESSEL)
      return roh ? JSON.parse(roh) : null
    } catch {
      return null
    }
  }


  useEffect(() => {
    if (!nutzer) return setOnboardingFertig(false)
    let schonDurch = true
    try {
      schonDurch = localStorage.getItem('onboarding:' + nutzer.id) === 'fertig'
      // Konten, die älter als einen Tag sind, haben das Onboarding längst
      // hinter sich – auch wenn dieses Gerät es nicht weiß (09.11.).
      if (!schonDurch && Date.now() - new Date(nutzer.created_at).getTime() > 86400000) {
        schonDurch = true
        localStorage.setItem('onboarding:' + nutzer.id, 'fertig')
        sichereMerker()
      }
    } catch {
      // Kein Speicher (privater Modus): dann lieber durchlassen als
      // jemanden im Onboarding einsperren.
      schonDurch = true
    }

    // Frisch angemeldet und ein Paket aus dem Trichter liegt bereit:
    // einräumen und den Trichter NICHT noch einmal zeigen.
    if (!schonDurch) {
      const offen = holeOffenesPaket()
      if (offen?.paket) {
        onboardingFertigMachen(offen.antworten, offen.paket)
        try { localStorage.removeItem(PAKET_SCHLUESSEL) } catch { /* egal */ }
        return
      }
    }
    setOnboardingFertig(schonDurch)
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [nutzer])

  // Benutzername: einmal nach der Anmeldung fragen (für die Rangliste).
  // "Später" merkt sich das Gerät – dann bleibt das Feld auf dem Start.
  const [nameFragen, setNameFragen] = useState(false)
  // Früher wurde hier einmal nach einem Benutzernamen gefragt. Das
  // hielt die Rangliste leer – wer "Später" tippte, stand nie drin,
  // obwohl er XP sammelte. Jetzt vergibt die Datenbank den Namen
  // beim Anlegen des Profils aus dem Anmeldenamen
  // (supabase-rangliste-automatisch.sql). Ändern geht unter Profil.
  useEffect(() => {
    setNameFragen(false)
  }, [nutzer])

  function nameGefragt() {
    try { localStorage.setItem('benutzername-gefragt:' + nutzer.id, 'ja') } catch { /* egal */ }
    setNameFragen(false)
  }

  function merkeOnboarding() {
    try {
      if (nutzer) localStorage.setItem('onboarding:' + nutzer.id, 'fertig')
      sichereMerker()
    } catch { /* dann gilt es nur fuer diese Sitzung */ }
    setOnboardingFertig(true)
  }

  /**
   * Das Onboarding ist durch: Tagesziel uebernehmen, das Startpaket
   * einraeumen.
   *
   * Die Woerter landen im Trainer, Video und Song in der Mediathek –
   * genau dort, wo sie hingehoeren. Wer gleich danach auf "Trainer"
   * tippt, findet etwas vor, statt einer leeren Seite.
   */
  function onboardingFertigMachen(antworten, paket) {
    if (antworten?.ziel) {
      setSettings((s) => ({ ...s, tagesziel: antworten.ziel }))
    }
    if (paket?.vokabeln?.length) {
      addVocabWords(
        paket.vokabeln.map((w) => ({
          wort: w.wort,
          uebersetzung: w.uebersetzung,
          quelle: 'Startpaket',
        }))
      )
    }
    const neueVideos = [
      paket?.video && { ...paket.video, art: 'video', category: 'Startpaket' },
      paket?.song && { ...paket.song, art: 'musik', category: 'Startpaket' },
    ].filter(Boolean)
    if (neueVideos.length) {
      setSavedVideos((liste) => [
        ...liste,
        ...neueVideos
          .filter((v) => !liste.some((x) => x.videoId === v.videoId))
          .map((v) => ({
            videoId: v.videoId,
            title: v.title,
            category: v.category,
            art: v.art,
            addedAt: Date.now(),
          })),
      ])
    }
    merkeOnboarding()
  }
  const [loginOffen, setLoginOffen] = useState(false)
  const [loginStart, setLoginStart] = useState('anmelden') // womit der Dialog aufgeht
  const [syncStatus, setSyncStatus] = useState('') // '' | 'laeuft' | 'fertig' | Fehlertext
  const angemeldetRef = useRef(null) // verhindert doppeltes Zusammenführen

  // Abgleich nach Fehler von Hand neu anstoßen (Hinweisleiste)
  const [abgleichNr, setAbgleichNr] = useState(0)
  function abgleichNochmal() {
    angemeldetRef.current = null
    setAbgleichNr((n) => n + 1)
  }

  // Nach dem Anmelden: lokale und gespeicherte Daten zusammenführen
  useEffect(() => {
    if (!nutzer || angemeldetRef.current === nutzer.id) return
    angemeldetRef.current = nutzer.id

    let abgebrochen = false
    setSyncStatus('laeuft')

    zusammenfuehren(nutzer.id, {
      vokabeln: vocab,
      stats: progress,
      fortschritt: lessonProgress,
    })
      .then((vereint) => {
        if (abgebrochen) return
        setVocab(vereint.vokabeln)
        // Der Sprung durch den Abgleich ist kein Aufstieg – keine Feier (09.11.)
        prevLevelRef.current = Math.max(prevLevelRef.current, levelFromXp(vereint.stats?.xp ?? 0))
        setProgress((p) => ({ ...p, ...vereint.stats }))
        setLessonProgress(vereint.fortschritt)
        setSyncStatus('fertig')
      })
      .catch((f) => {
        if (!abgebrochen) setSyncStatus('fehler: ' + f.message)
      })

    return () => { abgebrochen = true }
    // Nur an der Nutzer-ID haengen (09.11.): Supabase meldet nach dem Login
    // denselben Nutzer mehrfach neu (Schluessel erneuert). Das brach den
    // laufenden Abgleich ab, ohne ihn neu zu starten – „wird abgeglichen …“
    // blieb ewig stehen, und das Grundpaket kam nie.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [nutzer?.id, abgleichNr])

  // Startgeschenk (vorher Grundpaket): einmal je Konto (bzw. Gast) die 50 wichtigsten Wörter, 10 Sätze und
  // der Text „So lernst du mit Habloo“ – damit Trainer, Sätze und Texte
  // am ersten Tag nicht leer sind. Wer schon 50+ Wörter hat, bekommt
  // nur Sätze und Text. Doppeltes fällt über die Schlüssel weg.
  // Die Übersetzungen kommen in der Sprache der App (geschenkSprache.js).
  useEffect(() => {
    if (nutzer && syncStatus !== 'fertig') return
    const merker = 'grundpaket-' + GRUNDPAKET_VERSION + ':' + (nutzer?.id ?? 'gast')
    try {
      if (localStorage.getItem(merker)) return
    } catch {
      return
    }
    // Kurz warten: Sätze und Texte aus der Datenbank kommen erst nach dem Abgleich
    const zeit = setTimeout(() => {
      try { localStorage.setItem(merker, 'ja') } catch { /* egal */ }
      const sp = sprache()
      setVocab((v) => {
        if (Object.keys(v).length >= 50) return v
        const copy = { ...v }
        for (const w of geschenkWoerter(sp)) {
          const key = w.wort.toLowerCase()
          if (!copy[key]) copy[key] = { ...newEntry(w.uebersetzung, 'Startgeschenk'), status: 'lernen' }
        }
        return copy
      })
      setSaetze((alt) => {
        const neu = { ...alt }
        for (const s of geschenkSaetze(sp)) {
          const key = satzSchluessel(s.satz)
          if (!neu[key]) neu[key] = neuerSatz(s, { thema: 'Startgeschenk' })
        }
        return neu
      })
      setTexte((alt) => (alt['t-grundpaket'] ? alt : { ...alt, 't-grundpaket': neuerText(geschenkText(sp)) }))
      // Das Geschenk löst keine Meilensteine aus (Sera bekam 600 XP für geschenkte Wörter):
      // beim nächsten Prüfen alles Erreichte still eintragen, ohne XP.
      meilensteinAbgleichRef.current = null
      if (nutzer && !einrichtungRef.current && Date.now() - new Date(nutzer.created_at).getTime() < 2 * 86400000) setStartGeschenk(true) // nur mit Konto zeigen, nicht auf der Startseite für Gäste
    }, 2500)
    return () => clearTimeout(zeit)
  }, [nutzer, syncStatus])

  // Das Geschenk folgt der App-Sprache: Wer es noch mit deutscher
  // Übersetzung im Trainer hat und die App auf Englisch nutzt, bekommt
  // die englische – und umgekehrt. Läuft bei jeder Änderung mit, weil
  // Sätze und Texte vom Konto erst nach dem Abgleich eintreffen; ohne
  // Treffer kommt dasselbe Objekt zurück, es passiert also nichts.
  const appSprache = sprache()
  useEffect(() => {
    if (nutzer && syncStatus !== 'fertig') return
    setVocab((v) => woerterInSprache(v, appSprache))
    setSaetze((s) => saetzeInSprache(s, appSprache))
    setTexte((x) => textInSprache(x, appSprache))
  }, [vocab, saetze, texte, nutzer, syncStatus, appSprache])

  // Beim Abmelden wieder auf reinen Browser-Betrieb umstellen
  useEffect(() => {
    if (!nutzer) {
      angemeldetRef.current = null
      setSyncStatus('')
    }
  }, [nutzer])

  // Den Kaufweg der App mit dem Konto verbinden.
  //
  // Die Nutzer-Kennung muss VOR dem ersten Kauf bei RevenueCat
  // stehen: Nur über sie findet die Kaufmeldung später die richtige
  // Zeile in "abos". Wird sie erst beim Kauf gesetzt, hängt der Kauf
  // an einem anonymen Gerät und ist beim Handywechsel verloren.
  useEffect(() => {
    if (!nutzer) {
      kaufBeenden()
      return
    }
    kaufVorbereiten(nutzer.id)
  }, [nutzer])

  // Freunden zeigen, dass man da ist. Braucht den Benutzernamen –
  // ohne den steht man ohnehin in keiner Liste.
  useEffect(() => {
    if (!nutzer) {
      verschwinde()
      return
    }
    let aktiv = true
    ladeBenutzername(nutzer.id).then((n) => {
      if (aktiv && n) zeigeMichAn(n)
    })
    // Nach einem Namenswechsel neu anmelden
    const neu = () => ladeBenutzername(nutzer.id).then((n) => n && zeigeMichAn(n))
    window.addEventListener('benutzername', neu)
    return () => {
      aktiv = false
      window.removeEventListener('benutzername', neu)
    }
  }, [nutzer])

  // Beim Schließen des Tabs sauber abmelden, damit der grüne Punkt
  // bei den Freunden nicht stehen bleibt.
  useEffect(() => {
    const weg = () => verschwinde()
    window.addEventListener('pagehide', weg)
    return () => window.removeEventListener('pagehide', weg)
  }, [])

  const playerRef = useRef(null) // der YouTube-Player
  const lineRefs = useRef([]) // die Zeilen-Elemente, damit wir hinscrollen können
  const textPaneRef = useRef(null) // der scrollbare Text-Kasten

  // Bei jeder Änderung die Vokabeln speichern – im Browser sofort,
  // in der Datenbank kurz verzögert (damit nicht bei jedem Tastendruck
  // eine Anfrage rausgeht)
  // Der Grammatik-Karteikasten wird nur lokal gehalten. Er haengt an
  // den Lektionen, die ohnehin schon synchronisiert werden – und ein
  // eigener Tabellen-Anbau in Supabase waere fuer 55 Zahlenpaare
  // mehr Aufwand als Nutzen.
  useEffect(() => {
    localStorage.setItem('bausteine', JSON.stringify(bausteinStand))
  }, [bausteinStand])

  useEffect(() => {
    localStorage.setItem('vokabeln', JSON.stringify(vocab))

    if (!nutzer || syncStatus !== 'fertig') return // erst nach erfolgreichem Abgleich – sonst überschreibt ein leerer Stand die Datenbank
    const timer = setTimeout(() => {
      speichereVokabeln(nutzer.id, vocab).catch((f) =>
        console.warn(t('apm.vokabelnKonntenNicht'), f.message)
      )
    }, 1500)
    return () => clearTimeout(timer)
  }, [vocab, nutzer, syncStatus])

  // Dasselbe für die Sätze. Die Datenbank-Tabelle gibt es eventuell
  // noch nicht – dann bleibt speichereSaetze() still wirkungslos und
  // der Browser-Speicher ist die einzige Ablage (siehe saetze.js).
  useEffect(() => {
    speichereSaetzeLokal(saetze)

    if (!nutzer || syncStatus !== 'fertig') return // erst nach erfolgreichem Abgleich – sonst überschreibt ein leerer Stand die Datenbank
    const timer = setTimeout(() => {
      speichereSaetze(nutzer.id, saetze).catch(() => {})
    }, 1500)
    return () => clearTimeout(timer)
  }, [saetze, nutzer, syncStatus])

  // Und dasselbe für die Lesetexte.
  useEffect(() => {
    speichereTexteLokal(texte)

    if (!nutzer || syncStatus !== 'fertig') return // erst nach erfolgreichem Abgleich – sonst überschreibt ein leerer Stand die Datenbank
    const timer = setTimeout(() => {
      speichereTexte(nutzer.id, texte).catch(() => {})
    }, 1500)
    return () => clearTimeout(timer)
  }, [texte, nutzer, syncStatus])

  // Beim Anmelden die Sätze vom Konto holen und mit den lokalen
  // zusammenführen – der weiter fortgeschrittene Stand gewinnt.
  useEffect(() => {
    if (!nutzer) return
    let abgebrochen = false
    ladeSaetze(nutzer.id)
      .then((ausDb) => {
        if (!ausDb || abgebrochen) return
        setSaetze((lokal) => {
          const zusammen = { ...ausDb }
          for (const [key, e] of Object.entries(lokal)) {
            const da = zusammen[key]
            // Ohne Gegenstück übernehmen; sonst den neueren Termin behalten
            if (!da || (e.due ?? 0) > (da.due ?? 0)) zusammen[key] = e
          }
          return zusammen
        })
      })
      .catch(() => {})
    return () => {
      abgebrochen = true
    }
  }, [nutzer])

  // Lesetexte vom Konto holen und zusammenführen.
  useEffect(() => {
    if (!nutzer) return
    let abgebrochen = false
    ladeTexte(nutzer.id)
      .then((ausDb) => {
        if (!ausDb || abgebrochen) return
        setTexte((lokal) => ({ ...ausDb, ...lokal }))
      })
      .catch(() => {})
    return () => {
      abgebrochen = true
    }
  }, [nutzer])

  // Gespeicherte Videos im Browser sichern und mit dem Konto abgleichen
  // (vorher nur lokal – auf dem Tablet fehlte die Liste vom Handy).
  // Verschwundene Videos bekommen einen Lösch-Zeitpunkt, damit ein
  // anderes Gerät sie nicht wieder zurückbringt (siehe videoSync.js).
  const vorherigeVideos = useRef(savedVideos)
  const [videosAbgeglichen, setVideosAbgeglichen] = useState(false)
  useEffect(() => {
    localStorage.setItem('videos', JSON.stringify(savedVideos))
    const jetzt = new Set(savedVideos.map((v) => v.videoId))
    const weg = vorherigeVideos.current.filter((v) => !jetzt.has(v.videoId))
    vorherigeVideos.current = savedVideos
    if (weg.length) {
      const geloescht = ladeGeloeschteLokal()
      for (const v of weg) geloescht[v.videoId] = Date.now()
      speichereGeloeschteLokal(geloescht)
    }

    if (!nutzer || !videosAbgeglichen) return
    const timer = setTimeout(() => {
      gleicheVideosAb(nutzer.id, { videos: savedVideos, geloescht: ladeGeloeschteLokal() }).catch((f) =>
        console.warn(t('apm.videosKonntenNicht'), f.message)
      )
    }, 1500)
    return () => clearTimeout(timer)
  }, [savedVideos, nutzer, videosAbgeglichen])

  // Übrige Lerndaten (Einstellungen, Grammatik, Video-Stände, Bücher,
  // "schon belohnt"-Listen …) mit dem Konto abgleichen: beim Start,
  // jede Minute und beim Verlassen der App (siehe geraeteSync.js).
  useEffect(() => {
    if (!nutzer) return
    const abgleich = () =>
      gleicheGeraetedatenAb(nutzer.id).catch((f) => console.warn('Abgleich fehlgeschlagen:', f.message))
    abgleich()
    const takt = setInterval(abgleich, 60000)
    const weg = () => document.visibilityState === 'hidden' && abgleich()
    document.addEventListener('visibilitychange', weg)
    const neuEinlesen = (e) => {
      if (e.detail.includes('einstellungen')) setSettings(loadSettings())
      if (e.detail.includes('bausteine')) setBausteinStand(loadBausteine())
    }
    window.addEventListener('geraetedaten', neuEinlesen)
    // Grundlagen-Trainer (16.11.2026): nach einer Bewertung nicht bis zur
    // nächsten Minute warten, sondern kurz darauf ins Konto sichern
    let bald
    const grundlagenNeu = () => {
      clearTimeout(bald)
      bald = setTimeout(abgleich, 3000)
    }
    window.addEventListener('grundlagen-geaendert', grundlagenNeu)
    return () => {
      clearInterval(takt)
      clearTimeout(bald)
      document.removeEventListener('visibilitychange', weg)
      window.removeEventListener('geraetedaten', neuEinlesen)
      window.removeEventListener('grundlagen-geaendert', grundlagenNeu)
    }
  }, [nutzer])

  // Beim Start/Anmelden: Liste vom Konto holen und vereinen
  useEffect(() => {
    setVideosAbgeglichen(false)
    if (!nutzer) return
    let abgebrochen = false
    gleicheVideosAb(nutzer.id, { videos: loadSavedVideos(), geloescht: ladeGeloeschteLokal() })
      .then((vereint) => {
        if (abgebrochen) return
        speichereGeloeschteLokal(vereint.geloescht)
        vorherigeVideos.current = vereint.videos // vom Konto entfernte sind kein neues Löschen
        setSavedVideos(vereint.videos)
        setVideosAbgeglichen(true)
      })
      .catch((f) => console.warn(t('apm.videosKonntenNicht2'), f.message))
    return () => {
      abgebrochen = true
    }
  }, [nutzer])

  // Einstellungen sichern
  useEffect(() => {
    localStorage.setItem('einstellungen', JSON.stringify(settings))
  }, [settings])

  // Lektions-Fortschritt sichern
  useEffect(() => {
    localStorage.setItem('lektionen', JSON.stringify(lessonProgress))
  }, [lessonProgress])

  // Ein anderes Gerät hat mehr XP gespeichert (16.11.2026): übernehmen,
  // statt beim nächsten Speichern wieder den kleineren Stand zu schicken.
  useEffect(() => {
    const hoeher = (e) => {
      const d = e.detail || {}
      setProgress((p) => {
        if (!(d.xp > (p.xp ?? 0))) return p
        const neuerTag = d.letzterTag && (!p.lastActive || d.letzterTag > p.lastActive)
        return { ...p, xp: d.xp, ...(neuerTag ? { lastActive: d.letzterTag, streak: d.serie ?? p.streak } : {}) }
      })
    }
    window.addEventListener('statistik-hoeher', hoeher)
    return () => window.removeEventListener('statistik-hoeher', hoeher)
  }, [])

  // Statistik (XP, Level, Serie) in der Datenbank nachziehen
  useEffect(() => {
    if (!nutzer || syncStatus !== 'fertig') return // erst nach erfolgreichem Abgleich – sonst überschreibt ein leerer Stand die Datenbank
    const timer = setTimeout(() => {
      speichereStatistik(nutzer.id, {
        xp: progress.xp,
        level: levelFromXp(progress.xp),
        streak: progress.streak,
        // Der Fortschritt heißt lastActive, nicht lastDay – bis 29.10. ging
        // hier immer null raus, und die Rangliste buchte die XP vom
        // letzten Lerntag beim nächsten Öffnen auf den neuen Tag.
        lastDay: progress.lastActive,
        xpToday: xpHeute(progress),
      }).catch((f) => console.warn(t('apm.statistikNichtGesichert'), f.message))
    }, 1500)
    return () => clearTimeout(timer)
  }, [progress, nutzer, syncStatus])

  // Eine Lektion wurde abgeschlossen: merken und die Wörter der Lektion
  // in den Vokabeltrainer übernehmen (Status "Lernen")
  function lektionGeschafft(lektion) {
    setLessonProgress((p) => ({ ...p, [lektion.id]: { fertig: true } }))
    if (nutzer) {
      speichereFortschritt(nutzer.id, lektion.id).catch((f) =>
        console.warn(t('apm.lektionNichtGesichert'), f.message)
      )
    }
    setVocab((v) => {
      const copy = { ...v }
      for (const item of lektion.items) {
        const key = item.es.toLowerCase()
        if (!copy[key]) {
          copy[key] = {
            ...newEntry(item.de, 'Lektion: ' + lektion.titel),
            status: 'lernen',
          }
        }
      }
      return copy
    })
    // Dazu die Beispielwörter aus „Gut zu wissen“ (17.11.2026, Manuel): Wörter und kurze
    // Wendungen der Lektion, die noch nicht im Trainer stehen. Lädt die Liste nach.
    const mitLektion = { ...vocab, ...Object.fromEntries(lektion.items.map((i) => [i.es.toLowerCase(), true])) }
    neueWoerterZurLektion(lektion, mitLektion)
      .then((neu) => {
        if (!neu.length) return
        setVocab((v) => {
          const copy = { ...v }
          for (const w of neu) {
            const key = w.wort.toLowerCase()
            if (!copy[key]) copy[key] = { ...newEntry(w.uebersetzung, (sprache() === 'en' ? 'Good to know: ' : 'Gut zu wissen: ') + lektion.titel), status: 'lernen' }
          }
          return copy
        })
      })
      .catch(() => {})
  }

  // Fortschritt (XP & Streak) sichern und Level-Aufstieg erkennen
  useEffect(() => {
    localStorage.setItem('fortschritt', JSON.stringify(progress))
    const level = levelFromXp(progress.xp)
    if (level > prevLevelRef.current) setLevelUp(level)
    prevLevelRef.current = level
  }, [progress])

  // Level-Up-Feier nach ein paar Sekunden automatisch ausblenden
  useEffect(() => {
    if (!levelUp) return
    const timer = setTimeout(() => setLevelUp(null), 3200)
    return () => clearTimeout(timer)
  }, [levelUp])

  // XP gutschreiben (pflegt automatisch auch die Tagesserie)
  // Mit `text` poppt zusätzlich eine "+N XP"-Meldung auf – für Belohnungen,
  // die sonst still ins Konto wandern würden (Video-Minuten, neue Wörter).
  const [xpMeldung, setXpMeldung] = useState(null)
  function addXp(amount, text) {
    setProgress((p) => applyXp(p, amount))
    if (text && amount > 0) setXpMeldung({ punkte: amount, text, key: Date.now() + Math.random() })
  }

  // Videos gucken lohnt sich: je volle Minute Wiedergabe gibt es XP.
  // Gezählt wird nur, solange das Video wirklich läuft (Pause/Spulen zählt nicht);
  // angefangene Sekunden bleiben für die nächste Minute stehen.
  const videoSekunden = useRef(0)
  //
  // Fehler bis 29.10.: Wechselte man mitten im Video auf "Start", verschwand
  // der Player ohne Pause-Meldung – `laeuft` blieb true und die Minuten
  // zählten im Hintergrund weiter. Deshalb jetzt bei jedem Takt prüfen:
  // Lese-Ansicht offen, Seite sichtbar, Player meldet wirklich "spielt".
  useEffect(() => {
    if (!laeuft || view !== 'lesen') return
    const takt = setInterval(() => {
      let spielt = false
      try {
        const p = playerRef.current
        spielt = p?.getIframe?.()?.isConnected && p.getPlayerState?.() === 1
      } catch { /* Player schon abgebaut */ }
      if (!spielt || document.hidden) return
      videoSekunden.current += 1
      lebenszeichen() // Video läuft: zählt als Lernzeit, auch ohne Tippen
      if (videoSekunden.current >= 60) {
        videoSekunden.current -= 60
        addXp(XP.VIDEO_MINUTE, 'Video-Minute')
        merkeGelernt('video') // für die Lernkurve
      }
    }, 1000)
    return () => clearInterval(takt)
  }, [laeuft, view])

  // Beim Verlassen der Lese-Ansicht gilt das Video als angehalten
  useEffect(() => {
    if (view !== 'lesen') setLaeuft(false)
  }, [view])

  // Wenn ein Video geladen wurde: YouTube-Player erstellen
  useEffect(() => {
    if (!video) return
    let cancelled = false

    // Was beim Start passieren soll - fuer beide Wege gleich
    const ereignisse = {
      // Damit der Pause-Knopf immer das richtige Symbol zeigt –
      // auch wenn direkt im Player geklickt wird (1 = läuft)
      onStateChange: (e) => setLaeuft(e.data === 1),
      onReady: (e) => {
        setLaeuft(false)
        setTempo(1)
        // Dort weitermachen, wo man aufgehoert hat. Nur wenn man
        // wirklich mittendrin war: Die ersten 10 Sekunden lohnen
        // sich nicht, und ab 95 % faengt man lieber neu an.
        const { prozent, sekunden } = standVon(video.videoId)
        if (sekunden > 10 && prozent < 95) {
          e.target.seekTo(sekunden, true)
          setWeiterAb(sekunden)
          setTimeout(() => setWeiterAb(null), 4000)
        }
      },
    }

    // In der App ueber die Seite auf habloo.de, im Browser direkt.
    //
    // YouTube weist seit Juli 2025 jede Einbettung ohne gueltigen
    // Referer ab ("Fehler 153"). Eine App laedt ihre Oberflaeche
    // lokal, hat also keinen - deshalb dort der Umweg ueber eine
    // Seite, die wirklich auf habloo.de liegt. Im Browser stimmt der
    // Referer ohnehin, da bleibt der direkte Weg.
    if (istApp()) {
      playerRef.current = baueBrueckenPlayer('yt-player', {
        videoId: video.videoId,
        events: ereignisse,
      })
      return () => {
        cancelled = true
        playerRef.current?.destroy?.()
        playerRef.current = null
        setActiveLine(-1)
      }
    }

    loadYouTubeApi().then((YT) => {
      if (cancelled) return
      playerRef.current = new YT.Player('yt-player', {
        videoId: video.videoId,
        playerVars: { rel: 0 },
        events: ereignisse,
      })
    })
    return () => {
      cancelled = true
      playerRef.current?.destroy?.()
      playerRef.current = null
      setActiveLine(-1)
    }
  }, [video])

  // Alle 300ms nachschauen, wo das Video gerade ist,
  // und die passende Textzeile aktiv setzen
  useEffect(() => {
    if (!video) return
    const timer = setInterval(() => {
      const player = playerRef.current
      if (!player?.getCurrentTime) return
      const t = player.getCurrentTime()
      // Die letzte Zeile finden, die schon angefangen hat
      let idx = -1
      for (let i = 0; i < video.lines.length; i++) {
        if (video.lines[i].start <= t) idx = i
        else break
      }
      setActiveLine(idx)

      // Fortschritt merken, damit die Video-Kachel zeigt, wie weit man ist
      const dauer = player.getDuration?.() ?? 0
      if (dauer > 0) {
        merkeFortschritt(video.videoId, Math.min(100, Math.round((t / dauer) * 100)), t)
      }
    }, 300)
    return () => clearInterval(timer)
  }, [video])

  // Wenn sich die aktive Zeile ändert: den Text-Kasten sanft dorthin scrollen
  // (nur den Kasten, nicht die ganze Seite)
  useEffect(() => {
    if (!autoScroll || activeLine < 0) return
    const box = textPaneRef.current
    if (!box) return

    // Die Zeile direkt aus dem DOM holen statt über eine gespeicherte
    // Referenz: React setzt Inline-Referenzen bei jedem Neuzeichnen
    // kurz auf null, und genau dann lief dieser Effekt ins Leere.
    const el = box.children[activeLine]
    if (!el) return

    const ziel = Math.max(0, el.offsetTop - box.clientHeight / 2 + el.clientHeight / 2)

    // Sanft hingleiten – aber selbst gesteuert. Große Sprünge (etwa beim
    // Öffnen mittendrin) macht der Code sofort, kleine Schritte von Zeile
    // zu Zeile gleiten in ~300 ms.
    const start = box.scrollTop
    const weg = ziel - start
    if (Math.abs(weg) < 2) return
    if (Math.abs(weg) > 1200) {
      box.scrollTop = ziel
      return
    }

    const beginn = performance.now()
    const dauer = 300
    let abgebrochen = false

    function schritt(jetzt) {
      if (abgebrochen) return
      const anteil = Math.min(1, (jetzt - beginn) / dauer)
      // weiches Ein- und Ausgleiten
      const weich = anteil < 0.5 ? 2 * anteil * anteil : 1 - (-2 * anteil + 2) ** 2 / 2
      box.scrollTop = start + weg * weich
      if (anteil < 1) requestAnimationFrame(schritt)
    }
    requestAnimationFrame(schritt)

    // Läuft die nächste Zeile an, bricht die alte Bewegung ab
    return () => { abgebrochen = true }
  }, [activeLine, autoScroll])

  // Holt das Transkript zu einem Link oder einer Video-ID.
  // Erst wird in der Habloo-Mediathek nachgesehen (schnell und überall
  // verfügbar); nur wenn das Video dort fehlt, wird YouTube gefragt.
  async function fetchTranscript(input, art = 'video') {
    setLoading(true)
    setError('')
    setVideo(null)
    setSelected(null)
    setDeLines(null) // Übersetzung gehört zum alten Video
    setShowDe(false)

    try {
      // 1) Mediathek
      const id = videoIdAusEingabe(input)
      if (id && supabaseBereit) {
        const treffer = await holeVideoMitTranskript(id).catch(() => null)
        if (treffer?.transkript?.length) {
          setVideo({
            videoId: treffer.youtube_id,
            title: treffer.titel,
            lines: treffer.transkript.map((z) => ({
              text: z.text,
              start: z.start,
              end: z.start + (z.dauer ?? 0),
            })),
          })
          // Die deutsche Fassung liegt fertig in der Datenbank – dadurch
          // lässt sie sich ohne Wartezeit ein- und ausblenden.
          // Nur für Deutsch – englische Nutzer bekamen hier vorher die deutsche Fassung.
          if (sprache() === 'de' && treffer.transkript_de?.length === treffer.transkript.length) {
            setDeLines(treffer.transkript_de)
          } else {
            // Sonst die fertig abgelegte Übersetzung aus public/uebersetzungen (09.11.)
            const laenge = treffer.transkript.length
            ladeFertigeUebersetzung(treffer.youtube_id, laenge).then((z) => z && setDeLines(z))
          }
          return
        }
      }

      // 2) Sonst auswärts holen. Das kostet Guthaben, deshalb prüft
      //    der Server hier das Tageskontingent – dafür muss er
      //    wissen, wer fragt.
      const { data: sitzung } = supabaseBereit
        ? await db.auth.getSession()
        : { data: null }
      const zugang = sitzung?.session?.access_token

      const res = await fetch(
        API_URL +
          '/api/transcript?url=' + encodeURIComponent(input) +
          (art === 'musik' ? '&art=musik' : '') + '&sprache=' + sprache(),
        zugang ? { headers: { Authorization: 'Bearer ' + zugang } } : undefined
      )
      const text = await res.text()
      let data
      try {
        data = JSON.parse(text)
      } catch {
        throw new Error(
          t('apm.diesesVideoIst') +
          t('apm.transkriptDienstIst')
        )
      }
      if (res.status === 402) kontingentLeer('video')
      if (!res.ok) throw new Error(data.error)
      setVideo(data)
      holeKontingent() // 1 Gratis-Video/Monat: Anzeige angleichen
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  // ---------- Steuerung des YouTube-Players ----------

  /** Startet oder pausiert das Video. */
  function spielPause() {
    const p = playerRef.current
    if (!p) return
    // 1 = läuft (YouTube-Zustandscode)
    if (p.getPlayerState?.() === 1) p.pauseVideo()
    else p.playVideo()
  }

  /** Springt um einige Sekunden vor oder zurück. */
  function springe(sekunden) {
    const p = playerRef.current
    if (!p?.getCurrentTime) return
    p.seekTo(Math.max(0, p.getCurrentTime() + sekunden), true)
  }

  /** Ändert die Abspielgeschwindigkeit (langsamer = leichter zu verstehen). */
  function setzeTempo(wert) {
    playerRef.current?.setPlaybackRate?.(wert)
    setTempo(wert)
  }

  // Beim Lesen eines Videos die Navigation ausblenden
  useEffect(() => {
    const liest = view === 'lesen' && Boolean(video)
    document.body.classList.toggle('liest-video', liest)
    return () => document.body.classList.remove('liest-video')
  }, [view, video])

  // Aus der Mediathek öffnen. "art" unterscheidet Song von Video –
  // damit ein Song später auch wieder unter Songs auftaucht.
  function openVideo(videoId, art = 'video') {
    hakeAb('video') // Schritt im Tagesplan erledigt
    setView('lesen')
    setAktuelleArt(art)
    fetchTranscript('https://www.youtube.com/watch?v=' + videoId, art)
  }

  // Eingefügter YouTube-Link aus dem Videobereich
  function openUrl(link) {
    setView('lesen')
    fetchTranscript(link)
  }

  // Übersetzung ein-/ausschalten – beim ersten Mal werden alle Zeilen
  // auf einen Schlag vom Server übersetzt und dann wiederverwendet
  async function toggleUebersetzung() {
    if (showDe) { setDeFehler(''); return setShowDe(false) }
    setShowDe(true)
    if (deLines || deLoading || !video) return
    setDeLoading(true)
    setDeFehler('')
    try {
      const res = await fetch(API_URL + '/api/translate-batch', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ lines: video.lines.map((l) => l.text), sprache: sprache() }),
      })
      const data = await res.json()
      if (!res.ok) throw new Error(data.error || t('ap9.serverAntwortet', { status: res.status }))
      setDeLines(data.uebersetzungen)
    } catch (f) {
      setDeFehler(f.message)
    } finally {
      setDeLoading(false)
    }
  }

  // Vokabeln von außen (z.B. aus einer Buchzusammenfassung) in den Trainer legen.
  // status: standardmäßig "lernen"; aus dem Chat kann ein Wort auch gleich
  // als "gewusst" abgelegt werden ("Kenne ich").
  // Schnell-Übersetzer (16.11.2026): ein übersetzter Satz landet im Satztrainer
  function addSatz({ satz, uebersetzung }) {
    const key = satzSchluessel(satz)
    setSaetze((alt) => (alt[key] ? alt : { ...alt, [key]: neuerSatz({ satz, uebersetzung }, { thema: sprache() === 'en' ? 'Looked up' : 'Nachgeschlagen' }) }))
  }

  function addVocabWords(woerter, status = 'lernen') {
    // XP je wirklich neuem Wort (doppelte und schon bekannte zählen nicht)
    const neu = new Set(woerter.map((w) => w.wort.toLowerCase()).filter((k) => k && !vocab[k]))
    if (neu.size) addXp(XP.WORT_NEU * neu.size, neu.size === 1 ? t('ap9.wortHinzugefuegt') : t('ap9.woerterHinzugefuegt', { zahl: neu.size }))
    setVocab((v) => {
      const copy = { ...v }
      for (const w of woerter) {
        const key = w.wort.toLowerCase()
        if (!copy[key]) {
          copy[key] = { ...newEntry(w.uebersetzung, w.quelle), status }
        }
      }
      return copy
    })
  }

  // Aktuelles Video mit Kategorie in der Mediathek speichern
  function saveVideo() {
    if (!video) return
    setSavedVideos((list) => [
      ...list.filter((v) => v.videoId !== video.videoId),
      {
        videoId: video.videoId,
        title: video.title,
        category: categoryInput.trim(),
        art: aktuelleArt,
        addedAt: Date.now(),
      },
    ])
  }

  const currentSaved = video && savedVideos.find((v) => v.videoId === video.videoId)

  // Wenn man ein Wort anklickt: Übersetzung holen und Wort als "neu" merken
  async function clickWord(rawWord, umfeld) {
    const word = cleanWord(rawWord)
    if (!word) return
    setSelected({ word, translation: '…', loading: true })

    // Wort merken, falls es noch nicht bekannt ist – mit dem Videotitel als Quelle,
    // damit man im Trainer sieht, aus welchem Video/Song das Wort stammt.
    // XP gibt es erst, wenn man das Wort mit "Lernen" wirklich aufnimmt
    // (sonst kassiert man still beim Antippen und sieht nur "+2").
    setVocab((v) => (v[word] ? v : { ...v, [word]: newEntry('', video?.title) }))

    try {
      const res = await fetch(uebersetzungsAdresse(API_URL, word, umfeld))
      const data = await res.json()
      // Fehler NICHT in eine Uebersetzung verwandeln. Bis zum 23.08.
      // stand hier `data.translation || '(keine Übersetzung gefunden)'`
      // – und dieser Satz wurde als Bedeutung GESPEICHERT. Vier Woerter
      // in Manuels Wortschatz standen deshalb mit einer Fehlermeldung
      // als Uebersetzung im Trainer.
      if (!res.ok || !data.translation) {
        throw new Error(data.error || t('apm.derUebersetzungsdienstAntwortet'))
      }
      const translation = data.translation
      setSelected({ word, translation, fehler: '', loading: false })
      setVocab((v) => ({
        ...v,
        [word]: { ...(v[word] || newEntry('', video?.title)), translation },
      }))
    } catch (f) {
      // Das Wort bleibt gemerkt – aber ohne erfundene Bedeutung. Man
      // kann sie im Trainer selbst nachtragen, und beim naechsten
      // Antippen wird es erneut versucht.
      setSelected({ word, translation: '', fehler: f.message, loading: false })
    }
  }

  // "Lernen" oder "Gewusst" geklickt: Status setzen, XP feiern,
  // Erfolgs-Animation zeigen und die Karte danach sanft ausblenden
  function setStatus(word, status) {
    if (cardExit) return // Animation läuft gerade schon
    const entry = vocab[word]
    // XP gibt es nur, wenn sich der Status wirklich ändert (kein Doppelt-Kassieren)
    let earned = 0
    if (entry && entry.status !== status) {
      setVocab((v) => ({ ...v, [word]: { ...v[word], status } }))
      earned = status === 'gewusst' ? XP.SCHON_GEWUSST : entry.status === 'neu' ? XP.WORT_NEU : XP.SAMMELN
      addXp(earned)
    }
    erfolgston() // kurzer Erfolgsklang wie bei Babbel
    setCardExit({ status, earned })
    setTimeout(() => {
      setSelected(null)
      setCardExit(null)
    }, 1100) // so lange dauert die Erfolgs-Animation
  }

  // Klick auf die Zeit einer Zeile: Video an diese Stelle springen lassen
  function jumpTo(seconds) {
    playerRef.current?.seekTo?.(seconds, true)
  }

  const gelernt = Object.values(vocab).filter((v) => v.status === 'gewusst').length
  // Wie viele Vokabeln sind gerade zum Üben fällig? (für das rote Punkt-Badge im Tab)
  // Gratis: pausierte Vokabeln (über 500) zählen nicht als fällig (09.11.)
  const pausiertApp = pausierteSchluessel(vocab, MAX_VOKABELN, appPremium || TESTPHASE_ALLES_FREI, 'addedAt')
  const faellig = Object.entries(vocab).filter(([k, v]) => !pausiertApp.has(k) && isDue(withSrsDefaults(v))).length

  // ---------- Meilensteine ----------
  // Nach jeder Änderung an den Zählern nachsehen, ob eine Stufe
  // dazugekommen ist. Beim allerersten Mal wird nur gleichgesetzt,
  // ohne XP – sonst regnet es beim Update XP für alte Arbeit.
  const [neueAbzeichen, setNeueAbzeichen] = useState([])
  const meilensteinAbgleichRef = useRef(null)
  const [startGeschenk, setStartGeschenk] = useState(false)
  // Einrichtungs-Animation: einmal direkt nach der Registrierung (Konto
  // jünger als ein Tag), zum Ansehen jederzeit mit ?einrichtung (12.11.).
  const [einrichtung, setEinrichtung] = useState(() => {
    try { return new URLSearchParams(window.location.search).has('einrichtung') } catch { return false }
  })
  const einrichtungRef = useRef(false)
  const [ersteLektion, setErsteLektion] = useState(0) // > 0: Lektionen öffnen sofort die erste offene Lektion
  // Einführungs-Lektion (15.11.2026): Neue Konten gehen ZUERST einmal durch
  // die ganze App, danach kommt die Einrichtungs-Animation mit dem
  // Startgeschenk und dann Lektion 1 (Reihenfolge 16.11., Manuel).
  // 'neu' = dieser Ablauf (auch ?einfuehrung zum Testen), 'rundgang' = aus
  // dem Leitfaden erneut angesehen → danach zurück zum Start.
  // Kurz-Einführung: seit 24.11.2026 (von Manuel abgesegnet) die Einführung für alle Neuen.
  // Die lange Tour gibt es weiter als „Rundgang“ im Profil.
  const einfuehrungKurz = true
  const einfuehrungZielRef = useRef('lektion')
  // Premium-Pause (pause.js): pause = Funktion, die danach die Lektion startet; ?werbung zeigt sie zur Ansicht
  const [pause, setPause] = useState(null)
  const [pauseVorschau, setPauseVorschau] = useState(() => { try { const p = new URLSearchParams(window.location.search); return p.has('werbung') ? p.get('werbung') || 'ja' : false } catch { return false } })
  // Nur zur Ansicht mit Beispieldaten: ?angebot=50|30 (&kasse) und ?umfrage=1|2|3|4|danke
  const [entwurf, setEntwurf] = useState(() => { try { const p = new URLSearchParams(window.location.search); return p.has('angebot') ? { art: p.has('kasse') ? 'kasse' : 'angebot', rabatt: p.get('angebot') === '30' ? 30 : 50 } : p.has('umfrage') ? { art: 'umfrage', start: p.get('umfrage') === 'danke' ? 'danke' : Math.max(0, (Number(p.get('umfrage')) || 1) - 1) } : null } catch { return null } })
  const [einfuehrungOffen, setEinfuehrungOffen] = useState(() => {
    try { return new URLSearchParams(window.location.search).has('einfuehrung') ? 'neu' : false } catch { return false }
  })
  // Angebote und Umfragen vom Server (aktionen.js) – ohne App-Update schaltbar.
  // Pop-ups nur auf der Startseite, nie mitten im Lernen, je Sitzung höchstens eines.
  const [angebot, setAngebot] = useState(null)
  const [angebotOffen, setAngebotOffen] = useState(false)
  const [umfrage, setUmfrage] = useState(null)
  const aktionGezeigt = useRef(false)
  useEffect(() => {
    if (!nutzer?.id) { setAngebot(null); return }
    let weg = false
    ladeAngebot().then((a) => { if (!weg) setAngebot(a) })
    return () => { weg = true }
  }, [nutzer?.id])
  useEffect(() => {
    if (!nutzer?.id || appPremiumLaedt || view !== 'start' || kasseOffen || einfuehrungOffen || pause || pauseVorschau || entwurf || aktionGezeigt.current) return
    const uhr = setTimeout(async () => {
      if (aktionGezeigt.current) return
      if (angebot && !appPremium && angebotFaellig(angebot)) {
        aktionGezeigt.current = true
        angebotGezeigt(angebot)
        setAngebotOffen(true)
        return
      }
      const u = await ladeUmfrage()
      if (u && !aktionGezeigt.current && (progress.xp ?? 0) >= u.abXp && umfrageFaellig(u)) {
        aktionGezeigt.current = true
        setUmfrage(u)
      }
    }, 1800)
    return () => clearTimeout(uhr)
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [nutzer?.id, angebot, appPremium, appPremiumLaedt, view, kasseOffen, einfuehrungOffen, pause])
  function einfuehrungZu(ziel) {
    const warNeu = einfuehrungOffen === 'neu'
    einfuehrungZielRef.current = ziel === 'erkunden' ? 'erkunden' : 'lektion'
    setEinfuehrungOffen(false)
    try {
      if (nutzer) localStorage.setItem('einfuehrung:' + nutzer.id, 'fertig')
      const u = new URL(window.location.href)
      if (u.searchParams.has('einfuehrung')) { u.searchParams.delete('einfuehrung'); window.history.replaceState(null, '', u) }
    } catch { /* egal */ }
    if (warNeu) {
      einrichtungRef.current = true
      setEinrichtung(true) // die Animation mit dem Startgeschenk
    } else if (einfuehrungKurz && ziel === 'lektion') { setView('lektionen'); setErsteLektion(Date.now()) } else setView('start')
  }
  useEffect(() => {
    if (!nutzer) return
    try {
      const k = 'einrichtung:' + nutzer.id
      if (localStorage.getItem(k)) return
      localStorage.setItem(k, 'ja')
      if (Date.now() - new Date(nutzer.created_at).getTime() < 86400000) {
        einrichtungRef.current = true
        setEinfuehrungOffen('neu') // erst die Einführung, dann die Einrichtung
      }
    } catch { /* ohne Speicher keine Animation */ }
  }, [nutzer])
  function einrichtungZu(trainer) {
    einrichtungRef.current = true
    setEinrichtung(false)
    setStartGeschenk(false)
    try {
      const u = new URL(window.location.href)
      if (u.searchParams.has('einrichtung')) { u.searchParams.delete('einrichtung'); window.history.replaceState(null, '', u) }
    } catch { /* egal */ }
    // Nach der Einrichtung direkt in die erste Lektion (Einführung lief davor)
    if (trainer) setView('trainer')
    else if (einfuehrungKurz && einfuehrungZielRef.current === 'erkunden') setView('start')
    else {
      setView('lektionen')
      setErsteLektion(Date.now())
    }
  }
  useEffect(() => {
    const werte = {
      // Geschenkte Pakete (Grund-/Startpaket) zählen nicht: Sonst kam gleich
      // nach dem Anmelden „50 Wörter geschafft“ für Wörter, die man nie gelernt hat.
      woerter: Object.values(vocab).filter((w) => !GESCHENKT.has(w?.source)).length,
      texte: Object.values(texte).reduce((n, t) => n + (t.gelesen ?? 0), 0),
      saetze: Object.values(saetze).filter((s) => !GESCHENKT.has(s?.thema)).length,
      lektionen: Object.keys(lessonProgress).filter(
        (id) => lessonProgress[id]?.fertig && !id.startsWith('station-')
      ).length,
      streak: progress.streak ?? 0,
      wiederholungen: summeWiederholungen(),
    }
    // Angemeldet: erst nach dem Abgleich prüfen. Was beim ersten Prüfen
    // danach schon erreicht ist, kam vom Konto (anderes Gerät, frühere
    // Sitzung) und wird still eingetragen – sonst gab es nach jedem
    // Anmelden alle Meldungen samt XP noch einmal (09.11.).
    if (nutzer && syncStatus !== 'fertig') return
    if (meilensteinAbgleichRef.current !== (nutzer?.id ?? 'gast')) {
      meilensteinAbgleichRef.current = nutzer?.id ?? 'gast'
      meilensteineStillSetzen(werte)
      return
    }
    if (meilensteineGleichsetzen(werte)) return
    const neu = neueMeilensteine(werte)
    if (neu.length) {
      addXp(MEILENSTEIN_XP * neu.length)
      setNeueAbzeichen(neu)
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [vocab, texte, saetze, lessonProgress, progress.streak, nutzer, syncStatus])

  // Level-Fortschritt für die Anzeige oben berechnen
  const level = levelFromXp(progress.xp)
  const levelStartXp = xpForLevel(level)
  const nextLevelXp = xpForLevel(level + 1)
  // Alle Kategorien, die schon vergeben wurden – für die Schnellauswahl
  const vorhandeneKategorien = [
    ...new Set([...ladeListen(), ...savedVideos.map((v) => v.category).filter(Boolean)]),
  ].sort()

  const levelPercent = Math.round(
    ((progress.xp - levelStartXp) / (nextLevelXp - levelStartXp)) * 100
  )

  // Pflichtseiten zuerst: Impressum, Datenschutz und AGB muessen auch
  // ohne Konto erreichbar sein – sonst stehen sie hinter der Anmeldung,
  // und genau das waere der Fehler.
  if (rechtSeite) {
    const zu = () => setRechtSeite(null)
    if (rechtSeite === 'impressum') return <Impressum onZurueck={zu} />
    if (rechtSeite === 'datenschutz') return <Datenschutz onZurueck={zu} />
    if (rechtSeite === 'agb') return <AGB onZurueck={zu} />
    if (rechtSeite === 'konto-loeschen') return <KontoLoeschen onZurueck={zu} />
  }

  // Test ohne Konto (?einfuehrung): Die Einrichtung danach auch vor dem
  // Zugangs-Tor zeigen – mit Konto läuft sie normal über die App.
  if (einrichtung && !nutzer && !nutzerLaedt) {
    return (
        <Einrichtung
          app="Habloo"
          woerter={STARTGESCHENK_WOERTER}
          saetze={GRUNDPAKET_SAETZE.length}
          lektionen={LEKTIONEN.length}
          onFertig={() => einrichtungZu(false)}
          onTrainer={() => einrichtungZu(true)}
        />
    )
  }

  // ---------- Einführungs-Lektion: Vollbild, ohne Tab-Leiste ----------
  // Steht VOR dem Zugangs-Tor: Mit ?einfuehrung lässt sie sich auch ohne
  // Konto ansehen (zum Testen; die KI-Liste nimmt dann die Beispielliste).
  if (entwurf) {
    const zu = () => setEntwurf(null)
    if (entwurf.art === 'kasse') return <AngebotsKasseVorschau angebot={beispielAngebot(entwurf.rabatt)} onZurueck={zu} />
    if (entwurf.art === 'umfrage') return <UmfragePopup start={entwurf.start} onFertig={zu} />
    return <AngebotsPopup angebot={beispielAngebot(entwurf.rabatt)} onKasse={() => setEntwurf({ ...entwurf, art: 'kasse' })} onSpaeter={zu} />
  }
  if (pauseVorschau) {
    const zu = () => { setPauseVorschau(false); try { const u = new URL(window.location.href); u.searchParams.delete('werbung'); window.history.replaceState(null, '', u) } catch { /* egal */ } }
    // ?werbung=runde: ganzer Ablauf zum Ansehen – Rundenende, dann die Pause, dann weiter
    if (pauseVorschau === 'runde') return <RundenAbschluss vorschauPause quote={80} titel="Runde geschafft!" chips={[{ wert: '8 / 10', text: 'gewusst' }, { wert: '+40', text: 'XP', xp: true }]} knoepfe={[{ text: 'Nächste Runde', onClick: zu }, { text: 'Zurück', zweit: true, onClick: zu }]} />
    return <PremiumPause onWeiter={zu} onKasse={zu} />
  }
  if (einfuehrungOffen && !nutzerLaedt) {
    return (
      <>
        <MeilensteinMeldung liste={neueAbzeichen} onFertig={() => setNeueAbzeichen([])} />
        {einfuehrungKurz && einfuehrungOffen !== 'rundgang' ? <EinfuehrungKurz onFertig={einfuehrungZu} /> : <Einfuehrung
          onFertig={einfuehrungZu}
          rundgang={einfuehrungOffen === 'rundgang'}
          onAddVocab={addVocabWords}
          addXp={addXp}
          vocab={vocab}
          navLabels={{ start: t('nav.start'), lektionen: t('nav.lektionen'), trainer: t('nav.trainer'), mediathek: t('nav.youtube'), profil: t('nav.profil') }}
        />}
      </>
    )
  }

  // ---------- Zugang: ohne Konto geht es nicht weiter ----------
  if (supabaseBereit && !nutzer) {
    // Solange noch geprüft wird, ob eine Sitzung besteht: nichts zeigen,
    // damit die Willkommensseite nicht kurz aufblitzt
    if (nutzerLaedt) return <div className="app app-laedt" />

    // key sorgt dafür, dass der Dialog bei jedem Öffnen frisch
    // startet – sonst bliebe der zuletzt gewählte Modus stehen.
    const anmeldung = loginOffen && (
      <Login
        key={loginStart}
        startModus={loginStart}
        onSchliessen={() => setLoginOffen(false)}
      />
    )

    // Der Trichter läuft VOR der Anmeldung. Wer die drei Fragen
    // beantwortet hat, sieht sein Startpaket und ERST DANN das
    // Anmeldefenster – über dem Paket, nicht statt seiner. Das ist
    // der ganze Trick: Man legt kein Konto "für nichts" an, sondern
    // um etwas zu behalten, das schon da ist.
    if (ONBOARDING_ZEIGEN && trichterOffen) {
      return (
        <>
          <Onboarding
            kontoNoetig
            onFertig={(antworten, paket) => {
              merkeOffenesPaket(antworten, paket)
              setLoginStart('registrieren')
              setLoginOffen(true)
            }}
            onUeberspringen={() => setTrichterOffen(false)}
          />
          {anmeldung}
        </>
      )
    }

    return (
      <>
        <Willkommen
          onRecht={setRechtSeite}
          onStarten={() => {
            // Direkt zur Anmeldung statt erst durch drei Fragen –
            // wer starten will, soll starten (22.10.).
            if (ONBOARDING_ZEIGEN) return setTrichterOffen(true)
            setLoginStart('registrieren')
            setLoginOffen(true)
          }}
          onAnmelden={() => { setLoginStart('anmelden'); setLoginOffen(true) }}
        />
        {anmeldung}
      </>
    )
  }

  // ---------- Das Onboarding: genau einmal, direkt nach dem Konto ----------
  // Es steht NACH dem Zugangs-Tor: Ohne Konto gaebe es niemanden, dem
  // man das Startpaket zuordnen koennte. Und vor der App, weil die
  // drei Fragen ihre Antworten sofort brauchen – das Tagesziel gilt ab
  // dem ersten Bildschirm.
  if (ONBOARDING_ZEIGEN && nutzer && !onboardingFertig) {
    return (
      <Onboarding
        onFertig={onboardingFertigMachen}
        onUeberspringen={merkeOnboarding}
      />
    )
  }

  const meldung = (
    <>
      <MeilensteinMeldung liste={neueAbzeichen} onFertig={() => setNeueAbzeichen([])} />
      {einrichtung && (
        <Einrichtung
          app="Habloo"
          woerter={STARTGESCHENK_WOERTER}
          saetze={GRUNDPAKET_SAETZE.length}
          lektionen={LEKTIONEN.length}
          onFertig={() => einrichtungZu(false)}
          onTrainer={() => einrichtungZu(true)}
        />
      )}
      {startGeschenk && !einrichtung && (
        <StartGeschenk
          woerter={STARTGESCHENK_WOERTER.length}
          onZu={() => setStartGeschenk(false)}
          onAnsehen={() => { setStartGeschenk(false); setView('trainer') }}
        />
      )}
    </>
  )

  if (nutzer && nameFragen) {
    return <BenutzernameWahl nutzerId={nutzer.id} onFertig={nameGefragt} />
  }


  // ---------- Der Feed: Vollbild, ohne Tab-Leiste ----------
  // Eine Karte je Bildschirm – da störte eine Menüleiste am unteren
  // Rand beim Wischen und würde die Karte beschneiden.
  if (view === 'feed') {
    return (
      <Feed
        onZurueck={() => setView('start')}
        onAddVocab={addVocabWords}
        vocab={vocab}
        addXp={addXp}
      />
    )
  }

  // ---------- Der Sprach-Trainer: eigene Seite ohne Tab-Leiste
  if (sprechenOffen) {
    return <Sprechen onZurueck={() => setSprechenOffen(false)} addXp={addXp} onAddVocab={addVocabWords} />
  }

  if (dankeOffen) {
    return (
      <PremiumDanke
        onWeiter={() => {
          setDankeOffen(false)
          window.history.replaceState(null, '', window.location.pathname)
          window.dispatchEvent(new CustomEvent('premium-neu'))
        }}
      />
    )
  }

  // ---------- Die Kasse: eine eigene Seite, keine Karte in den
  // Einstellungen. Wer bezahlt, soll sehen, was er kauft – und keine
  // Tab-Leiste danebenhaben, die zum Wegklicken einlädt.
  if (kasseOffen) {
    // In der App muss der Kauf ueber Apple bzw. Google laufen - beide
    // verlangen das fuer digitale Inhalte. Im Browser auf habloo.de
    // bleibt Stripe erlaubt.
    const Kasse = kaufMoeglich() ? KaufNativ : Bezahlen
    return (
      <Kasse
        angebot={appPremium ? null : angebot}
        onAbbrechen={() => setKasseOffen(false)}
        onFertig={() => {
          setKasseOffen(false)
          // Die Premium-Anzeige haengt an "abos" - nach dem Kauf
          // einmal neu fragen, sonst steht dort noch "kein Premium".
          window.dispatchEvent(new CustomEvent('premium-neu'))
        }}
      />
    )
  }

  return (
    <div className="app">
      {/* Nach dem Klick in der Passwort-Mail: erst neues Passwort, dann App */}
      {passwortNeuSetzen && <NeuesPasswort onFertig={passwortGesetzt} />}

      {/* Abzeichen erreicht – liegt über allem, wie der Level-Aufstieg */}
      {meldung}

      {/* Feier-Einblendung beim Level-Aufstieg */}
      {xpMeldung && (
        <span key={xpMeldung.key} className="spiel-xp" onAnimationEnd={() => setXpMeldung(null)}>
          +{xpMeldung.punkte} XP · {xpMeldung.text}
        </span>
      )}
      {levelUp && (
        <div className="levelup-overlay" onClick={() => setLevelUp(null)}>
          <div className={'levelup-card' + (levelUp >= 100 ? ' levelup-sol' : '')}>
            <div className="levelup-emoji"><LevelEmblem level={levelUp} groesse={levelUp >= 100 ? 150 : 96} /></div>
            <h2>{t('ap9.levelErreicht', { zahl: levelUp })}</h2>
            <p>{t('ap9.duBistJetzt', { level: levelName(levelUp) })}</p>
          </div>
        </div>
      )}

      {angebotOffen && angebot && (
        <AngebotsPopup angebot={angebot} onKasse={() => { setAngebotOffen(false); setKasseOffen(true) }} onSpaeter={() => setAngebotOffen(false)} />
      )}
      {umfrage && (
        <UmfragePopup
          umfrage={umfrage}
          onSenden={(antworten) => {
            umfrageGezeigt(umfrage, true)
            sendeUmfrage(umfrage.id, antworten)
            if (umfrage.xp > 0) addXp(umfrage.xp, sprache() === 'en' ? 'Thanks for your answer' : 'Danke für deine Antwort')
          }}
          onFertig={(antworten) => { if (!antworten) umfrageGezeigt(umfrage, false); setUmfrage(null) }}
        />
      )}
      {pause && (
        <PremiumPause
          onWeiter={() => { pauseGezeigt(); const weiter = pause; setPause(null); weiter() }}
          onKasse={() => { pauseGezeigt(); setPause(null); setKasseOffen(true) }}
        />
      )}
      <header className="topbar">
        {/* Klick aufs Logo führt immer zum Start */}
        <button className="logo" onClick={() => setView('start')}>
          <Logo />
          {APP_NAME}
        </button>
        <nav className="tabs">
          <button
            className={'tab ' + (view === 'start' ? 'tab-active' : '')}
            onClick={() => setView('start')}
          >
            <span className="tab-icon">{ICONS.start}<NavBild art="start" /></span>
            <span className="tab-label">{t('nav.start')}</span>
          </button>
          <button
            className={'tab ' + (view === 'lektionen' ? 'tab-active' : '')}
            onClick={() => setView('lektionen')}
          >
            <span className="tab-icon">{ICONS.lektionen}<NavBild art="lektionen" /></span>
            <span className="tab-label">{t('nav.lektionen')}</span>
          </button>
          <button
            className={'tab ' + (view === 'trainer' ? 'tab-active' : '')}
            onClick={() => setView('trainer')}
          >
            <span className="tab-icon">
              {ICONS.trainer}<NavBild art="trainer" />
              {faellig > 0 && <span className="due-badge">{faellig}</span>}
            </span>
            <span className="tab-label">{t('nav.trainer')}</span>
          </button>
          <button
            className={'tab ' + (view === 'videos' || view === 'lesen' ? 'tab-active' : '')}
            onClick={() => setView('videos')}
          >
            <span className="tab-icon">{ICONS.bibliothek}<NavBild art="youtube" /></span>
            <span className="tab-label">{t('nav.youtube')}</span>
          </button>
          <button
            className={'tab ' + (view === 'mehr' ? 'tab-active' : '')}
            onClick={() => setView('mehr')}
          >
            <span className="tab-icon">{ICONS.mehr}<NavBild art="profil" /></span>
            <span className="tab-label">{t('nav.profil')}</span>
          </button>
        </nav>
        <div className="stats">
          {progress.streak > 0 && (
            <span className="streak" title={t('hm.tageGelernt', { zahl: progress.streak })}>
              <Flamme groesse={22} /> {progress.streak}
            </span>
          )}
          <div
            className="level-pill"
            title={t('ap9.levelTitel', { woerter: Object.keys(vocab).length, gewusst: gelernt, level: levelName(level) })}
            role="img"
            aria-label={t('ap9.levelFortschritt', { level, xp: nextLevelXp - progress.xp, naechstes: level + 1 })}
          >
            {/* key={xp} lässt den Kreis bei jedem XP-Gewinn kurz hüpfen */}
            <span className="level-circle" key={progress.xp}>
              {level}
            </span>
            <div className="xp-bar">
              <div className="xp-bar-fill" style={{ width: levelPercent + '%' }} />
            </div>
            {/* Ausdruecklich als Level-Fortschritt benannt – sonst
                sieht es neben den Tages-XP wie ein zweites, konkurrierendes
                Punktesystem aus. */}
            <span className="xp-text">
              {t('ap9.nochXpBisLevel', { xp: nextLevelXp - progress.xp, level: level + 1 })}
            </span>
            {/* Auf dem Handy ist fuer den Satz kein Platz. Statt gar
                nichts – ein leerer grauer Balken sagt nichts aus –
                steht dort die Zahl, um die es geht. */}
            <span className="xp-text-kurz">{nextLevelXp - progress.xp} XP</span>
          </div>
        </div>
      </header>

      {view === 'start' && (
        <main>
          {nutzer && syncStatus !== 'fertig' && (
            <div className={'sync-leiste' + (syncStatus.startsWith('fehler') ? ' sync-fehler' : '')} role="status">
              {syncStatus.startsWith('fehler') ? (
                <>⚠️ {t('sync.fehler')} <button type="button" onClick={abgleichNochmal}>{t('sync.nochmal')}</button></>
              ) : (
                <>⏳ {t('sync.laeuft')}</>
              )}
            </div>
          )}
          <Home
            progress={progress}
            settings={settings}
            counts={{
              faellig,
              woerter: Object.keys(vocab).length,
              texte: Object.values(texte).reduce((n, t) => n + (t.gelesen ?? 0), 0),
              saetze: Object.keys(saetze).length,
              texteAnzahl: Object.keys(texte).length,
              videos: savedVideos.filter((v) => v.art !== 'musik').length,
              songs: savedVideos.filter((v) => v.art === 'musik').length,
            }}
            nextLesson={naechsteLektion(lessonProgress)}
            lessonProgress={lessonProgress}
            onNavigate={setView}
            nutzerEmail={nutzer?.email}
            nutzerId={nutzer?.id}
            onAddVocab={addVocabWords}
            onAddSatz={addSatz}
            vocab={vocab}
          />
        </main>
      )}

      {view === 'trainer' && (
        <main>
          <Trainer
            vocab={vocab}
            setVocab={setVocab}
            addXp={addXp}
            bausteinStand={bausteinStand}
            setBausteinStand={setBausteinStand}
            lessonProgress={lessonProgress}
            onNavigate={setView}
            saetze={saetze}
            setSaetze={setSaetze}
            texte={texte}
            setTexte={setTexte}
            onAddVocab={addVocabWords}
          />
        </main>
      )}

      {view === 'videos' && (
        <main>
          <Library
            savedVideos={savedVideos}
            setSavedVideos={setSavedVideos}
            onOpenVideo={openVideo}
            onLoadUrl={openUrl}
            onAddVocab={addVocabWords}
            vocab={vocab}
            addXp={addXp}
          />
        </main>
      )}

      {/* Sprechen: der KI-Tutor als Chat */}
      {view === 'gespraech' && (
        <main>
          <Gespraech
            onZurueck={() => setView('start')}
            onAddVocab={addVocabWords}
            vocab={vocab}
          />
        </main>
      )}

      {/* Land & Leute: eine eigene Seite, erreichbar vom Start */}
      {view === 'landundleute' && (
        <main>
          <LandUndLeute
            onZurueck={() => setView('start')}
            onAddVocab={addVocabWords}
            addXp={addXp}
            vocab={vocab}
          />
        </main>
      )}

      {/* Der Leitfaden: eine eigene Seite, erreichbar vom Start */}
      {view === 'leitfaden' && (
        <main>
          <Leitfaden onNavigate={setView} onZurueck={() => setView('start')} onRundgang={() => setEinfuehrungOffen('rundgang')} />
        </main>
      )}

      {view === 'lektionen' && (
        <main>
          <Lessons
            lessonProgress={lessonProgress}
            addXp={addXp}
            onLessonComplete={lektionGeschafft}
            onKasse={() => setKasseOffen(true)}
            onPause={(weiter) => setPause(() => weiter)}
            sofortStart={ersteLektion}
            onSofortGestartet={() => setErsteLektion(0)}
            vocab={vocab}
            onAddVocab={addVocabWords}
          />
        </main>
      )}

      {view === 'mehr' && (
        <main>
          <Settings
            progress={progress}
            settings={settings}
            setSettings={setSettings}
            counts={{
              woerter: Object.keys(vocab).length,
              gelernt,
              videos: savedVideos.length,
            }}
            nutzer={nutzer}
            syncStatus={syncStatus}
            onLoginOeffnen={() => setLoginOffen(true)}
            onNavigate={setView}
            onKasse={() => setKasseOffen(true)}
            onRecht={setRechtSeite}
            addXp={addXp}
          />
        </main>
      )}

      {view === 'lesen' && (
      <main>
        <button className="zurueck-knopf" onClick={() => setView('videos')}>
          ← {t('yt.zuDenVideosKurz')}
        </button>

        {/* Statt "Lade Transkript…" ein Geruest, das schon so
            aussieht wie das, was gleich kommt. Wartezeit fuehlt
            sich kuerzer an, wenn man sieht, WAS geladen wird. */}
        {loading && (
          <div className="lade-geruest" aria-label={t('apk.videoWirdGeladen')} role="status">
            <div className="lade-buehne">
              <div className="lade-video schimmer" />
              <div className="lade-titel schimmer" />
              <div className="lade-knoepfe">
                <span className="schimmer" />
                <span className="schimmer" />
                <span className="schimmer" />
              </div>
              {/* Dieselbe Welle wie in der fertigen Ansicht – so
                  springt beim Umschalten nichts */}
              <svg className="buehnen-welle" viewBox="0 0 1200 90" preserveAspectRatio="none" aria-hidden="true">
                <path d="M0 44 C 180 88, 340 4, 560 30 C 760 54, 900 92, 1200 46 L1200 90 L0 90 Z" />
              </svg>
            </div>
            <div className="lade-zeilen">
              {[92, 64, 84, 72, 88, 56].map((breite, i) => (
                <div
                  key={i}
                  className="lade-zeile schimmer"
                  style={{ width: breite + '%', animationDelay: i * 0.09 + 's' }}
                />
              ))}
            </div>
            <p className="lade-text">{t('apk.untertitelWerdenGeholt')} <LadeKreis art="video" /></p>
          </div>
        )}
        {error && <p className="error">{error}</p>}
        {!video && !loading && !error && (
          <div className="empty-reader">
            <h1>
              {t('ap9.keinVideo')} <span className="accent">{t('ap9.geladen')}</span>
            </h1>
            <p className="intro">{t('ap.suchDirIm')}</p>
            <button onClick={() => setView('videos')}>{t('apk.zuDenVideos')}</button>
          </div>
        )}

        {video && (
          <div className="reader">
            <div className="video-pane">
              {/* Oranger Verlauf mit Wellenkante: hebt Video und Titel
                  vom Lesetext ab, ohne eine harte Linie zu ziehen */}
              <div className="video-buehne">
                <svg className="buehnen-welle" viewBox="0 0 1200 90" preserveAspectRatio="none" aria-hidden="true">
                  <path d="M0 44 C 180 88, 340 4, 560 30 C 760 54, 900 92, 1200 46 L1200 90 L0 90 Z" />
                </svg>
              </div>
              <div className="player-wrap">
                <div id="yt-player" />
              </div>

              {/* Warnen, wenn YouTube nur automatische Untertitel hat.
                  Bei Musik zerfallen die in Bruchstuecke – dann ist
                  ein anderes Video die bessere Wahl. */}
              {video.qualitaet?.stufe === 'schlecht' && (
                <p className="text-warnung">{t('ap.dieserTextStammt')}</p>
              )}

              {/* Kurz einblenden, damit klar ist, warum das Video
                  nicht bei null anfaengt */}
              {weiterAb !== null && (
                <p className="weiter-hinweis">
                  ⏱ Weiter bei {Math.floor(weiterAb / 60)}:
                  {String(Math.round(weiterAb % 60)).padStart(2, '0')}
                  <button className="weiter-neu" onClick={() => { playerRef.current?.seekTo?.(0, true); setWeiterAb(null) }}>{t('ap.vonVorn')}</button>
                </p>
              )}
              <div className="video-kopf">
                {/* Wo das Video gemerkt ist – gehört in die Karte, nicht
                    lose darunter auf die Welle */}
                {currentSaved && (
                  <button
                    className="video-liste"
                    onClick={() => { setSaveOpen(!saveOpen); setGenOpen(false) }}
                  >
                    <IconMediathek groesse={15} />
                    <span>{t('apk.mediathek')}</span>
                    {currentSaved.category && <b>{currentSaved.category}</b>}
                  </button>
                )}
                <h2 className="video-titel">{video.title}</h2>
                <div className="video-aktionen">
                  <button
                    className={'video-aktion' + (showDe ? ' aktion-an' : '')}
                    onClick={toggleUebersetzung}
                    disabled={deLoading}
                  >
                    <IconSprache groesse={17} />
                    {deLoading ? t('ap3.uebersetzeLaeuft') : t('yt.uebersetzung')}
                  </button>
                  {deFehler && (
                    <span className="de-fehler" role="alert">
                      {t('ap3.uebersetzungFehlt')} {deFehler}
                    </span>
                  )}
                  <button
                    className="video-aktion"
                    onClick={() => { setGenOpen(!genOpen); setSaveOpen(false) }}
                  >
                    <IconFunken groesse={17} />
                    {t('yt.vokabelnSammeln')}
                  </button>
                  <button
                    className={'video-aktion' + (currentSaved ? ' aktion-fertig' : '')}
                    onClick={() => { setSaveOpen(!saveOpen); setGenOpen(false) }}
                  >
                    <IconLesezeichen groesse={17} />
                    {currentSaved ? t('ap3.gemerkt') : t('yt.merken')}
                  </button>
                </div>
              </div>



              {selected && (
                <div className={'word-card' + (cardExit ? ' word-card-exit' : '')}>
                  {!cardExit && (
                    <button
                      className="wortkarte-schliessen"
                      aria-label={t('apk.schliessen')}
                      onClick={() => setSelected(null)}
                    >
                      ✕
                    </button>
                  )}
                  {cardExit ? (
                    /* Erfolgs-Ansicht: Häkchen/Stern + XP, dann verschwindet die Karte */
                    <div className="card-success">
                      <span className="success-icon">
                        {cardExit.status === 'gewusst' ? '⭐' : '✓'}
                      </span>
                      <div>
                        <div className="success-text">
                          {cardExit.status === 'gewusst'
                            ? t('apm.starkDasKannst')
                            : t('ap9.gespeichertAbIn')}
                        </div>
                        {cardExit.earned > 0 && (
                          <div className="success-xp">+{cardExit.earned} XP</div>
                        )}
                      </div>
                    </div>
                  ) : (
                    <>
                      <div className="word-es">{selected.word}</div>
                      {selected.fehler ? (
                        <div className="word-fehler">
                          {selected.fehler}
                          <small>{t('appX.dasWortIst')}</small>
                        </div>
                      ) : (
                        <div className="word-de">{selected.translation}</div>
                      )}
                      <div className="word-actions">
                        <button onClick={() => setStatus(selected.word, 'lernen')}>
                          Lernen
                        </button>
                        <button
                          className="btn-right"
                          onClick={() => setStatus(selected.word, 'gewusst')}
                        >
                          Gewusst ✓
                        </button>
                      </div>
                    </>
                  )}
                </div>
              )}
            </div>

            <div className="text-pane" ref={textPaneRef}>
              {video.lines.map((line, i) => (
                <p
                  key={i}
                  ref={(el) => (lineRefs.current[i] = el)}
                  className={'line ' + (i === activeLine ? 'active' : '')}
                >
                  <span className="time" onClick={() => jumpTo(line.start)}>
                    {Math.floor(line.start / 60)}:{String(Math.floor(line.start % 60)).padStart(2, '0')}
                  </span>
                  {line.text.split(/\s+/).map((w, j) => {
                    const status = vocab[cleanWord(w)]?.status
                    // Das gerade angeklickte Wort bekommt eine kleine Plopp-Animation
                    const isActive = selected && cleanWord(w) === selected.word
                    return (
                      <span
                        key={j}
                        className={'word ' + (status || '') + (isActive ? ' word-active' : '')}
                        onClick={() => clickWord(w, line.text)}
                      >
                        {w}{' '}
                      </span>
                    )
                  })}
                  {/* Die deutsche Übersetzung der Zeile (per Klick zuschaltbar) */}
                  {showDe && deLines?.[i] && (
                    <span className="line-de">{deLines[i]}</span>
                  )}
                </p>
              ))}
            </div>
          </div>
        )}

        {/* ---------- Fußzeile: nur Abspielen und Tempo ---------- */}
        {video && (
          <div className="reader-fuss">
            <button
              className="fuss-spiel"
              onClick={spielPause}
              title={laeuft ? 'Pause' : 'Abspielen'}
              aria-label={laeuft ? 'Pause' : 'Abspielen'}
            >
              {/* Gezeichnete Symbole statt Emoji – die sehen auf jedem
                  Gerät gleich aus und lassen sich einfärben */}
              <svg viewBox="0 0 24 24" aria-hidden="true">
                {laeuft ? (
                  <>
                    <rect x="7" y="5" width="3.6" height="14" rx="1.4" />
                    <rect x="13.4" y="5" width="3.6" height="14" rx="1.4" />
                  </>
                ) : (
                  <path d="M8.5 5.6a1 1 0 0 1 1.52-.85l8.2 5.15a1.3 1.3 0 0 1 0 2.2l-8.2 5.15A1 1 0 0 1 8.5 16.4z" />
                )}
              </svg>
            </button>

            {/* Tempo in kleinen Schritten – langsamer hilft beim Verstehen */}
            <div className="tempo-steller">
              <button
                className="tempo-schritt"
                onClick={() => setzeTempo(Math.max(0.5, Math.round((tempo - 0.25) * 100) / 100))}
                disabled={tempo <= 0.5}
                title={t('apk.langsamer')}
              >
                −
              </button>
              <span className="tempo-wert">{tempo}×</span>
              <button
                className="tempo-schritt"
                onClick={() => setzeTempo(Math.min(2, Math.round((tempo + 0.25) * 100) / 100))}
                disabled={tempo >= 2}
                title={t('apk.schneller')}
              >
                +
              </button>
            </div>

            <button
              className={'fuss-knopf' + (autoScroll ? ' fuss-an' : '')}
              onClick={() => setAutoScroll(!autoScroll)}
              title={t('apk.textLaeuftMit')}
            >
              {t('yt.mitlaufen')}
            </button>
          </div>
        )}

        {/* Ein- und ausklappbare Bereiche zu den Fußzeilen-Aktionen */}
        {video && (
          <>

            {saveOpen && (
              <div className="fab-panel">
                <div className="fab-panel-head">
                  <b>{currentSaved ? t('ap9.inDeinerMediathek') : t('ap9.videoSpeichern')}</b>
                  <button className="btn-plain" onClick={() => setSaveOpen(false)}>
                    ✕
                  </button>
                </div>
                {currentSaved ? (
                  <p className="row-hint">
                    Dieses Video ist gespeichert
                    {currentSaved.category ? ` – Kategorie „${currentSaved.category}“` : ''}.
                  </p>
                ) : (
                  <div className="save-form">
                    {/* Schon benutzte Kategorien zum Antippen – schneller
                        als tippen und hält die Namen einheitlich */}
                    {vorhandeneKategorien.length > 0 && (
                      <div className="kategorie-wahl">
                        {vorhandeneKategorien.map((c) => (
                          <button
                            key={c}
                            type="button"
                            className={
                              'kategorie-chip' + (categoryInput === c ? ' kategorie-aktiv' : '')
                            }
                            onClick={() => setCategoryInput(categoryInput === c ? '' : c)}
                          >
                            {c}
                          </button>
                        ))}
                      </div>
                    )}
                    <input
                      type="text"
                      value={categoryInput}
                      onChange={(e) => setCategoryInput(e.target.value)}
                      placeholder={
                        vorhandeneKategorien.length
                          ? t('ap9.oderNeueKategorie')
                          : t('ap9.kategorieZB')
                      }
                    />
                    <button
                      className="btn"
                      onClick={() => {
                        saveVideo()
                        setSaveOpen(false)
                      }}
                    >
                      Speichern
                    </button>
                  </div>
                )}
              </div>
            )}

            {genOpen && (
              <div className="fab-panel">
                <div className="fab-panel-head">
                  <b>{t('apk.vokabelgenerator')}</b>
                  <button className="btn-plain" onClick={() => setGenOpen(false)}>
                    ✕
                  </button>
                </div>
                <VocabGenerator video={video} vocab={vocab} setVocab={setVocab} addXp={addXp} />
              </div>
            )}
          </>
        )}
      </main>
      )}

      {loginOffen && <Login onSchliessen={() => setLoginOffen(false)} />}

      {/* Bereichs-Einführung bzw. Rundgang – liegt über allem */}
      {intro && (
        <BereichsIntro
          bereich={intro}
          rundgang={
            rundgangNr !== null
              ? { nr: rundgangNr + 1, von: RUNDGANG_REIHE.length }
              : null
          }
          onWeiter={rundgangWeiter}
          onFertig={rundgangNr !== null ? rundgangEnde : () => setIntro(null)}
        />
      )}
    </div>
  )
}
