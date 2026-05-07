from __future__ import annotations

import math
import unittest

from gravity_lab.constants import G
from gravity_lab.physics import (
    angular_deflection,
    force_difference_from_control,
    gravitational_force,
    torque_from_force,
)


class PhysicsTests(unittest.TestCase):
    def test_default_force_matches_newtonian_formula(self) -> None:
        force = gravitational_force(1.0, 1.0, 0.1)
        self.assertTrue(math.isclose(force, G * 100.0, rel_tol=1e-15))

    def test_coupling_scales_force_linearly(self) -> None:
        normal = gravitational_force(1.0, 1.0, 0.1, coupling=1.0)
        reduced = gravitational_force(1.0, 1.0, 0.1, coupling=0.5)
        self.assertTrue(math.isclose(reduced, normal * 0.5, rel_tol=1e-15))

    def test_reduced_coupling_force_difference_is_negative(self) -> None:
        delta = force_difference_from_control(1.0, 1.0, 0.1, coupling=0.99)
        self.assertLess(delta, 0.0)

    def test_torsion_balance_relations(self) -> None:
        torque = torque_from_force(2.0e-9, lever_arm=0.25)
        theta = angular_deflection(torque, torsion_constant=1.0e-8)
        self.assertTrue(math.isclose(torque, 5.0e-10, rel_tol=1e-15))
        self.assertTrue(math.isclose(theta, 5.0e-2, rel_tol=1e-15))

    def test_invalid_geometry_rejected(self) -> None:
        with self.assertRaises(ValueError):
            gravitational_force(1.0, 1.0, 0.0)
        with self.assertRaises(ValueError):
            gravitational_force(1.0, 1.0, 0.1, coupling=-0.1)
        with self.assertRaises(ValueError):
            angular_deflection(1.0, torsion_constant=0.0)


if __name__ == "__main__":
    unittest.main()
