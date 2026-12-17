# Ratgeber-Plan habloo.de 28.12.2026–21.06.2027 – jeden Montag ein Beitrag (Mi: Vokabelliste, Fr: Übung aus ~/Projekte/lernposts).
# Format wie ratgeber.py, zusätzlich "ab" (Freigabetag). Einträge ohne "abschnitte" sind nur geplant
# und werden nicht gebaut. Freigabe + Verlinkung: scripts/blog/verlinkung.py, Neubau montags per Server-Cron.

def plan(ab, slug, cluster, tag, kurz, titel, stichworte):
    return {"ab": ab, "datum": ab, "slug": slug, "cluster": cluster, "tag": tag, "kurz": kurz, "titel": titel, "stichworte": stichworte}


RATGEBER_2027 = [
    # ============================================================ Januar
    {
        **plan("2026-12-28", "spanisch-lernen-neujahrsvorsatz", "motivation", "Dranbleiben", "Neujahrsvorsatz Spanisch",
               "Spanisch lernen als Neujahrsvorsatz – so hältst du diesmal durch", ["Neujahrsvorsatz", "Gewohnheit", "dranbleiben"]),
        "lesezeit": 6,
        "seitentitel": "Spanisch lernen als Neujahrsvorsatz: So klappt es",
        "beschreibung": "Die meisten Sprach-Vorsätze sind Mitte Februar vorbei. Fünf Regeln, mit denen Spanisch 2027 wirklich eine Gewohnheit wird – mit Plan für die ersten 30 Tage.",
        "anreisser": "„Dieses Jahr lerne ich Spanisch.“ Kaum ein Vorsatz ist so beliebt – und kaum einer so schnell vergessen. Das liegt selten an fehlender Disziplin, sondern fast immer an einem Plan, der zu groß ist.",
        "abschnitte": [
            {"h2": "Warum Sprach-Vorsätze scheitern", "inhalt": [
                "Im Januar ist die Motivation riesig: neues Buch, neue App, eine Stunde am Abend. Nach drei Wochen kommt ein voller Arbeitstag dazwischen, dann ein zweiter – und der Vorsatz ist weg. Nicht, weil Spanisch zu schwer wäre, sondern weil eine Stunde am Tag kein Alltag ist.",
                "Sprachenlernen funktioniert anders als ein Fitnessprogramm mit Startdatum. Dein Gedächtnis braucht kurze, regelmäßige Wiederholung. Zwanzig Minuten jeden Tag schlagen drei Stunden am Sonntag um Längen.",
            ]},
            {"h2": "Fünf Regeln, die wirklich helfen", "inhalt": [
                {"nummern": [
                    "**Klein anfangen:** 15 Minuten am Tag sind das Ziel, nicht das Minimum. Wer mehr schafft, freut sich – wer es nicht schafft, hat trotzdem nichts verloren.",
                    "**Fester Platz im Tag:** nach dem Kaffee, in der Bahn, vor dem Schlafengehen. Eine Gewohnheit hängt sich an etwas, das ohnehin passiert.",
                    "**Nie zweimal hintereinander auslassen:** Ein Tag Pause ist normal. Zwei Tage sind der Anfang vom Ende.",
                    "**Laut sprechen:** Wer nur liest und tippt, merkt nach Wochen nicht, dass er etwas kann. Ein Satz laut gesagt ist spürbarer Fortschritt.",
                    "**Ein konkretes Ziel:** nicht „Spanisch können“, sondern „im Mai im Urlaub auf Spanisch bestellen“.",
                ]},
                {"kasten": ["Schreib dir auf, *wann* und *wo* du lernst – nicht nur *dass*. „Jeden Morgen um 7:30 am Küchentisch“ hält deutlich länger als „jeden Tag ein bisschen“."], "titel": "Der kleinste Trick mit der größten Wirkung"},
            ]},
            {"h2": "Die ersten 30 Tage", "inhalt": [
                {"kopf": ["Woche", "Was", "Ziel"], "tabelle": [
                    ["1", "Begrüßen, vorstellen, Zahlen bis 20", "dich in fünf Sätzen vorstellen"],
                    ["2", "Familie, Beruf, Wohnort", "über dich erzählen ohne Spickzettel"],
                    ["3", "Café, Restaurant, Einkaufen", "eine Bestellung komplett auf Spanisch"],
                    ["4", "Uhrzeit, Wochentage, Pläne", "eine Verabredung ausmachen"],
                ]},
                "Täglich kommen fünf bis zehn neue Wörter in deinen Vokabeltrainer, und nur die fälligen Karten werden wiederholt. Am Ende des Monats hast du rund 250 Wörter und die wichtigsten Alltagssätze. Wie es danach weitergeht, steht in [Spanisch lernen in 3 Monaten](/blog/spanisch-lernen-in-3-monaten/).",
            ]},
            {"h2": "Streak, Tagesziel, Liga – Hilfe oder Ablenkung?", "inhalt": [
                "Ein sichtbarer Zähler hilft, solange er dich zum Lernen bringt. Wenn du nur noch eine leichte Übung antippst, um die Serie zu retten, arbeitet der Zähler gegen dich. Die Faustregel: Der Streak ist das Ergebnis, nicht das Ziel.",
                "Was mehr motiviert als jede Zahl: der erste Moment, in dem du etwas verstehst, ohne zu übersetzen. Darum lohnt es sich, schon im ersten Monat kurze echte Videos zu schauen – auch wenn du nur jedes fünfte Wort erkennst.",
            ]},
            {"h2": "So unterstützt dich Habloo", "inhalt": [
                "Habloo ist für genau diesen Alltag gebaut: Eine Lektion dauert zehn bis fünfzehn Minuten, dein **Tagesziel** stellst du selbst ein, und die **Serie** zeigt, ob du dranbleibst. Der **Vokabeltrainer** sagt dir jeden Tag, was fällig ist, die **Mediathek** liefert kurze echte Videos, und mit **Habla** sprichst du laut – ohne dich vor jemandem zu blamieren.",
                "Die ersten beiden Module sind kostenlos – genug für deine ersten Wochen.",
            ]},
        ],
        "faq": [
            ("Wie viel Zeit sollte ich als Anfänger pro Tag einplanen?", "15 bis 20 Minuten täglich reichen völlig. Wichtiger als die Dauer ist, dass du jeden Tag lernst."),
            ("Was mache ich, wenn ich ein paar Tage ausgesetzt habe?", "Einfach weitermachen, nichts nachholen. Erst die fälligen Vokabeln, dann die nächste Lektion. Wer versucht, alles aufzuholen, gibt meistens ganz auf."),
            ("Bis wann kann ich mich auf Spanisch unterhalten?", "Einfache Gespräche über dich und deinen Alltag sind mit täglichem Üben nach drei bis vier Monaten realistisch."),
        ],
    },
    {
        **plan("2027-01-04", "spanisch-lernen-fuer-anfaenger", "start", "Einstieg", "Spanisch für Anfänger",
               "Spanisch lernen für Anfänger – wie du richtig startest", ["Anfänger", "von null", "ohne Vorkenntnisse"]),
        "lesezeit": 8,
        "seitentitel": "Spanisch lernen für Anfänger: Der richtige Start",
        "beschreibung": "Spanisch von null lernen: womit du anfängst, was du in den ersten Wochen ignorieren darfst, typische Anfängerfehler und ein einfacher Plan für den Start.",
        "anreisser": "Spanisch ist für Deutschsprachige eine der dankbarsten Sprachen: gleiche Buchstaben, Aussprache nach festen Regeln, viele bekannte Wörter. Ob du in drei Monaten sprichst oder nach drei Wochen aufgibst, entscheidet sich vor allem an der Reihenfolge.",
        "abschnitte": [
            {"h2": "Was Spanisch leicht macht", "inhalt": [
                {"liste": [
                    "**Du sprichst, wie du schreibst.** Wer die Regeln einmal kennt, kann jedes Wort vorlesen.",
                    "**Viele Wörter kennst du schon:** *hotel, música, problema, importante, chocolate*.",
                    "**Wenige Laute sind neu:** das gerollte *r*, das *j* wie in „ach“, das *ñ*.",
                    "**Klare Satzstellung:** Subjekt, Verb, Objekt – wie im Deutschen.",
                ]},
                "Schwieriger sind die vielen Verbformen und später die Vergangenheitszeiten. Beides kommt aber nicht in der ersten Woche.",
            ]},
            {"h2": "Womit du anfängst", "inhalt": [
                {"h3": "1. Aussprache, aber nur kurz"},
                "Eine Stunde reicht, um die Regeln zu verstehen: *c* vor *e/i*, *ll*, *j*, *h* ist stumm. Danach lernst du Aussprache nebenbei – durch Hören und Nachsprechen.",
                {"h3": "2. Sätze, die du sofort brauchst"},
                "*Hola, me llamo …*, *¿Qué tal?*, *Quiero un café, por favor.* Ganze Sätze vor einzelnen Regeln. Die Grammatik dahinter verstehst du später viel leichter.",
                {"h3": "3. Die vier wichtigsten Verben"},
                "*ser* und *estar* (sein), *tener* (haben), *ir* (gehen). Mit ihnen baust du schon in der zweiten Woche die Hälfte aller Alltagssätze.",
                {"h3": "4. Wörter mit System"},
                "Täglich fünf bis zehn neue Wörter, immer in einem Satz, und ein Vokabeltrainer, der sie dir in wachsenden Abständen wieder zeigt.",
            ]},
            {"h2": "Was du am Anfang ignorieren darfst", "inhalt": [
                "Nicht alles ist gleich wichtig. Diese Dinge kosten Anfänger viel Zeit und bringen in den ersten Wochen wenig:",
                {"liste": [
                    "den Subjuntivo (kommt frühestens nach ein paar Monaten)",
                    "alle Ausnahmen bei unregelmäßigen Verben auf einmal",
                    "den Unterschied zwischen Spanien und Lateinamerika – beides wird überall verstanden",
                    "lange Vokabellisten ohne Zusammenhang",
                ]},
            ]},
            {"h2": "Die fünf häufigsten Anfängerfehler", "inhalt": [
                {"nummern": [
                    "**Zu viel auf einmal:** drei Apps, ein Buch und ein Podcast – nach zwei Wochen ist alles liegen geblieben.",
                    "**Nur lesen, nie hören:** Dann verstehst du Texte, aber keine Menschen.",
                    "**Nie laut sprechen:** Der Mund muss die neuen Laute genauso lernen wie der Kopf.",
                    "**Keine Wiederholung:** Ohne System ist die Hälfte der Wörter nach einer Woche weg.",
                    "**Perfektionismus:** Fehler sind kein Zeichen von Scheitern, sondern von Fortschritt.",
                ]},
            ]},
            {"h2": "Ein einfacher Start-Plan", "inhalt": [
                {"kopf": ["Täglich", "Was", "Zeit"], "tabelle": [
                    ["1", "eine Lektion mit Hören und lautem Nachsprechen", "10 min"],
                    ["2", "fällige Vokabeln wiederholen", "5 min"],
                    ["3", "zwei- bis dreimal pro Woche: ein kurzes Video", "5–10 min"],
                ]},
                "So entsteht in vier Wochen eine Grundlage, auf der alles Weitere aufbaut. Wie es danach weitergeht, zeigt der Plan für [drei Monate](/blog/spanisch-lernen-in-3-monaten/).",
            ]},
            {"h2": "Für Anfänger gebaut: Habloo", "inhalt": [
                "Habloo beginnt wirklich bei null: Die ersten Lektionen drehen sich um Begrüßung, Vorstellen und Zahlen, jede Zeile ist vertont, und die Grammatik kommt in kurzen **Bausteinen** genau dann, wenn du sie brauchst. Insgesamt sind es **150 Lektionen in sieben Modulen** bis zum freien Erzählen.",
                "Die ersten beiden Module sind kostenlos – du kannst im Browser sofort loslegen, ohne Konto und ohne Karte.",
            ]},
        ],
        "faq": [
            ("Wie lange dauert es, Spanisch zu lernen?", "Für einfache Gespräche (A1/A2) brauchen die meisten mit täglichem Üben drei bis sechs Monate. Für fließende Unterhaltungen (B1/B2) eher ein bis zwei Jahre."),
            ("Soll ich mit Grammatik oder Vokabeln anfangen?", "Mit ganzen Sätzen. Sie enthalten beides – und die Regel dahinter verstehst du danach viel leichter."),
            ("Spanien oder Lateinamerika – welches Spanisch soll ich lernen?", "Am Anfang ist das fast egal. Die Unterschiede liegen in Aussprache und einzelnen Wörtern; verstanden wirst du überall."),
        ],
    },
    {
        **plan("2027-01-11", "spanisch-hoerverstehen-verbessern", "hoeren", "Hören & Verstehen", "Hörverstehen verbessern",
               "Spanisch verstehen – so verbesserst du dein Hörverstehen", ["Hörverstehen", "zu schnell", "Muttersprachler verstehen"]),
        "lesezeit": 7,
        "seitentitel": "Spanisch Hörverstehen verbessern: 6 Methoden",
        "beschreibung": "Du liest Spanisch gut, aber Muttersprachler sind dir zu schnell? Warum das so ist und sechs Methoden, mit denen dein Hörverstehen spürbar besser wird.",
        "anreisser": "Das häufigste Problem nach ein paar Monaten Spanisch: Texte gehen gut, aber sobald jemand spricht, rauscht alles vorbei. Das ist normal – und es lässt sich gezielt trainieren.",
        "abschnitte": [
            {"h2": "Warum gesprochenes Spanisch so schnell wirkt", "inhalt": [
                "Spanisch hat viele Silben pro Sekunde, und Muttersprachler ziehen Wörter zusammen. Aus *para el* wird *pal*, aus *¿Qué vas a hacer?* wird ungefähr „kebasaser“. Dazu kommen Füllwörter wie *pues*, *o sea*, *bueno* und regionale Aussprache.",
                "Dein Kopf kennt die Wörter – aber nur in ihrer sauberen, einzelnen Form. Hörverstehen heißt, sie auch im Fluss wiederzuerkennen. Und das lernt man nur durch Hören.",
            ]},
            {"h2": "Sechs Methoden, die funktionieren", "inhalt": [
                {"h3": "1. Viel leicht Verständliches hören"},
                "Am meisten bringt Material, von dem du 70 bis 80 Prozent verstehst. Zu schwer frustriert, zu leicht langweilt.",
                {"h3": "2. Zweimal hören, einmal mit Text"},
                "Erst ohne Text den Inhalt erfassen, dann mit Untertiteln die Lücken schließen, dann noch einmal ohne. Beim dritten Mal verstehst du deutlich mehr.",
                {"h3": "3. Spanische statt deutscher Untertitel"},
                "Deutsche Untertitel helfen beim Verstehen der Handlung, aber kaum beim Lernen. Spanische verbinden Klang und Schriftbild.",
                {"h3": "4. Shadowing"},
                "Einen Satz hören, anhalten, laut nachsprechen – mit derselben Melodie. Wer Sätze selbst so spricht, erkennt sie beim Hören viel leichter.",
                {"h3": "5. Alltagsdialoge statt Nachrichten"},
                "Nachrichtensprecher reden klar, aber über Themen, die du selten brauchst. Gespräche im Café, beim Arzt oder an der Rezeption sind näher an deinem Alltag.",
                {"h3": "6. Regelmäßig statt viel"},
                "Täglich zehn Minuten bringen mehr als ein Film am Wochenende. Dein Ohr gewöhnt sich durch Wiederholung, nicht durch Masse.",
            ]},
            {"h2": "Was du je nach Niveau hören solltest", "inhalt": [
                {"kopf": ["Niveau", "Gut geeignet"], "tabelle": [
                    ["A1", "Lerndialoge, langsam gesprochen, kurze Szenen"],
                    ["A2", "Vlogs, Kochvideos, Reisevideos mit Untertiteln"],
                    ["B1", "Podcasts für Lernende, Interviews, Kinderserien"],
                    ["B2", "Serien, Nachrichten, Podcasts für Muttersprachler"],
                ]},
                "Mehr Ideen für Videos und den richtigen Umgang mit Untertiteln findest du in [Spanisch lernen mit Videos](/blog/spanisch-lernen-mit-videos/).",
            ]},
            {"h2": "Typische Fehler beim Hörtraining", "inhalt": [
                {"liste": [
                    "**Nebenbei laufen lassen:** Hintergrundberieselung trainiert kaum. Aufmerksames Hören schon.",
                    "**Jedes Wort verstehen wollen:** Ziel ist der Sinn, nicht die Wortliste.",
                    "**Immer dieselbe Stimme:** Wer nur eine Lehrerin hört, versteht später nur sie. Abwechslung bei Stimmen und Akzenten hilft.",
                ]},
            ]},
            {"h2": "Hörtraining in Habloo", "inhalt": [
                "In Habloo gibt es dafür zwei Werkzeuge. Die **Hörszenen** spielen Alltagsgespräche – im Café, beim Arzt, an der Hotelrezeption – erst ohne Text, dann mit, und mit Verständnisfragen danach. In der **Mediathek** schaust du echte spanische Videos und Lieder mit mitlaufenden Untertiteln; jedes Wort lässt sich antippen und landet mit einem Tipp im Vokabeltrainer.",
                "Ausgewählte Videos und die Szenen der ersten Module sind kostenlos.",
            ]},
        ],
        "faq": [
            ("Wie lange dauert es, bis ich Muttersprachler verstehe?", "Langsame, deutliche Sprache verstehen die meisten nach drei bis sechs Monaten täglichen Hörens. Schnelle Gespräche unter Freunden brauchen eher ein bis zwei Jahre."),
            ("Hilft es, Spanisch im Hintergrund laufen zu lassen?", "Ein wenig für den Klang der Sprache, aber kaum fürs Verstehen. Zehn Minuten aufmerksames Hören bringen mehr als eine Stunde nebenbei."),
            ("Spanisch aus Spanien oder Lateinamerika hören?", "Am besten beides. Wer verschiedene Akzente hört, versteht später mehr Menschen."),
        ],
    },
    {
        **plan("2027-01-18", "spanisch-fuer-den-urlaub", "reise", "Reise & Alltag", "Spanisch für den Urlaub",
               "Spanisch für den Urlaub – was du wirklich brauchst", ["Urlaub", "im Restaurant", "nach dem Weg fragen"]),
        "lesezeit": 7,
        "seitentitel": "Spanisch für den Urlaub: Die wichtigsten Sätze",
        "beschreibung": "Spanisch für den Urlaub lernen: die Sätze für Restaurant, Hotel, Einkaufen und Notfall, wie viel Vorbereitung reicht und ein Vier-Wochen-Plan vor der Reise.",
        "anreisser": "Für den Urlaub brauchst du kein perfektes Spanisch. Du brauchst rund hundert Sätze, die du ohne Nachdenken sagen kannst – und genug Hörverständnis, um die Antwort zu verstehen.",
        "abschnitte": [
            {"h2": "Was im Urlaub wirklich zählt", "inhalt": [
                "Die meisten Gespräche im Urlaub folgen einem Muster: begrüßen, etwas wollen, nachfragen, bezahlen, danken. Wer diese Muster sicher beherrscht, kommt durch fast jede Situation – und erlebt, wie anders Menschen reagieren, wenn man sie in ihrer Sprache anspricht.",
                {"kasten": ["Lieber zwanzig Sätze sicher als zweihundert halb. Im Gespräch bleibt keine Zeit zum Nachschlagen."], "titel": "Faustregel"},
            ]},
            {"h2": "Die wichtigsten Sätze nach Situation", "inhalt": [
                {"kopf": ["Situation", "Spanisch", "Deutsch"], "tabelle": [
                    ["Restaurant", "*Una mesa para dos, por favor.*", "Einen Tisch für zwei, bitte."],
                    ["Restaurant", "*¿Qué me recomienda?*", "Was empfehlen Sie mir?"],
                    ["Restaurant", "*La cuenta, por favor.*", "Die Rechnung, bitte."],
                    ["Hotel", "*Tengo una reserva a nombre de …*", "Ich habe eine Reservierung auf den Namen …"],
                    ["Weg", "*¿Dónde está la estación?*", "Wo ist der Bahnhof?"],
                    ["Einkaufen", "*¿Cuánto cuesta?*", "Wie viel kostet das?"],
                    ["Verstehen", "*¿Puede hablar más despacio?*", "Können Sie langsamer sprechen?"],
                    ["Notfall", "*Necesito un médico.*", "Ich brauche einen Arzt."],
                ]},
                "Dazu kommen Zahlen, Uhrzeiten und die Wörter für Essen und Getränke, die du auf der Karte wiedererkennen willst.",
            ]},
            {"h2": "Die Antwort verstehen", "inhalt": [
                "Die Frage auswendig zu können ist die halbe Miete. Die andere Hälfte ist, die Antwort zu verstehen – und die kommt schnell. Darum lohnt es sich, typische Antworten vorher oft gehört zu haben: *a la derecha* (rechts), *todo recto* (geradeaus), *¿algo más?* (sonst noch etwas?), *¿para llevar?* (zum Mitnehmen?).",
                "Kurze Alltagsdialoge mit echten Stimmen sind dafür das beste Training. Mehr dazu in [Hörverstehen verbessern](/blog/spanisch-hoerverstehen-verbessern/).",
            ]},
            {"h2": "Vier Wochen bis zur Reise", "inhalt": [
                {"kopf": ["Woche", "Schwerpunkt"], "tabelle": [
                    ["1", "Begrüßen, Höflichkeit, Zahlen, sich vorstellen"],
                    ["2", "Restaurant und Café: bestellen, nachfragen, bezahlen"],
                    ["3", "Hotel, Weg, Verkehrsmittel, Uhrzeiten"],
                    ["4", "Einkaufen, Notfall, Wiederholung aller Dialoge laut"],
                ]},
                "Täglich 15 bis 20 Minuten reichen. In der letzten Woche übst du jede Situation einmal komplett laut – am besten mit einem Gesprächspartner, der antwortet.",
            ]},
            {"h2": "Urlaubsspanisch mit Habloo", "inhalt": [
                "Habloo hat die Urlaubssituationen eingebaut: Die frühen Lektionen behandeln Café, Restaurant, Hotel und Wegbeschreibungen, die **Hörszenen** spielen genau diese Gespräche, und mit **Habla** übst du die Bestellung so oft du willst laut – ohne Kellner, der wartet.",
                "Die ersten beiden Module sind kostenlos und decken die wichtigsten Reisesituationen ab.",
            ]},
        ],
        "faq": [
            ("Wie lange brauche ich, um Spanisch für den Urlaub zu lernen?", "Vier bis sechs Wochen mit 15 bis 20 Minuten am Tag reichen für die wichtigsten Situationen."),
            ("Reicht Englisch in Spanien nicht?", "In Hotels und Touristenzentren oft schon. In kleinen Orten, auf Märkten und in Lateinamerika deutlich seltener – und mit Spanisch erlebst du das Land ganz anders."),
            ("Muss ich Grammatik lernen?", "Kaum. Für den Urlaub reichen feste Sätze und die Gegenwart. Grammatik hilft erst, wenn du eigene Sätze bauen willst."),
        ],
    },
    # ============================================================ Februar
    {
        **plan("2027-01-25", "ser-und-estar-unterschied", "grammatik", "Grammatik", "ser oder estar",
               "ser oder estar? Der Unterschied einfach erklärt", ["ser und estar", "ser oder estar"]),
        "lesezeit": 8,
        "seitentitel": "ser oder estar? Der Unterschied einfach erklärt",
        "beschreibung": "Wann sagt man ser, wann estar? Die Faustregeln mit Beispielen, die Wörter, deren Bedeutung sich ändert, typische Fehler und eine Übung zum Testen.",
        "anreisser": "Zwei Verben für „sein“ – das verwirrt fast jeden am Anfang. Dabei steckt eine ziemlich klare Logik dahinter: *ser* sagt, **was** etwas ist, *estar* sagt, **wie** oder **wo** es gerade ist.",
        "abschnitte": [
            {"h2": "Die Grundidee", "inhalt": [
                "*ser* beschreibt, was etwas ausmacht: Identität, Herkunft, Beruf, Eigenschaften. *estar* beschreibt einen Zustand oder einen Ort: wie es jemandem geht, wo etwas ist, was sich gerade verändert hat.",
                {"kopf": ["ser", "estar"], "tabelle": [
                    ["*Soy Ana.* – Ich bin Ana.", "*Estoy cansada.* – Ich bin müde."],
                    ["*Soy de Berlín.* – Ich komme aus Berlin.", "*Estoy en Madrid.* – Ich bin in Madrid."],
                    ["*Es profesor.* – Er ist Lehrer.", "*Está enfermo.* – Er ist krank."],
                    ["*La casa es grande.* – Das Haus ist groß.", "*La sopa está fría.* – Die Suppe ist kalt."],
                ]},
            ]},
            {"h2": "Wann ser?", "inhalt": [
                {"liste": [
                    "**Identität und Name:** *Es mi hermana.*",
                    "**Herkunft und Nationalität:** *Somos alemanes.*",
                    "**Beruf:** *Soy enfermera.*",
                    "**Eigenschaften:** *Es simpático. Es alta.*",
                    "**Uhrzeit und Datum:** *Son las tres. Es lunes.*",
                    "**Wo ein Ereignis stattfindet:** *La fiesta es en mi casa.*",
                ]},
            ]},
            {"h2": "Wann estar?", "inhalt": [
                {"liste": [
                    "**Befinden:** *¿Cómo estás? – Estoy bien.*",
                    "**Ort von Personen und Dingen:** *El baño está a la derecha.*",
                    "**Zustand, der sich ändern kann:** *La puerta está abierta.*",
                    "**Ergebnis einer Veränderung:** *Está casado.* (er hat geheiratet)",
                    "**Verlaufsform:** *Estoy comiendo.* – Ich esse gerade.",
                ]},
                {"kasten": ["Der Ort eines **Ereignisses** steht mit *ser* (*La fiesta es en la playa*), der Ort einer **Person oder Sache** mit *estar* (*Estoy en la playa*). An dieser Stelle stolpern fast alle einmal."], "titel": "Die Falle mit dem Ort"},
            ]},
            {"h2": "Wörter, die ihre Bedeutung ändern", "inhalt": [
                {"kopf": ["Wort", "mit ser", "mit estar"], "tabelle": [
                    ["listo", "klug", "fertig, bereit"],
                    ["aburrido", "langweilig", "gelangweilt"],
                    ["rico", "reich", "lecker"],
                    ["malo", "schlecht (Charakter)", "krank"],
                    ["verde", "grün (Farbe)", "unreif"],
                ]},
                "*Es aburrido* heißt also „er ist langweilig“, *está aburrido* „ihm ist langweilig“. Ein guter Grund, die beiden nicht zu verwechseln.",
            ]},
            {"h2": "Kurz testen", "inhalt": [
                "Welches Verb gehört in die Lücke? Auflösung darunter.",
                {"nummern": [
                    "Mi madre ___ médica.",
                    "¿Dónde ___ las llaves?",
                    "Hoy ___ muy cansado.",
                    "La reunión ___ en la oficina.",
                    "Este pastel ___ muy rico.",
                ]},
                "Auflösung: *es, están, estoy, es, está*.",
            ]},
            {"h2": "So übst du ser und estar in Habloo", "inhalt": [
                "In Habloo kommen *ser* und *estar* nicht als Tabelle am ersten Tag, sondern Schritt für Schritt: erst *soy* und *estoy* in festen Sätzen, dann ein kurzer **Grammatik-Baustein** mit der Regel und Übungen, später die Wörter mit doppelter Bedeutung. Die Sätze sind vertont, damit du sie auch hörst und nachsprichst.",
            ]},
        ],
        "faq": [
            ("Gibt es eine einfache Faustregel für ser und estar?", "*ser* = was etwas ist (Identität, Herkunft, Eigenschaft), *estar* = wie oder wo es gerade ist (Zustand, Ort)."),
            ("Warum heißt es „estoy muerto“ mit estar?", "Weil Tod als Ergebnis einer Veränderung gilt. Die Regel „dauerhaft = ser“ stimmt hier nicht – besser merkt man sich „Zustand nach einer Veränderung = estar“."),
            ("Sagt man „es casado“ oder „está casado“?", "Beides kommt vor, *está casado* ist im Alltag häufiger."),
        ],
    },
    {
        **plan("2027-02-01", "spanisch-lernen-mit-latein", "start", "Einstieg", "Spanisch mit Latein",
               "Spanisch lernen mit Latein- oder Französischkenntnissen", ["Latein", "Französisch", "Vorkenntnisse"]),
        "lesezeit": 6,
        "seitentitel": "Spanisch lernen mit Latein oder Französisch",
        "beschreibung": "Du hattest Latein oder Französisch in der Schule? Was dir beim Spanischlernen wirklich hilft, wo die Fallen liegen und wie du die Vorkenntnisse am besten nutzt.",
        "anreisser": "Wer Latein oder Französisch gelernt hat, startet bei Spanisch mit einem echten Vorsprung – oft ohne es zu merken. Ein paar Fallen gibt es trotzdem.",
        "abschnitte": [
            {"h2": "Was dir Latein bringt", "inhalt": [
                "Rund drei Viertel des spanischen Wortschatzes stammen aus dem Lateinischen. Viele Wörter erkennst du sofort: *aqua* wird *agua*, *tempus* wird *tiempo*, *amicus* wird *amigo*.",
                {"liste": [
                    "**Konjugation:** Das Prinzip von Endungen, die Person und Zeit anzeigen, ist dir vertraut.",
                    "**Grammatikbegriffe:** Indikativ, Konjunktiv, Imperfekt – du weißt, was gemeint ist.",
                    "**Lernerfahrung:** Du weißt, wie man Vokabeln und Formen systematisch lernt.",
                ]},
                "Was Latein nicht bringt: Hören und Sprechen. Latein lernt man lesend – Spanisch musst du hören und sprechen. Dort liegt dein eigentlicher Lernschwerpunkt.",
            ]},
            {"h2": "Was dir Französisch bringt", "inhalt": [
                "Französisch ist Spanisch noch näher: Artikel, Satzbau, Zeiten, sogar der Subjonctif funktionieren ähnlich. Wer Französisch auf B1 hatte, liest einfache spanische Texte oft schon nach wenigen Wochen.",
                {"kasten": ["Die Ähnlichkeit hat eine Kehrseite: Wörter rutschen durcheinander. Viele mit Französisch-Vorkenntnissen sagen *je* statt *yo* oder sprechen spanische Wörter französisch aus. Viel Hören hilft, die Sprachen zu trennen."], "titel": "Achtung, Vermischung"},
            ]},
            {"h2": "Falsche Freunde", "inhalt": [
                {"kopf": ["Spanisch", "klingt wie", "bedeutet"], "tabelle": [
                    ["*embarazada*", "embarrassed", "schwanger"],
                    ["*constipado*", "konstipiert", "erkältet"],
                    ["*largo*", "large", "lang"],
                    ["*éxito*", "exit", "Erfolg"],
                    ["*carpeta*", "carpet", "Mappe, Ordner"],
                ]},
            ]},
            {"h2": "So nutzt du deinen Vorsprung", "inhalt": [
                {"nummern": [
                    "**Schneller durch die Grundlagen:** Lektionen, die du verstehst, zügig durcharbeiten – aber trotzdem laut mitsprechen.",
                    "**Hören von Anfang an:** Dein Lesevorsprung ist groß, dein Ohr fängt bei null an.",
                    "**Aussprache bewusst lernen:** besonders *j*, *r/rr* und die klaren spanischen Vokale.",
                    "**Wortschatz ableiten:** Bei unbekannten Wörtern erst raten, dann nachschauen – das verankert.",
                ]},
            ]},
            {"h2": "Mit Vorkenntnissen in Habloo", "inhalt": [
                "In Habloo kannst du in deinem Tempo durch die ersten Module gehen und die Lektionen, die dir leichtfallen, schnell abschließen. Wo du wirklich gewinnst, sind die **Hörszenen**, die **Mediathek** mit echten Videos und das Sprechen mit **Habla** – genau die Bereiche, die Schullatein und -französisch nicht abdecken.",
            ]},
        ],
        "faq": [
            ("Ist Spanisch mit Latein leichter?", "Ja, besonders beim Wortschatz und Verständnis der Grammatik. Hören und Sprechen musst du trotzdem neu lernen."),
            ("Kann ich Spanisch und Französisch gleichzeitig lernen?", "Möglich, aber für Anfänger anstrengend, weil sich die Sprachen vermischen. Besser eine Sprache auf A2 bringen, dann die zweite dazunehmen."),
            ("Wie schnell komme ich mit Französisch-Vorkenntnissen voran?", "Lesen geht oft schon nach wenigen Wochen. Für flüssiges Sprechen brauchst du trotzdem regelmäßiges Hören und Sprechen über Monate."),
        ],
    },
    {
        **plan("2027-02-08", "spanisch-fuer-den-beruf", "beruf", "Beruf", "Spanisch für den Beruf",
               "Spanisch für den Beruf – vom Small Talk bis zum Meeting", ["Beruf", "im Job", "Business-Spanisch"]),
        "lesezeit": 7,
        "seitentitel": "Spanisch für den Beruf: So lernst du es gezielt",
        "beschreibung": "Spanisch im Job: welches Niveau du wofür brauchst, die wichtigsten Wendungen für Mails, Telefon und Meetings und wie du neben der Arbeit dranbleibst.",
        "anreisser": "Spanisch ist im Beruf mehr als ein Pluspunkt im Lebenslauf: Kunden in Spanien und Lateinamerika, Kollegen im Team, ein Standort in Mexiko. Wer gezielt lernt, kommt schneller zu brauchbarem Business-Spanisch als gedacht.",
        "abschnitte": [
            {"h2": "Welches Niveau brauchst du wofür?", "inhalt": [
                {"kopf": ["Situation", "Niveau"], "tabelle": [
                    ["Small Talk, Begrüßung, einfache Mails", "A2"],
                    ["Telefonate, Termine, Absprachen", "B1"],
                    ["Meetings, Präsentationen, Verhandlungen", "B2"],
                    ["Verträge, schwierige Gespräche", "C1"],
                ]},
                "Für die meisten Jobs ist B1 der Punkt, an dem Spanisch wirklich nützt. Mit täglich 20 bis 30 Minuten ist das in rund einem Jahr erreichbar.",
            ]},
            {"h2": "Wendungen, die du im Job sofort brauchst", "inhalt": [
                {"kopf": ["Spanisch", "Deutsch"], "tabelle": [
                    ["*Estimado/a …*", "Sehr geehrte/r …"],
                    ["*Le escribo para …*", "Ich schreibe Ihnen, um …"],
                    ["*Quedo a la espera de su respuesta.*", "Ich freue mich auf Ihre Antwort."],
                    ["*¿Podemos fijar una reunión?*", "Können wir einen Termin vereinbaren?"],
                    ["*¿Me lo puede repetir, por favor?*", "Können Sie das bitte wiederholen?"],
                    ["*Le paso con mi compañero.*", "Ich verbinde Sie mit meinem Kollegen."],
                ]},
                {"kasten": ["In Spanien duzt man sich im Job schnell, in Lateinamerika bleibt man oft länger beim *usted*. Im Zweifel mit *usted* beginnen und dem Gegenüber folgen."], "titel": "Du oder Sie?"},
            ]},
            {"h2": "Neben der Arbeit lernen – so klappt es", "inhalt": [
                {"liste": [
                    "**Pendelzeit nutzen:** Vokabeln und Hörübungen passen in Bahn und Bus.",
                    "**Mittagspause:** fünf Minuten laut sprechen bringen mehr als eine Stunde am Wochenende.",
                    "**Eigenen Wortschatz sammeln:** Fachbegriffe aus deinem Bereich in den Vokabeltrainer.",
                    "**Echtes Material:** Mails, Webseiten und Videos aus deiner Branche auf Spanisch.",
                ]},
            ]},
            {"h2": "Erst Alltag, dann Fachsprache", "inhalt": [
                "Ein häufiger Fehler: direkt mit Business-Vokabeln starten. Fachbegriffe sind oft international oder schnell gelernt – was fehlt, ist das Alltagsspanisch drumherum: nachfragen, zustimmen, widersprechen, Small Talk. Wer das sicher kann, kommt im Meeting viel weiter als jemand, der nur Fachwörter kennt.",
            ]},
            {"h2": "Business-Spanisch mit Habloo aufbauen", "inhalt": [
                "Habloo baut das Fundament: **150 Lektionen** vom ersten Satz bis zum freien Erzählen, ein **Vokabeltrainer**, in den du auch eigene Fachwörter legen kannst, und **Habla** für die Gesprächspraxis. In der **Mediathek** findest du mit Premium Videos zu jedem Thema – auch aus deiner Branche.",
                "Eine Lektion dauert zehn bis fünfzehn Minuten und passt so in jede Pendelstrecke.",
            ]},
        ],
        "faq": [
            ("Wie lange dauert es, Spanisch für den Beruf zu lernen?", "Für B1 brauchen die meisten mit täglichem Lernen ein bis anderthalb Jahre, für B2 etwa doppelt so lang."),
            ("Zahlt der Arbeitgeber Sprachkurse?", "Oft ja, wenn die Sprache für den Job nützlich ist. Fragen lohnt sich – auch nach Bildungsurlaub."),
            ("Spanisch für den Lebenslauf: wie gebe ich mein Niveau an?", "Am besten mit den Stufen des Europäischen Referenzrahmens (A1 bis C2) und ehrlich. Im Gespräch wird es oft kurz getestet."),
        ],
    },
    {
        **plan("2027-02-15", "spanische-aussprache-lernen", "sprechen", "Sprechen", "Spanische Aussprache",
               "Spanische Aussprache lernen – die Regeln und die Stolperfallen", ["Aussprache", "gerollte r", "Betonung"]),
        "lesezeit": 7,
        "seitentitel": "Spanische Aussprache lernen: Regeln & Tipps",
        "beschreibung": "Spanische Aussprache für Deutschsprachige: alle Regeln auf einen Blick, das gerollte r, die Betonung und die fünf typischen Fehler – mit Übungstipps.",
        "anreisser": "Spanisch spricht man fast so, wie man es schreibt. Wer die Regeln kennt und ein paar typische deutsche Gewohnheiten ablegt, wird schnell gut verstanden.",
        "abschnitte": [
            {"h2": "Die Buchstaben, die anders klingen", "inhalt": [
                {"kopf": ["Buchstabe", "Aussprache", "Beispiel"], "tabelle": [
                    ["*j*, *g* vor e/i", "wie „ch“ in „ach“", "*jamón, gente*"],
                    ["*c* vor e/i, *z*", "Spanien: wie engl. „th“, Lateinamerika: „s“", "*cena, zapato*"],
                    ["*ll*, *y*", "wie „j“ in „ja“", "*llamar, yo*"],
                    ["*ñ*", "wie „nj“", "*año, España*"],
                    ["*h*", "stumm", "*hola, hotel*"],
                    ["*v*", "wie „b“", "*vino, vaca*"],
                    ["*qu*", "wie „k“", "*queso, quiero*"],
                ]},
            ]},
            {"h2": "Das r – keine Panik", "inhalt": [
                "Spanisch hat zwei r-Laute: das einfache *r* ist ein einzelner Zungenschlag (*pero* – aber), das *rr* und das *r* am Wortanfang werden gerollt (*perro* – Hund, *rojo*).",
                "Das einfache *r* können fast alle sofort: Es klingt wie das schnelle „tt“ in amerikanisch „water“. Das gerollte *rr* braucht Übung – aber auch ohne wirst du verstanden. Wichtig ist nur, kein deutsches Rachen-R zu nehmen.",
                {"kasten": ["Sag schnell hintereinander „tedda, tedda, tedda“ und lass die Zunge locker. Daraus wird mit der Zeit ein Zungenschlag – und irgendwann ein Rollen."], "titel": "Übung fürs r"},
            ]},
            {"h2": "Betonung: drei einfache Regeln", "inhalt": [
                {"nummern": [
                    "Endet ein Wort auf Vokal, *n* oder *s*, liegt die Betonung auf der vorletzten Silbe: *casa* (CA-sa), *hablan* (HA-blan).",
                    "Endet es auf einen anderen Konsonanten, liegt sie auf der letzten: *hablar* (ha-BLAR), *ciudad* (ciu-DAD).",
                    "Ein Akzent zeigt jede Ausnahme an: *café* (ca-FÉ), *música* (MÚ-si-ca), *azúcar* (a-ZÚ-car).",
                ]},
                "Mit diesen drei Regeln kannst du jedes spanische Wort richtig betonen, auch wenn du es noch nie gehört hast.",
            ]},
            {"h2": "Fünf typische deutsche Fehler", "inhalt": [
                {"liste": [
                    "**Vokale zu lang oder zu offen:** Spanische Vokale sind kurz und klar, immer gleich.",
                    "**„sp“ und „st“ wie im Deutschen:** *España* ist „es-pa-nja“, nicht „Schpanja“.",
                    "**h aussprechen:** *hola* ist „ola“.",
                    "**v wie f:** *vino* klingt wie „bino“.",
                    "**Endungen verschlucken:** Spanisch spricht jede Silbe aus.",
                ]},
            ]},
            {"h2": "Aussprache üben mit Habloo", "inhalt": [
                "Aussprache lernt man durchs Ohr: In Habloo ist jedes Wort und jeder Satz vertont, die **Hörszenen** zeigen verschiedene Stimmen, und mit **Habla** sprichst du laut. Wenn Habla dich versteht, verstehen dich auch Menschen – und wenn nicht, hörst du dir den Satz noch einmal an.",
            ]},
        ],
        "faq": [
            ("Ist die spanische Aussprache schwer?", "Für Deutschsprachige eher leicht: Es gibt nur fünf Vokale und klare Regeln. Schwierig ist für viele nur das gerollte r."),
            ("Muss ich das r rollen können?", "Für die Verständlichkeit nicht unbedingt. Wichtig ist, dass du einen Zungen-Laut nimmst und kein deutsches Rachen-R."),
            ("Welche Aussprache soll ich lernen, Spanien oder Lateinamerika?", "Such dir eine aus und bleib dabei. Der größte Unterschied ist das *c/z*, das in Lateinamerika wie *s* klingt."),
        ],
    },
    # ============================================================ März – Juni (Texte folgen; ohne "abschnitte" wird nichts gebaut)
    {
        **plan("2027-02-22", "spanisch-lernen-mit-serien", "hoeren", "Hören & Verstehen", "Spanisch mit Serien",
               "Spanisch lernen mit Serien – welche sich lohnen und wie", ["Serien", "Netflix"]),
        "lesezeit": 7,
        "seitentitel": "Spanisch lernen mit Serien: Tipps & Empfehlungen",
        "beschreibung": "Mit Serien Spanisch lernen funktioniert – wenn du es richtig machst. Welche Serien für welches Niveau passen, wie du Untertitel einsetzt und wie aus Schauen Lernen wird.",
        "anreisser": "Serien sind das Lernmaterial, das man freiwillig anschaut. Aber eine Staffel nebenbei mit deutschen Untertiteln bringt fast nichts. Mit ein paar Regeln wird aus dem Serienabend echtes Hörtraining.",
        "abschnitte": [
            {"h2": "Warum Serien so gut funktionieren", "inhalt": [
                "Serien liefern, was Lehrbücher nicht können: echtes Tempo, echte Umgangssprache, Gestik und Situation dazu. Und sie haben einen eingebauten Motivator – du willst wissen, wie es weitergeht.",
                "Der Haken: Wer nur passiv zuschaut und die Handlung über deutsche Untertitel verfolgt, trainiert vor allem das Lesen auf Deutsch. Lernen passiert erst, wenn du aktiv zuhörst.",
                {"kasten": ["Eine Folge dreimal anschauen bringt mehr als drei verschiedene Folgen. Beim dritten Mal verstehst du Sätze, die beim ersten Mal nur Rauschen waren."], "titel": "Die wichtigste Regel"},
            ]},
            {"h2": "Die richtige Serie fürs richtige Niveau", "inhalt": [
                {"kopf": ["Niveau", "geeignet", "warum"], "tabelle": [
                    ["Anfänger (A1–A2)", "Lernserien wie *Extra en español*, kurze Videos mit klickbaren Untertiteln", "langsam, klar gesprochen, einfacher Wortschatz"],
                    ["Grundstufe (A2–B1)", "Familien- und Alltagsserien, Sitcoms", "viel Dialog, wiederkehrende Situationen"],
                    ["Mittelstufe (B1–B2)", "*La casa de papel*, *Las chicas del cable*, *El Ministerio del Tiempo*", "spannend, aber noch gut verständlich"],
                    ["Fortgeschritten (B2+)", "*Élite*, *Club de Cuervos* (Mexiko), *La Reina del Sur*", "schnell, viel Umgangssprache und Akzente"],
                ]},
                "Welche Serien gerade auf welchem Streamingdienst laufen, wechselt ständig. Such im Zweifel nach Originalsprache Spanisch und stell die Tonspur auf *Español*.",
            ]},
            {"h2": "So schaust du richtig", "inhalt": [
                {"nummern": [
                    "**Spanischer Ton, spanische Untertitel.** Deutsche Untertitel nur beim allerersten Durchgang, wenn überhaupt.",
                    "**Kurze Abschnitte.** Fünf Minuten konzentriert schlägt 45 Minuten nebenbei.",
                    "**Pausieren und nachsprechen.** Ein Satz, der dir gefällt? Stoppen, laut nachsagen, weiter.",
                    "**Wörter sammeln, aber wenige.** Pro Folge fünf neue Ausdrücke notieren – mehr bleiben ohnehin nicht hängen.",
                    "**Eine Serie, nicht zehn.** Wer bei einer Serie bleibt, gewöhnt sich an die Stimmen – und versteht jede Folge besser.",
                ]},
            ]},
            {"h2": "Spanien oder Lateinamerika?", "inhalt": [
                "Spanische Serien und lateinamerikanische klingen unterschiedlich: In Spanien hörst du das gelispelte *c/z* und *vosotros*, in Mexiko oder Argentinien *ustedes*, andere Wörter und eine andere Melodie. Für den Anfang ist es egal, womit du startest – nur ständiges Hin- und Herspringen macht es schwerer.",
            ]},
            {"h2": "Hörverstehen vorbereiten", "inhalt": [
                "Serien sind leichter, wenn die häufigsten Alltagswörter schon sitzen. Die Vokabellisten zu [Zahlen](/vokabeln/spanische-zahlen-1-bis-100/), [Familie](/vokabeln/familie-auf-spanisch/) und [Uhrzeit](/vokabeln/uhrzeit-auf-spanisch/) haben zu jedem Wort einen Beispielsatz. Mehr Methoden fürs Ohr stehen in [Spanisch-Hörverstehen verbessern](/blog/spanisch-hoerverstehen-verbessern/).",
            ]},
            {"h2": "Serien-Feeling in Habloo", "inhalt": [
                "Habloo hat eine **Mediathek mit echten Videos und antippbaren Untertiteln**: Du tippst auf ein Wort und siehst sofort die Übersetzung – und kannst es direkt in deinen Vokabeltrainer übernehmen. Die Mediathek ist dauerhaft kostenlos. Die **Hörszenen** trainieren Alltagsdialoge mit verschiedenen Stimmen – die perfekte Brücke zur ersten richtigen Serie.",
            ]},
        ],
        "faq": [
            ("Kann man mit Serien wirklich Spanisch lernen?", "Ja, als Hörtraining sind Serien hervorragend. Grammatik und Grundwortschatz solltest du aber zusätzlich strukturiert lernen."),
            ("Mit oder ohne Untertitel?", "Mit spanischen Untertiteln, nicht mit deutschen. Später ganz ohne."),
            ("Welche Serie ist gut für Anfänger?", "Am Anfang eignen sich Lernserien wie *Extra en español* und kurze Videos mit klickbaren Untertiteln besser als Netflix-Serien, die für Muttersprachler gemacht sind."),
        ],
    },
    plan("2027-03-01", "spanischer-grundwortschatz", "vokabeln", "Vokabeln", "Spanischer Grundwortschatz", "Spanischer Grundwortschatz – die Wörter, die du zuerst brauchst", ["Grundwortschatz", "häufigsten Wörter"]),
    plan("2027-03-08", "spanisch-lernen-mit-musik", "hoeren", "Hören & Verstehen", "Spanisch mit Musik", "Spanisch lernen mit Musik – so bleiben Lieder hängen", ["mit Musik", "Liedern", "Songtexte"]),
    plan("2027-03-15", "spanisch-lernen-ab-50", "start", "Einstieg", "Spanisch ab 50", "Spanisch lernen ab 50 – warum es nie zu spät ist", ["ab 50", "im Alter"]),
    plan("2027-03-22", "spanisch-lernen-auswandern", "reise", "Reise & Alltag", "Spanisch zum Auswandern", "Spanisch lernen vor dem Auswandern – was du vorher können solltest", ["Auswandern", "nach Spanien ziehen"]),
    plan("2027-03-29", "indefinido-oder-imperfecto", "grammatik", "Grammatik", "Indefinido oder Imperfecto", "Indefinido oder Imperfecto? Die Vergangenheit einfach erklärt", ["Indefinido", "Imperfecto", "Vergangenheit"]),
    plan("2027-04-05", "spanisch-15-minuten-am-tag", "motivation", "Dranbleiben", "15 Minuten am Tag", "Spanisch mit 15 Minuten am Tag – was realistisch ist", ["15 Minuten", "wenig Zeit"]),
    plan("2027-04-12", "spanisch-selbst-lernen", "start", "Einstieg", "Spanisch selbst lernen", "Spanisch selbst lernen – ohne Kurs, mit Plan", ["selbst lernen", "ohne Kurs", "Selbststudium"]),
    plan("2027-04-19", "spanisch-lernen-mit-podcasts", "hoeren", "Hören & Verstehen", "Spanisch mit Podcasts", "Spanisch lernen mit Podcasts – für jedes Niveau", ["Podcasts"]),
    plan("2027-04-26", "spanisch-konversation-ueben", "sprechen", "Sprechen", "Konversation üben", "Spanisch Konversation üben – auch ohne Tandempartner", ["Konversation", "Tandem"]),
    plan("2027-05-03", "spanisch-spanien-lateinamerika", "reise", "Reise & Alltag", "Spanien vs. Lateinamerika", "Spanisch in Spanien und Lateinamerika – die Unterschiede", ["Lateinamerika", "Mexiko", "Argentinien"]),
    plan("2027-05-10", "subjuntivo-einfach-erklaert", "grammatik", "Grammatik", "Subjuntivo", "Der Subjuntivo einfach erklärt – wann und wie", ["Subjuntivo"]),
    plan("2027-05-17", "spanisch-niveaus-a1-bis-c2", "start", "Einstieg", "Niveaus A1 bis C2", "Spanisch-Niveaus A1 bis C2 – was du auf welcher Stufe kannst", ["Sprachniveau", "Niveaustufen", "Referenzrahmen"]),
    plan("2027-05-24", "sprachreise-oder-app", "reise", "Reise & Alltag", "Sprachreise oder App", "Sprachreise oder App – was bringt mehr?", ["Sprachreise", "Sprachschule"]),
    plan("2027-05-31", "spanisch-lernen-fuer-den-partner", "start", "Einstieg", "Spanisch für den Partner", "Spanisch lernen für den Partner und die Familie", ["Partner", "Schwiegereltern"]),
    plan("2027-06-07", "spanisch-im-restaurant", "reise", "Reise & Alltag", "Spanisch im Restaurant", "Spanisch im Restaurant – bestellen wie ein Einheimischer", ["Tapas", "wie ein Einheimischer"]),
    plan("2027-06-14", "spanisch-kein-fortschritt", "motivation", "Dranbleiben", "Kein Fortschritt mehr?", "Kein Fortschritt mehr beim Spanisch? So kommst du übers Plateau", ["Plateau", "kein Fortschritt", "Mittelstufe"]),
    plan("2027-06-21", "spanische-redewendungen", "vokabeln", "Vokabeln", "Spanische Redewendungen", "Spanische Redewendungen, die du wirklich hörst", ["Redewendungen", "Sprichwörter"]),
]
