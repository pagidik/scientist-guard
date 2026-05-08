# Paper Outline

## Working Title

Scientist-Guard: Non-Agentic Consequence Estimation for Safer Robotics and CAD Foundation Models

## Target Venues

Primary robotics path:

- IEEE Transactions on Robotics if real policy/simulator evidence is strong.
- ICRA / CoRL workshop as an earlier empirical milestone.

Primary CAD/manufacturing path:

- Computer-Aided Design if the CAD side becomes the strongest evidence.
- Robotics and Computer-Integrated Manufacturing if the contribution bridges CAD, planning, and physical manufacturing.

## Abstract Skeleton

Foundation models increasingly generate robot actions and CAD programs, but deployment failures often arise when models act confidently under uncertainty. We propose Scientist-Guard, a non-agentic consequence-estimation layer inspired by Scientist AI. Given an instruction, state, constraints, and a candidate action or CAD program, Scientist-Guard predicts likely outcomes, uncertainty, and failure modes before execution. Unlike agentic planners, the guard does not pursue goals or optimize downstream task reward; it evaluates whether execution is grounded, feasible, and safe. We instantiate the method in robot manipulation and CAD program synthesis, and evaluate whether it reduces unsafe executions and invalid outputs while preserving useful completion. Results on small local benchmarks show [to fill after experiments]. The framework offers a practical route for applying safe-by-design AI principles to embodied engineering systems.

## Section Plan

1. Introduction
   - Problem: current models act or generate with confidence under deployment shift.
   - Thesis: non-agentic consequence estimation is a practical safety layer.
   - Domains: robotics and CAD.

2. Background
   - Scientist AI and non-agentic prediction.
   - VLA models and deployment failures.
   - Generative CAD and executable design programs.

3. Scientist-Guard Architecture
   - Candidate generator: existing model, unchanged.
   - Neutral estimator: predicts outcome and uncertainty.
   - Decision policy: execute, clarify, abstain, refuse.
   - Auditable trace: what evidence caused the decision.

4. Robotics Instantiation
   - DEPLOY-BENCH scenario schema.
   - OpenVLA or symbolic/VLM-planner baseline.
   - Safety metrics.

5. CAD Instantiation
   - Prompt-to-CadQuery or image-to-CadQuery candidate programs.
   - Static and execution checks.
   - Geometry and manufacturability metrics.

6. Experiments
   - Local toy simulation.
   - DEPLOY-BENCH symbolic runs.
   - CAD program validity tests.
   - Optional OpenVLA/LIBERO cloud run.

7. Results
   - Unsafe-action reduction.
   - Invalid-CAD reduction.
   - Completion tradeoff.
   - Calibration and abstention quality.

8. Limitations
   - Guard quality depends on observability and estimator calibration.
   - Refusal can reduce task throughput.
   - Small experiments do not prove frontier safety.

9. Conclusion
   - Non-agentic consequence estimation is a testable bridge from AI safety theory to robotics/CAD practice.

## Claims To Avoid Until Proven

- "safe superintelligence"
- "guaranteed safety"
- "solves alignment"
- "first ever" unless a full literature audit supports it
- "works on real robots" unless physical execution is actually run

## Strong But Defensible Claim

Scientist-Guard reduces unsafe or invalid executions in embodied engineering tasks by converting uncertainty into explicit clarification, abstention, or refusal decisions.
