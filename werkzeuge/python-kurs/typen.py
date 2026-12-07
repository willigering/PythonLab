# Lektion l28 – Typen umwandeln (steht im Lernpfad nach l10, ID bleibt fest).
from baukasten import A, Q, R, TRY, lektion, begriff

LESSONS = []
GLOSSARY = []

LESSONS.append(lektion(
    "l28", "Typen umwandeln & Eingaben absichern", 2,
    "Aus Text wird eine Zahl, aus einer Zahl wieder Text. Und wenn jemand Unsinn eintippt, bleibt dein Programm trotzdem stehen.",
    "",
    'for text in ["42", "2,5", "viele"]:\n    try:\n        zahl = float(text.replace(",", "."))\n        print(text, "ergibt", zahl)\n    except ValueError:\n        print(text, "ist keine Zahl")\n',
    "Probier absichtlich falsche Eingaben aus. Nur so siehst du, ob dein Programm sie wirklich abfängt.",
    [
        Q("Was liefert int(-2.7)?", ["-3", "-2", "2", "Einen Fehler"], 1, "int schneidet die Nachkommastellen ab, also in Richtung null."),
        Q('Welchen Wert hat bool("False")?', ["True", "False", "Einen Fehler", "None"], 0, "Jeder nicht leere Text ist wahr, egal was darin steht."),
        Q('Was passiert bei int("3.5")?', ["Es entsteht 3", "Es entsteht 4", "ValueError", "TypeError"], 2, "int versteht nur Text mit einer ganzen Zahl. Der Weg führt über float."),
    ],
    [
        A("Komma erlaubt", "Das Programm liest einen Preis ein, der mit Komma oder Punkt geschrieben sein darf, und gibt den Preis für drei Stück mit zwei Nachkommastellen aus. Die Ausgabe beginnt mit „Drei Stück: “.",
          'preis = float(input("Preis: ").replace(",", "."))\nprint(f"Drei Stück: {3 * preis:.2f}")\n',
          "Die Umwandlung kennt nur den Punkt. Bring den Text vorher in die passende Form.", ein=[["2,5"], ["1.20"], ["4"]],
          alt=['t = input()\np = float(t.replace(",", "."))\nprint("Drei Stück:", "%.2f" % (p * 3))\n'],
          falsch=['print(f"Drei Stück: {3 * int(float(input().replace(\',\', \'.\'))):.2f}")\n']),
        A("Abschneiden oder runden", "Das Programm liest eine Kommazahl (mit Punkt) ein und gibt in der ersten Zeile den Teil vor dem Punkt aus („Abgeschnitten: …“) und in der zweiten die gerundete ganze Zahl („Gerundet: …“).",
          'x = float(input("Zahl: "))\nprint("Abgeschnitten:", int(x))\nprint("Gerundet:", round(x))\n',
          "Es gibt zwei verschiedene Wege zur ganzen Zahl. In der Theorie stehen sie nebeneinander.", ein=[["3.9"], ["-3.9"], ["7.2"]],
          falsch=['x = float(input())\nprint("Abgeschnitten:", round(x))\nprint("Gerundet:", round(x))\n']),
        A("Zahl oder nicht", "Das Programm liest eine Eingabe. Ist sie eine ganze Zahl, gibt es ihr Dreifaches aus („Dreifach: …“), sonst „Keine ganze Zahl: …“ mit der Eingabe.",
          'text = input("Wert: ")\ntry:\n    print("Dreifach:", int(text) * 3)\nexcept ValueError:\n    print("Keine ganze Zahl:", text)\n',
          "Versuch die Umwandlung und lege fest, was bei einem Fehlschlag passiert.", ein=[["14"], ["-2"], ["2.5"], ["elf"]], req=[TRY],
          falsch=['t = input()\nif t.isdigit():\n    print("Dreifach:", int(t) * 3)\nelse:\n    print("Keine ganze Zahl:", t)\n']),
        A("Hartnäckig fragen", "Das Programm fragt so lange, bis eine ganze Zahl größer als 0 eingegeben wird. Jede andere Eingabe beantwortet es mit „Bitte eine positive ganze Zahl.“. Am Ende gibt es „Anzahl: …“ aus.",
          'while True:\n    try:\n        n = int(input("Anzahl: "))\n    except ValueError:\n        n = 0\n    if n > 0:\n        break\n    print("Bitte eine positive ganze Zahl.")\nprint("Anzahl:", n)\n',
          "Zwei Dinge können nicht stimmen: Die Eingabe ist keine Zahl, oder sie ist zu klein.", ein=[["x", "0", "4"], ["7"], ["-1", "2.0", "9"]], req=[TRY]),
        A("Summe trotz Störungen", "Das Programm liest Zeilen, bis „fertig“ kommt. Alle ganzen Zahlen werden addiert, andere Zeilen mit „Übersprungen: …“ gemeldet. Am Ende erscheint „Summe: …“.",
          'summe = 0\nwhile True:\n    text = input()\n    if text == "fertig":\n        break\n    try:\n        summe += int(text)\n    except ValueError:\n        print("Übersprungen:", text)\nprint("Summe:", summe)\n',
          "Prüfe zuerst auf das Schlusswort und wandle erst danach um.", ein=[["3", "x", "4", "fertig"], ["fertig"], ["10", "-2", "zwei", "fertig"]], req=[TRY]),
        A("Binär lesen", "Das Programm liest eine Binärzahl (nur 0 und 1) ein und gibt den Wert im Zehnersystem aus („Dezimal: …“). Enthält die Eingabe andere Zeichen, erscheint „Keine Binärzahl.“.",
          'try:\n    print("Dezimal:", int(input("Binär: "), 2))\nexcept ValueError:\n    print("Keine Binärzahl.")\n',
          "Die Umwandlung kann auch andere Zahlensysteme lesen, wenn du ihr die Basis nennst.", ein=[["1010"], ["11111111"], ["102"]]),
        A("Antwort verstehen", "Das Programm liest eine Antwort ein. „ja“ und „j“ in beliebiger Schreibweise und mit Leerzeichen am Rand ergeben „Zugestimmt: True“, alles andere „Zugestimmt: False“.",
          'antwort = input("Einverstanden? ").strip().lower()\nprint("Zugestimmt:", antwort in ("ja", "j"))\n',
          "Bring den Text zuerst in eine einheitliche Form. Ein Vergleich liefert schon den Wahrheitswert.", ein=[["  JA "], ["j"], ["nein"], ["False"]],
          alt=['a = input().strip().lower()\nif a == "ja" or a == "j":\n    print("Zugestimmt: True")\nelse:\n    print("Zugestimmt: False")\n'],
          falsch=['print("Zugestimmt:", bool(input()))\n']),
        A("Quersumme", "Das Programm liest eine ganze Zahl ab 0 ein und gibt die Summe ihrer Ziffern aus („Quersumme: …“).",
          'text = input("Zahl: ")\nsumme = 0\nfor ziffer in text:\n    summe += int(ziffer)\nprint("Quersumme:", summe)\n',
          "Als Text lässt sich eine Zahl Zeichen für Zeichen durchgehen.", ein=[["4721"], ["0"], ["999999"]],
          alt=['z = int(input())\ns = 0\nwhile z > 0:\n    s += z % 10\n    z //= 10\nprint("Quersumme:", s)\n']),
    ]))

GLOSSARY += [
    begriff("Umwandlung", "Aus einem Wert wird ein neuer Wert eines anderen Typs. Das Original bleibt.", 'int("42")'),
    begriff("Ausnahme", "Ein Fehler während des Laufs. Mit try und except kann das Programm darauf reagieren.", "except ValueError:"),
]
