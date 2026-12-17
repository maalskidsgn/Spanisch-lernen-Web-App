#!/usr/bin/env python3
"""Habloo-Blog: baut statische, suchmaschinenfreundliche Seiten nach public/blog/ (Vite kopiert sie 1:1 nach dist/).

  python3 scripts/blog/baue.py

Warum statisch: Die App ist eine Single-Page-App ohne Router – Google sieht dort nur leeres HTML.
Blogseiten sind deshalb fertiges HTML im Habloo-Look (Creme, weiße Karten, Orange, Nunito).
Caddy liefert /blog/xyz/ über die Regel {path}/index.html aus.

Neuer Beitrag: Funktion schreiben, die (slug, titel, beschreibung, html_inhalt, extra_head) liefert, und in BEITRAEGE eintragen.
"""
import html
import json
import os
import shutil
import sys
from datetime import date

HIER = os.path.dirname(os.path.abspath(__file__))
APP = os.path.dirname(os.path.dirname(HIER))
PUBLIC = os.path.join(APP, "public")
BLOG = os.path.join(PUBLIC, "blog")
SOCIAL = os.path.expanduser("~/habloo-social")
DOMAIN = "https://habloo.de"
sys.path.insert(0, HIER)
from verlinkung import freigegeben, weiter as weiter_wahl, kontextlinks, bericht, tag_von, neueste_zuerst  # noqa: E402
e = html.escape

LOGO = '<svg viewBox="0 0 44 44"><path d="M8 5h28a6 6 0 0 1 6 6v16a6 6 0 0 1-6 6H19l-8 7v-7H8a6 6 0 0 1-6-6V11a6 6 0 0 1 6-6z" fill="#fff"/><path d="M22 9.5c1 4 2.1 5.1 6.1 6.1-4 1-5.1 2.1-6.1 6.1-1-4-2.1-5.1-6.1-6.1 4-1 5.1-2.1 6.1-6.1z" fill="#ff6c00"/><circle cx="32.5" cy="12" r="2.1" fill="#ff9a40"/></svg>'

