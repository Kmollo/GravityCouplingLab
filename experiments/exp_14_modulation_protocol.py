"""Experiment 14: modulation protocol under drift."""

from __future__ import annotations

from math import erfc, sqrt

import numpy as np
import pandas as pd

from gravity_lab.constants import DEFAULT_PARAMS
from gravity_lab.physics import gravitational_force
from gravity_lab.plotting import plot_lines


def _p_value_from_mean_delta(deltas: np.ndarray) -> float:
    if len(deltas) < 2:
        return 1.0
    se = float(np.std(deltas, ddof=1) / np.sqrt(len(deltas)))
    if se == 0:
        return 0.0 if np.mean(deltas) else 1.0
    z = abs(float(np.mean(deltas)) / se)
    return erfc(z / sqrt(2.0))


def _blocked_trial(coupling: float, drift_amplitude: float, rng: np.random.Generator) -> float:
    n = DEFAULT_PARAMS["trials"]
    control_force = gravitational_force(1.0, 1.0, 0.1, 1.0)
    active_force = gravitational_force(1.0, 1.0, 0.1, coupling)
    drift = np.linspace(-0.5 * drift_amplitude, 0.5 * drift_amplitude, 2 * n)
    control = rng.normal(control_force, DEFAULT_PARAMS["noise_std"], n) + drift[:n]
    active = rng.normal(active_force, DEFAULT_PARAMS["noise_std"], n) + drift[n:]
    deltas = active - control
    return _p_value_from_mean_delta(deltas)


def _alternating_trial(coupling: float, drift_amplitude: float, rng: np.random.Generator) -> float:
    n = DEFAULT_PARAMS["trials"]
    control_force = gravitational_force(1.0, 1.0, 0.1, 1.0)
    active_force = gravitational_force(1.0, 1.0, 0.1, coupling)
    drift = np.linspace(-0.5 * drift_amplitude, 0.5 * drift_amplitude, 2 * n)
    control = rng.normal(control_force, DEFAULT_PARAMS["noise_std"], n) + drift[0::2]
    active = rng.normal(active_force, DEFAULT_PARAMS["noise_std"], n) + drift[1::2]
    deltas = active - control
    return _p_value_from_mean_delta(deltas)


def run(data_dir, graph_dir, repeats: int = 100, seed: int = 20260512) -> pd.DataFrame:
    """Compare blocked and alternating protocols for drift rejection."""
    rng = np.random.default_rng(seed)
    coupling = 0.9999
    drift_scales = [0.0, 0.1, 0.3, 1.0, 3.0, 10.0]
    rows = []
    for scale in drift_scales:
        drift_amplitude = DEFAULT_PARAMS["noise_std"] * scale
        for protocol, runner in [
            ("blocked", _blocked_trial),
            ("alternating", _alternating_trial),
        ]:
            p_values = [runner(coupling, drift_amplitude, rng) for _ in range(repeats)]
            rows.append(
                {
                    "protocol": protocol,
                    "coupling": coupling,
                    "drift_scale": scale,
                    "drift_amplitude_N": drift_amplitude,
                    "detection_probability": float(np.mean(np.array(p_values) < DEFAULT_PARAMS["alpha"])),
                    "median_p_value": float(np.median(p_values)),
                }
            )
    df = pd.DataFrame(rows)
    df.to_csv(data_dir / "exp_14_modulation_protocol.csv", index=False)
    plot_lines(
        df,
        "protocol",
        "drift_scale",
        "detection_probability",
        graph_dir / "modulation_protocol_drift_rejection.png",
        "Blocked vs Alternating Protocol Under Drift",
        "Drift scale",
        "Detection probability",
        y_min=0.0,
        y_max=1.0,
        log_x=True,
    )
    return df
