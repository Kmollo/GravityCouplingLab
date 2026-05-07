"""Experiment 7: systematic error stress test."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gravity_lab.analysis import two_sample_analysis
from gravity_lab.constants import DEFAULT_C_VALUES, DEFAULT_PARAMS
from gravity_lab.noise import add_gaussian_noise
from gravity_lab.physics import gravitational_force
from gravity_lab.plotting import plot_systematics_sensitivity
from gravity_lab.systematics import apply_systematics


def _one_stress_trial(coupling: float, disturbance_scale: float, rng: np.random.Generator) -> bool:
    params = DEFAULT_PARAMS
    control_force = gravitational_force(params["m1"], params["m2"], params["r"], 1.0)
    active_force = gravitational_force(params["m1"], params["m2"], params["r"], coupling)
    control = add_gaussian_noise(control_force, params["noise_std"], params["trials"], rng)
    active = add_gaussian_noise(active_force, params["noise_std"], params["trials"], rng)
    drift = params["noise_std"] * disturbance_scale
    vibration = 0.5 * params["noise_std"] * disturbance_scale
    calibration = 1e-4 * disturbance_scale
    control = apply_systematics(control, calibration, drift, vibration, 2.0, rng)
    active = apply_systematics(active, calibration, drift, vibration, 2.0, rng)
    result = two_sample_analysis(
        control,
        active,
        active_force - control_force,
        params["noise_std"],
        params["alpha"],
    )
    return bool(result["detectable"])


def run(data_dir, graph_dir, repeats: int = 40, seed: int = 20260509) -> pd.DataFrame:
    """Estimate detection robustness under increasing systematic disturbance."""
    rng = np.random.default_rng(seed)
    disturbance_scales = [0.0, 0.1, 0.3, 1.0, 3.0, 10.0]
    rows = []
    for coupling in DEFAULT_C_VALUES:
        for scale in disturbance_scales:
            detections = sum(_one_stress_trial(coupling, scale, rng) for _ in range(repeats))
            rows.append(
                {
                    "coupling": coupling,
                    "disturbance_scale": scale,
                    "detection_probability": detections / repeats,
                    "repeats": repeats,
                }
            )
    df = pd.DataFrame(rows)
    df.to_csv(data_dir / "exp_07_systematics_stress.csv", index=False)
    plot_systematics_sensitivity(df, graph_dir / "systematics_sensitivity.png")
    return df
