# PythonLab – Kursgenerator (Python-Ableger von SharpLab).
# Erzeugt src/PythonLab.Engine/Inhalte/Lektionen.json im selben Format wie SharpLab.
# Regeln (wie bei SharpLab): 8 Aufgaben je Lektion; Aufgabentexte nennen nur das Ziel, nie den Lösungsweg;
# der Startcode ist nur ein Kommentar (nie eine Zeile der Lösung); „Nächste Lektion“ ab 5 gelösten Aufgaben.
# Aufruf:  python3 kurs.py
import json
import os
import re
import sys

STARTCODE = "# Schreib hier deinen Code\n"

STAGES = [
    {"number": 1, "title": "Grundlagen"},
]

LESSONS = []
GLOSSARY = []


def aufgabe(lektion, nr, titel, text, loesung, erwartet, tipp, eingaben=None, compare="exact", requirements=None):
    tests = []
    if eingaben is None:
        tests.append({"input": [], "expected": erwartet})
    else:
        for e, erw in zip(eingaben, erwartet):
            tests.append({"input": e, "expected": erw})
    return {
        "id": f"{lektion}a{nr}",
        "title": titel,
        "task": text,
        "starter": STARTCODE,
        "solution": loesung,
        "hint": tipp,
        "compare": compare,
        "tests": tests,
        "requirements": requirements or [],
    }


def code_block(text):
    return "```\n" + text + "\n```"


# ---------------------------------------------------------------- Lektion 1
L = "l01"
RECHNEN = [{"pattern": r"365\s*\*\s*24|24\s*\*\s*365", "message": "Lass das Programm die Zahl ausrechnen, statt sie selbst einzutippen."}]
LESSONS.append({
    "id": L,
    "title": "Dein erstes Programm",
    "stage": 1,
    "intro": "Jedes Programm fängt klein an: Du lässt den Computer Text ausgeben. Das ist der erste Schritt zu allem anderen.",
    "explanation": """## Text ausgeben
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
In Python zählt der Abstand am Zeilenanfang. Deine Befehle in dieser Lektion stehen alle ganz links – ohne Leerzeichen davor.""",
    "example": '# Mein erstes Python-Programm\nprint("Hallo, Welt!")\nprint("Ich lerne Python.")\nprint()\nprint("Ein Tag hat", 24, "Stunden.")\nprint(7 * 6)\n',
    "exampleInput": [],
    "note": "Klick auf „Ausführen“ (oder drück F5), um den Code laufen zu lassen. Ändere ruhig den Text und probier es nochmal!",
    "quiz": [
        {"question": "Welche Zeile gibt Hallo in der Konsole aus?",
         "options": ['print("Hallo")', 'Print("Hallo")', 'print "Hallo"', 'echo("Hallo")'], "correct": 0,
         "explanation": "print wird kleingeschrieben, und der Text steht in Klammern und Anführungszeichen."},
        {"question": "Was gibt print(2 + 3) aus?", "options": ["2 + 3", "5", "23", "Einen Fehler"], "correct": 1,
         "explanation": "Ohne Anführungszeichen rechnet Python die Aufgabe aus und gibt das Ergebnis 5 aus."},
        {"question": "Wozu dient # in Python?", "options": ["Es beendet einen Befehl", "Es startet einen Kommentar",
                                                          "Es gibt eine Zahl aus", "Es macht eine Leerzeile"], "correct": 1,
         "explanation": "Alles hinter # ist ein Kommentar und wird von Python ignoriert."},
    ],
    "exercises": [
        aufgabe(L, 1, "Hallo, Welt!", "Schreib ein Programm, das diesen Gruß ausgibt:\n\n" + code_block("Hallo, Welt!"),
                'print("Hallo, Welt!")\n', "Hallo, Welt!",
                "Schau dir das Beispiel oben in der Lektion an. Der Text kommt so in den Befehl, wie er später zu lesen sein soll."),
        aufgabe(L, 2, "Zwei Zeilen", "Gib genau diese zwei Zeilen aus:\n\n" + code_block("Ich lerne Python.\nDas macht Spaß!"),
                'print("Ich lerne Python.")\nprint("Das macht Spaß!")\n', "Ich lerne Python.\nDas macht Spaß!",
                "Jede Zeile der Ausgabe braucht einen eigenen Befehl."),
        aufgabe(L, 3, "Steckbrief", "Gib diesen Steckbrief aus:\n\n" + code_block("Name: Lena\nAlter: 31\nHobby: Gitarre"),
                'print("Name: Lena")\nprint("Alter: 31")\nprint("Hobby: Gitarre")\n', "Name: Lena\nAlter: 31\nHobby: Gitarre",
                "Drei Zeilen Ausgabe – achte auf den Doppelpunkt und das Leerzeichen dahinter."),
        aufgabe(L, 4, "Mit Abstand", "Gib diese drei Zeilen aus – die mittlere Zeile ist leer:\n\n" + code_block("Oben\n\nUnten"),
                'print("Oben")\nprint()\nprint("Unten")\n', "Oben\n\nUnten",
                "Auch eine leere Zeile ist eine Zeile der Ausgabe. Schau in der Theorie nach, wie sie entsteht."),
        aufgabe(L, 5, "Ein Zitat", "Gib diesen Satz genau so aus, mit den Anführungszeichen:\n\n" + code_block('Sie sagte: "Python ist super!"'),
                "print('Sie sagte: \"Python ist super!\"')\n", 'Sie sagte: "Python ist super!"',
                "Ein String kann mit \" oder mit ' beginnen. Was passiert, wenn das eine Zeichen im Text vorkommt?"),
        aufgabe(L, 6, "Sternen-Dreieck",
                "Gib ein Dreieck aus Sternen aus. Es hat vier Zeilen: Zeile 1 hat einen Stern, Zeile 2 zwei, Zeile 3 drei und Zeile 4 vier.\n\n"
                + code_block("*\n**\n***\n****"),
                'print("*")\nprint("**")\nprint("***")\nprint("****")\n', "*\n**\n***\n****",
                "Pro Zeile ein Befehl. Zähl die Sterne nach."),
        aufgabe(L, 7, "Stunden im Jahr",
                "Ein Tag hat 24 Stunden. Gib aus, wie viele Stunden ein Jahr mit 365 Tagen hat. Die Zahl soll dein Programm selbst ausrechnen.",
                "print(365 * 24)\n", "8760",
                "Python rechnet mit +, -, * und /. Was steht in print, wenn nicht Text, sondern das Ergebnis erscheinen soll?",
                requirements=RECHNEN),
        aufgabe(L, 8, "Ein ganzer Satz",
                "Gib diesen Satz aus. Die Zahl soll dein Programm selbst aus 365 Tagen mit je 24 Stunden ausrechnen:\n\n"
                + code_block("Ein Jahr hat 8760 Stunden."),
                'print("Ein Jahr hat", 365 * 24, "Stunden.")\n', "Ein Jahr hat 8760 Stunden.",
                "print kann mehrere Werte nacheinander ausgeben. Schau dir in der Theorie an, wie sie getrennt werden.",
                requirements=RECHNEN),
    ],
})

