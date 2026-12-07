=== l22
## Lernziel
Du legst eine eigene Klasse an und erzeugst daraus mehrere Objekte mit eigenen Werten.

## Das Problem
Ein Hund hat einen Namen und ein Alter. Bei zehn Hunden werden zwanzig einzelne Variablen oder parallele Listen schnell unübersichtlich.

## Klasse und Objekt
Eine **Klasse** ist der Bauplan. Ein **Objekt** ist ein danach gebautes Ding mit eigenen Daten.
```py-run
class Hund:
    def __init__(self, name, alter):
        self.name = name
        self.alter = alter

bello = Hund("Bello", 3)
luna = Hund("Luna", 5)
print(bello.name, bello.alter)
print(luna.name, luna.alter)
```
| Teil | Bedeutung |
|---|---|
| `class Hund:` | neuer Bauplan, Name frei, üblich groß |
| `__init__` | fester Name: läuft beim Erzeugen automatisch |
| `self` | das Objekt, das gerade gebaut wird |
| `self.name = name` | legt im Objekt ein **Attribut** an |
| `Hund("Bello", 3)` | erzeugt ein Objekt |

## Was beim Erzeugen passiert
1. Python legt ein leeres Objekt an.
2. Es ruft `__init__` auf. `self` ist dieses Objekt, die Argumente folgen.
3. Das fertige Objekt wird in der Variablen gespeichert.

`self` gibst du beim Aufruf **nicht** an, Python setzt es ein.

| Objekt | `name` | `alter` |
|---|---|---|
| `bello` | Bello | 3 |
| `luna` | Luna | 5 |

## Attribute ändern
```py-run
class Konto:
    def __init__(self, inhaber):
        self.inhaber = inhaber
        self.stand = 0

k = Konto("Mira")
k.stand += 50
print(k.inhaber, k.stand)
```
Nicht jedes Attribut braucht einen Parameter. `stand` startet immer bei 0.

## Viele Objekte
```py-run
class Buch:
    def __init__(self, titel, seiten):
        self.titel = titel
        self.seiten = seiten

regal = [Buch("Anfang", 100), Buch("Ende", 250)]
for buch in regal:
    print(f"{buch.titel}: {buch.seiten}")
```

## Dictionary oder Klasse?
Für ein paar lose Werte reicht ein Dictionary. Eine Klasse lohnt sich, wenn viele gleichartige Dinge dieselben Felder und dasselbe Verhalten haben.

## Typische Fehler
```py-fehler
class Hund:
    def __init__(self, name):
        name = name

print(Hund("Bello").name)
```
Ohne `self.` entsteht nur eine lokale Variable, die sofort verschwindet.

`__init__` hat vorn und hinten **zwei** Unterstriche.

## Verstehst du es?
1. Wie viele Objekte kann man aus einer Klasse bauen?
2. Wofür steht `self`?
3. Wann läuft `__init__`?

Antworten: beliebig viele. Für das betroffene Objekt. Beim Erzeugen.

## Zusammenfassung und weiter
Klassen beschreiben, Objekte enthalten Werte. Als Nächstes bekommen Objekte eigenes Verhalten: **Methoden**.

=== l23
## Lernziel
Du schreibst Methoden, die mit den Daten eines Objekts arbeiten, und bestimmst, wie ein Objekt als Text aussieht.

## Methoden
Eine **Methode** ist eine Funktion in einer Klasse. Ihr erster Parameter ist `self`.
```py-run
class Konto:
    def __init__(self, stand):
        self.stand = stand

    def einzahlen(self, betrag):
        self.stand += betrag

    def abheben(self, betrag):
        if betrag > self.stand:
            return False
        self.stand -= betrag
        return True

k = Konto(100)
k.einzahlen(50)
print(k.abheben(500))
print(k.abheben(30))
print(k.stand)
```
| Aufruf | `betrag` | Rückgabe | `stand` danach |
|---|---|---|---|
| `Konto(100)` | | | 100 |
| `einzahlen(50)` | 50 | None | 150 |
| `abheben(500)` | 500 | False | 150 |
| `abheben(30)` | 30 | True | 120 |

`k.einzahlen(50)` bedeutet: Führe `einzahlen` mit `self = k` aus. Die Regel „nicht mehr abheben als da ist" steht an einer Stelle und gilt für alle Konten.

## Rechnen mit eigenen Daten
```py-run
class Rechteck:
    def __init__(self, breite, hoehe):
        self.breite = breite
        self.hoehe = hoehe

    def flaeche(self):
        return self.breite * self.hoehe

print(Rechteck(3, 4).flaeche())
```

