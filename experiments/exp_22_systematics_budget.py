"""Experiment 22: systematics budget."""

from __future__ import annotations

import pandas as pd

from gravity_lab.plotting import plot_lines
from gravity_lab.systematics_budget import build_systematics_budget, write_systematics_budget_report


def run(data_dir, graph_dir, report_dir, hardware_evaluation: pd.DataFrame | None = None) -> pd.DataFrame:
    """Build a systematics budget from hardware concept results."""
    if hardware_evaluation is None:
        hardware_evaluation = pd.read_csv(data_dir / "exp_21_hardware_design.csv")
    target_couplings = [0.999999, 0.9999, 0.999, 0.99]
    budget = build_systematics_budget(hardware_evaluation, target_couplings)
    budget.to_csv(data_dir / "exp_22_systematics_budget.csv", index=False)
    write_systematics_budget_report(report_dir / "exp_22_systematics_budget_report.md", budget)

    plot_lines(
        budget,
        "systematic",
        "target_coupling",
        "allowed_force_equiv_N",
        graph_dir / "systematics_allowed_force.png",
        "Allowed Systematic Force Budget",
        "Target coupling C",
        "Allowed force-equivalent error (N)",
        log_y=True,
    )
    parameter_budget = budget[budget["parameter_unit"].isin(["relative scale", "relative mass", "m"])].copy()
    plot_lines(
        parameter_budget,
        "systematic",
        "target_coupling",
        "allowed_parameter_error",
        graph_dir / "systematics_allowed_parameter_error.png",
        "Allowed Parameter Error Budget",
        "Target coupling C",
        "Allowed parameter error",
        log_y=True,
    )
    return budget
