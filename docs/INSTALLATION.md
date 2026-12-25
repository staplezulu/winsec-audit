

\# WinSec-Audit - Installation Guide



This guide explains how to install and configure WinSec-Audit on a Windows computer.



\## 1. System Requirements



Before installation, ensure that you have:



\- Windows 11 (tested platform).

\- Python 3.10 or newer.

\- Git for Windows.

\- Windows PowerShell.

\- Internet access for downloading the repository and installing the package.



Administrator privileges may be required to retrieve complete BitLocker information.



Windows 10 compatibility has not yet been independently verified.



\## 2. Verify Python Installation



Open PowerShell and run:



```powershell

py --version

```



Confirm that Python 3.10 or newer is installed.



\## 3. Install Git



Check Git availability:



```powershell

git --version

```



If Git is not installed, download Git for Windows:



https://git-scm.com/downloads/win



\## 4. Download WinSec-Audit



Clone the public repository:



```powershell

git clone https://github.com/staplezulu/winsec-audit.git

```



Navigate into the project directory:



```powershell

cd winsec-audit

```



\## 5. Create a Virtual Environment



Create an isolated Python environment:



```powershell

py -m venv .venv

```



\## 6. Install WinSec-Audit



Upgrade pip:



```powershell

.\\.venv\\Scripts\\python.exe -m pip install --upgrade pip

```



Install the project:



```powershell

.\\.venv\\Scripts\\python.exe -m pip install -e .

```



The editable installation allows developers to modify the source code without reinstalling the package after every code change.



\## 7. Verify Installation



Check the installed package:



```powershell

.\\.venv\\Scripts\\python.exe -m pip show winsec-audit

```



Display application help:



```powershell

.\.venv\Scripts\python.exe -m winsec_audit.cli --help

```



\## 8. BitLocker Permissions



Some Windows systems restrict access to BitLocker information.



If the BitLocker check returns an access-denied error:



1\. Open Windows PowerShell as Administrator.

2\. Navigate to the WinSec-Audit project directory.

3\. Run the application again.



The application does not enable, disable or modify drive encryption.



\## 9. Installation Notes



Virtual environment activation is optional.



You can execute the application's Python interpreter and command directly through the `.venv\\Scripts` directory.



This avoids requiring changes to PowerShell execution policies.



\## 10. Uninstalling



To uninstall the Python package:



```powershell

.\\.venv\\Scripts\\python.exe -m pip uninstall winsec-audit

```



To remove the local development environment, close applications using it and delete the project directory separately.



\---



Maintained by Naman Choudhary



Repository:

https://github.com/staplezulu/winsec-audit



