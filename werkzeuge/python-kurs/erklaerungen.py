# Ausführliche Lektionstexte aus erklaerungen/*.md.
# Aufbau je Lektion:  "=== l01", optional "titel:", "intro:", "note:", dann "---" und der Text.
# ```py-run   vollständiges Programm; optional direkt danach ```eingabe. Die Ausgabe wird durch echtes Ausführen erzeugt.
# ```py-fehler  Programm, das absichtlich scheitert; angezeigt wird die echte letzte Zeile der Fehlermeldung.
# ```python   Ausschnitt (wird nur auf gültige Schreibweise geprüft).  ```muster  Bauplan mit Platzhaltern.
import glob
import json
import os
import re
import subprocess
import sys
import tempfile

HIER = os.path.dirname(os.path.abspath(__file__))

LAEUFER = r'''
import builtins, json, sys
code = open(sys.argv[1], encoding="utf-8").read()
eingaben = json.load(open(sys.argv[2], encoding="utf-8"))
def _eingabe(prompt=""):
    if not eingaben:
        raise EOFError("keine Eingabe mehr")
    wert = eingaben.pop(0)
    print(str(prompt) + wert)
    return wert
builtins.input = _eingabe
exec(compile(code, "programm.py", "exec"), {"__name__": "__main__"})
if eingaben:
    sys.exit("NICHT_VERBRAUCHT %r" % eingaben)
'''


def lauf(code, eingaben):
    with tempfile.TemporaryDirectory(prefix="pytext-") as d:
        for name, inhalt in (("p.py", code), ("e.json", json.dumps(eingaben)), ("l.py", LAEUFER)):
            with open(os.path.join(d, name), "w", encoding="utf-8") as f:
                f.write(inhalt)
        os.mkdir(os.path.join(d, "arbeit"))
        return subprocess.run([sys.executable, "-X", "utf8", os.path.join(d, "l.py"), os.path.join(d, "p.py"), os.path.join(d, "e.json")],
                              cwd=os.path.join(d, "arbeit"), capture_output=True, text=True, encoding="utf-8", timeout=20)


def verarbeiten(lid, text, fehler):
    zeilen = text.split("\n")
    raus, i, n = [], 0, 0
    while i < len(zeilen):
        z = zeilen[i]
        if not z.startswith("```"):
            raus.append(z)
            i += 1
            continue
        art = z[3:].strip()
        j = i + 1
        while j < len(zeilen) and not zeilen[j].startswith("```"):
            j += 1
        if j >= len(zeilen):
            fehler.append(f"{lid}: Block ohne Ende")
            break
        code = "\n".join(zeilen[i + 1:j]) + "\n"
        i = j + 1
        raus += [z] + code.rstrip("\n").split("\n") + ["```"]
        n += 1
        if art == "python":
            try:
                compile(code, lid, "exec")
            except SyntaxError as e:
                fehler.append(f"{lid} Block {n}: {e}")
        if art not in ("py-run", "py-fehler"):
            continue
        ein = []
        if i < len(zeilen) and zeilen[i].strip() == "```eingabe":
            k = i + 1
            while not zeilen[k].startswith("```"):
                k += 1
            ein = zeilen[i + 1:k]
            raus += zeilen[i:k + 1]
            i = k + 1
        p = lauf(code, list(ein))
        if art == "py-run":
            if p.returncode != 0:
                fehler.append(f"{lid} Block {n} scheitert: {p.stderr.strip()[-300:]}")
            aus = p.stdout.rstrip("\n")
            if not aus:
                fehler.append(f"{lid} Block {n} gibt nichts aus")
            raus += ["```ausgabe", aus, "```"]
        else:
            if p.returncode == 0:
                fehler.append(f"{lid} Block {n} sollte scheitern, läuft aber")
            letzte = p.stderr.strip().split("\n")[-1] if p.stderr.strip() else ""
            if p.stdout.strip():
                raus += ["```ausgabe", p.stdout.rstrip("\n"), "```"]
            raus += ["```fehler", letzte, "```"]
    return "\n".join(raus).strip("\n")


def anwenden(lektionen):
    fehler, gefunden = [], set()
    nach_id = {l["id"]: l for l in lektionen}
    for pfad in sorted(glob.glob(os.path.join(HIER, "erklaerungen", "*.md"))):
        with open(pfad, encoding="utf-8") as f:
            inhalt = f.read()
        for teil in re.split(r"^=== ", inhalt, flags=re.M)[1:]:
            lid, rest = teil.split("\n", 1)
            lid = lid.strip()
            kopf, text = rest.split("\n---\n", 1) if "\n---\n" in "\n" + rest else ("", rest)
            if rest.startswith("---\n"):
                kopf, text = "", rest[4:]
            l = nach_id[lid]
            for z in kopf.split("\n"):
                if z.strip():
                    schluessel, wert = z.split(":", 1)
                    l[{"titel": "title", "intro": "intro", "note": "note"}[schluessel]] = wert.strip()
            l["explanation"] = verarbeiten(lid, text, fehler)
            gefunden.add(lid)
    return fehler, [l for l in nach_id if l not in gefunden]
