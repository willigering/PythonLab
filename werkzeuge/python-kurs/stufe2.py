# Stufe 2 – Kontrollstrukturen (l07–l12)
from baukasten import A, Q, R, OHNE, c, lektion, begriff, FOR, WHILE, LISTE, IF

LESSONS = []
GLOSSARY = []

# ---------------------------------------------------------------- l07 Vergleiche
LESSONS.append(lektion(
    "l07", "Vergleiche & Wahrheitswerte", 2,
    "Bevor ein Programm entscheiden kann, muss es Fragen stellen können: Ist das gleich? Ist das größer? Die Antwort ist immer True oder False.",
    """
## Vergleichen
- `==` gleich (zwei Gleichheitszeichen!)
- `!=` ungleich
- `<` kleiner, `>` größer
- `<=` kleiner oder gleich, `>=` größer oder gleich

Jeder Vergleich liefert einen **Wahrheitswert** (`bool`): `True` oder `False`.
```
print(5 > 3)          # True
print(5 == 3)         # False
print("Hund" == "hund")  # False – Groß-/Kleinschreibung zählt
```

## Bereiche
Python erlaubt Ketten wie in der Mathematik: `1 <= x <= 10` ist `True`, wenn x zwischen 1 und 10 liegt.

## Verknüpfen
- `and` – beide müssen wahr sein: `alter >= 18 and alter < 65`
- `or` – mindestens eins muss wahr sein: `tag == "Samstag" or tag == "Sonntag"`
- `not` – dreht um: `not True` ist `False`

## Enthalten
`in` prüft, ob etwas in einem Text vorkommt: `"@" in email`.

## Teilbar?
Eine Zahl ist durch 3 teilbar, wenn beim Teilen kein Rest bleibt: `zahl % 3 == 0`.

## Achtung: = und ==
`x = 5` speichert, `x == 5` vergleicht. Das zu verwechseln ist der Klassiker unter den Anfängerfehlern.
""",
    'alter = 17\nprint(alter >= 18)\nprint(alter != 18)\nprint(1 <= alter <= 99)\ntag = "Samstag"\nprint(tag == "Samstag" or tag == "Sonntag")\nprint(not (alter > 20))\nprint(10 % 2 == 0)\nprint("@" in "lena@example.de")\n',
    "True und False schreibt man in Python immer mit großem Anfangsbuchstaben.",
    [
        Q("Was ergibt 7 != 7?", ["True", "False", "7", "Einen Fehler"], 1, "!= heißt ungleich. 7 ist nicht ungleich 7, also False."),
        Q("Wann ist a and b wahr?", ["Wenn a wahr ist", "Wenn mindestens eins wahr ist", "Wenn beide wahr sind", "Nie"], 2, "and verlangt, dass beide Seiten wahr sind."),
        Q("Wie prüft man, ob x gerade ist?", ["x / 2 == 0", "x % 2 == 0", "x // 2 == 1", "x == 2"], 1, "Gerade Zahlen lassen beim Teilen durch 2 keinen Rest."),
    ],
    [
        A("Volljährig?", "Das Programm liest ein Alter ein und gibt aus, ob die Person volljährig ist (ab 18).",
          'alter = int(input("Alter: "))\nprint("Volljährig:", alter >= 18)\n', "Ein Vergleich liefert selbst schon True oder False – das kannst du direkt ausgeben.",
          ein=[["18"], ["17"], ["40"]], alt=['a = int(input())\nprint(f"Volljährig: {a > 17}")\n'], falsch=['a = int(input())\nprint("Volljährig:", a > 18)\n']),
        A("Gleiche Wörter", "Das Programm liest zwei Wörter ein und gibt aus, ob sie genau gleich sind (Groß-/Kleinschreibung zählt).",
          'a = input("Wort 1: ")\nb = input("Wort 2: ")\nprint("Gleich:", a == b)\n', "Für „ist gleich“ gibt es ein eigenes Zeichen – nicht das zum Speichern.",
          ein=[["Haus", "Haus"], ["Haus", "haus"], ["Baum", "Raum"]]),
        A("Gerade Zahl?", "Das Programm liest eine ganze Zahl ein und gibt aus, ob sie gerade ist.",
          'zahl = int(input("Zahl: "))\nprint("Gerade:", zahl % 2 == 0)\n', "Bei einer geraden Zahl bleibt beim Teilen durch 2 nichts übrig.",
          ein=[["4"], ["7"], ["0"]], alt=['z = int(input())\nprint("Gerade:", z // 2 * 2 == z)\n']),
        A("Im Bereich", "Das Programm liest eine ganze Zahl ein und gibt aus, ob sie zwischen 1 und 100 liegt (beide Grenzen gehören dazu).",
          'zahl = int(input("Zahl: "))\nprint("Zwischen 1 und 100:", 1 <= zahl <= 100)\n', "Zwei Bedingungen müssen gleichzeitig stimmen. Python kennt dafür sogar eine Kurzform.",
          ein=[["1"], ["100"], ["0"], ["101"], ["50"]], alt=['z = int(input())\nprint("Zwischen 1 und 100:", z >= 1 and z <= 100)\n'],
          falsch=['z = int(input())\nprint("Zwischen 1 und 100:", 1 < z < 100)\n']),
        A("Passwort-Regeln", "Das Programm liest ein Passwort ein und prüft drei Dinge: Hat es mindestens 8 Zeichen? Ist kein Leerzeichen darin? Und ist es damit gültig (beides erfüllt)?",
          'pw = input("Passwort: ")\nlang = len(pw) >= 8\nohne = " " not in pw\nprint("Mindestens 8 Zeichen:", lang)\nprint("Kein Leerzeichen:", ohne)\nprint("Gültig:", lang and ohne)\n',
          "Merk dir die beiden Einzelergebnisse in Variablen, dann kannst du sie am Ende verknüpfen.",
          ein=[["geheim123"], ["kurz"], ["mein passwort"], ["ab cd"]]),
        A("Wochenende", "Das Programm liest einen Wochentag ein und gibt aus, ob Wochenende ist.",
          'tag = input("Tag: ")\nprint("Wochenende:", tag == "Samstag" or tag == "Sonntag")\n', "Es ist Wochenende, wenn der eine oder der andere Tag eingegeben wird.",
          ein=[["Samstag"], ["Sonntag"], ["Montag"]], alt=['t = input()\nprint("Wochenende:", t in ("Samstag", "Sonntag"))\n'],
          falsch=['t = input()\nprint("Wochenende:", t == "Samstag")\n']),
        A("Schaltjahr", "Ein Jahr ist ein Schaltjahr, wenn es durch 4 teilbar ist, aber nicht durch 100 – außer es ist auch durch 400 teilbar. Das Programm liest ein Jahr ein und gibt aus, ob es ein Schaltjahr ist.",
          'jahr = int(input("Jahr: "))\nschalt = (jahr % 4 == 0 and jahr % 100 != 0) or jahr % 400 == 0\nprint("Schaltjahr:", schalt)\n',
          "Bau die Regel Stück für Stück aus den Teilbarkeits-Fragen zusammen. Klammern helfen beim Überblick.",
          ein=[["2024"], ["1900"], ["2000"], ["2023"]], falsch=['j = int(input())\nprint("Schaltjahr:", j % 4 == 0)\n']),
        A("Teilbar?", "Das Programm liest zwei ganze Zahlen ein und gibt aus, ob die erste durch die zweite teilbar ist.",
          'a = int(input("Zahl: "))\nb = int(input("Teiler: "))\nprint(f"{a} ist durch {b} teilbar: {a % b == 0}")\n', "Teilbar heißt: Es bleibt kein Rest.",
          ein=[["17", "5"], ["20", "5"], ["9", "3"]]),
    ]))
