#!/usr/bin/env python3
"""Lernposts: Vokabellisten und Übungen für habloo.de, davaigo.de, habloo.net und davaigo.com.

Eine Quelle, vier Seiten. Die Inhalte stehen in daten/<sprache>/vokabeln.json und uebungen.json,
jeweils mit deutschen UND englischen Texten. Diese Datei baut daraus statische Seiten im Look der
jeweiligen Marke – nur Einträge, deren Freigabetag ("ab") erreicht ist.

Master liegt in ~/Projekte/lernposts/. verteilen.sh kopiert Modul + Daten in die vier Projekte
und rendert dort die Infografiken (bilder.py). Aufruf in den Projekten:

  python3 <pfad>/lernposts.py <seite> <ausgabe-ordner>      seite = habloo-de | davaigo-de | habloo-net | davaigo-com

Was jede Seite bekommt (SEO + GEO):
- „Kurz gesagt“-Antwort ganz oben (für KI-Antworten und Featured Snippets)
- eigene Infografik als WebP mit sprechendem Dateinamen, Alt-Text, Bildunterschrift, ImageObject
- Tabellen mit lang-Attributen, Selbsttest/Übung mit Lösungen (funktioniert auch ohne JavaScript)
- strukturierte Daten: Article, DefinedTermSet bzw. Quiz, FAQPage, BreadcrumbList
- automatische interne Links (verlinkung.py), Übersichtsseiten, Bilder-Sitemap, llms.txt
"""
import html
import json
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from verlinkung import heute, weiter as weiter_wahl, kontextlinks, bericht  # noqa: E402

e = html.escape

LOGO_HAB = '<svg viewBox="0 0 44 44" width="24" height="24"><path d="M8 5h28a6 6 0 0 1 6 6v16a6 6 0 0 1-6 6H19l-8 7v-7H8a6 6 0 0 1-6-6V11a6 6 0 0 1 6-6z" fill="#fff"/><path d="M22 9.5c1 4 2.1 5.1 6.1 6.1-4 1-5.1 2.1-6.1 6.1-1-4-2.1-5.1-6.1-6.1 4-1 5.1-2.1 6.1-6.1z" fill="#ff6c00"/><circle cx="32.5" cy="12" r="2.1" fill="#ff9a40"/></svg>'
LOGO_DVG = '<svg viewBox="0 0 44 44" width="26" height="26"><defs><linearGradient id="dvg-gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd23f"/><stop offset="1" stop-color="#ffb300"/></linearGradient></defs><path fill="url(#dvg-gold)" fill-rule="evenodd" d="M15 8h19.5v20H38v11h-6.5v-5h-19v5H6V28h3.5c3-4.5 5-11 5.5-20zm5.8 6c-.4 5.2-1.7 10-3.7 14h10.9V14z"/></svg>'

SEITEN = {
    "habloo-de": dict(sprache="es", ui="de", marke="Habloo", domain="https://habloo.de", logo=LOGO_HAB,
                      farbe="#ff6c00", dunkel="#d65a00", text="#000041", grund="#fdf7f1", zart="#fff1e6", gedimmt="#6b6053", logo_grund="#ff6c00",
                      pfad={"vokabeln": "/vokabeln/", "uebungen": "/uebungen/"}, slash=True, ratgeber="/blog/",
                      web="/?utm_source=habloo.de&utm_medium={m}&utm_campaign={k}", ios="https://apps.apple.com/de/app/habloo/id6828830288",
                      play="https://play.google.com/store/apps/details?id=de.habloo.app", quelle="habloo.de"),
    "davaigo-de": dict(sprache="ru", ui="de", marke="Davaigo", domain="https://davaigo.de", logo=LOGO_DVG,
                       farbe="#7c3aed", dunkel="#5b21b6", text="#241338", grund="#f5f2fb", zart="#efe7fd", gedimmt="#6b5b7b", logo_grund="linear-gradient(135deg,#8b5cf6,#6d28d9)",
                       pfad={"vokabeln": "/vokabeln/", "uebungen": "/uebungen/"}, slash=True, ratgeber="/ratgeber/",
                       web="/?utm_source=davaigo.de&utm_medium={m}&utm_campaign={k}", ios="https://apps.apple.com/de/app/davaigo-russisch-lernen/id6831131582",
                       play="https://play.google.com/store/apps/details?id=de.davaigo.app", quelle="davaigo.de"),
    "habloo-net": dict(sprache="es", ui="en", marke="Habloo", domain="https://habloo.net", logo=LOGO_HAB,
                       farbe="#ff6c00", dunkel="#d65a00", text="#000041", grund="#fdf7f1", zart="#fff1e6", gedimmt="#6b6053", logo_grund="#ff6c00",
                       pfad={"vokabeln": "/spanish-vocabulary/", "uebungen": "/spanish-exercises/"}, slash=False, ratgeber="/guides",
                       web="https://app.habloo.net/?utm_source=habloo.net&utm_medium={m}&utm_campaign={k}", ios="https://apps.apple.com/app/id6828830288",
                       play="https://play.google.com/store/apps/details?id=de.habloo.app", quelle="habloo.net"),
    "davaigo-com": dict(sprache="ru", ui="en", marke="Davaigo", domain="https://davaigo.com", logo=LOGO_DVG,
                        farbe="#7c3aed", dunkel="#5b21b6", text="#241338", grund="#f5f2fb", zart="#efe7fd", gedimmt="#6b5b7b", logo_grund="linear-gradient(135deg,#8b5cf6,#6d28d9)",
                        pfad={"vokabeln": "/blog/russian-vocabulary/", "uebungen": "/blog/russian-exercises/"}, slash=True, ratgeber="/blog/",
                        web="https://app.davaigo.com/?utm_source=davaigo.com&utm_medium={m}&utm_campaign={k}", ios="https://apps.apple.com/app/id6831131582",
                        play="https://play.google.com/store/apps/details?id=de.davaigo.app", quelle="davaigo.com"),
}

