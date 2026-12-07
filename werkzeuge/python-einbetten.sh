#!/usr/bin/env bash
# Baut den Ordner python-laufzeit/ (wird beim Build/Publish als „python\“ neben PythonLab.exe kopiert):
#   1. offizielles python.org „Windows embeddable package (64-bit)“ entpacken (sha256 geprüft)
#   2. Jedi, parso und Pygame (Windows-Wheel) nach Lib\site-packages entpacken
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
PYGAME_WHL=pygame-2.6.1-cp313-cp313-win_amd64.whl
PYGAME_SHA256=813af4fba5d0b2cb8e58f5d95f7910295c34067dcc290d34f1be59c48bd1ea6a
PYGAME_SRC=pygame-2.6.1.tar.gz
PYGAME_SRC_SHA256=56fb02ead529cee00d415c3e007f75e0780c655909aaa8e8bf616ee09c9feb1f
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

[ -f "$QUELLE/wheels/$PYGAME_WHL" ] || curl -fL -o "$QUELLE/wheels/$PYGAME_WHL" "https://files.pythonhosted.org/packages/7e/11/17f7f319ca91824b86557e9303e3b7a71991ef17fd45286bf47d7f0a38e6/$PYGAME_WHL"
[ -f "$QUELLE/$PYGAME_SRC" ] || curl -fL -o "$QUELLE/$PYGAME_SRC" "https://files.pythonhosted.org/packages/49/cc/08bba60f00541f62aaa252ce0cfbd60aebd04616c0b9574f755b583e45ae/$PYGAME_SRC"
echo "$PYGAME_SHA256  $QUELLE/wheels/$PYGAME_WHL" | sha256sum -c -
echo "$PYGAME_SRC_SHA256  $QUELLE/$PYGAME_SRC" | sha256sum -c -

rm -rf "$ZIEL"
mkdir -p "$ZIEL/Lib/site-packages"
unzip -q "$QUELLE/$PY_ZIP" -d "$ZIEL"
for w in "$JEDI_WHL" "$PARSO_WHL" "$PYGAME_WHL"; do unzip -q -o "$QUELLE/wheels/$w" -d "$ZIEL/Lib/site-packages"; done
mkdir -p "$ZIEL/lizenzen/pygame"
tar -xzf "$QUELLE/$PYGAME_SRC" -C "$ZIEL/lizenzen/pygame" --strip-components=3 pygame-2.6.1/docs/licenses
cp "$QUELLE/$PYGAME_SRC" "$ZIEL/lizenzen/pygame/"
# Tests/Typeshed-Teile von Jedi bleiben drin (für Builtin-Signaturen nötig); __pycache__ weg.
find "$ZIEL" -name "__pycache__" -type d -prune -exec rm -rf {} +

PTH=$(ls "$ZIEL"/python3*._pth)
grep -q 'Lib\\site-packages' "$PTH" || printf 'Lib\\site-packages\r\n' >> "$PTH"
echo "Fertig: $ZIEL ($(du -sh "$ZIEL" | cut -f1)), _pth:"; cat "$PTH"