GLOSSARY += [
    begriff("Vergleich", "Fragt, ob zwei Werte gleich (==), ungleich (!=), kleiner (<) oder größer (>) sind. Ergebnis: True oder False.", "alter >= 18"),
    begriff("and / or / not", "Verknüpfen Wahrheitswerte: and = beide wahr, or = mindestens einer wahr, not = Gegenteil.", "a > 0 and b > 0"),
]

# ---------------------------------------------------------------- l08 if
LESSONS.append(lektion(
    "l08", "Entscheidungen mit if, elif und else", 2,
    "Jetzt wird dein Programm schlau: Je nach Situation macht es etwas anderes.",
    """
## if
```
alter = int(input("Alter: "))
if alter >= 18:
    print("Du darfst rein.")
print("Tschüss!")
```
- Hinter `if` steht eine Bedingung, danach ein **Doppelpunkt**.
- Was zur Bedingung gehört, wird **eingerückt** (4 Leerzeichen, die Tab-Taste macht das). Diese Einrückung ist in Python Pflicht – sie zeigt, welche Zeilen zusammengehören.
- `print("Tschüss!")` ist nicht eingerückt und läuft immer.

## else
```
if alter >= 18:
    print("Du darfst rein.")
else:
    print("Leider zu jung.")
```
`else` („sonst“) läuft, wenn die Bedingung falsch ist.

## elif
Für mehr als zwei Fälle gibt es `elif` („sonst, wenn“):
```
if punkte >= 90:
    print("sehr gut")
elif punkte >= 70:
    print("gut")
else:
    print("weiter üben")
```
Python prüft von oben nach unten und nimmt den **ersten** passenden Fall. Die Reihenfolge ist also wichtig!

## Verschachteln
In einem `if` darf wieder ein `if` stehen – dann wird noch weiter eingerückt.

## Häufige Fehler
- Doppelpunkt vergessen → Syntaxfehler.
- Falsch eingerückt → `IndentationError`.
- `=` statt `==` in der Bedingung.
""",
    'punkte = int(input("Punkte: "))\nif punkte >= 90:\n    print("sehr gut")\nelif punkte >= 70:\n    print("gut")\nelse:\n    print("weiter üben")\nprint("Fertig.")\n',
    "Die App rückt nach einem Doppelpunkt automatisch ein. Mit der Rücktaste gehst du wieder eine Stufe zurück.",
    [
        Q("Was gehört nach der Bedingung von if?", ["Ein Semikolon", "Ein Doppelpunkt", "Eine Klammer", "Nichts"], 1, "if bedingung: – der Doppelpunkt leitet den eingerückten Block ein."),
        Q("Woran erkennt Python, welche Zeilen zum if gehören?", ["An geschweiften Klammern", "An der Einrückung", "An end", "Gar nicht"], 1, "In Python bestimmt die Einrückung, was zusammengehört."),
        Q("punkte = 95. Was wird ausgegeben bei: if punkte >= 50: gut / elif punkte >= 90: super?", ["gut", "super", "gut und super", "nichts"], 0, "Der erste passende Fall gewinnt – schon punkte >= 50 ist wahr."),
    ],
    [
        A("Plus oder minus", "Das Programm liest eine ganze Zahl ein und gibt aus, ob sie positiv, negativ oder null ist.",
          'zahl = int(input("Zahl: "))\nif zahl > 0:\n    print("positiv")\nelif zahl < 0:\n    print("negativ")\nelse:\n    print("null")\n',
          "Drei Fälle – der dritte bleibt übrig, wenn die ersten beiden nicht passen.", ein=[["5"], ["-3"], ["0"]],
          falsch=['z = int(input())\nif z >= 0:\n    print("positiv")\nelse:\n    print("negativ")\n']),
        A("Notenstufe", "Das Programm liest eine Punktzahl von 0 bis 100 ein. Ab 90 Punkten gibt es „sehr gut“, ab 75 „gut“, ab 60 „befriedigend“, ab 50 „ausreichend“, darunter „nicht bestanden“.",
          'p = int(input("Punkte: "))\nif p >= 90:\n    print("sehr gut")\nelif p >= 75:\n    print("gut")\nelif p >= 60:\n    print("befriedigend")\nelif p >= 50:\n    print("ausreichend")\nelse:\n    print("nicht bestanden")\n',
          "Fang mit der höchsten Grenze an. Der erste Fall, der passt, gewinnt.", ein=[["95"], ["75"], ["60"], ["50"], ["12"]],
          falsch=['p = int(input())\nif p >= 50:\n    print("ausreichend")\nelif p >= 60:\n    print("befriedigend")\nelif p >= 75:\n    print("gut")\nelif p >= 90:\n    print("sehr gut")\nelse:\n    print("nicht bestanden")\n']),
        A("Die größere Zahl", "Das Programm liest zwei ganze Zahlen ein und gibt die größere aus. Sind beide gleich, sagt es das.",
          'a = int(input())\nb = int(input())\nif a > b:\n    print(f"Die größere Zahl ist {a}.")\nelif b > a:\n    print(f"Die größere Zahl ist {b}.")\nelse:\n    print("Beide Zahlen sind gleich.")\n',
          "Es gibt drei Möglichkeiten: Die erste ist größer, die zweite ist größer oder sie sind gleich.", ein=[["3", "9"], ["12", "4"], ["7", "7"]],
          alt=['a = int(input())\nb = int(input())\nif a == b:\n    print("Beide Zahlen sind gleich.")\nelse:\n    print(f"Die größere Zahl ist {max(a, b)}.")\n']),
        A("Eintrittspreis", "Kinder unter 6 Jahren haben freien Eintritt. Bis einschließlich 17 kostet es 5 Euro, ab 65 Jahren 7 Euro, alle anderen zahlen 10 Euro. Das Programm liest das Alter ein und gibt den Preis aus.",
          'alter = int(input("Alter: "))\nif alter < 6:\n    print("Eintritt frei")\nelif alter <= 17:\n    print("Preis: 5 Euro")\nelif alter >= 65:\n    print("Preis: 7 Euro")\nelse:\n    print("Preis: 10 Euro")\n',
          "Ordne die Altersgruppen von jung nach alt und prüf die Grenzen genau.", ein=[["3"], ["6"], ["17"], ["18"], ["65"]]),
        A("Zugangskontrolle", "Das Programm liest ein Passwort ein. Nur bei sesam123 wird der Zugang erlaubt.",
          'pw = input("Passwort: ")\nif pw == "sesam123":\n    print("Zugang erlaubt")\nelse:\n    print("Zugang verweigert")\n',
          "Zwei Fälle: richtig oder nicht richtig.", ein=[["sesam123"], ["Sesam123"], ["hallo"]]),
        A("Taschenrechner", "Das Programm liest eine ganze Zahl, ein Rechenzeichen (+, -, * oder /) und eine zweite ganze Zahl ein und gibt das Ergebnis aus. Beim Teilen durch 0 kommt „Teilen durch 0 geht nicht.“, bei einem anderen Zeichen „Unbekanntes Rechenzeichen“.",
          'a = int(input("Zahl: "))\nop = input("Rechenzeichen: ")\nb = int(input("Zahl: "))\nif op == "+":\n    print("Ergebnis:", a + b)\nelif op == "-":\n    print("Ergebnis:", a - b)\nelif op == "*":\n    print("Ergebnis:", a * b)\nelif op == "/":\n    if b == 0:\n        print("Teilen durch 0 geht nicht.")\n    else:\n        print("Ergebnis:", a / b)\nelse:\n    print("Unbekanntes Rechenzeichen")\n',
          "Für jedes Rechenzeichen ein eigener Fall. Beim Teilen musst du vorher noch etwas prüfen.",
          ein=[["5", "+", "3"], ["5", "-", "8"], ["6", "*", "7"], ["5", "/", "2"], ["5", "/", "0"], ["5", "^", "2"]]),
        A("Jahreszeit", "Das Programm liest eine Monatszahl ein und gibt die Jahreszeit aus: 12, 1, 2 Winter, 3 bis 5 Frühling, 6 bis 8 Sommer, 9 bis 11 Herbst. Bei allen anderen Zahlen kommt „Ungültiger Monat“.",
          'm = int(input("Monat: "))\nif m == 12 or 1 <= m <= 2:\n    print("Winter")\nelif 3 <= m <= 5:\n    print("Frühling")\nelif 6 <= m <= 8:\n    print("Sommer")\nelif 9 <= m <= 11:\n    print("Herbst")\nelse:\n    print("Ungültiger Monat")\n',
          "Der Winter ist besonders: Er liegt um den Jahreswechsel herum.", ein=[["1"], ["4"], ["8"], ["11"], ["12"], ["13"]],
          alt=['m = int(input())\nif m in (12, 1, 2):\n    print("Winter")\nelif m in (3, 4, 5):\n    print("Frühling")\nelif m in (6, 7, 8):\n    print("Sommer")\nelif m in (9, 10, 11):\n    print("Herbst")\nelse:\n    print("Ungültiger Monat")\n']),
        A("Welches Dreieck?", "Das Programm liest drei Seitenlängen ein. Passen sie nicht zu einem Dreieck (zwei Seiten zusammen sind nicht länger als die dritte), kommt „kein Dreieck“. Sonst gibt es aus, ob das Dreieck gleichseitig, gleichschenklig oder ungleichseitig ist.",
          'a = int(input())\nb = int(input())\nc = int(input())\nif a + b <= c or a + c <= b or b + c <= a:\n    print("kein Dreieck")\nelif a == b == c:\n    print("gleichseitig")\nelif a == b or b == c or a == c:\n    print("gleichschenklig")\nelse:\n    print("ungleichseitig")\n',
          "Prüf zuerst, ob es überhaupt ein Dreieck ist. Danach vom Besonderen zum Allgemeinen.",
          ein=[["3", "3", "3"], ["3", "3", "5"], ["3", "4", "5"], ["1", "2", "5"]]),
    ], beispiel_eingabe=['75']))
