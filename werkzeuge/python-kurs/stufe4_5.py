# Stufe 4 – Klassen & Objekte (l22–l24), Stufe 5 – Projekte (l25–l27)
from baukasten import A, Q, R, OHNE, c, lektion, begriff, KLASSE, VERERBUNG, DEF, RUECKGABE, WHILE, TRY, DICT, IMPORT

LESSONS = []
GLOSSARY = []

STR = R(r"\bdef\s+__str__\s*\(", "Bring deiner Klasse bei, wie ihre Objekte als Text aussehen.")
INIT = R(r"\bdef\s+__init__\s*\(", "Gib den Objekten ihre Werte gleich beim Erzeugen mit.")
SUPER = R(r"\bsuper\s*\(\s*\)", "Lass die Elternklasse ihren Teil selbst erledigen, statt ihn zu wiederholen.")

# ---------------------------------------------------------------- l22 Klassen
LESSONS.append(lektion(
    "l22", "Deine erste Klasse", 4,
    "Eine Klasse ist ein Bauplan. Aus einem Bauplan „Hund“ kannst du beliebig viele Hunde bauen – jeder mit eigenem Namen und Alter.",
    """
## Bauplan und Objekt
- Die **Klasse** beschreibt, welche Eigenschaften ein Ding hat (z. B. Name, Alter).
- Ein **Objekt** ist ein konkretes Ding nach diesem Bauplan (Bello, 3 Jahre).

## Eine Klasse schreiben
```
class Hund:
    def __init__(self, name, alter):
        self.name = name
        self.alter = alter
```
- `class Hund:` – Klassennamen schreibt man mit großem Anfangsbuchstaben.
- `__init__` (zwei Unterstriche vorn und hinten) ist der **Konstruktor**: Er läuft automatisch, wenn ein neues Objekt entsteht.
- `self` ist das Objekt, das gerade gebaut wird. `self.name = name` speichert den Namen **im Objekt**. Solche Werte heißen **Attribute**.

## Objekte erzeugen
```
bello = Hund("Bello", 3)
luna = Hund("Luna", 5)
print(bello.name, luna.alter)    # Bello 5
```
Den Klassennamen wie eine Funktion aufrufen – `self` gibst du **nicht** mit, das macht Python.

## Attribute ändern
```
bello.alter = 4
```

## Viele Objekte
Objekte lassen sich in Listen sammeln:
```
hunde = [Hund("Bello", 3), Hund("Luna", 5)]
for h in hunde:
    print(h.name)
```
""",
    'class Hund:\n    def __init__(self, name, alter):\n        self.name = name\n        self.alter = alter\n\nbello = Hund("Bello", 3)\nluna = Hund("Luna", 5)\nprint(bello.name, "ist", bello.alter)\nbello.alter = 4\nprint(bello.name, "ist jetzt", bello.alter)\nfor h in [bello, luna]:\n    print(h.name)\n',
    "Vergessen, self. vor einen Namen zu schreiben? Dann ist der Wert nur eine lokale Variable im Konstruktor und danach weg.",
    [
        Q("Was ist ein Objekt?", ["Ein Bauplan", "Ein konkretes Ding, das nach einem Bauplan gebaut wurde", "Eine Funktion", "Ein Modul"], 1, "Die Klasse ist der Bauplan, das Objekt das Ding."),
        Q("Wann läuft __init__?", ["Nie von selbst", "Automatisch beim Erzeugen eines Objekts", "Beim Programmende", "Bei jedem print"], 1, "Der Konstruktor läuft, sobald ein neues Objekt erzeugt wird."),
        Q("Was bedeutet self.name = name?", ["Gibt name aus", "Speichert name als Attribut im Objekt", "Vergleicht zwei Namen", "Löscht name"], 1, "Mit self. wird der Wert im Objekt gespeichert."),
    ],
    [
        A("Zwei Hunde", "Es gibt die Hunde Bello (3 Jahre) und Luna (5 Jahre). Gib für beide einen Satz aus:",
          'class Hund:\n    def __init__(self, name, alter):\n        self.name = name\n        self.alter = alter\n\nfor h in [Hund("Bello", 3), Hund("Luna", 5)]:\n    print(f"{h.name} ist {h.alter} Jahre alt.")\n',
          "Bau einen Bauplan mit zwei Eigenschaften und erzeuge daraus zwei Objekte.", req=[KLASSE]),
        A("Bücherregal", "Im Regal stehen „Momo“ von Michael Ende (304 Seiten) und „Der kleine Prinz“ von Antoine de Saint-Exupéry (96 Seiten). Gib beide Bücher so aus:",
          'class Buch:\n    def __init__(self, titel, autor, seiten):\n        self.titel = titel\n        self.autor = autor\n        self.seiten = seiten\n\nregal = [Buch("Momo", "Michael Ende", 304), Buch("Der kleine Prinz", "Antoine de Saint-Exupéry", 96)]\nfor b in regal:\n    print(f"{b.titel} von {b.autor}, {b.seiten} Seiten")\n',
          "Jedes Buch hat dieselben drei Eigenschaften.", req=[KLASSE]),
        A("Kilometerstand", "Ein Auto der Marke VW hat 12000 Kilometer auf dem Tacho. Es fährt erst 250 und dann 80 Kilometer. Gib nach jeder Fahrt Marke und Kilometerstand aus:",
          'class Auto:\n    def __init__(self, marke, km):\n        self.marke = marke\n        self.km = km\n\nauto = Auto("VW", 12000)\nauto.km += 250\nprint(f"{auto.marke}: {auto.km} km")\nauto.km += 80\nprint(f"{auto.marke}: {auto.km} km")\n',
          "Attribute eines Objekts kann man nachträglich ändern.", req=[KLASSE, OHNE("12250", "12330")]),
        A("Punkt", "Das Programm liest zwei ganze Zahlen x und y ein, erzeugt daraus einen Punkt und gibt ihn aus.",
          'class Punkt:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\np = Punkt(int(input("x: ")), int(input("y: ")))\nprint(f"Punkt({p.x}|{p.y})")\n',
          "Die eingelesenen Zahlen werden die Eigenschaften des neuen Objekts.", ein=[["3", "4"], ["-1", "7"]], req=[KLASSE]),
        A("Rechtecke vergleichen", "Es gibt ein Rechteck mit 4 mal 5 und eins mit 3 mal 7. Gib die Flächen beider Rechtecke aus und welches größer ist:",
          'class Rechteck:\n    def __init__(self, breite, hoehe):\n        self.breite = breite\n        self.hoehe = hoehe\n\na = Rechteck(4, 5)\nb = Rechteck(3, 7)\nfa = a.breite * a.hoehe\nfb = b.breite * b.hoehe\nprint("Fläche A:", fa)\nprint("Fläche B:", fb)\nprint("Größer ist:", "A" if fa > fb else "B")\n',
          "Die Flächen kannst du aus den Eigenschaften der Objekte ausrechnen.", req=[KLASSE, OHNE("20", "21")]),
        A("Zeugnis", "Lena hat die Noten 1, 2 und 2, Tom die Noten 3, 2, 4 und 3. Gib für beide den Notenschnitt mit zwei Nachkommastellen aus:",
          'class Schueler:\n    def __init__(self, name, noten):\n        self.name = name\n        self.noten = noten\n\nfor s in [Schueler("Lena", [1, 2, 2]), Schueler("Tom", [3, 2, 4, 3])]:\n    print(f"{s.name}: {sum(s.noten) / len(s.noten):.2f}")\n',
          "Eine Eigenschaft darf auch eine ganze Liste sein.", req=[KLASSE, OHNE("1.67", "3.00")]),
        A("Konto", "Das Programm liest den Namen der Kontoinhaberin und einen Betrag ein. Das Konto startet mit 0 Euro, dann wird der Betrag eingezahlt. Gib Inhaberin und Kontostand aus.",
          'class Konto:\n    def __init__(self, inhaber):\n        self.inhaber = inhaber\n        self.stand = 0\n\nk = Konto(input("Name: "))\nk.stand += float(input("Betrag: "))\nprint(f"Konto von {k.inhaber}: {k.stand:.2f} Euro")\n',
          "Nicht jede Eigenschaft muss beim Erzeugen übergeben werden – manche haben einen festen Startwert.", ein=[["Anna", "50"], ["Ben", "12.5"]], req=[KLASSE]),
        A("Warenkorb", "Im Warenkorb liegen ein Buch für 12.99 Euro, ein Stift für 1.5 Euro und eine Tasche für 24.9 Euro. Gib alle Artikel und den Gesamtpreis aus, jeweils mit zwei Nachkommastellen:",
          'class Artikel:\n    def __init__(self, name, preis):\n        self.name = name\n        self.preis = preis\n\nkorb = [Artikel("Buch", 12.99), Artikel("Stift", 1.5), Artikel("Tasche", 24.9)]\nfor a in korb:\n    print(f"{a.name}: {a.preis:.2f} Euro")\nprint(f"Gesamt: {sum(a.preis for a in korb):.2f} Euro")\n',
          "Sammle die Objekte in einer Liste – dann kannst du alle durchgehen und die Preise addieren.", req=[KLASSE, OHNE("39.39")]),
    ]))
