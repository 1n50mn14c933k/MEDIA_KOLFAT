# MEDIA KOLFAT Security Policy

Security reports are taken seriously. Please help protect MEDIA KOLFAT users by reporting suspected vulnerabilities privately.

## Reporting a vulnerability

**Do not open a public GitHub issue for a suspected security vulnerability.**

Preferred reporting methods:

1. Use GitHub's private vulnerability reporting / security advisory mechanism when available for this repository.
2. If that mechanism is unavailable, use the official KOLFAT support channel at https://kolfat.app/support/ and clearly identify the message as a security report.

Provide enough information to reproduce and assess the issue without including unnecessary personal data.

Useful information includes:

- Affected MEDIA KOLFAT version
- Operating system and version (Windows, Linux (distribution/desktop environment) or macOS (Mac model and OS version))
- Vulnerability type and affected workflow
- Reproduction steps or a minimal proof of concept
- Security impact
- Any known mitigations

## Responsible disclosure

Please allow reasonable time for investigation and remediation before publicly disclosing an unpatched vulnerability.

Do not intentionally access, modify or destroy another person's data as part of security research.

## Never publish publicly

Do not publish:

- Exploit details for an unpatched MEDIA KOLFAT vulnerability
- Credentials, access tokens, passwords or private keys
- Personal media or private user data
- Sensitive file-system paths or account information
- Code-signing certificates, keys or signing material
- Private proprietary source code

## Supported releases

- **Windows Stable:** MEDIA KOLFAT **2.5.0** (Store availability may differ).
- **Linux Stable:** [**2.5.0**](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/v2.5.0-linux), x86_64 DEB, RPM, pacman and AppImage; Advanced MOVE available with safeguards. Verify SHA-256 checksums and review platform-specific limitations.
- **macOS Stable:** [macOS 2.5.0 Stable](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases/tag/untagged-cbf8f55405b32df939b1), Apple Silicon DMG and checksum. Requires macOS 14+ on Apple Silicon (arm64); Intel Macs are not supported. The app is ad-hoc signed, not Apple-notarized. Avoid template-based Smart Batch Renaming; some automated native filesystem tests remain unresolved.

The official [platform and download guide](docs/PLATFORMS_AND_DOWNLOADS.md) explains distribution and validation boundaries.

Users should obtain updates from their official distribution channel: Microsoft Store for Store installations and GitHub Releases for standalone EXE, Linux and macOS package installations. Check [GitHub Releases](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases) for current release information.

Microsoft Store:
https://apps.microsoft.com/detail/9p0x091t7mv4?ocid=webpdpshare

Historical Linux pre-releases remain experimental; current Linux 2.5.0 is Stable; private development builds are not public releases.

## Official software distribution

Official distribution is through [Microsoft Store](https://apps.microsoft.com/detail/9p0x091t7mv4?ocid=webpdpshare) and [GitHub Releases](https://github.com/1n50mn14c933k/MEDIA_KOLFAT/releases). Windows, Linux and macOS use **separate** GitHub Releases. The current GitHub Windows EXE is unsigned; a SHA-256 checksum helps detect file changes but does not by itself establish publisher identity.

Do not trust production installers from third-party mirrors unless KOLFAT explicitly identifies that source as official.

## Privacy and legal information

- Privacy Policy: https://kolfat.app/privacy/
- Terms of Use: https://kolfat.app/terms/
- Disclaimer: https://kolfat.app/disclaimer/
- Support: https://kolfat.app/support/
