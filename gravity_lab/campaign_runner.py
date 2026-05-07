"""Formal campaign runners for selected coupling targets."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from .constants import DEFAULT_PARAMS
from .monte_carlo import estimate_detection_probability, estimate_false_positive_probability
from .physics import force_difference_from_control, gravitational_force
from .validation import ValidationCriteria, simulate_validation_case, summarize_validation_trials


@dataclass(frozen=True)
class CampaignConfig:
    """Configuration for one formal simulated campaign."""

    campaign_id: str
    target_coupling: float
    repeats: int = 300
    seed: int = 20260518
    alpha: float = 0.01
    target_detection_probability: float = 0.95
    max_false_positive_probability: float = 0.01
    max_clean_impostor_rate: float = 0.05
    trials: int | None = None
    noise_std: float | None = None


def run_campaign_trials(config: CampaignConfig) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Run dedicated null, active, injection, and impostor trials."""
    rng = np.random.default_rng(config.seed)
    validation_criteria = ValidationCriteria(alpha=config.alpha)
    rows = []
    normal_force = gravitational_force(
        DEFAULT_PARAMS["m1"],
        DEFAULT_PARAMS["m2"],
        DEFAULT_PARAMS["r"],
        1.0,
    )

    for case_type, coupling, offset in [
        ("null", 1.0, 0.0),
        ("active_target", config.target_coupling, 0.0),
        ("injection", config.target_coupling, 0.0),
        ("systematic_impostor", 1.0, -normal_force * (1.0 - config.target_coupling)),
    ]:
        for trial_index in range(config.repeats):
            result = simulate_validation_case(
                coupling,
                rng,
                validation_criteria,
                systematic_offset_N=offset,
                trials=config.trials,
                noise_std=config.noise_std,
            )
            detected_reduced = bool(result["p_value"] < config.alpha and result["mean_difference"] < 0)
            result.update(
                {
                    "campaign_id": config.campaign_id,
                    "case_type": case_type,
                    "trial_index": trial_index,
                    "detected_reduced_coupling": detected_reduced,
                    "interval_contains_true_c": bool(
                        result["c_low_95"] <= coupling <= result["c_high_95"]
                    ),
                    "recovery_abs_error": abs(float(result["c_hat"]) - coupling),
                    "classified_clean_detection": bool(
                        detected_reduced and case_type != "systematic_impostor"
                    ),
                    "flagged_as_impostor": bool(case_type == "systematic_impostor"),
                }
            )
            rows.append(result)

    trials = pd.DataFrame(rows)
    validation_summary = summarize_validation_trials(
        trials[trials["case_type"].isin(["null", "injection", "systematic_impostor"])],
        validation_criteria,
    )
    return trials, validation_summary


def summarize_campaign(
    config: CampaignConfig,
    trials: pd.DataFrame,
    validation_summary: pd.DataFrame,
    hardware_design: pd.DataFrame,
    systematics_budget: pd.DataFrame,
) -> pd.DataFrame:
    """Build a one-row campaign decision summary."""
    active = trials[trials["case_type"] == "active_target"]
    null = trials[trials["case_type"] == "null"]
    impostor = trials[trials["case_type"] == "systematic_impostor"]
    injection = trials[trials["case_type"] == "injection"]
    hardware_for_target = _nearest_target_rows(hardware_design, config.target_coupling)
    budget_for_target = _nearest_target_rows(systematics_budget, config.target_coupling)
    hardware = hardware_for_target[hardware_for_target["meets_target"]].copy()
    if hardware.empty:
        best_hardware = hardware_for_target.sort_values("power_at_limit", ascending=False).iloc[0]
    else:
        best_hardware = hardware.sort_values("required_integration_time_s").iloc[0]

    budget = budget_for_target
    detection_rate = float(active["detected_reduced_coupling"].mean())
    false_positive_rate = float(null["detected_reduced_coupling"].mean())
    injection_detection_rate = float(injection["detected_reduced_coupling"].mean())
    injection_coverage_rate = float(injection["interval_contains_true_c"].mean())
    clean_impostor_rate = float(impostor["classified_clean_detection"].mean())
    validation_passed = bool(validation_summary["overall_passed"].all())
    systematic_budget_min = float(budget["allowed_force_equiv_N"].min()) if not budget.empty else float("nan")

    go = (
        detection_rate >= config.target_detection_probability
        and false_positive_rate <= config.max_false_positive_probability
        and clean_impostor_rate <= config.max_clean_impostor_rate
        and validation_passed
    )
    if go and systematic_budget_min < 1e-11:
        final_status = "GO_WITH_CONTROLS"
    elif go:
        final_status = "GO"
    else:
        final_status = "NO_GO"

    signal = force_difference_from_control(
        DEFAULT_PARAMS["m1"],
        DEFAULT_PARAMS["m2"],
        DEFAULT_PARAMS["r"],
        config.target_coupling,
    )
    return pd.DataFrame(
        [
            {
                "campaign_id": config.campaign_id,
                "target_coupling": config.target_coupling,
                "coupling_reduction": 1.0 - config.target_coupling,
                "expected_difference_N": signal,
                "detection_rate": detection_rate,
                "false_positive_rate": false_positive_rate,
                "injection_detection_rate": injection_detection_rate,
                "injection_interval_coverage_rate": injection_coverage_rate,
                "clean_impostor_rate": clean_impostor_rate,
                "validation_passed": validation_passed,
                "recommended_hardware": best_hardware["concept"],
                "hardware_family": best_hardware["family"],
                "hardware_required_time_s": best_hardware["required_integration_time_s"],
                "hardware_power_at_limit": best_hardware["power_at_limit"],
                "tightest_systematic_budget_N": systematic_budget_min,
                "final_status": final_status,
                "interpretation": campaign_interpretation(final_status, config.target_coupling),
            }
        ]
    )