GLOSSARY += [
    begriff("Klasse", "Bauplan für Objekte: beschreibt Attribute und Methoden.", "class Hund:"),
    begriff("Objekt", "Ein konkretes Ding, das aus einer Klasse erzeugt wurde.", 'bello = Hund("Bello", 3)'),
    begriff("__init__", "Der Konstruktor: läuft automatisch, wenn ein Objekt erzeugt wird, und setzt die Startwerte.", "def __init__(self, name):"),
    begriff("self", "Steht in Methoden für das Objekt selbst.", "self.name = name"),
    begriff("Attribut", "Eine Eigenschaft, die in einem Objekt gespeichert ist.", "bello.alter"),
]

# ---------------------------------------------------------------- l23 Methoden
LESSONS.append(lektion(
    "l23", "Methoden & __str__", 4,
    "Objekte haben nicht nur Eigenschaften, sie können auch etwas tun. Methoden sind Funktionen, die zu einer Klasse gehören.",
    """
## Methoden
```
class Rechteck:
    def __init__(self, breite, hoehe):
        self.breite = breite
        self.hoehe = hoehe

    def flaeche(self):
        return self.breite * self.hoehe
```
- Eine Methode steht eingerückt in der Klasse.
- Ihr erster Parameter ist immer `self` – darüber kommt sie an die Attribute.
- Aufruf mit Punkt: `r.flaeche()` – `self` gibst du nicht mit.

## Methoden ändern den Zustand
```
class Zaehler:
    def __init__(self):
        self.wert = 0

    def erhoehen(self, um=1):
        self.wert += um
```

## Methoden prüfen
Methoden dürfen alles, was Funktionen dürfen: entscheiden, Fehler melden, andere Methoden aufrufen (`self.andere()`).

## __str__: Wie sieht ein Objekt als Text aus?
Ohne `__str__` zeigt `print(r)` so etwas wie `<__main__.Rechteck object at 0x...>`. Mit `__str__` bestimmst du den Text:
```
    def __str__(self):
        return f"Rechteck {self.breite} x {self.hoehe}"

print(r)      # Rechteck 4 x 5
```
`__str__` muss einen Text **zurückgeben** (nicht ausgeben).

## Ein Objekt, viele Methoden
Klassen bündeln Daten und das Verhalten dazu. Das macht große Programme übersichtlich: Jedes Objekt kümmert sich um seine eigenen Werte.
""",
    'class Rechteck:\n    def __init__(self, breite, hoehe):\n        self.breite = breite\n        self.hoehe = hoehe\n\n    def flaeche(self):\n        return self.breite * self.hoehe\n\n    def __str__(self):\n        return f"Rechteck {self.breite} x {self.hoehe}"\n\nr = Rechteck(4, 5)\nprint(r)\nprint("Fläche:", r.flaeche())\n',
    "Fehlt self in der Methodendefinition, meldet Python beim Aufruf, dass zu viele Argumente übergeben wurden.",
    [
        Q("Was ist der erste Parameter einer Methode?", ["this", "self", "obj", "Keiner"], 1, "In Python heißt er üblicherweise self – er steht für das Objekt."),
        Q("Was muss __str__ tun?", ["Text ausgeben", "Einen Text zurückgeben", "Das Objekt löschen", "Nichts"], 1, "__str__ liefert mit return einen Text, den print dann anzeigt."),
        Q("Wie ruft man die Methode flaeche des Objekts r auf?", ["flaeche(r, self)", "r.flaeche()", "Rechteck.flaeche", "r->flaeche()"], 1, "Objekt, Punkt, Methodenname und Klammern."),
    ],
    [
        A("Rechteck mit Methoden", "Für ein Rechteck mit 4 mal 7 sollen Fläche und Umfang ausgegeben werden. Beides berechnet das Rechteck-Objekt selbst:",
          'class Rechteck:\n    def __init__(self, breite, hoehe):\n        self.breite = breite\n        self.hoehe = hoehe\n\n    def flaeche(self):\n        return self.breite * self.hoehe\n\n    def umfang(self):\n        return 2 * (self.breite + self.hoehe)\n\nr = Rechteck(4, 7)\nprint("Fläche:", r.flaeche())\nprint("Umfang:", r.umfang())\n',
          "Gib der Klasse zwei Fähigkeiten, die mit ihren eigenen Werten rechnen.", req=[KLASSE, R(r"self\s*\)\s*:[\s\S]*self\s*\)\s*:", "Gib der Klasse eigene Methoden für die Berechnungen."), OHNE("28")]),
        A("Klickzähler", "Ein Zähler startet bei 0. Er wird dreimal um 1 erhöht, dann einmal um 5, dann zurückgesetzt und noch einmal um 1 erhöht. Gib nach jeder Aktion den Stand aus:",
          'class Zaehler:\n    def __init__(self):\n        self.wert = 0\n\n    def erhoehen(self, um=1):\n        self.wert += um\n        print("Stand:", self.wert)\n\n    def zuruecksetzen(self):\n        self.wert = 0\n        print("Stand:", self.wert)\n\nz = Zaehler()\nfor _ in range(3):\n    z.erhoehen()\nz.erhoehen(5)\nz.zuruecksetzen()\nz.erhoehen()\n',
          "Der Zähler merkt sich seinen Wert selbst. Welche Aktionen muss er können?", req=[KLASSE, OHNE("Stand: 8")]),
        A("Bankkonto", "Ein Konto von Anna startet mit 100 Euro. Es werden 50 Euro eingezahlt, dann 30 Euro und danach 500 Euro abgehoben. Ist nicht genug Geld da, kommt „Abhebung abgelehnt.“ und es wird nichts abgehoben. Zum Schluss wird das Konto selbst ausgegeben:",
          'class Konto:\n    def __init__(self, inhaber, stand=0):\n        self.inhaber = inhaber\n        self.stand = stand\n\n    def einzahlen(self, betrag):\n        self.stand += betrag\n\n    def abheben(self, betrag):\n        if betrag > self.stand:\n            print("Abhebung abgelehnt.")\n        else:\n            self.stand -= betrag\n\n    def __str__(self):\n        return f"Konto von {self.inhaber}: {self.stand:.2f} Euro"\n\nk = Konto("Anna", 100)\nk.einzahlen(50)\nk.abheben(30)\nk.abheben(500)\nprint(k)\n',
          "Das Konto passt selbst auf, dass es nicht ins Minus geht. Und es weiß, wie es als Text aussieht.", req=[KLASSE, STR], anzeige="Abhebung abgelehnt.\nKonto von Anna: 120.00 Euro"),
        A("Thermometer", "Das Programm liest eine Temperatur in Grad Celsius ein und gibt sie in Fahrenheit und in Kelvin aus (Fahrenheit = Celsius mal 1.8 plus 32, Kelvin = Celsius plus 273.15), jeweils mit einer Nachkommastelle. Die Umrechnung erledigt ein Temperatur-Objekt.",
          'class Temperatur:\n    def __init__(self, celsius):\n        self.celsius = celsius\n\n    def fahrenheit(self):\n        return self.celsius * 1.8 + 32\n\n    def kelvin(self):\n        return self.celsius + 273.15\n\nt = Temperatur(float(input("Celsius: ")))\nprint(f"Fahrenheit: {t.fahrenheit():.1f}")\nprint(f"Kelvin: {t.kelvin():.1f}")\n',
          "Das Objekt speichert nur Celsius und rechnet den Rest bei Bedarf aus.", ein=[["20"], ["-40"], ["100"]], req=[KLASSE]),
        A("Einkaufswagen", "In einen Einkaufswagen kommen Äpfel für 2.49 Euro, Käse für 4.2 Euro und Brot für 3 Euro. Danach wird der Wagen ausgegeben: jeder Artikel in einer Zeile und am Ende die Summe, alle Preise mit zwei Nachkommastellen:",
          'class Einkaufswagen:\n    def __init__(self):\n        self.artikel = []\n\n    def hinzufuegen(self, name, preis):\n        self.artikel.append((name, preis))\n\n    def summe(self):\n        return sum(p for _, p in self.artikel)\n\n    def __str__(self):\n        zeilen = [f"{n}: {p:.2f} Euro" for n, p in self.artikel]\n        zeilen.append(f"Summe: {self.summe():.2f} Euro")\n        return "\\n".join(zeilen)\n\nwagen = Einkaufswagen()\nwagen.hinzufuegen("Äpfel", 2.49)\nwagen.hinzufuegen("Käse", 4.2)\nwagen.hinzufuegen("Brot", 3)\nprint(wagen)\n',
          "Der Wagen merkt sich seine Artikel in einer Liste.", req=[KLASSE, OHNE("9.69")]),
        A("Brüche", "Das Programm liest Zähler und Nenner von zwei Brüchen ein (nacheinander: Zähler 1, Nenner 1, Zähler 2, Nenner 2). Es gibt beide Brüche und ihr Produkt aus. Das Produkt ist vollständig gekürzt.",
          'import math\n\nclass Bruch:\n    def __init__(self, zaehler, nenner):\n        t = math.gcd(zaehler, nenner)\n        self.zaehler = zaehler // t\n        self.nenner = nenner // t\n\n    def mal(self, other):\n        return Bruch(self.zaehler * other.zaehler, self.nenner * other.nenner)\n\n    def __str__(self):\n        return f"{self.zaehler}/{self.nenner}"\n\na = Bruch(int(input()), int(input()))\nb = Bruch(int(input()), int(input()))\nprint(f"{a} mal {b} ist {a.mal(b)}")\n',
          "Kürzen heißt: Zähler und Nenner durch ihren größten gemeinsamen Teiler teilen. Dafür gibt es Hilfe im math-Modul.",
          ein=[["1", "2", "3", "4"], ["2", "3", "3", "4"], ["5", "6", "6", "5"]], req=[KLASSE, STR]),
        A("Spielfigur", "Eine Spielfigur namens Ritter hat 30 Lebenspunkte. Sie bekommt nacheinander 12, 9 und 15 Schaden (nie weniger als 0 Lebenspunkte). Nach jedem Treffer wird der Stand ausgegeben, und sobald die Figur bei 0 ist, kommt „Ritter ist besiegt!“:",
          'class Figur:\n    def __init__(self, name, leben):\n        self.name = name\n        self.leben = leben\n\n    def treffer(self, schaden):\n        self.leben = max(0, self.leben - schaden)\n        print(f"{self.name} hat noch {self.leben} Lebenspunkte.")\n        if self.ist_besiegt():\n            print(f"{self.name} ist besiegt!")\n\n    def ist_besiegt(self):\n        return self.leben == 0\n\nritter = Figur("Ritter", 30)\nfor s in [12, 9, 15]:\n    ritter.treffer(s)\n',
          "Die Figur rechnet ihre Lebenspunkte selbst herunter und prüft danach, ob sie noch steht.", req=[KLASSE, OHNE("18", "9 Lebenspunkte")]),
        A("Ampel", "Eine Ampel startet bei Rot und schaltet dann immer weiter: Rot, Rot-Gelb, Grün, Gelb und wieder Rot. Gib den Startzustand und die nächsten fünf Zustände aus:",
          'class Ampel:\n    PHASEN = ["Rot", "Rot-Gelb", "Grün", "Gelb"]\n\n    def __init__(self):\n        self.index = 0\n\n    def weiter(self):\n        self.index = (self.index + 1) % len(self.PHASEN)\n\n    def __str__(self):\n        return self.PHASEN[self.index]\n\nampel = Ampel()\nprint(ampel)\nfor _ in range(5):\n    ampel.weiter()\n    print(ampel)\n',
          "Die Ampel merkt sich, in welcher Phase sie ist. Nach der letzten geht es vorn weiter.", req=[KLASSE]),
    ]))
