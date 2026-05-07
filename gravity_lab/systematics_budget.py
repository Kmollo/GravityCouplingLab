"""Systematics budget calculations."""

from __future__ import annotations

import pandas as pd

from .physics import force_difference_from_control


def systematics_budget_for_design(
    concept: str,
    m1_kg: float,
    m2_kg: float,
    r_m: float,
    coupling: float,
    allocation_fraction: float = 0.1,
) -> pd.DataFrame:
    """Return allowed systematic error budgets for one design.

    Each listed effect is budgeted as a fraction of the expected coupling
    signal. The effect models are deliberately simple and conservative.
    """
    signal = abs(force_difference_from_control(m1_kg, m2_kg, r_m, coupling))
    allowed_force = allocation_fraction * signal
    normal_force_scale = abs(force_difference_from_control(m1_kg, m2_kg, r_m, 0.0))
    rows = [
        {
            "concept": concept,
            "target_coupling": coupling,
            "systematic": "calibration_bias",
            "allowed_force_equiv_N": allowed_force,
            "allowed_parameter_error": allowed_force / normal_force_scale if normal_force_scale else 0.0,
            "parameter_unit": "relative scale",
            "rationale": "Calibration bias should be well below the target force difference.",
        },
        {
            "concept": concept,
            "target_coupling": coupling,
            "systematic": "distance_error",
            "allowed_force_equiv_N": allowed_force,
            "allowed_parameter_error": (allowed_force / (2.0 * normal_force_scale)) * r_m
            if normal_force_scale
            else 0.0,
            "parameter_unit": "m",
            "rationale": "Newtonian force scales as r^-2, so small distance errors map directly into force bias.",
        },
        {
            "concept": concept,
            "target_coupling": coupling,
            "systematic": "source_mass_error",
            "allowed_force_equiv_N": allowed_force,
            "allowed_parameter_error": allowed_force / normal_force_scale if normal_force_scale else 0.0,
            "parameter_unit": "relative mass",
            "rationale": "Source mass uncertainty maps linearly into expected gravitational force.",
        },
        {
            "concept": concept,
            "target_coupling": coupling,
            "systematic": "thermal_drift_force",
            "allowed_force_equiv_N": allowed_force,
            "allowed_parameter_error": allowed_force,
            "parameter_unit": "N",
            "rationale": "Thermal drift must not create active-control force offsets comparable to the signal.",
        },
        {
            "concept": concept,
            "target_coupling": coupling,
            "systematic": "vibration_force",
            "allowed_force_equiv_N": allowed_force,
            "allowed_parameter_error": allowed_force,
            "parameter_unit": "N",
            "rationale": "Vibration pickup must remain below the allocated force-equivalent budget.",
        },
        {
            "concept": concept,
            "target_coupling": coupling,
            "systematic": "electrostatic_force",
            "allowed_force_equiv_N": allowed_force,
            "allowed_parameter_error": allowed_force,
            "parameter_unit": "N",
            "rationale": "Electrostatic contamination can dominate gravity-like force signals.",
        },
        {
            "concept": concept,
            "target_coupling": coupling,
            "systematic": "magnetic_force",
            "allowed_force_equiv_N": allowed_force,
            "allowed_parameter_error": allowed_force,
            "parameter_unit": "N",
            "rationale": "Magnetic contamination must be treated as a false-force channel.",
        },
    ]
    return pd.DataFrame(rows)


def build_systematics_budget(hardware_evaluation: pd.DataFrame, target_couplings: list[float]) -> pd.DataFrame:
    """Build budgets for the strongest passing concept for each target."""
    rows = []
    for coupling in target_couplings:
        candidates = hardware_evaluation[
            (hardware_evaluation["target_coupling"] == coupling) & (hardware_evaluation["meets_target"])
        ].copy()
        if candidates.empty:
            candidates = hardware_evaluation[hardware_evaluation["target_coupling"] == coupling].copy()
        best = candidates.sort_values("power_at_limit", ascending=False).iloc[0]
        budget = systematics_budget_for_design(
            str(best["concept"]),
            float(best["m1_kg"]),
            float(best["m2_kg"]),
            float(best["r_m"]),
            coupling,
        )
        budget["selected_concept_power_at_limit"] = best["power_at_limit"]
        budget["selected_concept_required_time_s"] = best["required_integration_time_s"]
        rows.append(budget)
    return pd.concat(rows, ignore_index=True)


def write_systematics_budget_report(output_path, budget: pd.DataFrame) -> None:
    """Write a systematics budget report."""
    lines = [
        "# Experiment 22 Systematics Budget",
        "",
        "## Purpose",
        "",
        "This report estimates force-equivalent systematic limits for selected hardware concepts. Each budget line allocates 10% of the expected coupling signal to one systematic channel.",
        "",
        "Budgets this small mean the limiting task is artifact rejection, not simply averaging more data.",
        "",
        "## Budget",
        "",
        "```text",
        budget.to_string(index=False),
        "```",
        "",
        "## Interpretation",
        "",
        "When allowed force-equivalent errors are extremely small, the simulation result is telling us that the measurement would be dominated by environmental control and artifact rejection rather than raw statistical averaging.",
    ]
    output_path.write_text("\n".join(lines), encoding="utf-8")
