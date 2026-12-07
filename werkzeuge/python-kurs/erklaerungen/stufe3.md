=== l13
## Lernziel
Du speicherst Paare aus Schlüssel und Wert und findest Werte über ihren Namen.

## Das Problem
Zu jedem Namen gehört eine Telefonnummer. Mit zwei Listen müsstest du erst die Position suchen und hoffen, dass beide zusammenpassen.

## Das Dictionary
```py-run
telefon = {"Ali": "0151", "Bea": "0170"}
print(telefon["Bea"])
print(len(telefon))
```
```muster
{schluessel: wert, schluessel: wert}
```
Ein **Dictionary** (Wörterbuch) ordnet jedem **Schlüssel** genau einen **Wert** zu. Geschweifte Klammern umschließen es, ein Doppelpunkt verbindet das Paar. Zum Nachschlagen steht der Schlüssel in `[ ]`.

| Schlüssel | Wert |
|---|---|
| `"Ali"` | `"0151"` |
| `"Bea"` | `"0170"` |

Schlüssel sind eindeutig. Meist sind es Texte oder Zahlen.

## Ändern, ergänzen, löschen
```py-run
bestand = {"Apfel": 3}
bestand["Birne"] = 5
bestand["Apfel"] += 2
del bestand["Birne"]
print(bestand)
```
Gibt es den Schlüssel schon, wird der Wert ersetzt. Sonst entsteht ein neues Paar.

## Fehlende Schlüssel
```py-fehler
bestand = {"Apfel": 3}
print(bestand["Kiwi"])
```
Zwei sichere Wege:
```py-run
bestand = {"Apfel": 3}
if "Kiwi" in bestand:
    print(bestand["Kiwi"])
else:
    print("nicht vorhanden")
print(bestand.get("Kiwi", 0))
```
`in` prüft die **Schlüssel**. `get` liefert beim Fehlen den angegebenen Ersatzwert.

## Alle durchgehen
```py-run
preise = {"Brot": 3, "Milch": 1}
for artikel, preis in preise.items():
    print(f"{artikel}: {preis} €")
print(sum(preise.values()))
```
`items()` liefert Paare, `keys()` die Schlüssel, `values()` die Werte.

## Zählen
```py-run
anzahl = {}
for buchstabe in "anna":
    anzahl[buchstabe] = anzahl.get(buchstabe, 0) + 1
print(anzahl)
```
| Buchstabe | vorher | danach |
|---|---|---|
| a | fehlt, also 0 | a: 1 |
| n | fehlt, also 0 | n: 1 |
| n | 1 | n: 2 |
| a | 1 | a: 2 |

## Liste oder Dictionary?
Liste, wenn die Reihenfolge zählt oder du alles nacheinander brauchst. Dictionary, wenn du zu einem Namen den passenden Wert suchst.

## Typische Fehler
`bestand[0]` meint nicht das erste Paar, sondern den Schlüssel `0`.

## Verstehst du es?
1. Was passiert bei `d["a"] = 1`, wenn `"a"` schon existiert?
2. Was liefert `{}.get("x")`?
3. Womit gehst du Schlüssel und Werte gemeinsam durch?

Antworten: Der alte Wert wird ersetzt. `None`. Mit `items()`.

## Zusammenfassung und weiter
Dictionaries finden Werte über Schlüssel. Als Nächstes lernst du zwei weitere Sammlungen kennen: Tupel und Mengen.

=== l14
## Lernziel
Du nutzt Tupel für zusammengehörende feste Werte und Mengen für Sammlungen ohne Doppelte.

## Tupel
```py-run
punkt = (3, 5)
x, y = punkt
print(punkt[0])
print(x + y)
```
Ein **Tupel** ist wie eine Liste, aber **unveränderlich**. Runde Klammern, Kommas dazwischen. `x, y = punkt` heißt **Entpacken**: Jeder Name bekommt ein Element.
```py-fehler
punkt = (3, 5)
punkt[0] = 4
```
Das ist gewollt: Eine Koordinate oder ein Datum soll nicht versehentlich geändert werden.

Entpacken tauscht auch zwei Werte:
```py-run
a, b = 1, 2
a, b = b, a
print(a, b)
```
Ein Tupel mit nur einem Element braucht ein Komma: `(5,)`.