GLOSSARY += [
    begriff("Methode (Klasse)", "Funktion in einer Klasse. Erster Parameter ist self, Aufruf mit objekt.methode().", "r.flaeche()"),
    begriff("__str__", "Spezielle Methode, die festlegt, wie ein Objekt als Text aussieht (für print).", "def __str__(self):"),
]

# ---------------------------------------------------------------- l24 Vererbung
LESSONS.append(lektion(
    "l24", "Vererbung", 4,
    "Hund und Katze sind beide Tiere. Mit Vererbung schreibst du das Gemeinsame einmal in eine Elternklasse und nur die Unterschiede in die Kindklassen.",
    """
## Eine Klasse erbt von einer anderen
```
class Tier:
    def __init__(self, name):
        self.name = name

    def vorstellen(self):
        return f"Ich bin {self.name}."

class Hund(Tier):
    def laut(self):
        return "Wuff"
```
`class Hund(Tier):` heißt: Ein Hund ist ein Tier. Er bekommt alles, was Tier hat (`name`, `vorstellen`), und zusätzlich `laut`.

## Methoden überschreiben
Eine Kindklasse darf eine Methode der Elternklasse neu schreiben:
```
class Katze(Tier):
    def vorstellen(self):
        return f"Miau, ich bin {self.name}!"
```
Python nimmt immer die Methode der „nächsten“ Klasse – erst im Kind, dann bei den Eltern.

## super()
Will das Kind die Arbeit der Eltern nur **ergänzen**, ruft es sie mit `super()` auf:
```
class Hund(Tier):
    def __init__(self, name, rasse):
        super().__init__(name)      # Tier setzt den Namen
        self.rasse = rasse          # Hund ergänzt die Rasse
```

## Gleich behandeln, verschieden reagieren
```
tiere = [Hund("Bello", "Dackel"), Katze("Mia")]
for t in tiere:
    print(t.vorstellen())
```
Jedes Objekt antwortet auf seine Art – das nennt man **Polymorphie**.

## isinstance
`isinstance(bello, Tier)` ist `True`, denn ein Hund ist auch ein Tier.
""",
    'class Tier:\n    def __init__(self, name):\n        self.name = name\n\n    def laut(self):\n        return "..."\n\n    def sprich(self):\n        return f"{self.name} sagt {self.laut()}"\n\nclass Hund(Tier):\n    def laut(self):\n        return "Wuff"\n\nclass Katze(Tier):\n    def laut(self):\n        return "Miau"\n\nfor t in [Hund("Bello"), Katze("Mia"), Tier("Fisch")]:\n    print(t.sprich())\nprint(isinstance(Hund("Rex"), Tier))\n',
    "Die Elternklasse muss im Code vor der Kindklasse stehen – sonst kennt Python sie noch nicht.",
    [
        Q("Was bedeutet class Hund(Tier):?", ["Tier erbt von Hund", "Hund erbt von Tier", "Hund und Tier sind gleich", "Ein Fehler"], 1, "Die Klasse in den Klammern ist die Elternklasse."),
        Q("Wozu dient super().__init__(name)?", ["Es löscht das Objekt", "Es ruft den Konstruktor der Elternklasse auf", "Es erzeugt ein neues Tier", "Es gibt den Namen aus"], 1, "So erledigt die Elternklasse ihren Teil, und das Kind ergänzt den Rest."),
        Q("Hund überschreibt laut(). Welche Methode läuft bei hund.laut()?", ["Die von Tier", "Die von Hund", "Beide", "Keine"], 1, "Python sucht zuerst in der Klasse des Objekts selbst."),
    ],
    [
        A("Tierstimmen", "Bello ist ein Hund, Mia eine Katze und Kiki eine Kuh. Jedes Tier sagt seinen typischen Laut:",
          'class Tier:\n    def __init__(self, name):\n        self.name = name\n\n    def sprich(self):\n        return f"{self.name} sagt {self.laut()}"\n\nclass Hund(Tier):\n    def laut(self):\n        return "Wuff"\n\nclass Katze(Tier):\n    def laut(self):\n        return "Miau"\n\nclass Kuh(Tier):\n    def laut(self):\n        return "Muh"\n\nfor t in [Hund("Bello"), Katze("Mia"), Kuh("Kiki")]:\n    print(t.sprich())\n',
          "Das Gemeinsame (Name, der Satz) gehört in eine Klasse, nur der Laut ist bei jedem Tier anders.", req=[VERERBUNG], anzeige="Bello sagt Wuff\nMia sagt Miau\nKiki sagt Muh"),
        A("Fahrzeuge", "Ein Auto der Marke Opel hat 4 Räder, ein Motorrad der Marke Honda 2 Räder und ein Fahrrad der Marke Cube auch 2. Gib alle drei aus:",
          'class Fahrzeug:\n    raeder = 0\n\n    def __init__(self, marke):\n        self.marke = marke\n\n    def __str__(self):\n        return f"{type(self).__name__} von {self.marke} mit {self.raeder} Rädern"\n\nclass Auto(Fahrzeug):\n    raeder = 4\n\nclass Motorrad(Fahrzeug):\n    raeder = 2\n\nclass Fahrrad(Fahrzeug):\n    raeder = 2\n\nfor f in [Auto("Opel"), Motorrad("Honda"), Fahrrad("Cube")]:\n    print(f)\n',
          "Was alle Fahrzeuge gemeinsam haben, gehört in eine Elternklasse. Die Kinder unterscheiden sich nur in einer Zahl.", req=[VERERBUNG],
          anzeige="Auto von Opel mit 4 Rädern\nMotorrad von Honda mit 2 Rädern\nFahrrad von Cube mit 2 Rädern"),
        A("Formen", "Ein Kreis mit Radius 2, ein Rechteck mit 3 mal 4 und ein Quadrat mit Seitenlänge 5. Gib jede Form mit ihrer Fläche (zwei Nachkommastellen, Pi aus dem math-Modul) aus:",
          'import math\n\nclass Form:\n    def flaeche(self):\n        return 0\n\n    def __str__(self):\n        return f"{type(self).__name__}: {self.flaeche():.2f}"\n\nclass Kreis(Form):\n    def __init__(self, r):\n        self.r = r\n\n    def flaeche(self):\n        return math.pi * self.r ** 2\n\nclass Rechteck(Form):\n    def __init__(self, b, h):\n        self.b = b\n        self.h = h\n\n    def flaeche(self):\n        return self.b * self.h\n\nclass Quadrat(Rechteck):\n    def __init__(self, s):\n        super().__init__(s, s)\n\nfor f in [Kreis(2), Rechteck(3, 4), Quadrat(5)]:\n    print(f)\n',
          "Ein Quadrat ist ein besonderes Rechteck – vielleicht muss es gar nicht viel selbst können.", req=[VERERBUNG], anzeige="Kreis: 12.57\nRechteck: 12.00\nQuadrat: 25.00"),
        A("Gehälter", "Mitarbeiterin Sara verdient 3000 Euro im Monat. Chef Paul verdient 5000 Euro im Monat und bekommt zusätzlich einen Jahresbonus von 10000 Euro. Gib für beide das Jahresgehalt aus:",
          'class Mitarbeiter:\n    def __init__(self, name, gehalt):\n        self.name = name\n        self.gehalt = gehalt\n\n    def jahresgehalt(self):\n        return self.gehalt * 12\n\nclass Chef(Mitarbeiter):\n    def __init__(self, name, gehalt, bonus):\n        super().__init__(name, gehalt)\n        self.bonus = bonus\n\n    def jahresgehalt(self):\n        return super().jahresgehalt() + self.bonus\n\nfor m in [Mitarbeiter("Sara", 3000), Chef("Paul", 5000, 10000)]:\n    print(f"{m.name}: {m.jahresgehalt()} Euro im Jahr")\n',
          "Der Chef rechnet erst wie alle anderen – und legt dann noch etwas drauf.", req=[VERERBUNG, OHNE("36000", "70000")]),
        A("Studentin", "Lena ist 22 und studiert in Köln, Max ist 35 und studiert nicht. Gib beide aus – bei der Studentin wird die Beschreibung um die Uni ergänzt:",
          'class Person:\n    def __init__(self, name, alter):\n        self.name = name\n        self.alter = alter\n\n    def __str__(self):\n        return f"{self.name} ({self.alter})"\n\nclass Student(Person):\n    def __init__(self, name, alter, uni):\n        super().__init__(name, alter)\n        self.uni = uni\n\n    def __str__(self):\n        return super().__str__() + f", studiert in {self.uni}"\n\nprint(Student("Lena", 22, "Köln"))\nprint(Person("Max", 35))\n',
          "Die Kindklasse kann den Text der Elternklasse übernehmen und etwas anhängen.", req=[VERERBUNG, SUPER], anzeige="Lena (22), studiert in Köln\nMax (35)"),
        A("Hunde zählen", "Im Tierheim leben der Hund Bello, die Katze Mia, der Hund Rex, die Katze Luna und der Hund Spike. Gib aus, wie viele Hunde und wie viele Katzen es gibt, und danach die Namen aller Hunde:",
          'class Tier:\n    def __init__(self, name):\n        self.name = name\n\nclass Hund(Tier):\n    pass\n\nclass Katze(Tier):\n    pass\n\ntiere = [Hund("Bello"), Katze("Mia"), Hund("Rex"), Katze("Luna"), Hund("Spike")]\nhunde = [t for t in tiere if isinstance(t, Hund)]\nprint("Hunde:", len(hunde))\nprint("Katzen:", len(tiere) - len(hunde))\nfor h in hunde:\n    print(h.name)\n',
          "Man kann ein Objekt fragen, ob es zu einer bestimmten Klasse gehört.", req=[VERERBUNG]),
        A("Sparkonto", "Ein Sparkonto mit 1000 Euro bekommt einmal 3 Prozent Zinsen. Ein Girokonto mit 100 Euro darf bis zu 500 Euro ins Minus gehen: Erst werden 400 Euro abgehoben, dann noch einmal 400 Euro (das wird abgelehnt). Gib die Stände aus:",
          'class Konto:\n    def __init__(self, stand):\n        self.stand = stand\n\n    def abheben(self, betrag):\n        if self.stand - betrag < self.grenze():\n            print("Abgelehnt!")\n        else:\n            self.stand -= betrag\n\n    def grenze(self):\n        return 0\n\nclass Sparkonto(Konto):\n    def verzinsen(self, prozent):\n        self.stand += self.stand * prozent / 100\n\nclass Girokonto(Konto):\n    def grenze(self):\n        return -500\n\nspar = Sparkonto(1000)\nspar.verzinsen(3)\nprint(f"Sparkonto: {spar.stand:.2f} Euro")\ngiro = Girokonto(100)\ngiro.abheben(400)\nprint(f"Girokonto: {giro.stand:.2f} Euro")\ngiro.abheben(400)\nprint(f"Girokonto: {giro.stand:.2f} Euro")\n',
          "Beide sind Konten. Das Sparkonto kann zusätzlich etwas, das Girokonto hat eine andere Grenze.", req=[VERERBUNG, OHNE("1030", "-300")],
          anzeige="Sparkonto: 1030.00 Euro\nGirokonto: -300.00 Euro\nAbgelehnt!\nGirokonto: -300.00 Euro"),
        A("Helden", "Ein Krieger namens Thor macht 12 Schaden, eine Magierin namens Merlina macht 8 Schaden, aber doppelt so viel gegen Drachen. Beide greifen einen Troll und dann einen Drachen an:",
          'class Held:\n    def __init__(self, name, schaden):\n        self.name = name\n        self.schaden = schaden\n\n    def angriff(self, gegner):\n        return self.schaden\n\n    def angreifen(self, gegner):\n        print(f"{self.name} greift {gegner} an: {self.angriff(gegner)} Schaden")\n\nclass Krieger(Held):\n    pass\n\nclass Magier(Held):\n    def angriff(self, gegner):\n        if gegner == "Drache":\n            return self.schaden * 2\n        return self.schaden\n\nhelden = [Krieger("Thor", 12), Magier("Merlina", 8)]\nfor gegner in ["Troll", "Drache"]:\n    for h in helden:\n        h.angreifen(gegner)\n',
          "Alle Helden greifen gleich an – nur die Berechnung des Schadens ist bei einem anders.", req=[VERERBUNG, OHNE("16 Schaden")]),
    ]))
