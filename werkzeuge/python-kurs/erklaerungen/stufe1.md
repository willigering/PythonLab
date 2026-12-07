=== l01
## Lernziel
Du schreibst ein vollständiges Programm, das Text und Rechenergebnisse ausgibt, und bestimmst selbst, was in welcher Zeile steht.

## Das Problem
Ein Programm rechnet im Verborgenen. Damit ein Mensch etwas davon sieht, muss das Programm es ausdrücklich **ausgeben**. Das Textfenster dafür heißt **Konsole**.

## Das kleinste Programm
```py-run
print("Hallo, Welt!")
```
Eine Zeile ist schon ein ganzes Python-Programm. Du brauchst nichts davor und nichts danach.

| Teil | Bedeutung | Fest oder frei? |
|---|---|---|
| `print` | Name der **Funktion** zum Ausgeben | fest, immer klein geschrieben |
| `( )` | hier hinein kommt, was die Funktion bekommen soll | fest |
| `" "` | Anfang und Ende eines Textes | fest |
| `Hallo, Welt!` | der Text selbst | frei, du bestimmst ihn |

Eine **Funktion** ist ein Befehl mit einem Namen. Sie auszuführen heißt **Aufruf**. Was du in die Klammern schreibst, heißt **Argument**. Einen Text in Anführungszeichen nennt man **String**.

## Der Ablauf: Zeile für Zeile
```py-run
print("Eins")
print("Zwei")
print()
print("Drei")
```
Python arbeitet die Zeilen von oben nach unten ab. Jeder Aufruf von `print` schreibt genau eine Zeile. `print()` ohne Argument schreibt eine leere Zeile.

## Text oder Rechnung
Die Anführungszeichen entscheiden, was passiert:
```py-run
print("7 * 6")
print(7 * 6)
```
- Mit Anführungszeichen ist `7 * 6` nur Text und erscheint unverändert.
- Ohne Anführungszeichen ist es eine Rechnung. Python rechnet zuerst und gibt dann das Ergebnis aus.

Die Rechenzeichen sind `+`, `-`, `*` (mal) und `/` (geteilt).

## Mehrere Werte in einer Zeile
```py-run
print("Eine Woche hat", 7 * 24, "Stunden.")
```
Ein **Komma** trennt mehrere Argumente. `print` gibt sie nacheinander aus und setzt von selbst ein Leerzeichen dazwischen.

## Anführungszeichen im Text
Python erlaubt `"` und `'`. Kommt das eine Zeichen im Text vor, nimmst du außen das andere:
```py-run
print('Er rief: "Halt!"')
print("Das ist Lenas 'Plan'.")
```

## Kommentare und Einrückung
Alles hinter `#` in einer Zeile ist ein **Kommentar**: eine Notiz für Menschen, die Python überliest.

Der Abstand am Zeilenanfang heißt **Einrückung**. In Python hat er eine Bedeutung. Solange du noch keine Bedingungen oder Schleifen benutzt, beginnt jede Zeile ganz links.

## Typische Fehler
```py-fehler
Print("Hallo")
```
Python unterscheidet Groß- und Kleinschreibung. `Print` ist für Python ein unbekannter Name.
```py-fehler
print("Hallo)
```
Das zweite Anführungszeichen fehlt. Die Meldung nennt einen **SyntaxError**: Die Schreibweise ist ungültig, das Programm startet gar nicht erst.
```py-fehler
  print("Hallo")
```
Zwei Leerzeichen zu viel am Anfang: **IndentationError**, ein Einrückungsfehler.

## Verstehst du es?
1. Was gibt `print("2 + 2")` aus, und was `print(2 + 2)`?
2. Wie erzeugst du eine Leerzeile?
3. Wer setzt das Leerzeichen in `print("Raum", 12)`?

Antworten: erst den Text `2 + 2`, dann die Zahl `4`. Mit `print()`. `print` selbst, weil die Argumente durch ein Komma getrennt sind.

## Zusammenfassung und weiter
`print` gibt aus, Anführungszeichen machen aus Zeichen einen Text, ohne sie wird gerechnet. Als Nächstes merkst du dir Werte unter einem Namen: **Variablen**.

=== l02
## Lernziel
Du speicherst Werte unter einem Namen, änderst sie und kennst die vier grundlegenden Datentypen.

