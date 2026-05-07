"""Run all GravityCouplingLab experiments."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from experiments import (
    exp_01_force_baseline,
    exp_02_coupling_detectability,
    exp_03_noise_threshold,
    exp_04_torsion_balance,
    exp_05_geometry_sweep,
    exp_06_power_analysis,
    exp_07_systematics_stress,
    exp_08_likelihood_estimation,
    exp_09_sensor_benchmark,
    exp_10_tiny_c_requirements,
    exp_11_geometry_optimizer,
    exp_12_systematic_masquerade,
    exp_13_blind_protocol,
    exp_14_modulation_protocol,
    exp_15_non_gaussian_noise,
    exp_16_multi_setup_inference,
    exp_17_control_channel_correction,
    exp_18_replication_meta_analysis,
    exp_19_result_engine,
    exp_20_validation_suite,
    exp_21_hardware_design,
    exp_22_systematics_budget,
    exp_23_campaign_ladder,
    exp_24_campaign_01_c099,
    exp_25_campaign_02_c0999,
    exp_26_campaign_03_c09999,
    exp_27_campaign_04_c099999,
    exp_28_campaign_05_c0999999,
    exp_29_campaign_06_null_stress,
    exp_30_campaign_submission_summary,
    exp_31_sensitivity_boundary,
    exp_32_robustness_sweep,
    exp_33_final_manuscript,
)
from gravity_lab.reporting import write_markdown_report


ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "outputs" / "data"
GRAPH_DIR = ROOT / "outputs" / "graphs"
REPORT_DIR = ROOT / "outputs" / "reports"


def ensure_output_dirs() -> None:
    """Create output directories if they do not already exist."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    GRAPH_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)


def build_summary(
    baseline: pd.DataFrame,
    detectability: pd.DataFrame,
    noise_threshold: pd.DataFrame,
    torsion: pd.DataFrame,
    power: pd.DataFrame,
    likelihood: pd.DataFrame,
) -> pd.DataFrame:
    """Build a terminal-friendly summary table."""
    threshold_summary = (
        noise_threshold.groupby("coupling")["max_noise_for_80pct_detection"]
        .max()
        .reset_index()
    )
    summary = detectability.merge(threshold_summary, on="coupling", how="left")
    summary = summary.merge(
        torsion[
            [
                "coupling",
                "expected_angle_shift_rad",
                "p_value",
                "detectable",
            ]
        ].rename(
            columns={
                "p_value": "torsion_p_value",
                "detectable": "torsion_detectable",
            }
        ),
        on="coupling",
        how="left",
    )
    summary["baseline_force_N"] = baseline.loc[0, "force_N"]
    power_summary = (
        power.groupby("coupling")["required_trials_for_80pct_power"]
        .max()
        .reset_index()
    )
    summary = summary.merge(power_summary, on="coupling", how="left")
    likelihood_summary = likelihood[
        [
            "true_coupling",
            "best_coupling",
            "credible_low_95",
            "credible_high_95",
        ]
    ].head(1)
    for column in likelihood_summary.columns:
        summary[f"likelihood_{column}"] = likelihood_summary[column].iloc[0]
    columns = [
        "coupling",
        "expected_force",
        "expected_difference",
        "snr",
        "p_value",
        "detectable",
        "detection_probability",
        "false_positive_probability",
        "max_noise_for_80pct_detection",
        "required_trials_for_80pct_power",
        "expected_angle_shift_rad",
        "torsion_p_value",
        "torsion_detectable",
        "likelihood_best_coupling",
        "likelihood_credible_low_95",
        "likelihood_credible_high_95",
    ]
    return summary[columns]


