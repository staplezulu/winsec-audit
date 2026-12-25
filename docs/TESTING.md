

\# WinSec-Audit - External Testing Guide



Thank you for helping test WinSec-Audit.



WinSec-Audit is an open-source Python toolkit designed to inspect selected Windows security configurations and generate JSON and HTML security reports.



This guide explains how to install the project and test its current functionality.



\## 1. Testing Objectives



We are looking for feedback about:



\- Installation and setup experience.

\- Windows Defender detection.

\- Windows Firewall detection.

\- BitLocker detection.

\- JSON report generation.

\- HTML report generation.

\- Errors, compatibility issues and usability.



\## 2. Requirements



\- Windows 11.

\- Python 3.10 or newer.

\- Windows PowerShell.

\- Internet connection.



Administrator privileges may be required for complete BitLocker inspection.



Windows 10 compatibility has not yet been independently verified.



\## 3. Download the Project



Clone the public repository:



```powershell

git clone https://github.com/staplezulu/winsec-audit.git

cd winsec-audit

git checkout v0.1.0

```



\## 4. Install the Project



Create a virtual environment:



```powershell

py -m venv .venv

```



Install WinSec-Audit:



```powershell

.\\.venv\\Scripts\\python.exe -m pip install -e .

```



\## 5. Run the Tests



Display the application help:



```powershell

.\\.venv\\Scripts\\python.exe -m winsec\_audit.cli --help

```



Run a standard security assessment:



```powershell

.\\.venv\\Scripts\\python.exe -m winsec\_audit.cli

```



Generate JSON output:



```powershell

.\\.venv\\Scripts\\python.exe -m winsec\_audit.cli --json

```



Generate a JSON report:



```powershell

.\\.venv\\Scripts\\python.exe -m winsec\_audit.cli --report

```



Generate an HTML report:



```powershell

.\\.venv\\Scripts\\python.exe -m winsec\_audit.cli --html

```



\## 6. Security Checks



Please evaluate these checks:



| Feature | What to verify |

|---|---|

| Windows Defender | Antivirus and real-time protection status |

| Windows Firewall | Domain, Private and Public profiles |

| BitLocker | Drive encryption and protection information |

| JSON Report | Successful report generation |

| HTML Report | Report opens and displays correctly |



\## 7. Report Issues



Please report:



\- Installation failures.

\- Unexpected security check results.

\- Missing information.

\- Application crashes.

\- Incorrect or confusing messages.

\- Suggestions for improvement.



Open an issue:



https://github.com/staplezulu/winsec-audit/issues



\## 8. Privacy and Safety



\- Run the project only on systems you own or are authorized to inspect.

\- Do not disable Windows Defender, Windows Firewall or other security protections.

\- Do not share BitLocker recovery keys.

\- Do not upload complete personal security reports publicly.

\- Redact usernames, computer names, private paths and other identifying details from screenshots.

\- Report only the relevant error message or sanitized output.



WinSec-Audit is an early-stage auditing tool and does not guarantee complete system security.



\## 9. Thank You



Your testing and feedback help improve WinSec-Audit.



Project repository:



https://github.com/staplezulu/winsec-audit



Release:



https://github.com/staplezulu/winsec-audit/releases/tag/v0.1.0



Maintainer: Naman Choudhary



