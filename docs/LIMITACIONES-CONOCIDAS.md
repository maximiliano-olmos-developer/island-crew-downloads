# Limitaciones conocidas — Island Crew Suite 1.1.0 (Mac) y 1.0.0-RC3 (Windows)

1. **Mac: solo con chip Apple.** Sin versión para Mac con Intel. Para Windows 10/11 (64 bits) hay un instalador aparte (1.0.0-RC3, instalado y funcionando), sin Cabra Beats y sin firma digital.
2. **Solo el instalador de Mac está notarizado.** La app «Instalar Island Crew Suite» va firmada y notarizada por Apple. El resto del contenido del ZIP (Python, FFmpeg y la propia suite) no lo está: el instalador lo copia a tu carpeta personal y le quita la marca de cuarentena. Si macOS avisara al abrir algún archivo `.command`, usa clic derecho → Abrir.
3. **Cabra Beats (Mac 1.1.0) necesita descargar sus motores** (unos 20 GB), 16 GB de memoria y 30 GB libres. La generación de música de principio a fin está confirmada. No incluye voz clonada (RVC) y no existe para Windows.
4. **Probado en una sola configuración:** macOS 26.4.1 en un Mac con Apple M4. Otras versiones no probadas.
5. **Las claves de IA se guardan en un archivo local** de tu usuario (`claves.json`, permisos de lectura solo para ti) y **no en el Llavero de macOS**. No se envían a Island Crew. Mantén tu Mac protegido y no compartas esa carpeta.
6. **Funciones con servicios externos** (Gemini, Groq, YouTube, Meta, Pixabay, Pexels) no están garantizadas: dependen de tus claves, cuotas y de las condiciones de cada proveedor. La voz y las letras con Gemini se han probado con una clave real; el resto (YouTube, Meta, Pixabay, Pexels) depende de tus cuentas.
7. **El programa no publica por ti** en redes sociales: prepara el material y la subida la haces tú.
8. **ffmpeg incluido** es una compilación de terceros con componentes GPL; ver `THIRD-PARTY-NOTICES.txt`.
9. Carpeta de control: el programa crea `~/IslandCrewAI` (archivos pequeños de estado y, si conectas YouTube, tus credenciales de YouTube con permisos restringidos).
