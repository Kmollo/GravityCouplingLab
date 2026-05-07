# Experiment 22 Systematics Budget

## Purpose

This report estimates force-equivalent systematic limits for selected hardware concepts. Each budget line allocates 10% of the expected coupling signal to one systematic channel.

Budgets this small mean the limiting task is artifact rejection, not simply averaging more data.

## Budget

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
default_tabletop_force_probe         0.999000      magnetic_force           6.674300e-13             6.674300e-13              N                       Magnetic contamination must be treated as a false-force channel.                              1.0                              7999
default_tabletop_force_probe         0.990000    calibration_bias           6.674300e-12             1.000000e-03 relative scale                     Calibration bias should be well below the target force difference.                              1.0                                80
default_tabletop_force_probe         0.990000      distance_error           6.674300e-12             5.000000e-05              m Newtonian force scales as r^-2, so small distance errors map directly into force bias.                              1.0                                80
default_tabletop_force_probe         0.990000   source_mass_error           6.674300e-12             1.000000e-03  relative mass               Source mass uncertainty maps linearly into expected gravitational force.                              1.0                                80
default_tabletop_force_probe         0.990000 thermal_drift_force           6.674300e-12             6.674300e-12              N   Thermal drift must not create active-control force offsets comparable to the signal.                              1.0                                80
default_tabletop_force_probe         0.990000     vibration_force           6.674300e-12             6.674300e-12              N              Vibration pickup must remain below the allocated force-equivalent budget.                              1.0                                80
default_tabletop_force_probe         0.990000 electrostatic_force           6.674300e-12             6.674300e-12              N                   Electrostatic contamination can dominate gravity-like force signals.                              1.0                                80
default_tabletop_force_probe         0.990000      magnetic_force           6.674300e-12             6.674300e-12              N                       Magnetic contamination must be treated as a false-force channel.                              1.0                                80
```

## Interpretation

When allowed force-equivalent errors are extremely small, the simulation result is telling us that the measurement would be dominated by environmental control and artifact rejection rather than raw statistical averaging.