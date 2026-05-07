"""Experiment 8: likelihood-based coupling estimation."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gravity_lab.bayesian import coupling_likelihood_grid, summarize_likelihood
from gravity_lab.constants import DEFAULT_PARAMS
from gravity_lab.monte_carlo import simulate_force_samples
from gravity_lab.plotting import plot_likelihood_grid


def run(data_dir, graph_dir, seed: int = 20260510) -> pd.DataFrame:
    """Estimate candidate coupling weights from one simulated active sample."""
    rng = np.random.default_rng(seed)
    params = DEFAULT_PARAMS
    true_coupling = 0.99
    active = simulate_force_samples(
        params["m1"],
        params["m2"],
        params["r"],
        true_coupling,
        params["noise_std"],
        params["trials"],
        rng,
    )
    candidate_couplings = np.linspace(0.95, 1.01, 241)
    grid = coupling_likelihood_grid(
        float(np.mean(active)),
        params["m1"],
        params["m2"],
        params["r"],
        params["noise_std"],
        params["trials"],
        candidate_couplings,
    )
    summary = summarize_likelihood(grid)
    grid["true_coupling"] = true_coupling
    for key, value in summary.items():
        grid[key] = value
    grid.to_csv(data_dir / "exp_08_likelihood_estimation.csv", index=False)
    pd.DataFrame([summary | {"true_coupling": true_coupling}]).to_csv(
        data_dir / "exp_08_likelihood_summary.csv",
        index=False,
    )
    plot_likelihood_grid(grid, graph_dir / "likelihood_coupling_grid.png")
    return grid
