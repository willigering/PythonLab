=== l07
## Lernziel
Du vergleichst Werte, verknüpfst Bedingungen und verstehst, was `True` und `False` bedeuten.

## Das Problem
Soll ein Programm entscheiden, muss es zuerst eine Frage beantworten können, die nur zwei Antworten hat: ja oder nein.

## Vergleiche
```py-run
alter = 17
print(alter >= 18)
print(alter < 18)
print(alter == 17)
```
Ein Vergleich liefert einen **Wahrheitswert** vom Typ `bool`: `True` (wahr) oder `False` (falsch).

| Zeichen | Frage |
|---|---|
| `==` | gleich? |
| `!=` | ungleich? |
| `<` und `>` | kleiner, größer? |
| `<=` und `>=` | kleiner oder gleich, größer oder gleich? |

`=` speichert, `==` vergleicht. Das ist der häufigste Anfängerfehler.

## Texte vergleichen
```py-run
antwort = "Ja"
print(antwort == "ja")
print(antwort.lower() == "ja")
```
Groß- und Kleinschreibung zählt. Wandle vorher um, wenn sie keine Rolle spielen soll.

## Typen müssen passen
```py-run
print("5" == 5)
print(int("5") == 5)
```
Ein Text ist nie gleich einer Zahl. Es gibt dabei keine Fehlermeldung, nur `False`. Beim Vergleich mit `<` gibt es dagegen einen Fehler:
```py-fehler
print("5" < 7)
```

## Bedingungen verknüpfen
| A | B | `A and B` | `A or B` | `not A` |
|---|---|---|---|---|
| True | True | True | True | False |
| True | False | False | True | False |
| False | True | False | True | True |
| False | False | False | False | True |

```py-run
alter = 20
mitglied = False
print(alter >= 18 and mitglied)
print(alter >= 18 or mitglied)
print(not mitglied)
```
`not` bindet stärker als `and`, und `and` stärker als `or`. Bei gemischten Bedingungen setzt du Klammern.

## Bereiche
```py-run
zahl = 7
print(1 <= zahl <= 10)
```
Das ist die kurze Form von `1 <= zahl and zahl <= 10`.

## Typische Fehler
`antwort == "j" or "ja"` fragt nicht, was man denkt. Rechts vom `or` steht nur der Text `"ja"`, und ein nicht leerer Text gilt als wahr:
```py-run
antwort = "nein"
print(bool(antwort == "j" or "ja"))
print(antwort == "j" or antwort == "ja")
print(antwort in ("j", "ja"))
```
Die erste Zeile ist fälschlich `True`. Jede Seite braucht den vollständigen Vergleich.

## Verstehst du es?
1. Was liefert `3 != 3`?
2. Wann ist `a or b` falsch?
3. Wie prüfst du, ob `x` zwischen 0 und 100 liegt?

Antworten: `False`. Nur wenn beide falsch sind. Mit `0 <= x <= 100`.

## Zusammenfassung und weiter
Vergleiche liefern `bool`, `and`, `or`, `not` verknüpfen. Als Nächstes führt dein Programm abhängig davon unterschiedliche Befehle aus.

=== l08
## Lernziel
Du lässt dein Programm abhängig von Bedingungen unterschiedliche Wege gehen.

## Das Problem
Ein Kino verlangt für Kinder weniger als für Erwachsene. Bisher läuft jede Zeile immer. Du brauchst Zeilen, die nur manchmal laufen.

## if
```py-run
alter = 10
if alter < 12:
    print("Kinderpreis")
    print("Bitte mit Begleitung.")
print("Viel Spaß!")
```
```muster
if bedingung:
    befehle, die nur bei wahr laufen
```
| Teil | Bedeutung |
|---|---|
| `if` | festes Wort: „falls" |
| Bedingung | etwas, das `True` oder `False` ergibt |
| `:` | hier beginnt der Block |
| Einrückung | alle eingerückten Zeilen gehören zum **Block** |

