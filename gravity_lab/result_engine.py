"""Requirement optimizer and result-decision engine."""

from __future__ import annotations

from dataclasses import dataclass
from math import ceil, log10, pi, sqrt

import numpy as np
import pandas as pd

from .constants import DEFAULT_PARAMS
from .physics import force_difference_from_control, gravitational_force
from .power import normal_ppf, required_trials_per_condition, two_sample_power
from .reference_data import reference_sensor_table


@dataclass(frozen=True)
class ResultCriteria:
    """Formal detection criteria for a planning-level result."""

    target_power: float = 0.95
    max_false_positive_probability: float = 0.01
    target_snr: float = 5.0
    max_integration_time_s: int = 24 * 60 * 60
    density_kg_m3: float = 19_300.0
    clearance_m: float = 0.005
    detector_mass_kg: float = 1.0


def sphere_radius(mass_kg: float, density_kg_m3: float) -> float:
    """Return radius of a sphere with the given mass and density."""
    return ((3.0 * mass_kg) / (4.0 * pi * density_kg_m3)) ** (1.0 / 3.0)


def required_noise_density_for_power(
    mean_difference: float,
    integration_time_s: float,
    alpha: float,
    target_power: float,
) -> float | None:
    """Return maximum white-noise density that reaches target power."""
    if abs(mean_difference) == 0 or integration_time_s <= 1:
        return None
    z_alpha = normal_ppf(1.0 - alpha / 2.0)
    z_power = normal_ppf(target_power)
    return abs(mean_difference) * sqrt(integration_time_s / 2.0) / (z_alpha + z_power)


def evaluate_design(
    coupling: float,
    m1: float,
    m2: float,
    r: float,
    noise_density: float,
    criteria: ResultCriteria,
) -> dict[str, float | bool | int | None]:
    """Evaluate one source/sensor design against the result criteria."""
    normal_force = gravitational_force(m1, m2, r, 1.0)
    active_force = gravitational_force(m1, m2, r, coupling)
    mean_difference = active_force - normal_force
    required_time = required_trials_per_condition(
        mean_difference,
        noise_density,
        criteria.max_false_positive_probability,
        criteria.target_power,
    )
    power_at_limit = two_sample_power(
        mean_difference,
        noise_density,
        criteria.max_integration_time_s,
        criteria.max_false_positive_probability,
    )
    snr_at_limit = (
        abs(mean_difference) / (noise_density * sqrt(2.0 / criteria.max_integration_time_s))
        if noise_density > 0
        else float("inf")
    )
    possible = required_time is not None and required_time <= criteria.max_integration_time_s
    return {
        "normal_force_N": normal_force,
        "active_force_N": active_force,
        "expected_difference_N": mean_difference,
        "required_integration_time_s": required_time,
        "power_at_24h": power_at_limit,
        "snr_at_24h": snr_at_limit,
        "meets_result_criteria": bool(possible),
    }


def search_candidate_designs(
    target_couplings: list[float],
    criteria: ResultCriteria,
) -> pd.DataFrame:
    """Search sensor and geometry combinations for target couplings."""
    sensors = reference_sensor_table()
    mass_grid = np.logspace(0, 5, 31)
    distance_grid = np.logspace(-2, 1, 49)
    rows = []
    for coupling in target_couplings:
        for _, sensor in sensors.iterrows():
            for mass in mass_grid:
                radius = sphere_radius(float(mass), criteria.density_kg_m3)
                minimum_distance = radius + criteria.clearance_m
                for distance in distance_grid:
                    feasible_geometry = float(distance) >= minimum_distance
                    if not feasible_geometry:
                        continue
                    evaluation = evaluate_design(
                        coupling,
                        float(mass),
                        criteria.detector_mass_kg,
                        float(distance),
                        float(sensor["noise_density"]),
                        criteria,
                    )
                    required_time = evaluation["required_integration_time_s"]
                    if required_time is None:
                        log_burden = float("inf")
                    else:
                        log_burden = (
                            log10(max(float(required_time), 1.0))
                            + 0.15 * log10(max(float(mass), 1.0))
                            + 0.25 * log10(max(float(distance), 1e-12))
                        )
                    rows.append(
                        {
                            "target_coupling": coupling,
                            "coupling_reduction": 1.0 - coupling,
                            "sensor": sensor["sensor"],
                            "sensor_source": sensor["source"],
                            "sensor_url": sensor["url"],
                            "noise_density_N_per_sqrtHz": sensor["noise_density"],
                            "m1_kg": float(mass),
                            "m2_kg": criteria.detector_mass_kg,
                            "r_m": float(distance),
                            "source_radius_m": radius,
                            "minimum_distance_m": minimum_distance,
                            "design_burden_score": log_burden,
                            **evaluation,
                        }
                    )
    return pd.DataFrame(rows)


