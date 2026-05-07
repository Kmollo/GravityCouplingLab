"""Experiment 21: hardware design comparison."""

from __future__ import annotations

import pandas as pd

from gravity_lab.hardware import (
    evaluate_hardware_concepts,
    hardware_concept_table,
    write_hardware_report,
)
from gravity_lab.plotting import plot_lines


def run(data_dir, graph_dir, report_dir) -> pd.DataFrame:
    """Evaluate candidate apparatus concepts."""
    target_couplings = [0.999999, 0.9999, 0.999, 0.99]
    concepts = hardware_concept_table()
    evaluation = evaluate_hardware_concepts(
        target_couplings,
        alpha=0.01,
        target_power=0.95,
    )
    concepts.to_csv(data_dir / "exp_21_hardware_concepts.csv", index=False)
    evaluation.to_csv(data_dir / "exp_21_hardware_design.csv", index=False)
    write_hardware_report(report_dir / "exp_21_hardware_design_report.md", evaluation)

    plot_lines(
        evaluation,
        "concept",
        "coupling_reduction",
        "required_integration_time_s",
        graph_dir / "hardware_required_time.png",
        "Hardware Concept Required Integration Time",
        "Coupling reduction 1-C",
        "Required integration time (s)",
        log_x=True,
        log_y=True,
    )
    plot_lines(
        evaluation,
        "concept",
        "coupling_reduction",
        "power_at_limit",
        graph_dir / "hardware_power_at_limit.png",
        "Hardware Concept Power at Integration Limit",
        "Coupling reduction 1-C",
        "Power",
        y_min=0.0,
        y_max=1.0,
        log_x=True,
    )
    return evaluation
