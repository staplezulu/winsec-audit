# WinSec-Audit

[![WinSec-Audit Tests](https://github.com/staplezulu/winsec-audit/actions/workflows/tests.yml/badge.svg)](https://github.com/staplezulu/winsec-audit/actions/workflows/tests.yml)

WinSec-Audit is an open-source Python toolkit for inspecting selected Windows security configurations and generating readable security reports.

It is intended to help Windows users understand the status of a few important endpoint-security controls through straightforward, read-only checks.

## Features

| Security check or capability | Description | Status |
|---|---|---|
| Windows Defender | Checks antimalware service, antivirus and real-time protection status | Implemented |
| Windows Firewall | Checks the Domain, Private and Public firewall profiles | Implemented |
| BitLocker | Inspects detected volume encryption and protection status | Implemented |
| JSON output | Prints structured assessment results | Implemented |
| JSON reports | Saves assessment results as JSON files | Implemented |
| HTML reports | Generates standalone, browser-readable reports | Implemented |

## Technology

- Python 3
- Windows PowerShell
- Python standard library
- `unittest` for automated tests
- Git and GitHub
- GitHub Actions

## Requirements

- Windows 11 (the currently verified platform)
- Python 3.10 or newer
- Windows PowerShell
- Internet access to clone and install the repository
- Administrator privileges may be required to retrieve BitLocker information

Windows 10 compatibility has not yet been independently verified.

## Installation

Clone the repository:

```powershell
git clone https://github.com/staplezulu/winsec-audit.git
cd winsec-audit
```

Create a virtual environment:

```powershell
py -m venv .venv
```

Install the project in editable mode:

```powershell
.\.venv\Scripts\python.exe -m pip install -e .
```

## Usage

Run a standard security assessment:

```powershell
.\.venv\Scripts\python.exe -m winsec_audit.cli
```

Display results as JSON:

```powershell
.\.venv\Scripts\python.exe -m winsec_audit.cli --json
```

Generate and save a JSON report:

```powershell
.\.venv\Scripts\python.exe -m winsec_audit.cli --report
```

Generate and save an HTML report:

```powershell
.\.venv\Scripts\python.exe -m winsec_audit.cli --html
```

Generated reports are saved in the local `reports/` directory. Open that folder with:

```powershell
explorer .\reports
```

For complete BitLocker information, run PowerShell as Administrator if Windows denies access to the BitLocker management interface. The application does not enable, disable or change drive encryption.

## Automated tests

Run the test suite:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The current test suite contains 17 tests covering Windows Defender, Windows Firewall, BitLocker, HTML report generation, HTML content escaping, error handling and unsupported operating systems.

GitHub Actions runs the automated tests on Windows and Ubuntu using Python 3.12. On non-Windows runners, Windows-specific checks are exercised with simulated responses; they do not inspect the Ubuntu host as though it were Windows.

## Documentation

- [Installation guide](docs/INSTALLATION.md)
- [Usage guide](docs/USAGE.md)
- [External testing guide](docs/TESTING.md)
- [Online tester feedback form](docs/FEEDBACK.md)

## External testing

Windows 11 users are welcome to try the project and share feedback.

- [Open the v0.1.0 release](https://github.com/staplezulu/winsec-audit/releases/tag/v0.1.0)
- [Open the external testing guide](https://github.com/staplezulu/winsec-audit/blob/main/docs/TESTING.md)
- [Submit tester feedback](https://docs.google.com/forms/d/e/1FAIpQLScY6CAp_p5u4mXMOSgp57jDC7HrDTtoIAyZCvOPkWzmIMuDFg/viewform)
- [Report a bug or suggest an improvement](https://github.com/staplezulu/winsec-audit/issues)

Please do not submit passwords, BitLocker recovery keys, complete personal audit reports, computer names, usernames or other sensitive system information. Share only sanitized errors and feedback.

## Security, privacy and safe use

WinSec-Audit is intended for authorized auditing of a Windows computer that you own or are permitted to inspect.

- The implemented checks are designed to read security configuration; they do not intentionally change Windows security settings.
- The application does not request or display BitLocker recovery keys.
- Reports are generated locally and are not automatically uploaded to GitHub.
- Generated reports may contain operating-system, drive and security-configuration information. Review and redact reports before sharing them.
- The local `reports/` directory is excluded from Git using `.gitignore` to help prevent accidental publication.

## Limitations

WinSec-Audit is an early-stage auditing utility, not a complete vulnerability scanner or a guarantee that a computer is secure.

A `PASS` result means only that the implemented check returned the expected values for the fields it inspected. It does not establish that the system is free of vulnerabilities or compromise.

The current BitLocker check reports encryption completion and protection status. It does not determine whether encryption was originally configured for the entire volume or used space only.

The Windows security checks are Windows-specific. On other operating systems, they report that the checks are unsupported.

## Development status

Current release: `v0.1.0`

The project is under active development. Future work may include additional security checks, compatibility testing, documentation improvements and feedback-driven fixes.

## Contributing

Bug reports, suggestions and pull requests are welcome.

Please open an issue to discuss substantial changes before submitting a pull request.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

## Maintainer

Naman Choudhary

- GitHub profile: https://github.com/staplezulu
- Repository: https://github.com/staplezulu/winsec-audit
