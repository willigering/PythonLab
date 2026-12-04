# PythonLab – führt den Code des Nutzers aus (wird von der App gestartet, nicht direkt aufrufen).
# Aufruf:  python -u -X utf8 ausfuehren.py <codedatei> <ergebnisdatei>
#          python -u -X utf8 ausfuehren.py --terminal <codedatei>
# Protokoll auf stdout (für die App unsichtbar):
#   \x1d  = Code ist syntaktisch in Ordnung, das Programm startet jetzt
#   \x1e  = input() wartet auf eine Zeile (die App schickt sie über stdin)
# Das Ergebnis (ok / Syntaxfehler / Laufzeitfehler, mit Zeile) steht danach als JSON in <ergebnisdatei>.
# Copyright (c) 2026 Willi Gering, Gering Digital – MIT-Lizenz
import builtins
import json
import sys
import traceback
import warnings

DATEI = "programm.py"
START = "\x1d"
EINGABE = "\x1e"


def _lesen(pfad):
    with open(pfad, encoding="utf-8-sig") as f:
        return f.read()


def _zeilentext(zeilen, nr):
    if nr and 1 <= nr <= len(zeilen):
        return zeilen[nr - 1].strip()
    return ""


def _sauberer_traceback(fehler, zeilen):
    """Traceback nur mit Zeilen aus dem Code des Nutzers (ohne interne Pfade der App)."""
    rahmen = [f for f in traceback.extract_tb(fehler.__traceback__) if f.filename == DATEI]
    teile = []
    if rahmen:
        teile.append("Traceback (letzter Aufruf zuletzt):")
        vorher, gleich = None, 0
        for f in rahmen:
            schluessel = (f.lineno, f.name)
            gleich = gleich + 1 if schluessel == vorher else 1
            vorher = schluessel
            if gleich > 3:          # Rekursion: wie Python selbst nur 3-mal zeigen, dann zusammenfassen
                continue
            ort = "" if f.name == "<module>" else f", in {f.name}"
            teile.append(f"  Zeile {f.lineno}{ort}")
            text = _zeilentext(zeilen, f.lineno)
            if text:
                teile.append(f"    {text}")
        teile[:] = _wiederholungen_zusammenfassen(teile, rahmen)
    meldung = str(fehler)
    teile.append(f"{type(fehler).__name__}: {meldung}" if meldung else type(fehler).__name__)
    return "\n".join(teile), (rahmen[-1].lineno if rahmen else None)


def _wiederholungen_zusammenfassen(teile, rahmen):
    """Hängt nach jedem Block gleicher Aufrufe „[… noch N-mal wiederholt]“ an (wie Pythons eigener Traceback)."""
    zaehler = []
    vorher, n = None, 0
    for f in rahmen:
        schluessel = (f.lineno, f.name)
        if schluessel == vorher:
            n += 1
        else:
            if vorher is not None:
                zaehler.append((vorher, n))
            vorher, n = schluessel, 1
    if vorher is not None:
        zaehler.append((vorher, n))
    ergebnis = [teile[0]]
    rest = teile[1:]
    i = 0
    for (zeile, name), anzahl in zaehler:
        for _ in range(min(anzahl, 3)):
            ergebnis.append(rest[i]); i += 1
            if i < len(rest) and rest[i].startswith("    "):
                ergebnis.append(rest[i]); i += 1
        if anzahl > 3:
            ergebnis.append(f"  [Vorherige Zeile noch {anzahl - 3}-mal wiederholt]")
    ergebnis.extend(rest[i:])
    return ergebnis


def _syntaxfehler_daten(e, zeilen):
    zeile = e.lineno or 0
    spalte = e.offset or 0
    # Bei Fehlern in f-Strings o. Ä. kann die Zeile außerhalb liegen
    if zeile > len(zeilen):
        zeile = len(zeilen)
    return {
        "art": "syntax",
        "typ": type(e).__name__,
        "text": e.msg or str(e),
        "zeile": zeile,
        "spalte": spalte,
        "endzeile": getattr(e, "end_lineno", None) or zeile,
        "quelle": _zeilentext(zeilen, zeile),
    }


