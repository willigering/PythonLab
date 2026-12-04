#!/usr/bin/env bash
# Baut den Ordner python-laufzeit/ (wird beim Build/Publish als „python\“ neben PythonLab.exe kopiert):
#   1. offizielles python.org „Windows embeddable package (64-bit)“ entpacken (sha256 geprüft)
#   2. Jedi + parso (reine Python-Wheels, MIT) nach Lib\site-packages entpacken
#   3. python3XX._pth um „Lib\site-packages“ ergänzen (der _pth-Mechanismus legt sys.path fest)
# Aufruf: werkzeuge/python-einbetten.sh [ordner-mit-downloads]
set -euo pipefail
cd "$(dirname "$0")/.."

PY_VERSION=3.13.17
PY_ZIP=python-${PY_VERSION}-embed-amd64.zip
PY_SHA256=9e35319bffedab8b36ad44d8f377cb4f1733bcec257a0b6d04d94f01486ddb38
JEDI_WHL=jedi-0.20.1-py2.py3-none-any.whl
PARSO_WHL=parso-0.8.7-py2.py3-none-any.whl
JEDI_SHA256=0fb16d86c4a4c73c37ba518c77419975e30fcc620658a8d14fbb5720cdd34142
PARSO_SHA256=a8926eb2a1b915486941fdbd31e86a4baf88fe8c210f25f2f35ecec5b574ca1c
QUELLE="${1:-downloads}"
ZIEL=python-laufzeit

mkdir -p "$QUELLE/wheels"
[ -f "$QUELLE/$PY_ZIP" ] || curl -fL -o "$QUELLE/$PY_ZIP" "https://www.python.org/ftp/python/${PY_VERSION}/${PY_ZIP}"
echo "$PY_SHA256  $QUELLE/$PY_ZIP" | sha256sum -c -
for w in "$JEDI_WHL" "$PARSO_WHL"; do
  [ -f "$QUELLE/wheels/$w" ] || python3 -m pip download --no-deps --only-binary=:all: -d "$QUELLE/wheels" "$(echo "$w" | cut -d- -f1)==$(echo "$w" | cut -d- -f2)"
done

echo "$JEDI_SHA256  $QUELLE/wheels/$JEDI_WHL" | sha256sum -c -
echo "$PARSO_SHA256  $QUELLE/wheels/$PARSO_WHL" | sha256sum -c -

rm -rf "$ZIEL"
mkdir -p "$ZIEL/Lib/site-packages"
unzip -q "$QUELLE/$PY_ZIP" -d "$ZIEL"
for w in "$JEDI_WHL" "$PARSO_WHL"; do unzip -q -o "$QUELLE/wheels/$w" -d "$ZIEL/Lib/site-packages"; done
# Tests/Typeshed-Teile von Jedi bleiben drin (für Builtin-Signaturen nötig); __pycache__ weg.
find "$ZIEL" -name "__pycache__" -type d -prune -exec rm -rf {} +

PTH=$(ls "$ZIEL"/python3*._pth)
grep -q 'Lib\\site-packages' "$PTH" || printf 'Lib\\site-packages\r\n' >> "$PTH"
echo "Fertig: $ZIEL ($(du -sh "$ZIEL" | cut -f1)), _pth:"; cat "$PTH"
