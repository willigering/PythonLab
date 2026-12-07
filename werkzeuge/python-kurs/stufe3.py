# Stufe 3 – Daten & Funktionen (l13–l21)
from baukasten import A, Q, R, OHNE, c, lektion, begriff, FOR, DICT, MENGE, DEF, RUECKGABE, IMPORT, DATEI, TRY, COMPREHENSION, LISTE

LESSONS = []
GLOSSARY = []

# ---------------------------------------------------------------- l13 Dictionaries
LESSONS.append(lektion(
    "l13", "Dictionaries", 3,
    "Ein Dictionary ist wie ein echtes Wörterbuch: Zu jedem Stichwort (Schlüssel) gehört ein Eintrag (Wert). Perfekt für Telefonbücher, Lagerbestände und Punktelisten.",
    """
## Anlegen
```
alter = {"Anna": 31, "Ben": 25, "Clara": 40}
```
Geschweifte Klammern, Paare aus **Schlüssel: Wert**, durch Kommas getrennt.

## Nachschlagen
- `alter["Anna"]` liefert `31`
- Gibt es den Schlüssel nicht, kommt ein `KeyError`.
- Sicherer: `alter.get("Max", 0)` liefert 0, wenn "Max" fehlt.
- `"Ben" in alter` prüft, ob der Schlüssel vorhanden ist.

## Ändern, hinzufügen, löschen
```
alter["Anna"] = 32      # ändern
alter["Max"] = 19       # neuer Eintrag
del alter["Ben"]        # löschen
```

## Durchlaufen
```
for name, jahre in alter.items():
    print(name, "ist", jahre)
```
- `alter.keys()` – alle Schlüssel
- `alter.values()` – alle Werte
- `alter.items()` – alle Paare
Die Reihenfolge ist die, in der die Einträge hinzugefügt wurden.

## Zählen mit Dictionary
```
zaehler = {}
for wort in ["ja", "nein", "ja"]:
    zaehler[wort] = zaehler.get(wort, 0) + 1
print(zaehler)      # {'ja': 2, 'nein': 1}
```
""",
    'alter = {"Anna": 31, "Ben": 25}\nprint(alter["Anna"])\nalter["Clara"] = 40\nalter["Ben"] += 1\nfor name, jahre in alter.items():\n    print(f"{name}: {jahre}")\nprint(alter.get("Max", "unbekannt"))\nprint("Ben" in alter, len(alter))\n',
    "Schlüssel sind meist Texte oder Zahlen. Jeder Schlüssel kommt nur einmal vor – ein zweites Speichern überschreibt den alten Wert.",
    [
        Q('d = {"a": 1, "b": 2}. Was ist d["b"]?', ['"b"', "2", "1", "Einen Fehler"], 1, "Zum Schlüssel b gehört der Wert 2."),
        Q("Was passiert bei d[\"x\"], wenn x kein Schlüssel ist?", ["Es kommt None", "Es kommt 0", "KeyError", "x wird angelegt"], 2, "Beim Lesen eines fehlenden Schlüssels gibt es einen KeyError. get() ist die sichere Variante."),
        Q("Womit bekommst du Schlüssel und Wert gleichzeitig in einer Schleife?", ["d.keys()", "d.values()", "d.items()", "d.pairs()"], 2, "items() liefert Paare aus Schlüssel und Wert."),
    ],
    [
        A("Hauptstädte", "Das Programm kennt die Hauptstädte von Deutschland (Berlin), Frankreich (Paris), Italien (Rom) und Spanien (Madrid). Es liest ein Land ein und nennt die Hauptstadt. Kennt es das Land nicht, sagt es das.",
          'staedte = {"Deutschland": "Berlin", "Frankreich": "Paris", "Italien": "Rom", "Spanien": "Madrid"}\nland = input("Land: ")\nif land in staedte:\n    print(f"Die Hauptstadt von {land} ist {staedte[land]}.")\nelse:\n    print("Das Land kenne ich nicht.")\n',
          "Leg die Paare aus Land und Stadt zusammen ab und schlag dann nach.", ein=[["Italien"], ["Deutschland"], ["Peru"]], req=[DICT]),
        A("Telefonbuch", "Im Telefonbuch stehen Anna mit 0151 1234, Ben mit 0160 5678 und Clara mit 0170 9012. Gib alle Einträge aus:",
          'telefon = {"Anna": "0151 1234", "Ben": "0160 5678", "Clara": "0170 9012"}\nfor name, nummer in telefon.items():\n    print(f"{name}: {nummer}")\n', "Leg die Paare zusammen ab und geh sie alle durch.", req=[DICT]),
        A("Lagerbestand", "Im Lager liegen 10 Äpfel und 4 Birnen. Dann werden 3 Äpfel verkauft und 7 Kiwis geliefert. Gib den neuen Bestand aus:",
          'lager = {"Äpfel": 10, "Birnen": 4}\nlager["Äpfel"] -= 3\nlager["Kiwis"] = 7\nfor ware, menge in lager.items():\n    print(f"{ware}: {menge}")\n', "Werte im Dictionary kann man ändern, neue Schlüssel einfach hinzufügen.",
          req=[DICT, OHNE("Äpfel: 7")]),
        A("Wörter zählen", "Das Programm liest einen Satz in Kleinbuchstaben ein und gibt aus, wie oft jedes Wort vorkommt, in der Reihenfolge des ersten Auftretens.",
          'zaehler = {}\nfor wort in input("Satz: ").split():\n    zaehler[wort] = zaehler.get(wort, 0) + 1\nfor wort, n in zaehler.items():\n    print(f"{wort}: {n}")\n',
          "Für jedes Wort einen Zähler. Gibt es das Wort noch nicht, fängt sein Zähler bei 0 an.", ein=[["das ist das haus vom nikolaus das"], ["hallo"]],
          alt=['from collections import Counter\nfor w, n in Counter(input().split()).items():\n    print(f"{w}: {n}")\n']),
        A("Notenbuch", "Anna hat die Note 2, Ben 1, Clara 3 und Dana 3. Gib den Notendurchschnitt der Klasse und den Namen mit der besten Note aus:",
          'noten = {"Anna": 2, "Ben": 1, "Clara": 3, "Dana": 3}\nschnitt = sum(noten.values()) / len(noten)\nbeste = min(noten, key=noten.get)\nprint("Durchschnitt:", schnitt)\nprint("Beste Note:", beste)\n',
          "Die Werte allein kannst du zusammenzählen. Für die beste Note musst du alle Paare vergleichen.", req=[DICT, OHNE("2.25")],
          alt=['noten = {"Anna": 2, "Ben": 1, "Clara": 3, "Dana": 3}\nsumme = 0\nbeste = None\nfor name, note in noten.items():\n    summe += note\n    if beste is None or note < noten[beste]:\n        beste = name\nprint("Durchschnitt:", summe / len(noten))\nprint("Beste Note:", beste)\n']),
        A("Mini-Übersetzer", "Das Programm kennt diese Wörter: hallo = hello, welt = world, katze = cat, hund = dog, und = and. Es liest einen Satz in Kleinbuchstaben ein und übersetzt jedes bekannte Wort ins Englische. Unbekannte Wörter bleiben, wie sie sind.",
          'woerter = {"hallo": "hello", "welt": "world", "katze": "cat", "hund": "dog", "und": "and"}\nergebnis = []\nfor w in input("Satz: ").split():\n    ergebnis.append(woerter.get(w, w))\nprint(" ".join(ergebnis))\n',
          "Schlag jedes Wort nach. Es gibt eine Art nachzuschlagen, bei der du einen Ersatzwert angeben kannst.", ein=[["hallo welt"], ["katze und maus"], ["guten morgen"]], req=[DICT]),
        A("Buchstaben-Statistik", "Das Programm liest ein Wort ein und gibt für jeden Buchstaben aus, wie oft er vorkommt – alphabetisch sortiert.",
          'wort = input("Wort: ")\nanzahl = {}\nfor b in wort:\n    anzahl[b] = anzahl.get(b, 0) + 1\nfor b in sorted(anzahl):\n    print(f"{b}: {anzahl[b]}")\n',
          "Erst zählen, dann die Schlüssel sortiert durchgehen.", ein=[["banane"], ["kiwi"]],
          alt=['w = input()\nfor b in sorted(set(w)):\n    print(f"{b}: {w.count(b)}")\n']),
        A("Punkte sammeln", "Das Programm liest Zeilen der Form „Name Punkte“ ein, bis „ende“ kommt. Danach gibt es für jeden Namen die Gesamtpunkte aus, in der Reihenfolge, in der die Namen zuerst vorkamen.",
          'punkte = {}\nzeile = input("Eintrag: ")\nwhile zeile != "ende":\n    name, p = zeile.split()\n    punkte[name] = punkte.get(name, 0) + int(p)\n    zeile = input("Eintrag: ")\nfor name, summe in punkte.items():\n    print(f"{name}: {summe}")\n',
          "Jede Zeile zerlegen in Name und Zahl, dann zum bisherigen Stand addieren.", ein=[["Anna 5", "Ben 3", "Anna 2", "ende"], ["Tom 10", "ende"]]),
    ]))
GLOSSARY += [
    begriff("Dictionary", "Sammlung von Paaren aus Schlüssel und Wert in geschweiften Klammern.", '{"Anna": 31}'),
    begriff("KeyError", "Fehler, wenn ein Schlüssel im Dictionary nicht existiert.", 'd["fehlt"]'),
    begriff("get", "Dictionary-Methode: liefert den Wert oder einen Ersatzwert, wenn der Schlüssel fehlt.", 'd.get("x", 0)'),
]

