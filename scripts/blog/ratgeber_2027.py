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
    {
        **plan("2027-03-01", "spanischer-grundwortschatz", "vokabeln", "Vokabeln", "Spanischer Grundwortschatz", "Spanischer Grundwortschatz – die Wörter, die du zuerst brauchst", ["Grundwortschatz", "häufigsten Wörter"]),
        "lesezeit": 8,
        "seitentitel": "Spanischer Grundwortschatz: Die ersten 100 Wörter",
        "beschreibung": "Welche spanischen Wörter lohnen sich zuerst? Der Grundwortschatz nach Themen, die häufigsten Verben und kleinen Wörter – und ein Plan für 100 Wörter in einem Monat.",
        "anreisser": "Spanisch hat rund 100.000 Wörter. Für die ersten Gespräche brauchst du davon ein paar Hundert – und die ersten 100 tragen schon erstaunlich weit.",
        "abschnitte": [
            {"h2": "Warum die ersten 100 Wörter so viel bringen", "inhalt": [
                "Sprache ist ungleich verteilt: Eine kleine Gruppe von Wörtern taucht ständig auf, der Rest selten. Die 100 häufigsten spanischen Wörter machen ungefähr die Hälfte eines normalen Textes aus – vor allem kleine Wörter wie *de* (von), *que* (dass, was), *y* (und), *en* (in), *el / la* (der, die) und *no*.",
                {"kasten": ["Lern Wörter nie allein, sondern in einem kurzen Satz: nicht nur *querer* (wollen), sondern *Quiero un café* (Ich möchte einen Kaffee). Der Satz gibt dem Wort Halt – und die Grammatik lernst du nebenbei."], "titel": "Der wichtigste Tipp"},
            ]},
            {"h2": "Die kleinen Wörter, die überall stehen", "inhalt": [
                {"kopf": ["Spanisch", "Deutsch", "Beispiel"], "tabelle": [
                    ["*y*", "und", "*café y tostada*"],
                    ["*pero*", "aber", "*Es caro, pero bueno.*"],
                    ["*no*", "nein, nicht", "*No sé.*"],
                    ["*de*", "von, aus", "*Soy de Berlín.*"],
                    ["*en*", "in, an, auf", "*en casa, en Madrid*"],
                    ["*que*", "dass, der/die/das", "*Creo que sí.*"],
                    ["*también*", "auch", "*Yo también.*"],
                    ["*muy*", "sehr", "*Muy bien, gracias.*"],
                    ["*ya / todavía*", "schon / noch", "*Ya es tarde.*"],
                    ["*aquí / allí*", "hier / dort", "*Está aquí.*"],
                ]},
            ]},
            {"h2": "15 Verben, mit denen du fast alles sagst", "inhalt": [
                "Mit diesen Verben baust du die meisten Alltagssätze. Lern sie zuerst in der ich- und du-Form, dann kannst du sofort fragen und antworten:",
                {"liste": [
                    "*ser / estar* (sein) – *soy, eres / estoy, estás*",
                    "*tener* (haben) – *tengo, tienes*",
                    "*ir* (gehen, fahren) – *voy, vas*",
                    "*hacer* (machen) – *hago, haces*",
                    "*querer* (wollen) – *quiero, quieres*",
                    "*poder* (können) – *puedo, puedes*",
                    "*saber* (wissen) – *sé, sabes*",
                    "*hablar* (sprechen), *comer* (essen), *vivir* (wohnen)",
                    "*decir* (sagen), *ver* (sehen), *dar* (geben), *venir* (kommen), *gustar* (gefallen)",
                ]},
                "Wie die Endungen funktionieren, zeigen die Übungen zu den [Verben auf -ar](/uebungen/spanische-verben-auf-ar-uebung/) und den [unregelmäßigen Verben](/uebungen/unregelmaessige-verben-spanisch-uebung/).",
            ]},
            {"h2": "Die Themen für die ersten Wochen", "inhalt": [
                "Nach den kleinen Wörtern und Verben kommen die Themen, die in jedem ersten Gespräch auftauchen. Zu jedem gibt es eine Vokabelliste mit Beispielsätzen:",
                {"liste": [
                    "**Zahlen und Preise:** [Spanische Zahlen von 1 bis 100](/vokabeln/spanische-zahlen-1-bis-100/)",
                    "**Familie:** [Familie auf Spanisch](/vokabeln/familie-auf-spanisch/)",
                    "**Essen:** [Im Restaurant auf Spanisch](/vokabeln/im-restaurant-auf-spanisch/)",
                    "**Zeit:** [Wochentage und Monate](/vokabeln/wochentage-und-monate-auf-spanisch/)",
                    "**Beschreiben:** [Farben auf Spanisch](/vokabeln/farben-auf-spanisch/)",
                ]},
            ]},
            {"h2": "So lernst du 100 Wörter in einem Monat", "inhalt": [
                {"nummern": [
                    "**Fünf neue Wörter am Tag, nicht mehr.** Nach 20 Tagen sind es 100 – und sie sitzen.",
                    "**Immer mit Ton.** Ein Wort lesen und ein Wort hören sind zwei verschiedene Fähigkeiten.",
                    "**Wiederholen in Abständen.** Am nächsten Tag, nach drei Tagen, nach einer Woche.",
                    "**Laut sagen.** Ein Wort, das du einmal ausgesprochen hast, findest du im Gespräch schneller.",
                ]},
                "Viele Wörter bekommst du fast geschenkt: *hotel, chocolate, animal, música, teléfono* – Deutsch und Spanisch teilen Tausende Wörter lateinischen Ursprungs.",
            ]},
            {"h2": "Der Grundwortschatz in Habloo", "inhalt": [
                "Habloo baut den Wortschatz in genau dieser Reihenfolge auf: Die ersten Module drehen sich um Begrüßen, Zahlen, Familie und Essen, jedes Wort ist vertont, und der **Vokabeltrainer** holt Wörter zurück, kurz bevor du sie vergisst. Die ersten beiden Module, die Mediathek und der Vokabeltrainer sind ohne Zeitlimit kostenlos.",
            ]},
        ],
        "faq": [
            ("Wie viele Wörter brauche ich für ein einfaches Gespräch auf Spanisch?", "Etwa 500 bis 800 Wörter reichen für einfache Alltagsgespräche. Die ersten 100 decken schon Begrüßung, Vorstellen, Zahlen und einfache Fragen ab."),
            ("Was sind die häufigsten spanischen Wörter?", "Kleine Funktionswörter: *de, que, y, a, en, el, la, no, se, los, por, con, para, un, una* – dazu Verben wie *ser, estar, tener, ir, hacer*."),
            ("Funktionieren Karteikarten für spanische Vokabeln?", "Ja – mit Satz und Ton statt Einzelwort und mit Wiederholung in wachsenden Abständen. Digital geht das am einfachsten."),
        ],
    },
    {
        **plan("2027-03-08", "spanisch-lernen-mit-musik", "hoeren", "Hören & Verstehen", "Spanisch mit Musik", "Spanisch lernen mit Musik – so bleiben Lieder hängen", ["mit Musik", "Liedern", "Songtexte"]),
        "lesezeit": 6,
        "seitentitel": "Spanisch lernen mit Musik: So funktioniert es",
        "beschreibung": "Mit Musik Spanisch lernen: warum Lieder so gut im Kopf bleiben, wie du aus einem Song eine Lerneinheit machst und welche Künstler sich für welches Niveau eignen.",
        "anreisser": "Ein Lied, das dir gefällt, hörst du zwanzigmal freiwillig. Kein Lehrbuchtext schafft das. Mit ein paar Kniffen wird aus dem Ohrwurm Wortschatz, der bleibt.",
        "abschnitte": [
            {"h2": "Warum Lieder so gut hängen bleiben", "inhalt": [
                "Melodie und Rhythmus sind Gedächtnisstützen: Was gesungen wird, merken wir uns leichter als Gesprochenes. Dazu kommt die Wiederholung – Refrains wiederholen dieselben Sätze, und du hörst das Lied immer wieder.",
                "Lieder liefern außerdem echte Sprache: Umgangssprache, Gefühle, Bilder. Und sie trainieren das Ohr auf Tempo und Verschleifungen.",
                {"kasten": ["Liedtexte sind keine Grammatikvorlage. Dichter biegen die Sprache für Reim und Rhythmus, und manche Zeilen klingen im Alltag seltsam. Nimm vor allem Wortschatz und Ausdrücke mit."], "titel": "Gut zu wissen"},
            ]},
            {"h2": "So wird aus einem Lied eine Lerneinheit", "inhalt": [
                {"nummern": [
                    "**Erst nur hören.** Welche Wörter erkennst du? Worum könnte es gehen?",
                    "**Text lesen.** Den spanischen Text suchen und mitlesen, unbekannte Wörter markieren.",
                    "**Fünf Ausdrücke rausziehen.** Nicht alles übersetzen – nur die Zeilen, die dir gefallen.",
                    "**Mitsingen.** Erst mit Text, dann ohne. Mitsingen ist Aussprachetraining.",
                    "**Wiederholen.** Das Lied eine Woche lang täglich hören. Am Ende verstehst du es ohne Text.",
                ]},
            ]},
            {"h2": "Welche Musik für welches Niveau", "inhalt": [
                {"kopf": ["Niveau", "eignet sich", "warum"], "tabelle": [
                    ["Anfänger", "langsame Balladen und Pop, z. B. Jesse & Joy, Pablo Alborán", "klare Aussprache, einfache Sätze, viele Wiederholungen"],
                    ["Grundstufe", "Pop und Rock, z. B. Juanes, Shakira (spanische Songs), Alejandro Sanz", "Alltagswortschatz, gut verständlich"],
                    ["Mittelstufe", "Liedermacher wie Jorge Drexler, Rozalén", "dichtere Texte, schöne Sprache"],
                    ["Fortgeschritten", "Reggaeton, Rap, Flamenco", "schnell, viel Slang, starke Akzente"],
                ]},
                "Reggaeton ist der Sound des Sommers, aber nicht der einfachste Einstieg: schnelle Silben, karibischer Akzent und viel Slang. Lieber später.",
            ]},
            {"h2": "Kombinieren mit Wortschatz", "inhalt": [
                "Lieder handeln von denselben Themen wie dein Kurs: Liebe, Sonne, Regen, Nacht und Sommer. Die Liste [Wetter auf Spanisch](/vokabeln/wetter-auf-spanisch/) mit Beispielsätzen passt zu erstaunlich vielen Refrains. Mehr Ideen fürs Hörtraining findest du in [Spanisch lernen mit Serien](/blog/spanisch-lernen-mit-serien/).",
            ]},
            {"h2": "Hören lernen mit Habloo", "inhalt": [
                "Musik ist die Ergänzung, Habloo das Fundament: vertonte Lektionen, **Hörszenen** mit verschiedenen Stimmen und eine **Mediathek mit echten Videos und antippbaren Untertiteln** – ein Wort antippen, Übersetzung sehen, in den Vokabeltrainer übernehmen. Die Mediathek ist dauerhaft kostenlos.",
            ]},
        ],
        "faq": [
            ("Kann man mit Musik Spanisch lernen?", "Als Ergänzung sehr gut: für Wortschatz, Aussprache und Hörverstehen. Grammatik und Grundwortschatz solltest du zusätzlich strukturiert lernen."),
            ("Welche spanischen Lieder sind gut für Anfänger?", "Langsame Pop-Balladen mit klarer Aussprache, zum Beispiel von Jesse & Joy oder Pablo Alborán. Schnelle Genres wie Reggaeton eher später."),
            ("Soll ich Songtexte übersetzen?", "Nicht Wort für Wort. Zieh fünf Ausdrücke raus, die dir gefallen, und lern sie mit Ton."),
        ],
    },
    {
        **plan("2027-03-15", "spanisch-lernen-ab-50", "start", "Einstieg", "Spanisch ab 50", "Spanisch lernen ab 50 – warum es nie zu spät ist", ["ab 50", "im Alter"]),
        "lesezeit": 7,
        "seitentitel": "Spanisch lernen ab 50: So klappt es",
        "beschreibung": "Ist man mit 50, 60 oder 70 zu alt für Spanisch? Nein. Was Erwachsene beim Sprachenlernen sogar besser können als Kinder – und wie du deinen Vorteil nutzt.",
        "anreisser": "„Für mich ist es zu spät“ ist der häufigste Satz, den Menschen über 50 übers Sprachenlernen sagen. Er stimmt nicht. Erwachsene lernen anders als Kinder – aber nicht schlechter.",
        "abschnitte": [
            {"h2": "Was Erwachsene besser können", "inhalt": [
                "Kinder lernen Aussprache nebenbei, Erwachsene lernen dafür vieles schneller: Sie verstehen Regeln, erkennen Muster, kennen Lernstrategien und bringen einen großen Wortschatz mit – auch aus anderen Sprachen. Wer Latein, Französisch oder Englisch hatte, erkennt Hunderte spanische Wörter sofort.",
                "Dazu kommt Motivation: Wer mit 55 Spanisch lernt, tut es meist freiwillig, mit klarem Ziel – Urlaub, Enkel, Überwintern in Spanien.",
                {"kasten": ["Studien zeigen: Erwachsene machen am Anfang oft *schneller* Fortschritte als Kinder. Kinder holen erst nach Jahren auf – vor allem bei der Aussprache."], "titel": "Gut zu wissen"},
            ]},
            {"h2": "Was anders ist – und wie du damit umgehst", "inhalt": [
                {"liste": [
                    "**Das Gedächtnis braucht mehr Wiederholung.** Kein Problem: Kurze, regelmäßige Einheiten mit Wiederholung in Abständen gleichen das aus.",
                    "**Die Aussprache wird selten akzentfrei.** Muss sie auch nicht – verständlich reicht, und Spanisch ist für Deutschsprachige gut aussprechbar.",
                    "**Die Angst vor Fehlern ist größer.** Erwachsene wollen es richtig machen. Erlaub dir, holprig zu sprechen – Spanier freuen sich über jeden Versuch.",
                ]},
            ]},
            {"h2": "Der Plan, der für Erwachsene funktioniert", "inhalt": [
                {"nummern": [
                    "**Täglich 15 bis 20 Minuten**, am besten zur festen Zeit.",
                    "**Mit Ton lernen** – jedes Wort hören, bevor du es sprichst.",
                    "**Grammatik in kleinen Häppchen** – Erwachsene profitieren von Regeln, aber nicht von Tabellenbergen.",
                    "**Ein konkretes Ziel**: im Urlaub bestellen, mit den Nachbarn in der Ferienwohnung plaudern, ein Telefonat führen.",
                    "**Früh sprechen** – auch mit einer KI, wenn ein menschlicher Gesprächspartner fehlt.",
                ]},
                "Wer überlegt, den Winter in Spanien zu verbringen, findet die wichtigsten Wörter in [Wohnung und Möbel auf Spanisch](/vokabeln/wohnung-und-moebel-auf-spanisch/) und [Im Restaurant auf Spanisch](/vokabeln/im-restaurant-auf-spanisch/).",
            ]},
            {"h2": "Gut fürs Gehirn", "inhalt": [
                "Sprachenlernen gilt als eines der besten Trainings für das Gehirn: Gedächtnis, Aufmerksamkeit und Konzentration werden gleichzeitig gefordert. Und es macht schlicht Freude, nach ein paar Monaten die erste Speisekarte ohne Übersetzung zu lesen.",
            ]},
            {"h2": "Habloo – auch für Späteinsteiger", "inhalt": [
                "Habloo ist für kurze tägliche Einheiten gebaut: übersichtliche Lektionen, große Schrift, jedes Wort vertont, und ein Vokabeltrainer, der die Wiederholung übernimmt. Mit **Habla** übst du Sprechen in Ruhe, ohne Publikum. Die ersten beiden Module sind ohne Zeitlimit kostenlos.",
            ]},
        ],
        "faq": [
            ("Bin ich mit 60 zu alt, um Spanisch zu lernen?", "Nein. Erwachsene lernen anders als Kinder, aber nicht schlechter – oft am Anfang sogar schneller, weil sie Regeln und Muster verstehen."),
            ("Wie lange dauert es, bis ich mich auf Spanisch unterhalten kann?", "Mit täglich 15 bis 20 Minuten sind einfache Gespräche nach drei bis sechs Monaten realistisch."),
            ("Kurs oder App?", "Beides kann funktionieren. Wichtig ist Regelmäßigkeit: Eine App schafft tägliche Routine, ein Kurs oder Tandem bringt echte Gespräche."),
        ],
    },
    {
        **plan("2027-03-22", "spanisch-lernen-auswandern", "reise", "Reise & Alltag", "Spanisch zum Auswandern", "Spanisch lernen vor dem Auswandern – was du vorher können solltest", ["Auswandern", "nach Spanien ziehen"]),
        "lesezeit": 8,
        "seitentitel": "Spanisch lernen vor dem Auswandern: Was du brauchst",
        "beschreibung": "Auswandern nach Spanien: Wie viel Spanisch du vorher brauchst, welche Situationen in den ersten Wochen warten, welches Niveau realistisch ist – und wie du dich gezielt vorbereitest.",
        "anreisser": "Mieten, Behörden, Arzt, Nachbarn: Wer nach Spanien zieht, braucht Spanisch schneller, als ihm lieb ist. Englisch hilft an der Küste, aber nicht im Rathaus. Mit der richtigen Vorbereitung startest du entspannt.",
        "abschnitte": [
            {"h2": "Wie viel Spanisch brauchst du?", "inhalt": [
                "Für einen guten Start reicht **A2**: Du kannst dich vorstellen, einkaufen, nach dem Weg fragen, einfache Formulare verstehen und um Hilfe bitten. Für Arbeit und tiefere Freundschaften brauchst du später **B1 bis B2**.",
                {"kasten": ["In Katalonien, Valencia, Galicien und dem Baskenland gibt es eine zweite Amtssprache. Spanisch verstehen dort trotzdem alle – aber ein paar Wörter Katalanisch oder Galicisch öffnen Türen."], "titel": "Regionale Sprachen"},
            ]},
            {"h2": "Die Situationen der ersten Wochen", "inhalt": [
                {"liste": [
                    "**Wohnung:** Besichtigung, Mietvertrag (*el contrato de alquiler*), Kaution (*la fianza*), „Die Heizung funktioniert nicht“.",
                    "**Behörden:** NIE-Nummer, Anmeldung beim Rathaus (*el empadronamiento*), Termine (*la cita previa*).",
                    "**Bank und Telefon:** Konto eröffnen, Handyvertrag, Internetanschluss.",
                    "**Gesundheit:** Arzttermin, Apotheke, Notfall – *Me duele …* (Mir tut … weh).",
                    "**Nachbarn:** grüßen, sich vorstellen, Smalltalk im Treppenhaus.",
                ]},
                "Die Wörter für die neue Wohnung stehen in [Wohnung und Möbel auf Spanisch](/vokabeln/wohnung-und-moebel-auf-spanisch/), für den Arzt in [Körperteile auf Spanisch](/vokabeln/koerperteile-auf-spanisch/).",
            ]},
            {"h2": "Ein Plan für die sechs Monate vor dem Umzug", "inhalt": [
                {"nummern": [
                    "**Monat 1–2:** Grundlagen – Aussprache, Zahlen, Vorstellen, *ser/estar*, die häufigsten Verben.",
                    "**Monat 3–4:** Alltag – Einkaufen, Wohnung, Wege, Termine, die Vergangenheit (*pretérito perfecto*).",
                    "**Monat 5:** Behörden und Gesundheit – die Situationen oben gezielt üben, Formulare lesen.",
                    "**Monat 6:** Sprechen, Sprechen, Sprechen – Tandem, Kurs oder KI-Gesprächspartner.",
                ]},
            ]},
            {"h2": "Nach dem Umzug: dranbleiben", "inhalt": [
                "Der größte Fehler: in der Auswanderer-Blase bleiben. Wer nur mit anderen Deutschen Kontakt hat, lernt auch nach Jahren kaum Spanisch. Sprachaustausch (*intercambio*), ein Verein, ein Kurs an der Volkshochschule (*escuela oficial de idiomas*) oder ein Ehrenamt bringen dich mit Spaniern zusammen.",
            ]},
            {"h2": "Vorbereitung mit Habloo", "inhalt": [
                "Habloo deckt die Grundlagen in 150 Lektionen in sieben Modulen ab, mit Alltagsthemen, vertonten Dialogen und **Hörszenen**. Mit **Habla** übst du Gespräche – vom Telefonat mit dem Vermieter bis zum Termin auf dem Amt –, bevor sie ernst werden.",
            ]},
        ],
        "faq": [
            ("Welches Spanisch-Niveau brauche ich zum Auswandern?", "Für den Start A2, für Arbeit und Behörden ohne Hilfe B1 bis B2. Manche Berufe und die Staatsbürgerschaft verlangen offizielle Nachweise (DELE)."),
            ("Kommt man in Spanien mit Englisch durch?", "In Touristenorten an der Küste oft ja, auf Ämtern, beim Arzt und im Landesinneren selten. Spanisch macht den Alltag deutlich leichter."),
            ("Soll ich vor oder nach dem Umzug Spanisch lernen?", "Beides. Die Grundlagen vorher, damit die ersten Wochen entspannt sind – und danach dranbleiben, indem du so viel wie möglich mit Einheimischen sprichst."),
        ],
    },
    {
        **plan("2027-03-29", "indefinido-oder-imperfecto", "grammatik", "Grammatik", "Indefinido oder Imperfecto", "Indefinido oder Imperfecto? Die Vergangenheit einfach erklärt", ["Indefinido", "Imperfecto", "Vergangenheit"]),
        "lesezeit": 9,
        "seitentitel": "Indefinido oder Imperfecto? Einfach erklärt",
        "beschreibung": "Die zwei spanischen Vergangenheiten verständlich erklärt: wann indefinido, wann imperfecto, mit Faustregel, Signalwörtern, Bildung und den Verben, die ihre Bedeutung ändern.",
        "anreisser": "Deutsch sagt „ich sprach“ oder „ich habe gesprochen“ – Spanisch wählt zwischen *hablé* und *hablaba*, und der Unterschied ändert, was der Satz bedeutet. Ein Bild erklärt das meiste.",
        "abschnitte": [
            {"h2": "Das Bild: Bühne und Handlung", "inhalt": [
                "Stell dir eine Geschichte als Film vor. Das **imperfecto** baut die Bühne: Hintergrund, Beschreibung, was gerade los war. Das **indefinido** treibt die Handlung voran: einzelne Ereignisse, die passiert und abgeschlossen sind.",
                {"kopf": ["imperfecto (Hintergrund)", "indefinido (Ereignis)"], "tabelle": [
                    ["*Hacía sol y la playa estaba llena.* – Die Sonne schien, der Strand war voll.", "*De repente empezó a llover.* – Plötzlich fing es an zu regnen."],
                    ["*Cuando era niño, vivía en Sevilla.* – Als Kind wohnte ich in Sevilla.", "*En 2010 me mudé a Madrid.* – 2010 zog ich nach Madrid."],
                    ["*Leía cuando sonó el teléfono.* – Ich las gerade, als das Telefon klingelte.", "*Leí el libro en dos días.* – Ich las das Buch in zwei Tagen."],
                ]},
                {"kasten": ["Frag dich: Ist das ein abgeschlossenes Ereignis in der Geschichte (indefinido) oder Beschreibung, Gewohnheit oder laufende Situation dahinter (imperfecto)?"], "titel": "Die Faustregel"},
            ]},
            {"h2": "Signalwörter", "inhalt": [
                {"kopf": ["imperfecto", "indefinido"], "tabelle": [
                    ["*siempre, normalmente, a menudo* (immer, normalerweise, oft)", "*ayer, anoche, el lunes pasado* (gestern, gestern Abend, letzten Montag)"],
                    ["*cada día, todos los veranos* (jeden Tag, jeden Sommer)", "*una vez, de repente* (einmal, plötzlich)"],
                    ["*mientras* (während)", "*en 2015, hace dos años* (2015, vor zwei Jahren)"],
                ]},
            ]},
            {"h2": "Die Formen", "inhalt": [
                {"h3": "Imperfecto – sehr regelmäßig"},
                "*-ar*: *hablaba, hablabas, hablaba, hablábamos, hablabais, hablaban*. *-er/-ir*: *comía, comías, comía …* Nur drei unregelmäßige Verben: *ser (era), ir (iba), ver (veía)*.",
                {"h3": "Indefinido – unregelmäßiger"},
                "Regelmäßig: *hablé, hablaste, habló, hablamos, hablasteis, hablaron* und *comí, comiste, comió …* Wichtige Ausnahmen: *ser/ir → fui, fue*; *tener → tuve*; *hacer → hice*; *estar → estuve*; *poder → pude*.",
            ]},
            {"h2": "Verben, die ihre Bedeutung ändern", "inhalt": [
                {"liste": [
                    "*conocía* = ich kannte · *conocí* = ich lernte kennen",
                    "*sabía* = ich wusste · *supe* = ich erfuhr",
                    "*quería* = ich wollte · *quise* = ich versuchte · *no quise* = ich weigerte mich",
                    "*podía* = ich konnte (grundsätzlich) · *pude* = ich schaffte es",
                ]},
            ]},
            {"h2": "Und das pretérito perfecto?", "inhalt": [
                "In Spanien gibt es eine dritte Form: *he hablado* für Vergangenes, das noch zum „Heute“ gehört (*hoy, esta semana*). Wie sie gebildet wird, übst du in der [Übung zum pretérito perfecto](/uebungen/preterito-perfecto-uebung/). In Lateinamerika steht dafür meist das indefinido.",
                "Keine Panik bei Fehlern: Wer die Zeiten verwechselt, wird fast immer verstanden. Das Gefühl kommt mit dem Hören von Geschichten.",
            ]},
            {"h2": "Die Vergangenheit in Habloo", "inhalt": [
                "Habloo führt die Vergangenheitsformen über kurze Geschichten und vertonte Dialoge ein, sodass du Bühne und Handlung nebeneinander hörst. Mit **Habla** erzählst du selbst – was du am Wochenende gemacht hast, wie es als Kind war – und übst beide Zeiten laut.",
            ]},
        ],
        "faq": [
            ("Was ist der Unterschied zwischen indefinido und imperfecto?", "Das indefinido beschreibt abgeschlossene Ereignisse (*Ayer comí paella*). Das imperfecto beschreibt Hintergrund, Gewohnheiten und laufende Situationen (*De niño comía paella cada domingo*)."),
            ("Ist „früher habe ich immer …“ imperfecto?", "Ja. Gewohnheiten in der Vergangenheit stehen im imperfecto: *Jugaba al fútbol* – Ich habe (früher) Fußball gespielt."),
            ("Welche Vergangenheit lerne ich zuerst?", "In Spanien oft das pretérito perfecto, dann indefinido und imperfecto. Für Lateinamerika zuerst das indefinido."),
        ],
    },
    {
        **plan("2027-04-05", "spanisch-15-minuten-am-tag", "motivation", "Dranbleiben", "15 Minuten am Tag", "Spanisch mit 15 Minuten am Tag – was realistisch ist", ["15 Minuten", "wenig Zeit"]),
        "lesezeit": 6,
        "seitentitel": "Spanisch mit 15 Minuten am Tag: Was realistisch ist",
        "beschreibung": "Reichen 15 Minuten täglich, um Spanisch zu lernen? Was du damit in drei, sechs und zwölf Monaten schaffen kannst – und wie eine optimale Viertelstunde aussieht.",
        "anreisser": "Die meisten Menschen haben keine Stunde am Tag für Spanisch. Aber fast jeder hat 15 Minuten. Die gute Nachricht: Eine gut genutzte Viertelstunde täglich bringt mehr als zwei Stunden am Wochenende.",
        "abschnitte": [
            {"h2": "Warum kurz und täglich besser ist", "inhalt": [
                "Das Gedächtnis lernt durch Wiederholung über die Zeit, nicht durch Masse auf einmal. Wer jeden Tag kurz übt, holt Wörter immer wieder hervor – genau das verankert sie. Wer einmal pro Woche lange lernt, vergisst zwischendurch das meiste.",
                {"kasten": ["15 Minuten an 25 Tagen im Monat sind gut sechs Stunden – verteilt auf 25 Wiederholungsgelegenheiten. Das schlägt einen sechsstündigen Kurs-Samstag deutlich."], "titel": "Die Rechnung"},
            ]},
            {"h2": "Was in 15 Minuten realistisch ist", "inhalt": [
                {"kopf": ["Nach", "du kannst …"], "tabelle": [
                    ["1 Monat", "dich vorstellen, bis 100 zählen, einen Kaffee bestellen"],
                    ["3 Monate", "über dich, Familie und Arbeit in einfachen Sätzen sprechen"],
                    ["6 Monate", "kurze Alltagsgespräche führen, über Vergangenes erzählen"],
                    ["12 Monate", "dich über viele Themen unterhalten, Lernvideos verstehen"],
                ]},
            ]},
            {"h2": "Die perfekte Viertelstunde", "inhalt": [
                {"nummern": [
                    "**3 Minuten Wiederholung** – fällige Vokabeln aus dem Trainer.",
                    "**7 Minuten Neues** – eine kurze Lektion mit Ton.",
                    "**3 Minuten laut sprechen** – die neuen Sätze nachsagen oder kurz mit einer KI üben.",
                    "**2 Minuten Hören** – ein kurzer Dialog, ein Lied, ein Clip.",
                ]},
                "Was du in den ersten Wochen lernen solltest, steht im [spanischen Grundwortschatz](/blog/spanischer-grundwortschatz/). Für Abwechslung sorgen kurze Übungen, etwa zur [Verlaufsform mit estar + Gerundium](/uebungen/estar-gerundio-uebung/).",
            ]},
            {"h2": "So findest du die 15 Minuten", "inhalt": [
                {"liste": [
                    "**An eine Gewohnheit koppeln**: nach dem ersten Kaffee, in der Bahn, vor dem Abendessen.",
                    "**Handy statt Buch**: In der Bahn oder Warteschlange ist die App schneller zur Hand.",
                    "**Die Zwei-Tage-Regel**: Ein Tag Pause ist okay, zwei hintereinander nicht.",
                ]},
            ]},
            {"h2": "15 Minuten mit Habloo", "inhalt": [
                "Habloo ist genau dafür gebaut: kurze Lektionen, ein Vokabeltrainer, der dir nur die Wörter zeigt, die gerade fällig sind, Hörszenen für die Ohren und **Habla** für die letzten Minuten Sprechen. Die ersten beiden Module und der Vokabeltrainer sind ohne Zeitlimit kostenlos.",
            ]},
        ],
        "faq": [
            ("Reichen 15 Minuten am Tag, um Spanisch zu lernen?", "Für stetigen Fortschritt ja. Nach etwa drei Monaten sind einfache Gespräche möglich, nach einem Jahr Gespräche über viele Alltagsthemen."),
            ("Was ist besser: täglich 15 Minuten oder einmal pro Woche zwei Stunden?", "Täglich 15 Minuten. Das Gedächtnis braucht regelmäßige Wiederholung über die Zeit."),
            ("Was mache ich an Tagen ohne Zeit?", "Zwei Minuten Vokabelwiederholung reichen, um dranzubleiben. Hauptsache, die Kette reißt nicht."),
        ],
    },
    {
        **plan("2027-04-12", "spanisch-selbst-lernen", "start", "Einstieg", "Spanisch selbst lernen", "Spanisch selbst lernen – ohne Kurs, mit Plan", ["selbst lernen", "ohne Kurs", "Selbststudium"]),
        "lesezeit": 8,
        "seitentitel": "Spanisch selbst lernen: Der Plan ohne Kurs",
        "beschreibung": "Spanisch selbst lernen, ohne Sprachkurs: was du brauchst, wie du deine Woche planst, wie du ohne Lehrer sprechen übst – und die häufigsten Fehler beim Selbststudium.",
        "anreisser": "Kein fester Kurstermin, kein Lehrer, kein Klassenzimmer: Spanisch im Selbststudium ist flexibel und günstig. Es funktioniert aber nur mit einem Plan, der vier Dinge abdeckt – Wörter, Grammatik, Hören und Sprechen.",
        "abschnitte": [
            {"h2": "Geht das überhaupt – Spanisch ohne Kurs?", "inhalt": [
                "Ja. Spanisch ist für Deutschsprachige gut zugänglich: klare Aussprache, regelmäßige Schreibung, viele bekannte Wörter. Was ein Kurs bietet – Struktur, Rückmeldung, Gesprächspartner – kannst du dir heute selbst zusammenstellen.",
                {"kasten": ["Das größte Risiko beim Selbstlernen ist nicht fehlendes Talent, sondern fehlende Struktur. Wer jeden Tag neu überlegt, *was* er lernt, hört nach drei Wochen auf."], "titel": "Gut zu wissen"},
            ]},
            {"h2": "Die vier Bausteine", "inhalt": [
                {"kopf": ["Baustein", "womit", "wie oft"], "tabelle": [
                    ["Wortschatz", "Vokabeltrainer mit Wiederholung in Abständen", "täglich"],
                    ["Grammatik", "ein Kurs mit fester Reihenfolge, kurze Übungen", "3–4× pro Woche"],
                    ["Hören", "Dialoge, Videos, Podcasts, Musik", "täglich ein paar Minuten"],
                    ["Sprechen", "laut nachsprechen, KI-Gespräche, Tandem", "mindestens 3× pro Woche"],
                ]},
            ]},
            {"h2": "Eine Woche im Selbststudium", "inhalt": [
                {"liste": [
                    "**Montag bis Freitag**: 15–20 Minuten – Vokabeln wiederholen, eine Lektion, laut sprechen.",
                    "**Zwei Abende**: zusätzlich 10 Minuten Hören, etwa eine Serienszene oder ein Lied.",
                    "**Samstag**: eine Grammatik-Übung, z. B. zu [ser oder estar](/uebungen/ser-oder-estar-uebung/) oder [por oder para](/uebungen/por-oder-para-uebung/).",
                    "**Sonntag**: frei – oder ein kurzes Gespräch über deine Woche, laut oder mit einer KI.",
                ]},
            ]},
            {"h2": "Sprechen ohne Lehrer", "inhalt": [
                "Der schwierigste Teil im Selbststudium ist das Sprechen. Drei Wege, die funktionieren:",
                {"nummern": [
                    "**Selbstgespräche**: Beschreibe laut, was du gerade tust – *Estoy cocinando, ahora corto la cebolla …*",
                    "**KI-Gesprächspartner**: rund um die Uhr verfügbar, geduldig, ohne Publikum.",
                    "**Tandem**: Ein Muttersprachler hilft dir, du hilfst bei Deutsch.",
                ]},
                "Mehr dazu in [Spanisch sprechen üben mit KI](/blog/spanisch-sprechen-ueben-ki/).",
            ]},
            {"h2": "Die häufigsten Fehler", "inhalt": [
                {"liste": [
                    "**Nur lesen, nie hören** – dann verstehst du Texte, aber keine Menschen.",
                    "**Jede Woche eine neue Methode** – Bleib drei Monate bei einem Weg.",
                    "**Perfektion vor dem Sprechen** – Sprich ab Woche eins, mit Fehlern.",
                    "**Kein Ziel** – „Spanisch können“ ist zu vage. Besser: „Im Juni im Urlaub alles selbst bestellen.“",
                ]},
            ]},
            {"h2": "Selbst lernen mit Habloo", "inhalt": [
                "Habloo nimmt dir die Planung ab: 150 Lektionen in sieben Modulen in fester Reihenfolge, ein Vokabeltrainer mit Wiederholung in Abständen, eine Mediathek mit echten Videos und antippbaren Untertiteln und **Habla** als KI-Gesprächspartner. Die ersten beiden Module, die Mediathek und der Vokabeltrainer sind ohne Zeitlimit kostenlos.",
            ]},
        ],
        "faq": [
            ("Kann man Spanisch ohne Kurs lernen?", "Ja – mit einem strukturierten Plan aus Wortschatz, Grammatik, Hören und Sprechen und täglicher Routine."),
            ("Wie lange dauert es, Spanisch selbst zu lernen?", "Mit 20–30 Minuten am Tag ist A2 (einfache Alltagsgespräche) nach etwa sechs bis neun Monaten realistisch."),
            ("Wie übe ich Sprechen ohne Lehrer?", "Mit Selbstgesprächen, einem KI-Gesprächspartner oder einem Tandem. Wichtig ist, dass du laut sprichst – nicht nur im Kopf."),
        ],
    },
    {
        **plan("2027-04-19", "spanisch-lernen-mit-podcasts", "hoeren", "Hören & Verstehen", "Spanisch mit Podcasts", "Spanisch lernen mit Podcasts – für jedes Niveau", ["Podcasts"]),
        "lesezeit": 7,
        "seitentitel": "Spanisch lernen mit Podcasts: Tipps für jedes Niveau",
        "beschreibung": "Mit Podcasts Spanisch lernen: welche Arten von Podcasts für Anfänger, Mittelstufe und Fortgeschrittene passen, wie du aktiv statt nebenbei hörst – und wie viel es wirklich bringt.",
        "anreisser": "Beim Pendeln, beim Spülen, beim Joggen: Podcasts machen tote Zeit zu Hörtraining. Damit daraus echter Fortschritt wird, kommt es auf zwei Dinge an – das richtige Niveau und die richtige Art zu hören.",
        "abschnitte": [
            {"h2": "Warum Podcasts so gut funktionieren", "inhalt": [
                "Podcasts liefern viel gesprochenes Spanisch, ohne dass du auf einen Bildschirm schauen musst. Du hörst echte Stimmen, verschiedene Akzente und Themen, die dich interessieren. Und weil du sie überall hören kannst, kommen schnell viele Stunden zusammen.",
                {"kasten": ["Verstehst du weniger als die Hälfte, ist der Podcast zu schwer. Ideal sind 70–80 %: genug, um zu folgen, und genug Neues, um zu lernen."], "titel": "Die 70-Prozent-Regel"},
            ]},
            {"h2": "Was für welches Niveau passt", "inhalt": [
                {"kopf": ["Niveau", "Art von Podcast", "Woran du ihn erkennst"], "tabelle": [
                    ["Anfänger (A1–A2)", "Lernpodcasts mit langsamem Spanisch und Erklärungen", "kurze Folgen, Transkript, teils Deutsch oder Englisch"],
                    ["Mittelstufe (B1)", "Podcasts in „einfachem Spanisch“ für Lernende", "ganz auf Spanisch, langsam und deutlich"],
                    ["Obere Mittelstufe (B2)", "Geschichten-, Wissens- und Interviewpodcasts", "natürliches Tempo, klare Sprecher"],
                    ["Fortgeschritten (C1)", "Talk-, Comedy- und Nachrichtenpodcasts", "schnell, Umgangssprache, mehrere Stimmen"],
                ]},
                "Suche in deiner Podcast-App nach Begriffen wie *español fácil*, *spanish slow* oder *learn spanish* – und achte darauf, ob es ein Transkript gibt.",
            ]},
            {"h2": "Aktiv hören statt nebenbei", "inhalt": [
                {"nummern": [
                    "**Erst ohne Text hören.** Worum geht es? Welche Wörter erkennst du?",
                    "**Dann mit Transkript.** Lies mit und markiere fünf neue Ausdrücke.",
                    "**Ein drittes Mal ohne Text.** Jetzt verstehst du deutlich mehr.",
                    "**Shadowing**: Einen Abschnitt halblaut mitsprechen – trainiert Aussprache und Tempo.",
                ]},
                "Nebenbei hören ist nicht wertlos: Es gewöhnt dein Ohr an Rhythmus und Melodie. Aber Fortschritt beim Verstehen kommt vor allem aus aktivem Hören. Mehr Methoden stehen in [Spanisch Hörverstehen verbessern](/blog/spanisch-hoerverstehen-verbessern/).",
            ]},
            {"h2": "Podcasts und Wortschatz verbinden", "inhalt": [
                "Lernpodcasts drehen sich oft um Alltagsthemen: Einkaufen, Reisen, Arbeit, Gesundheit. Wenn du die passenden Wörter vorher kennst – etwa aus [Verkehrsmittel auf Spanisch](/vokabeln/verkehrsmittel-auf-spanisch/) –, verstehst du die Folge sofort besser.",
            ]},
            {"h2": "Hörtraining mit Habloo", "inhalt": [
                "Habloo bereitet dich auf Podcasts vor: jede Lektion mit Ton, **Hörszenen** mit verschiedenen Stimmen und eine **Mediathek mit echten Videos und antippbaren Untertiteln** – Wort antippen, Übersetzung sehen, in den Vokabeltrainer übernehmen. Die Mediathek ist ohne Zeitlimit kostenlos.",
            ]},
        ],
        "faq": [
            ("Kann man mit Podcasts Spanisch lernen?", "Als Hörtraining sehr gut. Wortschatz und Grammatik solltest du zusätzlich strukturiert lernen."),
            ("Welche Podcasts sind gut für Anfänger?", "Lernpodcasts mit langsamem Spanisch, kurzen Folgen und Transkript. Suche nach *español fácil* oder *spanish slow*."),
            ("Bringt Nebenbeihören etwas?", "Ein wenig – für Rhythmus und Melodie. Echte Fortschritte beim Verstehen kommen vom aktiven Hören mit Transkript und Wiederholung."),
        ],
    },
    {
        **plan("2027-04-26", "spanisch-konversation-ueben", "sprechen", "Sprechen", "Konversation üben", "Spanisch Konversation üben – auch ohne Tandempartner", ["Konversation", "Tandem"]),
        "lesezeit": 7,
        "seitentitel": "Spanisch Konversation üben: 6 Wege, auch allein",
        "beschreibung": "Spanisch sprechen üben, auch ohne Tandempartner: sechs Methoden vom Selbstgespräch bis zum KI-Gespräch, Sätze, die jedes Gespräch retten, und wie du die Angst vor Fehlern verlierst.",
        "anreisser": "Viele verstehen nach einem Jahr Spanisch schon eine Menge – und bekommen trotzdem kaum einen Satz heraus. Sprechen ist eine eigene Fertigkeit. Und die trainiert man nur, indem man spricht.",
        "abschnitte": [
            {"h2": "Warum Verstehen und Sprechen auseinanderfallen", "inhalt": [
                "Beim Hören erkennst du Wörter wieder. Beim Sprechen musst du sie selbst finden, in die richtige Form bringen und in Echtzeit aussprechen. Das sind zwei verschiedene Wege im Kopf – und der zweite wird nur durch Benutzen breiter.",
                {"kasten": ["Ein Satz, den du schon zehnmal laut gesagt hast, kommt im echten Gespräch wie von selbst. Ein Satz, den du nur gelesen hast, nicht."], "titel": "Die Grundregel"},
            ]},
            {"h2": "Sechs Wege, Sprechen zu üben", "inhalt": [
                {"nummern": [
                    "**Laut nachsprechen**: jeden Lektionssatz, jeden Dialog. Die einfachste und unterschätzteste Übung.",
                    "**Selbstgespräche**: Kommentiere deinen Alltag – *Ahora voy a preparar un café …* Dafür ist [ir a + Infinitiv](/uebungen/ir-a-infinitiv-uebung/) perfekt.",
                    "**Sprachnachrichten an dich selbst**: Eine Minute über deinen Tag, später anhören. Du hörst deine Fortschritte.",
                    "**KI-Gespräche**: rund um die Uhr, ohne Publikum, mit Korrekturen.",
                    "**Tandem**: Ein Muttersprachler übt Deutsch mit dir, du Spanisch mit ihm – online oder vor Ort.",
                    "**Kurze echte Gespräche**: im Urlaub, im spanischen Restaurant in deiner Stadt, mit Nachbarn.",
                ]},
            ]},
            {"h2": "Sätze, die jedes Gespräch retten", "inhalt": [
                {"kopf": ["Spanisch", "Deutsch"], "tabelle": [
                    ["*¿Puedes repetir, por favor?*", "Kannst du das bitte wiederholen?"],
                    ["*Más despacio, por favor.*", "Langsamer, bitte."],
                    ["*¿Cómo se dice … en español?*", "Wie sagt man … auf Spanisch?"],
                    ["*No sé cómo se dice.*", "Ich weiß nicht, wie man das sagt."],
                    ["*Es decir …*", "Das heißt …"],
                    ["*Bueno, pues …*", "Also, na ja … (Zeit gewinnen)"],
                ]},
            ]},
            {"h2": "Die Angst vor Fehlern verlieren", "inhalt": [
                {"liste": [
                    "**Fehler sind Information**, kein Versagen. Jeder korrigierte Fehler ist ein gelernter Satz.",
                    "**Spanischsprachige sind nachsichtig** – sie freuen sich, dass du es versuchst.",
                    "**Klein anfangen**: Ein KI-Gespräch ohne Publikum ist ein sicherer erster Schritt.",
                ]},
                "Mehr zu Gesprächen mit KI in [Spanisch sprechen üben mit KI](/blog/spanisch-sprechen-ueben-ki/).",
            ]},
            {"h2": "Sprechen mit Habla", "inhalt": [
                "In Habloo übst du mit **Habla**, dem KI-Gesprächspartner: frei über Alltagsthemen, im eigenen Tempo und ohne Publikum. 10 Minuten im Monat sind kostenlos, dazu laut nachsprechbare Sätze in jeder Lektion.",
            ]},
        ],
        "faq": [
            ("Wie kann ich Spanisch sprechen üben, wenn ich niemanden kenne?", "Mit lautem Nachsprechen, Selbstgesprächen, Sprachnachrichten an dich selbst und einem KI-Gesprächspartner. Später kommt ein Online-Tandem dazu."),
            ("Ab wann sollte ich anfangen zu sprechen?", "Ab der ersten Woche. Schon *Hola, me llamo …* laut zu sagen trainiert Aussprache und Selbstvertrauen."),
            ("Was mache ich, wenn mir ein Wort fehlt?", "Umschreiben oder fragen: *¿Cómo se dice … en español?* Das ist völlig normal und hält das Gespräch am Laufen."),
        ],
    },
    {
        **plan("2027-05-03", "spanisch-spanien-lateinamerika", "reise", "Reise & Alltag", "Spanien vs. Lateinamerika", "Spanisch in Spanien und Lateinamerika – die Unterschiede", ["Lateinamerika", "Mexiko", "Argentinien"]),
        'lesezeit': 8,
        'seitentitel': 'Spanisch in Spanien und Lateinamerika: Die Unterschiede',
        'beschreibung': 'Spanisch aus Spanien oder Lateinamerika lernen? Die echten Unterschiede bei Aussprache, vosotros und ustedes, Wortschatz und Vergangenheit – und warum es '
                        'weniger wichtig ist, als viele denken.',
        'anreisser': 'Kastilisch oder Mexikanisch? Argentinisch oder Kolumbianisch? Viele Lernende haben Angst, das „falsche“ Spanisch zu lernen. Die gute Nachricht: Es ist eine '
                     'Sprache, und Menschen aus Madrid und Mexiko-Stadt verstehen sich problemlos.',
        'abschnitte': [{'h2': 'Eine Sprache, viele Akzente',
                        'inhalt': ['Spanisch hat rund 500 Millionen Muttersprachler in über 20 Ländern. Die Unterschiede sind etwa so groß wie zwischen Deutsch in Hamburg, Wien und '
                                   'Zürich: Akzent, ein paar Grammatikpunkte und Alltagswörter. Nachrichten, Bücher und Lehrwerke sind fast überall gleich.',
                                   {'kasten': ['Für Reisen nach Spanien und das Leben in Europa liegt das spanische Spanisch nahe, für Lateinamerika das lateinamerikanische. Wechseln '
                                               'kannst du jederzeit – der Kern ist derselbe.'],
                                    'titel': 'Welches soll ich lernen?'}]},
                       {'h2': 'Aussprache',
                        'inhalt': [{'liste': ['**c/z wie englisches „th“**: In den meisten Teilen Spaniens klingt *cerveza* wie „thervetha“. In Lateinamerika (und Teilen Südspaniens) '
                                              'wie „serwesa“.',
                                              '**ll und y**: In Argentinien und Uruguay klingen sie wie „sch“: *calle* → „casche“.',
                                              '**Verschlucktes s**: In der Karibik, in Andalusien und an vielen Küsten wird das *s* am Silbenende leise: *¿cómo estás?* → „¿cómo etá?“']},
                                   'Mehr zur Aussprache in [Spanische Aussprache lernen](/blog/spanische-aussprache-lernen/).']},
                       {'h2': 'vosotros, ustedes und vos',
                        'inhalt': [{'kopf': ['', 'Spanien', 'Lateinamerika'],
                                    'tabelle': [['ihr (vertraut)', '*vosotros sois*', '*ustedes son*'],
                                                ['Sie (Plural, höflich)', '*ustedes son*', '*ustedes son*'],
                                                ['du', '*tú eres*', '*tú eres* / *vos sos* (Argentinien, Uruguay, Mittelamerika)']]},
                                   'Wer lateinamerikanisches Spanisch lernt, kann *vosotros* anfangs weglassen. Wer spanisches Spanisch lernt, versteht *ustedes* trotzdem überall.']},
                       {'h2': 'Alltagswörter, die sich unterscheiden',
                        'inhalt': [{'kopf': ['Deutsch', 'Spanien', 'Lateinamerika'],
                                    'tabelle': [['Auto', '*el coche*', '*el carro* / *el auto*'],
                                                ['Handy', '*el móvil*', '*el celular*'],
                                                ['Computer', '*el ordenador*', '*la computadora*'],
                                                ['Bus', '*el autobús*', '*el camión* (Mexiko), *el colectivo* (Argentinien)'],
                                                ['Kartoffel', '*la patata*', '*la papa*'],
                                                ['Auto fahren', '*conducir*', '*manejar*']]},
                                   'Vorsicht bei *coger* (nehmen): In Spanien völlig normal, in Mexiko und Argentinien vulgär – dort sagt man *tomar*: *tomar el autobús*. Mehr dazu in '
                                   '[Verkehrsmittel auf Spanisch](/vokabeln/verkehrsmittel-auf-spanisch/).']},
                       {'h2': 'Grammatik: die Vergangenheit',
                        'inhalt': ['In Spanien nimmt man für Heutiges oft das Perfekt: *Hoy he comido paella.* In weiten Teilen Lateinamerikas das Indefinido: *Hoy comí paella.* Beides '
                                   'ist richtig und wird überall verstanden. Mehr dazu in der [Übung zum Pretérito Perfecto](/uebungen/preterito-perfecto-uebung/) und im '
                                   '[Ratgeber zu Indefinido und Imperfecto](/blog/indefinido-oder-imperfecto/).']},
                       {'h2': 'Habloo und die verschiedenen Spanisch-Varianten',
                        'inhalt': ['Habloo lehrt ein klares Standardspanisch, das von Madrid bis Mexiko-Stadt verstanden wird. In der **Mediathek** mit echten Videos hörst du '
                                   'verschiedene Akzente mit antippbaren Untertiteln. Und **Habla**, der KI-Gesprächspartner, versteht dich, egal welche Variante du übst.']}],
        'faq': [('Soll ich Spanisch aus Spanien oder Lateinamerika lernen?',
                 'Das, was du am meisten brauchst – aber keine Sorge: Sprecher beider Varianten verstehen sich problemlos, und wechseln ist später leicht.'),
                ('Benutzt man in Lateinamerika vosotros?', 'Nein. Dort heißt „ihr“ immer *ustedes*. In Argentinien und Uruguay ersetzt *vos* das *tú*.'),
                ('Ist mexikanisches Spanisch sehr anders?', 'Nicht sehr: Aussprache ohne „th“, einige Wörter wie *carro, celular, camión* und das Indefinido statt des Perfekts.')],
    },
    {
        **plan("2027-05-10", "subjuntivo-einfach-erklaert", "grammatik", "Grammatik", "Subjuntivo", "Der Subjuntivo einfach erklärt – wann und wie", ["Subjuntivo"]),
        'lesezeit': 9,
        'seitentitel': 'Subjuntivo einfach erklärt: Wann und wie',
        'beschreibung': 'Der spanische Subjuntivo ohne Angst: wie du ihn bildest, die fünf häufigsten Auslöser – Wünsche, Gefühle, Zweifel, ojalá, cuando – und wann du ihn wirklich '
                        'brauchst.',
        'anreisser': 'Für viele ist der Subjuntivo der Moment, in dem Spanisch „schwer“ wird. Dabei folgt er einer klaren Logik: Er steht, wenn etwas nicht als Tatsache gemeint ist – '
                     'sondern als Wunsch, Gefühl, Zweifel oder noch nicht Passiertes.',
        'abschnitte': [{'h2': 'Was ist der Subjuntivo?',
                        'inhalt': ['Der Subjuntivo ist keine Zeit, sondern ein **Modus**: Er zeigt, wie der Sprecher etwas meint. Der Indikativ sagt „so ist es“, der Subjuntivo „so soll '
                                   'es sein“, „so wäre es schön“ oder „ob das so ist?“. Im Deutschen gibt es das nur noch in Resten („Es lebe …“).',
                                   {'kasten': ['*Sé que vienes.* – Ich weiß, dass du kommst (Tatsache, Indikativ). *Quiero que vengas.* – Ich will, dass du kommst (Wunsch, Subjuntivo).'],
                                    'titel': 'Der Unterschied in einem Satz'}]},
                       {'h2': 'So bildest du ihn',
                        'inhalt': ['Nimm die **ich-Form im Präsens**, streich das *-o* und hänge die „falsche“ Endung an: **-ar-Verben bekommen -e**, **-er/-ir-Verben bekommen -a**.',
                                   {'kopf': ['', 'hablar', 'comer', 'tener (tengo)'],
                                    'tabelle': [['yo', '*hable*', '*coma*', '*tenga*'],
                                                ['tú', '*hables*', '*comas*', '*tengas*'],
                                                ['él / ella', '*hable*', '*coma*', '*tenga*'],
                                                ['nosotros', '*hablemos*', '*comamos*', '*tengamos*'],
                                                ['vosotros', '*habléis*', '*comáis*', '*tengáis*'],
                                                ['ellos', '*hablen*', '*coman*', '*tengan*']]},
                                   'Unregelmäßig sind vor allem *ser (sea), ir (vaya), estar (esté), saber (sepa), haber (haya), dar (dé)*.']},
                       {'h2': 'Die fünf häufigsten Auslöser',
                        'inhalt': [{'nummern': ['**Wünsche und Aufforderungen**: *Quiero que, espero que, necesito que* – *Espero que te guste.*',
                                                '**Gefühle**: *Me alegra que, me molesta que, siento que* – *Me alegra que estés aquí.*',
                                                '**Zweifel und Verneinung**: *No creo que, dudo que* – *No creo que llueva.*',
                                                '**ojalá** (hoffentlich): *¡Ojalá haga sol mañana!*',
                                                '**cuando + Zukunft**: *Cuando llegues, llámame.* – Wenn du ankommst, ruf mich an.']},
                                   {'kasten': ['*Creo que* + Indikativ, *no creo que* + Subjuntivo: *Creo que viene* – *No creo que venga.*'], 'titel': 'Typische Falle'}]},
                       {'h2': 'Feste Wendungen zum Auswendiglernen',
                        'inhalt': [{'kopf': ['Spanisch', 'Deutsch'],
                                    'tabelle': [['*¡Que te mejores!*', 'Gute Besserung!'],
                                                ['*¡Que lo pases bien!*', 'Viel Spaß!'],
                                                ['*¡Que aproveche!*', 'Guten Appetit!'],
                                                ['*¡Que tengas un buen día!*', 'Hab einen schönen Tag!'],
                                                ['*Cuando quieras.*', 'Wann du willst.'],
                                                ['*Lo que sea.*', 'Egal was.']]},
                                   'Diese Sätze kannst du sofort benutzen – ganz ohne Regelwissen. Der verneinte Imperativ ist übrigens auch Subjuntivo: *¡No hables!* (siehe '
                                   '[Imperativ-Übung](/uebungen/spanischer-imperativ-uebung/)).']},
                       {'h2': 'Wann musst du ihn können?',
                        'inhalt': ['Für A1 und A2 reicht es, die festen Wendungen zu kennen und *ojalá* zu verstehen. Ab B1 wird der Subjuntivo wichtig, ab B2 auch in der Vergangenheit '
                                   '(*quisiera, hubiera*). Wer ihn anfangs falsch benutzt, wird trotzdem verstanden – keine Panik.']},
                       {'h2': 'Subjuntivo mit Habloo',
                        'inhalt': ['In Habloo kommt der Subjuntivo dann, wenn du ihn brauchst – mit vielen Beispielsätzen, die du hörst und nachsprichst. Mit **Habla** übst du Wünsche '
                                   'und Meinungen im Gespräch, bis *espero que* und *no creo que* von selbst kommen.']}],
        'faq': [('Wann benutzt man den Subjuntivo?', 'Wenn etwas nicht als Tatsache gemeint ist: bei Wünschen, Gefühlen, Zweifeln, nach *ojalá* und nach *cuando* mit Zukunftsbezug.'),
                ('Wie bildet man den Subjuntivo?', 'ich-Form Präsens ohne *-o*, dann -ar-Verben mit *-e*, -er/-ir-Verben mit *-a*: *hablo → hable, como → coma*.'),
                ('Ab welchem Niveau braucht man den Subjuntivo?', 'Feste Wendungen ab A2, aktiv ab B1. Davor wirst du auch ohne ihn verstanden.')],
    },
    {
        **plan("2027-05-17", "spanisch-niveaus-a1-bis-c2", "start", "Einstieg", "Niveaus A1 bis C2", "Spanisch-Niveaus A1 bis C2 – was du auf welcher Stufe kannst", ["Sprachniveau", "Niveaustufen", "Referenzrahmen"]),
        'lesezeit': 7,
        'seitentitel': 'Spanisch-Niveaus A1 bis C2: Was du wann kannst',
        'beschreibung': 'A1, A2, B1, B2, C1, C2: was die Sprachniveaus im Spanischen bedeuten, was du auf jeder Stufe kannst, wie lange du dafür brauchst und welche Prüfung (DELE, '
                        'SIELE) es gibt.',
        'anreisser': '„Ich habe B1“ – aber was heißt das eigentlich? Der Gemeinsame Europäische Referenzrahmen teilt Sprachkenntnisse in sechs Stufen ein. Wer weiß, wo er steht, kann '
                     'sein nächstes Ziel viel besser planen.',
        'abschnitte': [{'h2': 'Die sechs Stufen im Überblick',
                        'inhalt': [{'kopf': ['Niveau', 'Du kannst …', 'Zeit bei 20–30 Min./Tag'],
                                    'tabelle': [['A1', 'dich vorstellen, bestellen, einfache Fragen stellen', '1–3 Monate'],
                                                ['A2', 'über Alltag, Familie, Arbeit sprechen; einfache Gespräche', '4–8 Monate'],
                                                ['B1', 'über die meisten Alltagsthemen sprechen, Meinungen begründen, Reisen ohne Hilfe', '1–2 Jahre'],
                                                ['B2', 'fließend mit Muttersprachlern reden, Serien mit Untertiteln verstehen', '2–3 Jahre'],
                                                ['C1', 'komplexe Texte, Beruf und Studium auf Spanisch', '3–5 Jahre'],
                                                ['C2', 'nahezu muttersprachlich', 'viele Jahre']]},
                                   {'kasten': ['Die Zeiten sind Richtwerte. Wer viel hört und spricht, ist schneller; wer nur liest, langsamer.'], 'titel': 'Gut zu wissen'}]},
                       {'h2': 'A1 und A2: die Grundstufe',
                        'inhalt': ['Auf A1 lernst du die Basis: Präsens, *ser* und *estar*, die wichtigsten 500 Wörter. Auf A2 kommen die Vergangenheit (Perfekt und Indefinido), die '
                                   'nahe Zukunft mit *ir a* und Alltagsthemen wie Einkaufen und Arzt dazu. Für den Urlaub ist A2 ein sehr gutes Ziel.',
                                   'Passende Übungen: [ser oder estar](/uebungen/ser-oder-estar-uebung/), [ir a + Infinitiv](/uebungen/ir-a-infinitiv-uebung/), '
                                   '[Pretérito Perfecto](/uebungen/preterito-perfecto-uebung/).']},
                       {'h2': 'B1 und B2: die Mittelstufe',
                        'inhalt': ['Auf B1 kannst du dich in fast allen Alltagssituationen behaupten, erzählen, begründen und den [Subjuntivo](/blog/subjuntivo-einfach-erklaert/) in '
                                   'festen Strukturen benutzen. B2 ist das Niveau, auf dem Gespräche mit Muttersprachlern locker werden und du Serien wirklich genießt.',
                                   {'kasten': ['Zwischen B1 und B2 erleben viele ein Plateau: Man versteht viel, kommt aber gefühlt nicht weiter. Dann helfen mehr echtes Hören und mehr '
                                               'freies Sprechen.'],
                                    'titel': 'Typisch für die Mittelstufe'}]},
                       {'h2': 'C1 und C2: die Oberstufe',
                        'inhalt': ['C1 brauchst du, wenn du auf Spanisch studieren oder anspruchsvoll arbeiten willst. C2 ist fast muttersprachlich – für die meisten Lernenden kein '
                                   'nötiges Ziel.']},
                       {'h2': 'Prüfungen: DELE und SIELE',
                        'inhalt': [{'liste': ['**DELE** (Instituto Cervantes): offizielles Diplom, für jedes Niveau einzeln, lebenslang gültig.',
                                              '**SIELE**: digitale Prüfung, ein Test für A1 bis C1, Ergebnis fünf Jahre gültig.',
                                              'Für die spanische Staatsbürgerschaft wird in der Regel DELE A2 verlangt.']}]},
                       {'h2': 'Dein Niveau mit Habloo',
                        'inhalt': ['Habloo führt dich in 150 Lektionen und sieben Modulen von den ersten Wörtern bis in die Mittelstufe – in fester Reihenfolge, mit Ton und Übungen. Die '
                                   'ersten beiden Module sind ohne Zeitlimit kostenlos, also ein guter Test, wo du gerade stehst.']}],
        'faq': [('Wie lange dauert es bis B1 in Spanisch?',
                 'Mit 20–30 Minuten täglich etwa ein bis zwei Jahre, mit Intensivkursen oder Aufenthalt in einem spanischsprachigen Land deutlich schneller.'),
                ('Welches Niveau brauche ich für den Urlaub?', 'A2 reicht für die meisten Situationen: bestellen, einkaufen, nach dem Weg fragen, Smalltalk.'),
                ('Was ist der Unterschied zwischen DELE und SIELE?', 'DELE prüft ein Niveau und gilt lebenslang. SIELE prüft A1 bis C1 in einem digitalen Test und gilt fünf Jahre.')],
    },
    {
        **plan("2027-05-24", "sprachreise-oder-app", "reise", "Reise & Alltag", "Sprachreise oder App", "Sprachreise oder App – was bringt mehr?", ["Sprachreise", "Sprachschule"]),
        'lesezeit': 7,
        'seitentitel': 'Sprachreise oder App: Was bringt mehr?',
        'beschreibung': 'Sprachreise nach Spanien oder Lern-App zu Hause? Kosten, Fortschritt, Vor- und Nachteile im ehrlichen Vergleich – und warum die beste Lösung oft beides ist.',
        'anreisser': 'Zwei Wochen Sprachschule in Málaga klingen verlockend: Sonne, Unterricht, Tapas. Aber bringt eine Sprachreise wirklich mehr als ein Jahr mit der App? Die Antwort '
                     'hängt davon ab, wann und wie du sie einsetzt.',
        'abschnitte': [{'h2': 'Der Vergleich',
                        'inhalt': [{'kopf': ['', 'Sprachreise', 'App'],
                                    'tabelle': [['Kosten', 'ca. 800–2.000 € für zwei Wochen inkl. Unterkunft', '0–10 € im Monat'],
                                                ['Zeitaufwand', '1–4 Wochen am Stück', '15–30 Minuten täglich, dauerhaft'],
                                                ['Sprechen', 'sehr viel, mit echten Menschen', 'mit KI, Nachsprechen, eigenem Tempo'],
                                                ['Nachhaltigkeit', 'Schub, der ohne Weiterlernen verblasst', 'Gewohnheit, die bleibt'],
                                                ['Motivation', 'enorm – Erlebnis, Kontakte, Kultur', 'hängt an der täglichen Routine']]}]},
                       {'h2': 'Wann sich eine Sprachreise lohnt',
                        'inhalt': [{'liste': ['**Ab A2**: Dann verstehst du genug, um vom Alltag vor Ort wirklich zu profitieren.',
                                              '**Mit Gastfamilie** statt Hotel – mehr Gespräche, mehr Alltag.',
                                              '**Mit Vor- und Nachbereitung**: Wer vorher die Grundlagen hat und danach weiterlernt, behält das Gelernte.']},
                                   {'kasten': ['Wer ohne Vorkenntnisse auf Sprachreise geht, verbringt die erste Woche oft mit dem, was eine App zu Hause genauso gut kann: Zahlen, '
                                               'Begrüßung, Präsens.'],
                                    'titel': 'Der häufigste Fehler'}]},
                       {'h2': 'Wann die App die bessere Wahl ist',
                        'inhalt': ['Für die Grundlagen, für regelmäßiges Üben neben Job und Familie und für alle, die nicht wochenlang wegkönnen. Eine App baut die tägliche Gewohnheit '
                                   'auf, ohne die jede Sprache wieder verschwindet – auch nach der schönsten Sprachreise.']},
                       {'h2': 'Die beste Lösung: beides',
                        'inhalt': [{'nummern': ['**3–6 Monate App** bis A2: Wortschatz, Grammatik, Hören, erste Gespräche.',
                                                '**1–2 Wochen Sprachreise**: Sprechen, Hören, Selbstvertrauen.',
                                                '**Danach weiter mit der App**, damit der Schub nicht verpufft.']},
                                   'Für die Reise selbst hilft [Spanisch für den Urlaub](/blog/spanisch-fuer-den-urlaub/), für den Alltag in der Gastfamilie [Wohnung und Möbel auf '
                                   'Spanisch](/vokabeln/wohnung-und-moebel-auf-spanisch/).']},
                       {'h2': 'Habloo vor und nach der Reise',
                        'inhalt': ['Mit Habloo legst du vorher die Grundlagen – 150 Lektionen, Vokabeltrainer, Hörszenen – und übst mit **Habla** die Gespräche, die dich vor Ort '
                                   'erwarten. Danach hältst du dein Niveau mit 15 Minuten am Tag. Die ersten beiden Module sind ohne Zeitlimit kostenlos.']}],
        'faq': [('Bringt eine Sprachreise viel?', 'Ja, vor allem fürs Sprechen und Hören – am meisten ab Niveau A2 und wenn du danach weiterlernst.'),
                ('Was kostet eine Sprachreise nach Spanien?', 'Für zwei Wochen mit Unterricht und Unterkunft meist 800 bis 2.000 Euro, ohne Anreise.'),
                ('Kann eine App eine Sprachreise ersetzen?',
                 'Für Grundlagen und tägliche Übung ja. Das Erlebnis, mit Menschen vor Ort zu sprechen, ersetzt sie nicht – aber sie bereitet perfekt darauf vor.')],
    },
    {
        **plan("2027-05-31", "spanisch-lernen-fuer-den-partner", "start", "Einstieg", "Spanisch für den Partner", "Spanisch lernen für den Partner und die Familie", ["Partner", "Schwiegereltern"]),
        'lesezeit': 7,
        'seitentitel': 'Spanisch lernen für den Partner und die Familie',
        'beschreibung': 'Dein Partner oder deine Schwiegerfamilie spricht Spanisch? So lernst du gezielt für Familienfeste, Telefonate und Alltag – mit den wichtigsten Sätzen und Tipps, '
                        'wie ihr zusammen übt.',
        'anreisser': 'Die Schwiegermutter in Sevilla, die Familie in Bogotá, Kinder, die zweisprachig aufwachsen: Für viele ist die Liebe der stärkste Grund, Spanisch zu lernen. Und '
                     'einer der besten – weil die Motivation nicht nach drei Wochen verschwindet.',
        'abschnitte': [{'h2': 'Warum es sich lohnt',
                        'inhalt': ['Wer die Sprache der Familie spricht, ist bei Festen nicht mehr Zuschauer, sondern dabei. Die Großeltern freuen sich über jeden Satz, und die Kinder '
                                   'merken: Spanisch ist nicht nur Papas oder Mamas Sprache.',
                                   {'kasten': ['Lerne nicht alles von deinem Partner. Liebe und Grammatikunterricht vertragen sich schlecht. Besser: ein eigener Kurs, und mit dem '
                                               'Partner wird *gesprochen*.'],
                                    'titel': 'Wichtigster Tipp'}]},
                       {'h2': 'Sätze für Familienfeste',
                        'inhalt': [{'kopf': ['Spanisch', 'Deutsch'],
                                    'tabelle': [['*¡Encantado/a de conocerte!*', 'Freut mich, dich kennenzulernen!'],
                                                ['*¡Qué rico está todo!*', 'Alles schmeckt so gut!'],
                                                ['*¿Me pasas el pan, por favor?*', 'Gibst du mir bitte das Brot?'],
                                                ['*¡Salud!*', 'Prost!'],
                                                ['*Muchas gracias por la invitación.*', 'Vielen Dank für die Einladung.'],
                                                ['*Estoy aprendiendo español.*', 'Ich lerne gerade Spanisch.']]},
                                   'Mehr Familienwörter findest du in [Familie auf Spanisch](/vokabeln/familie-auf-spanisch/), Gefühle in [Gefühle auf '
                                   'Spanisch](/vokabeln/gefuehle-auf-spanisch/).']},
                       {'h2': 'Gemeinsam üben – ohne Streit',
                        'inhalt': [{'liste': ['**Feste Spanisch-Zeiten**: z. B. beim Frühstück am Wochenende nur Spanisch.',
                                              '**Kein ständiges Korrigieren**: Vereinbart, dass nur bei Unverständlichem korrigiert wird.',
                                              '**Gemeinsam Serien schauen** – mit spanischen Untertiteln.',
                                              '**Sprachnachrichten an die Familie**: eine kurze Nachricht pro Woche an Oma, mit Hilfe vorbereitet.']}]},
                       {'h2': 'Spanien oder Lateinamerika?',
                        'inhalt': ['Lerne die Variante deiner Familie – Wörter, Anrede, Aussprache. Die Unterschiede erklärt [Spanisch in Spanien und '
                                   'Lateinamerika](/blog/spanisch-spanien-lateinamerika/).']},
                       {'h2': 'Habloo für Familien-Spanisch',
                        'inhalt': ['Mit Habloo lernst du strukturiert und unabhängig vom Partner – 150 Lektionen, jedes Wort vertont. Mit **Habla** übst du Gespräche in Ruhe, bevor du '
                                   'sie mit der Familie führst. Die ersten beiden Module sind ohne Zeitlimit kostenlos.']}],
        'faq': [('Soll ich Spanisch von meinem Partner lernen?',
                 'Lieber nicht als einzige Quelle. Lerne Grundlagen selbst und nutze deinen Partner zum Sprechen – das schont die Beziehung.'),
                ('Wie schnell kann ich mit der Familie reden?', 'Mit 20 Minuten täglich sind einfache Gespräche nach drei bis sechs Monaten realistisch.'),
                ('Welches Spanisch soll ich lernen?', 'Das deiner Familie – ob aus Spanien, Mexiko, Kolumbien oder Argentinien.')],
    },
    {
        **plan("2027-06-07", "spanisch-im-restaurant", "reise", "Reise & Alltag", "Spanisch im Restaurant", "Spanisch im Restaurant – bestellen wie ein Einheimischer", ["Tapas", "wie ein Einheimischer"]),
        'lesezeit': 7,
        'seitentitel': 'Spanisch im Restaurant: Bestellen wie ein Einheimischer',
        'beschreibung': 'Bestellen, Tapas, Menú del día, Rechnung und Trinkgeld: So läuft ein Restaurantbesuch in Spanien und Lateinamerika – mit allen Sätzen, die du brauchst.',
        'anreisser': 'In Spanien isst man spät, teilt Tapas und ruft den Kellner ohne schlechtes Gewissen. Wer die Abläufe kennt, bestellt entspannt – und bekommt oft das bessere Essen.',
        'abschnitte': [{'h2': 'Ankommen und Platz finden',
                        'inhalt': [{'kopf': ['Spanisch', 'Deutsch'],
                                    'tabelle': [['*Una mesa para dos, por favor.*', 'Einen Tisch für zwei, bitte.'],
                                                ['*¿Tienen mesa libre?*', 'Haben Sie einen freien Tisch?'],
                                                ['*¿Podemos sentarnos fuera?*', 'Können wir draußen sitzen?'],
                                                ['*Tengo una reserva a nombre de …*', 'Ich habe auf den Namen … reserviert.']]},
                                   {'kasten': ['Mittagessen gibt es in Spanien meist zwischen 14 und 16 Uhr, Abendessen ab 21 Uhr. Wer um 19 Uhr kommt, sitzt oft allein – oder in der '
                                               'Tapas-Bar.'],
                                    'titel': 'Essenszeiten'}]},
                       {'h2': 'Bestellen',
                        'inhalt': [{'liste': ['**Para mí, …** – Für mich …: *Para mí, la paella.*',
                                              '**¿Qué me recomienda?** – Was empfehlen Sie?',
                                              '**¿Qué lleva …?** – Was ist in …?: *¿Qué lleva la ensalada mixta?*',
                                              '**Sin …, por favor** – Ohne …: *sin cebolla, sin gluten*.',
                                              '**Una caña / una copa de vino tinto** – ein kleines Bier / ein Glas Rotwein.']},
                                   'Alle Wörter rund ums Essen findest du in der Liste [Im Restaurant auf Spanisch](/vokabeln/im-restaurant-auf-spanisch/), Obst und Gemüse in [Obst und '
                                   'Gemüse auf Spanisch](/vokabeln/obst-und-gemuese-auf-spanisch/).']},
                       {'h2': 'Tapas, Raciones und Menú del día',
                        'inhalt': [{'kopf': ['Begriff', 'Was es ist'],
                                    'tabelle': [['*tapa*', 'kleine Portion, oft zum Getränk – in Granada oder León sogar gratis'],
                                                ['*media ración*', 'halbe Portion zum Teilen'],
                                                ['*ración*', 'große Portion für den Tisch'],
                                                ['*menú del día*', 'Mittagsmenü: Vorspeise, Hauptgang, Dessert oder Kaffee, Brot und Getränk zum Festpreis'],
                                                ['*para picar*', 'Kleinigkeiten zum Teilen']]}]},
                       {'h2': 'Bezahlen und Trinkgeld',
                        'inhalt': ['Die Rechnung kommt nicht von selbst – du musst sie verlangen: **La cuenta, por favor** oder mit einer Schreibgeste in der Luft. Getrennt zahlen ist '
                                   'in Spanien unüblich; man teilt meist durch alle: **pagar a medias**.',
                                   {'kasten': ['In Spanien rundet man auf oder lässt ein paar Münzen liegen, 5–10 % gelten als großzügig. In Mexiko sind 10–15 % üblich, in Argentinien '
                                               'rund 10 %.'],
                                    'titel': 'Trinkgeld'}]},
                       {'h2': 'Spanien und Lateinamerika',
                        'inhalt': ['In Mexiko heißt die Rechnung oft *la cuenta*, in Argentinien auch *la adición*; der Kellner ist *el mesero* (Mexiko) oder *el mozo* (Argentinien) '
                                   'statt *el camarero*. Mehr Unterschiede stehen in [Spanisch in Spanien und Lateinamerika](/blog/spanisch-spanien-lateinamerika/).']},
                       {'h2': 'Bestellen üben mit Habloo',
                        'inhalt': ['In Habloo übst du die Restaurantsätze in Hörszenen mit Muttersprachlern – und mit **Habla** spielst du das Gespräch mit dem Kellner frei durch, bis '
                                   'es sitzt. Die ersten beiden Module sind ohne Zeitlimit kostenlos.']}],
        'faq': [('Wie bestelle ich auf Spanisch?', 'Mit *Para mí, …* oder *Quería …*: *Para mí, el pescado, por favor.*'),
                ('Wie frage ich nach der Rechnung?', '*La cuenta, por favor.* In Spanien bringt der Kellner sie nur, wenn du fragst.'),
                ('Gibt man in Spanien Trinkgeld?', 'Ja, aber wenig: aufrunden oder 5–10 %. In Lateinamerika ist mehr üblich.')],
    },
    {
        **plan("2027-06-14", "spanisch-kein-fortschritt", "motivation", "Dranbleiben", "Kein Fortschritt mehr?", "Kein Fortschritt mehr beim Spanisch? So kommst du übers Plateau", ["Plateau", "kein Fortschritt", "Mittelstufe"]),
        'lesezeit': 7,
        'seitentitel': 'Kein Fortschritt beim Spanisch? So geht es weiter',
        'beschreibung': 'Du lernst Spanisch, kommst aber nicht mehr voran? Warum das Plateau entsteht, woran du es erkennst und sechs konkrete Wege, wieder Fortschritte zu machen.',
        'anreisser': 'Am Anfang ist jeder Fortschritt sichtbar: neue Wörter, neue Sätze, jede Woche. Dann, irgendwo um B1, fühlt es sich an, als ginge nichts mehr. Das ist das '
                     'Mittelstufen-Plateau – und völlig normal.',
        'abschnitte': [{'h2': 'Warum das Plateau entsteht',
                        'inhalt': ['Am Anfang macht jedes Wort einen spürbaren Unterschied. In der Mittelstufe sind die übrigen Wörter seltener und die restliche Grammatik feiner – '
                                   'jeder Schritt fühlt sich kleiner an. Dazu kommt: Du kommst jetzt zurecht, also fordert dich dein Alltag nicht mehr heraus.',
                                   {'kasten': ['Du sagst, was du brauchst – aber immer gleich. Dein Hörverstehen wächst langsam, dein Sprechen kaum.'], 'titel': 'Typische Anzeichen'}]},
                       {'h2': 'Sechs Wege aus dem Plateau',
                        'inhalt': [{'nummern': ['**Höheres Hörniveau**: Wechsle von Lernmaterial zu echten Inhalten – Serien, Podcasts, YouTube für Muttersprachler. Tipps in [Spanisch '
                                                'lernen mit Podcasts](/blog/spanisch-lernen-mit-podcasts/).',
                                                '**Über neue Themen sprechen**: Arbeit, Politik, Gefühle – nicht nur Wochenende und Urlaub.',
                                                '**Ganze Wendungen sammeln** statt Einzelwörter: *a lo mejor, me da igual, ya veremos*.',
                                                '**Schwachstellen gezielt üben**: den [Subjuntivo](/blog/subjuntivo-einfach-erklaert/), *por* und *para*, [Indefinido oder '
                                                'Imperfecto](/uebungen/indefinido-oder-imperfecto-uebung/).',
                                                '**Dich aufnehmen**: einmal im Monat dieselbe Geschichte erzählen – und vergleichen.',
                                                '**Zum Vergnügen lesen**: erst Lektüren für Lernende, dann Romane, die du auf Deutsch schon kennst.']}]},
                       {'h2': 'Fortschritt anders messen',
                        'inhalt': ['In der Mittelstufe zeigt sich Fortschritt weniger in Lektionen als in dem, was du kannst: einen Film ohne Untertitel verstehen, 30 Minuten am Stück '
                                   'reden, einen Witz verstehen. Setz dir solche Ziele – die Niveaustufen dazu erklärt [Spanisch-Niveaus A1 bis C2](/blog/spanisch-niveaus-a1-bis-c2/).']},
                       {'h2': 'Mit Habloo übers Plateau',
                        'inhalt': ['Die **Mediathek** mit echten Videos und antippbaren Untertiteln ist die Brücke zwischen Lernmaterial und echtem Spanisch. **Habla** bringt dich dazu, '
                                   'frei über neue Themen zu sprechen, und antwortet sofort. Die Mediathek ist ohne Zeitlimit kostenlos.']}],
        'faq': [('Warum mache ich beim Spanisch keine Fortschritte mehr?',
                 'Wahrscheinlich das Mittelstufen-Plateau: Fortschritt wird weniger sichtbar, weil die übrigen Wörter und Regeln feiner sind. Das ist normal und vorübergehend.'),
                ('Wie komme ich über das B1-Plateau?', 'Mehr echtes Hören, Sprechen über neue Themen, ganze Wendungen lernen und gezielt an Grammatik-Schwachstellen arbeiten.'),
                ('Wie lange dauert das Plateau?', 'Mit bewussten Änderungen meist wenige Monate, ohne kann es deutlich länger dauern.')],
    },
    {
        **plan("2027-06-21", "spanische-redewendungen", "vokabeln", "Vokabeln", "Spanische Redewendungen", "Spanische Redewendungen, die du wirklich hörst", ["Redewendungen", "Sprichwörter"]),
        'lesezeit': 7,
        'seitentitel': 'Spanische Redewendungen, die du wirklich hörst',
        'beschreibung': 'Estar en las nubes, ser pan comido, tomar el pelo: 15 spanische Redewendungen, die im Alltag wirklich vorkommen – mit Bedeutung, Beispiel und deutschem '
                        'Gegenstück.',
        'anreisser': 'Wer nur Lehrbuchspanisch kann, versteht vieles – aber nicht, warum alle lachen. Redewendungen sind das Salz der Sprache. Diese hörst du in Spanien und '
                     'Lateinamerika ständig.',
        'abschnitte': [{'h2': 'Die Klassiker',
                        'inhalt': [{'kopf': ['Redewendung', 'wörtlich', 'bedeutet'],
                                    'tabelle': [['*estar en las nubes*', 'in den Wolken sein', 'mit den Gedanken woanders sein'],
                                                ['*ser pan comido*', 'gegessenes Brot sein', 'ein Kinderspiel sein'],
                                                ['*tomar el pelo a alguien*', 'jemandem die Haare nehmen', 'jemanden auf den Arm nehmen'],
                                                ['*costar un ojo de la cara*', 'ein Auge aus dem Gesicht kosten', 'ein Vermögen kosten'],
                                                ['*estar hecho polvo*', 'zu Staub gemacht sein', 'fix und fertig sein'],
                                                ['*meter la pata*', 'die Pfote reinstecken', 'ins Fettnäpfchen treten'],
                                                ['*no tener pelos en la lengua*', 'keine Haare auf der Zunge haben', 'kein Blatt vor den Mund nehmen'],
                                                ['*ponerse las pilas*', 'sich die Batterien einlegen', 'sich ranhalten']]}]},
                       {'h2': 'Für Gefühle und Stimmungen',
                        'inhalt': [{'liste': ['**estar de buen / mal humor** – gut / schlecht gelaunt sein.',
                                              '**estar como una cabra** – total verrückt sein (wörtlich: wie eine Ziege).',
                                              '**dar igual** – egal sein: *Me da igual.*',
                                              '**tener mala leche** – schlechte Laune haben oder fies sein (Spanien, umgangssprachlich).',
                                              '**estar en su salsa** – in seinem Element sein.']},
                                   'Weitere Gefühlswörter findest du in [Gefühle auf Spanisch](/vokabeln/gefuehle-auf-spanisch/).']},
                       {'h2': 'Kleine Wörter, große Wirkung',
                        'inhalt': [{'kopf': ['Ausdruck', 'Bedeutung'],
                                    'tabelle': [['*¡Ojalá!*', 'Hoffentlich!'],
                                                ['*a lo mejor*', 'vielleicht'],
                                                ['*ya veremos*', 'mal sehen'],
                                                ['*¡Qué va!*', 'Ach was!'],
                                                ['*vale*', 'okay (Spanien)'],
                                                ['*¡Qué padre!*', 'Wie cool! (Mexiko)']]},
                                   'Viele davon lernst du ganz natürlich mit, wenn du Smalltalk übst – Beispiele stehen in [Smalltalk auf Spanisch](/vokabeln/smalltalk-auf-spanisch/).']},
                       {'h2': 'So lernst du Redewendungen',
                        'inhalt': [{'nummern': ['**Nicht pauken, sammeln**: Notier Ausdrücke, die du in Serien und Podcasts hörst.',
                                                '**Mit Situation merken**: *meter la pata* gehört zu einem peinlichen Moment, den du dir vorstellst.',
                                                '**Sparsam benutzen**: Eine gut gesetzte Redewendung wirkt besser als fünf erzwungene.']}]},
                       {'h2': 'Redewendungen hören mit Habloo',
                        'inhalt': ['In der **Mediathek** von Habloo hörst du Redewendungen in echten Videos und tippst sie in den Untertiteln an, um sie nachzuschlagen. Mit **Habla** '
                                   'probierst du sie im Gespräch aus.']}],
        'faq': [('Was heißt „estar en las nubes“?', 'Mit den Gedanken woanders sein – wörtlich „in den Wolken sein“.'),
                ('Was bedeutet „tomar el pelo“?', 'Jemanden auf den Arm nehmen: *¿Me estás tomando el pelo?* – Willst du mich veräppeln?'),
                ('Sind Redewendungen in Spanien und Lateinamerika gleich?', 'Viele ja, manche nicht: *vale* ist typisch spanisch, *¡Qué padre!* mexikanisch.')],
    },
    {
        **plan("2027-06-28", "spanische-zeiten-ueberblick", "grammatik", "Grammatik", "Spanische Zeiten", "Die spanischen Zeiten im Überblick – welche du wirklich brauchst", ["Zeiten", "Zeitformen", "Tempus"]),
        'lesezeit': 9,
        'seitentitel': 'Die spanischen Zeiten im Überblick',
        'beschreibung': 'Presente, Perfecto, Indefinido, Imperfecto, Futuro: alle wichtigen spanischen Zeiten auf einen Blick – wann du welche brauchst, wie du sie bildest und in '
                        'welcher Reihenfolge du sie lernst.',
        'anreisser': 'Das Spanische hat mehr Zeiten als das Deutsche – aber du brauchst nicht alle gleichzeitig. Mit fünf Zeiten deckst du fast den ganzen Alltag ab. Dieser Überblick '
                     'zeigt, welche das sind und wie sie zusammenhängen.',
        'abschnitte': [{'h2': 'Die fünf wichtigsten Zeiten',
                        'inhalt': [{'kopf': ['Zeit', 'Beispiel', 'wofür'],
                                    'tabelle': [['Presente', '*hablo*', 'Gegenwart, Gewohnheiten, nahe Zukunft'],
                                                ['Pretérito perfecto', '*he hablado*', 'Vergangenes mit Bezug zu heute (v. a. Spanien)'],
                                                ['Pretérito indefinido', '*hablé*', 'abgeschlossene Ereignisse'],
                                                ['Pretérito imperfecto', '*hablaba*', 'Gewohnheiten, Beschreibungen, Hintergrund'],
                                                ['Futuro simple', '*hablaré*', 'Zukunft, Versprechen, Vermutungen']]},
                                   {'kasten': ['Presente → *ir a* + Infinitiv → Perfecto → Indefinido → Imperfecto → Futuro → Subjuntivo. So baut auch Habloo die Zeiten auf.'],
                                    'titel': 'Empfohlene Reihenfolge'}]},
                       {'h2': 'Gegenwart und nahe Zukunft',
                        'inhalt': ['Mit dem **Presente** kommst du erstaunlich weit – es steht auch für feste Pläne: *Mañana trabajo.* Für die nahe Zukunft nimmst du **ir a + '
                                   'Infinitiv**: *Voy a comer.*',
                                   'Übungen: [-ar-Verben](/uebungen/spanische-verben-auf-ar-uebung/), [unregelmäßige Verben](/uebungen/unregelmaessige-verben-spanisch-uebung/), [ir a + '
                                   'Infinitiv](/uebungen/ir-a-infinitiv-uebung/), [estar + Gerundium](/uebungen/estar-gerundio-uebung/).']},
                       {'h2': 'Drei Vergangenheiten',
                        'inhalt': [{'liste': ['**Perfecto** (*he comido*): Heute, diese Woche, im Leben – in Spanien sehr häufig. [Übung](/uebungen/preterito-perfecto-uebung/)',
                                              '**Indefinido** (*comí*): abgeschlossene Ereignisse, Geschichten erzählen – in Lateinamerika auch für heute. '
                                              '[Übung](/uebungen/indefinido-uebung/)',
                                              '**Imperfecto** (*comía*): Gewohnheiten, Beschreibungen, was gerade lief. [Übung](/uebungen/imperfecto-uebung/)']},
                                   'Der schwierigste Punkt ist die Wahl zwischen Indefinido und Imperfecto – dazu gibt es den Ratgeber [Indefinido oder '
                                   'Imperfecto](/blog/indefinido-oder-imperfecto/) und eine [gemischte Übung](/uebungen/indefinido-oder-imperfecto-uebung/).']},
                       {'h2': 'Zukunft und Subjuntivo',
                        'inhalt': ['Das **Futuro** (*hablaré*) brauchst du für Versprechen, Vorhersagen und Vermutungen – Übung: [spanisches Futur](/uebungen/spanisches-futur-uebung/). '
                                   'Der **Subjuntivo** ist keine Zeit, sondern ein Modus – er kommt ab B1 dazu: [Subjuntivo einfach erklärt](/blog/subjuntivo-einfach-erklaert/).']},
                       {'h2': 'Seltener, aber gut zu kennen',
                        'inhalt': [{'kopf': ['Zeit', 'Beispiel', 'Niveau'],
                                    'tabelle': [['Condicional', '*hablaría* – ich würde sprechen', 'A2–B1'],
                                                ['Pluscuamperfecto', '*había hablado* – ich hatte gesprochen', 'B1'],
                                                ['Imperfecto de subjuntivo', '*si hablara* – wenn ich spräche', 'B2']]}]},
                       {'h2': 'Zeiten lernen mit Habloo',
                        'inhalt': ['Habloo führt dich in 150 Lektionen Schritt für Schritt durch die Zeiten – jede mit vertonten Beispielsätzen und Übungen. Mit **Habla** benutzt du sie '
                                   'im freien Gespräch. Die ersten beiden Module sind ohne Zeitlimit kostenlos.']}],
        'faq': [('Wie viele Zeiten hat das Spanische?',
                 'Im Indikativ rund zehn, dazu die Zeiten des Subjuntivo. Für den Alltag reichen fünf: Presente, Perfecto, Indefinido, Imperfecto und Futuro.'),
                ('Welche spanische Zeit lerne ich zuerst?', 'Das Presente, dann *ir a* + Infinitiv für die Zukunft und das Perfecto für die Vergangenheit.'),
                ('Was ist der Unterschied zwischen Indefinido und Imperfecto?',
                 'Das Indefinido erzählt abgeschlossene Ereignisse, das Imperfecto beschreibt Gewohnheiten und den Rahmen.')],
    },
]