## __str__
```py-run
class Karte:
    def __init__(self, farbe, wert):
        self.farbe = farbe
        self.wert = wert

    def __str__(self):
        return f"{self.farbe} {self.wert}"

print(Karte("Herz", "Ass"))
```
`__str__` ist ein fester Name. `print` ruft ihn automatisch auf. Die Methode muss einen Text **zurückgeben**, nicht ausgeben. Ohne sie zeigt `print` nur eine technische Angabe mit Speicheradresse.

## Typische Fehler
```py-fehler
class Zaehler:
    def hoch():
        pass

Zaehler().hoch()
```
`self` fehlt in der Definition. (`pass` bedeutet „hier passiert nichts".)

Ohne Klammern wird die Methode nicht aufgerufen: `k.flaeche` ist nur die Methode selbst, `k.flaeche()` das Ergebnis.

## Verstehst du es?
1. Was ist `self` bei `a.reden()`?
2. Wer ruft `__str__` auf?
3. Wie ändert eine Methode ein Attribut?

Antworten: `a`. `print` und `str`. Durch Zuweisen an `self.name`.

## Zusammenfassung und weiter
Methoden verbinden Daten und Verhalten. Als Nächstes baut eine Klasse auf einer anderen auf.

=== l24
## Lernziel
Du leitest Klassen voneinander ab, ergänzt und ersetzt Verhalten.

## Das Problem
Hund und Katze haben beide einen Namen und können sich vorstellen. Nur ihr Laut unterscheidet sich. Den gemeinsamen Teil willst du einmal schreiben.

## Vererbung
```py-run
class Tier:
    def __init__(self, name):
        self.name = name

    def laut(self):
        return "..."

    def vorstellen(self):
        print(f"{self.name} sagt {self.laut()}")

class Hund(Tier):
    def laut(self):
        return "Wuff"

class Katze(Tier):
    def laut(self):
        return "Miau"

for tier in [Hund("Rex"), Katze("Minka")]:
    tier.vorstellen()
```
`class Hund(Tier):` heißt: `Hund` erbt alles von `Tier`. `Tier` ist die **Basisklasse**, `Hund` die **abgeleitete Klasse**.

Definiert die abgeleitete Klasse eine Methode mit gleichem Namen, **überschreibt** sie die geerbte. `vorstellen` ruft `self.laut()` auf, und welche Version läuft, hängt vom Objekt ab.

| Objekt | `__init__` von | `laut` von | `vorstellen` von |
|---|---|---|---|
| `Hund("Rex")` | Tier | Hund | Tier |
| `Katze("Minka")` | Tier | Katze | Tier |

## super()
```py-run
class Fahrzeug:
    def __init__(self, marke):
        self.marke = marke

class Auto(Fahrzeug):
    def __init__(self, marke, tueren):
        super().__init__(marke)
        self.tueren = tueren

a = Auto("Kombi", 5)
print(a.marke, a.tueren)
print(isinstance(a, Fahrzeug))
```
Hat die Unterklasse ein eigenes `__init__`, läuft das der Basisklasse nicht von selbst. `super().__init__(...)` ruft es auf. `isinstance` prüft, ob ein Objekt zu einer Klasse oder deren Unterklasse gehört.

## Wann erben?
Erbe nur, wenn gilt: „Ein Hund **ist ein** Tier." Heißt es „Ein Auto **hat einen** Motor", gehört der Motor als Attribut ins Auto.

## Typische Fehler
```py-fehler
class A:
    def __init__(self):
        self.wert = 1

class B(A):
    def __init__(self):
        self.extra = 2

print(B().wert)
```
`super().__init__()` wurde vergessen, deshalb fehlt `wert`.

## Verstehst du es?
1. Was bedeutet überschreiben?
2. Wozu dient `super()`?
3. Kann ein `Hund` Methoden von `Tier` nutzen?

Antworten: eine geerbte Methode ersetzen. Um die Version der Basisklasse aufzurufen. Ja.

## Zusammenfassung und weiter
Vererbung teilt Gemeinsames, Überschreiben passt an. Jetzt setzt du alles in kleinen Projekten zusammen.

=== l25
## Lernziel
Du planst ein kleines Programm in Schritten und baust es aus Funktionen zusammen: einen Notenrechner.

## Vom Wunsch zum Plan
Wunsch: Noten eingeben, am Ende Durchschnitt und beste Note sehen.

| Schritt | Frage | Mittel |
|---|---|---|
| Eingeben | bis wann? | `while`, leere Zeile beendet |
| Prüfen | ganze Zahl von 1 bis 6? | `try`, Vergleich |
| Merken | wo? | Liste |
| Auswerten | was? | `sum`, `len`, `min` |
| Sonderfall | keine Note? | `if` |

## Schritt 1: eine Eingabe prüfen
```py-run
def als_note(text):
    try:
        note = int(text)
    except ValueError:
        return None
    if 1 <= note <= 6:
        return note
    return None

print(als_note("2"), als_note("9"), als_note("zwei"))
```
Die Funktion liefert die Note oder `None`. Sie gibt selbst nichts aus, so kannst du sie überall verwenden und leicht testen.

## Schritt 2: sammeln und auswerten
```py-run
def als_note(text):
    try:
        note = int(text)
    except ValueError:
        return None
    return note if 1 <= note <= 6 else None

noten = []
while True:
    text = input("Note: ")
    if text == "":
        break
    note = als_note(text)
    if note is None:
        print("Ungültig:", text)
    else:
        noten.append(note)

if noten:
    print(f"Durchschnitt: {sum(noten) / len(noten):.2f}")
    print("Beste Note:", min(noten))
else:
    print("Keine Noten.")
```
```eingabe
2
7
1

```
Zwei neue Schreibweisen: `a if bedingung else b` wählt einen von zwei Werten. `note is None` fragt, ob gar kein Wert da ist. `if noten:` ist wahr, wenn die Liste nicht leer ist.

## Warum so aufgeteilt?
Jeder Teil lässt sich einzeln ausprobieren. Stimmt der Durchschnitt nicht, suchst du nur dort.

## Typische Fehler
- Den leeren Fall vergessen: `sum([]) / len([])` teilt durch null.
- Bei Noten ist die **kleinste** Zahl die beste.

## Verstehst du es?
1. Warum gibt `als_note` nichts aus?
2. Was passiert ohne `if noten:` bei leerer Liste?
3. Wo würdest du eine zweite Auswertung ergänzen?

Antworten: damit der Aufrufer entscheidet. `ZeroDivisionError`. Im Block `if noten:`.

## Zusammenfassung und weiter
Erst Schritte planen, dann einzeln bauen und prüfen. Als Nächstes ein Ratespiel mit Zufall.

=== l26
## Lernziel
Du baust ein Zahlenratespiel mit Geheimzahl, Hinweisen und Versuchszähler.

## Plan
1. Geheimzahl würfeln.
2. Tipp einlesen.
3. Vergleichen: zu klein, zu groß oder richtig.
4. Wiederholen, bis es stimmt.
5. Versuche nennen.

## Das Spiel
```py-run
import random

random.seed(1)
geheim = random.randint(1, 10)
versuche = 0
while True:
    text = input("Tipp: ")
    try:
        tipp = int(text)
    except ValueError:
        print("Bitte eine Zahl.")
        continue
    versuche += 1
    if tipp < geheim:
        print("Zu klein.")
    elif tipp > geheim:
        print("Zu groß.")
    else:
        break
print("Richtig! Versuche:", versuche)
```
```eingabe
5
acht
2
3
```
`random.seed(1)` sorgt hier nur dafür, dass das Beispiel immer gleich abläuft. Im echten Spiel lässt du die Zeile weg.

| Eingabe | `versuche` | Reaktion |
|---|---|---|
| 5 | 1 | Zu groß. |
| acht | 1 | Bitte eine Zahl. |
| 2 | 2 | Zu klein. |
| 3 | 3 | Richtig |

Eine ungültige Eingabe zählt nicht, weil `continue` vor dem Zählen zurückspringt.

## Versuche begrenzen
```py-run
geheim = 7
for versuch in range(1, 4):
    tipp = int(input("Tipp: "))
    if tipp == geheim:
        print("Gewonnen in Versuch", versuch)
        break
    print("Daneben.")
else:
    print("Verloren. Es war", geheim)
```
```eingabe
1
2
3
```
Das `else` an einer Schleife läuft nur, wenn sie **ohne** `break` zu Ende ging.

## Schlau raten
Rätst du immer die Mitte des verbliebenen Bereichs, halbiert jeder Versuch die Möglichkeiten. Für 1 bis 100 genügen höchstens sieben Versuche. Das Verfahren heißt **binäre Suche**.

## Typische Fehler
- Die Geheimzahl **in** der Schleife würfeln: Dann ändert sie sich bei jedem Tipp.
- Den Zähler in der Schleife auf 0 setzen.

## Verstehst du es?
1. Warum steht `randint` vor der Schleife?
2. Was macht `continue` hier?
3. Wann läuft das `else` der `for`-Schleife?

Antworten: damit die Zahl gleich bleibt. Es überspringt Zählen und Vergleichen. Wenn kein `break` kam.

## Zusammenfassung und weiter
Schleife, Bedingung, Zufall und Fehlerbehandlung ergeben ein Spiel. Zum Schluss: ein Programm mit Menü.

=== l27
## Lernziel
Du baust ein Programm mit Menü, in dem jede Funktion eine Aufgabe übernimmt, und siehst, wie es mit Pygame weitergehen kann.

## Aufbau eines Menüprogramms
1. Menü anzeigen.
2. Wahl einlesen.
3. Passende Funktion aufrufen.
4. Wiederholen, bis „Ende" gewählt wird.

## Die Einkaufsliste
```py-run
def hinzufuegen(liste):
    artikel = input("Artikel: ").strip()
    if artikel:
        liste.append(artikel)

def anzeigen(liste):
    if not liste:
        print("Die Liste ist leer.")
    for nummer, artikel in enumerate(liste, 1):
        print(f"{nummer}. {artikel}")

liste = []
while True:
    wahl = input("1 neu, 2 zeigen, 0 Ende: ")
    if wahl == "1":
        hinzufuegen(liste)
    elif wahl == "2":
        anzeigen(liste)
    elif wahl == "0":
        break
    else:
        print("Unbekannte Wahl.")
print("Tschüss")
```
```eingabe
1
Brot
2
7
0
```
Die Wahl bleibt ein Text. Du musst nicht rechnen, und eine falsche Eingabe führt nicht zum Absturz.

## Warum Funktionen?
Die Schleife liest sich wie ein Inhaltsverzeichnis. Ein neuer Menüpunkt braucht eine neue Funktion und einen neuen `elif`-Zweig.

## Weiterdenken
Mit dem, was du aus der Datei-Lektion kennst, kannst du die Liste beim Beenden speichern und beim Start laden.

## Ausblick: ein Fenster mit Pygame
**Pygame** ist ein Zusatzmodul für 2D-Spiele und ist in PythonLab enthalten. Ein Spiel hat immer dieselbe **Spielschleife**: Ereignisse lesen, Zustand ändern, neu zeichnen.
```python
import pygame

pygame.init()
fenster = pygame.display.set_mode((400, 300))
uhr = pygame.time.Clock()
spieler = pygame.Rect(180, 130, 40, 40)

laeuft = True
while laeuft:
    for ereignis in pygame.event.get():
        if ereignis.type == pygame.QUIT:
            laeuft = False
    tasten = pygame.key.get_pressed()
    if tasten[pygame.K_LEFT]:
        spieler.x -= 4
    if tasten[pygame.K_RIGHT]:
        spieler.x += 4
    fenster.fill((20, 20, 30))
    pygame.draw.rect(fenster, (80, 220, 120), spieler)
    pygame.display.flip()
    uhr.tick(60)
pygame.quit()
```
| Zeile | Aufgabe |
|---|---|
| `set_mode((400, 300))` | Fenster mit Breite und Höhe öffnen |
| `Rect(x, y, breite, hoehe)` | Rechteck, `(0, 0)` ist oben links |
| `event.get()` | Ereignisse wie das Schließen abholen |
| `get_pressed()` | welche Tasten gedrückt sind |
| `fill`, `draw.rect` | Bild neu aufbauen |
| `flip()` | fertiges Bild zeigen |
| `tick(60)` | höchstens 60 Bilder je Sekunde |

So führst du es aus: Wähle die **Spielwiese**, aktiviere das **externe Terminal**, füge den Code ein und drücke F5. Mit den Pfeiltasten bewegst du das Quadrat. Aufgaben werden für Pygame nicht automatisch geprüft.

## Typische Fehler
- Ohne die Ereignisschleife reagiert das Fenster nicht mehr.
- Ohne `fill` bleibt eine Spur aller alten Positionen stehen.

## Verstehst du es?
1. Warum bleibt die Wahl ein Text?
2. Was gehört in jede Spielschleife?
3. Wo liegt bei Pygame der Punkt `(0, 0)`?

Antworten: weil nicht gerechnet wird und nichts abstürzen soll. Ereignisse, Aktualisieren, Zeichnen. Oben links.

## Zusammenfassung
Du kennst jetzt die Grundlagen von Python vom ersten `print` bis zum eigenen Programm. Übe mit den freien Aufgaben und baue etwas Eigenes in der Spielwiese.
