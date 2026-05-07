# Experiment 19 Result Engine

## Decision Standard

- Target power: 0.95
- False-positive ceiling: 0.01
- Maximum integration time per condition: 86400 s
- Dense-source clearance assumption: 0.005 m

## Requirement Summary

```text
 target_coupling  coupling_reduction       default_decision     decision  default_expected_difference_N  default_required_integration_time_s  default_power_at_24h  required_noise_for_default_1h_N_per_sqrtHz  required_noise_for_default_24h_N_per_sqrtHz                     best_sensor                                       best_sensor_source  best_noise_density_N_per_sqrtHz  best_m1_kg  best_r_m  best_expected_difference_N  best_required_integration_time_s  best_power_at_24h  best_snr_at_24h  false_positive_target  power_target  max_integration_time_s                                                                                                                     recommendation
        0.999999            0.000001  default_not_practical criteria_met                  -6.674300e-15                           7998047969              0.010007                                6.709022e-14                                 3.286736e-13      precision_force_probe_goal                                           Model scenario                     1.000000e-14         1.0  0.031623               -6.674300e-14                                 2                1.0     1.387227e+03                   0.01          0.95                   86400      Default bench is insufficient; searched design reaches criteria using precision_force_probe_goal with m1=1 kg and r=0.0316 m.
        0.999990            0.000010  default_not_practical criteria_met                  -6.674300e-14                             79980480              0.010721                                6.709022e-13                                 3.286736e-12 cryogenic_attonewton_cantilever Stowe et al., Applied Physics Letters, IBM Research page                     5.600000e-18         1.0  0.031623               -6.674300e-13                                 2                1.0     2.477191e+07                   0.01          0.95                   86400 Default bench is insufficient; searched design reaches criteria using cryogenic_attonewton_cantilever with m1=1 kg and r=0.0316 m.
        0.999900            0.000100  default_not_practical criteria_met                  -6.674300e-13                               799805              0.117335                                6.709022e-12                                 3.286736e-11 cryogenic_attonewton_cantilever Stowe et al., Applied Physics Letters, IBM Research page                     5.600000e-18         1.0  0.031623               -6.674300e-12                                 2                1.0     2.477191e+08                   0.01          0.95                   86400 Default bench is insufficient; searched design reaches criteria using cryogenic_attonewton_cantilever with m1=1 kg and r=0.0316 m.
        0.999000            0.001000 default_meets_criteria criteria_met                  -6.674300e-12                                 7999              1.000000                                6.709022e-11                                 3.286736e-10      precision_force_probe_goal                                           Model scenario                     1.000000e-14         1.0  0.031623               -6.674300e-11                                 2                1.0     1.387227e+06                   0.01          0.95                   86400                                Default bench simulation meets the configured result criteria; focus on null tests and systematics.
        0.990000            0.010000 default_meets_criteria criteria_met                  -6.674300e-11                                   80              1.000000                                6.709022e-10                                 3.286736e-09      precision_force_probe_goal                                           Model scenario                     1.000000e-14         1.0  0.031623               -6.674300e-10                                 2                1.0     1.387227e+07                   0.01          0.95                   86400                                Default bench simulation meets the configured result criteria; focus on null tests and systematics.
```

## Interpretation

`default_decision` describes the original 1 kg, 0.1 m, 1e-10 N/sqrt(Hz)-equivalent bench assumption. `decision` describes the best searched upgraded design under the listed sensor and geometry assumptions.

A positive searched-design decision is a planning result, not a claim of new physics. Hardware characterization, null tests, blinding, environmental monitoring, and independent replication remain mandatory.