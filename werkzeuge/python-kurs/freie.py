# Freie Aufgaben (Reiter „Freie Aufgaben“), nach Schwierigkeit.
# Ideen inspiriert von bekannten Übungssammlungen (Klassiker wie FizzBuzz, Collatz, Caesar, Luhn, Römische Zahlen,
# Lauflängenkodierung, Game of Life, Project Euler 1 …) – alle Texte sind eigene, deutsche Formulierungen.
from baukasten import A, R, OHNE, FOR, KLASSE, TRY

LEICHT, MITTEL, SCHWER = [], [], []


def F(liste, prefix, thema, titel, text, loesung, tipp, **kw):
    a = A(titel, text, loesung, tipp, thema=thema, **kw)
    a["id"] = f"{prefix}{len(liste) + 1:02d}"
    liste.append(a)


def L(*a, **k): F(LEICHT, "fl", *a, **k)
def M(*a, **k): F(MITTEL, "fm", *a, **k)
def S(*a, **k): F(SCHWER, "fs", *a, **k)


# ================================================================ Leicht
L("Ausgabe", "Haus aus Zeichen", "Zeichne dieses kleine Haus Zeile für Zeile in die Konsole:",
  'print("  /\\\\")\nprint(" /  \\\\")\nprint("/____\\\\")\nprint("|    |")\nprint("|_[]_|")\n',
  "Der Backslash hat in Python-Texten eine Sonderbedeutung. Überleg, wie du ihn als ganz normales Zeichen ausgibst.")
L("Eingabe & Rechnen", "Blick in die Zukunft", "Das Programm liest ein Geburtsjahr ein und verrät, wie alt die Person im Jahr 2030 wird.",
  'jahr = int(input("Geburtsjahr: "))\nprint(f"Im Jahr 2030 wirst du {2030 - jahr} Jahre alt.")\n',
  "Eingaben kommen als Text an. Zum Rechnen brauchst du daraus erst eine Zahl.", ein=[["2010"], ["1985"], ["2024"]],
  falsch=['j = int(input())\nprint(f"Im Jahr 2030 wirst du {2026 - j} Jahre alt.")\n'])
L("Rechnen", "Pizza für alle", "Eine Pizza hat 8 Stücke. Das Programm liest die Anzahl der Pizzen und dann die Anzahl der Personen ein. Alle bekommen gleich viele ganze Stücke, der Rest bleibt übrig.",
  'pizzen = int(input("Pizzen: "))\npersonen = int(input("Personen: "))\nstuecke = pizzen * 8\nprint(f"Pro Person: {stuecke // personen} Stücke")\nprint(f"Übrig: {stuecke % personen} Stücke")\n',
  "Erst die Gesamtzahl der Stücke, dann gerecht teilen. Was nicht aufgeht, ist der Rest.", ein=[["3", "10"], ["4", "8"], ["1", "3"]])
L("Entscheidungen", "Achterbahn", "Mitfahren darf, wer mindestens 140 cm groß und mindestens 10 Jahre alt ist. Das Programm liest Größe (cm) und Alter ein. Ist beides erfüllt, kommt „Viel Spaß!“. Sonst nennt es den ersten Grund: zuerst wird die Größe geprüft („Leider zu klein.“), dann das Alter („Leider zu jung.“).",
  'groesse = int(input("Größe in cm: "))\nalter = int(input("Alter: "))\nif groesse < 140:\n    print("Leider zu klein.")\nelif alter < 10:\n    print("Leider zu jung.")\nelse:\n    print("Viel Spaß!")\n',
  "Prüf die Bedingungen in der genannten Reihenfolge.", ein=[["150", "12"], ["130", "12"], ["145", "8"], ["120", "7"], ["140", "10"]])
L("Schleifen", "Sternenreihe", "Das Programm liest eine Zahl n ein und gibt n Sterne in einer einzigen Zeile aus, links und rechts eingerahmt von je einem senkrechten Strich (siehe Beispiele).",
  'n = int(input("Anzahl: "))\nprint("|" + "*" * n + "|")\n', "Texte lassen sich vervielfachen – oder du baust die Zeile Stern für Stern auf.", ein=[["5"], ["1"], ["12"]])
L("Rechnen", "Parkhaus", "Im Parkhaus kostet die erste angefangene Stunde 2 Euro, jede weitere 1.50 Euro. Mehr als 10 Euro am Tag kostet es nie. Das Programm liest die Parkdauer in ganzen Stunden (mindestens 1) ein und gibt die Gebühr mit zwei Nachkommastellen aus.",
  'stunden = int(input("Stunden: "))\npreis = 2 + (stunden - 1) * 1.5\nif preis > 10:\n    preis = 10\nprint(f"Parkgebühr: {preis:.2f} Euro")\n',
  "Rechne den Preis aus und deckle ihn danach.", ein=[["1"], ["3"], ["6"], ["7"], ["24"]],
  alt=['h = int(input())\nprint(f"Parkgebühr: {min(10, 2 + 1.5 * (h - 1)):.2f} Euro")\n'])
L("Entscheidungen", "Teilbar durch 3?", "Eine Zahl ist durch 3 teilbar, wenn beim Teilen kein Rest bleibt. Das Programm liest eine ganze Zahl ein und sagt, ob sie durch 3 teilbar ist.",
  'zahl = int(input("Zahl: "))\nif zahl % 3 == 0:\n    print(f"{zahl} ist durch 3 teilbar.")\nelse:\n    print(f"{zahl} ist nicht durch 3 teilbar.")\n',
  "Achte auf den Rest der Division.", ein=[["9"], ["10"], ["0"], ["-6"]])
L("Schleifen", "Einmaleins-Reihe", "Das Programm liest eine Zahl ein und gibt ihre Einmaleins-Reihe von 1 bis 10 aus.",
  'n = int(input("Zahl: "))\nfor i in range(1, 11):\n    print(f"{i} x {n} = {i * n}")\n', "Ein Zähler von 1 bis 10, das Ergebnis jeweils neu berechnet.", ein=[["3"], ["12"]])
L("Texte", "Wortlänge", "Das Programm liest ein Wort ein. Bis 4 Zeichen ist es „kurz“, bis 8 Zeichen „mittel“, ab 9 Zeichen „lang“. Ausgegeben wird zum Beispiel „Haus ist kurz (4 Zeichen).“",
  'wort = input("Wort: ")\nn = len(wort)\nif n <= 4:\n    art = "kurz"\nelif n <= 8:\n    art = "mittel"\nelse:\n    art = "lang"\nprint(f"{wort} ist {art} ({n} Zeichen).")\n',
  "Erst die Länge bestimmen, dann die Grenzen prüfen.", ein=[["Haus"], ["Garten"], ["Fahrradschloss"], ["Ei"]])
L("Texte", "Passwort-Stärke", "Das Programm liest ein Passwort ein und bewertet es: unter 8 Zeichen „schwach“, ab 8 Zeichen ohne Ziffer „mittel“, ab 8 Zeichen mit mindestens einer Ziffer „stark“.",
  'pw = input("Passwort: ")\nhat_ziffer = False\nfor z in pw:\n    if z.isdigit():\n        hat_ziffer = True\nif len(pw) < 8:\n    print("Stärke: schwach")\nelif not hat_ziffer:\n    print("Stärke: mittel")\nelse:\n    print("Stärke: stark")\n',
  "Für die Ziffer musst du jedes Zeichen anschauen. Texte können dir sagen, ob ein Zeichen eine Ziffer ist.", ein=[["abc1"], ["sonnenschein"], ["sonne2026"]],
  alt=['p = input()\nif len(p) < 8:\n    print("Stärke: schwach")\nelif any(c.isdigit() for c in p):\n    print("Stärke: stark")\nelse:\n    print("Stärke: mittel")\n'])
L("Entscheidungen", "Tagesgruß", "Das Programm liest die volle Stunde (0 bis 23) ein und grüßt passend: von 5 bis 10 Uhr „Guten Morgen!“, von 11 bis 17 Uhr „Guten Tag!“, von 18 bis 22 Uhr „Guten Abend!“, sonst „Gute Nacht!“.",
  'h = int(input("Stunde: "))\nif 5 <= h <= 10:\n    print("Guten Morgen!")\nelif 11 <= h <= 17:\n    print("Guten Tag!")\nelif 18 <= h <= 22:\n    print("Guten Abend!")\nelse:\n    print("Gute Nacht!")\n',
  "Vier Zeitbereiche – der letzte umfasst alles, was übrig bleibt.", ein=[["7"], ["11"], ["22"], ["23"], ["3"]])
