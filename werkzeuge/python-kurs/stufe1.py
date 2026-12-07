# Stufe 1 – Grundlagen (l01–l06)
from baukasten import A, Q, R, OHNE, NUR_EINMAL, block, c, lektion, begriff, FOR, IF

LESSONS = []
GLOSSARY = []

# ---------------------------------------------------------------- l01
RECHNEN = [R(r"365\s*\*\s*24|24\s*\*\s*365", "Lass das Programm die Zahl ausrechnen, statt sie selbst einzutippen.")]
LESSONS.append(lektion(
    "l01", "Dein erstes Programm", 1,
    "Jedes Programm fängt klein an: Du lässt den Computer Text ausgeben. Das ist der erste Schritt zu allem anderen.",
    """
## Text ausgeben
Mit `print("...")` schreibst du eine Zeile in das Ausgabefenster (die **Konsole**).

- `print` heißt „drucke“ – gemeint ist: zeig es in der Konsole an.
- Was ausgegeben werden soll, steht in **runden Klammern** `( )` direkt hinter `print`.
- Text steht in **Anführungszeichen**: `"Hallo"` oder `'Hallo'`. So einen Text nennt man **String**.
- Jeder `print`-Befehl schreibt eine eigene Zeile. Ein leeres `print()` macht eine **Leerzeile**.

## Mehrere Werte
Du kannst `print` mehrere Werte geben, getrennt durch Kommas. Python setzt dann automatisch ein Leerzeichen dazwischen: `print("Ich bin", 31, "Jahre alt.")`

## Rechnen
Python kann rechnen: `+` plus, `-` minus, `*` mal, `/` geteilt. Steht eine Rechnung **ohne** Anführungszeichen in `print`, gibt Python das Ergebnis aus: `print(7 * 6)` zeigt `42`.

## Kommentare
Alles hinter einer Raute `#` ist ein **Kommentar**. Python ignoriert ihn – er ist eine Notiz für Menschen.

## Groß- und Kleinschreibung
Python unterscheidet Groß- und Kleinbuchstaben! `print` ist richtig, `Print` oder `PRINT` kennt Python nicht.

## Einrückung
In Python zählt der Abstand am Zeilenanfang. Deine Befehle in dieser Lektion stehen alle ganz links – ohne Leerzeichen davor.
""",
    '# Mein erstes Python-Programm\nprint("Hallo, Welt!")\nprint("Ich lerne Python.")\nprint()\nprint("Ein Tag hat", 24, "Stunden.")\nprint(7 * 6)\n',
    "Klick auf „Ausführen“ (oder drück F5), um den Code laufen zu lassen. Ändere ruhig den Text und probier es nochmal!",
    [
        Q("Welche Zeile gibt Hallo in der Konsole aus?", ['print("Hallo")', 'Print("Hallo")', 'print "Hallo"', 'echo("Hallo")'], 0,
          "print wird kleingeschrieben, und der Text steht in Klammern und Anführungszeichen."),
        Q("Was gibt print(2 + 3) aus?", ["2 + 3", "5", "23", "Einen Fehler"], 1,
          "Ohne Anführungszeichen rechnet Python die Aufgabe aus und gibt das Ergebnis 5 aus."),
        Q("Wozu dient # in Python?", ["Es beendet einen Befehl", "Es startet einen Kommentar", "Es gibt eine Zahl aus", "Es macht eine Leerzeile"], 1,
          "Alles hinter # ist ein Kommentar und wird von Python ignoriert."),
    ],
    [
        A("Hallo, Welt!", "Schreib ein Programm, das diesen Gruß ausgibt:", 'print("Hallo, Welt!")\n',
          "Schau dir das Beispiel oben in der Lektion an. Der Text kommt so in den Befehl, wie er später zu lesen sein soll.",
          alt=["print('Hallo, Welt!')\n"], falsch=['print("Hallo Welt, wie geht es?")\n']),
        A("Zwei Zeilen", "Gib genau diese zwei Zeilen aus:", 'print("Ich lerne Python.")\nprint("Das macht Spaß!")\n',
          "Jede Zeile der Ausgabe braucht einen eigenen Befehl."),
        A("Steckbrief", "Gib diesen Steckbrief aus:", 'print("Name: Lena")\nprint("Alter: 31")\nprint("Hobby: Gitarre")\n',
          "Drei Zeilen Ausgabe – achte auf den Doppelpunkt und das Leerzeichen dahinter.",
          alt=['print("Name:", "Lena")\nprint("Alter:", 31)\nprint("Hobby:", "Gitarre")\n']),
        A("Mit Abstand", "Gib diese drei Zeilen aus – die mittlere Zeile ist leer:", 'print("Oben")\nprint()\nprint("Unten")\n',
          "Auch eine leere Zeile ist eine Zeile der Ausgabe. Schau in der Theorie nach, wie sie entsteht.",
          alt=['print("Oben")\nprint("")\nprint("Unten")\n']),
        A("Ein Zitat", "Gib diesen Satz genau so aus, mit den Anführungszeichen:", "print('Sie sagte: \"Python ist super!\"')\n",
          "Ein String kann mit \" oder mit ' beginnen. Was passiert, wenn das eine Zeichen im Text vorkommt?",
          alt=['print("Sie sagte: \\"Python ist super!\\"")\n']),
        A("Sternen-Dreieck", "Gib ein Dreieck aus Sternen aus. Es hat vier Zeilen: Zeile 1 hat einen Stern, Zeile 2 zwei, Zeile 3 drei und Zeile 4 vier.",
          'print("*")\nprint("**")\nprint("***")\nprint("****")\n', "Pro Zeile ein Befehl. Zähl die Sterne nach."),
        A("Stunden im Jahr", "Ein Tag hat 24 Stunden. Gib aus, wie viele Stunden ein Jahr mit 365 Tagen hat. Die Zahl soll dein Programm selbst ausrechnen.",
          "print(365 * 24)\n", "Python rechnet mit +, -, * und /. Was steht in print, wenn nicht Text, sondern das Ergebnis erscheinen soll?",
          req=RECHNEN, anzeige=None, alt=["print(24 * 365)\n"], falsch=["print(365 * 12)\n"]),
        A("Ein ganzer Satz", "Gib diesen Satz aus. Die Zahl soll dein Programm selbst aus 365 Tagen mit je 24 Stunden ausrechnen:",
          'print("Ein Jahr hat", 365 * 24, "Stunden.")\n',
          "print kann mehrere Werte nacheinander ausgeben. Schau dir in der Theorie an, wie sie getrennt werden.",
          req=RECHNEN, alt=['print("Ein Jahr hat " + str(365 * 24) + " Stunden.")\n', 'print(f"Ein Jahr hat {365 * 24} Stunden.")\n']),
    ]))
