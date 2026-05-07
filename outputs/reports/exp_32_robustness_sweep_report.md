# Experiment 32 Robustness Sweep

## Purpose

Stress the campaign conclusions under degraded noise, fewer samples, outliers, and active-channel bias.

## Results

```text
 scenario_index                scenario  target_coupling  coupling_reduction  noise_multiplier  trial_multiplier  outlier_probability  systematic_fraction_of_signal  detection_rate  false_positive_rate  median_recovery_abs_error  passes_robustness_gate
              1                baseline           0.9900              0.0100               1.0               1.0                 0.00                            0.0        1.000000             0.000000                   0.000098                    True
              1                baseline           0.9990              0.0010               1.0               1.0                 0.00                            0.0        0.975000             0.000000                   0.000121                    True
              1                baseline           0.9991              0.0009               1.0               1.0                 0.00                            0.0        0.975000             0.008333                   0.000081                    True
              2                noise_2x           0.9900              0.0100               2.0               1.0                 0.00                            0.0        1.000000             0.016667                   0.000198                   False
              2                noise_2x           0.9990              0.0010               2.0               1.0                 0.00                            0.0        0.383333             0.000000                   0.000224                   False
              2                noise_2x           0.9991              0.0009               2.0               1.0                 0.00                            0.0        0.341667             0.000000                   0.000187                   False
              3                noise_5x           0.9900              0.0100               5.0               1.0                 0.00                            0.0        1.000000             0.016667                   0.000495                   False
              3                noise_5x           0.9990              0.0010               5.0               1.0                 0.00                            0.0        0.050000             0.008333                   0.000567                   False
              3                noise_5x           0.9991              0.0009               5.0               1.0                 0.00                            0.0        0.016667             0.000000                   0.000447                   False
              4             half_trials           0.9900              0.0100               1.0               0.5                 0.00                            0.0        1.000000             0.000000                   0.000142                    True
              4             half_trials           0.9990              0.0010               1.0               0.5                 0.00                            0.0        0.791667             0.016667                   0.000151                   False
              4             half_trials           0.9991              0.0009               1.0               0.5                 0.00                            0.0        0.650000             0.000000                   0.000149                   False
              5    one_percent_outliers           0.9900              0.0100               1.0               1.0                 0.01                            0.0        1.000000             0.000000                   0.000218                   False
              5    one_percent_outliers           0.9990              0.0010               1.0               1.0                 0.01                            0.0        0.366667             0.000000                   0.000216                   False
              5    one_percent_outliers           0.9991              0.0009               1.0               1.0                 0.01                            0.0        0.266667             0.016667                   0.000197                   False
              6 ten_percent_signal_bias           0.9900              0.0100               1.0               1.0                 0.00                            0.1        1.000000             0.016667                   0.000988                   False
              6 ten_percent_signal_bias           0.9990              0.0010               1.0               1.0                 0.00                            0.1        1.000000             0.000000                   0.000128                    True
              6 ten_percent_signal_bias           0.9991              0.0009               1.0               1.0                 0.00                            0.1        1.000000             0.008333                   0.000131                    True
              7         combined_stress           0.9900              0.0100               2.0               0.5                 0.01                            0.1        1.000000             0.000000                   0.000884                   False
              7         combined_stress           0.9990              0.0010               2.0               0.5                 0.01                            0.1        0.008333             0.008333                   0.000652                   False
              7         combined_stress           0.9991              0.0009               2.0               0.5                 0.01                            0.1        0.025000             0.000000                   0.000568                   False
```