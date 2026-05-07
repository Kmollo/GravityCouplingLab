from __future__ import annotations

import unittest
from pathlib import Path

import pandas as pd

from gravity_lab.literature import literature_comparison_table
from gravity_lab.validation import ValidationCriteria, summarize_validation_trials


ROOT = Path(__file__).resolve().parents[1]


class SubmissionReadinessTests(unittest.TestCase):
    def test_required_submission_files_exist(self) -> None:
        for relative_path in [
            "README.md",
            "LICENSE",
            "CITATION.cff",
            "REPRODUCIBILITY.md",
            "EXPERT_BRIEF.md",
            "SUBMISSION_CHECKLIST.md",
        ]:
            self.assertTrue((ROOT / relative_path).exists(), relative_path)

    def test_literature_table_has_urls_and_comparison_text(self) -> None:
        table = literature_comparison_table()
        self.assertGreaterEqual(len(table), 5)
        for column in ["topic", "reference", "scale_or_limit", "comparison_to_lab", "url"]:
            self.assertIn(column, table.columns)
        self.assertTrue(table["url"].str.startswith("https://").all())

    def test_validation_summary_flags_null_and_injection_cases(self) -> None:
        criteria = ValidationCriteria()
        trials = pd.DataFrame(
            [
                {
                    "case_type": "null",
                    "detected_reduced_coupling": False,
                    "interval_contains_true_c": True,
                    "recovery_abs_error": 0.0,
                    "classified_clean_detection": False,
                },
                {
                    "case_type": "injection",
                    "detected_reduced_coupling": True,
                    "interval_contains_true_c": True,
                    "recovery_abs_error": 1e-5,
                    "classified_clean_detection": False,
                },
                {
                    "case_type": "systematic_impostor",
                    "detected_reduced_coupling": True,
                    "interval_contains_true_c": False,
                    "recovery_abs_error": 1e-3,
                    "classified_clean_detection": False,
                },
            ]
        )
        summary = summarize_validation_trials(trials, criteria)
        self.assertTrue(summary["overall_passed"].all())


if __name__ == "__main__":
    unittest.main()
