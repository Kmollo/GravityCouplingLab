"""Experiment 16: multi-setup inverse-variance coupling inference."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gravity_lab.analysis import combine_inverse_variance, infer_coupling_from_mean, standard_error
from gravity_lab.physics import gravitational_force
from gravity_lab.plotting import plot_single_line


def run(data_dir, graph_dir, seed: int = 20260514) -> pd.DataFrame:
    """Combine several simulated apparatus geometries into one C estimate."""
    rng = np.random.default_rng(seed)
    setups = [
        {"setup": "default_bench", "m1": 1.0, "m2": 1.0, "r": 0.1, "noise_std": 1e-10, "trials": 10_000},
        {"setup": "heavy_close", "m1": 1_000.0, "m2": 1.0, "r": 0.03, "noise_std": 1e-11, "trials": 30_000},
        {"setup": "large_far", "m1": 10_000.0, "m2": 1.0, "r": 0.3, "noise_std": 1e-12, "trials": 100_000},
        {"setup": "attonewton_microforce", "m1": 1.0, "m2": 1.0, "r": 0.01, "noise_std": 5.6e-18, "trials": 1_000},
    ]
    true_couplings = [0.999999, 0.9999, 0.99]
    rows = []
    for true_coupling in true_couplings:
        estimates = []
        errors = []
        for setup in setups:
            normal_force = gravitational_force(setup["m1"], setup["m2"], setup["r"], 1.0)
            true_force = gravitational_force(setup["m1"], setup["m2"], setup["r"], true_coupling)
            sem = standard_error(setup["noise_std"], setup["trials"])
            measured_mean = rng.normal(true_force, sem)
            c_hat = infer_coupling_from_mean(measured_mean, normal_force)
            c_se = sem / normal_force
            estimates.append(c_hat)
            errors.append(c_se)
            rows.append(
                {
                    "true_coupling": true_coupling,
                    "setup": setup["setup"],
                    "c_hat": c_hat,
                    "c_standard_error": c_se,
                    "normal_force_N": normal_force,
                    "noise_std_N": setup["noise_std"],
                    "trials": setup["trials"],
                    "combined_c_hat": np.nan,
                    "combined_standard_error": np.nan,
                }
            )
        combined, combined_se = combine_inverse_variance(np.array(estimates), np.array(errors))
        rows.append(
            {
                "true_coupling": true_coupling,
                "setup": "combined",
                "c_hat": combined,
                "c_standard_error": combined_se,
                "normal_force_N": np.nan,
                "noise_std_N": np.nan,
                "trials": np.nan,
                "combined_c_hat": combined,
                "combined_standard_error": combined_se,
            }
        )
    df = pd.DataFrame(rows)
    df.to_csv(data_dir / "exp_16_multi_setup_inference.csv", index=False)
    combined = df[df["setup"] == "combined"].copy()
    combined["abs_error"] = (combined["c_hat"] - combined["true_coupling"]).abs()
    plot_single_line(
        combined,
        "true_coupling",
        "combined_standard_error",
        graph_dir / "multi_setup_combined_uncertainty.png",
        "Combined Coupling Uncertainty Across Setups",
        "True coupling C",
        "Combined standard error",
        log_y=True,
    )
    return df
