<p align="center"><b>你的岛屿。你的工作流。你的团队。</b></p>

<p align="center">
菜单、帖子、广告和 AI 音乐的控制中心。一切集中在一处，运行在你自己的电脑上。
</p>

---

## 下载

<table>
<tr>
<td width="50%" align="center" valign="top">

### 🍎 macOS

**版本 1.1.0（稳定版）** · 内含 Cabra Beats<br>
搭载 Apple 芯片的 Mac（M1 或更新）

**[⬇️ 下载 ZIP · 75.1 MB](https://github.com/maximiliano-olmos-developer/island-crew-downloads/releases/download/island-crew-suite-v1.1.0-macos-arm64/IslandCrewSuite-1.1.0-macos-arm64.zip)**

<sub>指南：[安装](docs/INSTALACION.md) · [常见问题](docs/FAQ.md)（西班牙语）</sub>

</td>
<td width="50%" align="center" valign="top">

### 🪟 Windows

**版本 1.0.0-RC3** · 可在 Windows 上运行 · 不含 Cabra Beats<br>
Windows 10/11（64 位）

**[⬇️ 下载 EXE · 28.4 MB](https://github.com/maximiliano-olmos-developer/island-crew-downloads/releases/download/island-crew-suite-v1.0.0-rc3-windows-x64/IslandCrewSuite-Setup-1.0.0-RC3-win-x64.exe)**

<sub>指南：[安装](docs/README-INSTALACION-WINDOWS.md) · [常见问题](docs/FAQ-WINDOWS.md)（西班牙语）</sub>

</td>
</tr>
</table>

> [!IMPORTANT]
> **稳定版，可直接分发。** Mac 版（1.1.0）的安装、升级和卸载均已测试，Cabra Beats 可从头到尾生成完整歌曲。Windows 版（1.0.0-RC3）已安装并可在 Windows 10/11（64 位）上正常运行。实际的系统要求与限制见下方的“各平台状态”。

> [!NOTE]
> **1.1.0 新功能：** Cabra Beats（AI 音乐）现已内置在 Mac 版套件中。所有版本：[Releases](https://github.com/maximiliano-olmos-developer/island-crew-downloads/releases)。

---

## 三步开始

| 1️⃣ | 2️⃣ | 3️⃣ |
|:---:|:---:|:---:|
| **下载**<br>ZIP（Mac）或 EXE（Windows） | **打开安装程序**<br>Mac：双击 *Instalar Island Crew Suite* | **粘贴免费许可证**<br>在向导第 3 步 |

> [!TIP]
> 在 Mac 上，安装程序最后会询问是否下载 Cabra Beats 引擎（约 20 GB）。你也可以以后再下载。详见下方“安装”。

---

## 包含内容

```mermaid
flowchart LR
  CC["🧭 控制中心"]:::centro --> CV["🍽️ Carta Viva"]:::carta
  CC --> CS["📣 Cabra Social"]:::social
  CC --> CB["🎵 Cabra Beats"]:::musica
  classDef centro fill:#1F3A93,stroke:#0F1F5C,color:#fff
  classDef carta fill:#2EA44F,stroke:#1B6B33,color:#fff
  classDef social fill:#0A84FF,stroke:#0757A8,color:#fff
  classDef musica fill:#F5B84A,stroke:#B07A10,color:#14100b
```

| | 程序 | 用途 |
|:---:|---|---|
| 🧭 | **控制中心** | 启动器和仪表盘，用来打开并监控其他程序。 |
| 🍽️ | **Carta Viva** | 交互式数字菜单，每道菜一段视频，并附二维码。 |
| 📣 | **Cabra Social** | 帖子、内容日历和广告。 |
| 🎵 | **Cabra Beats** | AI 音乐：歌曲与广告曲、封面、歌词视频及 YouTube 上传准备。**已包含在 Mac 1.1.0 版本中。** |

---

<p align="center">
  <b>🆓 免费</b> &nbsp;·&nbsp; <b>🚫 无需注册</b> &nbsp;·&nbsp; <b>🔒 无遥测</b> &nbsp;·&nbsp; <b>💻 数据留在你的电脑上</b>
</p>


<details open>
<summary><h2>截图</h2></summary>

<table>
<tr>
<td width="50%" align="center"><img src="assets/screenshots/carta-viva.png" alt="Carta Viva"><br><b>Carta Viva</b><br><sub>每道菜一段视频和二维码菜单</sub></td>
<td width="50%" align="center"><img src="assets/screenshots/cabra-beats.png" alt="Cabra Beats"><br><b>Cabra Beats</b><br><sub>AI 音乐面板</sub></td>
</tr>
<tr>
<td width="50%" align="center"><img src="assets/screenshots/publicaciones.png" alt="Cabra Social"><br><b>Cabra Social · 帖子</b><br><sub>可直接发布的内容日历</sub></td>
<td width="50%" align="center"><img src="assets/screenshots/anuncios.png" alt="Cabra Social"><br><b>Cabra Social · 广告</b><br><sub>各种格式的广告</sub></td>
</tr>
</table>

</details>

<details>
<summary><h2>安装</h2></summary>

### 🍎 macOS

1. 下载 ZIP，并（可选）校验其 SHA-256。
2. 双击解压。
3. 双击解压后文件夹中的 **Instalar Island Crew Suite** 应用。它已由 Apple 签名并公证，因此无需右键点击。如果 macOS 询问是否要打开，请点击 **打开**。不要把它移出该文件夹：它需要旁边的文件。
4. 按照向导操作，并在第 3 步粘贴免费许可证。
5. 最后，安装程序会询问是否 **现在下载 Cabra Beats 引擎**。你也可以以后用 `Instalar-Motores-Cabra-Beats.command` 下载。

### 🪟 Windows (RC3)

1. 下载安装程序并校验其 SHA-256。
2. 双击运行。如果 Windows 提示无法识别的应用，是因为它未签名；只有在哈希值一致且从本仓库下载时才运行。
3. 它会为你的用户安装，无需管理员权限。如果缺少 Visual C++ Redistributable，安装程序会提示你。

</details>

<details>
<summary><h2>🎵 Cabra Beats</h2></summary>

- 搭载 Apple 芯片的 Mac、**16 GB 内存**，以及 APFS 或“Mac OS 扩展”磁盘上 **30 GB 可用空间**（不支持 exFAT/FAT/NTFS）。
- 音乐和人声引擎（约 20 GB）**从其官方网站下载**，不包含在 ZIP 中。
- 没有引擎时，套件其余部分照常运行；只是 Cabra Beats 无法生成音乐。
- 不包含声音克隆（RVC）。Windows 版暂不提供。
- 完整指南：[docs/CABRA-BEATS.md](docs/CABRA-BEATS.md)（西班牙语）。

</details>

<details>
<summary><h2>各平台状态</h2></summary>

| 平台 | 版本 | 状态 |
|---|---|---|
| macOS Apple Silicon | 1.1.0（稳定版） | 已在隔离账户中测试安装、从 1.0.0 升级和卸载（macOS 26.4.1，Mac mini M4）。Cabra Beats：引擎安装已测试，从头到尾的音乐生成已确认（2026-11-29）。2026-12-14 已用一首完整歌曲（歌词、Gemini 人声和混音）再次验证。 |
| Windows x64 | 1.0.0-RC3 | 已在 Windows 10/11（64 位）上安装并正常运行。Windows 版暂不含 Cabra Beats。 |

</details>

<details>
<summary><h2>校验你的下载（SHA-256）</h2></summary>

```
macOS 1.1.0   d2c82924f4bd586acc4e3a0da92e5c312cd9dd2f1985875ad1246ea6ada9be70
Windows RC3   6eccc2decd5dc41fdc57805f102a4f37aa0fde71e22d7ab7814c0a40ea94da24
```

校验方法：[校验完整性](docs/VERIFICAR-INTEGRIDAD.md)（西班牙语）。

</details>

<details>
<summary><h2>历史版本</h2></summary>

| 版本 | 说明 | SHA-256 |
|---|---|---|
| [macOS 1.0.0](https://github.com/maximiliano-olmos-developer/island-crew-downloads/releases/download/island-crew-suite-v1.0.0-macos-arm64/IslandCrewSuite-1.0.0-macos-arm64.zip) | 不含 Cabra Beats。已被 1.1.0 取代。 | `b9d6f1ed80d4bdfc…` |
| [Cabra Beats 1.0.0（单独）](https://github.com/maximiliano-olmos-developer/island-crew-downloads/releases/download/island-crew-cabra-beats-v1.0.0-macos-arm64/IslandCrewSuite-CabraBeats-1.0.0-macos-arm64.zip) | 已不再需要：1.1.0 已包含。 | `dd054defcf2ce4c0…` |

</details>

<details>
<summary><h2>文档</h2></summary>

| 主题 | Mac | Windows |
|---|---|---|
| 安装 | [指南](docs/INSTALACION.md) · [Cabra Beats](docs/CABRA-BEATS.md) | [指南](docs/README-INSTALACION-WINDOWS.md) · [用户指南](docs/GUIA-USUARIO-WINDOWS.md) |
| 常见问题 | [FAQ](docs/FAQ.md) | [FAQ](docs/FAQ-WINDOWS.md) |
| 更新内容 | [1.1.0](v1.1.0/RELEASE-NOTES.md) | [RC3](v1.0.0-rc3-windows/RELEASE-NOTES.md) |

两个平台通用：[系统要求](docs/REQUISITOS-Y-COMPATIBILIDAD.md) · [备份](docs/COPIAS-DE-SEGURIDAD.md) · [更新](docs/ACTUALIZACION.md) · [卸载](docs/DESINSTALACION.md) · [已知限制](docs/LIMITACIONES-CONOCIDAS.md) · [隐私](docs/PRIVACIDAD.md) · [许可与声明](docs/LICENCIAS-Y-AVISOS.md)（文档为西班牙语）

</details>

<details>
<summary><h2>需要帮助？</h2></summary>

请先查看文档和常见问题。如果仍然无法解决，请写信至 **hola@islandcrew.es**，说明你的系统和遇到的情况。

</details>

<p align="center">
  Maximiliano Olmos Sánchez 为 Island Crew Marketing 开发的软件。 保留所有权利；通过免费许可证授予免费使用权。
</p>
