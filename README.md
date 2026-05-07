# GravityCouplingLab

GravityCouplingLab is a disciplined scientific simulation framework for testing the detectability of a hypothetical gravity-coupling reduction factor. It does not claim that anti-gravity is real.

The model is Newtonian gravity with a hypothetical coupling factor:

```text
F = G * (m1 * m2 / r^2) * C
```

Where `C = 1.0` represents normal gravity and `C < 1.0` represents a reduced gravitational coupling in the simulated active condition.

## Scientific Limits

- This does not prove anti-gravity.
- This only simulates detectability of a hypothetical coupling factor.
- Real experiments would require thermal control, vibration isolation, magnetic shielding, electrostatic shielding, and independent replication.
- Electrons are not ideal for first tests because electromagnetic forces dominate.
- Neutral atoms or neutrons would be better for future physical detection, but this simulation starts with torsion-balance-style force detection.

## Default Parameters

| Parameter | Value |
| --- | ---: |
| `m1` | `1.0 kg` |
| `m2` | `1.0 kg` |
| `r` | `0.1 m` |
| `noise_std` | `1e-10 N` |
| `trials` | `10,000` |
| `alpha` | `0.05` |

Coupling values tested:

```text
1.0, 0.999999, 0.9999, 0.99, 0.9
```

## Experiments

1. `exp_01_force_baseline.py`
   Calculates the gravitational force between two 1 kg masses separated by 0.1 m.

2. `exp_02_coupling_detectability.py`
   Compares each active coupling value against a control condition with `C = 1.0`. It reports mean force, standard deviation, mean difference, p-value, effect size, signal-to-noise ratio, detection probability, and false positive probability.

3. `exp_03_noise_threshold.py`
   Sweeps Gaussian force sensor noise from `1e-12 N` to `1e-7 N` and estimates the maximum noise level where each coupling value reaches at least 80% detection probability.

4. `exp_04_torsion_balance.py`
   Uses a simplified torsion balance model:

```text
torque = F * lever_arm
theta = torque / torsion_constant
```

With `lever_arm = 0.25 m` and `torsion_constant = 1e-8 N*m/rad`.

5. `exp_05_geometry_sweep.py`
   Sweeps source mass and mass separation for a representative `C = 0.99` case. This estimates how geometry changes the force difference and signal-to-noise ratio.

6. `exp_06_power_analysis.py`
   Performs analytical power calculations and estimates the approximate trials per condition required for 80% detection power.

7. `exp_07_systematics_stress.py`
   Adds calibration scale error, linear drift, and sinusoidal vibration-like disturbance to test whether apparent detections survive plausible non-ideal measurement behavior.

8. `exp_08_likelihood_estimation.py`
   Runs a likelihood scan over candidate coupling values and reports a maximum-likelihood estimate with a 95% central credible interval-style summary.

9. `exp_09_sensor_benchmark.py`
   Compares the default force-noise assumption against reference sensor scenarios, including published attonewton cantilever and atom-interferometer acceleration sensitivity anchors.

10. `exp_10_tiny_c_requirements.py`
    Estimates the noise floor and sample size required to detect very small coupling changes such as `C = 0.999999`.

11. `exp_11_geometry_optimizer.py`
    Searches source-mass and separation geometry under a simple dense-sphere clearance constraint.

12. `exp_12_systematic_masquerade.py`
    Quantifies how small active-only force offsets can mimic reduced coupling.

13. `exp_13_blind_protocol.py`
    Simulates blinded active/control assignment and unblinded detection scoring.

14. `exp_14_modulation_protocol.py`
    Compares blocked and alternating measurement protocols under linear drift.

15. `exp_15_non_gaussian_noise.py`
    Tests robustness against heavy-tailed and outlier-contaminated noise.

16. `exp_16_multi_setup_inference.py`
    Combines multiple apparatus geometries with inverse-variance weighting.

17. `exp_17_control_channel_correction.py`
    Uses an environmental monitor channel to correct correlated spurious force shifts.

18. `exp_18_replication_meta_analysis.py`
    Aggregates simulated independent laboratories with possible lab-specific bias.

19. `exp_19_result_engine.py`
    Runs the result engine and requirement optimizer. It reports whether the default bench setup meets the configured decision standard, searches upgraded sensor/geometry designs, estimates required integration time, and writes a focused requirements report.

