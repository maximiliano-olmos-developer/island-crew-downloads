# Compatibilidad multiplataforma

| Plataforma | Paquete | Estado | Observaciones |
|---|---|---|---|
| macOS Apple Silicon (macOS 26.4.1, Mac mini M4) | ZIP 1.1.0 ARM64 | PROBADO | Instalación, actualización desde la 1.0.0, reinstalación, ruta con espacios, desinstalación y Centro de Control probados en cuentas aisladas. Cabra Beats (incluida en la 1.1.0): instalación de los motores y generación de música de principio a fin confirmadas. |
| Otras versiones de macOS y otros Mac con chip Apple | ZIP 1.1.0 ARM64 | SIN VERIFICAR | El instalador declara macOS 11 como mínimo técnico; solo se afirma lo que se ha probado. Procedimiento en `REQUISITOS-Y-COMPATIBILIDAD.md`. |
| macOS Intel | — | NO COMPATIBLE | El paquete es arm64. |
| Windows 10/11 x64 | Setup 1.0.0-RC3 | FUNCIONA | Instalada y funcionando en Windows 10/11 (64 bits). Sin Cabra Beats. Instalador sin firma digital: SmartScreen puede avisar. |

Diferencias entre los dos paquetes: la versión de Windows (1.0.0-RC3) incluye Centro de Control, Carta Viva y Cabra Social; Cabra Beats solo viene en la suite de Mac 1.1.0. Estado y límites de Windows en `ESTADO-VALIDACION-WINDOWS-RC3.md`.