TEXTE = {
    "de": dict(vokabeln="Vokabeln", uebungen="Übungen", kurz="Kurz gesagt", beispiel="Beispiel", selbsttest="Selbsttest: Weißt du es noch?",
               selbsttest_satz="Tippe auf ein Wort, um die Lösung zu sehen.", merk="So bleiben die Wörter hängen", faq="Häufige Fragen",
               weiter="Weiterlernen", pruefen="Prüfen", loesung="Lösung", nochmal="Nochmal", richtig="richtig", alle_loesungen="Alle Lösungen zeigen",
               uebung="Die Übung", regel="Die Regel", cta_t="Weiterlernen mit {m}", start="Kostenlos im Browser starten",
               cta_s={"es": "150 vertonte Lektionen, echte Videos mit Untertiteln, ein Vokabeltrainer, der sich merkt, was du vergisst, und Habla zum Sprechen. Der Einstieg kostet nichts.",
                      "ru": "180 vertonte Lektionen vom Alphabet bis zur B2-Schwelle, ein Vokabeltrainer mit Wiederholung in Abständen, echte Videos und Katja zum Sprechen. Der Einstieg kostet nichts."},
               hub_v={"es": ("Spanische Vokabellisten", "Spanische Vokabeln nach Themen – mit Beispielsätzen, Infografik und Selbsttest. Jede Woche eine neue Liste."),
                      "ru": ("Russische Vokabellisten", "Russische Vokabeln nach Themen – mit Beispielsätzen, Infografik und Selbsttest. Jede Woche eine neue Liste.")},
               hub_u={"es": ("Spanisch-Übungen", "Spanisch-Übungen mit Lösungen: Grammatik, Wortschatz und Alltagssätze – kurz erklärt, direkt im Browser lösen."),
                      "ru": ("Russisch-Übungen", "Russisch-Übungen mit Lösungen: Fälle, Verben, Wortschatz und Alltagssätze – kurz erklärt, direkt im Browser lösen.")},
               sprache={"es": "Spanisch", "ru": "Russisch"}, deutsch="Deutsch", neu="Neu", passend="Passend dazu", aufgaben="Aufgaben", mehr="Ansehen →",
               ratgeber="Ratgeber", lesezeit="Minuten", stand="Stand"),
    "en": dict(vokabeln="Vocabulary", uebungen="Exercises", kurz="In short", beispiel="Example", selbsttest="Quick check: do you remember?",
               selbsttest_satz="Tap a word to reveal the answer.", merk="How to make the words stick", faq="Frequently asked questions",
               weiter="Keep learning", pruefen="Check", loesung="Answer", nochmal="Try again", richtig="correct", alle_loesungen="Show all answers",
               uebung="The exercise", regel="The rule", cta_t="Keep learning with {m}", start="Start free in your browser",
               cta_s={"es": "150 recorded lessons, real videos with tappable subtitles, a vocabulary trainer that remembers what you forget and Habla, your AI speaking partner. Free to start.",
                      "ru": "180 recorded lessons from the Cyrillic alphabet to the B2 threshold, a spaced-repetition vocabulary trainer, real Russian videos and Katja, your AI conversation partner. Free to start."},
               hub_v={"es": ("Spanish vocabulary lists", "Spanish vocabulary by topic – with example sentences, an infographic and a quick self-test. A new list every week."),
                      "ru": ("Russian vocabulary lists", "Russian vocabulary by topic – with example sentences, an infographic and a quick self-test. A new list every week.")},
               hub_u={"es": ("Spanish exercises", "Spanish exercises with answers: grammar, vocabulary and everyday sentences – explained briefly, solved right in your browser."),
                      "ru": ("Russian exercises", "Russian exercises with answers: cases, verbs, vocabulary and everyday sentences – explained briefly, solved right in your browser.")},
               sprache={"es": "Spanish", "ru": "Russian"}, deutsch="English", neu="New", passend="Related", aufgaben="questions", mehr="Open →",
               ratgeber="Guides", lesezeit="min", stand="Updated"),
}