GLOSSARY += [
    begriff("print", "Eingebaute Funktion, die Werte in der Konsole ausgibt – jeder Aufruf in einer eigenen Zeile.", 'print("Hallo")'),
    begriff("String", "Ein Text. Er steht in Anführungszeichen, entweder \" oder '.", '"Hallo, Welt!"'),
    begriff("Kommentar", "Notiz im Code hinter #. Python ignoriert sie.", "# Das ist ein Kommentar"),
    begriff("Konsole", "Das Textfenster, in dem die Ausgaben deines Programms erscheinen."),
    begriff("Funktion", "Ein Befehl mit Namen, den man mit runden Klammern aufruft, z. B. print(...). Eigene Funktionen baust du in der Lektion „Eigene Funktionen“.", "print()"),
    begriff("Argument", "Ein Wert, den man einer Funktion in den Klammern mitgibt. Mehrere Argumente trennt ein Komma.", 'print("Alter:", 31)'),
]

# ---------------------------------------------------------------- l02 Variablen & Datentypen
LESSONS.append(lektion(
    "l02", "Variablen & Datentypen", 1,
    "Variablen sind beschriftete Kisten für Werte. Du legst etwas hinein und holst es später über den Namen wieder heraus.",
    """
## Eine Variable anlegen
```
name = "Lena"
alter = 31
```
Das `=` heißt in Python **nicht** „ist gleich“, sondern „**speichere**“: Der Wert rechts kommt in die Variable links. Danach kannst du den Namen statt des Werts benutzen: `print(name)` gibt `Lena` aus.

## Neuer Wert
Eine Variable kann jederzeit einen neuen Wert bekommen. Der alte ist dann weg:
```
punkte = 10
punkte = punkte + 5   # rechts wird zuerst gerechnet: 10 + 5
print(punkte)         # 15
```

## Gute Namen
- Nur Buchstaben, Ziffern und `_`, nicht mit einer Ziffer anfangen: `preis_pro_stueck`
- Klein schreiben, Wörter mit `_` verbinden.
- Umlaute gehen zwar, üblich sind aber `ae`, `oe`, `ue`.
- `alter` und `Alter` sind zwei verschiedene Variablen!

## Datentypen
Jeder Wert hat einen **Typ**:
- `int` – ganze Zahl: `42`, `-7`
- `float` – Kommazahl, mit **Punkt** geschrieben: `3.14`
- `str` – Text (String): `"Hallo"`
- `bool` – Wahrheitswert: `True` oder `False`

Mit `type(wert)` fragst du Python nach dem Typ: `print(type(3.14))` zeigt `<class 'float'>`.

## Text und Zahl mischen
`"Ich bin " + 31` geht schief: Python addiert keinen Text und keine Zahl (`TypeError`). Möglichkeiten:
- `print("Ich bin", alter, "Jahre alt.")` – mehrere Werte, Python setzt Leerzeichen.
- `"Ich bin " + str(alter)` – `str()` macht aus der Zahl einen Text.
- Umgekehrt macht `int("12")` aus dem Text `"12"` die Zahl 12.

Achtung: `"12" + "3"` ergibt `"123"` (Text wird aneinandergehängt), `12 + 3` ergibt `15`.
""",
    'name = "Lena"\nalter = 31\nprint(name, "ist", alter, "Jahre alt.")\nalter = alter + 1\nprint("Nächstes Jahr:", alter)\nprint(type(alter))\nprint(type(2.5), type("Hi"), type(True))\nprint("12" + "3", 12 + 3)\n',
    "Probier aus, was passiert, wenn du \"Ich bin \" + 31 schreibst. Die Fehlermeldung ist kein Drama – sie sagt dir genau, was nicht passt.",
    [
        Q("Was bedeutet das = in punkte = 10?", ["Ist punkte gleich 10?", "Speichere 10 in punkte", "punkte und 10 werden verglichen", "Ein Fehler"], 1,
          "Das einfache = speichert den Wert rechts in der Variablen links. Zum Vergleichen gibt es ==."),
        Q("Welchen Typ hat 3.0?", ["int", "float", "str", "bool"], 1, "Eine Zahl mit Punkt ist immer eine Kommazahl, also float – auch wenn hinten .0 steht."),
        Q('Was ergibt "7" + "7"?', ["14", '"77"', "Einen Fehler", "7"], 1, "Zwei Texte werden aneinandergehängt: aus \"7\" und \"7\" wird \"77\"."),
    ],
    [
        A("Der Name zählt", "Gib diese drei Zeilen aus. Der Name Lena darf dabei nur ein einziges Mal in deinem Code stehen:",
          'name = "Lena"\nprint("Hallo " + name + "!")\nprint("Schön, dass du da bist, " + name + ".")\nprint("Tschüss " + name + "!")\n',
          "Du kannst dir einen Wert unter einem Namen merken und ihn danach so oft verwenden, wie du willst.",
          req=[NUR_EINMAL("Lena", "Der Name soll nur ein einziges Mal im Code stehen. Merk ihn dir einmal und verwende ihn dann wieder.")],
          alt=['n = "Lena"\nprint(f"Hallo {n}!")\nprint(f"Schön, dass du da bist, {n}.")\nprint(f"Tschüss {n}!")\n']),
        A("Typen erkennen", "Gib für die Werte 42, 3.14, \"Hallo\" und True nacheinander aus, welchen Datentyp Python dafür kennt. Das soll Python selbst herausfinden:",
          "print(type(42))\nprint(type(3.14))\nprint(type(\"Hallo\"))\nprint(type(True))\n",
          "In der Theorie steht, wie du Python nach dem Typ eines Werts fragst.",
          req=[R(r"\btype\s*\(", "Lass Python den Typ selbst herausfinden.")]),
        A("Punktestand", "Ein Punktestand beginnt bei 10. Dann kommen 5 Punkte dazu, danach verdoppelt er sich. Gib nach jedem Schritt den Stand aus. Die Zahlen 15 und 30 soll das Programm selbst ausrechnen:",
          'punkte = 10\nprint("Punkte:", punkte)\npunkte = punkte + 5\nprint("Punkte:", punkte)\npunkte = punkte * 2\nprint("Punkte:", punkte)\n',
          "Eine Variable darf einen neuen Wert bekommen, der aus ihrem alten Wert berechnet wird.",
          req=[OHNE("15", "30")], alt=['p = 10\nprint(f"Punkte: {p}")\np += 5\nprint(f"Punkte: {p}")\np *= 2\nprint(f"Punkte: {p}")\n'],
          falsch=['punkte = 10\nprint("Punkte:", punkte)\npunkte = punkte + 5\nprint("Punkte:", punkte)\npunkte = punkte + 2\nprint("Punkte:", punkte)\n']),
        A("Ein Jahr älter", "Das Alter 31 ist als Zahl gespeichert. Gib die beiden Sätze aus. Die 32 soll das Programm selbst ausrechnen:",
          'alter = 31\nprint("Ich bin " + str(alter) + " Jahre alt.")\nprint("Nächstes Jahr bin ich " + str(alter + 1) + ".")\n',
          "Text und Zahl lassen sich nicht einfach addieren. In der Theorie stehen mehrere Wege, wie es trotzdem klappt.",
          req=[OHNE("32")], alt=['alter = 31\nprint("Ich bin", alter, "Jahre alt.")\nprint("Nächstes Jahr bin ich", alter + 1, end=".\\n")\n',
                                 'a = 31\nprint(f"Ich bin {a} Jahre alt.")\nprint(f"Nächstes Jahr bin ich {a + 1}.")\n']),
        A("Rechteck", "Ein Rechteck ist 7 breit und 4 hoch. Gib Fläche und Umfang aus. Beide Zahlen soll das Programm selbst ausrechnen:",
          'breite = 7\nhoehe = 4\nprint("Fläche:", breite * hoehe)\nprint("Umfang:", 2 * (breite + hoehe))\n',
          "Die Fläche ist Breite mal Höhe. Für den Umfang laufst du einmal um das Rechteck herum.",
          req=[OHNE("28", "22")], falsch=['breite = 7\nhoehe = 4\nprint("Fläche:", breite * hoehe)\nprint("Umfang:", breite + hoehe)\n']),
        A("Kommazahlen", "Ein Heft kostet 2.5 Euro. Gib aus, was 4 Hefte zusammen kosten. Das Ergebnis soll das Programm selbst ausrechnen:",
          'preis = 2.5\nanzahl = 4\nprint("Gesamt:", preis * anzahl, "Euro")\n',
          "Kommazahlen schreibt Python mit Punkt. Was kommt heraus, wenn man eine Kommazahl mit einer ganzen Zahl malnimmt?",
          req=[OHNE("10.0")]),
        A("Text oder Zahl?", "Gegeben sind der Text \"12\" und die Zahl 3. Gib in der ersten Zeile beides direkt aneinandergehängt aus, in der zweiten Zeile die Summe der beiden Zahlen:",
          'text = "12"\nzahl = 3\nprint(text + str(zahl))\nprint(int(text) + zahl)\n',
          "Für das Aneinanderhängen brauchst du zwei Texte, für die Summe zwei Zahlen. In der Theorie steht, wie du den Typ umwandelst.",
          req=[R(r"[\"']12[\"']", "Die 12 kommt als Text vor, also in Anführungszeichen."), OHNE("123", "15")],
          alt=['t = "12"\nz = 3\nprint(f"{t}{z}")\nprint(int(t) + z)\n']),
        A("Taschengeld", "Drei Freunde haben 6, 9 und 12 Euro. Gib aus, wie viel sie zusammen haben und wie viel jeder hätte, wenn sie gerecht teilen. Beide Zahlen soll das Programm selbst ausrechnen:",
          'a = 6\nb = 9\nc = 12\nsumme = a + b + c\nprint("Zusammen:", summe, "Euro")\nprint("Pro Person:", summe / 3, "Euro")\n',
          "Erst die Summe bilden und speichern, dann damit weiterrechnen. Beim Teilen entsteht in Python immer eine Kommazahl.",
          req=[OHNE("27", "9.0")]),
    ]))
