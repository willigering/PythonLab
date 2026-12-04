# PythonLab – Autovervollständigung mit Jedi. Läuft dauerhaft im Hintergrund und spricht JSON-Zeilen:
#   Anfrage:  {"id": 1, "cmd": "complete", "code": "...", "line": 3, "column": 4}
#             {"id": 2, "cmd": "describe", "code": "...", "line": 3, "column": 4, "name": "print"}
#             {"id": 3, "cmd": "ping"}
#   Antwort:  {"id": 1, "ok": true, "items": [{"name": "print", "type": "function"}, ...]}
# line ist 1-basiert, column 0-basiert (wie bei Jedi). Copyright (c) 2026 Willi Gering, Gering Digital – MIT-Lizenz
import builtins
import json
import sys

sys.stdin.reconfigure(encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8", newline="\n")

try:
    import jedi
    jedi.settings.case_insensitive_completion = True
    jedi.settings.add_bracket_after_function = False
    UMGEBUNG = jedi.InterpreterEnvironment()   # kein zweiter Python-Prozess nötig
    FEHLER = None
except Exception as e:  # noqa: BLE001
    jedi = None
    FEHLER = f"Jedi nicht verfügbar: {e}"

MAX = 400


def _script(code):
    return jedi.Script(code=code, path="programm.py", environment=UMGEBUNG)


def vervollstaendigen(a):
    s = _script(a["code"])
    ergebnis = []
    eingebaut = set(dir(builtins))
    zeilen = a["code"].split("\n")
    zeile = zeilen[a["line"] - 1] if 0 < a["line"] <= len(zeilen) else ""
    attribut = zeile[: a["column"]].rstrip().endswith(".")
    for c in s.complete(a["line"], a["column"], fuzzy=False):
        # Namen, die Jedi nur aus den Typ-Stubs von builtins kennt (AbstractSet, ellipsis …), gibt es zur Laufzeit nicht
        if not attribut and c.type != "keyword" and c.module_name == "builtins" and c.name not in eingebaut:
            continue
        ergebnis.append({"name": c.name, "type": c.type, "own": c.module_name == "programm" and c.type != "module"})
        if len(ergebnis) >= MAX:
            break
    return ergebnis


def beschreiben(a):
    s = _script(a["code"])
    for c in s.complete(a["line"], a["column"], fuzzy=False):
        if c.name == a.get("name"):
            try:
                sig = c.get_signatures()
                kopf = sig[0].to_string() if sig else c.description
            except Exception:  # noqa: BLE001
                kopf = c.description
            try:
                doc = c.docstring(raw=True, fast=True) or ""
            except Exception:  # noqa: BLE001
                doc = ""
            doc = doc.strip().split("\n\n")[0][:400]
            return (kopf + ("\n" + doc if doc else "")).strip()
    return ""


def main():
    for zeile in sys.stdin:
        zeile = zeile.strip()
        if not zeile:
            continue
        try:
            a = json.loads(zeile)
        except ValueError:
            continue
        antwort = {"id": a.get("id")}
        try:
            if a.get("cmd") == "ping":
                antwort.update(ok=jedi is not None, error=FEHLER)
            elif jedi is None:
                antwort.update(ok=False, error=FEHLER)
            elif a.get("cmd") == "describe":
                antwort.update(ok=True, text=beschreiben(a))
            else:
                antwort.update(ok=True, items=vervollstaendigen(a))
        except Exception as e:  # noqa: BLE001 – ein kaputter Code darf den Dienst nicht beenden
            antwort.update(ok=False, error=f"{type(e).__name__}: {e}")
        sys.stdout.write(json.dumps(antwort, ensure_ascii=False) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