L("Schleifen", "Gerade Zahlen", "Das Programm liest eine Zahl n ein und gibt alle geraden Zahlen von 2 bis n in einer Zeile aus, getrennt durch Leerzeichen.",
  'n = int(input("n: "))\nprint(*range(2, n + 1, 2))\n', "Zähl in Zweierschritten. Das Ende muss mit dazugehören, wenn es gerade ist.", ein=[["10"], ["7"], ["2"]],
  alt=['n = int(input())\nz = []\nfor i in range(1, n + 1):\n    if i % 2 == 0:\n        z.append(str(i))\nprint(" ".join(z))\n'])
L("Texte", "Zahlen-Palindrom", "Eine Zahl ist ein Palindrom, wenn sie vorwärts und rückwärts gleich gelesen wird, wie 12321. Das Programm liest eine Zahl ein und sagt, ob sie ein Palindrom ist.",
  'z = input("Zahl: ")\nif z == z[::-1]:\n    print(f"{z} ist ein Palindrom.")\nelse:\n    print(f"{z} ist kein Palindrom.")\n', "Vergleiche die Zahl mit ihrer Umkehrung.", ein=[["12321"], ["1234"], ["7"], ["1001"]])
L("Rechnen", "Body-Mass-Index", "Der BMI ist das Gewicht in kg geteilt durch die Größe in Metern zum Quadrat. Das Programm liest Gewicht und Größe (z. B. 1.75) ein, gibt den BMI mit einer Nachkommastelle aus und ordnet ihn ein: unter 18.5 Untergewicht, unter 25 Normalgewicht, sonst Übergewicht.",
  'gewicht = float(input("Gewicht in kg: "))\ngroesse = float(input("Größe in m: "))\nbmi = gewicht / groesse ** 2\nprint(f"BMI: {bmi:.1f}")\nif bmi < 18.5:\n    print("Untergewicht")\nelif bmi < 25:\n    print("Normalgewicht")\nelse:\n    print("Übergewicht")\n',
  "Erst rechnen, dann die Grenzen prüfen. Rundung nur bei der Ausgabe.", ein=[["70", "1.75"], ["50", "1.80"], ["95", "1.70"]])
L("Rechnen", "Tankrechner", "Das Programm liest die Strecke in km, den Verbrauch in Litern pro 100 km und den Literpreis ein. Es gibt den Spritbedarf mit einer und die Kosten mit zwei Nachkommastellen aus.",
  'km = float(input("Strecke: "))\nverbrauch = float(input("Verbrauch: "))\npreis = float(input("Literpreis: "))\nliter = km / 100 * verbrauch\nprint(f"Benötigt: {liter:.1f} Liter")\nprint(f"Kosten: {liter * preis:.2f} Euro")\n',
  "Wie viele Hunderter-Kilometer sind es? Daraus ergibt sich der Verbrauch.", ein=[["450", "6.5", "1.79"], ["100", "5", "2"]])
L("Rechnen", "Wechselgeld", "Das Programm liest einen Betrag in Cent ein und zerlegt ihn in möglichst wenige Münzen (200, 100, 50, 20, 10, 5, 2 und 1 Cent). Ausgegeben werden nur die Münzen, die vorkommen, die größte zuerst, zum Beispiel „2 x 50 Cent“. Zum Schluss steht da, wie viele Münzen es insgesamt sind.",
  'betrag = int(input("Cent: "))\ngesamt = 0\nfor muenze in [200, 100, 50, 20, 10, 5, 2, 1]:\n    anzahl = betrag // muenze\n    if anzahl > 0:\n        print(f"{anzahl} x {muenze} Cent")\n    gesamt = gesamt + anzahl\n    betrag = betrag % muenze\nprint(f"Münzen insgesamt: {gesamt}")\n',
  "Fang mit der größten Münze an. Wie oft passt sie? Mit dem Rest geht es zur nächsten.", ein=[["388"], ["5"], ["200"]])
L("Schleifen", "Temperatur-Tabelle", "Gib eine Tabelle aus, die 0, 20, 40, 60, 80 und 100 Grad Celsius in Fahrenheit umrechnet (mal 1.8 plus 32):",
  'for c in range(0, 101, 20):\n    print(f"{c} °C = {c * 1.8 + 32} °F")\n', "Die Celsius-Werte steigen immer um denselben Schritt.", req=[FOR, OHNE("212.0")],
  anzeige="0 °C = 32.0 °F\n20 °C = 68.0 °F\n…\n100 °C = 212.0 °F")
L("Texte", "Initialen", "Das Programm liest einen vollständigen Namen ein (beliebig viele Wörter) und gibt die Initialen mit Punkt aus, getrennt durch Leerzeichen.",
  'teile = input("Name: ").split()\nprint(" ".join(t[0].upper() + "." for t in teile))\n', "Zerleg den Namen in Wörter und nimm von jedem das erste Zeichen.",
  ein=[["Max Moritz Mustermann"], ["Anna Lena"], ["cher"]])
L("Listen", "Notenschnitt einer Zeile", "Das Programm liest eine Zeile mit Noten ein (ganze Zahlen von 1 bis 6, durch Leerzeichen getrennt). Es gibt den Durchschnitt mit zwei Nachkommastellen aus und danach „bestanden“, wenn er höchstens 4.0 ist, sonst „nicht bestanden“.",
  'noten = [int(t) for t in input("Noten: ").split()]\nschnitt = sum(noten) / len(noten)\nprint(f"Durchschnitt: {schnitt:.2f}")\nprint("bestanden" if schnitt <= 4 else "nicht bestanden")\n',
  "Erst in Zahlen umwandeln, dann Summe durch Anzahl.", ein=[["2 3 1 4"], ["5 5 4"], ["4 4 4"]])
L("Entscheidungen", "Rabattaktion", "Ab 50 Euro Einkaufswert gibt es 5 Prozent Rabatt, ab 100 Euro 10 Prozent. Das Programm liest den Einkaufswert ein und gibt den Rabatt und den zu zahlenden Betrag mit zwei Nachkommastellen aus.",
  'wert = float(input("Einkaufswert: "))\nif wert >= 100:\n    prozent = 10\nelif wert >= 50:\n    prozent = 5\nelse:\n    prozent = 0\nrabatt = wert * prozent / 100\nprint(f"Rabatt: {rabatt:.2f} Euro")\nprint(f"Zu zahlen: {wert - rabatt:.2f} Euro")\n',
  "Erst den passenden Prozentsatz finden, dann rechnen.", ein=[["105"], ["50"], ["49.99"]])

L("Rechnen", "Quersumme", "Die Quersumme ist die Summe aller Ziffern einer Zahl, bei 4711 also 13. Das Programm liest eine positive ganze Zahl ein und gibt ihre Quersumme aus.",
  'zahl = input("Zahl: ")\nsumme = 0\nfor z in zahl:\n    summe = summe + int(z)\nprint(f"Quersumme von {zahl}: {summe}")\n',
  "Geh die Ziffern einzeln durch – als Text ist das am einfachsten.", ein=[["4711"], ["9"], ["99999"]],
  alt=['n = int(input())\nq = 0\nm = n\nwhile m > 0:\n    q += m % 10\n    m //= 10\nprint(f"Quersumme von {n}: {q}")\n'])
L("Schleifen", "Countdown zum Start", "Das Programm liest eine Startzahl ein und gibt eine einzige Zeile aus: Sie beginnt mit „Countdown:“, zählt dann bis 1 herunter und endet mit „Start!“, alles durch Leerzeichen getrennt.",
  'n = int(input("Startzahl: "))\nteile = ["Countdown:"]\nwhile n > 0:\n    teile.append(str(n))\n    n = n - 1\nteile.append("Start!")\nprint(" ".join(teile))\n',
  "Sammle die Zahlen oder gib sie nacheinander ohne Zeilenumbruch aus.", ein=[["5"], ["1"], ["10"]])
L("Entscheidungen", "Schaltjahr?", "Ein Jahr ist ein Schaltjahr, wenn es durch 4 teilbar ist – außer es ist durch 100 teilbar, aber nicht durch 400. Das Programm liest ein Jahr ein und antwortet mit „Schaltjahr: ja“ oder „Schaltjahr: nein“.",
  'jahr = int(input("Jahr: "))\nif (jahr % 4 == 0 and jahr % 100 != 0) or jahr % 400 == 0:\n    print("Schaltjahr: ja")\nelse:\n    print("Schaltjahr: nein")\n',
  "Die Regel hat eine Ausnahme von der Ausnahme. Teste besonders 1900 und 2000.", ein=[["2024"], ["1900"], ["2000"], ["2026"]],
  falsch=['j = int(input())\nprint("Schaltjahr: ja" if j % 4 == 0 else "Schaltjahr: nein")\n'])
