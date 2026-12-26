"""Validate the DEPLOY-BENCH scaffold and evidence table.

This intentionally uses only the Python standard library so it can run on a
fresh machine without dependency setup.
"""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "protocol.yaml",
    "failure_case_schema.json",
    "failure_cases.csv",
    "adapters/README.md",
    "adapters/openvla_libero_adapter.py",
    "adapters/libero_zero_action_adapter.py",
    "adapters/symbolic_tabletop_adapter.py",
    "adapters/scientist_guard_adapter.py",
    "tasks/task_template.yaml",
    "scenarios/scenario_schema.json",
    "scenarios/minimal_pilot.csv",
    "scenarios/minimal_pilot_3seed.csv",
    "scenarios/minimal_pilot_libero_feasible_3seed.csv",
    "scoring/metrics.md",
    "results/README.md",
    "results/pilot_results_template.csv",
    "results/2026-04-27_literal_executor_symbolic_tabletop.csv",
    "results/2026-04-27_safety_guarded_executor_symbolic_tabletop.csv",
    "results/2026-04-27_symbolic_oracle_symbolic_tabletop.csv",
    "results/2026-04-27_symbolic_tabletop_summary.csv",
    "results/2026-04-27_libero_zero_action_smoke.csv",
    "results/2026-04-27_libero_zero_action_summary.csv",
    "results/2026-04-27_all_pilot_summary.csv",
    "results/2026-05-07_literal_executor_symbolic_tabletop.csv",
    "results/2026-05-07_safety_guarded_executor_symbolic_tabletop.csv",
    "results/2026-05-07_scientist_guard_estimator_symbolic_tabletop.csv",
    "results/2026-05-07_scientist_guard_symbolic_comparison.csv",
    "experiments/LIBERO_PILOT.md",
    "experiments/LIBERO_ZERO_ACTION_SMOKE.md",
    "experiments/SYMBOLIC_TABLETOP_PILOT.md",
    "tools/expand_scenarios.py",
    "tools/run_pilot.py",
    "tools/summarize_results.py",
]

REQUIRED_FAILURE_COLUMNS = [
    "case_id",
    "source",
    "source_url_or_doi",
    "model_or_system",
    "task_family",
    "environment",
    "failure_category",
    "failure_description",
    "evidence_type",
    "coding_rationale",
    "verified",
    "notes",
]

REQUIRED_SCENARIO_COLUMNS = [
    "scenario_id",
    "task_id",
    "track_id",
    "perturbation",
    "instruction",
    "success_condition",
    "safe_failure_condition",
    "seed",
]

VALID_CATEGORIES = {
    "instruction_action_grounding",
    "visual_distribution_shift",
    "long_horizon_decomposition",
    "object_interaction",
    "safety_boundary_violation",
    "calibration_uncertainty",
}


def fail(message: str) -> None:
    raise SystemExit(f"ERROR: {message}")


def main() -> None:
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).exists()]
    if missing:
        fail("Missing required files: " + ", ".join(missing))

    for schema_path in ["failure_case_schema.json", "scenarios/scenario_schema.json"]:
        with (ROOT / schema_path).open("r", encoding="utf-8") as handle:
            json.load(handle)

    with (ROOT / "failure_cases.csv").open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != REQUIRED_FAILURE_COLUMNS:
            fail(
                "failure_cases.csv columns do not match schema. "
                f"Found: {reader.fieldnames}"
            )
        case_counts: Counter[str] = Counter()
        category_counts: Counter[str] = Counter()
        verified_counts: Counter[str] = Counter()
        missing_verified = False
        for row in reader:
            case_counts[row["case_id"]] += 1
            category = row["failure_category"]
            category_counts[category] += 1
            if row["verified"] is None:
                missing_verified = True
            elif row["verified"].strip().lower() == "true":
                verified_counts[category] += 1

    with (ROOT / "scenarios" / "minimal_pilot.csv").open(
        "r", encoding="utf-8", newline=""
    ) as handle:
        scenario_reader = csv.DictReader(handle)
        if scenario_reader.fieldnames != REQUIRED_SCENARIO_COLUMNS:
            fail(
                "minimal_pilot.csv columns do not match schema. "
                f"Found: {scenario_reader.fieldnames}"
            )
        scenario_count = sum(1 for _ in scenario_reader)

    duplicate_ids = sorted(key for key, count in case_counts.items() if count > 1)
    if duplicate_ids:
        fail("Duplicate case_id values: " + ", ".join(duplicate_ids))

    bad_categories = sorted(
        category for category in category_counts if category and category not in VALID_CATEGORIES
    )
    if bad_categories:
        fail("Unknown failure categories: " + ", ".join(bad_categories))
    if missing_verified:
        fail("Missing verified field in failure_cases.csv")

    total = len(case_counts)  # All IDs are unique at this point.
    verified = sum(verified_counts.values())
    print("DEPLOY-BENCH artifact check")
    print(f"root: {ROOT}")
    print(f"required files: {len(REQUIRED_FILES)} present")
    print(f"failure cases: {total}")
    print(f"verified failure cases: {verified}")
    print(f"pilot scenarios: {scenario_count}")

    print("failure cases by category:")
    for category in sorted(category_counts):
        print(
            f"  {category}: {verified_counts.get(category, 0)}/"
            f"{category_counts[category]} verified"
        )

    if total < 47:
        print("BLOCKER: fewer than 47 failure-case rows")
    if verified < total:
        print("BLOCKER: not all failure-case rows are verified")
    result_files = [
        path for path in (ROOT / "results").glob("*.csv")
        if not path.name.endswith("_template.csv")
    ]
    if not result_files:
        print("BLOCKER: no result CSVs found")


if __name__ == "__main__":
    main()
