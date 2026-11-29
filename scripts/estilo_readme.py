# Aplica el estilo visual de Island Crew (SVG animados de assets/ui) a README.md y README.en.md.
# Es idempotente: parte siempre de los textos base guardados en docs/readme-base/. Uso: python3 scripts/estilo_readme.py
import os, re, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import readme_kit as K

LI = "https://www.linkedin.com/in/maximiliano-olmos-sanchez/"
REL = "https://github.com/maximiliano-olmos-developer/island-crew-downloads/releases/download/"
MAC = REL + "island-crew-suite-v1.1.0-macos-arm64/IslandCrewSuite-1.1.0-macos-arm64.zip"
WIN = REL + "island-crew-suite-v1.0.0-rc3-windows-x64/IslandCrewSuite-Setup-1.0.0-RC3-win-x64.exe"
U = "assets/ui/"
CFG = {
"es": dict(file="README.md", banner="assets/island-crew-suite-banner.png", nav=[("descargar", "DESCARGAR", "#a-descargar"), ("pasos", "3 PASOS", "#a-pasos"), ("incluye", "QUÉ INCLUYE", "#a-incluye"), ("beats", "CABRA BEATS", "#a-beats"), ("faq", "FAQ", "docs/FAQ.md")],
  heads={"Descargar": (1, "a-descargar", "DESCARGAR", "macOS 1.1.0 · Windows RC3"), "Empieza en 3 pasos": (2, "a-pasos", "EMPIEZA EN 3 PASOS", "descarga, instala y pega la licencia libre"), "Qué incluye": (3, "a-incluye", "QUÉ INCLUYE", "cuatro programas, un centro de control")},
  beats=(4, "a-beats", "CABRA BEATS", "música con IA dentro de la suite de Mac"),
  beats_t="**Cabra Beats** crea canciones y jingles originales para tu negocio: letra, música, portada, vídeo con la letra y la subida a YouTube preparada. Viene dentro de la suite de Mac 1.1.0.",
  stats=[("4", "PROGRAMAS"), ("0 €", "PRECIO"), ("0", "TELEMETRÍA"), ("2", "SISTEMAS")],
  ticker=["SUITE 1.1.0 PARA MAC", "WINDOWS RC3", "CABRA BEATS INCLUIDA", "SIN REGISTRO", "SIN TELEMETRÍA", "TUS DATOS EN TU ORDENADOR", "HECHO EN CANARIAS"],
  cards=[("chart", "CENTRO DE CONTROL", "Abre y vigila todos los programas desde un solo panel."), ("book", "CARTA VIVA", "Cartas digitales con un vídeo por plato y código QR."),
         ("up", "CABRA SOCIAL", "Publicaciones, calendario de contenido y anuncios."), ("reel", "CABRA BEATS", "Canciones y jingles con IA, portadas y vídeos con letra.")],
  dl=("Descargar para macOS", "Descargar para Windows"), cap="Cabra Beats, el estudio musical de la suite",
  old_foot="Software de Maximiliano Olmos Sánchez para Island Crew Marketing.", new_foot=f"Software de <a href=\"{LI}\"><b>Maximiliano Olmos Sánchez</b></a> para Island Crew Marketing.", made="Hecho en Canarias 🌴"),
"en": dict(file="README.en.md", banner="assets/island-crew-suite-banner-en.png", nav=[("download", "DOWNLOAD", "#a-download"), ("steps", "3 STEPS", "#a-steps"), ("included", "WHAT'S INCLUDED", "#a-included"), ("beats", "CABRA BEATS", "#a-beats"), ("faq", "FAQ", "docs/FAQ.md")],
  heads={"Download": (1, "a-download", "DOWNLOAD", "macOS 1.1.0 · Windows RC3"), "Start in 3 steps": (2, "a-steps", "START IN 3 STEPS", "download, install, paste the free licence"), "What is included": (3, "a-included", "WHAT'S INCLUDED", "four programs, one control centre")},
  beats=(4, "a-beats", "CABRA BEATS", "AI music inside the Mac suite"),
  beats_t="**Cabra Beats** creates original songs and jingles for your business: lyrics, music, cover art, a lyric video and the YouTube upload ready to go. It ships inside the Mac suite 1.1.0.",
  stats=[("4", "PROGRAMS"), ("€0", "PRICE"), ("0", "TELEMETRY"), ("2", "PLATFORMS")],
  ticker=["SUITE 1.1.0 FOR MAC", "WINDOWS RC3", "CABRA BEATS INCLUDED", "NO SIGN-UP", "NO TELEMETRY", "YOUR DATA STAYS ON YOUR COMPUTER", "MADE IN THE CANARY ISLANDS"],
  cards=[("chart", "CONTROL CENTRE", "Open and monitor every program from a single dashboard."), ("book", "CARTA VIVA", "Digital menus with one video per dish and a QR code."),
         ("up", "CABRA SOCIAL", "Posts, content calendar and ads."), ("reel", "CABRA BEATS", "AI songs and jingles, covers and lyric videos.")],
  dl=("Download for macOS", "Download for Windows"), cap="Cabra Beats, the suite's music studio",
  old_foot="Software by Maximiliano Olmos Sánchez for Island Crew Marketing.", new_foot=f"Software by <a href=\"{LI}\"><b>Maximiliano Olmos Sánchez</b></a> for Island Crew Marketing.", made="Made in the Canary Islands 🌴"),
}

