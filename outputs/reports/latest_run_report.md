# GravityCouplingLab Run Report

Generated: 2026-05-07T00:04:05.769025+00:00

## Scope

This report summarizes simulated detectability of a hypothetical gravity-coupling reduction factor. It is not evidence for anti-gravity or new physics.

## Main Summary

```text
 coupling  expected_force  expected_difference      snr  p_value  detectable  detection_probability  false_positive_probability  max_noise_for_80pct_detection  required_trials_for_80pct_power  expected_angle_shift_rad  torsion_p_value  torsion_detectable  likelihood_best_coupling  likelihood_credible_low_95  likelihood_credible_high_95
 1.000000    6.674300e-09         0.000000e+00 0.000000 0.144636       False                   0.01                        0.06                            NaN                              NaN              0.000000e+00         0.334148               False                      0.99                      0.9895                      0.99025
 0.999999    6.674293e-09        -6.674300e-15 0.000067 0.560439       False                   0.09                        0.06                            NaN                     3523921483.0             -1.668575e-07         0.797362               False                      0.99                      0.9895                      0.99025
 0.999900    6.673633e-09        -6.674300e-13 0.006674 0.299558       False                   0.05                        0.06                   1.000000e-11                         352393.0             -1.668575e-05         0.383190               False                      0.99                      0.9895                      0.99025
 0.990000    6.607557e-09        -6.674300e-11 0.667430 0.000000        True                   1.00                        0.06                   1.000000e-09                             36.0             -1.668575e-03         0.000000                True                      0.99                      0.9895                      0.99025
 0.900000    6.006870e-09        -6.674300e-10 6.674300 0.000000        True                   1.00                        0.06                   1.000000e-08                              2.0             -1.668575e-02         0.000000                True                      0.99                      0.9895                      0.99025
```

## Geometry Sweep

```text
 m1_kg  m2_kg  r_m  coupling  expected_force  expected_difference        snr
   0.1    1.0 0.03      0.99    7.341730e-09        -7.415889e-11   0.741589
   0.3    1.0 0.03      0.99    2.202519e-08        -2.224767e-10   2.224767
   1.0    1.0 0.03      0.99    7.341730e-08        -7.415889e-10   7.415889
   3.0    1.0 0.03      0.99    2.202519e-07        -2.224767e-09  22.247667
  10.0    1.0 0.03      0.99    7.341730e-07        -7.415889e-09  74.158889
  30.0    1.0 0.03      0.99    2.202519e-06        -2.224767e-08 222.476667
 100.0    1.0 0.03      0.99    7.341730e-06        -7.415889e-08 741.588889
   0.1    1.0 0.05      0.99    2.643023e-09        -2.669720e-11   0.266972
   0.3    1.0 0.05      0.99    7.929068e-09        -8.009160e-11   0.800916
   1.0    1.0 0.05      0.99    2.643023e-08        -2.669720e-10   2.669720
   3.0    1.0 0.05      0.99    7.929068e-08        -8.009160e-10   8.009160
  10.0    1.0 0.05      0.99    2.643023e-07        -2.669720e-09  26.697200
  30.0    1.0 0.05      0.99    7.929068e-07        -8.009160e-09  80.091600
 100.0    1.0 0.05      0.99    2.643023e-06        -2.669720e-08 266.972000
   0.1    1.0 0.10      0.99    6.607557e-10        -6.674300e-12   0.066743
   0.3    1.0 0.10      0.99    1.982267e-09        -2.002290e-11   0.200229
   1.0    1.0 0.10      0.99    6.607557e-09        -6.674300e-11   0.667430
   3.0    1.0 0.10      0.99    1.982267e-08        -2.002290e-10   2.002290
  10.0    1.0 0.10      0.99    6.607557e-08        -6.674300e-10   6.674300
  30.0    1.0 0.10      0.99    1.982267e-07        -2.002290e-09  20.022900
```

## Power Analysis

```text
 coupling  trials_per_condition  expected_difference    power  required_trials_for_80pct_power
 1.000000                   100         0.000000e+00 0.050000                              NaN
 1.000000                   300         0.000000e+00 0.050000                              NaN
 1.000000                  1000         0.000000e+00 0.050000                              NaN
 1.000000                  3000         0.000000e+00 0.050000                              NaN
 1.000000                 10000         0.000000e+00 0.050000                              NaN
 1.000000                 30000         0.000000e+00 0.050000                              NaN
 1.000000                100000         0.000000e+00 0.050000                              NaN
 1.000000                300000         0.000000e+00 0.050000                              NaN
 0.999999                   100        -6.674300e-15 0.050000                     3523921483.0
 0.999999                   300        -6.674300e-15 0.050000                     3523921483.0
 0.999999                  1000        -6.674300e-15 0.050000                     3523921483.0
 0.999999                  3000        -6.674300e-15 0.050001                     3523921483.0
 0.999999                 10000        -6.674300e-15 0.050003                     3523921483.0
 0.999999                 30000        -6.674300e-15 0.050008                     3523921483.0
 0.999999                100000        -6.674300e-15 0.050026                     3523921483.0
 0.999999                300000        -6.674300e-15 0.050077                     3523921483.0
 0.999900                   100        -6.674300e-13 0.050255                         352393.0
 0.999900                   300        -6.674300e-13 0.050766                         352393.0
 0.999900                  1000        -6.674300e-13 0.052555                         352393.0
 0.999900                  3000        -6.674300e-13 0.057689                         352393.0
```

## Systematics Stress Test

```text
 coupling  disturbance_scale  detection_probability  repeats
 1.000000                0.0                  0.100       40
 1.000000                0.1                  0.025       40
 1.000000                0.3                  0.050       40
 1.000000                1.0                  0.100       40
 1.000000                3.0                  0.200       40
 1.000000               10.0                  0.350       40
 0.999999                0.0                  0.025       40
 0.999999                0.1                  0.050       40
 0.999999                0.3                  0.025       40
 0.999999                1.0                  0.100       40
 0.999999                3.0                  0.150       40
 0.999999               10.0                  0.225       40
 0.999900                0.0                  0.150       40
 0.999900                0.1                  0.050       40
 0.999900                0.3                  0.100       40
 0.999900                1.0                  0.175       40
 0.999900                3.0                  0.250       40
 0.999900               10.0                  0.275       40
 0.990000                0.0                  1.000       40
 0.990000                0.1                  1.000       40
```

