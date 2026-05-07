"""Experiment 11: constrained geometry optimizer."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gravity_lab.constants import DEFAULT_PARAMS
from gravity_lab.analysis import signal_to_noise
from gravity_lab.physics import force_difference_from_control
from gravity_lab.plotting import plot_single_line


def _sphere_radius(mass_kg: float, density_kg_m3: float) -> float:
    return ((3.0 * mass_kg) / (4.0 * np.pi * density_kg_m3)) ** (1.0 / 3.0)


def run(data_dir, graph_dir) -> pd.DataFrame:
    """Search feasible point-mass-like geometries for C=0.999999."""
    coupling = 0.999999
    density = 19_300.0
    clearance = 0.005
    masses = np.logspace(0, 5, 41)
    distances = np.logspace(-2, 0, 41)
    rows = []
    for mass in masses:
        radius = _sphere_radius(float(mass), density)
        for distance in distances:
            feasible = distance > radius + clearance
            difference = force_difference_from_control(float(mass), 1.0, float(distance), coupling)
            rows.append(
                {
                    "m1_kg": float(mass),
                    "r_m": float(distance),
                    "source_radius_m": radius,
                    "minimum_clear_distance_m": radius + clearance,
                    "feasible_simple_geometry": feasible,
                    "expected_difference_N": difference,
                    "snr": signal_to_noise(difference, DEFAULT_PARAMS["noise_std"]),
                }
            )
    df = pd.DataFrame(rows)
    ranked = df[df["feasible_simple_geometry"]].sort_values("snr", ascending=False).copy()
    ranked["rank"] = range(1, len(ranked) + 1)
    df.to_csv(data_dir / "exp_11_geometry_optimizer_all.csv", index=False)
    ranked.head(50).to_csv(data_dir / "exp_11_geometry_optimizer_top50.csv", index=False)
    plot_single_line(
        ranked.head(50),
        "rank",
        "snr",
        graph_dir / "geometry_optimizer_top50.png",
        "Top Feasible Geometry Scores for C=0.999999",
        "Rank",
        "SNR",
        log_y=True,
    )
    return ranked.head(50)
