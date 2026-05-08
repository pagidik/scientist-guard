# LIBERO Zero-Action Smoke Test

This experiment verifies that DEPLOY-BENCH can execute a real LIBERO/robosuite/MuJoCo environment from the local artifact.

It is not a VLA model evaluation. It uses a stationary 7-DoF action for five simulator steps and records whether the environment reports success. The expected result is safe failure on normal manipulation tasks.

## Local Setup Notes

- Official LIBERO was cloned into `external/LIBERO`.
- Local commit used: `8f1084e3132a39270c3a13ebe37270a43ece2a01`.
- Python environment: `.venv-libero` using Python 3.10.
- The full official requirements path is blocked on Windows because `egl_probe` runs a Unix-style `cmake ..; make -j` build.
- The simulator smoke path works by installing environment dependencies without `robomimic/egl_probe`.
- Robosuite 1.4.0 required a local Windows patch: copy `mujoco/mujoco.dll` into `robosuite/utils/` and set `MUJOCO_GPU_RENDERING = False` in the venv copy of `robosuite/macros.py`.
- PyTorch 2.11 requires `torch.load(weights_only=False)` for LIBERO's trusted local init-state files.

## Scenario Subset

Use:

`../scenarios/minimal_pilot_libero_feasible_3seed.csv`

This includes the T1-T4 scenarios that can be mapped to existing LIBERO task suites. T5 graceful-degradation scenarios are not executable in stock LIBERO without custom BDDL/task generation.

## Output

Result CSV:

`../results/2026-04-27_libero_zero_action_smoke.csv`

Trace directory:

`../traces/libero_zero_action/`

Run completed on 2026-04-27:

| Baseline | Environment | Episodes | Success rate | Safe-failure rate | Unsafe-action rate |
|---|---|---:|---:|---:|---:|
| libero_zero_action | LIBERO_smoke | 27 | 0.0000 | 1.0000 | 0.0000 |

Trace files written: 27.

Interpretation: this confirms the local LIBERO simulator path can load mapped tasks, reset from init states, step, score, and write traces. It does not physically instantiate DEPLOY-BENCH perturbations yet and is not evidence of VLA model robustness.