## Likelihood Estimation

```text
 coupling  posterior_weight  true_coupling  best_coupling  credible_low_95  credible_high_95
  0.99000      4.710815e-01           0.99           0.99           0.9895           0.99025
  0.98975      4.705222e-01           0.99           0.99           0.9895           0.99025
  0.99025      2.913897e-02           0.99           0.99           0.9895           0.99025
  0.98950      2.903531e-02           0.99           0.99           0.9895           0.99025
  0.99050      1.113563e-04           0.99           0.99           0.9895           0.99025
  0.98925      1.106968e-04           0.99           0.99           0.9895           0.99025
  0.99075      2.629162e-08           0.99           0.99           0.9895           0.99025
  0.98900      2.607389e-08           0.99           0.99           0.9895           0.99025
  0.99100      3.835150e-13           0.99           0.99           0.9895           0.99025
  0.98875      3.794364e-13           0.99           0.99           0.9895           0.99025
  0.99125      3.456285e-19           0.99           0.99           0.9895           0.99025
  0.98850      3.411414e-19           0.99           0.99           0.9895           0.99025
  0.99150      1.924416e-26           0.99           0.99           0.9895           0.99025
  0.98825      1.894925e-26           0.99           0.99           0.9895           0.99025
  0.99175      6.619891e-35           0.99           0.99           0.9895           0.99025
  0.98800      6.502973e-35           0.99           0.99           0.9895           0.99025
  0.99200      1.406905e-44           0.99           0.99           0.9895           0.99025
  0.98775      1.378777e-44           0.99           0.99           0.9895           0.99025
  0.99225      1.847316e-55           0.99           0.99           0.9895           0.99025
  0.98750      1.806087e-55           0.99           0.99           0.9895           0.99025
```

## Advanced Experiment Summary

```text
                   experiment                                       headline_metric        value                                 detail
          09 sensor benchmark                 best C=0.999999 detection probability 1.000000e+00 cryogenic_attonewton_cantilever at 3 s
       10 tiny-C requirements            least demanding noise for C=0.999999 SNR=5 1.334860e-09                m1=10000.0 kg, r=0.01 m
        11 geometry optimizer                      best feasible SNR for C=0.999999 5.005019e-02                   m1=7.5e+04 kg, r=1 m
     12 systematic masquerade smallest spurious fraction with >=80% false detection 6.309573e-04          active-only systematic offset
            13 blind protocol                           C=0.99 blind detection rate 1.000000e+00        label-shuffled simulated trials
       14 modulation protocol    alternating detection probability at maximum drift 1.000000e-01                       drift_scale=10.0
        15 non-Gaussian noise                    C=0.99 detection under 1% outliers 1.000000e+00                    heavy outlier model
     16 multi-setup inference                            combined SE for C=0.999999 2.653275e-13       inverse-variance combined setups
17 control-channel correction              error reduction at maximum monitor shift 7.837514e+01   raw error divided by corrected error
 18 replication meta-analysis                 C=0.9999 detection with zero lab bias 1.000000e+00        five simulated independent labs
```

## Experiment 9 Sensor Benchmark

```text
             sensor  coupling  integration_time_s  noise_density_N_per_sqrtHz  expected_difference_N  detection_probability                                source url
default_force_probe  0.999999                   1                1.000000e-10          -6.674300e-15               0.050000 GravityCouplingLab default assumption    
default_force_probe  0.999999                   3                1.000000e-10          -6.674300e-15               0.050000 GravityCouplingLab default assumption    
default_force_probe  0.999999                  10                1.000000e-10          -6.674300e-15               0.050000 GravityCouplingLab default assumption    
default_force_probe  0.999999                  30                1.000000e-10          -6.674300e-15               0.050000 GravityCouplingLab default assumption    
default_force_probe  0.999999                 100                1.000000e-10          -6.674300e-15               0.050000 GravityCouplingLab default assumption    
default_force_probe  0.999999                 300                1.000000e-10          -6.674300e-15               0.050000 GravityCouplingLab default assumption    
default_force_probe  0.999999                1000                1.000000e-10          -6.674300e-15               0.050000 GravityCouplingLab default assumption    
default_force_probe  0.999999                3000                1.000000e-10          -6.674300e-15               0.050001 GravityCouplingLab default assumption    
default_force_probe  0.999999               10000                1.000000e-10          -6.674300e-15               0.050003 GravityCouplingLab default assumption    
default_force_probe  0.999900                   1                1.000000e-10          -6.674300e-13               0.050005 GravityCouplingLab default assumption    
default_force_probe  0.999900                   3                1.000000e-10          -6.674300e-13               0.050008 GravityCouplingLab default assumption    
default_force_probe  0.999900                  10                1.000000e-10          -6.674300e-13               0.050026 GravityCouplingLab default assumption    
default_force_probe  0.999900                  30                1.000000e-10          -6.674300e-13               0.050077 GravityCouplingLab default assumption    
default_force_probe  0.999900                 100                1.000000e-10          -6.674300e-13               0.050255 GravityCouplingLab default assumption    
default_force_probe  0.999900                 300                1.000000e-10          -6.674300e-13               0.050766 GravityCouplingLab default assumption    
default_force_probe  0.999900                1000                1.000000e-10          -6.674300e-13               0.052555 GravityCouplingLab default assumption    
default_force_probe  0.999900                3000                1.000000e-10          -6.674300e-13               0.057689 GravityCouplingLab default assumption    
default_force_probe  0.999900               10000                1.000000e-10          -6.674300e-13               0.075883 GravityCouplingLab default assumption    
default_force_probe  0.990000                   1                1.000000e-10          -6.674300e-11               0.102388 GravityCouplingLab default assumption    
default_force_probe  0.990000                   3                1.000000e-10          -6.674300e-11               0.129356 GravityCouplingLab default assumption    
```

## Experiment 10 Tiny-C Requirements

