# Cómo montar y publicar una Release

Receta para rehacer los ZIP de macOS de las Releases de este repositorio y subirlos con garantías. Las dos herramientas de Python de esta carpeta solo usan Python 3.8 o superior (el que trae macOS sirve) y los programas `zip` y `unzip` del sistema. La app instaladora (`instalador/`) necesita además las herramientas de línea de comandos de Xcode.

## Qué lleva cada ZIP

**Suite 1.1.0** (`IslandCrewSuite-1.1.0-macos-arm64.zip`, etiqueta `island-crew-suite-v1.1.0-macos-arm64`), una sola carpeta raíz con:

- `Instalar Island Crew Suite.app`: el instalador firmado y notarizado por Apple (ver «Instalador firmado y notarizado» más abajo). Abre Terminal y ejecuta `Instalar-Mac.command`.
- `Instalar-Mac.command`, `Desinstalar-Mac.command` e `Instalar-Motores-Cabra-Beats.command`.
- `LEEME.txt`, `THIRD-PARTY-NOTICES.txt` y la carpeta `Licencias/`.
- `app/`: la suite (Centro de Control, Carta Viva, Publicaciones, Anuncios), la edición cliente de Cabra Beats en `app/musica/` y la ventana nativa `app/bin/ventana-mac`.
- `runtime-mac-arm64/`: `python.tar.gz` (Python 3.11 de python-build-standalone) y `site-packages/` con Pillow.
- `bin-mac-arm64/ffmpeg`.

**Cabra Beats suelto** (`IslandCrewSuite-CabraBeats-1.0.0-macos-arm64.zip` más `SHA256SUMS`, etiqueta `island-crew-cabra-beats-v1.0.0-macos-arm64`): `Instalar Cabra Beats.app` (firmada y notarizada; ejecuta `Instalar-Cabra-Beats-Mac.command`), `Instalar-Cabra-Beats-Mac.command`, `LEEME-PRIMERO.html` y `.md`, `LICENCIA-LIBRE.txt`, `AVISOS-DE-TERCEROS-CABRA-BEATS.txt` y `app/`.

El instalador de Windows (`.exe`) se construye en un PC con Windows y no forma parte de esta receta.

## De dónde sale cada cosa

La edición cliente de Cabra Beats (`app/musica`), los instaladores y las apps instaladoras del ZIP se mantienen dentro del propio ZIP: no se regeneran desde el repositorio de desarrollo. **El punto de partida de cada versión nueva es el ZIP anterior**: se extrae, se cambia lo necesario y se vuelve a empaquetar.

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

2. **Editar** lo que haga falta dentro de `trabajo/IslandCrewSuite-1.1.0-macos-arm64/` (por ejemplo `LEEME.txt`). Si cambias código, aplica el cambio al archivo equivalente de `app/`: no copies archivos enteros del repositorio de desarrollo, porque la edición cliente difiere de la de desarrollo. Si cambias el instalador `Instalar-Mac.command`, conserva la línea que quita la marca de cuarentena a su propia carpeta (`xattr -dr com.apple.quarantine`): hace que `Desinstalar-Mac.command` e `Instalar-Motores-Cabra-Beats.command` se abran con doble clic.

3. **Empaquetar**. El orden es estable y no entran `.DS_Store`, `__pycache__`, `*.pyc` ni archivos `._*`. La app `.app` firmada va dentro de la carpeta y no debe modificarse (cualquier cambio invalida la firma y el sello):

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

   Prueba también la app instaladora como la recibirá un usuario. Copia el ZIP a una carpeta nueva, ponle la marca de cuarentena que pone un navegador y hazle doble clic para que Archive Utility lo extraiga:

   ```bash
   xattr -w com.apple.quarantine "0081;$(printf '%x' $(date +%s));Safari;$(uuidgen)" IslandCrewSuite-1.1.0-macos-arm64.zip
   open IslandCrewSuite-1.1.0-macos-arm64.zip
   ```

   Con la app extraída: `spctl -a -t exec -vv "Instalar Island Crew Suite.app"` debe responder `accepted` con `source=Notarized Developer ID`; `xcrun stapler validate` y `codesign --verify --deep --strict` no deben dar error. No ejecutes el instalador de verdad en tu propio Mac si ya tienes la suite abierta: cierra tu programa o usa otra cuenta de usuario.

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

   Si cambiaron el tamaño (en MB en los botones de descarga de los README, en bytes en `website/index.html`) o el texto de las notas, edítalos a mano en `v1.1.0/RELEASE-NOTES.md`, `website/index.html` y los README.

9. **Notas de la Release**, si cambiaron: `gh release edit TAG --notes-file v1.1.0/RELEASE-NOTES.md --repo maximiliano-olmos-developer/island-crew-downloads`. Las notas de Cabra Beats suelto no están en el repositorio: se editan con `gh release view TAG --json body --jq .body > notas.md`, cambiando el archivo y `gh release edit TAG --notes-file notas.md`.

10. **Publicar los textos**. Haz el commit con tu correo `noreply` de GitHub para no publicar tu correo personal:

    ```bash
    git add -A
    git -c user.name="Tu nombre" -c user.email="TU-ID+TU-USUARIO@users.noreply.github.com" commit -m "Descripción del cambio"
    git push
    ```