GLOSSARY += [
    begriff("if / elif / else", "Verzweigung: if prüft eine Bedingung, elif weitere, else fängt den Rest auf.", "if x > 0:"),
    begriff("Einrückung", "Leerzeichen am Zeilenanfang. In Python zeigt sie, welche Zeilen zu einem Block gehören (meist 4 Leerzeichen).", "    print(x)"),
    begriff("Block", "Zusammengehörige, gleich weit eingerückte Zeilen nach einem Doppelpunkt."),
]

# ---------------------------------------------------------------- l09 while
LESSONS.append(lektion(
    "l09", "Die while-Schleife", 2,
    "Computer werden nie müde. Mit einer Schleife wiederholst du Code, solange eine Bedingung wahr ist – zehnmal oder zehnmillionenmal.",
    """
## Aufbau
```
zahl = 1
while zahl <= 5:
    print(zahl)
    zahl = zahl + 1
print("Fertig")
```
1. Die **Bedingung** `zahl <= 5` wird geprüft.
2. Ist sie wahr, läuft der eingerückte **Schleifenkörper**.
3. Danach geht es zurück zu 1.

Wichtig: Im Körper muss sich etwas ändern (hier `zahl = zahl + 1`, kurz `zahl += 1`). Sonst bleibt die Bedingung für immer wahr – eine **Endlosschleife**.

## Fragen, bis es passt
```
eingabe = input("Passwort: ")
while eingabe != "geheim":
    print("Falsch!")
    eingabe = input("Passwort: ")
print("Willkommen!")
```

## break und continue
- `break` beendet die Schleife sofort.
- `continue` springt sofort zur nächsten Runde.

Ein beliebtes Muster ist eine Schleife, die „für immer“ läuft und mit `break` verlassen wird:
```
while True:
    text = input("Befehl: ")
    if text == "ende":
        break
    print("Du hast", text, "gesagt.")
```

## Mitzählen und Aufsummieren
Vor der Schleife eine Variable auf 0 setzen, in der Schleife erhöhen: So zählst du Versuche oder bildest eine Summe.
""",
    'countdown = 5\nwhile countdown > 0:\n    print(countdown)\n    countdown -= 1\nprint("Start!")\n\nsumme = 0\nzahl = 1\nwhile zahl <= 10:\n    summe += zahl\n    zahl += 1\nprint("Summe 1 bis 10:", summe)\n',
    "Läuft dein Programm endlos? PythonLab stoppt es nach ein paar Sekunden automatisch – oder klick auf „Stopp“.",
    [
        Q("Was passiert, wenn in der Schleife die Zählvariable nie erhöht wird?", ["Die Schleife läuft einmal", "Endlosschleife", "Syntaxfehler", "Sie läuft gar nicht"], 1, "Die Bedingung bleibt immer wahr, also hört die Schleife nie auf."),
        Q("Was macht break?", ["Pausiert kurz", "Beendet die Schleife sofort", "Startet die Schleife neu", "Nichts"], 1, "break verlässt die Schleife sofort."),
        Q("Wie oft läuft while x < 3: x += 1 (Start x = 0)?", ["2-mal", "3-mal", "4-mal", "Endlos"], 1, "x ist 0, 1 und 2 – bei 3 ist die Bedingung falsch."),
    ],
    [
        A("Countdown", "Gib einen Countdown von 10 bis 1 aus, jede Zahl in einer eigenen Zeile, und danach Start!",
          'zahl = 10\nwhile zahl >= 1:\n    print(zahl)\n    zahl -= 1\nprint("Start!")\n', "Eine Variable zählt herunter, solange sie noch groß genug ist.",
          req=[WHILE], anzeige="10\n9\n8\n…\n1\nStart!", alt=['for i in range(10, 0, -1):\n    print(i)\nprint("Start!")\n']),
        A("Verdoppeln", "Starte bei 1 und verdopple die Zahl immer wieder. Gib jede Zahl aus, solange sie kleiner als 1000 ist.",
          'zahl = 1\nwhile zahl < 1000:\n    print(zahl)\n    zahl *= 2\n', "Nach jeder Ausgabe wird die Zahl verdoppelt. Die Schleife endet von selbst, wenn sie zu groß wird.",
          req=[WHILE], anzeige="1\n2\n4\n8\n…\n512", falsch=['zahl = 1\nwhile zahl <= 1000:\n    zahl *= 2\n    print(zahl)\n']),
        A("Passwort", "Das Programm fragt so lange nach einem Passwort, bis geheim eingegeben wird. Jede falsche Eingabe wird mit „Falsch!“ beantwortet. Am Ende kommt „Willkommen!“ und wie viele Versuche es insgesamt waren.",
          'versuche = 1\neingabe = input("Passwort: ")\nwhile eingabe != "geheim":\n    print("Falsch!")\n    eingabe = input("Passwort: ")\n    versuche = versuche + 1\nprint("Willkommen!")\nprint("Versuche:", versuche)\n',
          "Die erste Eingabe liest du vor der Schleife, die weiteren in der Schleife. Zähl dabei mit.", ein=[["abc", "123", "geheim"], ["geheim"], ["Geheim", "geheim"]],
          alt=['n = 0\nwhile True:\n    n += 1\n    if input() == "geheim":\n        break\n    print("Falsch!")\nprint("Willkommen!")\nprint(f"Versuche: {n}")\n']),
        A("Summe bis Null", "Das Programm liest so lange ganze Zahlen ein, bis eine 0 kommt. Dann gibt es die Summe aller eingegebenen Zahlen aus.",
          'summe = 0\nzahl = int(input("Zahl: "))\nwhile zahl != 0:\n    summe += zahl\n    zahl = int(input("Zahl: "))\nprint("Summe:", summe)\n',
          "Eine Variable sammelt die Summe. Sie fängt vor der Schleife bei 0 an.", ein=[["5", "3", "2", "0"], ["0"], ["10", "-4", "0"]]),
        A("Ziffern zählen", "Das Programm liest eine positive ganze Zahl ein und gibt aus, wie viele Ziffern sie hat.",
          'zahl = int(input("Zahl: "))\nn = zahl\nziffern = 0\nwhile n > 0:\n    n //= 10\n    ziffern += 1\nprint(f"Die Zahl {zahl} hat {ziffern} Ziffern.")\n',
          "Wie oft kann man eine Zahl durch 10 teilen (ganzzahlig), bis nichts mehr übrig ist?", ein=[["12345"], ["7"], ["1000"]],
          alt=['z = input()\nprint(f"Die Zahl {z} hat {len(z)} Ziffern.")\n']),
        A("Sparschwein", "100 Euro liegen auf einem Konto und bekommen jedes Jahr 5 Prozent Zinsen dazu. Gib aus, nach wie vielen Jahren zum ersten Mal mindestens 200 Euro auf dem Konto sind und wie viel es dann genau ist (zwei Nachkommastellen):",
          'geld = 100\njahre = 0\nwhile geld < 200:\n    geld = geld * 1.05\n    jahre += 1\nprint(f"Nach {jahre} Jahren hast du {geld:.2f} Euro.")\n',
          "Rechne Jahr für Jahr weiter, solange das Ziel noch nicht erreicht ist, und zähl die Jahre mit.", req=[OHNE("207.89", "15 Jahren")],
          falsch=['geld = 100\njahre = 0\nwhile geld < 200:\n    geld = geld + 5\n    jahre += 1\nprint(f"Nach {jahre} Jahren hast du {geld:.2f} Euro.")\n']),
        A("Zahlenraten", "Die geheime Zahl ist 42. Das Programm liest Tipps ein und antwortet mit „Zu klein!“ oder „Zu groß!“, bis die Zahl erraten ist. Dann sagt es, wie viele Versuche gebraucht wurden.",
          'geheim = 42\nversuche = 0\ntipp = 0\nwhile tipp != geheim:\n    tipp = int(input("Dein Tipp: "))\n    versuche += 1\n    if tipp < geheim:\n        print("Zu klein!")\n    elif tipp > geheim:\n        print("Zu groß!")\nprint(f"Richtig! Du hast {versuche} Versuche gebraucht.")\n',
          "Zähl jeden Tipp mit. Nach jedem Tipp wird verglichen.", ein=[["50", "30", "42"], ["42"], ["1", "99", "41", "43", "42"]]),
        A("Quersumme", "Das Programm liest eine positive ganze Zahl ein und gibt ihre Quersumme aus (die Summe aller Ziffern).",
          'zahl = int(input("Zahl: "))\nn = zahl\nsumme = 0\nwhile n > 0:\n    summe += n % 10\n    n //= 10\nprint(f"Die Quersumme von {zahl} ist {summe}.")\n',
          "Die letzte Ziffer bekommst du über den Rest beim Teilen durch 10. Danach schneidest du sie ab.", ein=[["4711"], ["9"], ["1000"]],
          alt=['z = input()\nprint(f"Die Quersumme von {z} ist {sum(int(c) for c in z)}.")\n']),
    ]))
