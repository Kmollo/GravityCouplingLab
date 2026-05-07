"""Hardware-design planning models for gravity-coupling simulations."""

from __future__ import annotations

from dataclasses import dataclass
from math import sqrt

import pandas as pd

from .physics import force_difference_from_control, gravitational_force
from .power import required_trials_per_condition, two_sample_power


@dataclass(frozen=True)
class HardwareConcept:
    """Planning-level apparatus concept."""

    name: str
    family: str
    m1_kg: float
    m2_kg: float
    r_m: float
    noise_density_N_per_sqrtHz: float
    integration_limit_s: int
    maturity: str
    notes: str


DEFAULT_HARDWARE_CONCEPTS = [
    HardwareConcept(
        name="default_tabletop_force_probe",
        family="tabletop_force",
        m1_kg=1.0,
        m2_kg=1.0,
        r_m=0.1,
        noise_density_N_per_sqrtHz=1e-10,
        integration_limit_s=24 * 60 * 60,
        maturity="simulation_default",
        notes="Baseline model used by early GravityCouplingLab experiments.",
    ),
    HardwareConcept(
        name="improved_torsion_balance",
        family="torsion_balance",
        m1_kg=100.0,
        m2_kg=1.0,
        r_m=0.1,
        noise_density_N_per_sqrtHz=1e-13,
        integration_limit_s=7 * 24 * 60 * 60,
        maturity="conceptual",
        notes="Larger source mass and quieter force-equivalent readout.",
    ),
    HardwareConcept(
        name="close_range_microforce",
        family="microforce",
        m1_kg=1.0,
        m2_kg=1.0,
        r_m=0.03,
        noise_density_N_per_sqrtHz=1e-14,
        integration_limit_s=24 * 60 * 60,
        maturity="aspirational_tabletop",
        notes="Short-distance force sensor goal case; surface-force rejection is critical.",
    ),
    HardwareConcept(
        name="cryogenic_attonewton_microforce",
        family="microforce",
        m1_kg=1.0,
        m2_kg=1.0,
        r_m=0.03,
        noise_density_N_per_sqrtHz=5.6e-18,
        integration_limit_s=60 * 60,
        maturity="published_sensitivity_anchor",
        notes="Uses attonewton force-resolution anchor as a sensitivity scenario, not as a complete experiment design.",
    ),
    HardwareConcept(
        name="large_source_cavendish_style",
        family="source_mass_geometry",
        m1_kg=10_000.0,
        m2_kg=1.0,
        r_m=1.0,
        noise_density_N_per_sqrtHz=1e-12,
        integration_limit_s=7 * 24 * 60 * 60,
        maturity="large_infrastructure",
        notes="Large source mass at a safer separation; engineering burden is dominated by mass handling and gradients.",
    ),
    HardwareConcept(
        name="atom_gradiometer_equivalent",
        family="atom_gradiometer",
        m1_kg=1_000.0,
        m2_kg=1.0,
        r_m=0.5,
        noise_density_N_per_sqrtHz=3.92266e-8,
        integration_limit_s=7 * 24 * 60 * 60,
        maturity="converted_reference",
        notes="Acceleration sensitivity converted to force on 1 kg; not optimized for this tabletop force model.",
    ),
]


def hardware_concept_table() -> pd.DataFrame:
    """Return default hardware concepts."""
    return pd.DataFrame([concept.__dict__ for concept in DEFAULT_HARDWARE_CONCEPTS])


def evaluate_hardware_concepts(
    couplings: list[float],
    alpha: float,
    target_power: float,
) -> pd.DataFrame:
    """Evaluate each hardware concept for target coupling factors."""
    rows = []
    for concept in DEFAULT_HARDWARE_CONCEPTS:
        for coupling in couplings:
            normal_force = gravitational_force(concept.m1_kg, concept.m2_kg, concept.r_m, 1.0)
            difference = force_difference_from_control(
                concept.m1_kg,
                concept.m2_kg,
                concept.r_m,
                coupling,
            )
            required_time = required_trials_per_condition(
                difference,
                concept.noise_density_N_per_sqrtHz,
                alpha,
                target_power,
            )
            power_at_limit = two_sample_power(
                difference,
                concept.noise_density_N_per_sqrtHz,
                concept.integration_limit_s,
                alpha,
            )
            sem_at_limit = concept.noise_density_N_per_sqrtHz * sqrt(2.0 / concept.integration_limit_s)
            snr_at_limit = abs(difference) / sem_at_limit if sem_at_limit > 0 else float("inf")
            rows.append(
                {
                    "concept": concept.name,
                    "family": concept.family,
                    "target_coupling": coupling,
                    "coupling_reduction": 1.0 - coupling,
                    "m1_kg": concept.m1_kg,
                    "m2_kg": concept.m2_kg,
                    "r_m": concept.r_m,
                    "normal_force_N": normal_force,
                    "expected_difference_N": difference,
                    "noise_density_N_per_sqrtHz": concept.noise_density_N_per_sqrtHz,
                    "integration_limit_s": concept.integration_limit_s,
                    "required_integration_time_s": required_time,
                    "power_at_limit": power_at_limit,
                    "snr_at_limit": snr_at_limit,
                    "meets_target": required_time is not None and required_time <= concept.integration_limit_s,
                    "maturity": concept.maturity,
                    "notes": concept.notes,
                }
            )
    return pd.DataFrame(rows)


def write_hardware_report(output_path, evaluation: pd.DataFrame) -> None:
    """Write a hardware design Markdown report."""
    best = (
        evaluation[evaluation["meets_target"]]
        .sort_values(["target_coupling", "required_integration_time_s"])
        .groupby("target_coupling")
        .head(3)
    )
    lines = [
        "# Experiment 21 Hardware Design Report",
        "",
        "## Purpose",
        "",
        "This report compares planning-level apparatus concepts for detectability of hypothetical reduced gravity coupling. It is a simulation planning artifact, not a hardware claim.",
        "",
        "Short required integration times indicate that the assumed noise-density scenario is far below the modeled signal level. They should be read as sensitivity-margin indicators, not as complete experiment durations; real runs would still require calibration, reversal, nulls, drift checks, and replication.",
        "",
        "## Best Passing Concepts",
        "",
        "```text",
        best.to_string(index=False),
        "```",
        "",
        "## Full Concept Evaluation",
        "",
        "```text",
        evaluation.to_string(index=False),
        "```",
    ]
    output_path.write_text("\n".join(lines), encoding="utf-8")