L("Rechnen", "Sekunden umrechnen", "Das Programm liest eine Anzahl Sekunden ein und gibt sie in Stunden, Minuten und Sekunden aus, zum Beispiel „1 h 2 min 5 s“.",
  's = int(input("Sekunden: "))\nh = s // 3600\nm = s % 3600 // 60\nprint(f"{h} h {m} min {s % 60} s")\n', "Erst die vollen Stunden, vom Rest die vollen Minuten, was übrig bleibt, sind Sekunden.",
  ein=[["3725"], ["59"], ["86400"]])
L("Entscheidungen", "Eintrittspreis", "Im Freizeitpark zahlen Kinder unter 6 Jahren nichts, bis einschließlich 17 Jahre kostet es 5 Euro, ab 65 Jahren 7 Euro, alle anderen zahlen 10 Euro. Das Programm liest das Alter ein und nennt den Preis.",
  'alter = int(input("Alter: "))\nif alter < 6:\n    preis = 0\nelif alter <= 17:\n    preis = 5\nelif alter >= 65:\n    preis = 7\nelse:\n    preis = 10\nprint(f"Eintritt: {preis} Euro")\n',
  "Ordne die Altersgruppen so, dass jede Prüfung nur noch die übrigen Fälle sieht.", ein=[["4"], ["17"], ["70"], ["30"], ["6"]])

# ================================================================ Mittel
M("Schleifen", "FizzBuzz", "Das Programm liest eine Zahl n ein und zählt von 1 bis n, alles in einer Zeile mit Leerzeichen dazwischen. Statt Vielfachen von 3 erscheint „Fizz“, statt Vielfachen von 5 „Buzz“, und statt Vielfachen von beiden „FizzBuzz“. Alle anderen Zahlen erscheinen ganz normal.",
  'n = int(input("n: "))\nteile = []\nfor i in range(1, n + 1):\n    if i % 15 == 0:\n        teile.append("FizzBuzz")\n    elif i % 3 == 0:\n        teile.append("Fizz")\n    elif i % 5 == 0:\n        teile.append("Buzz")\n    else:\n        teile.append(str(i))\nprint(" ".join(teile))\n',
  "Die Reihenfolge der Prüfungen ist entscheidend: Welcher Fall muss zuerst drankommen?", ein=[["15"], ["5"], ["20"]],
  alt=['for i in range(1, int(input()) + 1):\n    t = ("Fizz" if i % 3 == 0 else "") + ("Buzz" if i % 5 == 0 else "")\n    print(t or i, end=" ")\nprint()\n'],
  falsch=['n = int(input())\nfor i in range(1, n + 1):\n    if i % 3 == 0:\n        print("Fizz", end=" ")\n    elif i % 5 == 0:\n        print("Buzz", end=" ")\n    elif i % 15 == 0:\n        print("FizzBuzz", end=" ")\n    else:\n        print(i, end=" ")\nprint()\n'])
M("Schleifen", "Collatz-Folge", "Starte mit einer positiven Zahl. Ist sie gerade, halbiere sie, sonst nimm sie mal 3 und addiere 1. Das wiederholt sich, bis 1 erreicht ist. Das Programm liest die Startzahl ein, gibt die ganze Folge in einer Zeile aus (Leerzeichen dazwischen) und danach die Anzahl der Schritte.",
  'n = int(input("Startzahl: "))\nfolge = [n]\nwhile n != 1:\n    if n % 2 == 0:\n        n = n // 2\n    else:\n        n = 3 * n + 1\n    folge.append(n)\nprint(*folge)\nprint(f"Schritte: {len(folge) - 1}")\n',
  "Du weißt vorher nicht, wie oft es weitergeht – nur, wann Schluss ist.", ein=[["6"], ["1"], ["7"]])
M("Listen", "Wetterstation", "Das Programm liest fünf Temperaturen ein, jede in einer eigenen Zeile (Kommazahlen erlaubt). Es gibt die höchste, die niedrigste und den Durchschnitt aus, jeweils mit einer Nachkommastelle.",
  'werte = []\nfor i in range(5):\n    werte.append(float(input(f"Temperatur {i + 1}: ")))\nprint(f"Höchstwert: {max(werte):.1f}")\nprint(f"Tiefstwert: {min(werte):.1f}")\nprint(f"Durchschnitt: {sum(werte) / len(werte):.1f}")\n',
  "Sammle die Werte zuerst, dann werte sie aus.", ein=[["12.5", "14", "9.5", "11", "13"], ["-2", "0", "-5.5", "1", "-1"]])
M("Texte", "Palindrom-Satz", "Ein Satz ist ein Palindrom, wenn er rückwärts gelesen gleich bleibt – Groß-/Kleinschreibung, Leerzeichen und Satzzeichen zählen dabei nicht. Das Programm liest einen Satz ein und antwortet mit „Palindrom: ja“ oder „Palindrom: nein“.",
  'satz = input("Satz: ")\nnur = ""\nfor z in satz.lower():\n    if z.isalnum():\n        nur = nur + z\nif nur == nur[::-1]:\n    print("Palindrom: ja")\nelse:\n    print("Palindrom: nein")\n',
  "Bereinige den Satz zuerst, sodass nur noch Buchstaben und Ziffern in einer Schreibweise übrig sind.",
  ein=[["Ein Esel lese nie."], ["Hallo Welt"], ["Rentner"]])
M("Schleifen", "Vielfache von 3 und 5", "Unter 10 sind 3, 5, 6 und 9 Vielfache von 3 oder 5; ihre Summe ist 23. Das Programm liest eine Grenze ein und gibt die Summe aller Zahlen unterhalb dieser Grenze aus, die durch 3 oder durch 5 teilbar sind.",
  'grenze = int(input("Grenze: "))\nsumme = 0\nfor i in range(1, grenze):\n    if i % 3 == 0 or i % 5 == 0:\n        summe = summe + i\nprint(f"Summe: {summe}")\n',
  "Zahlen wie 15 sind durch beide teilbar – sie dürfen nur einmal zählen.", ein=[["10"], ["1000"], ["16"]],
  falsch=['g = int(input())\nprint(f"Summe: {sum(range(3, g, 3)) + sum(range(5, g, 5))}")\n'])
M("Texte", "Wörter umdrehen", "Das Programm liest einen Satz ein und gibt seine Wörter in umgekehrter Reihenfolge aus, jeweils mit einem Leerzeichen dazwischen.",
  'woerter = input("Satz: ").split()\nwoerter.reverse()\nprint(" ".join(woerter))\n', "Zerlege den Satz in Wörter, dreh die Reihenfolge um und setz alles wieder zusammen.",
  ein=[["Python macht richtig Spaß"], ["Hallo"], ["eins zwei drei"]])
M("Listen", "Kassenzettel", "Das Programm liest Artikel ein, jeweils Name und Preis in einer Zeile, z. B. „Brot 2.49“. Mit „fertig“ ist Schluss. Danach gibt es die Anzahl der Artikel, die Summe und den teuersten Artikel aus.",
  'anzahl = 0\nsumme = 0\nteuerster = ""\nhoechster = -1\nwhile True:\n    zeile = input("Artikel: ")\n    if zeile == "fertig":\n        break\n    name, preis = zeile.rsplit(" ", 1)\n    preis = float(preis)\n    anzahl = anzahl + 1\n    summe = summe + preis\n    if preis > hoechster:\n        hoechster = preis\n        teuerster = name\nprint(f"Artikel: {anzahl}")\nprint(f"Summe: {summe:.2f} Euro")\nprint(f"Am teuersten: {teuerster} ({hoechster:.2f} Euro)")\n',
  "Zerleg jede Zeile in Name und Preis. Merk dir unterwegs Summe und Höchstwert.", ein=[["Brot 2.49", "Milch 1.19", "Käse 4.99", "fertig"], ["Apfel 0.5", "fertig"]])
M("Schleifen", "Teiler und vollkommene Zahlen", "Das Programm liest eine Zahl ein und gibt alle ihre Teiler in einer Zeile aus, getrennt durch Komma und Leerzeichen. Ist die Summe aller Teiler außer der Zahl selbst genau die Zahl, folgt „vollkommene Zahl“, sonst „keine vollkommene Zahl“.",
  'n = int(input("Zahl: "))\nteiler = [t for t in range(1, n + 1) if n % t == 0]\nprint(", ".join(str(t) for t in teiler))\nif sum(teiler) - n == n:\n    print("vollkommene Zahl")\nelse:\n    print("keine vollkommene Zahl")\n',
  "Ein Teiler lässt keinen Rest. Für die zweite Frage zählt die Zahl selbst nicht mit.", ein=[["6"], ["12"], ["28"]])
