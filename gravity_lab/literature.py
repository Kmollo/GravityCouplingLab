"""Literature comparison anchors for the final manuscript."""

from __future__ import annotations

import pandas as pd


LITERATURE_ANCHORS = [
    {
        "topic": "Weak equivalence principle",
        "reference": "MICROSCOPE final results",
        "scale_or_limit": "Eotvos parameter constrained at ~1e-15 scale",
        "comparison_to_lab": "Far more sensitive than GravityCouplingLab's simulation boundary; not the same observable.",
        "url": "https://arxiv.org/abs/2209.15487",
    },
    {
        "topic": "Torsion-balance equivalence-principle test",
        "reference": "Improved torsion balance test toward the Sun",
        "scale_or_limit": "95% confidence limit eta <= 2.1e-13 for Be-Al toward Sun",
        "comparison_to_lab": "Demonstrates that real torsion-balance EP experiments operate far below this simulation's coupling-reduction boundary.",
        "url": "https://arxiv.org/abs/2602.02815",
    },
    {
        "topic": "Short-range inverse-square law",
        "reference": "Kapner et al. Eot-Wash torsion-balance tests",
        "scale_or_limit": "No inverse-square-law deviation found down to ~56 micrometers for alpha~1 Yukawa scale",
        "comparison_to_lab": "Shows the experimental standard for precision gravitational null tests and systematics control.",
        "url": "https://arxiv.org/abs/hep-ph/0611184",
    },
    {
        "topic": "Short-range gravity program",
        "reference": "Eot-Wash inverse-square-law overview",
        "scale_or_limit": "Gravity tested at distances down to about 0.06 mm with no deviation found",
        "comparison_to_lab": "Relevant benchmark for torsion-balance design discipline and artifact rejection.",
        "url": "https://www.npl.washington.edu/eotwash/inverse-square-law",
    },
    {
        "topic": "Newtonian gravitational constant",
        "reference": "NIST/CODATA 2022",
        "scale_or_limit": "G = 6.67430(15)e-11 m^3 kg^-1 s^-2; relative uncertainty ~2.2e-5",
        "comparison_to_lab": "CODATA G uncertainty is smaller than the lab's current detectability threshold, but G metrology is not identical to the modeled active/control coupling test.",
        "url": "https://physics.nist.gov/cuu/pdf/all.pdf",
    },
]


def literature_comparison_table() -> pd.DataFrame:
    """Return the literature comparison anchors."""
    return pd.DataFrame(LITERATURE_ANCHORS)