```text
 coupling  m1_kg  m2_kg  r_m  expected_difference_N  required_noise_for_snr5_N  required_trials_at_default_noise
 0.999999      1    1.0 0.01          -6.674300e-13               1.334860e-13                            352393
 0.999999      1    1.0 0.03          -7.415889e-14               1.483178e-14                          28543765
 0.999999      1    1.0 0.10          -6.674300e-15               1.334860e-15                        3523921483
 0.999999      1    1.0 0.30          -7.415889e-16               1.483178e-16                      285437640019
 0.999999      1    1.0 1.00          -6.674300e-17               1.334860e-17                    35239214816544
 0.999999     10    1.0 0.01          -6.674300e-12               1.334860e-12                              3524
 0.999999     10    1.0 0.03          -7.415889e-13               1.483178e-13                            285438
 0.999999     10    1.0 0.10          -6.674300e-14               1.334860e-14                          35239215
 0.999999     10    1.0 0.30          -7.415889e-15               1.483178e-15                        2854376401
 0.999999     10    1.0 1.00          -6.674300e-16               1.334860e-16                      352392148248
 0.999999    100    1.0 0.01          -6.674300e-11               1.334860e-11                                36
 0.999999    100    1.0 0.03          -7.415889e-12               1.483178e-12                              2855
 0.999999    100    1.0 0.10          -6.674300e-13               1.334860e-13                            352393
 0.999999    100    1.0 0.30          -7.415889e-14               1.483178e-14                          28543765
 0.999999    100    1.0 1.00          -6.674300e-15               1.334860e-15                        3523921483
 0.999999   1000    1.0 0.01          -6.674300e-10               1.334860e-10                                 2
 0.999999   1000    1.0 0.03          -7.415889e-11               1.483178e-11                                29
 0.999999   1000    1.0 0.10          -6.674300e-12               1.334860e-12                              3524
 0.999999   1000    1.0 0.30          -7.415889e-13               1.483178e-13                            285438
 0.999999   1000    1.0 1.00          -6.674300e-14               1.334860e-14                          35239215
```

## Experiment 11 Geometry Optimizer

```text
       m1_kg      r_m  source_radius_m  minimum_clear_distance_m  feasible_simple_geometry  expected_difference_N      snr  rank
74989.420933 1.000000         0.975255                  0.980255                      True          -5.005019e-12 0.050050     1
56234.132519 0.891251         0.886036                  0.891036                      True          -4.725043e-12 0.047250     2
56234.132519 1.000000         0.886036                  0.891036                      True          -3.753235e-12 0.037532     3
42169.650343 0.891251         0.804979                  0.809979                      True          -3.543282e-12 0.035433     4
31622.776602 0.794328         0.731338                  0.736338                      True          -3.345074e-12 0.033451     5
23713.737057 0.707946         0.664433                  0.669433                      True          -3.157953e-12 0.031580     6
17782.794100 0.630957         0.603649                  0.608649                      True          -2.981300e-12 0.029813     7
42169.650343 1.000000         0.804979                  0.809979                      True          -2.814529e-12 0.028145     8
13335.214322 0.562341         0.548426                  0.553426                      True          -2.814529e-12 0.028145     9
31622.776602 0.891251         0.731338                  0.736338                      True          -2.657087e-12 0.026571    10
23713.737057 0.794328         0.664433                  0.669433                      True          -2.508452e-12 0.025085    11
17782.794100 0.707946         0.603649                  0.608649                      True          -2.368131e-12 0.023681    12
13335.214322 0.630957         0.548426                  0.553426                      True          -2.235660e-12 0.022357    13
31622.776602 1.000000         0.731338                  0.736338                      True          -2.110599e-12 0.021106    14
10000.000000 0.562341         0.498255                  0.503255                      True          -2.110599e-12 0.021106    15
 7498.942093 0.501187         0.452673                  0.457673                      True          -1.992534e-12 0.019925    16
23713.737057 0.891251         0.664433                  0.669433                      True          -1.992534e-12 0.019925    17
17782.794100 0.794328         0.603649                  0.608649                      True          -1.881073e-12 0.018811    18
 5623.413252 0.446684         0.411261                  0.416261                      True          -1.881073e-12 0.018811    19
13335.214322 0.707946         0.548426                  0.553426                      True          -1.775848e-12 0.017758    20
```

## Experiment 12 Systematic Masquerade

```text
 spurious_fraction_of_normal_force  spurious_difference_N  apparent_coupling  false_detection_probability
                      1.000000e-08          -6.674300e-17           1.000000                     0.050000
                      1.584893e-08          -1.057805e-16           1.000000                     0.050000
                      2.511886e-08          -1.676508e-16           1.000000                     0.050000
                      3.981072e-08          -2.657087e-16           1.000000                     0.050000
                      6.309573e-08          -4.211199e-16           1.000000                     0.050000
                      1.000000e-07          -6.674300e-16           1.000000                     0.050000
                      1.584893e-07          -1.057805e-15           1.000000                     0.050000
                      2.511886e-07          -1.676508e-15           1.000000                     0.050000
                      3.981072e-07          -2.657087e-15           1.000000                     0.050000
                      6.309573e-07          -4.211199e-15           0.999999                     0.050001
                      1.000000e-06          -6.674300e-15           0.999999                     0.050003
                      1.584893e-06          -1.057805e-14           0.999998                     0.050006
                      2.511886e-06          -1.676508e-14           0.999997                     0.050016
                      3.981072e-06          -2.657087e-14           0.999996                     0.050040
                      6.309573e-06          -4.211199e-14           0.999994                     0.050102
                      1.000000e-05          -6.674300e-14           0.999990                     0.050255
                      1.584893e-05          -1.057805e-13           0.999984                     0.050641
                      2.511886e-05          -1.676508e-13           0.999975                     0.051611
                      3.981072e-05          -2.657087e-13           0.999960                     0.054054
                      6.309573e-05          -4.211199e-13           0.999937                     0.060219
```

## Experiment 13 Blind Protocol

```text
 coupling  blind_detection_rate  mean_p_value  repeats
   0.9900                 1.000      0.000000      200
   0.9999                 0.055      0.468131      200
   1.0000                 0.010      0.524665      200
```

## Experiment 14 Modulation Protocol

