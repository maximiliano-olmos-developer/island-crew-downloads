#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reempaquetar las Releases de Island Crew (ZIP de macOS) de forma repetible.

Subcomandos:
  extraer    <zip> <carpeta>      Descomprime el ZIP en una carpeta nueva (conserva permisos).
  empaquetar <carpeta> <zip>      Crea el ZIP con orden estable y sin basura de macOS.
  comparar   <zip_a> <zip_b>      Lista qué archivos son distintos (contenido o permisos).
  verificar  <zip>                Integridad, archivos que no deben ir y búsqueda de claves.
  sha        <zip> [--sums]       SHA-256 y tamaño (con --sums escribe SHA256SUMS al lado).

Solo usa la biblioteca estándar de Python 3.8 o superior y los programas zip y unzip del sistema.
Código de salida: 0 si todo está bien, 1 si hay diferencias o avisos, 2 si algo falla.
"""
import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
import zipfile

EXCLUIR_DIRS = {"__pycache__", "__MACOSX", ".git"}
EXCLUIR_ARCHIVOS = {".DS_Store"}

# Nombres que no deben viajar dentro de una Release.
PROHIBIDOS = [
    (re.compile(r"(^|/)\.DS_Store$"), "archivo .DS_Store"),
    (re.compile(r"(^|/)__MACOSX(/|$)"), "carpeta __MACOSX"),
    (re.compile(r"(^|/)\._[^/]*$"), "archivo de recursos de macOS (._)"),
    (re.compile(r"(^|/)__pycache__(/|$)|\.pyc$"), "bytecode de Python"),
    (re.compile(r"(^|/)\.git(/|$)|(^|/)\.env(\.[^/]*)?$"), "repositorio git o archivo .env"),
    (re.compile(r"\.(jks|keystore|p12|mobileprovision)$|(^|/)(google-services\.json|keystore\.properties|"
                r"local\.properties|serviceAccountKey[^/]*\.json)$"), "clave o configuración privada"),
]

# Formas de clave o token que nunca deben aparecer en un texto publicado.
PATRONES_SECRETOS = [
    ("clave de API de Google (AIza...)", re.compile(rb"(?<![A-Za-z0-9_\-])AIza[0-9A-Za-z_\-]{35}(?![A-Za-z0-9_\-])")),
    ("token de GitHub", re.compile(rb"(?:gh[pousr]_[0-9A-Za-z]{30,}|github_pat_[0-9A-Za-z_]{40,})")),
    ("clave con forma sk-...", re.compile(rb"(?<![A-Za-z0-9])sk-[A-Za-z0-9_\-]{32,}")),
    ("clave de Groq (gsk_...)", re.compile(rb"gsk_[A-Za-z0-9]{30,}")),
    ("token de Slack", re.compile(rb"xox[baprs]-[0-9A-Za-z\-]{10,}")),
    ("clave de AWS", re.compile(rb"(?<![A-Za-z0-9+/])AKIA[0-9A-Z]{16}(?![A-Za-z0-9+/=])")),
    ("clave privada", re.compile(rb"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----")),
]
# Correos de proveedores gratuitos: casi siempre son personales y no deben publicarse.
CORREO_PERSONAL = re.compile(rb"[A-Za-z0-9._%+\-]+@(?:gmail|googlemail|hotmail|outlook|live|yahoo|icloud|me|proton|protonmail)\.[A-Za-z.]{2,}",
                             re.I)
# Texto de terceros (autores de librerías, licencias): no se revisan correos ahí.
TERCEROS = ("THIRD-PARTY", "/Licencias/", "/site-packages/")
MAX_TEXTO = 8 * 1024 * 1024


def salir(msg, codigo=2):
    print(msg, file=sys.stderr)
    sys.exit(codigo)


def necesita(programa):
    if not shutil.which(programa):
        salir("Falta el programa «%s» en este equipo." % programa)


def excluir_archivo(nombre):
    return nombre in EXCLUIR_ARCHIVOS or nombre.startswith("._") or nombre.endswith(".pyc")


# ----------------------------------------------------------------------------- extraer
def cmd_extraer(a):
    necesita("unzip")
    destino = os.path.abspath(a.carpeta)
    if os.path.exists(destino) and os.listdir(destino):
        salir("La carpeta %s no está vacía. Usa una carpeta nueva." % destino)
    os.makedirs(destino, exist_ok=True)
    r = subprocess.run(["unzip", "-q", os.path.abspath(a.zip), "-d", destino])
    if r.returncode != 0:
        salir("unzip no pudo descomprimir %s" % a.zip)
    print("Extraído en %s: %s" % (destino, ", ".join(sorted(os.listdir(destino)))))
    return 0


# -------------------------------------------------------------------------- empaquetar
def cmd_empaquetar(a):
    necesita("zip")
    carpeta = os.path.abspath(a.carpeta.rstrip("/"))
    if not os.path.isdir(carpeta):
        salir("No existe la carpeta %s" % carpeta)
    salida = os.path.abspath(a.zip)
    if salida.startswith(carpeta + os.sep):
        salir("El ZIP de salida no puede estar dentro de la carpeta que se empaqueta.")
    raiz = os.path.dirname(carpeta)
    nombres = []
    for dp, dns, fns in os.walk(carpeta):
        dns.sort()
        nombres.append(os.path.relpath(dp, raiz))
        for d in list(dns):
            ruta = os.path.join(dp, d)
            if d in EXCLUIR_DIRS:
                dns.remove(d)
            elif os.path.islink(ruta):          # enlace simbólico a carpeta: se guarda como enlace
                nombres.append(os.path.relpath(ruta, raiz))
                dns.remove(d)
        for f in sorted(fns):
            if not excluir_archivo(f):
                nombres.append(os.path.relpath(os.path.join(dp, f), raiz))
    if any("\n" in n for n in nombres):
        salir("Hay nombres de archivo con saltos de línea; no se puede empaquetar.")
    if os.path.exists(salida):
        os.remove(salida)                        # zip actualizaría el ZIP viejo en vez de crear uno nuevo
    os.makedirs(os.path.dirname(salida), exist_ok=True)
    env = dict(os.environ, COPYFILE_DISABLE="1")
    r = subprocess.run(["zip", "-X", "-y", "-q", "-nw", "-@", salida],
                       input="\n".join(nombres) + "\n", universal_newlines=True, cwd=raiz, env=env)
    if r.returncode != 0:
        salir("zip falló (código %d)." % r.returncode)
    with zipfile.ZipFile(salida) as z:
        malo = z.testzip()
        if malo:
            salir("ZIP dañado: %s" % malo)
        n = len(z.infolist())
    print("Creado %s: %d entradas, %d bytes" % (salida, n, os.path.getsize(salida)))
    return 0


# ---------------------------------------------------------------------------- comparar
def info_zip(ruta):
    with zipfile.ZipFile(ruta) as z:
        return {i.filename: (i.CRC, i.file_size, (i.external_attr >> 16) & 0xFFFF) for i in z.infolist()}


def cmd_comparar(a):
    ia, ib = info_zip(a.zip_a), info_zip(a.zip_b)
    solo_a = sorted(set(ia) - set(ib))
    solo_b = sorted(set(ib) - set(ia))
    distintos = []
    for n in sorted(set(ia) & set(ib)):
        if ia[n] != ib[n]:
            motivo = []
            if ia[n][:2] != ib[n][:2]:
                motivo.append("contenido")
            if ia[n][2] != ib[n][2]:
                motivo.append("permisos")
            distintos.append((n, "+".join(motivo)))

    def lista(titulo, filas):
        print("%s (%d)" % (titulo, len(filas)))
        for f in filas[:50]:
            print("  " + (f if isinstance(f, str) else "%s  [%s]" % f))
        if len(filas) > 50:
            print("  ... y %d más" % (len(filas) - 50))

    print("A: %d entradas · B: %d entradas" % (len(ia), len(ib)))
    if solo_a:
        lista("Solo en A", solo_a)
    if solo_b:
        lista("Solo en B", solo_b)
    if distintos:
        lista("Distintos", distintos)
    if not (solo_a or solo_b or distintos):
        print("IDÉNTICOS: mismos nombres, contenido y permisos.")
        return 0
    print("DIFERENTES.")
    return 1


# --------------------------------------------------------------------------- verificar
def cmd_verificar(a):
    avisos = []
    with zipfile.ZipFile(a.zip) as z:
        malo = z.testzip()
        if malo:
            salir("ZIP dañado: %s" % malo)
        items = z.infolist()
        tops = sorted({i.filename.split("/")[0] for i in items})
        if len(tops) != 1:
            avisos.append("el ZIP debería tener una sola carpeta raíz y tiene: %s" % ", ".join(tops))
        revisados = 0
        for i in items:
            for rx, que in PROHIBIDOS:
                if rx.search(i.filename):
                    avisos.append("%s: %s" % (i.filename, que))
            if i.is_dir() or i.file_size > MAX_TEXTO:
                continue
            datos = z.read(i)
            if b"\x00" in datos[:8192]:
                continue                          # binario: no se busca texto
            revisados += 1
            for que, rx in PATRONES_SECRETOS:
                m = rx.search(datos)
                if m:
                    avisos.append("%s: posible %s (%s...)" % (i.filename, que, m.group()[:6].decode("latin-1")))
            if not any(t in i.filename for t in TERCEROS):
                m = CORREO_PERSONAL.search(datos)
                if m:
                    avisos.append("%s: correo de proveedor gratuito (%s...)" % (i.filename, m.group()[:4].decode("latin-1")))
    print("ZIP íntegro · carpeta raíz: %s · %d archivos de texto revisados" % (", ".join(tops), revisados))
    if avisos:
        print("AVISOS (%d):" % len(avisos))
        for v in avisos:
            print("  " + v)
        return 1
    print("Sin archivos prohibidos, claves ni correos personales.")
    return 0


# --------------------------------------------------------------------------------- sha
def sha256_de(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def cmd_sha(a):
    ruta = os.path.abspath(a.zip)
    h = sha256_de(ruta)
    nombre = os.path.basename(ruta)
    print("%s  %s" % (h, nombre))
    print("%d bytes" % os.path.getsize(ruta))
    if a.sums:
        destino = os.path.join(os.path.dirname(ruta), "SHA256SUMS")
        with open(destino, "w", encoding="utf-8") as f:
            f.write("%s  %s\n" % (h, nombre))
        print("Escrito %s (se comprueba con: shasum -a 256 -c SHA256SUMS)" % destino)
    return 0


def main():
    p = argparse.ArgumentParser(description="Reempaquetar las Releases de Island Crew.")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("extraer"); s.add_argument("zip"); s.add_argument("carpeta"); s.set_defaults(f=cmd_extraer)
    s = sub.add_parser("empaquetar"); s.add_argument("carpeta"); s.add_argument("zip"); s.set_defaults(f=cmd_empaquetar)
    s = sub.add_parser("comparar"); s.add_argument("zip_a"); s.add_argument("zip_b"); s.set_defaults(f=cmd_comparar)
    s = sub.add_parser("verificar"); s.add_argument("zip"); s.set_defaults(f=cmd_verificar)
    s = sub.add_parser("sha"); s.add_argument("zip"); s.add_argument("--sums", action="store_true"); s.set_defaults(f=cmd_sha)
    a = p.parse_args()
    sys.exit(a.f(a))


if __name__ == "__main__":
    main()