## Mengen
```py-run
namen = ["Ali", "Bea", "Ali"]
eindeutig = set(namen)
print(len(eindeutig))
print(sorted(eindeutig))
```
Eine **Menge** (`set`) enthält jedes Element nur einmal und hat **keine feste Reihenfolge**. Deshalb gibt es keinen Index. Für eine stabile Ausgabe sortierst du sie.

Eine leere Menge schreibst du `set()`, denn `{}` ist ein leeres Dictionary.

## Mengen vergleichen
```py-run
montag = {"Ali", "Bea", "Cem"}
dienstag = {"Bea", "Dana"}
print(sorted(montag & dienstag))
print(sorted(montag | dienstag))
print(sorted(montag - dienstag))
```
| Zeichen | Name | Bedeutung |
|---|---|---|
| `&` | Schnittmenge | in beiden |
| `\|` | Vereinigung | in mindestens einer |
| `-` | Differenz | nur in der ersten |
| `^` | symmetrische Differenz | in genau einer |

`add` fügt hinzu, `discard` entfernt ohne Fehler, falls nichts da ist.

## Welche Sammlung wann?
| Sammlung | geordnet | änderbar | Doppelte | typisch |
|---|---|---|---|---|
| Liste | ja | ja | ja | Einkaufsliste |
| Tupel | ja | nein | ja | Koordinate |
| Menge | nein | ja | nein | Teilnehmer ohne Doppelte |
| Dictionary | nach Einfügen | ja | Schlüssel nein | Telefonbuch |

## Typische Fehler
```py-fehler
x, y = (1, 2, 3)
```
Beim Entpacken müssen Anzahl der Namen und Elemente übereinstimmen.

## Verstehst du es?
1. Wie viele Elemente hat `set("anna")`?
2. Kann man an ein Tupel anhängen?
3. Was liefert `{1, 2} & {2, 3}`?

Antworten: 2, nämlich a und n. Nein. Die Menge mit der 2.

## Zusammenfassung und weiter
Tupel sind fest, Mengen kennen keine Doppelten. Als Nächstes gibst du Programmteilen eigene Namen: **Funktionen**.

=== l15
## Lernziel
Du schreibst eigene Funktionen mit Parametern und rufst sie mehrfach auf.

## Das Problem
Dieselben fünf Zeilen stehen an drei Stellen. Änderst du eine, vergisst du leicht die anderen.

## Definieren und aufrufen
```py-run
def begruessen():
    print("Hallo!")
    print("Schön, dich zu sehen.")

print("Start")
begruessen()
begruessen()
```
```muster
def funktionsname(parameter):
    befehle
```
| Teil | Bedeutung |
|---|---|
| `def` | festes Wort: „ich definiere" |
| Name | frei wählbar, klein, am besten ein Tätigkeitswort |
| `( )` | Platz für Parameter |
| `:` und Einrückung | der **Funktionsrumpf** |

Die **Definition** führt nichts aus. Sie merkt sich nur die Befehle. Erst der **Aufruf** `begruessen()` startet sie. Deshalb erscheint „Start" zuerst.

## Der Ablauf eines Aufrufs
1. Python springt in die Funktion.
2. Es führt den Rumpf aus.
3. Es kehrt zur Zeile nach dem Aufruf zurück.

## Parameter
```py-run
def gruss(name, mal):
    for i in range(mal):
        print("Hallo", name)

gruss("Ali", 2)
gruss("Bea", 1)
```
**Parameter** sind die Namen in der Definition. **Argumente** sind die Werte beim Aufruf. Die Zuordnung geschieht nach der Reihenfolge.

| Aufruf | `name` | `mal` |
|---|---|---|
| `gruss("Ali", 2)` | `"Ali"` | 2 |
| `gruss("Bea", 1)` | `"Bea"` | 1 |

Du kannst die Namen auch nennen, dann ist die Reihenfolge egal: `gruss(mal=2, name="Ali")`.

## Funktionen rufen Funktionen
```py-run
def linie():
    print("-" * 10)

def titel(text):
    linie()
    print(text)
    linie()

titel("Menü")
```

## Typische Fehler
```py-fehler
hallo()

def hallo():
    print("Hi")
```
Die Definition muss **vor** dem Aufruf ausgeführt worden sein.
```py-fehler
def quadrat(x):
    print(x * x)

quadrat()
```
Ein Argument fehlt.

Ohne Klammern wird nicht aufgerufen: `begruessen` allein tut nichts.

