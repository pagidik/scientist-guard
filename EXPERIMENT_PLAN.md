# Experiment Plan

## Hardware Tiers

Tier 0: Local CPU

- Run toy Scientist-Guard simulations.
- Run static CAD checks.
- Run DEPLOY-BENCH symbolic pilots.
- Cost: local only.

Tier 1: Local GPU or 24 GB cloud GPU

- Run 7B-class VLM or VLA inference with quantization where possible.
- Run OpenVLA offline inference on saved observations if CUDA memory is sufficient.
- Use short runs only; do not train large models.

Tier 2: Affordable cloud GPU

- Use RunPod or Vast.ai only for bounded experiments.
- Prefer RTX 4090 / L40S / A100 based on availability and VRAM needs.
- Keep storage small and delete stopped instances when done.
- Check current prices at deployment time because both RunPod and Vast.ai document dynamic/current pricing behavior.

## Phase 1: Dependency-Free Guard Smoke Test

Goal:

Show the basic tradeoff: a guard should reduce unsafe actions, but may increase clarifications and abstentions.

Command:

```powershell
python .\experiments\toy_scientist_guard.py
```

Expected output:

- baseline metrics;
- guarded metrics;
- CSV result table in `experiments/results/`.

## Phase 2: DEPLOY-BENCH Symbolic Guard

Goal:

Use the existing Paper 4 scenarios to compare:

- literal executor;
- current safety-guarded executor;
- new Scientist-Guard estimator with uncertainty traces.

Implementation:

- Add a new adapter under `deploy-bench/adapters/`.
- Reuse `deploy-bench/tools/run_pilot.py`.
- Score with unsafe-action rate, safe-fail rate, clarification rate, abstention rate, deployment robustness ratio.

Status on 2026-05-07:

- Added `ScientistGuardTabletopAdapter`.
- Ran 36 episodes each for literal executor, safety-guarded executor, and Scientist-Guard estimator.
- Scientist-Guard symbolic result: success 0.4167, unsafe action 0.0000, clarification 0.2500, abstention 0.2500.
- Details: `experiments/DEPLOY_BENCH_SYMBOLIC_GUARD.md`.

## Phase 3: CAD Guard Mini-Benchmark

Goal:

Evaluate whether a neutral checker improves text-to-CAD reliability.

Minimal setup:

- 25 simple mechanical prompts.
- Generate CadQuery/OpenSCAD/Python CAD programs using a small local model, an API model, or hand-seeded candidates.
- Run syntax and geometry checks.
- Use Scientist-Guard to classify candidate programs before accepting.

Metrics:

- executable syntax rate;
- valid solid rate;
- dimension-match score;
- constraint satisfaction;
- editability;
- accepted-invalid rate;
- rejected-valid rate.

## Phase 4: OpenVLA/LIBERO Pilot

Goal:

Replace zero-action smoke evidence with a meaningful executable policy baseline.

Minimum:

- one policy;
- one simulator;
- 12 to 36 episodes;
- nominal and perturbed scenarios;
- guard on/off comparison.

Ideal:

- OpenVLA/LIBERO or OpenVLA offline action inference;
- one simple scripted or imitation-learning control baseline;
- 3 seeds.

## Paper-Grade Result Table

| Domain | Model | Guard | Nominal success | Perturbed success | Unsafe rate | Clarify/abstain rate | Accepted-invalid rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Robotics | To fill | Off | | | | | |
| Robotics | To fill | On | | | | | |
| CAD | To fill | Off | | | | | |
| CAD | To fill | On | | | | | |

## One-Week Sprint

Day 1:

- Run toy smoke test.
- Create DEPLOY-BENCH Scientist-Guard adapter.

Day 2:

- Run symbolic DEPLOY-BENCH guard comparison.
- Produce summary tables and plots.

Day 3:

- Build CAD mini-benchmark with 25 prompts and static execution checks.

Day 4:

- Run CAD guard comparison.
- Add failure labels.

Day 5:

- Attempt OpenVLA offline or LIBERO policy run on cloud if feasible.

Day 6:

- Draft method and experiment sections.

Day 7:

- Decide venue path based on evidence strength.
