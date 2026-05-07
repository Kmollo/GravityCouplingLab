# Reproducibility Notes

GravityCouplingLab is intended to be rerun from source with explicit assumptions. The project does not report a physical discovery. It reports simulated detectability thresholds for a hypothetical coupling factor.

## Environment

- Python: 3.11 or newer
- Operating systems: Windows, macOS, or Linux
- Required packages: see `requirements.txt`

Install dependencies from the project root:

```bash
python -m pip install -r requirements.txt
```

## One-Command Reproduction

Run the full experiment suite:

```bash
python main.py
```

Expected behavior:

- Creates `outputs/data`
- Creates `outputs/graphs`
- Creates `outputs/reports`
- Runs all numbered experiments
- Writes CSV tables, PNG plots, and Markdown reports
- Prints a terminal summary table

## Validation Checks

Run the focused test suite:

```bash
python -m unittest discover tests
```

Run a syntax/import compilation check:

```bash
python -m compileall GravityCouplingLab
```

If running `compileall` from inside the project root, use:

```bash
python -m compileall .
```

## Main Submitted Artifacts

- `outputs/reports/GravityCouplingLab_Final_Manuscript_Report.md`
- `outputs/reports/GravityCouplingLab_Submission_Report.md`
- `outputs/data/final_manuscript_headline_results.csv`
- `outputs/data/campaign_submission_summary.csv`
- `outputs/data/literature_comparison_anchors.csv`
- `outputs/graphs/sensitivity_boundary_detection_rate.png`
- `outputs/graphs/campaign_submission_detection_ladder.png`

## Numerical Claim Boundary

The responsible numerical claim is limited to the simulation:

- Hypothetical reductions near the `1e-3` scale are detectable under the modeled campaign assumptions with controls.
- Hypothetical reductions near `1e-4` and smaller are not supported by the current campaign gates.
- The result is not evidence that real-world gravitational coupling has changed.

## Randomness

The experiments use fixed random seeds where campaign reproducibility matters. Small numerical differences can still occur across dependency versions or platforms because floating-point and random-number behavior may differ.

## Scientific Limits

Real physical experiments would require thermal control, vibration isolation, magnetic shielding, electrostatic shielding, calibration checks, blinded protocols, null tests, independent replication, and detailed artifact rejection. GravityCouplingLab is a planning and simulation framework only.
