"""Experiment 31: sensitivity boundary map."""

from __future__ import annotations

import pandas as pd

from gravity_lab.campaign_runner import CampaignConfig, run_formal_campaign
from gravity_lab.plotting import plot_single_line


def run(
    data_dir,
    graph_dir,
    report_dir,
    hardware_design: pd.DataFrame | None = None,
    systematics_budget: pd.DataFrame | None = None,
    repeats: int = 220,
) -> pd.DataFrame:
    """Map the pass/fail boundary between C=0.999 and C=0.9999."""
    if hardware_design is None:
        hardware_design = pd.read_csv(data_dir / "exp_21_hardware_design.csv")
    if systematics_budget is None:
        systematics_budget = pd.read_csv(data_dir / "exp_22_systematics_budget.csv")

    target_couplings = [
        0.9990,
        0.99905,
        0.99910,
        0.99915,
        0.99920,
        0.99930,
        0.99940,
        0.99950,
        0.99960,
        0.99970,
        0.99980,
        0.99990,
    ]
    summaries = []
    trial_frames = []
    validation_frames = []
    for index, coupling in enumerate(target_couplings, start=1):
        config = CampaignConfig(
            campaign_id=f"boundary_c_{str(coupling).replace('.', '_')}",
            target_coupling=coupling,
            repeats=repeats,
            seed=20260600 + index,
        )
        trials, validation, summary = run_formal_campaign(
            config,
            hardware_design,
            systematics_budget,
        )
        trials["boundary_index"] = index
        validation["boundary_index"] = index
        summary["boundary_index"] = index
        trial_frames.append(trials)
        validation_frames.append(validation)
        summaries.append(summary)

    boundary = pd.concat(summaries, ignore_index=True)
    trials_all = pd.concat(trial_frames, ignore_index=True)
    validation_all = pd.concat(validation_frames, ignore_index=True)
    pass_rows = boundary[boundary["final_status"].isin(["GO", "GO_WITH_CONTROLS"])]
    threshold = float(pass_rows["coupling_reduction"].min()) if not pass_rows.empty else float("nan")
    boundary["minimum_detectable_reduction_in_sweep"] = threshold
    boundary["threshold_statement"] = (
        "No passing coupling reduction in sweep"
        if pd.isna(threshold)
        else f"Detected boundary at approximately 1-C >= {threshold:.3e}"
    )

    boundary.to_csv(data_dir / "exp_31_sensitivity_boundary.csv", index=False)
    trials_all.to_csv(data_dir / "exp_31_sensitivity_boundary_trials.csv", index=False)
    validation_all.to_csv(data_dir / "exp_31_sensitivity_boundary_validation.csv", index=False)

    plot_single_line(
        boundary,
        "coupling_reduction",
        "detection_rate",
        graph_dir / "sensitivity_boundary_detection_rate.png",
        "Sensitivity Boundary Detection Rate",
        "Coupling reduction 1-C",
        "Detection rate",
        y_min=0.0,
        y_max=1.0,
        log_x=True,
    )
    plot_single_line(
        boundary,
        "coupling_reduction",
        "injection_detection_rate",
        graph_dir / "sensitivity_boundary_injection_recovery.png",
        "Sensitivity Boundary Injection Recovery",
        "Coupling reduction 1-C",
        "Injection detection rate",
        y_min=0.0,
        y_max=1.0,
        log_x=True,
    )

    report = [
        "# Experiment 31 Sensitivity Boundary Map",
        "",
        "## Purpose",
        "",
        "Locate the coupling-reduction boundary between the passing C=0.999 campaign and the failing C=0.9999 campaign.",
        "",
        "## Boundary Summary",
        "",
        "```text",
        boundary.to_string(index=False),
        "```",
        "",
        "## Headline",
        "",
        str(boundary["threshold_statement"].iloc[0]),
    ]
    (report_dir / "exp_31_sensitivity_boundary_report.md").write_text(
        "\n".join(report),
        encoding="utf-8",
    )
    return boundary
