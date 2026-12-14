#!/bin/bash
# Construye, firma y comprueba una app instaladora de macOS.
#
# Uso:
#   IDENTIDAD="<huella SHA-1 o nombre del certificado Developer ID Application>" \
#   construir.sh <carpeta_salida> <nombre_app> <id_paquete> <instalador.command> <version> [icono.icns]
#
# Sin IDENTIDAD firma «ad hoc», solo válido para pruebas locales (no sirve para publicar).
# Necesita las herramientas de línea de comandos de Xcode (clang, codesign).
set -euo pipefail
[ $# -ge 5 ] || { sed -n '2,9p' "$0"; exit 2; }
AQUI="$(cd "$(dirname "$0")" && pwd)"
SALIDA="$1"; NOMBRE="$2"; ID="$3"; SCRIPT="$4"; VERSION="$5"; ICONO="${6:-}"
IDENTIDAD="${IDENTIDAD:-}"
APP="$SALIDA/$NOMBRE.app"

rm -rf "$APP"
mkdir -p "$APP/Contents/MacOS" "$APP/Contents/Resources"
clang -O2 -Wall -Wno-deprecated-declarations -arch arm64 -arch x86_64 -mmacosx-version-min=11.0 \
  -framework CoreFoundation -o "$APP/Contents/MacOS/instalar" "$AQUI/instalador.c"
sed -e "s|@NOMBRE@|$NOMBRE|g" -e "s|@ID@|$ID|g" -e "s|@SCRIPT@|$SCRIPT|g" -e "s|@VERSION@|$VERSION|g" \
  "$AQUI/Info.plist.plantilla" > "$APP/Contents/Info.plist"
plutil -lint "$APP/Contents/Info.plist" > /dev/null
if [ -n "$ICONO" ] && [ -f "$ICONO" ]; then cp "$ICONO" "$APP/Contents/Resources/icono.icns"; fi

if [ -n "$IDENTIDAD" ]; then
  codesign --force --timestamp --options runtime --sign "$IDENTIDAD" "$APP"
else
  codesign --force --sign - "$APP"
  echo "AVISO: firma ad hoc (sin certificado). No sirve para publicar."
fi
codesign --verify --strict --verbose=2 "$APP"
echo "Listo: $APP"
