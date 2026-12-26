import csv
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from tools import validate_artifact as check


class ArtifactTests(unittest.TestCase):
    def validate(self, rows):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "failure_cases.csv"
            with path.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, check.REQUIRED_FAILURE_COLUMNS)
                writer.writeheader()
                for key, category, verified in rows:
                    writer.writerow(dict(case_id=key, failure_category=category, verified=verified))
            original = Path.open

            def read(file, *args, **kwargs):
                return original(path if file.name == path.name else file, *args, **kwargs)

            with patch.object(Path, "open", read), redirect_stdout(io.StringIO()) as out:
                check.main()
            return out.getvalue()

    def test_duplicate_ids_sorted_before_category_errors(self):
        with self.assertRaisesRegex(SystemExit, "Duplicate case_id values: a, z$"):
            self.validate([(key, "bad", "false") for key in "zazaa"])

    def test_bad_categories_deduplicated(self):
        with self.assertRaisesRegex(SystemExit, "Unknown failure categories: a, z$"):
            self.validate([(str(i), category, "") for i, category in enumerate("zaz")])

    def test_counts_and_blockers(self):
        out = self.validate([("a", "object_interaction", " TRUE "), ("b", "object_interaction", "")])
        self.assertIn("object_interaction: 1/2 verified", out)
        self.assertIn("BLOCKER: fewer than 47", out)
        self.assertIn("BLOCKER: not all", out)
