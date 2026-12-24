import json
import platform
import shutil
import subprocess
from typing import Any


def run_powershell(script: str) -> Any:
    """Execute a read-only PowerShell security query."""

    executable = shutil.which("powershell.exe") or shutil.which("powershell")

    if executable is None:
        raise RuntimeError("Windows PowerShell was not found.")

    command = (
        "$ErrorActionPreference = 'Stop'; "
        + script
        + " | ConvertTo-Json -Depth 4 -Compress"
    )

    result = subprocess.run(
        [
            executable,
            "-NoProfile",
            "-NonInteractive",
            "-Command",
            command,
        ],
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )

    if result.returncode != 0:
        raise RuntimeError(
            result.stderr.strip() or "PowerShell command failed."
        )

    if not result.stdout.strip():
        raise RuntimeError("PowerShell returned no data.")

    return json.loads(result.stdout)


def check_windows_defender() -> dict:
    """Check Windows Defender protection status."""

    if platform.system() != "Windows":
        return {
            "name": "Windows Defender",
            "status": "UNSUPPORTED",
            "details": "This check requires Windows.",
        }

    try:
        data = run_powershell(
            "Get-MpComputerStatus | "
            "Select-Object AMServiceEnabled, AntivirusEnabled, "
            "RealTimeProtectionEnabled"
        )

        issues = []

        if not data.get("AMServiceEnabled"):
            issues.append("Antimalware service is disabled.")

        if not data.get("AntivirusEnabled"):
            issues.append("Antivirus protection is disabled.")

        if not data.get("RealTimeProtectionEnabled"):
            issues.append("Real-time protection is disabled.")

        return {
            "name": "Windows Defender",
            "status": "WARN" if issues else "PASS",
            "details": (
                "; ".join(issues)
                if issues
                else "Windows Defender protection checks passed."
            ),
            "data": data,
        }

    except (RuntimeError, subprocess.TimeoutExpired, json.JSONDecodeError) as error:
        return {
            "name": "Windows Defender",
            "status": "ERROR",
            "details": str(error),
        }


def check_windows_firewall() -> dict:
    """Check the status of Windows Firewall profiles."""

    if platform.system() != "Windows":
        return {
            "name": "Windows Firewall",
            "status": "UNSUPPORTED",
            "details": "This check requires Windows.",
        }

    try:
        data = run_powershell(
            "Get-NetFirewallProfile | "
            "Select-Object Name, Enabled"
        )

        profiles = data if isinstance(data, list) else [data]

        if not profiles or not all(
            isinstance(profile, dict) for profile in profiles
        ):
            raise RuntimeError("Unexpected firewall profile data.")

        disabled = [
            profile["Name"]
            for profile in profiles
            if not profile.get("Enabled", False)
        ]

        return {
            "name": "Windows Firewall",
            "status": "WARN" if disabled else "PASS",
            "details": (
                "Disabled firewall profiles: " + ", ".join(disabled)
                if disabled
                else "All detected firewall profiles are enabled."
            ),
            "data": profiles,
        }

    except (RuntimeError, subprocess.TimeoutExpired, json.JSONDecodeError) as error:
        return {
            "name": "Windows Firewall",
            "status": "ERROR",
            "details": str(error),
        }