Üblich sind **vier Leerzeichen**. Die letzte Zeile steht wieder links und läuft immer.

## else
```py-run
alter = int(input("Alter: "))
if alter < 12:
    preis = 5
else:
    preis = 9
print(f"Preis: {preis} €")
```
```eingabe
30
```
Genau einer der beiden Blöcke läuft. `else` hat keine eigene Bedingung.

## elif für mehrere Fälle
```py-run
punkte = int(input("Punkte: "))
if punkte >= 90:
    note = "sehr gut"
elif punkte >= 50:
    note = "bestanden"
else:
    note = "nicht bestanden"
print(note)
```
```eingabe
95
```
Python prüft von oben nach unten und nimmt **den ersten** wahren Zweig. Alle weiteren werden übersprungen.

| `punkte` | `>= 90` | `>= 50` | Ergebnis |
|---|---|---|---|
| 95 | wahr | wird nicht geprüft | sehr gut |
| 60 | falsch | wahr | bestanden |
| 20 | falsch | falsch | nicht bestanden |

Stünde `punkte >= 50` oben, bekäme auch 95 nur „bestanden". Prüfe die strengste Bedingung zuerst.

## Mehrere if oder elif?
Mehrere einzelne `if` werden **alle** geprüft. Eine `if`/`elif`-Kette wählt höchstens einen Zweig. Brauchst du genau eine Antwort, nimm `elif`.

## Verschachteln
```py-run
angemeldet = True
admin = False
if angemeldet:
    if admin:
        print("Verwaltung")
    else:
        print("Startseite")
else:
    print("Bitte anmelden")
```
Jede Ebene wird um weitere vier Leerzeichen eingerückt.

## Typische Fehler
```py-fehler
if 3 > 2:
print("ja")
```
Nach dem Doppelpunkt muss ein eingerückter Block folgen.
```py-fehler
x = 1
if x = 1:
    print("eins")
```
Zum Vergleichen braucht es `==`.

## Verstehst du es?
1. Wie viele Zweige einer Kette laufen höchstens?
2. Woran erkennt Python das Ende eines Blocks?
3. Braucht eine Kette ein `else`?

Antworten: einer. An der Einrückung, die wieder zurückgeht. Nein, dann passiert bei keinem Treffer nichts.

## Zusammenfassung und weiter
`if`, `elif`, `else` wählen einen Weg, die Einrückung markiert den Block. Als Nächstes wiederholst du Befehle.

=== l09
## Lernziel
Du wiederholst Befehle, solange eine Bedingung gilt, und weißt, wie eine Schleife sicher endet.

## Das Problem
Du willst so lange nach dem Passwort fragen, bis es stimmt. Wie oft das ist, weiß vorher niemand.

## while
```py-run
zahl = 1
while zahl <= 3:
    print("Durchgang", zahl)
    zahl += 1
print("Fertig")
```
```muster
while bedingung:
    befehle
```
Python prüft die Bedingung. Ist sie wahr, läuft der Block, dann wird **erneut geprüft**.

| Prüfung | `zahl` | wahr? | Ausgabe | `zahl` danach |
|---|---|---|---|---|
| 1 | 1 | ja | Durchgang 1 | 2 |
| 2 | 2 | ja | Durchgang 2 | 3 |
| 3 | 3 | ja | Durchgang 3 | 4 |
| 4 | 4 | nein | | |

Drei Dinge gehören dazu: ein **Startwert**, eine **Bedingung** und eine **Änderung**, die die Bedingung irgendwann falsch macht. Fehlt die Änderung, entsteht eine **Endlosschleife**. Mit dem Stopp-Knopf brichst du sie ab.

## Wiederholen bis zur richtigen Eingabe
```py-run
passwort = input("Passwort: ")
while passwort != "geheim":
    print("Falsch.")
    passwort = input("Passwort: ")
print("Willkommen!")
```
```eingabe
1234
hallo
geheim
```

