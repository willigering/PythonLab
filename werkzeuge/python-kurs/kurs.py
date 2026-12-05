# PythonLab – Kursgenerator (Python-Ableger von SharpLab).
# Erzeugt src/PythonLab.Engine/Inhalte/Lektionen.json und FreieAufgaben.json im selben Format wie SharpLab.
#
# Regeln (von Willi, wie bei SharpLab):
#  - 8 Aufgaben je Lektion; „Nächste Lektion“ ab 5 gelösten Aufgaben (das macht die App).
#  - Aufgabentexte nennen nur das gewünschte Ergebnis, nie den Lösungsweg oder die Technik.
#  - Der Startcode ist nur „# Schreib hier deinen Code“ (nie eine Zeile der Lösung).
#  - Die erwartete Ausgabe entsteht durch echtes Ausführen der Musterlösung (nie von Hand getippt).
#  - Alternative Lösungen müssen dieselbe Ausgabe liefern, falsche Lösungen eine andere.
#
# Inhalt:  stufe1.py (l01–l06), stufe2.py (l07–l12), stufe3.py (l13–l21), stufe4_5.py (l22–l27), freie.py
# Aufruf:  python3 kurs.py            (prüft alles und schreibt die JSON-Dateien)
import json
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)

from baukasten import STARTCODE, block  # noqa: E402
import stufe1, stufe2, stufe3, stufe4_5, freie  # noqa: E402,E401

STAGES = [
    {"number": 1, "title": "Grundlagen"},
    {"number": 2, "title": "Kontrollstrukturen"},
    {"number": 3, "title": "Daten & Funktionen"},
    {"number": 4, "title": "Klassen & Objekte"},
    {"number": 5, "title": "Projekte"},
]

LESSONS = stufe1.LESSONS + stufe2.LESSONS + stufe3.LESSONS + stufe4_5.LESSONS
GLOSSARY = stufe1.GLOSSARY + stufe2.GLOSSARY + stufe3.GLOSSARY + stufe4_5.GLOSSARY
LEVELS = freie.LEVELS

# ---------------------------------------------------------------- Ausführen
LAEUFER = r'''
import builtins, json, sys
code = open(sys.argv[1], encoding="utf-8").read()
eingaben = iter(json.load(open(sys.argv[2], encoding="utf-8")))
def _eingabe(prompt=""):
    try:
        return next(eingaben)
    except StopIteration:
        raise EOFError("EOF when reading a line")
builtins.input = _eingabe
exec(compile(code, "programm.py", "exec"), {"__name__": "__main__"})
rest = list(eingaben)
if rest:
    sys.stderr.write("NICHT_VERBRAUCHT %r" % rest)
    sys.exit(3)
'''


def ausfuehren(code, eingaben):
    """Führt Code mit Eingaben aus (Eingabeaufforderungen werden nicht ausgegeben). Liefert (ok, ausgabe, fehler)."""
    with tempfile.TemporaryDirectory(prefix="pykurs-") as d:
        cf, ef, lf = (os.path.join(d, n) for n in ("programm.py", "eingabe.json", "laeufer.py"))
        open(cf, "w", encoding="utf-8").write(code)
        open(ef, "w", encoding="utf-8").write(json.dumps(eingaben))
        open(lf, "w", encoding="utf-8").write(LAEUFER)
        arbeit = os.path.join(d, "arbeit")
        os.mkdir(arbeit)
        try:
            p = subprocess.run([sys.executable, "-X", "utf8", lf, cf, ef], cwd=arbeit, capture_output=True,
                               text=True, encoding="utf-8", timeout=20)
        except subprocess.TimeoutExpired:
            return False, "", "Zeitüberschreitung"
        return p.returncode == 0, p.stdout, p.stderr


def zeilen(s):
    z = [x.rstrip() for x in s.replace("\r\n", "\n").split("\n")]
    while z and not z[0]:
        z.pop(0)
    while z and not z[-1]:
        z.pop()
    return z


def grob(s):
    """Wie tolerant die App vergleicht (ungefähr): ohne Leerzeichen, Satzzeichen und Groß-/Kleinschreibung."""
    return re.sub(r"[\s.,!?:;\"'()\[\]]", "", "\n".join(zeilen(s))).lower()