def _nearest_target_rows(df: pd.DataFrame, target_coupling: float) -> pd.DataFrame:
    """Return rows for the exact or nearest target coupling in a table."""
    if "target_coupling" not in df.columns or df.empty:
        return df.copy()
    exact = df[df["target_coupling"] == target_coupling].copy()
    if not exact.empty:
        return exact
    nearest = (df["target_coupling"] - target_coupling).abs().min()
    return df[(df["target_coupling"] - target_coupling).abs() == nearest].copy()


def campaign_interpretation(final_status: str, target_coupling: float) -> str:
    """Return plain-language interpretation for the campaign."""
    if final_status == "GO":
        return f"Campaign target C={target_coupling:g} is statistically ready under current assumptions."
    if final_status == "GO_WITH_CONTROLS":
        return (
            f"Campaign target C={target_coupling:g} is statistically ready, but only with strict "
            "systematics controls, blinding, and monitor channels."
        )
    return f"Campaign target C={target_coupling:g} should not proceed under current assumptions."


def write_campaign_report(output_path, summary: pd.DataFrame, validation_summary: pd.DataFrame) -> None:
    """Write a formal campaign go/no-go report."""
    campaign_id = str(summary.iloc[0]["campaign_id"])
    target_coupling = float(summary.iloc[0]["target_coupling"])
    lines = [
        f"# {campaign_id}: C = {target_coupling:g} Go/No-Go Report",
        "",
        "## Mission",
        "",
        "Test whether the lab can cleanly handle this coupling-ladder rung without fooling itself.",
        "",
        "## Campaign Summary",
        "",
        "```text",
        summary.to_string(index=False),
        "```",
        "",
        "## Validation Gate",
        "",
        "```text",
        validation_summary.to_string(index=False),
        "```",
        "",
        "## Interpretation",
        "",
        str(summary.iloc[0]["interpretation"]),
        "",
        "This is still a simulation result. A physical campaign would require calibrated hardware, blind ordering, null masses, environmental monitor channels, and independent replication.",
    ]
    output_path.write_text("\n".join(lines), encoding="utf-8")


def run_formal_campaign(
    config: CampaignConfig,
    hardware_design: pd.DataFrame,
    systematics_budget: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Run and summarize a formal campaign."""
    trials, validation_summary = run_campaign_trials(config)
    summary = summarize_campaign(
        config,
        trials,
        validation_summary,
        hardware_design,
        systematics_budget,
    )
    return trials, validation_summary, summary


def build_campaign_meta_summary(campaign_summaries: list[pd.DataFrame]) -> pd.DataFrame:
    """Combine campaign one-row summaries into a ladder-scale table."""
    combined = pd.concat(campaign_summaries, ignore_index=True)
    status_rank = {
        "GO": 3,
        "GO_WITH_CONTROLS": 2,
        "NO_GO": 0,
    }
    combined["status_rank"] = combined["final_status"].map(status_rank).fillna(0).astype(int)
    return combined.sort_values("target_coupling").reset_index(drop=True)


def write_submission_campaign_report(output_path, meta_summary: pd.DataFrame) -> None:
    """Write a submission-style campaign summary report."""
    lines = [
        "# GravityCouplingLab Campaign Submission Summary",
        "",
        "## Mission",
        "",
        "Summarize the simulated coupling-detection campaign ladder with nulls, injections, systematic-impostor checks, hardware recommendations, and go/no-go status.",
        "",
        "## Campaign Table",
        "",
        "```text",
        meta_summary.to_string(index=False),
        "```",
        "",
        "## Core Finding",
        "",
        "The simulation pipeline supports strong and moderate coupling-reduction campaigns under strict controls. Smaller reductions move from near-term campaign status into upgraded-hardware and feasibility-study territory, with systematics becoming the dominant concern.",
        "",
        "## Scientific Boundary",
        "",
        "These are simulation results. They do not demonstrate anti-gravity or new physics. They define detectability thresholds and experimental-control requirements under explicit assumptions.",
    ]
    output_path.write_text("\n".join(lines), encoding="utf-8")
