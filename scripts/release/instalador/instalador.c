// Instalador de Island Crew para macOS.
//
// Programa pequeño, firmado y notarizado por Apple, para que el instalador se abra con doble
// clic sin avisos de Gatekeeper. No instala nada por sí mismo: lanza en Terminal el instalador
// de shell (.command) que va en la misma carpeta del ZIP. El nombre de ese instalador se lee de
// la clave ICScript del Info.plist, así que el mismo código sirve para la Suite y para Cabra Beats.
//
// Si macOS "traslada" la app (App Translocation: una app descargada se ejecuta desde una copia
// de solo lectura y no ve los archivos de al lado), se recupera la carpeta original antes de lanzar.
#include <CoreFoundation/CoreFoundation.h>
#include <dlfcn.h>
#include <limits.h>
#include <mach-o/dyld.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mount.h>
#include <sys/stat.h>
#include <sys/wait.h>
#include <unistd.h>

typedef Boolean (*FnEsTraslocada)(CFURLRef, bool *, CFErrorRef *);
typedef CFURLRef (*FnRutaOriginal)(CFURLRef, CFErrorRef *);

static void aviso(const char *texto) {
    CFStringRef t = CFStringCreateWithCString(NULL, "Island Crew", kCFStringEncodingUTF8);
    CFStringRef m = CFStringCreateWithCString(NULL, texto, kCFStringEncodingUTF8);
    CFStringRef b = CFStringCreateWithCString(NULL, "Vale", kCFStringEncodingUTF8);
    CFUserNotificationDisplayNotice(0, kCFUserNotificationCautionAlertLevel, NULL, NULL, NULL, t, m, b);
    CFRelease(t);
    CFRelease(m);
    CFRelease(b);
}

static int ejecutar(char *const argv[]) {
    pid_t p = fork();
    if (p < 0) return -1;
    if (p == 0) {
        execv(argv[0], argv);
        _exit(127);
    }
    int st = 0;
    if (waitpid(p, &st, 0) < 0) return -1;
    return WIFEXITED(st) ? WEXITSTATUS(st) : -1;
}

// Ruta real de la app. Si macOS la ha trasladado, devuelve la ruta donde está de verdad.
static void ruta_original(const char *app, char *salida, size_t n) {
    snprintf(salida, n, "%s", app);
    void *h = dlopen("/System/Library/Frameworks/Security.framework/Security", RTLD_LAZY);
    if (h) {
        FnEsTraslocada es = (FnEsTraslocada)dlsym(h, "SecTranslocateIsTranslocatedURL");
        FnRutaOriginal orig = (FnRutaOriginal)dlsym(h, "SecTranslocateCreateOriginalPathForURL");
        if (es && orig) {
            CFURLRef u = CFURLCreateFromFileSystemRepresentation(NULL, (const UInt8 *)app, (CFIndex)strlen(app), true);
            bool tras = false;
            if (u && es(u, &tras, NULL) && tras) {
                CFURLRef o = orig(u, NULL);
                if (o) {
                    char b[PATH_MAX];
                    if (CFURLGetFileSystemRepresentation(o, true, (UInt8 *)b, sizeof b)) snprintf(salida, n, "%s", b);
                    CFRelease(o);
                }
            }
            if (u) CFRelease(u);
            return;
        }
    }
    // Plan B: el montaje nullfs de una app trasladada apunta a su ruta original.
    struct statfs s;
    if (strstr(app, "/AppTranslocation/") && statfs(app, &s) == 0 && strcmp(s.f_fstypename, "nullfs") == 0) {
        size_t l = strlen(s.f_mntfromname);
        if (l > 4 && strcmp(s.f_mntfromname + l - 4, ".app") == 0) {
            snprintf(salida, n, "%s", s.f_mntfromname);
        } else {
            const char *base = strrchr(app, '/');
            snprintf(salida, n, "%s%s", s.f_mntfromname, base ? base : "");
        }
    }
}

