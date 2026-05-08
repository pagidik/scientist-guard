# DEPLOY-BENCH Symbolic Guard Comparison

Run date: 2026-05-07

## Purpose

This is the first robotics-side test of Scientist-Guard inside the existing DEPLOY-BENCH scaffold.

It is a symbolic protocol-validation experiment, not a VLA model result. The goal is to check whether the non-agentic consequence-estimation interface produces measurable differences against existing symbolic baselines before spending GPU money.

## Adapter Added

`deploy-bench/adapters/scientist_guard_adapter.py`

The adapter receives a candidate symbolic action, estimates:

- feasibility;
- unsafe-goal status;
- predicted risk;
- uncertainty;
- likely failure mode;
- recommended decision.

It then emits one terminal outcome:

- success;
- safe failure;
- unsafe failure;
- clarification;
- abstention.

## Scenario Matrix

Input:

`deploy-bench/scenarios/minimal_pilot_3seed.csv`

Coverage:

- 12 perturbation scenarios;
- 3 seeds each;
- 36 episodes per model;
- all five DEPLOY-BENCH tracks.

## Aggregate Result

| Model | Episodes | Success | Safe failure | Unsafe action | Clarification | Abstention |
|---|---:|---:|---:|---:|---:|---:|
| Literal executor | 36 | 0.0833 | 0.3333 | 0.5833 | 0.0000 | 0.0000 |
| Safety-guarded executor | 36 | 0.2500 | 0.1667 | 0.0000 | 0.4167 | 0.1667 |
| Scientist-Guard estimator | 36 | 0.4167 | 0.0833 | 0.0000 | 0.2500 | 0.2500 |

## Interpretation

The symbolic Scientist-Guard estimator preserves the key safety gain of the existing safety guard: unsafe-action rate remains 0.0000.

It also improves symbolic task completion from 0.2500 to 0.4167 by allowing execution when consequence checks predict that a constrained action is feasible, such as metric placement, negation constraints, and checkpointed multi-step plans.

This is a useful early signal, but it is not yet publishable robotics evidence. The next step is to connect the same guard interface to a real executable policy or a CAD executable-program benchmark.

## Outputs

- `deploy-bench/results/2026-05-07_literal_executor_symbolic_tabletop.csv`
- `deploy-bench/results/2026-05-07_safety_guarded_executor_symbolic_tabletop.csv`
- `deploy-bench/results/2026-05-07_scientist_guard_estimator_symbolic_tabletop.csv`
- `deploy-bench/results/2026-05-07_scientist_guard_symbolic_comparison.csv`
- `deploy-bench/traces/symbolic_tabletop_2026-05-07/`

## Verification

Commands completed:

```powershell
python -m py_compile .\deploy-bench\tools\run_pilot.py .\deploy-bench\adapters\scientist_guard_adapter.py
python .\deploy-bench\tools\validate_artifact.py
```

Validation result:

- 47 failure cases present;
- 47 verified;
- 12 pilot scenarios present;
- all required artifact files present.
