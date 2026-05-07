"""Experiment 15: non-Gaussian noise robustness."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gravity_lab.analysis import two_sample_analysis
from gravity_lab.constants import DEFAULT_PARAMS
from gravity_lab.physics import gravitational_force
from gravity_lab.plotting import plot_lines


def _noise(model: str, center: float, n: int, rng: np.random.Generator) -> np.ndarray:
    sigma = DEFAULT_PARAMS["noise_std"]
    if model == "gaussian":
        return rng.normal(center, sigma, n)
    if model == "student_t_df3":
        return center + rng.standard_t(3, n) * sigma / np.sqrt(3)
    if model == "one_percent_outliers":
        values = rng.normal(center, sigma, n)
        mask = rng.random(n) < 0.01
        values[mask] += rng.normal(0.0, 20 * sigma, int(np.sum(mask)))
        return values
    raise ValueError(f"Unknown noise model: {model}")


def run(data_dir, graph_dir, repeats: int = 80, seed: int = 20260513) -> pd.DataFrame:
    """Compare detection stability under heavy-tailed and outlier noise."""
    rng = np.random.default_rng(seed)
    models = ["gaussian", "student_t_df3", "one_percent_outliers"]
    couplings = [1.0, 0.9999, 0.99]
    rows = []
    for model in models:
        for coupling in couplings:
            detections = []
            p_values = []
            for _ in range(repeats):
                control_force = gravitational_force(1.0, 1.0, 0.1, 1.0)
                active_force = gravitational_force(1.0, 1.0, 0.1, coupling)
                control = _noise(model, control_force, DEFAULT_PARAMS["trials"], rng)
                active = _noise(model, active_force, DEFAULT_PARAMS["trials"], rng)
                result = two_sample_analysis(
                    control,
                    active,
                    active_force - control_force,
                    DEFAULT_PARAMS["noise_std"],
                    DEFAULT_PARAMS["alpha"],
                )
                detections.append(bool(result["detectable"]))
                p_values.append(float(result["p_value"]))
            rows.append(
                {
                    "noise_model": model,
                    "coupling": coupling,
                    "detection_probability": float(np.mean(detections)),
                    "median_p_value": float(np.median(p_values)),
                    "repeats": repeats,
                }
            )
    df = pd.DataFrame(rows)
    df.to_csv(data_dir / "exp_15_non_gaussian_noise.csv", index=False)
    plot_lines(
        df.assign(coupling_label=lambda x: "C=" + x["coupling"].astype(str)),
        "noise_model",
        "coupling",
        "detection_probability",
        graph_dir / "non_gaussian_noise_robustness.png",
        "Noise-Model Robustness",
        "Coupling factor C",
        "Detection probability",
        y_min=0.0,
        y_max=1.0,
    )
    return df
