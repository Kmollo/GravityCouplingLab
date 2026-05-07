"""Experiment 5: geometry and source-mass sweep."""

from __future__ import annotations

import pandas as pd

from gravity_lab.constants import DEFAULT_PARAMS
from gravity_lab.analysis import signal_to_noise
from gravity_lab.physics import force_difference_from_control, gravitational_force
from gravity_lab.plotting import plot_geometry_heatmap


def run(data_dir, graph_dir) -> pd.DataFrame:
    """Sweep source mass and distance for a representative C=0.99 case."""
    m2 = DEFAULT_PARAMS["m2"]
    noise_std = DEFAULT_PARAMS["noise_std"]
    coupling = 0.99
    masses = [0.1, 0.3, 1.0, 3.0, 10.0, 30.0, 100.0]
    distances = [0.03, 0.05, 0.1, 0.2, 0.5, 1.0]
    rows = []
    for distance in distances:
        for mass in masses:
            force = gravitational_force(mass, m2, distance, coupling)
            difference = force_difference_from_control(mass, m2, distance, coupling)
            rows.append(
                {
                    "m1_kg": mass,
                    "m2_kg": m2,
                    "r_m": distance,
                    "coupling": coupling,
                    "expected_force": force,
                    "expected_difference": difference,
                    "snr": signal_to_noise(difference, noise_std),
                }
            )
    df = pd.DataFrame(rows)
    df.to_csv(data_dir / "exp_05_geometry_sweep.csv", index=False)
    plot_geometry_heatmap(df, graph_dir / "geometry_snr_heatmap.png")
    return df