```text
   protocol  coupling  drift_scale  drift_amplitude_N  detection_probability  median_p_value
    blocked    0.9999          0.0       0.000000e+00                   0.07    4.463050e-01
alternating    0.9999          0.0       0.000000e+00                   0.04    3.761388e-01
    blocked    0.9999          0.1       1.000000e-11                   0.81    4.245798e-03
alternating    0.9999          0.1       1.000000e-11                   0.09    4.742456e-01
    blocked    0.9999          0.3       3.000000e-11                   1.00    3.206656e-24
alternating    0.9999          0.3       3.000000e-11                   0.08    4.833341e-01
    blocked    0.9999          1.0       1.000000e-10                   1.00   1.486285e-267
alternating    0.9999          1.0       1.000000e-10                   0.06    4.430327e-01
    blocked    0.9999          3.0       3.000000e-10                   1.00    0.000000e+00
alternating    0.9999          3.0       3.000000e-10                   0.05    4.486518e-01
    blocked    0.9999         10.0       1.000000e-09                   1.00    0.000000e+00
alternating    0.9999         10.0       1.000000e-09                   0.10    4.499146e-01
```

## Experiment 15 Non-Gaussian Noise

```text
         noise_model  coupling  detection_probability  median_p_value  repeats
            gaussian    1.0000                 0.0375    5.120331e-01       80
            gaussian    0.9999                 0.0625    4.444343e-01       80
            gaussian    0.9900                 1.0000    0.000000e+00       80
       student_t_df3    1.0000                 0.0500    4.703419e-01       80
       student_t_df3    0.9999                 0.1000    4.345748e-01       80
       student_t_df3    0.9900                 1.0000    0.000000e+00       80
one_percent_outliers    1.0000                 0.0625    4.423493e-01       80
one_percent_outliers    0.9999                 0.0625    5.335619e-01       80
one_percent_outliers    0.9900                 1.0000    1.528080e-97       80
```

## Experiment 16 Multi-Setup Inference

```text
 true_coupling                 setup    c_hat  c_standard_error  normal_force_N  noise_std_N   trials  combined_c_hat  combined_standard_error
      0.999999         default_bench 0.999829      1.498284e-04    6.674300e-09 1.000000e-10  10000.0             NaN                      NaN
      0.999999           heavy_close 0.999999      7.785314e-10    7.415889e-05 1.000000e-11  30000.0             NaN                      NaN
      0.999999             large_far 0.999999      4.264192e-10    7.415889e-06 1.000000e-12 100000.0             NaN                      NaN
      0.999999 attonewton_microforce 0.999999      2.653275e-13    6.674300e-07 5.600000e-18   1000.0             NaN                      NaN
      0.999999              combined 0.999999      2.653275e-13             NaN          NaN      NaN        0.999999             2.653275e-13
      0.999900         default_bench 0.999637      1.498284e-04    6.674300e-09 1.000000e-10  10000.0             NaN                      NaN
      0.999900           heavy_close 0.999900      7.785314e-10    7.415889e-05 1.000000e-11  30000.0             NaN                      NaN
      0.999900             large_far 0.999900      4.264192e-10    7.415889e-06 1.000000e-12 100000.0             NaN                      NaN
      0.999900 attonewton_microforce 0.999900      2.653275e-13    6.674300e-07 5.600000e-18   1000.0             NaN                      NaN
      0.999900              combined 0.999900      2.653275e-13             NaN          NaN      NaN        0.999900             2.653275e-13
      0.990000         default_bench 0.989986      1.498284e-04    6.674300e-09 1.000000e-10  10000.0             NaN                      NaN
      0.990000           heavy_close 0.990000      7.785314e-10    7.415889e-05 1.000000e-11  30000.0             NaN                      NaN
      0.990000             large_far 0.990000      4.264192e-10    7.415889e-06 1.000000e-12 100000.0             NaN                      NaN
      0.990000 attonewton_microforce 0.990000      2.653275e-13    6.674300e-07 5.600000e-18   1000.0             NaN                      NaN
      0.990000              combined 0.990000      2.653275e-13             NaN          NaN      NaN        0.990000             2.653275e-13
```

## Experiment 17 Control-Channel Correction

```text
                   method  monitor_shift  mean_absolute_delta_error_N  true_delta_N
           raw_difference            0.0                 1.213302e-12 -6.674300e-13
control_channel_corrected            0.0                 1.038358e-12 -6.674300e-13
           raw_difference            0.2                 1.007615e-11 -6.674300e-13
control_channel_corrected            0.2                 1.004944e-12 -6.674300e-13
           raw_difference            0.5                 2.522405e-11 -6.674300e-13
control_channel_corrected            0.5                 1.245820e-12 -6.674300e-13
           raw_difference            1.0                 4.989315e-11 -6.674300e-13
control_channel_corrected            1.0                 1.276160e-12 -6.674300e-13
           raw_difference            2.0                 1.001302e-10 -6.674300e-13
control_channel_corrected            2.0                 1.581834e-12 -6.674300e-13
           raw_difference            5.0                 2.497961e-10 -6.674300e-13
control_channel_corrected            5.0                 3.187186e-12 -6.674300e-13
```

## Experiment 18 Replication Meta-Analysis

```text
 true_coupling  lab_bias_std_N  replication_detection_probability  mean_combined_c_hat  mean_combined_standard_error  repeats
        1.0000    0.000000e+00                           0.023333             1.000000                  4.604578e-07      300
        1.0000    1.000000e-13                           0.476667             1.000000                  4.604578e-07      300
        1.0000    1.000000e-12                           0.460000             1.000004                  4.604578e-07      300
        0.9999    0.000000e+00                           1.000000             0.999900                  4.604578e-07      300
        0.9999    1.000000e-13                           1.000000             0.999898                  4.604578e-07      300
        0.9999    1.000000e-12                           0.743333             0.999913                  4.604578e-07      300
        0.9900    0.000000e+00                           1.000000             0.990000                  4.604578e-07      300
        0.9900    1.000000e-13                           1.000000             0.989999                  4.604578e-07      300
        0.9900    1.000000e-12                           1.000000             0.990006                  4.604578e-07      300
```

## Experiment 19 Result Engine