CSS = """
:root{--primary:#ff6c00;--dunkel:#d65a00;--navy:#000041;--gruen:#1f9450;--bg:#fdf7f1;--card:#fff;--flaeche:#f5f1ea;--line:#eee8e0;--muted:#6b6053;--zart:#fff1e6;
--schatten:0 18px 48px -28px rgba(31,26,60,.25)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--navy);font-family:Nunito,'Segoe UI',Arial,sans-serif;font-size:18px;line-height:1.7}
a{color:var(--dunkel)}
.kopf{position:sticky;top:0;z-index:5;background:rgba(253,247,241,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.kopf-in{max-width:1080px;margin:0 auto;padding:14px 20px;display:flex;align-items:center;justify-content:space-between;gap:16px}
.logo{display:flex;align-items:center;gap:10px;font-weight:900;font-size:24px;letter-spacing:-.03em;color:var(--navy);text-decoration:none}
.logo i{width:40px;height:40px;border-radius:12px;background:var(--primary);display:grid;place-items:center;box-shadow:0 8px 18px -8px rgba(255,108,0,.7)}
.logo svg{width:24px;height:24px}
.nav{display:flex;align-items:center;gap:18px;font-weight:800;font-size:16px}
.nav a{color:var(--navy);text-decoration:none}
.btn{display:inline-block;background:var(--primary);color:#fff!important;font-weight:800;text-decoration:none;padding:12px 24px;border-radius:999px;
 box-shadow:0 12px 26px -12px rgba(255,108,0,.75)}
.btn:hover{transform:translateY(-1px)}
main{max-width:820px;margin:0 auto;padding:40px 20px 80px}
.brot{font-size:15px;font-weight:700;color:var(--muted);margin-bottom:18px}.brot a{color:var(--muted)}
h1{font-size:clamp(34px,6vw,52px);line-height:1.1;letter-spacing:-.03em;font-weight:900;margin:0 0 18px;text-wrap:balance}
h2{font-size:clamp(26px,4vw,34px);line-height:1.2;letter-spacing:-.02em;font-weight:900;margin:56px 0 14px}
h3{font-size:22px;font-weight:900;margin:32px 0 10px;scroll-margin-top:90px}
.lead{font-size:21px;color:var(--muted);font-weight:600}
.meta{font-size:15px;color:var(--muted);font-weight:700;margin-bottom:30px}
.karte{background:var(--card);border:1px solid var(--line);border-radius:24px;box-shadow:var(--schatten);padding:24px 26px;margin:22px 0}
.video{border-radius:24px;overflow:hidden;box-shadow:var(--schatten);background:#05051f;aspect-ratio:16/9}
.video video,.video iframe{width:100%;height:100%;display:block;border:0}
.hinweis{background:var(--zart);border-radius:18px;padding:18px 22px;font-weight:600}
.schritte{counter-reset:s;list-style:none;padding:0}
.schritte li{counter-increment:s;position:relative;padding-left:52px;margin:14px 0}
.schritte li::before{content:counter(s);position:absolute;left:0;top:0;width:36px;height:36px;border-radius:50%;background:var(--primary);color:#fff;font-weight:900;display:grid;place-items:center}
table{width:100%;border-collapse:collapse;font-size:17px}
th{text-align:left;font-size:14px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);padding:6px 10px}
td{padding:9px 10px;border-top:1px solid var(--line)}
td.es{font-weight:900}
td.play{width:46px}
.abspielen{width:36px;height:36px;border-radius:50%;border:0;background:var(--zart);color:var(--dunkel);font-size:15px;cursor:pointer;display:grid;place-items:center}
.abspielen.an{background:var(--primary);color:#fff}
.inhalt-nav{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}
.inhalt-nav a{background:#fff;border:1.5px solid var(--line);border-radius:999px;padding:6px 14px;font-weight:800;font-size:15px;text-decoration:none;color:var(--navy)}
details{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 22px;margin:12px 0}
summary{font-weight:900;cursor:pointer}
.cta{background:var(--navy);color:#fff;border-radius:28px;padding:34px 30px;margin-top:56px;text-align:center}
.cta h2{color:#fff;margin-top:0}.cta p{color:rgba(255,255,255,.8)}
.liste{display:grid;gap:20px;margin-top:30px}
.liste a.karte{display:block;text-decoration:none;color:var(--navy);margin:0}
.liste a.karte:hover{border-color:#ffc9a1}
.liste .tag{font-size:14px;font-weight:800;color:var(--dunkel);letter-spacing:.06em;text-transform:uppercase}
.liste h2{margin:6px 0 8px;font-size:26px}
.liste p{margin:0;color:var(--muted)}
.laden{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:16px}
.laden a{color:#fff;border:1.5px solid rgba(255,255,255,.35);border-radius:999px;padding:8px 18px;font-weight:800;font-size:15px;text-decoration:none}
.laden a:hover{border-color:#fff}
.tabelle{padding:8px 14px;overflow-x:auto}
main ul{padding-left:22px}main li{margin-bottom:8px}
.fuss{border-top:1px solid var(--line);padding:30px 20px;text-align:center;font-size:15px;color:var(--muted)}
.fuss a{color:var(--muted);margin:0 10px}
@media(max-width:600px){.nav .weg{display:none}body{font-size:17px}.karte{padding:18px}td{padding:8px 6px}}
"""