20. `exp_20_validation_suite.py`
    Runs the Null + Injection Validation Suite. It checks false positives under `C = 1.0`, recovery of hidden injected coupling reductions, confidence interval coverage, and systematic-impostor rejection.

21. `exp_21_hardware_design.py`
    Compares planning-level hardware concepts such as a default tabletop force probe, improved torsion balance, close-range microforce sensor, cryogenic attonewton sensitivity scenario, large-source Cavendish-style setup, and atom-gradiometer-equivalent scenario.

22. `exp_22_systematics_budget.py`
    Builds force-equivalent systematic error budgets for selected hardware concepts, including calibration, distance, source-mass, thermal, vibration, electrostatic, and magnetic limits.

23. `exp_23_campaign_ladder.py`
    Builds the coupling-detection campaign ladder. It classifies targets such as `C = 0.99`, `0.999`, `0.9999`, and `0.999999` as ready, ready with care, needs upgrade, future feasibility only, or no-go.

24. `exp_24_campaign_01_c099.py`
    Runs Campaign 1 for `C = 0.99`. It performs a dedicated campaign go/no-go run with active, null, injection, and systematic-impostor trials.

25. `exp_25_campaign_02_c0999.py`
    Runs Campaign 2 for `C = 0.999`, the next rung after the strong-signal campaign.

26. `exp_26_campaign_03_c09999.py`
    Runs Campaign 3 for `C = 0.9999`.

27. `exp_27_campaign_04_c099999.py`
    Runs Campaign 4 for `C = 0.99999`.

28. `exp_28_campaign_05_c0999999.py`
    Runs Campaign 5 for `C = 0.999999`.

29. `exp_29_campaign_06_null_stress.py`
    Runs Campaign 6, a larger null-only stress campaign for false-positive control.

30. `exp_30_campaign_submission_summary.py`
    Combines all formal campaign results into a submission-style summary report.

31. `exp_31_sensitivity_boundary.py`
    Maps the detection boundary between `C = 0.999` and `C = 0.9999`.

32. `exp_32_robustness_sweep.py`
    Stress-tests the results under degraded noise, fewer samples, outliers, and active-channel bias.

33. `exp_33_final_manuscript.py`
    Generates the final manuscript-style simulation report.

## Lab Modules

- `gravity_lab/physics.py`: Newtonian force, force difference, torque, and angular deflection.
- `gravity_lab/noise.py`: Gaussian and colored noise models.
- `gravity_lab/systematics.py`: Calibration, drift, and vibration disturbance models.
- `gravity_lab/analysis.py`: Welch-style two-sample comparison, effect size, and SNR.
- `gravity_lab/power.py`: Analytical power and sample-size estimates.
- `gravity_lab/bayesian.py`: Likelihood scoring for candidate coupling factors.
- `gravity_lab/plotting.py`: Dependency-light PNG graph renderer.
- `gravity_lab/reference_data.py`: Reference sensitivity assumptions and source metadata.
- `gravity_lab/result_engine.py`: Requirement optimizer, pass/fail criteria, and design recommendations.
- `gravity_lab/validation.py`: Null, injection, and systematic-impostor validation helpers.
- `gravity_lab/hardware.py`: Planning-level apparatus concepts and hardware comparison reports.
- `gravity_lab/systematics_budget.py`: Force-equivalent systematic error budgeting.
- `gravity_lab/campaign.py`: Campaign-level go/no-go ladder logic.
- `gravity_lab/campaign_runner.py`: Formal campaign execution and report helpers.
- `gravity_lab/literature.py`: Literature comparison anchors for responsible positioning.
- `gravity_lab/reporting.py`: Markdown report generation.

## Installation

Use Python 3.11 or newer.

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python main.py
```

The run creates output folders if needed, runs all experiments, saves CSV files to `outputs/data`, saves PNG graphs to `outputs/graphs`, writes a Markdown report to `outputs/reports`, and prints a summary table.

## Reproducibility And Submission Package

Submission-facing files are included at the project root:

- `LICENSE`: MIT license for open-source release.
- `CITATION.cff`: citation metadata for GitHub/Zenodo-style archiving.
- `REPRODUCIBILITY.md`: one-command reproduction and validation notes.
- `EXPERT_BRIEF.md`: short expert-facing summary and critique request.
- `SUBMISSION_CHECKLIST.md`: practical release, DOI, and preprint checklist.
- `pyproject.toml`: minimal package metadata.
- `tests/`: focused regression tests for physics, statistics, validation, and submission readiness.

Run the tests from the `GravityCouplingLab` directory:

```bash
python -m unittest discover tests
```

The citation and package metadata point to `https://github.com/Kmollo/GravityCouplingLab`.

