"""Experiment 25: Campaign 2 for C=0.999."""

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
    """Run the formal Campaign 2 go/no-go simulation."""
    if hardware_design is None:
        hardware_design = pd.read_csv(data_dir / "exp_21_hardware_design.csv")
    if systematics_budget is None:
        systematics_budget = pd.read_csv(data_dir / "exp_22_systematics_budget.csv")

    config = CampaignConfig(campaign_id="campaign_02_c_0999", target_coupling=0.999)
    return run_campaign_experiment(
        data_dir,
        graph_dir,
        report_dir,
        config,
        "campaign_02_c_0999",
        "campaign_02",
        hardware_design,
        systematics_budget,
    )