GLOSSARY += [
    begriff("Vererbung", "Eine Kindklasse übernimmt alles von der Elternklasse und kann es ergänzen oder überschreiben.", "class Hund(Tier):"),
    begriff("super()", "Ruft eine Methode der Elternklasse auf.", "super().__init__(name)"),
    begriff("isinstance", "Prüft, ob ein Objekt zu einer Klasse (oder ihren Kindern) gehört.", "isinstance(bello, Tier)"),
]

# ---------------------------------------------------------------- l25 Projekt Notenrechner
NOTEN_FKT = '''def note(p):
    if p >= 92:
        return 1, "sehr gut"
    if p >= 81:
        return 2, "gut"
    if p >= 67:
        return 3, "befriedigend"
    if p >= 50:
        return 4, "ausreichend"
    if p >= 30:
        return 5, "mangelhaft"
    return 6, "ungenügend"

'''
SCHLUESSEL = "Notenschlüssel: ab 92 Punkten 1 (sehr gut), ab 81 eine 2 (gut), ab 67 eine 3 (befriedigend), ab 50 eine 4 (ausreichend), ab 30 eine 5 (mangelhaft), darunter 6 (ungenügend)."
LESSONS.append(lektion(
    "l25", "Projekt: Notenrechner", 5,
    "Jetzt baust du Schritt für Schritt ein echtes kleines Programm: einen Notenrechner, wie ihn Lehrkräfte und Ausbilder benutzen.",
    """
## So funktionieren die Projekt-Lektionen
In den letzten drei Lektionen gibt es keine neuen Befehle. Stattdessen setzt du alles zusammen, was du gelernt hast. Jede Aufgabe ist ein Ausbauschritt des Programms – du kannst deinen Code aus der vorigen Aufgabe gern als Startpunkt kopieren.

## Der Notenschlüssel
Wir benutzen einen Punkteschlüssel von 0 bis 100, wie er in vielen Prüfungen üblich ist:
- ab 92 Punkten: 1 (sehr gut)
- ab 81: 2 (gut)
- ab 67: 3 (befriedigend)
- ab 50: 4 (ausreichend)
- ab 30: 5 (mangelhaft)
- darunter: 6 (ungenügend)

## Planen vor dem Programmieren
Gute Programme beginnen mit einem Plan:
1. **Eingabe:** Was liest das Programm ein, und wann hört es auf?
2. **Verarbeitung:** Was wird gespeichert (Liste? Dictionary?), was berechnet?
3. **Ausgabe:** Was genau soll am Ende dastehen?

## Bausteine, die du brauchst
- eine Funktion, die aus Punkten eine Note macht (gibt Zahl und Wort zurück)
- eine Liste oder ein Dictionary für die Ergebnisse
- `sum`, `len`, `max`, `min`, `sorted`
- `try`/`except` gegen falsche Eingaben

## Tipp
Teste dein Programm mit Grenzwerten: Was passiert bei genau 92 Punkten? Bei 91? Bei 0 und bei 100? Genau dort verstecken sich die meisten Fehler.
""",
    NOTEN_FKT + 'for punkte in [100, 92, 91, 50, 12]:\n    zahl, wort = note(punkte)\n    print(f"{punkte} Punkte: {zahl} ({wort})")\n',
    "Kopier dir funktionierende Teile aus der vorigen Aufgabe – das machen Profis genauso.",
    [
        Q("Welche Note gibt es mit dem Schlüssel für genau 81 Punkte?", ["1", "2", "3", "4"], 1, "Ab 81 Punkten gibt es eine 2."),
        Q("Welche Datenstruktur passt am besten zu Namen mit zugehörigen Punkten?", ["Liste", "Tupel", "Dictionary", "Menge"], 2, "Ein Dictionary ordnet jedem Namen seinen Wert zu."),
        Q("Wo verstecken sich die meisten Fehler bei Notengrenzen?", ["In der Mitte der Bereiche", "Genau an den Grenzwerten", "Bei Kommentaren", "Nirgends"], 1, "Ob >= oder > richtig ist, merkt man nur, wenn man genau den Grenzwert testet."),
    ],
    [
        A("Note für eine Punktzahl", "Das Programm liest eine Punktzahl ein und gibt die Note als Zahl und Wort aus. " + SCHLUESSEL,
          NOTEN_FKT + 'zahl, wort = note(int(input("Punkte: ")))\nprint(f"Note: {zahl} ({wort})")\n',
          "Vergleiche von der höchsten Grenze abwärts.", ein=[["92"], ["91"], ["67"], ["49"], ["29"]]),
        A("Klassendurchschnitt", "Das Programm liest zuerst ein, wie viele Arbeiten es gibt, und danach die Punktzahl jeder Arbeit. Es gibt den Durchschnitt mit einer Nachkommastelle aus.",
          'n = int(input("Anzahl: "))\npunkte = []\nfor i in range(n):\n    punkte.append(int(input(f"Punkte {i + 1}: ")))\nprint(f"Durchschnitt: {sum(punkte) / n:.1f}")\n',
          "Die erste Eingabe sagt dir, wie oft du noch fragen musst.", ein=[["4", "80", "65", "90", "55"], ["1", "100"], ["3", "10", "20", "31"]]),
        A("Beste und schlechteste", "Wie eben: Das Programm liest die Anzahl und dann die Punktzahlen ein. Es gibt die höchste und die niedrigste Punktzahl aus und die Spanne dazwischen.",
          'n = int(input("Anzahl: "))\npunkte = [int(input("Punkte: ")) for _ in range(n)]\nprint("Beste:", max(punkte))\nprint("Schlechteste:", min(punkte))\nprint("Spanne:", max(punkte) - min(punkte))\n',
          "Wenn alle Punktzahlen gesammelt sind, ist der Rest schnell erledigt.", ein=[["4", "80", "65", "90", "55"], ["2", "50", "50"]]),
        A("Notenspiegel", "Das Programm liest die Anzahl und dann die Punktzahlen ein. Es gibt einen Notenspiegel aus: für jede Note von 1 bis 6, wie oft sie vorkommt. " + SCHLUESSEL,
          NOTEN_FKT + 'n = int(input("Anzahl: "))\nspiegel = {z: 0 for z in range(1, 7)}\nfor _ in range(n):\n    zahl, _wort = note(int(input("Punkte: ")))\n    spiegel[zahl] += 1\nfor z in range(1, 7):\n    print(f"Note {z}: {spiegel[z]}")\n',
          "Ein Zähler für jede Note. Für jede Arbeit wird der passende erhöht.", ein=[["5", "95", "85", "88", "40", "10"], ["1", "70"]]),
        A("Nur gültige Punkte", "Das Programm liest Punktzahlen ein, bis „fertig“ kommt. Ungültige Eingaben (keine ganze Zahl oder nicht von 0 bis 100) werden mit „Ungültig: …“ gemeldet und nicht mitgezählt. Am Ende gibt es die Anzahl gültiger Arbeiten und den Durchschnitt mit einer Nachkommastelle aus.",
          'punkte = []\nwhile True:\n    e = input("Punkte: ")\n    if e == "fertig":\n        break\n    try:\n        p = int(e)\n        if not 0 <= p <= 100:\n            raise ValueError\n        punkte.append(p)\n    except ValueError:\n        print("Ungültig:", e)\nprint("Gültige Arbeiten:", len(punkte))\nprint(f"Durchschnitt: {sum(punkte) / len(punkte):.1f}")\n',
          "Erst prüfen, ob die Eingabe das Ende ist. Dann versuchen umzuwandeln und den Bereich prüfen.", ein=[["80", "abc", "120", "60", "fertig"], ["-5", "100", "fertig"]], req=[TRY]),
        A("Bestehensquote", "Das Programm liest die Anzahl und dann die Punktzahlen ein. Ab 50 Punkten ist eine Arbeit bestanden. Es gibt aus, wie viele bestanden haben und wie viel Prozent das sind (ganze Zahl, gerundet).",
          'n = int(input("Anzahl: "))\npunkte = [int(input("Punkte: ")) for _ in range(n)]\nbestanden = len([p for p in punkte if p >= 50])\nprint(f"Bestanden: {bestanden} von {n} ({round(bestanden / n * 100)} %)")\n',
          "Zähl die Arbeiten, die die Grenze schaffen, und rechne den Anteil aus.", ein=[["4", "80", "45", "50", "90"], ["3", "10", "20", "30"], ["3", "60", "70", "10"]]),
        A("Ergebnisse mit Namen", "Das Programm liest Zeilen der Form „Name Punkte“ ein, bis „fertig“ kommt. Danach gibt es für jede Person in Eingabe-Reihenfolge die Note aus. " + SCHLUESSEL,
          NOTEN_FKT + 'ergebnisse = {}\nwhile True:\n    zeile = input("Name Punkte: ")\n    if zeile == "fertig":\n        break\n    name, p = zeile.split()\n    ergebnisse[name] = int(p)\nfor name, p in ergebnisse.items():\n    zahl, wort = note(p)\n    print(f"{name}: {zahl} ({wort})")\n',
          "Merk dir zu jedem Namen die Punkte. Die Note kommt erst bei der Ausgabe dazu.", ein=[["Anna 95", "Ben 70", "Clara 45", "fertig"], ["Tom 81", "fertig"]], req=[DICT]),
        A("Rangliste", "Das Programm liest wie eben Zeilen „Name Punkte“ bis „fertig“ ein. Es gibt eine Rangliste aus, die beste Punktzahl zuerst. Bei gleicher Punktzahl entscheidet die Eingabe-Reihenfolge.",
          'liste = []\nwhile True:\n    zeile = input("Name Punkte: ")\n    if zeile == "fertig":\n        break\n    name, p = zeile.split()\n    liste.append((name, int(p)))\nliste.sort(key=lambda x: x[1], reverse=True)\nfor platz, (name, p) in enumerate(liste, 1):\n    print(f"{platz}. {name} ({p})")\n',
          "Sortieren kann man auch nach einem Teil eines Eintrags – sorted und sort kennen dafür einen Schlüssel.", ein=[["Anna 70", "Ben 95", "Clara 70", "Dana 88", "fertig"], ["Max 50", "fertig"]],
          alt=['eintraege = []\nwhile (z := input()) != "fertig":\n    n, p = z.split()\n    eintraege.append([n, int(p)])\nfor i, e in enumerate(sorted(eintraege, key=lambda e: -e[1])):\n    print(f"{i + 1}. {e[0]} ({e[1]})")\n']),
    ]))