def _eingabe(prompt=""):
    """Ersatz für input(): meldet der App, dass eine Eingabe gebraucht wird."""
    if prompt != "":
        sys.stdout.write(str(prompt))
    sys.stdout.write(EINGABE)
    sys.stdout.flush()
    zeile = sys.stdin.readline()
    if zeile == "":
        raise EOFError("EOF when reading a line")
    if zeile.endswith("\n"):
        zeile = zeile[:-1]
    if zeile.endswith("\r"):
        zeile = zeile[:-1]
    return zeile


def _kompilieren(code, zeilen):
    with warnings.catch_warnings(record=True) as gesammelt:
        warnings.simplefilter("always")
        try:
            kompiliert = compile(code, DATEI, "exec")
        except (SyntaxError, ValueError) as e:
            if isinstance(e, SyntaxError):
                return None, _syntaxfehler_daten(e, zeilen), []
            return None, {"art": "syntax", "typ": type(e).__name__, "text": str(e), "zeile": 0, "spalte": 0}, []
    hinweise = [
        {"zeile": w.lineno or 0, "typ": w.category.__name__, "text": str(w.message)}
        for w in gesammelt
        if getattr(w, "filename", "") == DATEI
    ]
    return kompiliert, None, hinweise


def _ausfuehren(kompiliert):
    umgebung = {"__name__": "__main__", "__builtins__": builtins, "__file__": DATEI}
    exec(kompiliert, umgebung)


def lauf(codepfad, ergebnispfad):
    code = _lesen(codepfad)
    zeilen = code.splitlines()
    ergebnis = {"art": "ok"}

    def speichern():
        try:
            sys.stdout.flush()
        except Exception:
            pass
        with open(ergebnispfad, "w", encoding="utf-8") as f:
            json.dump(ergebnis, f, ensure_ascii=False)

    kompiliert, syntax, hinweise = _kompilieren(code, zeilen)
    if syntax is not None:
        ergebnis = syntax
        speichern()
        return
    ergebnis["warnungen"] = hinweise

    builtins.input = _eingabe
    sys.stderr = sys.stdout          # print(..., file=sys.stderr) landet in derselben Konsole
    sys.argv = [DATEI]
    sys.stdout.write(START)
    sys.stdout.flush()
    try:
        _ausfuehren(kompiliert)
    except SystemExit as e:
        code_ = e.code
        if code_ not in (None, 0) and not isinstance(code_, int):
            print(code_)
        ergebnis["exitcode"] = code_ if isinstance(code_, int) else (0 if code_ is None else 1)
    except BaseException as e:  # noqa: BLE001 – auch KeyboardInterrupt, RecursionError …
        text, zeile = _sauberer_traceback(e, zeilen)
        ergebnis = {
            "art": "fehler",
            "typ": type(e).__name__,
            "text": str(e),
            "zeile": zeile,
            "traceback": text,
            "warnungen": hinweise,
        }
    speichern()


def terminal(codepfad):
    """Ausführen im eigenen Konsolenfenster (Einstellung „Externes Terminal“)."""
    try:
        import ctypes
        ctypes.windll.kernel32.SetConsoleTitleW("PythonLab – Programmausgabe")
    except Exception:
        pass
    code = _lesen(codepfad)
    zeilen = code.splitlines()
    kompiliert, syntax, _ = _kompilieren(code, zeilen)
    exitcode = 0
    if syntax is not None:
        print(f"{syntax['typ']} in Zeile {syntax['zeile']}: {syntax['text']}")
        if syntax.get("quelle"):
            print("    " + syntax["quelle"])
        exitcode = 1
    else:
        sys.argv = [DATEI]
        try:
            _ausfuehren(kompiliert)
        except SystemExit as e:
            exitcode = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
        except BaseException as e:  # noqa: BLE001
            text, _ = _sauberer_traceback(e, zeilen)
            print(text)
            exitcode = 1
    try:
        sys.stdout.flush()
        input(f"\nProgramm beendet (Exitcode {exitcode}). Enter drücken zum Schließen …")
    except BaseException:
        pass
    return exitcode


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--terminal":
        sys.exit(terminal(sys.argv[2]))
    if len(sys.argv) != 3:
        print("Aufruf: ausfuehren.py <codedatei> <ergebnisdatei>", file=sys.stderr)
        sys.exit(2)
    lauf(sys.argv[1], sys.argv[2])
