#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cambia el SHA-256 de una Release por el nuevo en todos los textos del repositorio.

Uso:
  python3 actualizar_sha.py --viejo <64 hex> --nuevo <64 hex>            solo muestra lo que cambiaría
  python3 actualizar_sha.py --viejo <64 hex> --nuevo <64 hex> --aplicar  escribe los cambios

Sustituye el SHA completo y también la forma abreviada (16 caracteres seguidos de «…») que
aparece en las tablas de los README. Revisa archivos .md, .html y .txt. No toca las carpetas
RELEASE-ASSETS*, que guardan los SHA de versiones anteriores.
Solo usa la biblioteca estándar de Python 3.8 o superior.
"""
import argparse
import os
import re
import sys

EXTENSIONES = {".md", ".html", ".txt"}
SALTAR_DIRS = {".git", "node_modules", "__pycache__"}
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def archivos(raiz):
    for dp, dns, fns in os.walk(raiz):
        dns[:] = sorted(d for d in dns if d not in SALTAR_DIRS and not d.startswith("RELEASE-ASSETS"))
        for f in sorted(fns):
            if os.path.splitext(f)[1].lower() in EXTENSIONES:
                yield os.path.join(dp, f)


def main():
    aqui = os.path.dirname(os.path.abspath(__file__))
    p = argparse.ArgumentParser(description="Cambia el SHA-256 de una Release en los textos del repositorio.")
    p.add_argument("--viejo", required=True, help="SHA-256 actual (64 caracteres hexadecimales)")
    p.add_argument("--nuevo", required=True, help="SHA-256 nuevo (64 caracteres hexadecimales)")
    p.add_argument("--aplicar", action="store_true", help="escribe los cambios (sin esto solo se muestran)")
    p.add_argument("--raiz", default=os.path.abspath(os.path.join(aqui, "..", "..")), help="raíz del repositorio")
    a = p.parse_args()

    viejo, nuevo = a.viejo.strip().lower(), a.nuevo.strip().lower()
    if not HEX64.match(viejo) or not HEX64.match(nuevo):
        sys.exit("Los dos SHA-256 deben tener 64 caracteres hexadecimales.")
    if viejo == nuevo:
        sys.exit("El SHA viejo y el nuevo son iguales: no hay nada que cambiar.")

    pares = [(viejo, nuevo), (viejo[:16] + "…", nuevo[:16] + "…")]
    total, tocados = 0, []
    for ruta in archivos(a.raiz):
        try:
            with open(ruta, encoding="utf-8", newline="") as f:
                texto = f.read()
        except UnicodeDecodeError:
            continue
        cambios, nuevo_texto = 0, texto
        for v, n in pares:
            cambios += nuevo_texto.count(v)
            nuevo_texto = nuevo_texto.replace(v, n)
        if cambios:
            tocados.append((os.path.relpath(ruta, a.raiz), cambios))
            total += cambios
            if a.aplicar:
                with open(ruta, "w", encoding="utf-8", newline="") as f:
                    f.write(nuevo_texto)

    if not tocados:
        sys.exit("El SHA viejo no aparece en ningún texto. Revisa que lo has copiado bien.")
    for nombre, c in tocados:
        print("%3d  %s" % (c, nombre))
    print("%s: %d sustituciones en %d archivos." % ("Aplicado" if a.aplicar else "Simulación (usa --aplicar para escribir)",
                                                  total, len(tocados)))


if __name__ == "__main__":
    main()