M("Zufall", "Würfelstatistik", "Zwei Würfel werden 1000-mal geworfen, die Augen jedes Wurfs addiert. Das Programm liest einen Startwert für den Zufallsgenerator ein und gibt aus, welche Augensumme am häufigsten vorkam und wie oft.",
  'import random\nrandom.seed(int(input("Startwert: ")))\nzaehler = {}\nfor i in range(1000):\n    s = random.randint(1, 6) + random.randint(1, 6)\n    zaehler[s] = zaehler.get(s, 0) + 1\nbeste = max(zaehler, key=zaehler.get)\nprint(f"Am häufigsten: {beste} ({zaehler[beste]}-mal)")\n',
  "Zähl für jede mögliche Summe mit, wie oft sie auftaucht. Würfle beide Würfel nacheinander.", ein=[["2026"], ["7"]])
M("Fehler", "Sichere Bestellmenge", "Das Programm fragt so lange nach einer Bestellmenge, bis eine ganze Zahl von 1 bis 99 eingegeben wird. Bei Text kommt „Bitte eine Zahl eingeben.“, bei Zahlen außerhalb „Nur 1 bis 99 möglich.“ Am Ende: „Bestellt: … Stück“.",
  'while True:\n    try:\n        menge = int(input("Menge: "))\n    except ValueError:\n        print("Bitte eine Zahl eingeben.")\n        continue\n    if 1 <= menge <= 99:\n        break\n    print("Nur 1 bis 99 möglich.")\nprint(f"Bestellt: {menge} Stück")\n',
  "Ein Fehler beim Umwandeln darf das Programm nicht beenden.", ein=[["zehn", "0", "12"], ["5"], ["100", "abc", "99"]], req=[TRY])
M("Klassen", "Spielfigur", "Eine Spielfigur hat einen Namen, Erfahrungspunkte und eine Stufe (Start: Stufe 1). Je volle 100 Punkte steigt sie eine Stufe auf. Das Programm liest den Namen und dann eine Zeile mit gesammelten Punkten ein (Leerzeichen dazwischen). Bei jedem Aufstieg erscheint „Name erreicht Stufe X!“, am Ende der Endstand.",
  'class Figur:\n    def __init__(self, name):\n        self.name = name\n        self.punkte = 0\n        self.stufe = 1\n\n    def sammeln(self, p):\n        self.punkte = self.punkte + p\n        while self.punkte >= self.stufe * 100:\n            self.stufe = self.stufe + 1\n            print(f"{self.name} erreicht Stufe {self.stufe}!")\n\n\nheld = Figur(input("Name: "))\nfor t in input("Punkte: ").split():\n    held.sammeln(int(t))\nprint(f"{held.name}: Stufe {held.stufe}, {held.punkte} Punkte")\n',
  "Ein großer Punktegewinn kann mehrere Stufen auf einmal bringen.", ein=[["Lina", "40 70 250"], ["Tom", "99"]], req=[KLASSE])
M("Texte", "Längstes Wort", "Das Programm liest einen Satz ein und gibt das längste Wort und seine Länge aus. Satzzeichen am Wortende zählen nicht mit. Gibt es mehrere gleich lange, gewinnt das erste.",
  'satz = input("Satz: ")\nbestes = ""\nfor w in satz.split():\n    w = w.strip(".,!?;:")\n    if len(w) > len(bestes):\n        bestes = w\nprint(f"Längstes Wort: {bestes} ({len(bestes)} Zeichen)")\n',
  "Geh die Wörter durch und merk dir das bisher längste. Bei Gleichstand bleibt das alte.",
  ein=[["Heute scheint die Sonne wunderbar."], ["Ich mag Tee, du Kaffee!"], ["Rot Gelb Blau"]])
M("Algorithmen", "Römische Zahlen", "Das Programm liest eine Zahl von 1 bis 3999 ein und gibt sie als römische Zahl aus, also zum Beispiel 1994 als MCMXCIV.",
  'n = int(input("Zahl: "))\nwerte = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),\n         (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]\nergebnis = ""\nfor wert, zeichen in werte:\n    while n >= wert:\n        ergebnis = ergebnis + zeichen\n        n = n - wert\nprint(ergebnis)\n',
  "Denk an die Sonderfälle wie 4, 9, 40 oder 900. Fang immer mit dem größten Wert an, der noch passt.", ein=[["1994"], ["4"], ["3888"], ["2026"]])
M("Schleifen", "Fibonacci-Zahlen", "Die Fibonacci-Folge beginnt mit 0 und 1, jede weitere Zahl ist die Summe der beiden davor. Das Programm liest n ein (mindestens 2) und gibt die ersten n Zahlen der Folge in einer Zeile aus.",
  'n = int(input("n: "))\na, b = 0, 1\nzahlen = []\nfor i in range(n):\n    zahlen.append(a)\n    a, b = b, a + b\nprint(*zahlen)\n', "Du brauchst immer nur die letzten beiden Zahlen.", ein=[["10"], ["2"], ["15"]])
M("Listen", "Notenspiegel", "Das Programm liest eine Zeile mit Schulnoten (1 bis 6, Leerzeichen dazwischen) ein und gibt für jede Note von 1 bis 6 eine Zeile mit so vielen Sternen aus, wie die Note vorkommt.",
  'noten = input("Noten: ").split()\nfor note in range(1, 7):\n    print(f"{note}: " + "*" * noten.count(str(note)))\n', "Zähl für jede Note, wie oft sie vorkommt. Auch Noten ohne Treffer bekommen eine Zeile.",
  ein=[["2 3 2 1 4 2 3 6"], ["1 1 1"]])
M("Rechnen", "Zeitspanne", "Das Programm liest zwei Uhrzeiten am selben Tag im Format HH:MM ein (die zweite liegt später) und gibt aus, wie viele Stunden und Minuten dazwischen liegen.",
  'h1, m1 = input("Start: ").split(":")\nh2, m2 = input("Ende: ").split(":")\ndiff = (int(h2) * 60 + int(m2)) - (int(h1) * 60 + int(m1))\nprint(f"Dauer: {diff // 60} Std {diff % 60} Min")\n',
  "Rechne beide Uhrzeiten in Minuten seit Mitternacht um.", ein=[["08:15", "16:40"], ["09:50", "10:05"], ["00:00", "23:59"]])
M("Entscheidungen", "Schaltjahre zählen", "Ein Jahr ist ein Schaltjahr, wenn es durch 4 teilbar ist – außer es ist durch 100 teilbar, aber nicht durch 400. Das Programm liest ein Start- und ein Endjahr ein und gibt alle Schaltjahre dazwischen (beide eingeschlossen) in einer Zeile aus und dann ihre Anzahl.",
  'a = int(input("Von: "))\nb = int(input("Bis: "))\njahre = []\nfor j in range(a, b + 1):\n    if (j % 4 == 0 and j % 100 != 0) or j % 400 == 0:\n        jahre.append(j)\nprint(*jahre)\nprint(f"Anzahl: {len(jahre)}")\n',
  "Die Regel hat zwei Ausnahmen. Teste besonders die Jahrhundertjahre.", ein=[["1896", "1912"], ["1999", "2001"]])
M("Schleifen", "Sparziel", "Das Programm liest ein Startguthaben, einen Jahreszins in Prozent und ein Sparziel ein. Die Zinsen werden jedes Jahr dazugerechnet. Es gibt aus, nach wie vielen Jahren das Ziel erreicht ist und wie hoch das Guthaben dann ist (zwei Nachkommastellen).",
  'geld = float(input("Startguthaben: "))\nzins = float(input("Zins in %: "))\nziel = float(input("Ziel: "))\njahre = 0\nwhile geld < ziel:\n    geld = geld * (1 + zins / 100)\n    jahre = jahre + 1\nprint(f"Ziel erreicht nach {jahre} Jahren: {geld:.2f} Euro")\n',
  "Wiederhole die Verzinsung, solange das Ziel noch nicht erreicht ist.", ein=[["1000", "5", "1500"], ["2000", "3", "2000"], ["500", "10", "1000"]])
M("Algorithmen", "ggT und kgV", "Das Programm liest zwei positive ganze Zahlen ein und gibt ihren größten gemeinsamen Teiler und ihr kleinstes gemeinsames Vielfaches aus.",
  'a = int(input("Erste Zahl: "))\nb = int(input("Zweite Zahl: "))\nx, y = a, b\nwhile y != 0:\n    x, y = y, x % y\nprint(f"ggT: {x}")\nprint(f"kgV: {a * b // x}")\n',
  "Ein alter Trick von Euklid: Ersetze immer die größere Zahl durch den Rest. Das kgV folgt dann aus dem ggT.", ein=[["12", "18"], ["7", "5"], ["48", "36"]],
  alt=['import math\na = int(input())\nb = int(input())\ng = math.gcd(a, b)\nprint(f"ggT: {g}")\nprint(f"kgV: {a * b // g}")\n'])
