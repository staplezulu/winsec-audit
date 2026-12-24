import argparse
import json
import sys

from .checks import (
    check_windows_defender,
    check_windows_firewall,
)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="WinSec-Audit - Windows security auditing toolkit"
    )

    parser.add_argument(
        "--json",
        action="store_true",
        help="Display results in JSON format",
    )

    args = parser.parse_args()

    print("Starting WinSec-Audit security assessment...\n")

    results = [
        check_windows_defender(),
        check_windows_firewall(),
    ]

    if args.json:
        print(
            json.dumps(
                {
                    "project": "WinSec-Audit",
                    "version": "0.1.0",
                    "results": results,
                },
                indent=4,
            )
        )
    else:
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
