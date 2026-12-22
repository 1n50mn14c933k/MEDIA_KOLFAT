# MEDIA KOLFAT | Platforms and official downloads

**Updated: December 22, 2026.** This guide describes public distribution channels and their known testing boundaries. It is not a compatibility guarantee.

> 🟠 **OFFICIAL DOWNLOADS ONLY:** Download MEDIA KOLFAT only from developer-listed official channels: the [Microsoft Store](https://apps.microsoft.com/detail/9p0x091t7mv4?ocid=webpdpshare) or the [MEDIA KOLFAT GitHub Releases](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases). Do not use third-party mirrors, repackaged installers, or GitHub-generated **Source code** archives as application installers.

## Availability by platform

| Platform | Status | Package | Source | Important limitation |
|---|---|---|---|---|
| **Windows x64** | **2.5.0 Stable** | GitHub EXE or Microsoft Store | [Windows 2.5.0 release](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0) / [Microsoft Store](https://apps.microsoft.com/detail/9p0x091t7mv4?ocid=webpdpshare) | GitHub EXE is unsigned; Advanced MOVE is opt-in |
| **Linux x64** | **2.5.0 Stable** | DEB, RPM, pacman, AppImage | [Linux Stable release](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0-linux) | Guided COPY and safeguarded Advanced MOVE; glibc 2.38+, X11/XWayland |
| **macOS Apple Silicon (M-series, arm64)** | **2.5.0 Stable** | DMG | [macOS 2.5.0 Stable](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/untagged-cbf8f55405b32df939b1) | macOS 14+; ad-hoc signed, not notarized; avoid template-based Smart Batch Renaming |
| **macOS Intel (x64)** | **Not targeted** | None | None | Not part of the planned macOS port |

Windows, Linux and macOS have **separate release tracks**, titles, tags, package files and release notes. A release on one operating system does not indicate availability on another. The main MEDIA KOLFAT application is **free forever**; nothing in this guide announces a paid subscription or a released PRO product.

## Windows x64 Stable

- **Microsoft Store:** [Official listing](https://apps.microsoft.com/detail/9p0x091t7mv4?ocid=webpdpshare). Store-managed updates apply to Store installations. The package version offered there may differ from the latest GitHub version.
- **GitHub EXE:** [MEDIA_KOLFAT_2.5.0_Setup.exe](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/download/v2.5.0/MEDIA_KOLFAT_2.5.0_Setup.exe) with [published SHA-256 checksum](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/download/v2.5.0/MEDIA_KOLFAT_2.5.0_SHA256.txt). Standalone EXE installations are updated by obtaining a newer **official Windows release**, not through Microsoft Store.

The GitHub EXE is currently **unsigned** and may display an unknown-publisher warning. **Do not disable Windows security protections** to install software. If the file's origin or checksum cannot be established, do not run it.

Optional Windows checksum calculation in PowerShell:

```powershell
Get-FileHash .\MEDIA_KOLFAT_2.5.0_Setup.exe -Algorithm SHA256
```

Compare the calculated hash to the checksum published alongside the **same release asset**. A checksum checks file integrity, but **does not independently authenticate the publisher**.

## Linux x64 Stable 2.5.0

Download the appropriate package and [SHA256SUMS](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/download/v2.5.0-linux/SHA256SUMS) from the [official release](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0-linux).

| Format | Download | Installation |
|---|---|---|
| Debian/Ubuntu | [DEB](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/download/v2.5.0-linux/media-kolfat_2.5.0-1_amd64.deb) | `sudo apt install ./media-kolfat_2.5.0-1_amd64.deb` |
| Fedora/RPM distributions | [RPM](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/download/v2.5.0-linux/media-kolfat-2.5.0-1.x86_64.rpm) | `sudo dnf install ./media-kolfat-2.5.0-1.x86_64.rpm` (use the appropriate package manager on other distributions) |
| Arch Linux | [pacman](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/download/v2.5.0-linux/media-kolfat-2.5.0-1-x86_64.pkg.tar.zst) | `sudo pacman -U ./media-kolfat-2.5.0-1-x86_64.pkg.tar.zst` |
| Portable | [AppImage](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/download/v2.5.0-linux/MEDIA_KOLFAT-2.5.0-linux-x86_64.AppImage) | `chmod +x MEDIA_KOLFAT-2.5.0-linux-x86_64.AppImage`, then execute it |

Before installing, verify the downloaded package against SHA256SUMS using `sha256sum --ignore-missing -c SHA256SUMS` in the download directory and confirm the intended file reports OK.

**Requirements:** x86_64, glibc 2.38+, X11 or XWayland. Native Wayland and ARM64 are not supported. The runtime is bundled; AppImage may require FUSE or the documented extraction fallback. The pacman package is unsigned; do not weaken package-manager security globally.

**Validation:** Debian 13, Fedora 44 and Arch Linux were verified, including AppImage on all three. Guided COPY and safeguarded Advanced MOVE are available. Keep independent backups. See the [release notes](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0-linux) for detailed requirements, installation and testing limitations.

## macOS Apple Silicon Stable 2.5.0

Requires macOS 14+ on Apple Silicon (arm64); Intel Macs are not supported. The app is ad-hoc signed, not Apple-notarized. Avoid template-based Smart Batch Renaming; some automated native filesystem tests remain unresolved.

- Download the [official DMG](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/download/untagged-cbf8f55405b32df939b1/MEDIA_KOLFAT_macOS_2.5.0_arm64.dmg) and [SHA-256 checksum](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/download/untagged-cbf8f55405b32df939b1/MEDIA_KOLFAT_macOS_2.5.0_arm64.dmg.sha256).
- In the download directory, run `shasum -a 256 -c MEDIA_KOLFAT_macOS_2.5.0_arm64.dmg.sha256` and confirm the result reports `OK`. Do not install if verification fails.
- Follow the [release notes](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/untagged-cbf8f55405b32df939b1) for installation. Do not disable system security protections.
- Guided COPY and Advanced MOVE are available. Native launch and manual COPY/MOVE were checked on an M3 Max running macOS 27.3; this is not universal compatibility or full automated filesystem validation. Keep independent backups. The .NET 10 runtime is bundled.

## Support and safety

- [Support and troubleshooting](../SUPPORT.md)
- [Report a public bug](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/issues/new/choose): include operating system, exact app version, installed package, reproduction steps and sanitized logs.
- [Privately report a suspected vulnerability](../SECURITY.md). Do not publish exploit details or private media.
- [Development timeline](DEVELOPMENT_TIMELINE.md) · [Roadmap](../ROADMAP.md) · [GitHub Releases](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases)
