"""Experiment 18: independent-lab replication meta-analysis."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gravity_lab.analysis import combine_inverse_variance
from gravity_lab.physics import gravitational_force
from gravity_lab.plotting import plot_lines


def run(data_dir, graph_dir, repeats: int = 300, seed: int = 20260516) -> pd.DataFrame:
    """Aggregate simulated independent lab estimates with possible lab bias."""
    rng = np.random.default_rng(seed)
    labs = [
        {"lab": "A", "noise_std": 1e-10, "trials": 10_000},
        {"lab": "B", "noise_std": 3e-11, "trials": 20_000},
        {"lab": "C", "noise_std": 1e-11, "trials": 30_000},
        {"lab": "D", "noise_std": 3e-12, "trials": 50_000},
        {"lab": "E", "noise_std": 1e-12, "trials": 100_000},
    ]
    true_couplings = [1.0, 0.9999, 0.99]
    bias_levels = [0.0, 1e-13, 1e-12]
    normal_force = gravitational_force(1.0, 1.0, 0.1, 1.0)
    rows = []
    for true_coupling in true_couplings:
        true_force = gravitational_force(1.0, 1.0, 0.1, true_coupling)
        for lab_bias_std in bias_levels:
            detections = []
            combined_estimates = []
            combined_errors = []
            for _ in range(repeats):
                estimates = []
                errors = []
                for lab in labs:
                    sem_force = lab["noise_std"] / np.sqrt(lab["trials"])
                    lab_bias = rng.normal(0.0, lab_bias_std)
                    measured_force = rng.normal(true_force + lab_bias, sem_force)
                    c_hat = measured_force / normal_force
                    c_se = sem_force / normal_force
                    estimates.append(c_hat)
                    errors.append(c_se)
                combined, combined_se = combine_inverse_variance(np.array(estimates), np.array(errors))
                upper_95 = combined + 1.96 * combined_se
                detections.append(upper_95 < 1.0)
                combined_estimates.append(combined)
                combined_errors.append(combined_se)
            rows.append(
                {
                    "true_coupling": true_coupling,
                    "lab_bias_std_N": lab_bias_std,
                    "replication_detection_probability": float(np.mean(detections)),
                    "mean_combined_c_hat": float(np.mean(combined_estimates)),
                    "mean_combined_standard_error": float(np.mean(combined_errors)),
                    "repeats": repeats,
                }
            )
    df = pd.DataFrame(rows)
    df.to_csv(data_dir / "exp_18_replication_meta_analysis.csv", index=False)
    plot_lines(
        df.assign(coupling_label=lambda x: "C=" + x["true_coupling"].astype(str)),
        "coupling_label",
        "lab_bias_std_N",
        "replication_detection_probability",
        graph_dir / "replication_meta_analysis.png",
        "Replication Detection Probability Under Lab Bias",
        "Lab bias standard deviation (N)",
        "Replication detection probability",
        y_min=0.0,
        y_max=1.0,
        log_x=True,
    )
    return df
