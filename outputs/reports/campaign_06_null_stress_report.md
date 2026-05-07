# Experiment 20 Null + Injection Validation Suite

## Purpose

This suite checks whether the analysis rejects null cases rarely, recovers hidden injected coupling reductions, and refuses to treat systematic impostors as clean detections.

## Summary

```text
            campaign_id  target_coupling  repeats  false_positive_rate  interval_coverage_rate  pass_false_positive_gate  pass_coverage_gate final_status    noise_std  trials_per_condition
campaign_06_null_stress              1.0     2000               0.0025                   0.997                      True                True         PASS 1.000000e-10                 10000
```

## Case Counts

```text
  case_type  count
null_stress   2000
```

## Interpretation

Passing this validation suite does not prove any physical effect. It only means the current analysis pipeline behaves plausibly on simulated nulls, known injected signals, and simple impostor cases.