# ---------------------------------------------------------------- l14 Tupel & Mengen
LESSONS.append(lektion(
    "l14", "Tupel & Mengen", 3,
    "Zwei weitere Sammlungen: Tupel sind Listen, die sich nie ändern. Mengen kennen jeden Wert nur einmal und können blitzschnell vergleichen.",
    """
## Tupel
```
punkt = (3, 4)
print(punkt[0])     # 3
```
Ein Tupel steht in runden Klammern und kann **nicht verändert** werden. Gut für Dinge, die zusammengehören: Koordinaten, Datum, Farbe.

## Auspacken
```
x, y = punkt
tag, monat, jahr = "24.12.2026".split(".")
```
Links stehen so viele Namen, wie das Tupel (oder die Liste) Werte hat.

Damit kann man Werte elegant tauschen:
```
a, b = b, a
```

## Mengen (set)
```
farben = {"rot", "grün", "rot"}
print(farben)       # {'rot', 'grün'} – doppelte fallen weg
```
- Eine Menge hat **keine feste Reihenfolge**. Zum Ausgeben deshalb meist `sorted(menge)` benutzen.
- `set(liste)` macht aus einer Liste eine Menge (Duplikate weg).
- `menge.add(x)` fügt hinzu, `x in menge` prüft.
- Leere Menge: `set()` (denn `{}` ist ein leeres Dictionary).

## Mengen vergleichen
- `a & b` – Schnittmenge: in beiden
- `a | b` – Vereinigung: in mindestens einer
- `a - b` – Differenz: in a, aber nicht in b
""",
    'punkt = (3, 4)\nx, y = punkt\nprint(x, y)\na, b = 1, 2\na, b = b, a\nprint(a, b)\nanna = {"Lesen", "Kochen", "Tennis"}\nben = {"Tennis", "Gaming", "Kochen"}\nprint(sorted(anna & ben))\nprint(sorted(anna | ben))\nprint(sorted(anna - ben))\nprint(sorted(set([3, 1, 3, 2, 1])))\n',
    "Weil Mengen keine Reihenfolge haben, kann print(menge) jedes Mal anders aussehen. sorted() bringt Ordnung hinein.",
    [
        Q("Was passiert bei punkt = (1, 2) und punkt[0] = 5?", ["punkt wird (5, 2)", "Ein Fehler – Tupel sind unveränderbar", "punkt wird (1, 5)", "Nichts"], 1, "Tupel kann man nach dem Anlegen nicht mehr ändern."),
        Q("Was ist len({1, 1, 2, 2, 3})?", ["5", "3", "2", "1"], 1, "Eine Menge kennt jeden Wert nur einmal: 1, 2, 3."),
        Q("Was liefert {1, 2, 3} & {2, 3, 4}?", ["{1, 2, 3, 4}", "{2, 3}", "{1}", "{4}"], 1, "& ist die Schnittmenge – die Werte, die in beiden vorkommen."),
    ],
    [
        A("Abstand zum Ursprung", "Ein Punkt hat die Koordinaten 3 und 4. Gib seine Koordinaten und seinen Abstand zum Nullpunkt aus (Wurzel aus x mal x plus y mal y). Den Abstand rechnet das Programm:",
          'punkt = (3, 4)\nx, y = punkt\nprint(f"x = {x}, y = {y}")\nprint("Abstand zum Ursprung:", (x * x + y * y) ** 0.5)\n',
          "Pack die beiden Werte aus. Die Wurzel ist dasselbe wie „hoch 0.5“.", req=[OHNE("5.0")]),
        A("Tauschen", "Das Programm liest zwei Werte a und b ein, tauscht sie und gibt sie danach aus.",
          'a = input("a: ")\nb = input("b: ")\na, b = b, a\nprint(f"a = {a}, b = {b}")\n', "Python kann zwei Variablen in einer einzigen Zeile tauschen.",
          ein=[["3", "8"], ["Hund", "Katze"]], alt=['a = input()\nb = input()\nh = a\na = b\nb = h\nprint(f"a = {a}, b = {b}")\n']),
        A("Doppelte weg", "Das Programm liest Wörter ein (durch Leerzeichen getrennt). Es gibt aus, wie viele verschiedene Wörter es sind, und listet sie alphabetisch auf, getrennt durch Komma und Leerzeichen.",
          'woerter = set(input("Wörter: ").split())\nprint("Verschiedene Wörter:", len(woerter))\nprint(", ".join(sorted(woerter)))\n',
          "Es gibt eine Sammlung, die jeden Wert automatisch nur einmal behält.", ein=[["kiwi apfel kiwi birne apfel"], ["ja ja ja"]]),
        A("Gemeinsame Hobbys", "Anna mag Lesen, Kochen, Tennis und Malen. Ben mag Tennis, Gaming, Kochen und Wandern. Gib alphabetisch aus, welche Hobbys beide mögen, jedes in einer eigenen Zeile:",
          'anna = {"Lesen", "Kochen", "Tennis", "Malen"}\nben = {"Tennis", "Gaming", "Kochen", "Wandern"}\nfor h in sorted(anna & ben):\n    print(h)\n',
          "Mengen können selbst herausfinden, was sie gemeinsam haben.", req=[MENGE],
          alt=['anna = ["Lesen", "Kochen", "Tennis", "Malen"]\nben = ["Tennis", "Gaming", "Kochen", "Wandern"]\nfor h in sorted(anna):\n    if h in ben:\n        print(h)\n']),
        A("Nur bei Anna", "Mit denselben Hobbys wie eben (Anna: Lesen, Kochen, Tennis, Malen; Ben: Tennis, Gaming, Kochen, Wandern): Gib alphabetisch aus, welche Hobbys nur Anna hat:",
          'anna = {"Lesen", "Kochen", "Tennis", "Malen"}\nben = {"Tennis", "Gaming", "Kochen", "Wandern"}\nfor h in sorted(anna - ben):\n    print(h)\n',
          "Mengen kann man auch voneinander abziehen.", req=[MENGE]),
        A("Alle Zutaten", "Für Pfannkuchen brauchst du Mehl, Eier, Milch und Zucker. Für Rührei brauchst du Eier, Milch, Salz und Butter. Gib alphabetisch alle Zutaten aus, die du für beides zusammen einkaufen musst, jede nur einmal:",
          'pfannkuchen = {"Mehl", "Eier", "Milch", "Zucker"}\nruehrei = {"Eier", "Milch", "Salz", "Butter"}\nfor z in sorted(pfannkuchen | ruehrei):\n    print(z)\n',
          "Gesucht ist alles, was in mindestens einem der beiden Rezepte vorkommt.", req=[MENGE]),
        A("Datum zerlegen", "Das Programm liest ein Datum in der Form TT.MM.JJJJ ein und gibt Tag, Monat und Jahr in drei Zeilen aus.",
          'tag, monat, jahr = input("Datum: ").split(".")\nprint("Tag:", tag)\nprint("Monat:", monat)\nprint("Jahr:", jahr)\n',
          "Zerleg den Text an den Punkten und pack die drei Teile direkt in drei Variablen aus.", ein=[["24.12.2026"], ["01.05.1990"]],
          alt=['d = input()\nprint("Tag:", d[0:2])\nprint("Monat:", d[3:5])\nprint("Jahr:", d[6:])\n']),
        A("Kleinste und größte", "Das Programm liest eine Zeile mit ganzen Zahlen ein (durch Leerzeichen getrennt) und gibt die kleinste und die größte Zahl in einer Zeile aus.",
          'zahlen = [int(t) for t in input("Zahlen: ").split()]\nklein, gross = min(zahlen), max(zahlen)\nprint(f"Kleinste: {klein}, Größte: {gross}")\n',
          "Erst alle Teile in Zahlen umwandeln – sonst wird alphabetisch verglichen und 10 ist kleiner als 9.", ein=[["5 1 9 3"], ["10 9 100"], ["-3 -8"]],
          falsch=['t = input().split()\nprint(f"Kleinste: {min(t)}, Größte: {max(t)}")\n']),
    ]))
GLOSSARY += [
    begriff("Tupel", "Unveränderbare Folge von Werten in runden Klammern.", "(3, 4)"),
    begriff("Auspacken", "Mehrere Werte auf einmal in mehrere Variablen verteilen.", "x, y = (3, 4)"),
    begriff("Menge (set)", "Sammlung ohne Reihenfolge, in der jeder Wert nur einmal vorkommt.", '{"rot", "grün"}'),
]

