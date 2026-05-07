"""Experiment 9: sensor sensitivity benchmark."""

from __future__ import annotations

import pandas as pd

from gravity_lab.constants import DEFAULT_ALPHA
from gravity_lab.physics import force_difference_from_control
from gravity_lab.plotting import plot_lines
from gravity_lab.power import two_sample_power
from gravity_lab.reference_data import reference_sensor_table


def run(data_dir, graph_dir) -> pd.DataFrame:
    """Compare detectability using several sensor-sensitivity anchors."""
    sensors = reference_sensor_table()
    sensors.to_csv(data_dir / "reference_sensitivity_assumptions.csv", index=False)
    couplings = [0.999999, 0.9999, 0.99]
    integration_times = [1, 3, 10, 30, 100, 300, 1_000, 3_000, 10_000]
    rows = []
    for _, sensor in sensors.iterrows():
        for coupling in couplings:
            difference = force_difference_from_control(1.0, 1.0, 0.1, coupling)
            for seconds in integration_times:
                trials = max(2, int(seconds))
                power = two_sample_power(
                    difference,
                    float(sensor["noise_density"]),
                    trials,
                    DEFAULT_ALPHA,
                )
                rows.append(
                    {
                        "sensor": sensor["sensor"],
                        "coupling": coupling,
                        "integration_time_s": seconds,
                        "noise_density_N_per_sqrtHz": sensor["noise_density"],
                        "expected_difference_N": difference,
                        "detection_probability": power,
                        "source": sensor["source"],
                        "url": sensor["url"],
                    }
                )
    df = pd.DataFrame(rows)
    df.to_csv(data_dir / "exp_09_sensor_benchmark.csv", index=False)
    plot_lines(
        df[df["coupling"] == 0.999999],
        "sensor",
        "integration_time_s",
        "detection_probability",
        graph_dir / "sensor_benchmark_c_0999999.png",
        "Sensor Benchmark for C=0.999999",
        "Integration time (s)",
        "Detection probability",
        y_min=0.0,
        y_max=1.0,
        log_x=True,
    )
    return df
