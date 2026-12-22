# MEDIA KOLFAT Public Roadmap

**Updated: 2026-12-22.** This is a directional, public-facing roadmap. Items may change; unreleased capabilities are not commitments.

## Current release status

- **Windows x64:** [2.5.0 Stable](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0), published November 19, 2026. The official GitHub release provides a standalone EXE and SHA-256 checksum. [Microsoft Store listing](https://apps.microsoft.com/detail/9p0x091t7mv4?ocid=webpdpshare); Store version/publication status should be verified separately.
- **Linux x86_64:** [2.5.0 Stable](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0-linux), published December 7, 2026. DEB, RPM, pacman and AppImage packages with SHA-256 checksums; verified on Debian 13, Fedora 44 and Arch Linux.
- **macOS Apple Silicon (arm64):** [macOS 2.5.0 Stable](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/untagged-cbf8f55405b32df939b1), published December 22, 2026. DMG and SHA-256 checksum. Requires macOS 14+ on Apple Silicon (arm64); Intel Macs are not supported. The app is ad-hoc signed, not Apple-notarized. Avoid template-based Smart Batch Renaming; some automated native filesystem tests remain unresolved.

**MEDIA KOLFAT is free forever.** There is no paid edition announced or available. Do not describe a future PRO edition as an active commitment.

## Delivered in 2.5.0

- Smarter Guided Mode: read-only computer discovery, automatic folder recommendations, simplified scans, and Show All Folders fallback.
- Timeline by year/month/day with Unknown Dates.
- Advanced Search with combined folder, date and media filters.
- Smart Batch Renaming and improved pattern selection.
- Redesigned Settings grouped into six categories.
- Guided COPY and safeguarded Advanced MOVE on Windows, Linux and macOS (see platform-specific limitations).
- Offline HTML organization reports, factual TXT, and existing JSON/CSV export options where supported.
- Navigation, language and interface refinements (English, Persian RTL, German and Spanish).

See [the 2.5.0 changelog](CHANGELOG.md) and [Windows](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0) / [Linux](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0-linux) / [macOS](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/untagged-cbf8f55405b32df939b1) release pages for published changes. Template-based Smart Batch Renaming is not recommended on macOS.

## Ongoing priorities

- Maintain Windows, Linux and macOS 2.5.0 stability, accessible Guided Mode, larger-library reliability, and safe COPY/MOVE behavior.
- Expand Linux distribution compatibility testing and expand native macOS compatibility and filesystem testing.
- Continue verifying macOS MOVE safeguards and resolve the known template-based Smart Batch Renaming issue.
- Prioritize reproducible user bugs, accurate localized guides, packaging and compatibility testing.
- Explore further backup verification, undo/restore and media discovery enhancements without promising dates or specific behavior.

## Distribution and limitations

Only official [Microsoft Store](https://apps.microsoft.com/detail/9p0x091t7mv4?ocid=webpdpshare) and [GitHub Releases](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases) channels should be trusted. The GitHub Windows EXE is not Store-signed and does not receive Store auto-updates; Linux and macOS packages have platform-specific installation and security limitations. Keep independent backups of valuable media.

See [platform/download guide](docs/PLATFORMS_AND_DOWNLOADS.md), [development timeline](docs/DEVELOPMENT_TIMELINE.md), and [support](SUPPORT.md).