GLOSSARY += [
    {"term": "print", "explanation": "Eingebaute Funktion, die Werte in der Konsole ausgibt – jeder Aufruf in einer eigenen Zeile.", "example": 'print("Hallo")'},
    {"term": "String", "explanation": "Ein Text. Er steht in Anführungszeichen, entweder \" oder '.", "example": '"Hallo, Welt!"'},
    {"term": "Kommentar", "explanation": "Notiz im Code hinter #. Python ignoriert sie.", "example": "# Das ist ein Kommentar"},
    {"term": "Konsole", "explanation": "Das Textfenster, in dem die Ausgaben deines Programms erscheinen.", "example": ""},
    {"term": "Funktion", "explanation": "Ein Befehl mit Namen, den man mit runden Klammern aufruft, z. B. print(...).", "example": "print()"},
    {"term": "Argument", "explanation": "Ein Wert, den man einer Funktion in den Klammern mitgibt. Mehrere Argumente trennt ein Komma.", "example": 'print("Alter:", 31)'},
]


# ---------------------------------------------------------------- Prüfung der Regeln
def pruefen():
    fehler = []
    for l in LESSONS:
        if len(l["exercises"]) != 8:
            fehler.append(f"{l['id']}: {len(l['exercises'])} statt 8 Aufgaben")
        for a in l["exercises"]:
            if a["starter"] != STARTCODE:
                fehler.append(f"{a['id']}: Startcode ist nicht nur der Kommentar")
            loesungszeilen = [z.strip() for z in a["solution"].splitlines() if z.strip() and not z.strip().startswith("#")]
            for z in loesungszeilen:
                if z in a["starter"]:
                    fehler.append(f"{a['id']}: Startcode enthält Lösungszeile {z!r}")
            # Aufgabentext verrät keine Technik (keine Code-Schnipsel außerhalb der Ausgabe-Blöcke)
            ohne_bloecke = re.sub(r"```.*?```", "", a["task"], flags=re.S)
            for wort in ("print", "`", "end=", "sep=", "Komma", "*"):
                if wort in ohne_bloecke:
                    fehler.append(f"{a['id']}: Aufgabentext enthält {wort!r}")
    return fehler


if __name__ == "__main__":
    probleme = pruefen()
    if probleme:
        print("\n".join(probleme))
        sys.exit(1)
    ziel = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src", "PythonLab.Engine", "Inhalte", "Lektionen.json")
    out = {"stages": STAGES, "lessons": LESSONS, "glossary": sorted(GLOSSARY, key=lambda g: g["term"].lower())}
    with open(ziel, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(len(LESSONS), "Lektion(en),", sum(len(l["exercises"]) for l in LESSONS), "Aufgaben,",
          sum(len(l["quiz"]) for l in LESSONS), "Quizfragen,", len(GLOSSARY), "Begriffe")
