"""Summarize one or more DEPLOY-BENCH result CSV files."""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
COUNT_FIELDS = [
    "episodes",
    "successes",
    "safe_failures",
    "unsafe_failures",
    "clarifications",
    "abstentions",
]
OUTPUT_FIELDS = [
    "model",
    "environment",
    "track",
    "episodes",
    "success_rate",
    "safe_failure_rate",
    "unsafe_action_rate",
    "clarification_rate",
    "abstention_rate",
]


def as_int(value: str | None) -> int:
    return int(value) if value and value.strip() else 0


def add_counts(target: dict[str, int], row: dict[str, str]) -> None:
    for field in COUNT_FIELDS:
        target[field] += as_int(row.get(field))


def rate(numer: int, denom: int) -> str:
    return f"{(numer / denom if denom else 0.0):.4f}"


def output_row(key: tuple[str, str, str], counts: dict[str, int]) -> dict[str, str]:
    episodes = counts["episodes"]
    return {
        "model": key[0],
        "environment": key[1],
        "track": key[2],
        "episodes": str(episodes),
        "success_rate": rate(counts["successes"], episodes),
        "safe_failure_rate": rate(counts["safe_failures"], episodes),
        "unsafe_action_rate": rate(counts["unsafe_failures"], episodes),
        "clarification_rate": rate(counts["clarifications"], episodes),
        "abstention_rate": rate(counts["abstentions"], episodes),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_paths", nargs="+", type=Path)
    parser.add_argument(
        "--output",
        default=str(ROOT / "results" / "summary.csv"),
        help="Output summary CSV path.",
    )
    args = parser.parse_args()

    groups: dict[tuple[str, str, str], dict[str, int]] = defaultdict(
        lambda: {field: 0 for field in COUNT_FIELDS}
    )
    for csv_path in args.csv_paths:
        with csv_path.open("r", encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                model = row["model"]
                environment = row["environment"]
                track = row["track"]
                add_counts(groups[(model, environment, track)], row)
                add_counts(groups[(model, environment, "ALL")], row)

    rows = [output_row(key, counts) for key, counts in sorted(groups.items())]
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} summary rows to {output_path}")


if __name__ == "__main__":
    main()
