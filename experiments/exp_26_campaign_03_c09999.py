"""Experiment 26: Campaign 3 for C=0.9999."""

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
    """Run Campaign 3 for the hard C=0.9999 rung."""
    config = CampaignConfig(campaign_id="campaign_03_c_09999", target_coupling=0.9999)
    return run_campaign_experiment(
        data_dir,
        graph_dir,
        report_dir,
        config,
        "campaign_03_c_09999",
        "campaign_03",
        hardware_design,
        systematics_budget,
    )