## Verstehst du es?
1. Was passiert bei einer Definition ohne Aufruf?
2. Wie heißen die Werte beim Aufruf?
3. Wo geht es nach der Funktion weiter?

Antworten: nichts Sichtbares. Argumente. In der Zeile nach dem Aufruf.

## Zusammenfassung und weiter
Funktionen bündeln Befehle unter einem Namen. Als Nächstes liefern sie Ergebnisse zurück.

=== l16
## Lernziel
Du gibst mit `return` Ergebnisse zurück, verwendest sie weiter und setzt Standardwerte.

## Das Problem
Eine Funktion, die ihr Ergebnis nur ausgibt, hilft nicht beim Weiterrechnen.

## return
```py-run
def quadrat(x):
    return x * x

ergebnis = quadrat(4)
print(ergebnis + 1)
print(quadrat(2) + quadrat(3))
```
`return` beendet die Funktion und **gibt einen Wert zurück**. Der Aufruf steht danach für diesen Wert, so als stünde dort die Zahl.

## print ist nicht return
```py-run
def zeigen(x):
    print(x * 2)

wert = zeigen(5)
print(wert)
```
`zeigen` schreibt `10` auf den Bildschirm, gibt aber nichts zurück. `wert` ist deshalb `None`.

| | `print` | `return` |
|---|---|---|
| Wer sieht den Wert? | der Mensch | das Programm |
| Weiterrechnen möglich? | nein | ja |
| Beendet die Funktion? | nein | ja |

## Mehrere Ausgänge
```py-run
def bewertung(punkte):
    if punkte >= 50:
        return "bestanden"
    return "nicht bestanden"

print(bewertung(60))
print(bewertung(10))
```
Nach einem `return` läuft keine weitere Zeile der Funktion. Deshalb braucht es hier kein `else`.

## Mehrere Werte
```py-run
def min_und_max(zahlen):
    return min(zahlen), max(zahlen)

klein, gross = min_und_max([4, 9, 1])
print(klein, gross)
```
Python gibt ein Tupel zurück, das du entpackst.

## Standardwerte
```py-run
def preis(netto, steuer=19):
    return netto * (100 + steuer) / 100

print(preis(100))
print(preis(100, 7))
print(preis(netto=50, steuer=0))
```
Fehlt das Argument, gilt der **Standardwert**. Parameter mit Standardwert stehen hinter denen ohne.

## Typische Fehler
```py-run
def summe(zahlen):
    gesamt = 0
    for z in zahlen:
        gesamt += z
        return gesamt

print(summe([1, 2, 3]))
```
Kein Absturz, aber falsch: `return` steht **in** der Schleife und beendet die Funktion nach dem ersten Durchgang. Es muss auf der Höhe von `for` stehen.

Verwende keine Liste als Standardwert (`def f(x=[])`): Sie würde zwischen den Aufrufen erhalten bleiben. Nimm `None` und lege die Liste in der Funktion an.

## Verstehst du es?
1. Was liefert eine Funktion ohne `return`?
2. Läuft Code nach `return` noch?
3. Was ergibt `preis(10, 0)`?

Antworten: `None`. Nein. 10.0.

## Zusammenfassung und weiter
`return` liefert Ergebnisse, Standardwerte machen Argumente freiwillig. Als Nächstes klärst du, wo eine Variable sichtbar ist.

=== l17
## Lernziel
Du weißt, welche Variablen eine Funktion sieht und welche sie ändern kann.

## Das Problem
Du änderst in einer Funktion eine Variable, und draußen bleibt alles beim Alten.

## Lokale Variablen
```py-run
def rechnen():
    ergebnis = 42
    return ergebnis

print(rechnen())
```
Eine Variable, die in einer Funktion entsteht, ist **lokal**. Sie lebt nur während des Aufrufs:
```py-fehler
def rechnen():
    ergebnis = 42

rechnen()
print(ergebnis)
```

## Globale Variablen
Variablen außerhalb jeder Funktion sind **global**. Eine Funktion kann sie lesen:
```py-run
steuer = 19

def brutto(netto):
    return netto * (100 + steuer) / 100

print(brutto(100))
```

## Zuweisen erzeugt eine lokale Variable
```py-run
punkte = 10

def aendern():
    punkte = 99
    print("innen:", punkte)

aendern()
print("außen:", punkte)
```
| Ort | `punkte` |
|---|---|
| außen, vor dem Aufruf | 10 |
| innen, eigene Variable | 99 |
| außen, nach dem Aufruf | 10 |

