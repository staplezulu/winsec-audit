# WinSec-Audit

[!\[WinSec-Audit Tests](https://github.com/staplezulu/winsec-audit/actions/workflows/tests.yml/badge.svg)](https://github.com/staplezulu/winsec-audit/actions/workflows/tests.yml)

A Python-based Windows security auditing toolkit that inspects selected Windows security configurations and generates readable security reports.

WinSec-Audit is an open-source project designed to help Windows users understand important security settings through simple, read-only checks.

## Features

|Security Check|Description|Status|
|-|-|-|
|Windows Defender|Checks antivirus and real-time protection|Implemented|
|Windows Firewall|Checks Domain, Private and Public profiles|Implemented|
|BitLocker|Inspects drive encryption and protection status|Implemented|
|JSON Reports|Generates structured security reports|Implemented|
|HTML Reports|Generates browser-readable security reports|Implemented|

## Technology Stack

* Python 3
* Windows PowerShell
* Python unittest
* Git and GitHub
* GitHub Actions

## Requirements

* Windows 11 (tested)
* Python 3.10 or newer
* Windows PowerShell
* Administrator privileges may be required for BitLocker inspection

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

Install the application:

```powershell
.\\\\.venv\\\\Scripts\\\\python.exe -m pip install -e .
```

## Usage

Run a standard security assessment:

```powershell
.\.venv\Scripts\python.exe -m winsec_audit.cli
```

Display results in JSON:

```powershell
.\.venv\Scripts\python.exe -m winsec_audit.cli --json
```

Generate a JSON security report:

```powershell
.\.venv\Scripts\python.exe -m winsec_audit.cli --report
```

Generate an HTML security report:

```powershell
.\.venv\Scripts\python.exe -m winsec_audit.cli --html
```

Generated reports are saved locally in the `reports/` directory.

For complete BitLocker information, run the application from an elevated PowerShell session if access is denied.

## Automated Testing

Run the automated tests:

```powershell
.\\\\.venv\\\\Scripts\\\\python.exe -m unittest discover -s tests -v
```

The test suite covers:

* Windows Defender checks
* Windows Firewall checks
* BitLocker checks
* HTML report generation
* HTML content escaping
* Error handling
* Unsupported operating systems

GitHub Actions runs the automated test suite on Windows and Ubuntu using Python 3.12.

The Windows security checks use simulated responses during automated tests on non-Windows systems.

## Project Structure

```text
winsec-audit/
├── .github/
│   └── workflows/
│       └── tests.yml
├── src/
│   └── winsec\\\_audit/
│       ├── \\\_\\\_init\\\_\\\_.py
│       ├── checks.py
│       ├── cli.py
│       └── reports.py
├── tests/
│   ├── test\\\_checks.py
│   ├── test\\\_bitlocker.py
│   └── test\\\_reports.py
├── README.md
├── LICENSE
├── .gitignore
└── pyproject.toml
```

## Security and Privacy

WinSec-Audit is designed for authorized auditing of the user's own Windows computer.

* Uses read-only security checks.
* Does not intentionally modify Windows security settings.
* Does not request or display BitLocker recovery keys.
* Generates reports locally.
* Does not automatically upload audit reports to GitHub.

Generated reports may contain system and security configuration information. Review reports carefully before sharing them.

The `reports/` directory is excluded through `.gitignore` to help prevent accidental publication.

## Limitations

WinSec-Audit is an early-stage security auditing tool, not a complete vulnerability scanner.

A PASS result only indicates that the implemented security checks returned the expected configuration values. It does not guarantee that a computer is completely secure.

The current BitLocker check does not distinguish full-volume encryption from used-space-only encryption.

## Development Status

Current development version: 0.1.0

The project is actively being developed and maintained. Additional security checks and improvements are planned.

## Contributions

Contributions, bug reports, suggestions and improvements are welcome.

Please open an issue to discuss significant changes before submitting a pull request.



\## Documentation



Detailed project documentation is available here:



\- \[Installation Guide](docs/INSTALLATION.md)

\- \[Usage Guide](docs/USAGE.md)



## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Maintainer

Naman Choudhary

GitHub: https://github.com/staplezulu

Repository: https://github.com/staplezulu/winsec-audit

