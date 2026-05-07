"""Reference sensitivity anchors used by advanced experiments."""

from __future__ import annotations

import pandas as pd

STANDARD_GRAVITY = 9.80665


REFERENCE_SENSORS = [
    {
        "sensor": "default_force_probe",
        "quantity": "force",
        "noise_density": 1e-10,
        "unit": "N/sqrt(Hz)",
        "notes": "Default simulation force noise treated as a 1 Hz-equivalent reference.",
        "source": "GravityCouplingLab default assumption",
        "url": "",
    },
    {
        "sensor": "precision_force_probe_goal",
        "quantity": "force",
        "noise_density": 1e-14,
        "unit": "N/sqrt(Hz)",
        "notes": "A planning-level aspirational force sensitivity scenario.",
        "source": "Model scenario",
        "url": "",
    },
    {
        "sensor": "cryogenic_attonewton_cantilever",
        "quantity": "force",
        "noise_density": 5.6e-18,
        "unit": "N/sqrt(Hz)",
        "notes": "Published cryogenic vacuum cantilever force-resolution anchor.",
        "source": "Stowe et al., Applied Physics Letters, IBM Research page",
        "url": "https://research.ibm.com/publications/attonewton-force-detection-using-ultrathin-silicon-cantilevers",
    },
    {
        "sensor": "atom_gradiometer_equiv_1kg",
        "quantity": "equivalent_force_on_1kg",
        "noise_density": 4e-9 * STANDARD_GRAVITY,
        "unit": "N/sqrt(Hz)",
        "notes": "Converted from 4e-9 g/sqrt(Hz) differential acceleration sensitivity for a 1 kg test mass.",
        "source": "McGuirk et al., Sensitive Absolute Gravity Gradiometry Using Atom Interferometry",
        "url": "https://arxiv.org/abs/physics/0105088",
    },
]


def reference_sensor_table() -> pd.DataFrame:
    """Return reference sensor assumptions as a DataFrame."""
    return pd.DataFrame(REFERENCE_SENSORS)