Beide heißen gleich, sind aber zwei verschiedene Variablen. Den Bereich, in dem ein Name gilt, nennt man **Gültigkeitsbereich** (Scope).
```py-fehler
zaehler = 0

def hoch():
    zaehler = zaehler + 1

hoch()
```
Weil in der Funktion zugewiesen wird, ist `zaehler` dort lokal, und rechts hat er noch keinen Wert.

## Der saubere Weg
```py-run
def hoch(zaehler):
    return zaehler + 1

zaehler = 0
zaehler = hoch(zaehler)
zaehler = hoch(zaehler)
print(zaehler)
```
Werte hinein über Parameter, Ergebnisse heraus über `return`.

## global
```py-run
zaehler = 0

def hoch():
    global zaehler
    zaehler += 1

hoch()
print(zaehler)
```
`global` erlaubt das Ändern. Nutze es sparsam: Man sieht dem Aufruf nicht an, was er verändert.

## Listen sind ein Sonderfall
```py-run
def ergaenzen(liste):
    liste.append("neu")

dinge = ["alt"]
ergaenzen(dinge)
print(dinge)
```
Der Parameter zeigt auf **dieselbe** Liste. Veränderst du ihren Inhalt, sieht man das draußen.

## Typische Fehler
Du verlässt dich darauf, dass eine Funktion eine äußere Zahl ändert. Gib das Ergebnis zurück und weise es zu.

## Verstehst du es?
1. Wie lange lebt eine lokale Variable?
2. Kann eine Funktion eine globale Variable lesen?
3. Wie bekommst du ein Ergebnis heraus?

Antworten: bis der Aufruf endet. Ja. Mit `return`.

## Zusammenfassung und weiter
Lokal bleibt lokal. Als Nächstes vertiefst du den Umgang mit Fehlern.

=== l18
## Lernziel
Du behandelst verschiedene Ausnahmen passend, nutzt `else` und `finally` und löst selbst Fehler aus.

## Was du schon kannst
In der Lektion über Typumwandlung hast du `try` und `except ValueError` benutzt. Jetzt kommt der Rest dazu.

## Mehrere Fehlerarten
```py-run
a = input("a: ")
b = input("b: ")
try:
    print(int(a) / int(b))
except ValueError:
    print("Bitte nur ganze Zahlen.")
except ZeroDivisionError:
    print("Durch 0 geht nicht.")
```
```eingabe
8
0
```
Python nimmt den **ersten passenden** `except`-Block.

| Fehlerart | entsteht zum Beispiel bei |
|---|---|
| `ValueError` | `int("x")` |
| `ZeroDivisionError` | `1 / 0` |
| `IndexError` | Position fehlt in Liste oder Text |
| `KeyError` | Schlüssel fehlt im Dictionary |
| `TypeError` | `"a" + 1` |
| `FileNotFoundError` | Datei gibt es nicht |

## Die Meldung lesen
```py-run
try:
    int("x")
except ValueError as fehler:
    print("Grund:", fehler)
```
Mit `as name` bekommst du die Ausnahme als Wert.

## else und finally
```py-run
text = "12"
try:
    zahl = int(text)
except ValueError:
    print("keine Zahl")
else:
    print("gelesen:", zahl)
finally:
    print("Ende der Prüfung")
```
| Block | läuft |
|---|---|
| `try` | immer, bis zum ersten Fehler |
| `except` | nur bei passendem Fehler |
| `else` | nur ohne Fehler |
| `finally` | in jedem Fall |

## Selbst einen Fehler auslösen
```py-run
def setze_alter(alter):
    if alter < 0:
        raise ValueError("Alter darf nicht negativ sein")
    return alter

try:
    setze_alter(-1)
except ValueError as fehler:
    print(fehler)
```
`raise` bricht an dieser Stelle ab und meldet den Fehler an den Aufrufer. So meldet eine Funktion, dass sie mit dem Wert nichts anfangen kann.

## Vorher prüfen oder abfangen?
Was sich leicht prüfen lässt, prüfst du mit `if` (teilen durch null, Schlüssel vorhanden). Was sich schwer vorhersagen lässt (ist dieser Text eine Zahl, lässt sich die Datei öffnen), fängst du mit `try` ab.

## Typische Fehler
- Ein nacktes `except:` verschluckt auch Programmierfehler wie falsch geschriebene Namen.
- Ein riesiger `try`-Block lässt offen, welche Zeile gescheitert ist. Halte ihn klein.