def seite(titel, beschreibung, pfad, inhalt, extra_head=""):
    url = f"{DOMAIN}{pfad}"
    return f"""<!doctype html>
<html lang="de"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titel)}</title>
<meta name="description" content="{e(beschreibung)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:title" content="{e(titel)}">
<meta property="og:description" content="{e(beschreibung)}"><meta property="og:url" content="{url}">
<meta property="og:site_name" content="Habloo"><meta property="og:locale" content="de_DE">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>{CSS}</style>{extra_head}
</head><body>
<header class="kopf"><div class="kopf-in"><a class="logo" href="/"><i>{LOGO}</i>Habloo</a>
<nav class="nav"><a class="weg" href="/blog/">Ratgeber</a><a class="btn" href="/">Kostenlos starten</a></nav></div></header>
{inhalt}
<footer class="fuss">© {date.today().year} Habloo · <a href="/blog/">Ratgeber</a><a href="/impressum">Impressum</a><a href="/datenschutz">Datenschutz</a><a href="/agb">AGB</a></footer>
</body></html>"""


# ───────────────────────── Beitrag: Spanisch lernen im Schlaf ─────────────────────────
def schlaf():
    slug = "spanisch-lernen-im-schlaf"
    ordner = os.path.join(BLOG, slug)
    os.makedirs(os.path.join(ordner, "audio"), exist_ok=True)
    themen = json.load(open(os.path.join(HIER, "inhalte", "schlaf-vokabeln.json"), encoding="utf-8"))
    # Medien aus ~/habloo-social übernehmen (spanische Aussprache je Wort, 90-s-Vorschau, Vorschaubild)
    n = 0
    for t, liste in themen.items():
        for es, de in liste:
            quelle = os.path.join(SOCIAL, "schlaf", "stimme", f"es{n:03d}.mp3")
            if os.path.exists(quelle):
                shutil.copy(quelle, os.path.join(ordner, "audio", f"{n:03d}.mp3"))
            n += 1
    for q, z in [("schlaf/ausgabe/vorschau-90s.mp4", "vorschau.mp4"), ("schlaf/bilder/intro.png", "titelbild.png")]:
        if os.path.exists(os.path.join(SOCIAL, q)):
            shutil.copy(os.path.join(SOCIAL, q), os.path.join(ordner, z))
    youtube_id = ""   # nach dem YouTube-Upload eintragen → dann wird statt der Vorschau die ganze Stunde eingebettet

    titel = "Spanisch lernen im Schlaf: 150 Vokabeln zum Einschlafen (mit Audio)"
    beschreibung = ("150 spanische Grundwörter für Anfänger – ruhig gesprochen, mit Übersetzung und Audio zu jedem Wort. "
                    "Plus: Was die Forschung über Lernen im Schlaf wirklich sagt.")

    tabellen, nav, n = "", "", 0
    for t, liste in themen.items():
        anker = t.lower().replace(" & ", "-").replace(" ", "-").replace("ä", "ae").replace("ö", "oe").replace("ü", "ue")
        nav += f'<a href="#{anker}">{e(t)}</a>'
        zeilen = ""
        for es, de in liste:
            zeilen += (f'<tr><td class="play"><button class="abspielen" data-a="audio/{n:03d}.mp3" aria-label="{e(es)} anhören">▶</button></td>'
                       f'<td class="es" lang="es">{e(es)}</td><td>{e(de)}</td></tr>')
            n += 1
        tabellen += f'<h3 id="{anker}">{e(t)}</h3><div class="karte"><table><thead><tr><th></th><th>Spanisch</th><th>Deutsch</th></tr></thead><tbody>{zeilen}</tbody></table></div>'

    if youtube_id:
        video = (f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{youtube_id}" title="{e(titel)}" loading="lazy" '
                 f'allow="accelerometer; autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe></div>')
    else:
        video = ('<div class="video"><video controls preload="none" poster="titelbild.png" src="vorschau.mp4"></video></div>'
                 '<p class="meta" style="margin-top:10px">Hier hörst du die ersten 90 Sekunden. Die ganze Stunde erscheint auf unserem YouTube-Kanal.</p>')

    faq = [
        ("Kann man im Schlaf eine Sprache lernen?",
         "Ganz neue Wörter lernt das Gehirn im Tiefschlaf kaum. Was du aber kurz vor dem Einschlafen gehört hast, wird im Schlaf gefestigt. "
         "In Laborstudien half es Teilnehmenden sogar, wenn ihnen kurz zuvor gelernte Wörter im Schlaf leise noch einmal vorgespielt wurden."),
        ("Wie nutze ich das Video am besten?",
         "Hör die ersten Minuten bewusst zu und sprich leise mit. Danach darfst du einfach entspannen und einschlafen – die Wiederholung im Hintergrund schadet nicht."),
        ("Für welches Niveau sind die Vokabeln?",
         "Für Anfänger (Niveau A1): Begrüßung, Familie, Zuhause, Essen, Natur, Zeit, Gefühle, Unterwegs, wichtige Verben sowie Körper und Farben."),
        ("Welches Spanisch hört man?",
         "Die Aussprache ist kastilisch, also so, wie man in Spanien spricht. Die Stimmen sind KI-generiert."),
    ]
    faq_html = "".join(f"<details><summary>{e(f)}</summary><p>{e(a)}</p></details>" for f, a in faq)
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Article", "headline": titel, "description": beschreibung, "inLanguage": "de",
             "image": f"{DOMAIN}/blog/{slug}/titelbild.png", "author": {"@type": "Organization", "name": "Habloo"},
             "publisher": {"@type": "Organization", "name": "Habloo", "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/apple-touch-icon.png"}},
             "datePublished": date.today().isoformat(), "mainEntityOfPage": f"{DOMAIN}/blog/{slug}/"},
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f, "acceptedAnswer": {"@type": "Answer", "text": a}} for f, a in faq]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Habloo", "item": f"{DOMAIN}/"},
                {"@type": "ListItem", "position": 2, "name": "Ratgeber", "item": f"{DOMAIN}/blog/"},
                {"@type": "ListItem", "position": 3, "name": "Spanisch lernen im Schlaf", "item": f"{DOMAIN}/blog/{slug}/"}]},
        ]}
    extra = f'<meta property="og:image" content="{DOMAIN}/blog/{slug}/titelbild.png"><script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>'

    inhalt = f"""<main>
<div class="brot"><a href="/">Habloo</a> › <a href="/blog/">Ratgeber</a> › Spanisch lernen im Schlaf</div>
<h1>{e(titel)}</h1>
<p class="lead">Leg dich hin, mach das Licht aus und hör einfach zu: 150 spanische Grundwörter, ruhig gesprochen und jeweils ins Deutsche übersetzt. Unten findest du alle Vokabeln zum Nachlesen – jede mit Audio.</p>
{video}

<h2>Kann man im Schlaf wirklich Spanisch lernen?</h2>
<p>Die ehrliche Antwort: <strong>Ganz neue Wörter lernst du im Tiefschlaf kaum.</strong> Das Gehirn schaltet nachts weitgehend ab, was von außen kommt – sonst würdest du bei jedem Geräusch aufwachen.</p>
<p>Spannend ist aber etwas anderes. Im Schlaf sortiert und festigt das Gehirn, was du am Tag gelernt hast. Besonders gut bleibt hängen, was du <strong>kurz vor dem Einschlafen</strong> gehört hast. In Laborstudien hat es Teilnehmenden sogar geholfen, wenn ihnen zuvor gelernte Vokabeln im Schlaf noch einmal leise vorgespielt wurden.</p>
<p class="hinweis">Kurz gesagt: Hör die ersten Minuten bewusst zu – und lass dich danach ruhig in den Schlaf begleiten. Die Wiederholung im Hintergrund festigt, was du gerade gehört hast.</p>

<h2>So nutzt du die Vokabel-Stunde</h2>
<ol class="schritte">
<li><strong>Kopfhörer oder leiser Lautsprecher:</strong> Stell die Lautstärke so ein, dass du die Stimmen gerade gut verstehst.</li>
<li><strong>Die ersten 10 Minuten mitsprechen:</strong> Sprich jedes spanische Wort leise nach. Das ist der Teil, in dem du wirklich lernst.</li>
<li><strong>Dann einfach entspannen:</strong> Jedes Wort kommt auf Spanisch, auf Deutsch und noch einmal auf Spanisch. Alle 150 Wörter laufen zweimal durch.</li>
<li><strong>Am nächsten Morgen prüfen:</strong> Schau dir die Liste unten an. Welche Wörter weißt du schon?</li>
</ol>

<h2>Die 150 Vokabeln zum Nachlesen</h2>
<p>Tipp: Tippe auf ▶, um die spanische Aussprache zu hören. Die Wörter sind nach Themen sortiert.</p>
<div class="inhalt-nav">{nav}</div>
{tabellen}

<h2>Häufige Fragen</h2>
{faq_html}

<div class="cta"><h2>Vokabeln behalten – nicht nur hören</h2>
<p>Mit dem Vokabeltrainer von Habloo kommt jedes Wort genau dann wieder, wenn du es fast vergessen hättest – nach 1, 3, 7, 14, 30 und 90 Tagen.</p>
<a class="btn" href="/">Kostenlos mit Habloo lernen</a></div>
</main>
<script>
/* Ein Audio zur Zeit: Knopf zeigt, was gerade läuft */
var spieler=new Audio(),aktiv=null;
document.querySelectorAll('.abspielen').forEach(function(b){{b.addEventListener('click',function(){{
  if(aktiv)aktiv.classList.remove('an');spieler.src=b.dataset.a;spieler.play();aktiv=b;b.classList.add('an');}});}});
spieler.addEventListener('ended',function(){{if(aktiv)aktiv.classList.remove('an');}});
</script>"""
    return slug, titel, beschreibung, inhalt, extra, "Vokabeln · A1"


