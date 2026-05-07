"""Experiment 27: Campaign 4 for C=0.99999."""

from __future__ import annotations

import pandas as pd

from experiments.campaign_common import run_campaign_experiment
from gravity_lab.campaign_runner import CampaignConfig


def run(
    data_dir,
    graph_dir,
    report_dir,
    hardware_design: pd.DataFrame | None = None,
    systematics_budget: pd.DataFrame | None = None,
) -> pd.DataFrame:
    """Run Campaign 4 for the very hard C=0.99999 rung."""
    config = CampaignConfig(campaign_id="campaign_04_c_099999", target_coupling=0.99999)
    return run_campaign_experiment(
        data_dir,
        graph_dir,
        report_dir,
        config,
        "campaign_04_c_099999",
        "campaign_04",
        hardware_design,
        systematics_budget,
    )