GLOSSARY += [
    begriff("Schleife", "Wiederholt einen Block. while läuft, solange eine Bedingung wahr ist; for läuft über eine Folge von Werten.", "while x < 10:"),
    begriff("Endlosschleife", "Eine Schleife, deren Bedingung nie falsch wird. PythonLab stoppt sie nach ein paar Sekunden."),
    begriff("break / continue", "break beendet eine Schleife sofort, continue springt zur nächsten Runde.", "break"),
]

# ---------------------------------------------------------------- l10 for
LESSONS.append(lektion(
    "l10", "Die for-Schleife & range", 2,
    "Wenn du vorher weißt, wie oft etwas passieren soll, oder alle Zeichen eines Textes durchgehen willst, ist die for-Schleife dein Werkzeug.",
    """
## Zählen mit range
```
for i in range(5):
    print(i)        # 0, 1, 2, 3, 4
```
`for i in range(5)` heißt: Mach den Block 5-mal, und `i` ist dabei nacheinander 0, 1, 2, 3, 4.

## range genauer
- `range(5)` – 0 bis 4 (die 5 selbst ist **nicht** dabei!)
- `range(1, 11)` – 1 bis 10
- `range(0, 21, 5)` – 0, 5, 10, 15, 20 (Schrittweite 5)
- `range(10, 0, -1)` – 10, 9, …, 1 (rückwärts)

## Durch einen Text laufen
```
for buchstabe in "Hallo":
    print(buchstabe)
```
Die Schleife nimmt jedes Zeichen einmal dran.

## In einer Zeile ausgeben
`print` macht normalerweise nach jeder Ausgabe einen Zeilenumbruch. Mit `end=" "` hängt es stattdessen ein Leerzeichen an:
```
for i in range(1, 6):
    print(i, end=" ")
print()             # am Ende eine neue Zeile
```

## Aufsummieren
```
summe = 0
for i in range(1, 101):
    summe += i
print(summe)        # 5050
```

## for oder while?
- `for`: Die Anzahl der Runden steht fest (oder du gehst durch alle Elemente).
- `while`: Es läuft, bis etwas passiert (z. B. die richtige Eingabe).
""",
    'for i in range(1, 6):\n    print(i, "zum Quadrat ist", i * i)\n\nfor zeichen in "Hey!":\n    print(zeichen, end=" ")\nprint()\n\nsumme = 0\nfor i in range(1, 101):\n    summe += i\nprint("Summe 1 bis 100:", summe)\n',
    "Die Zahl hinter range ist immer schon „eins zu weit“. range(1, 11) endet bei 10.",
    [
        Q("Welche Zahlen liefert range(3)?", ["1, 2, 3", "0, 1, 2", "0, 1, 2, 3", "3"], 1, "range(3) startet bei 0 und hört vor der 3 auf."),
        Q("Welche Zahlen liefert range(2, 10, 3)?", ["2, 5, 8", "2, 5, 8, 11", "3, 6, 9", "2, 3, 4"], 0, "Start 2, Schrittweite 3, und 10 selbst ist nicht dabei: 2, 5, 8."),
        Q('Wie oft läuft for z in "Hund":?', ["1-mal", "3-mal", "4-mal", "5-mal"], 2, "Der Text hat 4 Zeichen, also 4 Runden."),
    ],
    [
        A("Siebener-Reihe", "Gib die Siebener-Reihe des Einmaleins aus:",
          'for i in range(1, 11):\n    print(f"{i} x 7 = {i * 7}")\n', "Ein Zähler läuft von 1 bis 10, das Ergebnis wird jedes Mal berechnet.",
          req=[FOR], anzeige="1 x 7 = 7\n2 x 7 = 14\n3 x 7 = 21\n…\n10 x 7 = 70",
          alt=['i = 1\nwhile i <= 10:\n    print(i, "x", 7, "=", i * 7)\n    i += 1\n'], falsch=['for i in range(1, 10):\n    print(f"{i} x 7 = {i * 7}")\n']),
        A("Gerade Zahlen", "Gib alle geraden Zahlen von 2 bis 20 in einer einzigen Zeile aus, getrennt durch je ein Leerzeichen.",
          'for i in range(2, 21, 2):\n    print(i, end=" ")\nprint()\n', "Beim Zählen kann man auch größere Schritte machen. Und print muss nicht jedes Mal eine neue Zeile anfangen.",
          req=[FOR, OHNE("2 4 6")], alt=['print(*range(2, 21, 2))\n', 'zahlen = []\nfor i in range(1, 21):\n    if i % 2 == 0:\n        zahlen.append(str(i))\nprint(" ".join(zahlen))\n']),
        A("Summe bis n", "Das Programm liest eine positive ganze Zahl n ein und gibt die Summe aller Zahlen von 1 bis n aus.",
          'n = int(input("n: "))\nsumme = 0\nfor i in range(1, n + 1):\n    summe += i\nprint(f"Summe von 1 bis {n}: {summe}")\n', "Denk daran, dass die Zahl hinter range nicht mehr dazugehört.",
          ein=[["100"], ["1"], ["10"]], alt=['n = int(input())\nprint(f"Summe von 1 bis {n}: {n * (n + 1) // 2}")\n'],
          falsch=['n = int(input())\ns = 0\nfor i in range(1, n):\n    s += i\nprint(f"Summe von 1 bis {n}: {s}")\n']),
        A("Buchstabieren", "Das Programm liest ein Wort ein und gibt jeden Buchstaben nummeriert in einer eigenen Zeile aus.",
          'wort = input("Wort: ")\nnr = 1\nfor b in wort:\n    print(f"{nr}: {b}")\n    nr += 1\n', "Geh Zeichen für Zeichen durch das Wort und zähl dabei mit.",
          ein=[["Hund"], ["Python"]], alt=['w = input()\nfor i, b in enumerate(w, 1):\n    print(f"{i}: {b}")\n', 'w = input()\nfor i in range(len(w)):\n    print(f"{i + 1}: {w[i]}")\n']),
        A("Sternen-Treppe", "Das Programm liest eine Zahl n ein und gibt eine Treppe aus Sternen mit n Stufen aus: Die erste Zeile hat einen Stern, jede weitere einen mehr. Zum Schluss steht da, wie viele Sterne es insgesamt sind.",
          'n = int(input("Stufen: "))\ngesamt = 0\nfor i in range(1, n + 1):\n    print("*" * i)\n    gesamt = gesamt + i\nprint("Sterne insgesamt:", gesamt)\n', "Ein Text lässt sich vervielfachen. Wie viele Sterne braucht Zeile Nummer i? Die Gesamtzahl kannst du unterwegs mitzählen.",
          ein=[["3"], ["5"], ["1"]]),
        A("Fakultät", "Die Fakultät einer Zahl ist das Produkt aller Zahlen von 1 bis zu ihr, zum Beispiel ist 4! = 1 · 2 · 3 · 4 = 24. Für 0 ist sie 1. Das Programm liest eine Zahl ein und gibt ihre Fakultät aus.",
          'n = int(input("n: "))\nergebnis = 1\nfor i in range(1, n + 1):\n    ergebnis *= i\nprint(f"{n}! = {ergebnis}")\n', "Wie beim Aufsummieren – nur dass malgenommen wird. Womit muss man dann starten?",
          ein=[["5"], ["0"], ["10"]], alt=['import math\nn = int(input())\nprint(f"{n}! = {math.factorial(n)}")\n'],
          falsch=['n = int(input())\ne = 0\nfor i in range(1, n + 1):\n    e *= i\nprint(f"{n}! = {e}")\n']),
        A("Vokale zählen", "Das Programm liest einen Text ein und zählt die Vokale a, e, i, o und u – egal ob groß oder klein geschrieben.",
          'text = input("Text: ")\nanzahl = 0\nfor b in text.lower():\n    if b in "aeiou":\n        anzahl += 1\nprint("Vokale:", anzahl)\n',
          "Schau dir jedes Zeichen an und prüf, ob es einer der fünf Buchstaben ist. Vorher alles klein machen spart Arbeit.",
          ein=[["Hallo Welt"], ["PYTHON"], ["Eine Ameise"]], alt=['t = input().lower()\nprint("Vokale:", sum(t.count(v) for v in "aeiou"))\n'],
          falsch=['t = input()\nn = 0\nfor b in t:\n    if b in "aeiou":\n        n += 1\nprint("Vokale:", n)\n']),
        A("Dreierschritte", "Gib die Zahlen von 30 abwärts bis 0 in Dreierschritten aus, jede in einer eigenen Zeile.",
          'for i in range(30, -1, -3):\n    print(i)\n', "Man kann auch rückwärts zählen – und das Ende gehört nie dazu.",
          req=[FOR], anzeige="30\n27\n24\n…\n0", falsch=['for i in range(30, 0, -3):\n    print(i)\n']),
    ]))
