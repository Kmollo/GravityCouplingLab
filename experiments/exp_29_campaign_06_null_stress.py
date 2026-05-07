"""Experiment 29: Campaign 6 null-only stress campaign."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gravity_lab.campaign_runner import CampaignConfig
from gravity_lab.constants import DEFAULT_PARAMS
from gravity_lab.plotting import plot_single_line
from gravity_lab.validation import ValidationCriteria, simulate_validation_case, write_validation_report


def run(data_dir, graph_dir, report_dir, repeats: int = 2_000, seed: int = 20260519) -> pd.DataFrame:
    """Run a larger null-only false-positive stress test."""
    rng = np.random.default_rng(seed)
    config = CampaignConfig(campaign_id="campaign_06_null_stress", target_coupling=1.0, repeats=repeats)
    criteria = ValidationCriteria(alpha=config.alpha)
    rows = []
    for trial_index in range(repeats):
        result = simulate_validation_case(1.0, rng, criteria)
        detected = bool(result["p_value"] < config.alpha and result["mean_difference"] < 0)
        result.update(
            {
                "campaign_id": config.campaign_id,
                "case_type": "null_stress",
                "trial_index": trial_index,
                "detected_reduced_coupling": detected,
                "interval_contains_true_c": bool(result["c_low_95"] <= 1.0 <= result["c_high_95"]),
                "recovery_abs_error": abs(float(result["c_hat"]) - 1.0),
            }
        )
        rows.append(result)
    trials = pd.DataFrame(rows)
    false_positive_rate = float(trials["detected_reduced_coupling"].mean())
    coverage_rate = float(trials["interval_contains_true_c"].mean())
    summary = pd.DataFrame(
        [
            {
                "campaign_id": config.campaign_id,
                "target_coupling": 1.0,
                "repeats": repeats,
                "false_positive_rate": false_positive_rate,
                "interval_coverage_rate": coverage_rate,
                "pass_false_positive_gate": false_positive_rate <= config.max_false_positive_probability,
                "pass_coverage_gate": coverage_rate >= 0.90,
                "final_status": "PASS"
                if false_positive_rate <= config.max_false_positive_probability and coverage_rate >= 0.90
                else "FAIL",
                "noise_std": DEFAULT_PARAMS["noise_std"],
                "trials_per_condition": DEFAULT_PARAMS["trials"],
            }
        ]
    )
    trials.to_csv(data_dir / "campaign_06_null_stress_trials.csv", index=False)
    summary.to_csv(data_dir / "campaign_06_null_stress_summary.csv", index=False)
    write_validation_report(report_dir / "campaign_06_null_stress_report.md", summary, trials)

    rolling = trials[["trial_index", "detected_reduced_coupling"]].copy()
    rolling["cumulative_false_positive_rate"] = rolling["detected_reduced_coupling"].expanding().mean()
    plot_single_line(
        rolling,
        "trial_index",
        "cumulative_false_positive_rate",
        graph_dir / "campaign_06_null_stress_false_positive_rate.png",
        "Campaign 6 Cumulative False Positive Rate",
        "Trial index",
        "Cumulative false positive rate",
        y_min=0.0,
        y_max=0.05,
    )
    return summary
