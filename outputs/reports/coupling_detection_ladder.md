# Coupling Detection Campaign Ladder

## Purpose

This report orders target coupling reductions from easiest to hardest and assigns a go/no-go style classification under the current simulation assumptions.

## Ladder

```text
 target_coupling  coupling_reduction          classification  validation_passed       default_decision result_engine_decision  default_required_time_s     recommended_hardware hardware_family hardware_maturity  hardware_required_time_s  hardware_power_at_limit  tightest_allowed_systematic_force_N                                                                     recommended_action
        0.990000            0.010000                   READY               True default_meets_criteria           criteria_met                       80 improved_torsion_balance torsion_balance        conceptual                         2                      1.0                         6.674300e-12    Run default-bench campaign with nulls, injections, and systematic monitor channels.
        0.999000            0.001000         READY_WITH_CARE               True default_meets_criteria           criteria_met                     7999 improved_torsion_balance torsion_balance        conceptual                         2                      1.0                         6.674300e-13  Use the default bench only with strict blind protocols and a full systematics budget.
        0.999900            0.000100           NEEDS_UPGRADE               True  default_not_practical           criteria_met                   799805 improved_torsion_balance torsion_balance        conceptual                         2                      1.0                         6.674300e-12 Use upgraded sensor/geometry assumptions, then rerun validation and systematics gates.
        0.999999            0.000001 FUTURE_FEASIBILITY_ONLY               True  default_not_practical           criteria_met               7998047969 improved_torsion_balance torsion_balance        conceptual                         2                      1.0                         6.674300e-14  Do not treat as near-term; focus on hardware validation and artifact rejection first.
```

## Classification Meaning

- READY: reasonable to run first under the current simulated bench assumptions.
- READY_WITH_CARE: statistically reachable, but systematic controls matter strongly.
- NEEDS_UPGRADE: not a default-bench experiment; requires improved hardware or geometry.
- FUTURE_FEASIBILITY_ONLY: useful as a feasibility study, not a near-term detection campaign.
- NO_GO: current assumptions do not support the campaign.

## Scientific Discipline

Each stage must pass null tests, injection recovery, systematic-impostor rejection, and a systematics budget before any detection-like result is interpreted.