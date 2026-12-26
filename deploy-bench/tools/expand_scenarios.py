"""Expand a DEPLOY-BENCH scenario CSV across multiple seeds."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from tempfile import NamedTemporaryFile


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
    # Stage beside the destination so in-place expansion and late CSV errors
    # never truncate the input or publish a partial result.
    staged = None
    count = 0
    try:
        with input_path.open("r", encoding="utf-8", newline="") as source:
            reader = csv.DictReader(source)
            fieldnames = reader.fieldnames
            if not fieldnames:
                raise SystemExit(f"No header found in {input_path}")
            output_path.parent.mkdir(parents=True, exist_ok=True)
            with NamedTemporaryFile(
                "w", encoding="utf-8", newline="", dir=output_path.parent, delete=False
            ) as handle:
                staged = Path(handle.name)
                writer = csv.DictWriter(handle, fieldnames=fieldnames)
                writer.writeheader()
                for row in reader:
                    base_id = row["scenario_id"]
                    for seed in seeds:
                        row["scenario_id"] = f"{base_id}-S{seed}"
                        row["seed"] = str(seed)
                        writer.writerow(row)
                        count += 1
        staged.replace(output_path)
        staged = None
    finally:
        if staged is not None:
            staged.unlink(missing_ok=True)

    print(f"wrote {count} scenarios to {output_path}")


if __name__ == "__main__":
    main()
