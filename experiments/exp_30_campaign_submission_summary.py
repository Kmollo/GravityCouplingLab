"""Experiment 30: combined campaign submission summary."""

from __future__ import annotations

import pandas as pd

from gravity_lab.campaign_runner import build_campaign_meta_summary, write_submission_campaign_report
from gravity_lab.plotting import plot_single_line


def run(data_dir, graph_dir, report_dir, campaign_summaries: list[pd.DataFrame] | None = None) -> pd.DataFrame:
    """Combine formal campaign summaries into a submission-style table."""
    if campaign_summaries is None:
        campaign_summaries = [
            pd.read_csv(data_dir / "campaign_01_c_099_summary.csv"),
            pd.read_csv(data_dir / "campaign_02_c_0999_summary.csv"),
            pd.read_csv(data_dir / "campaign_03_c_09999_summary.csv"),
            pd.read_csv(data_dir / "campaign_04_c_099999_summary.csv"),
            pd.read_csv(data_dir / "campaign_05_c_0999999_summary.csv"),
        ]
    meta = build_campaign_meta_summary(campaign_summaries)
    null_summary_path = data_dir / "campaign_06_null_stress_summary.csv"
    if null_summary_path.exists():
        null_summary = pd.read_csv(null_summary_path)
        meta["null_stress_final_status"] = str(null_summary.iloc[0]["final_status"])
        meta["null_stress_false_positive_rate"] = float(null_summary.iloc[0]["false_positive_rate"])
    meta.to_csv(data_dir / "campaign_submission_summary.csv", index=False)
    write_submission_campaign_report(report_dir / "GravityCouplingLab_Submission_Report.md", meta)

    plot_single_line(
        meta,
        "coupling_reduction",
        "detection_rate",
        graph_dir / "campaign_submission_detection_ladder.png",
        "Campaign Detection Rate vs Coupling Reduction",
        "Coupling reduction 1-C",
        "Detection rate",
        y_min=0.0,
        y_max=1.0,
        log_x=True,
    )
    return meta
