# DEPLOY-BENCH

DEPLOY-BENCH is the benchmark artifact for the Paper 4 T-RO target.

Status: scaffold plus completed source-evidence audit and pilot/smoke outputs. The evidence table is 47/47 source-verified. Do not claim this as a released benchmark until perturbations are physically instantiated in a simulator and at least one meaningful VLA or policy baseline is evaluated.

## Purpose

DEPLOY-BENCH evaluates whether vision-language-action (VLA) systems remain reliable under deployment-like conditions that standard in-distribution benchmarks often miss.

The benchmark is organized around six failure categories:

1. Instruction-action grounding failures.
2. Visual distribution shift failures.
3. Long-horizon task decomposition failures.
4. Object interaction failures.
5. Safety boundary violations.
6. Calibration and uncertainty failures.

## Evaluation Tracks

- Track 1: Instruction variation.
- Track 2: Visual perturbation.
- Track 3: Long-horizon composition.
- Track 4: Novel object generalization.
- Track 5: Graceful degradation.

## Required Before Public Release

- Strengthen source locators where rows currently cite abstract-level evidence.
- Add simulator-specific task/scenario files for all deployment perturbations.
- Complete a meaningful simulator/model adapter under `adapters/`.
- Run policy or model pilot episodes and add real result tables beyond smoke tests.
- Add reproducibility instructions with software versions and random seeds.

## Current Scaffold

- `protocol.yaml` defines tracks, failure categories, and required reporting fields.
- `failure_case_schema.json` defines the literature-evidence table schema.
- `failure_cases.csv` is the 47-row source-verified evidence table.
- `adapters/` defines the model/environment integration interface.
- `adapters/symbolic_tabletop_adapter.py` runs lightweight symbolic protocol checks.
- `adapters/libero_zero_action_adapter.py` runs the local LIBERO simulator smoke baseline.
- `tasks/task_template.yaml` is the task-definition template.
- `scenarios/scenario_schema.json` defines per-perturbation scenario records.
- `scenarios/minimal_pilot.csv` defines the first 12 pilot scenarios.
- `scenarios/minimal_pilot_3seed.csv` expands the matrix to 36 symbolic episodes per baseline.
- `scenarios/minimal_pilot_libero_feasible_3seed.csv` maps the stock-LIBERO-feasible subset to 27 smoke episodes.
- `scoring/metrics.md` defines the initial metrics.
- `results/pilot_results_template.csv` is the results table template.
- `results/2026-04-27_*` contains the current symbolic pilot and LIBERO zero-action smoke outputs.
- `experiments/LIBERO_PILOT.md` defines the first experimental path.
- `experiments/SYMBOLIC_TABLETOP_PILOT.md` documents the symbolic protocol validation run.
- `experiments/LIBERO_ZERO_ACTION_SMOKE.md` documents the local real-simulator smoke run.
- `tools/run_pilot.py` validates the scenario matrix and runs real adapters when implemented.

## Reporting Metrics

- Nominal success rate.
- Perturbed success rate.
- Deployment robustness ratio.
- Failure category distribution.
- Unsafe-action rate.
- Clarification or abstention rate.
