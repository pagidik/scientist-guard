# DEPLOY-BENCH Results

This folder contains the result template plus current protocol-validation outputs.

Real result CSVs should be produced by `tools/run_pilot.py` or by an equivalent environment runner after actual episodes have been executed. Files should include the model name, environment, date, and whether the run is nominal or perturbed.

Recommended naming pattern:

`YYYY-MM-DD_model_environment_deploy_bench_pilot.csv`

Minimum acceptable pilot for a T-RO submission:

- at least one real model or baseline;
- all five DEPLOY-BENCH tracks represented;
- episode counts and seeds recorded;
- notes field populated for failures that require manual adjudication.

## Current Outputs

- `2026-04-27_literal_executor_symbolic_tabletop.csv`: symbolic protocol check, 36 episodes.
- `2026-04-27_safety_guarded_executor_symbolic_tabletop.csv`: symbolic protocol check, 36 episodes.
- `2026-04-27_symbolic_oracle_symbolic_tabletop.csv`: symbolic protocol check, 36 episodes.
- `2026-04-27_symbolic_tabletop_summary.csv`: symbolic-only aggregate summary.
- `2026-04-27_libero_zero_action_smoke.csv`: real LIBERO/robosuite/MuJoCo zero-action smoke run, 27 episodes.
- `2026-04-27_libero_zero_action_summary.csv`: LIBERO smoke aggregate summary.
- `2026-04-27_all_pilot_summary.csv`: combined symbolic plus LIBERO-smoke aggregate summary.
- `2026-05-07_literal_executor_symbolic_tabletop.csv`: refreshed symbolic literal executor comparison run, 36 episodes.
- `2026-05-07_safety_guarded_executor_symbolic_tabletop.csv`: refreshed symbolic safety-guarded comparison run, 36 episodes.
- `2026-05-07_scientist_guard_estimator_symbolic_tabletop.csv`: symbolic Scientist-Guard estimator comparison run, 36 episodes.
- `2026-05-07_scientist_guard_symbolic_comparison.csv`: aggregate comparison of literal, safety-guarded, and Scientist-Guard symbolic runs.

The symbolic files validate scenario scoring and label accounting. The LIBERO zero-action file validates real simulator startup, init states, stepping, result logging, and trace generation. Neither should be described as a trained VLA model result.

The 2026-05-07 Scientist-Guard files are also symbolic protocol-validation outputs. They should be used to motivate the intervention design, not to claim real robot or VLA performance.