# ---------------------------------------------------------------- l15 Funktionen
LESSONS.append(lektion(
    "l15", "Eigene Funktionen", 3,
    "Du hast schon viele Funktionen benutzt: print, input, len. Jetzt baust du eigene – Bausteine, die du immer wieder verwenden kannst.",
    """
## Eine Funktion definieren
```
def begruessen():
    print("Hallo!")
    print("Schön, dass du da bist.")
```
- `def` leitet die Funktion ein, dahinter der Name, runde Klammern und ein Doppelpunkt.
- Der Inhalt ist eingerückt.
- Beim Definieren passiert noch **nichts** – die Funktion wird nur gemerkt.

## Aufrufen
```
begruessen()
begruessen()
```
Jetzt läuft der Inhalt – hier zweimal. Eine Funktion muss **vor** dem ersten Aufruf definiert sein.

## Parameter
Funktionen können Werte entgegennehmen:
```
def begruessen(name):
    print(f"Hallo {name}!")

begruessen("Anna")
begruessen("Ben")
```
`name` ist ein **Parameter** – eine Variable, die beim Aufruf mit dem übergebenen Wert (dem **Argument**) gefüllt wird. Mehrere Parameter trennst du mit Kommas: `def rechteck(breite, hoehe):`

## Warum Funktionen?
- Code, den du mehrmals brauchst, schreibst du nur einmal.
- Programme werden übersichtlicher, weil jede Funktion einen Namen hat, der sagt, was sie tut.
- Ändern musst du nur an einer Stelle.

## Namen
Funktionsnamen schreibt man wie Variablen: klein, mit `_`, am besten als Tätigkeit: `zeige_menue`, `berechne_preis`.
""",
    'def linie():\n    print("-" * 20)\n\ndef begruessen(name):\n    print(f"Hallo {name}!")\n\nlinie()\nbegruessen("Anna")\nbegruessen("Ben")\nlinie()\n',
    "Steht der Aufruf über der Definition, meldet Python NameError: Die Funktion ist dann noch nicht bekannt.",
    [
        Q("Was passiert bei def hallo(): print(\"Hi\") – ohne Aufruf?", ["Es wird Hi ausgegeben", "Nichts wird ausgegeben", "Ein Fehler", "Hi wird zweimal ausgegeben"], 1, "Die Definition merkt sich die Funktion nur. Ausgegeben wird erst beim Aufruf hallo()."),
        Q("Wie heißt der Wert, den man beim Aufruf in die Klammern schreibt?", ["Parameter", "Argument", "Index", "Schlüssel"], 1, "Beim Aufruf übergibt man Argumente; in der Definition heißen die Platzhalter Parameter."),
        Q("Wie viele Parameter hat def flaeche(breite, hoehe):?", ["0", "1", "2", "3"], 2, "breite und hoehe – zwei Parameter."),
    ],
    [
        A("Kapitel mit Linien", "Gib diese Ausgabe aus. Unter jedem Kapitel steht eine Linie aus 20 Gleichheitszeichen:",
          'def linie():\n    print("=" * 20)\n\nprint("Kapitel 1")\nlinie()\nprint("Kapitel 2")\nlinie()\nprint("Kapitel 3")\nlinie()\n',
          "Die Linie kommt dreimal vor. Bau dir dafür einen eigenen Befehl.", req=[DEF]),
        A("Begrüßungen", "Begrüße Anna, Ben und Clara jeweils mit demselben Satz:",
          'def begruessen(name):\n    print(f"Hallo {name}, schön dich zu sehen!")\n\nbegruessen("Anna")\nbegruessen("Ben")\nbegruessen("Clara")\n',
          "Der Satz ist immer gleich, nur der Name ändert sich. Den Namen gibst du beim Aufruf mit.", req=[DEF]),
        A("Rahmen", "Gib die Wörter Hallo und Python jeweils in einem Rahmen aus Sternen aus:",
          'def rahmen(wort):\n    print("*" * (len(wort) + 4))\n    print("* " + wort + " *")\n    print("*" * (len(wort) + 4))\n\nrahmen("Hallo")\nrahmen("Python")\n',
          "Die Breite des Rahmens hängt von der Länge des Wortes ab: Wort plus Stern und Leerzeichen auf jeder Seite.", req=[DEF]),
        A("Quadratzahlen", "Gib für die Zahlen 1 bis 5 jeweils einen Satz über ihr Quadrat aus:",
          'def quadrat(zahl):\n    print(f"{zahl} zum Quadrat ist {zahl * zahl}")\n\nfor i in range(1, 6):\n    quadrat(i)\n',
          "Eine Funktion für einen Satz, aufgerufen für jede Zahl.", req=[DEF], anzeige="1 zum Quadrat ist 1\n2 zum Quadrat ist 4\n…\n5 zum Quadrat ist 25"),
        A("Rechteck zeichnen", "Das Programm liest Breite und Höhe ein und zeichnet ein ausgefülltes Rechteck aus #-Zeichen.",
          'def rechteck(breite, hoehe):\n    for i in range(hoehe):\n        print("#" * breite)\n\nb = int(input("Breite: "))\nh = int(input("Höhe: "))\nrechteck(b, h)\n',
          "Eine Funktion mit zwei Werten: Wie breit ist eine Zeile, und wie viele Zeilen gibt es?", ein=[["5", "3"], ["2", "4"]], req=[DEF],
          alt=['def zeile(b):\n    print("#" * b)\n\nb = int(input())\nh = int(input())\nfor _ in range(h):\n    zeile(b)\n']),
        A("Countdowns", "Gib zuerst einen Countdown von 3 und danach einen von 5 aus. Nach jedem Countdown kommt Los!",
          'def countdown(n):\n    while n > 0:\n        print(n)\n        n -= 1\n    print("Los!")\n\ncountdown(3)\ncountdown(5)\n',
          "Der Countdown ist zweimal derselbe Ablauf, nur mit anderem Startwert.", req=[DEF],
          alt=['def countdown(n):\n    for i in range(n, 0, -1):\n        print(i)\n    print("Los!")\n\nfor start in (3, 5):\n    countdown(start)\n']),
        A("Preisliste", "Gib diese Preisliste aus. Die Preise stehen immer mit zwei Nachkommastellen da:",
          'def preis(artikel, betrag):\n    print(f"{artikel}: {betrag:.2f} Euro")\n\npreis("Kaffee", 2.5)\npreis("Tee", 1.8)\npreis("Kuchen", 3)\n',
          "Jede Zeile hat denselben Aufbau – nur Artikel und Betrag ändern sich.", req=[DEF], anzeige="Kaffee: 2.50 Euro\nTee: 1.80 Euro\nKuchen: 3.00 Euro"),
        A("Geburtstagslied", "Das Programm liest einen Namen ein und singt das Geburtstagslied für diese Person.",
          'def lied(name):\n    print("Zum Geburtstag viel Glück,")\n    print("zum Geburtstag viel Glück,")\n    print(f"zum Geburtstag, liebe(r) {name},")\n    print("zum Geburtstag viel Glück!")\n\nlied(input("Name: "))\n',
          "Das Lied ist immer gleich, nur in der dritten Zeile steht der Name.", ein=[["Lena"], ["Opa"]], req=[DEF]),
    ]))
GLOSSARY += [
    begriff("def", "Leitet eine eigene Funktion ein: def name(parameter):", "def begruessen(name):"),
    begriff("Parameter", "Platzhalter in der Funktionsdefinition, der beim Aufruf mit einem Argument gefüllt wird.", "def quadrat(zahl):"),
    begriff("Aufruf", "Eine Funktion ausführen: Name und runde Klammern.", "begruessen(\"Anna\")"),
]

# ---------------------------------------------------------------- l16 Rückgabewerte
LESSONS.append(lektion(
    "l16", "Rückgabewerte & Standardwerte", 3,
    "Die besten Funktionen reden nicht selbst, sondern liefern ein Ergebnis zurück. Damit kannst du weiterrechnen, vergleichen oder es später ausgeben.",
    """
## return
```
def verdoppeln(x):
    return x * 2

ergebnis = verdoppeln(21)
print(ergebnis)           # 42
print(verdoppeln(5) + 1)  # 11
```
`return` beendet die Funktion und gibt den Wert an die Stelle zurück, an der sie aufgerufen wurde. Der Aufruf `verdoppeln(21)` **ist** danach einfach 42.

## print oder return?
- `print` zeigt etwas an – das Ergebnis ist danach weg.
- `return` liefert das Ergebnis – du entscheidest, was damit passiert.

Eine Funktion ohne `return` liefert `None` (nichts).

## Früh zurückkehren
```
def ist_gerade(zahl):
    if zahl % 2 == 0:
        return True
    return False
```
Nach einem `return` läuft in der Funktion nichts mehr weiter.

## Standardwerte
```
def brutto(netto, steuer=19):
    return netto * (1 + steuer / 100)

print(brutto(100))       # 119.0
print(brutto(100, 7))    # 107.0
```
Lässt man das Argument weg, gilt der Standardwert.

## Benannte Argumente
`brutto(netto=50, steuer=7)` – mit Namen ist die Reihenfolge egal und der Aufruf besser lesbar.

## Mehrere Werte zurückgeben
```
def min_max(zahlen):
    return min(zahlen), max(zahlen)

klein, gross = min_max([4, 9, 1])
```
""",
    'def verdoppeln(x):\n    return x * 2\n\ndef brutto(netto, steuer=19):\n    return netto * (1 + steuer / 100)\n\ndef min_max(zahlen):\n    return min(zahlen), max(zahlen)\n\nprint(verdoppeln(21))\nprint(brutto(100), brutto(100, 7))\nklein, gross = min_max([4, 9, 1])\nprint(klein, gross)\n',
    "Siehst du None in der Ausgabe? Dann hat eine Funktion nichts zurückgegeben – meist fehlt das return.",
    [
        Q("Was gibt print(f(3)) aus bei def f(x): return x + 1?", ["3", "4", "None", "x + 1"], 1, "f(3) liefert 3 + 1 = 4 zurück."),
        Q("Was liefert eine Funktion ohne return?", ["0", "None", '""', "Einen Fehler"], 1, "Ohne return liefert eine Funktion None."),
        Q("def gruss(name, text=\"Hallo\"). Was liefert der Aufruf gruss(\"Tom\") für text?", ["Tom", "Hallo", "None", "Fehler"], 1, "Wird text nicht angegeben, gilt der Standardwert \"Hallo\"."),
    ],
    [
        A("Verdoppler", "Gib die Doppelten von 3, 10 und 21 aus, jedes in einer eigenen Zeile. Das Verdoppeln übernimmt ein eigener Baustein, der das Ergebnis zurückliefert:",
          'def verdoppeln(x):\n    return x * 2\n\nprint(verdoppeln(3))\nprint(verdoppeln(10))\nprint(verdoppeln(21))\n', "Die Funktion rechnet und liefert zurück – ausgegeben wird außerhalb.",
          req=[DEF, RUECKGABE, OHNE("42")]),
        A("Größte von dreien", "Das Programm liest drei ganze Zahlen ein und gibt die größte aus.",
          'def groesste(a, b, c):\n    g = a\n    if b > g:\n        g = b\n    if c > g:\n        g = c\n    return g\n\nx = int(input())\ny = int(input())\nz = int(input())\nprint("Größte Zahl:", groesste(x, y, z))\n',
          "Merk dir den bisher größten Wert und vergleiche ihn mit jedem weiteren.", ein=[["3", "9", "4"], ["12", "5", "7"], ["-1", "-5", "-2"]], req=[DEF, RUECKGABE],
          alt=['def g(a, b, c):\n    return max(a, b, c)\nprint("Größte Zahl:", g(int(input()), int(input()), int(input())))\n']),
        A("Bruttopreise", "Normalerweise kommen auf einen Nettopreis 19 Prozent Steuer, bei Lebensmitteln nur 7 Prozent. Gib die Bruttopreise für 100 Euro (normal), 100 Euro (Lebensmittel) und 50 Euro (normal) aus, mit zwei Nachkommastellen:",
          'def brutto(netto, steuer=19):\n    return netto * (1 + steuer / 100)\n\nprint(f"Brutto: {brutto(100):.2f} Euro")\nprint(f"Brutto: {brutto(100, 7):.2f} Euro")\nprint(f"Brutto: {brutto(50):.2f} Euro")\n',
          "Meistens gilt derselbe Steuersatz. Eine Funktion kann einen Wert haben, der gilt, wenn man nichts angibt.", req=[DEF, RUECKGABE]),
        A("Primzahl-Test", "Eine Primzahl ist größer als 1 und nur durch 1 und sich selbst teilbar. Das Programm liest eine ganze Zahl ein und sagt, ob sie eine Primzahl ist.",
          'def ist_primzahl(n):\n    if n < 2:\n        return False\n    for t in range(2, n):\n        if n % t == 0:\n            return False\n    return True\n\nzahl = int(input("Zahl: "))\nif ist_primzahl(zahl):\n    print(f"{zahl}: Primzahl")\nelse:\n    print(f"{zahl}: keine Primzahl")\n',
          "Probier alle möglichen Teiler durch. Sobald einer passt, steht das Ergebnis fest.", ein=[["17"], ["15"], ["2"], ["1"]], req=[DEF, RUECKGABE],
          alt=['def prim(n):\n    return n > 1 and all(n % t != 0 for t in range(2, int(n ** 0.5) + 1))\n\nz = int(input())\nprint(f"{z}: Primzahl" if prim(z) else f"{z}: keine Primzahl")\n'],
          falsch=['n = int(input())\nif n % 2 == 1:\n    print(f"{n}: Primzahl")\nelse:\n    print(f"{n}: keine Primzahl")\n']),
        A("Durchschnitte", "Gib die Durchschnitte der Zahlenreihen 1, 2, 3, 4 und 10, 20, 60 aus. Die Berechnung erledigt ein eigener Baustein:",
          'def durchschnitt(zahlen):\n    return sum(zahlen) / len(zahlen)\n\nprint(durchschnitt([1, 2, 3, 4]))\nprint(durchschnitt([10, 20, 60]))\n', "Die Funktion bekommt eine ganze Liste und liefert eine Zahl zurück.",
          req=[DEF, RUECKGABE, OHNE("2.5", "30.0")]),
        A("Grüße", "Gib diese drei Grüße aus. Ohne Angabe wird mit Hallo gegrüßt:",
          'def gruss(name, wort="Hallo"):\n    return f"{wort} {name}!"\n\nprint(gruss("Anna"))\nprint(gruss("Ben", "Moin"))\nprint(gruss("Clara", wort="Servus"))\n',
          "Ein Parameter darf einen Standardwert haben.", req=[DEF, RUECKGABE], anzeige="Hallo Anna!\nMoin Ben!\nServus Clara!"),
        A("Minimum und Maximum", "Das Programm liest eine Zeile mit ganzen Zahlen ein. Ein eigener Baustein liefert kleinste und größte Zahl gleichzeitig zurück, und beide werden ausgegeben.",
          'def min_max(zahlen):\n    return min(zahlen), max(zahlen)\n\nzahlen = [int(t) for t in input("Zahlen: ").split()]\nklein, gross = min_max(zahlen)\nprint("Minimum:", klein)\nprint("Maximum:", gross)\n',
          "Eine Funktion kann auch zwei Werte auf einmal zurückgeben.", ein=[["4 9 2 7"], ["5"], ["-3 3"]], req=[DEF, RUECKGABE]),
        A("Note berechnen", "Das Programm liest eine Punktzahl (0 bis 100) ein und gibt die Note aus: ab 90 „sehr gut“, ab 75 „gut“, ab 60 „befriedigend“, ab 50 „ausreichend“, sonst „nicht bestanden“. Die Note ermittelt ein eigener Baustein.",
          'def note(punkte):\n    if punkte >= 90:\n        return "sehr gut"\n    if punkte >= 75:\n        return "gut"\n    if punkte >= 60:\n        return "befriedigend"\n    if punkte >= 50:\n        return "ausreichend"\n    return "nicht bestanden"\n\nprint("Note:", note(int(input("Punkte: "))))\n',
          "Nach einem return ist die Funktion zu Ende – das spart dir die elif-Ketten.", ein=[["93"], ["80"], ["61"], ["50"], ["10"]], req=[DEF, RUECKGABE],
          alt=['def note(p):\n    for grenze, text in [(90, "sehr gut"), (75, "gut"), (60, "befriedigend"), (50, "ausreichend")]:\n        if p >= grenze:\n            return text\n    return "nicht bestanden"\n\np = int(input())\nprint(f"Note: {note(p)}")\n']),
    ]))
