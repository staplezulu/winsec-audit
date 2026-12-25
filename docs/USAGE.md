

\# WinSec-Audit - Usage Guide



This guide explains how to use WinSec-Audit to inspect selected Windows security configurations and generate reports.



\## 1. Start a Security Assessment



Open PowerShell and navigate to the project directory.



Run:



```powershell

.\.venv\Scripts\python.exe -m winsec_audit.cli

```



The application performs the currently implemented security checks:



\- Windows Defender

\- Windows Firewall

\- BitLocker



Results are displayed in the terminal.



\## 2. JSON Output



To display structured security assessment results:



```powershell

.\.venv\Scripts\python.exe -m winsec_audit.cli --json

```



The output contains:



\- Project name and version.

\- Report generation timestamp.

\- Operating system information.

\- Security assessment results.

\- Technical details returned by individual checks.



JSON output can be consumed by other programs for further processing.



\## 3. Generate a JSON Report



Run:



```powershell

.\.venv\Scripts\python.exe -m winsec_audit.cli --report

```



The application creates a JSON report inside:



```text

reports/

```



Each report includes a timestamp in its filename.



\## 4. Generate an HTML Report



Run:



```powershell

.\.venv\Scripts\python.exe -m winsec_audit.cli --html

```



The application generates a standalone HTML security report.



To open the reports directory:



```powershell

explorer .\\reports

```



Double-click the generated HTML file to open it in your default browser.



\## 5. Understanding Security Results



WinSec-Audit uses the following statuses:



\### PASS



The implemented security check returned the expected configuration values.



\### WARN



The check identified a configuration that requires attention, such as disabled protection or incomplete encryption.



\### ERROR



The application could not successfully complete the security check.



This can happen because of access restrictions, PowerShell errors or unexpected system responses.



\### UNSUPPORTED



The security check is not supported on the detected operating system.



A PASS result does not guarantee that a computer is completely secure.



\## 6. Understanding Individual Checks



\### Windows Defender



Inspects:



\- Antimalware service status.

\- Antivirus protection status.

\- Real-time protection status.



\### Windows Firewall



Inspects:



\- Domain firewall profile.

\- Private firewall profile.

\- Public firewall profile.



\### BitLocker



Inspects:



\- Drive encryption completion status.

\- Encryption percentage.

\- Protection status.

\- Encryption method.

\- Drive lock status.

\- Automatic unlock information when available.



The current BitLocker check does not distinguish full-volume encryption from used-space-only encryption.



\## 7. Reports and Privacy



Generated reports are stored locally in the reports directory.



They may contain operating system information, drive details and security configuration data.



Review reports before sharing them.



The reports directory is excluded from Git tracking using `.gitignore` to help prevent accidental publication.



\## 8. Troubleshooting



\### Application command not recognized



Use the executable inside the virtual environment:



```powershell

.\.venv\Scripts\python.exe -m winsec_audit.cli

```



\### BitLocker access denied



Open PowerShell as Administrator and rerun the assessment.



\### Python installation problems



Verify Python:



```powershell

py --version

```



Reinstall the project if necessary:



```powershell

.\\.venv\\Scripts\\python.exe -m pip install -e .

```



\### Run automated tests



```powershell

.\\.venv\\Scripts\\python.exe -m unittest discover -s tests -v

```



\---



Project:

WinSec-Audit



Maintainer:

Naman Choudhary



GitHub:

https://github.com/staplezulu/winsec-audit