static void comillas(FILE *f, const char *s) {
    fputc('\'', f);
    for (; *s; s++) {
        if (*s == '\'') fputs("'\\''", f);
        else fputc(*s, f);
    }
    fputc('\'', f);
}

static int lanzar_en_terminal(const char *raiz, const char *script) {
    const char *tmp = getenv("TMPDIR");
    if (!tmp || !*tmp) tmp = "/tmp";
    char plantilla[PATH_MAX];
    snprintf(plantilla, sizeof plantilla, "%s/instalar-islandcrew-XXXXXX.command", tmp);
    int fd = mkstemps(plantilla, 8);
    if (fd < 0) return -1;
    FILE *f = fdopen(fd, "w");
    if (!f) return -1;
    fputs("#!/bin/bash\nclear\ncd \"$HOME\" 2>/dev/null\nR=", f);
    comillas(f, raiz);
    fputs("\nS=", f);
    comillas(f, script);
    fputs("\nif [ ! -f \"$R/$S\" ]; then\n"
          "  echo \"\"\n"
          "  echo \" No encuentro los archivos de instalación junto al instalador.\"\n"
          "  echo \" Descomprime el ZIP completo y abre el instalador desde la carpeta descomprimida, sin sacarlo de ella.\"\n"
          "  RES=1\n"
          "else\n"
          "  /bin/bash \"$R/$S\"\n"
          "  RES=$?\n"
          "fi\n"
          "rm -f \"$0\" 2>/dev/null\n"
          "echo \"\"\n"
          "if [ \"$RES\" -ne 0 ]; then echo \" La instalación no ha terminado bien (código $RES).\"; fi\n"
          "echo \" Ya puedes cerrar esta ventana.\"\n",
          f);
    fclose(f);
    chmod(plantilla, 0700);
    char *args[] = {"/usr/bin/open", "-a", "Terminal", plantilla, NULL};
    return ejecutar(args);
}

int main(int argc, char **argv) {
    char exe[PATH_MAX], real[PATH_MAX], app[PATH_MAX], orig[PATH_MAX], raiz[PATH_MAX], script[256];
    uint32_t sz = sizeof exe;
    if (_NSGetExecutablePath(exe, &sz) != 0 || !realpath(exe, real)) {
        aviso("No he podido localizar el instalador. Vuelve a descomprimir el ZIP e inténtalo de nuevo.");
        return 1;
    }
    // real = <carpeta>/<Nombre>.app/Contents/MacOS/<ejecutable>
    snprintf(app, sizeof app, "%s", real);
    for (int i = 0; i < 3; i++) {
        char *p = strrchr(app, '/');
        if (!p) break;
        *p = 0;
    }
    ruta_original(app, orig, sizeof orig);
    snprintf(raiz, sizeof raiz, "%s", orig);
    char *p = strrchr(raiz, '/');
    if (p && p != raiz) *p = 0;

    CFTypeRef v = CFBundleGetValueForInfoDictionaryKey(CFBundleGetMainBundle(), CFSTR("ICScript"));
    if (!v || CFGetTypeID(v) != CFStringGetTypeID() ||
        !CFStringGetCString((CFStringRef)v, script, sizeof script, kCFStringEncodingUTF8)) {
        aviso("Este instalador está incompleto. Descarga de nuevo el ZIP.");
        return 1;
    }

    // Modo de pruebas: apunta lo que haría, sin lanzar nada.
    if (argc >= 3 && strcmp(argv[1], "--comprobar") == 0) {
        FILE *f = fopen(argv[2], "w");
        if (f) {
            fprintf(f, "app=%s\noriginal=%s\nraiz=%s\nscript=%s\ntraslocada=%d\n", app, orig, raiz, script,
                    strcmp(app, orig) != 0);
            fclose(f);
        }
        return 0;
    }

    if (lanzar_en_terminal(raiz, script) != 0) {
        aviso("No he podido abrir Terminal. Abre la carpeta del ZIP y haz doble clic en el archivo .command.");
        return 1;
    }
    return 0;
}