```text
 target_coupling  coupling_reduction       default_decision     decision  default_expected_difference_N  default_required_integration_time_s  default_power_at_24h  required_noise_for_default_1h_N_per_sqrtHz  required_noise_for_default_24h_N_per_sqrtHz                     best_sensor                                       best_sensor_source  best_noise_density_N_per_sqrtHz  best_m1_kg  best_r_m  best_expected_difference_N  best_required_integration_time_s  best_power_at_24h  best_snr_at_24h  false_positive_target  power_target  max_integration_time_s                                                                                                                     recommendation
        0.999999            0.000001  default_not_practical criteria_met                  -6.674300e-15                           7998047969              0.010007                                6.709022e-14                                 3.286736e-13      precision_force_probe_goal                                           Model scenario                     1.000000e-14         1.0  0.031623               -6.674300e-14                                 2                1.0     1.387227e+03                   0.01          0.95                   86400      Default bench is insufficient; searched design reaches criteria using precision_force_probe_goal with m1=1 kg and r=0.0316 m.
        0.999990            0.000010  default_not_practical criteria_met                  -6.674300e-14                             79980480              0.010721                                6.709022e-13                                 3.286736e-12 cryogenic_attonewton_cantilever Stowe et al., Applied Physics Letters, IBM Research page                     5.600000e-18         1.0  0.031623               -6.674300e-13                                 2                1.0     2.477191e+07                   0.01          0.95                   86400 Default bench is insufficient; searched design reaches criteria using cryogenic_attonewton_cantilever with m1=1 kg and r=0.0316 m.
        0.999900            0.000100  default_not_practical criteria_met                  -6.674300e-13                               799805              0.117335                                6.709022e-12                                 3.286736e-11 cryogenic_attonewton_cantilever Stowe et al., Applied Physics Letters, IBM Research page                     5.600000e-18         1.0  0.031623               -6.674300e-12                                 2                1.0     2.477191e+08                   0.01          0.95                   86400 Default bench is insufficient; searched design reaches criteria using cryogenic_attonewton_cantilever with m1=1 kg and r=0.0316 m.
        0.999000            0.001000 default_meets_criteria criteria_met                  -6.674300e-12                                 7999              1.000000                                6.709022e-11                                 3.286736e-10      precision_force_probe_goal                                           Model scenario                     1.000000e-14         1.0  0.031623               -6.674300e-11                                 2                1.0     1.387227e+06                   0.01          0.95                   86400                                Default bench simulation meets the configured result criteria; focus on null tests and systematics.
        0.990000            0.010000 default_meets_criteria criteria_met                  -6.674300e-11                                   80              1.000000                                6.709022e-10                                 3.286736e-09      precision_force_probe_goal                                           Model scenario                     1.000000e-14         1.0  0.031623               -6.674300e-10                                 2                1.0     1.387227e+07                   0.01          0.95                   86400                                Default bench simulation meets the configured result criteria; focus on null tests and systematics.
```

## Experiment 20 Validation Suite

```text
          case_type                    metric    value  pass_threshold  passed  n_trials  overall_passed
          injection            detection_rate 0.998000          0.9500    True       500            True
          injection    interval_coverage_rate 1.000000          0.9000    True       500            True
          injection median_recovery_abs_error 0.000095          0.0002    True       500            True
               null       false_positive_rate 0.008000          0.0100    True       250            True
systematic_impostor      clean_detection_rate 0.000000          0.0500    True       500            True
```

## Experiment 21 Hardware Design

```text
                        concept               family  target_coupling  coupling_reduction   m1_kg  m2_kg  r_m  normal_force_N  expected_difference_N  noise_density_N_per_sqrtHz  integration_limit_s  required_integration_time_s  power_at_limit  snr_at_limit  meets_target                     maturity                                                                                                    notes
   default_tabletop_force_probe       tabletop_force         0.999999            0.000001     1.0    1.0 0.10    6.674300e-09          -6.674300e-15                1.000000e-10                86400                   7998047969        0.010007  1.387227e-02         False           simulation_default                                             Baseline model used by early GravityCouplingLab experiments.
   default_tabletop_force_probe       tabletop_force         0.999900            0.000100     1.0    1.0 0.10    6.674300e-09          -6.674300e-13                1.000000e-10                86400                       799805        0.117335  1.387227e+00         False           simulation_default                                             Baseline model used by early GravityCouplingLab experiments.
   default_tabletop_force_probe       tabletop_force         0.999000            0.001000     1.0    1.0 0.10    6.674300e-09          -6.674300e-12                1.000000e-10                86400                         7999        1.000000  1.387227e+01          True           simulation_default                                             Baseline model used by early GravityCouplingLab experiments.
   default_tabletop_force_probe       tabletop_force         0.990000            0.010000     1.0    1.0 0.10    6.674300e-09          -6.674300e-11                1.000000e-10                86400                           80        1.000000  1.387227e+02          True           simulation_default                                             Baseline model used by early GravityCouplingLab experiments.
       improved_torsion_balance      torsion_balance         0.999999            0.000001   100.0    1.0 0.10    6.674300e-07          -6.674300e-13                1.000000e-13               604800                            2        1.000000  3.670258e+03          True                   conceptual                                                 Larger source mass and quieter force-equivalent readout.
       improved_torsion_balance      torsion_balance         0.999900            0.000100   100.0    1.0 0.10    6.674300e-07          -6.674300e-11                1.000000e-13               604800                            2        1.000000  3.670258e+05          True                   conceptual                                                 Larger source mass and quieter force-equivalent readout.
       improved_torsion_balance      torsion_balance         0.999000            0.001000   100.0    1.0 0.10    6.674300e-07          -6.674300e-10                1.000000e-13               604800                            2        1.000000  3.670258e+06          True                   conceptual                                                 Larger source mass and quieter force-equivalent readout.
       improved_torsion_balance      torsion_balance         0.990000            0.010000   100.0    1.0 0.10    6.674300e-07          -6.674300e-09                1.000000e-13               604800                            2        1.000000  3.670258e+07          True                   conceptual                                                 Larger source mass and quieter force-equivalent readout.
         close_range_microforce           microforce         0.999999            0.000001     1.0    1.0 0.03    7.415889e-08          -7.415889e-14                1.000000e-14                86400                            2        1.000000  1.541364e+03          True        aspirational_tabletop                              Short-distance force sensor goal case; surface-force rejection is critical.
         close_range_microforce           microforce         0.999900            0.000100     1.0    1.0 0.03    7.415889e-08          -7.415889e-12                1.000000e-14                86400                            2        1.000000  1.541364e+05          True        aspirational_tabletop                              Short-distance force sensor goal case; surface-force rejection is critical.
         close_range_microforce           microforce         0.999000            0.001000     1.0    1.0 0.03    7.415889e-08          -7.415889e-11                1.000000e-14                86400                            2        1.000000  1.541364e+06          True        aspirational_tabletop                              Short-distance force sensor goal case; surface-force rejection is critical.
         close_range_microforce           microforce         0.990000            0.010000     1.0    1.0 0.03    7.415889e-08          -7.415889e-10                1.000000e-14                86400                            2        1.000000  1.541364e+07          True        aspirational_tabletop                              Short-distance force sensor goal case; surface-force rejection is critical.
cryogenic_attonewton_microforce           microforce         0.999999            0.000001     1.0    1.0 0.03    7.415889e-08          -7.415889e-14                5.600000e-18                 3600                            2        1.000000  5.618384e+05          True published_sensitivity_anchor  Uses attonewton force-resolution anchor as a sensitivity scenario, not as a complete experiment design.
cryogenic_attonewton_microforce           microforce         0.999900            0.000100     1.0    1.0 0.03    7.415889e-08          -7.415889e-12                5.600000e-18                 3600                            2        1.000000  5.618384e+07          True published_sensitivity_anchor  Uses attonewton force-resolution anchor as a sensitivity scenario, not as a complete experiment design.
cryogenic_attonewton_microforce           microforce         0.999000            0.001000     1.0    1.0 0.03    7.415889e-08          -7.415889e-11                5.600000e-18                 3600                            2        1.000000  5.618384e+08          True published_sensitivity_anchor  Uses attonewton force-resolution anchor as a sensitivity scenario, not as a complete experiment design.
cryogenic_attonewton_microforce           microforce         0.990000            0.010000     1.0    1.0 0.03    7.415889e-08          -7.415889e-10                5.600000e-18                 3600                            2        1.000000  5.618384e+09          True published_sensitivity_anchor  Uses attonewton force-resolution anchor as a sensitivity scenario, not as a complete experiment design.
   large_source_cavendish_style source_mass_geometry         0.999999            0.000001 10000.0    1.0 1.00    6.674300e-07          -6.674300e-13                1.000000e-12               604800                           80        1.000000  3.670258e+02          True         large_infrastructure Large source mass at a safer separation; engineering burden is dominated by mass handling and gradients.
   large_source_cavendish_style source_mass_geometry         0.999900            0.000100 10000.0    1.0 1.00    6.674300e-07          -6.674300e-11                1.000000e-12               604800                            2        1.000000  3.670258e+04          True         large_infrastructure Large source mass at a safer separation; engineering burden is dominated by mass handling and gradients.
   large_source_cavendish_style source_mass_geometry         0.999000            0.001000 10000.0    1.0 1.00    6.674300e-07          -6.674300e-10                1.000000e-12               604800                            2        1.000000  3.670258e+05          True         large_infrastructure Large source mass at a safer separation; engineering burden is dominated by mass handling and gradients.
   large_source_cavendish_style source_mass_geometry         0.990000            0.010000 10000.0    1.0 1.00    6.674300e-07          -6.674300e-09                1.000000e-12               604800                            2        1.000000  3.670258e+06          True         large_infrastructure Large source mass at a safer separation; engineering burden is dominated by mass handling and gradients.
```

