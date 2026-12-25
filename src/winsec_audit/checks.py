
import json
import platform
import shutil
import subprocess
from typing import Any


def run_powershell(script: str) -> Any:
    """Execute a read-only PowerShell security query."""

    executable = (
        shutil.which("powershell.exe")
        or shutil.which("powershell")
    )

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
        timeout=30,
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

    except (
        RuntimeError,
        subprocess.TimeoutExpired,
        json.JSONDecodeError,
    ) as error:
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
            raise RuntimeError(
                "Unexpected firewall profile data."
            )

        disabled = [
            profile["Name"]
            for profile in profiles
            if not profile.get("Enabled", False)
        ]

        return {
            "name": "Windows Firewall",
            "status": "WARN" if disabled else "PASS",
            "details": (
                "Disabled firewall profiles: "
                + ", ".join(disabled)
                if disabled
                else "All detected firewall profiles are enabled."
            ),
            "data": profiles,
        }

    except (
        RuntimeError,
        subprocess.TimeoutExpired,
        json.JSONDecodeError,
    ) as error:
        return {
            "name": "Windows Firewall",
            "status": "ERROR",
            "details": str(error),
        }


def check_windows_bitlocker() -> dict:
    """Inspect BitLocker encryption and protection status."""

    if platform.system() != "Windows":
        return {
            "name": "BitLocker",
            "status": "UNSUPPORTED",
            "details": "This check requires Windows.",
        }

    try:
        data = run_powershell(
            "Get-BitLockerVolume | ForEach-Object { "
            "[pscustomobject]@{ "
            "MountPoint = $_.MountPoint; "
            "VolumeType = [string]$_.VolumeType; "
            "VolumeStatus = [string]$_.VolumeStatus; "
            "ProtectionStatus = [string]$_.ProtectionStatus; "
            "EncryptionPercentage = $_.EncryptionPercentage; "
            "EncryptionMethod = [string]$_.EncryptionMethod; "
            "LockStatus = [string]$_.LockStatus; "
            "AutoUnlockEnabled = $_.AutoUnlockEnabled "
            "} }"
        )

        if isinstance(data, dict):
            volumes = [data]
        elif isinstance(data, list):
            volumes = data
        else:
            return {
                "name": "BitLocker",
                "status": "ERROR",
                "details": "Unexpected BitLocker response format.",
            }

        if not volumes:
            return {
                "name": "BitLocker",
                "status": "WARN",
                "details": "No BitLocker volumes were returned.",
                "data": [],
            }

        issues = []
        volume_results = []

        for volume in volumes:

            if not isinstance(volume, dict):
                raise RuntimeError(
                    "Invalid volume information received."
                )

            mount = str(volume.get("MountPoint") or "Unknown")
            volume_status = str(
                volume.get("VolumeStatus") or "Unknown"
            )
            protection = str(
                volume.get("ProtectionStatus") or "Unknown"
            )

            raw_percentage = volume.get(
                "EncryptionPercentage"
            )

            try:
                percentage = float(raw_percentage)

                complete = (
                    percentage == 100
                )

            except (TypeError, ValueError):
                percentage = None
                complete = False

            if volume_status.casefold() != "fullyencrypted":
                issues.append(
                    f"{mount} encryption status is "
                    f"{volume_status}."
                )

            if not complete:
                issues.append(
                    f"{mount} encryption is incomplete or unknown."
                )

            if protection.casefold() != "on":
                issues.append(
                    f"{mount} protection status is {protection}."
                )

            volume_results.append({
                "mount_point": mount,
                "volume_type": volume.get("VolumeType"),
                "volume_status": volume_status,
                "protection_status": protection,
                "encryption_percentage": percentage,
                "encryption_method": volume.get(
                    "EncryptionMethod"
                ),
                "lock_status": volume.get("LockStatus"),
                "auto_unlock_enabled": volume.get(
                    "AutoUnlockEnabled"
                ),
            })

        return {
            "name": "BitLocker",
            "status": "WARN" if issues else "PASS",
            "details": (
                "; ".join(issues)
                if issues
                else (
                    "All detected volumes report completed "
                    "encryption and protection is enabled. "
                    "Full-volume versus used-space-only "
                    "encryption is not determined by this check."
                )
            ),
            "data": volume_results,
        }

    except (
        RuntimeError,
        subprocess.TimeoutExpired,
        json.JSONDecodeError,
    ) as error:

        error_message = str(error)

        if (
            "access denied" in error_message.lower()
            or "0x80041003" in error_message.upper()
        ):
            details = (
                "Access denied. Run PowerShell as Administrator "
                "to inspect BitLocker volumes."
            )

        elif "get-bitlockervolume" in error_message.lower():
            details = (
                "BitLocker PowerShell command is unavailable."
            )

        else:
            details = (
                f"Unable to inspect BitLocker: {error_message}"
            )

        return {
            "name": "BitLocker",
            "status": "ERROR",
            "details": details,
        }