GLOSSARY += [
    begriff("return", "Beendet eine Funktion und liefert einen Wert an den Aufrufer zurück.", "return x * 2"),
    begriff("None", "Der Wert „nichts“. Funktionen ohne return liefern None.", "None"),
    begriff("Standardwert", "Wert eines Parameters, der gilt, wenn beim Aufruf nichts angegeben wird.", "def f(x, n=2):"),
]

# ---------------------------------------------------------------- l17 Gültigkeitsbereich
LESSONS.append(lektion(
    "l17", "Gültigkeit von Variablen", 3,
    "Nicht jede Variable ist überall sichtbar. Wer versteht, wo eine Variable lebt, vermeidet die rätselhaftesten Fehler.",
    """
## Lokale Variablen
Variablen, die in einer Funktion entstehen (auch die Parameter), gibt es nur **in dieser Funktion**. Danach sind sie weg.
```
def rechne():
    ergebnis = 42      # lokal
rechne()
print(ergebnis)        # NameError!
```

## Globale Variablen
Variablen außerhalb aller Funktionen sind **global**. Funktionen dürfen sie **lesen**:
```
MWST = 0.19
def brutto(netto):
    return netto * (1 + MWST)
```
Werte, die sich nie ändern (Konstanten), schreibt man gern GROSS.

## Gleicher Name, andere Variable
Weist du in einer Funktion einer Variablen einen Wert zu, entsteht eine **neue, lokale** Variable – die globale bleibt unverändert:
```
x = 5
def f():
    x = 50             # neue lokale Variable
    print(x)           # 50
f()
print(x)               # 5
```

## Globale Variablen ändern
Mit `global x` am Anfang der Funktion darfst du die globale Variable ändern. Das funktioniert, macht Programme aber schnell unübersichtlich.

**Besser:** Werte als Parameter hineingeben und das Ergebnis mit `return` herausgeben:
```
def einzahlen(stand, betrag):
    return stand + betrag

konto = 100
konto = einzahlen(konto, 50)
```

## Funktionen rufen Funktionen auf
Eine Funktion darf andere Funktionen benutzen – und sogar sich selbst (das nennt man **Rekursion**).
""",
    'MWST = 0.19\n\ndef brutto(netto):\n    return round(netto * (1 + MWST), 2)\n\nx = 5\ndef f():\n    x = 50\n    print("innen:", x)\n\nf()\nprint("außen:", x)\nprint(brutto(10))\n\nzaehler = 0\ndef zaehlen():\n    global zaehler\n    zaehler += 1\n\nzaehlen()\nzaehlen()\nprint("Zähler:", zaehler)\n',
    "UnboundLocalError heißt meist: Du willst in einer Funktion eine globale Variable ändern, ohne global oder return zu benutzen.",
    [
        Q("x = 1; def f(): x = 2. Was ist x nach dem Aufruf f()?", ["1", "2", "None", "Fehler"], 0, "In f entsteht eine neue lokale Variable x. Die globale bleibt 1."),
        Q("Darf eine Funktion eine globale Variable lesen?", ["Nein, nie", "Ja", "Nur mit return", "Nur Zahlen"], 1, "Lesen geht immer. Nur zum Ändern braucht man global."),
        Q("Was ist meist besser als global?", ["Alles in eine Funktion", "Parameter und return", "Mehr Variablen", "Kommentare"], 1, "Werte hinein über Parameter, heraus über return – so bleibt klar, was eine Funktion verändert."),
    ],
    [
        A("Kontostand", "Ein Konto startet mit 100 Euro. Es werden 50 Euro eingezahlt, dann 30 Euro abgehoben und dann versucht, 200 Euro abzuheben. Ist nicht genug Geld da, wird nichts abgehoben. Gib nach jedem Schritt die passende Meldung aus:",
          'def einzahlen(stand, betrag):\n    return stand + betrag\n\ndef abheben(stand, betrag):\n    if betrag > stand:\n        print("Nicht genug Geld!")\n        return stand\n    return stand - betrag\n\nkonto = 100\nkonto = einzahlen(konto, 50)\nprint("Kontostand:", konto)\nkonto = abheben(konto, 30)\nprint("Kontostand:", konto)\nkonto = abheben(konto, 200)\nprint("Kontostand:", konto)\n',
          "Einzahlen und Abheben sind je ein eigener Baustein. Überleg, wie der neue Stand aus der Funktion wieder herauskommt.", req=[DEF, OHNE("150", "120")],
          alt=['konto = 100\ndef einzahlen(b):\n    global konto\n    konto += b\ndef abheben(b):\n    global konto\n    if b > konto:\n        print("Nicht genug Geld!")\n    else:\n        konto -= b\neinzahlen(50)\nprint("Kontostand:", konto)\nabheben(30)\nprint("Kontostand:", konto)\nabheben(200)\nprint("Kontostand:", konto)\n']),
        A("Besucherzähler", "Drei Besucher kommen nacheinander. Bei jedem Besuch wird die laufende Besuchernummer ausgegeben:",
          'besucher = 0\n\ndef besuch():\n    global besucher\n    besucher += 1\n    print(f"Willkommen, du bist Besucher Nr. {besucher}")\n\nbesuch()\nbesuch()\nbesuch()\n',
          "Der Zähler muss den Funktionsaufruf überleben. Wo muss er also wohnen?", req=[DEF, OHNE("Nr. 2", "Nr. 3")],
          alt=['def besuch(n):\n    print(f"Willkommen, du bist Besucher Nr. {n}")\n    return n + 1\nb = 1\nb = besuch(b)\nb = besuch(b)\nb = besuch(b)\n']),
        A("Innen und außen", "Außen hat x den Wert 5. Ein eigener Baustein setzt sein x auf 50 und gibt es aus. Gib x vorher und nachher aus – das äußere x bleibt unverändert:",
          'x = 5\n\ndef innen():\n    x = 50\n    print("Innen:", x)\n\nprint("Außen vorher:", x)\ninnen()\nprint("Außen nachher:", x)\n',
          "Eine Zuweisung in einer Funktion erzeugt eine eigene, lokale Variable.", req=[DEF], anzeige="Außen vorher: 5\nInnen: 50\nAußen nachher: 5"),
        A("Steuer-Konstante", "Der Steuersatz beträgt 19 Prozent und steht nur an einer einzigen Stelle im Programm. Gib für die Nettopreise 10, 25.5 und 99.99 jeweils Netto und Brutto mit zwei Nachkommastellen aus:",
          'MWST = 0.19\n\ndef brutto(netto):\n    return netto * (1 + MWST)\n\nfor netto in [10, 25.5, 99.99]:\n    print(f"Netto {netto:.2f}, brutto {brutto(netto):.2f}")\n',
          "Leg den Steuersatz einmal außerhalb ab – die Funktion darf ihn lesen.", req=[DEF, R(r"(?s)\A(?!.*19.*19)", "Der Steuersatz soll nur an einer einzigen Stelle stehen.")],
          ),
        A("Bonuspunkte", "Ein Spiel beginnt mit 0 Punkten. Nacheinander gibt es 5, 10, -3 und 8 Bonuspunkte. Gib nach jedem Bonus den neuen Stand aus. Ein eigener Baustein berechnet den neuen Stand und liefert ihn zurück:",
          'def neuer_stand(stand, bonus):\n    return stand + bonus\n\npunkte = 0\nfor bonus in [5, 10, -3, 8]:\n    punkte = neuer_stand(punkte, bonus)\n    print("Punkte:", punkte)\n',
          "Gib den alten Stand hinein und nimm den neuen wieder heraus.", req=[DEF, RUECKGABE, OHNE("20")]),
        A("Fakultät als Baustein", "Das Programm liest eine Zahl n ein und gibt n! aus (das Produkt aller Zahlen von 1 bis n, für 0 ist es 1). Die Berechnung steckt in einem eigenen Baustein.",
          'def fakultaet(n):\n    if n <= 1:\n        return 1\n    return n * fakultaet(n - 1)\n\nn = int(input("n: "))\nprint(f"{n}! = {fakultaet(n)}")\n',
          "Es geht mit einer Schleife – oder die Funktion ruft sich selbst mit einer kleineren Zahl auf.", ein=[["5"], ["0"], ["12"]], req=[DEF, RUECKGABE],
          alt=['def f(n):\n    e = 1\n    for i in range(2, n + 1):\n        e *= i\n    return e\nn = int(input())\nprint(f"{n}! = {f(n)}")\n']),
        A("Zinseszins", "Ein Betrag wird mit 5 Prozent pro Jahr verzinst, die Zinsen werden jedes Jahr mitverzinst. Das Programm liest Betrag und Anzahl der Jahre ein und gibt das Endkapital mit zwei Nachkommastellen aus.",
          'def endkapital(betrag, jahre, zins=5):\n    for _ in range(jahre):\n        betrag = betrag * (1 + zins / 100)\n    return betrag\n\nb = float(input("Betrag: "))\nj = int(input("Jahre: "))\nprint(f"Nach {j} Jahren: {endkapital(b, j):.2f} Euro")\n',
          "Jahr für Jahr wächst der Betrag um 5 Prozent – vom jeweils neuen Betrag aus.", ein=[["1000", "3"], ["500", "10"], ["100", "0"]], req=[DEF, RUECKGABE],
          alt=['b = float(input())\nj = int(input())\nfor i in range(j):\n    b = b * 1.05\nprint(f"Nach {j} Jahren: {b:.2f} Euro")\n'],
          falsch=['b = float(input())\nj = int(input())\nprint(f"Nach {j} Jahren: {b + b * 0.05 * j:.2f} Euro")\n']),
        A("Lange Wörter", "Das Programm liest ein Mindestmaß und danach einen Satz ein. Es gibt alle Wörter des Satzes aus, die mindestens so viele Zeichen haben, jedes in einer eigenen Zeile. Gibt es keines, kommt „Kein Wort ist lang genug.“",
          'def lange_woerter(satz, mindestens):\n    ergebnis = []\n    for w in satz.split():\n        if len(w) >= mindestens:\n            ergebnis.append(w)\n    return ergebnis\n\nn = int(input("Mindestens: "))\nwoerter = lange_woerter(input("Satz: "), n)\nif woerter:\n    for w in woerter:\n        print(w)\nelse:\n    print("Kein Wort ist lang genug.")\n',
          "Sammle in der Funktion eine Liste und gib sie zurück. Draußen entscheidest du, was ausgegeben wird.", ein=[["5", "Heute lernen wir Funktionen kennen"], ["10", "kurze Wörter hier"]], req=[DEF, RUECKGABE]),
    ]))