## Die Fehlermeldung ist ein Wegweiser
Bei einem Absturz zeigt Python die Zeile und in der letzten Zeile Art und Grund. Lies von unten.

## Verstehst du es?
1. Wann läuft `else`?
2. Welche Ausnahme entsteht bei `[1][5]`?
3. Was macht `raise`?

Antworten: wenn im `try` kein Fehler auftrat. `IndexError`. Es löst eine Ausnahme aus.

## Zusammenfassung und weiter
Fang gezielt ab, was du erwartest. Als Nächstes nutzt du fertige Funktionen aus **Modulen**.

=== l19
## Lernziel
Du bindest Module ein und nutzt Funktionen aus `math` und `random`.

## Das Problem
Wurzeln ziehen oder würfeln musst du nicht selbst programmieren. Python bringt dafür fertige Sammlungen mit.

## Importieren
Ein **Modul** ist eine Datei mit fertigen Funktionen und Werten. `import` macht es verfügbar.
```py-run
import math

print(math.sqrt(16))
print(math.pi)
print(math.floor(3.7), math.ceil(3.2))
```
Du schreibst `modul.name`. So bleibt sichtbar, woher etwas kommt.

| Aufruf | liefert |
|---|---|
| `math.sqrt(x)` | Quadratwurzel |
| `math.floor(x)` | nächste ganze Zahl darunter |
| `math.ceil(x)` | nächste ganze Zahl darüber |
| `math.pi` | Kreiszahl, ohne Klammern, es ist ein Wert |

## Aufrunden in der Praxis
```py-run
import math

gaeste = 23
plaetze_je_tisch = 6
print(math.ceil(gaeste / plaetze_je_tisch))
```
23 durch 6 sind 3,83 Tische. Nur mit vier Tischen hat jeder Platz.

## Einzelne Namen holen
```py-run
from math import sqrt

print(sqrt(81))
```
Dann entfällt der Vorsatz. Mit `import math as m` vergibst du einen Kurznamen.

## Zufall
```py-run
import random

random.seed(1)
print(random.randint(1, 6))
print(random.choice(["Kopf", "Zahl"]))
karten = [1, 2, 3, 4]
random.shuffle(karten)
print(karten)
```
| Aufruf | liefert |
|---|---|
| `randint(a, b)` | ganze Zahl von `a` bis `b`, **beide** eingeschlossen |
| `choice(liste)` | ein zufälliges Element |
| `shuffle(liste)` | mischt die Liste selbst |
| `seed(n)` | legt den Startpunkt fest |

Mit gleichem `seed` entsteht dieselbe Folge. Das hilft beim Testen. Ohne `seed` ist jeder Lauf anders.

## Typische Fehler
```py-fehler
print(math.sqrt(4))
```
Das `import` fehlt. Es steht üblicherweise ganz oben.

Nenne deine Datei nicht wie ein Modul, zum Beispiel `random.py`. Python würde dann deine Datei statt des Moduls laden.

## Verstehst du es?
1. Kann `randint(1, 6)` eine 6 liefern?
2. Was ergibt `math.ceil(4.0)`?
3. Wozu dient `seed`?

Antworten: ja. 4. Für wiederholbare Zufallsfolgen.

## Zusammenfassung und weiter
`import` holt fertige Funktionen. Als Nächstes baust du Listen in einer Zeile.

=== l20
## Lernziel
Du erzeugst neue Listen kompakt und weißt, wann eine normale Schleife klarer ist.

## Vom Muster zur Kurzform
Dieses Muster kommt ständig vor:
```py-run
quadrate = []
for zahl in range(1, 5):
    quadrate.append(zahl * zahl)
print(quadrate)
```
Eine **List Comprehension** schreibt dasselbe in einer Zeile:
```py-run
quadrate = [zahl * zahl for zahl in range(1, 5)]
print(quadrate)
```
```muster
[ausdruck for variable in folge]
```
Lies von der Mitte: Für jede `zahl` aus der Folge berechne den Ausdruck und sammle die Ergebnisse.

| `zahl` | Ausdruck | Liste bisher |
|---|---|---|
| 1 | 1 | [1] |
| 2 | 4 | [1, 4] |
| 3 | 9 | [1, 4, 9] |
| 4 | 16 | [1, 4, 9, 16] |

