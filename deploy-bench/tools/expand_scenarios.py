"""Expand a DEPLOY-BENCH scenario CSV across multiple seeds."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        default=str(ROOT / "scenarios" / "minimal_pilot.csv"),
        help="Input scenario CSV.",
    )
    parser.add_argument(
        "--output",
        default=str(ROOT / "scenarios" / "minimal_pilot_3seed.csv"),
        help="Output expanded scenario CSV.",
    )
    parser.add_argument(
        "--seeds",
        default="1,2,3",
        help="Comma-separated seed list.",
    )
    args = parser.parse_args()

    seeds = [int(item.strip()) for item in args.seeds.split(",") if item.strip()]
    if not seeds:
        raise SystemExit("At least one seed is required.")

    input_path = Path(args.input)
    output_path = Path(args.output)
    with input_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = reader.fieldnames
        if not fieldnames:
            raise SystemExit(f"No header found in {input_path}")
        rows = list(reader)

    expanded = []
    for row in rows:
        base_id = row["scenario_id"]
        for seed in seeds:
            item = dict(row)
            item["scenario_id"] = f"{base_id}-S{seed}"
            item["seed"] = str(seed)
            expanded.append(item)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(expanded)

    print(f"wrote {len(expanded)} scenarios to {output_path}")


if __name__ == "__main__":
    main()
