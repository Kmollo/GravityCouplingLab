"""Experiment 12: systematic offsets that masquerade as reduced coupling."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gravity_lab.constants import DEFAULT_ALPHA, DEFAULT_PARAMS
from gravity_lab.physics import gravitational_force
from gravity_lab.plotting import plot_single_line
from gravity_lab.power import two_sample_power


def run(data_dir, graph_dir) -> pd.DataFrame:
    """Estimate false detection risk from active-only force offsets."""
    normal_force = gravitational_force(
        DEFAULT_PARAMS["m1"],
        DEFAULT_PARAMS["m2"],
        DEFAULT_PARAMS["r"],
        1.0,
    )
    fractions = np.logspace(-8, -1, 36)
    rows = []
    for fraction in fractions:
        spurious_difference = -normal_force * float(fraction)
        rows.append(
            {
                "spurious_fraction_of_normal_force": float(fraction),
                "spurious_difference_N": spurious_difference,
                "apparent_coupling": 1.0 - float(fraction),
                "false_detection_probability": two_sample_power(
                    spurious_difference,
                    DEFAULT_PARAMS["noise_std"],
                    DEFAULT_PARAMS["trials"],
                    DEFAULT_ALPHA,
                ),
            }
        )
    df = pd.DataFrame(rows)
    df.to_csv(data_dir / "exp_12_systematic_masquerade.csv", index=False)
    plot_single_line(
        df,
        "spurious_fraction_of_normal_force",
        "false_detection_probability",
        graph_dir / "systematic_masquerade_false_detection.png",
        "False Detection From Active-Only Systematic Offset",
        "Spurious offset / normal force",
        "False detection probability",
        y_min=0.0,
        y_max=1.0,
        log_x=True,
    )
    return df
