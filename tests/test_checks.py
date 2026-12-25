
import unittest
from unittest.mock import patch

from winsec_audit.checks import (
    check_windows_defender,
    check_windows_firewall,
)


class TestWindowsDefender(unittest.TestCase):

    @patch("winsec_audit.checks.platform.system", return_value="Windows")
    @patch("winsec_audit.checks.run_powershell")
    def test_all_protections_enabled(self, mock_powershell, mock_system):
        mock_powershell.return_value = {
            "AMServiceEnabled": True,
            "AntivirusEnabled": True,
            "RealTimeProtectionEnabled": True,
        }

        result = check_windows_defender()

        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["name"], "Windows Defender")

    @patch("winsec_audit.checks.platform.system", return_value="Windows")
    @patch("winsec_audit.checks.run_powershell")
    def test_protection_disabled(self, mock_powershell, mock_system):
        mock_powershell.return_value = {
            "AMServiceEnabled": True,
            "AntivirusEnabled": True,
            "RealTimeProtectionEnabled": False,
        }

        result = check_windows_defender()

        self.assertEqual(result["status"], "WARN")
        self.assertIn("Real-time protection is disabled.", result["details"])

    @patch("winsec_audit.checks.platform.system", return_value="Linux")
    @patch("winsec_audit.checks.run_powershell")
    def test_unsupported_operating_system(self, mock_powershell, mock_system):
        result = check_windows_defender()

        self.assertEqual(result["status"], "UNSUPPORTED")
        mock_powershell.assert_not_called()

    @patch("winsec_audit.checks.platform.system", return_value="Windows")
    @patch(
        "winsec_audit.checks.run_powershell",
        side_effect=RuntimeError("PowerShell failed"),
    )
    def test_powershell_error(self, mock_powershell, mock_system):
        result = check_windows_defender()

        self.assertEqual(result["status"], "ERROR")


class TestWindowsFirewall(unittest.TestCase):

    @patch("winsec_audit.checks.platform.system", return_value="Windows")
    @patch("winsec_audit.checks.run_powershell")
    def test_all_firewall_profiles_enabled(self, mock_powershell, mock_system):
        mock_powershell.return_value = [
            {"Name": "Domain", "Enabled": True},
            {"Name": "Private", "Enabled": True},
            {"Name": "Public", "Enabled": True},
        ]

        result = check_windows_firewall()

        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["name"], "Windows Firewall")

    @patch("winsec_audit.checks.platform.system", return_value="Windows")
    @patch("winsec_audit.checks.run_powershell")
    def test_firewall_profile_disabled(self, mock_powershell, mock_system):
        mock_powershell.return_value = [
            {"Name": "Domain", "Enabled": True},
            {"Name": "Private", "Enabled": False},
            {"Name": "Public", "Enabled": True},
        ]

        result = check_windows_firewall()

        self.assertEqual(result["status"], "WARN")
        self.assertIn("Private", result["details"])

    @patch("winsec_audit.checks.platform.system", return_value="Linux")
    @patch("winsec_audit.checks.run_powershell")
    def test_unsupported_operating_system(self, mock_powershell, mock_system):
        result = check_windows_firewall()

        self.assertEqual(result["status"], "UNSUPPORTED")
        mock_powershell.assert_not_called()

    @patch("winsec_audit.checks.platform.system", return_value="Windows")
    @patch(
        "winsec_audit.checks.run_powershell",
        side_effect=RuntimeError("PowerShell failed"),
    )
    def test_powershell_error(self, mock_powershell, mock_system):
        result = check_windows_firewall()

        self.assertEqual(result["status"], "ERROR")


if __name__ == "__main__":
    unittest.main()