GLOSSARY += [
    begriff("lokale Variable", "Variable, die nur innerhalb einer Funktion existiert."),
    begriff("globale Variable", "Variable außerhalb aller Funktionen. Lesen darf jede Funktion sie, ändern nur mit global.", "global zaehler"),
    begriff("Rekursion", "Eine Funktion ruft sich selbst auf, mit einem kleineren Problem, bis ein einfacher Fall erreicht ist.", "return n * fakultaet(n - 1)"),
]

# ---------------------------------------------------------------- l18 Fehler abfangen
LESSONS.append(lektion(
    "l18", "Fehler abfangen mit try & except", 3,
    "Menschen tippen Unsinn ein. Statt abzustürzen, kann dein Programm Fehler auffangen und freundlich reagieren.",
    """
## Das Problem
`int("abc")` erzeugt einen `ValueError`, `10 / 0` einen `ZeroDivisionError`. Ohne Vorsorge bricht das Programm ab.

## try und except
```
try:
    zahl = int(input("Zahl: "))
    print("Doppelt:", zahl * 2)
except ValueError:
    print("Das war keine Zahl.")
```
- Python versucht den `try`-Block.
- Geht dabei etwas schief, springt es sofort in den passenden `except`-Block.
- Geht alles gut, wird `except` übersprungen.

## Verschiedene Fehler
```
try:
    a = int(input())
    b = int(input())
    print(a / b)
except ValueError:
    print("Bitte nur Zahlen.")
except ZeroDivisionError:
    print("Durch 0 geht nicht.")
```

## Häufige Fehlerarten
- `ValueError` – falscher Wert, z. B. `int("x")`
- `ZeroDivisionError` – Teilen durch 0
- `IndexError` – Position in Liste/Text gibt es nicht
- `KeyError` – Schlüssel im Dictionary fehlt
- `TypeError` – Typen passen nicht zusammen
- `FileNotFoundError` – Datei gibt es nicht

## else und finally
- `else:` läuft nur, wenn **kein** Fehler auftrat.
- `finally:` läuft **immer** – gut zum Aufräumen.

## Nachfragen, bis es passt
```
while True:
    try:
        alter = int(input("Alter: "))
        break
    except ValueError:
        print("Bitte eine ganze Zahl.")
```

## Selbst einen Fehler auslösen
`raise ValueError("Alter muss positiv sein")` – sinnvoll in eigenen Funktionen.

Tipp: Fang nur die Fehler ab, die du erwartest. Ein nacktes `except:` versteckt auch echte Programmierfehler.
""",
    'for text in ["42", "abc"]:\n    try:\n        zahl = int(text)\n        print("Doppelt:", zahl * 2)\n    except ValueError:\n        print(text, "ist keine Zahl.")\n\ntry:\n    print(10 / 0)\nexcept ZeroDivisionError:\n    print("Durch 0 kann man nicht teilen.")\nfinally:\n    print("Fertig.")\n',
    "Die letzte Zeile einer Fehlermeldung nennt den Fehlertyp – genau den schreibst du hinter except.",
    [
        Q("Welcher Fehler entsteht bei int(\"zwölf\")?", ["TypeError", "ValueError", "KeyError", "Gar keiner"], 1, "Der Text hat die falsche Form für eine Zahl: ValueError."),
        Q("Wann läuft der except-Block?", ["Immer", "Nur wenn im try-Block ein passender Fehler auftritt", "Nie", "Vor dem try-Block"], 1, "except läuft nur, wenn im try-Block ein Fehler dieser Art auftritt."),
        Q("Wann läuft finally?", ["Nur bei Fehlern", "Nur ohne Fehler", "Immer", "Nie"], 2, "finally läuft in jedem Fall."),
    ],
    [
        A("Sichere Zahl", "Das Programm liest eine ganze Zahl ein und gibt ihr Doppeltes aus. Ist die Eingabe keine ganze Zahl, kommt „Das ist keine ganze Zahl.“ statt eines Absturzes.",
          'try:\n    zahl = int(input("Zahl: "))\n    print("Doppelt:", zahl * 2)\nexcept ValueError:\n    print("Das ist keine ganze Zahl.")\n',
          "Probier die Umwandlung – und sag vorher, was passieren soll, wenn sie schiefgeht.", ein=[["42"], ["abc"], ["-7"]], req=[TRY],
          alt=['t = input()\nif t.lstrip("-").isdigit():\n    print("Doppelt:", int(t) * 2)\nelse:\n    print("Das ist keine ganze Zahl.")\n']),
        A("Sichere Division", "Das Programm liest zwei Zahlen ein und gibt den Quotienten aus. Beim Teilen durch 0 kommt „Durch 0 kann man nicht teilen.“, bei Buchstaben „Bitte nur Zahlen eingeben.“",
          'try:\n    a = float(input("Zahl: "))\n    b = float(input("Teiler: "))\n    print("Ergebnis:", a / b)\nexcept ZeroDivisionError:\n    print("Durch 0 kann man nicht teilen.")\nexcept ValueError:\n    print("Bitte nur Zahlen eingeben.")\n',
          "Zwei verschiedene Dinge können schiefgehen, und für jedes gibt es eine eigene Antwort.", ein=[["5", "2"], ["5", "0"], ["9", "y"]], req=[TRY]),
        A("Nachfragen", "Das Programm fragt so lange nach einer ganzen Zahl, bis wirklich eine kommt. Jede ungültige Eingabe wird mit „Ungültig, nochmal!“ beantwortet. Am Ende bedankt es sich und nennt die Zahl.",
          'while True:\n    try:\n        zahl = int(input("Zahl: "))\n        break\n    except ValueError:\n        print("Ungültig, nochmal!")\nprint(f"Danke, du hast {zahl} eingegeben.")\n',
          "Eine Schleife, die erst endet, wenn die Umwandlung geklappt hat.", ein=[["x", "", "7"], ["12"], ["drei", "3"]], req=[TRY]),
        A("Platz in der Schlange", "In der Schlange stehen Anna, Ben und Clara. Das Programm liest eine Platznummer ein (1 ist der erste Platz) und nennt die Person. Gibt es den Platz nicht, kommt „Diesen Platz gibt es nicht.“, bei Buchstaben „Bitte eine Zahl eingeben.“",
          'schlange = ["Anna", "Ben", "Clara"]\ntry:\n    platz = int(input("Platz: "))\n    if platz < 1:\n        raise IndexError\n    print(schlange[platz - 1])\nexcept IndexError:\n    print("Diesen Platz gibt es nicht.")\nexcept ValueError:\n    print("Bitte eine Zahl eingeben.")\n',
          "Vorsicht bei der 0: Ein negativer Index ist in Python erlaubt und liefert jemanden von hinten.", ein=[["1"], ["3"], ["4"], ["0"], ["x"]], req=[TRY],
          falsch=['s = ["Anna", "Ben", "Clara"]\ntry:\n    print(s[int(input()) - 1])\nexcept IndexError:\n    print("Diesen Platz gibt es nicht.")\nexcept ValueError:\n    print("Bitte eine Zahl eingeben.")\n']),
        A("Alter prüfen", "Das Programm liest ein Alter ein. Ist es eine ganze Zahl von 0 bis 130, kommt „Alter gespeichert: …“, sonst „Ungültiges Alter.“",
          'try:\n    alter = int(input("Alter: "))\n    if not 0 <= alter <= 130:\n        raise ValueError\n    print("Alter gespeichert:", alter)\nexcept ValueError:\n    print("Ungültiges Alter.")\n',
          "Eine falsche Zahl ist genauso ungültig wie Buchstaben. Beide Fälle können dieselbe Meldung bekommen.", ein=[["31"], ["-2"], ["0"]], req=[TRY]),
        A("Nur die Zahlen zählen", "Das Programm liest eine Zeile ein, in der Wörter und ganze Zahlen gemischt sind (durch Leerzeichen getrennt). Es addiert alle Zahlen und zählt, wie viele Teile ignoriert wurden.",
          'summe = 0\nignoriert = 0\nfor teil in input("Zeile: ").split():\n    try:\n        summe += int(teil)\n    except ValueError:\n        ignoriert += 1\nprint("Summe:", summe)\nprint("Ignoriert:", ignoriert)\n',
          "Versuch jeden Teil einzeln umzuwandeln. Was nicht klappt, wird nur gezählt.", ein=[["3 x 5 7 a 2"], ["hallo welt"], ["10 -3"]], req=[TRY]),
        A("Lexikon-Suche", "Das Programm kennt die Begriffe Python (eine Programmiersprache), Variable (ein Name für einen Wert) und Schleife (wiederholt Code). Es liest einen Begriff ein und gibt die Erklärung aus. Unbekannte Begriffe beantwortet es mit „Unbekannter Begriff: …“.",
          'lexikon = {"Python": "eine Programmiersprache", "Variable": "ein Name für einen Wert", "Schleife": "wiederholt Code"}\nbegriff = input("Begriff: ")\ntry:\n    print(f"{begriff}: {lexikon[begriff]}")\nexcept KeyError:\n    print("Unbekannter Begriff:", begriff)\n',
          "Fehlt ein Schlüssel, gibt es einen bestimmten Fehler. Den kannst du auffangen.", ein=[["Python"], ["Schleife"], ["Kaffee"]],
          alt=['lex = {"Python": "eine Programmiersprache", "Variable": "ein Name für einen Wert", "Schleife": "wiederholt Code"}\nb = input()\nif b in lex:\n    print(f"{b}: {lex[b]}")\nelse:\n    print("Unbekannter Begriff:", b)\n']),
        A("Durchschnitt mit Sicherheitsnetz", "Das Programm liest eine Zeile mit ganzen Zahlen ein und gibt den Durchschnitt aus. Ist die Zeile leer, kommt „Keine Zahlen eingegeben.“",
          'zahlen = [int(t) for t in input("Zahlen: ").split()]\ntry:\n    print("Durchschnitt:", sum(zahlen) / len(zahlen))\nexcept ZeroDivisionError:\n    print("Keine Zahlen eingegeben.")\n',
          "Bei einer leeren Liste teilt man durch 0.", ein=[["2 4 6"], [""], ["1 2"]],
          alt=['z = [int(t) for t in input().split()]\nif z:\n    print("Durchschnitt:", sum(z) / len(z))\nelse:\n    print("Keine Zahlen eingegeben.")\n']),
    ]))