# ---------------------------------------------------------------- l26 Projekt Zahlenraten
LESSONS.append(lektion(
    "l26", "Projekt: Zahlenraten", 5,
    "Der Klassiker unter den ersten Spielen: Der Computer denkt sich eine Zahl, du rätst. Und am Ende dreht ihr den Spieß um.",
    """
## Der Plan
1. Eine geheime Zahl festlegen (erst fest, später zufällig).
2. Tipps einlesen und mit „zu klein“ oder „zu groß“ antworten.
3. Versuche zählen, eine Grenze einbauen, falsche Eingaben abfangen.
4. Zum Schluss: Der Computer rät deine Zahl – mit einer cleveren Strategie.

## Zufall, aber prüfbar
Im echten Spiel wäre die Zahl jedes Mal anders (`random.randint(1, 100)`). Damit PythonLab deine Lösung prüfen kann, nennen die Aufgaben einen **Startwert** für `random.seed(...)`. Dann „würfelt“ dein Programm bei jedem Lauf dieselbe Zahl – und die Tests wissen, welche.

## Die Halbierungs-Strategie
Wie rät man am schnellsten eine Zahl von 1 bis 100? Immer die **Mitte** nehmen! Ist die Zahl größer, bleibt nur noch die obere Hälfte übrig, sonst die untere. Nach höchstens 7 Versuchen ist jede Zahl gefunden. Informatiker nennen das **binäre Suche**.
```
unten, oben = 1, 100
tipp = (unten + oben) // 2   # 50
```

## Bausteine
- `while`-Schleife mit Zähler
- `if`/`elif`/`else`
- `try`/`except` für ungültige Eingaben
- `break`, wenn das Spiel vorbei ist
""",
    'import random\n\nrandom.seed(5)\ngeheim = random.randint(1, 100)\nfor tipp in [50, 75, 88, 80]:\n    if tipp < geheim:\n        print(tipp, "ist zu klein")\n    elif tipp > geheim:\n        print(tipp, "ist zu groß")\n    else:\n        print(tipp, "ist richtig!")\n',
    "Schreib zuerst die Version mit fester Zahl. Wenn die läuft, ist der Zufall nur noch eine Zeile.",
    [
        Q("Wie viele Versuche braucht die Halbierungs-Strategie höchstens für 1 bis 100?", ["5", "7", "10", "50"], 1, "Jeder Versuch halbiert den Bereich: 100, 50, 25, 13, 7, 4, 2, 1 – also höchstens 7 Versuche."),
        Q("Warum nennen die Aufgaben einen Startwert für random.seed?", ["Damit das Spiel schneller ist", "Damit die Zufallszahl reproduzierbar ist und geprüft werden kann", "Weil randint sonst nicht geht", "Ohne Grund"], 1, "Mit festem Startwert entsteht bei jedem Lauf dieselbe Zahl."),
        Q("Was ist (1 + 100) // 2?", ["50", "50.5", "51", "49"], 0, "101 ganzzahlig durch 2 ist 50."),
    ],
    [
        A("Ein Tipp", "Die geheime Zahl ist 37. Das Programm liest einen Tipp ein und antwortet mit „Zu klein!“, „Zu groß!“ oder „Treffer!“.",
          'geheim = 37\ntipp = int(input("Dein Tipp: "))\nif tipp < geheim:\n    print("Zu klein!")\nelif tipp > geheim:\n    print("Zu groß!")\nelse:\n    print("Treffer!")\n',
          "Drei Fälle, ein Vergleich nach dem anderen.", ein=[["20"], ["50"], ["37"]]),
        A("Bis zum Treffer", "Die geheime Zahl ist 37. Das Programm liest so lange Tipps ein, bis die Zahl erraten ist, und antwortet jeweils mit „Zu klein!“ oder „Zu groß!“. Am Ende kommt „Geschafft in … Versuchen!“.",
          'geheim = 37\nversuche = 0\nwhile True:\n    tipp = int(input("Dein Tipp: "))\n    versuche += 1\n    if tipp < geheim:\n        print("Zu klein!")\n    elif tipp > geheim:\n        print("Zu groß!")\n    else:\n        break\nprint(f"Geschafft in {versuche} Versuchen!")\n',
          "Eine Schleife, die erst beim Treffer endet. Zähl jeden Tipp mit.", ein=[["50", "25", "37"], ["37"], ["1", "2", "100", "37"]]),
        A("Fünf Versuche", "Die geheime Zahl ist 37, aber es gibt nur 5 Versuche. Wer sie vorher errät, bekommt „Gewonnen nach … Versuchen!“, sonst kommt nach dem fünften Fehlversuch „Verloren! Die Zahl war 37.“ Nach jedem Fehlversuch kommt „Zu klein!“ oder „Zu groß!“.",
          'geheim = 37\nfor versuch in range(1, 6):\n    tipp = int(input("Dein Tipp: "))\n    if tipp == geheim:\n        print(f"Gewonnen nach {versuch} Versuchen!")\n        break\n    print("Zu klein!" if tipp < geheim else "Zu groß!")\nelse:\n    print("Verloren! Die Zahl war 37.")\n',
          "Die Schleife endet entweder beim Treffer oder wenn die Versuche aufgebraucht sind. Danach musst du wissen, welcher Fall eingetreten ist.",
          ein=[["50", "30", "37"], ["1", "2", "3", "4", "5"], ["37"]],
          alt=['g = 37\nv = 0\ngewonnen = False\nwhile v < 5 and not gewonnen:\n    t = int(input())\n    v += 1\n    if t == g:\n        gewonnen = True\n    elif t < g:\n        print("Zu klein!")\n    else:\n        print("Zu groß!")\nif gewonnen:\n    print(f"Gewonnen nach {v} Versuchen!")\nelse:\n    print("Verloren! Die Zahl war 37.")\n']),
        A("Zufallszahl", "Jetzt wird die geheime Zahl gewürfelt: Der Zufallsgenerator startet mit dem Startwert 5, dann wird eine Zahl von 1 bis 100 gezogen. Das Programm liest Tipps ein wie in „Bis zum Treffer“ und meldet am Ende die Anzahl der Versuche.",
          'import random\nrandom.seed(5)\ngeheim = random.randint(1, 100)\nversuche = 0\nwhile True:\n    tipp = int(input("Dein Tipp: "))\n    versuche += 1\n    if tipp < geheim:\n        print("Zu klein!")\n    elif tipp > geheim:\n        print("Zu groß!")\n    else:\n        break\nprint(f"Geschafft in {versuche} Versuchen!")\n',
          "Nur eine Zeile ändert sich gegenüber vorher – plus der Startwert.", ein=[["50", "75", "88", "80"], ["80"]], req=[IMPORT]),
        A("Robuste Eingabe", "Die geheime Zahl ist 37. Wie in „Bis zum Treffer“, aber ungültige Eingaben (keine ganze Zahl oder nicht von 1 bis 100) werden mit „Bitte eine ganze Zahl von 1 bis 100.“ beantwortet und zählen nicht als Versuch.",
          'geheim = 37\nversuche = 0\nwhile True:\n    try:\n        tipp = int(input("Dein Tipp: "))\n    except ValueError:\n        print("Bitte eine ganze Zahl von 1 bis 100.")\n        continue\n    if not 1 <= tipp <= 100:\n        print("Bitte eine ganze Zahl von 1 bis 100.")\n        continue\n    versuche += 1\n    if tipp < geheim:\n        print("Zu klein!")\n    elif tipp > geheim:\n        print("Zu groß!")\n    else:\n        break\nprint(f"Geschafft in {versuche} Versuchen!")\n',
          "Erst prüfen, ob die Eingabe brauchbar ist. Nur dann wird gezählt und verglichen.", ein=[["hallo", "50", "500", "37"], ["0", "37"]], req=[TRY]),
        A("Heiß und kalt", "Die geheime Zahl ist 37. Statt nur „zu klein“ oder „zu groß“ verrät das Programm auch, wie nah der Tipp ist: Abstand bis 3 „sehr heiß“, bis 10 „warm“, sonst „kalt“. Die Antwort sieht zum Beispiel so aus: „Warm, zu klein.“ Beim Treffer kommt „Treffer!“.",
          'geheim = 37\nwhile True:\n    tipp = int(input("Dein Tipp: "))\n    if tipp == geheim:\n        print("Treffer!")\n        break\n    abstand = abs(tipp - geheim)\n    if abstand <= 3:\n        gefuehl = "Sehr heiß"\n    elif abstand <= 10:\n        gefuehl = "Warm"\n    else:\n        gefuehl = "Kalt"\n    richtung = "zu klein" if tipp < geheim else "zu groß"\n    print(f"{gefuehl}, {richtung}.")\n',
          "Der Abstand ist der Unterschied der beiden Zahlen – ohne Vorzeichen.", ein=[["80", "30", "39", "37"], ["36", "37"]]),
        A("Der Computer rät", "Jetzt rät der Computer deine Zahl von 1 bis 100. Er fragt immer nach der Mitte des noch möglichen Bereichs (abgerundet), zum Beispiel „Ist es 50?“. Du antwortest mit größer, kleiner oder richtig. Am Ende nennt er deine Zahl und wie viele Versuche er gebraucht hat.",
          'unten, oben = 1, 100\nversuche = 0\nwhile True:\n    tipp = (unten + oben) // 2\n    versuche += 1\n    antwort = input(f"Ist es {tipp}? ")\n    if antwort == "richtig":\n        break\n    if antwort == "größer":\n        unten = tipp + 1\n    else:\n        oben = tipp - 1\nprint(f"Deine Zahl ist {tipp}! Ich habe {versuche} Versuche gebraucht.")\n',
          "Merk dir die untere und obere Grenze. Jede Antwort schiebt eine davon an den Tipp heran.",
          ein=[["kleiner", "größer", "richtig"], ["richtig"], ["größer", "größer", "größer", "richtig"]],
          alt=['lo, hi = 1, 100\nn = 0\nwhile True:\n    m = (lo + hi) // 2\n    n += 1\n    print(f"Ist es {m}?")\n    a = input()\n    if a == "richtig":\n        break\n    elif a == "größer":\n        lo = m + 1\n    else:\n        hi = m - 1\nprint(f"Deine Zahl ist {m}! Ich habe {n} Versuche gebraucht.")\n'],
          falsch=['lo, hi = 1, 100\nn = 0\nwhile True:\n    m = (lo + hi) // 2\n    n += 1\n    a = input()\n    if a == "richtig":\n        break\n    elif a == "größer":\n        lo = m\n    else:\n        hi = m\nprint(f"Deine Zahl ist {m}! Ich habe {n} Versuche gebraucht.")\n']),
        A("Mehrere Runden", "Der Zufallsgenerator startet einmal mit dem Startwert 11. In jeder Runde wird eine neue Zahl von 1 bis 20 gezogen, und es wird geraten wie in „Bis zum Treffer“. Nach jedem Treffer meldet das Programm „Treffer nach … Versuchen!“ und fragt, ob noch eine Runde gespielt wird (j oder n). Am Ende gibt es die Anzahl der Runden und den Durchschnitt der Versuche mit einer Nachkommastelle aus.",
          'import random\nrandom.seed(11)\nrunden = []\nwhile True:\n    geheim = random.randint(1, 20)\n    versuche = 0\n    while True:\n        tipp = int(input("Dein Tipp: "))\n        versuche += 1\n        if tipp < geheim:\n            print("Zu klein!")\n        elif tipp > geheim:\n            print("Zu groß!")\n        else:\n            break\n    print(f"Treffer nach {versuche} Versuchen!")\n    runden.append(versuche)\n    if input("Nochmal? (j/n) ") != "j":\n        break\nprint("Runden:", len(runden))\nprint(f"Durchschnitt: {sum(runden) / len(runden):.1f} Versuche")\n',
          "Eine Schleife für die Runden, darin eine Schleife für die Tipps. Die Versuche jeder Runde merkst du dir in einer Liste.",
          ein=[["10", "15", "j", "20", "18", "n"], ["15", "n"]], req=[IMPORT]),
    ]))

