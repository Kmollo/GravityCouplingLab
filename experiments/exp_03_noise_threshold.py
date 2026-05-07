"""Experiment 3: noise threshold sweep."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gravity_lab.constants import DEFAULT_C_VALUES, DEFAULT_PARAMS
from gravity_lab.monte_carlo import estimate_detection_probability
from gravity_lab.plotting import plot_noise_threshold


def run(data_dir, graph_dir, repeats: int = 50, seed: int = 20260507) -> pd.DataFrame:
    """Sweep sensor noise and estimate detectability for each coupling value."""
    rng = np.random.default_rng(seed)
    params = DEFAULT_PARAMS
    noise_values = np.logspace(-12, -7, 11)
    rows = []

    for coupling in DEFAULT_C_VALUES:
        for noise_std in noise_values:
            probability = estimate_detection_probability(
                params["m1"],
                params["m2"],
                params["r"],
                coupling,
                float(noise_std),
                params["trials"],
                params["alpha"],
                repeats,
                rng,
            )
            rows.append(
                {
                    "coupling": coupling,
                    "noise_std": float(noise_std),
                    "detection_probability": probability,
                    "detected_at_80pct": probability >= 0.8,
                }
            )

    df = pd.DataFrame(rows)
    thresholds = (
        df[(df["coupling"] != 1.0) & (df["detected_at_80pct"])]
        .groupby("coupling")["noise_std"]
        .max()
        .rename("max_noise_for_80pct_detection")
        .reset_index()
    )
    df = df.merge(thresholds, on="coupling", how="left")
    df.to_csv(data_dir / "exp_03_noise_threshold.csv", index=False)
    plot_noise_threshold(df, graph_dir / "noise_threshold_curve.png")
    return df
