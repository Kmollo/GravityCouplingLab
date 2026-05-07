"""Experiment 28: Campaign 5 for C=0.999999."""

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
    """Run Campaign 5 for the extreme C=0.999999 feasibility rung."""
    config = CampaignConfig(campaign_id="campaign_05_c_0999999", target_coupling=0.999999)
    return run_campaign_experiment(
        data_dir,
        graph_dir,
        report_dir,
        config,
        "campaign_05_c_0999999",
        "campaign_05",
        hardware_design,
        systematics_budget,
    )
