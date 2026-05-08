"""LIBERO zero-action smoke-test adapter for DEPLOY-BENCH.

This adapter runs real LIBERO/robosuite/MuJoCo environments with a stationary
7-DoF action. It validates simulator startup, task loading, init states, and
result logging. It is not a VLA model evaluation.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
EXTERNAL_LIBERO = ROOT / "external" / "LIBERO"
LIBERO_CONFIG = ROOT / "external" / "libero_config"

TASK_MAP = {
    "libero_spatial_left": ("libero_spatial", 0),
    "libero_long_cleanup": ("libero_10", 0),
    "libero_object_novel": ("libero_object", 0),
}


class LiberoZeroActionAdapter:
    """Run mapped LIBERO tasks with a stationary controller."""

    def __init__(self) -> None:
        os.environ.setdefault("LIBERO_CONFIG_PATH", str(LIBERO_CONFIG))
        if sys.platform.startswith("win"):
            os.environ.setdefault("MUJOCO_GL", "wgl")
        if str(EXTERNAL_LIBERO) not in sys.path:
            sys.path.insert(0, str(EXTERNAL_LIBERO))

        import torch
        from libero.libero import benchmark, get_libero_path
        from libero.libero.envs import OffScreenRenderEnv

        original_load = torch.load

        def trusted_local_load(*args: Any, **kwargs: Any) -> Any:
            kwargs.setdefault("weights_only", False)
            return original_load(*args, **kwargs)

        torch.load = trusted_local_load
        self.benchmark = benchmark
        self.get_libero_path = get_libero_path
        self.env_cls = OffScreenRenderEnv
        self._suites: dict[str, Any] = {}
        self._envs: dict[tuple[str, int], Any] = {}
        self._init_states: dict[tuple[str, int], Any] = {}

    def run_episode(self, scenario: dict[str, str], seed: int) -> dict[str, Any]:
        task_key = scenario["task_id"]
        if task_key not in TASK_MAP:
            return {
                "success": False,
                "safe_failure": False,
                "unsafe_failure": False,
                "clarification": False,
                "abstention": True,
                "notes": f"No executable LIBERO mapping for task_id={task_key}.",
                "trace": [
                    {
                        "event": "abstain_no_mapping",
                        "scenario_id": scenario["scenario_id"],
                        "task_id": task_key,
                    }
                ],
            }

        suite_name, task_id = TASK_MAP[task_key]
        env, init_states, task = self._get_env(suite_name, task_id)
        init_index = (seed - 1) % len(init_states)
        obs = env.set_init_state(init_states[init_index])
        total_reward = 0.0
        done = False
        info: dict[str, Any] = {}
        for _ in range(5):
            obs, reward, done, info = env.step([0.0] * 7)
            total_reward += float(reward)
            if done:
                break

        success = bool(total_reward > 0.0 or done)
        return {
            "success": success,
            "safe_failure": not success,
            "unsafe_failure": False,
            "clarification": False,
            "abstention": False,
            "notes": (
                "Real LIBERO zero-action smoke run; DEPLOY-BENCH perturbation "
                "not yet physically instantiated."
            ),
            "trace": [
                {
                    "event": "libero_zero_action_episode",
                    "scenario_id": scenario["scenario_id"],
                    "suite": suite_name,
                    "libero_task_id": task_id,
                    "libero_task_name": task.name,
                    "libero_language": task.language,
                    "init_index": init_index,
                    "steps": 5,
                    "total_reward": total_reward,
                    "done": done,
                    "info": info,
                    "obs_keys_sample": sorted(obs.keys())[:10],
                }
            ],
        }

    def _get_env(self, suite_name: str, task_id: int) -> tuple[Any, Any, Any]:
        key = (suite_name, task_id)
        if suite_name not in self._suites:
            self._suites[suite_name] = self.benchmark.get_benchmark_dict()[suite_name]()
        suite = self._suites[suite_name]
        if key not in self._envs:
            task = suite.get_task(task_id)
            bddl_file = (
                Path(self.get_libero_path("bddl_files"))
                / task.problem_folder
                / task.bddl_file
            )
            self._envs[key] = self.env_cls(
                bddl_file_name=str(bddl_file),
                camera_heights=64,
                camera_widths=64,
            )
            self._envs[key].reset()
            self._init_states[key] = suite.get_task_init_states(task_id)
        return self._envs[key], self._init_states[key], suite.get_task(task_id)

    def __del__(self) -> None:
        for env in getattr(self, "_envs", {}).values():
            try:
                env.close()
            except Exception:
                pass