## Summieren
```py-run
summe = 0
zahl = int(input("Zahl (0 beendet): "))
while zahl != 0:
    summe += zahl
    zahl = int(input("Zahl (0 beendet): "))
print("Summe:", summe)
```
```eingabe
4
6
0
```
`summe` steht **vor** der Schleife. Stünde `summe = 0` darin, finge sie in jedem Durchgang von vorn an.

## break und continue
```py-run
while True:
    wort = input("Wort: ")
    if wort == "ende":
        break
    if wort == "":
        continue
    print(wort.upper())
print("Tschüss")
```
```eingabe
hallo

ende
```
- `break` verlässt die Schleife sofort.
- `continue` überspringt den Rest des Durchgangs und prüft neu.
- `while True` läuft, bis ein `break` kommt.

## Typische Fehler
Die Änderung ist falsch eingerückt und liegt außerhalb der Schleife. Dann ändert sich in der Schleife nichts. Prüfe immer: Welche Zeile macht die Bedingung irgendwann falsch?

## Wann while, wann for?
`while` nimmst du, wenn die Anzahl der Durchgänge offen ist. Steht sie fest, ist die `for`-Schleife der nächsten Lektion kürzer.

## Verstehst du es?
1. Wie oft läuft `while False:`?
2. Was macht `break`?
3. Welche Zahl gibt die erste Schleife oben zuletzt aus?

Antworten: nie. Es beendet die Schleife. 3.

## Zusammenfassung und weiter
`while` wiederholt, solange die Bedingung gilt. Als Nächstes zählst du mit `for` und `range`.

=== l10
## Lernziel
Du wiederholst eine bekannte Anzahl von Malen und läufst durch die Zeichen eines Textes.

## for mit range
```py-run
for i in range(3):
    print("Runde", i)
```
```muster
for variable in folge:
    befehle
```
Die **Laufvariable** (hier `i`, frei wählbar) bekommt nacheinander jeden Wert der Folge. `range(3)` liefert 0, 1, 2: drei Werte, die 3 selbst nicht.

| Aufruf | Werte |
|---|---|
| `range(4)` | 0, 1, 2, 3 |
| `range(1, 5)` | 1, 2, 3, 4 |
| `range(0, 10, 3)` | 0, 3, 6, 9 |
| `range(5, 0, -1)` | 5, 4, 3, 2, 1 |

Der zweite Wert ist die Grenze und gehört **nicht** dazu. Der dritte ist die Schrittweite.

## Summe in der Schleife
```py-run
n = int(input("Bis: "))
summe = 0
for zahl in range(1, n + 1):
    summe += zahl
    print(zahl, summe)
print("Ergebnis:", summe)
```
```eingabe
4
```
Die Ausgabe zeigt jeden Durchgang: links die Zahl, rechts die Summe bisher. `n + 1`, damit `n` selbst dazugehört.

## Durch einen Text laufen
```py-run
for zeichen in "Hi!":
    print(zeichen)
```

## Schleifen in Schleifen
```py-run
for zeile in range(1, 4):
    for spalte in range(zeile):
        print("*", end="")
    print()
```
Die innere Schleife läuft in **jedem** Durchgang der äußeren vollständig. `end=""` hält die Sterne in einer Zeile, das `print()` danach beendet sie.

| `zeile` | innere Durchgänge | Ausgabe |
|---|---|---|
| 1 | 1 | `*` |
| 2 | 2 | `**` |
| 3 | 3 | `***` |

Kürzer geht es mit `"*" * zeile`, denn ein Text mal eine Zahl wiederholt ihn.

## Typische Fehler
```py-fehler
for i in 5:
    print(i)
```
Eine Zahl ist keine Folge. Gemeint ist `range(5)`.

`range(1, 10)` endet bei 9. Dieser Fehler um eins ist sehr häufig.

