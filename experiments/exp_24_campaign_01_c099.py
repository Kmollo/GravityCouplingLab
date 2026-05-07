"""Experiment 24: Campaign 1 for C=0.99."""

from __future__ import annotations

import pandas as pd

from gravity_lab.campaign_runner import CampaignConfig
from experiments.campaign_common import run_campaign_experiment


def run(
    data_dir,
    graph_dir,
    report_dir,
    hardware_design: pd.DataFrame | None = None,
    systematics_budget: pd.DataFrame | None = None,
) -> pd.DataFrame:
    """Run the formal Campaign 1 go/no-go simulation."""
    if hardware_design is None:
        hardware_design = pd.read_csv(data_dir / "exp_21_hardware_design.csv")
    if systematics_budget is None:
        systematics_budget = pd.read_csv(data_dir / "exp_22_systematics_budget.csv")

    config = CampaignConfig(campaign_id="campaign_01_c_099", target_coupling=0.99)
    return run_campaign_experiment(
        data_dir,
        graph_dir,
        report_dir,
        config,
        "campaign_01_c_099",
        "campaign_01",
        hardware_design,
        systematics_budget,
    )