## Output Files

CSV files:

- `outputs/data/advanced_experiment_summary.csv`
- `outputs/data/campaign_01_c_099_summary.csv`
- `outputs/data/campaign_01_c_099_trials.csv`
- `outputs/data/campaign_01_c_099_validation.csv`
- `outputs/data/campaign_02_c_0999_summary.csv`
- `outputs/data/campaign_02_c_0999_trials.csv`
- `outputs/data/campaign_02_c_0999_validation.csv`
- `outputs/data/campaign_03_c_09999_summary.csv`
- `outputs/data/campaign_03_c_09999_trials.csv`
- `outputs/data/campaign_03_c_09999_validation.csv`
- `outputs/data/campaign_04_c_099999_summary.csv`
- `outputs/data/campaign_04_c_099999_trials.csv`
- `outputs/data/campaign_04_c_099999_validation.csv`
- `outputs/data/campaign_05_c_0999999_summary.csv`
- `outputs/data/campaign_05_c_0999999_trials.csv`
- `outputs/data/campaign_05_c_0999999_validation.csv`
- `outputs/data/campaign_06_null_stress_summary.csv`
- `outputs/data/campaign_06_null_stress_trials.csv`
- `outputs/data/campaign_submission_summary.csv`
- `outputs/data/exp_31_sensitivity_boundary.csv`
- `outputs/data/exp_31_sensitivity_boundary_trials.csv`
- `outputs/data/exp_31_sensitivity_boundary_validation.csv`
- `outputs/data/exp_32_robustness_sweep.csv`
- `outputs/data/final_manuscript_headline_results.csv`
- `outputs/data/literature_comparison_anchors.csv`
- `outputs/data/exp_01_force_baseline.csv`
- `outputs/data/exp_02_coupling_detectability.csv`
- `outputs/data/exp_03_noise_threshold.csv`
- `outputs/data/exp_04_torsion_balance.csv`
- `outputs/data/exp_05_geometry_sweep.csv`
- `outputs/data/exp_06_power_analysis.csv`
- `outputs/data/exp_07_systematics_stress.csv`
- `outputs/data/exp_08_likelihood_estimation.csv`
- `outputs/data/exp_08_likelihood_summary.csv`
- `outputs/data/exp_09_sensor_benchmark.csv`
- `outputs/data/exp_10_tiny_c_requirements.csv`
- `outputs/data/exp_11_geometry_optimizer_all.csv`
- `outputs/data/exp_11_geometry_optimizer_top50.csv`
- `outputs/data/exp_12_systematic_masquerade.csv`
- `outputs/data/exp_13_blind_protocol_summary.csv`
- `outputs/data/exp_13_blind_protocol_trials.csv`
- `outputs/data/exp_14_modulation_protocol.csv`
- `outputs/data/exp_15_non_gaussian_noise.csv`
- `outputs/data/exp_16_multi_setup_inference.csv`
- `outputs/data/exp_17_control_channel_correction.csv`
- `outputs/data/exp_18_replication_meta_analysis.csv`
- `outputs/data/exp_19_result_engine_design_search.csv`
- `outputs/data/exp_19_result_engine_summary.csv`
- `outputs/data/exp_20_validation_summary.csv`
- `outputs/data/exp_20_validation_trials.csv`
- `outputs/data/exp_21_hardware_concepts.csv`
- `outputs/data/exp_21_hardware_design.csv`
- `outputs/data/exp_22_systematics_budget.csv`
- `outputs/data/exp_23_campaign_ladder.csv`
- `outputs/data/reference_sensitivity_assumptions.csv`
- `outputs/data/summary.csv`

Graphs:

