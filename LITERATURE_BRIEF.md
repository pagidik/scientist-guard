# Literature Brief

Checked on: 2026-05-07

## Bengio / LawZero Direction

The latest LawZero featured publication I found is "The Scientist AI: Safe by Design, by Not Desiring", dated February 2026 on LawZero's research page. It presents Scientist AI as a non-agentic system that separates understanding from preference over outcomes. The core mechanism is a generator held accountable by a neutral estimator, with contextualization and consequence invariance as important ingredients.

The earlier arXiv paper "Superintelligent Agents Pose Catastrophic Risks: Can Scientist AI Offer a Safer Path?" was submitted in February 2025 and last revised on 2025-02-24. Its main argument is that agentic AI systems create risks through autonomous planning, goal pursuit, deception, and self-preservation incentives. The proposed safer building block is a non-agentic world model plus inference machine that predicts and explains observations with explicit uncertainty.

## Translation Into Robotics

Robotics makes the problem concrete because actions have physical consequences. A VLA model can be useful but still fail under:

- visual shift;
- ambiguous instructions;
- long-horizon compounding error;
- absent or novel objects;
- unsafe instructions;
- irreversible contact.

The Scientist-Guard contribution is not a new robot policy. It is a non-agentic evaluator wrapped around existing policies.

Candidate policy sources:

- OpenVLA: open VLA model trained on Open X-Embodiment data, with image plus language inputs and 7-DoF robot-action outputs.
- Existing local DEPLOY-BENCH symbolic and LIBERO smoke scaffolds.
- Future: GR00T-style humanoid models if the tooling and weights are practical.

## Translation Into CAD

CAD is a strong second domain because actions are executable programs, not just tokens. A CAD model can be checked after generation:

- Does the program run?
- Is the solid valid?
- Are dimensions close to the prompt?
- Are constraints satisfied?
- Is the result editable and manufacturable?
- Does an edit damage existing design intent?

Recent CAD directions make this practical:

- CAD-Recode maps point clouds to executable CadQuery code using a lightweight Qwen2-1.5B-based architecture and a large synthetic program dataset.
- Solver-aided CAD DSL work shows that LLMs struggle with procedural geometry and that moving spatial reasoning into a constraint solver can help.
- Text2CAD-style work shows demand for prompt-to-parametric-CAD, but professional design work needs verification, not just shape generation.

## Best Paper Angle

The most publishable angle is not "we built safe superintelligence." That would overclaim.

The defensible angle is:

Scientist AI principles can be operationalized as a non-agentic consequence-estimation layer for embodied engineering models, and this layer measurably reduces unsafe or invalid executions in robotics and CAD benchmarks.

## Working Contribution List

1. A domain-general Scientist-Guard architecture for consequence estimation over candidate actions/programs.
2. A robotics instantiation on DEPLOY-BENCH scenarios.
3. A CAD instantiation over executable CadQuery or FreeCAD-style programs.
4. Metrics that separate task success from safe deployment behavior.
5. Small-scale experiments runnable on local hardware, with optional cloud GPU extension.
