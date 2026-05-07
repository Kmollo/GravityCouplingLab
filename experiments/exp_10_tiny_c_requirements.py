"""Experiment 10: requirements for very small coupling changes."""

from __future__ import annotations

import pandas as pd

from gravity_lab.constants import DEFAULT_ALPHA, DEFAULT_PARAMS
from gravity_lab.physics import force_difference_from_control
from gravity_lab.plotting import plot_lines
from gravity_lab.power import required_trials_per_condition


def run(data_dir, graph_dir) -> pd.DataFrame:
    """Find required force noise and trials for tiny coupling changes."""
    couplings = [0.999999, 0.9999, 0.99]
    masses = [1, 10, 100, 1_000, 10_000]
    distances = [0.01, 0.03, 0.1, 0.3, 1.0]
    target_snr = 5.0
    rows = []
    for coupling in couplings:
        for mass in masses:
            for distance in distances:
                difference = force_difference_from_control(mass, 1.0, distance, coupling)
                required_noise = abs(difference) / target_snr
                required_trials = required_trials_per_condition(
                    difference,
                    DEFAULT_PARAMS["noise_std"],
                    DEFAULT_ALPHA,
                    target_power=0.8,
                )
                rows.append(
                    {
                        "coupling": coupling,
                        "m1_kg": mass,
                        "m2_kg": 1.0,
                        "r_m": distance,
                        "expected_difference_N": difference,
                        "required_noise_for_snr5_N": required_noise,
                        "required_trials_at_default_noise": required_trials,
                    }
                )
    df = pd.DataFrame(rows)
    df.to_csv(data_dir / "exp_10_tiny_c_requirements.csv", index=False)
    plot_lines(
        df[df["coupling"] == 0.999999].assign(distance_label=lambda x: "r=" + x["r_m"].astype(str)),
        "distance_label",
        "m1_kg",
        "required_noise_for_snr5_N",
        graph_dir / "tiny_c_required_noise.png",
        "Required Noise for C=0.999999 at SNR=5",
        "Source mass m1 (kg)",
        "Required force noise (N)",
        log_x=True,
        log_y=True,
    )
    return df