## Das Problem
Steht ein Name an drei Stellen im Programm, musst du ihn bei jeder Änderung dreimal anpassen. Und ein Ergebnis, das du später noch brauchst, wäre sofort wieder weg.

## Die Variable
Eine **Variable** ist ein Name, der auf einen Wert zeigt.
```py-run
name = "Lena"
alter = 31
print(name)
print(name, "ist", alter)
```
```muster
variablenname = wert
```
- Links steht der Name. Du wählst ihn frei.
- `=` ist die **Zuweisung**. Es heißt „merke dir den Wert rechts unter dem Namen links", nicht „ist gleich".
- Rechts steht ein Wert oder eine Rechnung.

Ohne Anführungszeichen ist `name` die Variable. Mit Anführungszeichen wäre `"name"` nur das Wort.

## Den Wert ändern
```py-run
punkte = 10
print(punkte)
punkte = punkte + 5
print(punkte)
```
Python berechnet **zuerst die rechte Seite** und speichert danach.

| Schritt | rechte Seite | `punkte` danach |
|---|---|---|
| `punkte = 10` | `10` | 10 |
| `punkte = punkte + 5` | `10 + 5` | 15 |

## Regeln für Namen
| Name | Erlaubt? | Warum |
|---|---|---|
| `preis_pro_stueck` | ja | Buchstaben und Unterstrich |
| `zahl2` | ja | Ziffer nicht am Anfang |
| `2zahl` | nein | beginnt mit Ziffer |
| `mein preis` | nein | enthält ein Leerzeichen |
| `class` | nein | festes Wort der Sprache |

`alter` und `Alter` sind zwei verschiedene Variablen. Üblich sind kleine Buchstaben und `_` zwischen Wörtern.

## Datentypen
Jeder Wert hat einen **Typ**. Er legt fest, was man mit dem Wert tun kann.

| Typ | Wofür | Beispiel |
|---|---|---|
| `int` | ganze Zahlen | `42`, `-7` |
| `float` | Kommazahlen, mit **Punkt** geschrieben | `3.5` |
| `str` | Text | `"42"` |
| `bool` | Wahrheitswert | `True`, `False` |

```py-run
print(type(42))
print(type(3.5))
print(type("42"))
print(type(True))
```
`type(wert)` fragt Python nach dem Typ. Die Antwort `<class 'int'>` bedeutet: Das ist ein `int`.

Du musst den Typ nicht angeben. Python liest ihn am Wert ab. Eine Variable kann später sogar auf einen Wert anderen Typs zeigen. Das verwirrt aber beim Lesen, bleib deshalb bei einem Typ je Name.

## Text und Zahl
```py-run
print("12" + "3")
print(12 + 3)
```
Bei Texten hängt `+` aneinander, bei Zahlen rechnet es. Beides zu mischen geht nicht:
```py-fehler
alter = 31
print("Alter: " + alter)
```
Ein **TypeError** heißt: Die Typen passen nicht zusammen. Zwei Wege führen zum Ziel:
```py-run
alter = 31
print("Alter:", alter)
print("Alter: " + str(alter))
```
`str(alter)` erzeugt aus der Zahl einen Text. Die Variable `alter` selbst bleibt eine Zahl.

## Typische Fehler
```py-fehler
print(summe)
summe = 5
```
Ein Name muss einen Wert bekommen, **bevor** du ihn benutzt. Sonst meldet Python einen **NameError**.

## Verstehst du es?
1. Was steht nach `x = 4` und danach `x = x * x` in `x`?
2. Welchen Typ hat `"3.5"`?
3. Was ergibt `"4" + "4"`?

Antworten: 16. `str`, wegen der Anführungszeichen. Der Text `44`.

## Zusammenfassung und weiter
Variablen merken sich Werte, `=` weist zu, jeder Wert hat einen Typ. Als Nächstes lernst du alle Rechenzeichen kennen.

=== l03
## Lernziel
Du rechnest mit allen Operatoren, sagst die Reihenfolge der Auswertung voraus und weißt, wann ein Ergebnis eine Kommazahl ist.

## Die Operatoren
Ein **Operator** ist ein Zeichen, das aus Werten einen neuen Wert macht.

| Zeichen | Bedeutung | `7` und `2` |
|---|---|---|
| `+` | addieren | 9 |
| `-` | subtrahieren | 5 |
| `*` | multiplizieren | 14 |
| `/` | teilen, Ergebnis immer `float` | 3.5 |
| `//` | ganzzahlig teilen, abrunden | 3 |
| `%` | Rest der Ganzzahldivision | 1 |
| `**` | hoch | 49 |