M("Dictionaries", "Vokale zählen", "Das Programm liest einen Text ein und zählt, wie oft jeder der Vokale a, e, i, o und u vorkommt (Groß- und Kleinschreibung egal). Für jeden Vokal erscheint eine Zeile, z. B. „a: 3“.",
  'text = input("Text: ").lower()\nfor v in "aeiou":\n    print(f"{v}: {text.count(v)}")\n', "Geh die fünf Vokale nacheinander durch.", ein=[["Programmieren macht Spaß"], ["UHU"]])

M("Algorithmen", "Primfaktoren", "Jede Zahl ab 2 lässt sich als Produkt von Primzahlen schreiben, zum Beispiel 60 = 2 · 2 · 3 · 5. Das Programm liest eine Zahl ab 2 ein und gibt diese Zerlegung aus, die kleinsten Faktoren zuerst, mit „ · “ dazwischen.",
  'n = int(input("Zahl: "))\nrest = n\nfaktoren = []\nt = 2\nwhile rest > 1:\n    if rest % t == 0:\n        faktoren.append(str(t))\n        rest = rest // t\n    else:\n        t = t + 1\nprint(f"{n} = " + " · ".join(faktoren))\n',
  "Teile so lange durch den kleinsten möglichen Teiler, wie es ohne Rest geht. Dann probier den nächsten.", ein=[["60"], ["13"], ["1024"], ["99"]])
M("Texte", "Wort-Statistik", "Das Programm liest einen Satz ein und gibt aus, wie viele Wörter er hat, wie viele Zeichen ohne Leerzeichen und wie lang ein Wort im Durchschnitt ist (eine Nachkommastelle).",
  'woerter = input("Satz: ").split()\nzeichen = sum(len(w) for w in woerter)\nprint(f"Wörter: {len(woerter)}")\nprint(f"Zeichen ohne Leerzeichen: {zeichen}")\nprint(f"Durchschnittliche Wortlänge: {zeichen / len(woerter):.1f}")\n',
  "Zerleg den Satz in Wörter. Die Zeichen zählst du über alle Wörter zusammen.", ein=[["Python ist eine tolle Sprache"], ["Hallo"]])
M("Listen", "Doppelte entfernen", "Das Programm liest eine Zeile mit Wörtern ein (Leerzeichen dazwischen) und gibt jedes Wort nur einmal aus – in der Reihenfolge, in der es zum ersten Mal vorkommt. Danach steht da, wie viele Doppelte entfernt wurden.",
  'woerter = input("Wörter: ").split()\neinmal = []\nfor w in woerter:\n    if w not in einmal:\n        einmal.append(w)\nprint(" ".join(einmal))\nprint(f"Entfernt: {len(woerter) - len(einmal)}")\n',
  "Merk dir, welche Wörter du schon gesehen hast. Die Reihenfolge muss erhalten bleiben.", ein=[["rot blau rot grün blau rot"], ["eins zwei drei"]],
  alt=['w = input().split()\ne = list(dict.fromkeys(w))\nprint(*e)\nprint(f"Entfernt: {len(w) - len(e)}")\n'],
  falsch=['w = input().split()\ne = sorted(set(w))\nprint(*e)\nprint(f"Entfernt: {len(w) - len(e)}")\n'])
M("Schleifen", "Narzisstische Zahlen", "Eine dreistellige Zahl ist narzisstisch, wenn die Summe der dritten Potenzen ihrer Ziffern wieder die Zahl selbst ergibt. Gib alle dreistelligen narzisstischen Zahlen in einer Zeile aus:",
  'treffer = []\nfor zahl in range(100, 1000):\n    h, z, e = zahl // 100, zahl // 10 % 10, zahl % 10\n    if h ** 3 + z ** 3 + e ** 3 == zahl:\n        treffer.append(zahl)\nprint(*treffer)\n',
  "Probier alle dreistelligen Zahlen durch und zerleg jede in ihre drei Ziffern.", req=[OHNE("153", "370", "371", "407")])
M("Fehler", "Taschenrechner", "Das Programm liest eine Rechnung wie „12 + 3“ ein (Zahl, Leerzeichen, eines der Zeichen + - * /, Leerzeichen, Zahl) und gibt das Ergebnis aus. Bei einer Division durch 0 kommt „Fehler: Division durch 0“, bei einem unbekannten Rechenzeichen „Fehler: unbekanntes Zeichen“.",
  'a, op, b = input("Rechnung: ").split()\na = float(a)\nb = float(b)\nif op == "+":\n    print(f"Ergebnis: {a + b:g}")\nelif op == "-":\n    print(f"Ergebnis: {a - b:g}")\nelif op == "*":\n    print(f"Ergebnis: {a * b:g}")\nelif op == "/":\n    if b == 0:\n        print("Fehler: Division durch 0")\n    else:\n        print(f"Ergebnis: {a / b:g}")\nelse:\n    print("Fehler: unbekanntes Zeichen")\n',
  "Zerleg die Eingabe in drei Teile und entscheide je nach Rechenzeichen. Den Sonderfall beim Teilen vorher abfangen.",
  ein=[["12 * 3"], ["7 / 2"], ["5 / 0"], ["2 ^ 3"], ["1.5 - 4"]])

M("Rechnen", "Download nach Detmold", "Das Büro in Detmold hat nur eine schlechte DSL-Leitung mit 6 Megabit pro Sekunde. Das Programm liest die Größe einer Datei in Megabyte ein und gibt aus, wie viele Sekunden der Download dauert, auf eine Nachkommastelle gerundet. Die Ausgabe beginnt mit „Dauer:“ und endet mit „Sekunden“.",
  'mb = float(input("Dateigröße in MB: "))\nsekunden = mb * 8 / 6\nprint(f"Dauer: {sekunden:.1f} Sekunden")\n',
  "Die Leitung rechnet in Bit, die Datei in Byte. Bring beides auf dieselbe Einheit, dann teilst du.", ein=[["60"], ["3"], ["10"], ["100"], ["0.5"]],
  falsch=['mb = float(input())\nprint(f"Dauer: {mb / 6:.1f} Sekunden")\n', 'mb = float(input())\nprint(f"Dauer: {mb * 6 / 8:.1f} Sekunden")\n'])

# ================================================================ Schwer
S("Texte", "Caesar-Verschlüsselung", "Das Programm liest einen Text und eine Verschiebung ein. Jeder Buchstabe von a bis z wird im Alphabet um so viele Stellen weitergeschoben (nach z geht es bei a weiter), die Groß-/Kleinschreibung bleibt erhalten. Alle anderen Zeichen bleiben unverändert. Negative Verschiebungen entschlüsseln.",
  'text = input("Text: ")\nk = int(input("Verschiebung: "))\nergebnis = ""\nfor z in text:\n    if "a" <= z <= "z":\n        ergebnis += chr((ord(z) - 97 + k) % 26 + 97)\n    elif "A" <= z <= "Z":\n        ergebnis += chr((ord(z) - 65 + k) % 26 + 65)\n    else:\n        ergebnis += z\nprint(ergebnis)\n',
  "Jeder Buchstabe hat eine Position im Alphabet. Wenn du über das Ende hinausläufst, hilft dir der Rest einer Division.",
  ein=[["Hallo, Welt!", "3"], ["Kdoor, Zhow!", "-3"], ["xyz", "4"]])
S("Algorithmen", "Primzahlen bis n", "Das Programm liest eine Zahl n ein und gibt alle Primzahlen bis einschließlich n in einer Zeile aus und danach, wie viele es sind.",
  'n = int(input("n: "))\nist_prim = [True] * (n + 1)\nprimzahlen = []\nfor i in range(2, n + 1):\n    if ist_prim[i]:\n        primzahlen.append(i)\n        for v in range(i * i, n + 1, i):\n            ist_prim[v] = False\nprint(*primzahlen)\nprint(f"Anzahl: {len(primzahlen)}")\n',
  "Eine Primzahl hat genau zwei Teiler. Schneller geht es, wenn du die Vielfachen jeder gefundenen Primzahl wegstreichst.",
  ein=[["30"], ["2"], ["100"]],
  alt=['n = int(input())\np = [z for z in range(2, n + 1) if all(z % t for t in range(2, int(z ** 0.5) + 1))]\nprint(*p)\nprint(f"Anzahl: {len(p)}")\n'])