GLOSSARY += [
    begriff("Variable", "Ein Name für einen gespeicherten Wert. Mit = bekommt sie einen (neuen) Wert.", "alter = 31"),
    begriff("Datentyp", "Die Art eines Werts, z. B. int (ganze Zahl), float (Kommazahl), str (Text) oder bool (True/False).", "type(3.14)"),
    begriff("int", "Datentyp für ganze Zahlen. int(\"12\") macht aus einem Text eine Zahl.", "anzahl = 4"),
    begriff("float", "Datentyp für Kommazahlen. Sie werden mit Punkt geschrieben.", "preis = 2.5"),
    begriff("bool", "Wahrheitswert: True (wahr) oder False (falsch).", "fertig = True"),
    begriff("TypeError", "Fehler, wenn zwei Werte nicht zusammenpassen, z. B. Text plus Zahl.", '"Alter: " + 31'),
]

# ---------------------------------------------------------------- l03 Rechnen & Operatoren
LESSONS.append(lektion(
    "l03", "Rechnen & Operatoren", 1,
    "Python ist ein richtig guter Taschenrechner. Hier lernst du alle Rechenzeichen kennen – auch die, die es auf dem Taschenrechner nicht gibt.",
    """
## Die Rechenzeichen
- `+` plus: `7 + 2` ergibt `9`
- `-` minus: `7 - 2` ergibt `5`
- `*` mal: `7 * 2` ergibt `14`
- `/` geteilt: `7 / 2` ergibt `3.5` (immer eine Kommazahl!)
- `//` ganzzahlig geteilt: `7 // 2` ergibt `3` (der Rest fällt weg)
- `%` Rest der Division (Modulo): `7 % 2` ergibt `1`
- `**` hoch: `2 ** 3` ergibt `8`

## Punkt vor Strich
Wie in der Schule: `2 + 3 * 4` ist `14`. Mit Klammern bestimmst du selbst: `(2 + 3) * 4` ist `20`.

## Ganze Teile und Rest
`//` und `%` sind ein starkes Paar. 17 Bonbons für 5 Kinder:
```
print(17 // 5)   # 3  – jedes Kind bekommt 3
print(17 % 5)    # 2  – 2 bleiben übrig
```
Mit `% 2` prüfst du später, ob eine Zahl gerade ist (Rest 0).

## Runden
`round(zahl, stellen)` rundet: `round(3.14159, 2)` ergibt `3.14`. Ohne Stellen wird auf eine ganze Zahl gerundet: `round(2.7)` ergibt `3`.

## Kurzschreibweisen
`x = x + 5` kann man kürzer schreiben: `x += 5`. Genauso gibt es `-=`, `*=` und `/=`.

## Kommazahlen sind nicht ganz exakt
`0.1 + 0.2` ergibt `0.30000000000000004`. Das liegt daran, wie Computer Kommazahlen speichern. Zum Anzeigen rundest du einfach.
""",
    'print(7 / 2, 7 // 2, 7 % 2)\nprint(2 ** 10)\nprint(2 + 3 * 4, (2 + 3) * 4)\nkinder = 5\nbonbons = 17\nprint("Jedes Kind:", bonbons // kinder, "Rest:", bonbons % kinder)\nprint(round(3.14159, 2))\n',
    "Rechne erst im Kopf, was herauskommen müsste, und vergleiche dann mit der Ausgabe. So merkst du dir die Zeichen am schnellsten.",
    [
        Q("Was ergibt 17 // 5?", ["3.4", "3", "2", "4"], 1, "// teilt ganzzahlig: 5 passt 3-mal in 17, der Rest fällt weg."),
        Q("Was ergibt 17 % 5?", ["3", "2", "3.4", "0"], 1, "% liefert den Rest: 17 = 3 · 5 + 2, also bleibt 2."),
        Q("Was ergibt 2 + 3 * 4?", ["20", "14", "24", "9"], 1, "Punkt vor Strich: Erst 3 * 4 = 12, dann 2 + 12 = 14."),
    ],
    [
        A("Sekunden am Tag", "Gib aus, wie viele Sekunden ein Tag hat. Die Zahl soll das Programm selbst ausrechnen.",
          "print(24 * 60 * 60)\n", "Ein Tag hat 24 Stunden, eine Stunde 60 Minuten, eine Minute 60 Sekunden.",
          req=[OHNE("86400")], anzeige=None, alt=["stunden = 24\nprint(stunden * 3600)\n"], falsch=["print(24 * 60)\n"]),
        A("Gummibärchen", "100 Gummibärchen werden gerecht an 7 Kinder verteilt, nur ganze Gummibärchen. Gib aus, wie viele jedes Kind bekommt und wie viele übrig bleiben. Beide Zahlen soll das Programm selbst ausrechnen:",
          'baerchen = 100\nkinder = 7\nprint("Jedes Kind bekommt", baerchen // kinder, "Gummibärchen.")\nprint("Übrig bleiben", baerchen % kinder, end=".\\n")\n',
          "Es gibt ein Rechenzeichen für den ganzen Teil einer Division und eines für den Rest.",
          req=[OHNE("14")], alt=['print(f"Jedes Kind bekommt {100 // 7} Gummibärchen.")\nprint(f"Übrig bleiben {100 - 7 * (100 // 7)}.")\n'],
          falsch=['print("Jedes Kind bekommt", 100 / 7, "Gummibärchen.")\nprint("Übrig bleiben", 100 % 7, end=".\\n")\n']),
        A("Große Potenzen", "Gib zuerst 2 hoch 10 und dann 5 hoch 3 aus, jedes Ergebnis in einer eigenen Zeile. Das Programm soll selbst rechnen:",
          "print(2 ** 10)\nprint(5 ** 3)\n", "Für „hoch“ gibt es in Python ein eigenes Rechenzeichen. Schau in die Liste in der Theorie.",
          req=[OHNE("1024", "125")], alt=["print(pow(2, 10))\nprint(5 * 5 * 5)\n"]),
        A("Notenschnitt", "Jemand hat die Noten 2, 3, 1 und 1. Gib den Durchschnitt aus. Das Programm soll ihn selbst ausrechnen:",
          'print("Durchschnitt:", (2 + 3 + 1 + 1) / 4)\n', "Erst alle Noten zusammenzählen, dann durch die Anzahl teilen. Denk an Punkt vor Strich!",
          req=[OHNE("1.75")], falsch=['print("Durchschnitt:", 2 + 3 + 1 + 1 / 4)\n']),
        A("Kinoabend", "Ein Kinoticket kostet 9 Euro, eine Tüte Popcorn 4 Euro. Drei Freunde kaufen jeder ein Ticket und eine Tüte Popcorn. Gib den Gesamtpreis aus, vom Programm berechnet:",
          'print("Gesamt:", (9 + 4) * 3, "Euro")\n', "Was kostet es für eine Person? Und dann für drei?",
          req=[OHNE("39")], alt=['ticket = 9\npopcorn = 4\nprint(f"Gesamt: {3 * ticket + 3 * popcorn} Euro")\n'],
          falsch=['print("Gesamt:", 9 + 4 * 3, "Euro")\n']),
        A("Kreisfläche", "Ein Kreis hat den Radius 3. Gib seine Fläche (Pi mal Radius mal Radius) auf zwei Nachkommastellen gerundet aus. Nimm für Pi den Wert 3.14159:",
          'print(round(3.14159 * 3 * 3, 2))\n', "Rechne erst die Fläche aus. In der Theorie steht, wie du auf eine bestimmte Anzahl Stellen rundest.",
          req=[OHNE("28.27")], alt=['pi = 3.14159\nr = 3\nprint(f"{pi * r ** 2:.2f}")\n'], falsch=['print(3.14159 * 3 * 3)\n']),
        A("Minuten umrechnen", "Gib aus, wie viele ganze Stunden und restliche Minuten 500 Minuten sind. Das Programm soll beides selbst ausrechnen:",
          'minuten = 500\nprint(minuten, "Minuten sind", minuten // 60, "Stunden und", minuten % 60, "Minuten.")\n',
          "Eine Stunde hat 60 Minuten. Du brauchst den ganzen Teil und den Rest einer Division.",
          req=[OHNE("8 Stunden", "20 Minuten")], alt=['m = 500\nh = m // 60\nprint(f"{m} Minuten sind {h} Stunden und {m - h * 60} Minuten.")\n']),
        A("Celsius in Fahrenheit", "In den USA misst man Temperaturen in Fahrenheit: Fahrenheit ist Celsius mal 1.8 plus 32. Gib aus, wie warm 25 Grad Celsius in Fahrenheit sind. Das Programm soll rechnen:",
          'celsius = 25\nprint(celsius, "Grad Celsius sind", celsius * 1.8 + 32, "Grad Fahrenheit.")\n',
          "Setz die Zahl einfach in die Formel aus der Aufgabe ein.",
          req=[OHNE("77.0", "77")], falsch=['celsius = 25\nprint(celsius, "Grad Celsius sind", celsius * (1.8 + 32), "Grad Fahrenheit.")\n']),
    ]))