GLOSSARY += [
    begriff("try / except", "Versucht Code auszuführen und fängt bestimmte Fehler auf, statt abzustürzen.", "except ValueError:"),
    begriff("Exception", "Ein Fehler zur Laufzeit, z. B. ValueError oder ZeroDivisionError. Man kann ihn mit try/except abfangen."),
    begriff("raise", "Löst selbst einen Fehler aus.", 'raise ValueError("ungültig")'),
]

# ---------------------------------------------------------------- l19 Module
LESSONS.append(lektion(
    "l19", "Module: math & random", 3,
    "Python bringt eine riesige Werkzeugkiste mit. Mit import holst du dir fertige Module – zum Beispiel für Mathematik oder Zufall.",
    """
## Ein Modul importieren
```
import math
print(math.sqrt(16))     # 4.0 – Wurzel
print(math.pi)           # 3.141592653589793
```
Nach `import math` erreichst du alles im Modul über `math.` und den Namen.

Oder gezielt einzelne Teile:
```
from math import sqrt, pi
print(sqrt(2))
```

## Nützliches aus math
- `math.sqrt(x)` – Wurzel
- `math.pi` – die Kreiszahl
- `math.ceil(x)` – aufrunden: `math.ceil(2.1)` ist 3
- `math.floor(x)` – abrunden
- `math.gcd(a, b)` – größter gemeinsamer Teiler
- `math.factorial(n)` – Fakultät

## Zufall mit random
```
import random
print(random.randint(1, 6))          # 1 bis 6, beide Grenzen inklusive
print(random.choice(["Kopf", "Zahl"]))
liste = [1, 2, 3, 4]
random.shuffle(liste)                # mischt die Liste selbst
```

## Zufall, der sich wiederholt
Computer-Zufall wird aus einem **Startwert** berechnet. Mit `random.seed(42)` legst du ihn fest – dann kommen bei jedem Lauf **dieselben** „Zufallszahlen“. Das ist praktisch zum Testen. Deshalb nennen die Aufgaben in PythonLab immer einen Startwert, damit sich deine Ausgabe prüfen lässt.

```
import random
random.seed(42)
print(random.randint(1, 6))   # bei jedem Lauf dieselbe Zahl
```
""",
    'import math\nimport random\n\nprint(math.sqrt(16), round(math.pi, 4))\nprint(math.ceil(2.1), math.floor(2.9))\n\nrandom.seed(42)\nfor i in range(5):\n    print(random.randint(1, 6), end=" ")\nprint()\nprint(random.choice(["Kopf", "Zahl"]))\n',
    "Entferne die Zeile mit seed im Beispiel und führ es mehrmals aus – jetzt kommen wirklich jedes Mal andere Zahlen.",
    [
        Q("Was liefert math.ceil(4.2)?", ["4", "5", "4.2", "4.0"], 1, "ceil rundet immer auf: 5."),
        Q("Welche Zahlen kann random.randint(1, 3) liefern?", ["1 und 2", "1, 2 und 3", "0, 1, 2", "nur 3"], 1, "Bei randint gehören beide Grenzen dazu."),
        Q("Wozu dient random.seed(7)?", ["Es macht den Zufall schneller", "Es legt den Startwert fest, damit die Zahlen reproduzierbar sind", "Es würfelt eine 7", "Es löscht den Zufall"], 1, "Mit festem Startwert kommen bei jedem Lauf dieselben Zufallszahlen."),
    ],
    [
        A("Wurzel ziehen", "Das Programm liest eine Zahl ein und gibt ihre Wurzel mit drei Nachkommastellen aus.",
          'import math\nzahl = float(input("Zahl: "))\nprint(f"Die Wurzel aus {zahl:g} ist {math.sqrt(zahl):.3f}.")\n', "Für die Wurzel gibt es fertige Hilfe in einem Modul.",
          ein=[["2"], ["16"], ["0.5"]], req=[IMPORT], alt=['z = float(input())\nprint(f"Die Wurzel aus {z:g} ist {z ** 0.5:.3f}.")\n']),
        A("Kreis genau", "Das Programm liest einen Radius ein und gibt Umfang und Fläche des Kreises mit zwei Nachkommastellen aus. Pi soll dabei so genau sein, wie Python es kennt.",
          'import math\nr = float(input("Radius: "))\nprint(f"Umfang: {2 * math.pi * r:.2f}")\nprint(f"Fläche: {math.pi * r ** 2:.2f}")\n', "Python kennt Pi viel genauer als 3.14 – im passenden Modul.",
          ein=[["5"], ["1"], ["10"]], req=[IMPORT], falsch=['r = float(input())\nprint(f"Umfang: {2 * 3.14 * r:.2f}")\nprint(f"Fläche: {3.14 * r ** 2:.2f}")\n']),
        A("Busse bestellen", "Ein Bus hat 40 Plätze. Das Programm liest ein, wie viele Personen mitfahren, und gibt aus, wie viele Busse gebraucht werden.",
          'import math\npersonen = int(input("Personen: "))\nprint("Busse:", math.ceil(personen / 40))\n', "Auch wenn nur eine Person übrig bleibt, braucht sie einen ganzen Bus.",
          ein=[["81"], ["80"], ["1"], ["0"]], alt=['p = int(input())\nprint("Busse:", (p + 39) // 40)\n'], falsch=['p = int(input())\nprint("Busse:", round(p / 40))\n']),
        A("Hypotenuse", "Das Programm liest die beiden kurzen Seiten eines rechtwinkligen Dreiecks ein und gibt die lange Seite mit zwei Nachkommastellen aus (Satz des Pythagoras).",
          'import math\na = float(input("a: "))\nb = float(input("b: "))\nprint(f"c = {math.sqrt(a * a + b * b):.2f}")\n', "c ist die Wurzel aus a² + b².",
          ein=[["3", "4"], ["1", "1"], ["5", "12"]], alt=['import math\na = float(input())\nb = float(input())\nprint(f"c = {math.hypot(a, b):.2f}")\n']),
        A("Fünfmal würfeln", "Der Zufallsgenerator startet mit dem Startwert 42. Danach würfelt das Programm fünfmal mit einem normalen Würfel (1 bis 6) und gibt jeden Wurf in einer eigenen Zeile aus.",
          'import random\nrandom.seed(42)\nfor i in range(5):\n    print(random.randint(1, 6))\n', "Erst den Startwert festlegen, dann fünf Zufallszahlen von 1 bis 6.",
          anzeige=None, req=[IMPORT], alt=['import random\nrandom.seed(42)\nfor _ in range(5):\n    print(random.randrange(1, 7))\n', 'from random import seed, choice\nseed(42)\nfor _ in range(5):\n    print(choice([1, 2, 3, 4, 5, 6]))\n'],
          falsch=['import random\nrandom.seed(41)\nfor _ in range(5):\n    print(random.randint(1, 6))\n']),
        A("Losziehung", "Anna, Ben, Clara, Dana und Emil nehmen an einer Verlosung teil. Der Zufallsgenerator startet mit dem Startwert 7, dann wird ein Name zufällig gezogen und als Gewinner ausgegeben.",
          'import random\nrandom.seed(7)\nnamen = ["Anna", "Ben", "Clara", "Dana", "Emil"]\nprint("Gewonnen hat:", random.choice(namen))\n', "Ein zufälliges Element aus einer Liste zu ziehen ist eine eingebaute Funktion von random.",
          anzeige=None, req=[IMPORT], alt=['import random\nrandom.seed(7)\nn = ["Anna", "Ben", "Clara", "Dana", "Emil"]\nprint("Gewonnen hat:", n[random.randint(0, 4)])\n']),
        A("Würfelstatistik", "Der Zufallsgenerator startet mit dem Startwert 1. Dann wird 600-mal gewürfelt (1 bis 6). Gib aus, wie oft jede Augenzahl gefallen ist.",
          'import random\nrandom.seed(1)\nanzahl = [0] * 7\nfor _ in range(600):\n    anzahl[random.randint(1, 6)] += 1\nfor augen in range(1, 7):\n    print(f"{augen}: {anzahl[augen]}")\n',
          "Für jede Augenzahl ein Zähler. Bei jedem Wurf wird der passende erhöht.", anzeige="1: …\n2: …\n…\n6: …", req=[IMPORT],
          alt=['import random\nrandom.seed(1)\nwuerfe = [random.randint(1, 6) for _ in range(600)]\nfor a in range(1, 7):\n    print(f"{a}: {wuerfe.count(a)}")\n']),
        A("Kopf oder Zahl", "Der Zufallsgenerator startet mit dem Startwert 3. Dann wird zehnmal eine Münze geworfen (Kopf oder Zahl). Gib alle Würfe in einer Zeile aus (durch Leerzeichen getrennt) und danach, wie oft Kopf kam.",
          'import random\nrandom.seed(3)\nwuerfe = []\nfor _ in range(10):\n    wuerfe.append(random.choice(["Kopf", "Zahl"]))\nprint(" ".join(wuerfe))\nprint("Kopf:", wuerfe.count("Kopf"))\n',
          "Jeder Wurf ist eine zufällige Wahl aus zwei Möglichkeiten. Sammle sie, dann kannst du zählen.", anzeige=None, req=[IMPORT]),
    ]))