GLOSSARY += [
    begriff("for", "Schleife, die nacheinander jeden Wert einer Folge (range, Text, Liste) durchgeht.", "for i in range(5):"),
    begriff("range", "Liefert eine Zahlenfolge: range(start, ende, schritt). Das Ende gehört nicht dazu.", "range(1, 11)"),
]

# ---------------------------------------------------------------- l11 Listen
LESSONS.append(lektion(
    "l11", "Listen", 2,
    "Eine Variable für jeden Wert? Bei 100 Werten wird das albern. Eine Liste speichert beliebig viele Werte unter einem Namen.",
    """
## Eine Liste anlegen
```
einkauf = ["Milch", "Brot", "Eier"]
zahlen = [4, 8, 15, 16, 23, 42]
leer = []
```
Eckige Klammern, Einträge durch Kommas getrennt.

## Zugriff über den Index
Wie bei Texten wird ab **0** gezählt:
- `einkauf[0]` ist `"Milch"`
- `einkauf[-1]` ist der letzte Eintrag
- `einkauf[0:2]` ist ein Ausschnitt: `["Milch", "Brot"]`

## Ändern
Anders als Texte kann man Listen verändern:
```
einkauf[1] = "Brötchen"
```

## Nützliches
- `len(liste)` – Anzahl der Einträge
- `sum(zahlen)`, `min(zahlen)`, `max(zahlen)` – Summe, kleinster und größter Wert
- `"Brot" in einkauf` – True oder False

## Alle Einträge durchgehen
```
for ding in einkauf:
    print(ding)
```

## Liste ausgeben
`print(einkauf)` zeigt die Liste mit Klammern und Anführungszeichen: `['Milch', 'Brot', 'Eier']`.
""",
    'einkauf = ["Milch", "Brot", "Eier"]\nprint(einkauf[0], einkauf[-1], len(einkauf))\neinkauf[1] = "Brötchen"\nprint(einkauf)\nfor ding in einkauf:\n    print("-", ding)\nzahlen = [4, 8, 15, 16, 23, 42]\nprint(sum(zahlen), min(zahlen), max(zahlen))\nprint("Brot" in einkauf)\n',
    "IndexError: list index out of range bedeutet: Diese Position gibt es in der Liste nicht.",
    [
        Q("Was ist [10, 20, 30][1]?", ["10", "20", "30", "Einen Fehler"], 1, "Index 1 ist der zweite Eintrag."),
        Q("Was liefert len([3, 3, 3])?", ["1", "3", "9", "0"], 1, "len zählt die Einträge – es sind drei."),
        Q("Wie bekommst du den letzten Eintrag einer Liste l?", ["l[len(l)]", "l[-1]", "l[last]", "l[0]"], 1, "Negative Indizes zählen von hinten: -1 ist der letzte."),
    ],
    [
        A("Einkaufszettel", "Auf dem Einkaufszettel stehen Milch, Brot, Eier und Käse. Gib den ersten Eintrag, den letzten Eintrag und die Anzahl der Einträge aus:",
          'zettel = ["Milch", "Brot", "Eier", "Käse"]\nprint("Erster Eintrag:", zettel[0])\nprint("Letzter Eintrag:", zettel[-1])\nprint("Anzahl:", len(zettel))\n',
          "Alle Einträge zusammen unter einem Namen – dann kommst du über die Position an jeden einzelnen heran.", req=[LISTE]),
        A("Wochentage", "Gib die sieben Wochentage nummeriert aus:",
          'tage = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]\nnr = 1\nfor tag in tage:\n    print(f"{nr}. {tag}")\n    nr += 1\n',
          "Leg die Tage zusammen ab und geh sie dann der Reihe nach durch.", req=[LISTE],
          alt=['tage = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]\nfor i, t in enumerate(tage, start=1):\n    print(str(i) + ". " + t)\n']),
        A("Notenschnitt", "Die Noten sind 2, 1, 3, 2 und 1. Gib Summe, Anzahl und Durchschnitt aus, alles vom Programm berechnet:",
          'noten = [2, 1, 3, 2, 1]\nprint("Summe:", sum(noten))\nprint("Anzahl:", len(noten))\nprint("Durchschnitt:", sum(noten) / len(noten))\n',
          "Python kann Listen selbst zusammenzählen und ihre Länge bestimmen.", req=[LISTE, OHNE("1.8")]),
        A("Temperaturen", "In einer Woche wurden 12, 17, 9, 21, 15, 8 und 14 Grad gemessen. Gib den höchsten und den niedrigsten Wert aus:",
          'temp = [12, 17, 9, 21, 15, 8, 14]\nprint("Höchste:", max(temp))\nprint("Niedrigste:", min(temp))\n', "Für den größten und kleinsten Wert gibt es eingebaute Helfer.",
          req=[LISTE], alt=['t = [12, 17, 9, 21, 15, 8, 14]\nt.sort()\nprint("Höchste:", t[-1])\nprint("Niedrigste:", t[0])\n']),
        A("Umgekehrte Reihenfolge", "Das Programm liest drei Namen ein und gibt sie danach in umgekehrter Reihenfolge aus, jeden in einer eigenen Zeile.",
          'namen = [input("Name: "), input("Name: "), input("Name: ")]\nprint(namen[2])\nprint(namen[1])\nprint(namen[0])\n',
          "Merk dir alle drei, bevor du etwas ausgibst. Dann von hinten nach vorn.", ein=[["Anna", "Ben", "Clara"], ["X", "Y", "Z"]],
          alt=['n = []\nfor i in range(3):\n    n.append(input())\nfor name in reversed(n):\n    print(name)\n']),
        A("Farbwechsel", "Eine Liste enthält die Farben rot, grün und blau. Die mittlere Farbe soll durch gelb ersetzt werden. Gib danach die ganze Liste aus:",
          'farben = ["rot", "grün", "blau"]\nfarben[1] = "gelb"\nprint(farben)\n', "Listen kann man nachträglich ändern – über die Position des Eintrags.",
          req=[OHNE("'gelb', 'blau'", '"gelb", "blau"')]),
        A("Steht drauf?", "Auf einer Obstliste stehen Apfel, Banane und Kirsche. Das Programm liest eine Obstsorte ein und sagt, ob sie auf der Liste steht.",
          'obst = ["Apfel", "Banane", "Kirsche"]\nsorte = input("Obst: ")\nif sorte in obst:\n    print(f"{sorte} steht auf der Liste.")\nelse:\n    print(f"{sorte} steht nicht auf der Liste.")\n',
          "Python kann für dich nachsehen, ob ein Wert in einer Liste vorkommt.", ein=[["Banane"], ["Mango"], ["Apfel"]]),
        A("Ausschnitte", "Eine Liste enthält die Zahlen von 1 bis 10. Gib die ersten drei, die letzten drei und jede zweite Zahl (beginnend mit der 1) jeweils als Liste aus:",
          'zahlen = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]\nprint(zahlen[:3])\nprint(zahlen[-3:])\nprint(zahlen[::2])\n', "Ausschnitte funktionieren bei Listen genau wie bei Texten.",
          req=[OHNE("1, 3, 5, 7, 9")], alt=['z = list(range(1, 11))\nprint(z[0:3])\nprint(z[7:10])\nprint(z[0:10:2])\n']),
    ]))