## Verstehst du es?
1. Wie oft läuft `for i in range(2, 6):`?
2. Welche Werte liefert `range(3, 0, -1)`?
3. Wann ist `while` besser?

Antworten: viermal. 3, 2, 1. Wenn vorher nicht feststeht, wie oft wiederholt wird.

## Zusammenfassung und weiter
`for` läuft über eine Folge, `range` erzeugt Zahlenfolgen. Als Nächstes sicherst du Eingaben ab und wandelst Typen gezielt um.

=== l28
## Lernziel
Du wandelst Werte gezielt zwischen den Typen um, kennst die Grenzen jeder Umwandlung und fängst falsche Eingaben ab.

## Das Problem
`input` liefert Text. Zum Rechnen brauchst du Zahlen. Und Menschen tippen auch mal `zwei` oder `2,5`. Ohne Vorsorge bricht dein Programm ab.

## Zwei Arten der Umwandlung
**Automatisch:** Rechnet Python mit `int` und `float`, wird das Ergebnis von selbst `float`.
```py-run
ergebnis = 3 + 0.5
print(ergebnis, type(ergebnis))
```
**Ausdrücklich:** Du rufst eine Umwandlungsfunktion auf. Zwischen Text und Zahl geschieht nie etwas von selbst.

| Funktion | macht daraus | Beispiel | Ergebnis |
|---|---|---|---|
| `int(x)` | ganze Zahl | `int("42")` | `42` |
| `float(x)` | Kommazahl | `float("2.5")` | `2.5` |
| `str(x)` | Text | `str(42)` | `"42"` |
| `bool(x)` | Wahrheitswert | `bool("")` | `False` |

Die Umwandlung liefert einen **neuen** Wert. Das Original bleibt, wie es war.

## int schneidet ab, round rundet
```py-run
print(int(3.9))
print(int(-3.9))
print(round(3.9))
print(round(2.5))
```
| Wert | `int` | `round` |
|---|---|---|
| 3.9 | 3 | 4 |
| -3.9 | -3 | -4 |
| 2.5 | 2 | 2 |

`int` schneidet alles hinter dem Punkt ab, in Richtung null. `round` rundet zur nächsten ganzen Zahl, genau in der Mitte zur geraden.

## Text mit Kommazahl
```py-fehler
print(int("3.5"))
```
`int` versteht nur Text, der eine ganze Zahl ist. Der Weg führt über `float`:
```py-run
print(int(float("3.5")))
```

## Was ist wahr?
```py-run
print(bool(0), bool(7))
print(bool(""), bool("False"))
```
Die Zahl 0 und der leere Text sind falsch, alles andere ist wahr. Auch der Text `"False"` ist nicht leer und damit wahr. Prüfe Antworten deshalb durch Vergleich: `antwort == "ja"`.

## Zahlensysteme
```py-run
print(int("1010", 2))
print(int("ff", 16))
print(bin(10))
print(hex(255))
```
Das zweite Argument von `int` nennt die Basis: 2 für binär, 16 für hexadezimal. `bin` und `hex` gehen den Rückweg und liefern Text mit den Vorsätzen `0b` und `0x`. Das brauchst du bei IP-Adressen und Masken.

## Zeichen und Zahl
```py-run
print(ord("A"))
print(chr(66))
```
`ord` liefert die Nummer eines Zeichens, `chr` das Zeichen zu einer Nummer. `int("A")` wäre dagegen ein Fehler.

## Falsche Eingaben abfangen: try und except
```py-run
text = input("Alter: ")
try:
    alter = int(text)
    print("Nächstes Jahr:", alter + 1)
except ValueError:
    print("Das ist keine ganze Zahl:", text)
```
```eingabe
zwölf
```
```muster
try:
    etwas, das schiefgehen kann
except FehlerName:
    was dann passieren soll
```
1. Python versucht den Block unter `try`.
2. Entsteht ein `ValueError`, springt es **sofort** in den Block unter `except`. Die restlichen Zeilen im `try` laufen nicht.
3. Geht alles gut, wird `except` übersprungen.

