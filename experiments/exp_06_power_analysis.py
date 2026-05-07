"""Experiment 6: analytical power and sample-size planning."""

from __future__ import annotations

import pandas as pd

from gravity_lab.constants import DEFAULT_C_VALUES, DEFAULT_PARAMS
from gravity_lab.physics import force_difference_from_control
from gravity_lab.plotting import plot_power_curve
from gravity_lab.power import required_trials_per_condition, two_sample_power


def run(data_dir, graph_dir) -> pd.DataFrame:
    """Estimate power across sample sizes and required trials for 80% power."""
    params = DEFAULT_PARAMS
    trial_grid = [100, 300, 1_000, 3_000, 10_000, 30_000, 100_000, 300_000]
    rows = []
    for coupling in DEFAULT_C_VALUES:
        difference = force_difference_from_control(params["m1"], params["m2"], params["r"], coupling)
        required_80 = required_trials_per_condition(
            difference,
            params["noise_std"],
            params["alpha"],
            target_power=0.8,
        )
        for trials in trial_grid:
            rows.append(
                {
                    "coupling": coupling,
                    "trials_per_condition": trials,
                    "expected_difference": difference,
                    "power": two_sample_power(difference, params["noise_std"], trials, params["alpha"]),
                    "required_trials_for_80pct_power": required_80,
                }
            )
    df = pd.DataFrame(rows)
    df.to_csv(data_dir / "exp_06_power_analysis.csv", index=False)
    plot_power_curve(df, graph_dir / "power_curve.png")
    return df