GLOSSARY += [
    begriff("Modul", "Eine Datei mit fertigen Funktionen, die man mit import einbindet, z. B. math oder random.", "import math"),
    begriff("import", "Bindet ein Modul ein. from modul import name holt einzelne Teile.", "from math import sqrt"),
    begriff("random.seed", "Legt den Startwert des Zufallsgenerators fest. Gleicher Startwert = gleiche Zufallszahlen.", "random.seed(42)"),
]

# ---------------------------------------------------------------- l20 List Comprehensions
LESSONS.append(lektion(
    "l20", "List Comprehensions", 3,
    "Eine der elegantesten Ideen in Python: neue Listen in einer einzigen, gut lesbaren Zeile bauen.",
    """
## Der lange Weg
```
quadrate = []
for x in range(1, 6):
    quadrate.append(x * x)
```

## Der kurze Weg
```
quadrate = [x * x for x in range(1, 6)]   # [1, 4, 9, 16, 25]
```
Lies es so: „Nimm **x mal x** für jedes **x** in **range(1, 6)**.“

## Mit Bedingung
```
gerade = [x for x in range(1, 11) if x % 2 == 0]   # [2, 4, 6, 8, 10]
```
Nur Elemente, für die die Bedingung wahr ist, kommen hinein.

## Mit Texten
```
namen = ["anna", "ben"]
gross = [n.title() for n in namen]               # ['Anna', 'Ben']
laengen = [len(w) for w in "Ich mag Python".split()]   # [3, 3, 6]
```

## Eingaben umwandeln
Sehr praktisch:
```
zahlen = [int(t) for t in input().split()]
```

## Auch für Dictionaries und Mengen
```
laengen = {w: len(w) for w in ["Haus", "Baum"]}  # {'Haus': 4, 'Baum': 4}
buchstaben = {b for b in "banane"}               # Menge
```

## Wann nicht?
Wird die Zeile zu lang oder kompliziert, ist eine normale Schleife besser lesbar. Lesbarkeit geht vor Kürze.
""",
    'quadrate = [x * x for x in range(1, 6)]\nprint(quadrate)\ngerade = [x for x in range(1, 11) if x % 2 == 0]\nprint(gerade)\nprint([len(w) for w in "Ich mag Python".split()])\nprint({w: len(w) for w in ["Haus", "Baum", "Garten"]})\n',
    "Eine Comprehension ist nur eine Kurzform. Alles, was sie kann, geht auch mit einer normalen Schleife.",
    [
        Q("Was ergibt [x + 1 for x in [1, 2, 3]]?", ["[1, 2, 3]", "[2, 3, 4]", "[1, 2, 3, 1]", "6"], 1, "Jedes Element wird um 1 erhöht."),
        Q("Was ergibt [x for x in range(6) if x > 3]?", ["[4, 5]", "[3, 4, 5]", "[0, 1, 2, 3]", "[4, 5, 6]"], 0, "range(6) ist 0 bis 5, davon sind nur 4 und 5 größer als 3."),
        Q("Welche Klammern braucht eine List Comprehension?", ["Runde", "Eckige", "Geschweifte", "Spitze"], 1, "Eine Liste entsteht in eckigen Klammern."),
    ],
    [
        A("Quadratzahlen", "Gib die Quadratzahlen von 1 bis 10 als Liste aus:",
          'print([x * x for x in range(1, 11)])\n', "Für jede Zahl von 1 bis 10 kommt ihr Quadrat in die neue Liste.", req=[COMPREHENSION],
          alt=['q = []\nfor x in range(1, 11):\n    q.append(x ** 2)\nprint(q)\n']),
        A("Nur die geraden", "Aus den Zahlen 3, 8, 12, 5, 7, 20 und 1 sollen nur die geraden übrig bleiben. Gib sie als Liste aus:",
          'zahlen = [3, 8, 12, 5, 7, 20, 1]\nprint([z for z in zahlen if z % 2 == 0])\n', "Die neue Liste nimmt nur Zahlen auf, die eine Bedingung erfüllen.", req=[COMPREHENSION]),
        A("Wortlängen", "Das Programm liest einen Satz ein und gibt die Längen aller Wörter als Liste aus.",
          'print([len(w) for w in input("Satz: ").split()])\n', "Erst in Wörter zerlegen, dann für jedes Wort seine Länge.", ein=[["Ich lerne gerne Python"], ["Hallo"]], req=[COMPREHENSION]),
        A("Namen groß", "Die Namen anna, ben und clara sollen mit großem Anfangsbuchstaben in einer neuen Liste stehen. Gib sie aus:",
          'namen = ["anna", "ben", "clara"]\nprint([n.capitalize() for n in namen])\n', "Jeder Name wird umgeformt und kommt in die neue Liste.", req=[COMPREHENSION],
          alt=['n = ["anna", "ben", "clara"]\nprint([x.title() for x in n])\n']),
        A("Fahrenheit-Tabelle", "Die Temperaturen 0, 10, 25 und 37 Grad Celsius sollen in Fahrenheit umgerechnet werden (mal 1.8 plus 32). Gib die neue Liste aus:",
          'celsius = [0, 10, 25, 37]\nprint([c * 1.8 + 32 for c in celsius])\n', "Die Formel wird auf jede Temperatur angewendet.", req=[COMPREHENSION]),
        A("Große verdoppeln", "Das Programm liest eine Zeile mit ganzen Zahlen ein. Alle Zahlen über 10 sollen verdoppelt in einer neuen Liste landen, die anderen fallen weg.",
          'zahlen = [int(t) for t in input("Zahlen: ").split()]\nprint([z * 2 for z in zahlen if z > 10])\n', "Umformen und aussieben geht in einem Schritt.",
          ein=[["5 11 20 3 15"], ["1 2 3"]], req=[COMPREHENSION]),
        A("Anfangsbuchstaben", "Das Programm liest einen Satz ein und gibt die Anfangsbuchstaben aller Wörter als ein Wort in Großbuchstaben aus.",
          'woerter = input("Satz: ").split()\nprint("".join([w[0] for w in woerter]).upper())\n', "Sammle die ersten Zeichen und kleb sie zusammen.",
          ein=[["hallo schöne welt"], ["portable network graphics"]], req=[COMPREHENSION],
          alt=['print("".join(w[0].upper() for w in input().split()))\n']),
        A("Wörter und Längen", "Das Programm liest mehrere Wörter ein und gibt ein Dictionary aus, das jedem Wort seine Länge zuordnet.",
          'print({w: len(w) for w in input("Wörter: ").split()})\n', "Die Kurzschreibweise gibt es auch für Dictionaries – mit Schlüssel und Wert.",
          ein=[["Haus Baum Garten"], ["a bb"]], req=[R(r"\{[^}\n]*\bfor\b", "Bau das Dictionary in einer einzigen Zeile.")],
          alt=['d = {}\nfor w in input().split():\n    d[w] = len(w)\nprint(d)\n']),
    ]))
GLOSSARY += [
    begriff("List Comprehension", "Kurzform, um eine neue Liste zu bauen: [ausdruck for x in folge if bedingung].", "[x * x for x in range(5)]"),
]

