"""Campaign-level decision logic."""

from __future__ import annotations

import pandas as pd


def classify_ladder_stage(
    target_coupling: float,
    result_row: pd.Series,
    hardware_rows: pd.DataFrame,
    budget_rows: pd.DataFrame,
    validation_passed: bool,
) -> dict[str, float | str | bool]:
    """Classify one coupling target in the experimental ladder."""
    default_ready = result_row["default_decision"] == "default_meets_criteria"
    upgraded_ready = result_row["decision"] == "criteria_met"
    passing_hardware = hardware_rows[hardware_rows["meets_target"]].copy()
    min_budget = float(budget_rows["allowed_force_equiv_N"].min()) if not budget_rows.empty else float("nan")

    if default_ready and validation_passed and target_coupling <= 0.99:
        classification = "READY"
        action = "Run default-bench campaign with nulls, injections, and systematic monitor channels."
    elif default_ready and validation_passed:
        classification = "READY_WITH_CARE"
        action = "Use the default bench only with strict blind protocols and a full systematics budget."
    elif upgraded_ready and validation_passed and target_coupling >= 0.999999:
        classification = "FUTURE_FEASIBILITY_ONLY"
        action = "Do not treat as near-term; focus on hardware validation and artifact rejection first."
    elif upgraded_ready and validation_passed:
        classification = "NEEDS_UPGRADE"
        action = "Use upgraded sensor/geometry assumptions, then rerun validation and systematics gates."
    else:
        classification = "NO_GO"
        action = "Do not run a detection campaign under current assumptions."

    best_hardware = (
        passing_hardware.sort_values("required_integration_time_s").iloc[0]
        if not passing_hardware.empty
        else hardware_rows.sort_values("power_at_limit", ascending=False).iloc[0]
    )
    return {
        "target_coupling": target_coupling,
        "coupling_reduction": 1.0 - target_coupling,
        "classification": classification,
        "validation_passed": validation_passed,
        "default_decision": result_row["default_decision"],
        "result_engine_decision": result_row["decision"],
        "default_required_time_s": result_row["default_required_integration_time_s"],
        "recommended_hardware": best_hardware["concept"],
        "hardware_family": best_hardware["family"],
        "hardware_maturity": best_hardware["maturity"],
        "hardware_required_time_s": best_hardware["required_integration_time_s"],
        "hardware_power_at_limit": best_hardware["power_at_limit"],
        "tightest_allowed_systematic_force_N": min_budget,
        "recommended_action": action,
    }


def build_campaign_ladder(
    result_engine: pd.DataFrame,
    hardware_design: pd.DataFrame,
    systematics_budget: pd.DataFrame,
    validation_summary: pd.DataFrame,
    target_couplings: list[float],
) -> pd.DataFrame:
    """Build the coupling-detection ladder decision table."""
    validation_passed = bool(validation_summary["overall_passed"].all())
    rows = []
    for coupling in target_couplings:
        result_row = result_engine[result_engine["target_coupling"] == coupling].iloc[0]
        hardware_rows = hardware_design[hardware_design["target_coupling"] == coupling]
        budget_rows = systematics_budget[systematics_budget["target_coupling"] == coupling]
        rows.append(
            classify_ladder_stage(
                coupling,
                result_row,
                hardware_rows,
                budget_rows,
                validation_passed,
            )
        )
    return pd.DataFrame(rows)


def write_campaign_ladder_report(output_path, ladder: pd.DataFrame) -> None:
    """Write the campaign ladder report."""
    lines = [
        "# Coupling Detection Campaign Ladder",
        "",
        "## Purpose",
        "",
        "This report orders target coupling reductions from easiest to hardest and assigns a go/no-go style classification under the current simulation assumptions.",
        "",
        "## Ladder",
        "",
        "```text",
        ladder.to_string(index=False),
        "```",
        "",
        "## Classification Meaning",
        "",
        "- READY: reasonable to run first under the current simulated bench assumptions.",
        "- READY_WITH_CARE: statistically reachable, but systematic controls matter strongly.",
        "- NEEDS_UPGRADE: not a default-bench experiment; requires improved hardware or geometry.",
        "- FUTURE_FEASIBILITY_ONLY: useful as a feasibility study, not a near-term detection campaign.",
        "- NO_GO: current assumptions do not support the campaign.",
        "",
        "## Scientific Discipline",
        "",
        "Each stage must pass null tests, injection recovery, systematic-impostor rejection, and a systematics budget before any detection-like result is interpreted.",
    ]
    output_path.write_text("\n".join(lines), encoding="utf-8")
