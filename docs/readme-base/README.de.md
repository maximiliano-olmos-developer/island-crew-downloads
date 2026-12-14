<p align="center"><b>Deine Insel. Dein Workflow. Deine Crew.</b></p>

<p align="center">
Deine Steuerzentrale für Speisekarten, Beiträge, Anzeigen und KI-Musik. Alles an einem Ort, auf deinem eigenen Computer.
</p>

---

## Herunterladen

<table>
<tr>
<td width="50%" align="center" valign="top">

### 🍎 macOS

**Version 1.1.0 (stabil)** · mit Cabra Beats<br>
Mac mit Apple-Chip (M1 oder neuer)

**[⬇️ ZIP herunterladen · 75,1 MB](https://github.com/maximiliano-olmos-developer/island-crew-downloads/releases/download/island-crew-suite-v1.1.0-macos-arm64/IslandCrewSuite-1.1.0-macos-arm64.zip)**

<sub>Anleitung: [Installation](docs/INSTALACION.md) · [FAQ](docs/FAQ.md) (auf Spanisch)</sub>

</td>
<td width="50%" align="center" valign="top">

### 🪟 Windows

**Version 1.0.0-RC3** · läuft unter Windows · ohne Cabra Beats<br>
Windows 10/11 (64 Bit)

**[⬇️ EXE herunterladen · 28,4 MB](https://github.com/maximiliano-olmos-developer/island-crew-downloads/releases/download/island-crew-suite-v1.0.0-rc3-windows-x64/IslandCrewSuite-Setup-1.0.0-RC3-win-x64.exe)**

<sub>Anleitung: [Installation](docs/README-INSTALACION-WINDOWS.md) · [FAQ](docs/FAQ-WINDOWS.md) (auf Spanisch)</sub>

</td>
</tr>
</table>

> [!IMPORTANT]
> **Stabile Version, bereit zur Verteilung.** Auf dem Mac (1.1.0) sind Installation, Update und Deinstallation getestet, und Cabra Beats erstellt komplette Songs von Anfang bis Ende. Die Windows-Version (1.0.0-RC3) ist installiert und läuft unter Windows 10/11 (64 Bit). Die tatsächlichen Anforderungen und Grenzen stehen weiter unten unter „Status nach Plattform“.

> [!NOTE]
> **Neu in 1.1.0:** Cabra Beats (KI-Musik) ist jetzt in der Mac-Suite enthalten. Alle Versionen: [Releases](https://github.com/maximiliano-olmos-developer/island-crew-downloads/releases).

---

## In 3 Schritten starten

| 1️⃣ | 2️⃣ | 3️⃣ |
|:---:|:---:|:---:|
| **Herunterladen**<br>das ZIP (Mac) oder die EXE (Windows) | **Installer öffnen**<br>Mac: Doppelklick auf *Instalar Island Crew Suite* | **Kostenlose Lizenz einfügen**<br>in Schritt 3 des Assistenten |

> [!TIP]
> Auf dem Mac bietet der Installer am Ende an, die Cabra-Beats-Engines herunterzuladen (rund 20 GB). Du kannst das auch später erledigen. Mehr dazu unten unter „Installation“.

---

## Was enthalten ist

```mermaid
flowchart LR
  CC["🧭 Steuerzentrale"]:::centro --> CV["🍽️ Carta Viva"]:::carta
  CC --> CS["📣 Cabra Social"]:::social
  CC --> CB["🎵 Cabra Beats"]:::musica
  classDef centro fill:#1F3A93,stroke:#0F1F5C,color:#fff
  classDef carta fill:#2EA44F,stroke:#1B6B33,color:#fff
  classDef social fill:#0A84FF,stroke:#0757A8,color:#fff
  classDef musica fill:#F5B84A,stroke:#B07A10,color:#14100b
```

| | Programm | Wofür es ist |
|:---:|---|---|
| 🧭 | **Steuerzentrale** | Starter und Dashboard, von dem aus du die anderen Programme öffnest und überwachst. |
| 🍽️ | **Carta Viva** | Interaktive digitale Speisekarten mit einem Video pro Gericht und QR-Code. |
| 📣 | **Cabra Social** | Beiträge, Content-Kalender und Anzeigen. |
| 🎵 | **Cabra Beats** | KI-Musik: Songs und Jingles, Cover, Lyric-Videos und Vorbereitung des YouTube-Uploads. **In der Mac-Version 1.1.0 enthalten.** |

---

<p align="center">
  <b>🆓 Kostenlos</b> &nbsp;·&nbsp; <b>🚫 Ohne Registrierung</b> &nbsp;·&nbsp; <b>🔒 Ohne Telemetrie</b> &nbsp;·&nbsp; <b>💻 Deine Daten bleiben auf deinem Computer</b>
</p>


<details open>
<summary><h2>Screenshots</h2></summary>

<table>
<tr>
<td width="50%" align="center"><img src="assets/screenshots/carta-viva.png" alt="Carta Viva"><br><b>Carta Viva</b><br><sub>Ein Video pro Gericht und eine QR-Karte</sub></td>
<td width="50%" align="center"><img src="assets/screenshots/cabra-beats.png" alt="Cabra Beats"><br><b>Cabra Beats</b><br><sub>KI-Musik-Dashboard</sub></td>
</tr>
<tr>
<td width="50%" align="center"><img src="assets/screenshots/publicaciones.png" alt="Cabra Social"><br><b>Cabra Social · Beiträge</b><br><sub>Content-Kalender, fertig zum Hochladen</sub></td>
<td width="50%" align="center"><img src="assets/screenshots/anuncios.png" alt="Cabra Social"><br><b>Cabra Social · Anzeigen</b><br><sub>Anzeigen in jedem Format</sub></td>
</tr>
</table>

</details>

<details>
<summary><h2>Installation</h2></summary>

### 🍎 macOS

1. Lade das ZIP herunter und prüfe (optional) seine SHA-256.
2. Doppelklicke, um es zu entpacken.
3. Doppelklicke auf **Instalar Island Crew Suite**, die App im entpackten Ordner. Sie ist von Apple signiert und notarisiert, ein Rechtsklick ist also nicht nötig. Fragt macOS, ob du sie öffnen möchtest, klicke auf **Öffnen**. Nimm sie nicht aus dem Ordner: Sie braucht die Dateien daneben.
4. Folge dem Assistenten und füge in Schritt 3 die kostenlose Lizenz ein.
5. Am Ende fragt der Installer, ob du **die Cabra-Beats-Engines jetzt herunterladen** möchtest. Du kannst das später mit `Instalar-Motores-Cabra-Beats.command` nachholen.

### 🪟 Windows (RC3)

1. Lade den Installer herunter und prüfe seine SHA-256.
2. Doppelklicke darauf. Wenn Windows vor einer unbekannten App warnt, liegt das daran, dass sie nicht signiert ist; führe sie nur aus, wenn der Hash übereinstimmt und du sie aus diesem Repository geladen hast.
3. Sie wird für deinen Benutzer installiert, ohne Administratorrechte. Fehlt das Visual C++ Redistributable, sagt dir der Installer Bescheid.

</details>

<details>
<summary><h2>🎵 Cabra Beats</h2></summary>

- Mac mit Apple-Chip, **16 GB Arbeitsspeicher** und **30 GB frei** auf einer APFS- oder „Mac OS Extended“-Platte (nicht exFAT/FAT/NTFS).
- Die Musik- und Stimm-Engines (rund 20 GB) werden **von ihren offiziellen Websites heruntergeladen**; sie sind nicht im ZIP.
- Ohne die Engines funktioniert der Rest der Suite genauso; nur Cabra Beats kann keine Musik erzeugen.
- Geklonte Stimme (RVC) ist nicht enthalten. Für Windows noch nicht verfügbar.
- Vollständige Anleitung: [docs/CABRA-BEATS.md](docs/CABRA-BEATS.md) (auf Spanisch).

</details>

<details>
<summary><h2>Status nach Plattform</h2></summary>

| Plattform | Version | Status |
|---|---|---|
| macOS Apple Silicon | 1.1.0 (stabil) | Installation, Update von 1.0.0 und Deinstallation in isolierten Konten getestet (macOS 26.4.1, Mac mini M4). Cabra Beats: Installation der Engines getestet und Musikerzeugung von Anfang bis Ende bestätigt (29.11.2026). Am 14.12.2026 erneut mit einem kompletten Song bestätigt (Text, Gemini-Stimme und Mix). |
| Windows x64 | 1.0.0-RC3 | Installiert und funktionsfähig unter Windows 10/11 (64 Bit). Cabra Beats ist in der Windows-Version noch nicht enthalten. |

</details>

<details>
<summary><h2>Download prüfen (SHA-256)</h2></summary>

```
macOS 1.1.0   d2c82924f4bd586acc4e3a0da92e5c312cd9dd2f1985875ad1246ea6ada9be70
Windows RC3   6eccc2decd5dc41fdc57805f102a4f37aa0fde71e22d7ab7814c0a40ea94da24
```

So prüfst du sie: [Integrität prüfen](docs/VERIFICAR-INTEGRIDAD.md) (auf Spanisch).

</details>

<details>
<summary><h2>Frühere Versionen</h2></summary>

| Version | Hinweis | SHA-256 |
|---|---|---|
| [macOS 1.0.0](https://github.com/maximiliano-olmos-developer/island-crew-downloads/releases/download/island-crew-suite-v1.0.0-macos-arm64/IslandCrewSuite-1.0.0-macos-arm64.zip) | Ohne Cabra Beats. Ersetzt durch 1.1.0. | `b9d6f1ed80d4bdfc…` |
| [Cabra Beats 1.0.0 (separat)](https://github.com/maximiliano-olmos-developer/island-crew-downloads/releases/download/island-crew-cabra-beats-v1.0.0-macos-arm64/IslandCrewSuite-CabraBeats-1.0.0-macos-arm64.zip) | Nicht mehr nötig: 1.1.0 enthält es. | `dd054defcf2ce4c0…` |

</details>

<details>
<summary><h2>Dokumentation</h2></summary>

| Thema | Mac | Windows |
|---|---|---|
| Installation | [Anleitung](docs/INSTALACION.md) · [Cabra Beats](docs/CABRA-BEATS.md) | [Anleitung](docs/README-INSTALACION-WINDOWS.md) · [Benutzerhandbuch](docs/GUIA-USUARIO-WINDOWS.md) |
| FAQ | [FAQ](docs/FAQ.md) | [FAQ](docs/FAQ-WINDOWS.md) |
| Neuigkeiten | [1.1.0](v1.1.0/RELEASE-NOTES.md) | [RC3](v1.0.0-rc3-windows/RELEASE-NOTES.md) |

Für beide Plattformen: [Voraussetzungen](docs/REQUISITOS-Y-COMPATIBILIDAD.md) · [Sicherungen](docs/COPIAS-DE-SEGURIDAD.md) · [Aktualisieren](docs/ACTUALIZACION.md) · [Deinstallieren](docs/DESINSTALACION.md) · [Bekannte Einschränkungen](docs/LIMITACIONES-CONOCIDAS.md) · [Datenschutz](docs/PRIVACIDAD.md) · [Lizenzen und Hinweise](docs/LICENCIAS-Y-AVISOS.md) (Dokumente auf Spanisch)

</details>

<details>
<summary><h2>Brauchst du Hilfe?</h2></summary>

Sieh zuerst in die Dokumentation und die FAQ. Wenn du dann noch nicht weiterkommst, schreib an **hola@islandcrew.es** mit deinem System und dem, was passiert ist.

</details>

<p align="center">
  Software von Maximiliano Olmos Sánchez für Island Crew Marketing. Alle Rechte vorbehalten; die freie Nutzung wird über die kostenlose Lizenz gewährt.
</p>
