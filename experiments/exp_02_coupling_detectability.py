"""Experiment 2: detectability of reduced coupling values."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gravity_lab.constants import DEFAULT_C_VALUES, DEFAULT_PARAMS
from gravity_lab.monte_carlo import (
    estimate_detection_probability,
    estimate_false_positive_probability,
    run_detection_trial,
)
from gravity_lab.plotting import plot_detectability_vs_c, plot_force_vs_c


def run(data_dir, graph_dir, repeats: int = 100, seed: int = 20260506) -> pd.DataFrame:
    """Run force-based Monte Carlo detectability simulations."""
    rng = np.random.default_rng(seed)
    rows = []
    params = DEFAULT_PARAMS

    false_positive_probability = estimate_false_positive_probability(
        params["m1"],
        params["m2"],
        params["r"],
        params["noise_std"],
        params["trials"],
        params["alpha"],
        repeats,
        rng,
    )

    for coupling in DEFAULT_C_VALUES:
        trial = run_detection_trial(
            params["m1"],
            params["m2"],
            params["r"],
            coupling,
            params["noise_std"],
            params["trials"],
            params["alpha"],
            rng,
        )
        detection_probability = estimate_detection_probability(
            params["m1"],
            params["m2"],
            params["r"],
            coupling,
            params["noise_std"],
            params["trials"],
            params["alpha"],
            repeats,
            rng,
        )
        trial.update(
            {
                "noise_std": params["noise_std"],
                "trials": params["trials"],
                "alpha": params["alpha"],
                "detection_probability": detection_probability,
                "false_positive_probability": false_positive_probability,
            }
        )
        rows.append(trial)

    df = pd.DataFrame(rows)
    df.to_csv(data_dir / "exp_02_coupling_detectability.csv", index=False)
    plot_force_vs_c(df, graph_dir / "force_vs_c.png")
    plot_detectability_vs_c(df, graph_dir / "detectability_vs_c.png")
    return df
