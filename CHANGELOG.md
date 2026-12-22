# MEDIA KOLFAT Changelog

All notable public production changes to MEDIA KOLFAT are documented here.

This changelog covers public product releases. Internal development builds, private engineering changes and security-sensitive implementation details are not listed.

Public GitHub releases use `MAJOR.MINOR.PATCH` versioning. Microsoft Store packages use the Windows four-part version format, for example `2.0.0.0`.

## [Unreleased]

Future production changes will be documented here before publication. **MEDIA KOLFAT remains free forever.**

## [2.5.0-macos] — 2026-12-22 (macOS Apple Silicon Stable)

- First macOS Stable release, distributed as an ARM64 DMG with SHA-256 checksum and bundled .NET 10 runtime.
- Smarter Guided discovery, Timeline, Advanced Search, redesigned Settings, improved navigation and offline HTML/TXT reports.
- Supports Guided COPY and Advanced MOVE; native launch and manual COPY/MOVE verified on M3 Max running macOS 27.3.
- English, German, Spanish and Persian (RTL).
- Requires macOS 14+ on Apple Silicon (arm64); Intel Macs are not supported. The app is ad-hoc signed, not Apple-notarized. Avoid template-based Smart Batch Renaming; some automated native filesystem tests remain unresolved.

[macOS 2.5.0 Stable](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/untagged-cbf8f55405b32df939b1) · [Platform guide](docs/PLATFORMS_AND_DOWNLOADS.md)

## [2.5.0-linux] — 2026-12-07 (Linux Stable)

- First Linux Stable release, with Guided and Advanced functionality aligned with Windows 2.5.0.
- Smarter discovery, Timeline, Advanced Search, Smart Batch Renaming, redesigned Settings, HTML/TXT reports and improved navigation.
- Guided COPY and safeguarded Advanced MOVE are available; Browse Library advances to Plan Organization after confirmation.
- Four x86_64 package formats: DEB, RPM, pacman and AppImage, with SHA-256 checksums.
- Verified on clean Debian 13, Fedora 44 and Arch Linux installations; X11/XWayland, glibc 2.38+ required.
- Published validation: 942 automated tests passed (9 environment skips), 98 additional acceptance checks and 383 release-gate checks passed.

[Linux 2.5.0 Stable release](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0-linux) · [Platform guide](docs/PLATFORMS_AND_DOWNLOADS.md)

## [2.5.0] — 2026-11-19 (Windows Stable)

**Platform:** Windows x64 · **GitHub version:** `v2.5.0` · **Price:** Free

### New and improved
- Smarter Guided Mode with automatic folder recommendations, simpler scans and improved browsing
- Timeline browsing by year, month and day, including Unknown Dates
- Advanced Search with combinable folder, date and media filters
- Smart Batch Renaming and improved naming-pattern controls
- Redesigned Settings organized into six categories
- Safer COPY/MOVE workflows, improved readiness feedback and Windows Advanced MOVE safeguards
- Readable offline HTML organization reports alongside TXT and existing JSON/CSV options
- Navigation, usability and localization refinements for English, Persian (RTL), German and Spanish