def nachsichtig_ok(erwartet, ausgabe, locker=False):
    """Wie der nachsichtige Vergleich der App: erwartete Zeilen kommen der Reihe nach am Zeilenende vor."""
    t = zeilen(ausgabe)
    if locker:
        t = [grob(z) for z in t]
        erwartet = [grob(z) for z in erwartet]
    pos = 0
    for e in erwartet:
        for j in range(pos, len(t)):
            if t[j].endswith(e) and (e or not t[j]):
                pos = j + 1
                break
        else:
            return False
    return True


def eingaben_text(e):
    if len(e) == 1:
        return e[0] if e[0] != "" else "(leere Eingabe)"
    sep = " | " if any("," in x or " " in x for x in e) else ", "
    return sep.join(x if x != "" else "(leer)" for x in e)


def anzeige_bauen(a, ergebnisse):
    tests = a["tests"]
    if not tests[0]["input"]:
        return block(tests[0]["expected"])
    teile = []
    for t in tests[:3]:
        z = zeilen(t["expected"])
        if len(z) <= 4 and len(" / ".join(z)) <= 70:
            teile.append(f"{eingaben_text(t['input'])}  →  {' / '.join(z)}")
        else:
            teile.append("Eingabe: " + eingaben_text(t["input"]) + "\n" + "\n".join(z))
    mehrzeilig = any("\n" in t for t in teile)
    return block(("\n\n" if mehrzeilig else "\n").join(teile))


# ---------------------------------------------------------------- Regeln für Texte (wie AufgabentextTests.cs)
VERRAETER = [
    ("print", r"\bprint\b"), ("input", r"\binput\b"), ("range", r"\brange\b"), ("len", r"\blen\s*\("),
    ("f-String", r"\bf-?String|\bf\""), ("+=", r"\+="), ("**", r"\*\*"), ("//", r"(?<!:)//"), (r"\n", r"\\n"),
    ("sep=/end=", r"\b(sep|end)\s*="), ("int()/str()/float()", r"\b(int|str|float)\s*\("), ("Modulo", r"`%`|%\s*\d"),
    ("for-Schleife", r"\bfor\b[`-]*\s*-?Schleife|`for`|\bfor\s+\w+\s+in\b"), ("while-Schleife", r"\bwhile\b[`-]*\s*-?Schleife|`while`"),
    ("if/elif/else", r"`(if|elif|else)`|\b(elif)\b"), ("def/return", r"\b(def|return|lambda)\b"),
    ("Methoden", r"\.(upper|lower|split|join|strip|replace|append|format)\b"), ("Operator *", r"`\*`|\d\s*\*\s*\d"),
    ("Komma-Trick", r"Komma(s)?\s+trenn|mehrere Werte"),
]
TIPP_VERBOTEN = [r"print\s*\(\s*[\"']", r"\d+\s*\*\s*\d+", r"\+=", r"\\n", r"\bsep\s*=", r"\bend\s*=", r"\bfor\s+\w+\s+in\b", r"\.append\s*\("]
MELDUNG_VERBOTEN = TIPP_VERBOTEN + [r"\w\s*=\s*\d+\s*$", r"\[\s*i\s*\]", r"\bBenutze\b"]
# Begründete Ausnahmen (Aufgabentext darf den Baustein nennen). Muss zu AufgabentextTests.Erlaubt passen.
ERLAUBT = {}


def ohne_kommentare(code):
    raus = []
    for z in code.splitlines():
        if z.strip().startswith("#"):
            continue
        raus.append(z)
    return "\n".join(raus)


