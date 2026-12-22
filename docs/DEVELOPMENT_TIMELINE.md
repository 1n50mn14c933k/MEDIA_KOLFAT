# MEDIA KOLFAT | Development Timeline

**Updated:** December 22, 2026. Public milestones and verified testing scope; future priorities are not release promises.

## Windows — Stable

| Date | Version | Milestone |
|---|---|---|
| 2026-09-10 | [1.0.0](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v1.0.0) | Initial Windows release, media browsing and date-based organization |
| 2026-09-11 | [1.2.0](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v1.2.0) | Persian language and RTL refinements |
| 2026-09-17 | [1.4.0](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v1.4.0) | Duplicate Finder and computer scanning |
| 2026-10-01 | [1.6.0](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v1.6.0) | Guided/Advanced modes, MOVE, reports and activity history |
| 2026-10-19 | [1.8.0](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v1.8.0) | COPY/MOVE safeguards, pause/resume/cancel and progress |
| 2026-10-27 | [2.0.0 Stable](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.0.0) | Microsoft Store 2.0.0.0 and standalone Windows EXE |
| **2026-11-19** | **[2.5.0 Stable](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0)** | Smarter Guided discovery, Timeline, Advanced Search, Smart Batch Renaming, redesigned Settings and offline HTML reporting |

## Linux — Stable 2.5.0

| Time | Milestone | Verification |
|---|---|---|
| October 2026 | .NET 10/Avalonia Linux port | Native Linux GUI launched under WSLg |
| October 2026 | Secure filesystem boundary | Contained-handle COPY, safe source retention, symlink and traversal checks |
| October 2026 | Beta 2.1–2.2 | EXIF correctness, Linux case-sensitive indexing, manual and indexed COPY, collision/cancellation tests |
| October 2026 | Beta 2.3 | Native Ubuntu 26.04.1 GUI startup and Guided COPY of **101 sample photos**, with report |
| **2026-10-28** | **[2.4.0 Public Beta](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.4.0-linux-beta)** | AppImage and SHA-256 checksum available, **49 focused tests passed / 0 failed** in reported validation; WSLg startup passed |
| **2026-12-07** | **[2.5.0 Stable](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0-linux)** | DEB, RPM, pacman and AppImage; Windows feature alignment, Advanced MOVE, verified on Debian 13, Fedora 44 and Arch Linux |

**Historical testing boundary:** Successful native Ubuntu COPY applies to an **earlier Beta**, not the 2.4.0 AppImage. The 2.4.0 AppImage has not been independently tested interactively on native Ubuntu 26.04 and remains experimental.

## macOS Apple Silicon — Stable 2.5.0

| Date | Version | Milestone |
|---|---|---|
| **2026-11-01** | **[2.4.0 Public Beta](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.4.0-macos-beta)** | Apple Silicon DMG and SHA-256 checksum published; unsigned/not notarized; COPY-only operation with MOVE disabled |
| **2026-12-22** | **[macOS 2.5.0 Stable](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/untagged-cbf8f55405b32df939b1)** | ARM64 DMG and checksum; native launch and manual COPY/MOVE verified on M3 Max/macOS 27.3; ad-hoc signed, not notarized |

Requires macOS 14+ on Apple Silicon (arm64); Intel Macs are not supported. The app is ad-hoc signed, not Apple-notarized. Avoid template-based Smart Batch Renaming; some automated native filesystem tests remain unresolved.

## Current priorities

- **Linux MOVE:** Available in Advanced Mode with safeguards in 2.5.0 Stable; continue validating filesystem safety.
- **Linux compatibility:** Expand distribution testing; current requirements are x86_64, glibc 2.38+ and X11/XWayland.
- **Windows:** Maintain stable 2.5.0 and respond to user feedback without compromising existing releases.
- **macOS:** Maintain Stable 2.5.0, expand native filesystem validation and resolve template-based renaming.

## Distribution and support

- [Windows Stable 2.5.0](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0): EXE and Microsoft Store.
- [Linux Stable 2.5.0](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0-linux): DEB, RPM, pacman and AppImage with SHA-256 checksums.
- [macOS 2.5.0 Stable](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/untagged-cbf8f55405b32df939b1): DMG and checksum on GitHub; Apple Silicon only, macOS 14+.
- [Report bugs](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/issues): include OS, desktop environment, version, steps and sanitized errors. Keep independent backups of important media.

[Platform and download guide](PLATFORMS_AND_DOWNLOADS.md) · [README](../README.md) · [Roadmap](../ROADMAP.md) · [Product website](https://kolfat.app/en/Media_Kolfat/)