def text(s):
    s = e(s, quote=False)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)


def baustein(b):
    if isinstance(b, str):
        return f"<p>{text(b)}</p>"
    if "h3" in b:
        return f"<h3>{text(b['h3'])}</h3>"
    if "liste" in b:
        return "<ul>" + "".join(f"<li>{text(x)}</li>" for x in b["liste"]) + "</ul>"
    if "kasten" in b:
        return f'<div class="kasten">{"".join(f"<p>{text(x)}</p>" for x in b["kasten"])}</div>'
    if "tabelle" in b:
        k = "".join(f"<th>{text(x)}</th>" for x in b["kopf"])
        z = "".join("<tr>" + "".join(f"<td>{text(x)}</td>" for x in r) + "</tr>" for r in b["tabelle"])
        return f'<div class="tab"><table><thead><tr>{k}</tr></thead><tbody>{z}</tbody></table></div>'
    raise ValueError(b)


def css(S):
    return f"""
:root{{--f:{S['farbe']};--d:{S['dunkel']};--t:{S['text']};--g:{S['grund']};--z:{S['zart']};--m:{S['gedimmt']};--l:#ece6dd}}
*{{box-sizing:border-box}}html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:var(--g);color:var(--t);font-family:Nunito,'Segoe UI',Arial,sans-serif;font-size:18px;line-height:1.65}}
a{{color:var(--d)}}
.kopf{{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--g) 92%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--l)}}
.kopf-in{{max-width:1080px;margin:0 auto;padding:12px 20px;display:flex;align-items:center;justify-content:space-between;gap:14px}}
.logo{{display:flex;align-items:center;gap:10px;font-weight:900;font-size:23px;letter-spacing:-.02em;color:var(--t);text-decoration:none}}
.logo i{{width:40px;height:40px;border-radius:12px;background:{S['logo_grund']};display:grid;place-items:center}}
.btn{{display:inline-block;background:var(--f);color:#fff!important;font-weight:800;text-decoration:none;padding:11px 22px;border-radius:999px;border:0;font:inherit;font-weight:800;cursor:pointer}}
.btn.hell{{background:#fff;color:var(--d)!important}}
main{{max-width:820px;margin:0 auto;padding:34px 20px 80px}}
.brot{{font-size:15px;font-weight:700;color:var(--m);margin-bottom:14px}}.brot a{{color:var(--m)}}
h1{{font-size:clamp(32px,5.5vw,48px);line-height:1.1;letter-spacing:-.025em;font-weight:900;margin:0 0 14px;text-wrap:balance}}
h2{{font-size:clamp(24px,4vw,31px);line-height:1.2;font-weight:900;margin:48px 0 12px;text-wrap:balance}}
h3{{font-size:21px;font-weight:900;margin:26px 0 8px}}
.meta{{font-size:15px;color:var(--m);font-weight:700}}
.kurz{{background:#fff;border:2px solid var(--f);border-radius:20px;padding:16px 20px;margin:20px 0}}
.kurz b{{display:block;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--d);margin-bottom:4px}}.kurz p{{margin:0}}
figure{{margin:26px 0}}figure img{{width:100%;height:auto;border-radius:22px;display:block;box-shadow:0 22px 50px -34px rgba(20,10,40,.45)}}
figcaption{{font-size:14px;color:var(--m);margin-top:8px;text-align:center}}
.tab{{background:#fff;border:1px solid var(--l);border-radius:20px;overflow-x:auto;margin:16px 0}}
table{{width:100%;border-collapse:collapse;font-size:17px}}
th{{text-align:left;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--m);padding:12px 14px;background:var(--z)}}
td{{padding:11px 14px;border-top:1px solid var(--l);vertical-align:top}}td:first-child{{font-weight:800;white-space:nowrap}}
td small{{display:block;color:var(--m);font-size:15px}}
.kasten{{background:var(--z);border-radius:18px;padding:14px 20px;margin:18px 0}}.kasten p{{margin:6px 0}}
.test{{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:10px;margin:14px 0}}
.test details{{background:#fff;border:1px solid var(--l);border-radius:16px;padding:12px 14px}}
.test summary{{cursor:pointer;font-weight:700;list-style:none}}.test summary::-webkit-details-marker{{display:none}}
.test details[open]{{border-color:var(--f)}}.test details p{{margin:6px 0 0;font-weight:900;color:var(--d)}}
ol.ueb{{padding:0;list-style:none;counter-reset:n}}
ol.ueb>li{{counter-increment:n;background:#fff;border:1px solid var(--l);border-radius:18px;padding:16px 18px 14px 58px;margin:12px 0;position:relative}}
ol.ueb>li::before{{content:counter(n);position:absolute;left:16px;top:15px;width:30px;height:30px;border-radius:50%;background:var(--z);color:var(--d);font-weight:900;display:grid;place-items:center;font-size:15px}}
.satz{{font-size:20px;font-weight:700}}.satz input,.satz select{{font:inherit;font-weight:800;color:var(--d);border:0;border-bottom:2px dashed var(--f);background:var(--z);border-radius:8px 8px 0 0;padding:2px 8px;width:9em;max-width:60vw}}
.ue{{color:var(--m);font-size:15px;margin-top:2px}}
ol.ueb li.ok{{border-color:#1f9450;background:#f1fbf5}}ol.ueb li.falsch{{border-color:#d33;background:#fff5f5}}
ol.ueb details{{margin-top:6px;font-size:15px}}ol.ueb summary{{cursor:pointer;color:var(--d);font-weight:800}}
.knoepfe{{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:16px 0}}#ergebnis{{font-weight:900}}
details.faq{{background:#fff;border:1px solid var(--l);border-radius:18px;padding:14px 20px;margin:10px 0}}details.faq summary{{font-weight:900;cursor:pointer}}
.cta{{background:{S['text']};color:#fff;border-radius:26px;padding:30px 26px;margin:44px 0;text-align:center}}
.cta h2{{color:#fff;margin:0 0 8px}}.cta p{{color:rgba(255,255,255,.82);margin:0 0 16px}}
.laden{{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:14px}}
.laden a{{color:#fff;border:1.5px solid rgba(255,255,255,.4);border-radius:999px;padding:7px 16px;font-weight:800;font-size:15px;text-decoration:none}}
.karten{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin:16px 0}}
.karte{{display:flex;flex-direction:column;background:#fff;border:1px solid var(--l);border-radius:20px;overflow:hidden;text-decoration:none;color:var(--t)}}
.karte img{{width:100%;aspect-ratio:4/5;object-fit:cover;background:var(--z)}}
.karte span{{padding:12px 16px 16px}}.karte b{{display:block;line-height:1.3}}.karte small{{color:var(--m);display:block;margin-top:4px}}
.fuss{{border-top:1px solid var(--l);padding:28px 20px;text-align:center;font-size:15px;color:var(--m)}}.fuss a{{color:var(--m);margin:0 8px}}
@media(max-width:600px){{body{{font-size:17px}}ol.ueb>li{{padding-left:50px}}td{{padding:9px 10px}}}}
"""


