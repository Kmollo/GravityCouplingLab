"""Newtonian gravity calculations with a hypothetical coupling factor."""

from __future__ import annotations

from .constants import G


def gravitational_force(m1: float, m2: float, r: float, coupling: float = 1.0) -> float:
    """Return Newtonian gravitational force in newtons.

    The coupling factor is hypothetical. A value of 1.0 represents normal
    Newtonian gravity; values below 1.0 represent reduced coupling in the
    simulated condition.
    """
    if r <= 0:
        raise ValueError("Distance r must be greater than zero.")
    if coupling < 0:
        raise ValueError("Coupling factor must be non-negative.")
    return G * (m1 * m2 / r**2) * coupling


def force_difference_from_control(
    m1: float,
    m2: float,
    r: float,
    coupling: float,
    control_coupling: float = 1.0,
) -> float:
    """Return active force minus control force in newtons."""
    active = gravitational_force(m1, m2, r, coupling)
    control = gravitational_force(m1, m2, r, control_coupling)
    return active - control


def torque_from_force(force: float, lever_arm: float) -> float:
    """Return torque in N*m for a force applied at a lever arm."""
    return force * lever_arm


def angular_deflection(torque: float, torsion_constant: float) -> float:
    """Return torsion balance angular deflection in radians."""
    if torsion_constant <= 0:
        raise ValueError("Torsion constant must be greater than zero.")
    return torque / torsion_constant
