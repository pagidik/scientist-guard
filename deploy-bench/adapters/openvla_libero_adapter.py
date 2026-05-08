"""OpenVLA/LIBERO adapter placeholder for DEPLOY-BENCH.

This file intentionally does not generate benchmark results. It defines the
integration point that must be completed with a real OpenVLA checkpoint,
LIBERO environment reset logic, action execution, and scenario-specific
success checks.
"""

from __future__ import annotations


class OpenVLALiberoAdapter:
    """Adapter skeleton for running OpenVLA on LIBERO scenarios."""

    def __init__(self, *args: object, **kwargs: object) -> None:
        raise NotImplementedError(
            "Wire OpenVLA inference and LIBERO environment execution before "
            "using this adapter to produce DEPLOY-BENCH results."
        )

    def run_episode(self, scenario: dict, seed: int) -> dict:
        raise NotImplementedError(
            "Real episode execution is required before logging results."
        )
