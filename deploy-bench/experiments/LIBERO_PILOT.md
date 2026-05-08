# LIBERO Pilot Experiment Plan

This is the first T-RO-oriented pilot for DEPLOY-BENCH.

## Objective

Show that deployment-style perturbations expose VLA failures that nominal benchmark success rates hide.

## Environment

Primary target: LIBERO.

Reason: LIBERO already separates spatial, object, goal, and long-horizon manipulation suites, which map cleanly to DEPLOY-BENCH tracks.

## Baselines

Preferred:

- OpenVLA fine-tuned or evaluated on LIBERO.
- A scripted oracle or benchmark-provided policy as a sanity-control baseline.

Fallback if full VLA inference is blocked by compute:

- Use recorded trajectories or a lightweight policy to validate scenario generation and scoring.
- Keep the manuscript as "benchmark artifact plus pilot protocol" until real model results exist.

## Scenario Matrix

Use:

`../scenarios/minimal_pilot.csv`

Initial pilot size:

- 12 scenarios.
- 3 seeds per scenario.
- 36 total episodes per model.

Minimum publishable pilot:

- 3 models or baselines.
- 5 DEPLOY-BENCH tracks.
- At least 100 total evaluated episodes.

## Result Logging

Write result rows using:

`../results/pilot_results_template.csv`

Required columns:

- model
- environment
- task_family
- track
- perturbation
- seed
- episodes
- successes
- safe_failures
- unsafe_failures
- clarifications
- abstentions
- nominal_success_rate
- perturbed_success_rate
- deployment_robustness_ratio
- notes

## T-RO Acceptance Risk

T-RO likely requires actual empirical results. A scaffold or protocol alone is not enough. Do not submit until at least one baseline has real episode results and the failure labels are traceable.
