from __future__ import annotations

import math
import unittest

import numpy as np

from gravity_lab.analysis import (
    cohens_d,
    combine_inverse_variance,
    signal_to_noise,
    two_sample_analysis,
    welch_t_test_p_value,
)


class AnalysisTests(unittest.TestCase):
    def test_signal_to_noise_uses_absolute_difference(self) -> None:
        self.assertEqual(signal_to_noise(-2.0, 0.5), 4.0)

    def test_welch_identical_constant_samples_are_not_detected(self) -> None:
        samples = np.ones(8)
        self.assertEqual(welch_t_test_p_value(samples, samples.copy()), 1.0)

    def test_two_sample_analysis_detects_clear_shift(self) -> None:
        control = np.zeros(10)
        active = np.ones(10)
        result = two_sample_analysis(
            control=control,
            active=active,
            expected_difference=1.0,
            noise_std=0.1,
            alpha=0.05,
        )
        self.assertTrue(result["detectable"])
        self.assertEqual(result["p_value"], 0.0)
        self.assertEqual(result["mean_difference"], 1.0)

    def test_cohens_d_sign_tracks_active_minus_control(self) -> None:
        control = np.array([0.0, 0.0, 1.0, 1.0])
        active = np.array([1.0, 1.0, 2.0, 2.0])
        self.assertGreater(cohens_d(control, active), 0.0)

    def test_inverse_variance_combination_prefers_precise_estimate(self) -> None:
        estimate, se = combine_inverse_variance(
            estimates=np.array([1.0, 2.0]),
            standard_errors=np.array([0.1, 10.0]),
        )
        self.assertTrue(math.isclose(estimate, 1.0001, rel_tol=1e-3))
        self.assertLess(se, 0.101)


if __name__ == "__main__":
    unittest.main()
