"""Analytical power and sample-size calculations."""

from __future__ import annotations

from math import erf, sqrt


def normal_cdf(z_score: float) -> float:
    """Return the standard normal cumulative probability."""
    return 0.5 * (1.0 + erf(z_score / sqrt(2.0)))


def normal_ppf(probability: float) -> float:
    """Approximate the inverse standard normal CDF.

    Uses Peter John Acklam's rational approximation. Accuracy is sufficient
    for planning-level simulation power estimates.
    """
    if probability <= 0 or probability >= 1:
        raise ValueError("Probability must be between 0 and 1.")

    a = [
        -3.969683028665376e01,
        2.209460984245205e02,
        -2.759285104469687e02,
        1.383577518672690e02,
        -3.066479806614716e01,
        2.506628277459239e00,
    ]
    b = [
        -5.447609879822406e01,
        1.615858368580409e02,
        -1.556989798598866e02,
        6.680131188771972e01,
        -1.328068155288572e01,
    ]
    c = [
        -7.784894002430293e-03,
        -3.223964580411365e-01,
        -2.400758277161838e00,
        -2.549732539343734e00,
        4.374664141464968e00,
        2.938163982698783e00,
    ]
    d = [
        7.784695709041462e-03,
        3.224671290700398e-01,
        2.445134137142996e00,
        3.754408661907416e00,
    ]

    low = 0.02425
    high = 1.0 - low
    if probability < low:
        q = sqrt(-2.0 * __import__("math").log(probability))
        return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / (
            (((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1.0
        )
    if probability > high:
        q = sqrt(-2.0 * __import__("math").log(1.0 - probability))
        return -(((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / (
            (((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1.0
        )

    q = probability - 0.5
    r = q * q
    return (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * q / (
        ((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1.0
    )


def two_sample_power(
    mean_difference: float,
    noise_std: float,
    trials_per_condition: int,
    alpha: float,
) -> float:
    """Approximate two-sided two-sample test power for equal sample sizes."""
    if noise_std <= 0:
        return 1.0 if mean_difference else alpha
    if trials_per_condition <= 1:
        return alpha
    standard_error = noise_std * sqrt(2.0 / trials_per_condition)
    noncentral_shift = abs(mean_difference) / standard_error
    z_alpha = normal_ppf(1.0 - alpha / 2.0)
    return 1.0 - normal_cdf(z_alpha - noncentral_shift) + normal_cdf(-z_alpha - noncentral_shift)


def required_trials_per_condition(
    mean_difference: float,
    noise_std: float,
    alpha: float,
    target_power: float,
) -> int | None:
    """Approximate required samples per condition for a target power."""
    if abs(mean_difference) == 0 or noise_std <= 0:
        return None
    z_alpha = normal_ppf(1.0 - alpha / 2.0)
    z_power = normal_ppf(target_power)
    n = 2.0 * ((z_alpha + z_power) * noise_std / abs(mean_difference)) ** 2
    return max(2, int(__import__("math").ceil(n)))