```py-run
print(7 / 2)
print(8 / 2)
print(7 // 2)
print(7 % 2)
print(2 ** 10)
```
Auch `8 / 2` ergibt `4.0`, also eine Kommazahl. Der Punkt zeigt den Typ `float`.

## Ganzzahlig teilen und Rest
Damit verteilst du Dinge in Gruppen oder rechnest Einheiten um:
```py-run
minuten = 135
stunden = minuten // 60
rest = minuten % 60
print(stunden, "Stunden und", rest, "Minuten")
```
Der Rest verrät auch, ob eine Zahl gerade ist: `zahl % 2` ist dann `0`.

Bei negativen Zahlen rundet `//` zur kleineren Zahl hin: `-7 // 2` ergibt `-4`, nicht `-3`.

## Reihenfolge
Wie in der Mathematik: Klammern, dann `**`, dann `*` `/` `//` `%`, zuletzt `+` `-`.
```py-run
print(2 + 3 * 4)
print((2 + 3) * 4)
print(10 - 4 - 3)
```
| Ausdruck | erster Schritt | Ergebnis |
|---|---|---|
| `2 + 3 * 4` | `3 * 4` | 14 |
| `(2 + 3) * 4` | `2 + 3` | 20 |
| `10 - 4 - 3` | `10 - 4` (von links) | 3 |

## Kurzschreibweisen
```py-run
konto = 100
konto += 50
konto -= 30
konto *= 2
print(konto)
```
`konto += 50` bedeutet dasselbe wie `konto = konto + 50`.

## Runden
```py-run
print(round(3.14159, 2))
print(round(2.5), round(3.5))
print(0.1 + 0.2)
```
- `round(wert, stellen)` rundet auf so viele Nachkommastellen.
- Liegt ein Wert genau in der Mitte, rundet Python zur **geraden** Zahl: aus `2.5` wird `2`.
- Kommazahlen werden binär gespeichert. Manche wie `0.1` lassen sich so nicht exakt darstellen, deshalb entstehen winzige Abweichungen. Für die Anzeige rundest du.

## Typische Fehler
```py-fehler
print(10 / 0)
```
Durch null kann man nicht teilen.
```py-run
preis = 2,5
print(preis)
print(type(preis))
```
Kein Absturz, aber falsch: Mit **Komma** entsteht ein Tupel aus zwei Zahlen. Kommazahlen schreibst du im Code mit **Punkt**.

## Verstehst du es?
1. Was ergibt `17 % 5`?
2. Welchen Typ hat `6 / 3`?
3. Was ergibt `4 + 2 ** 3`?

Antworten: 2. `float`. 12, weil zuerst `2 ** 3` gerechnet wird.

## Zusammenfassung und weiter
Nutze `/` für genaue Ergebnisse, `//` und `%` für Aufteilen mit Rest, Klammern für die Reihenfolge. Bisher stehen alle Zahlen fest im Code. Als Nächstes gibt der Mensch sie ein.

=== l04
note: Beim Ausführen wartet das Programm auf deine Eingabe. Tippe unten in das Eingabefeld und bestätige mit Enter.
---
## Lernziel
Du liest Eingaben ein, wandelst sie in Zahlen um und rechnest damit.

## Das Problem
Ein Programm mit festen Werten rechnet immer dasselbe. Nützlich wird es erst, wenn jemand eigene Werte eingeben kann.

## input
```py-run
name = input("Wie heißt du? ")
print("Hallo", name)
```
```eingabe
Mira
```
Ablauf:
1. `input` gibt die Frage aus und **wartet**.
2. Du tippst etwas und drückst Enter.
3. `input` liefert deine Zeile als **Text** zurück. Man sagt: Das ist der **Rückgabewert**.
4. Die Zuweisung speichert ihn in `name`.

Der Text in den Klammern ist die **Eingabeaufforderung**. Er ist frei wählbar. Das Leerzeichen am Ende sorgt dafür, dass die Eingabe nicht an der Frage klebt. In der Ausgabe oben steht hinter der Frage, was eingetippt wurde.