def aufgabe_fertig(a, ergebnis):
    """ergebnis: Liste (ok, ausgabe, fehler) je Testfall der Musterlösung."""
    ein = a.pop("_ein")
    anzeige = a.pop("_anzeige")
    vergleich = a.pop("_vergleich")
    tests = [{"input": e, "expected": "\n".join(zeilen(r[1]))} for e, r in zip(ein or [[]], ergebnis)]
    a["tests"] = tests
    a["compare"] = vergleich or ("lenient" if ein else "exact")
    a["starter"] = STARTCODE
    if anzeige == "auto":
        hinweis = ""
        if ein:
            hinweis = "\n\nFragen vor den Eingaben sind erlaubt." if max(len(e) for e in ein) > 1 else "\n\nEine Frage vor der Eingabe ist erlaubt."
            a["task"] += hinweis + "\n\nBeispiele (Eingabe  →  Ausgabe):\n\n" + anzeige_bauen(a, ergebnis)
        else:
            a["task"] += "\n\n" + anzeige_bauen(a, ergebnis)
    elif anzeige:
        if ein:
            a["task"] += ("\n\nFragen vor den Eingaben sind erlaubt." if max(len(e) for e in ein) > 1 else "\n\nEine Frage vor der Eingabe ist erlaubt.")
        a["task"] += "\n\n" + block(anzeige)
        a["_eigeneAnzeige"] = anzeige
    if not a["topic"]:
        del a["topic"]
    return a


def pruefen_alles(aufgaben):
    """Führt Musterlösungen, Alternativen und falsche Lösungen aus und prüft alle Regeln."""
    fehler = []
    jobs = []
    for a in aufgaben:
        for e in (a["_ein"] or [[]]):
            jobs.append(("loesung", a, a["solution"], e))
            if "random" in a["solution"]:
                jobs.append(("nochmal", a, a["solution"], e))
            for i, alt in enumerate(a["alternatives"]):
                jobs.append((f"alt{i}", a, alt, e))
            for i, f in enumerate(a["wrong"]):
                jobs.append((f"falsch{i}", a, f, e))
    with ThreadPoolExecutor(max_workers=12) as ex:
        res = list(ex.map(lambda j: ausfuehren(j[2], j[3]), jobs))
    proA = {}
    for (art, a, code, e), r in zip(jobs, res):
        proA.setdefault(id(a), {}).setdefault(art, []).append(r)
    for a in aufgaben:
        r = proA[id(a)]
        aid = a["id"]
        for i, (ok, aus, err) in enumerate(r["loesung"]):
            if not ok:
                fehler.append(f"{aid}: Musterlösung scheitert bei Test {i + 1}: {err.strip()[-300:]}")
            if not zeilen(aus):
                fehler.append(f"{aid}: Musterlösung gibt bei Test {i + 1} nichts aus")
        if "nochmal" in r and [x[1] for x in r["nochmal"]] != [x[1] for x in r["loesung"]]:
            fehler.append(f"{aid}: Ausgabe ist nicht reproduzierbar (Zufall ohne Startwert?)")
        erwartet = [zeilen(x[1]) for x in r["loesung"]]
        if len(erwartet) > 1 and len(set(map(tuple, erwartet))) < 2:
            fehler.append(f"{aid}: alle Testfälle haben dieselbe Ausgabe")
        for k, v in r.items():
            if k.startswith("alt"):
                for i, (ok, aus, err) in enumerate(v):
                    gut = nachsichtig_ok(erwartet[i], aus) if a["_ein"] else zeilen(aus) == erwartet[i]
                    if not ok or not gut:
                        fehler.append(f"{aid}: Alternative {k} weicht bei Test {i + 1} ab: {err.strip()[-200:]}\n{aus}\n--- erwartet:\n" + "\n".join(erwartet[i]))
            if k.startswith("falsch"):
                if all(ok and (nachsichtig_ok(erwartet[i], aus, True) if a["_ein"] else grob(aus) == grob("\n".join(erwartet[i])))
                       for i, (ok, aus, err) in enumerate(v)):
                    fehler.append(f"{aid}: falsche Lösung {k} liefert dieselbe Ausgabe")
        # Anforderungen: Musterlösung erfüllt sie
        for q in a["requirements"]:
            if not re.search(q["pattern"], ohne_kommentare(a["solution"])):
                fehler.append(f"{aid}: Musterlösung verfehlt Anforderung {q['pattern']}")
        # Texte
        text_ohne = re.sub(r"```.*?```", "", a["task"], flags=re.S)
        for name, m in VERRAETER:
            if re.search(m, text_ohne) and name not in ERLAUBT.get(aid, ()):
                fehler.append(f"{aid}: Aufgabentext verrät {name!r}")
        for m in TIPP_VERBOTEN:
            if re.search(m, a["hint"]):
                fehler.append(f"{aid}: Tipp enthält {m}")
        for q in a["requirements"]:
            for m in MELDUNG_VERBOTEN:
                if re.search(m, q["message"]):
                    fehler.append(f"{aid}: Meldung enthält {m}")
        for z in a["solution"].splitlines():
            if z.strip() and not z.strip().startswith("#") and z.strip() in STARTCODE:
                fehler.append(f"{aid}: Startcode enthält Lösungszeile")
        if not a["hint"].strip():
            fehler.append(f"{aid}: Tipp fehlt")
    return fehler