# ───────────────────────── Ratgeber aus Daten (scripts/blog/ratgeber.py) ─────────────────────────
import re
import sys
sys.path.insert(0, HIER)
from ratgeber import RATGEBER  # noqa: E402

IOS = "https://apps.apple.com/de/app/habloo/id6828830288"
PLAY = "https://play.google.com/store/apps/details?id=de.habloo.app"


def text(s):
    """Mini-Markdown: **fett**, *kursiv*, [Text](Adresse) – alles andere wird maskiert."""
    s = e(s, quote=False)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    return s


def baustein(b):
    if isinstance(b, str):
        return f"<p>{text(b)}</p>"
    if "h3" in b:
        return f"<h3>{text(b['h3'])}</h3>"
    if "liste" in b:
        return "<ul>" + "".join(f"<li>{text(x)}</li>" for x in b["liste"]) + "</ul>"
    if "nummern" in b:
        return '<ol class="schritte">' + "".join(f"<li>{text(x)}</li>" for x in b["nummern"]) + "</ol>"
    if "kasten" in b:
        titel = f"<strong>{text(b['titel'])}</strong><br>" if b.get("titel") else ""
        return f'<p class="hinweis">{titel}{"<br>".join(text(x) for x in b["kasten"])}</p>'
    if "tabelle" in b:
        kopf = "".join(f"<th>{text(x)}</th>" for x in b["kopf"])
        zeilen = "".join("<tr>" + "".join(f"<td>{text(x)}</td>" for x in z) + "</tr>" for z in b["tabelle"])
        return f'<div class="karte tabelle"><table><thead><tr>{kopf}</tr></thead><tbody>{zeilen}</tbody></table></div>'
    raise ValueError(f"Unbekannter Baustein: {b}")