# ---------------------------------------------------------------- l27 Projekt Einkaufsliste
MENUE = "Das Menü hat die Punkte 1 (Anzeigen), 2 (Hinzufügen), 3 (Entfernen) und 4 (Beenden). Das Menü selbst darf beliebig aussehen."
LESSONS.append(lektion(
    "l27", "Projekt: Einkaufsliste mit Menü", 5,
    "Zum Abschluss baust du ein Programm, wie es überall vorkommt: ein Menü, aus dem man immer wieder etwas auswählt, bis man fertig ist.",
    """
## Das Menü-Muster
Fast jedes Konsolenprogramm funktioniert so:
```
while True:
    wahl = input("1 Anzeigen, 2 Hinzufügen, 3 Entfernen, 4 Beenden: ")
    if wahl == "1":
        ...
    elif wahl == "2":
        ...
    elif wahl == "4":
        break
    else:
        print("Ungültige Wahl")
```
- Die Schleife läuft „für immer“, bis jemand Beenden wählt.
- Die Wahl bleibt ein Text – du vergleichst also mit `"1"`, nicht mit `1`.

## Ordnung durch Funktionen
Wird das Programm größer, gib jedem Menüpunkt eine eigene Funktion: `anzeigen(liste)`, `hinzufuegen(liste)`. Die Hauptschleife bleibt dann kurz und lesbar.

## Die Daten
- Erst eine **Liste** mit Artikeln.
- Später ein **Dictionary** aus Artikel und Menge, damit „Milch“ zweimal hinzufügen „Milch: 2“ ergibt.

## Freundlich zu Menschen
- Leere Liste? Sag es, statt nichts anzuzeigen.
- Artikel nicht da? Sag es, statt abzustürzen.
- Menge keine Zahl? Frag nach oder melde es.

## Geschafft!
Wenn dieses Programm läuft, hast du die Grundlagen von Python wirklich drauf: Variablen, Entscheidungen, Schleifen, Listen, Dictionaries, Funktionen und Fehlerbehandlung – alles in einem Programm.
""",
    'liste = ["Milch", "Brot"]\n\ndef anzeigen(liste):\n    if not liste:\n        print("Die Liste ist leer.")\n    for nr, artikel in enumerate(liste, 1):\n        print(f"{nr}. {artikel}")\n\nfor wahl in ["1", "2", "1", "4"]:\n    print("Wahl:", wahl)\n    if wahl == "1":\n        anzeigen(liste)\n    elif wahl == "2":\n        liste.append("Eier")\n    elif wahl == "4":\n        print("Tschüss!")\n        break\n',
    "Die Fragen und das Menü dürfen aussehen, wie du willst. Geprüft werden nur die Antworten deines Programms.",
    [
        Q("Warum vergleicht man die Menüwahl mit \"1\" statt mit 1?", ["Weil input Text liefert", "Weil 1 verboten ist", "Aus Gewohnheit", "Weil es schneller ist"], 0, "input liefert Text. \"1\" == 1 wäre False."),
        Q("Wie verlässt man die Menü-Schleife while True?", ["Gar nicht", "Mit break", "Mit return in jedem Fall", "Mit else"], 1, "break beendet die Schleife."),
        Q("Welche Datenstruktur passt zu Artikeln mit zugehöriger Menge?", ["Liste", "Dictionary", "Tupel", "String"], 1, "Ein Dictionary ordnet jedem Artikel seine Menge zu."),
    ],
    [
        A("Eine Wahl", "Das Programm liest eine Menüwahl ein und bestätigt sie: 1 „Anzeigen gewählt“, 2 „Hinzufügen gewählt“, 3 „Entfernen gewählt“, 4 „Programm beendet“, alles andere „Ungültige Wahl“.",
          'wahl = input("Wahl (1-4): ")\nif wahl == "1":\n    print("Anzeigen gewählt")\nelif wahl == "2":\n    print("Hinzufügen gewählt")\nelif wahl == "3":\n    print("Entfernen gewählt")\nelif wahl == "4":\n    print("Programm beendet")\nelse:\n    print("Ungültige Wahl")\n',
          "Die Wahl ist ein Text. Für jeden Menüpunkt ein Fall, und einer für alles andere.", ein=[["1"], ["3"], ["4"], ["7"], ["x"]],
          alt=['texte = {"1": "Anzeigen gewählt", "2": "Hinzufügen gewählt", "3": "Entfernen gewählt", "4": "Programm beendet"}\nprint(texte.get(input(), "Ungültige Wahl"))\n']),
        A("Menü-Schleife", "Das Programm liest so lange Menüwahlen ein, bis 4 kommt. Bei 1, 2 und 3 sagt es „Punkt … gewählt.“, bei allem anderen „Ungültige Wahl“. Bei 4 verabschiedet es sich mit „Tschüss!“.",
          'while True:\n    wahl = input("Wahl: ")\n    if wahl == "4":\n        print("Tschüss!")\n        break\n    if wahl in ("1", "2", "3"):\n        print(f"Punkt {wahl} gewählt.")\n    else:\n        print("Ungültige Wahl")\n',
          "Eine Schleife, die nur durch eine bestimmte Wahl verlassen wird.", ein=[["1", "3", "9", "4"], ["4"], ["2", "4"]], req=[WHILE]),
        A("Artikel hinzufügen", "Jetzt mit echter Liste: Bei 2 fragt das Programm nach einem Artikel und hängt ihn an. Bei 1 zeigt es die Liste nummeriert an oder „Die Liste ist leer.“. Bei 4 endet es. " + MENUE,
          'liste = []\nwhile True:\n    wahl = input("Wahl: ")\n    if wahl == "1":\n        if not liste:\n            print("Die Liste ist leer.")\n        for nr, a in enumerate(liste, 1):\n            print(f"{nr}. {a}")\n    elif wahl == "2":\n        liste.append(input("Artikel: "))\n    elif wahl == "4":\n        break\n',
          "Die Liste muss vor der Schleife entstehen, sonst ist sie bei jeder Runde wieder leer.", ein=[["1", "2", "Milch", "2", "Brot", "1", "4"], ["2", "Tee", "1", "4"]]),
        A("Artikel entfernen", "Wie eben, dazu kommt Punkt 3: Das Programm fragt nach einem Artikel und entfernt ihn mit der Meldung „… entfernt.“. Steht er nicht auf der Liste, kommt „… steht nicht auf der Liste.“ " + MENUE,
          'liste = []\nwhile True:\n    wahl = input("Wahl: ")\n    if wahl == "1":\n        if not liste:\n            print("Die Liste ist leer.")\n        for nr, a in enumerate(liste, 1):\n            print(f"{nr}. {a}")\n    elif wahl == "2":\n        liste.append(input("Artikel: "))\n    elif wahl == "3":\n        a = input("Artikel: ")\n        if a in liste:\n            liste.remove(a)\n            print(f"{a} entfernt.")\n        else:\n            print(f"{a} steht nicht auf der Liste.")\n    elif wahl == "4":\n        break\n',
          "Vor dem Entfernen prüfen, ob der Artikel überhaupt da ist.", ein=[["2", "Milch", "2", "Brot", "3", "Milch", "3", "Käse", "1", "4"], ["3", "Tee", "1", "4"]]),
        A("Mit Mengen", "Jetzt zählt die Liste Mengen: Bei 2 fragt das Programm nach Artikel und Menge (ganze Zahl). Kommt ein Artikel nochmal, wird die Menge addiert. Bei 1 zeigt es jeden Artikel mit Menge in Eingabe-Reihenfolge oder „Die Liste ist leer.“. Bei 4 endet es.",
          'liste = {}\nwhile True:\n    wahl = input("Wahl: ")\n    if wahl == "1":\n        if not liste:\n            print("Die Liste ist leer.")\n        for a, m in liste.items():\n            print(f"{a}: {m}")\n    elif wahl == "2":\n        a = input("Artikel: ")\n        m = int(input("Menge: "))\n        liste[a] = liste.get(a, 0) + m\n    elif wahl == "4":\n        break\n',
          "Artikel und Menge gehören zusammen. Gibt es den Artikel schon, wird zum alten Wert addiert.", ein=[["2", "Milch", "2", "2", "Brot", "1", "2", "Milch", "3", "1", "4"], ["1", "4"]], req=[DICT]),
        A("Sortiert mit Summe", "Wie eben mit Mengen, aber Punkt 1 zeigt die Artikel alphabetisch sortiert und danach „Artikel insgesamt: …“ (die Summe aller Mengen). Ist die Liste leer, kommt nur „Die Liste ist leer.“.",
          'liste = {}\nwhile True:\n    wahl = input("Wahl: ")\n    if wahl == "1":\n        if not liste:\n            print("Die Liste ist leer.")\n        else:\n            for a in sorted(liste):\n                print(f"{a}: {liste[a]}")\n            print("Artikel insgesamt:", sum(liste.values()))\n    elif wahl == "2":\n        a = input("Artikel: ")\n        m = int(input("Menge: "))\n        liste[a] = liste.get(a, 0) + m\n    elif wahl == "4":\n        break\n',
          "Sortiert werden die Schlüssel, die Summe bilden die Werte.", ein=[["2", "Milch", "2", "2", "Brot", "1", "2", "Äpfel", "6", "1", "4"], ["1", "4"]]),
        A("Fehlerfest", "Mach das Programm aus „Sortiert mit Summe“ fehlerfest: Ist die Menge keine ganze Zahl oder kleiner als 1, kommt „Bitte eine positive ganze Zahl eingeben.“ und der Artikel wird nicht hinzugefügt. Unbekannte Menüpunkte werden mit „Ungültige Wahl“ beantwortet. Bei 4 kommt „Tschüss!“.",
          'liste = {}\nwhile True:\n    wahl = input("Wahl: ")\n    if wahl == "1":\n        if not liste:\n            print("Die Liste ist leer.")\n        else:\n            for a in sorted(liste):\n                print(f"{a}: {liste[a]}")\n            print("Artikel insgesamt:", sum(liste.values()))\n    elif wahl == "2":\n        a = input("Artikel: ")\n        try:\n            m = int(input("Menge: "))\n            if m < 1:\n                raise ValueError\n            liste[a] = liste.get(a, 0) + m\n        except ValueError:\n            print("Bitte eine positive ganze Zahl eingeben.")\n    elif wahl == "4":\n        print("Tschüss!")\n        break\n    else:\n        print("Ungültige Wahl")\n',
          "Fang die Umwandlung der Menge ab und prüf danach noch den Bereich.", ein=[["2", "Milch", "zwei", "2", "Milch", "0", "2", "Milch", "2", "x", "1", "4"], ["5", "4"], ["1", "4"]], req=[TRY]),
        A("Die komplette App", "Bau die komplette Einkaufsliste mit Mengen: 1 zeigt alphabetisch mit Summe (oder „Die Liste ist leer.“), 2 fügt hinzu (Menge fehlerfest wie eben), 3 fragt nach einem Artikel und entfernt ihn komplett („… entfernt.“ oder „… steht nicht auf der Liste.“), 4 beendet mit „Tschüss!“. Jeder Menüpunkt steckt in einer eigenen Funktion.",
          'def anzeigen(liste):\n    if not liste:\n        print("Die Liste ist leer.")\n        return\n    for a in sorted(liste):\n        print(f"{a}: {liste[a]}")\n    print("Artikel insgesamt:", sum(liste.values()))\n\ndef hinzufuegen(liste):\n    a = input("Artikel: ")\n    try:\n        m = int(input("Menge: "))\n        if m < 1:\n            raise ValueError\n    except ValueError:\n        print("Bitte eine positive ganze Zahl eingeben.")\n        return\n    liste[a] = liste.get(a, 0) + m\n\ndef entfernen(liste):\n    a = input("Artikel: ")\n    if a in liste:\n        del liste[a]\n        print(f"{a} entfernt.")\n    else:\n        print(f"{a} steht nicht auf der Liste.")\n\nliste = {}\nwhile True:\n    wahl = input("1 Anzeigen, 2 Hinzufügen, 3 Entfernen, 4 Beenden: ")\n    if wahl == "1":\n        anzeigen(liste)\n    elif wahl == "2":\n        hinzufuegen(liste)\n    elif wahl == "3":\n        entfernen(liste)\n    elif wahl == "4":\n        print("Tschüss!")\n        break\n    else:\n        print("Ungültige Wahl")\n',
          "Die Hauptschleife ruft nur noch die passenden Funktionen auf. Die Liste gibst du jeder Funktion mit.",
          ein=[["2", "Milch", "2", "2", "Brot", "1", "3", "Milch", "3", "Tee", "1", "4"], ["1", "9", "4"]], req=[DEF]),
    ]))
