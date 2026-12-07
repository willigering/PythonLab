# PythonLab – Der interaktive Python-Trainer

Eigenständiger Ableger von [SharpLab](https://github.com/willigering/SharpLab) für Python.
Windows-App (WPF, .NET 10) mit **mitgeliefertem Python** – auf dem Rechner muss nichts installiert sein.

**Version 0.2.0** bringt den kompletten Kurs: 28 Lektionen in 5 Stufen, 224 Übungen, 84 Quizfragen, 77 Begriffe und 75 freie Aufgaben.

## Funktionen

- **Lernpfad** mit 28 Lektionen in 5 Stufen (Grundlagen, Kontrollstrukturen, Daten & Funktionen, Klassen & Objekte, Projekte):
  Theorie-Seite, Quiz, Knopf „Zu den Übungen“ und 8 Übungen pro Lektion
  („Nächste Lektion“ ab 5 gelösten, grün bei 8). Zusätzlich 75 freie Aufgaben in drei Schwierigkeitsgraden.
- **Editor** (AvalonEdit) mit Python-Syntaxfarben, automatischer Einrückung nach `:`,
  **Autovervollständigung über Jedi** (alphabetisch, gefiltert, beste Übereinstimmung vorausgewählt,
  eigene Variablen, Tab übernimmt; abschaltbar) und Codeausschnitten (Kürzel + Tab Tab: `pr`, `for`, `if`, `def`, `while` …).
- **Ausführen** als eigener Python-Prozess (`-u`, UTF-8); `input()` funktioniert in der Konsole,
  Abbruch/Zeitlimit beendet den Prozess, Fehlermeldungen werden verständlich aufbereitet.
- **KI-Hilfe** (gestufte Hinweise, dann Lösung; Zeilenmarkierung; Erklären/Fragen) – sprachbewusst (`language: "python"`).
- Matrix-Regen mit Python-Zeichen in Gelb/Blau, eigenes Logo („PY“-Kachel).

## Aufbau

| Ordner | Inhalt |
|---|---|
| `src/PythonLab` | WPF-Oberfläche |
| `src/PythonLab.Engine` | Logik ohne UI: Python-Umgebung, Ausführung, Prüfer, Jedi-Dienst, Lektionen, KI-Anfragen |
| `src/PythonLab.Engine/Python` | `ausfuehren.py` (Runner), `jedi_dienst.py` (Autovervollständigung) – eingebettet |
| `tests/PythonLab.Tests` | xUnit-Tests |
| `werkzeuge/python-einbetten.sh` | baut `python-laufzeit/` (python.org Embeddable Package + Jedi/parso) |
| `werkzeuge/python-kurs/` | Kursgenerator → `Lektionen.json` |
| `werkzeuge/logo/` | Logo und `app.ico` |
| `installer/` | Portable ZIP und NSIS-Installer |

Die Server-Seite der KI-Hilfe und des Feedbacks liegt im Repo der Website (`sharplab/ki.php`, `sharplab/feedback.php` in `willigering/gering-digital`); PythonLab meldet sich dort mit `language:"python"` / `app:"PythonLab"`.

## Pygame in der Spielwiese

Pygame ist in der mitgelieferten Windows-Laufzeit enthalten. Füge dein Spiel in die
**Spielwiese** ein, aktiviere **Externes Terminal** und drücke **F5**. Das Spiel öffnet
ein eigenes Fenster. In diesem Modus gilt das kurze Zeitlimit der Lernkonsole nicht.

## Eigene Python-Laufzeit in der Spielwiese

Wähle unter **Python für Spielwiese …** die `python.exe` einer vollständigen Installation
oder einer virtuellen Umgebung (`Scripts\python.exe`). Aktiviere **Externes Terminal**
und drücke **F5**. Für Pygame muss das Paket in genau dieser Laufzeit installiert sein.
Die Auswahl gilt für das externe Terminal der Spielwiese. Lernaufgaben und ihre Prüfung
verwenden weiter die mitgelieferte Lernlaufzeit.

Der Editor speichert den Code für den Lauf vorübergehend als Python-Datei.
Dateien mit relativen Pfaden verwenden den PythonLab-Arbeitsordner.

## Bauen

```bash
bash werkzeuge/python-einbetten.sh            # einmalig: python-laufzeit/ anlegen
dotnet build src/PythonLab/PythonLab.csproj -c Release -p:EnableWindowsTargeting=true
bash installer/release-bauen.sh release       # PythonLab-Windows.zip + PythonLab-Setup.exe
```

Tests (brauchen ein Python mit `jedi`; Pfad über `PYTHONLAB_PYTHON`):

```bash
python3 -m venv .venv && .venv/bin/pip install jedi==0.20.1 parso==0.8.7
PYTHONLAB_PYTHON=$PWD/.venv/bin/python dotnet test tests/PythonLab.Tests/PythonLab.Tests.csproj
```

## Lizenz

MIT – © 2026 Willi Gering, Gering Digital. Komponenten Dritter (CPython, Jedi, parso, AvalonEdit,
JetBrains Mono, .NET): siehe [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt).
