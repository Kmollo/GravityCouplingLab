"""Experiment 33: final manuscript-style report."""

from __future__ import annotations

import pandas as pd

from gravity_lab.literature import literature_comparison_table


def _load(data_dir, filename: str) -> pd.DataFrame:
    return pd.read_csv(data_dir / filename)


def run(data_dir, graph_dir, report_dir) -> pd.DataFrame:
    """Write a submission-ready manuscript-style simulation report."""
    campaign = _load(data_dir, "campaign_submission_summary.csv")
    boundary = _load(data_dir, "exp_31_sensitivity_boundary.csv")
    robustness = _load(data_dir, "exp_32_robustness_sweep.csv")
    validation = _load(data_dir, "exp_20_validation_summary.csv")
    result_engine = _load(data_dir, "exp_19_result_engine_summary.csv")
    hardware = _load(data_dir, "exp_21_hardware_design.csv")
    systematics = _load(data_dir, "exp_22_systematics_budget.csv")
    literature = literature_comparison_table()
    literature.to_csv(data_dir / "literature_comparison_anchors.csv", index=False)

    pass_boundary = boundary[boundary["final_status"].isin(["GO", "GO_WITH_CONTROLS"])]
    minimum_detectable = (
        float(pass_boundary["coupling_reduction"].min()) if not pass_boundary.empty else float("nan")
    )
    no_go_boundary = boundary[~boundary["final_status"].isin(["GO", "GO_WITH_CONTROLS"])]
    first_no_go = (
        float(no_go_boundary["coupling_reduction"].max()) if not no_go_boundary.empty else float("nan")
    )
    robustness_rollup = (
        robustness.groupby("target_coupling")["passes_robustness_gate"]
        .mean()
        .rename("robustness_pass_fraction")
        .reset_index()
    )

    headline = pd.DataFrame(
        [
            {
                "minimum_detectable_reduction_in_boundary_sweep": minimum_detectable,
                "largest_failed_reduction_in_boundary_sweep": first_no_go,
                "campaigns_go_with_controls": int((campaign["final_status"] == "GO_WITH_CONTROLS").sum()),
                "campaigns_no_go": int((campaign["final_status"] == "NO_GO").sum()),
                "null_stress_false_positive_rate": float(campaign["null_stress_false_positive_rate"].iloc[0]),
                "validation_overall_passed": bool(validation["overall_passed"].all()),
            }
        ]
    )
    headline.to_csv(data_dir / "final_manuscript_headline_results.csv", index=False)

    lines = [
        "# GravityCouplingLab: Detectability Thresholds for Hypothetical Gravity-Coupling Reduction",
        "",
        "## Abstract",
        "",
        "GravityCouplingLab is a Monte Carlo feasibility framework for estimating detectability thresholds for a hypothetical reduction in Newtonian gravitational coupling. The study uses null tests, injection recovery, systematic-impostor checks, hardware planning, and systematics budgeting. It does not claim anti-gravity, gravitational shielding, or new physics. Its purpose is to quantify what coupling reductions would be detectable under explicit assumptions and where the modeled setup fails.",
        "",
        "## Core Model",
        "",
        "```text",
        "F = G * (m1 * m2 / r^2) * C",
        "```",
        "",
        "`C=1.0` is normal Newtonian coupling. `C<1.0` is a hypothetical reduced-coupling condition.",
        "",
        "## Headline Results",
        "",
        "```text",
        headline.to_string(index=False),
        "```",
        "",
        "## Formal Campaign Results",
        "",
        "```text",
        campaign.to_string(index=False),
        "```",
        "",
        "## Literature Comparison",
        "",
        "The current simulation threshold is not competitive with existing precision tests of gravity or the equivalence principle. Its value is methodological: it provides an open feasibility pipeline with explicit null, injection, and systematic checks.",
        "",
        "```text",
        literature.to_string(index=False),
        "```",
        "",
        "## Sensitivity Boundary",
        "",
        "```text",
        boundary.to_string(index=False),
        "```",
        "",
        "## Robustness Sweep",
        "",
        "```text",
        robustness.to_string(index=False),
        "```",
        "",
        "## Robustness Rollup",
        "",
        "```text",
        robustness_rollup.to_string(index=False),
        "```",
        "",
        "## Validation Gate",
        "",
        "```text",
        validation.to_string(index=False),
        "```",
        "",
        "## Result Engine Requirements",
        "",
        "```text",
        result_engine.to_string(index=False),
        "```",
        "",
        "## Hardware Concepts",
        "",
        "```text",
        hardware.to_string(index=False),
        "```",
        "",
        "## Systematics Budget",
        "",
        "```text",
        systematics.to_string(index=False),
        "```",
        "",
        "## Interpretation",
        "",
        "The current simulated lab supports strong-to-moderate hypothetical coupling-reduction campaigns at C=0.99 and C=0.999 under strict controls. The boundary sweep places the modeled detection threshold near the high end of the 1e-3 coupling-reduction scale. Campaigns at C=0.9999 and smaller fail under the current default campaign assumptions. This should be read as a detectability result, not as evidence for a physical anomaly.",
        "",
        "## Limitations",
        "",
        "- This is a simulation study, not a physical detection.",
        "- Sensor noise, systematics, and hardware concepts are modeled at planning level.",
        "- Real experiments require thermal control, vibration isolation, electrostatic shielding, magnetic monitoring, calibration discipline, blinded protocols, null tests, and independent replication.",
        "- Electromagnetic, thermal, mechanical, and environmental artifacts can mimic weak force signals.",
        "",
        "## Responsible Claim",
        "",
        "The responsible claim is: under the modeled assumptions, GravityCouplingLab detects hypothetical coupling reductions of order 1e-3 with strict controls and fails at order 1e-4 and below. This is a simulation-based feasibility boundary, not a measurement of real-world reduced gravity coupling.",
        "",
        "## Conclusion",
        "",
        "GravityCouplingLab turns a speculative coupling-reduction idea into a falsifiable detectability question. Under current assumptions, reductions of order 1e-3 are detectable with controls, while reductions of order 1e-4 and below are no-go without upgraded hardware or stronger noise/systematics assumptions. Existing precision gravity experiments are substantially more sensitive in their own observables, so this work should be positioned as an open simulation and planning framework rather than a new-physics constraint.",
    ]
    report_path = report_dir / "GravityCouplingLab_Final_Manuscript_Report.md"
    report_path.write_text("\n".join(lines), encoding="utf-8")
    return headline