### Distribution
- [Windows 2.5.0 EXE installer](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/download/v2.5.0/MEDIA_KOLFAT_2.5.0_Setup.exe) · [SHA-256 checksum](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/download/v2.5.0/MEDIA_KOLFAT_2.5.0_SHA256.txt)
- [Official Windows 2.5.0 release notes](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0)
- [Microsoft Store listing](https://apps.microsoft.com/detail/9p0x091t7mv4?ocid=webpdpshare) (Store package version may differ)

---

## [2.4.0-linux-beta] — 2026-10-28 (Linux Public Beta)

**Linux x64 AppImage release**, separate from Windows Stable. Official GitHub release contains the AppImage and checksum only. **MOVE disabled**; COPY retains original files. Reported 49 focused tests passed and WSLg startup succeeded; interactive native Ubuntu testing of this specific AppImage remains unverified. The earlier beta completed native Ubuntu Guided COPY with 101 samples.

[Linux Beta release and checksum](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.4.0-linux-beta) · [Platform guide](docs/PLATFORMS_AND_DOWNLOADS.md)

---

## [2.0.0] — 2026-10-27

**Microsoft Store package version:** `2.0.0.0`
**Languages:** English, Persian (RTL), German and Spanish

### Added and improved

- File Type Selection with extension counts and an optional Other Files category
- Seven conditional destination folders created only when needed
- Extended COPY/MOVE organization for optional Other Files
- Improved SMB/NAS-to-NAS MOVE handling, including large-library testing
- Improved symbolic-link and file-operation safety
- Added German and Spanish localization alongside English and Persian
- Refined interface, localization and branding
- Independent Windows x64 EXE installer alongside Microsoft Store MSIX

### Distribution

- Historical Windows 2.0.0 installer and checksum were published with this release; see the [original 2.0.0 release page](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.0.0).
- [Microsoft Store](https://apps.microsoft.com/detail/9p0x091t7mv4?ocid=webpdpshare)
- [Version 2.0.0 release notes](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.0.0)

---

## [1.8.0] — 2026-10-19

**Microsoft Store package version:** `1.8.0.0`

### Improved

- Guided Mode focuses on safe COPY operations; Advanced Mode offers both COPY and MOVE
- Pause, Resume and Cancel controls, including better handling of interrupted operations
- Progress reporting for current file, processing stage, completed items and overall percentage
- Handling of hidden and system file attributes for organized media, including network drives
- MOVE operation safeguards to help protect original files from accidental deletion
- Animated activity feedback during background processing
- Error handling, automatic reporting and general stability

### Fixed

- **Select All Visible** behavior in Browse Library
- File visibility issues caused by hidden and system attributes

### Distribution

Production installers are provided through the Microsoft Store.

- [Official Microsoft Store download](https://apps.microsoft.com/detail/9p0x091t7mv4?ocid=webpdpshare)
- [GitHub release notes](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/untagged-ce0d52a8f6375672fbad)

---

## [1.6.0] — 2026-10-01

**Microsoft Store package version:** `1.6.0.0`

### Added

- Guided and Advanced experiences for different user needs
- MOVE mode to transfer originals as part of media organization
- Automatic COPY and MOVE operation reports
- Library Overview with media, health, duplicate and organization information
- Activity History for completed scans and organization operations
- In-app Privacy & Local Processing information
- Rotate Left, Rotate Right, 180° and batch Undo controls in Browse Library

### Improved

- Manual photo rotation with multi-select and batch rotation
- Browse Library layout and usability
- English and Persian (Farsi), including RTL interface support
- Application stability, safety, user interface and performance

### Distribution

MEDIA KOLFAT 1.6.0 is distributed through the Microsoft Store.

- [Official Microsoft Store download](https://apps.microsoft.com/detail/9p0x091t7mv4?ocid=webpdpshare)
- [GitHub release notes](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v1.6.0)

---

## [1.4.0] — 2026-09-17

**Microsoft Store package version:** `1.4.0.0`

### Added

- Added Media Folder Browser workflow
- Added automatic computer scanning for media discovery
- Added Duplicate Finder workflow
- Added improved media organization guidance
- Added improved navigation assistance for guided users

### Improved

- Improved folder selection experience
- Improved support for external, network and cloud storage locations
- Improved duplicate detection workflow and reporting
- Improved user guidance and workflow clarity
- Improved performance and stability for large media collections
- Improved user interface consistency

### Fixed

- Fixed various user interface issues
- Fixed workflow state and reset behavior issues
- Fixed localization and RTL interface refinements
- Fixed general stability and usability issues

### Distribution

MEDIA KOLFAT production builds are distributed through the Microsoft Store.

Microsoft Store:
https://apps.microsoft.com/detail/9p0x091t7mv4?ocid=webpdpshare

---

## [1.2.0] — 2026-09-11

**Microsoft Store package version:** `1.2.0.0`

### Improved

- Improved Persian (Farsi) language support
- Improved right-to-left (RTL) interface support
- Improved user interface and overall user experience
- Improved application stability
- Improved application performance

### Fixed

- General bug fixes
- General usability and interface refinements

### Distribution

MEDIA KOLFAT production builds are distributed through the Microsoft Store.

Microsoft Store:
https://apps.microsoft.com/detail/9p0x091t7mv4?ocid=webpdpshare

---

## [1.0.0] — 2026-09-10

Initial public production release of MEDIA KOLFAT for Windows.

### Added

- Media source management
- Photo and video library browsing
- Metadata and date handling
- Date-based organization workflows
- Handling for media without usable EXIF/date metadata
- Thumbnail and preview generation with fallback handling
- Dedicated dark user interface
- Large-library performance and stability work
- Microsoft Store distribution
- Public support, privacy, security and legal documentation

### Distribution

The first public production release was published through the Microsoft Store.

Microsoft Store:
https://apps.microsoft.com/detail/9p0x091t7mv4?ocid=webpdpshare

---

Official product page: https://kolfat.app/en/Media_Kolfat/

Support: https://kolfat.app/support/
