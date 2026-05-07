"""Experiment 19: result engine and requirement optimizer."""

from __future__ import annotations

import pandas as pd

from gravity_lab.plotting import plot_lines, plot_single_line
from gravity_lab.result_engine import (
    ResultCriteria,
    search_candidate_designs,
    summarize_result_requirements,
    write_result_engine_report,
)


def run(data_dir, graph_dir, report_dir) -> pd.DataFrame:
    """Run the requirement optimizer for target coupling reductions."""
    criteria = ResultCriteria()
    target_couplings = [0.999999, 0.99999, 0.9999, 0.999, 0.99]
    designs = search_candidate_designs(target_couplings, criteria)
    summary = summarize_result_requirements(designs, target_couplings, criteria)

    designs.to_csv(data_dir / "exp_19_result_engine_design_search.csv", index=False)
    summary.to_csv(data_dir / "exp_19_result_engine_summary.csv", index=False)
    write_result_engine_report(report_dir / "exp_19_result_engine_report.md", summary, criteria)

    best_by_sensor = (
        designs.sort_values("required_integration_time_s")
        .groupby(["target_coupling", "sensor"], as_index=False)
        .first()
    )
    plot_lines(
        best_by_sensor,
        "sensor",
        "coupling_reduction",
        "required_integration_time_s",
        graph_dir / "result_engine_required_time_by_sensor.png",
        "Required Integration Time by Sensor Anchor",
        "Coupling reduction 1-C",
        "Required integration time (s)",
        log_x=True,
        log_y=True,
    )
    plot_single_line(
        summary,
        "coupling_reduction",
        "required_noise_for_default_24h_N_per_sqrtHz",
        graph_dir / "result_engine_required_noise_24h.png",
        "Default Geometry Noise Requirement for 24h Result",
        "Coupling reduction 1-C",
        "Required noise density (N/sqrtHz)",
        log_x=True,
        log_y=True,
    )
    return summary
