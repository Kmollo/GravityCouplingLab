"""Likelihood scoring for candidate coupling factors."""

from __future__ import annotations

import numpy as np
import pandas as pd

from .physics import gravitational_force


def coupling_likelihood_grid(
    observed_active_mean: float,
    m1: float,
    m2: float,
    r: float,
    noise_std: float,
    trials: int,
    candidate_couplings: np.ndarray,
) -> pd.DataFrame:
    """Score candidate C values using a Gaussian likelihood for the mean."""
    if noise_std <= 0:
        raise ValueError("Noise standard deviation must be positive.")
    standard_error = noise_std / np.sqrt(trials)
    log_likelihoods = []
    for coupling in candidate_couplings:
        expected = gravitational_force(m1, m2, r, float(coupling))
        residual = observed_active_mean - expected
        log_likelihood = -0.5 * (residual / standard_error) ** 2
        log_likelihoods.append(float(log_likelihood))

    log_values = np.array(log_likelihoods)
    shifted = log_values - np.max(log_values)
    posterior = np.exp(shifted)
    posterior = posterior / posterior.sum()
    return pd.DataFrame(
        {
            "coupling": candidate_couplings,
            "log_likelihood": log_values,
            "posterior_weight": posterior,
        }
    )


def summarize_likelihood(grid: pd.DataFrame) -> dict[str, float]:
    """Return maximum-likelihood and central interval summaries."""
    ordered = grid.sort_values("coupling").copy()
    cumulative = ordered["posterior_weight"].cumsum()
    lower = ordered.loc[cumulative >= 0.025, "coupling"].iloc[0]
    upper = ordered.loc[cumulative >= 0.975, "coupling"].iloc[0]
    best = grid.loc[grid["posterior_weight"].idxmax()]
    return {
        "best_coupling": float(best["coupling"]),
        "best_posterior_weight": float(best["posterior_weight"]),
        "credible_low_95": float(lower),
        "credible_high_95": float(upper),
    }
