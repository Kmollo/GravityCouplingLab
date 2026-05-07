# GravityCouplingLab Campaign Submission Summary

## Mission

Summarize the simulated coupling-detection campaign ladder with nulls, injections, systematic-impostor checks, hardware recommendations, and go/no-go status.

## Campaign Table

```text
          campaign_id  target_coupling  coupling_reduction  expected_difference_N  detection_rate  false_positive_rate  injection_detection_rate  injection_interval_coverage_rate  clean_impostor_rate  validation_passed     recommended_hardware hardware_family  hardware_required_time_s  hardware_power_at_limit  tightest_systematic_budget_N     final_status                                                                                                             interpretation  status_rank null_stress_final_status  null_stress_false_positive_rate
    campaign_01_c_099         0.990000            0.010000          -6.674300e-11        1.000000             0.006667                  1.000000                          0.996667                  0.0               True improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-12 GO_WITH_CONTROLS  Campaign target C=0.99 is statistically ready, but only with strict systematics controls, blinding, and monitor channels.            2                     PASS                           0.0025
   campaign_02_c_0999         0.999000            0.001000          -6.674300e-12        0.990000             0.006667                  0.973333                          0.996667                  0.0               True improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-13 GO_WITH_CONTROLS Campaign target C=0.999 is statistically ready, but only with strict systematics controls, blinding, and monitor channels.            2                     PASS                           0.0025
  campaign_03_c_09999         0.999900            0.000100          -6.674300e-13        0.020000             0.006667                  0.013333                          0.996667                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-12            NO_GO                                                     Campaign target C=0.9999 should not proceed under current assumptions.            0                     PASS                           0.0025
 campaign_04_c_099999         0.999990            0.000010          -6.674300e-14        0.006667             0.006667                  0.003333                          0.996667                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-14            NO_GO                                                    Campaign target C=0.99999 should not proceed under current assumptions.            0                     PASS                           0.0025
campaign_05_c_0999999         0.999999            0.000001          -6.674300e-15        0.006667             0.006667                  0.003333                          0.996667                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-14            NO_GO                                                   Campaign target C=0.999999 should not proceed under current assumptions.            0                     PASS                           0.0025
```

## Core Finding

The simulation pipeline supports strong and moderate coupling-reduction campaigns under strict controls. Smaller reductions move from near-term campaign status into upgraded-hardware and feasibility-study territory, with systematics becoming the dominant concern.

## Scientific Boundary

These are simulation results. They do not demonstrate anti-gravity or new physics. They define detectability thresholds and experimental-control requirements under explicit assumptions.