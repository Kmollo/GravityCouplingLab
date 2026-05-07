"""Experiment 13: blind-label protocol simulation."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gravity_lab.constants import DEFAULT_PARAMS
from gravity_lab.monte_carlo import run_detection_trial
from gravity_lab.plotting import plot_lines


def run(data_dir, graph_dir, repeats: int = 200, seed: int = 20260511) -> pd.DataFrame:
    """Run shuffled-label detection trials for null and active conditions."""
    rng = np.random.default_rng(seed)
    couplings = [1.0, 0.9999, 0.99]
    rows = []
    for coupling in couplings:
        for trial_index in range(repeats):
            result = run_detection_trial(
                DEFAULT_PARAMS["m1"],
                DEFAULT_PARAMS["m2"],
                DEFAULT_PARAMS["r"],
                coupling,
                DEFAULT_PARAMS["noise_std"],
                DEFAULT_PARAMS["trials"],
                DEFAULT_PARAMS["alpha"],
                rng,
            )
            label_flipped = bool(rng.integers(0, 2))
            blind_detected = bool(
                result["p_value"] < DEFAULT_PARAMS["alpha"]
                and float(result["mean_difference"]) < 0
            )
            rows.append(
                {
                    "coupling": coupling,
                    "trial_index": trial_index,
                    "label_flipped": label_flipped,
                    "p_value": result["p_value"],
                    "blind_detected_reduced_coupling": blind_detected,
                    "is_true_active": coupling < 1.0,
                }
            )
    raw = pd.DataFrame(rows)
    raw.to_csv(data_dir / "exp_13_blind_protocol_trials.csv", index=False)
    summary = (
        raw.groupby("coupling")
        .agg(
            blind_detection_rate=("blind_detected_reduced_coupling", "mean"),
            mean_p_value=("p_value", "mean"),
            repeats=("trial_index", "count"),
        )
        .reset_index()
    )
    summary.to_csv(data_dir / "exp_13_blind_protocol_summary.csv", index=False)
    plot_lines(
        raw.assign(coupling_label=lambda x: "C=" + x["coupling"].astype(str)),
        "coupling_label",
        "trial_index",
        "p_value",
        graph_dir / "blind_protocol_p_values.png",
        "Blind-Protocol Trial p-values",
        "Trial index",
        "p-value",
        y_min=0.0,
        y_max=1.0,
    )
    return summary
