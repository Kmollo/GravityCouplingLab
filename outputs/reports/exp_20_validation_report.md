# Experiment 20 Null + Injection Validation Suite

## Purpose

This suite checks whether the analysis rejects null cases rarely, recovers hidden injected coupling reductions, and refuses to treat systematic impostors as clean detections.

## Summary

```text
          case_type                    metric    value  pass_threshold  passed  n_trials  overall_passed
          injection            detection_rate 0.998000          0.9500    True       500            True
          injection    interval_coverage_rate 1.000000          0.9000    True       500            True
          injection median_recovery_abs_error 0.000095          0.0002    True       500            True
               null       false_positive_rate 0.008000          0.0100    True       250            True
systematic_impostor      clean_detection_rate 0.000000          0.0500    True       500            True
```

## Case Counts

```text
          case_type  count
          injection    500
               null    250
systematic_impostor    500
```

## Interpretation

Passing this validation suite does not prove any physical effect. It only means the current analysis pipeline behaves plausibly on simulated nulls, known injected signals, and simple impostor cases.