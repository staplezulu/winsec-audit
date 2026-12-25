
import unittest
from unittest.mock import patch

from winsec_audit.checks import check_windows_bitlocker


class TestWindowsBitLocker(unittest.TestCase):

    @patch("winsec_audit.checks.platform.system", return_value="Windows")
    @patch("winsec_audit.checks.run_powershell")
    def test_all_volumes_encrypted(self, mock_powershell, mock_system):
        mock_powershell.return_value = [
            {
                "MountPoint": "C:",
                "VolumeType": "OperatingSystem",
                "VolumeStatus": "FullyEncrypted",
                "ProtectionStatus": "On",
                "EncryptionPercentage": 100,
                "EncryptionMethod": "XtsAes128",
                "LockStatus": "Unlocked",
            },
            {
                "MountPoint": "D:",
                "VolumeType": "Data",
                "VolumeStatus": "FullyEncrypted",
                "ProtectionStatus": "On",
                "EncryptionPercentage": 100,
                "EncryptionMethod": "XtsAes128",
                "LockStatus": "Unlocked",
                "AutoUnlockEnabled": True,
            },
        ]

        result = check_windows_bitlocker()

        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["name"], "BitLocker")
        self.assertEqual(len(result["data"]), 2)

    @patch("winsec_audit.checks.platform.system", return_value="Windows")
    @patch("winsec_audit.checks.run_powershell")
    def test_protection_disabled(self, mock_powershell, mock_system):
        mock_powershell.return_value = {
            "MountPoint": "C:",
            "VolumeStatus": "FullyEncrypted",
            "ProtectionStatus": "Off",
            "EncryptionPercentage": 100,
        }

        result = check_windows_bitlocker()

        self.assertEqual(result["status"], "WARN")
        self.assertIn("protection status is Off", result["details"])

    @patch("winsec_audit.checks.platform.system", return_value="Windows")
    @patch("winsec_audit.checks.run_powershell")
    def test_partial_encryption(self, mock_powershell, mock_system):
        mock_powershell.return_value = {
            "MountPoint": "D:",
            "VolumeStatus": "EncryptionInProgress",
            "ProtectionStatus": "On",
            "EncryptionPercentage": 45,
        }

        result = check_windows_bitlocker()

        self.assertEqual(result["status"], "WARN")
        self.assertIn("encryption status", result["details"])

    @patch("winsec_audit.checks.platform.system", return_value="Windows")
    @patch("winsec_audit.checks.run_powershell", return_value=[])
    def test_no_volumes_returned(self, mock_powershell, mock_system):
        result = check_windows_bitlocker()

        self.assertEqual(result["status"], "WARN")
        self.assertIn("No BitLocker volumes", result["details"])

    @patch("winsec_audit.checks.platform.system", return_value="Linux")
    @patch("winsec_audit.checks.run_powershell")
    def test_unsupported_operating_system(self, mock_powershell, mock_system):
        result = check_windows_bitlocker()

        self.assertEqual(result["status"], "UNSUPPORTED")
        mock_powershell.assert_not_called()

    @patch("winsec_audit.checks.platform.system", return_value="Windows")
    @patch(
        "winsec_audit.checks.run_powershell",
        side_effect=RuntimeError("Access denied: 0x80041003"),
    )
    def test_access_denied(self, mock_powershell, mock_system):
        result = check_windows_bitlocker()

        self.assertEqual(result["status"], "ERROR")
        self.assertIn("Administrator", result["details"])


if __name__ == "__main__":
    unittest.main()
