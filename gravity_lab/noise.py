"""Noise models for simulated measurements."""

from __future__ import annotations

import numpy as np


def add_gaussian_noise(
    true_value: float,
    noise_std: float,
    trials: int,
    rng: np.random.Generator | None = None,
) -> np.ndarray:
    """Return noisy measurements centered on true_value."""
    if noise_std < 0:
        raise ValueError("Noise standard deviation must be non-negative.")
    if trials <= 0:
        raise ValueError("Number of trials must be greater than zero.")
    generator = rng or np.random.default_rng()
    return generator.normal(loc=true_value, scale=noise_std, size=trials)


def add_colored_noise(
    true_value: float,
    white_noise_std: float,
    random_walk_std: float,
    trials: int,
    rng: np.random.Generator | None = None,
) -> np.ndarray:
    """Return measurements with white noise plus low-frequency random walk."""
    if random_walk_std < 0:
        raise ValueError("Random-walk standard deviation must be non-negative.")
    generator = rng or np.random.default_rng()
    white = add_gaussian_noise(true_value, white_noise_std, trials, generator)
    walk = np.cumsum(generator.normal(0.0, random_walk_std, trials))
    walk = walk - np.mean(walk)
    return white + walk
