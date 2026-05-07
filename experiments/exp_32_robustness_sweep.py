"""Experiment 32: robustness sweep."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gravity_lab.analysis import two_sample_analysis
from gravity_lab.constants import DEFAULT_PARAMS
from gravity_lab.physics import gravitational_force
from gravity_lab.plotting import plot_lines


def _sample_measurements(
    center: float,
    noise_std: float,
    trials: int,
    outlier_probability: float,
    rng: np.random.Generator,
) -> np.ndarray:
    values = rng.normal(center, noise_std, trials)
    if outlier_probability > 0:
        mask = rng.random(trials) < outlier_probability
        values[mask] += rng.normal(0.0, 20.0 * noise_std, int(np.sum(mask)))
    return values


def run(data_dir, graph_dir, report_dir, repeats: int = 120, seed: int = 20260700) -> pd.DataFrame:
    """Stress campaign conclusions under degraded noise and sampling conditions."""
    rng = np.random.default_rng(seed)
    targets = [0.99, 0.999, 0.9991]
    scenarios = [
        {
            "scenario": "baseline",
            "noise_multiplier": 1.0,
            "trial_multiplier": 1.0,
            "outlier_probability": 0.0,
            "systematic_fraction_of_signal": 0.0,
        },
        {
            "scenario": "noise_2x",
            "noise_multiplier": 2.0,
            "trial_multiplier": 1.0,
            "outlier_probability": 0.0,
            "systematic_fraction_of_signal": 0.0,
        },
        {
            "scenario": "noise_5x",
            "noise_multiplier": 5.0,
            "trial_multiplier": 1.0,
            "outlier_probability": 0.0,
            "systematic_fraction_of_signal": 0.0,
        },
        {
            "scenario": "half_trials",
            "noise_multiplier": 1.0,
            "trial_multiplier": 0.5,
            "outlier_probability": 0.0,
            "systematic_fraction_of_signal": 0.0,
        },
        {
            "scenario": "one_percent_outliers",
            "noise_multiplier": 1.0,
            "trial_multiplier": 1.0,
            "outlier_probability": 0.01,
            "systematic_fraction_of_signal": 0.0,
        },
        {
            "scenario": "ten_percent_signal_bias",
            "noise_multiplier": 1.0,
            "trial_multiplier": 1.0,
            "outlier_probability": 0.0,
            "systematic_fraction_of_signal": 0.10,
        },
        {
            "scenario": "combined_stress",
            "noise_multiplier": 2.0,
            "trial_multiplier": 0.5,
            "outlier_probability": 0.01,
            "systematic_fraction_of_signal": 0.10,
        },
    ]
    rows = []
    for scenario_index, scenario in enumerate(scenarios, start=1):
        noise_std = DEFAULT_PARAMS["noise_std"] * scenario["noise_multiplier"]
        trials = max(100, int(DEFAULT_PARAMS["trials"] * scenario["trial_multiplier"]))
        for coupling in targets:
            normal_force = gravitational_force(DEFAULT_PARAMS["m1"], DEFAULT_PARAMS["m2"], DEFAULT_PARAMS["r"], 1.0)
            active_force = gravitational_force(DEFAULT_PARAMS["m1"], DEFAULT_PARAMS["m2"], DEFAULT_PARAMS["r"], coupling)
            expected_difference = active_force - normal_force
            active_bias = scenario["systematic_fraction_of_signal"] * expected_difference
            detections = []
            recovery_errors = []
            for _ in range(repeats):
                control = _sample_measurements(normal_force, noise_std, trials, scenario["outlier_probability"], rng)
                active = _sample_measurements(
                    active_force + active_bias,
                    noise_std,
                    trials,
                    scenario["outlier_probability"],
                    rng,
                )
                result = two_sample_analysis(
                    control,
                    active,
                    expected_difference,
                    noise_std,
                    alpha=0.01,
                )
                detections.append(bool(result["p_value"] < 0.01 and result["mean_difference"] < 0))
                c_hat = float(np.mean(active) / normal_force)
                recovery_errors.append(abs(c_hat - coupling))

            null_detections = []
            for _ in range(repeats):
                control = _sample_measurements(normal_force, noise_std, trials, scenario["outlier_probability"], rng)
                active = _sample_measurements(normal_force, noise_std, trials, scenario["outlier_probability"], rng)
                result = two_sample_analysis(control, active, 0.0, noise_std, alpha=0.01)
                null_detections.append(bool(result["p_value"] < 0.01 and result["mean_difference"] < 0))

            detection_rate = float(np.mean(detections))
            false_positive_rate = float(np.mean(null_detections))
            median_error = float(np.median(recovery_errors))
            rows.append(
                {
                    "scenario_index": scenario_index,
                    "scenario": scenario["scenario"],
                    "target_coupling": coupling,
                    "coupling_reduction": 1.0 - coupling,
                    "noise_multiplier": scenario["noise_multiplier"],
                    "trial_multiplier": scenario["trial_multiplier"],
                    "outlier_probability": scenario["outlier_probability"],
                    "systematic_fraction_of_signal": scenario["systematic_fraction_of_signal"],
                    "detection_rate": detection_rate,
                    "false_positive_rate": false_positive_rate,
                    "median_recovery_abs_error": median_error,
                    "passes_robustness_gate": bool(
                        detection_rate >= 0.95
                        and false_positive_rate <= 0.01
                        and median_error <= 2e-4
                    ),
                }
            )

    df = pd.DataFrame(rows)
    df.to_csv(data_dir / "exp_32_robustness_sweep.csv", index=False)
    plot_lines(
        df.assign(target_label=lambda x: "C=" + x["target_coupling"].astype(str)),
        "target_label",
        "scenario_index",
        "detection_rate",
        graph_dir / "robustness_sweep_detection_rate.png",
        "Robustness Sweep Detection Rate",
        "Scenario index",
        "Detection rate",
        y_min=0.0,
        y_max=1.0,
    )
    plot_lines(
        df.assign(target_label=lambda x: "C=" + x["target_coupling"].astype(str)),
        "target_label",
        "scenario_index",
        "false_positive_rate",
        graph_dir / "robustness_sweep_false_positive_rate.png",
        "Robustness Sweep False Positive Rate",
        "Scenario index",
        "False positive rate",
        y_min=0.0,
        y_max=0.1,
    )

    report = [
        "# Experiment 32 Robustness Sweep",
        "",
        "## Purpose",
        "",
        "Stress the campaign conclusions under degraded noise, fewer samples, outliers, and active-channel bias.",
        "",
        "## Results",
        "",
        "```text",
        df.to_string(index=False),
        "```",
    ]
    (report_dir / "exp_32_robustness_sweep_report.md").write_text(
        "\n".join(report),
        encoding="utf-8",
    )
    return df
