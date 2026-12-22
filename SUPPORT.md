# MEDIA KOLFAT Support

MEDIA KOLFAT **2.5.0 Stable** is available for Windows, Linux and macOS Apple Silicon through official GitHub Releases. Windows is also distributed through Microsoft Store:

https://apps.microsoft.com/detail/9p0x091t7mv4?ocid=webpdpshare

For the official support portal, visit:

https://kolfat.app/support/

## Getting help

Use the support portal for general help, installation questions and troubleshooting information.

Use GitHub Issues for reproducible MEDIA KOLFAT bugs that are safe to discuss publicly.

## Bug reports

Before opening a new issue, search existing issues to avoid duplicates.

A useful bug report includes:

1. MEDIA KOLFAT version
2. Operating system and version (Windows, Linux or macOS; include Linux distribution/desktop environment or Mac model where relevant)
3. Steps to reproduce
4. Expected result
5. Actual result
6. Relevant sanitized logs or screenshots

Remove personal names, private file paths, media content, credentials and other sensitive information before posting.

## Common troubleshooting information

When diagnosing a problem, first verify:

- MEDIA KOLFAT is up to date through its official distribution channel (Microsoft Store or the appropriate platform-specific GitHub release)
- Your operating system is up to date
- The affected media source is still accessible
- The application can access the relevant folders
- The issue can be reproduced consistently
- Any screenshot or log is sanitized before sharing

More detailed troubleshooting guidance is maintained at https://kolfat.app/support/.

## Windows Stable 2.5.0

- **Guided or Advanced:** choose the experience that suits your level of control.
- **COPY or MOVE:** use COPY if you want to retain your originals at the source. Select MOVE intentionally when you want originals transferred; verify the destination and retain a backup of important media.
- **Pause, Resume and Cancel:** use these controls to manage organization runs, and check progress details to understand the current processing stage.
- **Operation reports:** check the automatic COPY or MOVE report after an organization operation.
- **File visibility:** organized files should retain normal visibility; if attributes or network drives cause unusual behavior, review the operation report before changing originals.
- **Library Overview and Activity History:** review media information and past scans or organization activity.
- **Photo rotation:** Rotate Left, Rotate Right, 180° and batch Undo are available in Browse Library, alongside multi-select and batch rotation.
- **Language:** English, Persian (Farsi) with RTL, German and Spanish.
- **File Type Selection:** Select relevant categories and optional Other Files; only needed destination folders are created.
- **Network MOVE:** Check source/destination access and the report for SMB/NAS transfers.

For unexpected organization results, stop further file operations until you have checked the source, destination and operation report. Do not delete backups while investigating.

## Linux Stable 2.5.0

- Download only the [official Linux release](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0-linux) (DEB, RPM, pacman or AppImage) and verify [SHA256SUMS](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/download/v2.5.0-linux/SHA256SUMS).
- Guided COPY preserves originals; Advanced MOVE is available with safeguards. Verify the destination and retain backups.
- Requires x86_64, glibc 2.38+ and X11 or XWayland. Native Wayland and ARM64 are not supported.
- Packages were verified on Debian 13, Fedora 44 and Arch Linux. AppImage may require FUSE or the documented extraction fallback.
- Include your distribution, desktop environment, package format, app version and sanitized errors in bug reports.
- See the [platform guide](docs/PLATFORMS_AND_DOWNLOADS.md) for installation and limitations.

## macOS Apple Silicon Stable 2.5.0

- Download only the [macOS 2.5.0 Stable](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/untagged-cbf8f55405b32df939b1) DMG and verify its SHA-256 checksum.
- Requires macOS 14+ on Apple Silicon (arm64); Intel Macs are not supported. The app is ad-hoc signed, not Apple-notarized. Avoid template-based Smart Batch Renaming; some automated native filesystem tests remain unresolved.
- Guided COPY and Advanced MOVE are available; test with a small sample, retain independent backups and verify the operation report.
- Include your Mac model, macOS version, app version and sanitized error details in reports.

## Feature requests

Feature requests are welcome through GitHub Issues.

Describe the problem or workflow you want improved. Providing the real use case is usually more useful than specifying only an implementation.

## Security issues

Do **not** report suspected vulnerabilities through public GitHub Issues.

See [SECURITY.md](SECURITY.md).

## Installation

- **Microsoft Store:** https://apps.microsoft.com/detail/9p0x091t7mv4?ocid=webpdpshare
- **Official GitHub Windows x64 EXE:** https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/download/v2.5.0/MEDIA_KOLFAT_2.5.0_Setup.exe
- **SHA-256 checksum:** https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/download/v2.5.0/MEDIA_KOLFAT_2.5.0_SHA256.txt

- **Linux x64 Stable:** [2.5.0 packages and checksums](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0-linux)
- **macOS Apple Silicon:** [macOS 2.5.0 Stable](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/untagged-cbf8f55405b32df939b1), DMG and SHA-256 checksum.

Store installations update through Microsoft Store; direct EXE, Linux and macOS package installations require the appropriate official GitHub release. Details: [platform and download guide](docs/PLATFORMS_AND_DOWNLOADS.md). Do not disable Windows security controls or use unofficial mirrors.

## Legal and privacy

- Privacy Policy: https://kolfat.app/privacy/
- Terms of Use: https://kolfat.app/terms/
- Disclaimer: https://kolfat.app/disclaimer/
- Third-Party Licenses: https://kolfat.app/licenses/

## Contact

Official contact information and support options are maintained at:

https://kolfat.app/support/
