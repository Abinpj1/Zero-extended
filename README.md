<a id="top"></a>

<div align="center">

<h1>⚡ Zero Extended</h1>
<p><strong>Fast. Private. Uncompromised.</strong></p>
<p>A lightweight, liquid-glass Android browser built for speed, built-in ad & tracker blocking, multi-threaded media downloads, and distraction-free streaming.</p>

<p>
<a href="https://github.com/Abinpj1/Zero-extended/releases/latest"><img src="https://img.shields.io/badge/Download-Latest%20APK-000000?style=for-the-badge&logo=android&logoColor=white" alt="Download Latest APK"></a>&nbsp;
<a href="https://t.me/zero_browser_ex"><img src="https://img.shields.io/badge/Telegram-@zero__browser__ex-26A5E4?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a>
</p>

<p>
<img src="https://img.shields.io/badge/Android-7.0%2B-30D158?style=flat-square&labelColor=1C1C1E&logo=android&logoColor=white" alt="Android 7.0+">&nbsp;&nbsp;
<a href="https://github.com/Abinpj1/Zero-extended/stargazers"><img src="https://badgen.net/github/stars/Abinpj1/Zero-extended?color=FF9F0A&labelColor=1C1C1E&icon=github" alt="Stars"></a>&nbsp;&nbsp;
<a href="https://github.com/Abinpj1/Zero-extended/actions"><img src="https://img.shields.io/github/actions/workflow/status/Abinpj1/Zero-extended/build.yml?style=flat-square&color=30D158&labelColor=1C1C1E&logo=github&label=Build" alt="Build Status"></a>&nbsp;&nbsp;
<img src="https://img.shields.io/badge/License-GPL%20v3-BF5AF2?style=flat-square&labelColor=1C1C1E" alt="GPL v3">
</p>

<sub>⭐ Star this repo if you enjoy using Zero Extended — join <a href="https://t.me/zero_browser_ex">@zero_browser_ex</a> for updates and builds.</sub>
</div>

<br>

> **Zero Extended** is fully open source and built transparently via GitHub Actions. It renders the web locally on your device; how external websites handle your data is governed by each site's own privacy policy. Please use the browser and its built-in downloader responsibly in accordance with applicable laws and site terms.

<br>

## ✨ Highlights

| Module | What it does |
|---|---|
| **🪟 Liquid Glass UI** | Translucent floating toolbars, layered cards, customizable transparency, dark mode for websites, and tactile haptics |
| **🛡️ Zero Shield** | Blocks ads, trackers, and popups using EasyList, EasyPrivacy, uBlock Origin, AdGuard, StevenBlack, and Peter Lowe lists plus YouTube ad skipping |
| **⚡ Multi-Part Downloader** | Splits files into **4–48 parts** across **2–16 parallel connections** with resume support, HLS (AES-128), DASH, and yt-dlp + FFmpeg integration |
| **🎬 Zero Player** | Built-in media player with swipe gestures (seek, brightness, volume), 0.25x–3x speed, screen lock, PiP, background play, and floating media dock |
| **🔒 Device-Locked Privacy** | Biometric/PIN lock for Private Tabs and Adult-Content Filter, plus strict third-party cookie blocking |
| **🌐 Power Browsing** | Reader mode, desktop mode, data saver, long screenshots, 7 toggleable gestures, 7 search engines, and customizable menus |

<br>

## 📥 Get the APK

1. Open the **[Actions](https://github.com/Abinpj1/Zero-extended/actions)** tab on this repository.
2. Select the latest green **Build APK** workflow run.
3. Scroll down to **Artifacts** and download **`Zero-Extended-APK`**.

<br>

## 🛠️ Build from Source

Requires **JDK 17** and **Android SDK 35**:

```bash
git clone [https://github.com/Abinpj1/Zero-extended.git](https://github.com/Abinpj1/Zero-extended.git)
cd Zero-extended
./gradlew assembleDebug