11. **Verificar al final**: `gh release list --repo maximiliano-olmos-developer/island-crew-downloads` debe mostrar la 1.1.0 como `Latest` y ninguna Release como `Pre-release`.

## Instalador firmado y notarizado (macOS)

Apple no notariza scripts `.command` sueltos. Por eso cada ZIP lleva, junto a sus carpetas, una app pequeña: `Instalar Island Crew Suite.app` (Suite) o `Instalar Cabra Beats.app` (Cabra Beats suelto). Va firmada con «Developer ID Application», con el modo de ejecución reforzado y marca de tiempo, notarizada por Apple y con el sello grapado. Se abre con doble clic sin el aviso de «desarrollador no identificado» (macOS solo pregunta una vez si quieres abrir una app descargada de internet).

No instala nada por sí misma: abre Terminal y ejecuta con `bash` el instalador `.command` que va en la misma carpeta del ZIP. El resto del contenido (Python, FFmpeg, la suite) no se notariza: el instalador lo copia a su sitio y le quita la marca de cuarentena. Los instaladores también se la quitan a su propia carpeta, así que `Desinstalar-Mac.command` e `Instalar-Motores-Cabra-Beats.command` se abren con doble clic después de instalar.

El código está en `scripts/release/instalador/`:

- `instalador.c`: el programa (C, universal arm64 + x86_64, solo CoreFoundation). Localiza su carpeta aunque macOS «traslade» la app (App Translocation: una app descargada se ejecuta desde una copia de solo lectura que no ve los archivos de al lado), escribe un `.command` temporal que ejecuta el instalador y lo abre en Terminal. El nombre del instalador sale de la clave `ICScript` del `Info.plist`, así que el mismo código sirve para la Suite y para Cabra Beats. La opción oculta `--comprobar archivo.txt` anota la carpeta que usaría, sin lanzar nada.
- `Info.plist.plantilla`: plantilla del `Info.plist`.
- `construir.sh`: compila, monta la `.app`, la firma y la verifica.
- `notarizar.sh`: la envía a Apple, espera el veredicto, graba el sello (`stapler`) y comprueba con `spctl`.

### Preparación (una sola vez)

1. Pertenecer al Apple Developer Program (de pago).
2. Crear el certificado «Developer ID Application» en developer.apple.com → Certificates, con una petición de firma de certificado (CSR) hecha en el propio Mac, y abrir el `.cer` descargado para que entre en el llavero junto a su clave privada. Los certificados «Apple Development» y «Apple Distribution» no sirven. **Este certificado caduca el 13 de enero de 2028**: renuévalo antes. Las apps ya firmadas y notarizadas siguen siendo válidas después (llevan marca de tiempo y sello grapado); la caducidad solo impide firmar apps nuevas.
3. Crear una contraseña específica de app (account.apple.com → Inicio de sesión y seguridad → Contraseñas de apps) y guardar el perfil de notarización en el llavero:

   ```bash
   xcrun notarytool store-credentials "islandcrew-notario" --apple-id "TU_APPLE_ID" --team-id "TU_TEAM_ID"
   ```

   La contraseña (formato `xxxx-xxxx-xxxx-xxxx`) se escribe cuando el programa la pide. No queda en ningún archivo y no se pega nunca en un chat ni en un documento. Si se expone, revócala en esa misma página y crea otra.

Comprobación: `security find-identity -v -p codesigning | grep "Developer ID Application"` debe mostrar una línea (su huella SHA-1 es el valor de `IDENTIDAD` de abajo) y `xcrun notarytool history --keychain-profile islandcrew-notario` debe responder sin error.

### Cuando haya que rehacer la app

La app firmada ya viene dentro del ZIP anterior y se conserva al extraerlo: solo hay que rehacerla si cambia `instalador.c`, la plantilla, el icono, la versión o el nombre del instalador. Los iconos son `app/icono.icns` (Suite) y `app/musica.icns` (Cabra Beats suelto), ambos del ZIP de la Suite.

```bash
IDENTIDAD="HUELLA_SHA1_DEL_CERTIFICADO" scripts/release/instalador/construir.sh salida "Instalar Island Crew Suite" es.islandcrew.instalador.suite Instalar-Mac.command 1.1.0 icono.icns
scripts/release/instalador/notarizar.sh "salida/Instalar Island Crew Suite.app"
ditto "salida/Instalar Island Crew Suite.app" "trabajo/IslandCrewSuite-1.1.0-macos-arm64/Instalar Island Crew Suite.app"
```

Para Cabra Beats suelto: nombre «Instalar Cabra Beats», identificador `es.islandcrew.instalador.cabrabeats`, instalador `Instalar-Cabra-Beats-Mac.command` y versión 1.0.0. La notarización tarda unos minutos. Después se empaqueta y se comprueba como en los pasos de arriba. Copia la app con `ditto`, no con `cp -R`, y no la edites después de grapar el sello.

## Si cambia el número de versión

Las etiquetas y los nombres de archivo están escritos a mano en los README, `docs/`, `website/index.html` y `v1.1.0/RELEASE-NOTES.md`. Busca la versión vieja con `grep -rIn "1.1.0" .` y cámbiala en todos los sitios antes de crear la Release nueva con `gh release create`. Cambia también la versión de la app instaladora (`construir.sh`). No marques como pre-lanzamiento (`--prerelease`) una versión estable.