GLOSSARY += [
    begriff("Operator", "Ein Rechen- oder Vergleichszeichen wie +, -, *, /, //, %, ** oder ==.", "7 // 2"),
    begriff("Modulo", "Der Rest einer Division, in Python mit %. 7 % 2 ergibt 1.", "17 % 5"),
    begriff("round", "Rundet eine Zahl, optional auf eine Anzahl Nachkommastellen.", "round(3.14159, 2)"),
]

# ---------------------------------------------------------------- l04 Eingabe
LESSONS.append(lektion(
    "l04", "Eingaben mit input()", 1,
    "Bisher hat dein Programm nur geredet. Jetzt hört es auch zu: Mit input() fragt es den Menschen vor dem Bildschirm.",
    """
## Eine Eingabe lesen
```
name = input("Wie heißt du? ")
print("Hallo,", name)
```
- `input(...)` zeigt den Text in den Klammern als **Frage** an und wartet, bis jemand etwas eintippt und Enter drückt.
- Das Eingetippte wird zurückgegeben – hier landet es in der Variablen `name`.
- Die Frage ist freiwillig: `input()` geht auch ohne.

## Eingaben sind immer Text!
Auch wenn jemand `42` eintippt, liefert `input` den **Text** `"42"`. Rechnen geht damit nicht:
```
zahl = input("Zahl: ")      # "42"
print(zahl + zahl)           # 4242  – Text wird aneinandergehängt!
```
Zum Rechnen wandelst du den Text um:
- `int(text)` – in eine ganze Zahl
- `float(text)` – in eine Kommazahl (der Mensch muss dann einen **Punkt** eintippen, z. B. `2.5`)

Am einfachsten geht das direkt beim Einlesen:
```
alter = int(input("Wie alt bist du? "))
print("In 10 Jahren bist du", alter + 10)
```

## Was passiert bei einer falschen Eingabe?
Tippt jemand bei `int(...)` Buchstaben ein, stürzt das Programm mit einem `ValueError` ab. Wie man das abfängt, lernst du in Lektion 18. Bis dahin gehen wir davon aus, dass alle brav sind.

## So prüft PythonLab deine Eingabe-Aufgaben
Beim Prüfen tippt PythonLab die Test-Eingaben für dich ein. Deine Fragen (z. B. `"Zahl: "`) stören dabei nicht – geprüft wird, ob die erwarteten Zeilen in deiner Ausgabe vorkommen.
""",
    'name = input("Wie heißt du? ")\nalter = int(input("Wie alt bist du? "))\nprint("Hallo,", name)\nprint("In 10 Jahren bist du", alter + 10, "Jahre alt.")\n',
    "Beim Ausführen erscheint unten in der Konsole ein Eingabefeld. Tipp dort deine Antwort ein und drück Enter.",
    [
        Q('Jemand tippt 5 ein. Was liefert input()?', ["Die Zahl 5", 'Den Text "5"', "5.0", "Nichts"], 1, "input liefert immer einen Text, auch wenn Ziffern eingetippt werden."),
        Q("Wie wird aus der Eingabe eine ganze Zahl?", ["number(input())", "int(input())", "input(int)", "str(input())"], 1, "int(...) wandelt einen Text in eine ganze Zahl um."),
        Q('Was gibt print(input() * 2) aus, wenn 3 eingetippt wird?', ["6", "33", "3", "Einen Fehler"], 1, 'Der Text "3" wird verdoppelt, also aneinandergehängt: "33".'),
    ],
    [
        A("Hallo, du!", "Das Programm liest einen Namen ein und begrüßt die Person mit Ausrufezeichen.",
          'name = input("Wie heißt du? ")\nprint("Hallo, " + name + "!")\n', "Lies den Namen in eine Variable und gib ihn dann zusammen mit dem Gruß aus.",
          ein=[["Lena"], ["Tom"], ["Ayşe"]], alt=['n = input()\nprint(f"Hallo, {n}!")\n']),
        A("Doppelt so viel", "Das Programm liest eine ganze Zahl ein und gibt ihr Doppeltes aus.",
          'zahl = int(input("Zahl: "))\nprint("Das Doppelte von", zahl, "ist", zahl * 2, end=".\\n")\n', "Eingaben kommen als Text an. Zum Rechnen brauchst du daraus erst eine Zahl.",
          ein=[["21"], ["7"], ["-5"]], alt=['z = int(input())\nprint(f"Das Doppelte von {z} ist {z + z}.")\n'],
          falsch=['z = input()\nprint(f"Das Doppelte von {z} ist {z * 2}.")\n']),
        A("Plus-Rechner", "Das Programm liest zwei ganze Zahlen ein und gibt die Rechnung mit Ergebnis aus.",
          'a = int(input("Erste Zahl: "))\nb = int(input("Zweite Zahl: "))\nprint(a, "+", b, "=", a + b)\n', "Zwei Eingaben, zwei Umwandlungen, eine Ausgabe.",
          ein=[["5", "3"], ["10", "-4"], ["0", "0"]], alt=['a = int(input())\nb = int(input())\nprint(f"{a} + {b} = {a + b}")\n'],
          falsch=['a = input()\nb = input()\nprint(a, "+", b, "=", a + b)\n']),
        A("Geburtsjahr", "Wir haben das Jahr 2026. Das Programm liest ein Alter ein und gibt aus, in welchem Jahr die Person ungefähr geboren ist.",
          'alter = int(input("Wie alt bist du? "))\nprint("Du bist ungefähr", 2026 - alter, "geboren.")\n', "Rechne vom aktuellen Jahr zurück.",
          ein=[["30"], ["12"], ["85"]]),
        A("Echo", "Das Programm liest ein Wort ein und gibt es dreimal hintereinander aus, getrennt durch je ein Leerzeichen.",
          'wort = input("Wort: ")\nprint(wort, wort, wort)\n', "Mehrere Werte in einer Ausgabe werden automatisch durch Leerzeichen getrennt.",
          ein=[["Hallo"], ["Python"]], alt=['w = input()\nprint((w + " ") * 3)\n', 'w = input()\nprint(f"{w} {w} {w}")\n']),
        A("Einkauf", "Das Programm liest einen Stückpreis (Kommazahl mit Punkt) und eine Anzahl (ganze Zahl) ein und gibt den Gesamtpreis aus.",
          'preis = float(input("Preis: "))\nanzahl = int(input("Anzahl: "))\nprint("Gesamtpreis:", preis * anzahl, "Euro")\n', "Der Preis ist eine Kommazahl, die Anzahl eine ganze Zahl – beide müssen umgewandelt werden.",
          ein=[["2.5", "3"], ["1.2", "5"], ["10", "2"]], falsch=['preis = float(input())\nanzahl = int(input())\nprint("Gesamtpreis:", preis + anzahl, "Euro")\n']),
        A("Rechteck vermessen", "Das Programm liest Breite und Höhe eines Rechtecks (ganze Zahlen) ein und gibt Fläche und Umfang in zwei Zeilen aus.",
          'breite = int(input("Breite: "))\nhoehe = int(input("Höhe: "))\nprint("Fläche:", breite * hoehe)\nprint("Umfang:", 2 * breite + 2 * hoehe)\n', "Erst beide Werte einlesen und umwandeln, dann zwei Rechnungen ausgeben.",
          ein=[["3", "4"], ["10", "1"], ["5", "5"]]),
        A("Visitenkarte", "Das Programm liest Vorname, Nachname und Wohnort ein und gibt eine kleine Visitenkarte aus.",
          'vorname = input("Vorname: ")\nnachname = input("Nachname: ")\nort = input("Wohnort: ")\nprint(vorname, nachname)\nprint("aus", ort)\n', "Drei Eingaben nacheinander, dann zwei Zeilen Ausgabe.",
          ein=[["Lena", "Krüger", "Berlin"], ["Tom", "Weber", "Köln"]]),
    ], beispiel_eingabe=['Lena', '16']))