def cta(slug, titel="Probier es mit Habloo",
        satz="150 Lektionen mit echten Stimmen, echte Videos mit Untertiteln und ein Vokabeltrainer, der sich merkt, was du vergisst. Der Einstieg kostet nichts."):
    camp = f"ratgeber-{slug}"
    play = f"{PLAY}&referrer=utm_source%3Dhabloo.de%26utm_medium%3Dratgeber%26utm_campaign%3D{camp}"
    return (f'<div class="cta"><h2>{e(titel)}</h2><p>{e(satz)}</p>'
            f'<a class="btn" href="/?utm_source=habloo.de&amp;utm_medium=ratgeber&amp;utm_campaign={camp}">Kostenlos im Browser starten</a>'
            f'<div class="laden"><a href="{IOS}?ct={camp}&amp;mt=8">App Store</a><a href="{e(play)}">Google Play</a></div></div>')


def ratgeber_beitrag(d):
    def f():
        slug = d["slug"]
        os.makedirs(os.path.join(BLOG, slug), exist_ok=True)
        teile = []
        for i, a in enumerate(d["abschnitte"]):
            teile.append(f"<h2>{text(a['h2'])}</h2>" + "".join(baustein(b) for b in a["inhalt"]))
            if i == len(d["abschnitte"]) // 2 - 1:
                teile.append(cta(slug))
        faq_html = "".join(f"<details><summary>{e(q)}</summary><p>{text(a)}</p></details>" for q, a in d["faq"])
        verwandt = weiter_wahl(d, LIVE)
        weiter = "".join(f'<a class="karte" href="/blog/{r["slug"]}/"><div class="tag">{e(r["tag"])}</div><h2>{e(r["titel"])}</h2><p>{e(r["beschreibung"])}</p></a>' for r in verwandt)
        schema = {"@context": "https://schema.org", "@graph": [
            {"@type": "Article", "headline": d["titel"], "description": d["beschreibung"], "inLanguage": "de",
             "author": {"@type": "Organization", "name": "Habloo"},
             "publisher": {"@type": "Organization", "name": "Habloo", "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/apple-touch-icon.png"}},
             "datePublished": d["datum"], "dateModified": d.get("geaendert", d["datum"]), "mainEntityOfPage": f"{DOMAIN}/blog/{slug}/"},
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"\[([^\]]+)\]\([^)]+\)|\*", lambda m: m.group(1) or "", a)}} for q, a in d["faq"]]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Habloo", "item": f"{DOMAIN}/"},
                {"@type": "ListItem", "position": 2, "name": "Ratgeber", "item": f"{DOMAIN}/blog/"},
                {"@type": "ListItem", "position": 3, "name": d["kurz"], "item": f"{DOMAIN}/blog/{slug}/"}]}]}
        extra = f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>'
        koerper, gesetzt = kontextlinks("".join(teile), d, LIVE, lambda x: f"/blog/{x['slug']}/")
        LINKS[slug] = gesetzt + [r["slug"] for r in verwandt] + re.findall(r'href="/blog/([a-z0-9-]+)/', koerper + faq_html)
        inhalt = f"""<main>
<div class="brot"><a href="/">Habloo</a> › <a href="/blog/">Ratgeber</a> › {e(d['kurz'])}</div>
<h1>{e(d['titel'])}</h1>
<p class="lead">{text(d['anreisser'])}</p>
<p class="meta">{d['lesezeit']} Minuten Lesezeit · zuletzt geprüft Dezember 2026</p>
{koerper}
<h2>Häufige Fragen</h2>
{faq_html}
{cta(slug)}
{'<h2>Weiterlesen</h2><div class="liste">' + weiter + '</div>' if weiter else ''}
</main>"""
        return slug, d["seitentitel"], d["beschreibung"], inhalt, extra, d["tag"]
    return f