S("Algorithmen", "Klammern prüfen", "Das Programm liest einen Ausdruck ein und prüft, ob alle runden, eckigen und geschweiften Klammern richtig paarweise geschlossen werden – in der richtigen Reihenfolge. Andere Zeichen werden ignoriert. Ausgabe: „korrekt“ oder „fehlerhaft“.",
  'paare = {")": "(", "]": "[", "}": "{"}\nstapel = []\nok = True\nfor z in input("Ausdruck: "):\n    if z in "([{":\n        stapel.append(z)\n    elif z in paare:\n        if not stapel or stapel.pop() != paare[z]:\n            ok = False\n            break\nif stapel:\n    ok = False\nprint("korrekt" if ok else "fehlerhaft")\n',
  "Die zuletzt geöffnete Klammer muss zuerst geschlossen werden. Merk dir die offenen Klammern wie auf einem Stapel.",
  ein=[["{[a + (b * c)] - d}"], ["(a + b]"], ["((x)"], ["x)("]],
  falsch=['t = input()\nprint("korrekt" if t.count("(") == t.count(")") and t.count("[") == t.count("]") and t.count("{") == t.count("}") else "fehlerhaft")\n'])
S("Algorithmen", "Luhn-Prüfung", "Viele Kartennummern enthalten eine Prüfziffer nach dem Luhn-Verfahren: Von rechts beginnend wird jede zweite Ziffer verdoppelt (die letzte Ziffer selbst nicht); ist das Ergebnis größer als 9, zieht man 9 ab. Ist die Summe aller Ziffern durch 10 teilbar, ist die Nummer gültig. Das Programm liest eine Nummer ein (Leerzeichen erlaubt) und antwortet mit „Ergebnis: gültig“ oder „Ergebnis: ungültig“.",
  'nummer = input("Nummer: ").replace(" ", "")\nsumme = 0\nfor i, z in enumerate(reversed(nummer)):\n    d = int(z)\n    if i % 2 == 1:\n        d = d * 2\n        if d > 9:\n            d = d - 9\n    summe = summe + d\nprint("Ergebnis: gültig" if summe % 10 == 0 else "Ergebnis: ungültig")\n',
  "Dreh die Ziffernfolge um, dann ist leichter zu erkennen, welche Stellen verdoppelt werden.",
  ein=[["4539 3195 0343 6467"], ["8273 1232 7352 0569"], ["059"], ["095"]])
S("Texte", "Anagramme", "Zwei Wörter sind Anagramme, wenn sie aus genau denselben Buchstaben bestehen, wie „Lager“ und „Regal“. Groß-/Kleinschreibung und Leerzeichen spielen keine Rolle. Das Programm liest zwei Wörter ein und antwortet mit „Anagramm: ja“ oder „Anagramm: nein“.",
  'a = input("Erstes Wort: ").lower().replace(" ", "")\nb = input("Zweites Wort: ").lower().replace(" ", "")\nprint("Anagramm: ja" if sorted(a) == sorted(b) else "Anagramm: nein")\n',
  "Wenn du die Buchstaben beider Wörter ordnest, kannst du sie direkt vergleichen.",
  ein=[["Lager", "Regal"], ["Hallo", "Halo"], ["Lampe", "Palme"], ["Ofen", "Ofen s"]],
  falsch=['a = input().lower()\nb = input().lower()\nprint("Anagramm: ja" if set(a) == set(b) else "Anagramm: nein")\n'])
S("Dictionaries", "Worthäufigkeit", "Das Programm liest einen Text ein und gibt die drei häufigsten Wörter mit ihrer Anzahl aus. Groß-/Kleinschreibung und die Satzzeichen . , ! ? zählen nicht. Bei gleicher Anzahl kommt das Wort zuerst, das im Text früher auftaucht.",
  'text = input("Text: ").lower()\nfor z in ".,!?":\n    text = text.replace(z, "")\nzaehler = {}\nfor w in text.split():\n    zaehler[w] = zaehler.get(w, 0) + 1\nliste = sorted(zaehler.items(), key=lambda p: -p[1])\nfor wort, anzahl in liste[:3]:\n    print(f"{wort}: {anzahl}")\n',
  "Zähl zuerst jedes Wort. Beim Sortieren hilft dir, dass Python bei Gleichstand die bisherige Reihenfolge behält.",
  ein=[["Der Hund und die Katze. Der Hund bellt, die Katze nicht! Der Rest schläft."], ["eins zwei zwei drei drei drei"]])
S("Texte", "Lauflängenkodierung", "Bei der Lauflängenkodierung wird jede Folge gleicher Zeichen durch das Zeichen und die Länge der Folge ersetzt: aus „aaabcc“ wird „a3b1c2“. Das Programm liest einen Text ein und gibt ihn kodiert aus.",
  'text = input("Text: ")\nergebnis = ""\ni = 0\nwhile i < len(text):\n    j = i\n    while j < len(text) and text[j] == text[i]:\n        j += 1\n    ergebnis += text[i] + str(j - i)\n    i = j\nprint(ergebnis)\n',
  "Merk dir, welches Zeichen gerade läuft und wie oft es schon kam. Wechselt das Zeichen, ist die Folge fertig.",
  ein=[["aaabcc"], ["WWWWWWBWWW"], ["x"]],
  alt=['from itertools import groupby\nprint("".join(k + str(len(list(g))) for k, g in groupby(input())))\n'])
S("Texte", "Lauflängen entpacken", "Jetzt umgekehrt: Das Programm liest einen kodierten Text wie „a3b1c12“ ein (Zeichen, dann eine ein- oder mehrstellige Anzahl) und gibt den ursprünglichen Text aus.",
  'kodiert = input("Kodiert: ")\nergebnis = ""\ni = 0\nwhile i < len(kodiert):\n    zeichen = kodiert[i]\n    i += 1\n    zahl = ""\n    while i < len(kodiert) and kodiert[i].isdigit():\n        zahl += kodiert[i]\n        i += 1\n    ergebnis += zeichen * int(zahl)\nprint(ergebnis)\n',
  "Die Anzahl kann mehrere Ziffern haben. Lies Ziffern, solange welche kommen.",
  ein=[["a3b1c2"], ["x12"], ["W6B1W3"]],
  falsch=['k = input()\nprint("".join(k[i] * int(k[i + 1]) for i in range(0, len(k), 2)))\n'])
S("Klassen", "Brüche addieren", "Das Programm liest zwei Brüche im Format „Zähler/Nenner“ ein, addiert sie und gibt das Ergebnis vollständig gekürzt aus. Ist der Nenner danach 1, erscheint nur die ganze Zahl.",
  'from math import gcd\n\n\nclass Bruch:\n    def __init__(self, z, n):\n        g = gcd(z, n)\n        self.z = z // g\n        self.n = n // g\n\n    def plus(self, other):\n        return Bruch(self.z * other.n + other.z * self.n, self.n * other.n)\n\n    def __str__(self):\n        return str(self.z) if self.n == 1 else f"{self.z}/{self.n}"\n\n\ndef lesen(text):\n    z, n = text.split("/")\n    return Bruch(int(z), int(n))\n\n\na = lesen(input("Erster Bruch: "))\nb = lesen(input("Zweiter Bruch: "))\nprint(f"{a} + {b} = {a.plus(b)}")\n',
  "Bring beide Brüche auf einen gemeinsamen Nenner. Gekürzt wird mit dem größten gemeinsamen Teiler.",
  ein=[["1/2", "1/3"], ["3/4", "1/4"], ["2/6", "1/6"]], req=[KLASSE],
  alt=['from fractions import Fraction\nclass B:\n    pass\na = Fraction(input())\nb = Fraction(input())\nprint(f"{a} + {b} = {a + b}")\n'])
S("Algorithmen", "Binärzahlen", "Das Programm liest eine ganze Zahl ab 0 ein und gibt sie im Zweiersystem aus, außerdem die Anzahl der Einsen darin. Die Umrechnung soll ohne fertige Umrechnungsfunktion von Python klappen.",
  'n = int(input("Zahl: "))\nbinaer = ""\nif n == 0:\n    binaer = "0"\nwhile n > 0:\n    binaer = str(n % 2) + binaer\n    n = n // 2\nprint(f"Binär: {binaer}")\nprint(f"Einsen: {binaer.count(\'1\')}")\n',
  "Teile immer wieder durch 2 und notiere den Rest. Die Reste ergeben die Binärzahl – von hinten gelesen.",
  ein=[["13"], ["0"], ["255"], ["1024"]], req=[R(r"(?s)\A(?!.*\b(?:bin|format)\s*\()(?!.*:b\})", "Die Umrechnung soll ohne fertige Umrechnungsfunktion passieren.", True)])
