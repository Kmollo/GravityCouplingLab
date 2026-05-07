"""Experiment 17: environmental control-channel correction."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gravity_lab.constants import DEFAULT_PARAMS
from gravity_lab.physics import gravitational_force
from gravity_lab.plotting import plot_lines


def _ols_label_effect(force: np.ndarray, label: np.ndarray, monitor: np.ndarray) -> float:
    design = np.column_stack([np.ones(len(force)), label, monitor])
    coefficients, *_ = np.linalg.lstsq(design, force, rcond=None)
    return float(coefficients[1])


def run(data_dir, graph_dir, repeats: int = 120, seed: int = 20260515) -> pd.DataFrame:
    """Test whether a monitor channel can reduce spurious active-control bias."""
    rng = np.random.default_rng(seed)
    coupling = 0.9999
    normal_force = gravitational_force(1.0, 1.0, 0.1, 1.0)
    active_force = gravitational_force(1.0, 1.0, 0.1, coupling)
    true_delta = active_force - normal_force
    beta = 5e-11
    monitor_shifts = [0.0, 0.2, 0.5, 1.0, 2.0, 5.0]
    n = DEFAULT_PARAMS["trials"]
    rows = []
    for shift in monitor_shifts:
        raw_errors = []
        corrected_errors = []
        for _ in range(repeats):
            control_monitor = rng.normal(0.0, 1.0, n)
            active_monitor = rng.normal(shift, 1.0, n)
            control = normal_force + beta * control_monitor + rng.normal(0.0, DEFAULT_PARAMS["noise_std"], n)
            active = active_force + beta * active_monitor + rng.normal(0.0, DEFAULT_PARAMS["noise_std"], n)
            raw_delta = float(np.mean(active) - np.mean(control))
            force = np.concatenate([control, active])
            label = np.concatenate([np.zeros(n), np.ones(n)])
            monitor = np.concatenate([control_monitor, active_monitor])
            corrected_delta = _ols_label_effect(force, label, monitor)
            raw_errors.append(abs(raw_delta - true_delta))
            corrected_errors.append(abs(corrected_delta - true_delta))
        rows.extend(
            [
                {
                    "method": "raw_difference",
                    "monitor_shift": shift,
                    "mean_absolute_delta_error_N": float(np.mean(raw_errors)),
                    "true_delta_N": true_delta,
                },
                {
                    "method": "control_channel_corrected",
                    "monitor_shift": shift,
                    "mean_absolute_delta_error_N": float(np.mean(corrected_errors)),
                    "true_delta_N": true_delta,
                },
            ]
        )
    df = pd.DataFrame(rows)
    df.to_csv(data_dir / "exp_17_control_channel_correction.csv", index=False)
    plot_lines(
        df,
        "method",
        "monitor_shift",
        "mean_absolute_delta_error_N",
        graph_dir / "control_channel_correction.png",
        "Environmental Monitor Correction",
        "Active-control monitor shift",
        "Mean absolute delta error (N)",
        log_y=True,
    )
    return df