GLOSSARY += [
    begriff("Liste", "Geordnete, veränderbare Sammlung von Werten in eckigen Klammern.", '["Milch", "Brot"]'),
    begriff("sum / min / max", "Summe, kleinster und größter Wert einer Liste.", "max([3, 9, 2])"),
]

# ---------------------------------------------------------------- l12 Listen-Methoden
LESSONS.append(lektion(
    "l12", "Listen verändern & Texte zerlegen", 2,
    "Listen wachsen und schrumpfen, werden sortiert und durchsucht. Und aus einem Satz wird mit einem Befehl eine Liste von Wörtern.",
    """
## Hinzufügen und Entfernen
- `liste.append(x)` – hängt x hinten an
- `liste.insert(0, x)` – fügt x an Position 0 ein
- `liste.remove(x)` – entfernt das erste x
- `liste.pop()` – entfernt den letzten Eintrag und liefert ihn zurück
- `liste.pop(0)` – entfernt den ersten

## Sortieren
- `liste.sort()` – sortiert die Liste selbst (aufsteigend)
- `liste.sort(reverse=True)` – absteigend
- `sorted(liste)` – liefert eine **neue** sortierte Liste, das Original bleibt
- `liste.reverse()` – dreht die Reihenfolge um

## Suchen und Zählen
- `liste.index(x)` – Position des ersten x
- `liste.count(x)` – wie oft x vorkommt

## Eine Liste Schritt für Schritt füllen
```
zahlen = []
for i in range(3):
    zahlen.append(int(input("Zahl: ")))
```

## Texte zerlegen und zusammensetzen
- `"Ich mag Python".split()` – zerlegt an Leerzeichen: `["Ich", "mag", "Python"]`
- `"1,2,3".split(",")` – zerlegt an Kommas
- `"-".join(["a", "b", "c"])` – klebt zusammen: `"a-b-c"` (die Einträge müssen Texte sein)
""",
    'zahlen = [5, 3, 9]\nzahlen.append(1)\nzahlen.insert(0, 7)\nprint(zahlen)\nzahlen.remove(9)\nzahlen.sort()\nprint(zahlen, "größte:", zahlen[-1])\nwoerter = "Ich mag Python sehr".split()\nprint(woerter, len(woerter))\nprint("-".join(woerter))\n',
    "sort() liefert nichts zurück – es ändert die Liste selbst. print(liste.sort()) zeigt deshalb None.",
    [
        Q("Was macht liste.append(5)?", ["Ersetzt alles durch 5", "Hängt 5 hinten an", "Fügt 5 vorne ein", "Zählt die 5en"], 1, "append hängt einen Eintrag hinten an."),
        Q('Was liefert "a b c".split()?', ['"abc"', '["a", "b", "c"]', '["a b c"]', "3"], 1, "split zerlegt an Leerzeichen und liefert eine Liste."),
        Q("Was ist der Unterschied zwischen sorted(l) und l.sort()?", ["Keiner", "sorted liefert eine neue Liste, sort ändert l selbst", "sort ist absteigend", "sorted geht nur mit Zahlen"], 1, "sorted lässt das Original in Ruhe, sort sortiert die Liste selbst."),
    ],
    [
        A("Liste füllen", "Das Programm liest vier ganze Zahlen ein. Danach gibt es sie als Liste in Eingabe-Reihenfolge und als sortierte Liste aus.",
          'zahlen = []\nfor i in range(4):\n    zahlen.append(int(input("Zahl: ")))\nprint(zahlen)\nprint(sorted(zahlen))\n',
          "Fang mit einer leeren Liste an und häng jede Zahl an. Achtung: Zahlen, nicht Texte!", ein=[["3", "8", "1", "5"], ["10", "9", "-2", "0"]],
          falsch=['z = []\nfor i in range(4):\n    z.append(input())\nprint(z)\nprint(sorted(z))\n']),
        A("Alphabetisch", "Gib die Namen Lena, Tom, Anna, Max und Clara alphabetisch sortiert aus, jeden in einer eigenen Zeile:",
          'namen = ["Lena", "Tom", "Anna", "Max", "Clara"]\nnamen.sort()\nfor n in namen:\n    print(n)\n', "Python kann Listen für dich sortieren.", req=[LISTE]),
        A("Wörter zählen", "Das Programm liest einen Satz ein und gibt aus, aus wie vielen Wörtern er besteht.",
          'satz = input("Satz: ")\nprint("Wörter:", len(satz.split()))\n', "Zerleg den Satz in einzelne Wörter und zähl sie.",
          ein=[["Ich lerne heute Python"], ["Hallo"], ["Das  ist   ein Test"]], falsch=['s = input()\nprint("Wörter:", s.count(" ") + 1)\n']),
        A("Mit Bindestrichen", "Das Programm liest mehrere durch Leerzeichen getrennte Wörter ein und gibt sie mit Bindestrichen verbunden aus.",
          'woerter = input("Wörter: ").split()\nprint("-".join(woerter))\n', "Erst zerlegen, dann mit einem anderen Zeichen wieder zusammenkleben.",
          ein=[["Hallo schöne Welt"], ["eins zwei drei vier"]], alt=['print(input().replace(" ", "-"))\n']),
        A("Die Top 3", "Die Punktzahlen eines Spiels sind 5, 12, 3, 19, 7, 15 und 1. Gib die drei höchsten Punktzahlen aus, die höchste zuerst, jede in einer eigenen Zeile:",
          'punkte = [5, 12, 3, 19, 7, 15, 1]\npunkte.sort(reverse=True)\nfor p in punkte[:3]:\n    print(p)\n', "Sortieren hilft – auch andersherum.",
          req=[LISTE], alt=['p = sorted([5, 12, 3, 19, 7, 15, 1])\nprint(p[-1])\nprint(p[-2])\nprint(p[-3])\n']),
        A("Einkaufsliste bearbeiten", "Eine Einkaufsliste enthält Milch und Brot. Hinten kommen Eier dazu, ganz vorne Butter, und das Brot fällt weg. Gib die fertige Liste aus:",
          'liste = ["Milch", "Brot"]\nliste.append("Eier")\nliste.insert(0, "Butter")\nliste.remove("Brot")\nprint(liste)\n', "Für jede Änderung gibt es eine passende Methode.",
          req=[OHNE("'Butter', 'Milch'", '"Butter", "Milch"')]),
        A("Wer steht wo?", "In der Schlange stehen Anna, Ben, Tom und Lena (in dieser Reihenfolge). Das Programm liest einen Namen ein und sagt, an welcher Stelle die Person steht – oder dass sie nicht dabei ist.",
          'schlange = ["Anna", "Ben", "Tom", "Lena"]\nname = input("Name: ")\nif name in schlange:\n    print(f"{name} steht an Stelle {schlange.index(name) + 1}.")\nelse:\n    print(f"{name} ist nicht dabei.")\n',
          "Python kann die Position eines Eintrags finden. Menschen zählen aber ab 1!", ein=[["Tom"], ["Anna"], ["Max"]],
          falsch=['s = ["Anna", "Ben", "Tom", "Lena"]\nn = input()\nif n in s:\n    print(f"{n} steht an Stelle {s.index(n)}.")\nelse:\n    print(f"{n} ist nicht dabei.")\n']),
        A("Gerade aussieben", "Das Programm liest eine Zeile mit ganzen Zahlen ein (durch Leerzeichen getrennt) und gibt nur die geraden davon als Liste aus.",
          'teile = input("Zahlen: ").split()\ngerade = []\nfor t in teile:\n    z = int(t)\n    if z % 2 == 0:\n        gerade.append(z)\nprint("Gerade:", gerade)\n',
          "Zerlegen, jede Zahl umwandeln, prüfen und die passenden in einer neuen Liste sammeln.", ein=[["1 2 3 4 8"], ["5 7 9"], ["10 -4 0"]]),
    ]))
GLOSSARY += [
    begriff("append", "Listen-Methode: hängt einen Eintrag hinten an.", "liste.append(5)"),
    begriff("split / join", "split zerlegt einen Text in eine Liste, join klebt eine Liste von Texten zusammen.", '"-".join(["a", "b"])'),
    begriff("sort / sorted", "sort sortiert die Liste selbst, sorted liefert eine neue sortierte Liste.", "sorted([3, 1, 2])"),
]