Ein Fehler, der so abgefangen werden kann, heißt **Ausnahme** (Exception).

## Nachfragen, bis es passt
```py-run
while True:
    try:
        anzahl = int(input("Anzahl: "))
        break
    except ValueError:
        print("Bitte eine ganze Zahl.")
print("Verstanden:", anzahl)
```
```eingabe
viele
2.5
3
```
`break` wird nur erreicht, wenn `int` ohne Fehler durchlief.

## Welcher Weg wann?
| Situation | Mittel |
|---|---|
| Wert ist sicher eine Zahl | `int` oder `float` direkt |
| Wert kommt von einem Menschen | `try` mit `except ValueError` |
| deutsches Komma möglich | vorher `replace(",", ".")` |
| Zahl in Text einsetzen | f-String |

Nur Ziffern prüfen mit `text.isdigit()` geht auch, lehnt aber `-5` und `2.5` ab. `try` ist deshalb meist die bessere Wahl.

## Typische Fehler
- Ein `except:` ohne Fehlernamen fängt auch Tippfehler im eigenen Programm ab und versteckt sie.
- Nach einem Fehler hat die Variable **keinen** neuen Wert. Rechne nur dort weiter, wo die Umwandlung geklappt hat.

## Verstehst du es?
1. Was liefert `int(7.8)`?
2. Ist `bool("0")` wahr?
3. Welchen Fehler löst `float("2,5")` aus?

Antworten: 7. Ja, der Text ist nicht leer. `ValueError`.

## Zusammenfassung und weiter
Wandle ausdrücklich um, unterscheide Abschneiden und Runden, sichere Eingaben mit `try` ab. Als Nächstes sammelst du viele Werte in einer **Liste**.

=== l11
## Lernziel
Du speicherst viele Werte in einer Liste, greifst auf einzelne zu und gehst alle durch.

## Das Problem
Für 30 Noten willst du nicht 30 Variablen anlegen und 30 Zeilen schreiben.

## Eine Liste
```py-run
farben = ["rot", "gelb", "blau"]
print(farben)
print(farben[0])
print(farben[-1])
print(len(farben))
```
Eine **Liste** ist eine geordnete Sammlung. Eckige Klammern umschließen sie, Kommas trennen die **Elemente**.

| Index | 0 | 1 | 2 |
|---|---|---|---|
| Wert | rot | gelb | blau |

Wie beim Text beginnt der Index bei 0.

## Ändern
Anders als ein Text ist eine Liste **veränderlich**:
```py-run
farben = ["rot", "gelb", "blau"]
farben[1] = "grün"
print(farben)
```

## Alle durchgehen
```py-run
preise = [3, 5, 2]
summe = 0
for preis in preise:
    summe += preis
print("Summe:", summe)
```
| Durchgang | `preis` | `summe` danach |
|---|---|---|
| 1 | 3 | 3 |
| 2 | 5 | 8 |
| 3 | 2 | 10 |

Brauchst du auch die Position:
```py-run
for nummer, farbe in enumerate(["rot", "gelb"], start=1):
    print(nummer, farbe)
```
`enumerate` liefert Paare aus Nummer und Element.

## Fertige Helfer
```py-run
noten = [2, 1, 4, 3]
print(sum(noten), min(noten), max(noten))
print(sum(noten) / len(noten))
print(sorted(noten))
print(noten)
```
`sorted` liefert eine sortierte **Kopie**, die Liste selbst bleibt.

## Ausschnitte und Enthaltensein
```py-run
zahlen = [10, 20, 30, 40]
print(zahlen[1:3])
print(30 in zahlen)
```