- `outputs/graphs/force_vs_c.png`
- `outputs/graphs/detectability_vs_c.png`
- `outputs/graphs/noise_threshold_curve.png`
- `outputs/graphs/torsion_angle_shift_vs_c.png`
- `outputs/graphs/geometry_snr_heatmap.png`
- `outputs/graphs/power_curve.png`
- `outputs/graphs/systematics_sensitivity.png`
- `outputs/graphs/likelihood_coupling_grid.png`
- `outputs/graphs/sensor_benchmark_c_0999999.png`
- `outputs/graphs/tiny_c_required_noise.png`
- `outputs/graphs/geometry_optimizer_top50.png`
- `outputs/graphs/systematic_masquerade_false_detection.png`
- `outputs/graphs/blind_protocol_p_values.png`
- `outputs/graphs/modulation_protocol_drift_rejection.png`
- `outputs/graphs/non_gaussian_noise_robustness.png`
- `outputs/graphs/multi_setup_combined_uncertainty.png`
- `outputs/graphs/control_channel_correction.png`
- `outputs/graphs/replication_meta_analysis.png`
- `outputs/graphs/result_engine_required_time_by_sensor.png`
- `outputs/graphs/result_engine_required_noise_24h.png`
- `outputs/graphs/validation_suite_summary.png`
- `outputs/graphs/validation_p_values_by_recovered_c.png`
- `outputs/graphs/hardware_required_time.png`
- `outputs/graphs/hardware_power_at_limit.png`
- `outputs/graphs/systematics_allowed_force.png`
- `outputs/graphs/systematics_allowed_parameter_error.png`
- `outputs/graphs/campaign_ladder_readiness.png`
- `outputs/graphs/campaign_01_detection_rates.png`
- `outputs/graphs/campaign_01_p_values.png`
- `outputs/graphs/campaign_02_detection_rates.png`
- `outputs/graphs/campaign_02_p_values.png`
- `outputs/graphs/campaign_03_detection_rates.png`
- `outputs/graphs/campaign_03_p_values.png`
- `outputs/graphs/campaign_04_detection_rates.png`
- `outputs/graphs/campaign_04_p_values.png`
- `outputs/graphs/campaign_05_detection_rates.png`
- `outputs/graphs/campaign_05_p_values.png`
- `outputs/graphs/campaign_06_null_stress_false_positive_rate.png`
- `outputs/graphs/campaign_submission_detection_ladder.png`
- `outputs/graphs/sensitivity_boundary_detection_rate.png`
- `outputs/graphs/sensitivity_boundary_injection_recovery.png`
- `outputs/graphs/robustness_sweep_detection_rate.png`
- `outputs/graphs/robustness_sweep_false_positive_rate.png`

Reports:

- `outputs/reports/latest_run_report.md`
- `outputs/reports/exp_19_result_engine_report.md`
- `outputs/reports/exp_20_validation_report.md`
- `outputs/reports/exp_21_hardware_design_report.md`
- `outputs/reports/exp_22_systematics_budget_report.md`
- `outputs/reports/coupling_detection_ladder.md`
- `outputs/reports/campaign_01_c_099_go_no_go.md`
- `outputs/reports/campaign_02_c_0999_go_no_go.md`
- `outputs/reports/campaign_03_c_09999_go_no_go.md`
- `outputs/reports/campaign_04_c_099999_go_no_go.md`
- `outputs/reports/campaign_05_c_0999999_go_no_go.md`
- `outputs/reports/campaign_06_null_stress_report.md`
- `outputs/reports/GravityCouplingLab_Submission_Report.md`
- `outputs/reports/exp_31_sensitivity_boundary_report.md`
- `outputs/reports/exp_32_robustness_sweep_report.md`
- `outputs/reports/GravityCouplingLab_Final_Manuscript_Report.md`

## Interpretation Discipline

Detection in this framework means a simulated active condition differs from a simulated control condition under the selected model, noise, and statistical assumptions. It does not mean a physical anomaly has been observed. A real detection claim would require blinded protocols, independent laboratories, environmental controls, null tests, hardware characterization, and clear exclusion of electromagnetic, thermal, vibrational, and electrostatic artifacts.

## Reference Sensitivity Anchors

The advanced sensor benchmark uses reference numbers only as simulation anchors. They do not imply that those instruments can directly perform this exact gravity-coupling experiment.

- IBM Research lists a cryogenic ultrathin silicon cantilever force resolution of `5.6e-18 N/sqrt(Hz)` for the cited Applied Physics Letters work.
- McGuirk et al. report atom-interferometer differential acceleration sensitivity of `4e-9 g/sqrt(Hz)` and sub-`1e-9 g` inferred differential acceleration accuracy.
