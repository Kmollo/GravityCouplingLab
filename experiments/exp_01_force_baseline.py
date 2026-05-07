"""Experiment 1: baseline Newtonian force calculation."""

from __future__ import annotations

import pandas as pd

from gravity_lab.constants import DEFAULT_PARAMS
from gravity_lab.physics import gravitational_force


def run(data_dir, graph_dir=None) -> pd.DataFrame:
    """Calculate force between two 1 kg masses separated by 0.1 m."""
    force = gravitational_force(
        DEFAULT_PARAMS["m1"],
        DEFAULT_PARAMS["m2"],
        DEFAULT_PARAMS["r"],
        coupling=1.0,
    )
    df = pd.DataFrame(
        [
            {
                "m1_kg": DEFAULT_PARAMS["m1"],
                "m2_kg": DEFAULT_PARAMS["m2"],
                "r_m": DEFAULT_PARAMS["r"],
                "coupling": 1.0,
                "force_N": force,
            }
        ]
    )
    df.to_csv(data_dir / "exp_01_force_baseline.csv", index=False)
    print(f"Experiment 1 baseline force: {force:.6e} N")
    return df