GLOSSARY += [
    begriff("input", "Eingebaute Funktion: zeigt eine Frage an, wartet auf eine Eingabe und liefert sie als Text.", 'name = input("Name: ")'),
    begriff("ValueError", "Fehler, wenn ein Wert die falsche Form hat, z. B. int(\"abc\").", 'int("abc")'),
    begriff("Umwandlung", "Einen Wert in einen anderen Typ verwandeln: int(), float(), str().", 'int("42")'),
]

# ---------------------------------------------------------------- l05 f-Strings
LESSONS.append(lektion(
    "l05", "f-Strings & schöne Ausgaben", 1,
    "Texte mit eingebauten Werten sind das tägliche Brot jedes Programms. f-Strings machen das kurz, lesbar und schön formatiert.",
    """
## Werte direkt in den Text
Ein **f-String** hat ein `f` vor dem ersten Anführungszeichen. In geschweiften Klammern `{ }` darf dann jeder Wert oder jede Rechnung stehen:
```
name = "Lena"
alter = 31
print(f"{name} ist {alter} Jahre alt.")
print(f"In 5 Jahren ist sie {alter + 5}.")
```
Kein `str()`, kein `+`, keine Leerzeichen-Probleme.

## Nachkommastellen festlegen
Hinter einem Doppelpunkt steht das **Format**:
- `{preis:.2f}` – genau 2 Nachkommastellen: `4.5` wird `4.50`
- `{wert:.1f}` – eine Nachkommastelle
- `{zahl:.0f}` – gerundet, ohne Nachkommastellen

## Mit Nullen auffüllen und Breite
- `{minuten:02}` – mindestens 2 Stellen, vorne mit 0 aufgefüllt: `5` wird `05`
- `{name:<10}` – 10 Zeichen breit, linksbündig
- `{zahl:>6}` – 6 Zeichen breit, rechtsbündig

## Die anderen Wege
Du kannst Texte auch mit `+` verbinden (`"Hallo " + name`) oder `print` mehrere Werte geben. Alle Wege sind erlaubt – f-Strings sind aber meist am übersichtlichsten.

## Geschweifte Klammern selbst ausgeben
Willst du ein `{` im f-String sehen, schreib es doppelt: `f"{{"`.
""",
    'name = "Lena"\npreis = 4.5\nprint(f"Hallo {name}!")\nprint(f"Der Kaffee kostet {preis:.2f} Euro.")\nprint(f"Doppelt: {preis * 2:.2f} Euro")\nminuten = 5\nprint(f"Es ist 14:{minuten:02} Uhr.")\n',
    "Fehlt das f vor dem Anführungszeichen, siehst du die geschweiften Klammern in der Ausgabe. Ein typischer Flüchtigkeitsfehler!",
    [
        Q('Was gibt print(f"{3 + 4}") aus?', ["3 + 4", "7", "{3 + 4}", "34"], 1, "Im f-String wird der Ausdruck in { } ausgerechnet."),
        Q('Was gibt print(f"{2.5:.2f}") aus?', ["2.5", "2.50", "3", "2.500"], 1, ":.2f zeigt genau zwei Nachkommastellen."),
        Q('Was fehlt bei print("Hallo {name}"), damit der Name erscheint?', ["Ein f vor dem ersten Anführungszeichen", "Ein Komma", "Ein +", "Nichts"], 0, "Ohne f ist es ein normaler Text, und die Klammern werden einfach ausgegeben."),
    ],
    [
        A("Bestellung", "Das Programm liest einen Artikel und eine Anzahl ein und bestätigt die Bestellung.",
          'artikel = input("Artikel: ")\nanzahl = int(input("Anzahl: "))\nprint(f"Du bestellst {anzahl}x {artikel}.")\n', "Beide Werte kommen mitten in den Satz.",
          ein=[["Kaffee", "3"], ["Brezel", "12"]], alt=['a = input()\nn = input()\nprint("Du bestellst " + n + "x " + a + ".")\n']),
        A("Preisschild", "Das Programm liest einen Preis ein und zeigt ihn immer mit genau zwei Nachkommastellen an.",
          'preis = float(input("Preis: "))\nprint(f"Preis: {preis:.2f} Euro")\n', "In der Theorie steht, wie du die Anzahl der Nachkommastellen festlegst.",
          ein=[["4.5"], ["12"], ["0.999"]], alt=['p = float(input())\nprint("Preis:", "%.2f" % p, "Euro")\n'],
          falsch=['p = float(input())\nprint("Preis:", p, "Euro")\n']),
        A("Prozente", "In einem Test gibt es 40 Punkte. Das Programm liest die erreichten Punkte ein und gibt aus, wie viel Prozent das sind, mit einer Nachkommastelle.",
          'punkte = int(input("Punkte: "))\nprozent = punkte / 40 * 100\nprint(f"Du hast {punkte} von 40 Punkten ({prozent:.1f} %).")\n', "Prozent heißt: Anteil am Ganzen, mal 100.",
          ein=[["30"], ["13"], ["40"]]),
        A("Kassenbon", "Brot kostet 2.49 Euro, Milch 1.19 Euro und Käse 3.8 Euro. Gib diesen Kassenbon aus. Die Preise stehen immer mit zwei Nachkommastellen da, und die Summe rechnet das Programm selbst:",
          'brot = 2.49\nmilch = 1.19\nkaese = 3.8\nprint(f"Brot: {brot:.2f} €")\nprint(f"Milch: {milch:.2f} €")\nprint(f"Käse: {kaese:.2f} €")\nprint(f"Summe: {brot + milch + kaese:.2f} €")\n',
          "Merk dir die Preise in Variablen, dann kannst du am Ende einfach addieren.", req=[OHNE("7.48", "3.80")],
          falsch=['print("Brot: 2.49 €")\nprint("Milch: 1.19 €")\nprint("Käse: 3.8 €")\nprint(f"Summe: {2.49 + 1.19 + 3.8} €")\n']),
        A("Kreis", "Das Programm liest einen Radius ein und gibt die Kreisfläche mit zwei Nachkommastellen aus. Nimm für Pi 3.14159.",
          'r = float(input("Radius: "))\nprint(f"Fläche: {3.14159 * r * r:.2f}")\n', "Fläche ist Pi mal Radius mal Radius. Danach kommt das Format.",
          ein=[["5"], ["1"], ["2.5"]]),
        A("Digitaluhr", "Das Programm liest eine Anzahl Sekunden ein und zeigt sie wie eine Digitaluhr an: Stunden, dann Minuten und Sekunden immer zweistellig.",
          's = int(input("Sekunden: "))\nstunden = s // 3600\nminuten = s % 3600 // 60\nsekunden = s % 60\nprint(f"{stunden}:{minuten:02}:{sekunden:02}")\n',
          "Erst die ganzen Stunden, dann aus dem Rest die Minuten, dann die Sekunden. Für die führende Null gibt es ein Format.",
          ein=[["3725"], ["59"], ["7200"]], alt=['s = int(input())\nh, rest = divmod(s, 3600)\nm, s = divmod(rest, 60)\nprint(str(h) + ":" + str(m).zfill(2) + ":" + str(s).zfill(2))\n']),
        A("Durchschnitt", "Das Programm liest drei ganze Zahlen ein und gibt ihren Durchschnitt mit zwei Nachkommastellen aus.",
          'a = int(input())\nb = int(input())\nc = int(input())\nprint(f"Durchschnitt: {(a + b + c) / 3:.2f}")\n', "Klammern um die Summe nicht vergessen!",
          ein=[["3", "4", "6"], ["1", "2", "3"], ["10", "0", "0"]], falsch=['a = int(input())\nb = int(input())\nc = int(input())\nprint(f"Durchschnitt: {a + b + c / 3:.2f}")\n']),
        A("Steckbrief in einer Zeile", "Das Programm liest einen Namen und ein Alter ein und gibt alles in einer Zeile aus, inklusive des Alters in 10 Jahren.",
          'name = input("Name: ")\nalter = int(input("Alter: "))\nprint(f"Name: {name} | Alter: {alter} | In 10 Jahren: {alter + 10}")\n', "Ein einziger Satz mit drei eingebauten Werten.",
          ein=[["Lena", "31"], ["Max", "9"]]),
    ]))