def main():
    fehler = []
    alle = []
    for l in LESSONS:
        if len(l["exercises"]) != 8:
            fehler.append(f"{l['id']}: {len(l['exercises'])} statt 8 Aufgaben")
        if len(l["quiz"]) < 3:
            fehler.append(f"{l['id']}: weniger als 3 Quizfragen")
        for q in l["quiz"]:
            if not 0 <= q["correct"] < len(q["options"]):
                fehler.append(f"{l['id']}: Quiz-Index falsch")
        alle += l["exercises"]
    for lv in LEVELS:
        alle += lv["exercises"]
    ids = [a["id"] for a in alle]
    if len(ids) != len(set(ids)):
        fehler.append("doppelte Aufgaben-IDs")
    fehler += pruefen_alles(alle)
    # Beispiele der Lektionen laufen
    for l in LESSONS:
        ok, aus, err = ausfuehren(l["example"], l["exampleInput"])
        if not ok:
            fehler.append(f"{l['id']}: Beispiel scheitert: {err.strip()[-200:]}")
    if fehler:
        print("\n".join(fehler))
        sys.exit(1)
    # Erwartete Ausgaben erzeugen (die Prüfläufe oben haben bestätigt, dass alles läuft)
    jobs = [(a, e) for a in alle for e in (a["_ein"] or [[]])]
    with ThreadPoolExecutor(max_workers=12) as ex:
        res = list(ex.map(lambda j: ausfuehren(j[0]["solution"], j[1]), jobs))
    proA = {}
    for (a, e), r in zip(jobs, res):
        proA.setdefault(id(a), []).append(r)
    for a in alle:
        aufgabe_fertig(a, proA[id(a)])
        eigene = a.pop("_eigeneAnzeige", None)
        if eigene and not a["tests"][0]["input"]:
            erw = a["tests"][0]["expected"].split("\n")
            for z in eigene.split("\n"):
                if "…" not in z and z.rstrip() not in erw:
                    fehler.append(f"{a['id']}: Zeile im Beispiel kommt in der Ausgabe nicht vor: {z!r}")
    if fehler:
        print("\n".join(fehler))
        sys.exit(1)

    ordner = os.path.join(HIER, "..", "..", "src", "PythonLab.Engine", "Inhalte")
    reihenfolge = ["id", "title", "topic", "task", "starter", "solution", "hint", "compare", "tests", "requirements", "alternatives", "wrong"]
    for a in alle:
        neu = {k: a[k] for k in reihenfolge if k in a}
        a.clear()
        a.update(neu)
    kurs = {"stages": STAGES, "lessons": LESSONS, "glossary": sorted(GLOSSARY, key=lambda g: g["term"].lower())}
    with open(os.path.join(ordner, "Lektionen.json"), "w", encoding="utf-8") as f:
        json.dump(kurs, f, ensure_ascii=False, indent=1)
        f.write("\n")
    with open(os.path.join(ordner, "FreieAufgaben.json"), "w", encoding="utf-8") as f:
        json.dump({"levels": LEVELS}, f, ensure_ascii=False, indent=1)
        f.write("\n")
    n_alt = sum(len(a["alternatives"]) for a in alle)
    n_falsch = sum(len(a["wrong"]) for a in alle)
    print(len(LESSONS), "Lektionen,", sum(len(l["exercises"]) for l in LESSONS), "Aufgaben,",
          sum(len(l["quiz"]) for l in LESSONS), "Quizfragen,", len(GLOSSARY), "Begriffe,",
          sum(len(lv["exercises"]) for lv in LEVELS), "freie Aufgaben,", n_alt, "Alternativen,", n_falsch, "falsche Lösungen")


if __name__ == "__main__":
    main()
