"""Monte Carlo simulation workflows."""

from __future__ import annotations

import numpy as np

from .analysis import two_sample_analysis
from .noise import add_gaussian_noise
from .physics import gravitational_force


def simulate_force_samples(
    m1: float,
    m2: float,
    r: float,
    coupling: float,
    noise_std: float,
    trials: int,
    rng: np.random.Generator | None = None,
) -> np.ndarray:
    """Return noisy force measurements for one coupling value."""
    true_force = gravitational_force(m1, m2, r, coupling)
    return add_gaussian_noise(true_force, noise_std, trials, rng)


def run_detection_trial(
    m1: float,
    m2: float,
    r: float,
    coupling: float,
    noise_std: float,
    trials: int,
    alpha: float,
    rng: np.random.Generator,
) -> dict[str, float | bool]:
    """Run one two-sample control-vs-active detectability trial."""
    control_force = gravitational_force(m1, m2, r, 1.0)
    active_force = gravitational_force(m1, m2, r, coupling)
    control = add_gaussian_noise(control_force, noise_std, trials, rng)
    active = add_gaussian_noise(active_force, noise_std, trials, rng)
    result = two_sample_analysis(
        control=control,
        active=active,
        expected_difference=active_force - control_force,
        noise_std=noise_std,
        alpha=alpha,
    )
    result.update(
        {
            "coupling": coupling,
            "expected_force": active_force,
            "control_force": control_force,
        }
    )
    return result


def estimate_detection_probability(
    m1: float,
    m2: float,
    r: float,
    coupling: float,
    noise_std: float,
    trials: int,
    alpha: float,
    repeats: int,
    rng: np.random.Generator,
) -> float:
    """Estimate how often a simulated experiment rejects the null hypothesis."""
    detections = 0
    for _ in range(repeats):
        result = run_detection_trial(m1, m2, r, coupling, noise_std, trials, alpha, rng)
        detections += int(bool(result["detectable"]))
    return detections / repeats


def estimate_false_positive_probability(
    m1: float,
    m2: float,
    r: float,
    noise_std: float,
    trials: int,
    alpha: float,
    repeats: int,
    rng: np.random.Generator,
) -> float:
    """Estimate false positives by comparing two C=1.0 noisy samples."""
    return estimate_detection_probability(
        m1=m1,
        m2=m2,
        r=r,
        coupling=1.0,
        noise_std=noise_std,
        trials=trials,
        alpha=alpha,
        repeats=repeats,
        rng=rng,
    )