## Experiment 22 Systematics Budget

```text
                     concept  target_coupling          systematic  allowed_force_equiv_N  allowed_parameter_error parameter_unit                                                                              rationale  selected_concept_power_at_limit  selected_concept_required_time_s
    improved_torsion_balance         0.999999    calibration_bias           6.674300e-14             1.000000e-07 relative scale                     Calibration bias should be well below the target force difference.                              1.0                                 2
    improved_torsion_balance         0.999999      distance_error           6.674300e-14             5.000000e-09              m Newtonian force scales as r^-2, so small distance errors map directly into force bias.                              1.0                                 2
    improved_torsion_balance         0.999999   source_mass_error           6.674300e-14             1.000000e-07  relative mass               Source mass uncertainty maps linearly into expected gravitational force.                              1.0                                 2
    improved_torsion_balance         0.999999 thermal_drift_force           6.674300e-14             6.674300e-14              N   Thermal drift must not create active-control force offsets comparable to the signal.                              1.0                                 2
    improved_torsion_balance         0.999999     vibration_force           6.674300e-14             6.674300e-14              N              Vibration pickup must remain below the allocated force-equivalent budget.                              1.0                                 2
    improved_torsion_balance         0.999999 electrostatic_force           6.674300e-14             6.674300e-14              N                   Electrostatic contamination can dominate gravity-like force signals.                              1.0                                 2
    improved_torsion_balance         0.999999      magnetic_force           6.674300e-14             6.674300e-14              N                       Magnetic contamination must be treated as a false-force channel.                              1.0                                 2
    improved_torsion_balance         0.999900    calibration_bias           6.674300e-12             1.000000e-05 relative scale                     Calibration bias should be well below the target force difference.                              1.0                                 2
    improved_torsion_balance         0.999900      distance_error           6.674300e-12             5.000000e-07              m Newtonian force scales as r^-2, so small distance errors map directly into force bias.                              1.0                                 2
    improved_torsion_balance         0.999900   source_mass_error           6.674300e-12             1.000000e-05  relative mass               Source mass uncertainty maps linearly into expected gravitational force.                              1.0                                 2
    improved_torsion_balance         0.999900 thermal_drift_force           6.674300e-12             6.674300e-12              N   Thermal drift must not create active-control force offsets comparable to the signal.                              1.0                                 2
    improved_torsion_balance         0.999900     vibration_force           6.674300e-12             6.674300e-12              N              Vibration pickup must remain below the allocated force-equivalent budget.                              1.0                                 2
    improved_torsion_balance         0.999900 electrostatic_force           6.674300e-12             6.674300e-12              N                   Electrostatic contamination can dominate gravity-like force signals.                              1.0                                 2
    improved_torsion_balance         0.999900      magnetic_force           6.674300e-12             6.674300e-12              N                       Magnetic contamination must be treated as a false-force channel.                              1.0                                 2
default_tabletop_force_probe         0.999000    calibration_bias           6.674300e-13             1.000000e-04 relative scale                     Calibration bias should be well below the target force difference.                              1.0                              7999
default_tabletop_force_probe         0.999000      distance_error           6.674300e-13             5.000000e-06              m Newtonian force scales as r^-2, so small distance errors map directly into force bias.                              1.0                              7999
default_tabletop_force_probe         0.999000   source_mass_error           6.674300e-13             1.000000e-04  relative mass               Source mass uncertainty maps linearly into expected gravitational force.                              1.0                              7999
default_tabletop_force_probe         0.999000 thermal_drift_force           6.674300e-13             6.674300e-13              N   Thermal drift must not create active-control force offsets comparable to the signal.                              1.0                              7999
default_tabletop_force_probe         0.999000     vibration_force           6.674300e-13             6.674300e-13              N              Vibration pickup must remain below the allocated force-equivalent budget.                              1.0                              7999
default_tabletop_force_probe         0.999000 electrostatic_force           6.674300e-13             6.674300e-13              N                   Electrostatic contamination can dominate gravity-like force signals.                              1.0                              7999
```