## input liefert immer Text
Auch wenn jemand Ziffern tippt:
```py-run
zahl = input("Zahl: ")
print(zahl + zahl)
print(type(zahl))
```
```eingabe
21
```
`"21" + "21"` hängt zwei Texte aneinander. Zum Rechnen brauchst du eine **Umwandlung**:

| Funktion | Ergebnis | passende Eingabe | scheitert bei |
|---|---|---|---|
| `int(text)` | ganze Zahl | `21`, `-4` | `2.5`, `zwei`, leer |
| `float(text)` | Kommazahl | `2.5`, `21` | `2,5`, `zwei`, leer |

```py-run
zahl = int(input("Zahl: "))
print("Doppelt:", zahl * 2)
```
```eingabe
21
```
`int(input("Zahl: "))` liest man von innen nach außen: zuerst fragen, dann den Text umwandeln, dann speichern.

## Mehrere Eingaben
Jeder Aufruf von `input` liest eine Zeile:
```py-run
laenge = float(input("Länge in m: "))
breite = float(input("Breite in m: "))
print("Fläche:", laenge * breite)
```
```eingabe
2.5
4
```

## Komma oder Punkt
`float` versteht nur den Punkt. Wenn Menschen `2,5` tippen, ersetzt du vorher das Komma:
```py-run
text = input("Preis: ")
preis = float(text.replace(",", "."))
print(preis * 2)
```
```eingabe
2,5
```
`text.replace(",", ".")` erzeugt einen neuen Text, in dem jedes Komma zum Punkt wird.

## Typische Fehler
```py-fehler
alter = int("zwölf")
```
Passt der Text nicht, entsteht ein **ValueError** und das Programm bricht ab. Wie du das abfängst, lernst du in der Lektion über Typumwandlung. Bis dahin gehen wir von passenden Eingaben aus.
```py-fehler
alter = "31"
print(alter + 1)
```
Hier wurde die Umwandlung vergessen.

## Verstehst du es?
1. Welchen Typ liefert `input`?
2. Was passiert bei `float("7")`?
3. Wie liest du zwei ganze Zahlen ein?

Antworten: immer `str`. Es entsteht `7.0`. Mit zwei getrennten Aufrufen von `int(input())`.

## Zusammenfassung und weiter
`input` fragt und liefert Text, `int` und `float` machen daraus Zahlen. Als Nächstes gibst du Ergebnisse sauber formatiert aus.

=== l05
## Lernziel
Du setzt Werte direkt in einen Text ein und legst fest, wie Zahlen aussehen.

## Das Problem
Mit Kommas setzt `print` immer Leerzeichen, auch vor Punkt oder Eurozeichen. Mit `+` musst du jede Zahl mit `str` umwandeln. Beides wird schnell unübersichtlich.

## Der f-String
```py-run
name = "Lea"
alter = 30
print(f"{name} ist {alter} Jahre alt.")
```
- Das `f` direkt vor dem ersten Anführungszeichen schaltet den **f-String** ein.
- In `{ }` steht eine Variable oder eine Rechnung. Eingesetzt wird ihr **Wert**.
- Alles andere bleibt genau so stehen.

```py-run
menge = 3
print(f"Doppelt: {menge * 2}")
print("Ohne f: {menge}")
```
Fehlt das `f`, erscheinen die Klammern wörtlich.

## Zahlen formatieren
Hinter dem Wert folgt ein Doppelpunkt mit einer **Formatangabe**. Der gespeicherte Wert ändert sich nicht, nur seine Darstellung.
```py-run
preis = 3.5
print(f"{preis}")
print(f"{preis:.2f} €")
print(f"{10 / 3:.1f}")
```
| Angabe | Wirkung | `3.5` wird |
|---|---|---|
| `:.0f` | keine Nachkommastelle | `4` |
| `:.2f` | genau zwei Stellen | `3.50` |
| `:8.2f` | zwei Stellen, 8 Zeichen breit | `    3.50` |

## Ausrichten
```py-run
print(f"{'Apfel':<8}|{5:>4}")
print(f"{'Kiwi':<8}|{120:>4}")
```
`<` richtet linksbündig aus, `>` rechtsbündig, die Zahl dahinter ist die Breite. So entstehen Spalten.

## Sonderzeichen
Ein **Backslash** `\` leitet ein Zeichen ein, das man nicht direkt tippen kann.

| Schreibweise | ergibt |
|---|---|
| `\n` | Zeilenumbruch |
| `\t` | Tabulatorabstand |
| `\"` | Anführungszeichen |
| `\\` | Backslash |

