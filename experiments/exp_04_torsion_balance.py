"""Experiment 4: simplified torsion balance model."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gravity_lab.constants import DEFAULT_C_VALUES, DEFAULT_PARAMS
from gravity_lab.plotting import plot_torsion_angle_shift
from gravity_lab.torsion_balance import run_torsion_trial


def run(data_dir, graph_dir, seed: int = 20260508) -> pd.DataFrame:
    """Estimate angular deflection shifts in a simplified torsion balance."""
    rng = np.random.default_rng(seed)
    params = DEFAULT_PARAMS
    lever_arm = 0.25
    torsion_constant = 1e-8
    angular_noise_std = params["noise_std"] * lever_arm / torsion_constant
    rows = []

    for coupling in DEFAULT_C_VALUES:
        trial = run_torsion_trial(
            params["m1"],
            params["m2"],
            params["r"],
            coupling,
            lever_arm,
            torsion_constant,
            angular_noise_std,
            params["trials"],
            params["alpha"],
            rng,
        )
        trial.update(
            {
                "lever_arm_m": lever_arm,
                "torsion_constant_Nm_per_rad": torsion_constant,
                "angular_noise_std_rad": angular_noise_std,
                "trials": params["trials"],
                "alpha": params["alpha"],
            }
        )
        rows.append(trial)

    df = pd.DataFrame(rows)
    df.to_csv(data_dir / "exp_04_torsion_balance.csv", index=False)
    plot_torsion_angle_shift(df, graph_dir / "torsion_angle_shift_vs_c.png")
    return df