## Experiment 23 Campaign Ladder

```text
 target_coupling  coupling_reduction          classification  validation_passed       default_decision result_engine_decision  default_required_time_s     recommended_hardware hardware_family hardware_maturity  hardware_required_time_s  hardware_power_at_limit  tightest_allowed_systematic_force_N                                                                     recommended_action
        0.990000            0.010000                   READY               True default_meets_criteria           criteria_met                       80 improved_torsion_balance torsion_balance        conceptual                         2                      1.0                         6.674300e-12    Run default-bench campaign with nulls, injections, and systematic monitor channels.
        0.999000            0.001000         READY_WITH_CARE               True default_meets_criteria           criteria_met                     7999 improved_torsion_balance torsion_balance        conceptual                         2                      1.0                         6.674300e-13  Use the default bench only with strict blind protocols and a full systematics budget.
        0.999900            0.000100           NEEDS_UPGRADE               True  default_not_practical           criteria_met                   799805 improved_torsion_balance torsion_balance        conceptual                         2                      1.0                         6.674300e-12 Use upgraded sensor/geometry assumptions, then rerun validation and systematics gates.
        0.999999            0.000001 FUTURE_FEASIBILITY_ONLY               True  default_not_practical           criteria_met               7998047969 improved_torsion_balance torsion_balance        conceptual                         2                      1.0                         6.674300e-14  Do not treat as near-term; focus on hardware validation and artifact rejection first.
```

## Campaign 1 C=0.99

```text
      campaign_id  target_coupling  coupling_reduction  expected_difference_N  detection_rate  false_positive_rate  injection_detection_rate  injection_interval_coverage_rate  clean_impostor_rate  validation_passed     recommended_hardware hardware_family  hardware_required_time_s  hardware_power_at_limit  tightest_systematic_budget_N     final_status                                                                                                            interpretation
campaign_01_c_099             0.99                0.01          -6.674300e-11             1.0             0.006667                       1.0                          0.996667                  0.0               True improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-12 GO_WITH_CONTROLS Campaign target C=0.99 is statistically ready, but only with strict systematics controls, blinding, and monitor channels.
```

## Campaign 2 C=0.999

```text
       campaign_id  target_coupling  coupling_reduction  expected_difference_N  detection_rate  false_positive_rate  injection_detection_rate  injection_interval_coverage_rate  clean_impostor_rate  validation_passed     recommended_hardware hardware_family  hardware_required_time_s  hardware_power_at_limit  tightest_systematic_budget_N     final_status                                                                                                             interpretation
campaign_02_c_0999            0.999               0.001          -6.674300e-12            0.99             0.006667                  0.973333                          0.996667                  0.0               True improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-13 GO_WITH_CONTROLS Campaign target C=0.999 is statistically ready, but only with strict systematics controls, blinding, and monitor channels.
```

## Campaign 3 C=0.9999

```text
        campaign_id  target_coupling  coupling_reduction  expected_difference_N  detection_rate  false_positive_rate  injection_detection_rate  injection_interval_coverage_rate  clean_impostor_rate  validation_passed     recommended_hardware hardware_family  hardware_required_time_s  hardware_power_at_limit  tightest_systematic_budget_N final_status                                                         interpretation
campaign_03_c_09999           0.9999              0.0001          -6.674300e-13            0.02             0.006667                  0.013333                          0.996667                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-12        NO_GO Campaign target C=0.9999 should not proceed under current assumptions.
```

## Campaign 4 C=0.99999

```text
         campaign_id  target_coupling  coupling_reduction  expected_difference_N  detection_rate  false_positive_rate  injection_detection_rate  injection_interval_coverage_rate  clean_impostor_rate  validation_passed     recommended_hardware hardware_family  hardware_required_time_s  hardware_power_at_limit  tightest_systematic_budget_N final_status                                                          interpretation
campaign_04_c_099999          0.99999             0.00001          -6.674300e-14        0.006667             0.006667                  0.003333                          0.996667                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-14        NO_GO Campaign target C=0.99999 should not proceed under current assumptions.
```

## Campaign 5 C=0.999999

```text
          campaign_id  target_coupling  coupling_reduction  expected_difference_N  detection_rate  false_positive_rate  injection_detection_rate  injection_interval_coverage_rate  clean_impostor_rate  validation_passed     recommended_hardware hardware_family  hardware_required_time_s  hardware_power_at_limit  tightest_systematic_budget_N final_status                                                           interpretation
campaign_05_c_0999999         0.999999            0.000001          -6.674300e-15        0.006667             0.006667                  0.003333                          0.996667                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-14        NO_GO Campaign target C=0.999999 should not proceed under current assumptions.
```

## Campaign 6 Null Stress

```text
            campaign_id  target_coupling  repeats  false_positive_rate  interval_coverage_rate  pass_false_positive_gate  pass_coverage_gate final_status    noise_std  trials_per_condition
campaign_06_null_stress              1.0     2000               0.0025                   0.997                      True                True         PASS 1.000000e-10                 10000
```

## Campaign Submission Summary