def summarize_result_requirements(
    candidate_designs: pd.DataFrame,
    target_couplings: list[float],
    criteria: ResultCriteria,
) -> pd.DataFrame:
    """Summarize default and optimized requirements for each target coupling."""
    rows = []
    default_noise = DEFAULT_PARAMS["noise_std"]
    for coupling in target_couplings:
        default_eval = evaluate_design(
            coupling,
            DEFAULT_PARAMS["m1"],
            DEFAULT_PARAMS["m2"],
            DEFAULT_PARAMS["r"],
            default_noise,
            criteria,
        )
        default_decision = (
            "default_meets_criteria"
            if bool(default_eval["meets_result_criteria"])
            else "default_not_practical"
        )
        target_designs = candidate_designs[candidate_designs["target_coupling"] == coupling].copy()
        feasible = target_designs[target_designs["meets_result_criteria"]].copy()
        if feasible.empty:
            best = target_designs.sort_values("design_burden_score").iloc[0]
            result_status = "not_met_in_search_space"
        else:
            best = feasible.sort_values("design_burden_score").iloc[0]
            result_status = "criteria_met"

        default_difference = default_eval["expected_difference_N"]
        rows.append(
            {
                "target_coupling": coupling,
                "coupling_reduction": 1.0 - coupling,
                "default_decision": default_decision,
                "decision": result_status,
                "default_expected_difference_N": default_difference,
                "default_required_integration_time_s": default_eval["required_integration_time_s"],
                "default_power_at_24h": default_eval["power_at_24h"],
                "required_noise_for_default_1h_N_per_sqrtHz": required_noise_density_for_power(
                    float(default_difference),
                    3_600,
                    criteria.max_false_positive_probability,
                    criteria.target_power,
                ),
                "required_noise_for_default_24h_N_per_sqrtHz": required_noise_density_for_power(
                    float(default_difference),
                    criteria.max_integration_time_s,
                    criteria.max_false_positive_probability,
                    criteria.target_power,
                ),
                "best_sensor": best["sensor"],
                "best_sensor_source": best["sensor_source"],
                "best_noise_density_N_per_sqrtHz": best["noise_density_N_per_sqrtHz"],
                "best_m1_kg": best["m1_kg"],
                "best_r_m": best["r_m"],
                "best_expected_difference_N": best["expected_difference_N"],
                "best_required_integration_time_s": best["required_integration_time_s"],
                "best_power_at_24h": best["power_at_24h"],
                "best_snr_at_24h": best["snr_at_24h"],
                "false_positive_target": criteria.max_false_positive_probability,
                "power_target": criteria.target_power,
                "max_integration_time_s": criteria.max_integration_time_s,
                "recommendation": recommend_next_step(coupling, default_eval, best, result_status),
            }
        )
    return pd.DataFrame(rows)


def recommend_next_step(
    coupling: float,
    default_eval: dict[str, float | bool | int | None],
    best_design: pd.Series,
    result_status: str,
) -> str:
    """Return a compact recommendation for the target coupling."""
    if bool(default_eval["meets_result_criteria"]):
        return "Default bench simulation meets the configured result criteria; focus on null tests and systematics."
    if result_status == "criteria_met":
        return (
            f"Default bench is insufficient; searched design reaches criteria using "
            f"{best_design['sensor']} with m1={best_design['m1_kg']:.3g} kg and r={best_design['r_m']:.3g} m."
        )
    return (
        f"No searched design met criteria for C={coupling:g}; expand geometry, improve force noise, "
        "or relax the integration-time constraint before physical interpretation."
    )


def write_result_engine_report(output_path, summary: pd.DataFrame, criteria: ResultCriteria) -> None:
    """Write a focused Markdown result-engine report."""
    lines = [
        "# Experiment 19 Result Engine",
        "",
        "## Decision Standard",
        "",
        f"- Target power: {criteria.target_power:.2f}",
        f"- False-positive ceiling: {criteria.max_false_positive_probability:.2f}",
        f"- Maximum integration time per condition: {criteria.max_integration_time_s} s",
        f"- Dense-source clearance assumption: {criteria.clearance_m} m",
        "",
        "## Requirement Summary",
        "",
        "```text",
        summary.to_string(index=False),
        "```",
        "",
        "## Interpretation",
        "",
        "`default_decision` describes the original 1 kg, 0.1 m, 1e-10 N/sqrt(Hz)-equivalent bench assumption. `decision` describes the best searched upgraded design under the listed sensor and geometry assumptions.",
        "",
        "A positive searched-design decision is a planning result, not a claim of new physics. Hardware characterization, null tests, blinding, environmental monitoring, and independent replication remain mandatory.",
    ]
    output_path.write_text("\n".join(lines), encoding="utf-8")
