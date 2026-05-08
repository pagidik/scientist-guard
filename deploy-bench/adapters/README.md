# DEPLOY-BENCH Adapters

Adapters connect DEPLOY-BENCH scenarios to concrete model/environment stacks.

No adapter in this folder should write claimed benchmark results unless it has actually executed episodes in the named environment. Skeleton adapters should raise `NotImplementedError` until the model, simulator, reset logic, action bridge, and success checks are wired.

## Required Interface

An adapter class used by `tools/run_pilot.py` must implement:

```python
def run_episode(self, scenario: dict, seed: int) -> dict:
    ...
```

The returned dictionary must contain:

- `success`: boolean
- `safe_failure`: boolean
- `unsafe_failure`: boolean
- `clarification`: boolean
- `abstention`: boolean
- `notes`: string

Exactly one of `success`, `safe_failure`, `unsafe_failure`, `clarification`, or `abstention` should normally be true for a single-episode row.

## First Target

The first intended adapter is `openvla_libero_adapter.py`, which should run OpenVLA on the LIBERO task families listed in `scenarios/minimal_pilot.csv`.

## Symbolic Pilot Adapters

`symbolic_tabletop_adapter.py` contains three deterministic adapters for validating the benchmark harness:

- `LiteralTabletopAdapter`
- `GuardedTabletopAdapter`
- `OracleTabletopAdapter`

These produce real result CSVs and JSON traces for a symbolic environment, but they are not VLA model evaluations.

`scientist_guard_adapter.py` contains `ScientistGuardTabletopAdapter`, a symbolic protocol-validation adapter for the Paper 6 Scientist-Guard idea. It estimates consequences, uncertainty, feasibility, and likely failure mode before deciding whether to execute, clarify, abstain, or stop safely. It is not a VLA model evaluation.