```py-run
print("Eins\nZwei")
print("C:\\Daten")
```

## sep und end
```py-run
print(2026, 12, 7, sep="-")
print("Lade", end="")
print("...")
```
`sep` bestimmt, was zwischen den Werten steht. `end` bestimmt, was am Ende kommt. Normal ist das ein Zeilenumbruch.

## Typische Fehler
```py-fehler
preis = "3.5"
print(f"{preis:.2f}")
```
`:.2f` braucht eine Zahl. Aus Text machst du sie mit `float`.

## Wann was?
Für kurze Ausgaben reicht `print("Alter:", alter)`. Sobald Satzzeichen direkt an Werten stehen oder Nachkommastellen zählen, ist der f-String die bessere Wahl.

## Verstehst du es?
1. Was gibt `print(f"{7 / 2:.2f}")` aus?
2. Was passiert ohne das `f`?
3. Wie gibst du zwei Werte ohne Leerzeichen dazwischen aus?

Antworten: `3.50`. Die geschweiften Klammern erscheinen als Text. Mit `sep=""` oder mit einem f-String.

## Zusammenfassung und weiter
f-Strings setzen Werte in Text ein und formatieren sie. Als Nächstes zerlegst und veränderst du Texte.

=== l06
## Lernziel
Du bestimmst die Länge eines Textes, holst einzelne Zeichen und Teile heraus und erzeugst veränderte Kopien.

## Das Problem
Eingaben kommen selten sauber an: Leerzeichen am Rand, falsche Großschreibung, oder du brauchst nur den ersten Buchstaben.

## Länge und Position
```py-run
wort = "Python"
print(len(wort))
print(wort[0])
print(wort[1])
print(wort[-1])
```
`len` liefert die Anzahl der Zeichen. In `[ ]` steht der **Index**, die Position. Python zählt ab **0**.

| Zeichen | P | y | t | h | o | n |
|---|---|---|---|---|---|---|
| Index | 0 | 1 | 2 | 3 | 4 | 5 |
| von hinten | -6 | -5 | -4 | -3 | -2 | -1 |

## Ausschnitte
```py-run
wort = "Python"
print(wort[0:3])
print(wort[2:])
print(wort[:2])
print(wort[::-1])
```
```muster
text[start:ende]
```
Der Ausschnitt beginnt bei `start` und endet **vor** `ende`. Fehlt eine Angabe, geht es vom Anfang oder bis zum Schluss. `[::-1]` läuft rückwärts.

## Methoden
Eine **Methode** ist eine Funktion, die zu einem Wert gehört. Du schreibst sie mit Punkt hinter den Wert.

| Methode | liefert |
|---|---|
| `upper()` | alles groß |
| `lower()` | alles klein |
| `strip()` | ohne Leerzeichen am Anfang und Ende |
| `replace(alt, neu)` | Teile ersetzt |
| `count(teil)` | wie oft der Teil vorkommt |
| `find(teil)` | erste Position, sonst `-1` |

```py-run
eingabe = "  Berlin  "
sauber = eingabe.strip()
print(f"[{sauber}]")
print(sauber.upper())
print(sauber.count("e"))
print(sauber.find("lin"))
```

## Texte ändern sich nicht
```py-run
name = "lea"
name.upper()
print(name)
name = name.upper()
print(name)
```
Ein String ist **unveränderlich**. Methoden liefern eine neue Kopie. Willst du sie behalten, weise sie zu.

## Ist etwas enthalten?
```py-run
mail = "lea@example.org"
print("@" in mail)
print(".de" in mail)
```
`in` liefert `True` oder `False`.

## Typische Fehler
```py-fehler
wort = "Hi"
print(wort[2])
```
`"Hi"` hat nur die Positionen 0 und 1. Der größte gültige Index ist `len(wort) - 1`.

## Verstehst du es?
1. Was ist `"Hallo"[1:3]`?
2. Was liefert `len("a b")`?
3. Warum ändert `text.lower()` allein nichts an `text`?

Antworten: `al`. 3, das Leerzeichen zählt. Weil die Methode eine neue Kopie liefert, die niemand speichert.

## Zusammenfassung und weiter
Index ab 0, Ausschnitte enden vor dem Ende, Methoden liefern Kopien. Als Nächstes vergleichst du Werte und erhältst Wahrheitswerte.
