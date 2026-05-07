"""Simplified torsion balance model."""

from __future__ import annotations

import numpy as np

from .analysis import two_sample_analysis
from .noise import add_gaussian_noise
from .physics import angular_deflection, gravitational_force, torque_from_force


def torsion_angle(
    m1: float,
    m2: float,
    r: float,
    coupling: float,
    lever_arm: float,
    torsion_constant: float,
) -> float:
    """Return angular deflection in radians for the simplified model."""
    force = gravitational_force(m1, m2, r, coupling)
    torque = torque_from_force(force, lever_arm)
    return angular_deflection(torque, torsion_constant)


def run_torsion_trial(
    m1: float,
    m2: float,
    r: float,
    coupling: float,
    lever_arm: float,
    torsion_constant: float,
    angular_noise_std: float,
    trials: int,
    alpha: float,
    rng: np.random.Generator,
) -> dict[str, float | bool]:
    """Compare noisy angular deflection measurements for control and active C."""
    control_angle = torsion_angle(m1, m2, r, 1.0, lever_arm, torsion_constant)
    active_angle = torsion_angle(m1, m2, r, coupling, lever_arm, torsion_constant)
    control = add_gaussian_noise(control_angle, angular_noise_std, trials, rng)
    active = add_gaussian_noise(active_angle, angular_noise_std, trials, rng)
    result = two_sample_analysis(
        control=control,
        active=active,
        expected_difference=active_angle - control_angle,
        noise_std=angular_noise_std,
        alpha=alpha,
    )
    result.update(
        {
            "coupling": coupling,
            "control_angle_rad": control_angle,
            "active_angle_rad": active_angle,
            "expected_angle_shift_rad": active_angle - control_angle,
        }
    )
    return result
