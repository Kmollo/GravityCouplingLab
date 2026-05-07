"""Plain-text and Markdown report writers."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


def _table(df: pd.DataFrame) -> str:
    """Return a Markdown-safe plain table block without optional dependencies."""
    return "```text\n" + df.to_string(index=False) + "\n```"


def write_markdown_report(
    output_path: str | Path,
    summary: pd.DataFrame,
    extended_tables: dict[str, pd.DataFrame],
) -> None:
    """Write a concise scientific report for the latest run."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# GravityCouplingLab Run Report",
        "",
        f"Generated: {datetime.now(timezone.utc).isoformat()}",
        "",
        "## Scope",
        "",
        "This report summarizes simulated detectability of a hypothetical gravity-coupling reduction factor. It is not evidence for anti-gravity or new physics.",
        "",
        "## Main Summary",
        "",
        _table(summary),
        "",
    ]
    for name, table in extended_tables.items():
        lines.extend([f"## {name}", "", _table(table.head(20)), ""])
    lines.extend(
        [
            "## Experimental Limits",
            "",
            "Real experiments would require thermal control, vibration isolation, magnetic shielding, electrostatic shielding, calibration discipline, and independent replication.",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")
