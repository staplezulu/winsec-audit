# WinSec-Audit - External Testing Guide

Thank you for helping test WinSec-Audit.

WinSec-Audit is an early-stage Python toolkit for inspecting selected Windows security configurations and generating JSON and HTML reports.

## 1. Testing objectives

Please share feedback about:

- Installation and setup.
- Windows Defender detection.
- Windows Firewall detection.
- BitLocker detection.
- JSON report generation.
- HTML report generation and readability.
- Errors, compatibility issues and usability.

## 2. Requirements

- Windows 11 (the currently verified platform).
- Python 3.10 or newer.
- Windows PowerShell.
- Internet access.

Administrator privileges may be required for complete BitLocker inspection. Do not disable Windows security protections to run this project.

## 3. Download the project

Use the official v0.1.0 release:

https://github.com/staplezulu/winsec-audit/releases/tag/v0.1.0

Or clone the repository and check out the release tag:

```powershell
git clone https://github.com/staplezulu/winsec-audit.git
cd winsec-audit
git checkout v0.1.0
```

## 4. Install

Create a virtual environment:

```powershell
py -m venv .venv
```

Install the project:

```powershell
.\.venv\Scripts\python.exe -m pip install -e .
```

## 5. Run the assessment

Display help:

```powershell
.\.venv\Scripts\python.exe -m winsec_audit.cli --help
```

Run the standard security assessment:

```powershell
.\.venv\Scripts\python.exe -m winsec_audit.cli
```

Display JSON output:

```powershell
.\.venv\Scripts\python.exe -m winsec_audit.cli --json
```

Generate a JSON report:

```powershell
.\.venv\Scripts\python.exe -m winsec_audit.cli --report
```

Generate an HTML report:

```powershell
.\.venv\Scripts\python.exe -m winsec_audit.cli --html
```

Generated reports are stored locally in the `reports/` folder.

## 6. What to check

| Feature | What to verify |
|---|---|
| Windows Defender | Antivirus and real-time protection status is displayed |
| Windows Firewall | Domain, Private and Public profiles are displayed |
| BitLocker | Available volume encryption and protection information is displayed |
| JSON output | Structured output is printed |
| JSON report | A JSON file is generated |
| HTML report | An HTML file is generated and opens in a browser |

A BitLocker access-denied message may indicate that PowerShell needs to be run as Administrator. Do not change BitLocker settings for this test.

## 7. Submit feedback online

After testing, submit the online feedback form:

**https://docs.google.com/forms/d/e/1FAIpQLScY6CAp_p5u4mXMOSgp57jDC7HrDTtoIAyZCvOPkWzmIMuDFg/viewform**

The form asks about the test environment, installation, security checks, report generation, bugs and suggestions. Email collection is intended to be disabled; the maintainer should verify the form's responder settings before distributing it.

You do not need to send your complete JSON or HTML security reports.

## 8. Privacy and safety

- Test only a computer you own or are authorized to inspect.
- Do not disable Windows Defender, Windows Firewall or other security protections.
- Never share BitLocker recovery keys or Windows passwords.
- Do not upload complete personal security reports.
- Remove usernames, computer names, private paths, network details and other identifying information from screenshots and error messages.
- Share only the relevant sanitized error or description.

WinSec-Audit is an early-stage auditing tool and does not guarantee complete system security.

## 9. Report a bug

For reproducible bugs or suggestions, use:

https://github.com/staplezulu/winsec-audit/issues

Please include the command, expected behaviour, actual behaviour and sanitized error details.

Thank you for helping improve WinSec-Audit.

Maintainer: Naman Choudhary