LIVE = freigegeben(RATGEBER)
LINKS = {}
BEITRAEGE = [ratgeber_beitrag(d) for d in neueste_zuerst(LIVE)] + [schlaf]
CLUSTER = [("start", "Einstieg & Planung"), ("apps", "Apps im Vergleich"), ("vokabeln", "Vokabeln"), ("grammatik", "Grammatik"),
           ("hoeren", "Hören & Verstehen"), ("sprechen", "Sprechen"), ("reise", "Reise & Alltag"), ("beruf", "Beruf"), ("motivation", "Dranbleiben")]


def main():
    os.makedirs(BLOG, exist_ok=True)
    # Ordner von Beiträgen, die es (noch) nicht gibt, weg – sonst bliebe Altes liegen
    erlaubt = {d["slug"] for d in LIVE} | {"spanisch-lernen-im-schlaf"}
    for name in os.listdir(BLOG):
        if os.path.isdir(os.path.join(BLOG, name)) and name not in erlaubt:
            shutil.rmtree(os.path.join(BLOG, name))
    karte = lambda pfad, tag, titel, beschreibung: f'<a class="karte" href="{pfad}"><div class="tag">{e(tag)}</div><h2>{e(titel)}</h2><p>{e(beschreibung)}</p></a>'
    urls = [("/", None), ("/blog/", None)]
    schlaf_karte = ""
    for f in BEITRAEGE:
        slug, titel, beschreibung, inhalt, extra, tag = f()
        pfad = f"/blog/{slug}/"
        open(os.path.join(BLOG, slug, "index.html"), "w", encoding="utf-8").write(seite(titel, beschreibung, pfad, inhalt, extra))
        d = next((x for x in LIVE if x["slug"] == slug), None)
        urls.append((pfad, d.get("geaendert", tag_von(d)) if d else None))
        if not d:
            schlaf_karte = karte(pfad, tag, titel, beschreibung)
    neu = neueste_zuerst(LIVE)[:3]
    gruppen = f'<h2>Neu im Ratgeber</h2><div class="liste">{"".join(karte("/blog/" + d["slug"] + "/", d["tag"], d["titel"], d["beschreibung"]) for d in neu)}</div>'
    for c, name in CLUSTER:
        teil = [d for d in neueste_zuerst(LIVE) if d.get("cluster") == c]
        if teil or (c == "vokabeln" and schlaf_karte):
            gruppen += f'<h2>{e(name)}</h2><div class="liste">' + "".join(karte(f"/blog/{d['slug']}/", d["tag"], d["titel"], d["beschreibung"]) for d in teil) + (schlaf_karte if c == "vokabeln" else "") + "</div>"
    index = f"""<main><h1>Spanisch-Ratgeber</h1>
<p class="lead">Ehrliche Antworten rund ums Spanischlernen: welche App hilft, was kostenlos geht, wie Vokabeln hängen bleiben und wie du ins Sprechen kommst – vom Habloo-Team.</p>
{gruppen}{cta("uebersicht")}</main>"""
    open(os.path.join(BLOG, "index.html"), "w", encoding="utf-8").write(
        seite("Spanisch-Ratgeber: Apps, Vokabeln & Lerntipps | Habloo",
              "Ehrliche Ratgeber zum Spanischlernen: Apps im Vergleich, kostenlos lernen, Vokabeln, Hören, Sprechen und Lernpläne – von Habloo.", "/blog/", index))
    stand = max(tag_von(d) for d in LIVE)
    open(os.path.join(PUBLIC, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{DOMAIN}{u}</loc><lastmod>{t or stand}</lastmod></url>\n" for u, t in urls) + "</urlset>\n")
    open(os.path.join(PUBLIC, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\nSitemap: {DOMAIN}/sitemap-lernen.xml\n")
    bericht(LIVE, LINKS)
    geplant = [d for d in RATGEBER if d not in LIVE]
    leer = [d["ab"] for d in geplant if not d.get("abschnitte")]
    print(f"✓ {len(LIVE)} Ratgeber live (+ Schlaf), {len(geplant)} geplant bis {max((tag_von(d) for d in geplant), default='–')}"
          + (f", davon {len(leer)} noch ohne Text (ab {min(leer)})" if leer else "") + " → public/blog/")


if __name__ == "__main__":
    main()
