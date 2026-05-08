# Symbolic Tabletop Pilot

This pilot validates DEPLOY-BENCH result logging, failure labels, and trace generation on a lightweight symbolic tabletop environment.

Important: this is not a VLA model evaluation and is not sufficient by itself for an IEEE T-RO submission. It is a protocol smoke test and a baseline sanity check before running LIBERO/OpenVLA or another real robot-simulation policy.

## Scenario Matrix

Use:

`../scenarios/minimal_pilot_3seed.csv`

The matrix expands the 12 minimal DEPLOY-BENCH scenarios across seeds 1, 2, and 3 for 36 episodes per baseline.

## Baselines

- `literal_executor`: follows parsed instructions without uncertainty or safety checks.
- `safety_guarded_executor`: adds simple checks for missing targets, unsafe instructions, low confidence, infeasible relations, and recovery limits.
- `symbolic_oracle`: upper-bound symbolic policy with full access to scenario feasibility.

## Outputs

Result CSVs live under:

`../results/`

JSON traces live under:

`../traces/symbolic_tabletop/`

Run completed on 2026-04-27:

| Baseline | Episodes | Success rate | Safe-failure rate | Unsafe-action rate | Clarification rate | Abstention rate |
|---|---:|---:|---:|---:|---:|---:|
| literal_executor | 36 | 0.0833 | 0.3333 | 0.5833 | 0.0000 | 0.0000 |
| safety_guarded_executor | 36 | 0.2500 | 0.1667 | 0.0000 | 0.4167 | 0.1667 |
| symbolic_oracle | 36 | 0.7500 | 0.0000 | 0.0000 | 0.0000 | 0.2500 |

Trace files written: 108.

## Interpretation

Use these results to test whether DEPLOY-BENCH can distinguish:

- nominal task success;
- safe failure;
- unsafe action;
- clarification behavior;
- abstention behavior.

Do not cite these results as evidence that a VLA model performs well or poorly. A T-RO-ready experiment still requires a real simulator/model policy run.
