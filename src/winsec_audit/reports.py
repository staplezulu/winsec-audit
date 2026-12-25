
import json
from html import escape
from pathlib import Path
from typing import Any


def generate_html_report(
    report: dict[str, Any],
    output_path: Path,
) -> Path:
    """Generate a standalone HTML security audit report."""

    results = report.get("results", [])
    system = report.get("system", {})

    counts = {
        "PASS": 0,
        "WARN": 0,
        "ERROR": 0,
        "UNSUPPORTED": 0,
    }

    for result in results:
        status = str(result.get("status", "ERROR")).upper()
        if status in counts:
            counts[status] += 1

    result_cards = []

    for result in results:
        name = escape(str(result.get("name", "Unknown check")))
        status = str(result.get("status", "ERROR")).upper()
        details = escape(str(result.get("details", "")))

        css_status = (
            status if status in counts else "ERROR"
        )

        raw_data = json.dumps(
            result.get("data", {}),
            indent=4,
            ensure_ascii=False,
        )

        result_cards.append(
            f"""
            <article class="card">
                <div class="card-header">
                    <h2>{name}</h2>
                    <span class="status {css_status}">
                        {escape(status)}
                    </span>
                </div>
                <p>{details}</p>
                <details>
                    <summary>View technical details</summary>
                    <pre>{escape(raw_data)}</pre>
                </details>
            </article>
            """
        )

    system_rows = "".join(
        f"<tr><th>{escape(str(key))}</th>"
        f"<td>{escape(str(value))}</td></tr>"
        for key, value in system.items()
    )

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>WinSec-Audit Security Report</title>

    <style>
        * {{
            box-sizing: border-box;
        }}

        body {{
            margin: 0;
            padding: 30px;
            background: #101827;
            color: #e5e7eb;
            font-family: Arial, sans-serif;
        }}

        .container {{
            max-width: 1000px;
            margin: auto;
        }}

        header, .card, .system-info {{
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 12px;
            padding: 24px;
            margin-bottom: 20px;
        }}

        h1 {{
            color: #60a5fa;
            margin-top: 0;
        }}

        h2 {{
            font-size: 19px;
        }}

        .summary {{
            display: flex;
            gap: 12px;
            flex-wrap: wrap;
            margin-top: 20px;
        }}

        .summary div {{
            flex: 1;
            min-width: 120px;
            background: #111c2e;
            padding: 18px;
            border-radius: 8px;
        }}

        .summary strong {{
            display: block;
            font-size: 27px;
            margin-top: 8px;
        }}

        .card-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            flex-wrap: wrap;
        }}

        .status {{
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: bold;
        }}

        .PASS {{
            background: #14532d;
            color: #86efac;
        }}

        .WARN {{
            background: #713f12;
            color: #fde68a;
        }}

        .ERROR {{
            background: #7f1d1d;
            color: #fca5a5;
        }}

        .UNSUPPORTED {{
            background: #334155;
            color: #cbd5e1;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
        }}

        th, td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #334155;
            overflow-wrap: anywhere;
        }}

        pre {{
            white-space: pre-wrap;
            overflow-wrap: anywhere;
            background: #0f172a;
            padding: 15px;
            border-radius: 8px;
        }}

        summary {{
            color: #60a5fa;
            cursor: pointer;
            margin-top: 12px;
        }}

        footer {{
            color: #94a3b8;
            text-align: center;
            padding: 20px;
            font-size: 13px;
        }}

        @media (max-width: 600px) {{
            body {{
                padding: 12px;
            }}
        }}
    </style>
</head>

<body>
<div class="container">

<header>
    <h1>WinSec-Audit</h1>
    <p>Windows Security Audit Report</p>
    <p>Version: {escape(str(report.get("version", "Unknown")))}</p>
    <p>Generated: {escape(str(report.get("generated_at_utc", "Unknown")))}</p>

    <div class="summary">
        <div>Passed<strong>{counts["PASS"]}</strong></div>
        <div>Warnings<strong>{counts["WARN"]}</strong></div>
        <div>Errors<strong>{counts["ERROR"]}</strong></div>
        <div>Unsupported<strong>{counts["UNSUPPORTED"]}</strong></div>
    </div>
</header>

<section class="system-info">
    <h2>System Information</h2>
    <table>
        {system_rows}
    </table>
</section>

<section>
    <h2>Security Assessment Results</h2>
    {"".join(result_cards)}
</section>

<footer>
    Generated by WinSec-Audit | Open-source Windows security auditing toolkit
</footer>

</div>
</body>
</html>
"""

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html_content, encoding="utf-8")

    return output_path
