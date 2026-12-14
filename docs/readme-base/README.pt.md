<p align="center"><b>A tua ilha. O teu fluxo de trabalho. A tua crew.</b></p>

<p align="center">
O teu centro de controlo para cartas, publicações, anúncios e música com IA. Tudo num só lugar, no teu próprio computador.
</p>

---

## Descarregar

<table>
<tr>
<td width="50%" align="center" valign="top">

### 🍎 macOS

**Versão 1.1.0 (estável)** · inclui o Cabra Beats<br>
Mac com chip Apple (M1 ou posterior)

**[⬇️ Descarregar o ZIP · 75,1 MB](https://github.com/maximiliano-olmos-developer/island-crew-downloads/releases/download/island-crew-suite-v1.1.0-macos-arm64/IslandCrewSuite-1.1.0-macos-arm64.zip)**

<sub>Guia: [instalação](docs/INSTALACION.md) · [FAQ](docs/FAQ.md) (em espanhol)</sub>

</td>
<td width="50%" align="center" valign="top">

### 🪟 Windows

**Versão 1.0.0-RC3** · funciona no Windows · sem Cabra Beats<br>
Windows 10/11 (64 bits)

**[⬇️ Descarregar o EXE · 28,4 MB](https://github.com/maximiliano-olmos-developer/island-crew-downloads/releases/download/island-crew-suite-v1.0.0-rc3-windows-x64/IslandCrewSuite-Setup-1.0.0-RC3-win-x64.exe)**

<sub>Guia: [instalação](docs/README-INSTALACION-WINDOWS.md) · [FAQ](docs/FAQ-WINDOWS.md) (em espanhol)</sub>

</td>
</tr>
</table>

> [!IMPORTANT]
> **Versão estável, pronta para distribuir.** No Mac (1.1.0), a instalação, a atualização e a desinstalação estão testadas, e o Cabra Beats cria canções completas do início ao fim. A versão para Windows (1.0.0-RC3) está instalada e a funcionar no Windows 10/11 (64 bits). Os requisitos e limites reais estão mais abaixo, em «Estado por plataforma».

> [!NOTE]
> **Novidade da 1.1.0:** o Cabra Beats (música com IA) já vem dentro da suite para Mac. Todas as versões: [Releases](https://github.com/maximiliano-olmos-developer/island-crew-downloads/releases).

---

## Começa em 3 passos

| 1️⃣ | 2️⃣ | 3️⃣ |
|:---:|:---:|:---:|
| **Descarrega**<br>o ZIP (Mac) ou o EXE (Windows) | **Abre o instalador**<br>Mac: duplo clique em *Instalar Island Crew Suite* | **Cola a licença gratuita**<br>no passo 3 do assistente |

> [!TIP]
> No Mac, o instalador oferece no fim descarregar os motores do Cabra Beats (cerca de 20 GB). Podes fazê-lo mais tarde. Mais detalhes abaixo, em «Instalação».

---

## O que inclui

```mermaid
flowchart LR
  CC["🧭 Centro de controlo"]:::centro --> CV["🍽️ Carta Viva"]:::carta
  CC --> CS["📣 Cabra Social"]:::social
  CC --> CB["🎵 Cabra Beats"]:::musica
  classDef centro fill:#1F3A93,stroke:#0F1F5C,color:#fff
  classDef carta fill:#2EA44F,stroke:#1B6B33,color:#fff
  classDef social fill:#0A84FF,stroke:#0757A8,color:#fff
  classDef musica fill:#F5B84A,stroke:#B07A10,color:#14100b
```

| | Programa | Para que serve |
|:---:|---|---|
| 🧭 | **Centro de controlo** | Lançador e painel a partir do qual abres e vigias os outros programas. |
| 🍽️ | **Carta Viva** | Cartas digitais interativas com um vídeo por prato e código QR. |
| 📣 | **Cabra Social** | Publicações, calendário de conteúdos e anúncios. |
| 🎵 | **Cabra Beats** | Música com IA: canções e jingles, capas, vídeos com letra e preparação da subida ao YouTube. **Incluído na versão 1.1.0 para Mac.** |

---

<p align="center">
  <b>🆓 Gratuito</b> &nbsp;·&nbsp; <b>🚫 Sem registo</b> &nbsp;·&nbsp; <b>🔒 Sem telemetria</b> &nbsp;·&nbsp; <b>💻 Os teus dados ficam no teu computador</b>
</p>


<details open>
<summary><h2>Capturas de ecrã</h2></summary>

<table>
<tr>
<td width="50%" align="center"><img src="assets/screenshots/carta-viva.png" alt="Carta Viva"><br><b>Carta Viva</b><br><sub>Um vídeo por prato e carta com QR</sub></td>
<td width="50%" align="center"><img src="assets/screenshots/cabra-beats.png" alt="Cabra Beats"><br><b>Cabra Beats</b><br><sub>Painel de música com IA</sub></td>
</tr>
<tr>
<td width="50%" align="center"><img src="assets/screenshots/publicaciones.png" alt="Cabra Social"><br><b>Cabra Social · Publicações</b><br><sub>Calendário de conteúdos pronto a publicar</sub></td>
<td width="50%" align="center"><img src="assets/screenshots/anuncios.png" alt="Cabra Social"><br><b>Cabra Social · Anúncios</b><br><sub>Anúncios em todos os formatos</sub></td>
</tr>
</table>

</details>

<details>
<summary><h2>Instalação</h2></summary>

### 🍎 macOS

1. Descarrega o ZIP e (opcionalmente) verifica o seu SHA-256.
2. Faz duplo clique para o descomprimir.
3. Faz duplo clique em **Instalar Island Crew Suite**, a app que está na pasta descomprimida. Está assinada e notarizada pela Apple, por isso não é preciso clique direito. Se o macOS perguntar se queres abri-la, clica em **Abrir**. Não a tires da pasta: precisa dos ficheiros que estão ao lado.
4. Segue o assistente e cola a licença gratuita no passo 3.
5. No fim, o instalador pergunta se queres **descarregar agora os motores do Cabra Beats**. Podes deixá-lo para mais tarde com `Instalar-Motores-Cabra-Beats.command`.

### 🪟 Windows (RC3)

1. Descarrega o instalador e verifica o seu SHA-256.
2. Faz duplo clique. Se o Windows avisar de uma aplicação não reconhecida é porque não está assinada; executa-a só se o hash coincidir e a tiveres descarregado deste repositório.
3. Instala-se para o teu utilizador, sem permissões de administrador. Se faltar o Visual C++ Redistributable, o instalador avisa-te.

</details>

<details>
<summary><h2>🎵 Cabra Beats</h2></summary>

- Mac com chip Apple, **16 GB de memória** e **30 GB livres** num disco APFS ou «Mac OS Plus» (não exFAT/FAT/NTFS).
- Os motores de música e voz (cerca de 20 GB) são **descarregados dos sites oficiais**; não vêm dentro do ZIP.
- Sem os motores, o resto da suite funciona igual; só o Cabra Beats não consegue gerar música.
- Não inclui a voz clonada (RVC). Ainda não existe para Windows.
- Guia completo: [docs/CABRA-BEATS.md](docs/CABRA-BEATS.md) (em espanhol).

</details>

<details>
<summary><h2>Estado por plataforma</h2></summary>

| Plataforma | Versão | Estado |
|---|---|---|
| macOS Apple Silicon | 1.1.0 (estável) | Instalação, atualização a partir da 1.0.0 e desinstalação testadas em contas isoladas (macOS 26.4.1, Mac mini M4). Cabra Beats: instalação dos motores testada e geração de música do início ao fim confirmada (29-11-2026). Verificada de novo a 14-12-2026 com uma canção completa (letra, voz do Gemini e mistura). |
| Windows x64 | 1.0.0-RC3 | Instalada e a funcionar no Windows 10/11 (64 bits). O Cabra Beats ainda não está na versão para Windows. |

</details>

<details>
<summary><h2>Verifica a tua descarga (SHA-256)</h2></summary>

```
macOS 1.1.0   d2c82924f4bd586acc4e3a0da92e5c312cd9dd2f1985875ad1246ea6ada9be70
Windows RC3   6eccc2decd5dc41fdc57805f102a4f37aa0fde71e22d7ab7814c0a40ea94da24
```

Como verificar: [Verificar a integridade](docs/VERIFICAR-INTEGRIDAD.md) (em espanhol).

</details>

<details>
<summary><h2>Versões anteriores</h2></summary>

| Versão | Nota | SHA-256 |
|---|---|---|
| [macOS 1.0.0](https://github.com/maximiliano-olmos-developer/island-crew-downloads/releases/download/island-crew-suite-v1.0.0-macos-arm64/IslandCrewSuite-1.0.0-macos-arm64.zip) | Sem Cabra Beats. Substituída pela 1.1.0. | `b9d6f1ed80d4bdfc…` |
| [Cabra Beats 1.0.0 (à parte)](https://github.com/maximiliano-olmos-developer/island-crew-downloads/releases/download/island-crew-cabra-beats-v1.0.0-macos-arm64/IslandCrewSuite-CabraBeats-1.0.0-macos-arm64.zip) | Já não é necessário: a 1.1.0 inclui-o. | `dd054defcf2ce4c0…` |

</details>

<details>
<summary><h2>Documentação</h2></summary>

| Tema | Mac | Windows |
|---|---|---|
| Instalação | [Guia](docs/INSTALACION.md) · [Cabra Beats](docs/CABRA-BEATS.md) | [Guia](docs/README-INSTALACION-WINDOWS.md) · [Guia do utilizador](docs/GUIA-USUARIO-WINDOWS.md) |
| FAQ | [FAQ](docs/FAQ.md) | [FAQ](docs/FAQ-WINDOWS.md) |
| Novidades | [1.1.0](v1.1.0/RELEASE-NOTES.md) | [RC3](v1.0.0-rc3-windows/RELEASE-NOTES.md) |

Para ambas as plataformas: [Requisitos](docs/REQUISITOS-Y-COMPATIBILIDAD.md) · [Cópias de segurança](docs/COPIAS-DE-SEGURIDAD.md) · [Atualizar](docs/ACTUALIZACION.md) · [Desinstalar](docs/DESINSTALACION.md) · [Limitações conhecidas](docs/LIMITACIONES-CONOCIDAS.md) · [Privacidade](docs/PRIVACIDAD.md) · [Licenças e avisos](docs/LICENCIAS-Y-AVISOS.md) (documentos em espanhol)

</details>

<details>
<summary><h2>Precisas de ajuda?</h2></summary>

Consulta primeiro a documentação e as FAQ. Se mesmo assim ficares bloqueado, escreve para **hola@islandcrew.es** com o teu sistema e o que aconteceu.

</details>

<p align="center">
  Software de Maximiliano Olmos Sánchez para a Island Crew Marketing. Todos os direitos reservados; o uso gratuito é concedido através da licença gratuita.
</p>
