"""Systematic error and environmental drift models."""

from __future__ import annotations

import numpy as np


def apply_calibration_scale(
    measurements: np.ndarray,
    relative_scale_error: float,
    rng: np.random.Generator,
) -> np.ndarray:
    """Apply one multiplicative calibration error to a measurement batch."""
    if relative_scale_error < 0:
        raise ValueError("Calibration error must be non-negative.")
    scale = rng.normal(loc=1.0, scale=relative_scale_error)
    return measurements * scale


def apply_linear_drift(
    measurements: np.ndarray,
    drift_amplitude: float,
) -> np.ndarray:
    """Add a linear drift term across the measurement batch."""
    if drift_amplitude == 0:
        return measurements
    drift = np.linspace(-0.5 * drift_amplitude, 0.5 * drift_amplitude, len(measurements))
    return measurements + drift


def apply_sinusoidal_vibration(
    measurements: np.ndarray,
    amplitude: float,
    cycles: float,
) -> np.ndarray:
    """Add a deterministic sinusoidal vibration-like disturbance."""
    if amplitude == 0:
        return measurements
    phase = np.linspace(0, 2 * np.pi * cycles, len(measurements))
    return measurements + amplitude * np.sin(phase)


def apply_systematics(
    measurements: np.ndarray,
    calibration_relative_std: float,
    drift_amplitude: float,
    vibration_amplitude: float,
    vibration_cycles: float,
    rng: np.random.Generator,
) -> np.ndarray:
    """Apply calibration, drift, and vibration terms in sequence."""
    adjusted = apply_calibration_scale(measurements, calibration_relative_std, rng)
    adjusted = apply_linear_drift(adjusted, drift_amplitude)
    return apply_sinusoidal_vibration(adjusted, vibration_amplitude, vibration_cycles)