def build_advanced_summary(results: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """Build a compact summary of the 10 advanced experiments."""
    rows = []
    sensor = results["Experiment 9 Sensor Benchmark"]
    tiny_sensor = sensor[sensor["coupling"] == 0.999999]
    best_sensor = tiny_sensor.sort_values("detection_probability", ascending=False).iloc[0]
    rows.append(
        {
            "experiment": "09 sensor benchmark",
            "headline_metric": "best C=0.999999 detection probability",
            "value": best_sensor["detection_probability"],
            "detail": f"{best_sensor['sensor']} at {best_sensor['integration_time_s']} s",
        }
    )

    req = results["Experiment 10 Tiny-C Requirements"]
    best_req = req[req["coupling"] == 0.999999].sort_values(
        "required_noise_for_snr5_N",
        ascending=False,
    ).iloc[0]
    rows.append(
        {
            "experiment": "10 tiny-C requirements",
            "headline_metric": "least demanding noise for C=0.999999 SNR=5",
            "value": best_req["required_noise_for_snr5_N"],
            "detail": f"m1={best_req['m1_kg']} kg, r={best_req['r_m']} m",
        }
    )

    geometry = results["Experiment 11 Geometry Optimizer"].iloc[0]
    rows.append(
        {
            "experiment": "11 geometry optimizer",
            "headline_metric": "best feasible SNR for C=0.999999",
            "value": geometry["snr"],
            "detail": f"m1={geometry['m1_kg']:.3g} kg, r={geometry['r_m']:.3g} m",
        }
    )

    masquerade = results["Experiment 12 Systematic Masquerade"]
    risky = masquerade[masquerade["false_detection_probability"] >= 0.8]
    rows.append(
        {
            "experiment": "12 systematic masquerade",
            "headline_metric": "smallest spurious fraction with >=80% false detection",
            "value": risky["spurious_fraction_of_normal_force"].min() if not risky.empty else float("nan"),
            "detail": "active-only systematic offset",
        }
    )

    blind = results["Experiment 13 Blind Protocol"]
    rows.append(
        {
            "experiment": "13 blind protocol",
            "headline_metric": "C=0.99 blind detection rate",
            "value": blind.loc[blind["coupling"] == 0.99, "blind_detection_rate"].iloc[0],
            "detail": "label-shuffled simulated trials",
        }
    )

    modulation = results["Experiment 14 Modulation Protocol"]
    max_drift = modulation["drift_scale"].max()
    alternating = modulation[
        (modulation["drift_scale"] == max_drift) & (modulation["protocol"] == "alternating")
    ].iloc[0]
    rows.append(
        {
            "experiment": "14 modulation protocol",
            "headline_metric": "alternating detection probability at maximum drift",
            "value": alternating["detection_probability"],
            "detail": f"drift_scale={max_drift}",
        }
    )

    non_gaussian = results["Experiment 15 Non-Gaussian Noise"]
    outlier_case = non_gaussian[
        (non_gaussian["noise_model"] == "one_percent_outliers") & (non_gaussian["coupling"] == 0.99)
    ].iloc[0]
    rows.append(
        {
            "experiment": "15 non-Gaussian noise",
            "headline_metric": "C=0.99 detection under 1% outliers",
            "value": outlier_case["detection_probability"],
            "detail": "heavy outlier model",
        }
    )

    multi = results["Experiment 16 Multi-Setup Inference"]
    combined = multi[(multi["setup"] == "combined") & (multi["true_coupling"] == 0.999999)].iloc[0]
    rows.append(
        {
            "experiment": "16 multi-setup inference",
            "headline_metric": "combined SE for C=0.999999",
            "value": combined["combined_standard_error"],
            "detail": "inverse-variance combined setups",
        }
    )

    correction = results["Experiment 17 Control-Channel Correction"]
    max_shift = correction["monitor_shift"].max()
    raw = correction[
        (correction["monitor_shift"] == max_shift) & (correction["method"] == "raw_difference")
    ].iloc[0]
    corrected = correction[
        (correction["monitor_shift"] == max_shift)
        & (correction["method"] == "control_channel_corrected")
    ].iloc[0]
    rows.append(
        {
            "experiment": "17 control-channel correction",
            "headline_metric": "error reduction at maximum monitor shift",
            "value": raw["mean_absolute_delta_error_N"] / corrected["mean_absolute_delta_error_N"],
            "detail": "raw error divided by corrected error",
        }
    )

    replication = results["Experiment 18 Replication Meta-Analysis"]
    replication_case = replication[
        (replication["true_coupling"] == 0.9999) & (replication["lab_bias_std_N"] == 0.0)
    ].iloc[0]
    rows.append(
        {
            "experiment": "18 replication meta-analysis",
            "headline_metric": "C=0.9999 detection with zero lab bias",
            "value": replication_case["replication_detection_probability"],
            "detail": "five simulated independent labs",
        }
    )
    return pd.DataFrame(rows)


def main() -> pd.DataFrame:
    """Run all experiments, save artifacts, and print a clean summary."""
    ensure_output_dirs()
    print("GravityCouplingLab")
    print("Scientific simulation of hypothetical gravity-coupling detectability")
    print()

    baseline = exp_01_force_baseline.run(DATA_DIR, GRAPH_DIR)
    detectability = exp_02_coupling_detectability.run(DATA_DIR, GRAPH_DIR)
    noise_threshold = exp_03_noise_threshold.run(DATA_DIR, GRAPH_DIR)
    torsion = exp_04_torsion_balance.run(DATA_DIR, GRAPH_DIR)
    geometry = exp_05_geometry_sweep.run(DATA_DIR, GRAPH_DIR)
    power = exp_06_power_analysis.run(DATA_DIR, GRAPH_DIR)
    systematics = exp_07_systematics_stress.run(DATA_DIR, GRAPH_DIR)
    likelihood = exp_08_likelihood_estimation.run(DATA_DIR, GRAPH_DIR)
    advanced_results = {
        "Experiment 9 Sensor Benchmark": exp_09_sensor_benchmark.run(DATA_DIR, GRAPH_DIR),
        "Experiment 10 Tiny-C Requirements": exp_10_tiny_c_requirements.run(DATA_DIR, GRAPH_DIR),
        "Experiment 11 Geometry Optimizer": exp_11_geometry_optimizer.run(DATA_DIR, GRAPH_DIR),
        "Experiment 12 Systematic Masquerade": exp_12_systematic_masquerade.run(DATA_DIR, GRAPH_DIR),
        "Experiment 13 Blind Protocol": exp_13_blind_protocol.run(DATA_DIR, GRAPH_DIR),
        "Experiment 14 Modulation Protocol": exp_14_modulation_protocol.run(DATA_DIR, GRAPH_DIR),
        "Experiment 15 Non-Gaussian Noise": exp_15_non_gaussian_noise.run(DATA_DIR, GRAPH_DIR),
        "Experiment 16 Multi-Setup Inference": exp_16_multi_setup_inference.run(DATA_DIR, GRAPH_DIR),
        "Experiment 17 Control-Channel Correction": exp_17_control_channel_correction.run(DATA_DIR, GRAPH_DIR),
        "Experiment 18 Replication Meta-Analysis": exp_18_replication_meta_analysis.run(DATA_DIR, GRAPH_DIR),
    }
    result_engine = exp_19_result_engine.run(DATA_DIR, GRAPH_DIR, REPORT_DIR)
    validation_summary = exp_20_validation_suite.run(DATA_DIR, GRAPH_DIR, REPORT_DIR)
    hardware_design = exp_21_hardware_design.run(DATA_DIR, GRAPH_DIR, REPORT_DIR)
    systematics_budget = exp_22_systematics_budget.run(
        DATA_DIR,
        GRAPH_DIR,
        REPORT_DIR,
        hardware_design,
    )
    campaign_ladder = exp_23_campaign_ladder.run(
        DATA_DIR,
        GRAPH_DIR,
        REPORT_DIR,
        result_engine,
        hardware_design,
        systematics_budget,
        validation_summary,
    )
    campaign_01 = exp_24_campaign_01_c099.run(
        DATA_DIR,
        GRAPH_DIR,
        REPORT_DIR,
        hardware_design,
        systematics_budget,
    )
    campaign_02 = exp_25_campaign_02_c0999.run(
        DATA_DIR,
        GRAPH_DIR,
        REPORT_DIR,
        hardware_design,
        systematics_budget,
    )
    campaign_03 = exp_26_campaign_03_c09999.run(
        DATA_DIR,
        GRAPH_DIR,
        REPORT_DIR,
        hardware_design,
        systematics_budget,
    )
    campaign_04 = exp_27_campaign_04_c099999.run(
        DATA_DIR,
        GRAPH_DIR,
        REPORT_DIR,
        hardware_design,
        systematics_budget,
    )
    campaign_05 = exp_28_campaign_05_c0999999.run(
        DATA_DIR,
        GRAPH_DIR,
        REPORT_DIR,
        hardware_design,
        systematics_budget,
    )
    campaign_06_null = exp_29_campaign_06_null_stress.run(DATA_DIR, GRAPH_DIR, REPORT_DIR)
    campaign_submission = exp_30_campaign_submission_summary.run(
        DATA_DIR,
        GRAPH_DIR,
        REPORT_DIR,
        [campaign_01, campaign_02, campaign_03, campaign_04, campaign_05],
    )
    sensitivity_boundary = exp_31_sensitivity_boundary.run(
        DATA_DIR,
        GRAPH_DIR,
        REPORT_DIR,
        hardware_design,
        systematics_budget,
    )
    robustness_sweep = exp_32_robustness_sweep.run(DATA_DIR, GRAPH_DIR, REPORT_DIR)
    final_manuscript = exp_33_final_manuscript.run(DATA_DIR, GRAPH_DIR, REPORT_DIR)

    summary = build_summary(baseline, detectability, noise_threshold, torsion, power, likelihood)
    summary.to_csv(DATA_DIR / "summary.csv", index=False)
    advanced_summary = build_advanced_summary(advanced_results)
    advanced_summary.to_csv(DATA_DIR / "advanced_experiment_summary.csv", index=False)
    write_markdown_report(
        REPORT_DIR / "latest_run_report.md",
        summary,
        {
            "Geometry Sweep": geometry,
            "Power Analysis": power,
            "Systematics Stress Test": systematics,
            "Likelihood Estimation": likelihood[
                [
                    "coupling",
                    "posterior_weight",
                    "true_coupling",
                    "best_coupling",
                    "credible_low_95",
                    "credible_high_95",
                ]
            ].sort_values("posterior_weight", ascending=False),
            "Advanced Experiment Summary": advanced_summary,
            **advanced_results,
            "Experiment 19 Result Engine": result_engine,
            "Experiment 20 Validation Suite": validation_summary,
            "Experiment 21 Hardware Design": hardware_design,
            "Experiment 22 Systematics Budget": systematics_budget,
            "Experiment 23 Campaign Ladder": campaign_ladder,
            "Campaign 1 C=0.99": campaign_01,
            "Campaign 2 C=0.999": campaign_02,
            "Campaign 3 C=0.9999": campaign_03,
            "Campaign 4 C=0.99999": campaign_04,
            "Campaign 5 C=0.999999": campaign_05,
            "Campaign 6 Null Stress": campaign_06_null,
            "Campaign Submission Summary": campaign_submission,
            "Experiment 31 Sensitivity Boundary": sensitivity_boundary,
            "Experiment 32 Robustness Sweep": robustness_sweep,
            "Experiment 33 Final Manuscript": final_manuscript,
        },
    )

    print()
    print("Summary")
    print(
        summary.to_string(
            index=False,
            formatters={
                "coupling": "{:.6g}".format,
                "expected_force": "{:.6e}".format,
                "expected_difference": "{:.6e}".format,
                "snr": "{:.6e}".format,
                "p_value": "{:.6e}".format,
                "detection_probability": "{:.2f}".format,
                "false_positive_probability": "{:.2f}".format,
                "max_noise_for_80pct_detection": lambda x: "n/a"
                if pd.isna(x)
                else f"{x:.6e}",
                "required_trials_for_80pct_power": lambda x: "n/a"
                if pd.isna(x)
                else f"{x:.0f}",
                "expected_angle_shift_rad": "{:.6e}".format,
                "torsion_p_value": "{:.6e}".format,
                "likelihood_best_coupling": "{:.6g}".format,
                "likelihood_credible_low_95": "{:.6g}".format,
                "likelihood_credible_high_95": "{:.6g}".format,
            },
        )
    )
    print()
    print("Advanced experiment summary")
    print(
        advanced_summary.to_string(
            index=False,
            formatters={
                "value": "{:.6e}".format,
            },
        )
    )
    print()
    print("Result engine")
    print(
        result_engine[
            [
                "target_coupling",
                "default_decision",
                "decision",
                "default_required_integration_time_s",
                "best_sensor",
                "best_m1_kg",
                "best_r_m",
                "best_required_integration_time_s",
            ]
        ].to_string(
            index=False,
            formatters={
                "target_coupling": "{:.6g}".format,
                "default_required_integration_time_s": lambda x: "n/a"
                if pd.isna(x)
                else f"{x:.3e}",
                "best_m1_kg": "{:.3g}".format,
                "best_r_m": "{:.3g}".format,
                "best_required_integration_time_s": lambda x: "n/a"
                if pd.isna(x)
                else f"{x:.3e}",
            },
        )
    )
    print()
    print("Validation suite")
    print(
        validation_summary.to_string(
            index=False,
            formatters={
                "value": "{:.6e}".format,
                "pass_threshold": "{:.6e}".format,
            },
        )
    )
    print()
    print("Hardware concepts passing strict target")
    hardware_passing = hardware_design[hardware_design["meets_target"]][
        [
            "concept",
            "target_coupling",
            "required_integration_time_s",
            "power_at_limit",
            "snr_at_limit",
        ]
    ]
    print(
        hardware_passing.head(12).to_string(
            index=False,
            formatters={
                "target_coupling": "{:.6g}".format,
                "required_integration_time_s": lambda x: "n/a"
                if pd.isna(x)
                else f"{x:.3e}",
                "power_at_limit": "{:.3f}".format,
                "snr_at_limit": "{:.3e}".format,
            },
        )
    )
    print()
    print("Tightest systematics budget lines")
    tightest_budget = systematics_budget.sort_values("allowed_force_equiv_N").head(8)
    print(
        tightest_budget[
            [
                "concept",
                "target_coupling",
                "systematic",
                "allowed_force_equiv_N",
                "allowed_parameter_error",
                "parameter_unit",
            ]
        ].to_string(
            index=False,
            formatters={
                "target_coupling": "{:.6g}".format,
                "allowed_force_equiv_N": "{:.6e}".format,
                "allowed_parameter_error": "{:.6e}".format,
            },
        )
    )
    print()
    print("Campaign ladder")
    print(
        campaign_ladder[
            [
                "target_coupling",
                "classification",
                "recommended_hardware",
                "tightest_allowed_systematic_force_N",
                "recommended_action",
            ]
        ].to_string(
            index=False,
            formatters={
                "target_coupling": "{:.6g}".format,
                "tightest_allowed_systematic_force_N": "{:.6e}".format,
            },
        )
    )
    print()
    print("Campaign 1 C=0.99")
    print(
        campaign_01.to_string(
            index=False,
            formatters={
                "target_coupling": "{:.6g}".format,
                "coupling_reduction": "{:.6e}".format,
                "expected_difference_N": "{:.6e}".format,
                "detection_rate": "{:.3f}".format,
                "false_positive_rate": "{:.3f}".format,
                "injection_detection_rate": "{:.3f}".format,
                "injection_interval_coverage_rate": "{:.3f}".format,
                "clean_impostor_rate": "{:.3f}".format,
                "hardware_required_time_s": lambda x: "n/a"
                if pd.isna(x)
                else f"{x:.3e}",
                "hardware_power_at_limit": "{:.3f}".format,
                "tightest_systematic_budget_N": "{:.6e}".format,
            },
        )
    )
    print()
    print("Campaign 2 C=0.999")
    print(
        campaign_02.to_string(
            index=False,
            formatters={
                "target_coupling": "{:.6g}".format,
                "coupling_reduction": "{:.6e}".format,
                "expected_difference_N": "{:.6e}".format,
                "detection_rate": "{:.3f}".format,
                "false_positive_rate": "{:.3f}".format,
                "injection_detection_rate": "{:.3f}".format,
                "injection_interval_coverage_rate": "{:.3f}".format,
                "clean_impostor_rate": "{:.3f}".format,
                "hardware_required_time_s": lambda x: "n/a"
                if pd.isna(x)
                else f"{x:.3e}",
                "hardware_power_at_limit": "{:.3f}".format,
                "tightest_systematic_budget_N": "{:.6e}".format,
            },
        )
    )
    print()
    print("Campaign submission summary")
    print(
        campaign_submission[
            [
                "campaign_id",
                "target_coupling",
                "detection_rate",
                "false_positive_rate",
                "injection_detection_rate",
                "clean_impostor_rate",
                "final_status",
            ]
        ].to_string(
            index=False,
            formatters={
                "target_coupling": "{:.6g}".format,
                "detection_rate": "{:.3f}".format,
                "false_positive_rate": "{:.3f}".format,
                "injection_detection_rate": "{:.3f}".format,
                "clean_impostor_rate": "{:.3f}".format,
            },
        )
    )
    print()
    print("Campaign 6 null stress")
    print(
        campaign_06_null.to_string(
            index=False,
            formatters={
                "false_positive_rate": "{:.4f}".format,
                "interval_coverage_rate": "{:.4f}".format,
            },
        )
    )
    print()
    print("Sensitivity boundary")
    boundary_display = sensitivity_boundary[
        [
            "target_coupling",
            "coupling_reduction",
            "detection_rate",
            "injection_detection_rate",
            "final_status",
            "minimum_detectable_reduction_in_sweep",
        ]
    ]
    print(
        boundary_display.to_string(
            index=False,
            formatters={
                "target_coupling": "{:.6g}".format,
                "coupling_reduction": "{:.6e}".format,
                "detection_rate": "{:.3f}".format,
                "injection_detection_rate": "{:.3f}".format,
                "minimum_detectable_reduction_in_sweep": "{:.6e}".format,
            },
        )
    )
    print()
    print("Final manuscript headline")
    print(
        final_manuscript.to_string(
            index=False,
            formatters={
                "minimum_detectable_reduction_in_boundary_sweep": "{:.6e}".format,
                "largest_failed_reduction_in_boundary_sweep": "{:.6e}".format,
                "null_stress_false_positive_rate": "{:.4f}".format,
            },
        )
    )
    print()
    print(f"CSV outputs: {DATA_DIR}")
    print(f"Graph outputs: {GRAPH_DIR}")
    print(f"Report output: {REPORT_DIR}")
    return summary


if __name__ == "__main__":
    main()
