"""Shared helpers for formal campaign experiments."""

from __future__ import annotations

import pandas as pd

from gravity_lab.campaign_runner import (
    CampaignConfig,
    run_formal_campaign,
    write_campaign_report,
)
from gravity_lab.plotting import plot_lines, plot_single_line


def run_campaign_experiment(
    data_dir,
    graph_dir,
    report_dir,
    config: CampaignConfig,
    file_stem: str,
    graph_prefix: str,
    hardware_design: pd.DataFrame | None = None,
    systematics_budget: pd.DataFrame | None = None,
) -> pd.DataFrame:
    """Run a formal campaign and write standard artifacts."""
    if hardware_design is None:
        hardware_design = pd.read_csv(data_dir / "exp_21_hardware_design.csv")
    if systematics_budget is None:
        systematics_budget = pd.read_csv(data_dir / "exp_22_systematics_budget.csv")

    trials, validation_summary, summary = run_formal_campaign(
        config,
        hardware_design,
        systematics_budget,
    )

    trials.to_csv(data_dir / f"{file_stem}_trials.csv", index=False)
    validation_summary.to_csv(data_dir / f"{file_stem}_validation.csv", index=False)
    summary.to_csv(data_dir / f"{file_stem}_summary.csv", index=False)
    write_campaign_report(report_dir / f"{file_stem}_go_no_go.md", summary, validation_summary)

    rates = (
        trials.groupby("case_type")["detected_reduced_coupling"]
        .mean()
        .rename("detected_reduced_rate")
        .reset_index()
    )
    rates["case_index"] = range(1, len(rates) + 1)
    plot_single_line(
        rates,
        "case_index",
        "detected_reduced_rate",
        graph_dir / f"{graph_prefix}_detection_rates.png",
        f"{config.campaign_id} Detection Rates by Case",
        "Case index",
        "Detection rate",
        y_min=0.0,
        y_max=1.0,
    )
    plot_lines(
        trials.assign(case_label=lambda x: x["case_type"]),
        "case_label",
        "trial_index",
        "p_value",
        graph_dir / f"{graph_prefix}_p_values.png",
        f"{config.campaign_id} Trial p-values",
        "Trial index",
        "p-value",
        y_min=0.0,
        y_max=1.0,
    )
    return summary
