import argparse
import json
import platform
import sys

from datetime import datetime, timezone
from pathlib import Path

from .checks import (
    check_windows_defender,
    check_windows_firewall,
)


def build_report(results: list) -> dict:
    """Build a structured security audit report."""

    return {
        "project": "WinSec-Audit",
        "version": "0.1.0",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "system": {
            "operating_system": platform.system(),
            "release": platform.release(),
            "architecture": platform.machine(),
            "python_version": platform.python_version(),
        },
        "results": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="WinSec-Audit - Windows security auditing toolkit"
    )

    parser.add_argument(
        "--json",
        action="store_true",
        help="Display results in JSON format",
    )

    parser.add_argument(
        "--report",
        action="store_true",
        help="Generate and save a JSON security audit report",
    )

    args = parser.parse_args()

    if args.json and args.report:
        parser.error("Use either --json or --report, not both.")

    results = [
        check_windows_defender(),
        check_windows_firewall(),
    ]

    report = build_report(results)

    if args.json:
        print(json.dumps(report, indent=4))

    elif args.report:
        try:
            reports_dir = Path("reports")
            reports_dir.mkdir(parents=True, exist_ok=True)

            timestamp = datetime.now(timezone.utc).strftime(
                "%Y%m%d_%H%M%S"
            )

            report_path = (
                reports_dir / f"security-report-{timestamp}.json"
            )

            report_path.write_text(
                json.dumps(report, indent=4) + "\n",
                encoding="utf-8",
            )

            print("Security report generated successfully.")
            print(f"Saved to: {report_path}")

        except OSError as error:
            print(f"Unable to save report: {error}", file=sys.stderr)
            return 1

    else:
        print("Starting WinSec-Audit security assessment...\n")
        print("========== WINSEC-AUDIT ==========\n")

        for result in results:
            print(f"Check: {result['name']}")
            print(f"Status: {result['status']}")
            print(f"Details: {result['details']}")
            print("-" * 40)

        print("\nSecurity assessment completed.")

    return 1 if any(
        result["status"] in ("WARN", "ERROR")
        for result in results
    ) else 0


if __name__ == "__main__":
    sys.exit(main())
