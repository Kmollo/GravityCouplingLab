"""Null, injection, and systematic-impostor validation helpers."""

from __future__ import annotations

from dataclasses import dataclass
from math import sqrt

import numpy as np
import pandas as pd

from .analysis import infer_coupling_from_mean, two_sample_analysis
from .constants import DEFAULT_PARAMS
from .noise import add_gaussian_noise
from .physics import gravitational_force
from .power import normal_ppf


@dataclass(frozen=True)
class ValidationCriteria:
    """Formal pass/fail criteria for analysis validation."""

    alpha: float = 0.01
    max_false_positive_rate: float = 0.01
    min_injection_detection_rate: float = 0.95
    min_interval_coverage_rate: float = 0.90
    max_median_recovery_error: float = 2e-4
    max_impostor_clean_detection_rate: float = 0.05


def coupling_confidence_interval(
    c_hat: float,
    normal_force: float,
    noise_std: float,
    trials: int,
    confidence: float = 0.95,
) -> tuple[float, float]:
    """Return a normal-approximation confidence interval for C."""
    z = normal_ppf(0.5 + confidence / 2.0)
    c_se = noise_std * sqrt(2.0 / trials) / normal_force
    return c_hat - z * c_se, c_hat + z * c_se


def analyze_control_active(
    control: np.ndarray,
    active: np.ndarray,
    expected_difference: float,
    noise_std: float,
    alpha: float,
    normal_force: float,
) -> dict[str, float | bool]:
    """Run statistical detection and C recovery analysis."""
    stats = two_sample_analysis(control, active, expected_difference, noise_std, alpha)
    c_hat = infer_coupling_from_mean(float(np.mean(active)), normal_force)
    low, high = coupling_confidence_interval(c_hat, normal_force, noise_std, len(active))
    stats.update(
        {
            "c_hat": c_hat,
            "c_low_95": low,
            "c_high_95": high,
        }
    )
    return stats


def simulate_validation_case(
    true_coupling: float,
    rng: np.random.Generator,
    criteria: ValidationCriteria,
    systematic_offset_N: float = 0.0,
    trials: int | None = None,
    noise_std: float | None = None,
) -> dict[str, float | bool]:
    """Simulate one validation case and return analysis results."""
    params = DEFAULT_PARAMS
    n = trials or params["trials"]
    sigma = noise_std or params["noise_std"]
    normal_force = gravitational_force(params["m1"], params["m2"], params["r"], 1.0)
    active_force = gravitational_force(params["m1"], params["m2"], params["r"], true_coupling)
    control = add_gaussian_noise(normal_force, sigma, n, rng)
    active = add_gaussian_noise(active_force + systematic_offset_N, sigma, n, rng)
    result = analyze_control_active(
        control,
        active,
        active_force - normal_force,
        sigma,
        criteria.alpha,
        normal_force,
    )
    result.update(
        {
            "true_coupling": true_coupling,
            "systematic_offset_N": systematic_offset_N,
            "trials": n,
            "noise_std": sigma,
        }
    )
    return result


def summarize_validation_trials(
    trials: pd.DataFrame,
    criteria: ValidationCriteria,
) -> pd.DataFrame:
    """Summarize validation outcomes by case type."""
    rows = []
    for case_type, group in trials.groupby("case_type"):
        if case_type == "null":
            false_positive_rate = float(group["detected_reduced_coupling"].mean())
            passed = false_positive_rate <= criteria.max_false_positive_rate
            rows.append(
                {
                    "case_type": case_type,
                    "metric": "false_positive_rate",
                    "value": false_positive_rate,
                    "pass_threshold": criteria.max_false_positive_rate,
                    "passed": passed,
                    "n_trials": len(group),
                }
            )
        elif case_type == "injection":
            detection_rate = float(group["detected_reduced_coupling"].mean())
            coverage_rate = float(group["interval_contains_true_c"].mean())
            median_error = float(group["recovery_abs_error"].median())
            rows.extend(
                [
                    {
                        "case_type": case_type,
                        "metric": "detection_rate",
                        "value": detection_rate,
                        "pass_threshold": criteria.min_injection_detection_rate,
                        "passed": detection_rate >= criteria.min_injection_detection_rate,
                        "n_trials": len(group),
                    },
                    {
                        "case_type": case_type,
                        "metric": "interval_coverage_rate",
                        "value": coverage_rate,
                        "pass_threshold": criteria.min_interval_coverage_rate,
                        "passed": coverage_rate >= criteria.min_interval_coverage_rate,
                        "n_trials": len(group),
                    },
                    {
                        "case_type": case_type,
                        "metric": "median_recovery_abs_error",
                        "value": median_error,
                        "pass_threshold": criteria.max_median_recovery_error,
                        "passed": median_error <= criteria.max_median_recovery_error,
                        "n_trials": len(group),
                    },
                ]
            )
        elif case_type == "systematic_impostor":
            clean_detection_rate = float(group["classified_clean_detection"].mean())
            rows.append(
                {
                    "case_type": case_type,
                    "metric": "clean_detection_rate",
                    "value": clean_detection_rate,
                    "pass_threshold": criteria.max_impostor_clean_detection_rate,
                    "passed": clean_detection_rate <= criteria.max_impostor_clean_detection_rate,
                    "n_trials": len(group),
                }
            )
    summary = pd.DataFrame(rows)
    summary["overall_passed"] = bool(summary["passed"].all()) if not summary.empty else False
    return summary


def write_validation_report(output_path, summary: pd.DataFrame, trials: pd.DataFrame) -> None:
    """Write a focused Markdown validation report."""
    lines = [
        "# Experiment 20 Null + Injection Validation Suite",
        "",
        "## Purpose",
        "",
        "This suite checks whether the analysis rejects null cases rarely, recovers hidden injected coupling reductions, and refuses to treat systematic impostors as clean detections.",
        "",
        "## Summary",
        "",
        "```text",
        summary.to_string(index=False),
        "```",
        "",
        "## Case Counts",
        "",
        "```text",
        trials.groupby('case_type').size().rename('count').reset_index().to_string(index=False),
        "```",
        "",
        "## Interpretation",
        "",
        "Passing this validation suite does not prove any physical effect. It only means the current analysis pipeline behaves plausibly on simulated nulls, known injected signals, and simple impostor cases.",
    ]
    output_path.write_text("\n".join(lines), encoding="utf-8")
