#!/bin/bash
# Envía una app a notarizar a Apple, espera el resultado y le pega el sello (grapa).
#
# Uso: notarizar.sh <app> [perfil_del_llavero]
# El perfil por defecto es «islandcrew-notario» (se crea una sola vez con
# `xcrun notarytool store-credentials`, ver scripts/release/README.md).
set -euo pipefail
[ $# -ge 1 ] || { sed -n '2,6p' "$0"; exit 2; }
APP="$1"; PERFIL="${2:-islandcrew-notario}"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

ditto -c -k --keepParent "$APP" "$TMP/envio.zip"
xcrun notarytool submit "$TMP/envio.zip" --keychain-profile "$PERFIL" --wait --timeout 30m 2>&1 | tee "$TMP/resultado.txt" || true
if ! grep -q "status: Accepted" "$TMP/resultado.txt"; then
  ID="$(awk '/^ *id:/ {print $2; exit}' "$TMP/resultado.txt")"
  echo "Apple no ha aceptado la app. Detalle: xcrun notarytool log $ID --keychain-profile $PERFIL"
  exit 1
fi
xcrun stapler staple "$APP"
xcrun stapler validate "$APP"
spctl --assess --type execute --verbose=2 "$APP"
echo "Notarizada y grapada: $APP"
