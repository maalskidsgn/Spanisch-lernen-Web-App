// Vorschaukarte für Premium-Funktionen (30.12.2026, Manuel: „YouTube-Funktion
// und E-Book brauchen ein modernes Vorschaubild mit Premium“).
//
// Gratis-Nutzer sehen statt des Suchfelds bzw. Buch-Formulars, WAS sie mit
// Premium bekommen: ein echtes Mediathek-Vorschaubild mit Untertitel und
// angetipptem Wort – bzw. ein Buchcover mit Seite und Übersetzung. Darüber
// die goldene Krone, darunter ein Knopf zur Kasse.
//
// Diese Datei ist in Habloo und Davaigo gleich – nur der Block
// „Was je App anders ist“ unterscheidet sich.
import { ohneKasse } from './kauf.js'
import { zurKasse } from './GratisHinweis.jsx'
import { sprache, useTexte } from './sprache.js'

// ---- Was je App anders ist (Davaigo: Russisch) ----
const BEISPIEL = {
  video: { satz: ['¿Vamos', 'a', 'la', 'playa', 'mañana?'], tipp: 3, de: 'Strand', en: 'beach' },
  buch: {
    titel: 'Tu libro favorito',
    zeilen: ['Un piloto tiene un avión.', 'Su avión está roto.', 'Está solo en el desierto.'],
    wort: 'desierto', de: 'Wüste', en: 'desert',
  },
}
const LERN_DE = 'Spanisch', LERN_EN = 'Spanish'
const VORSCHAU_VIDEO = '-J9IL3Evx5c' // festes, ruhiges Mediathek-Video als Bild (30.12.2026)
// --------------------------------------------------------------

const KRONE = (
  <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="currentColor">
    <path d="M3 8l4.5 3.5L12 5l4.5 6.5L21 8l-2 11H5L3 8z" />
  </svg>
)

const TEXT = {
  de: {
    video: {
      titel: 'Lern mit jedem YouTube-Video, das du magst',
      text: 'Video suchen oder Link einfügen: Untertitel mitlesen, Wörter antippen, ab in den Trainer. Die Videos der Mediathek bleiben gratis.',
    },
    buch: {
      titel: 'Dein Lieblingsbuch als E-Book',
      text: `Titel eintippen, die KI schreibt es in deinem Niveau – jeder Absatz auf ${LERN_DE} und Deutsch. Die Bücher der Bibliothek bleiben gratis.`,
    },
    knopf: 'Mit Premium freischalten',
    app: 'Mit Premium',
  },
  en: {
    video: {
      titel: 'Learn with any YouTube video you like',
      text: 'Search a video or paste a link: read the subtitles, tap words, send them to your trainer. The library videos stay free.',
    },
    buch: {
      titel: 'Your favourite book as an e-book',
      text: `Type a title and the AI writes it at your level – every paragraph in ${LERN_EN} and English. The library books stay free.`,
    },
    knopf: 'Unlock with Premium',
    app: 'With Premium',
  },
}

function VideoBild({ videoId }) {
  const en = sprache() === 'en'
  const b = BEISPIEL.video
  return (
    <div className="pv-bild pv-video" style={videoId ? { '--pv-bg': `url(https://i.ytimg.com/vi/${videoId}/hqdefault.jpg)` } : undefined}>
      <span className="pv-play" aria-hidden="true">
        <svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor"><path d="M8 5.5v13l11-6.5z" /></svg>
      </span>
      <span className="pv-pop">
        <b>{b.satz[b.tipp].replace(/[¿?¡!.,]/g, '')}</b> {en ? b.en : b.de}
      </span>
      <span className="pv-untertitel">
        {b.satz.map((w, i) => (
          <span key={i} className={i === b.tipp ? 'pv-an' : ''}>{w}</span>
        ))}
      </span>
      <span className="pv-leiste" aria-hidden="true"><i /></span>
    </div>
  )
}

function BuchBild({ cover }) {
  const en = sprache() === 'en'
  const b = BEISPIEL.buch
  return (
    <div className="pv-bild pv-buch">
      <span className="pv-cover">{cover}</span>
      <span className="pv-seite">
        {b.zeilen.map((z, i) => {
          const teile = z.split(b.wort)
          return (
            <span key={i} className="pv-zeile">
              {teile.length > 1 ? <>{teile[0]}<span className="pv-an">{b.wort}</span>{teile[1]}</> : z}
            </span>
          )
        })}
        <span className="pv-pop pv-pop-buch"><b>{b.wort}</b> {en ? b.en : b.de}</span>
        <span className="pv-zeile pv-grau" />
        <span className="pv-zeile pv-grau pv-kurz" />
      </span>
    </div>
  )
}

/**
 * @param {'video'|'buch'} art
 * @param {string} [videoId]  Vorschaubild (am besten ein Video der Mediathek)
 * @param {React.ReactNode} [cover]  Buchcover (BuchCover aus Buecher.jsx)
 */
export default function PremiumVorschau({ art = 'video', videoId = '', cover = null }) {
  videoId = VORSCHAU_VIDEO || videoId
  useTexte()
  const T = TEXT[sprache() === 'en' ? 'en' : 'de']
  const kasse = !ohneKasse()
  return (
    <div className={'premium-vorschau pv-art-' + art}>
      <div className="pv-rahmen">
        {art === 'buch' ? <BuchBild cover={cover} /> : <VideoBild videoId={videoId} />}
        <span className="pv-chip">{KRONE}Premium</span>
      </div>
      <div className="pv-text">
        <b>{T[art].titel}</b>
        <small>{T[art].text}</small>
      </div>
      {kasse ? (
        <button type="button" className="pv-knopf" onClick={zurKasse}>
          {KRONE}
          <span>{T.knopf}</span>
        </button>
      ) : (
        <span className="pv-hinweis">{KRONE}{T.app}</span>
      )}
    </div>
  )
}

