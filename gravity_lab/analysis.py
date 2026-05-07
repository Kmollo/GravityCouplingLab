"""Statistical analysis helpers for detectability studies."""

from __future__ import annotations

from math import erfc, sqrt

import numpy as np


def cohens_d(control: np.ndarray, active: np.ndarray) -> float:
    """Return Cohen's d for two independent samples."""
    n_control = len(control)
    n_active = len(active)
    if n_control < 2 or n_active < 2:
        return 0.0

    var_control = np.var(control, ddof=1)
    var_active = np.var(active, ddof=1)
    pooled = ((n_control - 1) * var_control + (n_active - 1) * var_active) / (
        n_control + n_active - 2
    )
    if pooled <= 0:
        return 0.0
    return float((np.mean(active) - np.mean(control)) / np.sqrt(pooled))


def signal_to_noise(mean_difference: float, noise_std: float) -> float:
    """Return absolute signal-to-noise ratio against the supplied noise level."""
    if noise_std <= 0:
        return float("inf") if mean_difference else 0.0
    return abs(mean_difference) / noise_std


def welch_t_test_p_value(control: np.ndarray, active: np.ndarray) -> float:
    """Return a two-sided p-value for a Welch-style comparison.

    The project avoids requiring SciPy at runtime. With the default 10,000
    samples per condition, the normal approximation to Welch's t statistic is
    a practical and conservative dependency-free choice for this simulation.
    """
    n_control = len(control)
    n_active = len(active)
    if n_control < 2 or n_active < 2:
        return 1.0

    mean_delta = float(np.mean(active) - np.mean(control))
    var_control = float(np.var(control, ddof=1))
    var_active = float(np.var(active, ddof=1))
    standard_error = sqrt(var_control / n_control + var_active / n_active)
    if standard_error == 0:
        return 0.0 if mean_delta else 1.0

    z_score = abs(mean_delta / standard_error)
    return erfc(z_score / sqrt(2.0))


def two_sample_analysis(
    control: np.ndarray,
    active: np.ndarray,
    expected_difference: float,
    noise_std: float,
    alpha: float,
) -> dict[str, float | bool]:
    """Compare control and active samples with a Welch-style two-sample test."""
    p_value = welch_t_test_p_value(control, active)
    mean_control = float(np.mean(control))
    mean_active = float(np.mean(active))
    mean_difference = mean_active - mean_control
    return {
        "control_mean": mean_control,
        "active_mean": mean_active,
        "active_std": float(np.std(active, ddof=1)),
        "mean_difference": float(mean_difference),
        "expected_difference": float(expected_difference),
        "p_value": float(p_value),
        "effect_size": cohens_d(control, active),
        "snr": signal_to_noise(expected_difference, noise_std),
        "detectable": bool(p_value < alpha),
    }


def infer_coupling_from_mean(
    measured_force_mean: float,
    normal_force: float,
) -> float:
    """Infer the coupling factor from a measured mean force."""
    if normal_force == 0:
        raise ValueError("Normal force must be non-zero.")
    return measured_force_mean / normal_force


def standard_error(noise_std: float, trials: int) -> float:
    """Return standard error of the mean for independent samples."""
    if trials <= 0:
        raise ValueError("Trials must be greater than zero.")
    return noise_std / sqrt(trials)


def combine_inverse_variance(estimates: np.ndarray, standard_errors: np.ndarray) -> tuple[float, float]:
    """Combine estimates with inverse-variance weighting."""
    if len(estimates) != len(standard_errors):
        raise ValueError("Estimates and errors must have the same length.")
    variances = standard_errors**2
    valid = variances > 0
    if not np.any(valid):
        return float(np.mean(estimates)), float("inf")
    weights = 1.0 / variances[valid]
    combined = float(np.sum(weights * estimates[valid]) / np.sum(weights))
    combined_se = float(1.0 / np.sqrt(np.sum(weights)))
    return combined, combined_se
