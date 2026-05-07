# Submission Checklist

Use this checklist before sending GravityCouplingLab to experts, Zenodo, arXiv, OSF, or JOSS.

## Repository Readiness

- [x] Clear README with scientific limits.
- [x] One-command run path: `python main.py`.
- [x] CSV outputs written to `outputs/data`.
- [x] PNG graphs written to `outputs/graphs`.
- [x] Markdown reports written to `outputs/reports`.
- [x] License file included.
- [x] Citation metadata included.
- [x] Reproducibility notes included.
- [x] Expert brief included.
- [x] Focused tests included.
- [ ] Final release verified with Python 3.11 or newer.
- [x] Public GitHub repository created.
- [x] Repository URL added to `CITATION.cff`.
- [ ] Versioned GitHub release created.
- [ ] Zenodo DOI minted from the release.

## Scientific Framing

- [x] The package does not claim anti-gravity.
- [x] The package does not claim gravitational shielding.
- [x] The package does not claim new physics.
- [x] The main claim is limited to simulated detectability thresholds.
- [x] Existing precision-gravity literature is treated as stronger external context, not as support for a discovery claim.

## Recommended First Submission Route

1. Publish source and outputs on GitHub.
2. Create release `v0.1.0`.
3. Archive the release on Zenodo and obtain a DOI.
4. Send the expert brief plus DOI/repository link to 3 to 5 relevant experts for critique.
5. Revise based on critique.
6. Consider arXiv as a methods/simulation preprint.
7. Consider JOSS only after the package has public use, polished documentation, and a small software paper.

## Suggested Expert Email Subject

```text
Request for critique: simulation framework for hypothetical gravity-coupling detectability thresholds
```

## Suggested Expert Email Body

```text
Dear Dr. [Name],

I am requesting a technical critique of GravityCouplingLab, a Python simulation framework for estimating detectability thresholds for a hypothetical Newtonian gravity-coupling reduction factor.

This is not submitted as evidence for anti-gravity, gravitational shielding, or new physics. The claim is intentionally limited: under explicit modeled noise and systematic assumptions, the framework estimates which hypothetical coupling reductions would be detectable and which fail the current go/no-go gates.

The package includes null tests, hidden injection recovery, systematic-impostor checks, campaign summaries, and literature comparison anchors. I would especially value feedback on the statistical gates, noise assumptions, and systematics budget.

Repository/DOI: [insert link]
Expert brief: EXPERT_BRIEF.md
Main report: outputs/reports/GravityCouplingLab_Final_Manuscript_Report.md

Thank you for considering it.
```