GLOSSARY += [
    begriff("f-String", "Text mit f davor. Werte und Rechnungen in { } werden eingesetzt, z. B. mit Format :.2f.", 'f"{preis:.2f} Euro"'),
]

# ---------------------------------------------------------------- l06 Texte
LESSONS.append(lektion(
    "l06", "Texte bearbeiten", 1,
    "Texte sind überall: Namen, Passwörter, Nachrichten. Python hat einen ganzen Werkzeugkasten, um sie zu zerlegen, zu prüfen und umzubauen.",
    """
## Länge
`len(text)` liefert die Anzahl der Zeichen (Leerzeichen zählen mit): `len("Hallo")` ist `5`.

## Einzelne Zeichen
Jedes Zeichen hat eine Nummer, den **Index**. Gezählt wird ab **0**!
```
wort = "Python"
print(wort[0])    # P
print(wort[1])    # y
print(wort[-1])   # n  – negativ zählt von hinten
```

## Ausschnitte (Slicing)
`wort[start:ende]` liefert die Zeichen von `start` bis **vor** `ende`:
- `wort[0:3]` ist `"Pyt"`
- `wort[2:]` ist `"thon"` (bis zum Schluss)
- `wort[:2]` ist `"Py"` (vom Anfang)
- `wort[::-1]` ist `"nohtyP"` (rückwärts)

## Methoden
Methoden hängen mit einem Punkt am Text und liefern einen **neuen** Text (das Original bleibt gleich):
- `text.upper()` – alles groß, `text.lower()` – alles klein
- `text.title()` – jedes Wort groß anfangen, `text.capitalize()` – nur das erste Zeichen
- `text.strip()` – Leerzeichen am Anfang und Ende entfernen
- `text.replace("alt", "neu")` – ersetzen
- `text.count("e")` – zählen, wie oft etwas vorkommt
- `text.find("x")` – Position des ersten Vorkommens (oder -1)
- `text.startswith("Ha")`, `text.endswith("!")` – liefern True oder False

## Enthalten?
`"ll" in "Hallo"` ist `True`.

## Wiederholen
`"-" * 10` ergibt `----------`.
""",
    'wort = "Python"\nprint(len(wort), wort[0], wort[-1], wort[1:4])\nprint(wort.upper(), wort.lower())\nprint(wort[::-1])\nsatz = "  Ich mag Kekse  "\nprint("[" + satz.strip() + "]")\nprint(satz.replace("Kekse", "Obst").strip())\nprint("-" * 20)\n',
    "Vertippt beim Index? Ein IndexError bedeutet: Diese Position gibt es im Text nicht. Denk daran, dass bei 0 angefangen wird.",
    [
        Q('Was ist "Python"[1]?', ['"P"', '"y"', '"t"', "Ein Fehler"], 1, "Gezählt wird ab 0: P ist 0, y ist 1."),
        Q('Was liefert "Hallo".upper()?', ['"hallo"', '"HALLO"', '"Hallo"', "5"], 1, "upper() macht alle Buchstaben groß."),
        Q('Was ist "Banane"[1:4]?', ['"Ban"', '"ana"', '"anan"', '"nan"'], 1, "Von Index 1 bis vor Index 4: a, n, a."),
    ],
    [
        A("Laut rufen", "Das Programm liest einen Text ein und gibt ihn in Großbuchstaben mit einem Ausrufezeichen am Ende aus.",
          'text = input("Text: ")\nprint(text.upper() + "!")\n', "Es gibt eine Methode, die alles groß macht.",
          ein=[["hallo"], ["Ich bin da"]], alt=['print(input().upper(), end="!\\n")\n']),
        A("Wortlänge", "Das Programm liest ein Wort ein und gibt aus, wie viele Zeichen es hat.",
          'wort = input("Wort: ")\nprint(f"Das Wort {wort} hat {len(wort)} Zeichen.")\n', "Python kann die Zeichen eines Textes für dich zählen.",
          ein=[["Banane"], ["Ei"], ["Donaudampfschiff"]]),
        A("Erster und letzter", "Das Programm liest ein Wort ein und sagt, mit welchem Buchstaben es beginnt und mit welchem es endet.",
          'wort = input("Wort: ")\nprint(wort, "beginnt mit", wort[0], "und endet mit", wort[-1] + ".")\n', "Jedes Zeichen hat eine Nummer. Von hinten zählt man auch.",
          ein=[["Python"], ["Haus"], ["X"]], alt=['w = input()\nprint(f"{w} beginnt mit {w[0]} und endet mit {w[len(w) - 1]}.")\n']),
        A("Saubere Eingabe", "Das Programm liest einen Namen ein, bei dem am Anfang und Ende versehentlich Leerzeichen stehen können. Es gibt den Namen ohne diese Leerzeichen in eckigen Klammern aus.",
          'name = input("Name: ")\nprint("[" + name.strip() + "]")\n', "Es gibt eine Methode, die überflüssige Leerzeichen an den Rändern entfernt.",
          ein=[["   Lena  "], ["Tom"], ["  Anna Maria "]], alt=['n = input().strip()\nprint(f"[{n}]")\n']),
        A("Netter Satz", "Das Programm liest einen Satz ein und ersetzt jedes Vorkommen des Wortes doof durch nett.",
          'satz = input("Satz: ")\nprint(satz.replace("doof", "nett"))\n', "Suchen und Ersetzen ist eine eingebaute Methode für Texte.",
          ein=[["Das ist doof."], ["doof, doof, doof"], ["Alles super"]]),
        A("Buchstaben zählen", "Das Programm liest einen Satz ein und zählt, wie oft der kleine Buchstabe e darin vorkommt.",
          'satz = input("Satz: ")\nprint("Anzahl e:", satz.count("e"))\n', "Texte können selbst zählen, wie oft etwas in ihnen vorkommt.",
          ein=[["Ein Elefant geht leise"], ["Hallo"], ["eeee"]]),
        A("Initialen", "Das Programm liest Vorname und Nachname ein und gibt die Initialen aus.",
          'vorname = input("Vorname: ")\nnachname = input("Nachname: ")\nprint("Initialen:", vorname[0] + nachname[0])\n', "Du brauchst von jedem Namen nur das erste Zeichen.",
          ein=[["Lena", "Krüger"], ["Tom", "Weber"]], alt=['v = input()\nn = input()\nprint(f"Initialen: {v[:1]}{n[:1]}")\n']),
        A("Rückwärts", "Das Programm liest ein Wort ein und gibt es rückwärts aus.",
          'wort = input("Wort: ")\nprint(wort[::-1])\n', "Schau dir in der Theorie die Ausschnitte genau an – einer davon geht rückwärts.",
          ein=[["Python"], ["Lager"], ["Anna"]], alt=['w = input()\nprint("".join(reversed(w)))\n',
                                                     'w = input()\nr = ""\nfor z in w:\n    r = z + r\nprint(r)\n']),
    ]))
GLOSSARY += [
    begriff("Index", "Die Position eines Zeichens oder Listeneintrags. Gezählt wird ab 0, negative Zahlen zählen von hinten.", 'wort[0]'),
    begriff("Slicing", "Einen Ausschnitt nehmen: text[start:ende]. Das Ende gehört nicht mehr dazu.", 'text[0:3]'),
    begriff("Methode", "Eine Funktion, die zu einem Wert gehört und mit Punkt aufgerufen wird.", 'text.upper()'),
    begriff("len", "Liefert die Länge, also die Anzahl der Zeichen oder Einträge.", 'len("Hallo")'),
]