GLOSSARY += [
    begriff("Menü-Schleife", "Typisches Muster: while True, Auswahl einlesen, passenden Fall ausführen, mit break beenden.", "while True:"),
    begriff("binäre Suche", "Suchstrategie, die den möglichen Bereich bei jedem Schritt halbiert.", "tipp = (unten + oben) // 2"),
]


# ---------------------------------------------------------------- weitere Lösungswege (Prüfung muss sie akzeptieren)
_WEITERE = {
    "l22a1": ['class Hund:\n    def __init__(self, name, alter):\n        self.name = name\n        self.alter = alter\n\nbello = Hund("Bello", 3)\nluna = Hund("Luna", 5)\nprint(bello.name, "ist", bello.alter, "Jahre alt.")\nprint(luna.name, "ist", luna.alter, "Jahre alt.")\n'],
    "l22a4": ['class Punkt:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\nx = int(input())\ny = int(input())\np = Punkt(x, y)\nprint("Punkt(" + str(p.x) + "|" + str(p.y) + ")")\n'],
    "l23a1": ['class Rechteck:\n    def __init__(self, b, h):\n        self.b, self.h = b, h\n\n    def flaeche(self):\n        return self.b * self.h\n\n    def umfang(self):\n        return self.b * 2 + self.h * 2\n\nr = Rechteck(4, 7)\nprint(f"Fläche: {r.flaeche()}")\nprint(f"Umfang: {r.umfang()}")\n'],
    "l23a4": ['class Temperatur:\n    def __init__(self, c):\n        self.c = c\n\n    def fahrenheit(self):\n        return 9 / 5 * self.c + 32\n\n    def kelvin(self):\n        return self.c + 273.15\n\nt = Temperatur(float(input()))\nprint("Fahrenheit:", round(t.fahrenheit(), 1))\nprint("Kelvin:", round(t.kelvin(), 1))\n'],
    "l24a1": ['class Tier:\n    laut = ""\n\n    def __init__(self, name):\n        self.name = name\n\nclass Hund(Tier):\n    laut = "Wuff"\n\nclass Katze(Tier):\n    laut = "Miau"\n\nclass Kuh(Tier):\n    laut = "Muh"\n\nfor t in (Hund("Bello"), Katze("Mia"), Kuh("Kiki")):\n    print(f"{t.name} sagt {t.laut}")\n'],
    "l24a4": ['class Mitarbeiter:\n    def __init__(self, name, gehalt):\n        self.name = name\n        self.gehalt = gehalt\n\n    def jahresgehalt(self):\n        return 12 * self.gehalt\n\nclass Chef(Mitarbeiter):\n    def __init__(self, name, gehalt, bonus):\n        Mitarbeiter.__init__(self, name, gehalt)\n        self.bonus = bonus\n\n    def jahresgehalt(self):\n        return 12 * self.gehalt + self.bonus\n\nprint(f"Sara: {Mitarbeiter(\'Sara\', 3000).jahresgehalt()} Euro im Jahr")\nprint(f"Paul: {Chef(\'Paul\', 5000, 10000).jahresgehalt()} Euro im Jahr")\n'],
    "l25a2": ['n = int(input())\nsumme = 0\nfor _ in range(n):\n    summe += int(input())\nprint("Durchschnitt:", round(summe / n, 1))\n'],
    "l25a3": ['n = int(input())\np = sorted(int(input()) for _ in range(n))\nprint(f"Beste: {p[-1]}")\nprint(f"Schlechteste: {p[0]}")\nprint(f"Spanne: {p[-1] - p[0]}")\n'],
    "l27a1": ['texte = {"1": "Anzeigen gewählt", "2": "Hinzufügen gewählt", "3": "Entfernen gewählt", "4": "Programm beendet"}\nprint(texte.get(input(), "Ungültige Wahl"))\n'],
    "l27a2": ['wahl = input()\nwhile wahl != "4":\n    if wahl in ["1", "2", "3"]:\n        print("Punkt " + wahl + " gewählt.")\n    else:\n        print("Ungültige Wahl")\n    wahl = input()\nprint("Tschüss!")\n'],
}
for _l in LESSONS:
    for _a in _l["exercises"]:
        _a["alternatives"] = list(_a.get("alternatives", [])) + _WEITERE.get(_a["id"], [])