# ---------------------------------------------------------------- l21 Dateien
LESSONS.append(lektion(
    "l21", "Dateien lesen & schreiben", 3,
    "Bisher vergisst dein Programm alles, sobald es endet. Mit Dateien kann es Daten speichern und beim nächsten Mal wieder laden.",
    r"""
## Schreiben
```
with open("notizen.txt", "w", encoding="utf-8") as datei:
    datei.write("Erste Zeile\n")
    datei.write("Zweite Zeile\n")
```
- `open(name, modus)` öffnet eine Datei.
- `"w"` (write) schreibt neu – eine vorhandene Datei wird **überschrieben**.
- `"a"` (append) hängt hinten an.
- `"r"` (read) liest – das ist der Standard.
- `write` schreibt Text, aber **ohne** Zeilenumbruch. Den musst du selbst anhängen: `\n`.
- `encoding="utf-8"` sorgt dafür, dass Umlaute richtig gespeichert werden.

## with
`with ... as datei:` schließt die Datei automatisch, wenn der eingerückte Block endet. So geht nichts verloren.

## Lesen
```
with open("notizen.txt", encoding="utf-8") as datei:
    inhalt = datei.read()          # alles als ein Text
```
Zeile für Zeile:
```
with open("notizen.txt", encoding="utf-8") as datei:
    for zeile in datei:
        print(zeile.strip())       # strip entfernt den Zeilenumbruch
```
Oder alle Zeilen als Liste: `datei.readlines()`.

## Wo landen die Dateien?
PythonLab speichert sie in seinem eigenen Arbeitsordner (unter `%LocalAppData%\PythonLab\programme`). Deine Dateien stören dort niemanden.

## Datei fehlt?
Öffnest du eine Datei zum Lesen, die es nicht gibt, kommt ein `FileNotFoundError` – den kannst du mit try/except abfangen.

## CSV
Viele Daten liegen zeilenweise vor, die Spalten durch `;` getrennt: `Anna;2`. Mit `zeile.strip().split(";")` zerlegst du so eine Zeile.
""",
    'with open("notizen.txt", "w", encoding="utf-8") as datei:\n    datei.write("Erste Zeile\\n")\n    datei.write("Zweite Zeile\\n")\n\nwith open("notizen.txt", "a", encoding="utf-8") as datei:\n    datei.write("Angehängt\\n")\n\nwith open("notizen.txt", encoding="utf-8") as datei:\n    for nr, zeile in enumerate(datei, 1):\n        print(nr, zeile.strip())\n',
    "Siehst du nach jeder Zeile eine Leerzeile? Dann steckt der Zeilenumbruch noch in der Zeile aus der Datei – strip() hilft.",
    [
        Q('Was macht der Modus "w"?', ["Liest die Datei", "Hängt an", "Schreibt neu und überschreibt vorhandenen Inhalt", "Löscht die Datei"], 2, '"w" schreibt die Datei neu. Was vorher drin war, ist weg.'),
        Q("Warum benutzt man with open(...)?", ["Es ist schneller", "Die Datei wird automatisch geschlossen", "Sonst geht write nicht", "Für Umlaute"], 1, "with schließt die Datei am Ende des Blocks von selbst."),
        Q('Was fehlt bei datei.write("Hallo"), wenn danach eine neue Zeile beginnen soll?', ["Nichts", "Ein Zeilenumbruch am Ende", "Ein print", "Ein Komma"], 1, "write hängt keinen Zeilenumbruch an – den schreibst du selbst dazu."),
    ],
    [
        A("Tagebuch", "Das Programm speichert die drei Zeilen „Montag: Python angefangen“, „Dienstag: Schleifen geübt“ und „Mittwoch: Funktionen gebaut“ in der Datei tagebuch.txt. Danach liest es die Datei wieder und gibt ihren Inhalt aus.",
          'with open("tagebuch.txt", "w", encoding="utf-8") as d:\n    d.write("Montag: Python angefangen\\n")\n    d.write("Dienstag: Schleifen geübt\\n")\n    d.write("Mittwoch: Funktionen gebaut\\n")\n\nwith open("tagebuch.txt", encoding="utf-8") as d:\n    print(d.read())\n',
          "Erst schreiben, Datei schließen, dann zum Lesen neu öffnen.", req=[DATEI], anzeige=None),
        A("Zeilen zählen", "Das Programm schreibt die Namen Anna, Ben, Clara, Dana und Emil zeilenweise in die Datei namen.txt. Dann liest es die Datei und gibt aus, wie viele Zeilen sie hat:",
          'with open("namen.txt", "w", encoding="utf-8") as d:\n    for n in ["Anna", "Ben", "Clara", "Dana", "Emil"]:\n        d.write(n + "\\n")\n\nwith open("namen.txt", encoding="utf-8") as d:\n    zeilen = d.readlines()\nprint(f"Die Datei hat {len(zeilen)} Zeilen.")\n',
          "Beim Lesen bekommst du die Zeilen auch als Liste.", req=[DATEI]),
        A("Anhängen", "Das Programm schreibt „Eintrag 1“ neu in die Datei log.txt. Danach hängt es „Eintrag 2“ und „Eintrag 3“ an, ohne den ersten zu verlieren. Zum Schluss gibt es den Inhalt aus:",
          'with open("log.txt", "w", encoding="utf-8") as d:\n    d.write("Eintrag 1\\n")\nwith open("log.txt", "a", encoding="utf-8") as d:\n    d.write("Eintrag 2\\n")\n    d.write("Eintrag 3\\n")\nwith open("log.txt", encoding="utf-8") as d:\n    for zeile in d:\n        print(zeile.strip())\n',
          "Zum Neuschreiben und zum Anhängen gibt es unterschiedliche Modi.", req=[DATEI, R(r"[\"']a[\"']", "Häng die weiteren Einträge an die vorhandene Datei an, statt sie neu zu schreiben.")]),
        A("Einkaufsliste speichern", "Das Programm liest drei Artikel ein und speichert sie zeilenweise in einkauf.txt. Danach liest es die Datei und gibt die Artikel nummeriert aus.",
          'with open("einkauf.txt", "w", encoding="utf-8") as d:\n    for _ in range(3):\n        d.write(input("Artikel: ") + "\\n")\n\nwith open("einkauf.txt", encoding="utf-8") as d:\n    for nr, zeile in enumerate(d, 1):\n        print(f"{nr}. {zeile.strip()}")\n',
          "Beim Lesen hängt an jeder Zeile noch der Zeilenumbruch.", ein=[["Milch", "Brot", "Äpfel"], ["Tee", "Honig", "Zitronen"]], req=[DATEI]),
        A("Zahlen aus der Datei", "Das Programm schreibt die Zahlen von 1 bis 10 zeilenweise in zahlen.txt. Danach liest es sie wieder ein und gibt ihre Summe aus:",
          'with open("zahlen.txt", "w", encoding="utf-8") as d:\n    for i in range(1, 11):\n        d.write(f"{i}\\n")\n\nsumme = 0\nwith open("zahlen.txt", encoding="utf-8") as d:\n    for zeile in d:\n        summe += int(zeile)\nprint("Summe:", summe)\n',
          "Aus der Datei kommt Text. Zum Rechnen muss er erst Zahl werden.", req=[DATEI, OHNE("55")]),
        A("Längste Zeile", "Das Programm schreibt die Sätze „Python ist toll“, „Ich übe jeden Tag ein bisschen“ und „Bald kann ich alles“ in saetze.txt. Dann liest es die Datei und gibt die längste Zeile und ihre Länge aus:",
          'with open("saetze.txt", "w", encoding="utf-8") as d:\n    d.write("Python ist toll\\nIch übe jeden Tag ein bisschen\\nBald kann ich alles\\n")\n\nwith open("saetze.txt", encoding="utf-8") as d:\n    zeilen = [z.strip() for z in d]\nlaengste = max(zeilen, key=len)\nprint("Längste Zeile:", laengste)\nprint("Länge:", len(laengste))\n',
          "Vergleiche die Zeilen nach ihrer Länge – ohne den Zeilenumbruch.", req=[DATEI, OHNE("31")]),
        A("In der Datei suchen", "Das Programm schreibt die Zeilen „Äpfel 3“, „Birnen 5“, „Apfelsaft 2“ und „Kiwis 7“ in vorrat.txt. Dann liest es einen Suchbegriff ein und gibt alle Zeilen aus, die ihn enthalten. Gibt es keine, kommt „Nichts gefunden.“",
          'with open("vorrat.txt", "w", encoding="utf-8") as d:\n    d.write("Äpfel 3\\nBirnen 5\\nApfelsaft 2\\nKiwis 7\\n")\n\nsuche = input("Suche: ")\ntreffer = 0\nwith open("vorrat.txt", encoding="utf-8") as d:\n    for zeile in d:\n        if suche in zeile:\n            print(zeile.strip())\n            treffer += 1\nif treffer == 0:\n    print("Nichts gefunden.")\n',
          "Geh die Zeilen durch und prüf bei jeder, ob der Begriff darin vorkommt.", ein=[["Apfel"], ["i"], ["Mango"]], req=[DATEI]),
        A("Notenliste", "Das Programm schreibt die Zeilen „Anna;2“, „Ben;1“ und „Clara;3“ in noten.csv. Danach liest es die Datei, gibt für jede Person einen Satz mit ihrer Note aus und zum Schluss den Durchschnitt:",
          'with open("noten.csv", "w", encoding="utf-8") as d:\n    d.write("Anna;2\\nBen;1\\nClara;3\\n")\n\nnoten = []\nwith open("noten.csv", encoding="utf-8") as d:\n    for zeile in d:\n        name, note = zeile.strip().split(";")\n        print(f"{name} hat die Note {note}.")\n        noten.append(int(note))\nprint("Durchschnitt:", sum(noten) / len(noten))\n',
          "Jede Zeile besteht aus zwei Teilen, getrennt durch ein Semikolon.", req=[DATEI, OHNE("2.0")]),
    ]))
GLOSSARY += [
    begriff("open", "Öffnet eine Datei. Modus \"r\" lesen, \"w\" neu schreiben, \"a\" anhängen.", 'open("datei.txt", "w", encoding="utf-8")'),
    begriff("with", "Sorgt dafür, dass eine Datei am Ende des Blocks automatisch geschlossen wird.", 'with open("x.txt") as d:'),
    begriff("CSV", "Textdatei mit Daten in Zeilen und Spalten, die Spalten durch ; oder , getrennt.", "Anna;2"),
]


# ---------------------------------------------------------------- weitere Lösungswege (Prüfung muss sie akzeptieren)
_WEITERE = {
    "l21a2": ['d = open("namen.txt", "w", encoding="utf-8")\nd.write("Anna\\nBen\\nClara\\nDana\\nEmil\\n")\nd.close()\nanzahl = 0\nfor _ in open("namen.txt", encoding="utf-8"):\n    anzahl += 1\nprint("Die Datei hat", anzahl, "Zeilen.")\n'],
    "l21a4": ['artikel = [input() for _ in range(3)]\nwith open("einkauf.txt", "w", encoding="utf-8") as d:\n    d.write("\\n".join(artikel) + "\\n")\nwith open("einkauf.txt", encoding="utf-8") as d:\n    zeilen = d.read().splitlines()\nfor i in range(len(zeilen)):\n    print(f"{i + 1}. {zeilen[i]}")\n'],
    "l21a5": ['with open("zahlen.txt", "w", encoding="utf-8") as d:\n    d.write("\\n".join(str(i) for i in range(1, 11)))\nwith open("zahlen.txt", encoding="utf-8") as d:\n    print("Summe:", sum(int(z) for z in d.read().split()))\n'],
}
for _l in LESSONS:
    for _a in _l["exercises"]:
        _a["alternatives"] = list(_a.get("alternatives", [])) + _WEITERE.get(_a["id"], [])
