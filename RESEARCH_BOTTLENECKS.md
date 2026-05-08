# Research Bottleneck Review

Updated: 2026-05-07

## Executive Verdict

The current Scientist-Guard direction is promising, but the paper should not be framed as "safe superintelligence." That is too broad and too easy to overclaim.

The sharper research problem is:

**Foundation models can generate robot actions and CAD programs faster than they can verify whether those outputs are grounded, feasible, safe, editable, or aligned with engineering intent.**

Scientist-Guard should be positioned as a **non-agentic consequence estimator** that sits between a generator and execution.

It asks:

- What is likely to happen if this action/program is executed?
- How uncertain is that prediction?
- Which failure mode is most likely?
- Should the system execute, clarify, abstain, or refuse?

## Current Plan Review

The current plan has the right architecture:

- keep the generator unchanged;
- add a neutral estimator;
- make the estimator auditable;
- measure unsafe or invalid execution reduction.

The weak part is evidence. Symbolic DEPLOY-BENCH results are useful for validating the idea, but they are not enough for a strong robotics or CAD paper. The next phase must move from symbolic outputs to executable artifacts.

## Real Bottlenecks Waiting For A Useful Breakthrough

### 1. CAD Design-Intent Failure

This is the highest-return path.

Current text-to-CAD and image-to-CAD models increasingly produce executable-looking code, but the hard unsolved problem is whether the result preserves:

- dimensions;
- constraints;
- editability;
- manufacturability;
- design intent after edits.

This is a natural fit for Scientist-Guard because CAD outputs can be executed and checked locally. The guard can predict whether a generated CadQuery or FreeCAD-style program should be accepted before it becomes part of a design workflow.

Best paper angle:

**Non-agentic consequence estimation for design-intent preservation in generated CAD programs.**

### 2. Robotics Good-Intent / Bad-Execution Failure

Recent VLA models can understand high-level language intent but still fail when perception, coordinates, action precision, or recovery behavior changes. That creates a gap between semantic understanding and safe execution.

Scientist-Guard fits this gap because it does not need to be a better policy. It can predict whether the proposed action is unsafe, infeasible, ambiguous, or too uncertain to execute.

Best paper angle:

**Pre-execution risk estimation for VLA actions under deployment perturbations.**

### 3. Deployment Robustness Under Perturbation

Robotics models are fragile under lighting shifts, camera changes, novel objects, missing objects, long-horizon tasks, and unsafe instructions. Most work tries to train a more robust policy. The cheaper and publishable angle is to add a guard layer that reduces unsafe executions without retraining the whole model.

Best paper angle:

**A guard that trades small completion loss for large unsafe-action reduction.**

### 4. Accepted-Invalid Rate In Generated Engineering Artifacts

CAD and robotics both need a metric beyond task success:

- accepted-invalid rate: invalid output accepted by the system;
- rejected-valid rate: valid output blocked unnecessarily;
- calibrated abstention: refusal or clarification happens when uncertainty is high;
- safe completion: the system succeeds without unsafe contact or invalid geometry.

This metric family could become a contribution by itself.

## Recommended Thesis

Use this exact thesis:

**Scientist-Guard operationalizes Scientist AI principles as a non-agentic consequence-estimation layer for embodied engineering models, reducing unsafe robot actions and invalid CAD outputs while preserving useful completion.**

Avoid these claims until much stronger evidence exists:

- safe superintelligence;
- solves alignment;
- guaranteed safety;
- works on real robots;
- first systematic solution.

## Best Immediate Research Path

### Phase A: CAD Mini-Benchmark

Build a real executable benchmark first because it is cheap, local, and hard to fake.

Minimum:

- 50 CAD prompts;
- 2-3 candidate generators or seeded candidate sets;
- executable CadQuery programs;
- static syntax check;
- kernel execution check;
- valid-solid check;
- rough dimension/constraint checks;
- guard decision: accept, clarify, reject.

Primary metrics:

- syntax pass rate;
- valid solid rate;
- accepted-invalid rate;
- rejected-valid rate;
- dimension/constraint error;
- clarification quality.

### Phase B: DEPLOY-BENCH Real Policy Bridge

Keep the existing symbolic results, but do not make them the main evidence.

Next robotics evidence should use one executable baseline:

- LIBERO scripted or imitation baseline;
- OpenVLA action inference if compute is available;
- VLM planner plus scripted controller if full VLA is blocked.

Primary metrics:

- unsafe-action rate;
- success rate;
- safe-failure rate;
- clarification/abstention rate;
- deployment robustness ratio.

### Phase C: Paper Draft

Write the paper around two domain instantiations:

1. CAD: executable-program consequence estimation.
2. Robotics: pre-execution VLA action risk estimation.

The paper does not need to beat frontier models. It needs to show that generation quality and deployment trust are separable, and that a neutral estimator improves the trust layer.

## Source Anchors

- Bengio et al., "Superintelligent Agents Pose Catastrophic Risks: Can Scientist AI Offer a Safer Path?", arXiv: https://arxiv.org/abs/2502.15657
- LawZero, "The Scientist AI: Safe by Design, by Not Desiring": https://lawzero.org/en/research
- OpenVLA: https://arxiv.org/abs/2406.09246
- CAD-Recode: https://cad-recode.github.io/
- Solver-aided CAD DSL: https://arxiv.org/abs/2502.09819
- Design-intent CAD alignment: https://arxiv.org/abs/2504.13178
- CAD-Coder: https://arxiv.org/abs/2505.14646
- CAD Arena: https://cadarena.dev/