S("Listen", "Tic-Tac-Toe-Schiedsrichter", "Das Programm liest drei Zeilen eines Tic-Tac-Toe-Felds ein, jede mit drei Zeichen aus X, O und - (leer), z. B. „XO-“. Es gibt aus, wer gewonnen hat („X gewinnt!“ oder „O gewinnt!“), sonst „Unentschieden.“ wenn das Feld voll ist, sonst „Das Spiel läuft noch.“",
  'feld = [input(f"Zeile {i + 1}: ") for i in range(3)]\nlinien = []\nfor i in range(3):\n    linien.append(feld[i])\n    linien.append(feld[0][i] + feld[1][i] + feld[2][i])\nlinien.append(feld[0][0] + feld[1][1] + feld[2][2])\nlinien.append(feld[0][2] + feld[1][1] + feld[2][0])\nif "XXX" in linien:\n    print("X gewinnt!")\nelif "OOO" in linien:\n    print("O gewinnt!")\nelif "-" not in "".join(feld):\n    print("Unentschieden.")\nelse:\n    print("Das Spiel läuft noch.")\n',
  "Es gibt acht Linien: drei Zeilen, drei Spalten und zwei Diagonalen.",
  ein=[["XOX", "OXO", "--X"], ["OXX", "OX-", "O--"], ["XOX", "XOO", "OXX"], ["X--", "-O-", "---"], ["-OX", "-XO", "XO-"]])
S("Klassen", "Rangliste", "Das Programm liest Spielergebnisse ein, jeweils „Name Punkte Sekunden“ in einer Zeile, bis eine leere Zeile kommt. Danach gibt es die Rangliste aus: mehr Punkte zuerst, bei gleichen Punkten gewinnt die kürzere Zeit. Format: „1. Name – Punkte Punkte, Sekunden s“.",
  'class Ergebnis:\n    def __init__(self, name, punkte, zeit):\n        self.name = name\n        self.punkte = punkte\n        self.zeit = zeit\n\n\nliste = []\nwhile True:\n    zeile = input("Ergebnis: ")\n    if zeile == "":\n        break\n    name, p, s = zeile.split()\n    liste.append(Ergebnis(name, int(p), int(s)))\nliste.sort(key=lambda e: (-e.punkte, e.zeit))\nfor platz, e in enumerate(liste, 1):\n    print(f"{platz}. {e.name} – {e.punkte} Punkte, {e.zeit} s")\n',
  "Sortiere nach zwei Merkmalen. Eines davon soll absteigend, das andere aufsteigend sein.",
  ein=[["Mia 80 95", "Ben 95 120", "Ali 80 70", ""], ["Solo 10 10", ""]], req=[KLASSE])
S("Rechnen", "Zeiten addieren", "Das Programm liest Zeitdauern im Format „Stunden:Minuten“ ein (z. B. „1:45“), bis eine leere Zeile kommt. Es gibt die Gesamtdauer als „Gesamt: 3:05“ aus – Minuten immer zweistellig.",
  'gesamt = 0\nwhile True:\n    zeile = input("Dauer: ")\n    if zeile == "":\n        break\n    h, m = zeile.split(":")\n    gesamt += int(h) * 60 + int(m)\nprint(f"Gesamt: {gesamt // 60}:{gesamt % 60:02d}")\n',
  "Rechne alles in Minuten und erst ganz am Ende zurück.", ein=[["1:45", "0:50", "0:30", ""], ["10:05", ""], ["0:59", "0:01", ""]])
S("Algorithmen", "Römisch zu Zahl", "Das Programm liest eine römische Zahl ein (z. B. MCMXCIV) und gibt sie als normale Zahl aus. Steht ein kleineres Zeichen vor einem größeren, wird es abgezogen.",
  'werte = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}\nr = input("Römisch: ").upper()\nsumme = 0\nfor i in range(len(r)):\n    w = werte[r[i]]\n    if i + 1 < len(r) and werte[r[i + 1]] > w:\n        summe -= w\n    else:\n        summe += w\nprint(summe)\n',
  "Vergleiche jedes Zeichen mit seinem rechten Nachbarn.", ein=[["MCMXCIV"], ["IV"], ["MMXXVI"], ["XLII"]])
S("Algorithmen", "Wochentag berechnen", "Das Programm liest ein Datum im Format TT.MM.JJJJ ein und gibt den Wochentag auf Deutsch aus, z. B. „Samstag“.",
  'import datetime\nt, m, j = input("Datum: ").split(".")\ntage = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]\nprint(tage[datetime.date(int(j), int(m), int(t)).weekday()])\n',
  "Du kannst selbst rechnen (z. B. mit der Formel von Zeller) oder dir von einem Modul helfen lassen. Die Namen der Tage musst du selbst liefern.",
  ein=[["05.12.2026"], ["01.01.2000"], ["24.12.1990"], ["29.02.2024"]],
  alt=['t, m, j = map(int, input().split("."))\nif m < 3:\n    m += 12\n    j -= 1\nk, J = j % 100, j // 100\nh = (t + 13 * (m + 1) // 5 + k + k // 4 + J // 4 + 5 * J) % 7\nprint(["Samstag", "Sonntag", "Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag"][h])\n'])
S("Listen", "Pascalsches Dreieck", "Im Pascalschen Dreieck beginnt und endet jede Zeile mit 1, jede andere Zahl ist die Summe der beiden Zahlen schräg darüber. Das Programm liest die Anzahl der Zeilen ein und gibt das Dreieck aus, Zahlen durch Leerzeichen getrennt (ohne Einrückung). Darunter steht die Summe der letzten Zeile.",
  'n = int(input("Zeilen: "))\nzeile = [1]\nfor i in range(n):\n    print(*zeile)\n    letzte = zeile\n    zeile = [1] + [zeile[k] + zeile[k + 1] for k in range(len(zeile) - 1)] + [1]\nprint(f"Summe der letzten Zeile: {sum(letzte)}")\n',
  "Jede Zeile lässt sich aus der vorherigen berechnen.", ein=[["5"], ["1"], ["8"]])
S("Dictionaries", "Morsecode", "Das Programm liest einen Text aus Buchstaben (A bis Z) und Leerzeichen ein und gibt ihn als Morsecode aus. Zwischen Buchstaben steht ein Leerzeichen, zwischen Wörtern ein „/“ mit Leerzeichen davor und danach.",
  'morse = {"A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.", "G": "--.", "H": "....", "I": "..",\n         "J": ".---", "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",\n         "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--", "Z": "--.."}\nwoerter = input("Text: ").upper().split()\nprint(" / ".join(" ".join(morse[b] for b in w) for w in woerter))\n',
  "Leg eine Übersetzungstabelle an. Wörter und Buchstaben werden unterschiedlich getrennt.",
  ein=[["SOS"], ["Hallo Welt"], ["Python macht Spass"]])
S("Mengen", "Pangramm-Prüfer", "Ein Pangramm enthält jeden Buchstaben von a bis z mindestens einmal. Das Programm liest einen Satz ein und antwortet mit „Pangramm!“ oder nennt die fehlenden Buchstaben in alphabetischer Reihenfolge, z. B. „Es fehlen: q, x, y“.",
  'satz = set(input("Satz: ").lower())\nfehlend = [b for b in "abcdefghijklmnopqrstuvwxyz" if b not in satz]\nif fehlend:\n    print("Es fehlen: " + ", ".join(fehlend))\nelse:\n    print("Pangramm!")\n',
  "Prüf jeden Buchstaben des Alphabets einzeln.", ein=[["Franz jagt im komplett verwahrlosten Taxi quer durch Bayern"], ["Hallo Welt"], ["The quick brown fox jumps over the lazy dog"]])
S("Funktionen", "Zahl in Worten", "Das Programm liest eine Zahl von 0 bis 999 ein und schreibt sie auf Deutsch in Worten, klein und zusammen, wie man es auf einen Scheck schreibt: Aus 21 wird einundzwanzig, aus 101 einhunderteins und aus 300 dreihundert.",
  'EINER = ["null", "eins", "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun", "zehn",\n         "elf", "zwölf", "dreizehn", "vierzehn", "fünfzehn", "sechzehn", "siebzehn", "achtzehn", "neunzehn"]\nZEHNER = ["", "", "zwanzig", "dreißig", "vierzig", "fünfzig", "sechzig", "siebzig", "achtzig", "neunzig"]\n\n\ndef bis_99(n):\n    if n < 20:\n        return EINER[n]\n    e, z = n % 10, n // 10\n    if e == 0:\n        return ZEHNER[z]\n    vorne = "ein" if e == 1 else EINER[e]\n    return vorne + "und" + ZEHNER[z]\n\n\ndef in_worten(n):\n    if n < 100:\n        return bis_99(n)\n    h, rest = n // 100, n % 100\n    text = ("ein" if h == 1 else EINER[h]) + "hundert"\n    if rest > 0:\n        text += bis_99(rest)\n    return text\n\n\nprint(in_worten(int(input("Zahl: "))))\n',
  "Zerlege die Zahl in Hunderter, Zehner und Einer. Achtung: Bei zusammengesetzten Zahlen wird aus „eins“ ein „ein“.",
  ein=[["21"], ["101"], ["300"], ["0"], ["999"], ["17"], ["161"]])