from estilo_tr import CFG_TR
CFG.update(CFG_TR)


def svgs():
    K.OUT = "assets/ui"; K.pulse()
    for k, c in CFG.items():
        for (n, lab, _), col in zip(c["nav"], [K.SU, K.CY, K.VI, K.SU, K.CO]):
            K.nav(f"{k}-{n}", lab, col)
        for t, (i, _, a, b) in list(c["heads"].items()) + [("_", c["beats"])]:
            K.section(f"section-{k}-{i}.svg", f"{i:02d}", a, b)
        K.stats(f"stats-{k}.svg", [(a, b, col) for (a, b), col in zip(c["stats"], [K.CY, K.SU, K.CO, K.VI])])
        K.ticker(f"ticker-{k}.svg", c["ticker"])
        for i, (ic, ti, tx) in enumerate(c["cards"]):
            K.card(f"feature-{k}-{i+1}.svg", ic, ti, K.wrap(tx), [K.CY, K.VI, K.SU, K.CO][i])


def style(k):
    c = CFG[k]
    base = os.path.join("docs", "readme-base", c["file"])
    if not os.path.exists(base):
        os.makedirs(os.path.dirname(base), exist_ok=True); shutil.copy(c["file"], base)
    s = open(base, encoding="utf-8").read()
    # Cabecera nueva hasta el primer separador
    body = s[s.index("\n---\n") + 5:]
    langs = [("es", "Espa%C3%B1ol", "README.md"), ("en", "English", "README.en.md")]
    head = '<div align="center">\n\n<p>🌐 ' + " ".join(f'<a href="{f}"><img src="https://img.shields.io/badge/{n}-{"00D9FF" if l == k else "161B22"}?style=flat-square&labelColor=07132D" alt="{n}"></a>' for l, n, f in langs) + "</p>\n\n"
    head += f'<img src="{c["banner"]}" alt="Island Crew Suite" width="100%">\n\n'
    head += " ".join(f'<a href="{h}"><img src="{U}nav-{k}-{n}.svg" alt="{lab}" height="44"></a>' for n, lab, h in c["nav"]) + "\n\n"
    tag = re.search(r'<p align="center"><b>(.*?)</b></p>', s).group(1); sub = [b.strip() for b in re.findall(r'<p align="center">\n(.*?)\n</p>', s, re.S) if "<" not in b][0]
    head += f"<h3>{tag}</h3>\n\n{sub}\n\n"
    head += f'<a href="{MAC}"><img src="{K.badge(c["dl"][0], "1.1.0", "00D9FF", "apple")}" alt="macOS"></a>&nbsp;<a href="{WIN}"><img src="{K.badge(c["dl"][1], "RC3", "FFB52E")}" alt="Windows"></a>\n\n'
    head += f'<img src="{U}ticker-{k}.svg" alt="status" width="100%">\n<img src="{U}pulse.svg" alt="" width="100%">\n\n</div>\n'
    # Encabezados principales → cabecera SVG
    for t, (i, an, a, b) in c["heads"].items():
        body = body.replace(f"\n## {t}\n", f'\n<a id="{an}"></a>\n\n<img src="{U}section-{k}-{i}.svg" alt="{a}" width="100%">\n\n## {t}\n', 1)
    body = body.replace("\n---\n", f'\n<img src="{U}pulse.svg" alt="" width="100%">\n')
    # Tarjetas y estadísticas tras la tabla de programas
    cards = "<table>\n" + "".join(f'<tr><td width="50%"><img src="{U}feature-{k}-{r+1}.svg" width="100%"></td><td width="50%"><img src="{U}feature-{k}-{r+2}.svg" width="100%"></td></tr>\n' for r in (0, 2)) + "</table>\n\n" + f'<img src="{U}stats-{k}.svg" alt="stats" width="100%">\n'
    i, an, a, b = c["beats"]
    beats = f'\n<a id="{an}"></a>\n\n<img src="{U}section-{k}-{i}.svg" alt="{a}" width="100%">\n\n## 🎵 Cabra Beats\n\n<div align="center"><img src="assets/cabra-beats-hero.jpg" alt="Cabra Beats" width="100%"><br><sub>{c["cap"]}</sub></div>\n\n{c["beats_t"]}\n'
    m = re.search(r"\n\| 🎵 \|.*?\n", body)
    body = body[:m.end()] + "\n" + cards + beats + body[m.end():]
    body = body.replace(c["old_foot"], c["new_foot"])
    body = body.replace("</p>\n", "</p>\n", 1)
    out = head + body.rstrip() + f'\n\n<div align="center">\n\n<img src="website/img/favicon.png" width="72" alt="Island Crew"><br>\n<b>{c["made"]}</b>\n\n</div>\n'
    open(c["file"], "w", encoding="utf-8").write(out)
    print("escrito", c["file"])


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    svgs()
    for k in CFG: style(k)
