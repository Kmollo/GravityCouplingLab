"""Experiment 23: coupling detection campaign ladder."""

from __future__ import annotations

import pandas as pd

from gravity_lab.campaign import build_campaign_ladder, write_campaign_ladder_report
from gravity_lab.plotting import plot_single_line


def run(
    data_dir,
    graph_dir,
    report_dir,
    result_engine: pd.DataFrame | None = None,
    hardware_design: pd.DataFrame | None = None,
    systematics_budget: pd.DataFrame | None = None,
    validation_summary: pd.DataFrame | None = None,
) -> pd.DataFrame:
    """Build the recommended coupling-detection ladder."""
    if result_engine is None:
        result_engine = pd.read_csv(data_dir / "exp_19_result_engine_summary.csv")
    if hardware_design is None:
        hardware_design = pd.read_csv(data_dir / "exp_21_hardware_design.csv")
    if systematics_budget is None:
        systematics_budget = pd.read_csv(data_dir / "exp_22_systematics_budget.csv")
    if validation_summary is None:
        validation_summary = pd.read_csv(data_dir / "exp_20_validation_summary.csv")

    target_couplings = [0.99, 0.999, 0.9999, 0.999999]
    ladder = build_campaign_ladder(
        result_engine,
        hardware_design,
        systematics_budget,
        validation_summary,
        target_couplings,
    )
    ladder.to_csv(data_dir / "exp_23_campaign_ladder.csv", index=False)
    write_campaign_ladder_report(report_dir / "coupling_detection_ladder.md", ladder)

    plot_data = ladder.copy()
    score_map = {
        "READY": 4,
        "READY_WITH_CARE": 3,
        "NEEDS_UPGRADE": 2,
        "FUTURE_FEASIBILITY_ONLY": 1,
        "NO_GO": 0,
    }
    plot_data["readiness_score"] = plot_data["classification"].map(score_map)
    plot_single_line(
        plot_data,
        "coupling_reduction",
        "readiness_score",
        graph_dir / "campaign_ladder_readiness.png",
        "Coupling Detection Ladder Readiness",
        "Coupling reduction 1-C",
        "Readiness score",
        y_min=0.0,
        y_max=4.0,
        log_x=True,
    )
    return ladder
