# Die Ratgebertexte von habloo.de – nur Inhalt, kein HTML.
# Das Aussehen macht scripts/blog/baue.py (ratgeber_beitrag).
#
# Ein Beitrag: slug, tag, kurz (Brotkrume), datum, lesezeit, seitentitel (< 60 Zeichen),
# titel (H1), beschreibung (< 160 Zeichen), anreisser, abschnitte [{h2, inhalt}], faq [(frage, antwort)], weiter [slugs].
# Bausteine in `inhalt`: String (Absatz), {"h3"}, {"liste"}, {"nummern"}, {"kasten", "titel"}, {"kopf", "tabelle"}.
# Im Text: **fett**, *kursiv*, [Text](Adresse).

RATGEBER = [
    # ============================================================
    {
        "slug": "spanisch-lernen-app",
        "cluster": "apps",
        "stichworte": ["Spanisch-App", "App zum Spanischlernen", "Lern-Apps"],
        "tag": "Apps im Vergleich",
        "kurz": "Spanisch lernen App",
        "datum": "2026-12-16",
        "lesezeit": 8,
        "seitentitel": "Spanisch lernen App: Woran du eine gute erkennst",
        "titel": "Spanisch lernen mit einer App – woran du eine gute erkennst",
        "beschreibung": "Welche App bringt dich beim Spanischlernen wirklich weiter? Sieben Dinge, die eine gute Spanisch-App können muss – und die Fallen, die Zeit kosten.",
        "anreisser": "Es gibt Dutzende Apps zum Spanischlernen. Die meisten halten dich beschäftigt, wenige bringen dich dahin, dass du einen Kellner in Madrid verstehst. Der Unterschied liegt in ein paar Dingen, die man vorher prüfen kann.",
        "abschnitte": [
            {"h2": "Das eigentliche Problem: Lesen klappt, Hören nicht", "inhalt": [
                "Fast jeder, der ein paar Monate mit einer App Spanisch gelernt hat, kennt den Moment: Du liest eine Speisekarte ohne Mühe, aber sobald jemand spricht, erkennst du kein Wort wieder. Das liegt selten am Wortschatz. Es liegt daran, dass App-Audio sauber, langsam und deutlich gesprochen ist – und echtes Spanisch nicht.",
                "Spanier verschleifen Silben, hängen Wörter aneinander und sprechen schnell. *¿Qué vas a hacer?* klingt im Alltag wie „ke-ba-sa-ser“. Wer nur Studioaufnahmen kennt, steht im echten Gespräch daneben.",
                {"kasten": ["Bevor du dich für eine App entscheidest, frag dich: Wann höre ich zum ersten Mal Spanisch in normalem Tempo, so wie es auf der Straße gesprochen wird? Wenn die Antwort „nie“ ist, brauchst du später eine zweite Quelle."], "titel": "Der Hör-Test"},
            ]},
            {"h2": "Sieben Dinge, die eine gute Spanisch-App können muss", "inhalt": [
                {"h3": "1. Jeder Satz ist vertont – mit echten Stimmen"},
                "Nicht die Vorlesestimme deines Handys, sondern Menschen oder sehr natürliche Stimmen. Du lernst Aussprache und Melodie über das Ohr, nicht über das Lesen.",
                {"h3": "2. Echtes Material, nicht nur Lehrbuchsätze"},
                "„Der Apfel ist rot“ bringt dich nicht weit. Irgendwann brauchst du Videos, Lieder und Gespräche, die nicht für Lernende gemacht sind – am besten mit Untertiteln, die du antippen kannst.",
                {"h3": "3. Ein Vokabeltrainer mit Gedächtnis"},
                "Wörter, die du sicher kannst, kommen seltener. Wörter, bei denen du gezögert hast, öfter. Das nennt man verteilte Wiederholung, und es ist der Unterschied zwischen zwanzig Minuten Lernen und zwanzig Minuten Beschäftigung. Mehr dazu im Ratgeber [Spanische Vokabeln lernen](/blog/spanische-vokabeln-lernen/).",
                {"h3": "4. Grammatik erklären, nicht nur abfragen"},
                "Ser oder estar, Indefinido oder Imperfecto: Wer nur Lücken füllt, rät. Eine gute App erklärt in zwei, drei Sätzen auf Deutsch, *warum* es so ist – und lässt dich dann üben.",
                {"h3": "5. Du sprichst selbst"},
                "Antippen und Zuordnen ist bequem, aber Sprechen lernt man nur beim Sprechen. Achte darauf, ob die App dich laut reden lässt – im besten Fall mit einem Gesprächspartner, der antwortet. Wie das mit KI funktioniert, steht unter [Spanisch sprechen üben mit KI](/blog/spanisch-sprechen-ueben-ki/).",
                {"h3": "6. Eine sinnvolle Reihenfolge"},
                "Erst Begrüßen, Bestellen, nach dem Weg fragen – dann Subjuntivo. Eine App, die dir in Lektion fünf den Konditional beibringt, aber in Lektion vierzig noch keine Uhrzeit, lernt nach Zufall.",
                {"h3": "7. Motivation, die dir dient"},
                "Serie, Tagesziel, Liga: Das hilft, solange es dich zum Lernen bringt. Wenn du nur noch tippst, um eine Zahl nicht zu verlieren, arbeitet die App gegen dich.",
            ]},
            {"h2": "Woran du eine schwache App erkennst", "inhalt": [
                {"liste": [
                    "**Nur Übersetzen.** Wer immer zwischen Deutsch und Spanisch hin- und herschaltet, denkt am Ende in Übersetzungen.",
                    "**Kein normales Tempo.** Alles ist langsam und überdeutlich gesprochen – im Urlaub verstehst du trotzdem nichts.",
                    "**Wiederholung fehlt.** Was nicht wiederkommt, ist nach drei Wochen weg.",
                    "**Kosten erst am Ende.** Du musst eine Kreditkarte eingeben, bevor du weißt, ob dir die App liegt.",
                    "**Alles gleich wichtig.** Keine erkennbare Reihenfolge, kein Ziel.",
                ]},
            ]},
            {"h2": "Was eine App nicht ersetzt", "inhalt": [
                "Ehrlich bleiben gehört dazu: Keine App bringt dir bei, ein Gespräch zu führen, in dem dein Gegenüber schnell redet, dich unterbricht oder etwas Unerwartetes sagt. Dafür brauchst du irgendwann echte Menschen – einen Tandempartner, einen Tutor, den Urlaub.",
                "Was eine App sehr gut kann, ist alles davor: Wortschatz aufbauen, das Ohr trainieren, Strukturen verstehen und täglich dranbleiben. Wer mit 1.500 Wörtern und einem Gefühl für den Satzbau ins erste Gespräch geht, hat es ungleich leichter.",
            ]},
            {"h2": "Wie Habloo das löst", "inhalt": [
                "Habloo ist an genau diesen Punkten entlang gebaut. Der Kurs hat **150 Lektionen in sieben Modulen**, vom ersten „Hola“ bis zum freien Erzählen, jede Lektion komplett vertont. In der **Mediathek** schaust du echte spanische Videos mit mitlaufenden Untertiteln; jedes unbekannte Wort tippst du an und legst es in deinen Trainer.",
                "Der **Vokabeltrainer** rechnet für jedes Wort einen eigenen Abstand aus. Unter **Mitgehört** hörst du Alltagsgespräche – im Café, beim Arzt, an der Rezeption – erst ohne Text, dann mit. Und mit **Habla**, dem KI-Sprachtrainer, sprichst du laut Spanisch und bekommst eine Antwort.",
                "Die ersten beiden Module, die Mediathek-Videos und zehn Minuten Sprachtrainer im Monat kosten nichts. Premium kostet 9,99 € im Monat oder 89,99 € im Jahr.",
            ]},
        ],
        "faq": [
            ("Welche App ist die beste zum Spanischlernen?", "Das hängt vom Ziel ab. Für Routine ist Duolingo stark, für saubere Grammatik Babbel, für Hörverstehen mit echten Videos und einen Vokabeltrainer mit Gedächtnis Habloo. Viele kombinieren zwei Apps."),
            ("Kann man mit einer App allein Spanisch lernen?", "Bis zu einem soliden A2-Niveau beim Lesen, Hören und Verstehen: ja, wenn du täglich übst und laut sprichst. Für flüssiges Sprechen brauchst du zusätzlich echte Gespräche."),
            ("Wie viel Zeit am Tag reicht?", "15 Minuten täglich bringen mehr als zwei Stunden am Sonntag. Entscheidend ist die Regelmäßigkeit, weil das Gedächtnis kurze, wiederkehrende Abstände braucht."),
            ("Gibt es eine gute Spanisch-App kostenlos?", "Ja, mit Einschränkungen. Wie weit du ohne Geld kommst, steht im Ratgeber [Spanisch kostenlos lernen](/blog/spanisch-kostenlos-lernen/)."),
        ],
        "weiter": ["spanisch-kostenlos-lernen", "duolingo-spanisch-alternative", "spanisch-lernen-mit-videos"],
    },
    # ============================================================
    {
        "slug": "spanisch-kostenlos-lernen",
        "cluster": "start",
        "stichworte": ["Spanisch kostenlos", "kostenlos lernen", "kostenlos Spanisch"],
        "tag": "Kostenlos lernen",
        "kurz": "Spanisch kostenlos lernen",
        "datum": "2026-12-16",
        "lesezeit": 7,
        "seitentitel": "Spanisch kostenlos lernen: Was wirklich geht",
        "titel": "Spanisch kostenlos lernen – was wirklich geht und wo die Grenzen liegen",
        "beschreibung": "Spanisch kostenlos lernen funktioniert besser, als viele denken. Welche Gratis-Quellen taugen, was nur Zeit frisst und ab wann sich Geld lohnt.",
        "anreisser": "Für die ersten Monate Spanisch brauchst du kein Geld auszugeben. Du brauchst nur die richtigen Quellen – und einen Plan, damit aus vielen Gratis-Angeboten kein Durcheinander wird.",
        "abschnitte": [
            {"h2": "Was kostenlos richtig gut geht", "inhalt": [
                "Spanisch gehört zu den Sprachen mit dem meisten freien Material. Das ist Glück und Falle zugleich: Es gibt so viel, dass man leicht von einem Angebot zum nächsten springt, ohne voranzukommen.",
                {"h3": "Wortschatz"},
                "Die ersten 500 bis 1.000 Wörter lernst du gratis, am besten mit einem Karteikasten, der wiederholt, was du vergisst. Gratis-Versionen von Vokabeltrainern reichen dafür völlig aus.",
                {"h3": "Hören"},
                "YouTube, Podcasts und spanische Serien sind voll mit echtem Spanisch. Für Anfänger ist das am Anfang zu schnell – mit Untertiteln, die du antippen kannst, wird es ab etwa A2 machbar.",
                {"h3": "Grammatik nachschlagen"},
                "Regeln zu ser und estar, zu den Vergangenheitsformen oder zum Subjuntivo findest du kostenlos und gut erklärt, zum Beispiel auf [spanisch-lernen.com](https://spanisch-lernen.com/).",
            ]},
            {"h2": "Wo Gratis-Angebote an Grenzen stoßen", "inhalt": [
                {"liste": [
                    "**Kein roter Faden.** Einzelne Videos und Listen ersetzen keinen Kurs, der aufeinander aufbaut.",
                    "**Keine Wiederholung.** Wer jeden Tag etwas Neues liest, aber nichts wiederholt, vergisst das Meiste nach einer Woche.",
                    "**Werbung und Unterbrechungen.** Viele Gratis-Apps finanzieren sich über Werbung oder bremsen dich mit Leben und Herzen aus.",
                    "**Kein Sprechen.** Kostenlose Gesprächspartner gibt es über Tandem-Apps, aber am Anfang traut sich kaum jemand.",
                ]},
                {"kasten": ["Nimm **eine** Quelle als Gerüst (einen Kurs oder eine App) und alles andere als Ergänzung. Wer fünf Gerüste gleichzeitig benutzt, hat am Ende keins."], "titel": "Die wichtigste Regel"},
            ]},
            {"h2": "Ein Gratis-Plan für die ersten drei Monate", "inhalt": [
                {"nummern": [
                    "**Täglich 15 Minuten Kurs:** eine Lektion mit Ton, laut nachgesprochen.",
                    "**Täglich 5 Minuten Vokabeltrainer:** nur die fälligen Wörter, nichts Neues erzwingen.",
                    "**Zweimal pro Woche ein Video:** etwas, das dich interessiert, mit Untertiteln. Unbekannte Wörter in den Trainer.",
                    "**Einmal pro Woche laut sprechen:** mit einer KI, einem Tandempartner oder dir selbst – erzähl, was du heute gemacht hast.",
                ]},
                "Mit diesem Plan schaffen die meisten in drei Monaten ein solides A1 und verstehen einfache Gespräche. Wie man das Tempo steigert, steht unter [Spanisch lernen in 3 Monaten](/blog/spanisch-lernen-in-3-monaten/).",
            ]},
            {"h2": "Ab wann sich Geld lohnt", "inhalt": [
                "Geld lohnt sich, wenn es dir Zeit spart oder dich am Ball hält: ein vollständiger Kurs statt Stückwerk, ein Trainer ohne Obergrenze, unbegrenzte Videos mit Übersetzung, mehr Sprechzeit mit einer KI oder echten Tutoren. Was sich nicht lohnt: ein Jahresabo am ersten Tag, bevor du weißt, ob du dranbleibst.",
            ]},
            {"h2": "Was bei Habloo kostenlos ist", "inhalt": [
                "Bei Habloo kannst du ohne Kreditkarte anfangen und ohne Zeitlimit kostenlos lernen:",
                {"liste": [
                    "die **ersten beiden Module** des Kurses, komplett vertont",
                    "die **Mediathek** mit ausgewählten spanischen Videos und Untertiteln zum Antippen",
                    "der **Vokabeltrainer** mit verteilter Wiederholung für bis zu 500 Wörter",
                    "**zehn Minuten** im Monat mit Habla, dem KI-Sprachtrainer",
                ]},
                "Premium schaltet alle sieben Module, eigene YouTube-Videos, unbegrenzten Trainer und 120 Minuten Sprachtrainer im Monat frei – für 9,99 € im Monat oder 89,99 € im Jahr.",
            ]},
        ],
        "faq": [
            ("Kann man Spanisch wirklich kostenlos lernen?", "Bis zu einem soliden Anfängerniveau ja. Mit einem kostenlosen Kurs, einem Vokabeltrainer und echten Videos kommst du weit. Für mehr Tempo und Sprechpraxis lohnt sich später ein Abo oder Unterricht."),
            ("Welche Spanisch-App ist kostenlos?", "Duolingo ist mit Werbung vollständig kostenlos. Habloo ist im Einstieg ohne Zeitlimit gratis: die ersten beiden Module, Mediathek, Vokabeltrainer und zehn Minuten KI-Sprachtrainer im Monat."),
            ("Brauche ich ein Konto?", "Für Habloo kannst du im Browser sofort anfangen. Ein Konto brauchst du erst, wenn dein Fortschritt auf mehreren Geräten gespeichert werden soll."),
        ],
        "weiter": ["spanisch-lernen-app", "spanische-vokabeln-lernen", "spanisch-lernen-in-3-monaten"],
    },
    # ============================================================
    {
        "slug": "spanische-vokabeln-lernen",
        "cluster": "vokabeln",
        "stichworte": ["Vokabeltrainer", "Karteikarten", "verteilte Wiederholung"],
        "tag": "Vokabeln",
        "kurz": "Spanische Vokabeln lernen",
        "datum": "2026-12-16",
        "lesezeit": 7,
        "seitentitel": "Spanische Vokabeln lernen: So bleiben sie hängen",
        "titel": "Spanische Vokabeln lernen – so bleiben sie wirklich hängen",
        "beschreibung": "Warum Vokabellisten nicht funktionieren, wie verteilte Wiederholung das ändert und wie du spanische Wörter lernst, die nach Monaten noch da sind.",
        "anreisser": "Du hast eine Liste mit 50 Wörtern gelernt, am nächsten Tag konntest du 40, eine Woche später noch zwölf. Das liegt nicht an deinem Gedächtnis, sondern an der Methode.",
        "abschnitte": [
            {"h2": "Warum Listen nicht funktionieren", "inhalt": [
                "Das Gehirn behält, was es wiederholt braucht. Ein Wort, das du einmal gelernt und dann nie wieder gesehen hast, stuft es als unwichtig ein. Nach einem Tag ist etwa die Hälfte weg, nach einer Woche der größte Teil – das hat der Psychologe Hermann Ebbinghaus schon vor über hundert Jahren gemessen.",
                "Die Lösung ist nicht, mehr zu pauken, sondern **im richtigen Moment zu wiederholen**: kurz bevor ein Wort verschwindet.",
            ]},
            {"h2": "Verteilte Wiederholung in der Praxis", "inhalt": [
                "Jedes Wort bekommt seinen eigenen Abstand. Kannst du es sicher, kommt es erst in ein paar Tagen wieder, dann in einer Woche, dann in einem Monat. Zögerst du, kommt es morgen wieder.",
                {"kopf": ["Wiederholung", "Abstand", "Was passiert"], "tabelle": [
                    ["1.", "nach 1 Tag", "Das Wort wird gefestigt."],
                    ["2.", "nach 3 Tagen", "Es wandert ins Langzeitgedächtnis."],
                    ["3.", "nach 7 Tagen", "Du brauchst kaum noch Bedenkzeit."],
                    ["4.", "nach 14–30 Tagen", "Das Wort sitzt."],
                    ["5.", "nach 90 Tagen", "Kontrolle – meist reicht ein Blick."],
                ]},
                "Bei 15 neuen Wörtern am Tag hast du nach einem Jahr über 5.000 Wörter gesehen – und, weil du sie wiederholst, die meisten davon behalten.",
            ]},
            {"h2": "Fünf Tipps, die den Unterschied machen", "inhalt": [
                {"nummern": [
                    "**Wörter mit Artikel lernen:** nicht *casa*, sondern *la casa*. Das Geschlecht nachträglich zu lernen kostet doppelt.",
                    "**Immer mit Ton:** Sprich jedes Wort laut nach. Was du nur gelesen hast, erkennst du beim Hören nicht wieder.",
                    "**Im Satz lernen:** *Tengo hambre* (ich habe Hunger) bleibt besser hängen als *hambre* allein.",
                    "**Wörter sammeln, die dich betreffen:** Aus einem Video, das dich interessiert, bleiben Wörter besser als aus einer fremden Liste.",
                    "**Nicht zu viel Neues:** Lieber 10 neue Wörter am Tag und alle Wiederholungen schaffen als 50 neue und den Stapel liegen lassen.",
                ]},
            ]},
            {"h2": "Welche Wörter zuerst?", "inhalt": [
                "Mit den häufigsten 1.000 Wörtern verstehst du einen großen Teil eines Alltagsgesprächs. Fang mit dem an, was du am ersten Urlaubstag brauchst: Begrüßung, Zahlen, Essen und Trinken, Wege, Zeit. Dann die wichtigsten Verben: *ser, estar, tener, ir, hacer, poder, querer*.",
                {"kasten": ["Nimm dir Wörter aus Dingen, die du ohnehin schaust oder hörst – eine Serie, einen Song, ein YouTube-Video. Das ist der schnellste Weg, Wortschatz mit echtem Spanisch zu verbinden."], "titel": "Tipp"},
            ]},
            {"h2": "So macht es Habloo", "inhalt": [
                "In Habloo landet jedes Wort, das du in einer Lektion, einem Video oder einem Text antippst, in deinem **Karteikasten**. Der Trainer rechnet für jedes Wort einen eigenen Abstand aus und zeigt dir jeden Tag nur das, was fällig ist – mit Ton, mit Beispielsatz und in mehreren Übungsarten: Karte umdrehen, auswählen, selbst schreiben.",
                "Gratis kannst du bis zu 500 Wörter im Training haben, mit Premium unbegrenzt.",
            ]},
        ],
        "faq": [
            ("Wie viele spanische Vokabeln sollte ich am Tag lernen?", "10 bis 20 neue Wörter sind für die meisten ideal. Wichtiger als die Zahl ist, dass du die fälligen Wiederholungen jeden Tag schaffst."),
            ("Wie viele Wörter brauche ich für den Urlaub?", "Mit 300 bis 500 gut gewählten Wörtern und ein paar festen Sätzen kommst du im Urlaub gut zurecht. Für einfache Gespräche rechnet man mit etwa 1.000 Wörtern."),
            ("Ist eine App besser als Karteikarten aus Papier?", "Das Prinzip ist dasselbe. Eine App nimmt dir das Sortieren ab und spielt dir die Aussprache vor – das ist der größte Vorteil."),
        ],
        "weiter": ["spanisch-lernen-app", "spanisch-lernen-mit-videos", "spanisch-kostenlos-lernen"],
    },
    # ============================================================
    {
        "slug": "duolingo-spanisch-alternative",
        "cluster": "apps",
        "stichworte": ["Duolingo"],
        "tag": "Apps im Vergleich",
        "kurz": "Duolingo-Alternative",
        "datum": "2026-12-16",
        "lesezeit": 7,
        "seitentitel": "Duolingo Spanisch Alternative: Ehrlicher Vergleich",
        "titel": "Duolingo für Spanisch – was es gut kann und wo du weitermachen musst",
        "beschreibung": "Duolingo ist die bekannteste Lern-App. Für Spanisch hat sie echte Stärken und zwei handfeste Grenzen. Eine ehrliche Einordnung – und was danach kommt.",
        "anreisser": "Duolingo hat Millionen Menschen dazu gebracht, jeden Tag ein bisschen Spanisch zu lernen. Das ist eine Leistung. Trotzdem stehen viele nach einem Jahr Serie im Urlaub und verstehen kein Wort.",
        "abschnitte": [
            {"h2": "Was Duolingo richtig gut macht", "inhalt": [
                {"liste": [
                    "**Dranbleiben:** Serie, Ligen und Erinnerungen sind meisterhaft gebaut. Kaum eine App bringt so viele Menschen dazu, täglich zu üben.",
                    "**Niedrige Hürde:** In zwei Minuten ist eine Übung erledigt, man braucht keinen Plan.",
                    "**Kostenlos:** Die Grundversion kostet nichts, mit Werbung.",
                ]},
                "Für den Einstieg und als tägliche Gewohnheit ist Duolingo deshalb eine gute Wahl.",
            ]},
            {"h2": "Wo Duolingo an Grenzen stößt", "inhalt": [
                {"h3": "1. Das Ohr bleibt untrainiert"},
                "Duolingo-Sätze sind kurz, sauber und langsam gesprochen. Echtes Spanisch ist schnell, verschliffen und voller Füllwörter. Wer nur Duolingo kennt, versteht den Kurs – aber nicht die Kellnerin.",
                {"h3": "2. Muster ohne Erklärung"},
                "Duolingo lässt dich Regeln erraten. Das funktioniert bei einfachen Dingen, aber bei ser und estar, Indefinido und Imperfecto oder dem Subjuntivo bleibt viel Raten übrig.",
                {"h3": "3. Punkte statt Fortschritt"},
                "Wer nur noch übt, um die Serie zu retten, wiederholt oft leichte Lektionen. Der Zähler steigt, das Spanisch nicht unbedingt.",
            ]},
            {"h2": "Was danach kommt – oder daneben", "inhalt": [
                "Du musst Duolingo nicht aufgeben. Die meisten kommen am besten voran, wenn sie es mit einer zweiten Quelle kombinieren, die genau die Lücken schließt:",
                {"kopf": ["Lücke", "Was hilft"], "tabelle": [
                    ["Hörverstehen", "echte Videos und Gespräche in normalem Tempo"],
                    ["Grammatik", "kurze Erklärungen auf Deutsch mit Übungen"],
                    ["Wortschatz behalten", "Vokabeltrainer mit verteilter Wiederholung"],
                    ["Sprechen", "laut reden – mit KI, Tandem oder Tutor"],
                ]},
            ]},
            {"h2": "Habloo als Alternative oder Ergänzung", "inhalt": [
                "Habloo setzt genau dort an, wo Duolingo aufhört. Statt Einzelsätzen gibt es **150 vertonte Lektionen** mit Dialogen und kurzen Grammatik-Bausteinen auf Deutsch. In der **Mediathek** schaust du echte spanische Videos mit antippbaren Untertiteln, unter **Mitgehört** hörst du Alltagsgespräche in normalem Tempo.",
                "Was du antippst, landet im **Vokabeltrainer**, der für jedes Wort einen eigenen Abstand berechnet. Und mit **Habla** sprichst du laut Spanisch mit einer KI, die antwortet. Serie, Tagesziel und eine Wochen-Liga gibt es auch – nur als Hilfe, nicht als Selbstzweck.",
                {"kopf": ["", "Duolingo", "Habloo"], "tabelle": [
                    ["Kosten", "kostenlos mit Werbung, Super ab ca. 7 €/Monat", "Einstieg kostenlos ohne Werbung, Premium 9,99 €/Monat"],
                    ["Erklärsprache", "wenig Erklärung", "Erklärungen auf Deutsch"],
                    ["Echtes Spanisch", "kaum", "Videos, Songs, Alltagsgespräche"],
                    ["Vokabeltrainer", "integriert in die Übungen", "eigener Karteikasten mit Abständen"],
                    ["Sprechen", "Nachsprechen", "Nachsprechen und KI-Gespräch"],
                ]},
            ]},
        ],
        "faq": [
            ("Reicht Duolingo, um Spanisch zu lernen?", "Für einen Einstieg und tägliche Routine ja. Um gesprochenes Spanisch zu verstehen und selbst zu reden, brauchst du zusätzlich echtes Hörmaterial, Grammatik-Erklärungen und Sprechpraxis."),
            ("Welche Duolingo-Alternative gibt es für Spanisch?", "Babbel für strukturierte Grammatik, Busuu für Feedback von Muttersprachlern, Habloo für Hörverstehen mit echten Videos, Vokabeltrainer und KI-Sprechpraxis."),
            ("Kann ich Duolingo und Habloo zusammen nutzen?", "Ja. Viele machen morgens ihre Duolingo-Serie und nutzen Habloo für Videos, Vokabeln und Gespräche."),
        ],
        "weiter": ["babbel-alternative-spanisch", "spanisch-lernen-app", "spanisch-lernen-mit-videos"],
    },
    # ============================================================
    {
        "slug": "spanisch-lernen-mit-videos",
        "cluster": "hoeren",
        "stichworte": ["YouTube", "spanische Videos", "mit Videos"],
        "tag": "Hörverstehen",
        "kurz": "Spanisch mit Videos lernen",
        "datum": "2026-12-16",
        "lesezeit": 7,
        "seitentitel": "Spanisch lernen mit Videos: So geht es richtig",
        "titel": "Spanisch lernen mit Videos – so wird aus Zuschauen Lernen",
        "beschreibung": "Mit YouTube, Serien und Songs Spanisch lernen: welche Videos sich für welches Niveau eignen, wie du Untertitel richtig nutzt und Wörter behältst.",
        "anreisser": "Videos sind der schnellste Weg zu echtem Spanisch – wenn du sie richtig nutzt. Wer nur nebenbei schaut, lernt wenig. Wer gezielt schaut, trainiert genau das, was die meisten Kurse auslassen: das Ohr.",
        "abschnitte": [
            {"h2": "Warum Videos so gut funktionieren", "inhalt": [
                "Im Video hörst du Spanisch so, wie es wirklich gesprochen wird: schnell, mit verschluckten Silben, Füllwörtern und Gestik. Gleichzeitig siehst du, worum es geht. Das Gehirn verbindet Klang, Bild und Bedeutung – genau so haben wir unsere Muttersprache gelernt.",
                "Dazu kommt Motivation: Ein Video über ein Thema, das dich interessiert, schaust du freiwillig. Eine Übung im Lehrbuch nicht.",
            ]},
            {"h2": "Welche Videos für welches Niveau", "inhalt": [
                {"kopf": ["Niveau", "Gut geeignet", "Untertitel"], "tabelle": [
                    ["A1", "Kanäle für Lernende, langsam gesprochen, kurze Clips", "Spanisch + Deutsch"],
                    ["A2", "Vlogs, Kochvideos, Reiseberichte – viel Bild, einfache Sprache", "Spanisch"],
                    ["B1", "Interviews, Dokus, Kinderserien", "Spanisch"],
                    ["B2", "Serien, Nachrichten, Podcasts mit Video", "Spanisch oder keine"],
                ]},
                {"kasten": ["Deutsche Untertitel helfen beim Verstehen, aber kaum beim Lernen – du liest dann Deutsch. Spanische Untertitel verbinden Klang und Schriftbild. Ab A2 also lieber spanische Untertitel."], "titel": "Faustregel"},
            ]},
            {"h2": "So schaust du richtig", "inhalt": [
                {"nummern": [
                    "**Kurz statt lang:** Lieber ein Fünf-Minuten-Video gründlich als eine Folge nebenbei.",
                    "**Zweimal schauen:** einmal für den Inhalt, einmal für die Sprache.",
                    "**Wörter rausziehen:** Fünf bis zehn unbekannte Wörter pro Video in den Vokabeltrainer – nicht jedes.",
                    "**Sätze nachsprechen:** Halte an und sprich einen Satz laut nach. Das trainiert Aussprache und Melodie.",
                    "**Wiederkommen:** Dasselbe Video eine Woche später – du wirst merken, wie viel mehr du verstehst.",
                ]},
            ]},
            {"h2": "Songs und Serien", "inhalt": [
                "Spanische Songs sind ein unterschätztes Werkzeug: Refrains wiederholen sich, du singst mit und hast Sätze im Kopf, ohne sie zu lernen. Achte nur darauf, dass Liedtexte oft Umgangssprache und Wortspiele enthalten.",
                "Serien lohnen sich ab B1. Wähle etwas, das du gern auch auf Deutsch schauen würdest – sonst hältst du nicht durch.",
            ]},
            {"h2": "Videos in Habloo", "inhalt": [
                "Die **Mediathek** in Habloo ist genau dafür gebaut: spanische Videos mit mitlaufenden Untertiteln. Jedes Wort lässt sich antippen, du siehst die Übersetzung und legst es mit einem Tipp in deinen Vokabeltrainer. Spanische Songs mit Text gibt es dazu.",
                "Eine Auswahl an Videos ist kostenlos. Mit Premium suchst du nach jedem Thema, das dich interessiert, und bekommst passende spanische Videos – oder fügst einen eigenen YouTube-Link ein.",
            ]},
        ],
        "faq": [
            ("Kann man mit YouTube Spanisch lernen?", "Ja, besonders das Hörverstehen. Für Grammatik und Wortschatz brauchst du aber eine Struktur daneben: einen Kurs und einen Vokabeltrainer."),
            ("Ab wann kann ich spanische Serien schauen?", "Mit spanischen Untertiteln ab etwa B1. Vorher sind kurze Videos mit langsamer Sprache und viel Bild sinnvoller."),
            ("Sollte ich deutsche oder spanische Untertitel nutzen?", "Am Anfang beide, ab A2 nur noch spanische. Dann verbindest du Klang und Schriftbild, statt Deutsch zu lesen."),
        ],
        "weiter": ["spanische-vokabeln-lernen", "duolingo-spanisch-alternative", "spanisch-sprechen-ueben-ki"],
    },
    # ============================================================
    {
        "slug": "spanisch-sprechen-ueben-ki",
        "cluster": "sprechen",
        "stichworte": ["Sprechtrainer", "KI-Gesprächspartner", "Sprechen üben", "mit einer KI"],
        "tag": "Sprechen",
        "kurz": "Spanisch sprechen üben mit KI",
        "datum": "2026-12-16",
        "lesezeit": 7,
        "seitentitel": "Spanisch sprechen üben mit KI: So geht es",
        "titel": "Spanisch sprechen üben mit KI – ohne Angst vor Fehlern",
        "beschreibung": "Mit einem KI-Gesprächspartner Spanisch sprechen üben: wie das funktioniert, was es bringt, wo die Grenzen liegen und wie du anfängst.",
        "anreisser": "Die meisten verstehen nach ein paar Monaten schon einiges – aber sobald sie selbst etwas sagen sollen, ist der Kopf leer. Das liegt nicht am Wissen, sondern an fehlender Übung. Eine KI ist dafür der Partner, der nie ungeduldig wird.",
        "abschnitte": [
            {"h2": "Warum Sprechen so schwerfällt", "inhalt": [
                "Verstehen und Sprechen sind zwei verschiedene Fähigkeiten. Beim Verstehen erkennt das Gehirn Wörter wieder; beim Sprechen muss es sie in Sekunden selbst abrufen, beugen und in die richtige Reihenfolge bringen. Das lernt man nur, indem man es tut – oft und ohne Druck.",
                "Genau dieser Druck hält viele ab: die Angst, sich zu blamieren, den anderen warten zu lassen oder Fehler zu machen. Mit einer KI fällt das weg.",
            ]},
            {"h2": "Wie Sprechen mit KI funktioniert", "inhalt": [
                "Du sprichst ins Mikrofon, die KI hört zu, versteht dich und antwortet mit Stimme – auf Spanisch, auf deinem Niveau. Gute Sprachtrainer passen ihr Tempo an, stellen einfache Fragen und erklären kurz, wenn du etwas nicht verstehst.",
                {"liste": [
                    "**Situationen üben:** Bestellen im Café, nach dem Weg fragen, beim Arzt, Smalltalk im Hotel.",
                    "**Wiederholen ohne Scham:** Du kannst denselben Dialog zehnmal führen.",
                    "**Jederzeit:** um Mitternacht, in der Mittagspause, fünf Minuten im Bus.",
                    "**Auf deinem Niveau:** Am Anfang drei bis fünf Wörter pro Satz, später freie Gespräche.",
                ]},
            ]},
            {"h2": "Was KI nicht kann", "inhalt": [
                "Eine KI ersetzt keine echten Menschen. Sie unterbricht dich nicht, hat keinen Dialekt, keine Laune und versteht oft auch Sätze, an denen ein Mensch scheitern würde. Sie ist ein Trainingsplatz, kein Ernstfall.",
                {"kasten": ["Erst mit der KI üben, bis die wichtigsten Sätze ohne Nachdenken kommen – dann mit Menschen sprechen: Tandem, Tutor, Urlaub. Die KI nimmt die Angst, die Menschen bringen den Alltag."], "titel": "Der beste Weg"},
            ]},
            {"h2": "So fängst du an", "inhalt": [
                {"nummern": [
                    "**Wähle eine Situation**, die du bald brauchst – zum Beispiel Essen bestellen.",
                    "**Lern fünf Sätze dafür** aus deinem Kurs oder Vokabeltrainer.",
                    "**Führ das Gespräch** mit der KI, zwei- bis dreimal hintereinander.",
                    "**Notier dir, wo du hängst**, und leg diese Wörter in deinen Trainer.",
                    "**Am nächsten Tag** dasselbe Gespräch – du wirst merken, wie viel flüssiger es geht.",
                ]},
                "Zehn Minuten am Tag reichen. Wichtig ist, dass du laut sprichst, nicht tippst.",
            ]},
            {"h2": "Habla – der Sprachtrainer in Habloo", "inhalt": [
                "In Habloo heißt dein Gesprächspartner **Habla**. Du sprichst einfach los, Habla antwortet mit Stimme auf Spanisch, beginnt bei A1 mit ganz kurzen Sätzen und erklärt die Bedeutung direkt danach. Später redet ihr über Themen, die du aussuchst.",
                "Zehn Minuten im Monat sind kostenlos, mit Premium sind es 120 Minuten. Dazu kommen 150 Lektionen, die dir die Sätze liefern, die du im Gespräch brauchst.",
            ]},
        ],
        "faq": [
            ("Kann man mit KI wirklich Spanisch sprechen lernen?", "Man kann damit sehr gut das Sprechen trainieren: Sätze schnell bilden, Aussprache, typische Situationen. Für echte Gespräche mit Menschen ist es die beste Vorbereitung, aber kein Ersatz."),
            ("Ab welchem Niveau lohnt sich ein KI-Gesprächspartner?", "Ab dem ersten Tag, wenn er sich deinem Niveau anpasst. Am Anfang übst du Begrüßung und einfache Fragen, später ganze Gespräche."),
            ("Was passiert mit meiner Stimme?", "Damit die KI antworten kann, wird deine Sprache während des Gesprächs an einen KI-Dienst übertragen. Wie das abläuft, steht in der [Datenschutzerklärung](/datenschutz)."),
        ],
        "weiter": ["spanisch-lernen-in-3-monaten", "spanisch-lernen-app", "spanisch-lernen-mit-videos"],
    },
    # ============================================================
    {
        "slug": "spanisch-lernen-in-3-monaten",
        "cluster": "start",
        "stichworte": ["drei Monaten", "3 Monaten", "Lernplan"],
        "tag": "Lernplan",
        "kurz": "Spanisch in 3 Monaten",
        "datum": "2026-12-16",
        "lesezeit": 8,
        "seitentitel": "Spanisch lernen in 3 Monaten: Der Plan",
        "titel": "Spanisch lernen in 3 Monaten – ein realistischer Plan",
        "beschreibung": "Was in drei Monaten Spanisch wirklich drin ist, wie viel Zeit du brauchst und ein Wochenplan, mit dem du von null auf einfache Gespräche kommst.",
        "anreisser": "In drei Monaten wird niemand fließend. Aber in drei Monaten kannst du dich vorstellen, bestellen, nach dem Weg fragen und einfache Gespräche führen. Mit dem richtigen Plan ist das für fast jeden drin.",
        "abschnitte": [
            {"h2": "Was in drei Monaten realistisch ist", "inhalt": [
                "Mit 20 bis 30 Minuten am Tag erreichen die meisten in drei Monaten das Niveau **A1, mit Anteilen von A2**. Das heißt:",
                {"liste": [
                    "rund 600 bis 1.000 Wörter aktiv oder passiv",
                    "Gegenwart sicher, erste Vergangenheitsform",
                    "Alltagssituationen meistern: Café, Hotel, Einkaufen, Weg",
                    "langsam gesprochenes Spanisch gut verstehen, normales Tempo teilweise",
                ]},
                "Wer eine Stunde täglich lernt und viel spricht, kommt bis A2. Wer nur zehn Minuten schafft, braucht eher fünf bis sechs Monate dafür.",
            ]},
            {"h2": "Der Plan: drei Phasen", "inhalt": [
                {"h3": "Monat 1 – Fundament"},
                {"liste": [
                    "Aussprache und Begrüßung, Zahlen, Uhrzeit, Familie, Essen",
                    "ser, estar, tener, ir – die vier wichtigsten Verben",
                    "täglich 10–15 neue Wörter in den Vokabeltrainer",
                    "Ziel: dich in zehn Sätzen vorstellen",
                ]},
                {"h3": "Monat 2 – Alltag"},
                {"liste": [
                    "Bestellen, einkaufen, nach dem Weg fragen, Termine machen",
                    "regelmäßige Verben auf -ar, -er, -ir sicher, gustar",
                    "zweimal pro Woche ein kurzes Video mit spanischen Untertiteln",
                    "Ziel: ein Gespräch im Café ohne Spickzettel",
                ]},
                {"h3": "Monat 3 – Erzählen"},
                {"liste": [
                    "Pretérito perfecto und erste Schritte im Indefinido",
                    "über das Wochenende, die Arbeit, Pläne sprechen",
                    "dreimal pro Woche zehn Minuten Sprechen – mit KI oder Tandem",
                    "Ziel: fünf Minuten über deinen Tag erzählen",
                ]},
            ]},
            {"h2": "Eine typische Woche", "inhalt": [
                {"kopf": ["Tag", "Was", "Zeit"], "tabelle": [
                    ["Mo–Fr", "eine Lektion mit Ton + fällige Vokabeln", "20–25 Min."],
                    ["Di, Do", "zusätzlich ein kurzes Video, 5 neue Wörter daraus", "+10 Min."],
                    ["Mi, Sa", "zehn Minuten laut sprechen", "10 Min."],
                    ["So", "Wiederholen: alles Fällige, eine alte Lektion", "15 Min."],
                ]},
                {"kasten": ["Verpasste Tage nicht nachholen, sondern einfach weitermachen. Wer versucht, drei Tage an einem Abend nachzulernen, gibt nach zwei Wochen auf."], "titel": "Wichtig"},
            ]},
            {"h2": "Die drei häufigsten Fehler", "inhalt": [
                {"nummern": [
                    "**Zu viel Grammatik am Anfang.** Erst Sätze nutzen, dann die Regel verstehen.",
                    "**Nur lesen, nie sprechen.** Wer drei Monate nie laut gesprochen hat, bringt im Urlaub keinen Satz heraus.",
                    "**Kein Wiederholen.** Ohne Vokabeltrainer ist nach drei Monaten die Hälfte weg.",
                ]},
            ]},
            {"h2": "Den Plan mit Habloo umsetzen", "inhalt": [
                "Habloo ist für genau diesen Weg gebaut: Die Lektionen kommen in der richtigen Reihenfolge, der **Vokabeltrainer** sagt dir jeden Tag, was fällig ist, die **Mediathek** liefert die Videos und **Habla** ist dein Sprechpartner. Ein **Tagesziel** und deine **Serie** zeigen dir, ob du im Plan bist.",
                "Die ersten beiden Module sind kostenlos – genug für die ersten Wochen deines Plans.",
            ]},
        ],
        "faq": [
            ("Kann man in 3 Monaten Spanisch lernen?", "Fließend nicht, aber genug für Urlaub und einfache Gespräche. Mit 20 bis 30 Minuten täglich erreichen die meisten A1 mit Anteilen von A2."),
            ("Wie viele Stunden braucht man für A1 Spanisch?", "Man rechnet mit etwa 60 bis 100 Lernstunden. Bei 30 Minuten am Tag sind das zwei bis drei Monate."),
            ("Was ist schneller: Kurs oder App?", "Ein Intensivkurs ist schneller, wenn du täglich Zeit hast. Eine App ist flexibler und eignet sich besser, wenn du neben Arbeit oder Familie lernst."),
        ],
        "weiter": ["spanisch-sprechen-ueben-ki", "spanische-vokabeln-lernen", "spanisch-kostenlos-lernen"],
    },
    # ============================================================
    {
        "slug": "babbel-alternative-spanisch",
        "cluster": "apps",
        "stichworte": ["Babbel"],
        "tag": "Apps im Vergleich",
        "kurz": "Babbel-Alternative",
        "datum": "2026-12-16",
        "lesezeit": 7,
        "seitentitel": "Babbel Alternative für Spanisch: Ehrlicher Vergleich",
        "titel": "Babbel-Alternative für Spanisch – was Babbel kann und was fehlt",
        "beschreibung": "Babbel ist didaktisch sauber, hat aber Lücken beim Hören und Sprechen. Ein ehrlicher Vergleich mit Alternativen – inklusive Kosten.",
        "anreisser": "Babbel gilt als die „seriöse“ Sprach-App: klarer Aufbau, gute Erklärungen, kein Spielchen-Charakter. Trotzdem suchen viele nach ein paar Monaten nach etwas anderem. Meist aus denselben Gründen.",
        "abschnitte": [
            {"h2": "Was Babbel gut macht", "inhalt": [
                {"liste": [
                    "**Saubere Didaktik:** Lektionen bauen sinnvoll aufeinander auf.",
                    "**Erklärungen auf Deutsch:** Grammatik wird verständlich erklärt.",
                    "**Alltagsnahe Dialoge:** Viele Sätze kann man direkt im Urlaub verwenden.",
                    "**Wiederholung:** Ein Wiederholungsmodus ist eingebaut.",
                ]},
            ]},
            {"h2": "Warum viele eine Alternative suchen", "inhalt": [
                {"h3": "Kaum Gratis-Inhalte"},
                "Ohne Abo bekommst du bei Babbel nur die erste Lektion eines Kurses. Wer erst ausprobieren will, ob er dranbleibt, muss sich früh festlegen.",
                {"h3": "Wenig echtes Spanisch"},
                "Die Dialoge sind gut, aber im Studio gesprochen. Echte Videos, Songs oder Gespräche in normalem Tempo kommen kaum vor – das Ohr bleibt an Lehrbuch-Spanisch gewöhnt.",
                {"h3": "Sprechen bleibt Nachsprechen"},
                "Du sprichst Sätze nach, aber führst kein Gespräch, in dem jemand auf dich reagiert.",
                {"h3": "Ab B1 wird es dünn"},
                "Für Fortgeschrittene gibt es weniger Material; viele brauchen dann ohnehin andere Quellen.",
            ]},
            {"h2": "Die Alternativen im Überblick", "inhalt": [
                {"kopf": ["App", "Stärke", "Kosten"], "tabelle": [
                    ["Babbel", "Grammatik, klarer Aufbau", "ca. 5–13 €/Monat je nach Laufzeit"],
                    ["Duolingo", "tägliche Routine, Spielelemente", "kostenlos mit Werbung, Super ab ca. 7 €/Monat"],
                    ["Busuu", "Feedback von Muttersprachlern", "Gratisversion begrenzt, Premium ca. 6–15 €/Monat"],
                    ["Habloo", "echte Videos, Vokabeltrainer, KI-Gespräche", "Einstieg kostenlos, Premium 9,99 €/Monat"],
                ]},
                "Preise ändern sich regelmäßig; die Einordnung stimmt, die genauen Beträge prüfst du am besten selbst vor dem Kauf.",
            ]},
            {"h2": "Habloo im Vergleich zu Babbel", "inhalt": [
                "Habloo teilt mit Babbel, was gut ist: einen Kurs mit klarem Aufbau (**150 Lektionen in sieben Modulen**) und **Grammatik-Bausteine** auf Deutsch. Es ergänzt, was Babbel fehlt:",
                {"liste": [
                    "**echte Videos und Songs** mit Untertiteln zum Antippen",
                    "**Mitgehört:** Alltagsgespräche zum Hörverstehen, erst ohne Text",
                    "**Habla:** ein KI-Gesprächspartner, der dir antwortet",
                    "**Vokabeltrainer** mit eigenem Abstand für jedes Wort",
                    "**ein echter Gratis-Einstieg:** zwei Module ohne Zeitlimit und ohne Kreditkarte",
                ]},
                "Wer nur Grammatik büffeln will, ist bei Babbel gut aufgehoben. Wer Spanisch verstehen und sprechen will, wie es wirklich klingt, sollte Habloo ausprobieren.",
            ]},
        ],
        "faq": [
            ("Gibt es eine kostenlose Alternative zu Babbel?", "Ja. Duolingo ist mit Werbung kostenlos, Habloo bietet einen Gratis-Einstieg ohne Zeitlimit mit zwei Kursmodulen, Videos, Vokabeltrainer und KI-Sprechtraining."),
            ("Ist Babbel oder Duolingo besser für Spanisch?", "Babbel erklärt Grammatik besser, Duolingo hält dich besser bei der Stange. Beide trainieren das Hörverstehen von echtem Spanisch wenig."),
            ("Kann ich mein Babbel-Abo einfach wechseln?", "Abos kündigst du dort, wo du sie abgeschlossen hast – im App Store, bei Google Play oder auf der Website des Anbieters."),
        ],
        "weiter": ["duolingo-spanisch-alternative", "spanisch-lernen-app", "spanisch-kostenlos-lernen"],
    },
]

# Plan Januar–Juni 2027 (jeden Montag einer, Freigabe nach "ab")
from ratgeber_2027 import RATGEBER_2027  # noqa: E402
RATGEBER += RATGEBER_2027