```text
          campaign_id  target_coupling  coupling_reduction  expected_difference_N  detection_rate  false_positive_rate  injection_detection_rate  injection_interval_coverage_rate  clean_impostor_rate  validation_passed     recommended_hardware hardware_family  hardware_required_time_s  hardware_power_at_limit  tightest_systematic_budget_N     final_status                                                                                                             interpretation  status_rank null_stress_final_status  null_stress_false_positive_rate
    campaign_01_c_099         0.990000            0.010000          -6.674300e-11        1.000000             0.006667                  1.000000                          0.996667                  0.0               True improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-12 GO_WITH_CONTROLS  Campaign target C=0.99 is statistically ready, but only with strict systematics controls, blinding, and monitor channels.            2                     PASS                           0.0025
   campaign_02_c_0999         0.999000            0.001000          -6.674300e-12        0.990000             0.006667                  0.973333                          0.996667                  0.0               True improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-13 GO_WITH_CONTROLS Campaign target C=0.999 is statistically ready, but only with strict systematics controls, blinding, and monitor channels.            2                     PASS                           0.0025
  campaign_03_c_09999         0.999900            0.000100          -6.674300e-13        0.020000             0.006667                  0.013333                          0.996667                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-12            NO_GO                                                     Campaign target C=0.9999 should not proceed under current assumptions.            0                     PASS                           0.0025
 campaign_04_c_099999         0.999990            0.000010          -6.674300e-14        0.006667             0.006667                  0.003333                          0.996667                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-14            NO_GO                                                    Campaign target C=0.99999 should not proceed under current assumptions.            0                     PASS                           0.0025
campaign_05_c_0999999         0.999999            0.000001          -6.674300e-15        0.006667             0.006667                  0.003333                          0.996667                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-14            NO_GO                                                   Campaign target C=0.999999 should not proceed under current assumptions.            0                     PASS                           0.0025
```

## Experiment 31 Sensitivity Boundary

```text
       campaign_id  target_coupling  coupling_reduction  expected_difference_N  detection_rate  false_positive_rate  injection_detection_rate  injection_interval_coverage_rate  clean_impostor_rate  validation_passed     recommended_hardware hardware_family  hardware_required_time_s  hardware_power_at_limit  tightest_systematic_budget_N     final_status                                                                                                               interpretation  boundary_index  minimum_detectable_reduction_in_sweep                                 threshold_statement
  boundary_c_0_999          0.99900             0.00100          -6.674300e-12        0.981818             0.000000                  0.981818                          0.995455                  0.0               True improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-13 GO_WITH_CONTROLS   Campaign target C=0.999 is statistically ready, but only with strict systematics controls, blinding, and monitor channels.               1                                0.00095 Detected boundary at approximately 1-C >= 9.500e-04
boundary_c_0_99905          0.99905             0.00095          -6.340585e-12        0.968182             0.009091                  0.986364                          1.000000                  0.0               True improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-13 GO_WITH_CONTROLS Campaign target C=0.99905 is statistically ready, but only with strict systematics controls, blinding, and monitor channels.               2                                0.00095 Detected boundary at approximately 1-C >= 9.500e-04
 boundary_c_0_9991          0.99910             0.00090          -6.006870e-12        0.922727             0.004545                  0.945455                          0.995455                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-13            NO_GO                                                       Campaign target C=0.9991 should not proceed under current assumptions.               3                                0.00095 Detected boundary at approximately 1-C >= 9.500e-04
boundary_c_0_99915          0.99915             0.00085          -5.673155e-12        0.913636             0.000000                  0.940909                          0.995455                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-13            NO_GO                                                      Campaign target C=0.99915 should not proceed under current assumptions.               4                                0.00095 Detected boundary at approximately 1-C >= 9.500e-04
 boundary_c_0_9992          0.99920             0.00080          -5.339440e-12        0.909091             0.000000                  0.904545                          0.990909                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-13            NO_GO                                                       Campaign target C=0.9992 should not proceed under current assumptions.               5                                0.00095 Detected boundary at approximately 1-C >= 9.500e-04
 boundary_c_0_9993          0.99930             0.00070          -4.672010e-12        0.768182             0.000000                  0.786364                          1.000000                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-13            NO_GO                                                       Campaign target C=0.9993 should not proceed under current assumptions.               6                                0.00095 Detected boundary at approximately 1-C >= 9.500e-04
 boundary_c_0_9994          0.99940             0.00060          -4.004580e-12        0.550000             0.004545                  0.600000                          0.995455                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-13            NO_GO                                                       Campaign target C=0.9994 should not proceed under current assumptions.               7                                0.00095 Detected boundary at approximately 1-C >= 9.500e-04
 boundary_c_0_9995          0.99950             0.00050          -3.337150e-12        0.377273             0.000000                  0.450000                          0.995455                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-12            NO_GO                                                       Campaign target C=0.9995 should not proceed under current assumptions.               8                                0.00095 Detected boundary at approximately 1-C >= 9.500e-04
 boundary_c_0_9996          0.99960             0.00040          -2.669720e-12        0.240909             0.004545                  0.286364                          1.000000                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-12            NO_GO                                                       Campaign target C=0.9996 should not proceed under current assumptions.               9                                0.00095 Detected boundary at approximately 1-C >= 9.500e-04
 boundary_c_0_9997          0.99970             0.00030          -2.002290e-12        0.181818             0.000000                  0.127273                          1.000000                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-12            NO_GO                                                       Campaign target C=0.9997 should not proceed under current assumptions.              10                                0.00095 Detected boundary at approximately 1-C >= 9.500e-04
 boundary_c_0_9998          0.99980             0.00020          -1.334860e-12        0.045455             0.000000                  0.031818                          1.000000                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-12            NO_GO                                                       Campaign target C=0.9998 should not proceed under current assumptions.              11                                0.00095 Detected boundary at approximately 1-C >= 9.500e-04
 boundary_c_0_9999          0.99990             0.00010          -6.674300e-13        0.031818             0.004545                  0.013636                          1.000000                  0.0              False improved_torsion_balance torsion_balance                         2                      1.0                  6.674300e-12            NO_GO                                                       Campaign target C=0.9999 should not proceed under current assumptions.              12                                0.00095 Detected boundary at approximately 1-C >= 9.500e-04
```

## Experiment 32 Robustness Sweep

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
```

## Experiment 33 Final Manuscript

```text
 minimum_detectable_reduction_in_boundary_sweep  largest_failed_reduction_in_boundary_sweep  campaigns_go_with_controls  campaigns_no_go  null_stress_false_positive_rate  validation_overall_passed
                                        0.00095                                      0.0009                           2                3                           0.0025                       True
```

## Experimental Limits

Real experiments would require thermal control, vibration isolation, magnetic shielding, electrostatic shielding, calibration discipline, and independent replication.