## Filtern
```py-run
zahlen = [3, 8, 5, 10]
gerade = [z for z in zahlen if z % 2 == 0]
print(gerade)
```
Das `if` am Ende bestimmt, **welche** Elemente aufgenommen werden.

## Umwandeln
```py-run
zeile = "4 7 9"
zahlen = [int(teil) for teil in zeile.split()]
print(sum(zahlen))
namen = ["ali", "bea"]
print([n.capitalize() for n in namen])
```

## Verändern statt filtern
```py-run
werte = [5, -3, 8]
print([w if w > 0 else 0 for w in werte])
```
Steht `if ... else` **vor** `for`, entscheidet es, welcher Wert eingesetzt wird. Alle Elemente bleiben.

## Auch für Mengen und Dictionaries
```py-run
woerter = ["Haus", "Baum"]
print({w: len(w) for w in woerter})
```

## Wann lieber eine Schleife?
Sobald mehrere Schritte, Ausgaben oder verschachtelte Bedingungen nötig sind, ist die normale Schleife besser lesbar. Eine Comprehension baut eine Sammlung, sie ist kein Ersatz für jede Schleife.

## Typische Fehler
```py-fehler
print([z * 2 for in [1, 2]])
```
Die Laufvariable zwischen `for` und `in` fehlt.

## Verstehst du es?
1. Was ergibt `[x + 1 for x in [1, 2]]`?
2. Wo steht ein Filter?
3. Ändert die Comprehension die alte Liste?

Antworten: [2, 3]. Hinter der Folge. Nein.

## Zusammenfassung und weiter
Comprehensions verwandeln und filtern Sammlungen. Als Nächstes bleiben Daten erhalten: in **Dateien**.

=== l21
## Lernziel
Du schreibst Text in eine Datei, liest ihn wieder und hängst Zeilen an.

## Das Problem
Variablen sind weg, sobald das Programm endet. Was bleiben soll, muss in eine Datei.

## Schreiben und Lesen
```py-run
with open("notiz.txt", "w", encoding="utf-8") as datei:
    datei.write("Milch kaufen\n")
    datei.write("Blumen gießen\n")

with open("notiz.txt", "r", encoding="utf-8") as datei:
    inhalt = datei.read()
print(inhalt, end="")
```
| Teil | Bedeutung |
|---|---|
| `open` | öffnet die Datei |
| `"notiz.txt"` | Dateiname, ohne Ordner im Arbeitsordner |
| `"w"` | Modus: schreiben |
| `encoding="utf-8"` | damit Umlaute stimmen |
| `as datei` | frei gewählter Name für die offene Datei |
| `with` | schließt die Datei am Blockende automatisch |

`write` hängt **keinen** Zeilenumbruch an. Den schreibst du selbst als `\n`.

## Die Modi
| Modus | Wirkung | Datei fehlt | vorhandener Inhalt |
|---|---|---|---|
| `"r"` | lesen | Fehler | bleibt |
| `"w"` | schreiben | wird angelegt | **wird gelöscht** |
| `"a"` | anhängen | wird angelegt | bleibt |

## Zeile für Zeile
```py-run
with open("zahlen.txt", "w", encoding="utf-8") as f:
    f.write("4\n7\n")
with open("zahlen.txt", "a", encoding="utf-8") as f:
    f.write("9\n")

summe = 0
with open("zahlen.txt", encoding="utf-8") as f:
    for zeile in f:
        summe += int(zeile.strip())
print("Summe:", summe)
```
Jede gelesene Zeile endet mit `\n`. `strip` entfernt ihn. Ohne Modus wird gelesen.

## Wenn die Datei fehlt
```py-run
try:
    with open("gibtsnicht.txt", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("Noch keine Datei vorhanden.")
```

## Typische Fehler
- `"w"` auf eine wichtige Datei löscht ihren Inhalt sofort beim Öffnen.
- `write(5)` schlägt fehl, denn geschrieben wird nur Text: `write(str(5))`.
```py-fehler
with open("a.txt", "w", encoding="utf-8") as f:
    f.write(5)
```

## Verstehst du es?
1. Welcher Modus hängt an?
2. Wer schließt die Datei bei `with`?
3. Was liefert `f.read()`?

Antworten: `"a"`. Python automatisch am Blockende. Den ganzen Inhalt als Text.

## Zusammenfassung und weiter
`with open(...)` liest und schreibt sicher. Als Nächstes beschreibst du eigene Arten von Dingen mit **Klassen**.