S("Listen", "Game of Life", "Im „Spiel des Lebens“ ist jede Zelle lebendig (#) oder tot (.). Eine lebende Zelle überlebt mit 2 oder 3 lebenden Nachbarn, sonst stirbt sie. Eine tote Zelle wird mit genau 3 lebenden Nachbarn lebendig. Nachbarn sind die bis zu 8 umliegenden Zellen; außerhalb des Felds ist alles tot. Das Programm liest ein 5×5-Feld (5 Zeilen) ein und gibt die nächste Generation aus.",
  'feld = [input(f"Zeile {i + 1}: ") for i in range(5)]\nfor r in range(5):\n    neu = ""\n    for s in range(5):\n        nachbarn = 0\n        for dr in (-1, 0, 1):\n            for ds in (-1, 0, 1):\n                if (dr or ds) and 0 <= r + dr < 5 and 0 <= s + ds < 5 and feld[r + dr][s + ds] == "#":\n                    nachbarn += 1\n        lebt = feld[r][s] == "#"\n        neu += "#" if nachbarn == 3 or (lebt and nachbarn == 2) else "."\n    print(neu)\n',
  "Berechne jede Zelle der neuen Generation nur aus dem alten Feld – verändere das alte Feld nicht, während du zählst.",
  ein=[[".....", "..#..", "..#..", "..#..", "....."], [".#...", "..#..", "###..", ".....", "....."], ["##...", "##...", ".....", ".....", "....#"]])

S("Texte", "Vigenère-Verschlüsselung", "Bei der Vigenère-Verschlüsselung wird jeder Buchstabe um einen anderen Betrag verschoben: Das Schlüsselwort gibt ihn vor (A = 0, B = 1, … Z = 25) und wiederholt sich immer wieder. Das Programm liest einen Text aus Großbuchstaben (ohne Leerzeichen) und ein Schlüsselwort aus Großbuchstaben ein und gibt den verschlüsselten Text aus.",
  'text = input("Text: ")\nschluessel = input("Schlüssel: ")\nergebnis = ""\nfor i, z in enumerate(text):\n    k = ord(schluessel[i % len(schluessel)]) - 65\n    ergebnis += chr((ord(z) - 65 + k) % 26 + 65)\nprint(ergebnis)\n',
  "Welcher Schlüsselbuchstabe gehört zur Stelle i? Der Rest einer Division hilft beim Wiederholen.", ein=[["ANGRIFFIMMORGENGRAUEN", "KEY"], ["HALLO", "B"], ["PYTHON", "AAA"]])
S("Algorithmen", "Zahlensysteme", "Das Programm liest eine ganze Zahl ab 0 und eine Basis von 2 bis 16 ein und gibt die Zahl in diesem Zahlensystem aus. Für die Werte 10 bis 15 stehen die Großbuchstaben A bis F. Eine fertige Umrechnungsfunktion von Python ist nicht erlaubt.",
  'n = int(input("Zahl: "))\nbasis = int(input("Basis: "))\nziffern = "0123456789ABCDEF"\nergebnis = ""\nif n == 0:\n    ergebnis = "0"\nwhile n > 0:\n    ergebnis = ziffern[n % basis] + ergebnis\n    n = n // basis\nprint(ergebnis)\n',
  "Wie beim Zweiersystem: Immer wieder durch die Basis teilen und die Reste von hinten lesen.", ein=[["255", "16"], ["10", "2"], ["0", "8"], ["2026", "7"]],
  req=[R(r"(?s)\A(?!.*\b(?:bin|hex|oct|format)\s*\()(?!.*:[box]\})", "Die Umrechnung soll ohne fertige Umrechnungsfunktion passieren.", True)])
S("Listen", "UPN-Rechner", "In der umgekehrten polnischen Notation (UPN) steht das Rechenzeichen hinter seinen beiden Zahlen: „3 4 + 2 *“ bedeutet (3 + 4) · 2 = 14. Das Programm liest einen solchen Ausdruck ein (alles durch Leerzeichen getrennt, Rechenzeichen + - * /) und gibt das Ergebnis aus.",
  'stapel = []\nfor teil in input("Ausdruck: ").split():\n    if teil in "+-*/":\n        b = stapel.pop()\n        a = stapel.pop()\n        if teil == "+":\n            stapel.append(a + b)\n        elif teil == "-":\n            stapel.append(a - b)\n        elif teil == "*":\n            stapel.append(a * b)\n        else:\n            stapel.append(a / b)\n    else:\n        stapel.append(float(teil))\nprint(f"Ergebnis: {stapel[0]:g}")\n',
  "Zahlen legst du auf einen Stapel. Kommt ein Rechenzeichen, nimmst du die obersten zwei herunter – Achtung bei der Reihenfolge.",
  ein=[["3 4 + 2 *"], ["5 1 2 + 4 * + 3 -"], ["10 4 /"], ["2 3 4 * -"]])
S("Klassen", "Konto mit Verlauf", "Das Programm verwaltet ein Konto (Start: 0 Euro) über Befehle, einer pro Zeile: „ein BETRAG“ zahlt ein, „ab BETRAG“ hebt ab (bei zu wenig Guthaben kommt „Nicht genug Guthaben.“), „stand“ zeigt den Kontostand, „ende“ beendet. Am Ende werden alle erfolgreichen Buchungen nummeriert aufgelistet, z. B. „1. +50.00“.",
  'class Konto:\n    def __init__(self):\n        self.stand = 0.0\n        self.verlauf = []\n\n    def einzahlen(self, betrag):\n        self.stand += betrag\n        self.verlauf.append(betrag)\n\n    def abheben(self, betrag):\n        if betrag > self.stand:\n            print("Nicht genug Guthaben.")\n        else:\n            self.stand -= betrag\n            self.verlauf.append(-betrag)\n\n\nkonto = Konto()\nwhile True:\n    teile = input("Befehl: ").split()\n    if teile[0] == "ende":\n        break\n    if teile[0] == "stand":\n        print(f"Kontostand: {konto.stand:.2f} Euro")\n    elif teile[0] == "ein":\n        konto.einzahlen(float(teile[1]))\n    elif teile[0] == "ab":\n        konto.abheben(float(teile[1]))\nfor nr, b in enumerate(konto.verlauf, 1):\n    print(f"{nr}. {b:+.2f}")\n',
  "Das Konto merkt sich Stand und Buchungen selbst. Abgelehnte Abhebungen landen nicht im Verlauf.",
  ein=[["ein 50", "ab 20", "ab 100", "stand", "ein 12.5", "ende"], ["stand", "ab 1", "ende"]], req=[KLASSE])
S("Listen", "Längste Steigung", "Das Programm liest eine Zeile mit ganzen Zahlen ein (Leerzeichen dazwischen) und findet die längste zusammenhängende Strecke, in der jede Zahl größer ist als die davor. Ausgegeben werden die Länge und die Zahlen dieser Strecke; bei Gleichstand gewinnt die erste.",
  'zahlen = [int(t) for t in input("Zahlen: ").split()]\nbeste = [zahlen[0]]\naktuell = [zahlen[0]]\nfor z in zahlen[1:]:\n    if z > aktuell[-1]:\n        aktuell.append(z)\n    else:\n        aktuell = [z]\n    if len(aktuell) > len(beste):\n        beste = list(aktuell)\nprint(f"Länge: {len(beste)}")\nprint(*beste)\n',
  "Geh die Zahlen der Reihe nach durch und merk dir die laufende Strecke und die bisher beste.",
  ein=[["5 1 2 3 2 4 6 8 1"], ["9 7 5"], ["1 2 1 2"]])

LEVELS = [
    {"id": "leicht", "title": "Leicht", "description": "Kurze Aufgaben zum Aufwärmen: Ausgaben, Rechnen, Eingaben und erste Entscheidungen.", "exercises": LEICHT},
    {"id": "mittel", "title": "Mittel", "description": "Schleifen, Listen, Texte und Dictionaries – hier musst du schon etwas tüfteln.", "exercises": MITTEL},
    {"id": "schwer", "title": "Schwer", "description": "Klassische Knobel-Aufgaben aus der Informatik: Verschlüsselung, Prüfziffern, Algorithmen und Klassen.", "exercises": SCHWER},
]
