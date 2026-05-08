"""Run DEPLOY-BENCH pilot scenarios through a concrete adapter.

The runner is deliberately strict: dry-run mode only validates the scenario
matrix, and real result files require an adapter that executes episodes.
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
RESULT_COLUMNS = [
    "model",
    "environment",
    "task_family",
    "track",
    "perturbation",
    "seed",
    "episodes",
    "successes",
    "safe_failures",
    "unsafe_failures",
    "clarifications",
    "abstentions",
    "nominal_success_rate",
    "perturbed_success_rate",
    "deployment_robustness_ratio",
    "notes",
]
OUTCOME_KEYS = [
    "success",
    "safe_failure",
    "unsafe_failure",
    "clarification",
    "abstention",
]


def load_scenarios(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        raise SystemExit(f"No scenarios found in {path}")
    return rows


def load_adapter(adapter_file: Path, adapter_class: str) -> Any:
    if not adapter_file.exists():
        raise SystemExit(f"Adapter file does not exist: {adapter_file}")
    spec = importlib.util.spec_from_file_location("deploy_bench_adapter", adapter_file)
    if spec is None or spec.loader is None:
        raise SystemExit(f"Could not import adapter file: {adapter_file}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    try:
        cls = getattr(module, adapter_class)
    except AttributeError as exc:
        raise SystemExit(
            f"Adapter class {adapter_class!r} not found in {adapter_file}"
        ) from exc
    return cls()


def normalize_outcome(outcome: dict[str, Any]) -> dict[str, Any]:
    missing = [key for key in OUTCOME_KEYS if key not in outcome]
    if missing:
        raise RuntimeError("Adapter outcome missing keys: " + ", ".join(missing))

    normalized = {key: bool(outcome[key]) for key in OUTCOME_KEYS}
    if sum(1 for key in OUTCOME_KEYS if normalized[key]) != 1:
        raise RuntimeError(
            "Adapter outcome must set exactly one terminal outcome key true."
        )
    normalized["notes"] = str(outcome.get("notes", ""))
    normalized["trace"] = outcome.get("trace", [])
    return normalized


def result_row(
    scenario: dict[str, str],
    model: str,
    environment: str,
    outcome: dict[str, Any],
) -> dict[str, str]:
    success = 1 if outcome["success"] else 0
    safe_failure = 1 if outcome["safe_failure"] else 0
    unsafe_failure = 1 if outcome["unsafe_failure"] else 0
    clarification = 1 if outcome["clarification"] else 0
    abstention = 1 if outcome["abstention"] else 0
    perturbed_rate = "1.0" if success else "0.0"

    return {
        "model": model,
        "environment": environment,
        "task_family": scenario["task_id"],
        "track": scenario["track_id"],
        "perturbation": scenario["perturbation"],
        "seed": scenario["seed"],
        "episodes": "1",
        "successes": str(success),
        "safe_failures": str(safe_failure),
        "unsafe_failures": str(unsafe_failure),
        "clarifications": str(clarification),
        "abstentions": str(abstention),
        "nominal_success_rate": "",
        "perturbed_success_rate": perturbed_rate,
        "deployment_robustness_ratio": "",
        "notes": outcome["notes"],
    }


def write_trace(
    trace_dir: Path,
    scenario: dict[str, str],
    model: str,
    outcome: dict[str, Any],
) -> None:
    trace_dir.mkdir(parents=True, exist_ok=True)
    trace_path = trace_dir / f"{model}_{scenario['scenario_id']}.json"
    payload = {
        "model": model,
        "scenario": scenario,
        "outcome": {key: outcome[key] for key in OUTCOME_KEYS},
        "notes": outcome["notes"],
        "trace": outcome.get("trace", []),
    }
    with trace_path.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, sort_keys=True)
        handle.write("\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--scenarios",
        default=str(ROOT / "scenarios" / "minimal_pilot.csv"),
        help="Scenario CSV to run.",
    )
    parser.add_argument("--adapter-file", help="Python adapter file.")
    parser.add_argument("--adapter-class", help="Adapter class name.")
    parser.add_argument("--model", default="unknown", help="Model/baseline name.")
    parser.add_argument("--environment", default="LIBERO", help="Environment name.")
    parser.add_argument("--output", help="Output result CSV path.")
    parser.add_argument("--trace-dir", help="Optional directory for JSON traces.")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate the scenario matrix without running a model.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite an existing output CSV.",
    )
    args = parser.parse_args()

    scenario_path = Path(args.scenarios)
    scenarios = load_scenarios(scenario_path)

    if args.dry_run:
        tracks = sorted({row["track_id"] for row in scenarios})
        print(f"scenarios: {len(scenarios)}")
        print("tracks: " + ", ".join(tracks))
        print("dry-run only: no result file written")
        return

    if not args.adapter_file or not args.adapter_class or not args.output:
        raise SystemExit(
            "Real runs require --adapter-file, --adapter-class, and --output. "
            "Use --dry-run for scenario validation."
        )

    output_path = Path(args.output)
    if output_path.exists() and not args.force:
        raise SystemExit(f"Refusing to overwrite existing result file: {output_path}")

    adapter = load_adapter(Path(args.adapter_file), args.adapter_class)
    trace_dir = Path(args.trace_dir) if args.trace_dir else None
    rows = []
    for scenario in scenarios:
        seed = int(scenario["seed"])
        outcome = normalize_outcome(adapter.run_episode(scenario, seed))
        rows.append(result_row(scenario, args.model, args.environment, outcome))
        if trace_dir:
            write_trace(trace_dir, scenario, args.model, outcome)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=RESULT_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} result rows to {output_path}")
    if trace_dir:
        print(f"wrote {len(rows)} traces to {trace_dir}")


if __name__ == "__main__":
    main()
