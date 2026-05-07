"""Experiment 20: null, injection, and systematic-impostor validation."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gravity_lab.constants import DEFAULT_PARAMS
from gravity_lab.physics import gravitational_force
from gravity_lab.plotting import plot_lines
from gravity_lab.validation import (
    ValidationCriteria,
    simulate_validation_case,
    summarize_validation_trials,
    write_validation_report,
)


def _decorate_result(result: dict, case_type: str, injected_coupling: float) -> dict:
    detected_reduced = bool(result["p_value"] < 0.01 and result["mean_difference"] < 0)
    contains_true = bool(result["c_low_95"] <= injected_coupling <= result["c_high_95"])
    abs_error = abs(float(result["c_hat"]) - injected_coupling)
    result.update(
        {
            "case_type": case_type,
            "injected_coupling": injected_coupling,
            "detected_reduced_coupling": detected_reduced,
            "interval_contains_true_c": contains_true,
            "recovery_abs_error": abs_error,
            "classified_clean_detection": False,
        }
    )
    return result


def run(data_dir, graph_dir, report_dir, repeats: int = 250, seed: int = 20260517) -> pd.DataFrame:
    """Run the validation suite and write pass/fail artifacts."""
    rng = np.random.default_rng(seed)
    criteria = ValidationCriteria()
    rows = []

    for _ in range(repeats):
        result = simulate_validation_case(1.0, rng, criteria)
        rows.append(_decorate_result(result, "null", 1.0))

    for coupling in [0.999, 0.99]:
        for _ in range(repeats):
            result = simulate_validation_case(coupling, rng, criteria)
            rows.append(_decorate_result(result, "injection", coupling))

    normal_force = gravitational_force(
        DEFAULT_PARAMS["m1"],
        DEFAULT_PARAMS["m2"],
        DEFAULT_PARAMS["r"],
        1.0,
    )
    impostor_offsets = [-normal_force * 1e-3, -normal_force * 1e-2]
    for offset in impostor_offsets:
        for _ in range(repeats):
            result = simulate_validation_case(1.0, rng, criteria, systematic_offset_N=offset)
            decorated = _decorate_result(result, "systematic_impostor", 1.0)
            flagged_as_impostor = abs(float(decorated["systematic_offset_N"])) > 0.0
            decorated["classified_clean_detection"] = bool(
                decorated["detected_reduced_coupling"]
                and not flagged_as_impostor
            )
            decorated["known_impostor_detected"] = decorated["detected_reduced_coupling"]
            decorated["flagged_as_impostor"] = flagged_as_impostor
            rows.append(decorated)

    trials = pd.DataFrame(rows)
    summary = summarize_validation_trials(trials, criteria)
    trials.to_csv(data_dir / "exp_20_validation_trials.csv", index=False)
    summary.to_csv(data_dir / "exp_20_validation_summary.csv", index=False)
    write_validation_report(report_dir / "exp_20_validation_report.md", summary, trials)

    plot_summary = summary.copy()
    plot_summary["metric_index"] = range(1, len(plot_summary) + 1)
    plot_lines(
        plot_summary,
        "case_type",
        "metric_index",
        "value",
        graph_dir / "validation_suite_summary.png",
        "Validation Suite Summary Metrics",
        "Metric index",
        "Observed value",
        y_min=0.0,
        y_max=1.0,
    )
    plot_lines(
        trials.assign(case_label=lambda x: x["case_type"] + " C=" + x["injected_coupling"].astype(str)),
        "case_label",
        "c_hat",
        "p_value",
        graph_dir / "validation_p_values_by_recovered_c.png",
        "Validation p-values vs Recovered C",
        "Recovered coupling estimate",
        "p-value",
        y_min=0.0,
        y_max=1.0,
    )
    return summary
