"""Freigabe nach Datum + automatische interne Verlinkung für die Ratgeber-Generatoren.

Dieselbe Datei liegt in:
  habloo.de     scripts/blog/verlinkung.py
  habloo.net    werkzeuge/verlinkung.py
  davaigo.com   betrieb/blog/verlinkung.py
(davaigo.de macht dasselbe in JavaScript in scripts/baue-ratgeber.mjs.)

Jeder Beitrag kann tragen:
  ab          "JJJJ-MM-TT" – erst ab diesem Tag gebaut (fehlt: sofort). Ohne "abschnitte" nie.
  cluster     Themengruppe, z. B. "apps", "grammatik" – für „Weiterlesen“ und die Übersicht
  stichworte  Wörter/Wendungen, bei denen ANDERE Beiträge automatisch hierher verlinken
  weiter      feste Wunsch-Slugs für „Weiterlesen“ (optional)

So entsteht jede Woche ohne Handarbeit:
  1. Der neue Beitrag steht oben in der Übersicht und in der Sitemap.
  2. Jeder ältere Beitrag zeigt ihn eine Woche lang unter „Weiterlesen“ (Platz 1 = der neueste).
  3. Taucht eins seiner Stichworte in einem älteren Text auf, wird dort das erste Vorkommen verlinkt.
  4. Er selbst verlinkt auf seine Themengruppe und per Stichwort auf ältere Beiträge.
Ein Bau-Bericht meldet Seiten mit zu wenig eingehenden Links.
"""
import os
import re
from datetime import datetime, timedelta, timezone

BUCHSTABE = r"0-9A-Za-zÄÖÜäöüßÁÉÍÓÚÑáéíóúñüА-Яа-яЁё"
SPERREN = {"a", "h1", "h2", "h3", "summary", "script", "style", "title", "button", "th"}


def heute():
    """Heutiges Datum in Berlin. FREIGABE_HEUTE=JJJJ-MM-TT überschreibt (zum Testen)."""
    if os.environ.get("FREIGABE_HEUTE"):
        return os.environ["FREIGABE_HEUTE"]
    try:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo("Europe/Berlin")).date().isoformat()
    except Exception:  # Container ohne Zeitzonendaten
        return (datetime.now(timezone.utc) + timedelta(hours=1)).date().isoformat()


def tag_von(d):
    return d.get("ab") or d.get("datum") or "2000-01-01"


def freigegeben(alle, tag=None):
    tag = tag or heute()
    return [d for d in alle if d.get("abschnitte") and tag_von(d) <= tag]


def neueste_zuerst(liste):
    return sorted(liste, key=tag_von, reverse=True)


def weiter(d, live, n=3):
    """Platz 1: der neueste andere Beitrag. Dann Wunsch-Slugs, dann dieselbe Themengruppe, dann Rest."""
    andere = neueste_zuerst([x for x in live if x["slug"] != d["slug"]])
    wahl = []

    def nimm(x):
        if x is not None and x not in wahl and len(wahl) < n:
            wahl.append(x)

    if andere:
        nimm(andere[0])
    for s in d.get("weiter", []):
        nimm(next((x for x in andere if x["slug"] == s), None))
    for x in andere:
        if d.get("cluster") and x.get("cluster") == d.get("cluster"):
            nimm(x)
    for x in andere:
        nimm(x)
    return wahl


def kontextlinks(html, d, live, adresse, hoechstens=5):
    """Setzt im fertigen HTML eines Beitrags Links auf andere Beiträge – beim ersten Vorkommen ihrer Stichworte.

    Nur in Fließtext (nicht in Überschriften, vorhandenen Links, FAQ-Fragen, Tabellenköpfen).
    Jedes Ziel höchstens einmal, Ziele, auf die der Text schon verlinkt, werden übersprungen.
    Gibt (html, gesetzte_ziel_slugs) zurück.
    """
    vorhanden = set(re.findall(r'href="([^"#?]+)', html))
    ziele = []
    for x in live:
        if x["slug"] == d["slug"] or adresse(x) in vorhanden:
            continue
        for wort in x.get("stichworte", []):
            ziele.append((wort, x))
    ziele.sort(key=lambda t: -len(t[0]))
    gesetzt = []

    def verlinke(s):
        if len(gesetzt) >= hoechstens:
            return s
        for wort, x in ziele:
            if x["slug"] in gesetzt:
                continue
            m = re.search(rf"(?<![{BUCHSTABE}-]){re.escape(wort)}(?![{BUCHSTABE}-])", s, re.IGNORECASE)
            if m:
                gesetzt.append(x["slug"])
                return verlinke(s[:m.start()]) + f'<a href="{adresse(x)}">{m.group(0)}</a>' + verlinke(s[m.end():])
        return s

    teile = re.split(r"(<[^>]+>)", html)
    offen = []
    for i, t in enumerate(teile):
        if t.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)", t)
            if m:
                name = m.group(2).lower()
                if name in SPERREN:
                    if m.group(1):
                        if name in offen:
                            offen.remove(name)
                    elif not t.endswith("/>"):
                        offen.append(name)
        elif t.strip() and not offen:
            teile[i] = verlinke(t)
    return "".join(teile), gesetzt


def bericht(live, links):
    """links: {slug: [ziel-slugs]} – meldet Beiträge mit weniger als 3 eingehenden Links (ohne Übersicht)."""
    ein = {d["slug"]: 0 for d in live}
    for quelle, ziele in links.items():
        for z in set(ziele):
            if z in ein and z != quelle:
                ein[z] += 1
    schwach = [f"{s} ({n})" for s, n in sorted(ein.items(), key=lambda t: t[1]) if n < 3]
    if schwach:
        print("  ⚠ wenig eingehende Links:", ", ".join(schwach))
    return ein
