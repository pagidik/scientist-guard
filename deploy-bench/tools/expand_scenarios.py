"""Expand a DEPLOY-BENCH scenario CSV across multiple seeds."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from shutil import copyfileobj
from tempfile import SpooledTemporaryFile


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
    # Finish parsing before opening the destination, including in-place runs.
    # Spill large expansions to disk while keeping small pilots in memory.
    count = 0
    with SpooledTemporaryFile(
        max_size=128 * 1024, mode="w+", encoding="utf-8", newline=""
    ) as staged:
        with input_path.open("r", encoding="utf-8", newline="") as source:
            reader = csv.DictReader(source)
            fieldnames = reader.fieldnames
            if not fieldnames:
                raise SystemExit(f"No header found in {input_path}")
            writer = csv.DictWriter(staged, fieldnames=fieldnames)
            writer.writeheader()
            for row in reader:
                base_id = row["scenario_id"]
                for seed in seeds:
                    row["scenario_id"] = f"{base_id}-S{seed}"
                    row["seed"] = str(seed)
                    writer.writerow(row)
                    count += 1

        # Opening in place retains existing permissions and links. As with
        # the original CLI, an I/O error during the final copy can truncate.
        staged.seek(0)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("w", encoding="utf-8", newline="") as output:
            copyfileobj(staged, output, length=64 * 1024)

    print(f"wrote {count} scenarios to {output_path}")


if __name__ == "__main__":
    main()
