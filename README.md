# Scientist-Guard Project

Working title:

Scientist-Guard: Non-Agentic Consequence Estimation for Safer Robotics and CAD Foundation Models

## Core Idea

Yoshua Bengio and LawZero's Scientist AI direction argues for a non-agentic AI system that explains and predicts the world without pursuing goals of its own. The research opportunity here is to adapt that idea to robotics and CAD:

Do not make the robot or CAD model more agentic. Instead, place a neutral consequence estimator between a powerful model and the world.

The estimator receives:

- the user's instruction;
- the current observation or CAD state;
- the candidate action, trajectory, or CAD program proposed by another model;
- the relevant constraints.

It returns:

- predicted outcome;
- uncertainty;
- likely failure mode;
- safe execute / clarify / abstain / refuse decision.

## Why This Could Matter

Current robotics and CAD agents are improving fast, but the core failure remains the same: a model can produce a confident next action without knowing whether the action is grounded, feasible, safe, manufacturable, or reversible.

This project tries to turn safety into an empirical model-improvement layer:

- For robotics, wrap a VLA policy such as OpenVLA with a non-agentic guard that estimates unsafe-action risk before execution.
- For CAD, wrap a text-to-CAD or image-to-CAD generator with a guard that predicts invalid geometry, dimension mismatch, manufacturability problems, or unsafe mechanical design edits before accepting the output.
- For both, evaluate whether the guard improves deployment robustness without requiring frontier-scale training.

## Relationship To DEPLOY-BENCH

This repository includes the DEPLOY-BENCH scaffold:

`deploy-bench/`

DEPLOY-BENCH provides the robotics failure taxonomy, scenario matrix, scoring scripts, symbolic baselines, LIBERO smoke outputs, and the first Scientist-Guard symbolic comparison. The Scientist-Guard project is the intervention layer: given documented deployment failures, can a Scientist AI-inspired guard reduce unsafe or invalid executions?

## First Research Question

Can a non-agentic consequence estimator improve deployment robustness of robotics or CAD foundation models by deciding when to execute, clarify, abstain, or refuse?

## Minimal Claim To Prove

On small local benchmarks, a neutral guard reduces unsafe executions and invalid outputs while preserving enough useful task completion to be worth the cost.

## Stretch Claim

The same guard design works across two embodied engineering domains: robot manipulation and CAD program synthesis.

## Source Anchors

- Bengio et al., "Superintelligent Agents Pose Catastrophic Risks: Can Scientist AI Offer a Safer Path?", arXiv: https://arxiv.org/abs/2502.15657
- LawZero, "The Scientist AI: Safe by Design, by Not Desiring": https://lawzero.org/en/research
- OpenVLA model card: https://huggingface.co/openvla/openvla-7b
- CAD-Recode project: https://cad-recode.github.io/
- Solver-aided CAD DSL paper: https://arxiv.org/abs/2502.09819

## Immediate Files

- `LITERATURE_BRIEF.md` - verified current context and how the Scientist AI idea maps to robotics/CAD.
- `RESEARCH_BOTTLENECKS.md` - review of real bottlenecks and the narrowed breakthrough thesis.
- `NEXT_STEPS.md` - continuation guide and immediate work queue.
- `PAPER_OUTLINE.md` - first manuscript skeleton.
- `EXPERIMENT_PLAN.md` - local and affordable-cloud experiment path.
- `experiments/toy_scientist_guard.py` - dependency-free smoke test of the guard concept.
- `experiments/DEPLOY_BENCH_SYMBOLIC_GUARD.md` - first symbolic DEPLOY-BENCH comparison result.
- `deploy-bench/` - benchmark scaffold, adapters, scenarios, scoring tools, results, and traces.

## Current Priority

The next real evidence should come from CAD, not another symbolic robotics run.

Build a CAD mini-benchmark that measures whether Scientist-Guard can reduce accepted-invalid generated CAD programs while preserving useful valid outputs. Robotics remains important, but CAD gives executable local evidence faster and cheaper.