## Typische Fehler
```py-fehler
farben = ["rot", "gelb"]
print(farben[2])
```
Bei zwei Elementen gibt es nur Index 0 und 1.

Eine leere Liste `[]` hat die Länge 0. Einen Durchschnitt darfst du dann nicht bilden, sonst teilst du durch null.

## Verstehst du es?
1. Welcher Index hat das letzte von fünf Elementen?
2. Ändert `sorted` die Liste?
3. Was liefert `len([[1, 2], [3]])`?

Antworten: 4, oder -1. Nein. 2, denn die Liste enthält zwei Listen.

## Zusammenfassung und weiter
Listen sammeln Werte, `for` geht sie durch. Als Nächstes fügst du Elemente hinzu, entfernst sie und zerlegst Texte in Listen.

=== l12
## Lernziel
Du fügst Elemente hinzu und entfernst sie, sortierst, zerlegst eine Textzeile und setzt sie wieder zusammen.

## Wachsen und schrumpfen
```py-run
einkauf = []
einkauf.append("Brot")
einkauf.append("Käse")
einkauf.insert(0, "Milch")
print(einkauf)
einkauf.remove("Brot")
letztes = einkauf.pop()
print(einkauf, letztes)
```
| Methode | Wirkung | Rückgabe |
|---|---|---|
| `append(x)` | hängt hinten an | nichts |
| `insert(i, x)` | fügt vor Position `i` ein | nichts |
| `remove(x)` | entfernt das erste `x` | nichts |
| `pop(i)` | entfernt Position `i`, ohne Zahl die letzte | das Element |
| `sort()` | sortiert die Liste selbst | nichts |
| `reverse()` | dreht die Reihenfolge um | nichts |

## Eingaben sammeln
```py-run
namen = []
name = input("Name (leer beendet): ")
while name != "":
    namen.append(name)
    name = input("Name (leer beendet): ")
print(len(namen), "Namen:", namen)
```
```eingabe
Ali
Bea

```

## Text zerlegen: split
```py-run
zeile = "3 7 12"
teile = zeile.split()
print(teile)
zahlen = []
for teil in teile:
    zahlen.append(int(teil))
print(sum(zahlen))
```
`split()` trennt an Leerzeichen und liefert **Texte**. Zum Rechnen wandelst du jeden um. Mit `split(";")` trennst du an einem anderen Zeichen.

## Zusammensetzen: join
```py-run
woerter = ["eins", "zwei", "drei"]
print(", ".join(woerter))
print("-".join(woerter))
```
Vor dem Punkt steht das Trennzeichen, in den Klammern die Liste. Alle Elemente müssen Texte sein.

## Zwei Namen, eine Liste
```py-run
a = [1, 2]
b = a
b.append(3)
print(a)
c = a.copy()
c.append(4)
print(a, c)
```
`b = a` erzeugt **keine** Kopie. Beide Namen zeigen auf dieselbe Liste. Eine eigene Liste bekommst du mit `copy()`.

## Typische Fehler
```py-run
zahlen = [3, 1, 2]
zahlen = zahlen.sort()
print(zahlen)
```
`sort` ändert die Liste und gibt nichts zurück. `None` ist Pythons Wert für „nichts". Richtig ist `zahlen.sort()` allein oder `zahlen = sorted(zahlen)`.
```py-fehler
[1, 2].remove(5)
```
Was nicht da ist, kann nicht entfernt werden. Prüfe vorher mit `in`.

## Verstehst du es?
1. Was liefert `"a;b;c".split(";")`?
2. Was gibt `pop()` zurück?
3. Wie sortierst du absteigend?

Antworten: die Liste mit `a`, `b`, `c`. Das entfernte letzte Element. Mit `sort(reverse=True)`.

## Zusammenfassung und weiter
Listen wachsen mit `append`, Texte werden mit `split` zu Listen und mit `join` wieder zu Text. Als Nächstes findest du Werte über Namen statt über Positionen: **Dictionaries**.