class Bau:
    def __init__(self, seite, ziel, daten=None):
        self.key, self.S, self.ziel = seite, SEITEN[seite], ziel
        self.ui = self.S["ui"]
        self.T = TEXTE[self.ui]
        daten = daten or os.path.join(HIER, "daten", self.S["sprache"])
        self.heute = heute()
        self.alle = {}
        for typ in ("vokabeln", "uebungen"):
            p = os.path.join(daten, f"{typ}.json")
            liste = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else []
            for d in liste:
                d["typ"] = typ
                d["slug"] = d[f"slug_{self.ui}"]
            self.alle[typ] = liste
        self.live = {t: sorted([d for d in l if d.get(f"ab_{self.ui}", "9999") <= self.heute], key=lambda d: d[f"ab_{self.ui}"], reverse=True)
                     for t, l in self.alle.items()}
        for t, l in self.live.items():  # Stichworte in der Seitensprache für verlinkung.py
            for d in l:
                d["stichworte"] = d.get(f"stichworte_{self.ui}", [])
                d["ab"] = d[f"ab_{self.ui}"]
        self.links = {}

    # ---------- Adressen ----------
    def url(self, d):
        u = self.S["pfad"][d["typ"]] + d["slug"]
        return u + "/" if self.S["slash"] else u

    def hub(self, typ):
        p = self.S["pfad"][typ]
        return p if self.S["slash"] else p.rstrip("/")

    def bild(self, d):
        """Infografik: <ziel>/<typ-ordner>/bilder/<slug>.webp – nur wenn bilder.py sie gerendert hat."""
        rel = self.S["pfad"][d["typ"]] + "bilder/" + d["slug"] + ".webp"
        return rel if os.path.exists(os.path.join(self.ziel, rel.lstrip("/"))) else None

    def kampagne(self, d):
        return ("vokabeln" if d["typ"] == "vokabeln" else "uebung") + "-" + d["slug"]

    # ---------- Rahmen ----------
    def cta(self, k, medium):
        S, T = self.S, self.T
        web = S["web"].format(m=medium, k=k)
        play = S["play"] + f"&referrer=utm_source%3D{S['quelle']}%26utm_medium%3D{medium}%26utm_campaign%3D{k}"
        return (f'<div class="cta"><h2>{e(T["cta_t"].format(m=S["marke"]))}</h2><p>{e(T["cta_s"][S["sprache"]])}</p>'
                f'<a class="btn hell" href="{e(web)}">{e(T["start"])}</a>'
                f'<div class="laden"><a href="{e(S["ios"])}?ct={k}&amp;mt=8">App Store</a><a href="{e(play)}">Google Play</a></div></div>')

    def rahmen(self, titel, beschreibung, pfad, inhalt, schema=None, bild=None, js=""):
        S, T = self.S, self.T
        url = S["domain"] + pfad
        og = f'<meta property="og:image" content="{S["domain"]}{bild}">' if bild else ""
        ld = f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>' if schema else ""
        rat = "Ratgeber" if self.ui == "de" else "Guides"
        return f"""<!doctype html>
<html lang="{self.ui}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titel)}</title><meta name="description" content="{e(beschreibung)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:title" content="{e(titel)}"><meta property="og:description" content="{e(beschreibung)}"><meta property="og:url" content="{url}"><meta property="og:site_name" content="{S['marke']}">{og}
<meta name="robots" content="max-image-preview:large">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>{css(S)}</style>{ld}</head><body>
<header class="kopf"><div class="kopf-in"><a class="logo" href="/"><i>{S['logo']}</i>{S['marke']}</a><a class="btn" href="{e(S['web'].format(m='lernen', k='kopf'))}">{'Kostenlos starten' if self.ui == 'de' else 'Start free'}</a></div></header>
{inhalt}
<footer class="fuss">© 2026 {S['marke']} · <a href="/">{'Startseite' if self.ui == 'de' else 'Home'}</a><a href="{self.hub('vokabeln')}">{T['vokabeln']}</a><a href="{self.hub('uebungen')}">{T['uebungen']}</a><a href="{S['ratgeber']}">{rat}</a></footer>
{js}</body></html>"""

    # ---------- gemeinsame Teile ----------
    def figur(self, d):
        b = self.bild(d)
        if not b:
            return "", None
        alt = d.get(f"bild_alt_{self.ui}") or d[f"titel_{self.ui}"]
        return (f'<figure><img src="{b}" alt="{e(alt)}" width="1080" height="1350" loading="eager" decoding="async">'
                f'<figcaption>{e(alt)} · {self.S["quelle"]}</figcaption></figure>'), b

    def weiterlernen(self, d):
        live = self.live[d["typ"]]
        wahl = weiter_wahl(d, live, 3)
        andere = "uebungen" if d["typ"] == "vokabeln" else "vokabeln"
        passend = [x for x in self.live[andere] if x.get("thema") and x.get("thema") == d.get("thema")][:1]
        if not passend and self.live[andere]:
            passend = self.live[andere][:1]
        self.links.setdefault(d["slug"], []).extend(x["slug"] for x in wahl)
        karten = "".join(self.karte(x) for x in passend + wahl)
        rat = d.get(f"ratgeber_{self.ui}")
        extra = f'<p>{e(self.T["passend"])}: <a href="{self.S["ratgeber"].rstrip("/")}/{rat}{"/" if self.S["slash"] else ""}">{e(d.get(f"ratgeber_titel_{self.ui}", rat))}</a></p>' if rat else ""
        return f'<h2>{e(self.T["weiter"])}</h2>{extra}<div class="karten">{karten}</div>'

    def karte(self, d):
        b = self.bild(d)
        img = f'<img src="{b}" alt="" width="1080" height="1350" loading="lazy">' if b else ""
        return f'<a class="karte" href="{self.url(d)}">{img}<span><b>{e(d[f"titel_{self.ui}"])}</b><small>{e(d[f"beschreibung_{self.ui}"])}</small></span></a>'

    def schema_basis(self, d, typname, bild):
        S, u = self.S, self.ui
        url = S["domain"] + self.url(d)
        art = {"@type": "Article", "headline": d[f"titel_{u}"], "description": d[f"beschreibung_{u}"], "inLanguage": u,
               "datePublished": d[f"ab_{u}"], "dateModified": d.get(f"geaendert_{u}", d[f"ab_{u}"]),
               "author": {"@type": "Organization", "name": S["marke"], "url": S["domain"]},
               "publisher": {"@type": "Organization", "name": S["marke"], "url": S["domain"]}, "mainEntityOfPage": url}
        if bild:
            art["image"] = {"@type": "ImageObject", "url": S["domain"] + bild, "width": 1080, "height": 1350,
                            "caption": d.get(f"bild_alt_{u}") or d[f"titel_{u}"], "creditText": S["marke"],
                            "creator": {"@type": "Organization", "name": S["marke"]}, "copyrightNotice": f"© {S['marke']}"}
        faq = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"\[([^\]]+)\]\([^)]+\)|\*", lambda m: m.group(1) or "", a)}}
                                                  for q, a in d.get(f"faq_{u}", [])]}
        brot = {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": S["marke"], "item": S["domain"] + "/"},
            {"@type": "ListItem", "position": 2, "name": typname, "item": S["domain"] + self.hub(d["typ"])},
            {"@type": "ListItem", "position": 3, "name": d[f"kurz_titel_{u}"] if d.get(f"kurz_titel_{u}") else d[f"titel_{u}"], "item": url}]}
        g = [art, brot] + ([faq] if faq["mainEntity"] else [])
        return {"@context": "https://schema.org", "@graph": g}

    def faq_html(self, d):
        f = d.get(f"faq_{self.ui}", [])
        return (f'<h2>{e(self.T["faq"])}</h2>' + "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{text(a)}</p></details>' for q, a in f)) if f else ""

    def kopfteil(self, d, typname):
        u = self.ui
        return (f'<div class="brot"><a href="/">{self.S["marke"]}</a> › <a href="{self.hub(d["typ"])}">{e(typname)}</a></div>'
                f'<h1>{e(d[f"titel_{u}"])}</h1>'
                f'<p class="meta">{e(self.T["stand"])}: {d[f"ab_{u}"]}</p>'
                f'<div class="kurz"><b>{e(self.T["kurz"])}</b><p>{text(d[f"kurz_{u}"])}</p></div>')

    # ---------- Vokabelliste ----------
    def vokabelseite(self, d):
        u, T, S = self.ui, self.T, self.S
        sp = S["sprache"]
        figur, bild = self.figur(d)
        teile = []
        alle_woerter = []
        for i, g in enumerate(d["gruppen"]):
            zeilen = ""
            for w in g["woerter"]:
                ziel, de, en, bsp, bsp_de, bsp_en = (w + ["", "", ""])[:6]
                ueb, bsp_ueb = (de, bsp_de) if u == "de" else (en, bsp_en)
                alle_woerter.append((ziel, ueb))
                zeilen += f'<tr><td lang="{sp}">{e(ziel)}</td><td>{e(ueb)}</td><td><span lang="{sp}">{e(bsp)}</span><small>{e(bsp_ueb)}</small></td></tr>'
            teile.append(f'<h2>{e(g[u])}</h2><div class="tab"><table><thead><tr><th>{T["sprache"][sp]}</th><th>{T["deutsch"]}</th><th>{T["beispiel"]}</th></tr></thead><tbody>{zeilen}</tbody></table></div>')
            if i == 0 and len(d["gruppen"]) > 1:
                teile.append("__CTA__")
        merk = "".join(baustein(b) for b in d.get(f"merk_{u}", []))
        koerper = "".join(t for t in teile if t != "__CTA__")
        koerper_mit = "".join(self.cta(self.kampagne(d), "vokabeln") if t == "__CTA__" else t for t in teile)
        koerper_mit, gesetzt = kontextlinks(koerper_mit + (f'<h2>{e(T["merk"])}</h2>' + merk if merk else ""), d, self.live["vokabeln"] + self.live["uebungen"], self.url)
        self.links.setdefault(d["slug"], []).extend(gesetzt)
        auswahl = alle_woerter[:: max(1, len(alle_woerter) // 8)][:8]
        test = "".join(f'<details><summary>{e(ueb)}</summary><p lang="{sp}">{e(ziel)}</p></details>' for ziel, ueb in auswahl)
        intro = "".join(baustein(b) for b in d.get(f"intro_{u}", []))
        inhalt = (f'<main>{self.kopfteil(d, T["vokabeln"])}{figur}{intro}{koerper_mit}'
                  f'<h2>{e(T["selbsttest"])}</h2><p>{e(T["selbsttest_satz"])}</p><div class="test">{test}</div>'
                  f'{self.cta(self.kampagne(d), "vokabeln")}{self.faq_html(d)}{self.weiterlernen(d)}</main>')
        schema = self.schema_basis(d, T["vokabeln"], bild)
        schema["@graph"].append({"@type": "DefinedTermSet", "name": d[f"titel_{u}"], "inLanguage": sp,
                                 "hasDefinedTerm": [{"@type": "DefinedTerm", "name": z, "description": ueb, "inLanguage": sp} for z, ueb in alle_woerter]})
        return self.rahmen(d[f"seitentitel_{u}"], d[f"beschreibung_{u}"], self.url(d), inhalt, schema, bild)

    # ---------- Übung ----------
    def uebungsseite(self, d):
        u, T, S = self.ui, self.T, self.S
        sp = S["sprache"]
        figur, bild = self.figur(d)
        regel = "".join(baustein(b) for b in d.get(f"regel_{u}", []))
        regel, gesetzt = kontextlinks(regel, d, self.live["vokabeln"] + self.live["uebungen"], self.url)
        self.links.setdefault(d["slug"], []).extend(gesetzt)
        punkte = ""
        for i, a in enumerate(d["aufgaben"]):
            loes = a["loesung"]
            warum = a.get(f"warum_{u}", "")
            if a.get("optionen"):
                feld = (f'<select data-l="{e(loes)}" aria-label="{e(T["loesung"])} {i + 1}"><option value="">…</option>'
                        + "".join(f'<option>{e(o)}</option>' for o in a["optionen"]) + "</select>")
            else:
                feld = f'<input data-l="{e(loes)}" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="{e(T["loesung"])} {i + 1}">'
            satz = e(a["satz"]).replace("___", feld, 1)
            punkte += (f'<li><div class="satz" lang="{sp}">{satz}</div><div class="ue">{e(a.get(u, ""))}</div>'
                       f'<details><summary>{e(T["loesung"])}</summary><p><strong lang="{sp}">{e(a["satz"].replace("___", loes))}</strong>'
                       f'{(" – " + text(warum)) if warum else ""}</p></details></li>')
        js = """<script>
(function(){var n=function(s){return (s||'').trim().toLowerCase().replace(/[.!?¿¡]/g,'').normalize('NFC')};
document.getElementById('pruefen').onclick=function(){var f=document.querySelectorAll('ol.ueb [data-l]'),r=0;
f.forEach(function(x){var li=x.closest('li'),ok=n(x.value)===n(x.dataset.l)||x.dataset.l.split('/').some(function(v){return n(v)===n(x.value)});
li.classList.toggle('ok',ok);li.classList.toggle('falsch',!ok&&x.value!=='');if(ok)r++});
document.getElementById('ergebnis').textContent=r+' / '+f.length+' """ + T["richtig"] + """'};
document.getElementById('alle').onclick=function(){document.querySelectorAll('ol.ueb details').forEach(function(x){x.open=true})};})();
</script>"""
        intro = "".join(baustein(b) for b in d.get(f"intro_{u}", []))
        inhalt = (f'<main>{self.kopfteil(d, T["uebungen"])}{figur}{intro}<h2>{e(T["regel"])}</h2>{regel}'
                  f'<h2>{e(T["uebung"])}</h2><p>{text(d.get(f"aufgabe_{u}", ""))}</p><ol class="ueb">{punkte}</ol>'
                  f'<div class="knoepfe"><button class="btn" id="pruefen" type="button">{e(T["pruefen"])}</button>'
                  f'<button class="btn hell" id="alle" type="button" style="border:1.5px solid var(--f)">{e(T["alle_loesungen"])}</button><span id="ergebnis" aria-live="polite"></span></div>'
                  f'{self.cta(self.kampagne(d), "uebung")}{self.faq_html(d)}{self.weiterlernen(d)}</main>')
        schema = self.schema_basis(d, T["uebungen"], bild)
        schema["@graph"].append({"@type": "Quiz", "name": d[f"titel_{u}"], "inLanguage": u, "educationalLevel": d.get("niveau", "A1"),
                                 "about": {"@type": "Thing", "name": d.get(f"kurz_titel_{u}", d[f"titel_{u}"])},
                                 "hasPart": [{"@type": "Question", "eduQuestionType": "Fill in the blank" if not a.get("optionen") else "Multiple choice",
                                              "text": a["satz"], "acceptedAnswer": {"@type": "Answer", "text": a["loesung"]}} for a in d["aufgaben"]]})
        return self.rahmen(d[f"seitentitel_{u}"], d[f"beschreibung_{u}"], self.url(d), inhalt, schema, bild, js)

    # ---------- Übersichten, Sitemap, llms.txt ----------
    def uebersicht(self, typ):
        T, sp = self.T, self.S["sprache"]
        titel, satz = (T["hub_v"] if typ == "vokabeln" else T["hub_u"])[sp]
        liste = self.live[typ]
        inhalt = (f'<main><div class="brot"><a href="/">{self.S["marke"]}</a> › {e(titel)}</div><h1>{e(titel)}</h1><p class="meta">{e(satz)}</p>'
                  f'<div class="karten">{"".join(self.karte(d) for d in liste)}</div>{self.cta(typ + "-uebersicht", "vokabeln" if typ == "vokabeln" else "uebung")}</main>')
        schema = {"@context": "https://schema.org", "@type": "CollectionPage", "name": titel, "description": satz, "inLanguage": self.ui,
                  "hasPart": [{"@type": "Article", "headline": d[f"titel_{self.ui}"], "url": self.S["domain"] + self.url(d)} for d in liste]}
        return self.rahmen(f"{titel} | {self.S['marke']}", satz, self.hub(typ), inhalt, schema)

    def ohne_tote_links(self, inhalt):
        """Links auf Ratgeber, die (noch) nicht gebaut sind, werden zu Text – Ratgeber-Generator läuft vorher."""
        r = self.S["ratgeber"].rstrip("/")

        def pruef(m):
            ziel = m.group(1).split("#")[0].split("?")[0].rstrip("/")
            if ziel == r or os.path.exists(os.path.join(self.ziel, ziel.lstrip("/"), "index.html")):
                return m.group(0)
            return m.group(2)
        return re.sub(r'<a href="(' + re.escape(r) + r'/[^"]*)">(.*?)</a>', pruef, inhalt)

    def schreiben(self, rel, inhalt):
        inhalt = self.ohne_tote_links(inhalt)
        p = os.path.join(self.ziel, rel.lstrip("/"))
        if not os.path.splitext(p)[1]:
            p = os.path.join(p, "index.html")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(inhalt)

    def bauen(self):
        import shutil
        for typ in ("vokabeln", "uebungen"):
            basis = os.path.join(self.ziel, self.S["pfad"][typ].strip("/"))
            os.makedirs(basis, exist_ok=True)
            erlaubt = {d["slug"] for d in self.live[typ]} | {"bilder"}
            for name in os.listdir(basis):  # Seiten, die (noch) nicht freigegeben sind, nie liegen lassen
                if os.path.isdir(os.path.join(basis, name)) and name not in erlaubt:
                    shutil.rmtree(os.path.join(basis, name))
            for d in self.live[typ]:
                self.schreiben(self.url(d), self.vokabelseite(d) if typ == "vokabeln" else self.uebungsseite(d))
            hub_datei = os.path.join(basis, "index.html")
            if self.live[typ]:
                self.schreiben(self.hub(typ), self.uebersicht(typ))
            elif os.path.exists(hub_datei):  # keine leere Übersicht veröffentlichen
                os.remove(hub_datei)
        alle_live = self.live["vokabeln"] + self.live["uebungen"]
        # Bilder-Sitemap
        zeilen = []
        for h in [t for t in ("vokabeln", "uebungen") if self.live[t]]:
            zeilen.append(f"<url><loc>{self.S['domain']}{self.hub(h)}</loc></url>")
        for d in alle_live:
            b = self.bild(d)
            img = (f"<image:image><image:loc>{self.S['domain']}{b}</image:loc></image:image>") if b else ""
            zeilen.append(f"<url><loc>{self.S['domain']}{self.url(d)}</loc><lastmod>{d['ab']}</lastmod>{img}</url>")
        sm = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
              'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + "\n".join(zeilen) + "\n</urlset>\n")
        open(os.path.join(self.ziel, "sitemap-lernen.xml"), "w", encoding="utf-8").write(sm)
        # llms.txt (GEO): kurze Selbstbeschreibung + alle freigegebenen Lernseiten
        T, S = self.T, self.S
        sp_name = T["sprache"][S["sprache"]]
        kopf = (f"# {S['marke']}\n\n> {S['marke']} – {('App zum ' + sp_name + 'lernen') if self.ui == 'de' else (sp_name + ' learning app')}: "
                + (T["cta_s"][S["sprache"]]) + "\n\n")
        teile = [kopf, f"- [{T['ratgeber']}]({S['domain']}{S['ratgeber']})\n"]
        for typ in [t for t in ("vokabeln", "uebungen") if self.live[t]]:
            teile.append(f"\n## {(T['hub_v'] if typ == 'vokabeln' else T['hub_u'])[S['sprache']][0]}\n\n")
            for d in self.live[typ]:
                teile.append(f"- [{d[f'titel_{self.ui}']}]({S['domain']}{self.url(d)}): {d[f'kurz_{self.ui}']}\n")
        open(os.path.join(self.ziel, "llms.txt"), "w", encoding="utf-8").write("".join(teile))
        bericht(alle_live, self.links)
        geplant = sum(1 for t in self.alle.values() for d in t if d.get(f"ab_{self.ui}", "9999") > self.heute)
        print(f"Lernposts {self.key}: {len(self.live['vokabeln'])} Vokabellisten, {len(self.live['uebungen'])} Übungen live, {geplant} geplant")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in SEITEN:
        sys.exit("Aufruf: lernposts.py <habloo-de|davaigo-de|habloo-net|davaigo-com> <ausgabe-ordner> [daten-ordner]")
    Bau(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None).bauen()
