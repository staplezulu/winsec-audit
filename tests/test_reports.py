
import tempfile
import unittest

from pathlib import Path

from winsec_audit.reports import generate_html_report


class TestHTMLReport(unittest.TestCase):

    def setUp(self):
        self.sample_report = {
            "project": "WinSec-Audit",
            "version": "0.1.0",
            "generated_at_utc": "2026-12-25T08:00:00+00:00",
            "system": {
                "operating_system": "Windows",
                "release": "11",
            },
            "results": [
                {
                    "name": "Windows Defender",
                    "status": "PASS",
                    "details": "Protection checks passed.",
                    "data": {"AntivirusEnabled": True},
                },
                {
                    "name": "Windows Firewall",
                    "status": "WARN",
                    "details": "One profile is disabled.",
                    "data": {"Private": False},
                },
            ],
        }

    def test_generates_html_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "report.html"

            result = generate_html_report(
                self.sample_report,
                output,
            )

            self.assertEqual(result, output)
            self.assertTrue(output.exists())

            content = output.read_text(encoding="utf-8")
            self.assertIn("<!DOCTYPE html>", content)
            self.assertIn("WinSec-Audit", content)

    def test_report_contains_security_results(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "report.html"

            generate_html_report(self.sample_report, output)

            content = output.read_text(encoding="utf-8")

            self.assertIn("Windows Defender", content)
            self.assertIn("Windows Firewall", content)
            self.assertIn("WARN", content)
            self.assertIn("Passed<strong>1</strong>", content)
            self.assertIn("Warnings<strong>1</strong>", content)

    def test_html_content_is_escaped(self):
        report = {
            "project": "WinSec-Audit",
            "version": "0.1.0",
            "system": {},
            "results": [
                {
                    "name": "<script>alert('test')</script>",
                    "status": "PASS",
                    "details": "<b>Test</b>",
                    "data": {},
                }
            ],
        }

        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "report.html"

            generate_html_report(report, output)

            content = output.read_text(encoding="utf-8")

            self.assertIn("&lt;script&gt;", content)
            self.assertNotIn("<script>alert('test')</script>", content)


if __name__ == "__main__":
    unittest.main()
