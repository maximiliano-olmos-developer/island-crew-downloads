# Cómo montar y publicar una Release

Receta para rehacer los ZIP de macOS de las Releases de este repositorio y subirlos con garantías. Las dos herramientas de esta carpeta solo usan Python 3.8 o superior (el que trae macOS sirve) y los programas `zip` y `unzip` del sistema.

## Qué lleva cada ZIP

**Suite 1.1.0** (`IslandCrewSuite-1.1.0-macos-arm64.zip`, etiqueta `island-crew-suite-v1.1.0-macos-arm64`), una sola carpeta raíz con:

- `Instalar-Mac.command`, `Desinstalar-Mac.command` e `Instalar-Motores-Cabra-Beats.command`.
- `LEEME.txt`, `THIRD-PARTY-NOTICES.txt` y la carpeta `Licencias/`.
- `app/`: la suite (Centro de Control, Carta Viva, Publicaciones, Anuncios), la edición cliente de Cabra Beats en `app/musica/` y la ventana nativa `app/bin/ventana-mac`.
- `runtime-mac-arm64/`: `python.tar.gz` (Python 3.11 de python-build-standalone) y `site-packages/` con Pillow.
- `bin-mac-arm64/ffmpeg`.

**Cabra Beats suelto** (`IslandCrewSuite-CabraBeats-1.0.0-macos-arm64.zip` más `SHA256SUMS`, etiqueta `island-crew-cabra-beats-v1.0.0-macos-arm64`): `Instalar-Cabra-Beats-Mac.command`, `LEEME-PRIMERO.html` y `.md`, `LICENCIA-LIBRE.txt`, `AVISOS-DE-TERCEROS-CABRA-BEATS.txt` y `app/`.

El instalador de Windows (`.exe`) se construye en un PC con Windows y no forma parte de esta receta.

## De dónde sale cada cosa

La edición cliente de Cabra Beats (`app/musica`) y los instaladores del ZIP se mantienen dentro del propio ZIP: no se regeneran desde el repositorio de desarrollo. **El punto de partida de cada versión nueva es el ZIP anterior**: se extrae, se cambia lo necesario y se vuelve a empaquetar.

Si hay que renovar un componente:

- Python: el archivo `cpython-…-aarch64-apple-darwin-install_only.tar.gz` de [python-build-standalone](https://github.com/astral-sh/python-build-standalone/releases), copiado como `runtime-mac-arm64/python.tar.gz`.
- Pillow: `python3 -m pip install --no-deps --only-binary=:all: --platform macosx_11_0_arm64 --python-version 3.11 --implementation cp --abi cp311 --target runtime-mac-arm64/site-packages pillow`.
- FFmpeg: el binario `ffmpeg` para Apple silicon, en `bin-mac-arm64/`. Si cambia, actualiza también `Licencias/FFMPEG-LICENSE.txt` y `THIRD-PARTY-NOTICES.txt`.

## Los pasos

Todos los comandos se lanzan desde la raíz de este repositorio. `TAG` es la etiqueta de la Release y `ZIP` el nombre del archivo.

1. **Extraer** el ZIP publicado en una carpeta nueva:

   ```bash
   python3 scripts/release/reempaquetar.py extraer IslandCrewSuite-1.1.0-macos-arm64.zip trabajo
   ```

2. **Editar** lo que haga falta dentro de `trabajo/IslandCrewSuite-1.1.0-macos-arm64/` (por ejemplo `LEEME.txt`). Si cambias código, aplica el cambio al archivo equivalente de `app/`: no copies archivos enteros del repositorio de desarrollo, porque la edición cliente difiere de la de desarrollo.

3. **Empaquetar**. El orden es estable y no entran `.DS_Store`, `__pycache__`, `*.pyc` ni archivos `._*`:

   ```bash
   python3 scripts/release/reempaquetar.py empaquetar trabajo/IslandCrewSuite-1.1.0-macos-arm64 salida/IslandCrewSuite-1.1.0-macos-arm64.zip
   ```

4. **Comprobar**. Revisa que solo cambió lo que querías y que no se cuela ninguna clave ni correo personal:

   ```bash
   python3 scripts/release/reempaquetar.py comparar IslandCrewSuite-1.1.0-macos-arm64.zip salida/IslandCrewSuite-1.1.0-macos-arm64.zip
   python3 scripts/release/reempaquetar.py verificar salida/IslandCrewSuite-1.1.0-macos-arm64.zip
   ```

   `comparar` debe listar solo los archivos que tocaste. `verificar` no debe dar avisos.

5. **Probar la instalación sin tocar tu Mac**, en una carpeta personal falsa. `pkill` y `open` se anulan para no cerrar ni abrir tu programa real:

   ```bash
   F=$(mktemp -d); mkdir -p "$F/stubs" "$F/home/Desktop" "$F/home/Applications"
   printf '#!/bin/sh\nexit 0\n' > "$F/stubs/pkill"; cp "$F/stubs/pkill" "$F/stubs/open"; chmod +x "$F/stubs/pkill" "$F/stubs/open"
   HOME="$F/home" PATH="$F/stubs:$PATH" bash trabajo/IslandCrewSuite-1.1.0-macos-arm64/Instalar-Mac.command < /dev/null
   ls "$F/home/Applications"          # deben aparecer las 5 aplicaciones
   ```

6. **Calcular el SHA-256** (para Cabra Beats suelto, `--sums` escribe también el archivo `SHA256SUMS`):

   ```bash
   python3 scripts/release/reempaquetar.py sha salida/IslandCrewSuite-1.1.0-macos-arm64.zip
   ```

7. **Subir** el ZIP a su Release sustituyendo el anterior (los README y la web enlazan por nombre de archivo, así que el nombre no debe cambiar):

   ```bash
   gh release upload TAG salida/IslandCrewSuite-1.1.0-macos-arm64.zip --clobber --repo maximiliano-olmos-developer/island-crew-downloads
   ```

   Después, descárgalo de nuevo (`gh release download TAG --dir comprobar --repo maximiliano-olmos-developer/island-crew-downloads`) y comprueba que su SHA-256 coincide con el del paso 6.

8. **Actualizar el SHA-256 en los textos** (README en 7 idiomas, `docs/readme-base`, web y notas de la versión). Primero se simula; con `--aplicar` se escribe:

   ```bash
   python3 scripts/release/actualizar_sha.py --viejo SHA_ANTERIOR --nuevo SHA_NUEVO
   python3 scripts/release/actualizar_sha.py --viejo SHA_ANTERIOR --nuevo SHA_NUEVO --aplicar
   ```

   Si cambiaron el tamaño en bytes o el texto de las notas, edítalos a mano en `v1.1.0/RELEASE-NOTES.md`, `website/index.html` y los README.

9. **Notas de la Release**, si cambiaron: `gh release edit TAG --notes-file v1.1.0/RELEASE-NOTES.md --repo maximiliano-olmos-developer/island-crew-downloads`.

10. **Publicar los textos**. Haz el commit con tu correo `noreply` de GitHub para no publicar tu correo personal:

    ```bash
    git add -A
    git -c user.name="Tu nombre" -c user.email="TU-ID+TU-USUARIO@users.noreply.github.com" commit -m "Descripción del cambio"
    git push
    ```

11. **Verificar al final**: `gh release list --repo maximiliano-olmos-developer/island-crew-downloads` debe mostrar la 1.1.0 como `Latest` y ninguna Release como `Pre-release`.

## Firma y notarización de Apple (pendiente)

Hoy las Releases de macOS no llevan firma de Apple: por eso la primera vez hay que abrir el instalador con clic derecho > Abrir. Para quitar ese aviso hace falta firmar con un certificado «Developer ID Application» y notarizar con Apple. Esto se prepara una sola vez:

1. Pertenecer al Apple Developer Program (de pago).
2. Crear el certificado «Developer ID Application»: Xcode > Ajustes > Cuentas > tu equipo > Gestionar certificados > «+» > Developer ID Application. Los certificados «Apple Development» y «Apple Distribution» no sirven para esto.
3. Guardar un perfil de notarización en el llavero, con una contraseña de app creada en appleid.apple.com (Inicio de sesión y seguridad > Contraseñas de apps):

   ```bash
   xcrun notarytool store-credentials "islandcrew-notario" --apple-id "TU_APPLE_ID" --team-id "TU_TEAM_ID"
   ```

   La contraseña se escribe cuando el programa la pide y no queda en ningún archivo.

Comprobación: `security find-identity -v -p codesigning | grep "Developer ID Application"` debe mostrar una línea.

Plan previsto, aún sin hacer ni probar: Apple no notariza scripts `.command` sueltos, así que se añadiría un lanzador pequeño, `Instalar Island Crew.app`, firmado con el modo de ejecución reforzado y notarizado, que ejecute el instalador actual. El resto del contenido (Python, FFmpeg, la suite) no necesita notarización porque el instalador lo copia a su sitio quitándole la marca de cuarentena. Cuando se haga, el ZIP llevará el lanzador junto a las carpetas actuales y los README dejarán de pedir el clic derecho.

## Si cambia el número de versión

Las etiquetas y los nombres de archivo están escritos a mano en los README, `docs/`, `website/index.html` y `v1.1.0/RELEASE-NOTES.md`. Busca la versión vieja con `grep -rIn "1.1.0" .` y cámbiala en todos los sitios antes de crear la Release nueva con `gh release create`. No marques como pre-lanzamiento (`--prerelease`) una versión estable.
